def hours_until_dead(current_battery, drain_per_hour):
    num_of_hours = 0
    while current_battery > 0:
        current_battery -= drain_per_hour
        num_of_hours += 1
    return num_of_hours

x = int(input("Enter your current battery: "))
y = int(input("Enter your battery drain per hour: "))

print(hours_until_dead(x, y)) 