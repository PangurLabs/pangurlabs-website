#!/usr/bin/env python3
"""pangurlabs.com (index.html) and pangurlabs.com/matterseal/ show the same page.
matterseal/index.html is the source; this writes index.html from it with the paths moved up one folder.
Run it after editing matterseal/index.html:  python3 scripts/sync-home.py
With --check it writes nothing and fails when index.html is not that copy (publish.yml runs it so on every pull request)."""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / "matterseal" / "index.html").read_text()
s = s.replace('href="site.css', 'href="matterseal/site.css')
s = s.replace('href="img/', 'href="matterseal/img/').replace('srcset="img/', 'srcset="matterseal/img/').replace('src="img/', 'src="matterseal/img/')
s = s.replace('href="./"', 'href="./"')
for page in ("privacy", "terms", "data-processing", "subprocessors", "demo"):
    s = s.replace(f'href="{page}.html', f'href="matterseal/{page}.html')
s = s.replace('href="../consulting/"', 'href="consulting/"')
s = s.replace('href="../support.html"', 'href="support.html"').replace('href="../index.html"', 'href="./"')
s = s.replace('<link rel="icon"', '<link rel="canonical" href="https://pangurlabs.com/">\n  <link rel="icon"', 1)
home = root / "index.html"
if "--check" in sys.argv[1:]:
    if home.read_text() != s:
        sys.exit("index.html is not a copy of matterseal/index.html: run python3 scripts/sync-home.py and commit it")
    print("sync-home: index.html matches matterseal/index.html")
else:
    home.write_text(s)
