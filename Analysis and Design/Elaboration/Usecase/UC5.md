# Use Case Specification: View Dashboard

## Map Lead Extractor System — UC5

**Version 1.0**

---
### Revision History

| Date        | Version | Description                                   | Authors           |
| ----------- | ------- | --------------------------------------------- | ----------------- |
| 24 Nov 2026 | 1.0     | Use case specification for the dashboard      | Farimah Nourpanah |

---
### 1- Use Case Name

View Dashboard

#### 1.1- Brief Description

Describes the display of simple statistics about the saved leads. Actor: the user.

### 2- Flow of Events

This use case begins when the user opens the dashboard page.

#### 1.2- Basic Flow

1. The system reads the total number of leads and the number of leads added today from the database.
2. The system displays the statistics, and the use case ends.

#### 2.2- Alternative Flows

1. **The database is empty:** The system displays zero.
2. **Database error:** The system reports the error to the user.

### 3- Special Requirements

None.

### 4- Preconditions

The system is running.

### 5- Postconditions

The statistics have been shown.

### 6- Extension Points

None.
