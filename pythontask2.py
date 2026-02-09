students={
    'divya' : 90,
    'dharani' : 91,
    'jeevan' : 92
}
names=input("Enter the name: ")
grade=int(input("Enter the grade: "))
students[names]=grade

names=input("Enter the name: ")
if names in students:
    grade=int(input("Enter the grade: "))
    students[names]=grade
else:
    print("details not found")

for names,grade in students.items():
    print(names,":",grade)
