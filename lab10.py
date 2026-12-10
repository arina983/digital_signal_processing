import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import freqz

f1 = 600
df = 500
f2 = f1 + df
fs = 4800

# 1 Расчет импульсной характеристики
fc = (f1 + f2) / 2
omega = 2 * np.pi * fc / fs
Delta_f = df / fs

N = int(np.ceil(3.3 / Delta_f))
if N % 2 == 0:
    N += 1

M = (N - 1) // 2
n = np.arange(-M, M + 1)
h = np.zeros(N)

mask = n != 0
h[mask] = np.sin(omega * n[mask]) / (np.pi * n[mask])
h[~mask] = omega / np.pi

plt.figure(figsize=(10, 5))
plt.plot(np.arange(N), h)
plt.xlabel("Номер отсчета n")
plt.ylabel("h(n)")
plt.title("Импульсная характеристика ФНЧ")
plt.grid(True)
plt.show()

# 2 Расчет частотной характеристики
w, H = freqz(h, worN=4096, fs=fs)

H_abs = np.abs(H)
H_db = 20 * np.log10(H_abs + 1e-12)

# Частота среза по уровню -3 дБ
i3 = np.argmin(np.abs(H_db - (-3)))
print("Частота среза по уровню -3 дБ:", round(w[i3], 2), "Гц")

fig, ax = plt.subplots(1, 2, figsize=(13, 5))
ax[0].plot(w, H_db)
ax[0].axhline(-3, color='gray', linestyle='--', label='-3 дБ')
ax[0].axvline(w[i3], color='r', linestyle='--', label='Частота среза')
ax[0].axvline(f1, color='g', linestyle=':', label='F1')
ax[0].axvline(f2, color='b', linestyle=':', label='F2')

ax[0].set_xlabel("Частота, Гц")
ax[0].set_ylabel("Амплитуда, дБ")
ax[0].set_title("АЧХ ФНЧ")
ax[0].set_ylim(-100, 5)
ax[0].grid(True)
ax[0].legend()

ax[1].plot(w, np.unwrap(np.angle(H)))
ax[1].set_xlabel("Частота, Гц")
ax[1].set_ylabel("Фаза, рад")
ax[1].set_title("ФЧХ ФНЧ")
ax[1].grid(True)

plt.tight_layout()
plt.show()

# 3 Создание сигнала и вычисление ДПФ
f2 = 1800

t = np.arange(0, 1, 1/fs)
s = np.cos(2 * np.pi * f1 * t) + np.cos(2 * np.pi * f2 * t)
S = np.fft.rfft(s)
freq = np.fft.rfftfreq(len(s), 1/fs)
S_amplitude = 2 * np.abs(S) / len(s)

fig, ax = plt.subplots(2, 1, figsize=(12, 8))
ax[0].plot(t[:100], s[:100])
ax[0].set_xlabel('Время, с')
ax[0].set_ylabel('Амплитуда')
ax[0].set_title('Исходный сигнал')
ax[0].grid(True)

ax[1].plot(freq, S_amplitude)
ax[1].set_xlabel('Частота, Гц')
ax[1].set_ylabel('Амплитуда')
ax[1].set_title('Амплитудный спектр сигнала')
ax[1].set_xlim(0, fs/2)
ax[1].grid(True)

plt.tight_layout()
plt.show()

# 4 Фильтрация сигнала
f2 = 1800
t = np.arange(0, 1, 1/fs)
s = np.cos(2 * np.pi * f1 * t) + np.cos(2 * np.pi * f2 * t)

s_filtered = np.convolve(s, h, mode='same')

S = np.fft.rfft(s)
freq = np.fft.rfftfreq(len(s), 1/fs)

S_filtered = np.fft.rfft(s_filtered)

plt.figure(figsize=(12, 5))
plt.plot(freq, 2 * np.abs(S) / len(s), label='Исходный сигнал')
plt.plot(freq, 2 * np.abs(S_filtered) / len(s_filtered), label='После фильтрации')
plt.xlabel('Частота, Гц')
plt.ylabel('Амплитуда')
plt.title('Спектр сигнала до и после фильтрации')
plt.xlim(0, fs/2)
plt.grid(True)
plt.legend()
plt.show()

# 5 Применение окна Хэмминга
window = np.hamming(N)
h_window = h * window

plt.figure(figsize=(12, 6))
plt.plot(np.arange(N), h, 'b-o', markersize=3, label='Исходная ИХ')
plt.plot(np.arange(N), window, 'g-o', markersize=3, label='Окно Хэмминга')
plt.plot(np.arange(N), h_window, 'r-o', markersize=3, label='ИХ после окна')
plt.xlabel('Номер отсчета n')
plt.ylabel('Амплитуда')
plt.title('Применение окна Хэмминга к ИХ')
plt.grid(True)
plt.legend()
plt.show()

# 6 Сравнение ЧХ до и после применения окна
# Частотная характеристика исходного фильтра
w, H = freqz(h, worN=4096, fs=fs)

# Частотная характеристика фильтра с окном
w, H_window = freqz(h_window, worN=4096, fs=fs)

# Переводим амплитуду в дБ
H_db = 20 * np.log10(np.abs(H) + 1e-12)
H_window_db = 20 * np.log10(np.abs(H_window) + 1e-12)

plt.figure(figsize=(12, 6))
plt.plot(w, H_db, label='Без окна')
plt.plot(w, H_window_db, label='С окном Хэмминга')
plt.axvline(600, color='g', linestyle='--', label='F1 = 600 Гц')
plt.axvline(1100, color='r', linestyle='--', label='F2 = 1100 Гц')
plt.axhline(-40, color='gray', linestyle=':', label='-40 дБ')
plt.xlabel('Частота, Гц')
plt.ylabel('Амплитуда, дБ')
plt.title('Сравнение АЧХ фильтра до и после окна Хэмминга')
plt.ylim(-100, 5)
plt.xlim(0, fs/2)
plt.grid(True)
plt.legend()
plt.show()

# 7 Фильтрация сигнала с окном Хэмминга
# свертка сигнала с новой ИХ
s_filtered_window = np.convolve(s, h_window, mode='same')
S_filtered_window = np.fft.rfft(s_filtered_window)

plt.figure(figsize=(12, 5))
plt.plot(freq, 2 * np.abs(S) / len(s), label='Исходный сигнал')
plt.plot(freq, 2 * np.abs(S_filtered_window) / len(s_filtered_window), label='После фильтрации с окном Хэмминга')
plt.xlabel('Частота, Гц')
plt.ylabel('Амплитуда')
plt.title('Спектр сигнала после фильтрации с окном Хэмминга')
plt.xlim(0, fs/2)
plt.grid(True)
plt.legend()
plt.show()
