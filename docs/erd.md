# Workforce Intelligence Hub — ERD

```mermaid
erDiagram
    EMPLOYEE_MASTER ||--o{ EMPLOYMENT_HISTORY : has
    EMPLOYMENT_HISTORY ||--o| RESIGNATION : ends_with
    EMPLOYMENT_HISTORY ||--o{ ASSIGNMENT_HISTORY : has
    BUSINESS_UNIT ||-- o{ DEPARTMENT : contains
    DEPARTMENT || -- o{ ASSIGMENT_HISTORY : has
    JOB_PROFILE ||-- o{ ASSIGNMENT_HISTORY: defines
    EMPLOYMENT_HISTORY ||-- o{ COMPENSTAION_HISTORY : has
    EMPLOYMENT_HISTORY ||-- o{ PERFORMANCE_HISTORY : has
    JOB_PROFILE ||-- o{ MARKET_SALARY_BENCHMARK : has

    EMPLOYEE_MASTER {
        varchar employee_id PK
        varchar employee_name
    }

    EMPLOYMENT_HISTORY {
        varchar employment_id PK
        varchar employee_id FK
        date hire_date
        date end_date
    }

    BUSINESS_UNIT {
        varchar business_unit_id PK
        varchar business_name
    }
    DEPARTMENT {
        varchar department_id PK
        varchar department_name
        varchar business_unit_id FK
    }
    JOB_PROFILE {
        varchar job_profile_id PK
        varchar position_name
        varchar job_level
    }
```
