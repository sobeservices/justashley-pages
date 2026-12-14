#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
dest="${1:-dist}"
if [[ "$dest" != "dist" ]]; then echo "Build destination must be dist"; exit 1; fi
rm -rf -- "$dest"
mkdir -p "$dest"
cp index.html robots.txt sitemap.xml "$dest/"
cp -R assets services experiences "$dest/"
# The old GitHub Pages CNAME and repository metadata are intentionally excluded.
python3 - <<'PY'
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root=Path('dist').resolve()
class Links(HTMLParser):
 def handle_starttag(self,tag,attrs):
  for key,val in attrs:
   if key not in ('src','href') or not val: continue
   u=urlsplit(val)
   if u.scheme or u.netloc or not u.path: continue
   target=(root / unquote(u.path).lstrip('/') if u.path.startswith('/') else self.page.parent / unquote(u.path)).resolve()
   if target.is_dir(): target=target/'index.html'
   if not target.is_relative_to(root) or not target.is_file():
    raise RuntimeError(f'{self.page.relative_to(root)}: invalid local link {val}')
for name in ('index.html','services/index.html','experiences/index.html'):
 p=root/name
 parser=Links();parser.page=p;parser.feed(p.read_text())
 assert 'https://goldenk9.net/just-ashley/request' in p.read_text(),name
assert 'https://ashleymolnar.com/sitemap.xml' in (root/'robots.txt').read_text()
assert 'justashley.goldenk9.net' not in (root/'sitemap.xml').read_text()
print('Verified all three pages, local assets, contact endpoint and sitemap.')
PY
