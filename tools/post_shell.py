# -*- coding: utf-8 -*-
"""给 HonKit 构建产物注入站点外壳：固定顶栏、右侧本文目录、深浅色切换。

用法: python tools/post_shell.py
产物: 改写 site/*.html（幂等：重复执行不会重复注入）
"""
import re
import sys
from pathlib import Path

B = Path(__file__).resolve().parent.parent
SITE = B / 'site'
MARK = 'data-msa-shell'

HEADER = (
    '<div class="brand" ' + MARK + '>'
    '<span class="logo">MS</span><span>可度量的软件架构</span></div>'
    '<div class="spacer" ' + MARK + '></div>'
    '<div class="searchbox" ' + MARK + '>'
    '<span class="ico">&#9906;</span>'
    '<input type="search" id="msa-search" placeholder="搜索全书内容…" '
    'aria-label="搜索全书内容"></div>'
    '<button class="btn icon" id="msa-theme" title="切换深浅色" ' + MARK + '>'
    '&#9681;</button>'
)

SCRIPT = (
    '<script ' + MARK + '>'
    '(function () {'
    '  var root = document.documentElement;'
    '  var btn = document.getElementById("msa-theme");'
    '  var saved = null;'
    '  try { saved = localStorage.getItem("msa-theme"); } catch (e) { saved = null; }'
    '  if (!saved && window.matchMedia'
    '      && window.matchMedia("(prefers-color-scheme: dark)").matches) {'
    '    saved = "dark";'
    '  }'
    '  if (saved) { root.setAttribute("data-theme", saved); }'
    '  if (btn) {'
    '    btn.addEventListener("click", function () {'
    '      var cur = root.getAttribute("data-theme");'
    '      var next = cur === "dark" ? "light" : "dark";'
    '      root.setAttribute("data-theme", next);'
    '      try { localStorage.setItem("msa-theme", next); } catch (e) {}'
    '    });'
    '  }'
    '  var box = document.getElementById("msa-search");'
    '  var target = document.querySelector("#book-search-input input");'
    '  if (box && target) {'
    '    box.addEventListener("input", function () {'
    '      target.value = box.value;'
    '      target.dispatchEvent(new Event("input", { bubbles: true }));'
    '      target.dispatchEvent(new KeyboardEvent("keyup", { bubbles: true }));'
    '      target.focus();'
    '    });'
    '  }'
    '})();'
    '</script>'
)


def strip_old(html):
    html = re.sub(r'<div class="brand" data-msa-shell>.*?</button>', '', html, flags=re.S)
    html = re.sub(r'<div class="page-toc" data-msa-shell>.*?</div>', '', html, flags=re.S)
    html = re.sub(r'<script data-msa-shell>.*?</script>', '', html, flags=re.S)
    html = re.sub(r'<nav class="chapter-nav[^>]*data-msa-shell>.*?</nav>', '', html, flags=re.S)
    return html


def toc_html(html, path=None):
    if path is not None and path.name == 'index.html':
        return ''
    items = []
    for m in re.finditer(r'<h([23])\s+id="([^"]+)"[^>]*>(.*?)</h\1>', html, re.S):
        lvl, hid, raw = m.group(1), m.group(2), m.group(3)
        text = re.sub(r'<[^>]+>', '', raw)
        text = text.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
        text = text.strip()
        if not text:
            continue
        items.append((lvl, hid, text))
    if len(items) < 3:
        return ''
    out = ['<div class="page-toc" data-msa-shell>', '<p class="toc-title">本页目录</p>']
    for lvl, hid, text in items:
        out.append('<a class="lv%s" href="#%s">%s</a>' % (lvl, hid, text))
    out.append('</div>')
    return '\n'.join(out)



def _esc(t):
    return t.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').strip()


NAV_LINK = (
    r'<a href="([^"]+)" class="navigation navigation-%s[^>]*'
    r'aria-label="[^"]*?[Pp]age:\s*([^"]*)"'
)


def chapter_nav(html):
    """在正文末尾生成「上一章 / 下一章」页脚导航。"""
    prev = re.search(NAV_LINK % 'prev', html)
    nextm = re.search(NAV_LINK % 'next', html)
    if not prev and not nextm:
        return html
    m = re.search(r'<section class="normal[^"]*"', html)
    if not m:
        return html
    end = html.find('</section>', m.end())
    if end < 0:
        return html
    items = []
    if prev:
        items.append('<a class="cn-prev" href="%s">'
                      '<span class="cn-dir">&larr; 上一章</span>'
                      '<span class="cn-title">%s</span></a>'
                      % (prev.group(1), _esc(prev.group(2))))
    if nextm:
        items.append('<a class="cn-next" href="%s">'
                      '<span class="cn-dir">下一章 &rarr;</span>'
                      '<span class="cn-title">%s</span></a>'
                      % (nextm.group(1), _esc(nextm.group(2))))
    cls = 'chapter-nav' if len(items) == 2 else 'chapter-nav solo'
    nav = '<nav class="%s" %s>%s</nav>' % (cls, MARK, ''.join(items))
    return html[:end] + chr(10) + nav + chr(10) + html[end:]


def mark_landing(html, path):
    if path.name != 'index.html':
        return html
    import re as _re
    m = _re.search(r'<body([^>]*)>', html)
    if not m or 'is-landing' in m.group(1):
        return html
    attrs = m.group(1)
    if 'class="' in attrs:
        attrs = attrs.replace('class="', 'class="is-landing ', 1)
    else:
        attrs = ' class="is-landing"' + attrs
    return html[:m.start()] + '<body' + attrs + '>' + html[m.end():]


def process(path):
    html = path.read_text(encoding='utf-8')
    if MARK in html:
        html = strip_old(html)
    html = mark_landing(html, path)
    if 'class="book-header"' in html:
        html = html.replace('class="book-header"',
                            'class="book-header"', 1)
        idx = html.find('class="book-header"')
        cut = html.find('>', idx) + 1
        html = html[:cut] + '\n' + HEADER + html[cut:]
    html = chapter_nav(html)
    toc = toc_html(html, path)
    if toc:
        html = html.replace('</body>', toc + '\n</body>')
    html = html.replace('</body>', SCRIPT + '\n</body>')
    path.write_text(html, encoding='utf-8', newline='\n')


if __name__ == '__main__':
    n = 0
    for p in sorted(SITE.rglob('*.html')):
        process(p)
        n += 1
    print('shell injected into %d pages' % n)
