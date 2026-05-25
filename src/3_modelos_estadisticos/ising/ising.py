import numpy as np

class Ising2D:
    
    def __init__(self, tamaño, temperatura, J = 1, warmup=0):
        
        self.tamaño = tamaño
        self.J = J
        self.temperatura = temperatura
        self.espines = np.random.choice([-1, 1], size=(tamaño, tamaño))  # inicializamos con espines al azar
        self.warmup = warmup
        
        # agregamos un período de "warmup" donde dejamos que el sistema equilibre
        # antes de tomar promedios 
        
        if self.warmup > 0:
            
            for _ in range(self.warmup):
                self.paso_metropolis()  
        
    def energia(self):
        
        energia_total = 0
        
        # recorremos todo el tablero y sumamos la energía de 
        # interacción a primeros vecinos de cada uno de los espines
        
        for i in range(self.tamaño):
            for j in range(self.tamaño):
                espin = self.espines[i, j]
                
                mag_vecinos = (
                    self.espines[(i + 1) % self.tamaño, j]
                    + self.espines[(i - 1) % self.tamaño, j]
                    + self.espines[i, (j + 1) % self.tamaño]
                    + self.espines[i, (j - 1) % self.tamaño]
                )
                energia_total += -espin * self.J * mag_vecinos
        
        # devolvemos la energía firnal normalizada a +/- 1
        
        return energia_total / (4*self.tamaño**2)  
    
    
    def mag(self):
        
        # magnetización total del sistema (normalizada a +/- 1 )
        
        return np.sum(self.espines) / self.tamaño**2

    def paso_metropolis(self):
        
        # seleccionamos un espin al azar y decidimos si flieparlo o no
        # utilizando una tasa de aceptación tipo metropolis-hastings
        
        i, j = np.random.randint(self.tamaño), np.random.randint(self.tamaño)
        espin = self.espines[i, j]
        
        mag_vecinos = (
                    self.espines[(i + 1) % self.tamaño, j]
                    + self.espines[(i - 1) % self.tamaño, j]
                    + self.espines[i, (j + 1) % self.tamaño]
                    + self.espines[i, (j - 1) % self.tamaño]
                )
        
        dE_interacción = 2 * espin * self.J * mag_vecinos    # cambio local de energía al flipear el espín
        
        # si es favorable flipear el espín entonces lo flipeamos
        # de otra manera, solo aceptamos el flip con una probabilidad de boltazmann
        
        if dE_interacción <= 0 or np.random.rand() < np.exp(-dE_interacción / self.temperatura):
            self.espines[i, j] = -espin

    def termalizar(self, pasos, freq_muestreo):
        
        energia_list = []
        mag_list = []
        
        for paso in range(pasos):
            
            # por cada paso hacemos el paso metrópolis
            # y guardamos los valores usando la frecuencia de muestreo
            
            if paso % freq_muestreo == 0:
                energia_list.append(self.energia())
                mag_list.append(self.mag())
            
            self.paso_metropolis()
            
        return energia_list, mag_list