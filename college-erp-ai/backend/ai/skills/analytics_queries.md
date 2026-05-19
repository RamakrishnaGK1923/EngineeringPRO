# Analytics Queries Skill

## Purpose
Create branch, placement, backlog, CGPA, attendance, package, and performance analytics.

## Rules
- Return chart-ready data with labels and values when possible.
- Use aggregate SQL and aliases that are easy for frontend charts.

## SQL Examples
```sql
SELECT branch AS label, COUNT(*) AS value
FROM college_erp.students
GROUP BY branch
ORDER BY branch;
```

## API Examples
- `GET /analytics/branch-wise-students`
- `GET /analytics/placement-stats`
- `GET /analytics/cgpa-distribution`

## Restrictions
- Analytics must be based on database data only.
