pages = input("Enter page counts: ")

pages = list(map(int, pages.split()))

print("Books with more than 300 pages:")

for p in pages:
    if p > 300:
        print(p, end=" ")