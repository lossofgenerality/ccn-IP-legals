#!/usr/bin/env python3
"""CCN IP and Legal: build the standalone page (index.html) and the PDFs from the Markdown.

© Computational Classnotes · CC BY-NC-SA 4.0

Usage:  python3 tools/build.py          (from the repository's top folder)
Needs:  pandoc; and Google Chrome or Chromium (for the PDFs; found on PATH, or set CHROME=/path/to/chrome).

1. Each Markdown file listed in PAGES becomes a section of index.html: one page, with its own styles and no
   outside files or fonts, which opens in any browser without an internet connection.
2. Each also becomes a PDF beside it (register/ccn-legal-register.pdf, discussions/<name>.pdf), printed by
   Chrome from a plain page of that file alone.
"""
import glob, html, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# the sections of the site, in order: (file, id, title in the menu)
PAGES = [('register/ccn-legal-register.md', 'register', 'The register')]
PAGES += [(f, 'disc-' + os.path.basename(f)[:-3], 'Discussions, ' + os.path.basename(f)[:10])
          for f in sorted(glob.glob('discussions/*.md'))]
PAGES += [('CONTEXT.md', 'context', 'Context for other projects'), ('README.md', 'about', 'About this repository')]

CSS = """
:root { --ink:#14152b; --muted:#555a7a; --line:#d9dcef; --accent:#fa8f2b; --nav:#1b1d3a; --navink:#e9e9ff; }
* { box-sizing: border-box; }
html, body { margin: 0; }
body { font: 16px/1.55 "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif; color: var(--ink); background: #fff; }
#wrap { display: flex; min-height: 100vh; }
nav { width: 290px; flex: none; background: var(--nav); color: var(--navink); padding: 18px 16px; position: sticky; top: 0; height: 100vh; overflow-y: auto; }
nav h1 { font-size: 18px; margin: 0 0 2px; }
nav .sub { font-size: 12.5px; opacity: .8; margin: 0 0 14px; }
nav a { color: var(--navink); text-decoration: none; display: block; padding: 3px 6px; border-radius: 6px; font-size: 14px; }
nav a:hover { background: #2e3160; }
nav a.top { font-weight: 650; margin-top: 10px; color: var(--accent); }
nav a.h2 { padding-left: 14px; font-size: 13px; opacity: .92; }
main { flex: 1; min-width: 0; padding: 26px 40px 60px; max-width: 980px; }
section.page { border-bottom: 3px solid var(--line); padding-bottom: 30px; margin-bottom: 30px; }
h1 { font-size: 26px; } h2 { font-size: 20px; margin-top: 30px; border-bottom: 1px solid var(--line); padding-bottom: 4px; } h3 { font-size: 17px; }
blockquote { border-left: 4px solid var(--accent); margin: 10px 0; padding: 4px 14px; background: #fff7ef; }
code { font-size: 13.5px; background: #f1f2f8; padding: 1px 4px; border-radius: 4px; }
a { color: #2b56c4; }
table { border-collapse: collapse; } td, th { border: 1px solid var(--line); padding: 4px 8px; }
.notice { background: #fff7ef; border: 1px solid #f3c99b; border-radius: 10px; padding: 10px 14px; font-size: 14px; }
footer { color: var(--muted); font-size: 13px; }
@media (max-width: 820px) { #wrap { display: block; } nav { position: static; width: auto; height: auto; } main { padding: 18px; } }
@media print { nav { display: none; } main { max-width: none; padding: 0; } section.page { break-after: page; border: 0; } }
"""
PDF_CSS = """body{font:10.5pt/1.5 "IBM Plex Sans","DejaVu Sans",sans-serif;color:#14152b;margin:0}
blockquote{border-left:3px solid #fa8f2b;margin:8px 0;padding:2px 12px;background:#fff7ef}
code{font-size:9pt;background:#f1f2f8;padding:0 3px} h1{font-size:18pt} h2{font-size:13pt;border-bottom:1px solid #d9dcef}
h3{font-size:11.5pt} a{color:#2b56c4} table{border-collapse:collapse} td,th{border:1px solid #d9dcef;padding:3px 6px}"""


def to_html(md_file):
    """Markdown → an HTML fragment (pandoc), with headings given ids."""
    out = subprocess.run(['pandoc', md_file, '-f', 'markdown-implicit_figures', '-t', 'html5', '--wrap=none'],
                         capture_output=True, text=True, check=True).stdout
    return out


def find_chrome():
    if os.environ.get('CHROME'):
        return os.environ['CHROME']
    for name in ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome']:
        p = shutil.which(name)
        if p:
            return p
    mac = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    return mac if os.path.exists(mac) else None


def build_site():
    nav, body = [], []
    for f, pid, title in PAGES:
        frag = to_html(f)
        # prefix every id in this page, so ids stay unique across pages
        frag = re.sub(r'id="([^"]+)"', lambda m: f'id="{pid}-{m.group(1)}"', frag)
        frag = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pid}-{m.group(1)}"', frag)
        # links between our own Markdown files become links within this page
        for g, gid, _ in PAGES:
            frag = frag.replace(f'href="{g}"', f'href="#{gid}"').replace(f'href="../{g}"', f'href="#{gid}"')
            frag = frag.replace(f'href="{os.path.basename(g)}"', f'href="#{gid}"')
        nav.append(f'<a class="top" href="#{pid}">{html.escape(title)}</a>')
        for hid, text in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', frag):
            nav.append(f'<a class="h2" href="#{hid}">{re.sub("<[^>]+>", "", text)}</a>')
        body.append(f'<section class="page" id="{pid}">\n{frag}\n</section>')
    page = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CCN Intellectual Property and Legal Register</title>
<meta name="description" content="Computational Classnotes: the agreements, licences, intellectual property and legal positions of CCN's work and applications. Not legal advice.">
<style>{CSS}</style>
</head>
<body>
<div id="wrap">
<nav aria-label="Contents">
<h1>CCN IP and Legal</h1>
<p class="sub">Computational Classnotes · not legal advice</p>
{chr(10).join(nav)}
</nav>
<main>
<p class="notice"><b>Not legal advice.</b> For CCN's own use and for a solicitor to check. Where a vendor's terms are summarised, the vendor's current published text governs.</p>
{chr(10).join(body)}
<footer><p>Built from the Markdown in GitHub ccn-IP-legals by <code>tools/build.py</code>.</p><p>© Computational Classnotes · All rights reserved. No copying or cloning without written permission.</p></footer>
</main>
</div>
</body>
</html>
"""
    open('index.html', 'w', encoding='utf-8').write(page)
    print('index.html written')


def build_pdfs():
    chrome = find_chrome()
    if not chrome:
        print('Chrome not found: PDFs not made (set CHROME=/path/to/chrome)', file=sys.stderr)
        return
    targets = [f for f, _, _ in PAGES if f.startswith(('register/', 'discussions/'))]
    for f in targets:
        frag = to_html(f)
        doc = f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>{html.escape(os.path.basename(f))}</title><style>{PDF_CSS}</style></head><body>{frag}</body></html>'
        with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as t:
            t.write(doc); tmp = t.name
        pdf = os.path.abspath(f[:-3] + '.pdf')
        subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
                        f'--print-to-pdf={pdf}', 'file://' + tmp], capture_output=True)
        os.unlink(tmp)
        print(('written ' if os.path.exists(pdf) else 'FAILED ') + os.path.relpath(pdf, ROOT))


if __name__ == '__main__':
    build_site()
    build_pdfs()
