import json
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
    if qty <0:
        raise ValueError("Numbers cannot be negative.")
    stock[name]={"qty":qty,"reorder_level":reorder_level}


#Function to show item in stocks
def show(item):
    if not item:
        print("No items.")
        return
    print(f"{"Item":<20}{'Qty':>8}{"Reorder at"}:>12")
    for name,info in sorted(item.items()):
        flag = " Low" if info["qty"]<=info[reorder_level] else""
        print(f"{"name":<20}{info["qty"]:>8}{info["reorder_level"]:>12}{flag}")

#Function to update the quantity

def update_qty(stock,name,change):
    name =name.strip().lower()
    if name not in stock:
        raise ValueError(f"'{name}' not found.")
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
        return {}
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