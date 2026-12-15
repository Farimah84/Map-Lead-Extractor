# Business Lead Extraction and Management System (Map Lead Extractor)

## Software Requirements Specification

**Version 1.0**

---
### Revision History

| Date        | Version | Description                                     | Author            |
| ----------- | ------- | ----------------------------------------------- | ----------------- |
| 29 Nov 2026 | 1.0     | First version of the requirements specification | Farimah Nourpanah |

---
### Table of Contents

1. Introduction: purpose, scope, definitions and abbreviations, references, overview
2. General description: review of the use case model, assumptions and dependencies
3. Requirements: use case report, supplementary requirements
4. Supporting information
---
## 1. Introduction

### 1.1 Purpose

This document specifies the requirements of Map Lead Extractor, a system that extracts business leads from Google Maps, stores them, and lets the user search them and export them as CSV. It aligns the needs of the stakeholders with the work of the system designers.

### 1.2 Scope

This document applies to the system designers and stakeholders. It covers the functional requirements, the performance requirements, and the system and environmental requirements.

### 1.3 Definitions and Abbreviations

There are no specific definitions in this section; see the Glossary.

### 1.4 References

The Vision document and the Glossary of this project.

### 1.5 Overview

The user provides a category and a location, and the system delivers a list of valid, duplicate-free businesses. Accurate extraction, storage of leads, and fast searching over the stored leads are the fundamental requirements of the system.

---
## 2. General Description

### 2.1 Review of the Use Case Model

The use cases are described in full in their respective specifications.

### 2.2 Assumptions and Dependencies

- The system runs on a personal computer, and the internet works during extraction.
- The structure of the Google Maps page does not change while the system is in use.
- Compliance with the Google Maps terms of use is the user's responsibility.
---
## 3. Requirements

### 3.1 Use Case Report

| ID  | Use Case                       | Actor             |
| --- | ------------------------------ | ----------------- |
| UC1 | Extract leads from Google Maps | User, Google Maps |
| UC2 | Search stored leads            | User              |
| UC3 | View and manage leads          | User              |
| UC4 | Obtain CSV export                 | User              |
| UC5 | View dashboard                 | User              |

The use cases are described in full in their respective specifications.

### 3.2 Supplementary Requirements

Availability: The system is available whenever it is running.

Usability: The system is easy to use.

#### System Capabilities (Functional)

- **Extraction:** The system takes the category, location, and radius from the user, searches Google Maps, and reads the name, address, phone number, and website of each business.
- **Validation and deduplication:** Invalid leads shall be discarded, and each lead shall be kept only once.
- **Storage:** Leads are stored in the database.
- **Search and management:** The user can search and filter the stored leads, view a lead's details, and delete a lead.
- **Export:** The user can download the leads as a CSV file.
- **Dashboard:** The total number of leads is shown.

#### Quality Requirements (Non-Functional)

- **Usability:** A simple interface with a search form, a results table, and a button to download the CSV.
- **Reliability:** Errors shall be reported to the user, and stored leads shall not be lost.
- **Performance:** Searching the stored leads shall be faster than running a new extraction.
- **Additional notes:** The system runs locally and does not require strong security.

#### System Requirements

An ordinary personal computer with Google Chrome and an internet connection. No additional hardware or hiring of staff is required.

#### Environmental Requirements

A stable internet connection during extraction.

---
## 4. Supporting Information

Related documents: the Vision, the Glossary, the use case specifications, and the class reports.
