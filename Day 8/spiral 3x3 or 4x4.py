matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
matrix1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
result = []
result1 = []
ch = int(input("enter the choice 1.matrix(4*3) 2.matrix(3*4): "))
match ch:
    case 1:
        while matrix:
            result += matrix.pop(0)
            matrix = [*zip(*matrix)][::-1]
        print(result)
    case 2:
        while matrix1:
            result1 += matrix1.pop(0)
            matrix1 = [*zip(*matrix1)][::-1]
        print(result1)
    case _:
        print("Invalid choice")