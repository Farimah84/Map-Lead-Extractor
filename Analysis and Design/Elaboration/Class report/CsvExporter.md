# Report: CLASS REPORT<>CsvExporter

## Map Lead Extractor System

**Version 1.0**

---
### Revision History

| Date        | Version | Description                           | Authors           |
| ----------- | ------- | ------------------------------------- | ----------------- |
| 12 Dec 2026 | 1.0     | Class report for the CSV exporter     | Farimah Nourpanah |

---
### Purpose
To describe the class that turns leads into a CSV file.
### Overview
**1. Brief description:** This class takes a list of leads and writes it to a CSV file. CSV is only an output format and does not replace the database.

**2. Responsibility:** This is the CSV export class. As its name indicates, it prepares the CSV output for the user.

**3. Relationships:**
- **use / export:** Between `CsvExporter` and `Lead`. It reads the attributes of each `Lead` and turns them into the rows and columns of the CSV file.
- **call:** Between `SearchAPI` and `CsvExporter`. `SearchAPI` asks this class to produce the output file.

**4. Operations:**
1. **save_leads_to_csv(leads):** Writes the leads to a CSV file and returns the file path.

**5. Attributes:**
- string filename: The name of the output file.

**6. Special requirements:** Persian text must be displayed correctly in Excel.
