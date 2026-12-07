words = {"hello", "namaste"}

# METHODS OF SET
words.add("Hola")
words.update(["bonjour","Konichiwaa"])
words.remove("Hola")
words.discard("Aanyeasheyou")
words.pop()
words.clear()

# Set Operation
A = {1, 2, 3, 4, 5 }
B = {3, 4}
print(A | B) 
print(A.union(B))
print(A & B)
print(A.intersection(B))
print(A-B)


