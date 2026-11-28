# 4.
# <p>Finish 'train_timetable.py' with a function `fare(route)` that returns the fare rounded to 2 decimals: distance x ₹1.20 for non-AC and distance x ₹2.10 for AC. Print a fare table with train name, from city, to city and fare for all 6 routes. Test `reschedule` with index 2 and index 8 and paste all outputs as a comment at the end of the file.</p>




routes = (
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:30", 490, True),
    ("Girnar Express", "Ahmedabad", "Junagadh", "08:15", 320, False),
    ("Saurashtra Mail", "Rajkot", "Mumbai", "19:45", 780, True),
    ("Gujarat Queen", "Ahmedabad", "Surat", "17:30", 265, False),
    ("Shatabdi Express", "Ahmedabad", "Mumbai", "07:00", 490, True),
    ("Intercity Express", "Vadodara", "Ahmedabad", "09:20", 110, False)
)


# Reschedule Function
def reschedule(routes, index, new_time):

    if index < 0 or index >= len(routes):
        print("Invalid route number")
        return routes

    temp = list(routes)

    selected_route = list(temp[index])
    selected_route[3] = new_time

    temp[index] = tuple(selected_route)

    return tuple(temp)


# Test Reschedule
print("========== RESCHEDULE TEST ==========")

old_routes = routes
new_routes = reschedule(routes, 2, "21:30")

print("Old Routes:")
print(old_routes)

print("\nNew Routes:")
print(new_routes)

# Invalid index test
invalid_routes = reschedule(routes, 8, "22:00")


# Fare Function
def fare(route):

    distance = route[4]

    if route[5] == True:
        amount = distance * 2.10
    else:
        amount = distance * 1.20

    return round(amount, 2)


# Print Fare Table
print("\n========== TRAIN FARE TABLE ==========")

print("Train Name | From City | To City | Fare")

for route in routes:

    print(
        route[0], "|",
        route[1], "|",
        route[2], "| ₹",
        fare(route)
    )


