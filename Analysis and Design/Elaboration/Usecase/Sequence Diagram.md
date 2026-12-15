# Sequence Diagram:
This diagram shows the main flow: searching, extraction, processing, storage, and CSV export.

> Messages between the user, the interface, and the system components are shown in the order they are sent, from top to bottom.

```mermaid
sequenceDiagram
    actor User
    participant UI as Web/CLI Interface
    participant Req as SearchRequest
    participant Scraper as MapScraper
    participant Proc as LeadProcessor
    participant Repo as LeadRepository
    participant Exp as CSVExporter

    User->>UI: Enter query, location, max_results
    UI->>Req: new SearchRequest(query, location, max_results)
    UI->>Req: validate_params()
    alt Invalid params
        Req-->>UI: false
        UI-->>User: Show validation error
    else Valid params
        Req-->>UI: true
        UI->>Scraper: search(req)
        Scraper->>Scraper: smart_scroll()
        Scraper->>Scraper: parse_details()
        Scraper-->>UI: raw_leads: list[dict]

        loop For each raw lead
            UI->>Proc: validate(raw)
            Proc-->>UI: is_valid: bool
        end
        UI->>Proc: deduplicate(valid_leads)
        Proc-->>UI: clean_leads: list[Lead]

        UI->>Repo: save_leads(clean_leads)
        Repo-->>UI: saved_count: int
        UI-->>User: Display results & dashboard stats

        opt Export CSV (UC-05)
            User->>UI: Request CSV export
            UI->>Repo: search_db(filters)
            Repo-->>UI: filtered_leads
            UI->>Exp: export(filtered_leads)
            Exp-->>UI: BytesIO CSV stream
            UI-->>User: Download CSV file
        end
    end
```
