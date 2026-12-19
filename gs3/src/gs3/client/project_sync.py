from pathlib import Path
from .connection import APIClient
class ProjectSync:
    def __init__(self,client=None):self.client=client or APIClient()
    def server(self):return self.client.request("/v1/server")
    def download(self,project_id,destination):
        data=self.client.request(f"/v1/projects/{project_id}"); p=Path(destination);p.mkdir(parents=True,exist_ok=True);return data