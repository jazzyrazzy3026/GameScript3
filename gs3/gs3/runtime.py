from pathlib import Path
from .module_loader import ModuleLoader
from .services import SERVICE_CLASSES
from .compiler import compile_source

class GameRuntime:
    def __init__(self, project_root, headless=False):
        self.project_root = Path(project_root)
        self.headless = headless
        self.app = None
        self.nodes = {}
        self.services = {}

    def _start_window(self):
        if self.headless: return
        try:
            from direct.showbase.ShowBase import ShowBase
            from panda3d.core import AmbientLight, DirectionalLight, Vec4
        except ImportError as exc:
            raise RuntimeError("Panda3D is not installed. Run: python -m pip install -r requirements.txt") from exc
        self.app = ShowBase()
        self.app.set_background_color(0.015, 0.025, 0.05, 1)
        ambient = AmbientLight("gs3-ambient")
        ambient.set_color(Vec4(0.35, 0.35, 0.4, 1))
        ambient_np = self.app.render.attach_new_node(ambient)
        self.app.render.set_light(ambient_np)
        sun = DirectionalLight("gs3-sun")
        sun.set_color(Vec4(1.0, 0.95, 0.85, 1))
        sun_np = self.app.render.attach_new_node(sun)
        sun_np.set_hpr(-35, -55, 0)
        self.app.render.set_light(sun_np)
        self.app.disable_mouse()
        self.app.camera.set_pos(0, -12, 5)
        self.app.camera.look_at(0, 0, 0)

    def run(self, source_path):
        source_path = Path(source_path)
        if not source_path.is_absolute(): source_path = self.project_root / source_path
        scene = compile_source(source_path.read_text(encoding="utf-8"))
        self._start_window()
        loader = ModuleLoader(self.project_root / "modules")
        self.services = {alias: cls(self.app) for alias, cls in loader.resolve(scene.extracts).items()}
        self._create_objects(scene.objects)
        self._run_scripts(scene.scripts, "start")
        if self.app:
            self.app.run()
        return scene

    def _create_objects(self, objects):
        if not self.app: return
        from panda3d.core import Vec4
        for obj in objects:
            model_path = obj.model
            try:
                node = self.app.loader.load_model(model_path)
            except Exception:
                node = None
            if node is None or node.is_empty():
                node = self.app.loader.load_model("models/box")
            node.reparent_to(self.app.render)
            node.set_pos(*obj.position)
            node.set_hpr(*obj.rotation)
            node.set_scale(*obj.scale)
            node.set_color(Vec4(0.55, 0.72, 0.95, 1))
            self.nodes[obj.name] = node

    def _run_scripts(self, scripts, event):
        for script in scripts:
            for action in script.events.get(event, []):
                self._execute_action(action.name, action.args)

    def _execute_action(self, dotted_name, args):
        if "." not in dotted_name:
            if dotted_name == "log": print("[GS3]", *args); return
            raise ValueError(f"Unknown function '{dotted_name}'. Service calls use Alias.function().")
        alias, method = dotted_name.split(".", 1)
        if alias not in self.services: raise KeyError(f"Module alias '{alias}' is not imported.")
        target = getattr(self.services[alias], method, None)
        if not callable(target): raise AttributeError(f"Unknown service function: {dotted_name}")
        target(*args)
