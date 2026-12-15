# Use Case Specification: View and Manage Leads

## Map Lead Extractor System — UC3

**Version 1.0**

---
### Revision History

| Date        | Version | Description                                           | Authors           |
| ----------- | ------- | ----------------------------------------------------- | ----------------- |
| 30 Nov 2026 | 1.0     | Use case specification for viewing and managing leads | Farimah Nourpanah |

---
### 1- Use Case Name

View and Manage Leads

#### 1.1- Brief Description

Describes how to view the list of saved leads, view the details of each lead, and delete it. Actor: the user.

### 2- Flow of Events

This use case begins when the user opens the lead management page.

#### 1.2- Basic Flow

1. The system displays the list of saved leads.
2. The user selects a lead.
3. The system displays the details of the lead, and the use case ends.

#### 2.2- Alternative Flows

1. **Delete a lead:** The user chooses delete, and the system deletes the lead after asking for confirmation.
2. **Empty list:** The system notifies the user with a message.
3. **Database error:** The system reports the error to the user.

### 3- Special Requirements

None.

### 4- Preconditions

The system is running.

### 5- Postconditions

The leads have been shown. If a lead was deleted, it has been removed.

### 6- Extension Points

Search and filter (UC2) and obtain a CSV export (UC4).
