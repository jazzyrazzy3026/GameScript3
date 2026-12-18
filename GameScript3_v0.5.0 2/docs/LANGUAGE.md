# GameScript3 v0.5.0 Language Notes

## Module imports

```gs3
extract ShaderService
extract ShaderService alias Shaders
```

Module names map to `modules/ShaderService.gs3`. The alias is the name used for service calls.

## Variables

```gs3
vars int count = 3
vars float speed = 12.5
vars string label = "Ship"
vars bool active = true
vars health = 100
```

The current compiler parses and stores variable declarations. General variable interpolation and mutation inside scripts are future language work.

## Script events

Supported event names in the grammar:
- `start`
- `update`
- `fixed_update`
- `destroy`

In v0.5.0, `start` actions are executed by the runtime. Other event blocks parse and are reserved for the next runtime iteration.

## Calls

Calls inside script blocks may be:
- `log("message")`
- `Alias.method("text", 123, true)`

Arguments currently support strings, numbers, booleans, null and bare names.
