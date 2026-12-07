# Project Progress – Groupe iKi PFE

**Last updated:** 2026-12-07  
**Current phase:** Phase 0 complete and pushed. Phase 1 (requirements and documentation) complete, awaiting user confirmation. Phase 2 not started.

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

## Verified implementation status
No application feature has been implemented. There is no Django project, `manage.py`, app code, migration, or project database. Only documentation and repository safety work exists so far.

## Immediate next steps
1. Phase 1: confirm the approved scope from `PROJECT_MASTER_SPEC.md` and list unresolved decisions without inventing answers.
2. Present Phase 1 results to the user and wait for confirmation.
3. Phase 2: document Django project structure, apps, PostgreSQL schema, relationships, constraints, permissions matrix, and server-side branch isolation — documentation only, no code.
4. Present Phase 2 architecture for review. Do not start Phase 3 Django foundation until Phase 1 and Phase 2 are reviewed.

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
