def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "Division by zero is not allowed"
    return a/b
if __name__=="__main__":
    a=int(input("Enter the first number : "))
    b=int(input("Enter the second number : "))
    print(f"Addition of {a} and {b} is : {add(a,b)}")
    print(f"Subtraction of {a} and {b} is : {subtract(a,b)}")
    print(f"Multiplication of {a} and {b} is : {multiply(a,b)}")
    print(f"Division of {a} and {b} is : {divide(a,b)}")