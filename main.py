a = [1, 2, 3]
b = [1, 2, 3, 4]

print(a == b)

# Equality happen when two objects have the same data:
a.append(4)
print(a == b)
print(a is b)  # False
# is operator dentoes 'identity', an object is only identical to itself
c = b
# if two variables point to same object, changing one mutates also other variable because they point to the same object
print(c is b)  # True
b.append(5)
print(a, b, c)

# so python equality operators checks the value of two objects
# === used __eq__() internally and by default it works like or the same as identity


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)


a = Point(1, 2)
b = Point(1, 2)
c = a
# BEFORE OVERRIDING __eq__: Both '==' and 'is' gives 'False' , so we can say the default implementation of '==' is same as identity
# print(a == b) # False
# print(a is b) # False
# print(a == a)  # True
# print(c == a)  # True
# print(c is a) # True

# AFTER overiding the __eq__ method:
print(a == b)
# But, if object have different attribute values:
d = Point(4, 5)
print(a == d)  # False

#
print(a == None)  # False only happens because we have implemented "NotImplemented"
print(a.__eq__(None))

print("-" * 100)

# identity (is) doesnt lool at the object data instead the location of the object
a = [1, 2, 3]
b = [1, 2, 3]
print(a is b)  # False, point to different objects
# we can also see 'a' and 'b' have different object id:
print(f"{id(a) = }")
print(f"{id(b) = }")
# but
c = b
print(c is b)  # True

# both have same  OBJECT_ID
print(f"{id(c) = }")
print(f"{id(b) = }")

print("*" * 100)
# identity with integers (Better not to use 'is' to compare values , == is the good for value comparison)
x = 300
y = 300
print(x is y)  # True
print(f"{id(x) = }")
print(f"{id(y) = } ")

x = 3
y = 3
print(x is y)  # True

x, y = 300, 300
print(x is y)

x = 300
y = 257 + 43
print(x is y)
z = (x * 2) // 2
print(f"{x = }")
print(f"{z = }")
print(f"{x is z = }")
"""
Better not use identity with integers or strings use equality instead
"""
import sys

print(sys.version)
