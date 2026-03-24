# 5-mashq
import math

class Circle:
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Radius 0 dan katta bo'lishi kerak")

        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def circumference(self):
        return 2 * math.pi * self.radius

    def compare(self, other_circle):
        if self.radius > other_circle.radius:
            return self
        else:
            return other_circle

# 6-mashq
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, x):
        if x < 0 or x > 100:
            raise ValueError("Baho 0 va 100 oralig'ida bo'lishi kerak")
        self.grades.append(x)

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def is_passed(self):
        return self.average() >= 60
