import base64
import zlib
import urllib.request

def encode_kroki(text):
    compressed = zlib.compress(text.encode('utf-8'), 9)
    return base64.urlsafe_b64encode(compressed).decode('ascii')

def download_diagram(mermaid_text, filename):
    encoded = encode_kroki(mermaid_text)
    url = f"https://kroki.io/mermaid/png/{encoded}"
    print(f"Downloading {filename}...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            with open(filename, 'wb') as f:
                f.write(response.read())
        print(f"Saved {filename}")
    except Exception as e:
        print(f"Error downloading {filename}: {e}")

dfd_level_0 = """
flowchart LR
    U(Admin User / Staff)
    BS((BillIt Billing System))
    DB[(MySQL Database)]
    U -- "1. Login Credentials" --> BS
    U -- "2. Input Customer" --> BS
    U -- "3. Input Item" --> BS
    U -- "4. Set GST & Discount" --> BS
    BS -- "5. Saves Invoice" --> DB
    DB -- "6. Fetches Data" --> BS
    BS -- "7. Search Autocomplete" --> U
    BS -- "8. Dashboard Stats" --> U
    BS -- "9. Calculate Total" --> U
"""

dfd_level_1 = """
flowchart TD
    U(Admin User)

    P1(1.0 Authenticate User)
    P2(2.0 Manage Customers & Products)
    P3(3.0 Process Invoice)
    P4(4.0 Generate Dashboard)

    D1[(Users DB)]
    D2[(Customers DB)]
    D3[(Products DB)]
    D4[(Invoices DB)]

    U -- "Username & Password" --> P1
    P1 -- "Verify Credentials" <--> D1
    P1 -- "Auth Status" --> U

    U -- "Create/Search Product" --> P2
    P2 -- "Save/Fetch Items" <--> D3
    U -- "Create/Search Customer" --> P2
    P2 -- "Save/Fetch Details" <--> D2

    U -- "Add Items" --> P3
    P3 -- "Fetch Customer/Item Data" --> P2
    P3 -- "Calculate Grand Total" --> P3
    P3 -- "Save Final Invoice" --> D4
    P3 -- "Return Invoice Success" --> U

    U -- "View Dashboard" --> P4
    D4 -- "Fetch Invoice History" --> P4
    P4 -- "Compile Monthly Chart Data" --> P4
    P4 -- "Display Stats & Chart" --> U
"""

dfd_level_2 = """
flowchart TD
    U(Admin User)

    P3_1(3.1 Input Customer Details)
    P3_2(3.2 Add Products & Quantities)
    P3_3(3.3 Calculate Line Totals)
    P3_4(3.4 Apply GST & Discount)
    P3_5(3.5 Calculate Grand Total)
    P3_6(3.6 Generate & Save Invoice Record)

    D2[(Customers DB)]
    D3[(Products DB)]
    D4[(Invoices DB)]

    U -- "Enter Customer" --> P3_1
    P3_1 -- "Lookup Customer" <--> D2
    
    U -- "Search/Select Products" --> P3_2
    P3_2 -- "Fetch Product Price" <--> D3
    
    P3_2 -- "Item Prices" --> P3_3
    P3_3 -- "Subtotal Data" --> P3_4
    
    U -- "Toggle GST" --> P3_4
    P3_4 -- "Calculated Deductions" --> P3_5
    
    P3_5 -- "Consolidated Invoice Data" --> P3_6
    P3_6 -- "Save Invoice & Items" --> D4
    P3_6 -- "Return Invoice View" --> U
"""

er_diagram = """
erDiagram
    USER {
        int id PK
        string username
    }
    CUSTOMER {
        int id PK
        string name
        string phone
    }
    PRODUCT {
        int id PK
        string name
        decimal price
    }
    INVOICE {
        int id PK
        string invoice_number
        decimal subtotal
        decimal total
    }
    INVOICE_PRODUCT {
        int id PK
        decimal price
        int quantity
    }
    USER ||--o{ INVOICE : "creates"
    CUSTOMER ||--o{ INVOICE : "receives"
    INVOICE ||--|{ INVOICE_PRODUCT : "contains"
    PRODUCT ||--o{ INVOICE_PRODUCT : "is"
"""

system_arch = """
graph TD
    Client[Client / Web Browser]
    
    subgraph Frontend [Django Templates]
        HTML[UI]
        JS[JavaScript]
    end
    
    subgraph Backend [Django Server]
        URL[urls.py]
        Views[views.py]
        Forms[forms.py]
    end
    
    subgraph DatabaseTier [Database Server]
        Models[models.py]
        MySQL[(MySQL)]
    end
    
    Client -- "Request" --> URL
    URL -- "Routes" --> Views
    Views -- "Validates" --> Forms
    Views -- "Query" --> Models
    Models -- "SQL" --> MySQL
    MySQL -- "Return ResultSet" --> Models
    Models -- "Return Objects" --> Views
    Views -- "Context Data" --> HTML
    HTML -- "Renders Template" --> Client
    JS -- "Async Requests" --> URL
"""

download_diagram(dfd_level_0, "DFD_Level_0.png")
download_diagram(dfd_level_1, "DFD_Level_1.png")
download_diagram(dfd_level_2, "DFD_Level_2.png")
download_diagram(er_diagram, "ER_Diagram.png")
download_diagram(system_arch, "System_Architecture.png")

print("All diagrams generated and saved locally as PNG files.")
