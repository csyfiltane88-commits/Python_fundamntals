print("===== STUDENT PORTAL LOGIN =====")

# Login, made sure there are no spaces and all lowercase for username
username = input("Create username: ").strip().lower()
password = input("Create password: ").strip()

print("\n===== LOGIN =====")

entered_user = input("Username: ").strip().lower()
entered_pass = input("Password: ").strip()

if entered_user == username and entered_pass == password:

    print("\nLogin successful!")

    # Student details
    name = input("\nEnter student name: ").title()
    student_number = input("Enter student number: ")

    # Marks casting applied to ensure they are treated as numbers for calculations
    maths = float(input("Maths mark: "))
    physics = float(input("Physics mark: "))
    accounting = float(input("Accounting mark: "))

    average = (maths + physics + accounting) / 3

    if average >= 75:
        result = "DISTINCTION"
    elif average >= 50:
        result = "PASS"
    else:
        result = "FAIL"

    print("\n============================")
    print("      STUDENT RECEIPT")
    print("============================")

    print("Student:", name)
    print("Student No:", student_number)

    print("----------------------------")

    print("Maths:       ", maths)
    print("Physics:     ", physics)
    print("Accounting:  ", accounting)

    print("----------------------------")

    print("Average:", round(average, 1))
    print("Result:", result)

    print("============================")

else:
    print("\nInvalid login")
