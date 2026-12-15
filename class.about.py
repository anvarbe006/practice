'''CLASS
   (1) What is class
   (2) Ordinary and Static properties
   (3) Special methods 
'''

print("===== What is class ======")
# class - blueprint for object creation!
# structure > state, constructor, method,


class Person():
    # state
    message = "class state property"

    # constructor
    def __init__(self, name, age,):
        self.name = name
        self.age = age

    # method

    def introduce(self):
        print(f"{self.name} says: how do you do!")

    def say_age(self):
        print(f"{self.name} says i am {self.age}!")

    @classmethod
    def explain(cls):
        print(f"stetic method property executed")


person1 = Person("justin", 25)
person2 = Person("BEK", 20)
person3 = Person("Adam", 22)
person4 = Person("sevgidan kuygan bori", 35)


#  ordinary state call
print(f"person1.name:", person1.name)


# ordinary method call
person1.introduce()
person2.say_age()


print("===== Ordinary and Static properties ======")
#  static state call
new_message = Person.message
print(f"new_message:", new_message)

# static method
Person.explain()
