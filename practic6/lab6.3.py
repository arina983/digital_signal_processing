
import numpy as np
import matplotlib.pyplot as plt

RC = 0.0092
A = 1.0
f = 1000
omega = 2 * np.pi * f
t = np.linspace(0, 5 / f, 2000)

H = 1/(1+1j*omega*RC)
H_m = 1/np.sqrt(1+(omega*RC)**2)
phi = -np.arctan(omega*RC)

# Входной сигнал
s_in = A * np.cos(omega * t)

# Выходной сигнал
s_out = A * H_m * np.cos(omega * t + phi)

plt.figure(figsize=(10, 6))
plt.plot(t * 1000, s_in, label='Входной сигнал')
plt.plot(t * 1000, s_out, label='Выходной сигнал')
plt.xlabel('Время, мс')
plt.ylabel('Амплитуда')
plt.title('Входной и выходной сигналы RC-цепи')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
