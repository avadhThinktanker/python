# Python Data Types

Python has several built-in data types that are essential for programming. This document covers the most commonly used data types with examples and use cases.

## Numeric Types

### Integer (int)

Whole numbers without decimal points.

```python
age = 25
count = -10
big_number = 1000000
```

### Float

Numbers with decimal points.

```python
price = 19.99
temperature = -5.5
pi = 3.14159
```

### Complex

Numbers with real and imaginary parts.

```python
complex_num = 3 + 4j
another_complex = complex(2, 5)  # 2 + 5j
```

## Text Type

### String (str)

Sequence of characters enclosed in quotes.

```python
name = "Alice"
message = 'Hello, World!'
multiline = """This is a
multiline string"""
```

## Boolean Type

### Boolean (bool)

Represents True or False values.

```python
is_active = True
is_complete = False
result = 5 > 3  # True
```

## Sequence Types

### List

Ordered, mutable collection of items.

```python
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
```

### Tuple

Ordered, immutable collection of items.

```python
coordinates = (10, 20)
colors = ("red", "green", "blue")
single_item = (42,)  # Note the comma
```

### Range

Represents a sequence of numbers.

```python
numbers = range(5)        # 0, 1, 2, 3, 4
even_nums = range(0, 10, 2)  # 0, 2, 4, 6, 8
```

## Mapping Type

### Dictionary (dict)

Collection of key-value pairs.

```python
person = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

scores = {"math": 95, "science": 87, "english": 92}
```

## Set Types

### Set

Unordered collection of unique items.

```python
unique_numbers = {1, 2, 3, 4, 5}
colors = {"red", "green", "blue"}
```

### Frozen Set

Immutable version of a set.

```python
immutable_set = frozenset([1, 2, 3, 4])
```

## None Type

### NoneType

Represents the absence of a value.

```python
result = None
empty_value = None
```

## Type Checking

You can check the type of any variable using the `type()` function:

```python
print(type(42))          # <class 'int'>
print(type(3.14))        # <class 'float'>
print(type("hello"))     # <class 'str'>
print(type([1, 2, 3]))   # <class 'list'>
```

## Type Conversion

Convert between different data types:

```python
# String to integer
num_str = "123"
num_int = int(num_str)

# Integer to string
age = 25
age_str = str(age)

# String to float
price_str = "19.99"
price_float = float(price_str)

# List to tuple
my_list = [1, 2, 3]
my_tuple = tuple(my_list)
```

## Mutable vs Immutable

**Mutable** (can be changed after creation):

- Lists
- Dictionaries
- Sets

**Immutable** (cannot be changed after creation):

- Integers
- Floats
- Strings
- Tuples
- Frozen sets

## Common Operations

### String Operations

```python
text = "Python Programming"
print(text.lower())      # python programming
print(text.upper())      # PYTHON PROGRAMMING
print(text.split())      # ['Python', 'Programming']
print(len(text))         # 18
```

### List Operations

```python
numbers = [1, 2, 3]
numbers.append(4)        # [1, 2, 3, 4]
numbers.extend([5, 6])   # [1, 2, 3, 4, 5, 6]
numbers.remove(2)        # [1, 3, 4, 5, 6]
```

### Dictionary Operations

```python
person = {"name": "Alice", "age": 30}
person["city"] = "Boston"     # Add new key-value pair
print(person.keys())          # dict_keys(['name', 'age', 'city'])
print(person.values())        # dict_values(['Alice', 30, 'Boston'])
```

This documentation provides a solid foundation for understanding Python's built-in data types and their usage.
