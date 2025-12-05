# Q1.

s = input("Enter a string: ")
i = int(input("Enter an integer: "))
f = float(input("Enter a float: "))

print(type(s), type(i), type(f))

result = [str(s), str(i), str(f)]
print(result)


#Q2

x = "25"
y = 5
print(int(x) * y)   # convert string to integer

#q3

c = float(input("Enter temperature in Celsius: "))

k = c + 273.15
f = (c * 9/5) + 32

print(k, type(k))
print(f, type(f))

#q4

a = 5
b = 10
a, b = b, a
print(a, b)

#q5

a, b, c = 1, 2, 3
a, b, c = a+1, b+2, c+3
print(a, b, c)

#6

data = ["Python", 3.12, True, 500]
lang, version, status, value = data
print(lang, version, status, value)

#q7

age = input("Enter your age: ")

if age.isdigit():
    age = int(age)
    print("Valid age:", age)
else:
    print("Invalid input. Age must be a number.")

#q8

nums = ["1", "2", "10", "25"]
nums = [int(n) for n in nums]
print(nums)

#q9

items = [True, 55, 3.14, "hello"]
items = [str(x) for x in items]
print(items)

#q10

values = [input(f"Enter value {i+1}: ") for i in range(5)]

print("First:", values[0])
print("Last:", values[-1])
print("All:", values)

#q11

nums = list(range(1, 51))
evens = [n for n in nums if n % 2 == 0]
print(evens)

#q12

import random
nums = [random.randint(1, 100) for _ in range(10)]
print(nums)

#q13

fruits = ["apple", "banana", "mango"]

fruits.append("orange")
fruits.insert(1, "kiwi")
fruits[fruits.index("banana")] = "grapes"
fruits.remove("mango")

print(fruits)

#q14

lst = [1, 2, 2, 3, 3, 3, 4]
unique = []
for x in lst:
    if x not in unique:
        unique.append(x)
print(unique)

#q15

names = ["fabrice", "john", "mary"]
upper_names = [name.upper() for name in names]
print(upper_names)

#q16

words = ["python", "Java", "ruby", "C++", "Go"]
words.sort(key=str.lower)
words.reverse()
print(words)

#q17

users = [
    {"name": "A", "age": 30},
    {"name": "B", "age": 22},
    {"name": "C", "age": 27}
]

users.sort(key=lambda x: x["age"])
print(users)

#q18

nums = [10, 4, 2, 50, 3]
nums = sorted(nums, reverse=True)
print(nums)

#q19

nums = list(range(1, 21))

first5 = nums[:5]
last5 = nums[-5:]
even_positions = nums[1::2]
reversed_list = nums[::-1]

print(first5, last5, even_positions, reversed_list)

#q20

data = [100, 200, 300, 400, 500]
middle = data[1:-1]
print(middle)

#q21

letters = ["P", "y", "t", "h", "o", "n"]
word = "".join(letters[0:6])
print(word)

#q22

nums = list(range(1, 31))

m3 = [n for n in nums if n % 3 == 0]
m5 = [n for n in nums if n % 5 == 0]
both = [n for n in nums if n % 3 == 0 and n % 5 == 0]

print(m3, m5, both)

#q23

sentence = input("Enter a sentence: ")
words = sentence.split()

print(words[:3])
print(words[-2:])
print(words[::-1])

#q24

s = "John,25,Engineer;Mary,30,Doctor;Sam,22,Designer"

records = [item.split(",") for item in s.split(";")]
print(records)

#q25

lst = []

for i in range(1, 20+1):
    lst.append(i)

lst = [x for x in lst if x % 2 == 0]

lst.sort(reverse=True)

print(lst[:3])




