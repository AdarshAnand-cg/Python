n, m = map(int, input().split())

mat = []

for i in range(n):
    row = list(map(int, input().split()))
    mat.append(row)

for i in range(n):
    total = 0

    for j in range(m):
        total = total + mat[i][j]

    print(total)