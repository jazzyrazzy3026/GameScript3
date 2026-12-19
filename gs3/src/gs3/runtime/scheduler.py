class Scheduler:
    def __init__(self,fixed_delta=1/60): self.fixed_delta=fixed_delta; self.accumulator=0; self.lifecycle=[]
    def attach(self,lifecycle): self.lifecycle.append(lifecycle)
    def start(self):
        for x in self.lifecycle:x.dispatch("start")
    def tick(self,dt):
        for x in self.lifecycle:x.dispatch("update",dt)
        self.accumulator+=dt
        while self.accumulator>=self.fixed_delta:
            for x in self.lifecycle:x.dispatch("fixed_update",self.fixed_delta)
            self.accumulator-=self.fixed_delta
    def destroy(self):
        for x in self.lifecycle:x.dispatch("destroy")