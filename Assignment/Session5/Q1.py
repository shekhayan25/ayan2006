# 1.
# <p>Build a nested dictionary named `rooms` in a file named 'pg_room_register.py' for 6 rooms of a fictional PG in Surat. Each key is a room number such as 'R101', and each value is a dictionary with 'occupant' (a name or None), 'rent' (₹4,000 to ₹9,000) and 'sharing' (1, 2 or 3). Loop with `items()` and print one line per room showing the room, the occupant or 'Vacant', and the rent.</p>



rooms = {
    "R101": {"occupant": "Amit", "rent": 5000, "sharing": 2},
    "R102": {"occupant": None, "rent": 4000, "sharing": 3},
    "R103": {"occupant": "Meera", "rent": 8000, "sharing": 1},
    "R104": {"occupant": "Rahul", "rent": 6000, "sharing": 2},
    "R105": {"occupant": None, "rent": 4500, "sharing": 3},
    "R106": {"occupant": "Priya", "rent": 9000, "sharing": 1}
}

print("========== PG ROOM REGISTER ==========")

for room, details in rooms.items():
    occupant = details["occupant"]

    if occupant == None:
        occupant = "Vacant"

    print("Room:", room, "| Occupant:", occupant,
          "| Rent: ₹", details["rent"])