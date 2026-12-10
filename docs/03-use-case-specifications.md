# Use case specifications

## Student Login

**Summary:** Allows a student to securely log in to the system and access all educational services.  
**Actors:** Student, System, Database

### Preconditions

- Student must be registered in the system.
- Valid username and password are available.
- System and database are operational.

### Main Success Scenario

1. Student navigates to the login page.
2. Student enters username and password.
3. System sends credentials to the database for validation.
4. Database verifies the credentials.
5. System receives confirmation of valid credentials.
6. System grants access to the student dashboard.

### Alternative Sequences

- **A1:** Student enters incorrect username or password → system displays error → student retries login.
- **A2:** Student forgets password → system redirects to password recovery process.
- **A3:** Student cancels login → process ends.

### Error Sequences

- **E1:** Database connection failure → system shows "Service unavailable".
- **E2:** System timeout → login request fails.
- **E3:** System crash → process terminated unexpectedly.

### Postconditions

Student is successfully logged in OR access is denied.

## Teacher: Upload Study Materials

**Summary:** Allows a teacher to upload educational materials for student access.  
**Actors:** Teacher, System, Storage

### Preconditions

- Teacher is logged in.
- Storage system is available.

### Main Success Scenario

1. Teacher navigates to upload materials section.
2. Teacher selects file (document, presentation, video).
3. Teacher submits upload request.
4. System validates file format and size.
5. System stores the file in storage.
6. System confirms successful upload.
7. Material becomes accessible to students.

### Alternative Sequences

- **A1:** Unsupported file format → system rejects file → teacher selects another file.
- **A2:** File size exceeds limit → system shows warning → teacher uploads smaller file.
- **A3:** Teacher cancels upload → process ends.

### Error Sequences

- **E1:** Storage unavailable → upload fails.
- **E2:** Network interruption → upload incomplete.
- **E3:** System crash during upload → data lost.

### Postconditions

Material is uploaded and available OR upload fails.

## Parent: Communicate with Teachers

**Summary:** Allows parents to exchange messages with teachers regarding student needs.  
**Actors:** Parent, Teacher, System, Database

### Preconditions

- Parent is logged in.
- Teacher exists in the system.

### Main Success Scenario

1. Parent opens messaging module.
2. Parent selects teacher.
3. Parent writes message.
4. System stores message in database.
5. System delivers message to teacher.
6. Teacher reads and replies.
7. System stores reply and sends it to parent.

### Alternative Sequences

- **A1:** Parent sends empty message → system shows validation error.
- **A2:** Parent cancels message → process ends.
- **A3:** Teacher delays reply → system keeps message pending.

### Error Sequences

- **E1:** Database failure → message not saved.
- **E2:** Message delivery failure → teacher does not receive message.
- **E3:** System unavailable → communication interrupted.

### Postconditions

Message exchange completed OR failed.

## Admin: Manage Course Schedules

**Summary:** Allows admin to create, update, and manage class and exam schedules.  
**Actors:** Admin, System, Database

### Preconditions

- Admin is logged in.
- System is operational.

### Main Success Scenario

1. Admin opens schedule management module.
2. Admin selects create or update timetable.
3. Admin enters schedule details (time, subject, teacher).
4. System validates input data.
5. System saves schedule to database.
6. System confirms successful operation.
7. Updated schedule becomes available to users.

### Alternative Sequences

- **A1:** Missing required data → system requests completion.
- **A2:** Schedule conflict detected → system shows warning → admin modifies data.
- **A3:** Admin cancels operation → process ends.

### Error Sequences

- **E1:** Database connection failure → schedule not saved.
- **E2:** System crash during update → data lost.

### Postconditions

Schedule is updated OR operation fails.

## Accounting Office: Issue Invoices

**Summary:** Allows the accounting office to generate and distribute invoices to students and parents.  
**Actors:** Accounting Office, System, Database, Parent, Student

### Preconditions

- Accounting officer is logged in.
- Student financial data exists.

### Main Success Scenario

1. Officer opens invoice module.
2. Officer enters invoice details (fees, student info).
3. System retrieves student data from database.
4. System validates invoice data.
5. System generates invoice.
6. System stores invoice in database.
7. System sends invoice to student and parent.
8. System confirms successful operation.

### Alternative Sequences

- **A1:** Missing invoice data → system requests completion.
- **A2:** Invalid student ID → system shows error.
- **A3:** Officer cancels process → operation ends.

### Error Sequences

- **E1:** Database failure → invoice not saved.
- **E2:** Network issue → invoice not delivered.
- **E3:** System crash → process interrupted.

### Postconditions

Invoice generated and delivered OR process fails.
