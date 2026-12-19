from gs3.cli import main
def test_help(capsys):
 assert main([])==0; assert 'usage:' in capsys.readouterr().out