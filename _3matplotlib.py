import matplotlib.pyplot as plt
import numpy as np

# Дані для візуалізації
months = ['Січ', 'Лют', 'Бер', 'Кві', 'Тра', 'Чер']
sales = [120, 150, 180, 135, 210, 190]
customers = [50, 65, 70, 55, 80, 75]

# Створення графіка з двома підграфіками
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Лінійний графік продажів
ax1.plot(months, sales, marker='o', linewidth=2, markersize=8, label='Продажі')
ax1.set_title('Динаміка продажів за перше півріччя')
ax1.set_ylabel('Продажі (тис. грн)')
ax1.grid(True, linestyle='--', alpha=0.7)
ax1.legend()

# Стовпчикова діаграма кількості клієнтів
ax2.bar(months, customers, color='lightcoral', alpha=0.7)
ax2.set_title('Кількість клієнтів по місяцях')
ax2.set_ylabel('Кількість клієнтів')

# Автоматичне форматування для уникнення накладання елементів
plt.tight_layout()
plt.show()