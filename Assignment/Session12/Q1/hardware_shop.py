# 1.
# <p>Create a package folder named `hardware_shop` with an empty `__init__.py` and a module `stock.py`. In `stock.py` write `add_item(inventory, name, qty, price)`, which stores name: {'qty': qty, 'price': price} in a dictionary, and `low_stock(inventory, limit=5)`, which returns the names of items with quantity at or below the limit. In 'run_shop.py', saved next to the folder, import `stock` from the package, add 6 fictional items and print the low-stock names. Hint: Run 'run_shop.py' from the folder that contains `hardware_shop`.</p>



from .stock import add_item, low_stock

shop_name = "Ayan Hardware Store"



from hardware_shop import add_item, low_stock, gst_amount, cart_total, shop_name

inventory = {}

# Add 6 items
add_item(inventory, "Keyboard", 3, 800)
add_item(inventory, "Mouse", 10, 400)
add_item(inventory, "Monitor", 4, 7500)
add_item(inventory, "Printer", 2, 5500)
add_item(inventory, "USB Cable", 15, 150)
add_item(inventory, "Headphones", 5, 1200)

print("Welcome to", shop_name)

print("\nLow Stock Items:")
print(low_stock(inventory))

# Cart 1: Valid cart
cart1 = {
    "Keyboard": 2,
    "Mouse": 1,
    "USB Cable": 3
}

print("\nCart 1 Total:")
print("₹", cart_total(inventory, cart1))

# Cart 2: Contains unavailable item
cart2 = {
    "Monitor": 1,
    "HDMI Cable": 2
}

print("\nCart 2 Total:")
print("₹", cart_total(inventory, cart2))


