# 4.
# <p>Finish 'kirana_bill.py' by building a list `premium_items` with the names of items priced above ₹100, arranging it A to Z with `.sort()`, and printing it under 'Premium items'. Make sure at least 3 of your items cost more than ₹100. Run the whole program and paste the output as a comment at the end of the file. Hint: `.sort()` returns None, so write `premium_items.sort()` on its own line.</p>


items = ["Rice", "Wheat", "Sugar", "Milk",
         "Oil", "Tea", "Salt", "Soap"]

prices = [149.5, 142.75, 45.0, 30.0,
          112.75, 185.5, 20.0, 135.0]

qty = [2, 3, 2, 4, 1, 2, 3, 2]

line_totals = []
total = 0
total_gst = 0


for item, price, quantity in zip(items, prices, qty):

    amount = price * quantity
    gst = amount * 5 / 100

    gst_amount = round(amount + gst, 2)
    gst_value = round(gst_amount - round(amount, 2), 2)

    line_totals.append(gst_amount)

    total = total + gst_amount
    total_gst = total_gst + gst_value

    print(item, "| Price:", price,
          "| Qty:", quantity,
          "| Amount: ₹", gst_amount)

print("---------------------------------")
print("Total GST: ₹", round(total_gst, 2))
print("Total Bill: ₹", round(total, 2))



combined = list(zip(line_totals, items))
sorted_items = sorted(combined, reverse=True)

print("\n===== TOP 3 COSTLIEST ITEMS =====")

for amount, name in sorted_items[:3]:
    print(name, ": ₹", amount)



premium_items = []

for item, price in zip(items, prices):
    if price > 100:
        premium_items.append(item)

premium_items.sort()

print("\n===== PREMIUM ITEMS =====")

for item in premium_items:
    print(item)


