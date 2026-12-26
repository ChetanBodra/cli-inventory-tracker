import json
import csv
from pathlib import Path
from datetime import datetime


DATA_FILE = Path('inventory.json')
TRANSACTION_FILE = Path('transaction.json')
stock = {"bolt":{"qty":5,"reorder_level":10}}


#Function to add item to stocks

def add_item(stock,name,qty,reorder_level,transactions,note=""):
    name =name.strip().lower()
    if not name:
        raise ValueError('Name cannot be empty.')
    if name in stock:
        raise ValueError(f"'{name}' already exists. Use update.")
    if qty <0 or reorder_level<0:
        raise ValueError("Numbers cannot be negative.")
    if not isinstance(qty,int) or isinstance(qty,bool): #Added to validate input data
        raise ValueError("Qunatity should be whole number")
    if not isinstance(reorder_level,int) or isinstance(reorder_level,bool): #Added to validate input data
        raise ValueError("Reorder level should be whole number")
    stock[name]={"qty":qty,"reorder_level":reorder_level}

    if qty>0:
        record_transaction(
            transactions,
            name,
            "ADD",
            qty,
            0,
            qty,
            note
        )



#Function to show item in stocks
def show(item):
    if not item:
        print("No items.")
        return
    print(f"{"Item":<20}{'Qty':>8}{"Reorder at":>12}")
    for name,info in sorted(item.items()):
        flag = " Low" if info["qty"]<=info["reorder_level"] else""
        
        print(f"{name:<20}{info["qty"]:>8}{info["reorder_level"]:>12}{flag}")

#Function to update the quantity

def update_qty(stock,name,change,transactions,note=""):
    name =name.strip().lower()
    if name not in stock:
        raise ValueError(f"'{name}' not found.")
    if not isinstance(change,int) or isinstance(change,bool): #Added to validate input data
        raise ValueError("Qunatity should be whole number")
    previous_qty = stock[name]["qty"]
    new_qty = stock[name]["qty"] + change
    if new_qty <0:
        raise ValueError(f"Only {stock[name]["qty"]} in stock.")
    
    stock[name]["qty"] =new_qty
    if change !=0:
        transaction_type ="ADD" if change>0 else "REMOVE"
        record_transaction(
            transactions,
            name,
            transaction_type,
            change,
            previous_qty,
            new_qty,
            note
        )

#Function to search item

def search(stock,term):
    term = term.strip().lower()
    return {n: i for n, i in stock.items() if term in n}



#Function to load file
def load(path=DATA_FILE):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except(FileNotFoundError):
        return{}
    except json.JSONDecodeError:
        raise SystemExit(f"{path} is damaged. Fix it or rename i, then retry.")

#Function to save file

def save(stock,path=DATA_FILE):
    temp =path.with_suffix(".tmp")
    temp.write_text(json.dumps(stock,indent = 2),encoding="utf-8")
    temp.replace(path)


#Handle bad input
def ask_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


#Low Stock Alert
def low_stock(stock):
    return{n:i for n,i in stock.items() if i["qty"]<=i["reorder_level"]}


#Delete Items

def del_item(stock,item,transactions):
    item =item.strip().lower()
    if item not in stock:
        raise ValueError(f"'{item}' not found.")
    previous_qty=stock[item]["qty"]
    record_transaction(
        transactions,
        item,
        "DELETE",
        -previous_qty,
        previous_qty,
        0,
        "Item deleted from inventory."
    )
    del stock[item]

#Export Low Stock Detail

def export_low_stock(stock ,path = Path("low_stock.csv")):
    items =low_stock(stock)
    if not items:
        raise ValueError("No low stock items to export.")
    with path.open("w",newline="",encoding="UTF-8") as file:
        writer =csv.writer(file)
        writer.writerow(["Item","Qty","Reorder Level"])
        for name,info in sorted(items.items()):
            writer.writerow([name,info["qty"],info['reorder_level']])
    return path

#Load Transcation history
def load_transactions(path=TRANSACTION_FILE):
    try:
        data =json.loads(path.read_text("UTF-8"))

        if not isinstance(data,list):
            raise ValueError("Transaction history must be a dictionary.")
        return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        raise SystemExit(f"{path} is damaged.Fix it or rename it then retry.")

#Record a transaction

def record_transaction(transactions,name,transaction_type,change,previous_qty,new_qty,note=""):
    transaction={
        "item":name,
        "type":transaction_type,
        "change":change,
        "previous_qty":previous_qty,
        "new_qty":new_qty,
        "date":datetime.now().astimezone().isoformat(timespec="seconds"),
        "note":note
    }
    transactions.append(transaction)

#Save Transaction history

def save_transaction(transcations,path=TRANSACTION_FILE):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(transcations,indent=2),encoding="UTF-8")
    temp.replace(path)

#Display transaction history

def show_history(transactions,item_name=None):
    if item_name:
        item_name =item_name.strip().lower()
        history=[
            t for t in transactions
            if t["item"] ==item_name
        ]
    else:
        history=transactions

    if not history:
        print("No transaction history found.....")
        return

    print("\nTRANSACTION HISTORY")
    print("-"*100)
    for t in reversed(history):
        print(f"Item       : {t['item']}")
        print(f"Type       : {t['type']}")
        print(f"Change     : {t['change']:+}")
        print(f"Previous   : {t['previous_qty']}")
        print(f"New Qty    : {t['new_qty']}")
        print(f"Date       : {t['date']}")
        print(f"Note       : {t['note']}")
        print("-" * 100)



#Export transaction history to CSV
def export_transcations(
    transcations,
    path = Path("transactions.csv")
):
    if not transcations:
        raise ValueError("No transaction history to export.")
    with path.open("w",newline="",encoding="UTF-8") as file:
        writer =csv.writer(file)
        writer.writerow([
            "Item",
            "Transaction Type",
            "Change",
            "Previous Quantity",
            "New Quantity",
            "Date & Time",
            "Note"   
        ])
        for t in transcations:
            writer.writerow([
                t["item"],
                t["type"],
                t["change"],
                t["previous_qty"],
                t["new_qty"],
                t["date"],
                t["note"]
            ])
        return path

#Building main part

def main():
    stock =load()
    transcations =load_transactions()
    while True:
        print(
            "\n1.Add 2.Update 3.Search 4.List "
            "5.Low stock 6.Delete Stock "
            "7.Export Low Stock 8.Transaction history 9.Export Transactions "
            "0.Exit")
        choice = input("Choose: ").strip()
        try:
            if choice =="1":
                name =input("Name: ")
                qty = ask_int("Quantity: ")
                reorder =ask_int("Reorder Level: ")
                note =input("Reason : ")
                add_item(stock,name,qty,reorder,transcations,note)
                save(stock)
                save_transaction(transcations)
                print("Added")
                show(search(stock,name))
            elif choice =="2":
                name =input("Name: ")
                change=ask_int("Change (+in/-out): ")
                note =input("Reason : ")
                update_qty(stock,name,change,transcations,note)
                save(stock)
                save_transaction(transcations)
                show(search(stock,name))
            elif choice =="3":
                show(search(stock,input("Search: ")))
            elif choice =="4":
                show(stock)
            elif choice =="5":
                show(low_stock(stock))
            elif choice =="6":
                item =input("Stock to delete: ")
                del_item(stock,item,transcations)
                save(stock)
                save_transaction(transcations)
                print(f"Deleted {item}.")
            elif choice =="7":
                export_low_stock(stock)
                print("Export Completed")
            elif choice == "8":
                item =input("Enter item name (leave empty for all) : ")
                show_history(transcations,item if item.strip() else None)
            elif choice == "9":
                file_path = export_transcations(transcations)
                print(f"Transaction history exported successfully to {file_path}")
            elif choice =="0":
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print(f"Error {error}")
        except OSError as error:
            print(f"Could not save {error}")
            stock =load()



if __name__ =="__main__":
    try:
        main()
    except(KeyboardInterrupt,EOFError):
        print("\nBye.")