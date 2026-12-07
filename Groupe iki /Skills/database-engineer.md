# Skill: PostgreSQL Database Engineer
## Purpose
Design and maintain reliable PostgreSQL schema and data integrity.

## Rules
- Produce and review ERD before substantial migrations.
- Use explicit foreign keys, unique constraints, check constraints, indexes, and appropriate deletion policies.
- Preserve historical academic records across student/teacher transfers and year changes.
- Model academic year/period and branch relationships explicitly.
- Avoid destructive cascading deletes for academic history.
- Use transactions for grade approval, publication, attendance correction, promotion, transfer, and restore workflows.
- Optimize queries with select_related/prefetch_related and measured indexes.
- Keep secrets out of SQL dumps and Git.
- Test migrations on a copy of synthetic development data before production.
