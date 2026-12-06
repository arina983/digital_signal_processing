import numpy as np
import matplotlib.pyplot as plt

fc = 200
t0 = 0.02
t = np.linspace(0, 2*t0, 1000)
fs = 100000
omegac = 2*np.pi*fc
h = 2*fc*(np.sin(omegac*(t-t0)))/(omegac*(t-t0))

plt.figure(figsize=(10, 6))
plt.plot(t, h)
plt.xlabel('Время, с')
plt.ylabel('h')
plt.title('Импульсная характеристика')
plt.grid(True)
plt.tight_layout()
plt.show()