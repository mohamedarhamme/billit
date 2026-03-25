# Entity-Relationship (ER) Diagram - BillIt Billing System

An Entity-Relationship (ER) Diagram shows how different data tables (Entities) in your database connect to each other. Here is the database schema for the Django Billing System.

```mermaid
erDiagram
    %% Entities and their attributes
    USER {
        int id PK
        string username
        string password
        string email
        boolean is_superuser
    }

    CUSTOMER {
        int id PK
        string name
        string phone UK
    }

    PRODUCT {
        int id PK
        string name
        decimal price
    }

    INVOICE {
        int id PK
        string invoice_number UK
        date date
        boolean gst_enabled
        string discount_type
        decimal discount_value
        decimal subtotal
        decimal gst_amount
        decimal total
        int customer_id FK
        int user_id FK
    }

    INVOICE_PRODUCT {
        int id PK
        decimal price
        int quantity
        decimal total
        string name
        int invoice_id FK
        int product_id FK
    }

    %% Relationships
    USER ||--o{ INVOICE : "creates (1:M)"
    CUSTOMER ||--o{ INVOICE : "receives (1:M)"
    INVOICE ||--|{ INVOICE_PRODUCT : "contains (1:M)"
    PRODUCT ||--o{ INVOICE_PRODUCT : "is listed as (1:M)"
```

### Explanation of Relationships:
- **User to Invoice (1 to Many):** One Admin User can create many Invoices.
- **Customer to Invoice (1 to Many):** One Customer can have multiple Invoices over time.
- **Invoice to Invoice_Product (1 to Many):** One Invoice contains multiple line items (InvoiceProducts).
- **Product to Invoice_Product (1 to Many):** A single Product from your inventory can appear on many different receipt line items.
