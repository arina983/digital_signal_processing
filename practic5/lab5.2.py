import numpy as np
import matplotlib.pyplot as plt

U = 1.0
tau1 = 1.0
tau2 = 4.0
f = 1.0

tau = np.linspace(-5, 5, 10001)

def s1(t):
    return np.where(np.abs(t) <= tau1/2, U, 0.0)

def s2(t):
    return np.where(np.abs(t) <= tau2 / 2, U * np.sin(2 * np.pi * f * t), 0.0 )

t = np.arange(-1, 8, 0.05)
R_array = []

for i in t:
    mult =  s2(tau) * s1(i - tau)
    R = np.trapz(mult, tau)
    R_array.append(R)
R_array = np.array(R_array)

plt.figure(figsize=(10, 5))
plt.plot(t, R_array, 'b-', linewidth=2)
plt.xlabel('t, с')
plt.ylabel('R(t)')
plt.title('Интеграл свёртки R(t)')
plt.grid(True)
plt.show()