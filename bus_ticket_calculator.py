def bus_ticket_price(base_fare, age):
    if age < 5:
        base_fare = 0
    elif age >= 60:
        base_fare = base_fare * 0.7
    return base_fare

x = int(input("Enter your bus fare: "))
y = int(input("Enter your age: "))

print(bus_ticket_price(x, y)) #for example
