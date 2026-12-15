# Use Case Specification: Search Stored Leads

## Map Lead Extractor System — UC2

**Version 1.0**

---
### Revision History

| Date        | Version | Description                                        | Authors           |
| ----------- | ------- | -------------------------------------------------- | ----------------- |
| 30 Nov 2026 | 1.0     | Use case specification for searching stored leads  | Farimah Nourpanah |

---
### 1- Use Case Name

Search Stored Leads

#### 1.1- Brief Description

Describes how to search and filter leads that have already been saved, without returning to Google Maps. Actor: the user.

### 2- Flow of Events

This use case begins when the user enters a search term or a filter.

#### 1.2- Basic Flow

1. The user enters a search term or a filter.
2. The system reads the matching leads from the database.
3. The system displays the number of results and the list of leads, and the use case ends.

#### 2.2- Alternative Flows

1. **No results found:** The system notifies the user with a message, and the user can change the filter.
2. **Database error:** The system reports the error to the user.

### 3- Special Requirements

None.

### 4- Preconditions

The system is running.

### 5- Postconditions

The search results have been shown.

### 6- Extension Points

View and manage leads (UC3) and obtain a CSV export (UC4).
