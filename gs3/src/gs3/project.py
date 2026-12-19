from pathlib import Path
TEMPLATE='''extract GraphicsService alias Graphics
vars string projectName = "{name}"
log("Welcome to {name}")
'''
def create(name,directory=None):
 p=Path(directory or name);p.mkdir(parents=True,exist_ok=True);(p/"main.gs3").write_text(TEMPLATE.format(name=name),encoding="utf-8");return p