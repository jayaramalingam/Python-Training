x=int(input("enter the x value: "))
a=int(input("enter the a value: "))
b=int(input("enter the b value: "))
c=int(input("enter the c value: "))
if(x%a==0):
    print("a is factor")
elif(x%b==0):
    print("b is factor")
elif(x%c==0):
    print("c is factor")
else:
    print("zero factor")