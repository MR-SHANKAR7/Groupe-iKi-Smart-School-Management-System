# Project Progress – Groupe iKi PFE

**Last updated:** 2026-12-07  
**Current phase:** Phase 0, Phase 1, and Phase 2 are complete; Phase 2 architecture is approved. Phase 3 foundation is implemented and verified: Django skeleton, settings, `.env.example`, `core`/`branches`/`accounts` apps, and initial migrations applied to local PostgreSQL `iki_school_dev`, with 16 tests passing on PostgreSQL. Nothing from Phase 3 is committed or pushed yet.

## Confirmed decisions
- [x] Windows 11
- [x] Local-first development; final deployment to Groupe iKi institutional server
- [x] Project path `C:\PFE\Groupe-iKi`
- [x] VS Code 1.149.0
- [x] PostgreSQL installed locally: 18.7, service `postgresql-x64-18`, local connection verified
- [x] Python 3.13.2, pip 26.3
- [x] Django 5.2.20 installed in `C:\PFE\Groupe-iKi\.venv`
- [x] Git 2.56.0.windows.2
- [x] Django backend
- [x] Django Templates + vanilla JavaScript + Tailwind/custom CSS
- [x] Git + public GitHub repository, `main` branch
- [x] MIT License
- [x] Web application + PWA
- [x] French and Arabic only; French default; complete RTL support
- [x] Official Groupe iKi visual identity (assets not supplied; do not invent colors, fonts, or logo)
- [x] No free-hosting provider approved; hosting investigation deferred until institution server inspection

## Phase 0 – verified results (2026-12-07)

**Repository safety**
- Full backup created and verified at `C:/PFE/Groupe-iKi-backup-20261207-154156` (`BACKUP_VERIFY_OK`). The original SHA-1 Git metadata is preserved at `C:/PFE/Groupe-iKi-backup-20261207-154156/.git-original`. The original local repository had zero commits and zero objects, so nothing was lost.
- New local repository initialized with `git init -b main --object-format=sha256`, matching the remote object format. The previous fetch failure `fatal: mismatched algorithms: client sha1; server sha256` is resolved.
- Remote history preserved in full: `origin/main` was `01d4274` with parent `5b30372`. No remote commit was rewritten, deleted, or replaced.
- Push completed successfully: `01d4274..0b1b4d4  main -> main`. Local `main` now tracks `origin/main`, and `git ls-remote origin refs/heads/main` returns `0b1b4d4ca269ad835d76e42ec330cc91531f087f9484738cdd5419ed152cfd5d`.
- Commit `0b1b4d4 chore: add repository safety ignore rules` is the only change added on top of the original history.

**`.gitignore`**
- Existing rules were kept unchanged. Added: `.claude/`, `/MASTER PROMPT*.txt`, `/PROMET CHAT.txt`.
- Ignored and kept local only: `.venv/`, `.claude/`, `MASTER PROMPT – GROUPE iKi SMART SCHOOL MANAGEMENT SYSTEM.txt`, `PROMET CHAT.txt`, plus `.env*`, `db.sqlite3`, `media/`, `staticfiles/`, logs, and backup extensions.
- Tracked files (15): `.gitignore`, `AGENT_INSTRUCTIONS.md`, `LICENSE`, `PROJECT_MASTER_SPEC.md`, `PROJECT_PROGRESS.md`, `README.md`, `Skills/Groupe-iki`, and the 8 specialist skill files.

**Verification**
- `git status --short --branch` → `## main...origin/main` (clean).
- `git fsck --full` → no errors.
- Secret scan over tracked files → no private keys, credentials, database URLs with credentials, or API keys found.
- Line endings: remote blobs are LF; a Windows clone checked out CRLF because of global `core.autocrlf=true`. Content is identical after ignoring trailing CR, so no line-ending normalization commit was made.
- Authentication used Git Credential Manager device-code flow; no credentials were stored in the repository or in documentation.

## Phase 1 – requirements confirmation (2026-12-07)

Documents read and applied: `PROJECT_MASTER_SPEC.md`, `AGENT_INSTRUCTIONS.md`, `PROJECT_PROGRESS.md`, and all 8 skill files in `Skills/`.

Scope confirmed from the approved baseline:
- One institution (Groupe iKi) with multiple branches; not multi-tenant SaaS. Roles: Super Admin, branch Admin, Teacher/Trainer, Student. No parent accounts and no public self-registration.
- Server-side role and branch isolation on every relevant query and action; cross-branch visibility only for Super Admin.
- Configurable academic structure: branch, academic year, periods, filière/specialization, level, class, subject, coefficients, assessment weights, passing threshold, mentions. Matricule is manually entered and globally unique. History is preserved on progression and transfer.
- Grades: individual, bulk, and Excel import with preview/validation; workflow `Brouillon` → `En attente de validation` → `À corriger` → `Validée` → `Publiée`; old/new values audited; automatic weighted averages and mentions; no student or class ranking.
- Attendance: once per class per day, teacher marks absentees only, duplicate prevention, PDF/image justifications reviewed by branch Admin.
- Exams, rooms, and weekly timetable with room/teacher/class conflict prevention.
- Announcements, in-app notifications, conditional push notifications; payment deadline reminders only, with no payment data, balances, receipts, or financial reports.
- Reports and archives: individual student, results, absence, and branch comparison; PDF/Excel exports; historical years retained.
- Role-based dashboards; central branch comparison dashboard for Super Admin only; global search scoped by branch/permission.
- Audit log and login history for administrators only, scoped by branch; never exposed to teachers or students.
- Daily automatic plus manual backup to the director's computer only, with queue/retry and failure alerts; restore tested before release.
- Approved uploads only: profile photos and absence justification PDFs/images. No general student document library.
- French default with LTR, Arabic with RTL, light theme default plus dark option, responsive desktop/tablet/mobile, installable PWA.
- Public GitHub repository, MIT License, `.env.example` placeholders only, synthetic data for development.

Resolved during Phase 0 and no longer OPEN: installed tool versions and local/remote Git alignment. No application code was written in Phase 1.

## Phase 2 – proposed architecture (2026-12-07)

Documented in `PROJECT_ARCHITECTURE.md`. Status: **APPROVED** by the user on 2026-12-07 as the Phase 2 baseline; assumption A1 was explicitly confirmed. The document remains the design reference for Phase 3 onward.

- 15 Django apps with an acyclic dependency graph: `core`, `branches`, `accounts`, `academics`, `students`, `teachers`, `grades`, `attendance`, `exams`, `timetable`, `communication`, `audit`, `reporting`, `backups`, `dashboard`.
- Custom `User` with four roles and `branch` scope; three-layer branch isolation (queryset, service predicates, scoped views) plus direct `branch_id` columns and tests.
- Full entity list and constraints: unique matricule, one enrollment per student/year, one attendance session per class/day, one record per student/session, unique grade sheet per class/subject/period, unique grade per assessment/student.
- PostgreSQL `btree_gist` exclusion constraints for exam/timetable room/teacher/class overlaps.
- Grade workflow state machine, attendance workflow, backup queue/retry design, and a 11-step migration order.
- Permissions matrix for all four roles; no ranking, payment status, or financial model anywhere.
- Six architecture assumptions (A1–A6) are explicitly labelled as proposals to confirm.
- Acceptance criteria for Phase 2 are listed in the document.

## Phase 3 – Django foundation (in progress, 2026-12-07)

Created locally but **not committed or pushed**:
- `manage.py`, `iki_school/` project package, and split settings: `base.py`, `development.py`, `production.py`, `testing.py`.
- `requirements.txt` pins `Django==5.2.20`, `django-environ==0.14.0`, `psycopg==3.3.9`, `psycopg-binary==3.3.9`.
- `.env.example` with placeholders only. A local `.env` was created for development and is Git-ignored; no secret was written to the repository or chat. The untracked `PostgreSQL-password.txt` file was added to `.gitignore` and left untouched.
- `core` app: shared `Role`/`Theme` choices, branch-scoped queryset base, and server-side capability predicates.
- `branches` app: `Branch` model with global unique `code`, active flag, timestamps, `.active()` and `.for_user()` querysets, and Super-Admin-only admin.
- `accounts` app: custom `User` (four roles, nullable branch, password lifecycle, language/theme preferences), case-insensitive unique email constraint, role/branch check constraint, custom manager, username-or-email authentication backend, `LoginEvent`, and admin scoping.
- Initial migrations: `branches/migrations/0001_initial.py` and `accounts/migrations/0001_initial.py`.

**Verified**
- `manage.py check` → `System check identified no issues (0 silenced).`
- `makemigrations branches accounts` → generated the two initial migrations; `makemigrations --check --dry-run` → `No changes detected`.
- `manage.py test --settings=iki_school.settings.testing` → **16 tests passed** on an isolated in-memory SQLite database.
- Tests cover: Super Admin branch visibility, branch isolation for admin/teacher/student, anonymous denial, role/branch constraints, case-insensitive email uniqueness, username/email authentication, rejection of wrong passwords, login-event storage, and capability predicates.
- Negative security test: `DJANGO_SETTINGS_MODULE=iki_school.settings.production manage.py check` refuses to start with `ImproperlyConfigured: DJANGO_SECRET_KEY must be set in production.`
- Local PostgreSQL 18.7 used with an ignored `.env`; `manage.py migrate` applied all migrations to `iki_school_dev` successfully (`branches.0001_initial` and `accounts.0001_initial` shown as applied).
- `manage.py sqlmigrate branches 0001` and `sqlmigrate accounts 0001` produced PostgreSQL DDL, including the unique branch code, the partial unique index `accounts_user_email_ci_unique` on `LOWER(email)`, the check constraint `accounts_user_role_branch_consistency`, foreign keys, and login-event indexes.
- `manage.py test` on PostgreSQL created a temporary test database, ran **16 tests**, reported `OK` in 9.731s, and destroyed the test database.
- Direct PostgreSQL catalog inspection confirmed the 12 project tables, the role/branch check constraint, unique constraints, foreign keys, and all expected indexes; server reported `PostgreSQL 18.7`.
- `manage.py check` after migration → `System check identified no issues (0 silenced).`

**Not yet verified**
- No business module, view, template, or PWA asset exists yet.
- Production settings with real secrets/hosts, HTTPS, backup/restore, and deployment have not been exercised.
- Phase 3 files are not committed or pushed; no authorization for that has been given yet.

## Verified implementation status
The Django project skeleton and the first two apps (`branches`, `accounts`) exist and their schema is created and verified in local PostgreSQL `iki_school_dev`. No business feature is implemented. Only documentation, repository safety, the approved architecture, and the Phase 3 foundation exist so far.

## Immediate next steps
1. Ask the user for authorization to commit and push Phase 3. Never stage `.env`, `.env.*` other than `.env.example`, `PostgreSQL-password.txt`, or any secret/personal/backup file.
2. After approval, commit and push the Phase 3 foundation.
3. Do not implement business modules until the user confirms the next phase step.

## Open decisions (do not invent answers)
1. Official complete list of Groupe iKi branches.
2. Whether Branch Admin may create branches, and by what mechanism.
3. Whether Branch Admin may edit, disable, or delete branches.
4. Institution server OS, capacity, and access arrangements.
5. Domain, DNS, HTTPS certificate, and deployment permissions.
6. Persistent production file storage location.
7. Backup encryption, retention policy, and key custody.
8. Mechanism by which backups reach the director's computer.
9. Official brand colors, fonts, and assets.
10. Email, SMS, and push notification providers.
11. Payment reminder schedule (reminders only — no financial management).
12. Detailed scope of aggregate reports and archives.
13. Privacy and legal approvals required before using real student data.
14. Repository ownership/maintainer details and final public README content.

## Change log
- 2026-12-06: Created initial project knowledge baseline from requirements discussed with user.
- 2026-12-07: Completed and verified Phase 0 repository safety work; aligned local SHA-256 repository with GitHub, preserved original history and backup, hardened `.gitignore`, and pushed commit `0b1b4d4`. Recorded verified environment versions and open decisions.
- 2026-12-07: Phase 1 requirements confirmation; read the master specification, agent instructions, progress tracker, and all 8 skill files. Recorded the approved scope and expanded the OPEN list to 14 items.
- 2026-12-07: Phase 2 architecture approved by the user as the baseline; A1 explicitly confirmed. Phase 3 foundation created: Django project/settings, `.env.example`, `core`, `branches`, `accounts`, initial migrations, and 16 passing tests on isolated SQLite.
- 2026-12-07: Phase 3 foundation verified against local PostgreSQL 18.7: migrations applied to `iki_school_dev`, generated SQL inspected, constraints/indexes confirmed in the catalog, and all 16 tests passed on PostgreSQL. No Phase 3 commit or push yet.
