# 3.
# <p>Finish the program by adding the constant `LOAN_DAYS = 14` to 'library_utils.py' and using it inside `days_late`. In 'library_main.py', switch to `import library_utils as lib` and add a while-loop menu (1 Issue book, 2 Return book and show fine, 3 Exit). Test a return on time, a return 7 days late and a return 30 days late. Paste the outputs as a comment at the end of 'library_main.py'. Hint: `as lib` gives the module a short name, used like `lib.LOAN_DAYS`.</p>


LOAN_DAYS = 14


def days_late(issue_day, return_day):

    total_days = return_day - issue_day

    if total_days > LOAN_DAYS:
        return total_days - LOAN_DAYS
    else:
        return 0


def fine_amount(late_days, per_day=2):

    return late_days * per_day


def issue_book(register, member, title, issue_day):

    book = {
        "member": member,
        "title": title,
        "issue_day": issue_day
    }

    register.append(book)


def books_of(register, member):

    titles = []

    for book in register:
        if book["member"] == member:
            titles.append(book["title"])

    return titles


import Q3 as lib

register = []

while True:

    print("\n========== LIBRARY MENU ==========")
    print("1. Issue Book")
    print("2. Return Book and Show Fine")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        member = input("Enter Member Name: ")
        title = input("Enter Book Title: ")
        issue_day = int(input("Enter Issue Day: "))

        lib.issue_book(register, member, title, issue_day)

        print("Book Issued Successfully!")

    elif choice == 2:

        issue_day = int(input("Enter Issue Day: "))
        return_day = int(input("Enter Return Day: "))

        late = lib.days_late(issue_day, return_day)

        fine = lib.fine_amount(late)

        print("Days Late:", late)
        print("Fine Amount: ₹", fine)

    elif choice == 3:

        print("Thank you for using Library System!")
        break

    else:

        print("Invalid choice! Please select 1, 2 or 3.")


