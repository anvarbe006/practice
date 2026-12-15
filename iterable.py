print("=======  Iterable objects & RANGE  ========")
# Iterable objects > string dict tuple list range map filter

#  harfma harf iterate qilish
# text = "MIT"
# for letter in text:
#     print(f"the letter: {letter}")

range_obj = range(3)  # boshlanğit qiymat 0 [0, 3] oxiri 3 ozi kirmaydi
print("range_obj:", range_obj)
for letter in "MIT":
    print(f"the letter: {letter}")
for ele in range_obj:
    print(f"element: {ele}")


print("=======  DICTIONARY  ========")
#  Dictionary is JSO object
person = {"name": "justin", 'age': 25, "single": True}
person_obj = dict(name="Justin", age=25, single=True)
print(f"the person: {person}")
print(f"the person_obj: {person_obj}")

#  method: get()
#  name = person-obj["name"]
name = person_obj.get("name")  # bor valueni ozini qaytaradi
hobby = person_obj.get("hobby")  # yoq valueni None qaytaradi
balance = person_obj.get("balance", 0)  # yoq varablega value qoshish
print(f"the name: {name}, hobby: {hobby} and balance: {balance}")

del person_obj["single"]
for key in person_obj:
    # keylarni olib beryabdi
    print(f"the key: {key} > value {person_obj.get(key)}")
