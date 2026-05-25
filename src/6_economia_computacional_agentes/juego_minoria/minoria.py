import numpy as np

class juego_minoria:


    def __init__(self, N, delta):
        """
   
        Parámetros:
        - N (int): Número de jugadores.
        - delta (float): Valor utilizado para ajustar las probabilidades de los jugadores.
        """
        self.N = N
        self.delta = delta
        self.cc_jugadores = np.zeros(self.N)
        self.p_jugadores = [np.random.rand() for _ in range(self.N)]
        self.elecciones_jugadores = None
        
        self.ronda()

    @property
    def concurrencia(self):
        
        """
        Calcula y devuelve la concurrencia promedio de las elecciones de los jugadores.

        Retorna:
        - float: Concurrencia promedio.
        """
        return sum(self.elecciones_jugadores) / self.N

    def ronda(self):
        """
        Realiza una ronda del juego, donde los jugadores toman decisiones y se actualizan sus probabilidades.
        """
        elecciones_jugadores = []

        for (i, p_jugador) in enumerate(self.p_jugadores):
            p_eleccion = np.random.rand()
            eleccion = 1 if p_eleccion < p_jugador else 0
            elecciones_jugadores.append(eleccion)

        N_1 = sum(elecciones_jugadores)
        N_0 = self.N - N_1

        if N_1 > N_0:
            mayoria = 1
            minoria = 0
        else:
            mayoria = 0
            minoria = 1

        for i in range(self.N):
            eleccion = elecciones_jugadores[i]
            if eleccion == minoria:
                self.cc_jugadores[i] += 1
            else:
                if self.cc_jugadores[i] == 0:
                    p_actual = self.p_jugadores[i]
                    p_muestra = np.random.uniform(p_actual - self.delta, p_actual + self.delta)
                    p_nuevo = min([1, max([0, p_muestra])])  # aseguramos que la probabilidad esté en [0,1]
                    self.p_jugadores[i] = p_nuevo
                else:
                    self.cc_jugadores[i] -= 1

        self.elecciones_jugadores = elecciones_jugadores



    
    
