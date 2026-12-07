n, m = map(int, input("Enter The Matrix length in rows and column:-").split())

mat = []

for i in range(n):
    row = list(map(int, input("Enter the Entries as per the length by giving space between them :- " ).split()))
    mat.append(row)

print(mat[1][0])