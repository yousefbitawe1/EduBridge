# Data model (prototype scope)

Tables used by the code in [`src`](../src/edubridge.py). It covers login and grades only. For simplicity, a grade is stored per student and assessment title.

```mermaid
erDiagram
  users ||--o{ courses : teaches
  users ||--o{ enrollments : "enrolls (student)"
  courses ||--o{ enrollments : has
  enrollments ||--o{ grades : receives
  users ||--o{ guardianships : "parent or child"
  users { int id PK
    string username UK
    string role
    blob salt
    blob password_hash }
  courses { int id PK
    string name
    int teacher_id FK }
  enrollments { int student_id PK, FK
    int course_id PK, FK }
  grades { int student_id PK, FK
    int course_id PK, FK
    string title PK
    real score }
  guardianships { int parent_id PK, FK
    int student_id PK, FK }
```
