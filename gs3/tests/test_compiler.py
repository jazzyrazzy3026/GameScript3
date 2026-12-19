import pytest
from gs3.language import parse,Compiler
from gs3.language.errors import GS3TypeError
def test_compile_valid(): assert len(Compiler().compile(parse('vars int hp = 10')))==1
def test_type_error():
 with pytest.raises(GS3TypeError):Compiler().compile(parse('vars int hp = "bad"'))