"""Installation helpers; package installation is delegated to pip/build."""
def environment_info():
 import sys
 return {"python":sys.version,"executable":sys.executable}