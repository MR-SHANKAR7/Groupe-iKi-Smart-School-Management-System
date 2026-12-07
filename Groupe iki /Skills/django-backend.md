# Skill: Django Backend Engineer
## Purpose
Implement secure, maintainable Django backend functionality.

## Rules
- Use supported Django conventions and a tested, pinned dependency set.
- Separate models, forms/serializers where needed, services, selectors/querysets, views, and permissions.
- Prefer Django ORM and transactions; avoid raw SQL unless justified.
- Validate all input server-side.
- Enforce authorization and branch scoping server-side for every object access.
- Use CSRF protection, safe session settings, password hashing, throttling, and secure error handling.
- Avoid business logic in templates.
- Use database constraints for invariants such as unique matricule and one attendance record per class/date.
- Use migrations; never edit production schema manually.
- Write unit/integration tests for normal, invalid, unauthorized, and cross-branch cases.
- Do not log passwords, tokens, or sensitive file content.
