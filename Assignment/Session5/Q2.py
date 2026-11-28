# 2.
# <p>Extend 'pg_room_register.py' to update values in place: raise the rent of every room with sharing 1 by 10% (rounded to a whole rupee with `round()`), change the occupant of 'R103' to a new name, and set one occupied room's occupant back to None. Print the register before and after the changes. Hint: A nested value needs two keys, like `rooms['R103']['occupant'] = 'Meera'`.</p>


rooms = {
    "R101": {"occupant": "Amit", "rent": 5000, "sharing": 2},
    "R102": {"occupant": None, "rent": 4000, "sharing": 3},
    "R103": {"occupant": "Meera", "rent": 8000, "sharing": 1},
    "R104": {"occupant": "Rahul", "rent": 6000, "sharing": 2},
    "R105": {"occupant": None, "rent": 4500, "sharing": 3},
    "R106": {"occupant": "Priya", "rent": 9000, "sharing": 1}
}

print("========== BEFORE UPDATE ==========")

for room, details in rooms.items():
    occupant = details["occupant"]

    if occupant == None:
        occupant = "Vacant"

    print(room, "|", occupant, "| Rent: ₹", details["rent"])

# Increase rent by 10% for single-sharing rooms
for room, details in rooms.items():
    if details["sharing"] == 1:
        details["rent"] = round(details["rent"] * 1.10)

# Change occupant of R103
rooms["R103"]["occupant"] = "Karan"

# Make R104 vacant
rooms["R104"]["occupant"] = None

print("\n========== AFTER UPDATE ==========")

for room, details in rooms.items():
    occupant = details["occupant"]

    if occupant == None:
        occupant = "Vacant"

    print(room, "|", occupant, "| Rent: ₹", details["rent"])