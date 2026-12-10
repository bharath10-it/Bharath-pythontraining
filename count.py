def count_char(s, ch):
    return s.count(ch)

s = input("Enter a string: ")
ch = input("Enter a character: ")

result = count_char(s, ch)

print("Count:", result)