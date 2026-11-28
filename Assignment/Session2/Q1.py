# 1.
# <p>Create a file named 'cricket_innings.py' with a list `overs` holding the runs scored in each of 20 overs by a fictional team, 'Sabarmati Strikers', with every value between 0 and 22. Use a for loop directly on the list to calculate and print the total score and the number of overs in which 10 or more runs were scored.</p>


# Sabarmati Strikers - 20 Overs
overs = [4, 6, 2, 8, 5, 10, 3, 7, 6, 4,
         8, 5, 9, 6, 3, 10, 7, 5, 8, 6]

total = 0
count = 0

# Calculate total score and count overs
for runs in overs:
    total = total + runs

    if runs >= 10:
        count = count + 1

print("Team: Sabarmati Strikers")
print("Total Score:", total)
print("Overs with 10 or more runs:", count)