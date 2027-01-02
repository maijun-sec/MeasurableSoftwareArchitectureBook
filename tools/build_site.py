# -*- coding: utf-8 -*-
"""把 book/ 下的 Markdown 源稿构建成自建静态站点。

外壳结构（固定顶栏、左侧章节栏、正文 + 右侧本页目录、章末翻页、全书搜索）
与 binary_analysis 参照站一致；配色沿用本书的印章红与青绿。

用法:
    python tools/build_site.py
"""
import html
import json
import os
import re
import shutil
import sys
from pathlib import Path

import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "book")
SITE = os.path.join(ROOT, "site")
ASSETS = os.path.join(ROOT, "tools", "assets")

BOOK_TITLE = "可度量的软件架构"
BOOK_SUB = (
    "原则、度量、坏味道与治理闭环——把「架构好不好」这个长期依赖直觉与口味的判断，"
    "拆成一串可以被测量、被复核、被回归的量。"
)
REPO = "https://github.com/maijun-sec/MeasurableSoftwareArchitectureBook"

FOOTER_BODY = (
    '<p class="foot-main">本作品采用 '
    '<a href="https://creativecommons.org/licenses/by-nc/4.0/" target="_blank" rel="noopener noreferrer">'
    '知识共享 署名-非商业性使用 4.0 国际（CC BY-NC 4.0）</a> 协议发布'
    '（SPDX 标识：<code>CC-BY-NC-4.0</code>）。</p>'
    '<p class="foot-sub">转载、改编或再分发本作品（含书稿与站点）时，请注明作者与出处并链接到 '
    '<a href="' + REPO + '" target="_blank" rel="noopener noreferrer">源码仓库</a>；'
    '不得用于商业目的。协议全文见 '
    '<a href="' + REPO + '/blob/main/LICENSE" target="_blank" rel="noopener noreferrer">LICENSE</a>。</p>'
    '<p class="foot-meta">《可度量的软件架构》· '
    '<a href="' + REPO + '" target="_blank" rel="noopener noreferrer">GitHub 仓库</a> · '
    '<a href="' + REPO + '/tree/main/book" target="_blank" rel="noopener noreferrer">Markdown 源稿</a> · '
    '配套实现 ArchAnalyzer 的度量与规则口径见本书附录 B。</p>'
)

MD_EXT = [
    "extra", "tables", "fenced_code", "codehilite", "attr_list",
    "sane_lists", "md_in_html", "def_list", "footnotes",
]
MD_CFG = {
    "codehilite": {"guess_lang": False, "linenums": False, "noclasses": False},
}

ENTRY_RE = re.compile(r"^\s*\*\s+\[(.+?)\]\((.+?)\)\s*$")
HEAD_RE = re.compile(r"<h([2-4])(\s[^>]*)?>(.*?)</h\1>", re.S)
FIG_RE = re.compile(
    r'<figure class="fig">\s*<img src="\.\./images/([^"]+)"[^>]*>\s*'
    r"<figcaption>(.*?)</figcaption>\s*</figure>",
    re.S,
)
STRONG_RE = re.compile(r"<strong>(.*?)</strong>", re.S)


# ----------------------------------------------------------------- 目录解析
def parse_summary():
    """返回 (顶层条目列表, 带锚点的条目列表)。"""
    with open(os.path.join(BOOK, "SUMMARY.md"), encoding="utf-8") as f:
        raw = f.read()
    entries = []
    anchors = []
    for line in raw.splitlines():
        m = ENTRY_RE.match(line)
        if not m:
            continue
        indent = len(line) - len(line.lstrip())
        title, target = m.group(1), m.group(2)
        if indent == 0:
            entries.append({"title": title, "src": target})
        else:
            frags = target.split("#")
            if len(frags) == 2:
                anchors.append((frags[0], frags[1]))
    return entries, anchors


def html_target(src):
    """Markdown 源路径对应的站点内页面路径。"""
    if src == "README.md":
        return "index.html"
    return src[:-3] + ".html"


def group_of(title):
    if title.startswith("附录"):
        return "附录"
    if title.startswith("第"):
        return "正文"
    return "导读"


def num_of(title):
    m = re.match(r"^第\s*(\d+)\s*章", title)
    if m:
        return '<span class="num">%s</span>' % m.group(1).zfill(2)
    m = re.match(r"^附录\s*([A-Z])", title)
    if m:
        return '<span class="num">%s</span>' % m.group(1)
    return ""


def page_rel(from_dir, to_path):
    if not os.path.isabs(to_path):
        to_path = os.path.join(SITE, to_path.replace("/", os.sep))
    return os.path.relpath(to_path, from_dir).replace("\\", "/")


# ----------------------------------------------------------------- 渲染
def slugify(text):
    """与 SUMMARY.md 中既有锚点一致的 slug 规则：小写、去标点、空格转连字符。"""
    s = text.strip().lower()
    s = re.sub("[\u0300-\u036f]", "", s)
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE)
    s = re.sub(r"\s", "-", s)
    return s


def md_links_to_html(text):
    def repl(m):
        return "](" + m.group(1)[:-3] + ".html" + (m.group(2) or "") + ")"
    return re.sub(r"\]\(([^)#\s]+\.md)(#[^)]*)?\)", repl, text)


def render_md(raw):
    raw = md_links_to_html(raw)
    return markdown.markdown(raw, extensions=MD_EXT, extension_configs=MD_CFG)


def assign_ids(body):
    """给 h2/h3/h4 补 id，并顺带收集右侧本页目录。"""
    used = set()
    toc = []

    def repl(m):
        lvl = int(m.group(1))
        attrs = m.group(2) or ""
        inner = m.group(3)
        if 'id="' in attrs:
            return m.group(0)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        base = slugify(text) or "section"
        sid = base
        n = 1
        while sid in used:
            n += 1
            sid = "%s-%d" % (base, n)
        used.add(sid)
        toc.append((lvl, sid, text))
        return '<h%d id="%s"%s>%s</h%d>' % (lvl, sid, attrs, inner, lvl)

    return HEAD_RE.sub(repl, body), toc


def plain_text(body):
    body = re.sub(r"<pre.*?</pre>", " ", body, flags=re.S)
    body = re.sub(r"<[^>]+>", " ", body)
    body = html.unescape(body)
    return re.sub(r"\s+", " ", body).strip()


# ----------------------------------------------------------------- 外壳片段
def footer_html(variant=""):
    spacer = '<div class="foot-spacer"></div>' if variant == "" else ""
    cls = "site-footer" + ((" " + variant) if variant else "")
    return ('<footer class="%s"><div class="foot-row"><div class="foot-inner">%s</div>%s</div></footer>'
            % (cls, FOOTER_BODY, spacer))


def build_sidebar(entries, current_src, from_dir):
    rows = []
    group = None
    for e in entries:
        g = group_of(e["title"])
        if g != group:
            group = g
            rows.append('<div class="side-part">%s</div>' % html.escape(g))
        href = page_rel(from_dir, html_target(e["src"]))
        active = " active" if e["src"] == current_src else ""
        rows.append('<a class="side-link%s" href="%s">%s%s</a>' % (
            active, href, num_of(e["title"]), html.escape(e["title"])))
    return "\n".join(rows)


def build_pager(entries, current_src, from_dir):
    idx = next((i for i, e in enumerate(entries) if e["src"] == current_src), -1)
    if idx < 0:
        return ""
    prev_html = next_html = ""
    if idx > 0:
        e = entries[idx - 1]
        cls = "prev" if idx < len(entries) - 1 else "prev only-prev"
        prev_html = '<a class="%s" href="%s"><small>上一章</small><b>%s</b></a>' % (
            cls, page_rel(from_dir, html_target(e["src"])), html.escape(e["title"]))
    if idx < len(entries) - 1:
        e = entries[idx + 1]
        cls = "next" if idx > 0 else "next only-next"
        next_html = '<a class="%s" href="%s"><small>下一章</small><b>%s</b></a>' % (
            cls, page_rel(from_dir, html_target(e["src"])), html.escape(e["title"]))
    if not (prev_html or next_html):
        return ""
    return '<div class="pager">%s%s</div>' % (prev_html, next_html)


def build_toc(toc_items):
    if not toc_items:
        return ""
    rows = ['<div class="t-h">本页目录</div>']
    for lv, sid, txt in toc_items:
        if lv > 3:
            continue
        rows.append('<a class="lv%d" href="#%s">%s</a>' % (lv, sid, html.escape(txt)))
    return "\n".join(rows)


PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {book}</title>
{desc}
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body>
<header class="topbar">
  <button class="btn icon menu-btn" id="menuBtn" title="目录">☰</button>
  <a class="brand" href="{prefix}index.html"><span class="logo">MS</span><span>{book}</span></a>
  <span class="spacer"></span>
  <div class="searchbox">
    <input id="searchInput" type="search" placeholder="搜索全书内容…" autocomplete="off">
    <kbd>Ctrl K</kbd>
  </div>
  <a class="btn" href="{prefix}figures.html">图示</a>
  <button class="btn icon" id="themeBtn" title="切换主题">☾</button>
</header>

<aside class="sidebar">
{sidebar}
</aside>

<div class="main">
  <div class="page">
    <main class="content{landing}">
{body}
{pager}
    </main>
    <nav class="toc-right">
{toc}
    </nav>
  </div>
{footer}
</div>

<div id="searchPanel"></div>
<script>window.__SEARCH_INDEX__ = "{prefix}search-index.json";</script>
<script>window.__SEARCH_BASE__ = "{prefix}";</script>
<script src="{prefix}assets/app.js"></script>
</body>
</html>
"""


def render_page(title, body, sidebar, toc_html, rel_prefix, pager="", desc="", landing=False,
                footer=None):
    desc_html = ('<meta name="description" content="%s">' % html.escape(desc[:160])) if desc else ""
    return PAGE_TEMPLATE.format(
        title=html.escape(title), book=html.escape(BOOK_TITLE), desc=desc_html,
        prefix=rel_prefix, sidebar=sidebar, body=body, toc=toc_html,
        pager=pager, footer=footer or footer_html(), landing=" landing" if landing else "",
    )


# ----------------------------------------------------------------- 页面构建
def build_entry(entries, e, figures):
    src_path = os.path.join(BOOK, e["src"].replace("/", os.sep))
    with open(src_path, encoding="utf-8") as f:
        raw = f.read()

    body = render_md(raw)
    body, toc_items = assign_ids(body)
    collect_figures(raw, e, figures)

    out_rel = html_target(e["src"])
    out_path = os.path.join(SITE, out_rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    from_dir = os.path.dirname(out_path)
    rel_prefix = os.path.relpath(SITE, from_dir).replace("\\", "/")
    rel_prefix = "" if rel_prefix == "." else rel_prefix + "/"

    is_landing = e["src"] == "README.md"
    sidebar = build_sidebar(entries, e["src"], from_dir)
    pager = build_pager(entries, e["src"], from_dir)
    toc_html = "" if is_landing else build_toc(toc_items)
    page = render_page(e["title"], body, sidebar, toc_html, rel_prefix,
                        pager=pager, desc=plain_text(body)[:200], landing=is_landing)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    return {
        "title": e["title"],
        "part": group_of(e["title"]),
        "url": out_rel,
        "text": plain_text(body)[:4000],
    }


def collect_figures(raw, entry, figures):
    for m in FIG_RE.finditer(raw):
        name = m.group(1)
        cap = m.group(2)
        strong = STRONG_RE.search(cap)
        bold = plain_text(strong.group(1)) if strong else name
        rest = plain_text(cap[strong.end():]) if strong else ""
        figures.append({
            "file": name,
            "bold": bold,
            "rest": rest,
            "chapter": entry["title"],
        })


def build_figures_page(figures, entries):
    cards = []
    for fig in figures:
        cards.append(
            '<figure class="figcard"><img src="images/%s" alt="%s" loading="lazy">'
            "<figcaption><b>%s</b><span>%s</span></figcaption></figure>"
            % (fig["file"], html.escape(fig["bold"]), html.escape(fig["bold"]),
               html.escape(fig["chapter"] + ("：" + fig["rest"] if fig["rest"] else "")))
        )
    body = (
        '<section class="hero"><h1>全部图示索引</h1>'
        '<p class="sub">全书 %d 张技术图，随书稿一起发布，可改可重绘。</p></section>'
        '<section class="figgrid">%s</section>' % (len(figures), "".join(cards))
    )
    sidebar = build_sidebar(entries, None, SITE)
    page = render_page("全部图示索引", body, sidebar, "", "", desc=BOOK_SUB,
                        footer=footer_html("grid"))
    with open(os.path.join(SITE, "figures.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page)


def build_hero():
    return (
        '<section class="hero"><h1>%s</h1><p class="sub">%s</p></section>'
        % (html.escape(BOOK_TITLE), html.escape(BOOK_SUB))
    )


# ----------------------------------------------------------------- 审计
def audit(entries, anchors):
    pages = sorted(Path(SITE).rglob("*.html"))
    dead = 0
    caps = 0
    figs = 0
    code = 0
    for p in pages:
        s = p.read_text(encoding="utf-8")
        ids = set(re.findall('id="([^"]+)"', s))
        for href in re.findall('href="#([^"]*)"', s):
            if href and href not in ids:
                dead += 1
                print("DEAD-ANCHOR", p.name, href)
        for href in re.findall('href="([^"]+)"', s):
            if href.startswith(("http", "mailto:", "data:", "#")):
                continue
            if not (p.parent / href).resolve().exists():
                dead += 1
                print("DEAD-LINK", p.name, href)
        for src in re.findall('<img[^>]+src="([^"]+)"', s):
            if src.startswith("http"):
                continue
            if not (p.parent / src).resolve().exists():
                dead += 1
                print("DEAD-IMG", p.name, src)
        caps += len(re.findall(r"<strong>表 ", s))
        figs += len(re.findall(r'<figure class="fig">', s))
        code += len(re.findall(r'<pre', s))
    print("pages=%d dead_links=%d rendered_captions=%d figures=%d code_blocks=%d"
          % (len(pages), dead, caps, figs, code))

    miss = []
    for fn, anchor in anchors:
        page = os.path.join(SITE, html_target(fn).replace("/", os.sep))
        if not os.path.exists(page):
            miss.append(fn + " (页面缺失)")
            continue
        with open(page, encoding="utf-8") as f:
            if ('id="' + anchor + '"') not in f.read():
                miss.append(fn + "#" + anchor)
    print("summary_entries=%d hit=%d miss=%d" % (len(anchors), len(anchors) - len(miss), len(miss)))
    for m in miss[:12]:
        print("  MISS", m)

    # 章首目标块与章末翻页
    bad = 0
    for e in entries:
        if e["src"] == "README.md":
            continue
        page = os.path.join(SITE, html_target(e["src"]).replace("/", os.sep))
        s = open(page, encoding="utf-8").read()
        target = len(re.findall(r"</h1>\s*<blockquote>", s))
        pager = s.count('class="pager"')
        if target != 1 or pager != 1:
            bad += 1
            print("  SHELL", e["title"], "target=%d pager=%d" % (target, pager))
    print("shell_bad_pages=%d" % bad)
    return 1 if (dead or miss or bad) else 0


# ----------------------------------------------------------------- 入口
def main():
    entries, anchors = parse_summary()
    if os.path.isdir(SITE):
        shutil.rmtree(SITE, ignore_errors=True)
    os.makedirs(SITE, exist_ok=True)

    os.makedirs(os.path.join(SITE, "assets"), exist_ok=True)
    for name in ("style.css", "app.js"):
        shutil.copy2(os.path.join(ASSETS, name), os.path.join(SITE, "assets", name))

    img_src = os.path.join(BOOK, "images")
    img_dst = os.path.join(SITE, "images")
    os.makedirs(img_dst, exist_ok=True)
    for name in sorted(os.listdir(img_src)):
        if name.lower().endswith(".svg"):
            shutil.copy2(os.path.join(img_src, name), os.path.join(img_dst, name))

    figures = []
    search_docs = []
    missing = []
    for e in entries:
        src_path = os.path.join(BOOK, e["src"].replace("/", os.sep))
        if not os.path.isfile(src_path):
            missing.append(e["src"])
            continue
        search_docs.append(build_entry(entries, e, figures))

    build_figures_page(figures, entries)

    with open(os.path.join(SITE, "search-index.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(search_docs, f, ensure_ascii=False)

    print("built pages : %d" % len(search_docs))
    print("missing src : %s" % (", ".join(missing) if missing else "none"))
    print("figures     : %d" % len(figures))

    return audit(entries, anchors)


if __name__ == "__main__":
    sys.exit(main())
