class Parameters:
    COUNTRIES = []
    X = None
    PHI = None
    DIFFUSION_PARAMETER = 0.0

    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            k = k.upper()
            setattr(self, k, v)
