num = int(input("Enter a number: "))
i = 1
lar = 0
while i <= 5:
    if num > lar:
        lar = num
    i = i + 1
print(lar)