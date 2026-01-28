def load_data():
    students = {}
    try:
        with open("data.txt", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue

                parts = line.split(",")
                if len(parts) != 3:
                    continue

                roll, name, marks = parts
                students[roll] = {
                    "name": name,
                    "marks": marks
                }
    except FileNotFoundError:
        pass

    return students


def save_data(students):
    with open("data.txt", "w") as file:
        for roll, data in students.items():
            file.write(f"{roll},{data['name']},{data['marks']}\n")


def add_student(students):
    roll = input("Enter Roll Number: ")
    if roll in students:
        print("Student already exists\n")
        return

    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    students[roll] = {"name": name, "marks": marks}
    save_data(students)
    print("Student added successfully\n")


def view_students(students):
    if not students:
        print("No students found\n")
        return

    for roll, data in students.items():
        print(f"Roll: {roll}, Name: {data['name']}, Marks: {data['marks']}")
    print()


def search_student(students):
    roll = input("Enter Roll Number: ")
    if roll in students:
        data = students[roll]
        print(f"Name: {data['name']}, Marks: {data['marks']}\n")
    else:
        print("Student not found\n")


def delete_student(students):
    roll = input("Enter Roll Number: ")
    if roll in students:
        del students[roll]
        save_data(students)
        print("Student deleted\n")
    else:
        print("Student not found\n")


# ===== MAIN PROGRAM STARTS HERE =====

students = load_data()

while True:
    print("==== Student Management System ====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student(students)
    elif choice == "2":
        view_students(students)
    elif choice == "3":
        search_student(students)
    elif choice == "4":
        delete_student(students)
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice\n")