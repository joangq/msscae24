import random
import math
from dataclasses import dataclass
from collections.abc import Callable
import pandas as pd


##################################################################################################################################

rands = []
probs = []


@dataclass(frozen=True)
class ConfigAgente:
    cant_planes: int
    largo_plan: int
    p_mut: float
    beta: float
    contagio:bool
    
    
@dataclass(frozen=True)

class ConfigAmbiente:
    largo_simulacion: int
    umbral_por_tiempo: dict[int, float]
    tam_grilla: tuple[int, int]
    configAgentes: ConfigAgente
    
    
###################################################################################################################################
class Ambiente:
    config: ConfigAmbiente
    series_asistentes: list[int]

    def __init__(self, config: ConfigAmbiente):
        self.config = config
        self.agentes = {}
        
        for x in range(config.tam_grilla[0]):
            for y in range(config.tam_grilla[1]):
                self.agentes[(x,y)] = Agente(config.configAgentes, self, (x, y))
        
        self.cant_agentes = config.tam_grilla[0] * config.tam_grilla[1]
        self.serie_asistentes = []
        self.serie_contagios = []

    def simular(self):
        
        umbral = self.config.umbral_por_tiempo[0]
        
        for tiempo in range(self.config.largo_simulacion):
            if tiempo in self.config.umbral_por_tiempo:
                umbral = self.config.umbral_por_tiempo[tiempo]
                print(f"Cambio en t={tiempo} a {umbral}")

            total_asistentes = sum([agente.decide_asistir() == 1 for agente in self.agentes.values()])
            self.serie_asistentes.append(total_asistentes)
            self.serie_contagios.append(sum([agente.contagio is not None for agente in self.agentes.values()]))
            sobrepoblado = total_asistentes > self.cant_agentes * umbral

            for agente in self.agentes.values():
                agente.recompensa(sobrepoblado)

            for agente in self.agentes.values():
                agente.avanzar()

    def resultados(self) -> pd.DataFrame:
        return pd.DataFrame([
            (tiempo + 1, asistentes/(self.config.tam_grilla[0]*self.config.tam_grilla[1]))
            for tiempo, asistentes in enumerate(self.serie_asistentes)
        ], columns=['tiempo', 'asistentes'])

    def resultados_contagio(self) -> pd.DataFrame:
        return pd.DataFrame([
            (tiempo + 1, contagios/(self.config.tam_grilla[0]*self.config.tam_grilla[1]))
            for tiempo, contagios in enumerate(self.serie_contagios)
        ], columns=['tiempo', 'contagios'])
    
    
    def recompensa_plan(self, bar_sobrepoblado: bool, accion_plan: int) -> int:
        if bar_sobrepoblado:
            if accion_plan == 1:
                return -1
            else:
                return 1
        else:
            if accion_plan == 1:
                return 1
            else:
                return -1
    def vecindario(self, coord: tuple[int, int]) -> list[tuple[int, int]]:
        direcciones = [
            (1,0),
            (0,1),
            (-1,0),
            (0,-1)
        ]
        return [(
            (coord[0] + d[0]) % self.config.tam_grilla[0],
            (coord[1] + d[1]) % self.config.tam_grilla[1]
        ) for d in direcciones]
        
    def recompensa_local_media(self, bar_sobrepoblado: bool, coord: tuple[int, int]) -> float:
        return sum([
            self.recompensa_plan(bar_sobrepoblado, self.agentes[v].decide_asistir())
            for v in self.vecindario(coord)]) / 4
    
    def accion_local_media(self, coord: tuple[int, int]) -> float:
        return sum([
            self.agentes[v].decide_asistir()
            for v in self.vecindario(coord)]) / 4

class Agente:
    planes: list[list[int]]
    config: ConfigAgente
    rendimientos: list[int]
    tiempo: int
    contagio: bool

    def __init__(self, config: ConfigAgente, ambiente: Ambiente = None, coord: tuple[int, int] = None):
        self.planes = [
            [random.choice([1, -1]) for _ in range(config.largo_plan)]
            for _ in range(config.cant_planes)
        ]
        self.mejor_plan = self.planes[0]
        self.config = config
        self.rendimientos = [0] * config.cant_planes
        self.tiempo = 0
        self.ambiente = ambiente
        self.coord = coord
        self.contagio = None
        self.futuro_contagio = None

    def decide_asistir(self) -> int:
        if self.contagio:
            return self.contagio
        else:
            return self.mejor_plan[self.tiempo % self.config.largo_plan]

    def recompensa(self, bar_sobrepoblado) -> None:
        for i_plan in range(self.config.cant_planes):
            self.rendimientos[i_plan] += self.ambiente.recompensa_plan(bar_sobrepoblado, self.planes[i_plan][self.tiempo % self.config.largo_plan])

        recompensa_plan_actual = self.ambiente.recompensa_plan(bar_sobrepoblado, self.mejor_plan[self.tiempo % self.config.largo_plan])
        
        h = self.ambiente.accion_local_media(self.coord)
        r = random.random()
        p = 1/(1 + math.exp(-2 * self.config.beta * h))
        
        rands.append(r)
        probs.append(p)
        if r < p:
            posible_contagio = 1
        else:
            posible_contagio = -1
        if self.config.contagio and recompensa_plan_actual < self.ambiente.recompensa_local_media(bar_sobrepoblado, self.coord) and posible_contagio != self.mejor_plan[self.tiempo % self.config.largo_plan]:
            self.futuro_contagio = posible_contagio
        else:
            self.futuro_contagio = None

    def avanzar(self) -> None:
        self.contagio = self.futuro_contagio
        self.tiempo += 1
        
        # if random.random() < 0.1:
        # if (self.coord[1])%10 == self.tiempo%10:
        if self.tiempo % self.config.largo_plan == 0:
            self._evolucionar()

    def _evolucionar(self) -> None:
        planes_ordenados = list(map(lambda t: t[1], sorted(zip(self.rendimientos, self.planes), reverse=True)))
        self.mejor_plan = planes_ordenados[0]
        nuevos_planes = planes_ordenados[:self.config.cant_planes // 2]

        # Completo los planes con cruza de los mejores
        while len(nuevos_planes) < self.config.cant_planes:
            nuevos_planes.append(self._cruzar(random.choices(planes_ordenados[:self.config.cant_planes // 2], k=2)))

        # Aplico mutaciones aleatorias
        for plan in nuevos_planes:
            for i in range(len(plan)):
                if random.random() < self.config.p_mut:
                    plan[i] = -plan[i]

        self.planes = nuevos_planes
        self.rendimientos = [0] * self.config.cant_planes

    def _cruzar(self, dos_planes) -> list[int]:
        return [p1 if random.random() < 0.5 else p2 for p1,p2 in zip(dos_planes[0], dos_planes[1])]


###################################################################################################################################


