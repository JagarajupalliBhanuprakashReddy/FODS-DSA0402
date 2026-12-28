
import numpy as np


house_data = np.array([
    [3, 1200, 250000],
    [5, 2000, 450000],
    [4, 1500, 300000],
    [6, 2500, 550000],
    [5, 2200, 500000],
    [3, 1300, 280000]
])

selected_houses = house_data[house_data[:, 0] > 4]

sale_prices = selected_houses[:, 2]

average_price = np.mean(sale_prices)

print("Houses with More Than 4 Bedrooms:")
print(selected_houses)

print("\nAverage Sale Price:")
print(average_price)
