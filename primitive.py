print("===== number =====")
# in JAVA, variable is a name storeage location!
# in Python, variable is named referance!

count = 100
count_type = type(count)
#  print("count:", count)
print(f"the count: {count} and type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)

print("===== string =====")
# METHODS: upper() lower() title() find() replace()


course = "AI Python FullStack"
result = type(course)                # courseni typeni aytadi
print(f'the result (1): {result}')

result = course.title()       # courseni titlelini aytadi
print(f"the result (2): {result}")

result = course.upper()      # course titlelini katta hafda yozib beradi
print(f"the result (3): {result}")


# replace asosiy titlega tasir qilmagan holda orgartiradi
result = course.replace("FullStack", "MasterClass")
print(f"the result (4): {result}")
