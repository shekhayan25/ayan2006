# 3.
# <p>Finish 'canteen_lambdas.py' with a function `order_total(prices)` that uses `reduce()` with a lambda to add up the prices of an order, and a second lambda with a conditional expression that takes ₹15 off only when the total is above ₹200. Test with orders totalling ₹180, ₹200 and ₹260, and paste the outputs as a comment at the end of the file. Hint: Import it with `from functools import reduce`. Constraint: Each lambda must hold one expression only.</p>


from functools import reduce

def order_total(prices):

    total = reduce(lambda a, b: a + b, prices)

    discount = lambda amount: amount - 15 if amount > 200 else amount

    final_amount = discount(total)

    return final_amount


# Order 1: Total ₹180
order1 = [50, 60, 70]

# Order 2: Total ₹200
order2 = [80, 60, 60]

# Order 3: Total ₹260
order3 = [100, 80, 80]

print("========== CANTEEN ORDER BILL ==========")

print("Order 1 Final Amount: ₹", order_total(order1))
print("Order 2 Final Amount: ₹", order_total(order2))
print("Order 3 Final Amount: ₹", order_total(order3))


