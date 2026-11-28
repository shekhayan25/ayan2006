# 2.
# <p>Extend 'cricket_innings.py' to loop with `range(len(overs))` and print 'Over N: runs' for every over, with N starting at 1. Then print the over number with the highest runs and the over number with the lowest runs; for a tie, report the first one. Constraint: Do not use `max()`, `min()`, `sum()` or `enumerate()`; use a loop and indexing.</p>


overs = [4, 6, 2, 8, 5, 10, 3, 7, 6, 4,
         8, 5, 9, 6, 3, 10, 7, 5, 8, 6]

# Print runs of every over
for i in range(len(overs)):
    print("Over", i + 1, ":", overs[i])


highest = overs[0]
lowest = overs[0]

highest_over = 1
lowest_over = 1


for i in range(len(overs)):

    if overs[i] > highest:
        highest = overs[i]
        highest_over = i + 1

    if overs[i] < lowest:
        lowest = overs[i]
        lowest_over = i + 1

print("\nHighest Runs:", highest)
print("Highest Runs Over:", highest_over)

print("\nLowest Runs:", lowest)
print("Lowest Runs Over:", lowest_over)