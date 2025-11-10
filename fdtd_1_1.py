""" fd3d_1_1.py: 1D FDTD
Simulation in free space
"""

import numpy as np
from math import exp
from matplotlib import pyplot as plt

#Quantidade máxima de células, o domínio do problema
ke = 200
#tamanho do campo vetorial ex
ex = np.zeros(ke)
#tamanho do campo vetorial hy
hy = np.zeros(ke)

#Parâmetros de pulso
kc = int(ke / 2)    #define a posição do centro do pulso
t0 = 40     #tempo central do pulso
spread = 12     #controla a largura do pulso
nsteps = 100    #quantidade de passos de tempo

#Laço de repetição principal do método
#a cada repetição, altera o pulso gaussiano
for time_step in range(1, nsteps + 1):
#Calculando o campo vetorial ex
    for k in range(1, ke):
        ex[k] = ex[k] + 0.5 * (hy[k - 1] - hy[k]) #equação (1.9a) do livro
#Gerando pulso gaussiano no meio do domínio do problema
    pulse = exp(-0.5 * ((t0 - time_step) / spread) ** 2)
    ex[kc] = pulse      #gera o pulso na célula do meio
#Calculando o campo vetorial hy
    for k in range(ke - 1):
        hy[k] = hy[k] + 0.5 * (ex[k] - ex[k + 1]) #equação (1.9b) do livro
#plotando o gráfico do pulso gaussiano
plt.rcParams['font.size'] = 12
plt.figure(figsize=(8, 3.5))
plt.subplot(211)
plt.plot(ex, color='k', linewidth=1)
plt.ylabel('E$_x$', fontsize='14')
plt.xticks(np.arange(0, 201, step=20))
plt.xlim(0, 200)
plt.yticks(np.arange(-1, 1.2, step=1))
plt.ylim(-1.2, 1.2)
plt.text(100, 0.5, 'T = {}'.format(time_step),
horizontalalignment='center')
plt.subplot(212)
plt.plot(hy, color='k', linewidth=1)
plt.ylabel('H$_y$', fontsize='14')
plt.xlabel('FDTD células')
plt.xticks(np.arange(0, 201, step=20))
plt.xlim(0, 200)
plt.yticks(np.arange(-1, 1.2, step=1))
plt.ylim(-1.2, 1.2)
plt.subplots_adjust(bottom=0.2, hspace=0.45)
plt.show()
