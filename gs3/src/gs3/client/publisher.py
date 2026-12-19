from pathlib import Path
from .connection import APIClient
class Publisher:
    def __init__(self,client=None):self.client=client or APIClient()
    def publish(self,folder):
        p=Path(folder)
        if not p.is_dir():raise ValueError(f"Not a project directory: {p}")
        files=[]
        for f in p.rglob("*"):
            if f.is_file():files.append({"path":str(f.relative_to(p)),"size":f.stat().st_size})
        return self.client.request("/v1/projects/publish","POST",{"files":files})