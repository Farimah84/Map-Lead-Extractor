# دیاگرام فعالیت (Activity Diagram):
این دیاگرام روند کاری و تصمیم‌گیری‌های سیستم از لحظه ثبت درخواست جستجو تا ذخیره‌سازی یا دریافت خروجی را نمایش می‌دهد.


```mermaid
flowchart TD
    Start([Start]) --> Input[Enter Search Parameters: query, location, max_results]
    Input --> ValidateParams{validate_params?}
    ValidateParams -- No --> ErrorMsg[Display Parameter Error] --> Input
    ValidateParams -- Yes --> Scrape[MapScraper.search & smart_scroll]
    Scrape --> Parse[parse_details into raw records]
    Parse --> LoopStart[Process Each Raw Lead]
    LoopStart --> ValidLead{LeadProcessor.validate?}
    ValidLead -- No --> Discard[Discard Invalid Record]
    ValidLead -- Yes --> Dedup[LeadProcessor.deduplicate]
    Discard --> MoreLeads{More raw records?}
    Dedup --> MoreLeads
    MoreLeads -- Yes --> LoopStart
    MoreLeads -- No --> SaveDB[LeadRepository.save_leads]
    SaveDB --> Dashboard[Update Dashboard & Statistics]
    Dashboard --> WantExport{Export to CSV?}
    WantExport -- No --> End([End])
    WantExport -- Yes --> FilterDB[LeadRepository.search_db with filters]
    FilterDB --> GenCSV[CSVExporter.export to BytesIO]
    GenCSV --> Download[Download CSV File] --> End
```
