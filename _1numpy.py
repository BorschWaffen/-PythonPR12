import numpy as np

# Створення масиву даних про продажі
sales_data = np.array([1200, 1500, 800, 2000, 1100, 950, 1800, 1300])

# Обчислення основних статистичних показників
mean_sales = np.mean(sales_data)
max_sales = np.max(sales_data)
min_sales = np.min(sales_data)
std_sales = np.std(sales_data)  # Ця змінна обчислюється

print(f"Середній обсяг продажів: {mean_sales:.2f}")
print(f"Максимальні продажі: {max_sales}")
print(f"Мінімальні продажі: {min_sales}")
print(f"Стандартне відхилення: {std_sales:.2f}")  

# Нормалізація даних (приведення до діапазону [0, 1])
normalized_data = (sales_data - min_sales) / (max_sales - min_sales)
print(f"Нормалізовані дані: {normalized_data}")