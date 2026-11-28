# 2.
# <p>Add `issue_book(register, member, title, issue_day)` and `books_of(register, member)` to 'library_utils.py'. `issue_book` appends a dictionary with those four details to the `register` list, and `books_of` returns the titles issued to that member. In 'library_main.py', bring them in with `from library_utils import issue_book, books_of`, issue 5 books to 3 invented members and print each member's titles.</p>



def days_late(issue_day, return_day):

    total_days = return_day - issue_day

    if total_days > 14:
        return total_days - 14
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


register = []



issue_book(register, "Amit", "Python Basics", 1)
issue_book(register, "Amit", "Web Development", 2)

issue_book(register, "Rahul", "C Programming", 3)
issue_book(register, "Rahul", "Java Basics", 4)

issue_book(register, "Priya", "Database Management", 5)

print("========== LIBRARY BOOK REGISTER ==========")

print("Amit Books:", books_of(register, "Amit"))

print("Rahul Books:", books_of(register, "Rahul"))

print("Priya Books:", books_of(register, "Priya"))