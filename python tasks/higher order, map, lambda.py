try:
    user_input_numbers=input("Enter your Numbers: ")
    numbers_list_string=user_input_numbers.split()
    number_list_int= list(map(int, numbers_list_string))

except ValueError:
    print("Numbers should be separated by spaces!")
else:
    squared_number_list=list(map(lambda num:num**2,number_list_int))

    def sum_of_square_numbers(numbers):
        total=sum(numbers)
        return total

    print("Original numbers:",number_list_int)
    print("Square numbers:",squared_number_list)
    print("Sum of Square numbers:",sum_of_square_numbers(squared_number_list))

