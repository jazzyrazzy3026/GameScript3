from .parser import _parser
def tokens(source: str):
    """Return Lark tokens for diagnostics and tooling."""
    return list(_parser.lex(source))