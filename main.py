
import psycopg
from database import create_tables
from inventory import (
    add_item,
    update_qty,
    search,
    list_items,
    low_stock,
    del_item,
    show
)

from reports import (
    show_history,
    export_low_stock,
    export_transactions
)

# Handle integer input
def ask_int(prompt):

    while True:
        try:
            return int(input(prompt))

        except ValueError:
            print("Please enter a whole number.")



def main():
    create_tables()

    while True:

        print("""
========== INVENTORY MANAGEMENT ==========

1. Add Item
2. Update Quantity
3. Search Item
4. List Inventory
5. Low Stock Alert
6. Delete Item
7. Export Low Stock
8. Transaction History
9. Export Transactions
0. Exit

===========================================
""")

        choice = input("Choose: ").strip()

        try:

            if choice == "1":

                name = input("Name: ")
                qty = ask_int("Quantity: ")
                reorder = ask_int("Reorder Level: ")
                note = input("Reason: ")

                add_item(name, qty, reorder, note)

            elif choice == "2":

                name = input("Name: ")
                change = ask_int("Change (+in/-out): ")
                note = input("Reason: ")

                update_qty(name, change, note)

            elif choice == "3":

                term = input("Search: ")
                search(term)

            elif choice == "4":

                list_items()

            elif choice == "5":

                show(low_stock())

            elif choice == "6":

                item = input("Stock to delete: ")
                del_item(item)

            elif choice == "7":

                path = export_low_stock()
                print(f"Export completed: {path}")

            elif choice == "8":

                item = input(
                    "Item name (leave blank for all): "
                )

                show_history(
                    item if item.strip() else None
                )

            elif choice == "9":

                item = input(
                    "Item name (leave blank for all): "
                )

                path = export_transactions(
                    item_name=item if item.strip() else None
                )

                print(f"Export completed: {path}")

            elif choice == "0":

                print("Goodbye!")
                break

            else:

                print("Invalid choice.")

        except ValueError as error:

            print(f"Error: {error}")

        except (psycopg.Error, OSError) as error:

            print(f"Database or file operation failed: {error}")

if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nBye.")