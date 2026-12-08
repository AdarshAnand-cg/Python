color = {}
n = int(input("Enter The Number of Colors You Want : "))
for i in range(n):
    colors = input("Enter The Colors Name : ")
    hex_value = input("Enter The HEX Value of Respected Colors : ")
    color.update({colors : hex_value})
color_removed = input("Enter The Color You Want To Remove : ")
del color[color_removed]
print(color)
