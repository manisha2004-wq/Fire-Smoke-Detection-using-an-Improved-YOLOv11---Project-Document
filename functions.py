
#1
def dec(func):
    def inner(x,y):
        print("starting this function")
        func(x,y)
        print(f"Func:{func}")
        print(f"Inner:{inner}")
    return inner
@dec
def fun(a,b):
        print(a,b)
        print(a+b)
        print(f"fun:{fun}")
fun(10,20)


#2
def dec1(func):
    def inner(x,y):
        func(x*y,x/y)
        print("ending the function")
    return inner
@dec1
def fun1(a,b):
    print(a,b)
    print(a+b)
fun1(10,20)  #here when we give positional arguments it will get errors so we can write in 2 different types
                   # 1. in inner() we can write a,b i.e inner(a,b), 2.or we can write inner(*args,**kwargs)

#3
def Dec(func):
    def inner(x,y):
        if isinstance(x,str) and isinstance(y,str):
            print("sending string")
            func(x,y)
    return inner
@Dec
def fun(a,b):
    print(a+b)
fun("Hello","Hii")

#4
def Dec1(func1):
    def inner(x,y):
        if isinstance(x,int) and isinstance(y,int):
            print("sending integers")
            func1(x,y)
    return inner
@Dec1
def fun1(a,b):
    print(a+b)
fun1(10,20)

#5
def Dec2(func2):
    def inner(x,y):
        if isinstance(x,str) and isinstance(y,int):
            print("invalid inputs")
            func2(x,y)
    return inner
@Dec2
def fun2(a,b):
    print(a+b)
fun2("Hii",10)

# instead of writing 3 different functions we write these 3 conditions in 1 function using if-elif-else conditions

