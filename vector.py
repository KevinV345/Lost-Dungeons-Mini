# vector.py
import math

class VECTOR:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def multiply(self, number):
        self.x *= number
        self.y *= number
        return self

    def divide(self, number):
        if number != 0:
            self.x /= number
            self.y /= number
        else:
            self.x = 0
            self.y = 0
        return self

    def get_magnitude(self):
        return math.sqrt(self.x**2 + self.y**2)

    def rotate(self, angle):
        mag = self.get_magnitude()
        ang = self.get_angle()
        angle_radians = math.radians(angle)
        ang_radians = math.radians(ang)
        self.x = mag * math.cos(angle_radians + ang_radians)
        self.y = -mag * math.sin(angle_radians + ang_radians)
        return self

    def normalize(self):
        mag = self.get_magnitude()
        if mag != 0:
            self.x /= mag
            self.y /= mag
        return self

    def get_angle(self):
        return math.degrees(math.atan2(self.x, self.y))

# Helper functions for VECTOR
def distance(p1, p2):
    return VECTOR(p1.x - p2.x, p1.y - p2.y).get_magnitude()

# Operator overloading
def vector_add(v1, v2):
    return VECTOR(v1.x + v2.x, v1.y + v2.y)

def vector_subtract(v1, v2):
    return VECTOR(v1.x - v2.x, v1.y - v2.y)

def vector_multiply(v1, v2):
    return VECTOR(v1.x * v2.x, v1.y * v2.y)

def vector_add_inplace(v1, v2):
    v1.x += v2.x
    v1.y += v2.y

def vector_subtract_inplace(v1, v2):
    v1.x -= v2.x
    v1.y -= v2.y

def vector_equal(v1, v2):
    return v1.x == v2.x and v1.y == v2.y

def vector_not_equal(v1, v2):
    return v1.x != v2.x or v1.y != v2.y
