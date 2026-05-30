#1

def my_decorator(func):
    def wrapper():
        print("Function is starting")
        func()
        print("Function is done")
    return wrapper

@my_decorator
def greet():
    print("Hello!")
greet()


#2

import functools
def dec(func):
    @functools.wraps(func)
    def Inner():
        fun()
    return Inner
@dec
def fun():
    """This is Doc String"""
    print("Hello")
print(fun.__doc__)
print(fun.__name__)

#3
import time
#time.sleep(10)
#time.now()
#time.asctime()

#4
def timer(func):
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        #start=time.asctime()
        start=time.time()
        print("started: ",start)
        print(f"sum: {func(*args,**kwargs)}")
        #end=time.asctime().split()
        end=time.time()
        print(f"end: {end}")
        print("Time taken: ",end-start)
    return wrapper
@timer
def add(x,y):
    """This is a Doc String"""
    su=0
    for i in range(1,x+y+1):
        su+=i
    return su
add(100000,200000)
print(add.__doc__)
print(time.asctime())
print(list(time.asctime().split()))



