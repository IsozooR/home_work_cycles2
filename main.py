try:
    number = int(input("Enter a positive number: "))
    if number >= 0:
        while number >= 0:
            print(number)
            number -= 1
    else:
        print("Program is not working. Negative numbers are not allowed. ")

except ValueError:
    print("Please enter a correct value")
finally:
    print("That's all folks!")