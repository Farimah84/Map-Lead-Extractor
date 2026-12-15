# Business Lead Extraction and Management System (Map Lead Extractor)

## Glossary

**Version 1.0**

### Revision History

| **Date**    | **Version** | **Description**          | **Author**        |
| ----------- | ----------- | ------------------------ | ----------------- |
| 12 Dec 2026 | 1.0         | First version of the glossary | Farimah Nourpanah |

### Table of Contents

1. Introduction: purpose, scope, references, overview

2. Definitions: people, system components, and technical terms

## 1. Introduction

### 1.1 Purpose

This glossary defines the key terms of the Map Lead Extractor system so that all project documents use a common terminology.

### 1.2 Scope

It includes the terms that have a specific meaning in this project and introduces the main components of the system.

### 1.3 References

None.

### 1.4 Overview

Section 2 defines the system actors, the system components, and the technical terms used in the project.

## 2. Definitions

### 2.1 People and External Systems

**User:** The person who enters a category and a location, views the leads, and exports them.

**Google Maps:** The external system that the business information comes from.

### 2.2 System Components

**Business:** A commercial place shown on Google Maps, such as a restaurant or an oil-change shop.

**Lead:** The details of one business: its name, address, phone number, and website.

**Category:** The type of business the user is looking for.

**Search Request:** The user's input: a category, a latitude, a longitude, and a radius.

**Latitude & Longitude:** The coordinates of the point at the center of the search.

**Radius:** How far from the center point the user wants to search.

**Database:** Where the leads are stored.

**CSV:** A tabular file used only for exporting leads; it is not a replacement for the database.

### 2.3 Technical Terms

**Scraping / Extraction:** Automatically reading business information from Google Maps.

**Smart Scroll:** Scrolling through the results list until no new results appear.

**Validation:** Verifying that a lead is acceptable. A lead must have a valid name.

**Deduplication:** Removing leads that have already been recorded.

**Lead Key:** A combination of a lead's name, address, and phone number, used to determine whether it is a duplicate.

**Export:** Producing a CSV file from the leads.

**Data Extraction:** Searching Google Maps for businesses and saving the results.

**Internal Search:** Searching the leads that have already been saved, without returning to Google Maps.
