# State Diagram:
This diagram shows the lifecycle of **a lead record / extraction job (`Lead` / Extraction Job), from its raw state until it is stored or deleted**.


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
