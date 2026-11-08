import numpy as np
import matplotlib.pyplot as plt

RC = 0.0092
t = np.linspace(0, 3*RC, 900)
tau = t
f = 600
A = 1
omega = 2*np.pi*f
dt = t[1] - t[0]

def h(t):
    return np.where(t >= 0, (1 / RC) * np.exp(-t / RC), 0)

def s(tau):
    return A * np.cos(omega * tau)
s_in = s(t)

y = np.zeros(len(t))
for i in range(len(t)):
    mult = s(tau[:i + 1]) * h(t[i] - tau[:i + 1])
    y[i] = np.trapz(mult, tau[:i + 1])

plt.figure(figsize=(10, 6))
plt.plot(t, s_in, label='Входной сигнал s(t)')
plt.plot(t, y, label='Выходной сигнал y(t)', linewidth=2)
plt.grid(True)
plt.xlabel('Время, с')
plt.ylabel('Амплитуда')
plt.title('Свёртка гармонического сигнала с импульсной характеристикой RC-цепи')
plt.legend()
plt.tight_layout()
plt.show()