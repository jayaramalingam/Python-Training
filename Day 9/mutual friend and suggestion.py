u1 = "kiran"
u2 = "vikram"
f1 = {"vikram", "sneha", "rahul", "pooja"}
f2 = {"kiran", "sneha", "pooja", "nikhil", "arjun"}
m=f1.intersection(f2)           
s=f2.difference(f1)  
s.discard(u1)
print(m)
print(s)
