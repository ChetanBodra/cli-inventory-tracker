import json
from pathlib import Path
DATA_FILE = Path('inventory.json')
stock = {"bolt":{"qty":5,"reorder_level":10}}


#Function to add item to stocks

def add_item(stock,name,qty,reorder_level):
    name =name.strip.lower()
    if not name:
        raise ValueError('Name cannot be empty.')
    if name in stock:
        raise ValueError(f"'{name}' already exists. Use update.")
    if qty <0:
        raise ValueError("Numbers cannot be negative.")
    stock[name]={"qty":qty,"reorder_level":reorder_level}


