
print("====================================")
print("      SHOPPING MALL BILL SYSTEM")
print("====================================")

print("1. Mobile - Rs. 15000")
print("2. Laptop - Rs. 50000")
print("3. Headphone - Rs. 2000")
print("4. Keyboard - Rs. 1000")
print("5. Exit")

choice = int(input("Select Product: "))

match choice:

    case 1:
        product = "Mobile"
        price = 15000

    case 2:
        product = "Laptop"
        price = 50000

    case 3:
        product = "Headphone"
        price = 2000

    case 4:
        product = "Keyboard"
        price = 1000

    case 5:
        print("Thank You For Visiting")
        price = 0
        product = ""

    case _:
        print("Invalid Product")
        price = 0
        product = ""

if price > 0:

    name = input("Enter Customer Name: ")
    mobile = input("Enter Mobile Number: ")
    quantity = int(input("Enter Quantity: "))

    if quantity > 0:

        subtotal = price * quantity

        if subtotal >= 50000:
            discount = subtotal * 0.15

        elif subtotal >= 20000:
            discount = subtotal * 0.10

        elif subtotal >= 10000:
            discount = subtotal * 0.05

        else:
            discount = 0

        amount = subtotal - discount
        gst = amount * 0.18
        final_amount = amount + gst

        print("\nSelect Payment Method")
        print("1. Cash")
        print("2. UPI")
        print("3. Card")

        payment = int(input("Enter Payment Choice: "))

        match payment:

            case 1:
                method = "Cash"

            case 2:
                method = "UPI"

            case 3:
                method = "Card"

            case _:
                method = "Not Selected"

        print("\n========== FINAL BILL ==========")
        print("Customer Name:", name)
        print("Mobile Number:", mobile)
        print("Product:", product)
        print("Price: Rs.", price)
        print("Quantity:", quantity)
        print("--------------------------------")
        print("Subtotal: Rs.", subtotal)
        print("Discount: Rs.", round(discount, 2))
        print("GST (18%): Rs.", round(gst, 2))
        print("Final Amount: Rs.", round(final_amount, 2))
        print("Payment Method:", method)

        if payment in [1, 2, 3]:
            print("Payment Status: Successful")
        else:
            print("Payment Status: Pending")

    else:
        print("Invalid Quantity")

