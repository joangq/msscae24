from pypdevs.DEVS import AtomicDEVS


class Generator(AtomicDEVS):
    def __init__(self, diffusion_threshold):
        super(Generator, self).__init__("generator")
        self.diffuse_to = {}
        self.diffusion_threshold = diffusion_threshold

    def timeAdvance(self):
        return 1

    def outputFnc(self):
        return {port: self.diffusion_threshold for port in self.diffuse_to.values()}

    def add_port(self, country):
        out_port = self.diffuse_to.get(country)
        if not out_port:
            self.diffuse_to[country] = out_port = self.addOutPort(f"to_{country}")
        return out_port
