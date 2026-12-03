a=int(input("enter the value"))
b=int(input("enter the value"))
c=int(input("enter the value"))
d=int(input("enter the value"))
e=int(input("enter the value"))

if a>=b and a>=c and a>=d and a>=e:
    hight = a
elif b>=a and b>=c and b>=d and b>=e:
    hight = b
elif c>=a and c>=b and c>=d and c>=e:
    hight = c
elif d>=a and d>=c and d>=b and b>=e:
    hight = d
elif e>=a and e>=b and e>=d and e>=c:
    hight = e

