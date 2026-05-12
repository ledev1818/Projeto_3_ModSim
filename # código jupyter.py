# código jupyter
import numpy as np
import matplotlib.pyplot as plt
from math import *
from scipy.integrate import odeint
# parametros iniciais (0.1 é valor não determinado ainda)

k = 100
deformacao = 0.7

r = 0.008 # bolinha de gude
m = 0.008
g = 9.81
p = 1.225
Cd = 0.47
Area = pi * (r ** 2)

v0 = (k / deformacao) ** 0.5
a0 = 45

x0 = 0
y0 = 0
vx0 = v0 * (cos(radians(a0)))
vy0 = v0 * (sin(radians(a0)))

t_lista = np.arange(0, 5, 1e-3) # por enquanto manter em tmax = 5, depois da validação mudar

def modelo(lista, t):
    xt = lista[0]
    yt = lista[1]
    vxt = lista[2]
    vyt = lista[3] 

    v = sqrt((vxt ** 2) + (vyt ** 2))
    cosa = vxt / v
    sina = vyt / v
    Far = p * Area * Cd * (v ** 2) * (1 / 2)
    Peso = m * g
    
    dxdt = vxt
    dydt = vyt
    dvxdt = (-Far * cosa) / m
    dvydt = (-Far * sina - Peso) / m

    lista_final = [dxdt, dydt, dvxdt, dvydt]
    if yt < 0:
        lista_final = [0, 0, 0, 0]
    
    return lista_final

valores0 = [x0, y0, vx0, vy0]

odeint_lista = odeint(modelo, valores0, t_lista)
x_lista = odeint_lista[:, 0]
y_lista = odeint_lista[:, 1]

plt.plot(x_lista, y_lista)
plt.title('Altura x Distância')
plt.axis('equal')
plt.grid(True)
plt.show()

# validação do k

lista_k = np.arange(50, 175, 25)
for k in lista_k:
    v0 = (k / deformacao) ** 0.5
    x0 = 0
    y0 = 0
    vx0 = v0 * (cos(radians(a0)))
    vy0 = v0 * (sin(radians(a0)))
    valores0 = [x0, y0, vx0, vy0]
    odeint_lista = odeint(modelo, valores0, t_lista)
    x_lista = odeint_lista[:, 0]
    y_lista = odeint_lista[:, 1]

    plt.plot(x_lista, y_lista, label = f'k = {k}')
    plt.legend()

plt.title('Altura x Distância')
plt.axis('equal')
plt.grid(True)
plt.show()
