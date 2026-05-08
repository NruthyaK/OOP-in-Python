# class creation--> class className : (features)
class Student:
    subject="Python"
#now all the objects will be created with a property called subject

student1=Student() #object creation
# Student constructor ; student1 is the object
print(student1) 
# output = <__main__.Student object at 0x000002C9F5078440> this is the memory location where the object student1 has been stored and this address is not fixed, it may change evrytime
student2=Student() 
print(student2) 
#this means that we can create n numbers of objects of a single class



# DOT OPERATOR
class Student1:
    subject = "Python"
    college = "ABC"
    year = "3rd year"
student3 = Student1() # object creation 
print(student3.subject, student3.college, student3.year)
# output = Python ABC 3rd year (only for 1 student), but if we want to print the same for multiple students like 3k to 4k students, store all the student objects in a LIST and print using a for loop



# WHAT DOES A CLASS STORE?
# in general, a class will mainly contain 2 things of the object 1. properties/attributes such as cgpa, name, address, subject and 2. behavious/methods(functions -- def) like a method to calculate average marks, cgpa, etc 
print(type(student3)) # output is <class '__main__.Student1'>



# PRE DEFINED CLASSES
#suppose
l=[1,2,3]
print(type(l)) # output is <class 'list'>
#that means, the class 'list' is already predefined 
#suppose
s=set()
print(type(s)) # output is <class 'set'>, that means we are using the set() constructor, where 'set' is a predefined class in python, we are simply creating an object



# METHOD CREATION 

# the default method(constructor) that exists in a class is called as __init__ method
# CONSTRUCTOR --> it is a function which is mainly use to construct or create an object, in python we have __init__() method
# __init__() is a special method that gets called everytime we create an object (automatically)
# () --> tells python to call the constructor
# the __init__() method will be automatically written by python if we done, which takes a paratameter 'self'
# self --> stores the current instance of the class / currect reference to the object
#self is a compulsory parameter.


class Student2:
    def __init__(self): # default constructors
        print("The constructor was called...")
student4=Student2()
# output = The constructor was called... --> printed without using print()
#even though we passed the self parameter in the class method, we dont have to pass any argument during the object creation



# PASSING ARGUMENT DURING OBJECT CREATION and CREATION OF USER DEFINED METHODS IN THE CLASS
class Student3:
    def __init__(self, name, cgpa):#parameterized constructor
        #since the value of these parameters is different for different objects, these parameters are also called as instance attributes
        self.name = name
        self.cgpa = cgpa

    def get_cgpa(self):
        #instance methods
        return self.cgpa
#since 'self' actually points to the object in the memory, self.name will point to the name attribute of that particular oject
student5=Student3("Shradha",9.5)
student6=Student3("Ravi", 9.4)
print(student5.name, student5.cgpa) # output = Shradha 9.5

#calling user defined class method using class name and dot operator
print(student5.get_cgpa()) # output = 9.5



# TYPES OF CONSTRUCTORS
#1. default constructor --> contains only self parameter
#2. parameterized constructor --> the constructor with various parameters like self, name, cgpa (user defined)

# NOTE : writing multiple constructors in the same class is not allowed in python. such as 1 or more __init__()s are not allowed in PYTHON but are allowed in C++ and JAVA
# there can exist only 1 __init__() per class and this is the standard we must follow in Python



# ATTRIBUTES -->  variables that store data belonging to a class or its instances. There exists 2 types of attributes in python:
# 1. class attribute --> belongs to a class (common to all objects of that class)
# 2. instance attribute --> belongs to an instance / object (can be unique --> objects of the same class have different values an attribute can store)

# EXAMPLE : the class attributes can be name, cgpa, rollnumber, etc ; but each student object will store different/same name but different rollnumber. thus the instance attributes may be unique and the memory location is also unique.

class Student4:
    college = "Abc" # class attribute
    def __init__(self, name, cgpa): #instance attribute and parameterized constructor
        self.name = name
        self.cgpa = cgpa

student6 = Student4("XYZ", 9.6)
print(student6.name)    # output = XYZ
print(Student4.college) # output = Abc 
# NOTE : we can access the attributes using the className for class attributes, but we cannot for instance attributes -->error
# also, using the objectName, we can access both class and instance attributes, but using className we can access only the class attributes



# PRIORITIES OF THE ATTRIBUTES 
# instance attribute > class attribute 

class Student5:
    college = "CMR" # class attribute
    PI = 3.1
    def __init__(self, name): 
        self.name = name
        self.PI = 3.1415
student7 = Student5("NK")
print(student7.PI)  # output = 3.1415 --> instance attribute value
print(Student5.PI)  # output = 3.1 -->class attribute value



# TYPES OF METHODS IN PYTHON

# 1. instance method --> the self is a manudatory parameter --> they can access the class as well as the instance attributes 
# Example
class Laptop1:
    storage_type = "ssd"
    def __init__(self, RAM, storage):
        self.RAM = RAM
        self.storage = storage
    def get_info(self): # instance method
        print(f"the laptop has {self.RAM} RAM and {self.storage} {self.storage_type}")
        # storage_type is class attribute
l1 = Laptop1("16gb","512gb")
l1.get_info() # output = the laptop has 16gb RAM and 512gb ssd

# 2. class mathod --> 1st parameter is cls, can only access class attributes, not instance attributes --> here we also use a decorator 
# DECORATOR --> is a function which inputs another function and returns the same function after its behavious is changed--> written on top of a method with   @classmethod
class Laptop2:
    storage_type = "ssd"
    def __init__(self, RAM, storage):
        self.RAM = RAM
        self.storage = storage
    @classmethod
    def get_storage(cls):
        print(f"storage type = {cls.storage_type}")

    def get_info(self): # instance method
        print(f"the laptop has {self.RAM} RAM and {self.storage} {self.storage_type}")
        # storage_type is class attribute
l2 = Laptop2("16gb","512gb")
l2.get_info()


# 3, static methods --> no compulsory parameter, not even self. they cannot access instance nor class attributes. the specialmethod decorator is @staticmathod --> sstandalone methods

class Laptop3:
    storage_type = "ssd"
    def __init__(self, RAM, storage):
        self.RAM = RAM
        self.storage = storage
    def get_info(self): # instance method
        print(f"the laptop has {self.RAM} RAM and {self.storage} {self.storage_type}")
        # storage_type is class attribute

    @staticmethod
    def calc_discount(price,discount):
        final_price = price - (discount * price / 100) 
        print(f"discounted price = {final_price}")


l3 = Laptop3("16gb","512gb")
l3.calc_discount(40_000, 10) #output = 36000

# fnx ==> (price,discount) => final price---> this method is notusing class as well as instance attributes. but because it is using the data related to the object, we can use a static method inside the class to write this logic 




# EXAMPLE : Design & create an online store for Products (name, price). Track total products being created. Create a static method to calculate discount on each product based on a % parameter.

class Product:
    count = 0
    def __init__(self, name, price):
        self.name = name
        self.price = price
        Product.count+=1
        # self.count != count --> now attribute will be created for self 

    @classmethod
    def get_count(cls):
        print(f"Total products = {cls.count}")

    @staticmethod
    def calc_disc(price, discount_percentage):
        print(f"discounted price = {price * discount_percentage / 100 }")
        
p1 = Product("phone",10_000)
p2 = Product("laptop",50_000)
p3 = Product("pen",10)

Product.get_count() # output = Total products = 3
p1.calc_disc(10_000,12) # output = discounted price = 1200.0




# OOP PILLARS

# 1. Encapsulation : wrapping data and functions into a single unit (capsule) + data hiding
# Example : Bank account --> details which are sensitive are hidden from other methods int he same class. 
# here the data is divided into 3 categories, public data(accessible everywhere), private data(accessableonly inside the class) and protected attribute( class + subclass can access it)

# protected --> use _ eg self._balance = balance
# private --> use __ (double _) eg self.__balance = balance -->data mangling
#generally we cannot access private attributes and methods outside the class. but we can enforce it by using getters and setters


class BankAccount:
    def __init__(self, accName, accBal, accNo):
        self.accName = accName
        self.__accBal = accBal # private
        self._accNo = accNo # protected

    def get_accNo(self):
        return self._accNo
    def set_balance(self, newBal): # setter method
        self.__caccBal = newBal
    def get_accBal(self):
        return self.__accBal
    
c1 = BankAccount("Rahul Kumar", 100_000,101)
print(c1.accName) # output = Rahul Kumar 100000
# ideally, these attributes ahould not be accessible but by default they are public attributes 
# --- print(c1.accNo) # output = AttributeError: 'BankAccount' object has no attribute 'accNo'

print(c1.get_accNo()) # output = 101 --> protecetd and private are accessible now.

# to access private variable / attribute
print(c1.accName, c1._BankAccount__accBal) # Rahul Kumar 100000
# but due to this accessing, the concept of encapsulation is of no use



# 2. Abstraction : showing only necessary details to the user --> using abstraction, we create abstract classes, ie they are the blueprint for other classes. they are available in abc module. to use it, we need to import it

# NOTE : INTERVIEW Q: difference between data hiding and abstraction
#data hiding --> we specify the level of the data either public, private or protected
# whereas in abstraction we decide which data to hide and what to show to the user. we dont show what ml algorithms are used.

from abc import ABC, abstractmethod # abstract based classes <-- abc
# we donot directly implement the method of the abstract class but we can only by making the object of it

#hiding the implementation details  in the abstract class thus the inherited classes can implement this in their own way
class Animal(ABC):# abstract class 
    @abstractmethod
    def makeSound(self): # abstract method 
        pass
class Lion(Animal):
    def makeSound(self):
        print("Roar!")

l1 = Lion()
l1.makeSound() # output = Roar!




# 3. Inheritance : transfering the properties form the parent to the child classes ; reusing attributes and methods from a parent(base) class. 
# EXAMPLE : college employee can have a working time --> start time and end time. at a college, we have types of employees such as teachers, admin staff. instead of defining startTime and endTime for both separately, the properties of Employee can be passed to the teachers class and adminStaff class also (subclasses)

# NOTE : here, A) if we want to pass the properties to child class but keep it private --> make it PROTECTED ; B) if we do not want to pass the properties to the child class --> make it PRIVATE

# SINGLE LEVEL INHERITANCE : employee-> teacher
class Employee: # parent class
    startTime = "9:10 am"
    endTime = "4:05 pm"
class Teacher(Employee): # child class 1
    def __init__(self, sub):
        self.sub = sub
class AdminStaff(Employee):
    def __init__(self, role):
        self.role = role


t1=Teacher("Math")
a1=AdminStaff("Manager")
print(a1.role, a1.startTime, a1.endTime) # Manager 9:10 am 4:05 pm
print(t1.startTime, t1.endTime)  #output = 9:10 am 4:05 pm
#  no startTime and endTIme attributes are created in the Teacher subclass, yet we can access all the attributes of the parent class Employee


# MULTI LEVEL INHERITANCE : grandfather -> father-> son
class Accountant(AdminStaff):
    def __init__(self, sal, role):
        super().__init__(role) # invoke parent constructor
        self.sal=sal

accountant1=Accountant(25000,"hod")
print(accountant1.role, accountant1.sal) # hod 25000

# MULTIPLE INHERITANCE student can act as a teacher ir teacher --> TA <--student
class Teacher1:
    def __init__(self, salary):
        self.salary = salary
class Student :
    def __init__(self, gpa):
        self.gpa = gpa
class TA(Teacher1, Student):
    def __init__(self, salary,gpa,name):
        super().__init__(salary)
        Student.__init__(self,gpa)
        self.name = name
    
ta1 = TA(15_000,"Shradha",9.7)
print(ta1.name, ta1.salary, ta1.gpa) # Shradha 15000 9.7
#multiple inheritance is not possible in java




# 4. Polymorphism : same function/operators used in multiple ways
# poly - many, morphism - forms
# operator overloading Eg the '+' operator will add numbers as well as concatenate the strings
# two types --> function overriding, duck typing

print(1+2,"hello"+"_world") # output = 3 hello_world

# FUNCTION OVERRIDING --> it is a mechanism in polymorphism where the parent as well as the child class will have the exact same methods with the same name --> redefining the parent class methods in the child class 

class Emp:
    def get_designation(self):
        print("designation = Employee")

class Teach(Emp):
    def get_designation(self):
        print("designation = Teacher")

teach1 = Teach()
teach1.get_designation() # output = designation = Teacher
# fucntion overriding


# DUCK TYPING --> if something walks like a duck and quacks like a duck --> DUCK

#if there exists 2 or more class which are not related (no inheritance) but their methods perform the same task, then we can give the same method with same methodName to them 

class Lawyer:
    def get_designation(self):
        print("designation = Lawyer")
class Police:
    def get_designation(self):
        print("designation = Police")

lawyer1=Lawyer()
lawyer1.get_designation() # output => designation = Lawyer
designation = Lawyer

police1=Police()
police1.get_designation() # output => designation = Police






