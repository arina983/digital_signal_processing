import numpy as np
import matplotlib.pyplot as plt

U = 1.0
tau1 = 1.0
tau2 = 2.0

tau = np.linspace(-5, 5, 10001)
dt = tau[1] - tau[0]

def s1(t):
    return np.where(np.abs(t) <= tau1/2, U, 0.0)

def s2(t):
    return np.where(np.abs(t) <= tau2/2, U, 0.0)

#4. взять два сигнала нарисовать их спектры, потом их свернуть
# (посчитать интеграл свертки) и потом вычислить преобразование фурье
# и проверить что это равно произведению их спектров
omega = np.linspace(-20, 20, 401)
S1 = np.zeros_like(omega, dtype=complex)
S2 = np.zeros(len(omega), dtype=complex)

for i, w in enumerate(omega):
    S1[i] = np.trapz(s1(tau) * np.exp(-1j * w * tau), tau)
    S2[i] = np.trapz(s2(tau) * np.exp(-1j * w * tau), tau)

# Строим спектры
plt.figure(figsize=(10, 4))
plt.plot(omega, np.abs(S1), label='|S1(jω)|')
plt.plot(omega, np.abs(S2), label='|S2(jω)|')
plt.xlabel('ω, рад/с')
plt.ylabel('Амплитуда')
plt.title('Амплитудные спектры сигналов')
plt.grid()
plt.legend()

#интеграл свертки
R_array = np.zeros(len(tau))

for i, t in enumerate(tau):
    mult =  s2(tau) * s1(t - tau)
    R_array[i] = np.trapz(mult, tau)

# График свёртки
plt.figure(figsize=(10, 4))
plt.plot(tau, R_array)
plt.xlabel('t')
plt.ylabel('R(t)')
plt.title('Свёртка сигналов')
plt.grid()

# Преобразование Фурье свёртки
R = np.zeros(len(omega), dtype=complex)

for i, w in enumerate(omega):
    R[i] = np.trapz(R_array * np.exp(-1j * w * tau), tau)

# Произведение спектров
S_product = S1 * S2

# Сравнение преобразований Фурье
plt.figure(figsize=(10, 4))
plt.plot(omega, np.abs(R), label='|F{R(t)}|')
plt.plot(omega, np.abs(S_product), '--', label='|S1(jω) * S2(jω)|')
plt.xlabel('ω, рад/с')
plt.ylabel('Амплитуда')
plt.title('Проверка теоремы о свёртке')
plt.grid()
plt.legend()
plt.show()