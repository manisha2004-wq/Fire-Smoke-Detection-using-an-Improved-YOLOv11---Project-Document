def even(x):
    for i in range(1, x+1):
        if x%2==0:
            print("i")
def odd(x):
    for i in range(1,x+1):
        if x%2==0:
            print("i")
def fun(n):
    print("1. odd \n 2. even")
    op=int(input("enter your option:"))
    if op==1:
        odd(n)
    elif op==2:
        even(n)
    else:
        print("invalid option")
fun(int(input()))

