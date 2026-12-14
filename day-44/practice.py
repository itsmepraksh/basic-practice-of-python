from dataclasses import dataclass

@dataclass
class Student:
    grade:str
    name:str
    marks: int = 0


studentList = [
    Student("A", "Kanhaji", 85),
    Student("C", "Ramesh", 30),
    Student("B", "Suresh", 78),
]


# print("Student List:")
# for student in studentList:
#     print(f"Grade: {student.grade}, Name: {student.name}, Marks: {student.marks}")


# def helper_func(students):
#     return students.marks

# def sort_students_by_marks(studentList):
#     sorted_students = sorted(studentList, key=helper_func , reverse=True)
#     return sorted_students

sortingg = sorted(studentList, key=lambda student: student.marks)

# sorted_students = sort_students_by_marks(studentList)


# for student in sorted_students:
#     print(f"Grade : {student.grade}, Name : {student.name}, Marks : {student.marks}")

for student in sortingg:
    print(f"Grade : {student.grade}, Name : {student.name}, Marks : {student.marks}")