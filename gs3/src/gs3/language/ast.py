from dataclasses import dataclass, field
from typing import Any
@dataclass
class Node: pass
@dataclass
class Import(Node): name:str; alias:str|None=None
@dataclass
class VarDecl(Node): type_name:str; name:str; value:Any
@dataclass
class ObjectDecl(Node): name:str; model:str|None=None; position:tuple=(0,0,0)
@dataclass
class ScriptDecl(Node): object_name:str; name:str; lifecycle:dict=field(default_factory=dict)
@dataclass
class Call(Node): name:str; args:list
@dataclass
class Literal(Node): value:Any
@dataclass
class Variable(Node): name:str
@dataclass
class Binary(Node): left:Any; op:str; right:Any
