#make a list of grocery store

grocery = ["milk", "butter", "bread"]

while True:
    print("(1) Check the list.")
    print("(2) Add an item.")
    print("(3) Remove an item.")
    print("(4) Exit the program.")
    user_choice = input("What would you like to do?: ")
    if not user_choice.isnumeric() or int(user_choice) < 1 or int(user_choice) > 4:
        print("Invalid Input")
        continue
    elif int(user_choice) == 1:
        for item in grocery:
            print("* " + item)
        input("Press Enter to continue")
    elif int(user_choice) == 2:
        add_item = input("What would you like to add?: ")
        grocery.append(add_item)
        print("(Item has been added)")
    elif int(user_choice) == 3:
        index = 1
        for item in grocery:
            print("(" + str(index) + ") " + item)
            index += 1
        remove_item = input("Which number of item do you like to remove?: ")
        if not remove_item.isnumeric():
            print("Invalid Input")
            continue
        else:
            del grocery[int(remove_item) - 1]
            print("Item has been removed")
    elif int(user_choice) == 4:
        print("Are you sure you want to exit?")
        exit = input("(Y)es   or   (N)o: ")
        if exit.lower() == "y":
            break
        else:
            continue
print("Program finished. Have a nice day!")