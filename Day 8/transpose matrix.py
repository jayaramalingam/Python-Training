matrix = [[1,2,3],[4, 5, 6],[7,8,9]]
rows = len(matrix)
cols = len(matrix[0])
trans = []
for j in range(cols):
    row = []
    for i in range(rows - 1, -1, -1):
        row.append(matrix[i][j])
    trans.append(row)
print(trans)


