# GameScript3 v0.2 language reference

## Components

```gs3
object Crate {
    add Transform
    add Rigidbody
    add BoxCollider
}
```

`Transform` is represented by the scene node. In v0.2, Rigidbody and collider
components are registered metadata only. Physics simulation and collision
response are planned for a later version.

## Scripts

```gs3
script Spin {
    start {
        log("Started!")
    }
    update {
        rotate(0, 45, 0)
    }
}

object Cube {
    script Spin
}
```

`start` runs once per object/script attachment. `update` runs every frame.

## Actions

- `rotate(yaw, pitch, roll)`: degrees per second.
- `move(x, y, z)`: world-axis units per second.
- `set_position(x, y, z)`: set position immediately.
- `set_scale(x, y, z)`: set scale immediately.
- `log("text")`: print to terminal.

`rotate` and `move` automatically use frame delta time.

## Camera

```gs3
camera MainCamera {
    position = (0, -10, 4)
    look_at = Cube
    fov = 70
}
```
