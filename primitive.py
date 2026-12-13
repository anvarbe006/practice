print("=====number=====")
# in JAVA, variable is a name storeage location!
# in Python, variable is named referance!

count = 100
count_type = type(count)
#  print("count:", count)
print(f"the count: {count} and type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)
