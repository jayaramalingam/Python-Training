a=int(input("enter a number"))
b=int(input("enter b number"))
c=int(input("enter c number"))
d=int(input("enter d number"))
e=int(input("enter e number"))
if a>b and a>c and a>d and a>e:
    print("a is greater")
elif b>a and b>c and b>d and b>e:
    print("b is greater")
elif c>b and c>a and c>d and c>e:
    print("c is greater")
elif d>b and d>c and d>a and d>e:
    print("d is greater")
else:
    print("e is greater")
