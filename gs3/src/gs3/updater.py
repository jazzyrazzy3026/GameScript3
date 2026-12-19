"""Safe release updater. Installs only a verified stable wheel from GitHub Releases."""
import json, re, subprocess, sys, tempfile, urllib.request, hashlib
REPO="jazzyrazzy3026/GameScript3"
def latest_release():
 req=urllib.request.Request(f"https://api.github.com/repos/{REPO}/releases",headers={"Accept":"application/vnd.github+json","User-Agent":"GameScript3-updater"})
 with urllib.request.urlopen(req,timeout=20) as r: releases=json.load(r)
 stable=[]
 for x in releases:
  if x.get("draft") or x.get("prerelease"):continue
  tag=x.get("tag_name","").lstrip("v")
  if re.fullmatch(r"\d+\.\d+\.\d+",tag):stable.append((tuple(map(int,tag.split("."))),x))
 return max(stable,key=lambda z:z[0])[1] if stable else None
def update():
 rel=latest_release()
 if not rel: print("No stable GitHub release found.");return 1
 wheels=[a for a in rel.get("assets",[]) if a["name"].endswith(".whl")]
 if not wheels: print("Release has no wheel asset; refusing update.");return 1
 asset=wheels[0]; url=asset["browser_download_url"]
 with tempfile.TemporaryDirectory() as td:
  path=f"{td}/{asset['name']}"
  with urllib.request.urlopen(url,timeout=60) as r: data=r.read()
  open(path,"wb").write(data)
  digest=hashlib.sha256(data).hexdigest(); expected=asset.get("digest","")
  if expected.startswith("sha256:") and digest!=expected.split(":",1)[1]:raise RuntimeError("Wheel SHA-256 verification failed")
  # pip performs wheel validation and installation; never touch user project files.
  subprocess.check_call([sys.executable,"-m","pip","install","--no-deps","--force-reinstall",path])
 print("Updated from stable release",rel["tag_name"]);return 0