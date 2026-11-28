# 2.
# <p>Extend 'train_timetable.py' to use slicing. For every route, print the two cities with `route[1:3]` and the last two fields with `route[-2:]`. Then print the first three routes with `routes[:3]` and every second route with a step of 2. Hint: The end index of a slice is excluded, so `route[1:3]` stops before index 3.</p>



routes = (
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:30", 490, True),
    ("Girnar Express", "Ahmedabad", "Junagadh", "08:15", 320, False),
    ("Saurashtra Mail", "Rajkot", "Mumbai", "19:45", 780, True),
    ("Gujarat Queen", "Ahmedabad", "Surat", "17:30", 265, False),
    ("Shatabdi Express", "Ahmedabad", "Mumbai", "07:00", 490, True),
    ("Intercity Express", "Vadodara", "Ahmedabad", "09:20", 110, False)
)

# Print two cities and last two fields
print("========== ROUTE SLICING ==========")

for route in routes:
    print("Cities:", route[1:3])
    print("Last Two Fields:", route[-2:])

# First three routes
print("\nFirst Three Routes:")
print(routes[:3])

# Every second route
print("\nEvery Second Route:")
print(routes[::2])