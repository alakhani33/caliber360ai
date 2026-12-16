from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
pages=list(root.rglob('index.html'))
for p in pages:
 s=p.read_text(encoding='utf-8');assert s.count('/assets/caliber360-analytics.js')==1,p;assert s.count('/assets/c360-engagement.css')==1,p
assert (root/'index.html').read_text(encoding="utf-8").count('id="c360-ask-form"')==1
assert (root/'CNAME').read_text(encoding="utf-8").strip()=='caliber360ai.com'
for p in root.rglob('*.js'):
 assert not re.search(r'sk-(?:proj-)?[A-Za-z0-9_-]{30,}',p.read_text(encoding='utf-8')),p
print(f'PASS: {len(pages)} pages have one shared analytics reference; homepage form, CNAME and basic secret scan passed.')
