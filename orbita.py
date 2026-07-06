import matplotlib
matplotlib.use('TkAgg')

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ============================
# CONSTANTES
# ============================

G = 6.67430e-11          # Constante gravitacional (N·m²/kg²)
M = 1.989e30             # Massa do Sol (kg)

# ============================
# CONDIÇÕES INICIAIS
# ============================

# Distância inicial (aproximadamente Terra-Sol)
x = 1.5e11
y = 0

# Velocidade inicial do planeta
vx = 0
vy = 30000               # m/s

# Tempo entre cada atualização
dt = 60 * 60 * 6         # 6 horas

# ============================
# LISTAS DA TRAJETÓRIA
# ============================

xs = []
ys = []

# ============================
# CONFIGURAÇÃO DA JANELA
# ============================

fig, ax = plt.subplots(figsize=(8,8))

fig.patch.set_facecolor("black")
ax.set_facecolor("black")

ax.set_xlim(-2e11, 2e11)
ax.set_ylim(-2e11, 2e11)

ax.set_aspect('equal')

# Remove os números dos eixos
ax.set_xticks([])
ax.set_yticks([])

# Título
plt.title("Simulação de Órbita Planetária",
          color="white",
          fontsize=15)

# ============================
# DESENHOS
# ============================

# Sol
ax.plot(0, 0,
        marker='o',
        color='yellow',
        markersize=15,
        label='Sol')

# Órbita
orbita, = ax.plot([],
                  [],
                  color='red',
                  linewidth=2)

# Planeta
planeta, = ax.plot([],
                   [],
                   'bo',
                   markersize=8)

# ============================
# ANIMAÇÃO
# ============================

def atualizar(frame):
    global x, y, vx, vy

    # Distância ao Sol
    r = np.sqrt(x**2 + y**2)

    # Aceleração gravitacional
    ax_g = -G * M * x / r**3
    ay_g = -G * M * y / r**3

    # Atualiza velocidade
    vx += ax_g * dt
    vy += ay_g * dt

    # Atualiza posição
    x += vx * dt
    y += vy * dt

    # Guarda trajetória
    xs.append(x)
    ys.append(y)

    # Atualiza desenhos
    orbita.set_data(xs, ys)
    planeta.set_data([x], [y])

    return orbita, planeta

# ============================
# EXECUTA ANIMAÇÃO
# ============================

ani = FuncAnimation(
    fig,
    atualizar,
    frames=3000,
    interval=5,
    blit=True
)

plt.show()