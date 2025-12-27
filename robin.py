try:
    x=1/10
except ZeroDivisionError :
    print("cannot divide by zero")
finally :
    print("this will always run !!!")