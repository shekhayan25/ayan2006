# 4.
# <p>Finish 'cricket_innings.py' by printing the over number in which the running total first reached 50, 100 and 150, or 'not reached' when it never did. Run the program for your 20-over list and for a second list of only 8 overs, so that it works with any list length. Paste both outputs as a comment at the end of the file. Hint: Use `len(overs)` instead of the number 20.</p>



overs = [4, 6, 2, 8, 5, 10, 3, 7, 6, 4,
         8, 5, 9, 6, 3, 10, 7, 5, 8, 6]

total = 0

over_50 = "not reached"
over_100 = "not reached"
over_150 = "not reached"

for i in range(len(overs)):
    total = total + overs[i]

    if total >= 50 and over_50 == "not reached":
        over_50 = i + 1

    if total >= 100 and over_100 == "not reached":
        over_100 = i + 1

    if total >= 150 and over_150 == "not reached":
        over_150 = i + 1

print("50 Runs:", over_50)
print("100 Runs:", over_100)
print("150 Runs:", over_150)



overs = [4, 6, 2, 8, 5, 10, 3, 7]

total = 0

over_50 = "not reached"
over_100 = "not reached"
over_150 = "not reached"

for i in range(len(overs)):
    total = total + overs[i]

    if total >= 50 and over_50 == "not reached":
        over_50 = i + 1

    if total >= 100 and over_100 == "not reached":
        over_100 = i + 1

    if total >= 150 and over_150 == "not reached":
        over_150 = i + 1

print("\n8 Overs Result:")
print("50 Runs:", over_50)
print("100 Runs:", over_100)
print("150 Runs:", over_150)


