
# Python Modules – Questions and Answers

### 1. What is a Python module?

**Ans:-** Python Module is any `.py` file which contains code of python language inside it.

### 2. Why do we use modules in Python?

**Ans:-** We use modules in python to use some of the libraries which consists of certain function which make our code's readability better.Also If we are working on any project and we have to make many functions which have to be used the code for long time,then it become better for us if we make all our function in any seperate file so that we can get that which function is required at which place this also make me code structured and increases its readability.

### 3. What is the difference between `import math` and `from math import sqrt`?

**Ans:-** Both are used to import the math module in python but there is a small difference between them. When we use `import math` then we import the complete math module and whenever we have to use any function from it then we have to write `math` followed by a dot and the function name. But when we use `from math import sqrt` then we only import the `sqrt()` function from the math module and now we can directly use `sqrt()` without writing `math` before it. This helps us when we only need one or two functions from any module.

**Example:-**

```python
import math

print(math.sqrt(25))


from math import sqrt

print(sqrt(25))
```

### 4. What is the purpose of the `as` keyword?

**Ans:-** We use the `as` keyword in python to give a short or different name to any module while importing it. It helps us when we have to use that module many times in our code because instead of writing the complete module name again and again we can use its short name. This makes our code shorter and easier to write.

**Example:-**

```python
import math as m

print(m.sqrt(25))
print(m.factorial(5))
```

Here we have given `m` as another name to the `math` module. Now we can use `m` instead of writing `math` again and again.

### 5. Name five standard library modules.

**Ans:-** There are many modules already available in python which we can use by importing them in our code. Five standard library modules are:

1. `math` :- It is used to perform mathematical operations like square root, factorial, power, etc.
2. `random` :- It is used to generate random numbers.
3. `os` :- It is used to work with files and folders of our computer.
4. `datetime` :- It is used to work with dates and time.
5. `sys` :- It is used to get information about the python system and interpreter.

### 6. Write a program using the `math` module to calculate the square root of a number.

**Ans:-** We can use the `math` module to perform mathematical operations in python. For finding the square root of any number we can use the `sqrt()` function which is already available inside the math module. First we have to import the math module and then we can use its function by writing `math.sqrt()`.

**Code:-**

```python
import math

number = 25

result = math.sqrt(number)

print("Square root of", number, "is", result)
```

**Output:-**

```text
Square root of 25 is 5.0
```

### 7. Write a program that generates a random number between 1 and 100.

**Ans:-** We can use the `random` module to generate random numbers in python. For generating a random number between 1 and 100 we can use the `randint()` function. It takes two values as arguments in which the first value is the starting number and the second value is the ending number. It can also generate both 1 and 100.

**Code:-**

```python
import random

number = random.randint(1, 100)

print("Random number is:", number)
```

**Output:-**

```text
Random number is: 47
```

Here the output can be different every time we run the program because the number is generated randomly.

### 8. Create a custom module named `greetings.py` containing a function that accepts a name and prints a welcome message. Import and use it in another file.

**Ans:-** We can also create our own modules in python according to our needs. For this we have to create a separate `.py` file and write our functions inside it. After that we can import that file into another python file and use its functions whenever we need them. This helps us to use the same function in different files without writing it again and again.

**File 1: greetings.py**

```python
def welcome(name):
    print("Welcome", name, "to Python Programming!")
```

**File 2: main.py**

```python
import greetings

greetings.welcome("Adarsh")
```

**Output:-**

```text
Welcome Adarsh to Python Programming!
```

Here we have created a module named `greetings.py` and made a function named `welcome()` inside it. This function takes a name as an argument and prints a welcome message. After that we imported this module into `main.py` and used its function by writing the module name followed by a dot and the function name.

### 9. Create a module named `operations.py` containing functions for addition, subtraction, multiplication, and division. Import and use these functions in `main.py`.

**Ans:-** We can create our own module named `operations.py` and make different functions inside it for addition, subtraction, multiplication and division. After creating these functions we can import this module into another file named `main.py` and use all these functions whenever we need them. This helps us to keep our code in different files and also saves us from writing the same functions again and again.

**File 1: operations.py**

```python
def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    return a / b
```

**File 2: main.py**

```python
import operations

number1 = 20
number2 = 10

print("Addition:", operations.addition(number1, number2))

print("Subtraction:", operations.subtraction(number1, number2))

print("Multiplication:", operations.multiplication(number1, number2))

print("Division:", operations.division(number1, number2))
```

**Output:-**

```text
Addition: 30
Subtraction: 10
Multiplication: 200
Division: 2.0
```

Here we have created four different functions inside `operations.py` and then imported this module into `main.py`. Now we can use all these functions by writing `operations` followed by a dot and the function name. In this way we don't have to write all the functions again in our main file.

### 10. Explain the purpose of `if __name__ == "__main__"` with an example.

**Ans:-** We use `if __name__ == "__main__"` in python to check whether a file is running directly or it is imported into another file. When we run any python file directly then python automatically gives `"__main__"` as the value of `__name__`. But when we import that file into another python file then its value becomes the name of that module. It is mainly used so that some code does not run automatically when we import a module into another file. This helps us to use the functions of that module without running its other code.

**File 1: greetings.py**

```python
def welcome(name):
    print("Welcome", name)


if __name__ == "__main__":
    welcome("Adarsh")
```

**File 2: main.py**

```python
import greetings

print("This is the main file.")
```

**Output when we run greetings.py directly:-**

```text
Welcome Adarsh
```

**Output when we run main.py:-**

```text
This is the main file.
```

Here when we run `greetings.py` directly then the value of `__name__` becomes `"__main__"` and the condition becomes true so the `welcome()` function gets executed. But when we import `greetings.py` into `main.py` then the value of `__name__` becomes `"greetings"` and the condition becomes false so the code inside the `if` block does not run automatically. In this way we can use the functions of a module without running its extra code.

---

**Note:-** In Questions 8, 9 and 10, keep all the python files in the same folder so that we can import one file into another easily.
