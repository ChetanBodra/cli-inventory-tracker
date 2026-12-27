# CLI - Inventory Management System

A Python-based Inventory Management System built with PostgreSQL. This project provides a command-line interface to manage inventory items, update stock quantities, monitor low-stock levels, maintain transaction history, and generate CSV reports.

The application uses a relational database to store inventory and transaction records, ensuring persistent data storage and reliable stock tracking.

## Features

### 1. Inventory Management
- Add new inventory items.
- Prevent duplicate item entries.
- Validate item names and quantity inputs.
- Update stock by adding or removing quantities.
- Prevent stock quantities from becoming negative.
- Search inventory items by name.
- Display all available inventory.
- Delete inventory items.

### 2. Stock Monitoring
- Set reorder levels for each inventory item.
- Identify items whose available quantity is less than or equal to their reorder level.
- Display low-stock alerts.

### 3. Transaction Management
- Automatically record stock additions.
- Record stock removals.
- Maintain transaction history when an item is deleted.
- Track previous and updated stock quantities.
- Store transaction date and time.
- Add optional notes to transactions.
- View complete transaction history.
- Filter transaction history by item name.

### 4. Report Generation
- Export low-stock inventory into CSV format.
- Export complete transaction history into CSV format.
- Export transaction history for a specific item.
- Generate reports compatible with Microsoft Excel and other spreadsheet applications.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| PostgreSQL | Relational database |
| Psycopg 3 | Python-PostgreSQL connectivity |
| python-dotenv | Environment variable management |
| CSV | Report generation |
| Pathlib | File path handling |
| pytest | Automated testing |

## Project Structure

```text
Inventory-tracker/
│
├── main.py                 # Application entry point and CLI menu
├── inventory.py            # Inventory management operations
├── database.py             # Database connection and table creation
├── reports.py              # Transaction history and CSV reports
├── inventory_test.py      # Automated test cases
├── .env                    # Database configuration
├── .gitignore              # Git ignored files
└── README.md               # Project documentation
```

## Prerequisites

Before running the application, make sure you have:

- Python 3.10 or above
- PostgreSQL installed and running
- pip package manager

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd Inventory-tracker
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install "psycopg[binary]" python-dotenv pytest
```

## Database Configuration

Create a PostgreSQL database named `inventory_db` (or choose another name).

Create a `.env` file in the project root directory:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=inventory_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Replace the values with your PostgreSQL credentials.

**Security:** Never upload your `.env` file or database credentials to GitHub.

## Database Setup

Run the following command:

```bash
python database.py
```

This creates two database tables.

### 1. Items Table

Stores inventory information.

| Column | Description |
|---|---|
| item_id | Unique item identifier |
| name | Item name (unique) |
| qty | Available stock quantity |
| reorder_level | Minimum stock threshold |
| created_at | Item creation timestamp |

Database constraints:
- Item names cannot be NULL.
- Duplicate item names are not allowed.
- Quantity cannot be negative.
- Reorder level cannot be negative.

### 2. Transactions Table

Stores the history of inventory operations.

| Column | Description |
|---|---|
| transaction_id | Unique transaction identifier |
| item_id | Reference to inventory item |
| item_name | Name of the item |
| transaction_type | ADD, REMOVE, or DELETE |
| quantity_change | Quantity added or removed |
| previous_qty | Stock quantity before transaction |
| new_qty | Stock quantity after transaction |
| note | Optional transaction description |
| created_at | Transaction timestamp |

The `item_id` foreign key uses `ON DELETE SET NULL`, allowing transaction records to remain available even after an inventory item is deleted.

## Running the Application

Start the application using:

```bash
python main.py
```

The command-line menu provides the following operations:

| Option | Operation |
|---|---|
| 1 | Add Item |
| 2 | Update Quantity |
| 3 | Search Item |
| 4 | List Inventory |
| 5 | Low Stock Alert |
| 6 | Delete Item |
| 7 | Export Low Stock |
| 8 | Transaction History |
| 9 | Export Transactions |
| 0 | Exit |

## Reporting Module

The reporting functionality is implemented in `reports.py`.

### 1. View Transaction History

Display all transaction records:

```python
from reports import show_history

show_history()
```

Display transaction history for a specific item:

```python
show_history("test_bolt")
```

### 2. Export Low-Stock Report

```python
from reports import export_low_stock

file_path = export_low_stock()

print(f"Report saved: {file_path}")
```

Generated file:

```text
low_stock.csv
```

The report contains:

- Item name
- Available quantity
- Reorder level

### 3. Export Transaction History

Export all transaction records:

```python
from reports import export_transactions

file_path = export_transactions()

print(f"Report saved: {file_path}")
```

Generated file:

```text
transactions.csv
```

Export transaction history for a specific item:

```python
export_transactions(item_name="test_bolt")
```

## Automated Testing

The project uses `pytest` to validate inventory operations.

Run the test suite:

```bash
pytest -v inventory_test.py
```

### Test Cases

| Test | Description |
|---|---|
| test_add_item | Verifies successful item creation |
| test_duplicate_item | Prevents duplicate inventory entries |
| test_negative_quantity | Validates negative quantity input |
| test_add_stock | Verifies stock addition |
| test_remove_stock | Verifies stock removal |
| test_prevent_negative_stock | Prevents stock from becoming negative |
| test_search_item | Verifies item search |
| test_low_stock | Identifies low-stock items |
| test_delete_item | Verifies item deletion |
| test_transaction_history | Verifies transaction records |

The test suite also uses a pytest fixture to clean test data from PostgreSQL before each test.

## Error Handling and Validation

The application includes:

- Input validation for whole-number quantities.
- Prevention of negative inventory values.
- Duplicate item detection using database uniqueness constraints.
- Custom `ValueError` exceptions for invalid operations.
- Database error handling using Psycopg.
- File operation error handling during report generation.
- Environment variable validation for database configuration.

## Future Enhancements

- Add automated tests for CSV report generation.
- Add Excel report generation.
- Implement user authentication and role-based access.
- Build a web interface using Flask or FastAPI.
- Add inventory dashboard and analytics.
- Implement automatic low-stock email notifications.
- Add date-wise transaction filtering.
- Add pagination for large inventory records.

## Learning Outcomes

Through this project, I gained practical experience in:

- Python functions and modular programming.
- PostgreSQL database design and management.
- SQL queries, constraints, and foreign keys.
- Database connectivity using Psycopg 3.
- Exception handling and input validation.
- Environment variable management.
- CSV file handling and report generation.
- Automated testing using pytest.
- Building a database-driven command-line application.

---

**Author:** Chetan Bodra

**Project:** Inventory Management System

**Language:** Python

**Database:** PostgreSQL