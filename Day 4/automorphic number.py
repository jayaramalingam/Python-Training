n=int(input("enter a number: "))

sum=(n*n)%(10**len(str(n)))

if n==sum:
    print("automorphic")
else:
    print("not")