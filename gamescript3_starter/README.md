# GameScript3 (GS3) Starter

A first prototype of a hybrid-syntax game scripting language.

## Current architecture

- `.gs3` is the source language.
- The first runtime backend is Panda3D on desktop.
- The parser builds a small scene description from GS3 source.
- The runtime creates Panda3D objects and applies transforms.
- A browser backend is planned as a separate target. Panda3D itself is not a browser runtime, so Web export will use a WebGL backend (for example, Three.js) rather than pretending the same Panda3D executable runs in a browser.

## Requirements

- Python 3.10+
- Panda3D
- Lark

Install:

```bash
python -m pip install -r requirements.txt
```

Run the example:

```bash
python -m gs3 examples/first_scene.gs3
```

## First prototype support

- `object Name { ... }`
- `model = "path/to/model.glb"`
- `transform { position = (x, y, z), rotation = (x, y, z), scale = (x, y, z) }`
- `camera Name { position = (...), look_at = ObjectName, fov = number }`

The initial runtime uses Panda3D's built-in models when no model is specified, so the example works without external assets.

## Example

```gs3
object Player {
    transform {
        position = (0, 0, 1)
        rotation = (0, 0, 0)
        scale = (1, 1, 1)
    }
}

camera MainCamera {
    position = (0, -12, 5)
    look_at = Player
    fov = 70
}
```

## Roadmap

1. Parser and scene objects (this starter)
2. Components, scripts, input, and update loop
3. Physics and collision components
4. Asset pipeline and editor
5. WebGL backend and browser export
6. Desktop game packaging

GS3 is a prototype language, not yet a Unity replacement. The syntax and APIs can evolve as the runtime grows.
