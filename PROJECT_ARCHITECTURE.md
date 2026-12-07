# Groupe iKi – Proposed Architecture (Phase 2)

**Status:** PROPOSED — awaiting user review. No Django project, model, migration, or application code has been created.

This document is the design baseline for Phase 3 onward. Anything marked `OPEN` is not an approved decision; the implementation must not silently choose one.

---

## 1. Architectural principles

1. One institution, many branches. No tenant abstraction; `Branch` is an ordinary scoped entity.
2. Branch isolation is enforced in querysets, services, views, and database constraints — never only in templates or navigation.
3. All writes to academic data go through service functions that receive the acting user and perform authorization before mutating anything.
4. Historical records are never deleted when a student/teacher transfers, a year changes, or a class is renamed. Use status flags and dated history rows.
5. Every sensitive action writes one immutable `AuditLog` row with actor, branch, old/new values, and reason.
6. Configurable academic rules (coefficients, weights, thresholds, mentions) are data, not code.
7. Reports, exports, and notification deliveries use the same scoped querysets as screens.
8. Keep the dependency graph acyclic: lower-level apps never import higher-level apps.

---

## 2. Django app map

| App | Responsibility | Key models | Depends on |
|---|---|---|---|
| `core` | Shared abstract models, queryset/mixin base classes, permission helpers, validators, middleware, context processors, template tags, search coordination | none (abstract only) | — |
| `branches` | Institution branches and operational branch settings | `Branch` | — |
| `accounts` | Custom user, roles, authentication backend, password lifecycle, sessions | `User`, `LoginEvent` | `branches` |
| `academics` | Academic years, periods, filières, levels, classes, subjects, teacher assignments, grading rules, grade-entry windows | `AcademicYear`, `Period`, `Filiere`, `Level`, `ClassGroup`, `Subject`, `SubjectOffering`, `TeachingAssignment`, `GradingRule`, `MentionThreshold`, `AssessmentWeight`, `GradeEntryWindow` | `accounts`, `branches` |
| `students` | Student profiles, yearly enrollment, transfers, progression decisions | `Student`, `Enrollment`, `StudentTransfer`, `ProgressionDecision` | `accounts`, `academics`, `branches` |
| `teachers` | Teacher profiles and transfer history | `TeacherProfile`, `TeacherTransfer` | `accounts`, `academics`, `branches` |
| `grades` | Assessment definitions, grade entry, workflow, change tracking | `GradeSheet`, `Assessment`, `Grade`, `GradeChange` | `academics`, `students`, `teachers` |
| `attendance` | Daily attendance sessions, records, justifications | `AttendanceSession`, `AttendanceRecord`, `Justification` | `academics`, `students` |
| `exams` | Rooms, exams, room/teacher/class conflict prevention | `Room`, `Exam` | `academics`, `teachers` |
| `timetable` | Weekly class schedule and conflict prevention | `TimetableSlot` | `academics`, `exams` |
| `communication` | Announcements, in-app notifications, push subscriptions | `Announcement`, `AnnouncementTarget`, `Notification`, `PushSubscription` | `accounts`, `academics`, `branches` |
| `audit` | Central sensitive-action log | `AuditLog` | `accounts`, `branches` (no object FKs) |
| `reporting` | PDF/Excel generation, report permissions, archive indexing | none (services and views) | all read-only scoped apps |
| `backups` | Backup configuration, runs, retry state, restore records | `BackupJob`, `BackupRun`, `DirectorDevice` | `accounts`, `branches` |
| `dashboard` | Role dashboards and Super Admin branch comparison | none (views and services) | read-only scoped apps |

`search` is implemented as `core.services.search` delegating to each app's scoped queryset, not as a separate app.

**Third-party libraries proposed for Phase 3** (to be pinned and license-checked then, not installed in Phase 2): `psycopg` (PostgreSQL driver), `django-environ` (`.env` loading), `openpyxl` (Excel import/export), `reportlab` (PDF). No React, Vue, Node backend, DRF, Celery, or extra CMS.

---

## 3. Cross-cutting design

### 3.1 User and roles

`accounts.User` extends `AbstractUser` with:

- `role` — `SUPER_ADMIN | BRANCH_ADMIN | TEACHER | STUDENT`.
- `branch` — nullable FK to `Branch`; required for every non-Super-Admin role.
- `must_change_password` — boolean; temporary passwords force change on first login.
- `password_changed_at`.
- `email` — unique (case-insensitive constraint). Authentication backend accepts either username or email.
- `is_active=False` is the disabled state; historical records stay intact and sessions are invalidated.

Constraints: `role = SUPER_ADMIN` implies `branch IS NULL`; other roles imply `branch IS NOT NULL`. One user cannot hold two roles.

`accounts.LoginEvent` records timestamp, attempted identifier, user (nullable), branch snapshot, IP, user agent, success/failure reason. Never stores passwords.

### 3.2 Branch scoping

Three layers, all mandatory:

1. **Queryset layer** — every branch-scoped model exposes `objects.for_user(user)` and `objects.for_branch(branch)`. Super Admin gets an unfiltered queryset; others are filtered by `branch_id`; Student is additionally limited to rows linked to their own `Student` record.
2. **Service layer** — `core.permissions` exposes explicit predicates (`can_view_student`, `can_edit_class`, `can_enter_grades`, `can_review_grades`, `can_publish_grades`, `can_view_audit`, `can_manage_users`, `can_create_branch`, `can_restore_backup`). Every mutating service calls the relevant predicate and raises `PermissionDenied` before any write.
3. **View layer** — `core.views.ScopedDetailView.get_queryset()` always calls `.for_user(request.user)`. A missing object returns 404, not 403, so cross-branch existence is not leaked.

Branch-scoped tables carry a direct `branch_id` column even when branch is reachable through a parent, so scoping is a single indexed filter. Parent/child branch consistency is validated in services and covered by tests; no cross-table DB constraint is available in Django without raw SQL, so this is a documented residual risk.

### 3.3 Audit

`audit.AuditLog`: `actor_id` (nullable), `action` (code), `object_type`, `object_id`, `branch_id` (nullable), `old_values` JSONB, `new_values` JSONB, `reason`, `ip`, `created_at`. Rows are append-only at the application level. No passwords, tokens, or justification file content are logged.

Covered events: account create/disable/reactivate, password reset, branch transfer, grade value changes, grade submit/return/approve/publish, period close/reopen, attendance corrections, justification decisions, promotions, exam/timetable changes, announcement targeting, restore, backup configuration changes, login events.

### 3.4 Internationalization, theme, PWA

- French is `LANGUAGE_CODE`; Arabic is the second locale with `dir="rtl"` from `{% get_current_language %}`.
- Language and theme preferences are persisted on `User`, with a cookie fallback before login.
- Tailwind is compiled at build time; custom CSS handles RTL overrides and component details. No CDN dependency at runtime.
- PWA: `manifest.webmanifest`, `service-worker.js` caching only static shell assets, offline fallback page. No academic data cached offline.

---

## 4. Data model and ERD

Sketch (the field and constraint lists below are authoritative):

```mermaid
erDiagram
    BRANCH ||--o{ CLASSGROUP : has
    BRANCH ||--o{ FILIERE : has
    BRANCH ||--o{ SUBJECT : has
    BRANCH ||--o{ ROOM : has
    BRANCH ||--o{ ANNOUNCEMENT : targets
    ACADEMICYEAR ||--o{ PERIOD : has
    ACADEMICYEAR ||--o{ CLASSGROUP : has
    FILIERE ||--o{ CLASSGROUP : has
    LEVEL ||--o{ CLASSGROUP : has
    CLASSGROUP ||--o{ SUBJECTOFFERING : has
    SUBJECT ||--o{ SUBJECTOFFERING : used_in
    USER ||--o| TEACHERPROFILE : is
    USER ||--o| STUDENTPROFILE : is
    USER ||--o{ NOTIFICATION : receives
    TEACHERPROFILE ||--o{ TEACHINGASSIGNMENT : teaches
    SUBJECTOFFERING ||--o{ TEACHINGASSIGNMENT : staffed_by
    SUBJECTOFFERING ||--o{ GRADESHEET : assessed_by
    PERIOD ||--o{ GRADESHEET : covers
    GRADESHEET ||--o{ ASSESSMENT : contains
    ASSESSMENT ||--o{ GRADE : has
    STUDENTPROFILE ||--o{ ENROLLMENT : has
    CLASSGROUP ||--o{ ENROLLMENT : has
    CLASSGROUP ||--o{ ATTENDANCESESSION : has
    ATTENDANCESESSION ||--o{ ATTENDANCERECORD : has
    ATTENDANCERECORD ||--o| JUSTIFICATION : may_have
    CLASSGROUP ||--o{ EXAM : has
    ROOM ||--o{ EXAM : hosts
    ROOM ||--o{ TIMETABLESLOT : hosts
    CLASSGROUP ||--o{ TIMETABLESLOT : has
    BACKUPJOB ||--o{ BACKUPRUN : produces
```

### 4.1 Identity and institution

- **`Branch`** — `code` (unique), `name`, `address`, `phone`, `email`, `is_active`, timestamps. No user FK, to keep the first migration acyclic. Lifecycle: Super Admin may create/edit/disable; no physical delete.
- **`AcademicYear`** — `label` (unique), `start_date`, `end_date`, `is_active`. Institution-wide (assumption A1).
- **`Period`** — `year FK`, `name`, `kind` (semester/trimester/custom), `start_date`, `end_date`, `order`. Unique `(year, name)`. Institution-wide (assumption A1).
- **`Filiere`** — `branch FK`, `code`, `name`, `is_active`. Unique `(branch, code)`.
- **`Level`** — `code`, `name`, `order`, `is_active`. Institution-wide (assumption A1).
- **`ClassGroup`** — `branch FK`, `academic_year FK`, `filiere FK`, `level FK`, `name`, `is_active`. Unique `(branch, academic_year, name)`.
- **`Subject`** — `branch FK`, `code`, `name`, `is_active`. Unique `(branch, code)`.
- **`SubjectOffering`** — `class_group FK`, `subject FK`, `coefficient` (positive decimal), `is_active`. Unique `(class_group, subject)`.
- **`TeachingAssignment`** — `subject_offering FK`, `teacher FK`, `role` (main/assistant). Unique `(subject_offering, teacher)`. A teacher may hold several assignments, but only one main teacher per offering (assumption A4).
- **`GradingRule`** — `branch FK`, `filiere FK` (nullable), `level FK` (nullable), `academic_year FK` (nullable), `passing_threshold`. **`MentionThreshold`** — `rule FK`, `label`, `min_score`, `max_score`, `order`. Overlap validated in service and tested.
- **`AssessmentWeight`** — `rule FK`, `category` (exam/assignment/activity/continuous_assessment), `weight`. Sum per rule must equal 100 (service validation).
- **`GradeEntryWindow`** — `branch FK`, `period FK`, `class_group FK` (nullable), `is_open`, `opened_by`, `opened_at`, `closed_by`, `closed_at`. Unique `(branch, period, class_group)` with NULLS NOT DISTINCT (assumption A3).

### 4.2 People

- **`Student`** — `user FK` one-to-one, `matricule` (globally unique, manually entered), `branch FK` (current), `date_of_birth`, `gender`, `phone`, `address`, `photo`, `status` (active/transferred/stopped/graduated).
- **`Enrollment`** — `student FK`, `academic_year FK`, `class_group FK`, `branch FK` snapshot, `is_current`. Unique `(student, academic_year)`.
- **`StudentTransfer`** — `student FK`, `from_branch`, `to_branch`, `date`, `reason`, `approved_by`.
- **`ProgressionDecision`** — `student FK`, `from_year`, `to_year`, `decision` (promoted/repeating/stopped/graduated), `decided_by`, `date`.
- **`TeacherProfile`** — `user FK` one-to-one, `employee_code` unique, `branch FK`, `qualification`, `phone`, `photo`, `status`.
- **`TeacherTransfer`** — same shape as `StudentTransfer`.

### 4.3 Grades

- **`GradeSheet`** — `branch FK`, `class_group FK`, `subject_offering FK`, `period FK`, `status` (draft/pending/returned/approved/published), `submitted_by`, `submitted_at`, `reviewed_by`, `reviewed_at`, `published_by`, `published_at`, `return_reason`. Unique `(class_group, subject_offering, period)`.
- **`Assessment`** — `grade_sheet FK`, `category`, `title`, `max_score` (positive), `weight`, `date`, `order`.
- **`Grade`** — `assessment FK`, `student FK`, `score`, `entered_by`, `updated_at`. Unique `(assessment, student)`. `0 <= score <= assessment.max_score` validated in service.
- **`GradeChange`** — `grade FK`, `actor FK`, `old_score`, `new_score`, `reason`, `created_at`. In addition to `AuditLog`, because grade history is a report requirement.

Averages are computed in `grades.services.calculation` from `AssessmentWeight` and `SubjectOffering.coefficient`; they are not stored as authoritative values. `MentionThreshold` maps the final average to a mention label. No ranking query or ranking field exists anywhere.

### 4.4 Attendance

- **`AttendanceSession`** — `branch FK`, `class_group FK`, `date`, `taken_by`, `created_at`. Unique `(class_group, date)` — one attendance per class per day.
- **`AttendanceRecord`** — `session FK`, `student FK`, `status` (present/absent/late), `note`, `updated_by`, `updated_at`. Unique `(session, student)`.
- **`Justification`** — `record FK`, `student FK`, `reason`, `attachment` (PDF/image only, safe generated name), `status` (pending/accepted/rejected), `reviewed_by`, `rejection_reason`, `created_at`.

Session creation inserts one `present` record per currently enrolled student inside one transaction. The teacher only changes students to absent/late. Every later change is audited. No duplicate session can be created for the same class/date.

### 4.5 Exams and timetable

- **`Room`** — `branch FK`, `name`, `capacity` (positive), `is_active`. Unique `(branch, name)`.
- **`Exam`** — `branch FK`, `class_group FK`, `subject_offering FK`, `period FK`, `room FK`, `responsible_teacher FK`, `start_at`, `end_at`, `notes`, `status`; plus a `time_range` field derived from start/end. `end_at > start_at`.
- **`TimetableSlot`** — `branch FK`, `class_group FK`, `subject_offering FK`, `teacher FK`, `room FK`, `weekday` (0–6), `start_at`, `end_at`, `time_range`, `academic_year FK`.

Conflict prevention uses PostgreSQL `btree_gist` and `ExclusionConstraint` with `RangeOperators.OVERLAPS` on the time range and `EQUAL` on `room`, `teacher`, and `class_group` (plus `weekday` for timetable slots). The constraint, not just a form check, is authoritative under concurrency. Room capacity is checked in the service against active enrollment count.

### 4.6 Communication, audit, backup

- **`Announcement`** — `branch FK` nullable (NULL = all branches, Super Admin only), `title`, `body`, `created_by`, `published_at`, `expires_at`, `is_published`.
- **`AnnouncementTarget`** — `announcement FK`, `level FK` nullable, `class_group FK` nullable. Explicit targets override the branch-wide default.
- **`Notification`** — `recipient FK`, `event_type`, `title`, `body`, `target_url`, `payload` JSONB, `is_read`, `read_at`, `created_at`. Indexed on `(recipient, is_read, created_at)`.
- **`PushSubscription`** — `user FK`, `endpoint` unique, `p256dh`, `auth`, `user_agent`, `is_active`.
- **`AuditLog`** — as described in 3.3.
- **`BackupJob`** — `is_enabled`, `interval` (daily), `retention_count`, `encryption_enabled`, `created_at`.
- **`BackupRun`** — `job FK`, `trigger` (automatic/manual), `status` (queued/running/succeeded/failed), `attempts`, `next_retry_at`, `file_name`, `size_bytes`, `checksum`, `started_at`, `finished_at`, `error`.
- **`DirectorDevice`** — `label`, `public_key`, `last_seen_at`, `is_active`. The actual receiving agent design is `OPEN` (D7/D8).

---

## 5. Permissions matrix

| Capability | Super Admin | Branch Admin | Teacher | Student |
|---|---|---|---|---|
| View any branch | Yes | Own only | Own branch, assigned scope only | Own data only |
| Create / edit / disable branch | Yes | No (D2/D3 `OPEN`) | No | No |
| Create users | All roles | Students and teachers in own branch | No | No |
| Create Super Admin account | Yes | No | No | No |
| Edit student / teacher | All branches | Own branch | No | No |
| Assign teacher to class/subject | All branches | Own branch | No (no self-assignment) | No |
| Configure academic structure | Global year/period/level (A1) | Own branch filière/class/subject/rules | No | No |
| Enter grades | Intervention only, audited | Own branch | Assigned subject/class only | No |
| Review / return / approve grades | All branches | Own branch | No | No |
| Publish results | All branches | Own branch | No | No |
| Close / reopen grade period | Reopen only, audited | Close own branch | No | No |
| Take attendance | No | Own branch correction | Assigned class only | No |
| Decide justification | All branches | Own branch | No | No |
| Submit justification | No | No | No | Own records only |
| Create exam / room / timetable | All branches | Own branch | No | No |
| View exam / timetable | All | Own branch | Assigned scope | Own class only |
| Post announcement | All branches | Own branch | No | No |
| View audit log / login history | All branches | Own branch | No | No |
| Run / restore backup; configure job | Yes | No | No | No |
| View reports | All + comparison | Own branch | Assigned classes | Own report only |
| Export PDF / Excel | All scoped | Own scoped | Assigned scoped | Own only |

`can_create_branch` for Branch Admin stays denied until D2 is decided. No capability is implemented by simply hiding a control.

---

## 6. Route map

| Prefix | Purpose | Access |
|---|---|---|
| `/` , `/about/` , `/contact/` | Public landing and institutional information | Public |
| `/accounts/login/` , `/accounts/logout/` , `/accounts/password/change/` | Authentication | Authenticated / public login |
| `/dashboard/` | Role-aware dashboard | All authenticated |
| `/branches/` | Branch lifecycle | Super Admin |
| `/users/` , `/users/<pk>/` | Account management | Admins, scoped |
| `/students/` , `/teachers/` | People management | Admins, scoped |
| `/academics/years/` , `/periods/` , `/filieres/` , `/levels/` , `/classes/` , `/subjects/` , `/assignments/` , `/grading-rules/` | Academic configuration | Super Admin / Branch Admin by capability |
| `/grades/sheets/` , `/grades/sheets/<pk>/` , `/.../submit/` , `/.../review/` , `/.../approve/` , `/.../publish/` , `/grades/import/` | Grade workflow | Teacher (entry), Admins (review) |
| `/attendance/sessions/` , `/.../<pk>/` , `/attendance/justifications/` | Attendance and justifications | Teacher, Branch Admin, Student (own) |
| `/exams/` , `/rooms/` , `/timetable/` | Exams, rooms, weekly schedule | Admins manage; Teachers/Students read scoped |
| `/announcements/` , `/notifications/` , `/notifications/<pk>/read/` , `/push/subscribe/` | Communication | All authenticated, scoped |
| `/reports/` , `/reports/student/<pk>/` , `/reports/attendance/` , `/reports/comparison/` | Reports and exports | Super Admin / Branch Admin / own student |
| `/audit/` , `/login-history/` | Audit and login history | Admins only, scoped |
| `/backup/` , `/backup/runs/` , `/backup/restore/` | Backup control and restore | Super Admin only |
| `/i18n/switch/` , `/theme/switch/` | Language and theme preference | All authenticated |
| `/manifest.webmanifest` , `/service-worker.js` , `/offline/` | PWA shell | Public |

Every URL resolving to an object passes through `.for_user()` before rendering or mutation.

---

## 7. Workflows and invariants

### 7.1 Grade workflow

```
Brouillon ──submit──> En attente de validation ──approve──> Validée ──publish──> Publiée
     ▲                          │
     └────── edit ──────┐       └──return(reason)──> À corriger ──resubmit──> En attente
                       └──────────────────────────────┘
```

- Only teacher/authorized editor may write grades in `Brouillon` and `À corriger`.
- Only admins may return/approve/publish, with scope checks.
- `Publiée` is immutable through ordinary editing; corrections require an authorized reopen, which is audited.
- After period closure no ordinary edits are allowed; reopening requires Super Admin or explicitly authorized admin (D2/D3 `OPEN`) and is audited.
- Every transition writes `AuditLog`; score changes also write `GradeChange`.

### 7.2 Attendance

One `AttendanceSession` per `(class_group, date)`. Students are enrolled at session creation as `present`; the teacher marks only absentees/lates. Unique `(session, student)` prevents duplicates. A justification belongs to one attendance record and arrives with a reason plus PDF/image. Branch Admin accepts/rejects with a reason. History is never deleted.

### 7.3 Exams and timetable

PostgreSQL exclusion constraints reject overlapping room/teacher/class bookings. Service validates room capacity against active enrollment. Changes notify affected users through `Notification`; push is best-effort with in-app as the durable record.

### 7.4 Backup and restore

Daily automatic + manual `BackupRun`. If `DirectorDevice` is unreachable, status becomes `queued`/`failed`, retry uses bounded backoff, and the responsible admin receives an in-app alert. No cloud-only or server-only fallback. Integrity is checked with a checksum; restore is restricted to Super Admin, requires an explicit confirmation, and writes an audit entry. Encryption, retention count, key custody, alert channel, and agent design remain `OPEN`.

---

## 8. Migration plan

Migrations are created in this order and each is tested on synthetic data before the next:

1. `branches` — `Branch` (no user FK, keeps the graph acyclic).
2. `accounts` — custom `User` with `branch` FK, `LoginEvent`.
3. `academics` — years, periods, filières, levels, classes, subjects, offerings, assignments, grading rules, weights, mentions, entry windows; enable `btree_gist`.
4. `students` and `teachers` — profiles, enrollments, transfers, progression.
5. `grades` — grade sheets, assessments, grades, grade changes.
6. `attendance` — sessions, records, justifications.
7. `exams` and `timetable` — rooms, exams, slots, exclusion constraints.
8. `communication` — announcements, targets, notifications, push subscriptions.
9. `audit` — audit log.
10. `backups` — job, runs, director device.
11. `reporting` and `dashboard` — no migrations.

No production schema is edited by hand. Every migration has a verified reverse path on synthetic data.

---

## 9. Acceptance criteria for Phase 2

The architecture is acceptable only when:

- Every requirement in `PROJECT_MASTER_SPEC.md` maps to an app, model/service, or an explicitly `OPEN` item.
- No app imports from a higher-level app; the dependency graph is acyclic.
- Each branch-scoped model has a `branch_id` and a `.for_user()` implementation with a test.
- No ranking field, ranking query, payment-status field, or financial model exists.
- Grade workflow states and transitions match Section 7.1 exactly.
- Unique constraints cover matricule, attendance per class/day, attendance record per student/session, exam/timetable conflicts, and announcement/notification targeting.
- Every role column in Section 5 has a corresponding server-side predicate.
- Backup design preserves the director-PC-only requirement, including failure behavior.
- All `OPEN` decisions remain visible and unguessed.

Phase 2 is documentation only. Phase 3 creates the Django project, PostgreSQL settings, `.env.example`, and initial migrations after this document is reviewed.

---

## 10. Architecture assumptions to confirm

These are proposals, not approved decisions. They are reversible before coding:

- **A1** — `AcademicYear`, `Period`, and `Level` are institution-wide reference data managed centrally; branches consume them and manage their own filières, classes, subjects, and rules. This keeps cross-branch comparison by year/period/level meaningful.
- **A2** — One class group per student per academic year (`Enrollment` uniqueness).
- **A3** — Grade-entry windows are per branch/period and optionally per class group.
- **A4** — One main teacher per subject offering, with optional assistants.
- **A5** — One justification per attendance record; no multi-day range in the first release.
- **A6** — Reports are generated on demand from scoped data; no separate stored report archive table in the first release (historical academic data itself is the archive).

## 11. OPEN decisions carried forward

Branch list and contact details; branch-creation mechanism; branch edit/disable/delete rights; server OS/capacity/access; domain/DNS/HTTPS/deployment permissions; production file storage; backup encryption/retention/key custody/agent/alert channel; official colors/fonts/assets; mail/SMS/push providers and SMTP availability; payment reminder schedule; aggregate report detail; privacy/legal approvals; repository ownership and final public README. Exact tool versions are no longer OPEN (verified in Phase 0).
