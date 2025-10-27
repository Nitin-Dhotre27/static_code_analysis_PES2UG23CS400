import json
from datetime import datetime
import ast

# Global variable
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    """
    Add a specified quantity of an item to the stock.
    """
    if logs is None:
        logs = []
    if not isinstance(item, str) or not isinstance(qty, (int, float)):
        print("Invalid input types for item or quantity.")
        return
    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item, qty):
    """
    Remove a specified quantity of an item from the stock.
    Deletes the item if quantity becomes zero or less.
    """
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except KeyError:
        print(f"Item '{item}' not found in stock.")
    except Exception as e:
        print(f"Error removing item: {e}")


def get_qty(item):
    """
    Return the quantity of a given item in stock.
    """
    return stock_data.get(item, 0)


def load_data(file="inventory.json"):
    """
    Load stock data from a JSON file.
    """
    global stock_data
    try:
        with open(file, "r", encoding="utf-8") as f:
            stock_data = json.load(f)
    except FileNotFoundError:
        print(f"{file} not found. Starting with empty stock.")


def save_data(file="inventory.json"):
    """
    Save current stock data to a JSON file.
    """
    with open(file, "w", encoding="utf-8") as f:
        json.dump(stock_data, f, indent=4)


def print_data():
    """
    Display all items and their quantities.
    """
    print("Items Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """
    Return a list of items with quantity below the given threshold.
    """
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    """
    Main execution function for testing inventory operations.
    """
    add_item("apple", 10)
    add_item("banana", 5)
    remove_item("apple", 3)
    remove_item("orange", 1)
    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())
    save_data()
    load_data()
    print_data()

    # Safe alternative to eval demonstration
    expr = "{'message': 'eval replaced safely'}"
    safe_result = ast.literal_eval(expr)
    print("Safe eval result:", safe_result)


if __name__ == "__main__":
    main()
