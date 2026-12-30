#1. Variable in Python

name = "Anuj"     # str
age = 28          # int
price = 99.5      # float
is_active = True  # bool

x = 10
x = "hello"       # Valid: x now refers to a string.
print(type(x))    # <class 'str'>

#2. Aliasing
a = [1, 2, 3]
b = a          # b points to the same list
b.append(4)
print(a)       # [1, 2, 3, 4]

c = a.copy()   # a new, separate list
c.append(5)
print(a)       # [1, 2, 3, 4], unchanged

#3. "==", checks equality of values.
#4. "is", checks identity of objects. => whether two names point to same object.
value = 0
print(value is None)   # False: 0 is a real value
print(not value)       # True: 0 is falsy

a = [1, 2]
b = [1, 2]
print(a == b)          # True: same value
print(a is b)          # False: different objects

#5. DataTypes
# Immutable -> int, float, str, tuple, bool
# Mutable -> list, dict, set
# f-strings -> standard way to print Dynamic values.
topic = "RAG"
words = 50
prompt = f"Explain {topic} in under {words} words."
print(prompt)                      # Explain RAG in under 50 words.

text = "  Hello, World  "
print(text.strip().lower())        # hello, world
print("a,b,c".split(","))          # ['a', 'b', 'c']
print(topic[0], topic[-1], topic[0:2])  # R G RA

#6. List & List Comprehension
lst = [1, 2, 3, 4, 5]
lst.append(7)
lst[0] = 6
print(lst[2])
print(lst[0], lst[-1], lst[0:3], len(lst))

# List comprehension: [expression for item in iterable if condition]
square = [num ** 2 for num in lst]
print(square)

even_numbers = [num for num in lst if num % 2 == 0]
print(even_numbers)

#7. Dictionaries
# Dictionaries hold key-value pairs, which shapes everything for an LLM API sends and receives.
config = {"model": "gpt-6-luna", "temperature": 0.7}
print(config["model"])              # gpt-6-luna
print(config.get("maxTokens"))      # None
print(config.get("maxTokens", 1000))      # 1000 -> default
config["maxTokens"] = 500

for key, value in config.items():
    print(key, value)

#8. Sets
vowels = {'a', 'e', 'i', 'o', 'u'}
print('Vowel Letters:', vowels)
for item in vowels:
    print(item)

#9. condition & loops
#9.1 if-else
# Username and password stored in database
username_db = "admin"
password_db = "sparrow@123"

# Username and password entered by the user
username = input("Enter username: ")
password = input("Enter password: ") 

# Check if username & password in database matches user's input
if (username == username_db) and (password == password_db):
    print("Welcome back.")
else:
    print("Access denied.")

#9.2 for loop
# A list of three AI models
models = ["Fable", "ChatGPT", "Gemini"]

# Access items of the list one by one
for model in models:
    print(model)
    print("---")

#9.3 enumerate, used to fetch index
models = ["Fable", "ChatGPT", "Gemini", "Claude", "Mistral"]
for index, model in enumerate(models):
    print(f"Index: {index}, Model: {model}")

#9.4 zip, used to loop over multiple iterables in parallel
models = ["Fable", "ChatGPT", "Gemini", "Claude", "Mistral"]
prices = [100, 200, 300, 400, 500]

for model, price in zip(models, prices):
    print(f"Model: {model}, Price: {price}")
