# Business Lead Extraction and Management System (Map Lead Extractor)

## Vision

**Version 1.0**

### Revision History

| Date        | Version | Description                | Author            |
| ----------- | ------- | -------------------------- | ----------------- |
| 23 Nov 2026 | 1.0     | First version of the vision document | Farimah Nourpanah |

### Table of Contents

1. Introduction: purpose, scope, definitions, references, summary
2. Positioning: business opportunity, problem statement, product position
3. Users and stakeholders
4. Product overview
5. Product features
6. Constraints
7. Quality ranges
8. Priorities
9. Other product requirements
10. Documentation

## 1. Introduction

### 1.1 Purpose

The purpose of this document is to describe the vision for Map Lead Extractor, a web application that searches Google Maps by business category and location, extracts the name, address, phone number, and website of each business, and keeps the results in a database. The system is being built because collecting this information from Google Maps manually is slow and error-prone, and the collected results cannot be searched later.

### 1.2 Scope

This document applies to users who need a list of businesses of a certain category in a certain area. Contacting the leads and using data sources other than Google Maps are outside the scope of this system.

### 1.3 Definitions

See the Glossary.

### 1.4 References

The Glossary and the Requirements Specification of this project.

### 1.5 Summary

The document starts with the situation and the problem, then goes on to the users, their needs, and the features of the product.

## 2. Positioning

### 2.1 Business Opportunity

Businesses and individuals looking for potential customers need a list of businesses of one category (for example restaurants or beauty salons) in one area. The information is on Google Maps, but there is no ready-made list. This system automates collecting it.

### 2.2 Problem Statement

| Problem                                      | Result                                   |
| -------------------------------------------- | ---------------------------------------- |
| Manually copying results from Google Maps     | Slow work and a likelihood of errors       |
| Duplicate or incomplete results              | An unreliable list                       |
| Previous results are not saved                | Google Maps has to be searched again     |

### 2.3 Product Position

For anyone who needs a list of businesses of a given category, Map Lead Extractor collects that list automatically and keeps it. Unlike the manual approach, the results are valid and free of duplicates, and earlier results can be searched without returning to Google Maps. No special skill is required to use it.

## 3. Users and Stakeholders

### 3.1 Market Demographics

No market research was done for this project.

### 3.2 Stakeholder Summary

| Name                   | Description                             | Responsibility                                     |
| ---------------------- | --------------------------------------- | -------------------------------------------------- |
| Google Maps            | External system, the source of the data | Displaying business information                       |
| Instructor / Evaluator | The academic stakeholder of the project | Evaluating the analysis and design of the system   |

### 3.3 User Summary

| Name | Description                    | Responsibility                                                  |
| ---- | ------------------------------ | --------------------------------------------------------------- |
| User | The only type of user          | Submitting search requests, viewing the results, and exporting them |

### 3.4 User Environment

Users work with the system in a web browser. The system runs on a personal computer and needs an internet connection for extraction.

### 3.5 Stakeholder Profiles

**Google Maps**

| Item           | Description                                           |
| -------------- | ----------------------------------------------------- |
| Description    | A map service that shows information about businesses |
| Type           | External system                                       |
| Responsibility | Displaying the results and details of businesses         |
| Notes          | No issues for discussion                                    |

### 3.6 User Profile

**User**

| Item             | Description                                                          |
| ---------------- | -------------------------------------------------------------------- |
| Description      | Any person who needs a list of businesses                                |
| Type             | Non-technical user; only needs to be familiar with the category and the location |
| Responsibility   | Submitting the search request and using the results                  |
| Success criteria | Obtaining a valid, duplicate-free list in a short time              |
| Notes            | No issues for discussion                                                   |

### 3.7 User Needs

| Need                                          | Priority | Proposed Solution                     |
| --------------------------------------------- | -------- | ------------------------------------- |
| Extract businesses by category and location   | High     | Automatic search on Google Maps       |
| Remove invalid and duplicate leads            | High     | Validation and deduplication          |
| Retain previous results and search them          | High     | A database, with search on top of it  |
| Export the data for use in other tools        | High     | CSV file                              |
| See the overall state of the leads            | Low      | A simple dashboard                    |

### 3.8 Alternative Solutions

Manual data collection and ready-made tools were examined. Manual collection is slow and error-prone, and ready-made tools make the user dependent on another service. Therefore, automatic extraction from Google Maps was chosen.

## 4. Product Overview

### 4.1 Product Perspective

The system operates independently. The user sends a request through the web interface, the system extracts leads from Google Maps and stores them in the database, and the CSV is built from the stored leads.
Chosen DBMS: PostgreSQL

### 4.2 Summary of Capabilities

| Benefit to the User                          | Feature                         |
| -------------------------------------------- | ------------------------------- |
| A list of businesses without manual work     | Extraction from Google Maps     |
| A clean list                                 | Validation and deduplication    |
| Previous results are retained and quickly accessible  | Storage and internal search     |
| Use in other tools                           | CSV export                      |
| An overview of the leads' status                     | Lead management and dashboard   |

### 4.3 Assumptions and Dependencies

It is assumed that the system runs on a personal computer with the Google Chrome browser, that the internet connection is available, and that the layout of the Google Maps page does not change suddenly.

### 4.4 Costs and Pricing

The cost of the system is negligible, because no team is involved and all of its tools are free.

### 4.5 Licensing and Installation

The system has no login or access permissions. It is installed on the user's own computer.

## 5. Product Features

### 5.1 Lead Extraction

The user enters a category and a location to start extracting businesses from Google Maps, and the system reads the name, address, phone number, and website of each one. Invalid and duplicate leads are discarded.

### 5.2 Storage and Search

Leads are kept in the database. The user can search and filter them, look at their details, and delete them.

### 5.3 CSV Export

The user can download the leads as a CSV file. CSV is only an output format, not a replacement for the database.

## 6. Constraints

- Extraction depends on how the Google Maps page is built.
- For now, the search radius is not applied as an exact distance filter.
- Extraction is time-consuming because the system must wait for pages to load.

## 7. Quality Ranges

Availability: The system is available whenever it is running.

Usability: The system is easy to use.

## 8. Priorities

- Extraction, validation, and deduplication
- Storage and search
- CSV export
- Lead management and dashboard

## 9. Other Product Requirements

### 9.1 Applicable Standards

The system is used as a web application in a browser.

### 9.2 System Requirements

The system can run on an ordinary personal computer with the Google Chrome browser and an internet connection.

### 9.3 Performance Requirements

Searching the stored leads must be faster than running a new extraction.

### 9.4 Environmental Requirements

A stable internet connection is required during extraction.

## 10. Documentation

### 10.1 User Manual

A short guide to using the system: searching, results, and CSV export.

### 10.2 Online Help

The system is simple, and the explanations on the forms are sufficient.

### 10.3 Installation and Configuration Guide

A README file will be prepared to explain how to install and run the system.

### 10.4 Labeling and Packaging

There is nothing specific in this section.
