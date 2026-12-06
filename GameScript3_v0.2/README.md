# GameScript3 v0.2

An experimental hybrid-syntax game scripting language with a Panda3D desktop
runtime. v0.2 adds component declarations, script attachment, `start` and
`update` lifecycle blocks, and a per-frame update loop.

## Install

```bash
python3 -m pip install -r requirements.txt
```

## Run the demo

```bash
python3 -m gs3 examples/component_demo.gs3
```

## Example

```gs3
script Spin {
    start { log("Started!") }
    update { rotate(0, 90, 0) }
}

object Cube {
    add Transform
    add BoxCollider
    script Spin
}

camera MainCamera {
    position = (0, -10, 4)
    look_at = Cube
    fov = 70
}
```

## v0.2 scope

- Component declarations: Transform, Rigidbody, BoxCollider, SphereCollider.
- Script attachment to scene objects.
- `start` and per-frame `update` blocks.
- Actions: rotate, move, set_position, set_scale, log.
- Delta-time scaling for movement and rotation.

**Important:** Rigidbody and collider are declarations/metadata only in v0.2.
Actual physics and collision response are not implemented yet.

## Roadmap

- v0.3: input, variables, conditions, and physics.
- v0.5: visual editor.
- v1.0: stable language release.

The browser target will use a separate WebGL backend. Panda3D is the initial
desktop runtime and is not itself a browser runtime.
