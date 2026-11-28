"""Lab 404 content checker - run from the repository root:  python3 tools/check_content.py

Checks every Markdown file in content/ (and README.md) for:
  1. broken local links and images (relative paths must exist)
  2. broken in-page and cross-file anchors (#...), using GitHub's heading-ID rules
  3. images loaded from the Internet (the package must work offline)
  4. gaps or jumps in section numbers (## 1., ## 2., ...) inside each module
  5. topic numbers 1-21 appearing once each, in order, across Modules 01-08
  6. figure numbers (Figure M.1, M.2, ...) in order inside each module
  7. every topic has a Lab 404 story block and a checkpoint; every module has an answer key
  8. placeholder text (TODO, TBD, lorem ipsum, "coming soon", unfinished image notes)
Exit code 0 = all checks passed.
"""
import re, os, sys, glob, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sorted(glob.glob(os.path.join(ROOT, 'content', '**', '*.md'), recursive=True)) + [os.path.join(ROOT, 'README.md'), os.path.join(ROOT, 'activities', 'README.md')] + sorted(glob.glob(os.path.join(ROOT, 'docs', '*.md')))
problems = []

def strip_code(text):
    return re.sub(r'```.*?```', lambda m: '\n' * m.group(0).count('\n'), text, flags=re.S)

def gh_slug(h):
    h = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', h)       # links -> text
    h = re.sub(r'<[^>]+>', '', h).strip().lower()
    h = re.sub(r'[^\w\- ]', '', h)
    return h.replace(' ', '-')

def anchors_of(path, cache={}):
    if path in cache: return cache[path]
    text = strip_code(open(path, encoding='utf-8').read())
    ids, seen = set(), {}
    for h in re.findall(r'^#{1,6} (.+?)\s*#*\s*$', text, re.M):
        s = gh_slug(h); n = seen.get(s, 0); seen[s] = n + 1
        ids.add(s if n == 0 else f'{s}-{n}')
    ids |= set(re.findall(r'<a id="([^"]+)"', text))
    cache[path] = ids
    return ids

for f in files:
    rel = os.path.relpath(f, ROOT)
    raw = open(f, encoding='utf-8').read()
    text = strip_code(raw)
    # 1-3 links and images
    for m in re.finditer(r'(!?)\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)|<img[^>]+src="([^"]+)"', text):
        is_img = m.group(1) == '!' or m.group(3)
        target = m.group(2) or m.group(3)
        if re.match(r'https?://', target):
            if is_img: problems.append(f'{rel}: remote image {target}')
            continue
        if target.startswith('mailto:'): continue
        path, _, frag = target.partition('#')
        dest = f if path == '' else os.path.normpath(os.path.join(os.path.dirname(f), urllib.parse.unquote(path)))
        if not os.path.exists(dest):
            problems.append(f'{rel}: missing file {target}'); continue
        if frag and dest.endswith('.md') and frag not in anchors_of(dest):
            problems.append(f'{rel}: missing anchor #{frag} in {os.path.relpath(dest, ROOT)}')
    # 7 placeholders
    for pat in [r'\bTODO\b', r'\bTBD\b', r'lorem ipsum', r'coming soon', r'to be added', r'<!-- *IMAGE', r'\[insert']:
        for m in re.finditer(pat, raw, re.I):
            problems.append(f'{rel}: placeholder text "{m.group(0)}"')

modules = sorted(glob.glob(os.path.join(ROOT, 'content', 'modules', '0*.md')))
topics = []
for f in modules:
    rel = os.path.relpath(f, ROOT); mod = int(os.path.basename(f)[:2])
    text = strip_code(open(f, encoding='utf-8').read())
    # 4 section numbers
    nums = [int(x) for x in re.findall(r'^## (\d+)\. ', text, re.M)]
    if nums != list(range(1, len(nums) + 1)):
        problems.append(f'{rel}: section numbers not continuous: {nums}')
    # 5 topics
    topics += [int(x) for x in re.findall(r'^# .*?Topic (\d+)\s*[:—]', text, re.M)]
    # 6 figures
    figs = re.findall(r'^\*Figure (\d+)\.(\d+) — ', text, re.M)
    if any(int(a) != mod for a, _ in figs) or [int(b) for _, b in figs] != list(range(1, len(figs) + 1)):
        problems.append(f'{rel}: figure numbers out of order: {figs}')
    cases = len(re.findall(r'^> 🧪 \*\*Lab 404 Case File', text, re.M))
    checks = len(re.findall(r'^### ✋ Checkpoint — Topic', text, re.M))
    ntop = len(re.findall(r'^# .*?Topic (\d+)\s*[:—]', text, re.M))
    if not (cases == checks == ntop):
        problems.append(f'{rel}: {ntop} topics but {cases} story blocks and {checks} checkpoints')
    if 'Answer Key — Module' not in text:
        problems.append(f'{rel}: no answer key')
if topics != list(range(1, 22)):
    problems.append(f'topic numbers across modules are {topics}, expected 1-21')

print(f'Checked {len(files)} Markdown files, {len(modules)} modules, {len(topics)} topics.')
if problems:
    print(f'{len(problems)} problem(s):'); [print('  -', p) for p in problems]; sys.exit(1)
print('All checks passed.')
