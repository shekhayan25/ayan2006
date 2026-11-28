# 2.
# <p>Extend 'gym_members.py' to update values: raise the fee of every member from Ahmedabad by ₹200, mark one member inactive by changing the last field of their record, and change the city of another member to 'Rajkot'. Print the full list afterwards. Hint: In `members[2][3] = 1500`, the first index picks the record and the second picks the field. Constraint: Change values by index; do not rebuild the list.</p>


members = [
    ["Ayan", 21, "Ahmedabad", 1500, True],
    ["Yesh", 25, "Naroda", 1200, True],
    ["Jay", 23, "Ahmedabad", 1800, False],
    ["Priya", 22, "Nikol", 1500, True],
    ["Karan", 26, "Ahmedabad", 2000, True],
    ["Riya", 24, "Thaltej", 1300, False]
]


for member in members:
    if member[2] == "Ahmedabad":
        member[3] = member[3] + 200

members[1][4] = False


members[3][2] = "Rajkot"


print("Updated Gym Members List:")

for member in members:
    print(member)