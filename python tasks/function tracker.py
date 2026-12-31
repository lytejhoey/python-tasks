from functools import wraps
import time

def function_tracker(func):
    counter=0
    @wraps(func)
    def wrapper(*args,**kwargs):
        nonlocal counter
        counter+=1
        print(f"Function call:{counter}")
        start=time.time()
        result=func(*args,**kwargs)
        end=time.time()
        print(f"Execution time is {end-start:.4f} seconds")

        return result
    
    return wrapper


@function_tracker
def calculate_total(*args,**kwargs):
    tax_rate=kwargs.get("tax_rate",0)
    Sum_of_Numbers=sum(args)
    tax_value=Sum_of_Numbers*tax_rate
    total=Sum_of_Numbers+tax_value
    return total

#try:
#    rate=float(input("Tax Rate:"))
#except ValueError:
#    rate=0
rate=float(input("Enter Tax rate:"))

final_amount=calculate_total(100,200,300,tax_rate=rate)
print("Final amount:",final_amount)
