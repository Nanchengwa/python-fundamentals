def booking_cost(num_of_people, distance):
    total = num_of_people * distance
    payable_amount = (0.1 * total) + (total)
    return payable_amount

x = int(input("Enter the number of people: "))
y = int(input("Enter the distance travelled: "))
print(f"The payable amount is zmw {booking_cost(x, y)}") 