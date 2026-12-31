
print("=================================")
print("       SIMPLE CALCULATOR")
print("=================================")


num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))


print("\nSelect an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")


choice = input("\nEnter your choice (1/2/3/4): ")

if choice == "1":
    result = num1 + num2
    print("\nResult:", num1, "+", num2, "=", result)

elif choice == "2":
    result = num1 - num2
    print("\nResult:", num1, "-", num2, "=", result)

elif choice == "3":
    result = num1 * num2
    print("\nResult:", num1, "*", num2, "=", result)

elif choice == "4":
    if num2 != 0:
        result = num1 / num2
        print("\nResult:", num1, "/", num2, "=", result)
    else:
        print("\nError: Division by zero is not allowed!")

else:
    print("\nInvalid choice! Please select between 1 and 4.")

print("\n=================================")
print("       THANK YOU!")
print("=================================")