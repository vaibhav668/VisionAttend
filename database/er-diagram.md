# ER Diagram Specification

```mermaid
erDiagram
    students ||--o{ faces : "owns"
    students ||--o{ attendance : "logs"
    users ||--o{ audit_logs : "creates"
```
