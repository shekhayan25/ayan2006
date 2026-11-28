# 2.
# <p>Add a function `record_payment(register, wing, flat, month, amount)` to 'society_register.py' that creates a 'payments' dictionary inside the flat's dictionary on the first payment, then stores month: amount in it. Print 'Flat not found' for an unknown wing or flat. Record 5 payments, including two months for one flat and one for a flat that does not exist. Constraint: Do not use try/except.</p>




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

# Input 6 flats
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


# Display register
print("\n========== SOCIETY REGISTER ==========")

for wing, flats in register.items():

    print("\nWing:", wing)

    for flat, details in flats.items():
        print("Flat:", flat)
        print("Details:", details)
