"""Render trusted local templates and escape all profile fields."""
import json
from html import escape
from pathlib import Path
from string import Template

root = Path(__file__).resolve().parent

def source(name):
    return (root / 'src' / name).read_text(encoding='utf8')

data = json.loads((root / 'profile.json').read_text(encoding='utf8'))
skills = data.pop('skills')
if len(skills) != 3 or not all(s.strip() for s in skills):
    raise ValueError('Provide three skills')
fields = {key: escape(value.strip()) for key, value in data.items()}
page = Template(source('page.html')).substitute(
    **fields,
    initials=escape((data['first'][0]+data['last'][0]).upper()),
    badges=''.join(f'<li>{escape(s)}</li>' for s in skills),
    art=source('alpine.svg'),
    styles=source('theme.css') + source('card.css'),
    theme=source('theme.js'),
    contact=source('contact.js')
)
(root / 'index.html').write_text(page, encoding='utf8')
