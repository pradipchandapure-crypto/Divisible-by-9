# Pradip : Write a program to check the if the number is divisible by 9 or not

n = int(input("Enter the number : "))
a = n // 9

if (n % 9 == 0):
    print(f"The number {n} is divisible by 9")
    print(f"{n } / 9 = {a}")
else: 
    print(f"The number {n} is not divisible by 9")