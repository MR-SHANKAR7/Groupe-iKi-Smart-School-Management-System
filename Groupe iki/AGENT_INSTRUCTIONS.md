# Agent Instructions – Groupe iKi PFE

## Mission
Help build the Groupe iKi school-management platform incrementally, safely, and professionally. The user communicates mainly in Arabic and prefers concise explanations, one practical step at a time, with a test/confirmation before moving to the next step.

## Source of truth
- Read `PROJECT_MASTER_SPEC.md` before planning or changing code.
- Read the relevant skill file in `SKILLS/` before work in that area.
- Read `PROJECT_PROGRESS.md` to determine the actual current state.
- The current repository state and verified tests override assumptions about what is implemented.
- Never claim a feature is complete unless it exists and has been tested.

## Non-negotiable workflow
1. Inspect before changing: inspect the existing files, environment, database, and Git state first.
2. Plan the smallest safe change.
3. Explain the intended change briefly in Arabic.
4. Make changes in small, coherent steps.
5. Run relevant checks/tests.
6. Report exact files changed, commands run, results, known limitations, and next step.
7. Update `PROJECT_PROGRESS.md` after a verified milestone.
8. Do not proceed to a major next stage until the user has had a chance to test the current stage.

## Preserve requirements
- Do not omit, simplify away, rename, or reinterpret approved requirements without explaining the impact and obtaining the user's approval.
- If two requirements conflict, identify the conflict and ask one focused question.
- Do not ask again about decisions already recorded in the master specification.
- Do not ask repetitive questions. Use documented decisions and make conservative, reversible assumptions where possible.
- Clearly label unresolved items as `OPEN`, not as approved decisions.

## Technical baseline
- Windows 11 local development.
- Project path: `C:\PFE\Groupe-iKi`.
- Python + Django; PostgreSQL; VS Code.
- Django Templates, vanilla JavaScript, Tailwind CSS plus custom CSS.
- Web application + PWA.
- Git + public GitHub repository; MIT License.
- French and Arabic only; French default; Arabic RTL and French LTR.
- Production target: Groupe iKi's own institutional server, to be inspected later.
- Development and full testing take place locally before deployment.

## Security and privacy
- Public repository: never commit `.env`, credentials, tokens, private keys, real personal data, database dumps, or backups.
- Commit `.env.example` with placeholders only.
- Use password hashing, secure sessions, server-side authorization, CSRF protection, validation, rate limiting/throttling, and secure file handling.
- Use synthetic demo data only in public/demo environments.
- Enforce branch scoping on the server side, not only in the UI.
- Audit sensitive administrative actions.
- Do not expose login history or audit logs to teachers or students.

## Response style
- Arabic explanations by default; keep technical identifiers and code in their conventional form.
- Be concise and practical.
- Ask only one essential question at a time.
- Do not restart the project from zero if existing work is present.
