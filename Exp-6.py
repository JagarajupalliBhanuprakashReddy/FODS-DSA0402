
item_prices = [100, 200, 300]
quantities = [2, 3, 1]

discount_rate = 10
tax_rate = 5

subtotal = sum(item_prices[i] * quantities[i]
               for i in range(len(item_prices)))

discount = (subtotal * discount_rate) / 100

discounted_amount = subtotal - discount

tax = (discounted_amount * tax_rate) / 100

total_cost = discounted_amount + tax

print("Subtotal:", subtotal)
print("Discount Amount:", discount)
print("Amount After Discount:", discounted_amount)
print("Tax Amount:", tax)
print("Final Total Cost:", total_cost)
