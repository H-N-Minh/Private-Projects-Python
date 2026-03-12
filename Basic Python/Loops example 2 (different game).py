#programe should sort the input numbers, tell the min/max value, sum and amount of odd/even numbers


len_input = input("How many numbers would you like to add?: ")
list = []

for x in range(1, int(len_input) + 1):
    number = input("Please insert " + str(x) + ". number: ")
    list.append(int(number))
list.sort()
print(list)

print("The lowest value is \"" + str(min(list)) + "\".")
print("The highest value is \"" + str(max(list)) + "\"")
print("Total sum is " + str(sum(list)))

counter = 0
odd_number = 0
even_number = 0
for x in list:
    if list[counter] % 2 == 0:
        even_number += 1
        counter += 1
    else:
        odd_number += 1
        counter += 1
print("You have " + str(odd_number) + " odd numbers and " + str(even_number) + " even numbers")
