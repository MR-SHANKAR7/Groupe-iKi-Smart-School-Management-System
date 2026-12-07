# Groupe iKi – Master Project Specification
**Project type:** PFE / graduation project  
**Product:** Centralized School Management Platform  
**Institution:** Groupe iKi  
**Official website:** https://groupeiki.com/  
**Status:** Requirements baseline; implementation status must be checked in `PROJECT_PROGRESS.md`.

---

## 1. Vision and scope

Build a centralized, secure, responsive school-management platform for Groupe iKi, which operates multiple branches. It is one institution with multiple branches, not a multi-tenant SaaS for unrelated institutions.

The platform must centralize academic and administrative operations while enforcing strict branch-level access. The first deployment targets Groupe iKi. Keep the architecture reasonably reusable/configurable for another institution, without turning the first release into a generic multi-tenant product.

The project is a web application and installable PWA. It must work on desktop, tablet, and mobile. Internet access is expected in production; selected PWA shell/basic capabilities may be available offline, with safe synchronization when connectivity returns. Never imply that all academic operations work offline unless implemented and tested.

No parent accounts. Roles are Super Admin, branch Admin, Teacher/Trainer, and Student.

Payment processing and finance management are explicitly out of scope. The institution uses a separate payment system. The only permitted payment-related feature is a simple deadline reminder; the platform must not store payment status, balances, receipts, transactions, or financial reports.

## 2. Approved development environment and delivery

- OS: Windows 11.
- Local project path: `C:\PFE\Groupe-iKi`.
- Editor: Visual Studio Code.
- Python: latest stable version compatible with the selected supported Django release; verify exact installed version and compatibility before pinning dependencies.
- PostgreSQL: already installed locally; inspect its version/service/connection before changing anything.
- Backend: Python + Django.
- Frontend: Django Templates, vanilla JavaScript, Tailwind CSS + custom CSS.
- Database: PostgreSQL.
- PWA: web manifest + service worker; push notifications require HTTPS and explicit browser permission.
- Source control: Git + GitHub.
- GitHub repository: Public.
- License: MIT.
- Local-first development and testing; deploy only after final review to Groupe iKi's own institutional server.
- Hosting provider, server OS, runtime permissions, domain/DNS, and server capacity are OPEN and intentionally deferred until the institution's server is inspected.
- GitHub Pages is not a Django/PostgreSQL host.
- Never deploy to a temporary free host as a prerequisite. No external free hosting has been approved.

## 3. Brand and interface

- Use the official Groupe iKi visual identity: logo, official colors, approved photos/assets, and consistent institutional style.
- Do not invent exact HEX colors, font names, or brand rules. Inspect official assets/CSS or obtain approved brand references before implementation.
- Professional administrative dashboard combined with a modern academic feel; custom and coherent, not a generic template.
- Responsive desktop/tablet/mobile.
- Light and dark themes; light is default; save user preference.
- French and Arabic only.
- French is the default language on first visit.
- Allow language switching and persist the user's choice.
- French uses LTR; Arabic uses RTL.
- Select suitable French and Arabic fonts during design.
- Public landing page before login: institutional introduction, branches, relevant information, and login call-to-action.
- About/contact page: institutional overview, branch addresses and official contact details when verified, maps, official website/social links where available.
- No separate help-center module; prioritize clear, understandable UI.
- Institution-wide identity/branding remains fixed in code/configuration (no general branding editor requested). Operational academic configuration remains dynamic through admin screens.

## 4. Institution, branches, and data boundaries

- One central platform for multiple Groupe iKi branches (examples discussed: Tangier, Tetouan, Kenitra; confirm actual branch list from institution).
- Every user belongs to one branch except Super Admin.
- Super Admin has cross-branch access.
- Branch Admin has access only to their own branch.
- Teacher belongs to one branch and sees only assigned classes/subjects and permitted branch information.
- Student sees only their own information.
- Student transfer between branches preserves the same account and all historic academic records. Old results remain associated with the branch where they were earned. Record transfers in audit log.
- Teacher transfer between branches is allowed; retain historical teaching records and audit the transfer.
- Branch lifecycle and branch-Admin branch-creation nuance require clarification before implementation: Super Admin and branch Admin were both selected as potentially able to create branches, but the exact restricted mechanism (request vs explicit Super Admin permission) remains OPEN. Do not grant a branch Admin cross-branch authority.
- Super Admin can create/edit/disable branches and oversee all branches.
- Branch Admin branch editing/deletion rights are not yet fully specified; default safe approach is no destructive branch lifecycle action without Super Admin authority.

## 5. Roles and permissions

### 5.1 Super Admin
- Full cross-branch access and central oversight.
- Create/edit/disable branches.
- Manage all accounts across branches.
- Can intervene in branch operations when necessary, but should minimize day-to-day operational intervention.
- Strong password required; user rejected mandatory 2FA.
- All sensitive actions audited.
- Access all branch comparison dashboards and global audit/login history.

### 5.2 Branch Admin / Director
- Full operational management within own branch only.
- Manage students, teachers, classes, grades, attendance, exams, timetables, announcements, rooms, and branch reports.
- Creates student and teacher accounts; cannot create Super Admin accounts.
- Assigns teachers to classes and subjects. Teachers cannot self-assign.
- Manages justifications and attendance corrections.
- Reviews/approves/returns grades, publishes results, closes periods, and reopens only when authorized and audited.
- Access audit log and login history for own branch only.
- Branch creation permission is OPEN as described above.

### 5.3 Teacher / Trainer
- Linked to one branch.
- Sees assigned classes and subjects only.
- Can enter grades for assigned classes/subjects, individually or in bulk.
- Can import grades from Excel template after validation.
- Can mark daily class attendance using the agreed workflow.
- Sees relevant timetable/exams/announcements/notifications.
- Cannot self-assign classes or subjects.
- Cannot access audit log or login history.

### 5.4 Student
- Sees own profile, grades, averages, mentions, pass/fail status, attendance, justifications, exams, timetable, announcements, and notifications.
- Can submit absence justification with a reason and PDF/image attachment.
- Cannot access another student's data, audit log, or login history.

## 6. Authentication, accounts, and sessions

- No self-registration; administration creates accounts.
- Login with email or username plus password.
- Proposed Super Admin identifier `admin@groupe.iki` is only a suggestion and is not verified as a functioning mailbox/account.
- Password recovery is administrator-controlled. Admin issues a temporary password through a secure, institution-approved channel; user must change it on first login. Record reset in audit log. Do not assume SMTP/email delivery exists until configured and tested.
- Secure password hashing using Django's supported password hashers.
- Login throttling/rate limiting and significant failed-attempt tracking.
- 30-minute inactivity timeout.
- “Remember me” with defined security limits.
- Invalidate sessions when account is disabled or password changes.
- Disabled account cannot log in; historical data remains.
- Strong password for Super Admin; no mandatory 2FA per user decision.
- Language detection: French default on first visit; save explicit user selection.

## 7. Academic configuration

Branch Admin manages operational academic structure through UI:
- Filières / specializations.
- Levels.
- Classes/groups.
- Modules/subjects.
- Subject links to branch/specialization/level.
- Teacher assignments to subject/class.
- Add/edit/disable/delete with referential-integrity checks.
- Academic year with editable start/end dates.
- Flexible periods: semester, trimester, or custom periods with configurable names/dates.
- Open/close grade-entry periods.
- Archive previous years and preserve historical access.
- Grade rules configurable by specialization and level.
- Subject coefficients.
- Assessment categories and adjustable weights: exams, assignments, activities, continuous assessment.
- Passing threshold and mention boundaries configured by admin.

## 8. Student and teacher records

### 8.1 Student profile
- Full name, date of birth, gender, contact details (phone/address/email where available).
- Manually entered matricule by branch Admin; intended to be unique across the whole system (validate uniqueness).
- Branch, specialization, level, class.
- Profile photo.
- Academic history, attendance, lateness, and justifications.
- Status: active, transferred, stopped, graduated.
- Disable/reactivate account without deleting history; disabled users cannot log in.
- Preserve matricule and historical records; audit disable/reactivation.
- Student document library is NOT required. Profile photo and text details only, except absence justification attachment uploads which are explicitly allowed.

### 8.2 Teacher profile
- Full personal details, photo, phone/email, specialization/qualifications, branch, assigned subjects/classes, timetable, account status.
- Branch Admin manages teachers in own branch; Super Admin can manage all.
- One branch per teacher at a time; transfer allowed with retained historical records and audit.

## 9. Grades, assessment, results, and reports

- Teacher can enter grades individually or in a bulk class table.
- Excel import: downloadable template, preview, validate errors/duplicates, allow correction before submission.
- Workflow:
  1. Draft (`Brouillon`)
  2. Pending review (`En attente de validation`)
  3. Returned for correction (`À corriger`)
  4. Approved (`Validée`)
  5. Published (`Publiée`)
- Admin approves or returns with feedback; published results visible to students.
- All edits, reviews, approvals, returns, and publication events audited, including old/new grade values.
- Calculate averages automatically using admin-configured rules and coefficients.
- Mentions configurable by numeric boundaries. Example labels: Excellent, Très bien, Bien, Assez bien, Passable, Insuffisant.
- No individual student ranking or class ranking.
- Show averages, mention, and pass/fail only.
- Individual student report includes:
  - personal and school details, branch, specialization, level, class;
  - subject grades, coefficients, averages, general period average;
  - previous years/periods;
  - absence and lateness history;
  - final status based on institution rules;
  - optional admin remarks.
- Student can see only their own report; admins respect branch scope.
- Reports use consistent Groupe iKi identity and branch details; no signature/stamp requested.
- PDF and Excel exports for approved report functions, not every page.
- Approved report categories include individual student reports, results, absence reports, and branch comparisons.
- Period closure: Admin reviews then closes; no ordinary grade edits after closure. Authorized reopening by Super Admin/authorized Admin only, fully audited.
- Exact scope of class/level aggregate reports may need refinement when implementing reporting screens.

## 10. Attendance and absence justifications

- Teacher records attendance; Admin reviews justifications and corrections.
- Attendance is once per day per class, not per subject.
- Teacher selects class/date and sees full student list.
- Teacher marks absent students only; all others automatically become present.
- Prevent duplicate daily attendance for same class/date except audited admin correction.
- Student sees attendance history and justification status.
- Student can submit justification from own account: reason + PDF/image attachment.
- Statuses: pending, accepted, rejected. Admin provides rejection reason.
- Admin manages excuses and attendance corrections.
- Reports by student/class/branch/period.

## 11. Exams, rooms, and timetables

### Exams
- Manage branch, specialization, level, class, subject, date, start/end time, room, responsible teacher, notes.
- Students see exams for own class; teachers see relevant exams; admins see within scope.
- Internal and push notifications for additions, edits, cancellations.
- Prevent room, teacher, and class conflicts at same time.

### Rooms
- Per-branch room management: add/edit/disable, name/number, capacity.
- Link rooms to exams and timetable sessions.
- Prevent simultaneous room bookings.
- Check room capacity against class/student count.
- Show room schedule.

### Weekly timetable
- Admin creates weekly schedules per class.
- Define day/time, subject, teacher, room.
- Display by teacher and by student/class.
- Changes trigger notifications.
- Prevent teacher/class/room conflicts.
- No separate holiday/calendar module. Branch Admin defines study days and schedule timings manually.

## 12. Announcements and notifications

### Announcements
- Admin can target all branches, one branch, or selected class/level.
- Set publication and expiry dates; edit/unpublish.
- Notify target users.

### Notifications
- Both in-app and push notifications are required.
- In-app notification center, unread count, mark-as-read, history.
- Push to phone/desktop when browser supports it, app permission is granted, and HTTPS/service worker are configured.
- Events include published grades, exams, absences/justifications, announcements, timetable changes, and payment deadline reminders.
- Admin/teacher task alerts as appropriate.
- Push delivery is not guaranteed on every browser/device; provide in-app notifications as the durable fallback.

### Payment deadline reminder only
- Admin can set payment due date(s) and reminders before/at/after deadline.
- Platform sends internal/push reminders to targeted students.
- No payment data, paid/unpaid status, balances, receipts, transactions, or finance reports. Never infer payment completion.

## 13. Student progression

- End-of-year progression combines bulk and individual handling.
- System suggests promotion for successful students.
- Admin reviews and can move class groups in bulk.
- Individual exceptions are manually adjusted.
- Handle promoted, repeating (`redoublement`), stopped/interrupted, and graduated cases.
- Preserve all previous academic-year records.
- Audit promotions and transfers.

## 14. Dashboards and search

- Unified administration panel with role-filtered side navigation.
- Super Admin dashboard: all branches, global statistics and overview.
- Branch Admin dashboard: own branch operations and statistics.
- Teacher dashboard: assigned classes/subjects, grade entry, attendance, exams.
- Student dashboard: own averages, grades, absences, exams, timetable, announcements, notifications.
- Central branch comparison dashboard: compare averages, pass rates, absence/lateness by branch, specialization, and level; filter by year/period; charts/tables; PDF/Excel export.
- Branch Admin cannot see other branches.
- Global search for students, teachers, classes, subjects, filtered by branch/level/class/year and permission scope.

## 15. Audit log and login history

- Audit log available only to administrators:
  - Super Admin: all branches.
  - Branch Admin: own branch.
  - Teachers/students: no access.
- Record sensitive events, including old/new grade values, branch transfers, result approval/publication, password resets, account disable/reactivation, login events where relevant, restore, period close/reopen, and administrative corrections.
- Login history admins only:
  - Super Admin: all branches.
  - Branch Admin: own branch.
  - Teachers/students: no access.
- Track timestamp, device type, and significant failed login attempts.
- Do not expose secrets or password values in logs.

## 16. Backup and restore

- User explicitly wants backup copies stored on the institution director's computer only, and restore from that computer.
- Daily automatic backup plus manual backup.
- Keep a limited retention set of prior backups.
- Verify backup integrity.
- Protect backups; encryption and password protection are recommended and must be confirmed before implementation.
- Restore is restricted to authorized administration and logged in audit.
- Because the app is hosted remotely, the director's computer needs an authenticated secure receiving mechanism/agent. If computer is off/asleep/unreachable, backup must queue/retry when possible and alert administrators of failure.
- No silent substitution of cloud backup or server-only backup; this would change the user's explicit preference.
- Retention count, failure alert channel, encryption key custody, and restore authorization details remain OPEN.
- Explain operational risk: if the director's computer is unavailable, no new copy can be received until it reconnects.

## 17. Files and storage

- Student profile photo and absence-justification PDF/image attachments are required.
- No general student document library.
- Validate file type/size, generate safe storage names, prevent executable uploads, enforce authorization, and avoid exposing private attachments through public URLs.
- Local development may use local media storage.
- Production storage design must be selected after institutional server inspection; persistent storage is mandatory.
- Do not assume ephemeral application filesystem is suitable for production uploads.

## 18. Security, privacy, and reliability

- Server-side role and branch authorization on every relevant query and action.
- Django CSRF protection, secure cookies, HTTPS in production, safe headers, input validation, ORM-safe queries, upload validation, rate limiting, password hashing.
- Prevent IDOR and cross-branch data leakage.
- Protect reports and attachments.
- Database constraints for uniqueness and consistency.
- Audit sensitive changes.
- Use synthetic data in development/public demos.
- Define data retention and legal/privacy compliance with institution before real student data is introduced.
- Error handling and useful logs; never log credentials or sensitive document content.
- Accessibility and responsive usability.

## 19. GitHub and open-source policy

- Public GitHub repository.
- MIT License.
- Use `.gitignore`; keep `.env` local.
- Provide `.env.example` with placeholders only.
- Never commit credentials, API keys, real student/teacher data, DB dumps, media uploads, or backup archives.
- Use synthetic demo fixtures only.
- Consider a security policy and contribution/readme documentation before public release.
- Check dependency licenses and pin tested versions.
- Use branches/commits with clear messages; protect main branch where practical.

## 20. Testing and acceptance

At minimum, test:
- authentication and session expiration;
- role permissions and branch isolation;
- student/teacher transfers and historical records;
- academic structure and year/period archive;
- grade calculation, workflow, imports, closure/reopening;
- attendance uniqueness and justifications;
- exam/timetable room/teacher/class conflict prevention;
- announcement targeting and notification preferences;
- push and in-app behavior where supported;
- reports/PDF/Excel correctness and permissions;
- uploads and unauthorized access prevention;
- backup integrity, retry, restore, and audit trail;
- Arabic RTL/French LTR, responsive layouts, dark/light mode;
- PWA installation and offline shell behavior;
- performance with realistic synthetic data.

Do not declare release-ready until tests, security review, backup/restore rehearsal, and deployment checklist pass.

## 21. Open decisions (do not invent answers)

1. Exact mechanism for branch Admin branch creation (request vs explicit Super Admin grant).
2. Branch Admin branch edit/disable/delete permissions.
3. Exact Python/Django/PostgreSQL versions after local inspection and compatibility check.
4. Actual institution server OS, capacity, runtime access, network, domain/DNS, HTTPS and deployment permissions.
5. Persistent production file-storage method.
6. Backup encryption, retention count, director-PC agent design, failure alerts, key custody, restore authorization.
7. Verified official brand colors/fonts/assets.
8. Actual branch list and official branch contact details.
9. Mail/SMS/push delivery providers and SMTP availability.
10. Exact reminder schedule for payment deadlines.
11. Open-source repository ownership/maintainer details and final public README content.
12. Data privacy/legal approvals before using real student data.
13. Aggregate class/level report details beyond the already approved report categories.

## 22. Implementation principle
Build in tested increments. First inspect local Windows/Python/PostgreSQL/Git state without changing it. Then establish repository structure, environment, Django project, database connection, tests, and documentation. Do not begin bulk feature implementation until architecture and data model are reviewed.
