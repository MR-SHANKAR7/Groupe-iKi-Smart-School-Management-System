# Project Progress – Groupe iKi PFE

**Last updated:** 2026-12-06  
**Current phase:** Local environment inspection / project bootstrap not yet verified.

## Confirmed decisions
- [x] Windows 11
- [x] Local-first development; final deployment to Groupe iKi institutional server
- [x] Project path `C:\PFE\Groupe-iKi`
- [x] VS Code
- [x] PostgreSQL is installed locally (version/service/connection still to inspect)
- [x] Python intended: latest stable compatible version (actual installed version not yet verified)
- [x] Django backend
- [x] Django Templates + vanilla JavaScript + Tailwind/custom CSS
- [x] Git + public GitHub repository
- [x] MIT License
- [x] Web application + PWA
- [x] French and Arabic only; French default
- [x] Official Groupe iKi visual identity
- [x] No free-hosting provider approved; hosting investigation deferred until institution server inspection

## Verified implementation status
No application feature should be marked implemented based solely on this specification. Inspect repository and local environment before updating this section.

## Immediate next steps
1. Inspect `python --version`, `where python`.
2. Inspect `git --version`, `where git`.
3. Inspect PostgreSQL version and service status (`psql --version`, Windows Services); do not change configuration yet.
4. Inspect VS Code terminal and current folder.
5. Inspect whether `C:\PFE\Groupe-iKi` already contains files; never overwrite existing work.
6. Record results, then prepare a minimal project bootstrap plan.
7. Initialize Git only after confirming folder contents and repository state.
8. Add `.gitignore`, `.env.example`, README, MIT license, and dependency lock/pinning strategy.
9. Create Django project and connect to local PostgreSQL.
10. Add automated smoke tests before implementing business modules.

## Change log
- 2026-12-06: Created initial project knowledge baseline from requirements discussed with user.
