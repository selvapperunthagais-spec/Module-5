# Module 5 - Constructors, Destructors & Inheritance

All 5 completed Python programs are combined in [`Module5.py`](./Module5.py), with full record solutions and output screenshots below.

---

## 1. Constructors - Welcome Message with Student Name

### Aim
To write a Python program that creates a `Student` class with a non-parameterized constructor and a `show` method.

### Algorithm
- Define class `Student` with `__init__(self)` reading the student's name into `self.a`.
- Define `show(self)` to print `"This is non-parameterized constructor"` and welcome message.
- Instantiate `Student()` and call `show()`.

### Program
```python
class Student:
    def __init__(self):
        self.a = input("Enter student name: ")

    def show(self):
        print("This is non-parameterized constructor")
        print("Welcome,", self.a)

s = Student()
s.show()
```

### Output
![1. Constructors - Welcome Message with Student Name Output](./M5_output1.png)

### Result
The `Student` constructor and welcome message were executed successfully.

---

## 2. Destructor in Python

### Aim
To write a Python program demonstrating `__init__` and `__del__` in a `Demo` class.

### Algorithm
- Define `Demo` with `__init__` setting `self.status = "Alive"` and printing it.
- Define `__del__` to print a destruction message.
- Create an instance of `Demo` and delete it with `del`.

### Program
```python
class Demo:
    def __init__(self):
        self.status = "Alive"
        print("Object status:", self.status)

    def __del__(self):
        print("Object is being destroyed")

obj = Demo()
del obj
```

### Output
![2. Destructor in Python Output](./M5_output2.png)

### Result
The constructor and destructor behavior were demonstrated successfully.

---

## 3. Hierarchical Inheritance

### Aim
To write a Python program using hierarchical inheritance with base class `Details` and derived classes `Employee` and `Patient`.

### Algorithm
- Define base class `Details` with `name`, `age`, `getName()`, `getAge()`.
- Derive `Employee` and `Patient` from `Details` with their own attributes and display methods.
- Accept inputs and display details for both.

### Program
```python
class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print(f"Employee -> Name: {self.getName()}, Age: {self.getAge()}, ID: {self.employee_id}, Dept: {self.department}")

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print(f"Patient -> Name: {self.getName()}, Age: {self.getAge()}, ID: {self.patient_id}, Disease: {self.disease}")

emp = Employee(input("Enter employee name: "), int(input("Enter employee age: ")), input("Enter employee ID: "), input("Enter employee department: "))
pat = Patient(input("Enter patient name: "), int(input("Enter patient age: ")), input("Enter patient ID: "), input("Enter patient disease: "))
emp.getEmployeeDetails()
pat.getPatientDetails()
```

### Output
![3. Hierarchical Inheritance Output](./M5_output3.png)

### Result
Hierarchical inheritance was implemented and verified successfully.

---

## 4. Multilevel Inheritance

### Aim
To write a Python program using multilevel inheritance (`Parent` -> `Child` -> `Grandchild`) to collect and display name, age, and location.

### Algorithm
- Define `Parent`, `Child(Parent)`, and `Grandchild(Child)` using `super()`.
- Read `name`, `age`, and `location`, instantiate `Grandchild`, and print details.

### Program
```python
class Parent:
    def __init__(self, name):
        self.name = name

    def getName(self):
        return self.name

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def getAge(self):
        return self.age

class Grandchild(Child):
    def __init__(self, name, age, location):
        super().__init__(name, age)
        self.location = location

    def getLocation(self):
        return self.location

gc = Grandchild(input("Enter name: "), int(input("Enter age: ")), input("Enter location: "))
print("Name:", gc.getName())
print("Age:", gc.getAge())
print("Location:", gc.getLocation())
```

### Output
![4. Multilevel Inheritance Output](./M5_output4.png)

### Result
Multilevel inheritance was implemented and verified successfully.

---

## 5. Multiple Inheritance

### Aim
To write a Python program to calculate Summation, Subtraction, and Division using multiple inheritance.

### Algorithm
- Define `Calculation1` with `Summation(a, b)` and `Calculation2` with `Subtraction(a, b)`.
- Define `Derived(Calculation1, Calculation2)` with `Division(a, b)`.
- Prompt user for two numbers and print all three operation results.

### Program
```python
class Calculation1:
    def Summation(self, a, b):
        return a + b

class Calculation2:
    def Subtraction(self, a, b):
        return a - b

class Derived(Calculation1, Calculation2):
    def Division(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
d = Derived()
print("Summation:", d.Summation(a, b))
print("Subtraction:", d.Subtraction(a, b))
print("Division:", d.Division(a, b))
```

### Output
![5. Multiple Inheritance Output](./M5_output5.png)

### Result
Multiple inheritance arithmetic operations were executed successfully.

---
