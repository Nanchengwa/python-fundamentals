def fizz_buzz(x):
 
    if x % 3 == 0 and x % 5 == 0:
        print("fizz buzz")
    elif x % 3 == 0:
        print("fizz")
    elif x % 5 == 0:
        print("buzz")
    else:
        print(x)

while True:
    try:
        x = int(input("Enter a number: "))
    except ValueError:
            print("Error, enter a valid number") 
            continue
    break


fizz_buzz(x)

