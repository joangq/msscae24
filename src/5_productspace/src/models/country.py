import logging
import numpy as np
from pypdevs.DEVS import AtomicDEVS

from src.properties import ProductSpaceProps

logger = logging.getLogger(__name__)


class Country(AtomicDEVS):
    def __init__(self, name=None, competitive_exports=None, metrics=None):
        super(Country, self).__init__(name)
        self.elapsed = 0
        self.year_elapsed = 0
        self.competitive_exports = competitive_exports
        self.metrics = metrics
        self.state = {"competitive_exports": competitive_exports}
        self.in_port = self.addInPort("diffusion")

        self.metrics.save_competitive_exports(competitive_exports, self.name, self.year_elapsed)

    def __lt__(self, other):
        return self.name < other.name

    def extTransition(self, inputs):
        for port, value in inputs.items():
            if port.name == "diffusion":
                self.diffuse(value, self.parent.getContextInformation(ProductSpaceProps.PHI_MATRIX))
                self.y_up = (self.name, self.state["competitive_exports"])
                self.year_elapsed += 1
        return self.state

    def diffuse(self, big_omega, phi_matrix):
        # Pongo en 0 los elementos de productos que no se producen
        # Luego se toma maximo por fila
        pi = (phi_matrix @ np.diagflat(self.competitive_exports)).max(1)
        self.metrics.save_pi_vector(pi, self.name, self.year_elapsed)

        exports = pi > big_omega
        if (exports & ~self.competitive_exports).sum() > 0:
            logger.error("%s discovered %d new products", self.name, (exports & ~self.competitive_exports).sum())

        self.state["competitive_exports"] = self.competitive_exports = exports | self.competitive_exports
        self.metrics.save_competitive_exports(self.competitive_exports, self.name, self.year_elapsed + 1)
