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
        
def count_students():
    print("Total students:", len(students))

def search_student(name):
    for student in students:
        if student["name"] == name:
            print(student)
            return

    print("Student not found")