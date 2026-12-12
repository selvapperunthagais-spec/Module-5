# ==============================================================================
# Module 5 - All 5 Python Programs
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. Constructors : Welcome Message with Student Name
# ------------------------------------------------------------------------------
class Student:
    def __init__(self):
        self.a = input("Enter student name: ")

    def show(self):
        print("This is non-parameterized constructor")
        print("Welcome,", self.a)


def q1_constructor():
    print("--- 1. Constructor Welcome Message ---")
    s = Student()
    s.show()


# ------------------------------------------------------------------------------
# 2. Destructor
# ------------------------------------------------------------------------------
class Demo:
    def __init__(self):
        self.status = "Alive"
        print("Object status:", self.status)

    def __del__(self):
        print("Object is being destroyed")


def q2_destructor():
    print("\n--- 2. Destructor ---")
    obj = Demo()
    del obj


# ------------------------------------------------------------------------------
# 3. Hierarchical Inheritance
# ------------------------------------------------------------------------------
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


def q3_hierarchical_inheritance():
    print("\n--- 3. Hierarchical Inheritance ---")
    e_name = input("Enter employee name: ")
    e_age = int(input("Enter employee age: "))
    e_id = input("Enter employee ID: ")
    e_dept = input("Enter employee department: ")
    emp = Employee(e_name, e_age, e_id, e_dept)

    p_name = input("Enter patient name: ")
    p_age = int(input("Enter patient age: "))
    p_id = input("Enter patient ID: ")
    p_disease = input("Enter patient disease: ")
    pat = Patient(p_name, p_age, p_id, p_disease)

    emp.getEmployeeDetails()
    pat.getPatientDetails()


# ------------------------------------------------------------------------------
# 4. Multilevel Inheritance
# ------------------------------------------------------------------------------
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


def q4_multilevel_inheritance():
    print("\n--- 4. Multilevel Inheritance ---")
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    location = input("Enter location: ")
    gc = Grandchild(name, age, location)
    print("Name:", gc.getName())
    print("Age:", gc.getAge())
    print("Location:", gc.getLocation())


# ------------------------------------------------------------------------------
# 5. Multiple Inheritance
# ------------------------------------------------------------------------------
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


def q5_multiple_inheritance():
    print("\n--- 5. Multiple Inheritance ---")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    d = Derived()
    print("Summation:", d.Summation(a, b))
    print("Subtraction:", d.Subtraction(a, b))
    print("Division:", d.Division(a, b))


if __name__ == "__main__":
    q1_constructor()
    q2_destructor()
    q3_hierarchical_inheritance()
    q4_multilevel_inheritance()
    q5_multiple_inheritance()
