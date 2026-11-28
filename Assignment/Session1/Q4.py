# 4.
# <p>Finish 'gym_members.py' with a while-loop menu (1 Show all, 2 Update fee by name, 3 Remove by name, 4 Exit). Test by updating a member's fee to ₹1,800, removing one member, and removing the unknown name 'Zoya', which must print 'Mem


members = [
    ["Ayan", 21, "Ahmedabad", 1500, True],
    ["Yesh", 25, "Naroda", 1200, True],
    ["Jay", 23, "Ahmedabad", 1800, False],
    ["Priya", 22, "Nikol", 1500, True],
    ["Karan", 26, "Bopal", 2000, True],
    ["Riya", 24, "Thaltej", 1300, False]
]

while True:

    print("\n===== GYM MEMBERS MENU =====")
    print("1. Show All Members")
    print("2. Update Fee by Name")
    print("3. Remove by Name")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

   
    if choice == 1:
        for member in members:
            print(member)

   
    elif choice == 2:
        name = input("Enter member name: ")
        found = False

        for member in members:
            if member[0].lower() == name.lower():
                fee = int(input("Enter new fee: "))
                member[3] = fee
                found = True
                print("Fee updated successfully!")

        if found == False:
            print("Member not found!")

   
    elif choice == 3:
        name = input("Enter member name: ")
        found = False

        for member in members[:]:
            if member[0].lower() == name.lower():
                members.remove(member)
                found = True
                print("Member removed successfully!")

        if found == False:
            print("Member not found!")

    
    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")