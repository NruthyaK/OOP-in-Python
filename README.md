# Python OOP Learning 

## Overview

This project is a simple learning exercise for Object Oriented Programming (OOP) in Python. It uses two files:
- `code.py` — a Python script with OOP examples and comments,
- `oops_concepts.ipynb` — a notebook with more OOP practice examples.

The main idea is to learn how Python classes and objects work, and to understand OOP building blocks through easy examples.

## Main purpose I learned

I learned the basic OOP concepts in Python and how to use them in real code:
- creating classes and objects,
- using constructors to set up data for each object,
- understanding the difference between class-level and instance-level attributes,
- learning three method types: instance methods, class methods, and static methods,
- learning about OOP ideas like encapsulation, inheritance, abstraction, and polymorphism.

## Detailed concepts from `code.py`

### Class creation and objects

- A class is defined with `class ClassName:`.
- In `code.py`, `Student` is a class and `subject = "Python"` is a class property.
- When we create `student1 = Student()`, Python creates an object in memory.
- The printed object address shows the memory location and it changes every time.
- We can create many objects from the same class, so one class can have many instances.

### Dot operator

- The dot operator accesses object data and methods, for example `student3.subject`.
- Example class `Student1` has three class attributes: `subject`, `college`, and `year`.
- For one object, printing `student3.subject, student3.college, student3.year` shows those values.
- If there are many student objects, we can store them in a list and print them in a loop.

### What does a class store?

- A class usually contains:
  - properties / attributes such as `cgpa`, `name`, `address`, `subject`,
  - behavior / methods (functions) such as calculating average marks or CGPA.
- The class stores data and behavior for its objects.

### Predefined classes

- Python already has many built-in classes like `list` and `set`.
- Example: `l = [1, 2, 3]` is an object from class `list`.
- Example: `s = set()` is an object from class `set`.
- These built-in classes are created by Python and we use them directly.

### Constructor creation

- The default method in a class is the constructor, called `__init__`.
- A constructor creates or initializes an object.
- In Python, `__init__()` is a special method that runs automatically when an object is created.
- The parentheses `()` tell Python to call the constructor.
- Python automatically defines `__init__()` if we do not write it.
- The first parameter of `__init__()` is `self`.
- `self` stores the current instance of the class and is the reference to that object.
- `self` is compulsory in Python methods.

### Default constructor example

- `class Student2:` defines `def __init__(self):`.
- When `student4 = Student2()` is created, it prints `The constructor was called...`.
- This text prints without using `print()` inside the object creation line.
- Even though we define `self`, we do not provide it when creating the object.

### Parameterized constructor and instance methods

- `class Student3:` defines `def __init__(self, name, cgpa):`.
- The constructor takes parameters that differ for each object.
- These parameters become instance attributes: `self.name = name` and `self.cgpa = cgpa`.
- Instance attributes are unique to each object.
- `def get_cgpa(self):` is a user-defined instance method.
- The method returns the `cgpa` of that object.
- Example objects are `student5 = Student3("Shradha", 9.5)` and `student6 = Student3("Ravi", 9.4)`.
- Printing `student5.name` and `student5.cgpa` shows object-specific values.
- Calling `student5.get_cgpa()` uses the instance method to get the value.

### Types of constructors

- Default constructor: only `self` parameter.
- Parameterized constructor: `self` plus other parameters like `name`, `cgpa`.
- Python does not allow multiple constructors in the same class.
- You cannot write more than one `__init__()` in a class in Python.
- This is different from C++ and Java where multiple constructors are allowed.
- In Python, there can exist only one `__init__()` per class.

### Attributes in detail

- Attributes are variables that store data for the class or its instances.
- There are two types of attributes in Python:
  1. class attribute — belongs to the class and is common to all objects,
  2. instance attribute — belongs to one object and can be different for each object.
- Example: a class attribute can be `college`, while each student object has its own `name` and `cgpa`.
- Instance attributes may be unique and each object has a separate memory location for them.
- In `class Student4:`, `college = "Abc"` is a class attribute.
- The constructor `def __init__(self, name, cgpa):` creates instance attributes.
- You can access class attributes with the class name, like `Student4.college`.
- You cannot access instance attributes with the class name.
- Using the object name gives access to both class and instance attributes.

### Attribute priority

- When the same name exists in both class and instance attributes,
- the instance attribute has higher priority.
- Example: `PI = 3.1` as a class attribute and `self.PI = 3.1415` as an instance attribute.
- Printing `student7.PI` gives `3.1415`, while `Student5.PI` gives `3.1`.

### Method types in Python

1. Instance methods
   - `self` is mandatory.
   - They can access both class and instance attributes.
   - Example: `def get_info(self):` prints object data and class storage type.

2. Class methods
   - First parameter is `cls`.
   - They can access only class attributes.
   - Defined with the `@classmethod` decorator.
   - Example: `def get_storage(cls):` prints the class-level storage type.

3. Static methods
   - No compulsory parameter, not even `self`.
   - They cannot access instance or class attributes.
   - Defined with the `@staticmethod` decorator.
   - They are standalone functions inside the class.
   - Example: `def calc_discount(price, discount):` calculates final price.

### Using static methods correctly

- Static methods are useful when the function does not need class or instance data.
- In `Laptop3`, `calc_discount` uses only `price` and `discount` arguments.
- Because the logic is related to the object’s behavior, it still belongs inside the class.

### Example project: online product store

- `class Product:` tracks each product with `name` and `price`.
- `Product.count = 0` is a class attribute counting all created products.
- In `__init__`, `Product.count += 1` increments the total.
- If `self.count != count`, a new instance attribute would be created instead of updating the class count.
- The class method `get_count()` prints the total number of products.
- A static method can calculate discount based on a percentage.

## Notes from `oops_concepts.ipynb`

The notebook adds more practice examples and explains OOP concepts clearly:

- classes and objects,
- default constructor example,
- parameterized constructor example,
- class attributes and instance attributes,
- instance method, class method, static method examples,
- encapsulation with private data and getters/setters,
- single inheritance example,
- multi-level inheritance example,
- multiple inheritance example,
- abstraction using `ABC` and `@abstractmethod`,
- polymorphism examples like operator overloading, function overriding, and duck typing.

## How to use this project

1. Open `code.py` and read the comments carefully.
2. Run the file with Python.
3. Try changing values or adding more objects.
4. Open `oops_concepts.ipynb` to see more examples and practice different OOP patterns.

## Summary

This project is a learning resource for Python OOP. It covers how to build classes, create objects, use constructors, and organize code with different kinds of methods. It also explains how Python handles attributes and how to use OOP design patterns in a simple way.