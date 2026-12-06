import argparse
from pathlib import Path
from .compiler import compile_source
from .runtime import GS3App

def main():
    parser = argparse.ArgumentParser(description="GameScript3 prototype runner")
    parser.add_argument("file", help="Path to a .gs3 source file")
    args = parser.parse_args()

    path = Path(args.file)
    if path.suffix.lower() != ".gs3":
        parser.error("GameScript3 source files must use the .gs3 extension")

    try:
        scene = compile_source(path.read_text(encoding="utf-8"))
        print(f"GS3: loaded {len(scene.objects)} object(s), {len(scene.cameras)} camera(s)")
        app = GS3App(scene)
        app.run()
    except Exception as exc:
        raise SystemExit(f"GS3 error: {exc}") from exc

if __name__ == "__main__":
    main()
