# 4.
# <p>Finish 'pg_room_register.py' by asking the user for a room number and printing that room's occupant and monthly bill, or 'Vacant' for a vacant room. Test with a vacant room, an occupied room with all three meals, and 'R999', which must print 'Room not found'. Paste the three outputs as a comment at the end of the file. Hint: Check `if room in rooms:` before reading the key. Constraint: Do not use try/except.</p>


rooms = {
    "R101": {
        "occupant": "Amit",
        "rent": 5000,
        "sharing": 2,
        "meals": {
            "breakfast": True,
            "lunch": True,
            "dinner": False
        }
    },
    "R102": {
        "occupant": None,
        "rent": 4000,
        "sharing": 3,
        "meals": {
            "breakfast": True,
            "lunch": False,
            "dinner": True
        }
    },
    "R103": {
        "occupant": "Meera",
        "rent": 8000,
        "sharing": 1,
        "meals": {
            "breakfast": True,
            "lunch": True,
            "dinner": True
        }
    },
    "R104": {
        "occupant": "Rahul",
        "rent": 6000,
        "sharing": 2,
        "meals": {
            "breakfast": False,
            "lunch": True,
            "dinner": True
        }
    },
    "R105": {
        "occupant": None,
        "rent": 4500,
        "sharing": 3,
        "meals": {
            "breakfast": True,
            "lunch": True,
            "dinner": True
        }
    },
    "R106": {
        "occupant": "Priya",
        "rent": 9000,
        "sharing": 1,
        "meals": {
            "breakfast": True,
            "lunch": False,
            "dinner": True
        }
    }
}

room = input("Enter Room Number: ")

if room in rooms:

    details = rooms[room]

    if details["occupant"] == None:
        print("Vacant")

    else:
        meal_cost = 0

        if details["meals"]["breakfast"] == True:
            meal_cost = meal_cost + 30

        if details["meals"]["lunch"] == True:
            meal_cost = meal_cost + 60

        if details["meals"]["dinner"] == True:
            meal_cost = meal_cost + 60

        monthly_meal_cost = meal_cost * 30

        total_bill = details["rent"] + monthly_meal_cost

        print("Room:", room)
        print("Occupant:", details["occupant"])
        print("Monthly Bill: ₹", total_bill)

else:
    print("Room not found")


