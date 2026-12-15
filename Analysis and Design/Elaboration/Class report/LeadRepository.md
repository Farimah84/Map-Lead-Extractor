# Report: CLASS REPORT<>LeadRepository

## Map Lead Extractor System

**Version 1.0**

---
### Revision History

| Date        | Version | Description                                  | Authors           |
| ----------- | ------- | -------------------------------------------- | ----------------- |
| 12 Dec 2026 | 1.0     | Class report for the database layer class    | Farimah Nourpanah |

---
### Purpose

To describe the class that keeps leads in the database.

### Overview
**1. Brief description:** This is the only part of the system that interacts with the database. It saves, searches, deletes, and counts leads.

**2. Responsibility:** This is the database layer class. As its name indicates, it is responsible for the **permanent storage of leads**.

**3. Relationships:**
- **store:** Between this class and `Lead`. It saves and retrieves leads.
- **call:** Between `SearchAPI` and this class. `SearchAPI` asks it to save, search, and manage leads.
- **provide:** Between this class and `CsvExporter`. It supplies the stored leads for the CSV export.

**4. Operations:**
1. **save_lead(lead):** Saves a valid lead and refuses to save a duplicate.
2. **find_leads(filters):** Returns the leads that match a search or filter.
3. **get_lead(lead_id):** Returns the information of one lead.
4. **delete_lead(lead_id):** Deletes one lead.
5. **count_leads():** Returns the number of leads.

**5. Attributes:** None.

**6. Special requirements:** None.
