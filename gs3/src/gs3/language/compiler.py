from . import ast
from .errors import GS3TypeError
SUPPORTED={"float":(int,float),"int":(int,),"string":(str,),"bool":(bool,)}
class Compiler:
    def compile(self, nodes):
        symbols={}; out=[]
        for n in nodes:
            if isinstance(n,ast.VarDecl):
                value=self.eval_expr(n.value,symbols)
                if n.type_name not in SUPPORTED or not isinstance(value,SUPPORTED[n.type_name]) or (n.type_name=="int" and isinstance(value,bool)):
                    raise GS3TypeError(f"Variable {n.name!r} expects {n.type_name}, got {type(value).__name__}")
                symbols[n.name]=n.type_name; out.append(n)
            elif isinstance(n,ast.Import): out.append(n)
            elif isinstance(n,(ast.ObjectDecl,ast.ScriptDecl,ast.Call)): out.append(n)
            else: raise GS3TypeError(f"Unsupported statement: {n!r}")
        return out
    def eval_expr(self,e,env):
        if isinstance(e,ast.Literal): return e.value
        if isinstance(e,ast.Variable): raise GS3TypeError(f"Compile-time value for {e.name!r} is not available")
        if isinstance(e,ast.Binary):
            a=self.eval_expr(e.left,env); b=self.eval_expr(e.right,env)
            return {"+":lambda:a+b,"-":lambda:a-b,"*":lambda:a*b,"/":lambda:a/b,"%":lambda:a%b,"==":lambda:a==b,"!=":lambda:a!=b,"<":lambda:a<b,">":lambda:a>b,"<=":lambda:a<=b,">=":lambda:a>=b}[e.op]()
        raise GS3TypeError("Invalid expression")