import numpy as np

def distancia_hamming(vector_1, vector_2):
    
    """
    vector_1, vector_2 [List]:  
    return [Int]:  Distancia d Hamming entre vectores 
    """
    
    if len(vector_1) != len(vector_2):
        raise ValueError("Tamaños de vector deben ser iguales")
    
    distancia = 0 
    
    for i,_ in enumerate(vector_1):
        if vector_1[i] != vector_2[i]:
            distancia += 1 

    return distancia


def generar_patrones_corruptos(patrones, p_corrup):
    
    """
    patrones [List]: lista de patrones 
    p_corrup [Float(0,1)]:  probabilidad de corromper elementos del patrón 
    
    return [List]: lista de patrones corruptos 
    """
    
    if p_corrup < 0 or p_corrup > 1:
        raise ValueError("Probabilidad debe estar entre 0 y 1")

    patrones_corruptos = []
    
    for patron in patrones:

        # corrompoemos el patron con probabilidad p 
        
        patron_corrupto = np.array([p if np.random.rand() > p_corrup else -p for p in patron])
        patrones_corruptos.append(patron_corrupto)
        
    return patrones_corruptos



def generar_patrones_aleatorios(N, M):
    
    """
    N (Int): Tamaño del patron
    M (Int): Número de patrones 

    return [List]: Lista de patrones aleatorios +1/-1
    """
    
    patrones_aleatorios = [] 
    
    for k in range(M):
        patron_aleatorio = [+1 if np.random.rand() < 0.5 else -1 for _ in range(N)]
        patrones_aleatorios.append(np.array(patron_aleatorio))
        
    return patrones_aleatorios 