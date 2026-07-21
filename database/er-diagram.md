# ER Diagram Specification

```mermaid
erDiagram
    students ||--o{ student_faces : "has"
    students ||--o{ attendance : "logs"
    
    admins {
        serial id PK
        varchar(100) username
        varchar(150) email
        text password_hash
        varchar(50) role
        timestamp created_at
    }
    
    students {
        serial id PK
        varchar(150) student_name
        varchar(30) college_id UK
        varchar(15) phone_number
        varchar(150) email
        varchar(50) branch
        integer year
        varchar(20) section
        timestamp created_at
    }
    
    student_faces {
        serial id PK
        integer student_id FK
        text image_path
        text embedding_path
        timestamp created_at
    }
    
    attendance {
        serial id PK
        integer student_id FK
        date attendance_date
        timestamp entry_time
        timestamp exit_time
        varchar(20) status
    }
    
    unknown_visitors {
        serial id PK
        text image_path
        timestamp detected_time
        varchar(100) camera_name
    }
    
    activity_logs {
        serial id PK
        text activity
        varchar(100) performed_by
        timestamp created_at
    }
    
    settings {
        serial id PK
        varchar(100) key
        text value
    }
```
