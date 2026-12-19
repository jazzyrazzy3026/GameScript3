import argparse, getpass, json, sys
from .connection import APIClient
from .authentication import save_token, load_token
from .publisher import Publisher
from .project_sync import ProjectSync
def main(argv=None):
 p=argparse.ArgumentParser(prog="gs3-client"); sub=p.add_subparsers(dest="cmd",required=True)
 sub.add_parser("login"); sub.add_parser("server"); sub.add_parser("publish"); u=sub.add_parser("upload");u.add_argument("path",nargs="?",default=".")
 a=p.parse_args(argv); client=APIClient(token=load_token())
 try:
  if a.cmd=="login":
   token=getpass.getpass("API token: ");save_token(token);print("Token saved.")
  elif a.cmd=="server":print(json.dumps(ProjectSync(client).server(),indent=2))
  else:print(json.dumps(Publisher(client).publish(getattr(a,"path",".")),indent=2))
  return 0
 except Exception as e:print(f"gs3-client: {e}",file=sys.stderr);return 1