# PYTHON BASICS - For This Project
# Complete Guide to Python Concepts Used

## 📚 Introduction to Python

**Python** is a high-level, beginner-friendly programming language. It's used for:
- Web development
- Data analysis
- Artificial Intelligence
- Automation
- Scientific computing

### Why Python?
✅ Easy to learn and read
✅ Powerful libraries
✅ Large community support
✅ Used in AI/ML projects

---

## 🔤 Basic Data Types

### 1. String (Text)
```python
name = "Arpit"
message = "Water is essential for life"

# String operations
print(name)                    # Output: Arpit
print(name.upper())           # Output: ARPIT
print(len(name))              # Output: 5
```

### 2. Integer (Whole Numbers)
```python
ph = 7
bacteria = 5000
temperature = 25

# Arithmetic
result = ph + bacteria        # 5007
result = bacteria - ph        # 4993
result = 10 * 5              # 50
result = 10 / 5              # 2.0
```

### 3. Float (Decimal Numbers)
```python
ph = 7.5
turbidity = 3.2
temperature = 25.5

# Float operations
result = 7.5 + 2.5           # 10.0
result = 10.5 / 2            # 5.25
```

### 4. Boolean (True/False)
```python
is_safe = True
has_contamination = False

# Boolean operations
if is_safe:
    print("Water is safe")    # This executes
```

---

## 📦 Collections

### Lists (Ordered, Changeable)
```python
# Creating a list
water_tests = [7.2, 3.5, 0, 25]
diseases = ["Cholera", "Typhoid", "Dysentery"]

# Accessing elements
print(water_tests[0])         # 7.2 (first element)
print(water_tests[-1])        # 25 (last element)

# Modifying lists
water_tests.append(5)         # Add to end
water_tests.pop()             # Remove last item

# List operations
print(len(water_tests))       # Number of items
```

### Dictionaries (Key-Value Pairs)
```python
# Creating a dictionary
water_sample = {
    'pH': 7.5,
    'turbidity': 3.2,
    'bacteria': 0,
    'temperature': 25,
    'chemical': False
}

# Accessing values
print(water_sample['pH'])           # 7.5

# Modifying dictionaries
water_sample['pH'] = 7.8            # Change value

# Dictionary operations
print(len(water_sample))            # Number of key-value pairs
print('pH' in water_sample)         # True
```

---

## 🎮 Control Flow

### If-Elif-Else Statements
```python
ph = 7.2

if ph < 6.5:
    print("Acidic - unsafe")
elif ph > 8.5:
    print("Alkaline - unsafe")
else:
    print("pH is safe")
# Output: pH is safe
```

### Logical Operators
```python
ph = 7.5
bacteria = 0

# AND operator
if ph >= 6.5 and ph <= 8.5 and bacteria == 0:
    print("Water is safe")      # This executes

# OR operator
if ph < 6.5 or ph > 8.5:
    print("Unsafe pH")          # This doesn't execute

# NOT operator
if not (bacteria > 0):
    print("No bacteria")        # This executes
```

### Comparison Operators
```python
age = 25

print(age > 18)      # True
print(age < 50)      # True
print(age == 25)     # True
print(age != 25)     # False
```

---

## 🔁 Loops

### For Loop
```python
# Loop through a list
water_tests = [7.2, 3.5, 0, 25]

for value in water_tests:
    print(f"Value: {value}")

# Loop through dictionary
water_sample = {'pH': 7.5, 'bacteria': 0}
for key, value in water_sample.items():
    print(f"{key}: {value}")
```

### While Loop
```python
# Keep asking until valid input
choice = 0
while choice < 1 or choice > 5:
    choice = int(input("Enter 1-5: "))
    if choice < 1 or choice > 5:
        print("Invalid! Try again.")
```

### Break and Continue
```python
# Break - exits the loop
for i in range(10):
    if i == 5:
        break          # Stop when i is 5
    print(i)

# Continue - skip to next iteration
for i in range(5):
    if i == 2:
        continue        # Skip when i is 2
    print(i)
```

---

## 🔧 Functions

### Simple Function
```python
def greet():
    print("Hello, Water World!")

greet()              # Call the function
```

### Function with Parameters
```python
def analyze_ph(ph):
    if ph < 6.5:
        return "Acidic - Unsafe"
    elif ph > 8.5:
        return "Alkaline - Unsafe"
    else:
        return "Safe"

result = analyze_ph(7.2)
print(result)        # Output: Safe
```

### Function with Multiple Parameters
```python
def is_water_safe(ph, bacteria, turbidity):
    if ph >= 6.5 and ph <= 8.5 and bacteria == 0 and turbidity <= 5:
        return True
    return False

result = is_water_safe(7.2, 0, 3)  # True
```

---

## 📚 Classes and Objects

### Basic Class
```python
class WaterSample:
    def __init__(self, ph, bacteria):
        self.ph = ph
        self.bacteria = bacteria
    
    def is_safe(self):
        return self.ph >= 6.5 and self.bacteria == 0

# Create an object
sample1 = WaterSample(7.2, 0)
print(sample1.is_safe())    # True
```

### Class with Methods
```python
class WaterAnalyzer:
    def __init__(self):
        self.results = []
    
    def analyze(self, sample):
        if sample['bacteria'] == 0:
            return "Safe"
        else:
            return "Unsafe"

# Using the class
analyzer = WaterAnalyzer()
result = analyzer.analyze({'bacteria': 0})
print(result)               # Safe
```

---

## 📄 String Formatting

### f-Strings (Recommended)
```python
name = "Arpit"
ph = 7.5

# Simple interpolation
print(f"Hello, {name}!")    # Hello, Arpit!
print(f"pH is {ph}")        # pH is 7.5

# With expressions
result = 7 + 3
print(f"7 + 3 = {result}")  # 7 + 3 = 10
```

---

## ⚠️ Error Handling

### Try-Except Block
```python
try:
    ph = float(input("Enter pH: "))
    if ph < 0 or ph > 14:
        print("Invalid pH!")
except ValueError:
    print("Please enter a valid number")
```

---

## 📦 Common Libraries

### Random Module
```python
import random

ph = random.uniform(6.5, 8.5)           # Random float
bacteria = random.randint(0, 10000)     # Random integer
choice = random.choice(['safe', 'contaminated'])  # Random choice
```

### DateTime Module
```python
from datetime import datetime

now = datetime.now()
print(now)                              # Current date and time
```

---

**Now you understand Python basics! Practice by coding! 🚀**
