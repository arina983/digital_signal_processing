import numpy as np
import matplotlib.pyplot as plt

t0 = 0.03 # задержка (потом менять на 0.01 и 0.03)
fc = 300  # частота среза, Гц (потом 100 и 400)
omegac = 2 * np.pi * fc
t = np.linspace(0, 2*t0, 2000)
dt = t[1] - t[0]

omega = np.linspace(-20000, 20000, 2000)
h = 2*fc*(np.sin(omegac*(t-t0)))/(omegac*(t-t0))

# Численное интегрирование
H = np.zeros_like(omega, dtype=complex)
for i, w in enumerate(omega):
    H[i] = np.trapz(h * np.exp(-1j * w * t), t)

# АЧХ и ФЧХ
AFC = np.abs(H)
PFC = np.angle(H)

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(omega, AFC)
plt.xlabel(r'$\omega$, рад/с')
plt.ylabel('|H(jω)|')
plt.title('АЧХ')
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(omega, PFC)
plt.xlabel(r'$\omega$, рад/с')
plt.ylabel(r'arg H(jω), рад')
plt.title('ФЧХ')
plt.grid(True)

plt.tight_layout()
plt.show()