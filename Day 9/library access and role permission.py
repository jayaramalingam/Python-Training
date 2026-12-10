s={"read_books","search_catalog"}
f={"read_books","search_catalog","download_journals","upload_paper"}
print(s.union(f))
print(f.difference(s))
a=input("role:")
b=input("access:")
if a=="student":
    print(s)
else:
    print(f)
if b in s:
    print("yes")
else:
    print("no")
