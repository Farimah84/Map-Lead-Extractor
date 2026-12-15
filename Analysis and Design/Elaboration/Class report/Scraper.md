# Report: CLASS REPORT<>Scraper

## Map Lead Extractor System

**Version 1.0**

---
### Revision History

| Date        | Version | Description                    | Authors           |
| ----------- | ------- | ------------------------------ | ----------------- |
| 12 Dec 2026 | 1.0     | Class report for the Scraper   | Farimah Nourpanah |

---
### Purpose

To describe the class that extracts leads from Google Maps.

### Overview
**1. Brief description:** This class searches Google Maps, scrolls through the results, and returns valid leads with no duplicates.

**2. Responsibility:** This is the scraper class. As its name indicates, it reads business information from Google Maps, validates it, and removes duplicates.

**3. Relationships:**
- **use:** Between this class and `SearchRequest`. It gets the search category and location from it.
- **create:** Between this class and `Lead`. It builds the leads it extracts.
- **request:** Between this class and Google Maps (the external system). It fetches the results and the details of businesses. This link to an external system is not drawn in the internal class diagram.
- **call:** Between `SearchAPI` and this class. `SearchAPI` asks it to run the extraction.

**4. Operations:**
1. **search_google_maps():** Searches Google Maps and returns a list of valid leads with no duplicates.
2. **smart_scroll():** Scrolls the results list until no new result appears.
3. **extract_lead():** Reads the name, address, phone number, and website of a business.
4. **validate_lead():** Checks that the lead has a valid name.
5. **create_lead_key():** Builds the lead key used to detect duplicates.

**5. Attributes:**

- set seen_leads: The keys of the leads that have already been seen.

**6. Special requirements:** Extraction depends on how the Google Maps page is built.
