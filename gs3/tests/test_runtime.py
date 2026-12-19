from gs3.language import parse
from gs3.runtime.execution import Runtime
def test_log_and_object():
 logs=[];r=Runtime(logger=logs.append).run(parse('vars int hp = 10\nobject Player { model "p" position (1,2,3) }\nlog("ready")'))
 assert logs==['ready'] and r.objects['Player'].position==(1,2,3)
def test_import_alias():
 r=Runtime().run(parse('extract ShaderService alias Shaders'));assert 'Shaders' in r.aliases