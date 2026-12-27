import csv
from pathlib import Path
from database import get_connection

#Get transaction history
def transaction_history(item_name=None):
    with get_connection() as conn:
        if item_name:
            transactions = conn.execute(
                """
                SELECT item_name, transaction_type,
                       quantity_change, previous_qty,
                       new_qty, created_at, note
                FROM transactions
                WHERE item_name = %s
                ORDER BY created_at DESC, transaction_id DESC
                """,
                (item_name,)
            ).fetchall()
        else:
            transactions = conn.execute(
                """
                SELECT item_name, transaction_type,
                       quantity_change, previous_qty,
                       new_qty, created_at, note
                FROM transactions
                ORDER BY created_at DESC, transaction_id DESC
                """
            ).fetchall()
    return transactions

#Show transaction history
def show_history(item_name=None):
    history=transaction_history(item_name)

    if not history:
        print("No transaction history found.")
        return
    print("\nTRANSACTION HISTORY")
    print("-" * 100)
    for t in history:

        print(f"Item       : {t[0]}")
        print(f"Type       : {t[1]}")
        print(f"Change     : {t[2]:+}")
        print(f"Previous   : {t[3]}")
        print(f"New Qty    : {t[4]}")
        print(f"Date       : {t[5]}")
        print(f"Note       : {t[6]}")
        print("-" * 100)

# Export low stock to CSV
def export_low_stock(path=Path("low_stock.csv")):

    with get_connection() as conn:

        items = conn.execute(
            """
            SELECT name, qty, reorder_level
            FROM items
            WHERE qty <= reorder_level
            ORDER BY name
            """
        ).fetchall()

    if not items:
        raise ValueError("No low stock items to export.")

    with path.open("w",newline="",encoding="UTF-8") as file:
        writer =csv.writer(file)
        writer.writerow(["Item","Qty","Reorder Level"])
        writer.writerows(items)
    return path

# Export transaction history to CSV
def export_transactions(
    path=Path("transactions.csv"),
    item_name=None
):

    history = transaction_history(item_name)

    if not history:
        raise ValueError("No transaction history to export.")

    with path.open("w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Item",
            "Transaction Type",
            "Change",
            "Previous Quantity",
            "New Quantity",
            "Date & Time",
            "Note"
        ])

        writer.writerows(history)

    return path

    