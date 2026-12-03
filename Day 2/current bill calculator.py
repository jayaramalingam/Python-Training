customer_id=int(input("enter customer id "))
category=input("enter the category ")
current_unit=int(input("enter the current unit "))
previous_unit=int(input("enter the previous unit"))

unit=current_unit-previous_unit

if category=="domestic":
    if unit<=200:
        print("free")
    elif unit>200 and unit<=500:
        bill=unit*7
        print(bill)
    elif unit>500 and unit<=1000:
        bill=unit*10
        print(bill)
    else:
        bill=unit*15
        print(bill)
        
elif category=="bussiness":
    if unit<=200:
        print("free")
    elif unit>200 and unit<=500:
        bill=unit*7
        bill1=bill+(25/100)*bill
        print(bill1)
    elif unit>500 and unit<=1000:
        bill=unit*10
        bill2=bill+(25/100)*bill
        print(bill2)
    else:
        bill=unit*15
        bill3=bill+(25/100)*bill
        print(bill3)
        
elif category=="industry":
    if unit<=200:
        print("free")
    elif unit>200 and unit<=500:
        bill=unit*7
        bill1=bill+(40/100)*bill
        print(bill1)
    elif unit>500 and unit<=1000:
        bill=unit*10
        bill2=bill+(40/100)*bill
        print(bill2)
    else:
        bill=unit*15
        bill3=bill+(40/100)*bill
        print(bill3)
else:
    print("invalid")






    
