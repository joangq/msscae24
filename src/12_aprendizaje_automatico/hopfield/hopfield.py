import numpy as np

class RedHopfield:
    
    def __init__(self, tamaño):
        
        # Inicialización de la red Hopfield con el tamaño especificado
        
        self.tamaño = tamaño
        self.pesos = np.zeros((tamaño, tamaño)) 

    def lyapunov(self, patrones):

        energia_inicial = 0

        # calculamos el producto escalar que nos devuelve
        # la "energía" asociada al sistema
        
        for patron in patrones:
            patron = np.array(patron)
            energia_inicial += -0.5 * np.dot(np.dot(patron.T, self.pesos), patron)

        return energia_inicial
        

    def entrenar(self, patrones):
        
        # Entrenamiento de la red con los patrones dados
        cant_patrones = len(patrones)
        
        for patron in patrones:

            # Actualización de los pesos
            # vector @ vector --> matriz 
            
            self.pesos += np.outer(patron, patron.T) 

        # normalización de pesos
        
        np.fill_diagonal(self.pesos, 0) 
        self.pesos /= cant_patrones 

    def evolucion_patron(self, patron, max_iteraciones=15):
        
        #  Evolución del patrón inicial
   
        for _ in range(max_iteraciones):

            # Aplicación de la función de activación
            
            activacion = np.dot(self.pesos, patron)  
            patron = np.where(activacion >= 0, 1, -1)  

            # Si convergió, devuelve el patrón resultante
            
            if np.array_equal(patron, np.dot(self.pesos, patron)):
                return patron

        # Si no converge, devuelve el patrón actual después de las iteraciones
        
        return patron