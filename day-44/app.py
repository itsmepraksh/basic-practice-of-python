# #class Notebook:
#     def __init__(self):
#         self.notes = []

# #class Student:
#     def __init__(self, name):
#         self.name = name
#         self.notebook = Notebook()

# physics_student = Student("Kanhaji")
# notebook1 = physics_student.notebook

# print(f"Student Name: {physics_student.name}") #in js ``
# print(f"Notebook Notes: {notebook1.notes}") #in js we have array as similar to list in python

class Animal:
    def __init__(self,name):
        self.name = name

animal1 = Animal("Dog")
print(f"Animal Name: {animal1.name}") # Animal Name: Dog


from dataclasses import dataclass # in js we import first and then use it from
# import dataclass from dataclasses in js we do like this. 

@dataclass
class Animal:
    name: str
    type: str

animal1 = Animal("Dog", "Mammal")
print(f"Animal Name: {animal1.name}, Type: {animal1.type}") # Animal Name: Dog, Type: Mammal