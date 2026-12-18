from dataclasses import dataclass, field
from pathlib import Path
import json
from lark import Lark, Transformer, v_args

@dataclass
class Extract:
    module: str
    alias: str

@dataclass
class SceneObject:
    name: str
    model: str = "models/box"
    position: tuple = (0.0, 0.0, 0.0)
    rotation: tuple = (0.0, 0.0, 0.0)
    scale: tuple = (1.0, 1.0, 1.0)
    components: list = field(default_factory=list)

@dataclass
class Action:
    name: str
    args: list

@dataclass
class Script:
    name: str
    events: dict = field(default_factory=dict)

@dataclass
class Scene:
    extracts: list = field(default_factory=list)
    variables: dict = field(default_factory=dict)
    objects: list = field(default_factory=list)
    scripts: list = field(default_factory=list)

class Build(Transformer):
    def start(self, items):
        scene = Scene()
        for item in items:
            if isinstance(item, Extract): scene.extracts.append(item)
            elif isinstance(item, tuple) and item and item[0] == "var":
                _, name, value = item
                scene.variables[name] = value
            elif isinstance(item, SceneObject): scene.objects.append(item)
            elif isinstance(item, Script): scene.scripts.append(item)
        return scene

    def extract_stmt(self, items):
        module = str(items[0])
        alias = str(items[1]) if len(items) > 1 else module
        return Extract(module, alias)

    def vars_stmt(self, items):
        # Optional type token appears before variable name.
        vals = [str(x) if not isinstance(x, (int, float, bool)) else x for x in items]
        if len(items) == 3:
            name, value = str(items[1]), items[2]
        else:
            name, value = str(items[0]), items[1]
        return ("var", name, value)

    def object_decl(self, items):
        obj = SceneObject(str(items[0]))
        for item in items[1:]:
            if isinstance(item, tuple):
                if item[0] == "model": obj.model = item[1]
                elif item[0] == "add": obj.components.append(item[1])
                elif item[0] == "transform":
                    for key, value in item[1]:
                        if key in ("position", "rotation", "scale"):
                            setattr(obj, key, value)
        return obj

    def model_stmt(self, items): return ("model", json.loads(str(items[0])))
    def add_stmt(self, items): return ("add", str(items[0]))
    def transform_block(self, items): return ("transform", items)
    def vector_stmt(self, items): return (str(items[0]), tuple(float(x) for x in items[1]))
    def vector(self, items): return tuple(float(x) for x in items)
    def script_decl(self, items):
        script = Script(str(items[0]))
        for event, actions in items[1:]:
            script.events[event] = actions
        return script
    def event_block(self, items): return (str(items[0]), items[1:])
    def qualified_name(self, items): return ".".join(str(x) for x in items)
    def call_stmt(self, items):
        name = str(items[0])
        args = items[1] if len(items) > 1 else []
        return Action(name, args)
    def arguments(self, items): return list(items)
    def string_value(self, items): return json.loads(str(items[0]))
    def number_value(self, items):
        value = str(items[0])
        return float(value) if "." in value else int(value)
    def true_value(self, _): return True
    def false_value(self, _): return False
    def null_value(self, _): return None
    def name_value(self, items): return str(items[0])

def compile_source(source: str, grammar_path=None) -> Scene:
    grammar_path = Path(grammar_path) if grammar_path else Path(__file__).with_name("grammar.lark")
    parser = Lark(grammar_path.read_text(encoding="utf-8"), parser="lalr")
    return Build().transform(parser.parse(source))
