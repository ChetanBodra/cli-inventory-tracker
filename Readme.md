# CLI Inventory Management System

A lightweight command-line inventory tracker written in Python. It lets you add items, adjust stock quantities, search your catalog, and monitor low-stock alerts with automatic JSON persistence.

## Features
* **Add Items:** Register new inventory items with initial stock quantities and custom reorder thresholds (prevents duplicates and negative initial counts).
* **Update Quantities:** Increment (`+`) or decrement (`-`) stock levels while preventing inventory from dropping below zero.
* **Search & List:** Perform case-insensitive substring searches or view all inventory sorted alphabetically in a formatted table.
* **Low-Stock Alerts:** Automatically flags items at or below their reorder level (`Low`) and filters low-stock items on demand.
* **Safe JSON Storage:** Automatically saves changes to `inventory.json` using atomic temporary file writes (`.tmp`) to prevent data corruption.

## Prerequisites
* **Python 3.12+** *(uses nested double quotes inside f-strings)*
* **pytest** *(optional, for running unit tests)*

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd <your-repository-folder>
   ```

2. **Run the application:**
   ```bash
   python inventory.py
   ```
   *(Replace `inventory.py` with your main script filename if named differently.)*

## Usage

Once running, select an option from the interactive menu:

```text
1.Add 2.Update 3.Search 4.List 5.Low stock 0.Exit
Choose: 4
Item                     Qty  Reorder at
bolt                       5          10 Low
```

### Menu Options
* **`1. Add`** — Prompts for an item name, starting quantity, and reorder level.
* **`2. Update`** — Prompts for an item name and quantity change (e.g., `10` to restock or `-3` to remove).
* **`3. Search`** — Displays all items matching your search term.
* **`4. List`** — Displays all items sorted alphabetically.
* **`5. Low stock`** — Displays only items where `Qty <= Reorder at`.
* **`6. Delete Stock`** — Delete the item present in the stock.
* **`7. Export Low Stock`** — Export low stock in CSV file.
* **`0. Exit`** — Exits the program safely (also supports `Ctrl+C`).

## Data Storage

Inventory records are stored locally in `inventory.json` in the following format:

```json
{
  "bolt": {
    "qty": 5,
    "reorder_level": 10
  }
}
```

## Running Tests

If you have a `pytest` suite configured in the project, run:

```bash
pytest
```
