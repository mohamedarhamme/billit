# System Architecture - BillIt Billing System

A System Architecture diagram shows the high-level technical design of how the different components of your application (the server, the database, the frontend, and the framework) interact with each other.

For a Django application like BillIt, the architecture follows the **MVT (Model-View-Template)** pattern, structured within a typical client-server web architecture.

## MVT (Model-View-Template) Architecture Diagram

```mermaid
graph TD
    %% Client Tier
    Client[Client / Web Browser]
    
    %% Presentation Tier (Django Templates)
    subgraph Frontend [Django Templates (Views)]
        HTML[HTML / Bootstrap 5 UI]
        JS[JavaScript / AJAX]
        CSS[CSS Styles]
    end
    
    %% Application Tier (Django Views/Controllers)
    subgraph Backend [Django Backend Server]
        URL[urls.py - URL Dispatcher]
        Views[views.py - Business Logic]
        Forms[forms.py - Data Validation]
    end
    
    %% Data Tier (Django Models / Database)
    subgraph DatabaseTier [Database Server]
        Models[models.py - ORM Layer]
        MySQL[(MySQL Database)]
    end
    
    %% Data Flow
    Client -- "1. HTTP Request (e.g. GET /invoices/)" --> URL
    URL -- "2. Routes to View Function" --> Views
    
    %% Backend to Database Flow
    Views -- "3. Validates with Forms" --> Forms
    Views -- "4. Database Query (ORM)" --> Models
    Models -- "5. SQL Query / Read/Write" --> MySQL
    MySQL -- "6. Return ResultSet" --> Models
    Models -- "7. Return Python Objects" --> Views
    
    %% Backend to Frontend Flow
    Views -- "8. Context Data (Dictionary)" --> HTML
    HTML -- "9. Renders Dynamic Template" --> Client
    JS -- "10. Async Requests (Autocomplete)" --> URL
```

## Architecture Layers Explained

### 1. Client / Presentation Layer (Frontend)
- **Web Browser:** The user interacts with the system via Chrome, Safari, etc.
- **Templates (HTML/CSS/Bootstrap):** The visual interface including the Dashboard, Glassmorphism login screen, and interactive Invoice creation form.
- **JavaScript/AJAX:** Handles dynamic background tasks like the Product/Customer autocomplete searching and instant Grand Total math calculations without reloading the page.

### 2. Application Layer (Backend Logic)
- **Django Server:** The core brain of the application written in Python.
- **URL Dispatcher (`urls.py`):** Acts as the traffic controller. When you visit `/dashboard/`, it tells Django which Python function to execute.
- **Views (`views.py`):** The business logic. It handles user authentication, performs the mathematical aggregations (e.g., `Sum('total')`), and fetches the right data to show you.
- **Forms (`forms.py`):** Ensures that the data coming in (like an Invoice price) is valid and secure.

### 3. Data Layer
- **Object-Relational Mapper (ORM):** The `models.py` file acts as a translator. It converts Python commands like `Invoice.objects.all()` into raw SQL queries automatically.
- **MySQL Database:** The persistent storage engine physically keeping your Users, Customers, Products, and Invoices safe on the hard drive.
