# 4.
# <p>Finish 'tiffin_delivery_desk.py' with a loop that takes 3 orders and prints a bill for each: order ID, distance, bags, free tiffins, delivery charge, discount and total at ₹70 for each paid tiffin. Test with a customer at (3, 4) for 10 tiffins, at (12, 5) for 23 tiffins and at (0, 0) for 1 tiffin. Paste the outputs as a comment at the end of the file; the random parts will differ on every run.</p>



import math
import random

for i in range(1, 4):

    print("\n========== TIFFIN ORDER", i, "==========")

    x = int(input("Enter customer X coordinate (0-20): "))
    y = int(input("Enter customer Y coordinate (0-20): "))

    tiffins = int(input("Enter number of tiffins (1-40): "))

    # Calculate distance
    distance = math.sqrt(x**2 + y**2)

    # Calculate bags and free tiffins
    free_tiffins = math.floor(tiffins / 5)

    total_tiffins = tiffins + free_tiffins

    bags = math.ceil(total_tiffins / 4)

    # Calculate delivery charge
    if distance <= 5:
        delivery_charge = 0
    else:
        delivery_charge = math.ceil(distance) * 10

    # Generate order ID
    order_id = random.randint(1000, 9999)

    # Lucky draw
    lucky_value = random.random()

    if lucky_value < 0.2:
        discount = 50
    else:
        discount = 0

    # Calculate bill
    food_amount = tiffins * 70

    total = food_amount + delivery_charge - discount

    print("\n========== ORDER BILL ==========")

    print("Order ID: TF-" + str(order_id))
    print("Distance:", round(distance, 1), "km")
    print("Bags Needed:", bags)
    print("Free Tiffins:", free_tiffins)
    print("Delivery Charge: ₹", delivery_charge)
    print("Discount: ₹", discount)
    print("Total Amount: ₹", total)