  # create user-definition for product in 3 ways:
  # -normally (with parameters and return value)
  # -global (no parameters or return value)
  # -recursive (no loop)

def product(number_list):
    """insert list of numbers and function will return the total product"""
    product_result = 1
    for number in number_list:
        product_result = product_result * number
    return product_result


def product_global(list2):
    """insert list of number and product result will be stored globally"""
    # The calculation method is exactly same as the one above
    global end_result
    end_result = 1
    for number in list2:
        end_result = end_result * number


def product_recursion(number_list_2, base_index=0):
    """insert list of numbers and product will be calculated recursively"""
    global end_result
    if base_index >= len(number_list_2):
        return 1
    else:
        return number_list_2[base_index] * product_recursion(number_list_2, base_index + 1)

# The way the recursive method works is: 1. digit * (2. digit * (3. digit * (...))) until product_recursion returns value 1
# and then the equation will only continue with * (1 * (1 * (1 * (...))))
# Throughout the whole infinite process, base_index always remains to be 0, but for every new loop, ...
# ... new base_index = old base_index + 1, so in the end it will look like: base_index +1 +1 +1 +1 +1 ...



list1 = [2, 4, 6]
end_result = product(list1)
print("The normal product is: " + str(end_result))

list2 = [1, 3, 5]
product_global()
print("The global product is: " + str(end_result))

list3 = [1, 2, 3, 4, 5]
end_result = product_recursion(list3)
print("The recursive product is " + str(end_result))