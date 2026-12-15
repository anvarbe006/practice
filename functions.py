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

print("========= Keyword & default arguments ==========")

# DEFINE


def give_greet(name, age=22):  # age=22 => default argument
    print("give_greet is executed")
    return f"HI {name}, you are {age} years old!"


result3 = give_greet(name="Justin", age=28)  # keyword argument
print("result3:", result3)

result4 = give_greet("Jone")  # no need age because it is default in parameter
print("result4:", result4)


print("========= Scope ==========")
b = 1000   # 3 izlash


def calculate(a, b):   # 2 izlash
    c = a * b   # 1 izlash
    print(f"the c value: {c}")


# CALL
calculate(5, 30)
