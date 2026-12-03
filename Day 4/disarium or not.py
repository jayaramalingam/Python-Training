num = int(input("Enter a number: "))
temp = num
pos = len(str(num))
total = 0

while temp > 0:
  digit = temp % 10
  total += digit**pos
  pos -= 1
  temp = temp // 10

if total == num:
    print("it is Disarium")
else:
    print("not")