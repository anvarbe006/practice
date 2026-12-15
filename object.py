'''OBJECTS 
   (1) What is object 
   (2) Iterable objects & RANGE 
   (3) DICTIONARY
   (4) Error handling system
'''


import array  # package / module
import math   # package larni chaqirish
from math import ceil   # yahlit methodlarni chadirish

print("=======  What is object  ========")
#  An abject has state and method properties
#  everything is object in Python!

print(type("hello World"))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# paradigms => Functional programming & OOP
#  OOP CONCEPTS > Abstraction | Ecapsulation | Inheritence | Polimorphism
result1 = math.ceil(97.7)  # CALL
print("result1:", result1)

result2 = ceil(98.7)  # CALL
print("result2:", result2)
