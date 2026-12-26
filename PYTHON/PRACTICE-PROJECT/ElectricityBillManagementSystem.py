
print("====================================")
print("     ELECTRICITY BILL SYSTEM")
print("====================================")

print("1. Domestic Connection")
print("2. Commercial Connection")
print("3. Exit")

choice = int(input("Enter Your Choice: "))

match choice:

    case 1:
        name = input("Enter Customer Name: ")
        customer_id = input("Enter Customer ID: ")
        units = float(input("Enter Electricity Units: "))

        if units >= 0:

            if units <= 100:
                bill = units * 3

            elif units <= 200:
                bill = (100 * 3) + (units - 100) * 5

            elif units <= 300:
                bill = (100 * 3) + (100 * 5) + (units - 200) * 7

            else:
                bill = (100 * 3) + (100 * 5) + (100 * 7) + (units - 300) * 10

            fixed_charge = 100
            total = bill + fixed_charge

            print("\n1. Paid")
            print("2. Unpaid")

            payment = int(input("Enter Payment Status: "))

            match payment:
                case 1:
                    late_fee = 0
                    print("Payment Status: Paid")

                case 2:
                    late_fee = 100
                    print("Payment Status: Unpaid")

                case _:
                    late_fee = 0
                    print("Invalid Payment Choice")

            final_bill = total + late_fee

            print("\n========== ELECTRICITY BILL ==========")
            print("Customer Name:", name)
            print("Customer ID:", customer_id)
            print("Connection: Domestic")
            print("Units Consumed:", units)
            print("Energy Charges: Rs.", round(bill, 2))
            print("Fixed Charges: Rs.", fixed_charge)
            print("Late Fee: Rs.", late_fee)
            print("--------------------------------------")
            print("Total Bill: Rs.", round(final_bill, 2))

        else:
            print("Invalid Units")

    case 2:
        name = input("Enter Business Name: ")
        customer_id = input("Enter Customer ID: ")
        units = float(input("Enter Electricity Units: "))

        if units >= 0:

            if units <= 100:
                bill = units * 6

            elif units <= 200:
                bill = (100 * 6) + (units - 100) * 8

            else:
                bill = (100 * 6) + (100 * 8) + (units - 200) * 12

            fixed_charge = 250
            total = bill + fixed_charge

            print("\n1. Paid")
            print("2. Unpaid")

            payment = int(input("Enter Payment Status: "))

            match payment:
                case 1:
                    late_fee = 0

                case 2:
                    late_fee = 200

                case _:
                    late_fee = 0
                    print("Invalid Payment Choice")

            final_bill = total + late_fee

            print("\n========== COMMERCIAL BILL ==========")
            print("Business Name:", name)
            print("Customer ID:", customer_id)
            print("Units:", units)
            print("Energy Charges: Rs.", round(bill, 2))
            print("Fixed Charges: Rs.", fixed_charge)
            print("Late Fee: Rs.", late_fee)
            print("Final Bill: Rs.", round(final_bill, 2))

        else:
            print("Invalid Units")

    case 3:
        print("Thank You!")

    case _:
        print("Invalid Choice")
