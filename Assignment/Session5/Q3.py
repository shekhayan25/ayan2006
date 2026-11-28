# 3.
# <p>Add a 'meals' dictionary inside each room's dictionary in 'pg_room_register.py', with the keys 'breakfast', 'lunch' and 'dinner' set to True or False. Then print a monthly bill line for every occupied room: the rent plus ₹30 a day for breakfast, ₹60 for lunch and ₹60 for dinner, for a 30-day month. Hint: `rooms['R101']['meals']['lunch']` reads three levels deep.</p>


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

print("========== PG MONTHLY BILL ==========")

for room, details in rooms.items():

    if details["occupant"] != None:

        meal_cost = 0

        if details["meals"]["breakfast"] == True:
            meal_cost = meal_cost + 30

        if details["meals"]["lunch"] == True:
            meal_cost = meal_cost + 60

        if details["meals"]["dinner"] == True:
            meal_cost = meal_cost + 60

        monthly_meal_cost = meal_cost * 30

        total_bill = details["rent"] + monthly_meal_cost

        print(
            "Room:", room,
            "| Occupant:", details["occupant"],
            "| Monthly Bill: ₹", total_bill
        )