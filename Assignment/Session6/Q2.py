# 2.
# <p>Add a list `status` of 8 strings, each 'Paid' or 'Pending', to 'tuition_fee_book.py'. Build a dictionary `paid_status` from `students` and `status` using a for loop with `range(len(students))` instead of `zip()`. Then print the names of all students whose status is 'Pending'. Hint: Add each pair with `paid_status[students[i]] = status[i]`.</p>




students = [
    "Amit", "Rahul", "Priya", "Meera",
    "Karan", "Neha", "Jay", "Riya"
]

fees = [1200, 1500, 1800, 1000, 2000, 2200, 900, 2500]

status = [
    "Paid", "Pending", "Paid", "Pending",
    "Paid", "Pending", "Paid", "Pending"
]

fee_book = dict(zip(students, fees))

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

print("========== PENDING STUDENTS ==========")

for name, payment in paid_status.items():
    if payment == "Pending":
        print(name)