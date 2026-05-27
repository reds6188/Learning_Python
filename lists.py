fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5, 6]

print(f'Fruits list: {fruits}')
print(f'Number list: {numbers}')

# Item access
firstNumber = numbers[0]
lastNumber = numbers[-1]
print(f'First number: {firstNumber}')
print(f'Last number: {lastNumber}')

# Range
print(f'Second and third numbers: {numbers[1:3]}')
print(f'First two numbers: {numbers[:2]}')
print(f'Last two numbers: {numbers[-2:]}')
print(f'Even index numbers: {numbers[::2]}')
print(f'Odd index numbers: {numbers[1::2]}')

# Change single item
fruits[1] = "orange"
print(fruits) # Output: ['apple', 'orange', 'cherry']
numbers[-1] = 9
print(numbers) # Output: [1, 2, 3, 4, 5, 9]

# Change a range of items
fruits[0:2] = ["pear", "lemon"]
print(fruits) # Output: ['pear', 'lemon', 'cherry']
numbers[-2:] = [7, 8]
print(numbers) # Output: [1, 2, 3, 4, 7, 8]

# Add a item
fruits.append('watermelon')
print(fruits) # Output: ['pear', 'lemon', 'cherry', 'watermelon']
fruits.insert(1, "peach")
print(fruits) # Output: ['pear', 'peach', 'lemon', 'cherry', 'watermelon']

# Extend a list
tropical_fruits = ["mango", "pineapple", "papaya"]
fruits.extend(tropical_fruits)
print(fruits) # Output: ['pear', 'peach', 'lemon', 'cherry', 'watermelon', 'mango', 'pineapple', 'papaya']

# Remove a item
fruits.remove("mango")
print(fruits) # Output: ['pear', 'peach', 'lemon', 'cherry', 'watermelon', 'pineapple', 'papaya']
fruits.pop(-2)
print(fruits) # Output: ['pear', 'peach', 'lemon', 'cherry', 'watermelon', 'papaya']
fruits.pop() # Remove the last item
print(fruits) # Output: ['pear', 'peach', 'lemon', 'cherry', 'watermelon']
del fruits[3]
print(fruits) # Output: ['pear', 'peach', 'lemon', 'watermelon']
fruits.clear()
print(fruits) # Output: []

# Remove multiple items
del numbers[2:4]
print(numbers) # Output: [1, 2, 7, 8]
