import numpy as np
import matplotlib.pyplot as plt

f = 2
t = np.linspace(0, 4, 2000)
s = np.cos(2 * np.pi * f * t)

def kotelnikov(t, sn, Ts):
    n = np.arange(len(sn))
    s_k = np.zeros_like(t)
    for i, ti in enumerate(t):
        arg = (ti - n * Ts) / Ts
        s_k[i] = np.sum(sn * np.sinc(arg))
    return s_k

Ts1 = 0.4
t1 = np.arange(0, 4 + Ts1/2, Ts1)
s1 = np.cos(2 * np.pi * f * t1)

s_1 = kotelnikov(t, s1, Ts1)

# Исходный + отсчёты
plt.subplot(1, 2, 1)
plt.plot(t, s, 'b-', label='Исходный сигнал s(t)')
plt.stem(t1, s1, linefmt='r-', markerfmt='ro', basefmt='k-', label='Отсчёты')
plt.title('Исходный сигнал и дискретные отчеты, T_s = 0.4')
plt.xlabel('t, с')
plt.ylabel('s(t)')
plt.grid(True)
plt.legend()

# Исходный + восстановленный
plt.subplot(1, 2, 2)
plt.plot(t, s, 'b-', label='Исходный сигнал')
plt.plot(t, s_1, 'g--', label='Восстановленный сигнал')
plt.title('Исходный и восстановленный сигналы, T_s = 0.4')
plt.xlabel('t, с')
plt.ylabel('s(t)')
plt.grid(True)
plt.legend()

plt.tight_layout()

Ts2 = 0.2
t2 = np.arange(0, 4 + Ts2/2, Ts2)
s2 = np.cos(2 * np.pi * f * t2)
s_2 = kotelnikov(t, s2, Ts2)

plt.figure(figsize=(12, 5))

# Исходный + отсчёты
plt.subplot(1, 2, 1)
plt.plot(t, s, 'b-', label='Исходный сигнал s(t)')
plt.stem(t2, s2, linefmt='r-', markerfmt='ro', basefmt='k-', label='Отсчёты')
plt.title('Исходный сигнал и дискретные отчеты, T = 0.2')
plt.xlabel('t, с')
plt.ylabel('s(t)')
plt.grid(True)
plt.legend()

# Исходный + восстановленный
plt.subplot(1, 2, 2)
plt.plot(t, s, 'b-', label='Исходный сигнал')
plt.plot(t, s_2, 'g--', label='Восстановленный сигнал')
plt.title('Исходный и восстановленный сигналы, T = 0.2')
plt.xlabel('t, с')
plt.ylabel('s(t)')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()