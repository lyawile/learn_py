number = [45, 450, 12, 56, 45, 89, 23]  
print(number)
#sort 
number.sort()
print("Sorted list:", number)
#reverse sort
number.sort(reverse=True)
print("Reverse sorted list:", number)
#maximum
max_number = max(number)
print("Greatest number:", max_number)

a = input("Enter first number: ")
b = input("Enter second number: ")
c = input("Enter third number: ")
greatest = max(a, b, c)
print("The greatest number is:", greatest)

def hello():
    print("Hello, World!")

hello()
hello()
hello()


def get_sum(num1: int, num2: int) -> int:
    return num1 + num2


result = get_sum(30.2, 12)
print("Sum:", result)


# Learn Lists, sets, tuples and explore their built-in functions    
# OOP concepts and do practical examples to solidify your understanding.