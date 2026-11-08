import numpy as np
import matplotlib.pyplot as plt

RC = 0.0092
f = np.linspace(-3/RC, 3/RC, 1000)
A = 1
omega = 2*np.pi*f

H = 1/(1+1j*omega*RC)
H_m = 1/np.sqrt(1+(omega*RC)**2)
phi = -np.arctan(omega*RC)

plt.figure(figsize=(10, 6))
plt.plot(f, H, 'r',label='частотная характеристика')
plt.plot(f, H_m, 'y', label='амплитудно частотная характеристика')
plt.plot(f, phi,'b', label='фазово частотная характеристика')
plt.xlabel('Время, с')
plt.ylabel('Характеристики')
plt.grid(True)
plt.legend()
plt.title('Вычисление частотной характеристики')
plt.show()