
"""
wapp to gat the number from the user find febonaci series
wapp to find onle number and print armstrong number between 1 to 1000.
wapp to find onle number and print prime number  between 1 to 500.
wapp to get number form the user and find factorial 
wapp to gat number form the user and sum of the digit like : 123 the answer is 6.

"""



n = int(input("Enter no: "))

a=0
b=1

for i in range(n):
    print(a,end="")
    c=a+b
    a=b
    b=c

print()



for num in range(1, 1001):
    t = num
    sum = 0

    while t > 0:
        a = t % 10
        sum = sum + (a ** 3)
        t = t // 10

    if sum == num:
        print(num, end=" ")



print()


"""
wapp to gat the number from the user find febonaci series
wapp to find onle number and print armstrong number between 1 to 1000.
wapp to find onle number and print prime number  between 1 to 500.
wapp to get number form the user and find factorial 
wapp to gat number form the user and sum of the digit like : 123 the answer is 6.

"""



n = int(input("Enter no: "))

a=0
b=1

for i in range(n):
    print(a,end="")
    c=a+b
    a=b
    b=c

print()



for num in range(1, 1001):
    t = num
    sum = 0

    while t > 0:
        a = t % 10
        sum = sum + (a ** 3)
        t = t // 10

    if sum == num:
        print(num, end=" ")



print()


