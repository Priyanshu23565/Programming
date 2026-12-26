
print("====================================")
print("       COLLEGE FEES MANAGEMENT")
print("====================================")

print("1. BCA")
print("2. BBA")
print("3. B.COM")
print("4. MCA")
print("5. Exit")

choice = int(input("Select Your Course: "))

match choice:

    case 1:
        course = "BCA"
        fees = 30000

    case 2:
        course = "BBA"
        fees = 35000

    case 3:
        course = "B.COM"
        fees = 25000

    case 4:
        course = "MCA"
        fees = 50000

    case 5:
        print("Thank You!")
        fees = 0
        course = ""

    case _:
        print("Invalid Course")
        fees = 0
        course = ""

if fees > 0:

    print("\n========== STUDENT DETAILS ==========")

    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    mobile = input("Enter Mobile Number: ")

    registration = 1000

    print("\nCourse:", course)
    print("Course Fees: Rs.", fees)
    print("Registration Fees: Rs.", registration)

    print("\nScholarship Available?")
    print("1. Yes")
    print("2. No")

    scholarship = int(input("Enter Choice: "))

    match scholarship:

        case 1:
            marks = float(input("Enter Previous Percentage: "))

            if 0 <= marks <= 100:
                if marks >= 90:
                    discount = fees * 0.30
                elif marks >= 75:
                    discount = fees * 0.20
                elif marks >= 60:
                    discount = fees * 0.10
                else:
                    discount = 0
            else:
                print("Invalid Percentage")
                discount = 0

        case 2:
            discount = 0

        case _:
            print("Invalid Choice")
            discount = 0

    total_fees = fees + registration - discount

    print("\n========== PAYMENT ==========")
    print("1. Full Payment")
    print("2. Partial Payment")

    payment = int(input("Select Payment Type: "))

    match payment:

        case 1:
            paid = total_fees

        case 2:
            paid = float(input("Enter Paid Amount: "))

            if paid < 0:
                print("Invalid Payment Amount")
                paid = 0

            elif paid > total_fees:
                print("Amount exceeds total fees")
                paid = 0

        case _:
            print("Invalid Payment Choice")
            paid = 0

    pending = total_fees - paid

    print("\n========== FEES RECEIPT ==========")
    print("Student Name:", name)
    print("Roll Number:", roll)
    print("Mobile Number:", mobile)
    print("Course:", course)
    print("----------------------------------")
    print("Course Fees: Rs.", fees)
    print("Registration Fees: Rs.", registration)
    print("Scholarship Discount: Rs.", round(discount, 2))
    print("Total Fees: Rs.", round(total_fees, 2))
    print("Paid Amount: Rs.", round(paid, 2))
    print("Pending Fees: Rs.", round(pending, 2))

    if pending == 0:
        print("Payment Status: FULLY PAID")

    elif paid > 0:
        print("Payment Status: PARTIAL PAID")

    else:
        print("Payment Status: NOT PAID")
