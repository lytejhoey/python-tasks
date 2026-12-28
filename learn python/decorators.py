#def my_Decorator(func):
    #def wrapper():
    #    print("before the functin runs")
     #   func()
    #    print("After the function runs")
    #return wrapper

#@my_Decorator #greet=my_decorator(greet)
#def greet():
#    print("Hello")

#g#reet()


#def welcome_decorator(func):
#    def wrapper():
#        print("Welcome to my program!")
#        func()
#    return wrapper

#@welcome_decorator
#def learn_python():
#    print("I am learning python")

#l#earn_python()



#def my_decorator(func):
#    def wrapper(name,age):
#        print("Before Exeution")
#        func(name,age)
#        print("After Execution")
# #   return wrapper

#@my_decorator #greet=my_decorator(greet)
#def greet(name,age):
#    print(f"My name is {name} and my age is {age}")


#greet("Jerry",19)




#def calculation_decorator(func):
#    def wrapper(num1,num2):
#        print("Performing Calculation...")
#        result= func(num1,num2)
#        return result
#    return wrapper


#@calculation_decorator  #subtract=calculation_decorator(subtract)
#def subtract(num1, num2):
#    return num1 - num2

#result=subtract(10,15)
#print(result)

#args and #kwargs in decorators

#def calculation_decorator(func):
#    def wrapper(*args, **kwargs):
#        print("Performing calculation...")
#        result = func(*args, **kwargs)
#        return result
#    return wrapper

#@calculation_decorator
#def student_details(name,age,course):
#    return f"{name} is {age} years old and studies {course}"

#print(student_details("Jerry", age=19,course="Python"))


#def information_decorator(func):
#    def wrapper(*args, **kwargs):
#        print("Processing information...") 
#        result=func(*args,**kwargs)
#        return result
#    return wrapper

#@information_decorator
#def student_info(*args,**kwargs):
#    """Provides student info"""
#    return f"My name is {args[0]} and I am {kwargs["age"]} old"

#final_result=student_info("Jerry", age=19)
#print(final_result)




#def information_decorator(func):
#    def wrapper(*args, **kwargs):
#        return func(*args, **kwargs)
#    return wrapper


#@information_decorator
#def student_info(name, age):
#    """Provides student information."""
#    return f"{name} is {age} years old."


#print(student_info.__name__)
#print(student_info.__doc__)


#from functools import wraps

#def my_decorator(func):
#    @wraps(func)
#    def wrapper(*args,**kwargs):
#        print("Executing function....")
#        return func(*args,**kwargs)
#    return wrapper

#@my_decorator
#def multiply(a,b):
#    """Multiplies two numbers"""
#    return a*b


#product=multiply(5,4)  #20
#print(product)

#print(multiply.__name__) #multiply
#print(multiply.__doc__) #Multiplies two numbers



#from functools import wraps
#
#def decorator_one(func):
#    @wraps(func)
#    def wrapper(*args, **kwargs):
#        print("Decorator One")
#        result= func(*args, **kwargs)
#        print("Finished One!")
# #   
#        return result
#    return wrapper


#def decorator_two(func):
#    @wraps(func)
#    def wrapper(*args, **kwargs):
#        
#        print("Decorator Two")
#        result=func(*args, **kwargs)
#        print("Finished Two!")
#
#        return result
#    return wrapper


#@decorator_one  #greet=decorator_one(decorator_two(greet))
#@decorator_two #outer most decorator will be executed first
#def greet():
#    print("Hello!")
#    return "Hello"
#answer=greet()
#print("Code :", answer)


#def decorator_one(func):
#    def wrapper():
#        print("One: Before")
#        result = func()
#        print("One: After")
#        return result
#    return wrapper


#def decorator_two(func):
#    def wrapper():
#        print("Two: Before")
#        result = func()
#        print("Two: After")
#        return result + 4
#    return wrapper


#def decorator_three(func):
#    def wrapper():
#        print("Three: Before")
#        result = func()
#        print("Three: After")
#        return result * 3
#    return wrapper


#@decorator_one
#@decorator_two
#@decorator_three
#def calculate():
#    print("Calculating...")
#    return 6


#answer = calculate()
#print("Final:", answer)



#counting function calls
#def call_counter(func):
#    count = 0
#
#    def wrapper():
#        nonlocal count
#        count += 1
#        print(f"This function has been called {count} times.")
#        return func()
#    
#
# #   return wrapper


#@call_counter
#def greet():
#    print("Hello!")


#greet()
#greet()
#greet()

import time


def execution_timer(func):
    def wrapper():
        start = time.time()

        result = func()

        end = time.time()

        print(f"Execution time: {end - start:.0f} seconds")

        return result

    return wrapper


@execution_timer
def calculate():
    time.sleep(10)
    print("Calculation complete!")

calculate()


import time
def execution_timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print(f"Execution time: {end - start:.4f} seconds")

        return result

    return wrapper


@execution_timer
def add(a, b):
    time.sleep(1)
    return a + b


answer = add(10, 20)
print("Answer:", answer)