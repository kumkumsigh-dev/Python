# A tuple is an ordered, immutable collection of items in Python.
# we can not modify it once it is created
# Creating a tuple
my_tuple = (1, 2, 3, 4)
print(my_tuple)  # Output: (1, 2, 3, 4)


t1 = (1, 2, 3)
t2 = (4, 5, 6)

# Concatenation
print(t1 + t2)  # Output: (1, 2, 3, 4, 5, 6)

# Repetition
print(t1 * 2)  # Output: (1, 2, 3, 1, 2, 3)

# search number
print(2 in t1)  # Output: True
