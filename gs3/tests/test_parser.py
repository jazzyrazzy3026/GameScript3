from gs3.language import parse
from gs3.language.ast import Import,VarDecl,ObjectDecl,ScriptDecl
def test_parse_language_features():
 n=parse('extract ShaderService alias Shaders\nvars float speed = 5.0\nobject Player { model "models/player" position (0,0,0) }\nPlayer.Script Move { start { log("hi") } update {} }')
 assert isinstance(n[0],Import) and n[0].alias=='Shaders'
 assert isinstance(n[1],VarDecl) and n[1].name=='speed'
 assert isinstance(n[2],ObjectDecl) and n[2].position==(0,0,0)
 assert isinstance(n[3],ScriptDecl) and 'start' in n[3].lifecycle
def test_comments(): assert len(parse('# comment\nlog("ok")'))==1