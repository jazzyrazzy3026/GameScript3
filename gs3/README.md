# GameScript3 v1.0.0

GameScript3 (GS3) is an extensible Python-based language and engine foundation. The language parser and CLI work without Panda3D. Panda3D is an optional runtime rendering dependency. The Rust/Axum backend is a local API foundation; hosted identity, storage, DNS, deployment, and authentication require configured production adapters and infrastructure.

## Install / develop

```bash
python -m pip install .
gs3 --help
gs3 check examples/hello_world.gs3
gs3 run examples/hello_world.gs3
```

Optional engine: `pip install '.[engine]'`. Run tests with `python -m pytest`.

## Language sample

```gs3
extract GraphicsService alias Graphics
vars float speed = 5.0
object Player { model "models/player" position (0, 0, 0) }
Player.Script Movement { start { log("Player initialized") } update { } }
```

## Backend

Run `cd rust && cargo run`. Default bind is `127.0.0.1:8080`. The health endpoint is available at `/health`. Project publishing intentionally reports that persistent authenticated storage is not configured. Do not expose this development server publicly.

## Roadmap boundaries

Server Parallels (v1.1.0) and Server Meshing (v1.2.0) are not implemented in v1.0.0. `IPvPublic` is an application-level identifier, never an IP address or credential.
