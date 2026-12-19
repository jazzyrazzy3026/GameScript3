from pathlib import Path
CONFIG_DIR=Path.home()/".config"/"gs3"
def user_config_path():return CONFIG_DIR/"config.json"