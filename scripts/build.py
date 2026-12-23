"""Regenerate native Scratch practice fixtures, keeping the DSL sources editable."""
from pathlib import Path
from practice import build
import json
root=Path(__file__).resolve().parents[1]
course=json.loads((root/'story/course.json').read_text())
for lesson in course['lessons']:
    ident=lesson['id']
    if ident not in {'binary-search','bubble-sort'}:
        build(ident).write(root/'docs/talk-lessons'/f'{ident}.sb3')

from theory import examples
(root/'docs/theory.html').write_bytes((root/'story/theory.html').read_bytes())
examples(root/'docs/theory/examples.sb3')
