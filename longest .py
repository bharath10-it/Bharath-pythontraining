s = input("Enter a string: ")

max_len = 0

for i in range(len(s)):
    sub = ""

    for j in range(i, len(s)):
        if s[j] in sub:
            break

        sub = sub + s[j]
        max_len = max(max_len, len(sub))

print("Longest substring length:", max_len)