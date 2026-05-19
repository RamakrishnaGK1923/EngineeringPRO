# Placement Queries Skill

## Purpose
Answer placement, company, role, and package questions.

## Rules
- Use `college_erp.placements`.
- Join students when branch, year, or CGPA filters are needed.
- Order package queries with `package_lpa DESC NULLS LAST`.

## SQL Examples
```sql
SELECT * FROM college_erp.placements ORDER BY package_lpa DESC NULLS LAST;
```

## API Examples
- `GET /placements`
- `GET /placements/highest-package`
- `GET /placements/company/{company}`

## Restrictions
- Never modify offer or placement records.
