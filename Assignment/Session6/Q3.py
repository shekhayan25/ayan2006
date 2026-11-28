# 3.
# <p>Combine the two dictionaries in 'tuition_fee_book.py' into one nested dictionary `ledger`, where each student maps to {'fee': ..., 'status': ...}. Build it with a loop over `fee_book.items()`. Print the total pending amount in ₹ and the number of students who have paid.</p>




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

ledger = {}

for name, fee in fee_book.items():
    ledger[name] = {
        "fee": fee,
        "status": paid_status[name]
    }

print("========== TUITION LEDGER ==========")

for name, details in ledger.items():
    print(name, ":", details)

pending_amount = 0
paid_count = 0

for name, details in ledger.items():

    if details["status"] == "Pending":
        pending_amount = pending_amount + details["fee"]

    elif details["status"] == "Paid":
        paid_count = paid_count + 1

print("\nTotal Pending Amount: ₹", pending_amount)
print("Number of Paid Students:", paid_count)