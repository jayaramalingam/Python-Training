word=input("enter a word ")
rev=""
for rev in word:
    rev=word+rev
if rev==word:
    print("palindrom")
else:
    print("not")
