# 3.
# <p>Add a list `cumulative` to 'cricket_innings.py' that holds the running total after each over, built with a loop over `range(len(overs))` and `append()`. Print each over's running total next to its runs. Hint: For index `i` above 0, the running total is `cumulative[i - 1] + overs[i]`; the first over is just `overs[0]`.</p>


overs = [4, 6, 2, 8, 5, 10, 3, 7, 6, 4,
         8, 5, 9, 6, 3, 10, 7, 5, 8, 6]

cumulative = []


for i in range(len(overs)):

    if i == 0:
        cumulative.append(overs[0])

    else:
        total = cumulative[i - 1] + overs[i]
        cumulative.append(total)


print("Over\tRuns\tRunning Total")

for i in range(len(overs)):
    print(i + 1, "\t", overs[i], "\t", cumulative[i])