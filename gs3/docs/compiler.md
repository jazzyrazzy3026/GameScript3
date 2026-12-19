# Compiler

Pipeline: Lark lexer/parser → AST transformer → semantic/type validation → compiler output AST → runtime. Optimizer exposes a pass registry. A native machine-code backend is not part of v1.0.0.
