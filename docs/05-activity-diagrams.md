# Activity diagrams

## Student

```mermaid
flowchart TD
  S([Start]) --> L["Student logs into the system"]
  L --> V{Credentials valid?}
  V -- No --> E[Show error message] --> L
  V -- Yes --> H["Open Dashboard"]
  H --> C{Select an action}
  C -- View Grades --> N0_0["Display Grades"]
  N0_0 --> M{Another action?}
  C -- Upload Assignment --> N1_0["Select File"]
  N1_0 --> N1_1["Submit Assignment"]
  N1_1 --> N1_2["Show Confirmation"]
  N1_2 --> M{Another action?}
  C -- Watch Lectures --> N2_0["Select Lecture"]
  N2_0 --> N2_1["Play Video"]
  N2_1 --> M{Another action?}
  C -- Send Inquiry --> N3_0["Write Message"]
  N3_0 --> N3_1["Send to Teacher"]
  N3_1 --> M{Another action?}
  M -- Yes --> C
  M -- No --> O([Logout])
```

## Teacher

```mermaid
flowchart TD
  S([Start]) --> L["Teacher enters credentials"]
  L --> V{Credentials valid?}
  V -- No --> E[Show error message] --> L
  V -- Yes --> H["Open Teacher Dashboard"]
  H --> C{Select an action}
  C -- Upload Study Materials --> N0_0["Select File"]
  N0_0 --> N0_1["Upload Materials"]
  N0_1 --> N0_2["Show Confirmation"]
  N0_2 --> M{Another action?}
  C -- Input Grades --> N1_0["Select Student and Assignment"]
  N1_0 --> N1_1["Enter Grades"]
  N1_1 --> N1_2["Save Grades"]
  N1_2 --> M{Another action?}
  C -- Create Exams --> N2_0["Design Exam"]
  N2_0 --> N2_1["Add Questions"]
  N2_1 --> N2_2["Publish Exam"]
  N2_2 --> M{Another action?}
  C -- Communicate with Students --> N3_0["Select Student"]
  N3_0 --> N3_1["Write Message"]
  N3_1 --> N3_2["Send Message"]
  N3_2 --> M{Another action?}
  M -- Yes --> C
  M -- No --> O([Logout])
```

## Admin

```mermaid
flowchart TD
  S([Start]) --> L["Admin enters credentials"]
  L --> V{Credentials valid?}
  V -- No --> E[Show error message] --> L
  V -- Yes --> H["Open Admin Dashboard"]
  H --> C{Select an action}
  C -- Manage Course Schedules --> N0_0["Create or Update Class Timetables"]
  N0_0 --> N0_1["Create or Update Exam Schedules"]
  N0_1 --> N0_2["Show Confirmation"]
  N0_2 --> M{Another action?}
  C -- Add or Delete Students --> N1_0["Select Student"]
  N1_0 --> N1_1["Add New Student or Delete Existing"]
  N1_1 --> N1_2["Update Database"]
  N1_2 --> M{Another action?}
  C -- Generate Reports --> N2_0["Select Report Type"]
  N2_0 --> N2_1["Generate Report"]
  N2_1 --> N2_2["View or Export Report"]
  N2_2 --> M{Another action?}
  C -- Data Management --> N3_0["Verify Data Integrity"]
  N3_0 --> N3_1["Organize Digital Records"]
  N3_1 --> N3_2["Update System"]
  N3_2 --> M{Another action?}
  M -- Yes --> C
  M -- No --> O([Logout])
```

## Parent

```mermaid
flowchart TD
  S([Start]) --> L["Parent enters credentials"]
  L --> V{Credentials valid?}
  V -- No --> E[Show error message] --> L
  V -- Yes --> H["Open Parent Portal"]
  H --> C{Select an action}
  C -- View Student Progress --> N0_0["Select Child"]
  N0_0 --> N0_1["View Grades and Feedback"]
  N0_1 --> M{Another action?}
  C -- Communicate with Teachers --> N1_0["Select Teacher"]
  N1_0 --> N1_1["Write Message"]
  N1_1 --> N1_2["Send Message"]
  N1_2 --> M{Another action?}
  C -- Monitor Attendance --> N2_0["Select Child"]
  N2_0 --> N2_1["View Attendance Records"]
  N2_1 --> M{Another action?}
  C -- Receive Notifications --> N3_0["Check School Alerts"]
  N3_0 --> N3_1["Read Important Updates"]
  N3_1 --> M{Another action?}
  M -- Yes --> C
  M -- No --> O([Logout])
```

## Accounting Office

```mermaid
flowchart TD
  S([Start]) --> L["Accounting Officer enters credentials"]
  L --> V{Credentials valid?}
  V -- No --> E[Show error message] --> L
  V -- Yes --> H["Open Accounting Dashboard"]
  H --> C{Select an action}
  C -- Manage Tuition Fees --> N0_0["View Student Fee Status"]
  N0_0 --> N0_1["Update Payments"]
  N0_1 --> N0_2["Confirm Changes"]
  N0_2 --> M{Another action?}
  C -- Issue Invoices --> N1_0["Select Student or Parent"]
  N1_0 --> N1_1["Generate Invoice"]
  N1_1 --> N1_2["Send or Print Invoice"]
  N1_2 --> M{Another action?}
  C -- Financial Reporting --> N2_0["Select Report Type"]
  N2_0 --> N2_1["Generate Financial Report"]
  N2_1 --> N2_2["View or Export Report"]
  N2_2 --> M{Another action?}
  M -- Yes --> C
  M -- No --> O([Logout])
```
