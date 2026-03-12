# check if a given number is prime
def check_for_prime(x):
    for y in prim_list:
        if x % y == 0:
            return False
    return True


# variables
n = 1  # the number we seek
prim_list = [2, 3, 5, 7]


for x in range(2, 2000):
    if check_for_prime(x):
        prim_list.append(x)

print(prim_list)

while True:
    fml = n*n + n + 41
    if fml not in prim_list:
        print("fml is " + str(fml))
        print("n is " + str(n))
        break
    n += 1