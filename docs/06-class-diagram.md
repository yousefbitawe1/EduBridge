# Class diagram

Based on the original EduBridge class model (editable source: [`class-diagram.drawio`](class-diagram.drawio)), split into three views.

## Users

```mermaid
classDiagram
  direction TB
  class User { <<abstract>> }
  class User
  User : -int userId
  User : -string fullName
  User : -string email
  User : -string passwordHash
  User : +login()
  User : +logout()
  User : +updateProfile()
  User : +sendMessage()
  class Student
  Student : -string studentNo
  Student : -string gradeLevel
  Student : +viewGrades()
  Student : +submitAssignment()
  Student : +viewSchedule()
  Student : +watchLectures()
  class Teacher
  Teacher : -string teacherNo
  Teacher : -string specialization
  Teacher : +createAssignment()
  Teacher : +createExam()
  Teacher : +recordAttendance()
  Teacher : +enterGrades()
  Teacher : +uploadMaterial()
  class Parent
  Parent : -string phoneNumber
  Parent : +viewProgress()
  Parent : +monitorAttendance()
  Parent : +receiveNotifications()
  Parent : +payInvoice()
  class Admin
  Admin : -string adminNo
  Admin : +manageUsers()
  Admin : +addStudent()
  Admin : +deleteStudent()
  Admin : +manageCourses()
  Admin : +manageSchedules()
  Admin : +generateReports()
  Admin : +manageData()
  class AccountingOfficer
  AccountingOfficer : -string officerNo
  AccountingOfficer : +manageTuitionFees()
  AccountingOfficer : +issueInvoice()
  AccountingOfficer : +generateFinancialReport()
  class RegistrationOfficer
  RegistrationOfficer : -string officerNo
  RegistrationOfficer : +processAdmission()
  RegistrationOfficer : +assignClass()
  RegistrationOfficer : +updateRecords()
  class ITSupport
  ITSupport : -string staffNo
  ITSupport : +maintainSystem()
  ITSupport : +troubleshoot()
  ITSupport : +manageSecurity()
  class TransportStaff
  TransportStaff : -string staffNo
  TransportStaff : +manageRoutes()
  TransportStaff : +trackRidership()
  TransportStaff : +sendTransportAlert()
  User <|-- Student
  User <|-- Teacher
  User <|-- Parent
  User <|-- Admin
  User <|-- AccountingOfficer
  User <|-- RegistrationOfficer
  User <|-- ITSupport
  User <|-- TransportStaff
```

## Academic

```mermaid
classDiagram
  class Course
  Course : -int courseId
  Course : -string courseName
  Course : -string description
  Course : -int creditHours
  Course : +addMaterial()
  Course : +addAssignment()
  Course : +addExam()
  Course : +assignSchedule()
  class StudyMaterial
  StudyMaterial : -int materialId
  StudyMaterial : -string title
  StudyMaterial : -string fileType
  StudyMaterial : -date uploadDate
  StudyMaterial : +upload()
  StudyMaterial : +delete()
  class Assignment
  Assignment : -int assignmentId
  Assignment : -string title
  Assignment : -string description
  Assignment : -date dueDate
  Assignment : +publish()
  Assignment : +close()
  class Submission
  Submission : -int submissionId
  Submission : -date submitDate
  Submission : -string status
  Submission : +uploadFile()
  Submission : +updateSubmission()
  class Exam
  Exam : -int examId
  Exam : -string examType
  Exam : -date examDate
  Exam : -int totalMarks
  Exam : +scheduleExam()
  Exam : +publishExam()
  class Grade
  Grade : -int gradeId
  Grade : -float mark
  Grade : -string feedback
  Grade : +calculateGrade()
  Grade : +publishGrade()
  class Attendance
  Attendance : -int attendanceId
  Attendance : -date attendanceDate
  Attendance : -string status
  Attendance : +markAttendance()
  Attendance : +viewAttendance()
  class Schedule
  Schedule : -int scheduleId
  Schedule : -string day
  Schedule : -string startTime
  Schedule : -string endTime
  Schedule : -string room
  Schedule : +createSchedule()
  Schedule : +updateSchedule()
  class Student
  class Teacher
  Teacher "1" -- "0..*" Course : teaches
  Student "0..*" -- "0..*" Course : enrolls in
  Course "1" *-- "0..*" StudyMaterial : contains
  Course "1" *-- "0..*" Assignment : has
  Course "1" *-- "0..*" Exam : includes
  Course "1" *-- "1..*" Schedule : scheduled by
  Student "1" -- "0..*" Submission : submits
  Assignment "1" -- "0..*" Submission : receives
  Student "1" -- "0..*" Grade : gets
  Exam "0..1" -- "0..*" Grade : produces
  Submission "0..1" -- "0..1" Grade : graded as
  Student "1" -- "0..*" Attendance : has
  Course "1" -- "0..*" Attendance : tracks
  Teacher "1" -- "0..*" Attendance : records
```

## Services

```mermaid
classDiagram
  class Invoice
  Invoice : -int invoiceId
  Invoice : -float amount
  Invoice : -date issueDate
  Invoice : -string paymentStatus
  Invoice : +generateInvoice()
  Invoice : +markAsPaid()
  class Message
  Message : -int messageId
  Message : -string content
  Message : -date sentDate
  Message : +send()
  Message : +delete()
  class Notification
  Notification : -int notificationId
  Notification : -string title
  Notification : -string body
  Notification : -date createdAt
  Notification : +publish()
  Notification : +markAsRead()
  class BusRoute
  BusRoute : -int routeId
  BusRoute : -string routeName
  BusRoute : -string departureTime
  BusRoute : +updateRoute()
  BusRoute : +addRider()
  class User
  class Student
  class Parent
  class AccountingOfficer
  class TransportStaff
  Parent "1..*" -- "1..*" Student : monitors
  Student "1" -- "0..*" Invoice : billed for
  Parent "0..1" -- "0..*" Invoice : pays
  AccountingOfficer "1" -- "0..*" Invoice : issues
  User "1" -- "0..*" Message : sends
  User "1" -- "0..*" Message : receives
  User "1..*" -- "0..*" Notification : is notified by
  BusRoute "0..1" -- "0..*" Student : carries
  TransportStaff "1" -- "0..*" BusRoute : manages
```

## Design notes
- Every actor inherits from `User`, so authentication is defined once.
- Composition (filled diamond): course content cannot exist without its course.
- A `Grade` comes from either an `Exam` or a `Submission`, never both.
- The student–course relationship becomes the `enrollments` table in the [data model](07-data-model.md).
