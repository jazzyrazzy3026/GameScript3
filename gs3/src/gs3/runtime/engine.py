from .scheduler import Scheduler
class Engine:
    def __init__(self, runtime): self.runtime=runtime; self.scheduler=Scheduler(); self.backend=None
    def initialize_panda3d(self):
        try:
            from direct.showbase.ShowBase import ShowBase
        except ImportError as e: raise RuntimeError("Panda3D is not installed. Install gamescript3[engine].") from e
        self.backend=ShowBase(); return self.backend
    def run(self):
        if self.backend is None:self.initialize_panda3d()
        self.backend.run()