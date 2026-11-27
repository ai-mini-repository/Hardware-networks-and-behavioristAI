"""Build the readable PDF copy of the Lab 404 Markdown content.

Usage (from the repository root):
    python3 tools/build_pdf.py [output.pdf]

Needs: pandoc (2.19 or newer), Python 3 with Playwright (`pip install playwright`)
and Google Chrome or Chromium. Mermaid diagrams are drawn with the copy of
mermaid.min.js in tools/pdf/vendor, so no Internet connection is needed.

The PDF contains, in reading order: the start-here overview, Modules 01-08 and
the supplement. Links between files become links inside the PDF.
"""
import html, os, re, subprocess, sys, tempfile, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'Lab404_Final_Markdown_Content.pdf'
PDFDIR = ROOT / 'tools' / 'pdf'
FILES = [ROOT / 'content' / '00_Start_Here_Module_Overview.md'] + sorted((ROOT / 'content' / 'modules').glob('0*.md')) + \
        [ROOT / 'content' / 'supplements' / 'exploration-vs-exploitation.md']

def prefix_of(p):
    return 'm' + p.stem[:2] if p.stem[:2].isdigit() else 'sup'

PREFIX = {p.resolve(): prefix_of(p) for p in FILES}

def git(*args):
    try: return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()
    except Exception: return ''

def convert(md_path):
    src = md_path.read_text(encoding='utf-8')
    pre = PREFIX[md_path.resolve()]
    out = subprocess.run(['pandoc', '-f', 'markdown+gfm_auto_identifiers+tex_math_single_backslash-implicit_figures+pipe_tables+raw_html',
                          '-t', 'html5', '--mathml', '--wrap=none'], input=src, capture_output=True, text=True, check=True).stdout
    # images -> absolute file URLs
    def img(m):
        target = (md_path.parent / html.unescape(m.group(2))).resolve()
        return f'{m.group(1)}{target.as_uri()}"'
    out = re.sub(r'(<img[^>]*?src=")(?!https?:)([^"]+)"', img, out)
    # ids and in-page links get a per-file prefix so they stay unique in one PDF
    out = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{pre}-{m.group(1)}"', out)
    def link(m):
        href = html.unescape(m.group(1))
        if re.match(r'(https?|mailto):', href): return m.group(0)
        path, _, frag = href.partition('#')
        if path == '':
            return f'href="#{pre}-{frag}"'
        dest = (md_path.parent / path).resolve()
        if dest in PREFIX:
            return f'href="#{PREFIX[dest]}-{frag}"' if frag else f'href="#{PREFIX[dest]}-top"'
        # a file outside the PDF (activity, tool, folder): keep the path visible, no link
        return f'data-path="{html.escape(os.path.relpath(dest, ROOT))}"'
    out = re.sub(r'href="([^"]*)"', link, out)
    out = re.sub(r'<a data-path="([^"]*)">(.*?)</a>', lambda m: f'<span class="path" title="{m.group(1)}">{m.group(2)}</span>', out)
    # mermaid code blocks -> diagrams
    out = re.sub(r'<pre class="mermaid"><code>(.*?)</code></pre>', r'<div class="mermaid">\1</div>', out, flags=re.S)
    # show the content of click-to-reveal cards in print
    out = out.replace('<details>', '<details open>')
    return f'<section class="file" id="{pre}-top">\n{out}\n</section>'

def main():
    commit = git('rev-parse', '--short', 'HEAD') or 'not a Git checkout'
    date = git('log', '-1', '--format=%cd', '--date=format:%d %B %Y') or datetime.date.today().strftime('%d %B %Y')
    body = '\n'.join(convert(p) for p in FILES)
    fonts = (PDFDIR / 'fonts').as_uri()
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>The Chronicles of Lab 404 — Final Markdown Content</title>
<style>
@font-face {{ font-family: "Bitter"; src: url("{fonts}/Bitter.ttf"); font-weight: 100 900; }}
@font-face {{ font-family: "Fira Sans"; src: url("{fonts}/FiraSans-Regular.ttf"); font-weight: 400; }}
@font-face {{ font-family: "Fira Sans"; src: url("{fonts}/FiraSans-Italic.ttf"); font-weight: 400; font-style: italic; }}
@font-face {{ font-family: "Fira Sans"; src: url("{fonts}/FiraSans-SemiBold.ttf"); font-weight: 600; }}
@font-face {{ font-family: "Fira Sans"; src: url("{fonts}/FiraSans-Bold.ttf"); font-weight: 700; }}
@font-face {{ font-family: "Lab Mono"; src: url("{fonts}/DejaVuSansMono.ttf"); }}
{(PDFDIR / 'style.css').read_text()}
</style></head><body>
<section class="cover">
 <div class="kicker">Team Whoisosy · Hardware, Networks &amp; Behaviorist AI</div>
 <h1>The Chronicles of Lab 404</h1>
 <div class="sub">Final Markdown Content · Stage 3 · Version 3.0</div>
 <div class="cast"><img src="{(ROOT/'content/images/cast-ada.png').as_uri()}"><img src="{(ROOT/'content/images/cast-byte.png').as_uri()}"><img src="{(ROOT/'content/images/cast-ping.png').as_uri()}"></div>
 <p>Readable copy of every Markdown file in <code>content/</code>: the start-here overview, Modules 01–08 (Topics 1–21) with their answer keys, and the supplement.</p>
 <table class="meta"><tr><td>Repository</td><td>github.com/ai-mini-repository/Hardware-networks-and-behavioristAI</td></tr>
 <tr><td>Rendered from commit</td><td><code>{commit}</code> ({date})</td></tr>
 <tr><td>Contents</td><td>{''.join(f'<a href="#{PREFIX[p.resolve()]}-top">{html.escape(p.stem.replace("_", " "))}</a><br>' for p in FILES)}</td></tr></table>
</section>
{body}
<script src="{(PDFDIR / 'vendor' / 'mermaid.min.js').as_uri()}"></script>
<script>
mermaid.initialize({{startOnLoad: false, theme: 'neutral', securityLevel: 'loose', flowchart: {{htmlLabels: true, useMaxWidth: true}}, sequence: {{useMaxWidth: true}}}});
mermaid.run({{querySelector: '.mermaid'}}).then(() => {{ document.body.dataset.ready = '1'; }}).catch(e => {{ console.error(e); document.body.dataset.ready = 'err'; }});
</script></body></html>"""
    with tempfile.TemporaryDirectory() as tmp:
        page_path = pathlib.Path(tmp) / 'lab404.html'
        page_path.write_text(page, encoding='utf-8')
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            exe = next((c for c in ['/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'] if os.path.exists(c)), None)
            browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
            pg = browser.new_page()
            errors = []
            pg.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
            pg.goto(page_path.as_uri())
            pg.wait_for_function('document.body.dataset.ready', timeout=120000)
            bad = pg.evaluate("[...document.querySelectorAll('.mermaid')].filter(d => !d.querySelector('svg')).length")
            broken_imgs = pg.evaluate("[...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)")
            pg.pdf(path=str(OUT), format='A4', print_background=True, display_header_footer=True,
                   margin={'top': '16mm', 'bottom': '16mm', 'left': '15mm', 'right': '15mm'},
                   header_template='<div></div>',
                   footer_template=f'<div style="font-size:8px;width:100%;padding:0 15mm;color:#777;display:flex;justify-content:space-between"><span>The Chronicles of Lab 404 · Final Markdown Content · commit {commit}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
            browser.close()
    print(f'Wrote {OUT}  (commit {commit})')
    print(f'Mermaid diagrams not rendered: {bad}; broken images: {len(broken_imgs)}')
    for e in errors[:10]: print('  console error:', e[:200])
    for b in broken_imgs[:10]: print('  broken image:', b)
    return 0 if bad == 0 and not broken_imgs else 1

if __name__ == '__main__':
    sys.exit(main())
