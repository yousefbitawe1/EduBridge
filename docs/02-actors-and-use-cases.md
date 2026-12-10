# Actors and use cases

| Actor | Type | Description |
|---|---|---|
| Student | Primary | The primary user who interacts with the hybrid learning environment to access course materials, recorded lectures, and class videos. They are responsible for completing assignments, quizzes, and online examinations, as well as receiving academic notifications. |
| Teacher | Primary | Responsible for managing academic content by uploading learning materials and lectures. They handle essential processes such as attendance tracking, exam management, grade recording, and providing feedback on student performance. |
| Parent | Primary | Acts as a key stakeholder who monitors the student's academic progress and attendance through the platform. They utilize communication features like announcements and messaging to stay informed about school activities. |
| Admin | Primary | Oversees the entire integrated platform to ensure a secure and organized environment. They manage the high-level school administration tasks and coordinate between different departments. |
| Transport Department | Secondary | Coordinates school logistics related to student transportation, ensuring that bus schedules and routes are integrated with the student's administrative records. |
| Accounting Office | Secondary | Manages the financial aspects of the school, including student fees and administrative costs, within the unified digital environment. |
| IT Support | Secondary | Ensures the technical continuity of the EduBridge platform, maintaining the servers, security, and accessibility of educational resources for all users. |
| Registration Officer | Secondary | Handles the administrative process of student registration and ensures that student data is correctly entered into the centralized system. |

## Context

```mermaid
flowchart LR
  S((EduBridge))
  A0["Student"] --- S
  A1["Teacher"] --- S
  A2["Parent"] --- S
  A3["Admin"] --- S
  A4["Transport Department"] --- S
  A5["Accounting Office"] --- S
  A6["IT Support"] --- S
  A7["Registration Officer"] --- S
```

## Student

- **Login** Access the secure platform using unique credentials to enter the hybrid learning environment.
- **View Grades** Check academic performance and recorded grades for various subjects and assessments.
- **Upload Assignments** Submit digital homework and projects directly to the system for teacher evaluation.
- **Watch Lectures** Access recorded sessions and class videos to review lessons at any time or location.
- **Send Inquiries** Use messaging features to ask teachers questions and clarify academic materials.

## Teacher

- **Login** Securely access the teacher's dashboard to manage courses and student data.
- **Upload Study Materials** Post documents, presentations, and educational resources for students to access.
- **Input Grades** Record and manage student marks for exams, quizzes, and assignments.
- **Create Exams** Design and organize online examinations and quizzes within the digital platform.
- **Communicate with Students** Use the system's collaboration tools to provide feedback and answer student messages.

## Admin

- **Login** Enter the system with high-level privileges to oversee all administrative activities.
- **Manage Course Schedules** Create and update the timetables for classes and examinations.
- **Add or Delete Students** Manage the student database by registering new enrollments or removing records.
- **Generate Reports** Produce comprehensive data summaries regarding school performance and attendance.
- **Data Management** Maintain the integrity and organization of the school's digital information environment.

## Parent

- **Login** Access a dedicated portal to monitor their children's educational status.
- **View Student Progress** Track the academic standing and performance of their children through grades and feedback.
- **Communicate with Teachers** Exchange messages with staff to stay informed about the student's needs.
- **Monitor Attendance** View real-time records of their children's presence or absence from classes.
- **Receive Notifications** Get automated alerts regarding school announcements, exams, and important updates.

## Accounting Office

- **Login** Access the financial module of the integrated platform using secure credentials.
- **Manage Tuition Fees** Track and update the payment status of student tuition and school services.
- **Issue Invoices** Generate digital receipts and financial statements for parents and students.
- **Financial Reporting** Produce comprehensive reports on the school's income and administrative expenses.

## Registration Officer

- **Login** Enter the administrative portal to manage student enrollment data.
- **Process Student Admissions** Handle new student applications and verify their registration documents.
- **Assign Classes** Distribute registered students into their respective grade levels and classroom sections.
- **Update Records** Maintain and modify the personal and academic history of all students in the database.

## IT Support

- **Login** Access the system with technical privileges to monitor platform stability.
- **System Maintenance** Perform regular updates and backups to ensure the continuity of the digital environment.
- **Technical Troubleshooting** Provide assistance to teachers and students facing issues with online tools or lectures.
- **Manage Security** Oversee user permissions and data protection to keep the platform secure and organized.

## Transport Department

- **Login** Access the logistics module to manage school bus operations.
- **Manage Bus Routes** Organize and update the paths and schedules for student transportation.
- **Track Student Ridership** Maintain records of students using school transport services for daily attendance.
- **Send Transport Alerts** Notify parents and students about bus timings or any delays in the service.

## Use case diagrams

![Use case diagram 1](../assets/usecase-1.png)

![Use case diagram 2](../assets/usecase-2.png)

![Use case diagram 3](../assets/usecase-3.png)

![Use case diagram 4](../assets/usecase-4.png)
