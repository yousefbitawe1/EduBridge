# Class diagram

Domain model derived from the actors and use cases. Login, shared by all actors, lives in `User`.

```mermaid
classDiagram
  direction LR
  class User { <<abstract>> +int id; +String username; -String passwordHash; +login(password) bool }
  User <|-- Student
  User <|-- Teacher
  User <|-- Parent
  User <|-- Admin
  User <|-- AccountingOfficer
  User <|-- RegistrationOfficer
  User <|-- ITSupport
  User <|-- TransportStaff
  Parent "1..*" -- "1..*" Student : monitors
  Teacher "1" -- "0..*" Course : teaches
  Student "1" -- "0..*" Enrollment
  Course "1" -- "0..*" Enrollment
  Course "1" *-- "0..*" Material
  Course "1" *-- "0..*" Assessment
  Course "1" *-- "0..*" ScheduleSlot
  Assessment "1" -- "0..*" Submission
  Student "1" -- "0..*" Submission
  Submission "1" -- "0..1" Grade
  Enrollment "1" *-- "0..*" Attendance
  Student "1" -- "0..*" Invoice
  BusRoute "0..1" -- "0..*" Student : carries
  User "1" -- "0..*" Message : sends
  User "1" -- "0..*" Message : receives
```

## Design decisions
- **Inheritance:** every actor is a `User`, so authentication is defined once.
- **Association class:** `Enrollment` resolves the many-to-many link between students and courses.
- **Composition:** materials, assessments and schedule slots cannot exist without their course.
- An exam, quiz or assignment is an `Assessment`; a student's attempt is a `Submission`.
