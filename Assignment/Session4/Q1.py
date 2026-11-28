# 1.
# <p>Create a file named 'train_timetable.py' with a tuple `routes` holding 6 route tuples. Each route is a mixed tuple: train name (a fictional name), from city, to city, departure time as an 'HH:MM' string, distance in km (integer) and AC available (True or False). Use real Indian cities. Print each route as one readable line.</p>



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