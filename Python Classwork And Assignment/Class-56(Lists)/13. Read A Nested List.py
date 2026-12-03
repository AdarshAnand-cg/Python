n, m = map(int, input().split())

mat = []

for i in range(n):
    row = list(map(int, input().split()))
    mat.append(row)

print(mat[1][0])