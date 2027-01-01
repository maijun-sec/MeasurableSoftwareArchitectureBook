# -*- coding: utf-8 -*-
"""构建静态站点到 site/，并做最小校验：页数、死链、题注与目录锚点。"""
import re
import subprocess
import sys
from pathlib import Path

B = Path(r'D:/workspace/archecture_analysis')
SITE = B / 'site'


def build():
    cmd = ['npx.cmd', 'honkit', 'build', str(B / 'book'), str(B / 'site')]
    r = subprocess.run(cmd, cwd=str(B), capture_output=True, text=True, encoding='utf-8', errors='replace')
    out = (r.stdout or '') + (r.stderr or '')
    for line in out.splitlines():
        if 'generation finished' in line or 'rror' in line:
            print('  ' + line.strip())
    return r.returncode


def audit():
    pages = sorted(SITE.rglob('*.html'))
    dead = 0
    caps = 0
    for p in pages:
        s = p.read_text(encoding='utf-8')
        ids = set(re.findall('id="([^"]+)"', s))
        for href in re.findall('href="#([^"]*)"', s):
            if href and href not in ids:
                dead += 1
                print('DEAD', p.name, href)
        caps += len(re.findall('<strong>表 ', s))
    print('pages=%d dead_links=%d rendered_captions=%d' % (len(pages), dead, caps))
    sm = (B / 'book' / 'SUMMARY.md').read_text(encoding='utf-8')
    entries = re.findall(r'\]\(([a-z0-9\-/]+\.md)#([^\)]+)\)', sm)
    miss = []
    for fn, anchor in entries:
        html = SITE / fn.replace('.md', '.html')
        if not html.exists():
            miss.append(fn + ' (页面缺失)')
            continue
        if ('id="' + anchor + '"') not in html.read_text(encoding='utf-8'):
            miss.append(fn + '#' + anchor)
    print('summary_entries=%d hit=%d miss=%d' % (len(entries), len(entries) - len(miss), len(miss)))
    for m in miss[:10]:
        print('  MISS', m)
    return 1 if (dead or miss) else 0


def check_svgs():
    """校验书稿引用的每张图都存在、且是良构 XML。"""
    import xml.etree.ElementTree as ET
    root = Path(r'D:/workspace/archecture_analysis/book')
    imgs = sorted((root / 'images').glob('*.svg')) if (root / 'images').exists() else []
    bad = 0
    for f in imgs:
        try:
            ET.parse(f)
        except Exception as e:
            bad += 1
            print('  SVG_INVALID', f.name, e)
    used = set()
    for md in sorted((root / 'chapters').glob('*.md')):
        for m in re.finditer(r'<img src="([^"]+)"', md.read_text(encoding='utf-8')):
            used.add(m.group(1).split('/')[-1])
    have = set(f.name for f in imgs)
    missing = sorted(used - have)
    unused = sorted(have - used)
    print('svg_files=%d used=%d invalid=%d missing=%d unused=%s' % (len(imgs), len(used), bad, len(missing), unused))
    for m in missing:
        print('  MISSING', m)
    return 1 if (bad or missing) else 0


def shell():
    """注入站点外壳（顶栏、本页目录、深浅色切换）。"""
    import importlib.util
    spec = importlib.util.spec_from_file_location('post_shell', str(B / 'tools' / 'post_shell.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    n = 0
    for p in sorted(SITE.rglob('*.html')):
        mod.process(p)
        n += 1
    print('shell injected into %d pages' % n)


if __name__ == '__main__':
    rc = build()
    if rc != 0:
        print('BUILD FAILED rc=%d' % rc)
        sys.exit(rc)
    rc = audit()
    rc = check_svgs() or rc
    shell()
    sys.exit(rc)
