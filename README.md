
# Python OOP – Multilevel Inheritance

## Description

This project demonstrates the concept of Multilevel Inheritance in Python using Object-Oriented Programming (OOP).

Multilevel Inheritance is a type of inheritance where one class inherits from another class, and a third class inherits from the second class.

In this program, three classes (A, B, and C) are created to perform different mathematical operations using inheritance.

## Class Structure

- Class A: Base Class
- Class B: Derived Class (inherits from Class A)
- Class C: Derived Class (inherits from Class B)

## Inheritance Flow

Class A → Class B → Class C

## Operations Performed

### 1. Class A – Addition
- Initializes two variables (`a = 10` and `b = 20`).
- Performs addition.
- Displays the addition result.

### 2. Class B – Subtraction
- Inherits properties and methods from Class A.
- Performs subtraction.
- Displays the subtraction result.

### 3. Class C – Multiplication
- Inherits properties and methods from Class B.
- Performs multiplication.
- Displays the multiplication result.

## Sample Code

```python
class a:
    def initialize(self):
        self.a = 10
        self.b = 20

    def addition(self):
        self.c = self.a + self.b
        print("addition:", self.c)


class b(a):
    def subtraction(self):
        self.c = self.a - self.b
        print("subtraction:", self.c)


class c(b):
    def multiplication(self):
        self.c = self.a * self.b
        print("multiplication:", self.c)


result = c()

result.initialize()
result.addition()
result.subtraction()
result.multiplication()
```

## Sample Output

```text
addition: 30
subtraction: -10
multiplication: 200
```

## Python Concepts Covered

- Object-Oriented Programming (OOP)
- Classes and Objects
- Inheritance
- Multilevel Inheritance
- Base Class
- Derived Class
- Code Reusability
- Instance Variables
- Instance Methods
- Arithmetic Operations

## Learning Objectives

- Understand the concept of Multilevel Inheritance.
- Learn how one class inherits from another class.
- Understand the relationship between base and derived classes.
- Perform mathematical operations using inherited methods.
- Understand code reusability in Python.

## Technologies Used

- Python 3
- Visual Studio Code

## Author

Ragul Premanandh

**Happy Coding!**
