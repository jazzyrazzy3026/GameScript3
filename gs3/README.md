# GameScript3 v0.5.0

A fresh GameScript3 language/runtime foundation with a scalable graphics target and a flat `modules/` directory.

## Requirements

- Python 3.10+
- macOS, Windows, or Linux
- Panda3D and Lark (installed from `requirements.txt`)

## Install

```bash
python -m pip install -r requirements.txt
```

## Run the graphics demo

From the project root:

```bash
python -m gs3 examples/graphics_demo.gs3
```

Check parsing and imports without opening a window:

```bash
python -m gs3 examples/graphics_demo.gs3 --check
```

## GameScript3 syntax in v0.5.0

### Import modules

```gs3
extract GraphicsService
extract ShaderService alias Shaders
```

`extract` imports a module from the project's `modules/` directory. `alias` gives the imported module a local name.

### Variables

```gs3
vars int playerHealth = 100
vars float shipSpeed = 0.0
vars string shipName = "Explorer"
vars bool enginesEnabled = true
```

### Objects and components

```gs3
object Ship {
    model = "models/box"
    transform {
        position = (0, 0, 0)
        rotation = (0, 0, 0)
        scale = (1, 1, 1)
    }
    add Rigidbody
}
```

### Scripts

```gs3
script Setup {
    start {
        log("Systems online")
        Graphics.set_quality("balanced")
    }
}
```

## Current implementation status

Working foundations:
- Lark-based parser/compiler for imports, aliases, typed/untyped variable declarations, objects, transforms, components and script event blocks.
- Flat module directory and module existence checking.
- Runtime service registry.
- Functional starter settings and state APIs for GraphicsService, ShaderService registration, MaterialService data, LightingService data, ShadowService settings and RenderService background color.
- Panda3D window, basic lighting and object display.
- `--check` parser mode.

Not implemented yet:
- Actual GPU shader compilation/assignment and shader files.
- Full PBR material rendering.
- Production HDR, bloom, ambient occlusion, SSR, volumetrics and advanced shadows.
- Planet terrain, cloud and water renderers.
- Input callbacks, update-loop script execution, physics integration and multiplayer.
- Many listed service modules are reserved placeholders until their systems are implemented.

The demo's `Shaders.load()` registers a shader resource name; it does not claim to compile a real GPU shader yet.

## Scalable graphics target

The initial presets are configuration foundations:
- `low`: reduced render scale, shadows and AA disabled.
- `balanced`: standard render scale and shadows.
- `high`: standard render scale with shadows and AA.
- `ultra`: increased render scale with shadows and AA.

The initial settings are stored by GraphicsService. Only settings explicitly wired to Panda3D's current backend affect rendering in this release.

## Project layout

```text
GameScript3/
├── gs3/
├── modules/          # All engine services and systems, kept flat
├── assets/
├── examples/
├── docs/
├── requirements.txt
└── README.md
```

## Version

GameScript3 v0.5.0 - initial rebuild.
