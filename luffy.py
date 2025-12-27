paul=lambda x,b :x*b
print(paul(5,6))


#map
number=[1,2,3,4]
num1=list(map(lambda a:a**2,number))
print(num1)


#filter
number=[1,2,3,4,5]
even=list(filter(lambda a: a % 2==0,number))
print(even)


#reduce
from functools import reduce
numbers=[1,2,3,4,5,6]
total=reduce(lambda a,y :a+y , numbers)
print(total)


import math
print(math.sqrt(32))


def add(a,b):
  return a*b
import luffy
print(luffy.add(5,8))

