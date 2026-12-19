"""Optional native extension bridge. Pure-Python fallbacks remain available."""
def capabilities(): return {"native": False, "reason": "No native extension is bundled in v1.0.0"}