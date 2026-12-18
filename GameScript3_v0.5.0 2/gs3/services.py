"""Built-in GameScript3 services. These are practical starter implementations."""
from dataclasses import dataclass

class BaseService:
    def __init__(self, app=None):
        self.app = app

class GraphicsService(BaseService):
    def __init__(self, app=None):
        super().__init__(app)
        self.settings = {
            "quality": "balanced", "resolution": (1280, 720),
            "vsync": True, "render_scale": 1.0, "frame_limit": 60,
            "hdr": False, "shadows": True, "bloom": False,
            "anti_aliasing": True, "ambient_occlusion": False,
        }
    def set_quality(self, value):
        value = str(value).lower()
        if value not in ("low", "balanced", "high", "ultra"):
            raise ValueError("Quality must be low, balanced, high, or ultra.")
        self.settings["quality"] = value
        presets = {
            "low": (0.70, False, False),
            "balanced": (1.0, True, False),
            "high": (1.0, True, True),
            "ultra": (1.25, True, True),
        }
        scale, shadows, aa = presets[value]
        self.settings.update(render_scale=scale, shadows=shadows, anti_aliasing=aa)
        print(f"[Graphics] Quality set to {value}")
    def set_resolution(self, width, height):
        self.settings["resolution"] = (int(width), int(height))
        print(f"[Graphics] Resolution: {width}x{height}")
    def set_vsync(self, enabled): self.settings["vsync"] = bool(enabled)
    def set_render_scale(self, scale):
        self.settings["render_scale"] = max(0.5, min(2.0, float(scale)))
    def set_frame_limit(self, fps): self.settings["frame_limit"] = max(1, int(fps))
    def enable_hdr(self, enabled): self.settings["hdr"] = bool(enabled)
    def enable_shadows(self, enabled): self.settings["shadows"] = bool(enabled)
    def enable_bloom(self, enabled): self.settings["bloom"] = bool(enabled)
    def enable_anti_aliasing(self, enabled): self.settings["anti_aliasing"] = bool(enabled)
    def enable_ambient_occlusion(self, enabled): self.settings["ambient_occlusion"] = bool(enabled)
    def get_graphics_info(self): return dict(self.settings)

class ShaderService(BaseService):
    def __init__(self, app=None):
        super().__init__(app)
        self.shaders = {}
    def load(self, name):
        # Panda3D shader files are loaded by the rendering backend when assigned.
        self.shaders[str(name)] = {"status": "registered", "path": str(name)}
        print(f"[Shaders] Registered shader: {name}")
    def compile(self, name): return self.load(name)
    def reload(self, name):
        if name not in self.shaders: raise KeyError(f"Shader '{name}' is not loaded.")
        self.shaders[name]["status"] = "reload_requested"
    def unload(self, name): self.shaders.pop(name, None)
    def get_status(self, name):
        return self.shaders.get(name, {}).get("status", "not_loaded")
    def validate(self, name): return name in self.shaders

class MaterialService(BaseService):
    def __init__(self, app=None): super().__init__(app); self.materials = {}
    def create(self, name): self.materials[name] = {"metallic": 0.0, "roughness": 0.8, "color": (1,1,1,1)}
    def set_metallic(self, name, value): self._get(name)["metallic"] = float(value)
    def set_roughness(self, name, value): self._get(name)["roughness"] = float(value)
    def set_color(self, name, r, g, b, a=1.0): self._get(name)["color"] = (r,g,b,a)
    def _get(self, name):
        if name not in self.materials: raise KeyError(f"Material '{name}' does not exist.")
        return self.materials[name]

class LightingService(BaseService):
    def __init__(self, app=None): super().__init__(app); self.lights = {}
    def create_directional(self, name, intensity=1.0):
        self.lights[name] = {"type": "directional", "intensity": float(intensity)}
    def set_intensity(self, name, value): self.lights[name]["intensity"] = float(value)

class ShadowService(BaseService):
    def __init__(self, app=None): super().__init__(app); self.settings = {"enabled": True, "resolution": 2048, "distance": 500.0, "cascades": True}
    def enable(self, value): self.settings["enabled"] = bool(value)
    def set_resolution(self, value): self.settings["resolution"] = int(value)
    def set_distance(self, value): self.settings["distance"] = float(value)
    def enable_cascades(self, value): self.settings["cascades"] = bool(value)

class RenderService(BaseService):
    def __init__(self, app=None): super().__init__(app)
    def set_background(self, r, g, b):
        if self.app: self.app.set_background_color(float(r), float(g), float(b))

class SimpleService(BaseService):
    """Reserved service endpoint; feature-specific implementations arrive in later releases."""
    def __getattr__(self, name):
        raise NotImplementedError(f"{type(self).__name__}.{name} is planned but not implemented yet.")

SERVICE_CLASSES = {
    "GraphicsService": GraphicsService,
    "ShaderService": ShaderService,
    "MaterialService": MaterialService,
    "LightingService": LightingService,
    "ShadowService": ShadowService,
    "RenderService": RenderService,
}
SERVICE_NAMES = [
    "TextureService", "PostProcessingService", "CameraService", "MeshService",
    "EnvironmentService", "GraphicsQualityService", "AtmosphereService",
    "CloudRenderService", "WaterRenderService", "TerrainRenderService",
    "PlanetRenderService", "PhysicsService", "InputService", "AudioService",
    "AnimationService", "NetworkingService", "InventoryService", "FlightService",
    "ShipService", "CharacterService", "WeaponService", "MissionService",
    "EconomyService", "MiningService", "NavigationService", "SaveService",
]
SERVICE_REGISTRY = {name: SERVICE_CLASSES.get(name, SimpleService) for name in
    ["GraphicsService", "ShaderService", "MaterialService", "LightingService", "ShadowService", "RenderService"] + SERVICE_NAMES}
