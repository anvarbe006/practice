# Dunder __builtins__, __init__
# dunder pathonning ichki qurilish mehanizimi
# __builtins__lar paythonning system variablelari
# __init__ paythonning methodlari
message = "Python: everything is object!"
print(message)

result = type(message)  # yozilgan valuelarni typeni anniqlab beradi
print("result", result)


'''
In Python, there are builtin tools:
1 TYPES => int float str list dict
2 FUNCTIONS => print() len() input() type() str() int()
3 CONSTANTS => True False None 
'''
print(dir(__builtins__))
