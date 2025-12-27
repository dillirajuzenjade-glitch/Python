# decorator
def decorator(func):
    def wrapper():
        print("before")
        func()
        print("after")
    return wrapper

@decorator
def say_bye():
    print("hello")

say_bye()

#generators

def countdown(n):
    while n > 0 :
        yield n
        n -= 1

for i in countdown(5):
    print(i)

#metaclass

class MyMeta(type):
    def __new__(cls,name,bases,dct):
        print(f"create a class{name}")
        return super().__new__(cls,name,bases,dct)
class Myclass(metaclass=MyMeta):
    pass

