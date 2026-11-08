import numpy as np
import matplotlib.pyplot as plt

U = 1.0
tau1 = 1.0
tau2 = 2.0

tau = np.linspace(-5, 5, 10001)

def s1(t):
    return np.where(np.abs(t) <= tau1/2, U, 0.0)

def s2(t):
    return np.where(np.abs(t) <= tau2/2, U, 0.0)

#1
plt.figure(figsize=(10, 6))
plt.plot(tau, s1(-tau), 'b')
plt.xlabel('-τ')
plt.ylabel('s1')
plt.title('Отражённый импульс s1(-τ)')
plt.grid(True)

#2
t = [-1, 0, 2]
plt.figure(figsize=(10, 6))
for i in t:
    plt.plot(tau, s1(i - tau), label=f't = {i}')

plt.xlabel('τ, с')
plt.ylabel('s1(t - τ)')
plt.title('Сдвинутые импульсы s1(t - τ)')
plt.legend()
plt.grid(True)
plt.xlim(-3, 4)

# 3. Произведение s2(tau) * s1(t - tau)
plt.figure(figsize=(10, 5))
for i in t:
    mult = s2(tau) * s1(i - tau)
    plt.plot(tau, mult, label=f't = {i}')

plt.xlabel('τ, с')
plt.ylabel('s2(τ) * s1(t - τ)')
plt.title('Произведение прямоугольных импульсов')
plt.legend()
plt.grid(True)
plt.xlim(-3, 4)

#4
t_2 = [0, 0.2, 1]
for i in t_2:
    mult = s2(tau) * s1(i - tau)
    R = np.trapz(mult, tau)
    print(f't = {i:3.1f}, R(t) = {R:.4f}')
# 5. Вычисление интеграла для каждого t от -1 до 4 с шагом 0.05
t_3 = np.arange(-1, 4, 0.05)
R_array = []

for i in t_3:
    product = s2(tau) * s1(i - tau)
    R = np.trapz(product, tau)
    R_array.append(R)

R_array = np.array(R_array)
# 6. График интеграла как функции времени t
plt.figure(figsize=(10, 5))
plt.plot(t_3, R_array)
plt.xlabel('t, с')
plt.ylabel('R(t)')
plt.title('Интеграл свёртки R(t)')
plt.grid(True)
plt.show()
