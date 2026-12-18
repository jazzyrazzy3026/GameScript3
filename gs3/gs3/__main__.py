import argparse
from pathlib import Path
from .compiler import compile_source
from .runtime import GameRuntime

def main():
    parser = argparse.ArgumentParser(prog="gs3", description="GameScript3 v0.5.0")
    parser.add_argument("file", help="Path to a .gs3 project file")
    parser.add_argument("--check", action="store_true", help="Parse and validate without opening a window")
    parser.add_argument("--headless", action="store_true", help="Run without a graphics window")
    args = parser.parse_args()
    path = Path(args.file)
    scene = compile_source(path.read_text(encoding="utf-8"))
    print(f"GS3 v0.5.0: {len(scene.objects)} objects, {len(scene.scripts)} scripts, {len(scene.extracts)} imports")
    if args.check: return
    GameRuntime(Path.cwd(), headless=args.headless).run(path)

if __name__ == "__main__":
    main()
