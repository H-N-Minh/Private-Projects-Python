num = 144
while True:
  if (num % 1081 == 989) and (num % 1003 == 327):
    break
  num += 1189
print(num)


def kgv(num_lst):
  kg = []
  for num in num_lst:
    factors = []
    divident = 2
    while num != 1:
      if num % divident == 0:
        factors.append(divident)
        num /= divident
      else:
        divident += 1

    for k in kg:
      for f in factors:
        if k == f:
          factors.remove(f)
          break
    for f in factors:
      kg.append(f)
  res = 1
  for num in kg:
    res *= num
  return res

num_lst = [1003, 1081, 1189]
print(kgv(num_lst))
