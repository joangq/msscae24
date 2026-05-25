import numpy as np
import matplotlib.pyplot as plt
import random
import copy


##################################################################################################


class edgeworth_agent:
   

    def __init__(self, x_ini=2.5, y_ini=5, alpha=0.4, beta=0.6):
        
        """

        Parámetros:
        - x_ini (float): Valor inicial de x.
        - y_ini (float): Valor inicial de y.
        - alpha (float): Parámetro alpha para la utilidad.
        - beta (float): Parámetro beta para la utilidad.
        """
        self.x = x_ini
        self.y = y_ini
        self.alpha = alpha
        self.beta = beta

    def utilidad(self, dx = 0 , dy = 0):
        
        """
        Calcula y devuelve la utilidad del agente.

        Return:
        - float: Utilidad del agente.
        """
        return self.alpha * np.log(self.x + dx) + self.beta * np.log(self.y + dy)
    
    @property
    def precio_y(self):
        
        return (self.alpha / self.beta) * (self.y / self.x)
    

    def transaccion(self, other, dx_self, dy_self, dx_other, dy_other):
        """
        Realiza una transacción con otro agente, actualizando los bienes de ambosd agentes.

        Parámetros:
        - other (edgeworth_agent): Otro agente involucrado en la transacción.
        - dx_self (float): Cambio en x para el agente actual.
        - dy_self (float): Cambio en y para el agente actual.
        - dx_other (float): Cambio en x para el otro agente.
        - dy_other (float): Cambio en y para el otro agente.
        """
        
        self.x += dx_self
        self.y += dy_self

        other.x += dx_other
        other.y += dy_other

    def __str__(self):

        return 'x= {}, y= {}, utilidad= {}'.format(self.x, self.y, self.utilidad)
    

####################################################################################################
    
    
class edgeworth_lottery:
  

    def __init__(self, N, x_ini, y_ini):
        """

        Parámetros:
        - N (int): Número de agentes en la lotería.
        - x_ini (float): Valor inicial de x.
        - y_ini (float): Valor inicial de y.
        """
        self.N = N
        self.x_ini = x_ini
        self.y_ini = y_ini
        self.agentes = [edgeworth_agent(np.random.uniform(1, self.x_ini), np.random.uniform(1, self.y_ini)) for _ in range(self.N)]

    @property
    def x(self):
        """
        Return:
        - list: Coordenadas x de los agentes.
        """
        return [agente.x for agente in self.agentes]

    @property
    def y(self):
        """
        Return:
        - list: Coordenadas y de los agentes.
        """
        return [agente.y for agente in self.agentes]

    @property
    def utilidad(self):
        """
        Return:
        - list: Utilidades de los agentes.
        """
        return [agente.utilidad() for agente in self.agentes]
    
    
    @property
    def calc_dist_x(self, num_bins=50):


        h_x, bins_x = np.histogram(self.x, bins=num_bins, range=(1,15))
        h_norm_x = h_x / np.sum(h_x)

        return h_norm_x, bins_x
    
    
    @property
    def calc_dist_y(self, num_bins=50):

        h_y, bins_y = np.histogram(self.y, bins=num_bins, range=(1,15))
        h_norm_y = h_y / np.sum(h_y)

        return h_norm_y,bins_y
    
    @property
    def entropia_x(self):


        h_norm_x, bins_x = self.calc_dist_x
        entropia = 0

        for (i, p_i) in enumerate(h_norm_x):
            if p_i > 0:
                entropia += -p_i*np.log(p_i)

        return entropia
    
    
    @property
    def entropia_y(self):


        h_norm_y, bins_y = self.calc_dist_y
        entropia = 0

        for (i, p_i) in enumerate(h_norm_y):
            if p_i > 0:
                entropia += -p_i*np.log(p_i)

        return entropia
    

    def ronda_intercambio(self):
        """
        Realiza una ronda de intercambio entre los agentes de la lotería.
        """
        idx_agentes_1 = list(range(self.N))
        idx_agentes_2 = list(range(self.N))

        random.shuffle(idx_agentes_1)
        random.shuffle(idx_agentes_2)

        for (idx_1, idx_2) in zip(idx_agentes_1, idx_agentes_2):
            
            a_1 = self.agentes[idx_1]
            a_2 = self.agentes[idx_2]
            
            p_1 = a_1.precio_y
            p_2 = a_2.precio_y 
            
            p_intercambio = 0.5*(p_1 + p_2)
            
            dx = np.random.rand()
            dy = p_intercambio*dx
            
            if a_1.x > dx and a_2.y > dy:
            
                du_1 = a_1.utilidad(dx=-dx, dy=dy) - a_1.utilidad()
                du_2 = a_2.utilidad(dx=dx, dy=-dy) - a_2.utilidad()
                
                #if du_1 > 0 and du_2 > 0:
                if np.random.rand() < np.exp(du_1 / 0.01) and np.random.rand() < np.exp(du_2 / 0.01): 
                
                    a_1.transaccion(a_2, -dx, dy, dx, -dy)