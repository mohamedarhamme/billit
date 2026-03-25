# BillIt - Professional Django Invoice Management System

BillIt is a comprehensive, scalable, and beautifully designed web application for managing invoices, products, and customers. Built with a robust Django backend and a modern glassmorphism UI, BillIt allows for secure user authentication, lightning-fast invoice creation with dynamic item rows, live mathematics calculation, customer tracking, and visual analytics.

## ✨ Key Features

- **🔐 Secure Authentication**: Django's integrated authentication system ensuring only authorized admins can access the dashboard. Features a secure login page dynamically redirecting unauthenticated users.
- **📊 Interactive Dashboard**: A highly visual overview displaying:
  - Total invoices and aggregate sales
  - Today's performance statistics
  - A responsive monthly sales chart (via Chart.js)
  - Quick action buttons and recent invoice table
- **🧾 Dynamic Invoice Generation**:
  - Live GST (18%) and Discount toggles (Amount vs Percentage)
  - Auto-calculating fields mapping products to subtotal and grand totals dynamically.
  - Interactive "Add/Remove Product" table powered by pure JavaScript integration.
- **🔍 Smart Autocomplete Searching**: 
  - Django Admin allows searching invoices by product name, invoice number, or customer name/phone.
  - Front-end AJAX integrations provide ultra-fast autocomplete for selecting existing Customers and Products during invoice creation.
- **🌙 Dark/Light Theme**: A slick, JavaScript-powered toggle allowing users to swap between an elegant light mode and a deep, modern dark theme.
- **🎨 Premium UI/UX**: Built using Bootstrap 5 layered with custom CSS ensuring responsive design, glassmorphism cards, CSS gradients, dynamic hover states, and beautifully polished tables.

## 🛠 Tech Stack

- **Backend**: Python 3.10+, Django 4.2+
- **Database**: MySQL (Configured for Strict Trans Tables)
- **Frontend**: HTML5, CSS3, JavaScript (ES6), Bootstrap 5
- **Icons & Graphics**: Bootstrap Icons, custom SVGs
- **Charting**: Chart.js (CDN)

---

## 📂 Project Structure

```text
a114 03/
├── billing_system/           # Core Django settings & configuration
│   ├── settings.py           # Database, apps, middleware, logic configs
│   └── urls.py               # Root URL router
│
├── invoices/                 # Main Application App
│   ├── admin.py              # Django Admin interface settings
│   ├── forms.py              # Form definitions 
│   ├── models.py             # Database Models (Customer, Product, Invoice, InvoiceProduct)
│   ├── urls.py               # App-level routing
│   └── views.py              # Core application logic & endpoints
│
├── static/                   # Static files (CSS, JS)
│   ├── css/style.css         # Application wide styles & animations
│   └── js/create_invoice.js  # Dynamic calculations and DOM manipulation logic
│
└── templates/                # HTML Templates
    ├── login.html            # User authentication entrance
    ├── dashboard.html        # Main analytics & quick actions view
    ├── create_invoice.html   # The dynamic invoice creation UI
    ├── invoice_list.html     # Archive of all structured invoices
    ├── invoice_detail.html   # Viewer for individual invoice properties
    ├── products.html         # Inventory viewing
    └── delete_invoice.html   # Confirmation template
```

---

## 🗄️ Database Schema

### 1. `Customer`
- `name` (CharField)
- `phone` (CharField, Unique)

### 2. `Product`
- `name` (CharField)
- `price` (DecimalField)

### 3. `Invoice`
- `customer` (ForeignKey -> Customer)
- `user` (ForeignKey -> User)
- `date` (DateField)
- `invoice_number` (CharField, Unique)
- `gst_enabled` (BooleanField)
- `discount_type` (CharField: percent/amount)
- `discount_value` (DecimalField)
- `subtotal`, `gst_amount`, `total` (DecimalField)

### 4. `InvoiceProduct`
- `invoice` (ForeignKey -> Invoice)
- `product` (ForeignKey -> Product)
- `name`, `price`, `quantity`, `total` (DecimalField)

---

## 🚀 Setup & Installation Guide

### Prerequisites
Make sure you have Python (version 3.8+), MySQL Server, and pip installed on your system.

### 1. Database Setup
Log into your MySQL instance and create a new database.
```sql
CREATE DATABASE billing_db;
```

Open `billing_system/settings.py` and ensure the database credentials match your MySQL server:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'billing_db', 
        'USER': 'root',       
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 2. Environment Setup
Navigate to the project directory in your terminal:
```bash
# Create a virtual environment (Recommended)
python -m venv venv

# Activate Virtual Environment (Windows)
venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 3. Apply Migrations
Prepare the database schema by applying Django migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create an Admin User
Since the app demands login verification, you'll need a primary user account.
```bash
python manage.py createsuperuser
```
*(Follow the prompt to set your Username, Email, and Password).*

### 5. Run the Application
Start the Django development server:
```bash
python manage.py runserver
```

Open your browser and navigate to: [http://127.0.0.1:8000/](http://127.0.0.1:8000/).
Login using the credentials established in Step 4.

---

## 💡 Usage Workflow

1. **Dashboard**: Upon entering, view the aggregated sales and invoice creation options.
2. **Products**: Seed standard stock items into the `Products` list for auto-fill capability.
3. **Invoicing**:
   - Navigate to **"New Invoice"**.
   - Input Customer details (if returning, typing their name/phone auto-completes).
   - Add items dynamically utilizing the built-in search for Product Names.
   - Set GST or apply a custom discount.
   - Click **Save**.
4. **Administration**: Access `/admin/` for low-level modifications or to search aggressively sorted product metadata securely.
