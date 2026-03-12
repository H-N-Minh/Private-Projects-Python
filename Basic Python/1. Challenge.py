#checker for leap year

while True:
    year = input("Please type in a year: ")
    if (year).isnumeric():
        if int(year) % 4 == 0:
            if int(year) % 100 == 0:
                if int(year) % 400 == 0:
                    print(str(year) + " is a leap year.")
                else:
                    print(str(year) + " is NOT a leap year.")
            else:
                print(str(year) + " is a leap year.")
        else:
            print(str(year) + " is a NOT leap year.")
    else:
        print("invalid input")