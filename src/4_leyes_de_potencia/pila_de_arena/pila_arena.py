import numpy as np
from scipy.signal import correlate2d

class PilaDeArena:
    """
    Clase que simula el comportamiento de una pila de arena.
    """

    def __init__(self, L, z_crit=3, configuracion=None):
        """
        Inicializa la pila de arena.

        Parámetros:
            - L: int, tamaño de la pila de arena (L x L).
            - z_crit: int, altura crítica antes de que ocurra una avalancha.
            - configuracion: array, configuración inicial de la pila de arena (opcional).
        """
        self.L = L
        self.zc = z_crit
        
        # si se ofrece una configuración se toma como configuración inicial
        # de otra manera todas las celdas empiezan con una configuración aleatoria
        
        if configuracion is not None:
            self.Z = configuracion
        else:
        
            self.Z = np.random.randint(5, size=(self.L, self.L))
            
        # Kernel para identificar celdas inestables
        self.kernel = np.array([[0, 1, 0],
                                [1, -4, 1],
                                [0, 1, 0]], dtype=np.int32)
        
        # Listas para almacenar información sobre las avalanchas y 
        # tiempos de vida de las mismas
        self.avalanchas = []
        self.tiempo = 0

    def reset(self):
        """
        Reinicia las listas de avalanchas y tiempo.
        """
        self.avalanchas = []
        self.tiempo = 0

    def soltar_grano(self):
        """
        Suelta un grano de arena en una posición aleatoria.
        """
        i = np.random.randint(0, self.L)
        j = np.random.randint(0, self.L)
        self.Z[i, j] += 1

    def paso(self):
        """
        Realiza un paso de evolución en la pila de arena.

        Return:
            int: Número de celdas inestables en el paso.
        """
        inestables = self.Z > self.zc
        num_inestables = np.sum(inestables)
        self.avalanchas.append(num_inestables)
        
        
        
        cambios = correlate2d(inestables, self.kernel, mode='same')
        self.Z += cambios
        return num_inestables

    def evolucion(self):
        """
        Realiza la evolución del sistema hasta alcanzar el equilibrio (no hay movimientos de granos).
        """
        equilibrio = False
        while not equilibrio:
            inestables = self.paso()
            self.tiempo += 1
            if inestables == 0:
                equilibrio = True

    def soltar_y_evolucionar(self):
        """
        Suelta un grano de arena, reinicia las listas y realiza la evolución del sistema.

        Return:
            tuple: Tiempo total de evolución y lista de avalanchas en cada paso.
        """
        self.soltar_grano()
        self.reset()
        self.evolucion()
        return self.tiempo, self.avalanchas
