import numpy as np
import matplotlib.pyplot as plt

U = 1.0
tau = 2.0

t = np.linspace(-tau/2, tau/2, 10000)
x = np.where(np.abs(t) <= tau/2, U, 0.0)

# 3 точки: ω = 0, π/τ, 2π/τ
omega_points = np.array([0.0, np.pi/tau, 2*np.pi/tau])

S_num = np.zeros(len(omega_points), dtype=complex)
for i, w in enumerate(omega_points):
    integral = x * np.exp(-1j * w * t)
    S_num[i] = np.trapz(integral, t)

print("Численное интегрирование в 3 точках:")
for w, s in zip(omega_points, S_num):
    print(f"  ω = {w:8.4f}  S = {s.real:8.4f} + j·{s.imag:8.4f}  |S| = {np.abs(s):.4f}")

# Интервал частот 3 полных лепестка
omega_max = 3 * 2 * np.pi / tau
omega = np.linspace(0, omega_max, 2000)

S = np.zeros_like(omega, dtype=complex)
for i, w in enumerate(omega):
    integral = x * np.exp(-1j * w * t)
    S[i] = np.trapz(integral, t)

mod_S = np.abs(S)
arg_S = np.where(S.real >= 0, 0.0, np.pi)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

ax1.plot(omega, mod_S)
ax1.set_ylabel('|S(jω)|')
ax1.set_xlabel('ω, рад/с')
ax1.set_title(f'Спектр прямоугольного импульса (U={U}, τ={tau})')
ax1.grid(True)
ax1.set_xlim(0, omega_max)

ax2.plot(omega, arg_S)
ax2.set_xlabel('ω, рад/с')
ax2.set_ylabel('arg S(jω), рад')
ax2.grid(True)
ax2.set_xlim(0, omega_max)

plt.tight_layout()
plt.show()