#def outer():
#    def inner():
#        return 5

#    return inner()

#answer = outer()
#print(answer)

#count=0
#for i in range(5):
#    count+=1
#    print(count)
#print(count)

#def counter():
#    count=0
#    def increase():
#        nonlocal count
#        count+=2
#    increase()
#    return count
#
#print(counter())
#print(counter())



def welcome_decorator(func):
    def wrapper():
        print("Welcome to my program!")
        func()
    return wrapper

@welcome_decorator
def learn_python():
    print("I am learning python")

learn_python()