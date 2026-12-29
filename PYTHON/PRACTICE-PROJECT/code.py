print("hello")



num1 = float(input("Enter First Number: "))
op = input("Enter Operator (+, -, *, /): ")
num2 = float(input("Enter Second Number: "))

if op == "+":
    print("Result =", num1 + num2)

elif op == "-":
    print("Result =", num1 - num2)

elif op == "*":
    print("Result =", num1 * num2)

elif op == "/":
    print("Result =", num1 / num2)

else:
    print("Invalid Operator")

------------------------
program 2 ==========================>


print("===== ATM MACHINE =====")
print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")

balance = 5000

choice = int(input("Enter Your Choice: "))

if choice == 1:
    print("Your Balance is:", balance)

elif choice == 2:
    amount = float(input("Enter Deposit Amount: "))
    balance = balance + amount
    print("Amount Deposited Successfully!")
    print("Updated Balance:", balance)

elif choice == 3:
    amount = float(input("Enter Withdraw Amount: "))

    if amount <= balance and amount > 0:
        balance = balance - amount
        print("Please Collect Your Cash")
        print("Remaining Balance:", balance)

    else:
        print("Insufficient Balance or Invalid Amount")

else:
    print("Invalid Choice")

print("Thank You for Using ATM!")


&&&&
===== ATM MACHINE =====
1. Check Balance
2. Deposit Money
3. Withdraw Money

Enter Your Choice: 2
Enter Deposit Amount: 2000

Amount Deposited Successfully!
Updated Balance: 7000.0

Thank You for Using ATM!

program  3  ===============>>>>>>>>>>>>

match case  -------......... >

print("===== ATM MACHINE =====")
print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")

balance = 5000

choice = int(input("Enter Your Choice: "))

match choice:

    case 1:
        print("Your Balance is:", balance)

    case 2:
        amount = float(input("Enter Deposit Amount: "))
        balance = balance + amount
        print("Amount Deposited Successfully!")
        print("Updated Balance:", balance)

    case 3:
        amount = float(input("Enter Withdraw Amount: "))

        if amount <= balance and amount > 0:
            balance = balance - amount
            print("Please Collect Your Cash")
            print("Remaining Balance:", balance)

        else:
            print("Insufficient Balance or Invalid Amount")

    case _:
        print("Invalid Choice")

print("Thank You for Using ATM!")

