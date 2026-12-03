x=int(input("enter x value"))
a=int(input("enter a value"))
b=int(input("enter b value"))
c=int(input("enter c number"))
if x % a == 0:
    print("Factor of x:", a)
elif x%b==0:
    print("factor of x:",b)
elif x%c==0:
    print("Factor of x:",c)
else:
    print("Zero Factor")
