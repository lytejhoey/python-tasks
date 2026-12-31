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

dict={
    "Name":"Jerry",
    "Age":45,
}

number=120
new_number=number*dict["Age"]
print(new_number)
