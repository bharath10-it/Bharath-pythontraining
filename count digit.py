def count_digits(s):
    count = 0
    for i in s:
        if i.isdigit():
            count += 1
            return count

s=input("Enter a string: ")
print("Number of digits in the string:", count_digits(s))