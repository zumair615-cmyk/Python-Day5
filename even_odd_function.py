def even_odd(number):
    if number % 2 == 0:
        return "even"
    else:
        return "odd"
    
number = int(input("Enter number:"))
result = even_odd(number)
print(result)
    
