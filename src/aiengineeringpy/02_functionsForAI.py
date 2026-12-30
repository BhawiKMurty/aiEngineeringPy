#1. Function
def greet():
    print(f"Hello, Welcome to the AI World!")
## Parameter & Arguments
#parameter:  variables listed inside the parentheses in the function definition
def greet(name):
    print(f"Hello, {name}")
#argument: the actual values that we pass to the function when we call it.
greet("Abc")

#2. TypeHints, 

#3. *args, **kwargs, unpackingArgs
# `*args`, function to take any number of positional arguments.
### function to sum any number of arguments
def add_all(*numbers):
    return sum(numbers)
    # pass any number of arguments
    print(add_all(1, 2, 3, 4))

### function to accept any number of keyword arguments.
# function to print keyword arguments
def greet(**words):
    for key, value in words.items():
        print(f"{key}: {value}")
    # pass any number of keyword arguments
        greet(name="John", greeting="Hello")

#4. LambdaFunctions, special type of function without the function name
greet = lambda : print('Hello World')


#5. Closure vs Decorator
# A closure is a function that remembers variables from its outer scope.
def outer(x):
    def inner(y):
        return x + y
    return inner

add_five = outer(5)
result = add_five(6)
print(result)  # prints 11

# A decorator is a closure used to wrap and modify a function.
# It takes a function, returns a replacement function, and runs extra code around it.
def make_pretty(func):
    def inner():
        print("I got decorated")
        func()
    return inner

@make_pretty
def ordinary():
    print("I am ordinary")

ordinary()
#------------------------------------------------

def star(func):
    def inner(*args, **kwargs):
        print("*" * 15)
        func(*args, **kwargs)
        print("*" * 15)
    return inner

def percent(func):
    def inner(*args, **kwargs):
        print("%" * 15)
        func(*args, **kwargs)
        print("%" * 15)
    return inner

@star
@percent
def printer(msg):
    print(msg)

printer("Hello")

