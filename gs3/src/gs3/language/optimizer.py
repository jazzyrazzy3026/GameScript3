class Optimizer:
    """Optimization pass registry; passes are opt-in and semantics-preserving."""
    def __init__(self): self.passes=[]
    def register(self, fn): self.passes.append(fn); return fn
    def optimize(self, nodes):
        for fn in self.passes: nodes=fn(nodes)
        return nodes