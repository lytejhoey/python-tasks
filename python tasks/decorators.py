from functools import wraps

def call_counter(func):
    count=0
    @wraps(func)
    def wrapper(*args,**kwargs):
        nonlocal count
        count+=1
        print(f"This function has been called {count} times.")
        return func(*args,**kwargs)
    return wrapper


@call_counter
def greet():
    print("Hello!")


greet()
greet()
greet()
greet()