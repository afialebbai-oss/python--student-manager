student = {
}

while True:
    print("\n------STUDENT MANAGER APP-----")
    print("1.Add Student")
    print("2.view student")
    print("3.check result")
    print("4.exit")

    choice = input("enter your choice:").strip()

    if choice == "1":
        name = input("enter student name:").strip()
        if not name:
            print("student name cannot be empty!")
            continue

        try:
            marks = int(input("enter student marks:").strip())
        except ValueError:
            print("invalid marks! please enter a whole number.")
            continue

        if marks < 0 or marks > 100:
            print("invalid marks! enter a value from 0 to 100.")
            continue

        student[name] = marks
        print(f"{name} successfully added!")

    elif choice == "2":
        if not student:
            print("no student found!")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    elif choice == "3":
        name = input("enter a student name:").strip()
        if name not in student:
            print("student not found!")
        elif student[name] >= 40:
            print(f"{name} - Marks: {student[name]} - PASS")
        else:
            print(f"{name} - Marks: {student[name]} - FAIL")

    elif choice == "4":
        print("exiting...")
        break

    else:
        print("invalid input")
