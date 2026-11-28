# 4.
# <p>Finish 'tuition_fee_book.py' with a function `lists_to_dict(keys, values)` that returns the dictionary, but prints 'Lists differ in length' and returns an empty dictionary when the two lists have different lengths. Use it for `ledger`. Test with your 8 names and 8 fees, and with 8 names and 7 fees. Paste both outputs as a comment at the end of the file. Hint: `len()` works on lists.</p>


students = [
    "Amit", "Rahul", "Priya", "Meera",
    "Karan", "Neha", "Jay", "Riya"
]

fees = [1200, 1500, 1800, 1000, 2000, 2200, 900, 2500]

status = [
    "Paid", "Pending", "Paid", "Pending",
    "Paid", "Pending", "Paid", "Pending"
]

def lists_to_dict(keys, values):

    if len(keys) != len(values):
        print("Lists differ in length")
        return {}

    result = {}

    for i in range(len(keys)):
        result[keys[i]] = values[i]

    return result


print("========== TEST 1 ==========")

fee_book = lists_to_dict(students, fees)
print(fee_book)

print("\n========== TEST 2 ==========")

short_fees = [1200, 1500, 1800, 1000, 2000, 2200, 900]

fee_book2 = lists_to_dict(students, short_fees)
print(fee_book2)


