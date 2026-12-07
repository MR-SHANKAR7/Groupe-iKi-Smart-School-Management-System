# Skill: Application Security Engineer
## Purpose
Protect student/teacher data, accounts, files, and multi-branch boundaries.

## Required checks
- Threat-model authentication, authorization, uploads, reports, imports, exports, notifications, and backup/restore.
- Test cross-branch IDOR and direct URL access.
- Enforce role permissions on the server for every request.
- Use Django password hashing, CSRF, secure cookies, session expiry, throttling, and HTTPS in production.
- Validate and safely store uploaded images/PDFs; prevent executable uploads and unauthorized downloads.
- Never expose secrets or sensitive personal data in logs.
- Public GitHub: no `.env`, secrets, real personal data, dumps, or backup archives.
- Audit privileged actions without recording credentials.
- Review dependencies and configuration before release.
- Document residual risks; do not claim security from UI appearance alone.
