numbers = input("Enter numbers: ")

numbers = list(map(int, numbers.split()))

count = 0

for n in numbers:
    if n % 2 == 0:
        count = count + 1

print("Even Number Count:", count)