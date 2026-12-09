a = [1, 2, 3, 2, 2, 2]
mid = len(a)//2
f = a[:mid]
s = a[mid:]
same = sum(f) == sum(s)
print(f)
print(s)
if same:
    print(sum(f), "==", sum(s))
else:
    print("not same")
