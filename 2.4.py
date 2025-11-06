try:
    n = eval(input("Enter the numerator value = "))
    d = eval(input("Enter the denominator value = "))

    r = n / d
    print(f"Result = {r}")

except ZeroDivisionError:
    print("Error!! Division by zero is not allowed.")

except ValueError:
    print("Error!! Invalid input.")
