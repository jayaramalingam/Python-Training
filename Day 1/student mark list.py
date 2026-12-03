s1=int(input("enter marks"))
s2=int(input("enter marks"))
s3=int(input("enter marks"))
s4=int(input("enter marks"))
s5=int(input("enter marks"))
total=s1+s2+s3+s4+s5
print(total)
average=(s1+s2+s3+s4+s5)/5
print(average)
if s1>40 and s2>40 and s3>40 and s4>40 and s5>40:
    print("pass")
else:
    print("fail")
if(total>450 and total<500):
    print("grade A")
elif(total>350 and total<450):
    print("Grade B")
elif(total>=250 and total<350):
    print("Grade C")

