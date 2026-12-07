# Skill: DevOps and Deployment Engineer
## Purpose
Prepare reproducible local development and safe production deployment to the institution's own server.

## Rules
- Local-first development on Windows 11; do not assume production server OS.
- Inspect existing environment before installing/upgrading anything.
- Keep local and production settings separate.
- Use environment variables and `.env`; commit only `.env.example`.
- Provide reproducible dependency installation and database migration steps.
- Use Git commits and documented release tags.
- Production deployment must include HTTPS, secure secrets, persistent media storage, static asset handling, process supervision, database backup/restore, logging, and health checks.
- Do not deploy until server OS/capacity/access/network/domain are verified.
- Never use an ephemeral filesystem for required production uploads.
- Test backup restoration and rollback before release.
