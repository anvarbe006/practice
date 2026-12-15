# print("===== number =====")
# in JAVA, variable is a name storeage location!
# in Python, variable is named REFERANCE!

# count = 100
# count_type = type(count)
# print("count:", count)
# print(f"the count: {count} and type: {count_type}")

# result1 = count.bit_count()  # method
# result2 = count.numerator  # state
# print(result1, result2)

# print("===== string =====")
# METHODS: upper() lower() title() find() replace()


# course = "AI Python FullStack"
# result = type(course)                # courseni typeni aytadi
# print(f'the result (1): {result}')

# result = course.title()       # courseni titlelini aytadi
# print(f"the result (2): {result}")

# result = course.upper()      # course titlelini katta hafda yozib beradi
# print(f"the result (3): {result}")


# replace asosiy titlega tasir qilmagan holda orgartiradi
# result = course.replace("FullStack", "MasterClass")
# print(f"the result (4): {result}")


print("===== boolean =====")
# functions => type() input() bool() int() str()

y = input("give your value for y: ")
print("y:", y)

result = y.isnumeric()
print(f"the value is numeric: {result}")


# THUTHY vs FALSY value
# TRUTHY: true 100 -100 "MIT"
# FALSY: False 0 " " None

# test_falsy = "" or False or None or 0
# print("the test_falsy:", bool(test_falsy))

# test_truthy = "MIT"
# print("the test_truthy:", bool(test_truthy))
