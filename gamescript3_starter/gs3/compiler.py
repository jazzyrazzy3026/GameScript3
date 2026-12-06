from dataclasses import dataclass, field
from pathlib import Path
from lark import Lark, Transformer

GRAMMAR = Path(__file__).with_name("grammar.lark").read_text(encoding="utf-8")

@dataclass
class SceneObject:
    name: str
    model: str | None = None
    position: tuple = (0.0, 0.0, 0.0)
    rotation: tuple = (0.0, 0.0, 0.0)
    scale: tuple = (1.0, 1.0, 1.0)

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

class BuildScene(Transformer):
    def start(self, items):
        scene = Scene()
        for item in items:
            if isinstance(item, SceneObject):
                scene.objects.append(item)
            elif isinstance(item, Camera):
                scene.cameras.append(item)
        return scene

    def object_decl(self, items):
        name = str(items[0])
        obj = SceneObject(name=name)
        for item in items[1:]:
            if isinstance(item, tuple) and len(item) == 2 and item[0] == "model":
                obj.model = item[1]
            elif isinstance(item, dict):
                for key, value in item.items():
                    setattr(obj, key, value)
        return obj

    def model_stmt(self, items):
        return ("model", str(items[0])[1:-1])

    def transform_block(self, items):
        return {key: value for key, value in items}

    def vector_stmt(self, items):
        return (str(items[0]), items[1])

    def vector(self, items):
        return tuple(float(x) for x in items)

    def camera_decl(self, items):
        cam = Camera(name=str(items[0]))
        for item in items[1:]:
            if isinstance(item, tuple) and len(item) == 2:
                if item[0] == "position":
                    cam.position = item[1]
                elif item[0] == "look_at":
                    cam.look_at = item[1]
                elif item[0] == "fov":
                    cam.fov = item[1]
        return cam

    def camera_vector(self, items):
        return ("position", items[0])

    def look_at_stmt(self, items):
        return ("look_at", str(items[0]))

    def fov_stmt(self, items):
        return ("fov", float(items[0]))

def compile_source(source: str) -> Scene:
    parser = Lark(GRAMMAR, parser="lalr", transformer=BuildScene())
    return parser.parse(source)
