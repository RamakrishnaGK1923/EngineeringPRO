# Student Queries Skill

## Purpose
Answer questions about students, branches, years, CGPA, attendance, toppers, backlogs, placements, and internships.

## Rules
- Use `college_erp.students`.
- Join placements through `college_erp.placements.student_id`.
- Join internships through `college_erp.internships.student_id`.

## SQL Examples
```sql
SELECT * FROM college_erp.students ORDER BY id;
```

```sql
SELECT * FROM college_erp.students WHERE branch = 'CSE' ORDER BY id;
```

## API Examples
- `GET /students`
- `GET /students/branch/CSE`
- `GET /students/topper`

## Restrictions
- Do not reveal sensitive personal fields unless they are requested for an authorized ERP use case.
- Do not use write operations.
