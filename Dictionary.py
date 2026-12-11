marks = {
    "Asha": 82,
    "Ravi": 67,
    "Meena": 91,
    "Karan": 74
}

name = input("Enter student name: ")

if name in marks:
    print(marks[name])
else:
    print("Not found")