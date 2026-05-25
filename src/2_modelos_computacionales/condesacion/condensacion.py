import numpy as np
import networkx as nx

class condensacion:

    def __init__(self, N, p):

        self.p = p
        self.N = N

        self.U = np.random.rand(self.N, self.N) < self.p
        self.U = self.U.astype(int)


    def _grafo_conectividad(self):

        G = nx.Graph()

        for i in range(self.N):
            for j in range(self.N):
                if self.U[i][j] == 1:
                    G.add_node((i, j))


        for i in range(self.N):
            for j in range(self.N):

                indices_vecinos = [(i, j - 1), (i, j + 1), (i - 1, j), (i + 1, j), (i + 1, j - 1), (i + 1, j + 1), (i - 1, j - 1), (i - 1, j + 1)]

                for (m, n) in indices_vecinos:

                    # tomamos módulo porque usamos condiciones de borde periódicas

                    i_vecino = m % self.N
                    j_vecino = n % self.N

                    if self.U[i_vecino][j_vecino] == 1:

                        G.add_edge((i,j),(i_vecino, j_vecino))
        return G

    def _condensados(self, i, j):

        suma_vecinos = 0

        # Definir los índices de los vecinos incluyendo diagonales
        indices_vecinos = [(i, j - 1), (i, j + 1), (i - 1, j), (i + 1, j), (i + 1, j - 1), (i + 1, j + 1), (i - 1, j - 1), (i - 1, j + 1)]

        for (m, n) in indices_vecinos:

            # tomamos módulo porque usamos condiciones de borde periódicas

            i_vecino = m % self.N
            j_vecino = n % self.N

            if self.U[i_vecino][j_vecino] == 1:
                suma_vecinos += 1

        return suma_vecinos


    def paso(self):

        # actualización sincrónica de todo el tablero

        U_nuevo = np.copy(self.U)

        for i in range(self.N):
            for j in range(self.N):

                vecinos_ij = self._condensados(i,j) + self.U[i][j]

                if (self.U[i][j] == 0 and vecinos_ij >= 4):
                    U_nuevo[i][j] = 1
                if (self.U[i][j] == 1 and vecinos_ij < 4):
                    U_nuevo[i][j] = 0

        self.U = U_nuevo


    def clusters(self):

        G = self._grafo_conectividad()
        clusters = list(nx.connected_components(G))
        clusters_size = [len(cl) for cl in clusters]
        return clusters_size