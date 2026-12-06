from dataclasses import dataclass, field
from pathlib import Path
import json
from lark import Lark, Transformer

@dataclass
class Action:
    name: str
    args: list

@dataclass
class Script:
    name: str
    start_actions: list = field(default_factory=list)
    update_actions: list = field(default_factory=list)

@dataclass
class SceneObject:
    name: str
    model: str | None = None
    position: tuple = (0.0, 0.0, 0.0)
    rotation: tuple = (0.0, 0.0, 0.0)
    scale: tuple = (1.0, 1.0, 1.0)
    components: list = field(default_factory=list)
    scripts: list = field(default_factory=list)

@dataclass
class Camera:
    name: str
    position: tuple = (0.0, -12.0, 5.0)
    look_at: str | None = None
    fov: float = 70.0

@dataclass
class Scene:
    objects: list = field(default_factory=list)
    cameras: list = field(default_factory=list)
    scripts: dict = field(default_factory=dict)

class BuildScene(Transformer):
    def start(self, items):
        scene = Scene()
        for item in items:
            if isinstance(item, SceneObject): scene.objects.append(item)
            elif isinstance(item, Camera): scene.cameras.append(item)
            elif isinstance(item, Script):
                if item.name in scene.scripts: raise ValueError(f"Duplicate script '{item.name}'")
                scene.scripts[item.name] = item
        return scene

    def object_decl(self, items):
        obj = SceneObject(str(items[0]))
        for item in items[1:]:
            if isinstance(item, dict):
                for k, v in item.items():
                    if k not in ("position", "rotation", "scale"): raise ValueError(f"Unknown transform property '{k}'")
                    setattr(obj, k, v)
            elif item[0] == "model": obj.model = item[1]
            elif item[0] == "component": obj.components.append(item[1])
            elif item[0] == "script": obj.scripts.append(item[1])
        return obj

    def model_stmt(self, x): return ("model", str(x[0])[1:-1])
    def transform_block(self, x): return dict(x)
    def vector_stmt(self, x): return (str(x[0]), x[1])
    def vector(self, x): return tuple(float(v) for v in x)
    def add_component(self, x): return ("component", str(x[0]))
    def attach_script(self, x): return ("script", str(x[0]))
    def script_decl(self, x):
        s = Script(str(x[0]))
        for event, actions in x[1:]:
            if event == "start": s.start_actions = actions
            else: s.update_actions = actions
        return s
    def event_block(self, x): return (str(x[0]), x[1:])
    def call_stmt(self, x): return Action(str(x[0]), x[1] if len(x) > 1 else [])
    def arguments(self, x): return list(x)
    def string_value(self, x): return json.loads(str(x[0]))
    def number_value(self, x): return float(x[0])
    def camera_decl(self, x):
        c = Camera(str(x[0]))
        for item in x[1:]:
            if item[0] == "position": c.position = item[1]
            elif item[0] == "look_at": c.look_at = item[1]
            else: c.fov = item[1]
        return c
    def camera_vector(self, x): return ("position", x[0])
    def look_at_stmt(self, x): return ("look_at", str(x[0]))
    def fov_stmt(self, x): return ("fov", float(x[0]))

def compile_source(source):
    parser = Lark(Path(__file__).with_name("grammar.lark").read_text(), parser="lalr", transformer=BuildScene())
    scene = parser.parse(source)
    known = {"Transform", "Rigidbody", "BoxCollider", "SphereCollider"}
    for obj in scene.objects:
        for component in obj.components:
            if component not in known: raise ValueError(f"Unknown component '{component}' on '{obj.name}'")
        for script in obj.scripts:
            if script not in scene.scripts: raise ValueError(f"Object '{obj.name}' references undeclared script '{script}'")
    return scene
