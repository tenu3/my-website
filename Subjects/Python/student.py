students = []

def add_student(name, age, course):
    student = {
        "name": name,
        "age": age,
        "course": course
    }
    students.append(student)
    print("Student added successfully!")

def display_students():
    for student in students:
        print(student)