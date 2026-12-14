from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
for f in [root/'index.html',*root.glob('*/index.html')]:
 s=f.read_text()
 for name in ('header','footer'):
  # shell boundaries marked by comments in generated pages
  s=re.sub(r'<!-- c360-'+name+r'-start -->.*?<!-- c360-'+name+r'-end -->',lambda m:'<!-- c360-'+name+'-start -->'+(root/'assets'/('shell-'+name+'.html')).read_text()+'<!-- c360-'+name+'-end -->',s,flags=re.S)
 f.write_text(s)
