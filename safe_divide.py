error_message = "Please enter a valid number"
def safe_divide(a, b): 
    try:
        dividend = a / b
    except ZeroDivisionError:
        return error_message
    return dividend


while True:
    try:
        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))
        if b == 0:
            print(error_message)
            continue 
        break
    except ValueError:
        print(error_message)




    

print(safe_divide(a, b))