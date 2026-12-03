num = int(input("Enter a number: "))
temp = num
total = 0
prod = 1

while temp > 0:
    digit = temp % 10
    total = total + digit
    prod = prod * digit
    temp //= 10

if total == prod:
    print("Spy Number")
else:
    print("Not a Spy Number")
