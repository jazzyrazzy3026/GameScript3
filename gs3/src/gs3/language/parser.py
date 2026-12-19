from pathlib import Path
from lark import Lark, Transformer, v_args
from . import ast
from .errors import GS3SyntaxError
_GRAMMAR=Path(__file__).with_name("grammar.lark").read_text(encoding="utf-8")
_parser=Lark(_GRAMMAR, parser="lalr", start="start")
@v_args(inline=True)
class BuildAST(Transformer):
    def start(self,*items): return list(items)
    def import_stmt(self,name,*alias): return ast.Import(str(name),str(alias[0]) if alias else None)
    def number(self,t): return ast.Literal(float(t) if "." in str(t) else int(t))
    def string(self,t): return ast.Literal(bytes(str(t)[1:-1],"utf-8").decode("unicode_escape"))
    def true(self): return ast.Literal(True)
    def false(self): return ast.Literal(False)
    def variable(self,n): return ast.Variable(str(n))
    def arguments(self,*xs): return list(xs)
    def call(self,n,args=None): return ast.Call(str(n), args or [])
    def var_decl(self,t,n,v): return ast.VarDecl(str(t),str(n),v)
    def model_stmt(self,s): return ("model",s.value)
    def position_stmt(self,*v): return ("position",tuple(v))
    def object_decl(self,n,*members):
        d=dict(members); return ast.ObjectDecl(str(n),d.get("model"),tuple(x.value if isinstance(x,ast.Literal) else x for x in d.get("position",(0,0,0))))
    def lifecycle(self,n,*body): return (str(n),list(body))
    def script_decl(self,obj,n,*life): return ast.ScriptDecl(str(obj),str(n),dict(life))
    def expr_stmt(self,x): return x
    def sum(self,a,*rest): return self._fold(a,rest)
    def term(self,a,*rest): return self._fold(a,rest)
    def comparison(self,a,*rest): return self._fold(a,rest)
    def _fold(self,a,rest):
        for op,b in zip(rest[::2],rest[1::2]): a=ast.Binary(a,str(op),b)
        return a
def parse(source:str):
    try: return BuildAST().transform(_parser.parse(source))
    except Exception as e: raise GS3SyntaxError(str(e)) from e
def parse_file(path): return parse(Path(path).read_text(encoding="utf-8"))