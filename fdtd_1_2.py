""" fd3d_1_2.py: 1D FDTD
Simulation in free space
Absorbing Boundary Condition added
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

#parâmetros de pulso
kc = int(ke / 2)    #define a posição do centro do pulso
t0 = 40     #tempo central do pulso
spread = 12     #controla a largura do pulso

boundary_low = [0, 0]   #borda inferior
boundary_high = [0, 0]  #borda superior
nsteps = 250    #largura do pulso
#ponto de coleta de dados em momentose específicos
plotting_points = [
{'num_steps': 100, 'data_to_plot': None, 'label': ''},
{'num_steps': 225, 'data_to_plot': None, 'label': ''},
{'num_steps': 250, 'data_to_plot': None, 'label': 'FDTD células'}
]
#laço de repetição principal
for time_step in range(1, nsteps + 1):
    #calculando o campo vetorial ex
    for k in range(1, ke):
        ex[k] = ex[k] + 0.5 * (hy[k - 1] - hy[k])   #o mesmo da equação 1.9a
    #Gerando pulso gaussiano no meio do domínio do problema
    pulse = exp(-0.5 * ((t0 - time_step) / spread) ** 2)
    ex[kc] = pulse  #gera o pulso na célula do meio
#Condições de contorno absorventes
    ex[0] = boundary_low.pop(0) #o primeiro elemento do campo vetorial recebe o primeiro elemento da borda inferior
    boundary_low.append(ex[1])
    ex[ke - 1] = boundary_high.pop(0) #o ultimo elemento do campo vetorial recebe o primeiro elemento da borda superior
    boundary_high.append(ex[ke - 2])
    #calculando o campo vetorial hy
    for k in range(ke - 1):
        hy[k] = hy[k] + 0.5 * (ex[k] - ex[k + 1])   #o mesmo da equação 1.9b
#Salva informações de pontos específicos
    for plotting_point in plotting_points:
        if time_step == plotting_point['num_steps']:
            plotting_point['data_to_plot'] = np.copy(ex)
#Plotagem do grafico
plt.rcParams['font.size'] = 12
fig = plt.figure(figsize=(8, 5.25))
def plot_e_field(data, timestep, label):
    """Plot of E field at a single time step"""
    plt.plot(data, color='k', linewidth=1)
    plt.ylabel('E$_x$', fontsize='14')
    plt.xticks(np.arange(0, 199, step=20))
    plt.xlim(0, 199)
    plt.yticks(np.arange(0, 1.2, step=1))
    plt.ylim(-0.2, 1.2)
    plt.text(100, 0.5, 'T = {}'.format(timestep),
    horizontalalignment='center')
    plt.xlabel('{}'.format(label))
#plota o campo vetorial E em cada passo de tempo determinado pelos pontos salvos
for subplot_num, plotting_point in enumerate(plotting_points):
    ax = fig.add_subplot(3, 1, subplot_num + 1)
    plot_e_field(plotting_point['data_to_plot'],
        plotting_point['num_steps'],
        plotting_point['label'])
plt.tight_layout()
plt.show()
