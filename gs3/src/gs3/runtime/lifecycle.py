class Lifecycle:
    EVENTS=("start","update","fixed_update","destroy")
    def __init__(self): self.callbacks={e:[] for e in self.EVENTS}
    def add(self,event,callback):
        if event not in self.callbacks: raise ValueError(f"Unknown lifecycle event {event}")
        self.callbacks[event].append(callback)
    def dispatch(self,event,dt=0.0):
        for callback in tuple(self.callbacks[event]): callback(dt)