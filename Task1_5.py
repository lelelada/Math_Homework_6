import numpy as np
import matplotlib.pyplot as plt
import sympy
from sympy import symbols, exp, sqrt, pi, integrate
from scipy.integrate import quad

# --- Визначення функції та меж інтегрування ---
# Функція ефективності, що надана в умовах задачі
# https://i.imgur.com/example_image_link.png
def efficiency_function(x_val):
    """
    Обчислює значення функції ефективності в точці x.
    """
    return 2 * (
        4 / (1.2 * np.sqrt(2 * np.pi)) * np.exp(-0.5 * ((x_val - 11) / 1.2)**2) +
        7 / (2.4 * np.sqrt(2 * np.pi)) * np.exp(-0.5 * ((x_val - 15) / 2.4)**2)
    )

# Межі робочого дня
a = 9
b = 18

# --- Завдання 1: Візуалізація та обчислення за допомогою SymPy ---
print("--- Завдання 1: SymPy ---")

# Візуалізація функції на відрізку від 0 до 24
x_plot = np.linspace(0, 24, 500)
y_plot = efficiency_function(x_plot)

plt.figure(figsize=(10, 6))
plt.plot(x_plot, y_plot, label='Ефективність роботи')
plt.title('Графік функції ефективності роботи')
plt.xlabel('Час доби (x)')
plt.ylabel('Ефективність (таски/година)')
plt.grid(True)
plt.legend()
plt.show()

# Символьне представлення функції для SymPy
x_sym = symbols('x')
f_sym = 2 * (
    4 / (1.2 * sqrt(2 * pi)) * exp(-sympy.Rational(1, 2) * ((x_sym - 11) / 1.2)**2) +
    7 / (2.4 * sqrt(2 * pi)) * exp(-sympy.Rational(1, 2) * ((x_sym - 15) / 2.4)**2)
)

# Обчислення невизначеного інтеграла (первісної)
indefinite_integral = integrate(f_sym, x_sym)
print("Невизначений інтеграл:")
print(indefinite_integral)

# Обчислення визначеного інтеграла від a до b
definite_integral_sympy = integrate(f_sym, (x_sym, a, b))
print(f"\nВизначений інтеграл [9, 18] за допомогою SymPy: {definite_integral_sympy.evalf()}")

# --- Завдання 2: Метод прямокутників ---
print("\n--- Завдання 2: Метод прямокутників ---")

def rectangle_method(f, a, b, n):
    """
    Обчислює визначений інтеграл методом прямокутників.
    n - кількість інтервалів.
    """
    h = (b - a) / n
    integral_sum = 0
    for i in range(n):
        integral_sum += f(a + i * h)
    return integral_sum * h

n_intervals = 100000  # Використовуємо велику кількість інтервалів для точності
rect_result = rectangle_method(efficiency_function, a, b, n_intervals)
print(f"Інтеграл методом прямокутників: {rect_result}")

# --- Завдання 3: Метод трапецій ---
print("\n--- Завдання 3: Метод трапецій ---")

def trapezoidal_method(f, a, b, n):
    """
    Обчислює визначений інтеграл методом трапецій.
    n - кількість інтервалів.
    """
    h = (b - a) / n
    integral_sum = (f(a) + f(b)) / 2
    for i in range(1, n):
        integral_sum += f(a + i * h)
    return integral_sum * h

trap_result = trapezoidal_method(efficiency_function, a, b, n_intervals)
print(f"Інтеграл методом трапецій: {trap_result}")

# --- Завдання 4: Метод Сімпсона ---
print("\n--- Завдання 4: Метод Сімпсона ---")

def simpson_method(f, a, b, n):
    """
    Обчислює визначений інтеграл методом Сімпсона.
    n має бути парним.
    """
    if n % 2 != 0:
        n += 1  # Забезпечуємо парну кількість інтервалів
    
    h = (b - a) / n
    integral_sum = f(a) + f(b)
    
    for i in range(1, n, 2):
        integral_sum += 4 * f(a + i * h)
    for i in range(2, n, 2):
        integral_sum += 2 * f(a + i * h)
        
    return integral_sum * h / 3

simp_result = simpson_method(efficiency_function, a, b, n_intervals)
print(f"Інтеграл методом Сімпсона: {simp_result}")

# --- Завдання 5: SciPy.integrate.quad ---
print("\n--- Завдання 5: SciPy ---")

# quad - це професійний адаптивний метод, який є дуже точним.
scipy_result, error = quad(efficiency_function, a, b)
print(f"Інтеграл за допомогою scipy.integrate.quad: {scipy_result}")