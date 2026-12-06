import numpy as np
import matplotlib.pyplot as plt

f_a = 1400
phi_a = np.pi/2
fs_a = 8000
#4 задание 1400 и скрин сделать в отчет f_a = 1400
f_b = 1500
phi_b = 0
fs_b = 8000

T_a = 1/fs_a
T_b = 1/fs_b

N = 16
n = np.arange(N)

omega_nrm_a = 2*np.pi*f_a/fs_a
omega_nrm_b = 2*np.pi*f_b/fs_b

x_a = np.cos(omega_nrm_a * n + phi_a)
x_b = np.cos(omega_nrm_b * n + phi_b)

def dft(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)

    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-1j * 2 * np.pi * k * n / N)

    return X

# Вычисление ДПФ
X_a = dft(x_a)
X_b = dft(x_b)

# Частотная ось
freq = np.arange(N) * fs_a / N

fig, axes = plt.subplots(3, 2, figsize=(12, 10))
axes[0, 0].stem(n, x_a)
axes[0, 0].set_title('Сигнал (а): f = 1400 Гц')
axes[0, 0].set_xlabel('n')
axes[0, 0].set_ylabel('x[n]')
axes[0, 0].grid()
axes[0, 1].stem(n, x_b)
axes[0, 1].set_title('Сигнал (б): f = 1500 Гц')
axes[0, 1].set_xlabel('n')
axes[0, 1].set_ylabel('x[n]')
axes[0, 1].grid()

# Модуль ДПФ
axes[1, 0].stem(n, np.abs(X_a))
axes[1, 0].set_title('Модуль ДПФ (а)')
axes[1, 0].set_xlabel('Частота, Гц')
axes[1, 0].set_ylabel('|X[k]|')
axes[1, 0].grid()

axes[1, 1].stem(n, np.abs(X_b))
axes[1, 1].set_title('Модуль ДПФ (б)')
axes[1, 1].set_xlabel('Частота, Гц')
axes[1, 1].set_ylabel('|X[k]|')
axes[1, 1].grid()

# Аргумент ДПФ
axes[2, 0].stem(n, np.angle(X_a))
axes[2, 0].set_title('Аргумент ДПФ (а)')
axes[2, 0].set_xlabel('Частота, Гц')
axes[2, 0].set_ylabel('Фаза, рад')
axes[2, 0].grid()

axes[2, 1].stem(n, np.angle(X_b))
axes[2, 1].set_title('Аргумент ДПФ (б)')
axes[2, 1].set_xlabel('Частота, Гц')
axes[2, 1].set_ylabel('Фаза, рад')
axes[2, 1].grid()

plt.tight_layout()
plt.show()

# Функция вычисления ДВПФ
def dtft(x, omega):
    X = np.zeros(len(omega), dtype=complex)

    for i in range(len(omega)):
        for n in range(len(x)):
            X[i] += x[n] * np.exp(-1j * omega[i] * n)

    return X

# Квази-непрерывная ось нормированных частот
omega = np.linspace(0, 2 * np.pi, 1000)

# Вычисление ДВПФ
X_dtft_a = dtft(x_a, omega)
X_dtft_b = dtft(x_b, omega)

omega_dft = 2 * np.pi * np.arange(N) / N

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
# Сигнал (а): модуль
axes[1].plot(omega, np.abs(X_dtft_a), label='ДВПФ')
axes[1].stem(omega_dft, np.abs(X_a), linefmt='r-', markerfmt='ro', basefmt=' ', label='ДПФ')
axes[1].set_title('Сигнал (а): модуль')
axes[1].set_xlabel('Нормированная частота Ω')
axes[1].set_ylabel('|X(e^jΩ)|')
axes[1].legend()
axes[1].grid()

# Сигнал (б): модуль
axes[0].plot(omega, np.abs(X_dtft_b), label='ДВПФ')
axes[0].stem(omega_dft, np.abs(X_b), linefmt='r-', markerfmt='ro', basefmt=' ', label='ДПФ')
axes[0].set_title('Сигнал (б): модуль')
axes[0].set_xlabel('Нормированная частота Ω')
axes[0].set_ylabel('|X(e^jΩ)|')
axes[0].legend()
axes[0].grid()

plt.tight_layout()
plt.show()

#3
delta_f = fs_a / N

k_a = f_a / delta_f
k_b = f_b / delta_f

print("Шаг частот ДПФ:", delta_f, "Гц")
print("Сигнал (а): k =", k_a)
print("Сигнал (б): k =", k_b)

#6
x = np.array([1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0])

N = len(x)
n = np.arange(N)

# ДПФ исходного сигнала
X = dft(x)

# Циклический сдвиг вправо на 4 отсчёта
x_shift = np.roll(x, 4)

# ДПФ сдвинутого сигнала
X_shift = dft(x_shift)

fig, axes = plt.subplots(3, 2, figsize=(12, 10))
axes[0, 0].stem(n, x)
axes[0, 0].set_title('Исходный сигнал')
axes[0, 0].set_xlabel('n')
axes[0, 0].set_ylabel('x[n]')
axes[0, 0].grid()

axes[0, 1].stem(n, x_shift)
axes[0, 1].set_title('Сигнал после циклического сдвига')
axes[0, 1].set_xlabel('n')
axes[0, 1].set_ylabel('x[n]')
axes[0, 1].grid()

axes[1, 0].stem(n, np.abs(X))
axes[1, 0].set_title('Модуль ДПФ исходного сигнала')
axes[1, 0].set_xlabel('k')
axes[1, 0].set_ylabel('|X[k]|')
axes[1, 0].grid()

axes[1, 1].stem(n, np.abs(X_shift))
axes[1, 1].set_title('Модуль ДПФ сдвинутого сигнала')
axes[1, 1].set_xlabel('k')
axes[1, 1].set_ylabel('|X[k]|')
axes[1, 1].grid()

axes[2, 0].stem(n, np.angle(X))
axes[2, 0].set_title('Аргумент ДПФ исходного сигнала')
axes[2, 0].set_xlabel('k')
axes[2, 0].set_ylabel('Фаза, рад')
axes[2, 0].grid()

axes[2, 1].stem(n, np.angle(X_shift))
axes[2, 1].set_title('Аргумент ДПФ сдвинутого сигнала')
axes[2, 1].set_xlabel('k')
axes[2, 1].set_ylabel('Фаза, рад')
axes[2, 1].grid()

plt.tight_layout()
plt.show()

#7
fs = 8000
n = np.arange(N)

f1 = 1000
f2 = 2000

x = np.cos(2 * np.pi * f1 / fs * n) + np.cos(2 * np.pi * f2 / fs * n)

X = dft(x)
print(f"ДПФ суммы сигналов {X}")

#8
def idft(X):
    N = len(X)
    x = np.zeros(N, dtype=complex)

    for n in range(N):
        for k in range(N):
            x[n] += X[k] * np.exp(1j * 2 * np.pi * k * n / N)

    return x / N

spectr = [
    np.array([0, 0, 1, 0, 0, 0, 0, 0]),
    np.array([0, 1, 0, 0, 0, 0, 0, 0]),
    np.array([0, 0, 0, 0, 1, 0, 0, 0]),
    np.array([0, 0, 1j, 0, 0, 0, 0, 0]),
    np.array([0, 0, -1j, 0, 0, 0, 0, 0]),
    np.array([0, 0, 2-1j, 0, 0, 0, 0, 0]),
    np.array([0, 0, 2+1j, 0, 0, 0, 0, 0])
]

names = [
    'X[2] = 1',
    'X[1] = 1',
    'X[4] = 1',
    'X[2] = 1j',
    'X[2] = -1j',
    'X[2] = 2-1j',
    'X[2] = 2+1j'
]

for X, name in zip(spectr, names):
    x = idft(X)
    n8 = np.arange(len(x))
    print(name)
    print(f"Результат ОДПФ: {x}")

#9

x = np.array([1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
h = np.array([1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])

# Вычисление ДПФ
X = dft(x)
H = dft(h)

# Перемножение спектров
Y = X * H

y = idft(Y)

print("Результат циклической свёртки:")
print(np.round(y.real, 3))
