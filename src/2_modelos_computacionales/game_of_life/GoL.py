import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class JuegoDeLaVida:

    def __init__(self, L, configuracion=None):
        self.L = L
        if configuracion is not None:
            self.configuracion = configuracion
        else:
            # Generar una configuración aleatoria si no se proporciona ninguna
            
            self.configuracion = np.random.randint(2, size=(self.L, self.L))

    ############################################################################### 
    ## Algunas configuraciones conocidas 

    def generar_glider(self, i, j):
        glider = np.array([[0, 1, 0],
                           [0, 0, 1],
                           [1, 1, 1]])
        
        self.configuracion[i:i+3, j:j+3] = glider


    def generar_blinker(self, i, j):
       
        blinker = np.array([[1, 1, 1]]) 
        self.configuracion[i:i+3, j] = blinker


    ##################################################################################

    def actualizar(self):

        nueva_configuracion = np.zeros((self.L, self.L))
        
        for i in range(self.L):
            for j in range(self.L):

                suma_vecinos = 0
                    
                # Definir los índices de los vecinos incluyendo diagonales
                indices_vecinos = [(i, j - 1), (i, j + 1), (i - 1, j), (i + 1, j), (i + 1, j - 1), (i + 1, j + 1), (i - 1, j - 1), (i - 1, j + 1)]
                
                for (m, n) in indices_vecinos:

                    # tomamos módulo porque usamos condiciones de borde periódicas
                        
                    i_vecino = m % self.L
                    j_vecino = n % self.L

                
                    if self.configuracion[i_vecino][j_vecino] == 1:
                        suma_vecinos += 1

                # Aplicar reglas del Juego de la Vida
                
                if self.configuracion[i][j] == 1:
                    if suma_vecinos == 2 or suma_vecinos == 3:
                        nueva_configuracion[i][j] = 1
                    else:
                        nueva_configuracion[i][j] = 0
                else:
                    if suma_vecinos == 3:
                        nueva_configuracion[i][j] = 1
                        
        self.configuracion = nueva_configuracion

    def evolucionar(self, pasos):
        for _ in range(pasos):
            self.actualizar()

    ##################################################################################

    def generar_animacion(self, frames):
        fig, ax = plt.subplots()
        img = ax.imshow(self.configuracion, cmap='Greys', interpolation='nearest')

        def actualizar(i):
            self.actualizar()
            img.set_array(self.configuracion)
            return img,

        animacion = FuncAnimation(fig, actualizar, frames=frames, interval=200, blit=True)
        plt.close(fig)
        return animacion