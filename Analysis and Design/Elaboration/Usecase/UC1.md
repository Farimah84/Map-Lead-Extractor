# Use Case Specification: Extract Leads from Google Maps

## Map Lead Extractor System — UC1

**Version 1.0**

---
### Revision History

| Date        | Version | Description                                   | Authors           |
| ----------- | ------- | --------------------------------------------- | ----------------- |
| 30 Nov 2026 | 1.0     | Use case specification for extracting leads   | Farimah Nourpanah |

---
### 1- Use Case Name

Extract Leads from Google Maps

#### 1.1- Brief Description

Describes how businesses are searched on Google Maps by category and location, and how valid, duplicate-free leads are delivered to the user. Actors: the user and Google Maps.

### 2- Flow of Events

This use case begins when the user submits a search request.

#### 1.2- Basic Flow

1. The user enters the category, latitude, longitude, and radius.
2. The system checks the request.
3. The system searches Google Maps and scrolls through the results.
4. For each result, the system reads the name, address, phone number, and website.
5. The system discards invalid and duplicate leads.
6. The system saves the leads in the database.
7. The system displays the list of leads to the user, and the use case ends.

#### 2.2- Alternative Flows

1. **Invalid request:** If the request is incomplete or wrong, the system notifies the user with a message, and the user can enter a new request.
2. **No results found:** The system displays an empty list.
3. **Google Maps or network error:** Extraction stops, and the system reports the error to the user.
4. **Database error:** The leads are not saved, and the system reports the error to the user.

### 3- Special Requirements

None.

### 4- Preconditions

The system is running and the internet connection is available.

### 5- Postconditions

Valid, duplicate-free leads have been saved and displayed to the user.

### 6- Extension Points

Obtaining a CSV export (UC4) after extraction finishes.
