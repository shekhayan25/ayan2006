# 3.
# <p>Finish 'society_register.py' with a report that loops through `register.items()` and the flats inside each wing. For every wing, print the flats, the total dues, the total paid and the outstanding amount, followed by the outstanding amount for the whole society. Run it on your 6 flats and 5 payments and paste the output as a comment at the end of the file. Hint: A flat with no payments yet has no 'payments' key, so check `'payments' in details` first.</p>




# Function to add flat
def add_flat(register, wing, flat, owner, due):

    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        "owner": owner,
        "due": due
    }


# Function to record payment
def record_payment(register, wing, flat, month, amount):

    if wing in register and flat in register[wing]:

        if "payments" not in register[wing][flat]:
            register[wing][flat]["payments"] = {}

        register[wing][flat]["payments"][month] = amount

    else:
        print("Flat not found")


# Main dictionary
register = {}

print("SOCIETY FLAT REGISTRATION")
print("Enter 'done' in wing name to stop.")

# Add 6 flats
while True:

    wing = input("\nEnter Wing Name: ")

    if wing.lower() == "done":
        break

    flat = input("Enter Flat Number: ")
    owner = input("Enter Owner Name: ")
    due = int(input("Enter Due Amount: "))

    add_flat(register, wing, flat, owner, due)


# Record 5 payments
record_payment(register, "A", "101", "January", 1000)
record_payment(register, "A", "101", "February", 500)
record_payment(register, "A", "102", "January", 1000)
record_payment(register, "B", "201", "January", 1500)
record_payment(register, "C", "301", "January", 500)


# Society Payment Report
print("\n========== SOCIETY PAYMENT REPORT ==========")

society_due = 0
society_paid = 0

for wing, flats in register.items():

    wing_due = 0
    wing_paid = 0

    print("\nWing:", wing)

    for flat, details in flats.items():

        due = details["due"]

        if "payments" in details:
            paid = sum(details["payments"].values())
        else:
            paid = 0

        outstanding = due - paid

        wing_due = wing_due + due
        wing_paid = wing_paid + paid

        print("\nFlat:", flat)
        print("Owner:", details["owner"])
        print("Due:", due)
        print("Paid:", paid)
        print("Outstanding:", outstanding)

    wing_outstanding = wing_due - wing_paid

    print("\nTotal Wing Due:", wing_due)
    print("Total Wing Paid:", wing_paid)
    print("Wing Outstanding:", wing_outstanding)

    society_due = society_due + wing_due
    society_paid = society_paid + wing_paid


print("\n========== WHOLE SOCIETY ==========")

print("Total Due:", society_due)
print("Total Paid:", society_paid)
print("Total Outstanding:", society_due - society_paid)


