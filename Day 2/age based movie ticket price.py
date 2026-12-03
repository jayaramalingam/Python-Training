mem1=int(input("enter the age of member 1 "))
mem2=int(input("enter the age of member 2 "))
mem3=int(input("enter the age of member 3 "))
mem4=int(input("enter the age of member 4 "))
mem5=int(input("enter the age of member 5 "))

total=0
count=0
adult=0
child=0
senior=0

if mem1<=15:
    print("child = ticket price is 100")
    total+=100
    child+=1
elif mem1>=16 and mem1<=40:
    print("adult = ticket price is 150")
    total+=150
    adult+=1
else:
    print("senior = ticket price is 120")
    total+=120
    senior+=1

if mem2<=15:
    print("child = ticket price is 100")
    total+=100
    child+=1
elif mem2>=16 and mem2<=40:
    print("adult = ticket price is 150")
    total+=150
    adult+=1
else:
    print("senior = ticket price is 120")
    total+=120
    senior+=1
if mem3<=15:
    print("child = ticket price is 100")
    total+=100
    child+=1
elif mem3>=16 and mem3<=40:
    print("adult = ticket price is 150")
else:
    print("senior = ticket price is 120")
    total+=120
    senior+=1

if mem4<=15:
    print("child = ticket price is 100")
    total+=100
    child+=1
elif mem4>=16 and mem4<=40:
    print("adult = ticket price is 150")
    total+=150
    adult+=1
else:
    print("senior = ticket price is 120")
    total+=120
    senior+=1

if mem5<=15:
    print("child = ticket price is 100")
    total+=100
    child+=1
elif mem5>=16 and mem5<=40:
    print("adult = ticket price is 150")
    total+=150
    adult+=1
else:
    print("senior = ticket price is 120")
    total+=120
    senior+=1

