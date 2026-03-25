# BillIt Data Flow Diagram (DFD)

A Data Flow Diagram maps out how data moves through a system. It shows where data comes from (Inputs), where it goes (Outputs), and the processes that transform it.

## Level 0 Context Diagram
This diagram shows the system as a single process interacting with external entities (like the Admin User).

```mermaid
flowchart LR
    %% Entities
    U(Admin User / Staff)

    %% Main Process
    BS((BillIt Billing System))
    
    %% Storage
    DB[(MySQL Database)]

    %% Data Inputs (User to System)
    U -- "1. Login Credentials" --> BS
    U -- "2. Input Customer (Name, Phone)" --> BS
    U -- "3. Input Item (Price, Quantity)" --> BS
    U -- "4. Set GST & Discount" --> BS
    
    %% Data Processing to Database
    BS -- "5. Saves Invoice & Items" --> DB
    DB -- "6. Fetches Analytics & History" --> BS

    %% Data Outputs (System to User)
    BS -- "7. Returns Search Autocomplete" --> U
    BS -- "8. Displays Dashboard Statistics" --> U
    BS -- "9. Displays Calculated Grand Total" --> U
```

## Level 1 Data Flow Diagram
This breaks down the `BillIt Billing System` into smaller, more detailed sub-processes (Authentication, Invoicing, Analytics).

```mermaid
flowchart TD
    %% Entities
    U(Admin User)

    %% Processes
    P1(1.0 Authenticate User)
    P2(2.0 Manage Customers & Products)
    P3(3.0 Process Invoice)
    P4(4.0 Generate Dashboard)

    %% Data Stores
    D1[(Users DB)]
    D2[(Customers DB)]
    D3[(Products DB)]
    D4[(Invoices DB)]

    %% Authentication Flow
    U -- "Username & Password" --> P1
    P1 -- "Verify Credentials" <--> D1
    P1 -- "Auth Status" --> U

    %% Management Flow
    U -- "Create/Search Product" --> P2
    P2 -- "Save/Fetch Items" <--> D3
    U -- "Create/Search Customer" --> P2
    P2 -- "Save/Fetch Details" <--> D2

    %% Invoice Flow
    U -- "Add Items, GST, Discount" --> P3
    P3 -- "Fetch Customer/Item Data" --> P2
    P3 -- "Calculate Grand Total" --> P3
    P3 -- "Save Final Invoice" --> D4
    P3 -- "Return Invoice Success" --> U

    %% Dashboard Flow
    U -- "View Dashboard" --> P4
    D4 -- "Fetch Invoice History" --> P4
    P4 -- "Compile Monthly Chart Data" --> P4
    P4 -- "Display Stats & Chart" --> U
```

## Level 2 Data Flow Diagram: Process 3.0 (Process Invoice)
This diagram provides a granular look at how an invoice is generated, calculated, and saved.

```mermaid
flowchart TD
    %% Entities
    U(Admin User)

    %% Sub-processes of 3.0
    P3_1(3.1 Input Customer Details)
    P3_2(3.2 Add Products & Quantities)
    P3_3(3.3 Calculate Line Totals)
    P3_4(3.4 Apply GST & Discount)
    P3_5(3.5 Calculate Grand Total)
    P3_6(3.6 Generate & Save Invoice Record)

    %% Data Stores
    D2[(Customers DB)]
    D3[(Products DB)]
    D4[(Invoices DB)]

    %% Data Flow
    U -- "Enter Customer Name/Phone" --> P3_1
    P3_1 -- "Lookup Existing Customer" <--> D2
    
    U -- "Search/Select Products" --> P3_2
    P3_2 -- "Fetch Product Price" <--> D3
    
    P3_2 -- "Item Quantities & Prices" --> P3_3
    P3_3 -- "Subtotal Data" --> P3_4
    
    U -- "Toggle GST / Set Discount Value" --> P3_4
    P3_4 -- "Calculated Deductions & Taxes" --> P3_5
    
    P3_5 -- "Consolidated Invoice Data" --> P3_6
    P3_6 -- "Save Invoice & Items" --> D4
    P3_6 -- "Return Invoice Success/Details View" --> U
```

