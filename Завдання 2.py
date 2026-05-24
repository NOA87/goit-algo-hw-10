# Завдання 2
# Обчислення визначеного інтеграла методом Монте-Карло

import random
import scipy.integrate as spi
import matplotlib.pyplot as plt
import numpy as np

# Визначення функції, яку потрібно інтегрувати
def f(x):
    return x ** 2

# Визначення межі інтегрування (наприклад, від 0 до 1)
a = 0  # Нижня межа
b = 2  # Верхня межа
# Метод Монте-Карло
# Алгоритм реалізації:
# 1. Беремо прямокутник, що накриває графік функції.
# 2. Генеруємо n випадкових точок.
# 3. Визначаємо, яка частина точок потрапила під криву.
# 4. Частка точок * площа прямокутника ≈ інтеграл.
def monte_carlo_integral(a, b, n=100000):
    y_max = f(b)  # максимум на [0,2] для x^2 — це 4
    count = 0
    for _ in range(n):
        x_rand = random.uniform(a, b)
        y_rand = random.uniform(0, y_max)

        if y_rand <= f(x_rand):
            count += 1
    rectangle_area = (b - a) * y_max
    return rectangle_area * (count / n)

# Аналітичний інтеграл через quad
def analytic(a, b):
    # Обчислення інтеграла
    result, error = spi.quad(f, a, b)
    return result

# Побудова графіка
# Створення діапазону значень для x
def plot_function(a, b):
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)
    # Створення графіка
    fig, ax = plt.subplots()
    # Малювання функції
    ax.plot(x, y, 'r', linewidth=2)
    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3)
    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    # Додавання меж інтегрування та назви графіка
    ax.axvline(x=a, color='gray', linestyle='--')
    ax.axvline(x=b, color='gray', linestyle='--')
    ax.set_title('Графік інтегрування f(x) = x^2 від ' + str(a) + ' до ' + str(b))
    plt.grid()
    plt.show()

# Реалізація
if __name__ == "__main__":
     # Метод Монте-Карло
    mc = monte_carlo_integral(a, b)
    # Аналітичний інтеграл
    an = analytic(a, b)
    print("Monte Carlo:", mc)
    print("Аналітичний:", an)
    print("Похибка:", abs(mc - an))
    # Побудова графіка
    plot_function(a, b)