# 1.
# <p>Create a file named 'gym_members.py' with a list called `members` holding 6 member records for a fictional gym in Ahmedabad.
# Each record is itself a list of mixed types: name (string), age (integer), city (string), monthly fee in ₹ (number) and active status (True or False).
#  Print one line per member showing every field, reading each field by its index.</p>



members = [
    ["Ayan", 21, "Ahmedabad", 1500, True],
    ["Yesh", 25, "Naroda", 1200, True],
    ["Jay", 23, "Maninagar", 1800, False],
    ["Priya", 22, "Nikol", 1500, True],
    ["Karan", 26, "Bopal", 2000, True],
    ["Riya", 24, "Thaltej", 1300, False]
]

for member in members:
    print("Name:", member[0],"Age:", member[1],"City:", member[2],  "Monthly Fee: ₹", member[3],"Active Status:", member[4])