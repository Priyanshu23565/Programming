
print("====================================")
print("       STUDENT MARKSHEET SYSTEM")
print("====================================")

print("1. Create Marksheet")
print("2. Check Grade")
print("3. Check Result")
print("4. Exit")

choice = int(input("Enter Your Choice: "))

match choice:

    case 1:
        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")
        student_class = input("Enter Class: ")

        print("\nEnter Subject Marks (Out of 100)")

        english = int(input("English: "))
        hindi = int(input("Hindi: "))
        maths = int(input("Maths: "))
        science = int(input("Science: "))
        computer = int(input("Computer: "))

        if (0 <= english <= 100 and
            0 <= hindi <= 100 and
            0 <= maths <= 100 and
            0 <= science <= 100 and
            0 <= computer <= 100):

            total = english + hindi + maths + science + computer
            percentage = total / 5

            print("\n========== MARKSHEET ==========")
            print("Student Name:", name)
            print("Roll Number:", roll)
            print("Class:", student_class)
            print("--------------------------------")
            print("English:", english)
            print("Hindi:", hindi)
            print("Maths:", maths)
            print("Science:", science)
            print("Computer:", computer)
            print("--------------------------------")
            print("Total Marks:", total, "/ 500")
            print("Percentage:", percentage, "%")

            if (english >= 33 and hindi >= 33 and
                maths >= 33 and science >= 33 and
                computer >= 33):

                print("Result: PASS")

                if percentage >= 90:
                    print("Grade: A+")
                    print("Division: Distinction")

                elif percentage >= 75:
                    print("Grade: A")
                    print("Division: First Division")

                elif percentage >= 60:
                    print("Grade: B")
                    print("Division: First Division")

                elif percentage >= 45:
                    print("Grade: C")
                    print("Division: Second Division")

                else:
                    print("Grade: D")
                    print("Division: Third Division")

            else:
                print("Result: FAIL")
                print("Grade: F")

        else:
            print("Invalid Marks! Enter marks between 0 and 100.")

    case 2:
        percentage = float(input("Enter Percentage: "))

        if 0 <= percentage <= 100:
            if percentage >= 90:
                print("Grade A+")
            elif percentage >= 75:
                print("Grade A")
            elif percentage >= 60:
                print("Grade B")
            elif percentage >= 45:
                print("Grade C")
            elif percentage >= 33:
                print("Grade D")
            else:
                print("Grade F - Fail")
        else:
            print("Invalid Percentage")

    case 3:
        marks = int(input("Enter Subject Marks: "))

        if 0 <= marks <= 100:
            if marks >= 33:
                print("Subject Result: PASS")
            else:
                print("Subject Result: FAIL")
        else:
            print("Invalid Marks")

    case 4:
        print("Thank You For Using Marksheet System")

    case _:
        print("Invalid Choice")
