price = input("Enter the original price: ")

price = float(price)

discount = price * 10 / 100

final_price = price - discount

print("Original Price:", price)
print("Discount Amount:", discount)
print("Final Price after 10% Discount:", final_price)