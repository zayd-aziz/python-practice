try:
    number1 = float(input("Type 1st number"))
    number2 = float(input("Type Second Number"))
    answer = number1/number2
    print(answer)
except ValueError:
    print("That is not a number")
except ZeroDivisionError:
    print("You cannot divide by zero")



