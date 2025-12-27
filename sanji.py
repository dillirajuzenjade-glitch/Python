f=open("emma.text","w")
print(f.write("this is pugazhmani "))

f=open("emma.text","r")
print(f.read())



try:
    x=1/0
except ZeroDivisionError:
    print("cannot divide by zero")
finally:
    print("code will write")