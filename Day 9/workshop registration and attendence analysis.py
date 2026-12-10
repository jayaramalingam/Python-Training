email1={"a@gmail.com","b@gmail.com","a@gmail.com","c@gmail.com"}
email2={"b@gmail.com","c@gmail.com","d@gmail.com"}
a=email1.union(email2)
b=email1.intersection(email2)
c=email1.difference(email2)
print("number of unique participants:",len(a))
print(b)
print(c)