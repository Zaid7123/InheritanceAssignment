# Base class
class Animal:
    def eat(self):
        print("The animal is eating.")

# Derived class
class Bird(Animal):
    def eat(self):
        print("The bird pecks at its food.")

    def fly(self):
        print("The bird is flying.")

# Example usage
bird = Bird()
bird.eat()  # Output: The bird pecks at its food.
bird.fly()  # Output: The bird is flying.
