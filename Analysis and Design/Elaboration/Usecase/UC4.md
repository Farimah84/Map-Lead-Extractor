# Use Case Specification: Obtain CSV Export

## Map Lead Extractor System — UC4

**Version 1.0**

---
### Revision History

| Date        | Version | Description                                   | Authors           |
| ----------- | ------- | --------------------------------------------- | ----------------- |
| 30 Nov 2026 | 1.0     | Use case specification for obtaining the CSV export     | Farimah Nourpanah |

---
### 1- Use Case Name

Obtain CSV Export

#### 1.1- Brief Description

Describes how the leads are obtained as a CSV file for use in other tools. CSV is only an output format and does not replace the database. Actor: the user.

### 2- Flow of Events

This use case begins when the user asks for the file.

#### 1.2- Basic Flow

1. The user selects the CSV download button.
2. The system reads the leads from the database.
3. The system builds the CSV file and gives it to the user, and the use case ends.

#### 2.2- Alternative Flows

1. **No data to export:** The system notifies the user with a message.
2. **Database error:** The system reports the error to the user.

### 3- Special Requirements

The file must display Persian text correctly.

### 4- Preconditions

At least one lead is saved in the system.

### 5- Postconditions

The CSV file has been obtained.

### 6- Extension Points

This use case extends UC1, and it can also be run after UC2 and UC3.
