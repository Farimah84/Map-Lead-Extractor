# Report: CLASS REPORT<>SearchAPI

## Map Lead Extractor System

**Version 1.0**

---
### Revision History

| Date        | Version | Description                      | Authors           |
| ----------- | ------- | -------------------------------- | ----------------- |
| 12 Dec 2026 | 1.0     | Class report for the Search API  | Farimah Nourpanah |

---
### Purpose

To describe the class that sits between the user and the rest of the system.
### Overview

**1. Brief description:** This class receives the user's request, calls the other classes, and sends the result back to the user.

**2. Responsibility:** This is the search API class. As its name indicates, it connects the web interface to the system.

**3. Relationships:**
- **request:** Between this class and the user. It receives the user's requests. This link to the actor is not drawn in the internal class diagram.
- **receives:** Between this class and `SearchRequest`. It receives the user's request as a `SearchRequest`.
- **call:** Between this class and `Scraper`, `CsvExporter`, and `LeadRepository`. It uses them to run the extraction, store the leads, and produce the export.

**4. Operations:**
1. **search(request):** Takes the search request, runs the extraction, and returns the list of leads.
2. **download_csv():** Gives the user the CSV file of the leads.

**5. Attributes:** None.

**6. Special requirements:** None.
