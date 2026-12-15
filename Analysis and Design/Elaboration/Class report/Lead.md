# Report: CLASS REPORT<>Lead

## Map Lead Extractor System

**Version 1.0**

---
### Revision History

| Date        | Version | Description                 | Authors           |
| ----------- | ------- | --------------------------- | ----------------- |
| 12 Dec 2026 | 1.0     | Class report for the Lead   | Farimah Nourpanah |

---
### Purpose
To describe the class that holds the information of one business.

### Overview
**1. Brief description:** This class represents a business found on Google Maps. It is later stored in the database and included in the CSV export.

**2. Responsibility:** This is the Lead class. As its name indicates, it holds the information of a single business.

**3. Relationships:**
- **create:** Between `Scraper` and `Lead`. `Scraper` builds the `Lead` object from the information it extracts.
- **store:** Between `LeadRepository` and `Lead`. Leads are saved to and loaded from the database.
- **use / export:** Between `CsvExporter` and `Lead`. `CsvExporter` reads the attributes of the `Lead` and turns them into the rows and columns of the CSV file.

**4. Operations:** This class has no operations.

**5. Attributes:**
- string name: The name of the business.
- string address: The address of the business.
- string phone: The phone number of the business.
- string website: The website of the business.

**6. Special requirements:** Two leads with the same name, address, and phone number count as duplicates.
