a=int(input("enter a number "))
b=a**2
total = sum(map(int, str(b)))
if a==total:
    print("neon")
else:
    print("not")