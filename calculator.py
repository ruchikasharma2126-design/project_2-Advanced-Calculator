import math
while True:
    print("=====ADVANCED CALCULATOR=====")
    num1 = float(input("enter first number"))
    num2 = float(input("enter second number"))

    print("1. Addition")
    print("2. Subtration")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Exit")
    print("8. Square")
    print("9. Cube")
    print("10. Reciprocal")
    print("11. Factorial")


    choice = input("Choose operation (1-11):")

    if choice == "1":
        print("Result:", num1 + num2)

    elif choice == "2":
        print("Result:", num1 - num2)

    elif choice == "3":
        print("Result:", num1 * num2)

    elif choice == "4":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero")

    elif choice =="5":
        print("Result:", num1 ** num2)

    elif choice =="6":
        if num1 >= 0:
            print("Result:", num1 ** 0.5)
        else:
            print("Cannot calculate square root of negative number")

    elif choice =="7":
        print("Thank you for using calculator")
        break  

    elif choice =="8":
        print("Result:", num1 ** 2)

    elif choice =="9" :
        print("Result:", num1 ** 3) 

    elif choice =="10" :
        if num1 != 0:
            print("Result:", 1 / num1)
        else:
            print("Cannot divide by zero") 

    elif choice == "11":
        if num1 >= 0 and num1.is_integer():
            print("Result:", math.factorial(int(num1))) 
        else:
            print("Factorial is only defined for non-negative integers")                

    else:
        print("Invalid choice")


