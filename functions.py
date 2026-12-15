''' FUNCTIONS
(1) DEFINE vs CALL
(2) Parameter vs Argument 
(3) Keyword & default arguments 
(4) Scope 

'''
print("========= DEFINE (parameter) vs CALL (argument) ==========")
# build in functions > print() type()
# Functions - reusable blok of code!
# Instead of block {} in JAVA, Python uses indentation!


# DEFINE - build (parameter)
def greet(a):
    print(f"how do you do, {a}")    # VOID Function


def greet(b):
    print(f"greeting is executed")  # Retun Function
    return f"Hi {b}"


# CALL - execute  (argument)
result1 = greet("bek")
print("result1:", result1)


result2 = greet("justin")
print("result2:", result2)
