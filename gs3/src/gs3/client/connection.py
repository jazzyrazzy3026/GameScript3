import os, urllib.request, json
class APIClient:
    def __init__(self,base_url=None,token=None): self.base_url=(base_url or os.getenv("GS3_API_URL","http://127.0.0.1:8080")).rstrip("/"); self.token=token or os.getenv("GS3_TOKEN")
    def request(self,path,method="GET",data=None):
        body=None if data is None else json.dumps(data).encode(); headers={"Content-Type":"application/json"}
        if self.token: headers["Authorization"]="Bearer "+self.token
        req=urllib.request.Request(self.base_url+path,data=body,headers=headers,method=method)
        with urllib.request.urlopen(req,timeout=20) as r:return json.loads(r.read() or b"{}")