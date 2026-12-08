a = input("enter a string: ")
s = " "
for i in a:
    if i.isupper():
        s = s+i.lower()
    else:
        s = s+i.upper()
print(s)
