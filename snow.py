# Decorator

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


#Generators

def countdown(n):
    while n>0:
        yield n
        n -=1

for i in countdown(3):
    print(i)

#Mymeta

class MyMeta(type):
    def __new__(cls,name,bases,dct):
        print(f"creating class{name}")
        return super().__new__(cls,name,bases,dct)
class Myclass(metaclass=MyMeta):
    pass