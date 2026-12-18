from pathlib import Path
from .services import SERVICE_REGISTRY

class ModuleLoadError(Exception):
    pass

class ModuleLoader:
    def __init__(self, modules_dir):
        self.modules_dir = Path(modules_dir)

    def resolve(self, extracts):
        loaded = {}
        for item in extracts:
            path = self.modules_dir / f"{item.module}.gs3"
            if not path.is_file():
                raise ModuleLoadError(
                    f"Module '{item.module}' was not found. Expected: {path}"
                )
            if item.module not in SERVICE_REGISTRY:
                raise ModuleLoadError(
                    f"Module '{item.module}' has no registered runtime service."
                )
            loaded[item.alias] = SERVICE_REGISTRY[item.module]
        return loaded
