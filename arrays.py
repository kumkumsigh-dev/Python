# Creating Arrays (Lists in Python)
# List of numbers
numbers = [10, 20, 30, 40]

# List of strings
fruits = ["apple", "banana", "mango"]

# Mixed data types
mixed = [1, "hello", 3.14, True]

# Accessing Elements
fruits = ["apple", "banana", "mango"]

print(fruits[0])   # apple
print(fruits[1])   # banana
print(fruits[-1])  # mango (negative index = from end)

# Changing Values Update
fruits = ["apple", "banana", "mango"]
fruits[1] = "grapes"
print(fruits)  # ['apple', 'grapes', 'mango']

# Adding & Removing Elements
fruits = ["apple", "banana"]

# Add
fruits.append("mango")     # ['apple', 'banana', 'mango']
fruits.insert(1, "grapes") # ['apple', 'grapes', 'banana', 'mango']

# Remove
fruits.remove("banana")    # ['apple', 'grapes', 'mango']
popped = fruits.pop()      # removes last → 'mango'
del fruits[0]              # delete by index

# Array Length
fruits = ["apple", "banana", "mango"]
print(len(fruits))  # 3

# Looping Through Arrays
fruits = ["apple", "banana", "mango"]

# Normal loop
for fruit in fruits:
    print(fruit)

for i in range(len(fruits)):
    print(i, fruits[i])
#   0 apple ,
# 1 banana
# 2 mango  OUTPUT

# Useful List Methods in Python
numbers = [10, 20, 30, 40]

print(numbers.index(20))     # 1 (position of element)
print(30 in numbers)         # True (check if exists)

numbers.append(50)           # [10, 20, 30, 40, 50]
numbers.extend([60, 70])     # [10, 20, 30, 40, 50, 60, 70]
numbers.sort()               # [10, 20, 30, 40, 50, 60, 70]
numbers.reverse()            # [70, 60, 50, 40, 30, 20, 10]
copy_list = numbers.copy()   # make a copy


# Slicing Arrays
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])   # [20, 30, 40]
# index 1 to 4

print(numbers[:3])    # [10, 20, 30]
# empty: mean 0 to 3 index

print(numbers[3:])    # [40, 50, 60]
# start print  3 index to end index


print(numbers[::2])   # [10, 30, 50] (step of 2)
# remove every 2nd index as value given

# Array Module (array)
# Python has an array module for same-type elements only.

import array

# array(typecode, [values])
numbers = array.array('i', [10, 20, 30, 40])

print(numbers[0])  # 10
numbers.append(50)
numbers.remove(20)
print(numbers)     # array('i', [10, 30, 40, 50])


arr=[1,2,3,4]
value= int (input ("enter values :"))
arr.append(value)
print(arr)

arr=[1,2,3,4]
# value= int (input ("enter values :"))
arr.insert(2,5)
# 2  index mai 5 add insert kr do
print(arr)

arr.pop()
# last element remove
print(arr)

arr.remove(5)
# remove 2 number in arrays not accoding index
print(arr)

# slice remove or cut index number which you given accoding to index
arr=[1,2,3,4]
print(arr[1:4])
# [2, 3, 4]

print(arr[-3:])
# thats mean reversed index remove krega

arr=[1,2,3,4,5]

if 3 in arr:
    print("yes 3 is there ")

    # min and max value in arrays

arr=[1,2,3,4,5,6]
print(min(arr))

print(max(arr))
print(sum(arr))
# short the arrays
arr.sort()
print(arr)

arr.sort(reverse=True)
print(arr)

