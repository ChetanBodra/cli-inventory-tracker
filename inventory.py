import json
import csv
from pathlib import Path
DATA_FILE = Path('inventory.json')
stock = {"bolt":{"qty":5,"reorder_level":10}}


#Function to add item to stocks

def add_item(stock,name,qty,reorder_level):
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

def update_qty(stock,name,change):
    name =name.strip().lower()
    if name not in stock:
        raise ValueError(f"'{name}' not found.")
    if not isinstance(change,int) or isinstance(change,bool): #Added to validate input data
        raise ValueError("Qunatity should be whole number")
    new_qty = stock[name]["qty"] + change
    if new_qty <0:
        raise ValueError(f"Only {stock[name]["qty"]} in stock.")
    
    stock[name]["qty"] =new_qty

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

def del_item(stock,item):
    item =item.strip().lower()
    if item not in stock:
        raise ValueError(f"'{item}' not found.")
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



#Building main part

def main():
    stock =load()
    while True:
        print("\n1.Add 2.Update 3.Search 4.List 5.Low stock 6.Delete Stock 7.Export Low Stock 0.Exit")
        choice = input("Choose: ").strip()
        try:
            if choice =="1":
                name =input("Name: ")
                add_item(stock,name,ask_int("Quantity: "),ask_int("Reorder Level: "))
                save(stock)
                print("Added")
                show(search(stock,name))
            elif choice =="2":
                name =input("Name: ")
                update_qty(stock,name,ask_int("Change (+in/-out): "))
                save(stock)
                show(search(stock,name))
            elif choice =="3":
                show(search(stock,input("Search: ")))
            elif choice =="4":
                show(stock)
            elif choice =="5":
                show(low_stock(stock))
            elif choice =="6":
                item =input("Stock to delete: ")
                del_item(stock,item)
                save(stock)
                print(f"Deleted {item}.")
            elif choice =="7":
                export_low_stock(stock)
                print("Export Completed")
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