# Use Case Diagram:

```mermaid
flowchart LR
    U["👤 User"]
    G["👤 Google Maps<br/>External System"]

    subgraph S["Map Lead Extractor"]
        direction TB
        UC1(["UC1 Extract Leads<br/>from Google Maps"])
        UC4(["UC4 CSV Export"])
        UC2(["UC2 Internal Search"])
        UC3(["UC3 Manage Leads"])
        UC5(["UC5 Dashboard"])
    end

    U --- UC1
    U --- UC4
    U --- UC2
    U --- UC3
    U --- UC5
    UC1 --- G
    UC4 -. «extend» .-> UC1
```
