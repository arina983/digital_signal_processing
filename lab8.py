import numpy as np
import matplotlib.pyplot as plt

n = np.arange(0, 9)

h = 0.8**n
x = 0.5**n

omega = np.linspace(-2*np.pi, 2*np.pi, 1000)

y = np.zeros(len(n))
for i in range(len(n)):
    for k in range(i+1):
        y[i] += x[k]*h[i - k]

print("Входной сигнал:", x)
print("Импульсная характеристика:", h)
print("Выходной сигнал:", y)

X = np.zeros(len(omega), dtype=complex)
H = np.zeros(len(omega), dtype=complex)
for i in range(len(omega)):
    for k in range(len(n)):
        X[i] += x[k] * np.exp(-1j * omega[i] * n[k])
        H[i] += h[k] * np.exp(-1j * omega[i] * n[k])

# Модули и аргументы
X_mod = np.abs(X)
H_mod = np.abs(H)

X_phase = np.angle(X)
H_phase = np.angle(H)

# Проверка комплексной сопряженности
print("Проверка сопряженности X:",
      np.allclose(X, np.conj(X[::-1])))

print("Проверка сопряженности H:",
      np.allclose(H, np.conj(H[::-1])))

plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.plot(omega, X_mod)
plt.title('Модуль ДВПФ входного сигнала')
plt.xlabel('Нормированная частота ω')
plt.ylabel('|X(ω)|')
plt.grid(True)

plt.subplot(2, 2, 2)
plt.plot(omega, X_phase)
plt.title('Аргумент ДВПФ входного сигнала')
plt.xlabel('Нормированная частота ω')
plt.ylabel('Фаза, рад')
plt.grid(True)

plt.subplot(2, 2, 3)
plt.plot(omega, H_mod)
plt.title('Модуль ДВПФ импульсной характеристики')
plt.xlabel('Нормированная частота ω')
plt.ylabel('|H(ω)|')
plt.grid(True)

plt.subplot(2, 2, 4)
plt.plot(omega, H_phase)
plt.title('Аргумент ДВПФ импульсной характеристики')
plt.xlabel('Нормированная частота ω')
plt.ylabel('Фаза, рад')
plt.grid(True)

plt.tight_layout()
plt.show()

# 3. Проверка свойства спектра свертки
# Полная свертка
y_full = np.zeros(2 * len(n) - 1)

for i in range(len(y_full)):
    for k in range(len(n)):
        if 0 <= i-k < len(n):
            y_full[i] += x[k] * h[i-k]

# ДВПФ выходного сигнала
Y = np.zeros(len(omega), dtype=complex)

for i in range(len(omega)):
    for k in range(len(y_full)):
        Y[i] += y_full[k] * np.exp(-1j * omega[i] * k)

Y_check = X * H

print("Проверка свойства спектра свертки:", np.allclose(Y, Y_check))

# 4. ДВПФ сигналов
n = np.arange(0, 30)
omega = np.linspace(-2*np.pi, 2*np.pi, 1000)

x1 = 0.75**n
x2 = np.zeros(len(n))

for i in range(len(n)):
    if n[i] >= 3:
        x2[i] = 0.75**(n[i]-3)

X1 = np.zeros(len(omega), dtype=complex)
X2 = np.zeros(len(omega), dtype=complex)

for i in range(len(omega)):
    for k in range(len(n)):
        X1[i] += x1[k] * np.exp(-1j * omega[i] * n[k])
        X2[i] += x2[k] * np.exp(-1j * omega[i] * n[k])

plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.plot(omega, np.abs(X1))
plt.title('Модуль ДВПФ X1')
plt.xlabel('ω')
plt.ylabel('|X1(ω)|')
plt.grid(True)

plt.subplot(2, 2, 2)
plt.plot(omega, np.angle(X1))
plt.title('Аргумент ДВПФ X1')
plt.xlabel('ω')
plt.ylabel('Фаза, рад')
plt.grid(True)

plt.subplot(2, 2, 3)
plt.plot(omega, np.abs(X2))
plt.title('Модуль ДВПФ X2')
plt.xlabel('ω')
plt.ylabel('|X2(ω)|')
plt.grid(True)

plt.subplot(2, 2, 4)
plt.plot(omega, np.angle(X2))
plt.title('Аргумент ДВПФ X2')
plt.xlabel('ω')
plt.ylabel('Фаза, рад')
plt.grid(True)

plt.tight_layout()
plt.show()

# 5. ДВПФ дельта-функций

omega = np.linspace(-2*np.pi, 2*np.pi, 1000)

X1 = np.ones(len(omega), dtype=complex)
X2 = 2 * np.exp(-1j * 2 * omega)

plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.plot(omega, np.abs(X1))
plt.title('Модуль ДВПФ X1')
plt.xlabel('Нормированная частота ω')
plt.ylabel('|X1(ω)|')
plt.grid(True)

plt.subplot(2, 2, 2)
plt.plot(omega, np.angle(X1))
plt.title('Аргумент ДВПФ X1')
plt.xlabel('Нормированная частота ω')
plt.ylabel('Фаза, рад')
plt.grid(True)

plt.subplot(2, 2, 3)
plt.plot(omega, np.abs(X2))
plt.title('Модуль ДВПФ X2')
plt.xlabel('Нормированная частота ω')
plt.ylabel('|X2(ω)|')
plt.grid(True)

plt.subplot(2, 2, 4)
plt.plot(omega, np.angle(X2))
plt.title('Аргумент ДВПФ X2')
plt.xlabel('Нормированная частота ω')
plt.ylabel('Фаза, рад')
plt.grid(True)

plt.tight_layout()
plt.show()