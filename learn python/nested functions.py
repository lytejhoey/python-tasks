#def outer_function():
#
#    def inner_function():
#        print("Hello from the inner function!")
#
#       return inner_function
#
#result = outer_function()
#result() 

#def calculator():
#    def add(num1,num2):
#        sum=num1+num2
#        return sum
#    return add(8,7)
#
#result=calculator()
#print(result)

#closures
##def outer():
 ##   name="Jerry"
##
    #def inner():
##        print(f"My name is {name} ")
 ##   
    #return inner
##
#greeting=outer()
#greeting()

#def multiplier(number):

#    def multiply(value):
#        return number * value

#    return multiply

#double = multiplier(2)
#triple = multiplier(3)

#print(double(5))
#print(triple(5))

#def power_of(power):
#    def calculate(number):
#        return number**power
#    return calculate(5)
#square=power_of(2)
#print(square)

#def greeting():
#    def say_hello(name):
#        return f"Hello {name}"

#    return say_hello

#message = greeting()
#print(message("Jerry"))

#nonlocal

#def outer():
#    number=1
#    def inner():
#        nonlocal number
#        number=2
#        print(number)
#    inner()
#    print(number)
#outer()

#def calculator():
#    total = 5

#    def add():
#        nonlocal total
#        total += 3

#    add()
#    return total

#calculator()
#print(calculator())

#def counter():
#    count=0
#    def increase():
#        nonlocal count
#        count+=2
#        return count
#    return increase
#
#my_counter=counter()
#print(my_counter())  
#print(my_counter())  
#print(my_counter())  

number=5
def outer():
    number=10
    def inner():
        global number
        number=30
    
    inner()
    print("Outer:",number)

outer()
print("Global:",number)
