
import numpy as np


fuel_efficiency = np.array([25, 30, 35, 40, 45])

average_efficiency = np.mean(fuel_efficiency)

car1 = fuel_efficiency[0]
car2 = fuel_efficiency[4]

percentage_improvement = ((car2 - car1) / car1) * 100

print("Fuel Efficiency of Car Models:")
print(fuel_efficiency)

print("\nAverage Fuel Efficiency:")
print(average_efficiency, "MPG")

print("\nPercentage Improvement:")
print(percentage_improvement, "%")
