# Given book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}, use get() to print the title, the price and the publisher. If the publisher is missing, print Not Available.

book = {
    "title": "Python Basics",
    "author": "R. Sharma", 
    "price": 450
}

print(book.get("title","Not Available"))
print(book.get("author","Not Available"))
print(book.get("price","Not Available"))
print(book.get("genre","Not Available"))
  