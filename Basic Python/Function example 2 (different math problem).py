# Calculate the factorial of a positive integer "n". Loop is not allow, must use recursive method instead.
def factorial(n):
    if int(n) <= 0:
        return 1
    else:
        return n * factorial(n - 1)


while True:
    number_input = input("Insert a positive number: ")
    if not number_input.isnumeric() or int(number_input) <= 0:
        print("Invalid input")
    else:
        print("The factorial of the given number is: " + str(factorial(int(number_input))))
