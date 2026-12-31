nums = []
num = int(input("How many numbers do you want to check? "))
for i in range(num):
    digits = int(input("Enter a number: "))
    print("Even" if digits % 2 == 0 else "odd")
    nums.append(digits)
print(nums)
