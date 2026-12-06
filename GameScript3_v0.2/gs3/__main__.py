import argparse
from pathlib import Path
from .compiler import compile_source
from .runtime import GS3App

def main():
    parser = argparse.ArgumentParser(description="GameScript3 v0.2")
    parser.add_argument("file", help="Path to a .gs3 file")
    args = parser.parse_args()
    path = Path(args.file)
    if path.suffix.lower() != ".gs3": parser.error("Source files must end in .gs3")
    if not path.is_file(): parser.error(f"File not found: {path}")
    try:
        scene = compile_source(path.read_text(encoding="utf-8"))
        print(f"GS3 v0.2: {len(scene.objects)} objects, {len(scene.scripts)} scripts")
        GS3App(scene).run()
    except Exception as exc:
        raise SystemExit(f"GS3 error: {exc}") from exc

if __name__ == "__main__":
    main()
