n = int(input("Enter the value of n: "))
i = 1

while i <= n:
    temp = i
    seen = []
    duplicate = False

    while temp > 0:
        digit = temp % 10

        j = 0
        while j < len(seen):
            if seen[j] == digit:
                duplicate = True
                break
            j += 1

        if duplicate:
            break

        seen += [digit]
        temp = temp // 10

    if duplicate:
        print(i, end=" ")

    i += 1