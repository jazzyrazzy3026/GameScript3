from dataclasses import dataclass, field
@dataclass
class EngineObject:
    name:str; model:str|None=None; position:tuple=(0,0,0); scripts:list=field(default_factory=list)