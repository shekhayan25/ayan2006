
from hardware_shop import stock, pricing

inventory = {}

stock.add_item(inventory, "Keyboard", 3, 800)
stock.add_item(inventory, "Mouse", 10, 400)
stock.add_item(inventory, "Monitor", 4, 7500)
stock.add_item(inventory, "Printer", 2, 5500)
stock.add_item(inventory, "USB Cable", 15, 150)
stock.add_item(inventory, "Headphones", 5, 1200)

print("Low Stock Items:")
print(stock.low_stock(inventory))

cart = {
    "Keyboard": 2,
    "Mouse": 1,
    "USB Cable": 3
}

print("\nCart Total Including GST:")
print("₹", pricing.cart_total(inventory, cart))
