def enum(**kwargs):
    class Enum(object):
        pass

    obj = Enum()
    obj.__dict__.update(kwargs)
    return obj


ProductSpaceProps = enum(PHI_MATRIX="phi_matrix")
