print("Hello, World!")
x = 100
y = 20
print(x+y)
is_tall = True 
is_short = False
print(is_tall, is_short)
name = "Alice"
greeting = f"Hello, {name}!"
print(greeting)
print(100 % 3)
course_name = "Python Programming"
print(course_name[0:6])
print("Python" in course_name)
print("Java" not in course_name)


if x > y:
    print(f"x is greater than y by {x - y}")
    print(x - y)
else:
    print("x is not greater than y")

def greet_user(username):
    print(f"Hello, {username}!")

    # Call the function
greet_user("Alice")

# create a function that takes names and returns capitalized names
def capitalize_name(name) -> str:
    return f"Hello, {name.capitalize()}"
print(capitalize_name("alice"))

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says Woof!"
    def __repr__(self):
        return f"Dog(name={self.name}, age={self.age})"
    def __str__(self):
        return f"{self.name} is {self.age} years old."

my_dog = Dog("Buddy", 3)
print(my_dog)
# print(my_dog.bark())
# print(f"My dog's name is {my_dog.name} and he is {my_dog.age} years old.")
# print(type(my_dog))
# print(isinstance(my_dog, Dog))


