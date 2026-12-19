# Language

The Lark grammar is packaged as `gs3/language/grammar.lark`. Supported v1 syntax includes `extract`, `alias`, typed `vars`, `object`, `model`, `position`, `Object.Script`, lifecycle block declarations, `log`, literals, arithmetic, comparisons, and function-call parsing. The initial runtime executes declarations and `log`; script lifecycle bodies are parsed and retained in AST but user-defined statements/functions are not yet interpreted.
