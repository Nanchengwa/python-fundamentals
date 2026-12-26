num_of_fibs = int(input("How many fib numbers do you want? "))

def generate_fibonacci(n):
    fib = [0, 1]
    for i in range(n -2):
        next_num = fib[-1] +fib[-2]
        fib.append(next_num)
    return fib

print(generate_fibonacci(num_of_fibs))
