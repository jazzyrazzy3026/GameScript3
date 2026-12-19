from gs3.language.errors import GS3TypeError
class Scope:
    def __init__(self,parent=None): self.parent=parent; self.values={}
    def define(self,name,value,type_name=None):
        if name in self.values: raise GS3TypeError(f"{name} already declared in this scope")
        self.values[name]=(value,type_name)
    def get(self,name):
        if name in self.values:return self.values[name][0]
        if self.parent:return self.parent.get(name)
        raise GS3TypeError(f"Unknown variable {name}")