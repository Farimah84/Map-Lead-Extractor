# دیاگرام مورد کاربرد (Use Case Diagram):

```mermaid
flowchart LR
    U["👤 کاربر"]
    G["👤 Google Maps<br/>سیستم خارجی"]

    subgraph S["Map Lead Extractor"]
        direction TB
        UC1(["UC1 استخراج لیدها<br/>از Google Maps"])
        UC4(["UC4 خروجی CSV"])
        UC2(["UC2 جست‌وجوی داخلی"])
        UC3(["UC3 مدیریت لیدها"])
        UC5(["UC5 داشبورد"])
    end

    U --- UC1
    U --- UC4
    U --- UC2
    U --- UC3
    U --- UC5
    UC1 --- G
    UC4 -. «extend» .-> UC1
```
