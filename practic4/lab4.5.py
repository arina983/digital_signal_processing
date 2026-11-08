import numpy as np
import matplotlib.pyplot as plt

U = 1.0
tau = 2.0

# прямоугольный импульс
t = np.linspace(-tau/2, tau/2, 10000)
x = np.where(np.abs(t) <= tau/2, U, 0.0)

# гармоническое колебание
A = 5.0
f0 = 1.0
omega0 = 2 * np.pi * f0
phi = 0
y = A * np.cos(omega0 * t + phi)

# произведение
z = x * y

# Интервал частот 3 полных лепестка
omega_max = 10 * 2 * np.pi / tau
omega = np.linspace(0, omega_max, 2000)

S = np.zeros_like(omega, dtype=complex)
for i, w in enumerate(omega):
    integral = x * np.exp(-1j * w * t)
    S[i] = np.trapz(integral, t)

mod_S = np.abs(S)
arg_S = np.where(S.real >= 0, 0.0, np.pi)

# спектр произведения
S_z = np.array([np.trapz(z * np.exp(-1j * w * t), t) for w in omega])
mod_z = np.abs(S_z)
arg_z = np.where(S_z.real >= 0, 0.0, np.pi)

# графики
fig, axes = plt.subplots(2, 2, figsize=(12, 8), sharex=True)

# исходный
axes[0, 0].plot(omega, mod_S)
axes[0, 0].set_title('Исходный импульс')
axes[0, 0].set_ylabel('|S(jω)|')
axes[0, 0].grid(True)

axes[1, 0].plot(omega, arg_S)
axes[1, 0].set_ylabel('arg S(jω)')
axes[1, 0].set_xlabel('ω, рад/с')
axes[1, 0].grid(True)

# перемноженный
axes[0, 1].plot(omega, mod_z, 'r')
axes[0, 1].set_title(f'Перемноженный')
axes[0, 1].set_ylabel('|S(jω)|')
axes[0, 1].grid(True)

axes[1, 1].plot(omega, arg_z, 'r')
axes[1, 1].set_ylabel('arg S(jω)')
axes[1, 1].set_xlabel('ω, рад/с')
axes[1, 1].grid(True)

for ax in axes.flat:
    ax.set_xlim(0, omega_max)

plt.suptitle('Свойство модуляции (смещения спектра)', y=1.02)
plt.tight_layout()
plt.show()