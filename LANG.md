# GameScript3 Language Specification
**File:** `lang.md`  
**Language:** GameScript3 (GS3)  
**Version:** 1.0.0  
**File Extension:** `.gs3`

---

# 1. Introduction

GameScript3 is a custom programming language designed for game development and engine programming.

GS3 has its own syntax, keywords, grammar, parser, compiler, and runtime.

It is not Python with a different file extension. Python is used to implement the initial language infrastructure, but `.gs3` files must be parsed and executed according to GameScript3's own grammar.

GameScript3 is designed to support:

- 3D game development.
- Objects and scenes.
- Scripts and lifecycle events.
- Variables and data types.
- Engine services.
- Physics and rendering.
- Graphics and audio.
- Procedural generation.
- Networking and multiplayer.
- Website and server integration.

The language must be extensible so new keywords, types, and engine features can be introduced in later versions.

# 2. Basic Syntax Rules

GameScript3 uses:

- Curly braces `{ }` to define blocks.
- Parentheses `( )` for function arguments and coordinate values.
- Double quotation marks for strings.
- Named keywords for language operations.
- Indentation for readability.
- `.gs3` as its source file extension.

Example:

```gs3
object Player {
    position (0, 0, 0)
}
```

Whitespace and indentation should improve readability but must not change the meaning of valid code.

The parser must report invalid syntax with useful line and column information.

# 3. Language Keywords

## 3.1 `extract`

Imports a service or module into the current script.

Syntax:

```gs3
extract ServiceName
```

Example:

```gs3
extract PhysicsService
extract GraphicsService
extract AudioService
```

Imported services become available to the script.

The import system must:
- Find registered services.
- Load the requested module.
- Validate that the module exists.
- Report missing modules.
- Prevent duplicate initialization where appropriate.

## 3.2 `alias`

Assigns a custom name to an imported module.

Syntax:

```gs3
extract ServiceName alias CustomName
```

Example:

```gs3
extract ShaderService alias Shaders
extract GraphicsService alias Graphics
extract NetworkingService alias Network
```

The alias becomes the name used to access the imported service.

Example:

```gs3
extract GraphicsService alias Graphics

Graphics.set_quality("high")
```

Aliases must not change the original service identity.

## 3.3 `vars`

Declares variables.

Syntax:

```gs3
vars type variableName = value
```

Examples:

```gs3
vars int health = 100
vars float speed = 5.0
vars string playerName = "Player"
vars bool isAlive = true
```

Variables must have:
- A declared type.
- A name.
- An initial value when required.
- A defined scope.
- Type validation.

The initial type system should support:

| Type | Purpose | Example |
|---|---|---|
| `int` | Whole numbers | `100` |
| `float` | Decimal numbers | `5.5` |
| `string` | Text | `"Hello"` |
| `bool` | True or false | `true` |
| `vec2` | Two-dimensional vector | `(1, 2)` |
| `vec3` | Three-dimensional vector | `(1, 2, 3)` |
| `vec4` | Four-dimensional vector | `(1, 2, 3, 4)` |

Additional types may be added in future versions.

Example:

```gs3
vars float speed = 5.0
vars int health = 100

vars vec3 spawnPosition = (0, 5, 0)
```

## 3.4 `object`

Creates an engine object.

Syntax:

```gs3
object ObjectName {
    properties
}
```

Example:

```gs3
object Player {
    model "models/player"
    position (0, 0, 0)
}
```

An object represents an entity managed by the engine.

Objects may contain:
- A model.
- A position.
- A rotation.
- A scale.
- Components.
- Attached scripts.
- Engine properties.

Objects must be registered with the runtime and scene system.

## 3.5 `model`

Assigns a model to an object.

Example:

```gs3
object Player {
    model "models/player"
}
```

The model reference is resolved through ModelService.

Model loading should support the engine's supported model formats.

Missing models must generate clear errors.

## 3.6 `position`

Defines an object's position in three-dimensional space.

Example:

```gs3
object Player {
    position (0, 5, 0)
}
```

Coordinates represent:

- X: Horizontal axis.
- Y: Vertical or depth axis according to the engine's documented coordinate convention.
- Z: Remaining spatial axis.

The engine must use one consistent coordinate convention throughout the runtime, physics, camera, and rendering systems.

Positions use vector data.

## 3.7 `Script`

Attaches a script to an object.

Syntax:

```gs3
ObjectName.Script ScriptName {
    lifecycle_blocks
}
```

Example:

```gs3
Player.Script Movement {
    start {
        log("Movement initialized")
    }

    update {
        log("Updating movement")
    }
}
```

A script is associated with its parent object.

The runtime must be able to:
- Register the script.
- Initialize it.
- Execute lifecycle events.
- Access its parent object.
- Maintain its variables.
- Stop it when destroyed.

# 4. Lifecycle Keywords

Lifecycle blocks define when code executes.

## 4.1 `start`

Runs once when the script begins.

Example:

```gs3
Player.Script Movement {
    start {
        log("Player initialized")
    }
}
```

Typical uses:
- Initialization.
- Setting initial values.
- Connecting components.
- Loading required resources.

## 4.2 `update`

Runs during the regular engine update loop.

Example:

```gs3
Player.Script Movement {
    update {
        log("Player updating")
    }
}
```

Typical uses:
- Input processing.
- Movement logic.
- Animation updates.
- Regular game behavior.

The engine controls update frequency.

## 4.3 `fixed_update`

Runs on a fixed simulation timestep.

Example:

```gs3
Player.Script Physics {
    fixed_update {
        log("Physics tick")
    }
}
```

Typical uses:
- Physics operations.
- Fixed-step simulation.
- Physics-related calculations.

It must be scheduled separately from regular updates.

## 4.4 `destroy`

Runs when the script or its associated object is being destroyed.

Example:

```gs3
Player.Script Cleanup {
    destroy {
        log("Player removed")
    }
}
```

Typical uses:
- Cleanup.
- Releasing resources.
- Removing event connections.
- Finalizing script state.

# 5. `log`

Outputs a message through the GameScript3 logging system.

Example:

```gs3
log("Hello GameScript3")
```

Logging should support:
- Strings.
- Variable values.
- Debug information.
- Warnings.
- Errors.

The logging system should identify the source script and line when possible.

# 6. Expressions and Operators

GameScript3 should support standard programming expressions.

Arithmetic:

```gs3
vars int a = 10
vars int b = 5
```

Supported arithmetic operators:

| Operator | Meaning |
|---|---|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division |
| `%` | Modulo |

Comparison operators:

| Operator | Meaning |
|---|---|
| `==` | Equal |
| `!=` | Not equal |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal |
| `<=` | Less than or equal |

Boolean operators:

| Operator | Meaning |
|---|---|
| `and` | Logical AND |
| `or` | Logical OR |
| `not` | Logical NOT |

Expressions must follow defined precedence rules.

# 7. Functions

GameScript3 should support user-defined functions.

Proposed syntax:

```gs3
function calculateDamage(int baseDamage, float multiplier) {
    return baseDamage * multiplier
}
```

Function requirements:
- Named functions.
- Parameters.
- Return values.
- Local variables.
- Type checking.
- Function calls.
- Error handling.

The exact grammar must be implemented consistently and documented.

# 8. Conditional Statements

GameScript3 should support conditional execution.

Proposed syntax:

```gs3
if health > 0 {
    log("Player is alive")
}
```

With an alternative:

```gs3
if health > 0 {
    log("Alive")
} else {
    log("Inactive")
}
```

Conditional expressions must evaluate to boolean values.

# 9. Loops

GameScript3 should support repeated execution.

Proposed loop forms:

```gs3
while health > 0 {
    log("Player active")
}
```

A counted loop may use:

```gs3
for int i = 0; i < 10; i = i + 1 {
    log(i)
}
```

The parser and runtime must implement loop control and prevent invalid execution.

# 10. Service Import System

GameScript3 uses services to provide engine functionality.

Services are imported with `extract`.

Example:

```gs3
extract PhysicsService
extract MeshService
extract AnimationService
extract ShaderService
extract GraphicsService
```

Services must be registered with the engine's service manager.

## Official v1.0.0 service names

1. PhysicsService
2. MeshService
3. AnimationService
4. WebService
5. ShaderService
6. ColorService
7. EnvironmentService
8. NoiseService
9. ModelService
10. ParticleService
11. RenderService
12. LightingService
13. ShadowService
14. ServerService
15. GraphicsService
16. AudioService
17. TerrainRenderService
18. TextureService
19. NetworkingService

Service names are case-sensitive and must retain their official spelling.

## Service responsibilities

- PhysicsService: Physics simulation and collisions.
- MeshService: Mesh generation and manipulation.
- AnimationService: Object and character animation.
- WebService: Websites, web requests, and hosting integration.
- ShaderService: Shader management.
- ColorService: Color operations and gradients.
- EnvironmentService: Sky, atmosphere, fog, and environment.
- NoiseService: Procedural noise generation.
- ModelService: Model loading and management.
- ParticleService: Particle systems.
- RenderService: Rendering operations.
- LightingService: Lighting and illumination.
- ShadowService: Shadow systems.
- ServerService: GS3 server identities, domains, and storage.
- GraphicsService: Graphics configuration and coordination.
- AudioService: Music, sound, and audio management.
- TerrainRenderService: Terrain rendering and LOD.
- TextureService: Texture loading and application.
- NetworkingService: Multiplayer and network replication.

# 11. Service Access

Imported services should expose documented functions.

Example:

```gs3
extract GraphicsService alias Graphics

Graphics.set_quality("high")
```

Another example:

```gs3
extract AudioService alias Audio

Audio.play_sound("sounds/jump.ogg")
```

These examples define intended API style. The actual service API must be implemented and documented.

Do not create imaginary functions that are not implemented.

# 12. Object and Script Example

A complete example combining several language features:

```gs3
extract PhysicsService
extract GraphicsService alias Graphics
extract AudioService alias Audio

vars float movementSpeed = 5.0
vars int health = 100
vars bool isAlive = true

object Player {
    model "models/player"
    position (0, 0, 0)
}

Player.Script PlayerController {
    start {
        log("Player controller initialized")
    }

    update {
        if health > 0 {
            log("Player is active")
        }
    }

    fixed_update {
        log("Physics update")
    }

    destroy {
        log("Player controller destroyed")
    }
}
```

This example demonstrates:
- Service imports.
- Aliases.
- Variables.
- Objects.
- Models.
- Positions.
- Scripts.
- Lifecycle events.
- Conditional execution.
- Logging.

# 13. Engine and Language Separation

GameScript3 must separate the language implementation from the game engine.

The language system handles:
- Lexing.
- Parsing.
- AST generation.
- Type checking.
- Compilation.
- Diagnostics.
- Runtime execution.

The engine handles:
- Scenes.
- Objects.
- Rendering.
- Physics.
- Audio.
- Graphics.
- Animation.
- Resources.

Services provide engine functionality to scripts.

A valid `.gs3` script should be parseable and checkable without opening a 3D game window.

# 14. Error Handling

The language must provide useful errors.

Examples:
- Unknown keyword.
- Missing closing brace.
- Invalid variable type.
- Undefined variable.
- Missing imported service.
- Invalid function arguments.
- Invalid object property.
- Invalid expression.
- Runtime exception.

Error messages should include:
- File name.
- Line number.
- Column number.
- Error category.
- Helpful explanation.

Example:

```text
GameScript3 Error:
File: main.gs3
Line: 4
Column: 10
Category: Undefined Variable
Message: Variable 'playerSpeed' has not been declared.
```

# 15. Compiler and Runtime

The compiler must transform valid GameScript3 source into an executable representation.

The runtime must:
- Load compiled scripts.
- Manage script instances.
- Execute lifecycle events.
- Resolve imported services.
- Manage variables.
- Interact with engine objects.
- Handle runtime errors.

Keep the compiler modular so future optimizers and alternative execution backends can be added.

# 16. Language Development Rules

The following rules are important.

1. `.gs3` is its own programming language.
2. Do not treat `.gs3` files as Python files.
3. Do not replace GS3 keywords with Python keywords.
4. `extract` is the official import keyword.
5. `alias` is the official import-alias keyword.
6. `vars` is the official variable declaration keyword.
7. `object` declares engine objects.
8. `Script` attaches scripts to objects.
9. `start`, `update`, `fixed_update`, and `destroy` are lifecycle blocks.
10. `log` is the official logging operation.
11. Service names must preserve their exact spelling.
12. Language grammar must be stored in the project.
13. The parser and runtime must implement the documented syntax.
14. Examples must be valid GS3 source code.
15. Do not document unfinished features as fully functional.

# 17. Future Compatibility

GameScript3 v1.0.0 is the initial language foundation.

Keep the language extensible for:
- Additional keywords.
- New data types.
- New operators.
- New services.
- Additional compiler backends.
- Parallel execution.
- Server Parallels.
- Server Meshing.

Server Parallels are planned for v1.1.0.

Server Meshing is planned for v1.2.0.

These are server infrastructure roadmap items, not new language keywords in v1.0.0.

# 18. Final Requirement

This document is the authoritative language understanding specification for GameScript3 v1.0.0.

The implementation must follow this document.

If the implementation differs from the document, update the implementation rather than silently changing the language syntax.

Any proposed syntax additions must be documented separately and must not break existing valid `.gs3` scripts.
