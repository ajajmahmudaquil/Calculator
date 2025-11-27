try:
    a = int(input("Enter your first number: "))
    b = int(input("Enter your second number: "))

    print(f"What kind of operation do you want?\nPress \'+\' for sum\nPress \'-\' for subtract\nPress \'*\' for multiplication\nPress \'/\' for division")

    o = input("Enter your operation: ")
    
    match o:
        case "+":
            print(f"The sum of your two number is= {a+b}")
        case "-":
            print(f"The subtract of your two number is= {a-b}")
        case "*":
            print(f"The multiply of your two number is= {a*b}")
        case "/":
            if (b==0):
                print("Can't divided by 0.")
            else:
                print(f"The divided of your two number is= {a/b}")

except Exception as e:

    print("Enter a valid value of a and b.")
