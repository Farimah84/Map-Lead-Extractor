# نمودار همکاری (Collaboration Diagram):

```mermaid
flowchart LR
    User(["User"])
    Frontend["Frontend"]
    API["FastAPI (api.py)"]
    Scraper["MapScraper"]
    Processor["LeadProcessor"]
    DB[("PostgreSQL")]

    User -- "1: Submit Form" --> Frontend
    Frontend -- "2: POST /search" --> API
    API -- "3: search(req)" --> Scraper
    Scraper -- "4: Smart Scroll\n5: Extract Details" --> Scraper
    Scraper -- "6: raw_leads" --> API
    API -- "7: validate & deduplicate(raw)" --> Processor
    Processor -- "8: clean_leads" --> API
    API -- "9: save_leads(clean_leads)" --> DB
    DB -- "10: saved_records" --> API
    API -- "11: 200 OK (JSON)" --> Frontend
    Frontend -- "12: Show Table" --> User
```

