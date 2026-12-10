# Sequence diagrams

## Student login

```mermaid
sequenceDiagram
  actor S as Student
  participant Y as System
  participant D as Database
  S->>Y: Enter credentials
  Y->>D: Check credentials
  D-->>Y: Return success/failure
  Y-->>S: Show homepage
```

## Upload study materials

```mermaid
sequenceDiagram
  actor T as Teacher
  participant Y as System
  participant D as Database
  actor S as Student
  T->>Y: Upload study material
  Y->>D: Store file
  D-->>Y: Save confirmation
  Y-->>T: Upload success
  Y->>S: Make material available
```

## Manage course schedules

```mermaid
sequenceDiagram
  actor A as Admin
  participant Y as System
  participant D as Database
  actor T as Teacher
  actor S as Student
  A->>Y: Create / update timetable
  Y->>D: Save schedule data
  D-->>Y: Confirmation
  Y-->>A: Operation successful
  Y->>T: Notify updated schedule
  Y->>S: Notify updated schedule
```

## Parent-teacher communication

```mermaid
sequenceDiagram
  actor P as Parent
  participant Y as System
  participant D as Database
  actor T as Teacher
  P->>Y: Send message to teacher
  Y->>D: Store message
  D-->>Y: Confirmation
  Y->>T: Deliver message
  T->>Y: Reply message
  Y->>D: Store reply
  D-->>Y: Confirmation
  Y->>P: Deliver reply
```

## Issue invoices

```mermaid
sequenceDiagram
  actor O as Accounting Office
  participant Y as System
  participant D as Database
  actor P as Parent
  actor S as Student
  O->>Y: Enter invoice details
  Y->>D: Retrieve student data
  D-->>Y: Student data
  Y->>D: Save invoice
  D-->>Y: Confirmation
  Y->>P: Send invoice
  Y->>S: Send invoice
  Y->>O: Invoice generated successfully
```
