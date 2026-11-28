# 3.
# <p>Add a clean-up step to 'gym_members.py' that removes every inactive member from `members` using `remove()`, then removes the record at index 0 using `pop()` and prints it as 'Removed: ...'. Make at least 2 members inactive before testing. Hint: Removing items while looping over the same list skips elements, so loop over a copy such as `members[:]` or first collect the records to remove.</p>



members = [
    ["Ayan", 21, "Ahmedabad", 1500, True],
    ["Yesh", 25, "Naroda", 1200, False],
    ["Jay", 23, "Ahmedabad", 1800, False],
    ["Priya", 22, "Nikol", 1500, True],
    ["Karan", 26, "Bopal", 2000, True],
    ["Riya", 24, "Thaltej", 1300, False]
]


for member in members[:]:
    if member[4] == False:
        members.remove(member)


removed_member = members.pop(0)

print("Removed:", removed_member)


print("\nRemaining Gym Members:")

for member in members:
    print(member)