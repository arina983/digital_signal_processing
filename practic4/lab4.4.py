import numpy as np
import matplotlib.pyplot as plt

U = 1.0
tau = 2.0
tau0 = 3.0

t = np.linspace(-tau/2, tau/2, 10000)
x = np.where(np.abs(t) <= tau/2, U, 0.0)

t0 = t + tau0
x0 = x

# Интервал частот 3 полных лепестка
omega_max = 3 * 2 * np.pi / tau
omega = np.linspace(0, omega_max, 2000)

S = np.zeros_like(omega, dtype=complex)
for i, w in enumerate(omega):
    integral = x * np.exp(-1j * w * t)
    S[i] = np.trapz(integral, t)

mod_S = np.abs(S)
arg_S = np.where(S.real >= 0, 0.0, np.pi)

S0 = np.zeros_like(omega, dtype=complex)
for i, w in enumerate(omega):
    integral = x0 * np.exp(-1j * w * t0)
    S0[i] = np.trapz(integral, t0)

mod_S0 = np.abs(S0)
arg_S0 = np.unwrap(np.angle(S0))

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

# задержанный
axes[0, 1].plot(omega, mod_S0, 'r')
axes[0, 1].set_title(f'Задержанный на τ₀ = {tau0}')
axes[0, 1].set_ylabel('|S(jω)|')
axes[0, 1].grid(True)

axes[1, 1].plot(omega, arg_S0, 'r')
axes[1, 1].set_ylabel('arg S(jω)')
axes[1, 1].set_xlabel('ω, рад/с')
axes[1, 1].grid(True)

for ax in axes.flat:
    ax.set_xlim(0, omega_max)

plt.suptitle('Сравнение спектров исходного и задержанного импульса', y=1.02)
plt.tight_layout()
plt.show()
