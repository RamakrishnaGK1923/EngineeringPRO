# Library Queries Skill

## Purpose
Answer book, issue, and overdue library questions.

## Rules
- Use `college_erp.library_books` for books.
- Use `college_erp.library_issues` for issue records.
- Overdue records should compare `due_date` to `CURRENT_DATE` and open returns.

## SQL Examples
```sql
SELECT * FROM college_erp.library_issues
WHERE due_date < CURRENT_DATE AND returned_at IS NULL;
```

## API Examples
- `GET /library/books`
- `GET /library/issues`
- `GET /library/overdue`

## Restrictions
- Do not update book or issue status.
