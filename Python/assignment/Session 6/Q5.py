# 5.
# Create a program that uses a while loop to print a pyramid star pattern with 4 rows, so the output looks like BookMyShow's seat rows:
# *
# ***
# *****
# *******<br><br><em><strong>Hint:</strong> Use two nested while loops: one for spaces, one for stars.</em>


row = 1

while row <= 4:
    space = 4 - row
    while space > 0:
        print(" ", end="")
        space = space - 1

    star = 1
    while star <= (2 * row - 1):
        print("*", end="")
        star = star + 1

    print()
    row = row + 1