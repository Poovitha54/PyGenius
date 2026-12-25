# =============================================================================
# PyGenius Knowledge Base
# Contains 30 comprehensive Python topics with definitions, examples, and more
# =============================================================================

PYTHON_KNOWLEDGE_BASE = {
    "python introduction": {
        "title": "Python Introduction",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "An overview of the Python programming language.",
        "keywords": ["python", "introduction", "overview", "what is python", "python language", "about python", "history of python"],
        "answer": """
<h3>🐍 What is Python?</h3>
<p>Python is a high-level, interpreted, general-purpose programming language created by <strong>Guido van Rossum</strong> and first released in <strong>1991</strong>. It emphasizes code readability and simplicity, allowing developers to express concepts in fewer lines of code than languages like C++ or Java.</p>

<h3>📌 Key Characteristics</h3>
<ul>
  <li><strong>Interpreted:</strong> Code runs line-by-line without compilation.</li>
  <li><strong>Dynamically Typed:</strong> Variable types are determined at runtime.</li>
  <li><strong>High-Level:</strong> Abstracts low-level hardware details.</li>
  <li><strong>Multi-Paradigm:</strong> Supports OOP, functional, and procedural styles.</li>
  <li><strong>Extensive Libraries:</strong> Huge standard library + third-party packages.</li>
</ul>

<h3>💻 Syntax Example</h3>
<pre><code class="language-python"># Your first Python program
print("Hello, World!")

# Python reads almost like English
name = "Alice"
age = 25
print(f"My name is {name} and I am {age} years old.")
</code></pre>

<h3>📤 Output</h3>
<pre><code>Hello, World!
My name is Alice and I am 25 years old.
</code></pre>

<h3>🌍 Real-World Use Cases</h3>
<ul>
  <li>Web development (Django, Flask)</li>
  <li>Data Science and Machine Learning (NumPy, Pandas, TensorFlow)</li>
  <li>Automation and scripting</li>
  <li>Cybersecurity and ethical hacking</li>
  <li>Game development (Pygame)</li>
</ul>
"""
    },

    "variables": {
        "title": "Variables",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Named containers for storing data values in memory.",
        "keywords": ["variable", "variables", "declare variable", "assign variable", "variable types", "naming", "variable name"],
        "answer": """
<h3>📦 What are Variables?</h3>
<p>A <strong>variable</strong> is a named location in memory used to store data. In Python, variables are created the moment you assign a value — no declaration keyword needed.</p>

<h3>📌 Rules for Variable Names</h3>
<ul>
  <li>Must start with a letter or underscore (_)</li>
  <li>Can contain letters, digits, and underscores</li>
  <li>Case-sensitive: <code>age</code> ≠ <code>Age</code></li>
  <li>Cannot use Python reserved keywords</li>
</ul>

<h3>💻 Syntax &amp; Example</h3>
<pre><code class="language-python"># Assigning variables
name = "PyGenius"       # String
age = 21                # Integer
gpa = 9.5               # Float
is_active = True        # Boolean

# Multiple assignment
x = y = z = 0

# Swap variables
a, b = 10, 20
a, b = b, a

print(name, age, gpa, is_active)
print(f"a = {a}, b = {b}")
</code></pre>

<h3>📤 Output</h3>
<pre><code>PyGenius 21 9.5 True
a = 20, b = 10
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Variables hold user input, calculation results, configuration settings, and application state — the building blocks of every Python program.</p>
"""
    },

    "data types": {
        "title": "Data Types",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "The classification of data into different types in Python.",
        "keywords": ["data type", "data types", "int", "float", "string", "boolean", "list", "tuple", "dict", "type", "isinstance"],
        "answer": """
<h3>🗂️ What are Data Types?</h3>
<p>Data types classify what kind of value a variable holds. Python has several built-in data types, and the interpreter automatically assigns the type based on the value.</p>

<h3>📌 Built-in Data Types</h3>
<ul>
  <li><strong>int</strong> — Integers: <code>10</code>, <code>-5</code>, <code>0</code></li>
  <li><strong>float</strong> — Decimal numbers: <code>3.14</code>, <code>-0.5</code></li>
  <li><strong>str</strong> — Text: <code>"hello"</code></li>
  <li><strong>bool</strong> — True / False</li>
  <li><strong>list</strong> — Ordered, mutable collection</li>
  <li><strong>tuple</strong> — Ordered, immutable collection</li>
  <li><strong>set</strong> — Unordered unique collection</li>
  <li><strong>dict</strong> — Key-value pairs</li>
  <li><strong>NoneType</strong> — Represents absence of value</li>
</ul>

<h3>💻 Syntax &amp; Example</h3>
<pre><code class="language-python">x = 42              # int
pi = 3.14159        # float
greeting = "Hello"  # str
flag = True         # bool
nothing = None      # NoneType

print(type(x))
print(type(pi))
print(type(greeting))
print(type(flag))
print(isinstance(x, int))
</code></pre>

<h3>📤 Output</h3>
<pre><code>&lt;class 'int'&gt;
&lt;class 'float'&gt;
&lt;class 'str'&gt;
&lt;class 'bool'&gt;
True
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Choosing the right data type prevents bugs — storing a price as <code>float</code>, a name as <code>str</code>, and a flag as <code>bool</code> makes your code accurate and efficient.</p>
"""
    },

    "operators": {
        "title": "Operators",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Symbols that perform operations on variables and values.",
        "keywords": ["operator", "operators", "arithmetic", "comparison", "logical", "assignment", "bitwise", "modulo", "plus", "minus", "multiply", "divide"],
        "answer": """
<h3>⚙️ What are Operators?</h3>
<p>Operators are special symbols or keywords used to perform computations or comparisons on values and variables.</p>

<h3>📌 Types of Operators</h3>
<ul>
  <li><strong>Arithmetic:</strong> <code>+  -  *  /  //  %  **</code></li>
  <li><strong>Comparison:</strong> <code>==  !=  &gt;  &lt;  &gt;=  &lt;=</code></li>
  <li><strong>Logical:</strong> <code>and  or  not</code></li>
  <li><strong>Assignment:</strong> <code>=  +=  -=  *=  /=</code></li>
  <li><strong>Identity:</strong> <code>is  is not</code></li>
  <li><strong>Membership:</strong> <code>in  not in</code></li>
  <li><strong>Bitwise:</strong> <code>&amp;  |  ^  ~  &lt;&lt;  &gt;&gt;</code></li>
</ul>

<h3>💻 Syntax &amp; Example</h3>
<pre><code class="language-python">a, b = 15, 4

# Arithmetic
print(a + b)   # 19
print(a - b)   # 11
print(a * b)   # 60
print(a / b)   # 3.75
print(a // b)  # 3  (floor division)
print(a % b)   # 3  (modulus)
print(a ** b)  # 50625 (exponent)

# Comparison
print(a > b)   # True
print(a == b)  # False

# Logical
print(a > 10 and b < 10)  # True
print(not (a == b))       # True
</code></pre>

<h3>📤 Output</h3>
<pre><code>19  11  60  3.75  3  3  50625  True  False  True  True
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Operators power calculations in e-commerce (price * quantity), authentication checks (password == stored_hash), and logic gates in AI decision trees.</p>
"""
    },

    "conditional statements": {
        "title": "Conditional Statements",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Execute different code blocks based on conditions.",
        "keywords": ["conditional", "condition", "if", "else", "elif", "if else", "if statement", "branching", "decision"],
        "answer": """
<h3>🔀 What are Conditional Statements?</h3>
<p>Conditional statements let your program make decisions — executing different blocks of code depending on whether a condition is <strong>True</strong> or <strong>False</strong>.</p>

<h3>📌 Syntax</h3>
<pre><code class="language-python">if condition:
    # block executed when condition is True
elif another_condition:
    # block executed when first is False but this is True
else:
    # block executed when all conditions are False
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python">marks = 78

if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 45:
    grade = "C"
else:
    grade = "F"

print(f"Grade: {grade}")

# Ternary / one-line if
status = "Pass" if marks >= 45 else "Fail"
print(f"Status: {status}")
</code></pre>

<h3>📤 Output</h3>
<pre><code>Grade: A
Status: Pass
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Login systems check if username and password match; banking apps decide whether to allow a withdrawal based on account balance — all powered by conditional logic.</p>
"""
    },

    "loops": {
        "title": "Loops",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Repeat a block of code multiple times.",
        "keywords": ["loop", "loops", "iteration", "iterate", "repeat", "for loop", "while loop", "break", "continue", "range"],
        "answer": """
<h3>🔄 What are Loops?</h3>
<p>Loops allow you to execute a block of code <strong>repeatedly</strong> until a condition is met or a sequence is exhausted. Python provides two loop types: <code>for</code> and <code>while</code>.</p>

<h3>📌 Loop Control Statements</h3>
<ul>
  <li><code>break</code> — Exit the loop immediately</li>
  <li><code>continue</code> — Skip to the next iteration</li>
  <li><code>pass</code> — Do nothing (placeholder)</li>
</ul>

<h3>💻 Example</h3>
<pre><code class="language-python"># for loop with range
for i in range(1, 6):
    print(f"Count: {i}")

# while loop
count = 0
while count < 3:
    print(f"While: {count}")
    count += 1

# break and continue
for num in range(10):
    if num == 7:
        break          # stop at 7
    if num % 2 == 0:
        continue       # skip even numbers
    print(num)
</code></pre>

<h3>📤 Output</h3>
<pre><code>Count: 1  Count: 2  Count: 3  Count: 4  Count: 5
While: 0  While: 1  While: 2
1  3  5
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Loops process every row in a database, send bulk emails, train machine learning models over epochs, and render animation frames.</p>
"""
    },

    "for loop": {
        "title": "For Loop",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Iterate over sequences like lists, strings, or ranges.",
        "keywords": ["for loop", "for", "iterate", "range", "enumerate", "zip", "for in", "sequence loop"],
        "answer": """
<h3>🔁 What is a For Loop?</h3>
<p>The <code>for</code> loop iterates over any iterable — lists, tuples, strings, dictionaries, ranges — executing the loop body once for each element.</p>

<h3>📌 Syntax</h3>
<pre><code class="language-python">for variable in iterable:
    # code block
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python"># Iterate over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Using range()
for i in range(0, 10, 2):   # start, stop, step
    print(i, end=" ")
print()

# enumerate() — get index and value
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")

# Nested for loop — multiplication table
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}x{j}={i*j}", end="  ")
    print()
</code></pre>

<h3>📤 Output</h3>
<pre><code>apple  banana  cherry
0 2 4 6 8
1. apple  2. banana  3. cherry
1x1=1  1x2=2  1x3=3
2x1=2  2x2=4  2x3=6
3x1=3  3x2=6  3x3=9
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Reading every line of a CSV file, processing API response items, rendering a list of products on an e-commerce page.</p>
"""
    },

    "while loop": {
        "title": "While Loop",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Repeat a block of code as long as a condition is True.",
        "keywords": ["while loop", "while", "while condition", "infinite loop", "loop condition"],
        "answer": """
<h3>🔂 What is a While Loop?</h3>
<p>The <code>while</code> loop keeps executing its body as long as the specified condition evaluates to <strong>True</strong>. It's ideal when the number of iterations isn't known in advance.</p>

<h3>📌 Syntax</h3>
<pre><code class="language-python">while condition:
    # code block
    # update condition to avoid infinite loop
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python"># Basic while loop
n = 1
while n <= 5:
    print(f"n = {n}")
    n += 1

# Guess the number game
import random
secret = random.randint(1, 10)
guess = 0
attempts = 0

while guess != secret:
    guess = int(input("Guess (1-10): "))
    attempts += 1
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")

print(f"Correct! Took {attempts} attempts.")

# while-else
x = 5
while x > 0:
    print(x, end=" ")
    x -= 1
else:
    print("Done!")
</code></pre>

<h3>📤 Output</h3>
<pre><code>n = 1  n = 2  n = 3  n = 4  n = 5
5 4 3 2 1 Done!
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Polling a server until data is available, waiting for user input validation, retrying a failed network request with a backoff.</p>
"""
    },

    "functions": {
        "title": "Functions",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Reusable, named blocks of code that perform specific tasks.",
        "keywords": ["function", "functions", "def", "return", "parameter", "argument", "default argument", "keyword argument", "*args", "**kwargs"],
        "answer": """
<h3>🛠️ What is a Function?</h3>
<p>A function is a reusable, named block of code that performs a specific task. Functions promote <strong>DRY</strong> (Don't Repeat Yourself) programming by encapsulating logic.</p>

<h3>📌 Syntax</h3>
<pre><code class="language-python">def function_name(parameters):
    \"\"\"Docstring: describes the function.\"\"\"
    # code block
    return value
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python"># Basic function
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))

# Default parameters
def power(base, exp=2):
    return base ** exp

print(power(3))      # 9
print(power(2, 10))  # 1024

# *args and **kwargs
def add(*numbers):
    return sum(numbers)

def profile(**info):
    for key, val in info.items():
        print(f"{key}: {val}")

print(add(1, 2, 3, 4, 5))
profile(name="Bob", age=30, role="Developer")
</code></pre>

<h3>📤 Output</h3>
<pre><code>Hello, Alice!
9  1024  15
name: Bob  age: 30  role: Developer
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Functions encapsulate database queries, API calls, payment processing, and authentication logic — making large codebases maintainable and testable.</p>
"""
    },

    "lists": {
        "title": "Lists",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Ordered, mutable collections that can store mixed data types.",
        "keywords": ["list", "lists", "array", "append", "remove", "sort", "index", "slice", "list methods", "mutable"],
        "answer": """
<h3>📋 What is a List?</h3>
<p>A <strong>list</strong> is an ordered, mutable (changeable) collection that can hold items of any data type, including mixed types. Lists are one of Python's most versatile data structures.</p>

<h3>📌 Key Properties</h3>
<ul>
  <li>Ordered — maintains insertion order</li>
  <li>Mutable — can be changed after creation</li>
  <li>Allows duplicates</li>
  <li>Zero-indexed</li>
</ul>

<h3>💻 Syntax &amp; Example</h3>
<pre><code class="language-python"># Creating lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

# Accessing elements
print(fruits[0])     # apple
print(fruits[-1])    # cherry (last)

# Slicing
print(numbers[1:4])  # [2, 3, 4]

# Common methods
fruits.append("mango")     # add to end
fruits.insert(1, "grape")  # add at index
fruits.remove("banana")    # remove by value
popped = fruits.pop()      # remove last
fruits.sort()              # sort in place

print(fruits)
print(len(fruits))

# List comprehension
squares = [x**2 for x in range(1, 6)]
print(squares)
</code></pre>

<h3>📤 Output</h3>
<pre><code>apple  cherry  [2, 3, 4]
['apple', 'cherry', 'grape']  3
[1, 4, 9, 16, 25]
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Shopping cart items, ordered leaderboard scores, a playlist of songs, to-do task lists — all naturally represented as Python lists.</p>
"""
    },

    "tuples": {
        "title": "Tuples",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Ordered, immutable sequences — faster and safer than lists.",
        "keywords": ["tuple", "tuples", "immutable", "ordered", "packing", "unpacking", "tuple vs list"],
        "answer": """
<h3>📌 What is a Tuple?</h3>
<p>A <strong>tuple</strong> is an ordered, <em>immutable</em> collection. Once created, its elements cannot be changed. Tuples are faster than lists and are used for data that should not be modified.</p>

<h3>📌 Difference: Tuple vs List</h3>
<ul>
  <li>Tuple uses <code>()</code>; List uses <code>[]</code></li>
  <li>Tuple is immutable; List is mutable</li>
  <li>Tuple is faster; List is more flexible</li>
</ul>

<h3>💻 Syntax &amp; Example</h3>
<pre><code class="language-python"># Creating tuples
coordinates = (10.5, 20.3)
rgb = (255, 128, 0)
single = (42,)      # single-element tuple needs trailing comma

# Accessing
print(coordinates[0])   # 10.5
print(rgb[-1])          # 0

# Tuple unpacking
x, y = coordinates
print(f"x={x}, y={y}")

# Nested tuple
matrix = ((1, 2), (3, 4), (5, 6))
for row in matrix:
    print(row)

# Tuple methods
nums = (3, 1, 4, 1, 5, 9, 2, 6)
print(nums.count(1))   # 2
print(nums.index(5))   # 4
</code></pre>

<h3>📤 Output</h3>
<pre><code>10.5  0  x=10.5, y=20.3
(1, 2)  (3, 4)  (5, 6)
2  4
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>GPS coordinates, RGB color values, database records, function returning multiple values — all use tuples to ensure data integrity.</p>
"""
    },

    "sets": {
        "title": "Sets",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Unordered collections of unique elements.",
        "keywords": ["set", "sets", "unique", "union", "intersection", "difference", "frozenset", "set operations"],
        "answer": """
<h3>🔵 What is a Set?</h3>
<p>A <strong>set</strong> is an unordered collection of <em>unique</em> elements. Sets automatically eliminate duplicates and support mathematical set operations like union, intersection, and difference.</p>

<h3>📌 Key Properties</h3>
<ul>
  <li>Unordered — no indexing</li>
  <li>No duplicate elements</li>
  <li>Mutable (can add/remove items)</li>
  <li><code>frozenset</code> is the immutable version</li>
</ul>

<h3>💻 Syntax &amp; Example</h3>
<pre><code class="language-python"># Creating sets
fruits = {"apple", "banana", "cherry", "apple"}
print(fruits)   # duplicates removed automatically

# Adding and removing
fruits.add("mango")
fruits.discard("banana")   # no error if not found

# Set operations
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

print(a | b)    # Union
print(a & b)    # Intersection
print(a - b)    # Difference
print(a ^ b)    # Symmetric difference

# Subset / Superset
print({1, 2}.issubset(a))     # True
print(a.issuperset({1, 2}))   # True
</code></pre>

<h3>📤 Output</h3>
<pre><code>{'cherry', 'apple', 'banana'}
{1, 2, 3, 4, 5, 6, 7, 8}  {4, 5}  {1, 2, 3}  {1, 2, 3, 6, 7, 8}
True  True
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Finding common friends on social networks, removing duplicate entries from a dataset, tracking unique visitors to a website.</p>
"""
    },

    "dictionaries": {
        "title": "Dictionaries",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Key-value pair collections for fast lookups.",
        "keywords": ["dictionary", "dictionaries", "dict", "key", "value", "key value", "hashmap", "get", "keys", "values", "items"],
        "answer": """
<h3>📖 What is a Dictionary?</h3>
<p>A <strong>dictionary</strong> is an ordered (Python 3.7+) collection of key-value pairs. Keys must be unique and immutable; values can be anything. Dictionaries provide O(1) average-time lookups.</p>

<h3>💻 Syntax &amp; Example</h3>
<pre><code class="language-python"># Creating a dictionary
student = {
    "name": "Alice",
    "age": 21,
    "marks": [85, 90, 78],
    "active": True
}

# Accessing values
print(student["name"])
print(student.get("age", "Not found"))

# Adding and updating
student["email"] = "alice@example.com"
student["age"] = 22

# Removing
del student["active"]
removed = student.pop("email")

# Iterating
for key, value in student.items():
    print(f"{key}: {value}")

# Dictionary comprehension
squares = {x: x**2 for x in range(1, 6)}
print(squares)
</code></pre>

<h3>📤 Output</h3>
<pre><code>Alice  21
name: Alice  age: 22  marks: [85, 90, 78]
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>JSON API responses, configuration files, counting word frequencies, caching computed results, mapping user IDs to profiles.</p>
"""
    },

    "strings": {
        "title": "Strings",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Sequences of characters for storing and manipulating text.",
        "keywords": ["string", "strings", "str", "text", "slice", "split", "join", "format", "f-string", "upper", "lower", "replace", "strip"],
        "answer": """
<h3>📝 What are Strings?</h3>
<p>A <strong>string</strong> is an immutable sequence of characters enclosed in single, double, or triple quotes. Python strings come with a rich set of built-in methods.</p>

<h3>💻 Syntax &amp; Example</h3>
<pre><code class="language-python">s = "Hello, Python World!"

# Basic operations
print(len(s))           # 20
print(s.upper())        # HELLO, PYTHON WORLD!
print(s.lower())        # hello, python world!
print(s.replace("World", "Universe"))
print(s.split(", "))    # ['Hello', 'Python World!']

# Slicing
print(s[0:5])           # Hello
print(s[-6:])           # World!
print(s[::-1])          # reverse

# f-strings (Python 3.6+)
name = "Alice"
score = 95.5
print(f"Student: {name}, Score: {score:.1f}%")

# String methods
text = "  pygenius  "
print(text.strip())     # remove whitespace
print("hello".capitalize())
print(",".join(["a", "b", "c"]))   # a,b,c
print("Python".startswith("Py"))   # True
print("123".isdigit())             # True
</code></pre>

<h3>📤 Output</h3>
<pre><code>20  HELLO, PYTHON WORLD!  hello, python world!
Hello, Python Universe!  ['Hello', 'Python World!']
Hello  World!  !dlroW nohtyP ,olleH
Student: Alice, Score: 95.5%
pygenius  Hello  a,b,c  True  True
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Parsing log files, building email templates, validating user input, URL manipulation, natural language processing.</p>
"""
    },

    "arrays": {
        "title": "Arrays",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Efficient fixed-type sequences using Python's array module or NumPy.",
        "keywords": ["array", "arrays", "numpy", "numpy array", "array module", "list vs array"],
        "answer": """
<h3>🗃️ Arrays in Python</h3>
<p>Python doesn't have a built-in array type like C/Java, but provides two main options: the <strong>array</strong> module for typed arrays and <strong>NumPy</strong> arrays for scientific computing.</p>

<h3>📌 List vs Array</h3>
<ul>
  <li>Lists can hold mixed types; arrays store a single type (more memory efficient)</li>
  <li>NumPy arrays support vectorized mathematical operations</li>
</ul>

<h3>💻 Syntax &amp; Example</h3>
<pre><code class="language-python">import array

# array module — single type
arr = array.array('i', [1, 2, 3, 4, 5])  # 'i' = int
arr.append(6)
print(arr)
print(arr[2])

# NumPy array (install: pip install numpy)
import numpy as np

np_arr = np.array([10, 20, 30, 40, 50])
print(np_arr * 2)          # [20 40 60 80 100]
print(np_arr.mean())       # 30.0
print(np_arr.sum())        # 150

# 2D array
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print(matrix.shape)        # (2, 3)
print(matrix[1][2])        # 6
</code></pre>

<h3>📤 Output</h3>
<pre><code>array('i', [1, 2, 3, 4, 5, 6])  3
[20 40 60 80 100]  30.0  150
(2, 3)  6
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Image pixels stored as 2D NumPy arrays, audio signals as 1D arrays, matrix operations in machine learning, financial time-series data.</p>
"""
    },

    "oop concepts": {
        "title": "OOP Concepts",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Object-Oriented Programming — model real-world entities as objects.",
        "keywords": ["oop", "object oriented", "object-oriented", "oop concepts", "class", "object", "oops", "four pillars"],
        "answer": """
<h3>🏗️ What is OOP?</h3>
<p><strong>Object-Oriented Programming (OOP)</strong> is a programming paradigm that organizes code into <strong>objects</strong> — instances of <strong>classes</strong> — bundling data (attributes) and behavior (methods) together.</p>

<h3>📌 Four Pillars of OOP</h3>
<ul>
  <li><strong>Encapsulation</strong> — Bundling data and methods; hiding internal state</li>
  <li><strong>Inheritance</strong> — Child class inherits attributes and methods from parent</li>
  <li><strong>Polymorphism</strong> — Same method name, different behavior per class</li>
  <li><strong>Abstraction</strong> — Hiding complex implementation, showing only essentials</li>
</ul>

<h3>💻 Example</h3>
<pre><code class="language-python">class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        return f"{self.name} says {self.sound}"

class Dog(Animal):
    def fetch(self, item):
        return f"{self.name} fetches the {item}!"

class Cat(Animal):
    def purr(self):
        return f"{self.name} purrs softly..."

dog = Dog("Rex", "Woof")
cat = Cat("Luna", "Meow")

print(dog.speak())
print(dog.fetch("ball"))
print(cat.speak())
print(cat.purr())
</code></pre>

<h3>📤 Output</h3>
<pre><code>Rex says Woof
Rex fetches the ball!
Luna says Meow
Luna purrs softly...
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Every framework you use is built with OOP: Django models, Flask views, GUI widgets, game characters, banking account systems.</p>
"""
    },

    "classes and objects": {
        "title": "Classes and Objects",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Classes are blueprints; objects are instances created from them.",
        "keywords": ["class", "object", "classes", "objects", "__init__", "self", "instance", "constructor", "attribute", "method"],
        "answer": """
<h3>🏛️ Classes and Objects</h3>
<p>A <strong>class</strong> is a blueprint/template. An <strong>object</strong> is a concrete instance created from that blueprint. The <code>__init__</code> method (constructor) initializes the object's attributes when it is created.</p>

<h3>📌 Syntax</h3>
<pre><code class="language-python">class ClassName:
    class_variable = "shared"   # class-level attribute

    def __init__(self, param):
        self.instance_var = param   # instance-level attribute

    def method(self):
        return self.instance_var
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python">class BankAccount:
    bank_name = "PyBank"   # class variable

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance   # private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposited ₹{amount}. Balance: ₹{self.__balance}"

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            return f"Withdrew ₹{amount}. Balance: ₹{self.__balance}"
        return "Insufficient funds!"

    def get_balance(self):
        return self.__balance

acc = BankAccount("Alice", 1000)
print(acc.deposit(500))
print(acc.withdraw(200))
print(f"Bank: {BankAccount.bank_name}, Owner: {acc.owner}")
</code></pre>

<h3>📤 Output</h3>
<pre><code>Deposited ₹500. Balance: ₹1500
Withdrew ₹200. Balance: ₹1300
Bank: PyBank, Owner: Alice
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Every user account, product listing, and transaction in a web app is modeled as a class. Django's Model class is the backbone of its ORM.</p>
"""
    },

    "inheritance": {
        "title": "Inheritance",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Child classes inherit and extend parent class attributes and methods.",
        "keywords": ["inheritance", "inherit", "parent class", "child class", "base class", "derived class", "super", "multiple inheritance", "extends"],
        "answer": """
<h3>🧬 What is Inheritance?</h3>
<p><strong>Inheritance</strong> allows a class (child/derived) to acquire the properties and methods of another class (parent/base), promoting code reuse and hierarchical design.</p>

<h3>📌 Types of Inheritance</h3>
<ul>
  <li>Single — one parent, one child</li>
  <li>Multi-level — grandparent → parent → child</li>
  <li>Multiple — child inherits from multiple parents</li>
  <li>Hierarchical — multiple children from one parent</li>
</ul>

<h3>💻 Example</h3>
<pre><code class="language-python">class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def info(self):
        return f"{self.brand} — Max speed: {self.speed} km/h"

class Car(Vehicle):
    def __init__(self, brand, speed, doors):
        super().__init__(brand, speed)   # call parent constructor
        self.doors = doors

    def info(self):
        base = super().info()
        return f"{base}, Doors: {self.doors}"

class ElectricCar(Car):
    def __init__(self, brand, speed, doors, range_km):
        super().__init__(brand, speed, doors)
        self.range_km = range_km

    def info(self):
        base = super().info()
        return f"{base}, Range: {self.range_km} km"

tesla = ElectricCar("Tesla", 250, 4, 500)
print(tesla.info())
print(isinstance(tesla, Vehicle))  # True
</code></pre>

<h3>📤 Output</h3>
<pre><code>Tesla — Max speed: 250 km/h, Doors: 4, Range: 500 km
True
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Django's class-based views use inheritance (ListView, DetailView extend View). UI frameworks extend base widget classes for buttons, inputs, and dialogs.</p>
"""
    },

    "polymorphism": {
        "title": "Polymorphism",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "One interface, many forms — same method behaves differently per class.",
        "keywords": ["polymorphism", "polymorphic", "method overriding", "duck typing", "overload", "runtime polymorphism", "operator overloading"],
        "answer": """
<h3>🎭 What is Polymorphism?</h3>
<p><strong>Polymorphism</strong> (Greek: "many forms") means a single method or operator can behave differently depending on the object it acts on. Python achieves this through method overriding and duck typing.</p>

<h3>💻 Example</h3>
<pre><code class="language-python"># Method overriding (runtime polymorphism)
class Shape:
    def area(self):
        return 0

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14159 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h

class Triangle(Shape):
    def __init__(self, base, height):
        self.base, self.height = base, height
    def area(self):
        return 0.5 * self.base * self.height

shapes = [Circle(5), Rectangle(4, 6), Triangle(3, 8)]
for shape in shapes:
    print(f"{shape.__class__.__name__}: area = {shape.area():.2f}")

# Operator overloading
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(1, 2)
v2 = Vector(3, 4)
print(v1 + v2)
</code></pre>

<h3>📤 Output</h3>
<pre><code>Circle: area = 78.54
Rectangle: area = 24.00
Triangle: area = 12.00
Vector(4, 6)
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Payment gateways (CreditCard, PayPal, Crypto all implement a <code>process_payment</code> method). Plugin architectures where every plugin implements a common interface.</p>
"""
    },

    "encapsulation": {
        "title": "Encapsulation",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Bundling data and methods, restricting direct access to internal state.",
        "keywords": ["encapsulation", "private", "protected", "public", "getter", "setter", "access modifier", "name mangling", "__"],
        "answer": """
<h3>🔒 What is Encapsulation?</h3>
<p><strong>Encapsulation</strong> bundles data (attributes) and methods into a class and <em>restricts</em> direct access to some components. This protects the internal state and forces interaction through a controlled interface.</p>

<h3>📌 Access Modifiers in Python</h3>
<ul>
  <li><code>name</code> — Public: accessible everywhere</li>
  <li><code>_name</code> — Protected: convention only, still accessible</li>
  <li><code>__name</code> — Private: name-mangled, not directly accessible</li>
</ul>

<h3>💻 Example</h3>
<pre><code class="language-python">class Student:
    def __init__(self, name, marks):
        self.name = name          # public
        self._school = "PySchool" # protected
        self.__marks = marks      # private

    # Getter
    @property
    def marks(self):
        return self.__marks

    # Setter with validation
    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value
        else:
            raise ValueError("Marks must be between 0 and 100")

s = Student("Alice", 85)
print(s.name)
print(s.marks)      # uses getter

s.marks = 92        # uses setter
print(s.marks)

try:
    s.marks = 150   # triggers ValueError
except ValueError as e:
    print(f"Error: {e}")

# Private name mangling
print(s._Student__marks)  # 92 (can still access)
</code></pre>

<h3>📤 Output</h3>
<pre><code>Alice  85  92
Error: Marks must be between 0 and 100
92
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Bank balance fields are private. API keys are stored as private attributes. User passwords are protected and only exposed via hashed getters.</p>
"""
    },

    "abstraction": {
        "title": "Abstraction",
        "category": "Advanced",
        "difficulty": "Advanced",
        "short_desc": "Hide complex implementation and show only essential features.",
        "keywords": ["abstraction", "abstract", "abstract class", "abc", "interface", "abstract method", "@abstractmethod"],
        "answer": """
<h3>🎨 What is Abstraction?</h3>
<p><strong>Abstraction</strong> hides the complex implementation details and exposes only what is necessary. In Python, abstraction is implemented using <strong>Abstract Base Classes (ABC)</strong> from the <code>abc</code> module.</p>

<h3>📌 Key Concepts</h3>
<ul>
  <li>Abstract class: cannot be instantiated directly</li>
  <li>Abstract method: must be implemented by all subclasses</li>
  <li>Enforces a contract/interface for subclasses</li>
</ul>

<h3>💻 Example</h3>
<pre><code class="language-python">from abc import ABC, abstractmethod

class DatabaseConnector(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def execute(self, query):
        pass

    def close(self):
        print("Connection closed.")   # concrete method

class MySQLConnector(DatabaseConnector):
    def connect(self):
        return "Connected to MySQL"

    def execute(self, query):
        return f"MySQL executing: {query}"

class MongoConnector(DatabaseConnector):
    def connect(self):
        return "Connected to MongoDB"

    def execute(self, query):
        return f"MongoDB executing: {query}"

for db in [MySQLConnector(), MongoConnector()]:
    print(db.connect())
    print(db.execute("SELECT *"))
    db.close()
</code></pre>

<h3>📤 Output</h3>
<pre><code>Connected to MySQL
MySQL executing: SELECT *
Connection closed.
Connected to MongoDB
MongoDB executing: SELECT *
Connection closed.
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>ORM frameworks (SQLAlchemy, Django ORM) abstract SQL queries. Cloud SDKs abstract HTTP calls. Payment gateways abstract payment processing APIs.</p>
"""
    },

    "exception handling": {
        "title": "Exception Handling",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Gracefully handle runtime errors to prevent program crashes.",
        "keywords": ["exception", "exception handling", "try", "except", "finally", "raise", "error", "try except", "custom exception", "error handling"],
        "answer": """
<h3>🛡️ What is Exception Handling?</h3>
<p><strong>Exception handling</strong> allows your program to respond gracefully to runtime errors (exceptions) instead of crashing. Python uses <code>try-except-else-finally</code> blocks.</p>

<h3>📌 Syntax</h3>
<pre><code class="language-python">try:
    # code that might raise an exception
except ExceptionType as e:
    # handle the exception
else:
    # runs if no exception occurred
finally:
    # always runs (cleanup code)
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python"># Built-in exceptions
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"
    except TypeError as e:
        return f"Type Error: {e}"
    else:
        return f"Result: {result}"
    finally:
        print("divide() executed.")

print(divide(10, 2))
print(divide(10, 0))
print(divide("a", 2))

# Custom exception
class InsufficientFundsError(Exception):
    def __init__(self, amount, balance):
        super().__init__(f"Cannot withdraw ₹{amount}, balance is ₹{balance}")

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(amount, balance)
    return balance - amount

try:
    withdraw(500, 1000)
except InsufficientFundsError as e:
    print(e)
</code></pre>

<h3>📤 Output</h3>
<pre><code>divide() executed.  Result: 5.0
divide() executed.  Error: Cannot divide by zero!
divide() executed.  Type Error: ...
Cannot withdraw ₹1000, balance is ₹500
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Web APIs wrap database calls in try-except to return proper HTTP error codes. File parsers handle corrupt data. Network code handles timeouts.</p>
"""
    },

    "file handling": {
        "title": "File Handling",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Read from and write to files stored on disk.",
        "keywords": ["file", "file handling", "open", "read", "write", "append", "close", "with open", "file operations", "csv", "json file"],
        "answer": """
<h3>📁 What is File Handling?</h3>
<p>File handling in Python allows programs to <strong>create, read, write, and append</strong> files on disk. The built-in <code>open()</code> function is used with a context manager (<code>with</code>) for safe file access.</p>

<h3>📌 File Modes</h3>
<ul>
  <li><code>'r'</code> — Read (default)</li>
  <li><code>'w'</code> — Write (overwrites)</li>
  <li><code>'a'</code> — Append</li>
  <li><code>'rb'</code> / <code>'wb'</code> — Binary read/write</li>
  <li><code>'r+'</code> — Read and write</li>
</ul>

<h3>💻 Example</h3>
<pre><code class="language-python">import os

# Writing to a file
with open("students.txt", "w") as f:
    f.write("Alice,90\n")
    f.write("Bob,85\n")
    f.write("Charlie,92\n")

# Reading entire file
with open("students.txt", "r") as f:
    content = f.read()
    print(content)

# Reading line by line
with open("students.txt", "r") as f:
    for line in f:
        name, score = line.strip().split(",")
        print(f"Name: {name}, Score: {score}")

# Appending
with open("students.txt", "a") as f:
    f.write("Diana,88\n")

# Check file existence and delete
if os.path.exists("students.txt"):
    print("File exists!")
    # os.remove("students.txt")
</code></pre>

<h3>📤 Output</h3>
<pre><code>Alice,90
Bob,85
Charlie,92
Name: Alice, Score: 90  ...
File exists!
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Logging application events, reading configuration files, processing CSV data exports, saving ML model weights, generating reports.</p>
"""
    },

    "modules": {
        "title": "Modules",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Python files containing reusable code that can be imported.",
        "keywords": ["module", "modules", "import", "from import", "as", "built-in module", "math", "os", "sys", "datetime", "__name__"],
        "answer": """
<h3>📦 What is a Module?</h3>
<p>A <strong>module</strong> is a Python file (<code>.py</code>) containing functions, classes, and variables that can be reused across other files. Python has a vast standard library of built-in modules.</p>

<h3>📌 Importing Modules</h3>
<pre><code class="language-python">import module_name
from module_name import something
from module_name import something as alias
import module_name as alias
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python">import math
import os
import datetime
import random

# math module
print(math.pi)
print(math.sqrt(144))
print(math.factorial(5))

# os module
print(os.getcwd())         # current directory
print(os.path.exists(".")) # True

# datetime module
now = datetime.datetime.now()
print(now.strftime("%Y-%m-%d %H:%M"))

# random module
nums = list(range(1, 11))
print(random.choice(nums))
random.shuffle(nums)
print(nums)

# Custom module usage
# File: mymath.py
# def square(n): return n ** 2
# In main.py:
# from mymath import square
# print(square(5))  → 25
</code></pre>

<h3>📤 Output</h3>
<pre><code>3.141592...  12.0  120
C:/Users/username/project
2026-12-24 10:30
7
[3, 7, 1, 9, ...]
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Separating web app logic into modules (models.py, views.py, utils.py) keeps code organized. Standard library modules handle dates, paths, networking, and cryptography.</p>
"""
    },

    "packages": {
        "title": "Packages",
        "category": "Advanced",
        "difficulty": "Advanced",
        "short_desc": "Collections of related modules organized in directories.",
        "keywords": ["package", "packages", "pip", "__init__", "namespace", "sub-package", "install package", "pip install"],
        "answer": """
<h3>🗂️ What is a Package?</h3>
<p>A <strong>package</strong> is a directory containing related modules and an <code>__init__.py</code> file. Packages let you organize large codebases hierarchically. Third-party packages are installed via <strong>pip</strong>.</p>

<h3>📌 Package Structure</h3>
<pre><code class="language-python">myapp/
├── __init__.py
├── models/
│   ├── __init__.py
│   └── user.py
├── utils/
│   ├── __init__.py
│   └── helpers.py
└── main.py
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python"># myapp/utils/helpers.py
def format_name(first, last):
    return f"{first.title()} {last.title()}"

def calculate_age(birth_year):
    from datetime import datetime
    return datetime.now().year - birth_year

# myapp/main.py
from utils.helpers import format_name, calculate_age

print(format_name("john", "doe"))
print(f"Age: {calculate_age(2000)}")

# Installing third-party packages
# pip install flask
# pip install numpy pandas matplotlib
# pip install requests

import requests
# response = requests.get("https://api.example.com/data")
# print(response.json())
</code></pre>

<h3>📤 Output</h3>
<pre><code>John Doe
Age: 26
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Django, Flask, FastAPI, NumPy, Pandas, TensorFlow are all Python packages. Every large project structures code into packages for maintainability.</p>
"""
    },

    "lambda functions": {
        "title": "Lambda Functions",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Anonymous single-expression functions defined with the lambda keyword.",
        "keywords": ["lambda", "lambda function", "anonymous function", "arrow function", "map", "filter", "reduce", "lambda expression"],
        "answer": """
<h3>⚡ What is a Lambda Function?</h3>
<p>A <strong>lambda function</strong> is a small, anonymous (unnamed) function defined using the <code>lambda</code> keyword. It can take multiple arguments but contains only a single expression.</p>

<h3>📌 Syntax</h3>
<pre><code class="language-python">lambda arguments: expression
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python"># Basic lambda
square = lambda x: x ** 2
add = lambda x, y: x + y

print(square(5))    # 25
print(add(3, 7))    # 10

# Lambda with map()
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)      # [2, 4, 6, 8, 10]

# Lambda with filter()
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)        # [2, 4]

# Lambda with sorted()
students = [("Alice", 90), ("Bob", 75), ("Charlie", 85)]
sorted_students = sorted(students, key=lambda s: s[1], reverse=True)
print(sorted_students)

# Lambda with reduce()
from functools import reduce
product = reduce(lambda x, y: x * y, numbers)
print(product)      # 120
</code></pre>

<h3>📤 Output</h3>
<pre><code>25  10  [2, 4, 6, 8, 10]  [2, 4]
[('Alice', 90), ('Charlie', 85), ('Bob', 75)]
120
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Sorting complex objects in Django querysets, data transformation pipelines in Pandas, event handlers in GUI applications, quick one-off data transformations.</p>
"""
    },

    "list comprehension": {
        "title": "List Comprehension",
        "category": "Intermediate",
        "difficulty": "Intermediate",
        "short_desc": "Concise way to create lists using a single line of expressive syntax.",
        "keywords": ["list comprehension", "comprehension", "dict comprehension", "set comprehension", "generator expression", "compact loop", "one line list"],
        "answer": """
<h3>🚀 What is List Comprehension?</h3>
<p><strong>List comprehension</strong> provides a concise, readable way to create new lists by applying an expression to each item of an iterable, with optional filtering.</p>

<h3>📌 Syntax</h3>
<pre><code class="language-python">[expression for item in iterable if condition]
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python"># Basic list comprehension
squares = [x**2 for x in range(1, 11)]
print(squares)

# With condition (filter)
evens = [x for x in range(20) if x % 2 == 0]
print(evens)

# String manipulation
words = ["hello", "world", "python"]
upper = [w.upper() for w in words]
print(upper)

# Nested list comprehension (flatten matrix)
matrix = [[1,2,3],[4,5,6],[7,8,9]]
flat = [num for row in matrix for num in row]
print(flat)

# Dictionary comprehension
word_lengths = {word: len(word) for word in words}
print(word_lengths)

# Set comprehension
unique_squares = {x**2 for x in [-2, -1, 0, 1, 2]}
print(unique_squares)

# Generator expression (memory efficient)
gen_sum = sum(x**2 for x in range(1000))
print(gen_sum)
</code></pre>

<h3>📤 Output</h3>
<pre><code>[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
[0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
['HELLO', 'WORLD', 'PYTHON']
[1, 2, 3, 4, 5, 6, 7, 8, 9]
{'hello': 5, 'world': 5, 'python': 6}
{0, 1, 4}  332833500
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Filtering database records, transforming API response data, processing CSV rows, building feature matrices in machine learning pipelines.</p>
"""
    },

    "recursion": {
        "title": "Recursion",
        "category": "Advanced",
        "difficulty": "Advanced",
        "short_desc": "A function that calls itself to solve problems with self-similar substructure.",
        "keywords": ["recursion", "recursive", "recursive function", "base case", "factorial", "fibonacci", "call stack", "memoization"],
        "answer": """
<h3>♾️ What is Recursion?</h3>
<p><strong>Recursion</strong> is when a function calls itself to solve a smaller version of the same problem. Every recursive function needs a <strong>base case</strong> (stopping condition) to prevent infinite recursion.</p>

<h3>📌 Anatomy of Recursion</h3>
<ul>
  <li><strong>Base case:</strong> The condition that stops recursion</li>
  <li><strong>Recursive case:</strong> The function calling itself with a simpler input</li>
</ul>

<h3>💻 Example</h3>
<pre><code class="language-python">import functools

# Factorial
def factorial(n):
    if n == 0 or n == 1:   # base case
        return 1
    return n * factorial(n - 1)  # recursive call

print(factorial(6))   # 720

# Fibonacci with memoization
@functools.lru_cache(maxsize=None)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print([fibonacci(i) for i in range(10)])

# Binary search (recursive)
def binary_search(arr, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid+1, high)
    else:
        return binary_search(arr, target, low, mid-1)

nums = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(nums, 7, 0, len(nums)-1))  # 3
</code></pre>

<h3>📤 Output</h3>
<pre><code>720
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
3
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>File system traversal, parsing XML/JSON trees, implementing merge sort and quicksort, solving puzzles like Tower of Hanoi, tree/graph traversal algorithms.</p>
"""
    },

    "if else": {
        "title": "If-Else",
        "category": "Beginner",
        "difficulty": "Beginner",
        "short_desc": "Make decisions in code using if, elif, and else blocks.",
        "keywords": ["if else", "if-else", "if elif else", "else", "elif", "ternary", "condition", "branching", "decision making", "if statement"],
        "answer": """
<h3>🔀 What is If-Else?</h3>
<p>The <strong>if-else</strong> statement is Python's primary decision-making construct. It evaluates a condition and runs one block of code when <strong>True</strong> and another when <strong>False</strong>. <code>elif</code> (else-if) allows chaining multiple conditions.</p>

<h3>📌 Syntax</h3>
<pre><code class="language-python">if condition:
    # runs when condition is True
elif another_condition:
    # runs when first is False but this is True
else:
    # runs when all conditions are False
</code></pre>

<h3>💻 Example</h3>
<pre><code class="language-python"># Grade calculator
score = 82

if score >= 90:
    grade = "A+"
elif score >= 80:
    grade = "A"
elif score >= 70:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "F"

print(f"Score: {score} → Grade: {grade}")

# Ternary operator (one-liner if-else)
status = "Pass" if score >= 50 else "Fail"
print(f"Status: {status}")

# Nested if-else
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")
else:
    print("Under age — entry denied")

# if with logical operators
x = 15
if x > 10 and x < 20:
    print("x is between 10 and 20")
</code></pre>

<h3>📤 Output</h3>
<pre><code>Score: 82 → Grade: A
Status: Pass
Entry allowed
x is between 10 and 20
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Login validation (if username and password match), ATM withdrawal (if balance &gt;= amount), e-commerce pricing (if member else full price), traffic light controllers, and game win/lose logic.</p>
"""
    },

    "python libraries": {
        "title": "Python Libraries",
        "category": "Advanced",
        "difficulty": "Advanced",
        "short_desc": "Popular third-party libraries that extend Python's capabilities.",
        "keywords": ["library", "libraries", "numpy", "pandas", "matplotlib", "flask", "django", "requests", "scikit-learn", "tensorflow", "keras", "opencv", "pip install", "popular libraries"],
        "answer": """
<h3>📚 Popular Python Libraries</h3>
<p>Python's ecosystem has thousands of libraries. Here are the most important ones by category:</p>

<h3>📌 Key Libraries</h3>

<h4>🔢 Data Science</h4>
<ul>
  <li><strong>NumPy</strong> — Arrays, linear algebra, Fourier transforms</li>
  <li><strong>Pandas</strong> — DataFrames for data manipulation and analysis</li>
  <li><strong>Matplotlib / Seaborn</strong> — Data visualization and plotting</li>
  <li><strong>SciPy</strong> — Scientific and statistical computing</li>
</ul>

<h4>🤖 Machine Learning / AI</h4>
<ul>
  <li><strong>Scikit-learn</strong> — ML algorithms (classification, regression, clustering)</li>
  <li><strong>TensorFlow / Keras</strong> — Deep learning framework</li>
  <li><strong>PyTorch</strong> — Research-focused deep learning</li>
</ul>

<h4>🌐 Web Development</h4>
<ul>
  <li><strong>Flask</strong> — Lightweight web framework</li>
  <li><strong>Django</strong> — Full-stack web framework</li>
  <li><strong>FastAPI</strong> — High-performance API framework</li>
  <li><strong>Requests</strong> — HTTP requests made simple</li>
</ul>

<h3>💻 Example</h3>
<pre><code class="language-python">import numpy as np
import pandas as pd

# NumPy
arr = np.array([1, 2, 3, 4, 5])
print(arr.mean(), arr.std())

# Pandas
data = {"Name": ["Alice", "Bob"], "Score": [90, 85]}
df = pd.DataFrame(data)
print(df)
print(df["Score"].mean())

# Requests
# import requests
# r = requests.get("https://api.github.com")
# print(r.json())
</code></pre>

<h3>📤 Output</h3>
<pre><code>3.0  1.4142...
   Name  Score
0  Alice     90
1    Bob     85
87.5
</code></pre>

<h3>🌍 Real-World Use Case</h3>
<p>Data scientists use Pandas + NumPy daily. Web developers choose Flask or Django. AI engineers build models with TensorFlow. DevOps scripts use Requests and Paramiko.</p>
"""
    }
}

# Topic categories for the Learn page
TOPIC_CATEGORIES = {
    "Beginner": [
        "python introduction", "variables", "data types", "operators",
        "conditional statements", "if else", "loops", "for loop", "while loop",
        "functions", "lists", "tuples", "strings", "dictionaries"
    ],
    "Intermediate": [
        "sets", "arrays", "oop concepts", "classes and objects",
        "inheritance", "polymorphism", "encapsulation",
        "exception handling", "file handling", "modules",
        "lambda functions", "list comprehension"
    ],
    "Advanced": [
        "abstraction", "packages", "recursion", "python libraries"
    ]
}

# Suggested questions for the chatbot
SUGGESTED_QUESTIONS = [
    "What is Python?",
    "Explain Python variables",
    "Difference between list and tuple",
    "What is a function?",
    "Explain OOP concepts",
    "What is inheritance?",
    "Explain exception handling",
    "What is list comprehension?",
    "Explain recursion with example",
    "What are Python libraries?"
]

def get_all_topics():
    """Return a list of all topic titles."""
    return [info["title"] for info in PYTHON_KNOWLEDGE_BASE.values()]

def get_topics_count():
    """Return total number of topics."""
    return len(PYTHON_KNOWLEDGE_BASE)
