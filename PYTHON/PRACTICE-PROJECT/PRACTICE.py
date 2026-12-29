# 6. Practice Projects
# In projects ko khud banane ki practice karna:

# Hospital Bill Management System

# Hotel Room Booking Bill

# School Admission Management

# Bank Account Management

# Restaurant Food Billing System

# Employee Salary Management

# Bus Ticket Booking System

# Insurance Premium Calculator



# --------------------------

# ========================================
#        INSURANCE MANAGEMENT SYSTEM
# ========================================

# Customer Name: Rahul Sharma
# Policy Number: INS101
# Age: 30
# Gender: Male

# ----------------------------------------
#            POLICY DETAILS
# ----------------------------------------

# Insurance Type: Life Insurance
# Policy Duration: 20 Years
# Coverage Amount: Rs. 1000000

# ----------------------------------------
#          PREMIUM CALCULATION
# ----------------------------------------

# Base Premium:            Rs. 10000
# Age Charges:             Rs. 1000
# Additional Charges:      Rs. 500
# Discount:                Rs. 1000

# ----------------------------------------
# Annual Premium:          Rs. 10500
# Monthly Premium:         Rs. 875

# ----------------------------------------
# Policy Status: ACTIVE
# Payment Status: PAID
# Policy Validity: 20 Years

# ========================================
#        THANK YOU FOR CHOOSING US
# ========================================



# -------------------------------------------------------------------------



# ========================================
#           BUS BOOKING SYSTEM
# ========================================

# Passenger Name: Rahul Sharma
# Ticket Number: BUS101
# Mobile Number: 9876543210

# ----------------------------------------
#             JOURNEY DETAILS
# ----------------------------------------

# From: Lucknow
# To: Delhi

# Bus Type: AC Sleeper
# Travel Date: 28-12-2026
# Departure Time: 09:00 PM
# Arrival Time: 06:00 AM

# Seat Number: A12
# Number of Passengers: 1

# ----------------------------------------
#             FARE DETAILS
# ----------------------------------------

# Ticket Price:            Rs. 1000
# Convenience Fee:         Rs. 50
# GST:                     Rs. 50
# ----------------------------------------
# Total Amount:            Rs. 1100

# Payment Method: UPI
# Payment Status: CONFIRMED

# ========================================
#        HAPPY JOURNEY!
# ========================================




# -------------------------------------------------------------------



# ========================================
#        EMPLOYEE SALARY MANAGEMENT
# ========================================

# Employee Name: Rahul Sharma
# Employee ID: EMP101
# Department: IT
# Designation: Software Developer

# ----------------------------------------
#            SALARY DETAILS
# ----------------------------------------

# Basic Salary:            Rs. 30000
# HRA:                     Rs. 5000
# DA:                      Rs. 3000
# Bonus:                   Rs. 2000

# ----------------------------------------
# Gross Salary:            Rs. 40000

# PF Deduction:            Rs. 1800
# Tax Deduction:           Rs. 1200
# Other Deduction:         Rs. 500

# ----------------------------------------
# Total Deduction:         Rs. 3500
# ----------------------------------------
# Net Salary:              Rs. 36500

# Payment Status: PAID
# Salary Month: December 2026

# ========================================
#           SALARY SLIP
# ========================================



'''


========================================
       SCHOOL ADMISSION SYSTEM
========================================

Student Name: Rahul Kumar
Father Name: Rajesh Kumar
Mother Name: Sunita Devi
Date of Birth: 15-05-2010
Gender: Male
Mobile Number: 9876543210

----------------------------------------
          ADMISSION DETAILS
----------------------------------------

Admission Number: ADM101
Class: 10th
Section: A
Session: 2026-2027

Admission Fees:          Rs. 2000
Tuition Fees:            Rs. 12000
Computer Fees:           Rs. 1500
Library Fees:            Rs. 500
Sports Fees:             Rs. 1000
----------------------------------------
Total Fees:              Rs. 17000
Scholarship Discount:    Rs. 2000
----------------------------------------
Final Fees:              Rs. 15000

Paid Amount:             Rs. 10000
Remaining Fees:          Rs. 5000

Admission Status: CONFIRMED
Payment Status: PARTIAL PAID

========================================
       WELCOME TO OUR SCHOOL
========================================


'''
# -----------------------------------------------------------


'''
========================================
          BANK MANAGEMENT SYSTEM
========================================

Bank Name: ABC Bank
Account Holder: Rahul Sharma
Account Number: 1234567890
Account Type: Savings
Branch: Lucknow

----------------------------------------
             TRANSACTION
----------------------------------------

1. Deposit
2. Withdraw
3. Check Balance

Enter Your Choice: 1

Deposit Amount: Rs. 10000

Previous Balance: Rs. 25000
Deposited Amount: Rs. 10000
----------------------------------------
Available Balance: Rs. 35000

Transaction Status: SUCCESSFUL
Transaction ID: TXN101

========================================
          THANK YOU FOR BANKING
========================================

'''

'''
========================================
       EMPLOYEE SALARY MANAGEMENT
========================================

Employee Name: Rahul Sharma
Employee ID: EMP101
Department: IT
Designation: Software Developer

----------------------------------------
           SALARY DETAILS
----------------------------------------

Basic Salary:            Rs. 30000
HRA:                     Rs. 5000
DA:                      Rs. 3000
Bonus:                   Rs. 2000

----------------------------------------
Gross Salary:            Rs. 40000

PF Deduction:            Rs. 1800
Tax Deduction:           Rs. 1200
Other Deduction:         Rs. 500

----------------------------------------
Total Deduction:         Rs. 3500
----------------------------------------
Net Salary:              Rs. 36500

Payment Status: PAID
Salary Month: December 2026

========================================
          SALARY SLIP
========================================
'''
--------------------------------------------------------_-------_-------
program 1.  ====>


print("===== ENGLISH QUIZ =====")

score = 0

print("\nQ1. What is the opposite of Hot?")
print("1. Cold")
print("2. Warm")
print("3. Heat")
print("4. Fire")

q1 = int(input("Enter Option: "))

if q1 == 1:
    print("Correct!")
    score = score + 1
else:
    print("Wrong!")

print("\nQ2. What is the plural of Child?")
print("1. Childs")
print("2. Children")
print("3. Childes")
print("4. Childrens")

q2 = int(input("Enter Option: "))

if q2 == 2:
    print("Correct!")
    score = score + 1
else:
    print("Wrong!")

print("\nQ3. Choose the correct spelling.")
print("1. Beautifull")
print("2. Beutiful")
print("3. Beautiful")
print("4. Beautifool")

q3 = int(input("Enter Option: "))

if q3 == 3:
    print("Correct!")
    score = score + 1
else:
    print("Wrong!")

print("\nQ4. What is the past tense of Go?")
print("1. Goed")
print("2. Gone")
print("3. Going")
print("4. Went")

q4 = int(input("Enter Option: "))

if q4 == 4:
    print("Correct!")
    score = score + 1
else:
    print("Wrong!")

print("\nQ5. Choose the correct article: ___ Apple")
print("1. A")
print("2. An")
print("3. The")
print("4. No Article")

q5 = int(input("Enter Option: "))

if q5 == 2:
    print("Correct!")
    score = score + 1
else:
    print("Wrong!")

print("\n===== QUIZ RESULT =====")
print("Your Score:", score, "/ 5")

if score == 5:
    print("Excellent Performance!")
elif score >= 3:
    print("Good Performance!")
else:
    print("Need More Practice!")

 
program 2 ========>


print("===== MAIN MENU =====")
print("1. Simple Calculator")
print("2. English Quiz Application")

choice = int(input("Enter Your Choice: "))

if choice == 1:

    print("\n===== SIMPLE CALCULATOR =====")

    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    op = int(input("Enter Operator Choice: "))

    if op == 1:
        print("Addition =", a + b)

    elif op == 2:
        print("Subtraction =", a - b)

    elif op == 3:
        print("Multiplication =", a * b)

    elif op == 4:
        if b != 0:
            print("Division =", a / b)
        else:
            print("Cannot Divide by Zero")

    else:
        print("Invalid Operator Choice")


elif choice == 2:

    print("\n===== ENGLISH QUIZ =====")

    score = 0

    print("\nQ1. Opposite of Hot?")
    print("1. Cold")
    print("2. Warm")
    print("3. Heat")
    print("4. Fire")

    q1 = int(input("Enter Option: "))

    if q1 == 1:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

    print("\nQ2. Plural of Child?")
    print("1. Childs")
    print("2. Children")
    print("3. Childes")
    print("4. Childrens")

    q2 = int(input("Enter Option: "))

    if q2 == 2:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

    print("\nQ3. Correct Spelling?")
    print("1. Beautifull")
    print("2. Beutiful")
    print("3. Beautiful")
    print("4. Beautifool")

    q3 = int(input("Enter Option: "))

    if q3 == 3:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

    print("\nQ4. Past Tense of Go?")
    print("1. Goed")
    print("2. Gone")
    print("3. Going")
    print("4. Went")

    q4 = int(input("Enter Option: "))

    if q4 == 4:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

    print("\nQ5. Choose Correct Article: ___ Apple")
    print("1. A")
    print("2. An")
    print("3. The")
    print("4. No Article")

    q5 = int(input("Enter Option: "))

    if q5 == 2:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

    print("\n===== QUIZ RESULT =====")
    print("Your Score:", score, "/ 5")

    if score == 5:
        print("Excellent Performance!")
    elif score >= 3:
        print("Good Performance!")
    else:
        print("Need More Practice!")

else:
    print("Invalid Menu Choice!")

program 3 ========>**********

print("===== MAIN MENU =====")
print("1. Simple Calculator")
print("2. English Quiz Application")
print("3. Restaurant Billing System")

choice = int(input("Enter Your Choice: "))

if choice == 1:

    print("\n===== SIMPLE CALCULATOR =====")

    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    op = int(input("Enter Operator Choice: "))

    if op == 1:
        print("Addition =", a + b)
    elif op == 2:
        print("Subtraction =", a - b)
    elif op == 3:
        print("Multiplication =", a * b)
    elif op == 4:
        if b != 0:
            print("Division =", a / b)
        else:
            print("Cannot Divide by Zero")
    else:
        print("Invalid Choice")


elif choice == 2:

    print("\n===== ENGLISH QUIZ =====")

    score = 0

    print("\nQ1. Opposite of Hot?")
    print("1. Cold")
    print("2. Warm")
    print("3. Heat")
    print("4. Fire")

    q1 = int(input("Enter Option: "))

    if q1 == 1:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

    print("\nQ2. Plural of Child?")
    print("1. Childs")
    print("2. Children")
    print("3. Childes")
    print("4. Childrens")

    q2 = int(input("Enter Option: "))

    if q2 == 2:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

    print("\nQ3. Correct Spelling?")
    print("1. Beautifull")
    print("2. Beutiful")
    print("3. Beautiful")
    print("4. Beautifool")

    q3 = int(input("Enter Option: "))

    if q3 == 3:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

    print("\nQ4. Past Tense of Go?")
    print("1. Goed")
    print("2. Gone")
    print("3. Going")
    print("4. Went")

    q4 = int(input("Enter Option: "))

    if q4 == 4:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

    print("\nQ5. Choose Correct Article: ___ Apple")
    print("1. A")
    print("2. An")
    print("3. The")
    print("4. No Article")

    q5 = int(input("Enter Option: "))

    if q5 == 2:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

    print("\nYour Score:", score, "/ 5")


elif choice == 3:

    print("\n===== RESTAURANT BILLING SYSTEM =====")

    print("1. Pizza - Rs. 150")
    print("2. Burger - Rs. 80")
    print("3. Sandwich - Rs. 60")

    item = int(input("Select Your Item: "))
    qty = int(input("Enter Quantity: "))

    if item == 1:
        price = 150
        name = "Pizza"
    elif item == 2:
        price = 80
        name = "Burger"
    elif item == 3:
        price = 60
        name = "Sandwich"
    else:
        price = 0
        name = "Invalid Item"

    if price > 0 and qty > 0:

        total = price * qty

        print("\n===== CUSTOMER BILL =====")
        print("Item Name:", name)
        print("Price:", price)
        print("Quantity:", qty)
        print("Total Amount: Rs.", total)

    else:
        print("Invalid Item or Quantity!")

else:
    print("Invalid Menu Choice!")


""""""""""""""""---"""""" UPDATE ____-----""""""****""""
using match case

print("===== MAIN MENU =====")
print("1. Simple Calculator")
print("2. English Quiz Application")
print("3. Restaurant Billing System")

choice = int(input("Enter Your Choice: "))

match choice:

    case 1:
        print("\n===== SIMPLE CALCULATOR =====")

        a = int(input("Enter First Number: "))
        b = int(input("Enter Second Number: "))

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        op = int(input("Enter Operator Choice: "))

        match op:
            case 1:
                print("Addition =", a + b)

            case 2:
                print("Subtraction =", a - b)

            case 3:
                print("Multiplication =", a * b)

            case 4:
                if b != 0:
                    print("Division =", a / b)
                else:
                    print("Cannot Divide by Zero")

            case _:
                print("Invalid Operator Choice")


    case 2:
        print("\n===== ENGLISH QUIZ =====")

        score = 0

        print("\nQ1. Opposite of Hot?")
        print("1. Cold")
        print("2. Warm")
        print("3. Heat")
        print("4. Fire")

        q1 = int(input("Enter Option: "))

        match q1:
            case 1:
                print("Correct!")
                score += 1
            case _:
                print("Wrong!")

        print("\nQ2. Plural of Child?")
        print("1. Childs")
        print("2. Children")
        print("3. Childes")
        print("4. Childrens")

        q2 = int(input("Enter Option: "))

        match q2:
            case 2:
                print("Correct!")
                score += 1
            case _:
                print("Wrong!")

        print("\nQ3. Correct Spelling?")
        print("1. Beautifull")
        print("2. Beutiful")
        print("3. Beautiful")
        print("4. Beautifool")

        q3 = int(input("Enter Option: "))

        match q3:
            case 3:
                print("Correct!")
                score += 1
            case _:
                print("Wrong!")

        print("\nQ4. Past Tense of Go?")
        print("1. Goed")
        print("2. Gone")
        print("3. Going")
        print("4. Went")

        q4 = int(input("Enter Option: "))

        match q4:
            case 4:
                print("Correct!")
                score += 1
            case _:
                print("Wrong!")

        print("\nQ5. Choose Correct Article: ___ Apple")
        print("1. A")
        print("2. An")
        print("3. The")
        print("4. No Article")

        q5 = int(input("Enter Option: "))

        match q5:
            case 2:
                print("Correct!")
                score += 1
            case _:
                print("Wrong!")

        print("\n===== QUIZ RESULT =====")
        print("Your Score:", score, "/ 5")

        match score:
            case 5:
                print("Excellent Performance!")
            case 4 | 3:
                print("Good Performance!")
            case _:
                print("Need More Practice!")


    case 3:
        print("\n===== RESTAURANT BILLING SYSTEM =====")

        print("1. Pizza - Rs. 150")
        print("2. Burger - Rs. 80")
        print("3. Sandwich - Rs. 60")

        item = int(input("Select Your Item: "))
        qty = int(input("Enter Quantity: "))

        match item:
            case 1:
                name = "Pizza"
                price = 150

            case 2:
                name = "Burger"
                price = 80

            case 3:
                name = "Sandwich"
                price = 60

            case _:
                name = "Invalid Item"
                price = 0

        if price > 0 and qty > 0:

            total = price * qty

            print("\n===== CUSTOMER BILL =====")
            print("Item Name:", name)
            print("Price:", price)
            print("Quantity:", qty)
            print("Total Amount: Rs.", total)

        else:
            print("Invalid Item or Quantity!")


    case _:
        print("Invalid Menu Choice!")

&&&#&@&@&@&@&@&&@&#&@&@&&#&#&#&#&#&&#&#&#&#&#__#&#_@_#_#__#_______
print("===== ROCK PAPER SCISSORS GAME =====")

print("\nPlayer 1: Select your choice")
print("1. Rock")
print("2. Paper")
print("3. Scissors")

p1 = int(input("Player 1 Enter Choice: "))

print("\nPlayer 2: Select your choice")
print("1. Rock")
print("2. Paper")
print("3. Scissors")

p2 = int(input("Player 2 Enter Choice: "))

if p1 == p2:
    print("\nMatch Draw!")

elif p1 == 1 and p2 == 3:
    print("\nPlayer 1 Wins!")

elif p1 == 2 and p2 == 1:
    print("\nPlayer 1 Wins!")

elif p1 == 3 and p2 == 2:
    print("\nPlayer 1 Wins!")

elif p1 >= 1 and p1 <= 3 and p2 >= 1 and p2 <= 3:
    print("\nPlayer 2 Wins!")

else:
    print("\nInvalid Choice!")

--------@@--------@------------$-----------&----------

simple car driving

print("===== CAR DRIVING GAME =====")

print("\n1. Start Car")
print("2. Exit Game")

choice = int(input("Enter your choice: "))

if choice == 1:

    print("\nCar Started!")
    print("Welcome to Car Driving Game")

    speed = int(input("\nEnter Car Speed (0-120): "))

    if speed > 120:
        print("Overspeed! Game Over")

    elif speed < 0:
        print("Invalid Speed!")

    else:
        print("\nYou are driving the car!")

        print("\nTraffic Signal:")
        print("1. Red")
        print("2. Yellow")
        print("3. Green")

        signal = int(input("Select Signal: "))

        if signal == 1:
            print("Stop the Car!")

        elif signal == 2:
            print("Slow Down!")

        elif signal == 3:
            print("You can move ahead!")

        else:
            print("Invalid Signal!")

        print("\nObstacle Ahead!")
        print("1. Apply Brake")
        print("2. Turn Left")
        print("3. Turn Right")

        action = int(input("Choose Action: "))

        if action == 1:
            print("Car Stopped Safely!")

        elif action == 2:
            print("Car Turned Left!")

        elif action == 3:
            print("Car Turned Right!")

        else:
            print("Wrong Action!")

        print("\n===== GAME FINISHED =====")

else:
    print("Game Exited!")











