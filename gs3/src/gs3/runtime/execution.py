from gs3.language import ast
from gs3.language.errors import GS3RuntimeError
from .variables import Scope
from .objects import EngineObject
from .scripts import ScriptInstance
from gs3.modules import create_service_registry
class Runtime:
    def __init__(self,logger=print,services=None): self.scope=Scope(); self.objects={}; self.logger=logger; self.services=services or create_service_registry(); self.aliases={}
    def run(self,nodes):
        for n in nodes:self.execute(n)
        return self
    def execute(self,n):
        if isinstance(n,ast.Import):
            if n.name not in self.services: raise GS3RuntimeError(f"Unknown service {n.name}")
            self.aliases[n.alias or n.name]=self.services[n.name]
        elif isinstance(n,ast.VarDecl): self.scope.define(n.name,self.value(n.value),n.type_name)
        elif isinstance(n,ast.ObjectDecl):
            if n.name in self.objects: raise GS3RuntimeError(f"Object {n.name} already exists")
            self.objects[n.name]=EngineObject(n.name,n.model,n.position)
        elif isinstance(n,ast.ScriptDecl):
            if n.object_name not in self.objects: raise GS3RuntimeError(f"Unknown object {n.object_name}")
            inst=ScriptInstance(n.name,n.object_name); self.objects[n.object_name].scripts.append(inst)
        elif isinstance(n,ast.Call): self.call(n)
    def value(self,e):
        if isinstance(e,ast.Literal):return e.value
        if isinstance(e,ast.Variable):return self.scope.get(e.name)
        if isinstance(e,ast.Binary):
            a=self.value(e.left);b=self.value(e.right);return {"+":lambda:a+b,"-":lambda:a-b,"*":lambda:a*b,"/":lambda:a/b,"%":lambda:a%b,"==":lambda:a==b,"!=":lambda:a!=b,"<":lambda:a<b,">":lambda:a>b,"<=":lambda:a<=b,">=":lambda:a>=b}[e.op]()
        raise GS3RuntimeError("Unsupported expression")
    def call(self,n):
        args=[self.value(x) for x in n.args]
        if n.name=="log": self.logger(*args); return
        raise GS3RuntimeError(f"Unknown function {n.name}")