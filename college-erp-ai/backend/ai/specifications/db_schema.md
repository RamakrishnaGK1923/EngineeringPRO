# Database Schema Specification

Schema: `college_erp`

Expected tables:

- `college_erp.students`: `student_id`, `first_name`, `last_name`, `branch_id`, `academic_year`, `semester`, `admission_year`, `cgpa`, `attendance_percentage`, `backlog_count`
- `college_erp.branches`: `branch_id`, `branch_code`, `branch_name`, `total_seats`, `hod_name`
- `college_erp.professors`: `professor_id`, `full_name`, `branch_id`, `qualification`, `experience_years`, `designation`, `email`, `phone`
- `college_erp.semester_marks`: `mark_id`, `student_id`, `subject_id`, `semester_id`, `internal_marks`, `external_marks`, `total_marks`, `grade`, `result`
- `college_erp.subjects`: `subject_id`, `subject_code`, `subject_name`, `branch_id`, `semester_number`, `credits`
- `college_erp.placements`: `placement_id`, `student_id`, `company_name`, `role`, `package_lpa`, `placement_status`, `placement_date`
- `college_erp.internships`: `internship_id`, `student_id`, `company_name`, `role`, `stipend_monthly`, `duration_months`, `status`
- `college_erp.library_books`: `book_id`, `title`, `author`, `isbn`, `category`, `copies_available`, `total_copies`
- `college_erp.library_issues`: `issue_id`, `book_id`, `student_id`, `issue_date`, `due_date`, `return_date`, `fine_amount`, `status`

Useful views:

- `college_erp.v_student_profile`
- `college_erp.v_placement_summary`
- `college_erp.v_backlog_summary`
- `college_erp.v_overdue_books`

Use `SET search_path TO college_erp;` or fully qualified names. Prefer fully qualified names.
