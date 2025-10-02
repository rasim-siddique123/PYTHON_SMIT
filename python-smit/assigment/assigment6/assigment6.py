# Write a Python program to create a class representing a Circle. Include methods to calculate its area and perimeter.

import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        """Return the area of the circle"""
        return math.pi * (self.radius ** 2)

    def perimeter(self):
        """Return the perimeter (circumference) of the circle"""
        return 2 * math.pi * self.radius


if __name__ == "__main__":
    r = float(input("Enter the radius of the circle: "))
    circle = Circle(r)

    print(f"Area of circle: {circle.area():.2f}")
    print(f"Perimeter of circle: {circle.perimeter():.2f}")




# Write a Python program to create a person class. Include attributes like name, country and date of birth. Implement a method to determine the person's age.

from datetime import datetime

class Person:
    def __init__(self, name, country, date_of_birth):
        """
        date_of_birth must be in the format 'YYYY-MM-DD'
        """
        self.name = name
        self.country = country
        try:
            self.date_of_birth = datetime.strptime(date_of_birth, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date of birth must be in 'YYYY-MM-DD' format")

    def calculate_age(self):
        """Return the age in years"""
        today = datetime.today()
        age = today.year - self.date_of_birth.year

        # Adjust if birthday hasn't occurred yet this year
        if (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day):
            age -= 1
        return age


if __name__ == "__main__":
    person = Person("Ali", "Pakistan", "1995-08-14")
    print(f"Name: {person.name}")
    print(f"Country: {person.country}")
    print(f"Date of Birth: {person.date_of_birth.date()}")
    print(f"Age: {person.calculate_age()} years")



# Write a Python program to create a calculator class. Include methods for basic arithmetic operations.


class Calculator:
    def add(self, a, b):
        """Return the sum of two numbers"""
        return a + b

    def subtract(self, a, b):
        """Return the difference of two numbers"""
        return a - b

    def multiply(self, a, b):
        """Return the product of two numbers"""
        return a * b

    def divide(self, a, b):
        """Return the division of two numbers (handles divide by zero)"""
        if b == 0:
            return "Error! Division by zero."
        return a / b


# Example usage
if __name__ == "__main__":
    calc = Calculator()
    
    print("Addition: 10 + 5 =", calc.add(10, 5))
    print("Subtraction: 10 - 5 =", calc.subtract(10, 5))
    print("Multiplication: 10 * 5 =", calc.multiply(10, 5))
    print("Division: 10 / 5 =", calc.divide(10, 5))
    print("Division by zero: 10 / 0 =", calc.divide(10, 0))
