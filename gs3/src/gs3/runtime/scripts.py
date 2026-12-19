from .lifecycle import Lifecycle
class ScriptInstance:
    def __init__(self,name,object_name): self.name=name; self.object_name=object_name; self.lifecycle=Lifecycle()