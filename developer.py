class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Employee:
    def __init__(self, employee_id, salary):
        self.employee_id = employee_id
        self.salary = salary

class Developer(Person, Employee):
    def __init__(self, name, age, employee_id, salary, programming_language):
        Person.__init__(self, name, age)
        Employee.__init__(self, employee_id, salary)
        self.programming_language = programming_language

# Example usage
dev = Developer("Zaid", 28, "E123", 75000, "Python")

print(f"Name: {dev.name}")
print(f"Age: {dev.age}")
print(f"Employee ID: {dev.employee_id}")
print(f"Salary: ${dev.salary}")
print(f"Programming Language: {dev.programming_language}")
