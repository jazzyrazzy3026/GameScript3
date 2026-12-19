from pathlib import Path
import json
CONFIG=Path.home()/".config"/"gs3"/"client.json"
def save_token(token): CONFIG.parent.mkdir(parents=True,exist_ok=True); CONFIG.write_text(json.dumps({"token":token}),encoding="utf-8"); CONFIG.chmod(0o600)
def load_token():
    try:return json.loads(CONFIG.read_text()).get("token")
    except (OSError,ValueError):return None