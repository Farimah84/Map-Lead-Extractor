# دیاگرام حالت (State Diagram):
این دیاگرام چرخه حیات **یک رکورد/درخواست استخراج لید (`Lead` / Extraction Job) را از مرحله خام تا ذخیره یا حذف** نشان می‌دهد.


```mermaid
stateDiagram-v2
    [*] --> RawExtracted : parse_details()

    RawExtracted --> Validated : validate() == true
    RawExtracted --> Rejected : validate() == false

    Validated --> Deduplicated : deduplicate() unique
    Validated --> DuplicateDiscarded : deduplicate() duplicate

    Deduplicated --> Persisted : save_leads() success
    Persisted --> ArchivedOrDeleted : delete_lead(id)

    Rejected --> [*]
    DuplicateDiscarded --> [*]
    ArchivedOrDeleted --> [*]
    Persisted --> [*]
```
