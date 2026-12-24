"""Regenerate native Scratch practice fixtures, keeping the DSL sources editable."""
from pathlib import Path
from practice import build
import json
from shutil import copyfile
root=Path(__file__).resolve().parents[1]
copyfile(root/'story/observation-guide.html',root/'docs/observation-guide.html')
copyfile(root/'story/observation-open.png',root/'docs/observation-open.png')
for ident in ('binary-search','bubble-sort'):
    copyfile(root/f'story/lessons/figures/{ident}.svg',root/f'docs/observation-{ident}.svg')
course=json.loads((root/'story/course.json').read_text())
for lesson in course['lessons']:
    ident=lesson['id']
    if ident not in {'binary-search','bubble-sort'}:
        build(ident).write(root/'docs/talk-lessons'/f'{ident}.sb3')

from theory import examples
(root/'docs/theory.html').write_bytes((root/'story/theory.html').read_bytes())
examples(root/'docs/theory/examples.sb3')
