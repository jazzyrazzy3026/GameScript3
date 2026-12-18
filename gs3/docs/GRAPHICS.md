# Graphics Services

All modules are stored directly in `modules/`, as requested.

## Main implemented services

- GraphicsService: quality preset state, resolution, VSync, render scale, frame limit and feature toggles.
- ShaderService: shader resource registration, reload request, unload and status queries. GPU compilation is not implemented yet.
- MaterialService: material property data storage.
- LightingService: directional-light configuration data.
- ShadowService: shadow configuration data.
- RenderService: Panda3D background color.

## Reserved modules

Other service files are importable placeholders. Their feature APIs will be implemented in later versions.
