#simple calculator

def calculator ():
    print("\n===========Simple Calculator===========")

    #Get first number
    num1 = float(input("Enter first number:"))

    #Get operator
    opr = input("Enter operator (+,-,*,/,**,%,//):")

    #Get second number
    num2 = float(input("Enter second number:"))

    # calculate result
    if opr == "+":
        print("Result:",num1+num2)

    elif opr == "-":
        print("Result:", num1 - num2)

    elif opr == "*":
        print("Result:", num1 * num2)

    elif opr == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero.")
        else:
            print("Result:", num1 / num2)

    elif opr == "**":
        print("Result:", num1 ** num2)

    elif opr == "%":
        print("Result:", num1 % num2)

    elif opr == "//":
        print("Result:", num1 // num2)

    else:
        print("Invalid operator!")


#run calculator repeatedly
while True:
    calculator()
    again = input("\nDo you want calculate again? (yes/no):")
    if again.lower() == "no":
        print("Think you for using the calculate!")
        break
    elif again.lower() != "yes":
        print("Invalid choice Program Ended.")
        break