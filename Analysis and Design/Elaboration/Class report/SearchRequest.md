# Report: CLASS REPORT<>SearchRequest

## Map Lead Extractor System

**Version 1.0**

---
### Revision History

| Date        | Version | Description                          | Authors           |
| ----------- | ------- | ------------------------------------ | ----------------- |
| 12 Dec 2026 | 1.0     | Class report for the search request  | Farimah Nourpanah |

---
### Purpose
To describe the class that holds the user's search request.
### Overview

**1. Brief description:** This class takes the user's input and checks that it is correct.

**2. Responsibility:** This is the search request class. As its name indicates, it holds the category and location the user wants to search.

**3. Relationships:**
- **receives:** Between this class and `SearchAPI`. `SearchAPI` receives the user's request as an object of this class.
- **use:** Between this class and `Scraper`. `Scraper` gets the search category and location from it.

**4. Operations:** This class has no operations.

**5. Attributes:**

- string category: The business category.
- float latitude: The latitude of the search center.
- float longitude: The longitude of the search center.
- integer radius: The search radius.

**6. Special requirements:** None.
