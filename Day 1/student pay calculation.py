name=input("enter the name")
dept=input("enter the dept")
desig=input("enter the desig")
basic_pay=int(input("enter the basic pay"))
DA=basic_pay*10/100
print(DA)
TA=basic_pay*10/100
print(TA)
HRA=basic_pay*15/100
print(HRA)
MA=basic_pay*5/100
print(MA)
gross_pay=basic_pay+(TA+HRA+DA+MA)
print(gross_pay)
PF=basic_pay*3/100
print(PF)
MI=basic_pay*10/100
print(MI)
net_pay=gross_pay-(MI+PF)
print(net_pay)
