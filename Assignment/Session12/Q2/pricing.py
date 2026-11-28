# 2.
# <p>Add a module `pricing.py` to the `hardware_shop` package with `gst_amount(price, rate=18)` and `cart_total(inventory, cart)`, where `cart` is a dictionary of item name to quantity bought. `cart_total` returns the total including GST, rounded to 2 decimals, and prints a message and skips any cart item missing from the inventory. Import `pricing` in 'run_shop.py' and print the total for a cart of 3 items. Constraint: Use an `if ... in` check; do not use try/except.</p>



def gst_amount(price, rate=18):
    return price * rate / 100


def cart_total(inventory, cart):
    total = 0

    for name, qty in cart.items():

        if name in inventory:
            price = inventory[name]["price"]

            amount = price * qty
            gst = gst_amount(amount)

            total = total + amount + gst

        else:
            print(name, "is not available in inventory.")

    return round(total, 2)
