import math
num = int(input("enter the number: "))
def number():
  temp = num
  total = 0
  if temp == 0:
    total = 1
  else:
    while temp > 0:
      digit = temp % 10
      total = total + math.factorial(digit)
      temp = temp // 10
  if total == num:
    return "strong"
  else:
    return "not"
print(number())