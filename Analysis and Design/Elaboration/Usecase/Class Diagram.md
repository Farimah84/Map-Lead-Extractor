# دیاگرام کلاس (Class Diagram):
```mermaid
classDiagram
    class SearchAPI {
        +search(request)
        +download_csv()
    }
    class SearchRequest {
        +str category
        +float latitude
        +float longitude
        +int radius
    }
    class Scraper {
        +set seen_leads
        +search_google_maps()
        +smart_scroll()
        +extract_lead()
        +validate_lead()
        +create_lead_key()
    }
    class Lead {
        +str name
        +str address
        +str phone
        +str website
    }
    class CsvExporter {
        +str filename
        +save_leads_to_csv(leads)
    }
    class LeadRepository {
        +save_lead(lead)
        +find_leads(filters)
        +get_lead(lead_id)
        +delete_lead(lead_id)
        +count_leads()
    }

    SearchAPI --> Scraper : calls
    SearchAPI --> CsvExporter : calls
    SearchAPI --> LeadRepository : calls
    SearchAPI ..> SearchRequest : receives
    Scraper ..> SearchRequest : uses
    Scraper ..> Lead : creates
    CsvExporter ..> Lead : use / export
    LeadRepository o-- Lead : stores
    LeadRepository ..> CsvExporter : provide
```
