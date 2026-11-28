# 3.
# <p>Write a function `reschedule(routes, index, new_time)` in 'train_timetable.py' that returns a new `routes` tuple in which only the route at that index has the new departure time. If the index is not valid, print 'Invalid route number' and return `routes` unchanged. Print the old and new tuples to show the change. Constraint: Do not assign to a tuple; convert with `list()` and back with `tuple()`.</p>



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


# Old Routes
print("Old Routes:")
print(routes)

# Update departure time of route at index 2
new_routes = reschedule(routes, 2, "21:30")

print("\nNew Routes:")
print(new_routes)

# Test invalid index
reschedule(routes, 8, "22:00")