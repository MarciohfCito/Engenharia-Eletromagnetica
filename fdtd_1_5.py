""" fd3d_1_5.py: 1D FDTD
Simulation of a sinusoid wave hitting a lossy dielectric
"""

import numpy as np
from math import pi, sin
from matplotlib import pyplot as plt

ke = 200
ex = np.zeros(ke)
hy = np.zeros(ke)

ddx = 0.01 #tamanho da celula
dt = ddx / 6e8 #tamanho do passo de tempo
freq_in = 700e6 #frequencia
boundary_low = [0, 0]
boundary_high = [0, 0]

#criando o perfil de um material dieletrico
epsz = 8.854e-12 #epsilon0 constante de permissividade no vacuo
epsilon = 4 #constante dieletrica
sigma = 0.04 #condutividade
ca = np.ones(ke)
cb = np.ones(ke) * 0.5
cb_start = 100
eaf = dt * sigma / (2 * epsz * epsilon) #equação (1.23a)
ca[cb_start:] = (1 - eaf ) / (1 + eaf ) #equação (1.23b)
cb[cb_start:] = 0.5 / (epsilon * (1 + eaf )) #equação (1.23c)
nsteps = 500

#laço de repetição principal
for time_step in range(1, nsteps + 1):
    #calculando o campo vetorial ex
    for k in range(1, ke):
        ex[k] = ca[k] * ex[k] + cb[k] * (hy[k - 1] - hy[k]) #equação (1.22a)
    #criando pulso senoidal
    pulse = sin(2 * pi * freq_in * dt * time_step)
    ex[5] = pulse + ex[5]
    #Condições de contorno absorventes
    ex[0] = boundary_low.pop(0)
    boundary_low.append(ex[1])
    ex[ke - 1] = boundary_high.pop(0)
    boundary_high.append(ex[ke - 2])
    #calculando campo vetorial hy
    for k in range(ke - 1):
        hy[k] = hy[k] + 0.5 * (ex[k] - ex[k + 1]) #equação (1.22b)

#plotagem do grafico
plt.rcParams['font.size'] = 12
plt.figure(figsize=(8, 2.25))
plt.plot(ex, color='k', linewidth=1)
plt.ylabel('E$_x$', fontsize='14')
plt.xticks(np.arange(0, 199, step=20))
plt.xlim(0, 199)
plt.yticks(np.arange(-1, 1.2, step=1))
plt.ylim(-1.2, 1.2)
plt.text(50, 0.5, 'T = {}'.format(time_step),
horizontalalignment='center')
plt.plot((0.5 / cb - 1) / 3, 'k--',
linewidth=0.75)
plt.text(170, 0.5, 'Eps = {}'.format(epsilon),
horizontalalignment='center')
plt.text(170, -0.5, 'Cond = {}'.format(sigma),
horizontalalignment='center')
plt.xlabel('FDTD células')
plt.subplots_adjust(bottom=0.25, hspace=0.45)
plt.show()