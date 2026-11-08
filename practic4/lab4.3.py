import numpy as np
import matplotlib.pyplot as plt

U = 1.0
taus = [1.0, 2.0, 4.0]

# Одинаковый диапазон для всех графиков
omega_max = 20.0   # рад/с для наглядности

fig, axes = plt.subplots(3, 2, figsize=(12, 10), sharex=True)

for i, tau in enumerate(taus):
    t = np.linspace(-tau/2, tau/2, 10000)
    x = np.where(np.abs(t) <= tau/2, U, 0.0)

    omega = np.linspace(0, omega_max, 2500)
    #ПФ
    S = np.zeros_like(omega, dtype=complex)
    for k, w in enumerate(omega):
        S[k] = np.trapz(x * np.exp(-1j * w * t), t)

    mod_S = np.abs(S)
    arg_S = np.where(S.real >= 0, 0.0, np.pi)

    # модуль
    axes[i, 0].plot(omega, mod_S)
    axes[i, 0].set_ylabel('|S(jω)|')
    axes[i, 0].set_title(f'τ = {tau}')
    axes[i, 0].grid(True)
    axes[i, 0].set_xlim(0, omega_max)

    # аргумент
    axes[i, 1].plot(omega, arg_S)
    axes[i, 1].set_ylabel('arg S(jω)')
    axes[i, 1].grid(True)
    axes[i, 1].set_xlim(0, omega_max)

axes[2, 0].set_xlabel('ω, рад/с')
axes[2, 1].set_xlabel('ω, рад/с')

plt.suptitle('Спектр при разной длительности τ (ось в рад/с)', y=1.02)
plt.tight_layout()
plt.show()