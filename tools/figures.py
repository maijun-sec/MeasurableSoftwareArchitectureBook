# -*- coding: utf-8 -*-
"""生成全书配图（SVG），风格与站点主题一致。

用法: python tools/figures.py
产物: book/images/*.svg
"""
from pathlib import Path

OUT = Path(r'D:/workspace/archecture_analysis/book/images')
OUT.mkdir(parents=True, exist_ok=True)

INK = '#1f2328'
SOFT = '#4b525b'
FAINT = '#7c848e'
RED = '#9c3d2e'
TEAL = '#2f6f6b'
RED_BG = '#f7ece9'
TEAL_BG = '#eef4f3'
SAND = '#f4f1ea'
LINE = '#e2ded4'
WHITE = '#ffffff'
FONT = '"Microsoft YaHei","PingFang SC","Noto Sans CJK SC","Hiragino Sans GB",sans-serif'
MONO = '"Cascadia Mono",Consolas,"DejaVu Sans Mono",monospace'

HEAD = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img">
<defs>
<marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
  <path d="M0,1 L9,5 L0,9 z" fill="%s"/>
</marker>
<marker id="a2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
  <path d="M0,1 L9,5 L0,9 z" fill="%s"/>
</marker>
</defs>
<rect width="100%%" height="100%%" fill="%s"/>
'''


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def txt(x, y, s, size=13, color=INK, anchor='middle', weight='400', family=FONT, extra=''):
    return ('<text x="%s" y="%s" font-family=\'%s\' font-size="%s" fill="%s" text-anchor="%s" '
            'font-weight="%s"%s>%s</text>') % (
        x, y, family, size, color, anchor, weight,
        (' ' + extra) if extra else '', esc(s))


def multi(x, y, lines, size=13, color=INK, anchor='middle', lh=18, weight='400', family=FONT):
    out = []
    for i, ln in enumerate(lines):
        out.append(txt(x, y + i * lh, ln, size, color, anchor, weight, family))
    return '\n'.join(out)


def box(x, y, w, h, title, sub=None, fill=WHITE, stroke=LINE, tcolor=INK, tsize=14.5, r=9):
    out = ['<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="1.4"/>'
           % (x, y, w, h, r, fill, stroke)]
    if sub:
        out.append(multi(x + w / 2, y + h / 2 - 4, [title] + sub, size=tsize, color=tcolor, lh=19, weight='600'))
    else:
        out.append(txt(x + w / 2, y + h / 2 + 5, title, tsize, tcolor, weight='600'))
    return '\n'.join(out)


def arrow(x1, y1, x2, y2, color='#8a8f97', marker='a', width=1.5, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return ('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" '
            'marker-end="url(#%s)"%s/>') % (x1, y1, x2, y2, color, width, marker, d)


def path_d(d, color='#8a8f97', marker='a', width=1.5, dash=None):
    da = ' stroke-dasharray="%s"' % dash if dash else ''
    return ('<path d="%s" fill="none" stroke="%s" stroke-width="%s" marker-end="url(#%s)"%s/>'
            % (d, color, width, marker, da))


def label(x, y, s, size=11.5, color=FAINT, anchor='middle', weight='400'):
    return txt(x, y, s, size, color, anchor, weight)


def band(x, y, w, h, lines, fill=SAND, color=SOFT, size=12, lh=19):
    out = ['<rect x="%s" y="%s" width="%s" height="%s" rx="7" fill="%s" stroke="%s" stroke-width="1"/>'
           % (x, y, w, h, fill, LINE)]
    out.append(multi(x + w / 2, y + h / 2 - (len(lines) - 1) * lh / 2 + 5, lines, size=size, color=color, lh=lh))
    return '\n'.join(out)


def save(name, w, h, body):
    svg = (HEAD % (w, h, w, h, '#8a8f97', '#8a8f97', WHITE)) + body + '\n</svg>\n'
    (OUT / name).write_text(svg, encoding='utf-8', newline='\n')
    print('wrote', name, len(svg))


# ---------------------------------------------------------------- 图 2.1
def fig_2_1():
    w, h = 960, 330
    b = []
    stages = [
        ('架构原则', ['要保护什么代价'], RED_BG, RED),
        ('可观测量', ['用哪个代理量近似'], WHITE, INK),
        ('判据', ['条件 ＋ 阈值'], WHITE, INK),
        ('告警', ['这一次命中了什么'], WHITE, INK),
        ('处置与验收', ['改完怎么算改好了'], TEAL_BG, TEAL),
    ]
    labels = ['翻译', '近似', '判定', '记录']
    x0, bw, gap = 25, 150, 40
    for i, (t, s, f, c) in enumerate(stages):
        x = x0 + i * (bw + gap)
        b.append(box(x, 92, bw, 100, t, s, fill=f, stroke=(RED if i == 0 else (TEAL if i == 4 else LINE)), tcolor=c))
        if i < len(stages) - 1:
            b.append(arrow(x + bw + 2, 142, x + bw + gap - 4, 142))
            b.append(label(x + bw + gap / 2, 124, labels[i]))
    b.append(band(40, 232, 880, 62, [
        '每一步都留下可以被第二个人独立复算的痕迹：原则给出代价，可观测量给出代理关系，',
        '判据给出条件与阈值出处，告警给出被检对象，验收给出方向性断言。'],
        fill='#faf8f3'))
    save('fig-2-1-principle-to-alert.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 2.2
def fig_2_2():
    w, h = 940, 620
    b = []
    x0, x1, y0, y1 = 120, 850, 60, 450
    b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#fdfcfa" stroke="%s" stroke-width="1"/>'
             % (x0, y0, x1 - x0, y1 - y0, LINE))
    for i in range(1, 5):
        gx = x0 + (x1 - x0) * i / 4.0
        gy = y0 + (y1 - y0) * i / 4.0
        b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#eeebe4" stroke-width="1"/>' % (gx, y0, gx, y1))
        b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#eeebe4" stroke-width="1"/>' % (x0, gy, x1, gy))
    # 主序列 A + I = 1（横轴 I、纵轴 A）
    b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2.2"/>'
             % (x0, y0, x1, y1, TEAL))
    dx, dy = -0.486, 0.874
    off = 24
    for s in (1, -1):
        b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.3" stroke-dasharray="5 4"/>'
                 % (x0 + dx * off * s, y0 + dy * off * s, x1 + dx * off * s, y1 + dy * off * s, TEAL))
    b.append(label(x0 + 4, y0 - 14, 'A = 1（纯抽象）', 11.5, TEAL, 'start'))
    b.append(label(x1 - 4, y1 + 20, 'I = 1（依赖一切）', 11.5, TEAL, 'end'))
    b.append(label(560, 250, '主序列 A ＋ I ＝ 1', 12.5, TEAL, 'middle', '600'))
    b.append(label(640, 336, '容差带', 11.5, FAINT))
    # 三个示例点
    def pt(I, A, r=6):
        return x0 + I * (x1 - x0), y1 - A * (y1 - y0), r
    px, py, _ = pt(0.80, 0.14)
    b.append('<circle cx="%.1f" cy="%.1f" r="6.5" fill="%s"/>' % (px, py, RED))
    b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.1"/>'
             % (px, py, px - 24, py + 16, RED))
    b.append(txt(px - 30, py + 22, '过于具体：契约很具体而自身不稳定', 12, RED, 'end', '600'))
    b.append(txt(px - 30, py + 38, '违反稳定抽象原则', 11.5, FAINT, 'end'))
    px, py, _ = pt(0.18, 0.88)
    b.append('<circle cx="%.1f" cy="%.1f" r="6.5" fill="%s"/>' % (px, py, TEAL))
    b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.1"/>'
             % (px, py, px + 24, py - 18, TEAL))
    b.append(txt(px + 30, py - 24, '过于抽象：稳定而不提供具体契约', 12, TEAL, 'start', '600'))
    b.append(txt(px + 30, py - 8, '方向相反，不构成同一类风险', 11.5, FAINT, 'start'))
    px, py, _ = pt(0.45, 0.5)
    b.append('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (px, py, INK))
    b.append(label(px - 14, py + 28, '合规区：落在容差带内', 11.5, SOFT, 'end'))
    # 轴
    b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1.4"/>'
             % (x0, y1, x1, y1, SOFT))
    b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1.4"/>'
             % (x0, y0, x0, y1, SOFT))
    b.append(txt((x0 + x1) / 2, y1 + 32, '不稳定度  I ＝ CE / (CA ＋ CE)', 13, SOFT, weight='600'))
    b.append('<g transform="translate(%s,%s) rotate(-90)">%s</g>'
             % (44, (y0 + y1) / 2, txt(0, 0, '抽象度  A', 13, SOFT, weight='600')))
    b.append(band(120, 505, 730, 66, [
        '偏离主序列超过容差带即判定违反；容差带只补偿离散化，不补偿语义不可得：',
        '抽象度不可独立测得时，这一条判据应当显式停用并写明停用原因。'],
        fill='#faf8f3'))
    save('fig-2-2-sap-geometry.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 3.1
def fig_3_1():
    w, h = 960, 340
    b = []
    stages = [
        ('构念', ['职责过多'], RED_BG, RED),
        ('代理量', ['WMC · AFD · TCC'], WHITE, INK),
        ('读数', ['WMC ＝ 52'], WHITE, INK),
        ('判定', ['是否命中'], WHITE, INK),
        ('实际构念', ['是否真的职责过多'], TEAL_BG, TEAL),
    ]
    x0, bw, gap = 40, 160, 20
    for i, (t, s, f, c) in enumerate(stages):
        x = x0 + i * (bw + gap)
        b.append(box(x, 86, bw, 100, t, s, fill=f, stroke=(RED if i == 0 else (TEAL if i == 4 else LINE)), tcolor=c))
        if i < len(stages) - 1:
            b.append(arrow(x + bw + 2, 136, x + bw + gap - 4, 136))
    x1 = x0 + 2 * (bw + gap) + bw / 2
    x2 = x0 + 4 * (bw + gap) + bw / 2
    b.append(path_d('M %.0f 206 C %.0f 250, %.0f 250, %.0f 206' % (x1, x1 + 90, x2 - 90, x2),
                    color=RED, marker='a2', width=1.6, dash='6 4'))
    b.append(label((x1 + x2) / 2, 258, '代理与被代理之间的距离，就是误报的空间', 12, RED, weight='600'))
    b.append(band(40, 282, 880, 42, [
        '一条度量进入判据时要同时交代三件事：它代理的是构念的哪一面、它会漏掉什么、它与哪些度量高度重合。'],
        fill='#faf8f3'))
    save('fig-3-1-construct-distance.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 4.1
def fig_4_1():
    w, h = 960, 320
    b = []
    stages = [
        ('坏味道条目', ['说的是哪一类问题'], RED_BG, RED),
        ('判据', ['在什么意义上算它'], WHITE, INK),
        ('规则', ['这条判据怎么执行'], WHITE, INK),
        ('告警', ['这一次命中了什么'], TEAL_BG, TEAL),
    ]
    notes = ['一个名字加一句征兆描述', '可判定的形式化陈述', '判据绑定度量与阈值后的配置', '某对象在某条判据下构成缺陷']
    x0, bw, gap = 60, 180, 40
    for i, (t, s, f, c) in enumerate(stages):
        x = x0 + i * (bw + gap)
        b.append(box(x, 88, bw, 96, t, s, fill=f, stroke=(RED if i == 0 else (TEAL if i == 3 else LINE)), tcolor=c))
        b.append(multi(x + bw / 2, 210, [notes[i]], size=11.5, color=FAINT, lh=16))
        if i < len(stages) - 1:
            b.append(arrow(x + bw + 4, 136, x + bw + gap - 8, 136))
    b.append(band(60, 248, 840, 50, [
        '四个词各有分工：条目给讨论的落点，判据给真假，规则给可执行形态，告警给一次输出。'],
        fill='#faf8f3'))
    save('fig-4-1-smell-to-alert.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 4.2
def fig_4_2():
    w, h = 960, 400
    b = []
    panels = [
        ('单一度量阈值', '形如：某度量超过某界限'),
        ('多度量合取', '若干条件同时成立，缺一不可'),
        ('结构判定', '某个结构事实存在或不成立，不看数量'),
    ]
    for i, (t, s) in enumerate(panels):
        x = 40 + i * 300
        b.append('<rect x="%s" y="60" width="280" height="250" rx="10" fill="#fdfcfa" stroke="%s" stroke-width="1.2"/>'
                 % (x, LINE))
        b.append(txt(x + 140, 92, t, 14.5, INK, weight='700'))
        b.append(txt(x + 140, 114, s, 11.5, FAINT))
        if i == 0:
            b.append('<line x1="%s" y1="200" x2="%s" y2="200" stroke="%s" stroke-width="1.4"/>' % (x + 50, x + 230, SOFT))
            b.append('<line x1="%s" y1="192" x2="%s" y2="208" stroke="%s" stroke-width="1.8"/>' % (x + 130, x + 130, RED))
            b.append(label(x + 130, 226, '阈值', 11.5, RED))
            b.append('<circle cx="%s" cy="200" r="6" fill="%s"/>' % (x + 190, RED))
            b.append(label(x + 190, 182, '实际值', 11.5, SOFT))
            b.append(multi(x + 140, 262, ['优点：简单、可解释', '代价：判别力弱，对分布形态敏感'], 11.5, SOFT, lh=20))
        elif i == 1:
            for j, name in enumerate(['条件 A', '条件 B', '条件 C']):
                bx = x + 34 + j * 76
                b.append(box(bx, 168, 66, 40, name, None, fill=WHITE, stroke=LINE, tsize=11.5))
                if j < 2:
                    b.append(txt(bx + 71, 193, '∧', 15, SOFT, weight='700'))
            b.append(multi(x + 140, 262, ['优点：把不充分的证据合成结论', '代价：假阴性增加，边界值敏感'], 11.5, SOFT, lh=20))
        else:
            cx1, cy1, cx2, cy2 = x + 88, 180, x + 202, 212
            b.append('<circle cx="%s" cy="%s" r="24" fill="%s" stroke="%s" stroke-width="1.4"/>' % (cx1, cy1, WHITE, LINE))
            b.append('<circle cx="%s" cy="%s" r="24" fill="%s" stroke="%s" stroke-width="1.4"/>' % (cx2, cy2, WHITE, LINE))
            b.append(txt(cx1, cy1 + 5, '甲', 12.5, INK, weight='600'))
            b.append(txt(cx2, cy2 + 5, '乙', 12.5, INK, weight='600'))
            b.append(path_d('M %s %s A 40 40 0 0 1 %s %s' % (cx1 + 18, cy1 - 16, cx2 - 22, cy2 - 10), color=RED, width=1.4))
            b.append(path_d('M %s %s A 40 40 0 0 0 %s %s' % (cx2 - 22, cy2 + 11, cx1 + 18, cy1 + 17), color=RED, width=1.4))
            b.append(multi(x + 140, 262, ['优点：无阈值，结论确定', '代价：只覆盖有明确反例的构念'], 11.5, SOFT, lh=20))
    b.append(band(40, 330, 880, 46, [
        '同一族判据可以混用，但读数不可混比：口径变了，阈值就要跟着重新标定。'],
        fill='#faf8f3'))
    save('fig-4-2-criterion-shapes.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 5.1
def fig_5_1():
    w, h = 960, 340
    b = []
    b.append(box(50, 80, 300, 110, '结构账', ['工具按判据扫出来的结构债', '可见：度量与告警'],
                 fill=TEAL_BG, stroke=TEAL, tcolor=TEAL))
    b.append(box(50, 220, 300, 110, '决策账', ['团队明知而承担的技术债', '不可见：意图与上下文'],
                 fill=RED_BG, stroke=RED, tcolor=RED))
    b.append(box(610, 150, 300, 110, '优先级模型', ['两本账合并排序', '再决定处置与排期'],
                 fill=WHITE, stroke=LINE))
    b.append(path_d('M 350 135 C 470 135, 500 175, 610 185', color=TEAL))
    b.append(path_d('M 350 275 C 470 275, 500 235, 610 225', color=RED))
    b.append(label(470, 118, '结构债：可被静态分析指认', 11.5, TEAL))
    b.append(label(470, 300, '技术债：明知故犯的捷径及其已知成本', 11.5, RED))
    b.append(band(50, 30, 860, 0, [], fill='#ffffff'))
    save('fig-5-1-two-ledgers.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 5.2
def fig_5_2():
    import math
    w, h = 900, 560
    b = []
    steps = [
        ('① 观测', ['快照 ＋ 核查 ＋ 趋势']),
        ('② 选靶', ['按影响面 × 年均触及次数排序']),
        ('③ 处置', ['选定坏味道 → 查处方 → 重构']),
        ('④ 复测', ['方向是否如预期，有无意外副作用']),
        ('⑤ 归档', ['写入快照；判断被证伪则更新选靶']),
    ]
    cx, cy, r = 450, 268, 186
    pos = []
    for i in range(5):
        ang = -math.pi / 2 + i * 2 * math.pi / 5
        pos.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    for i, (t, s) in enumerate(steps):
        x, y = pos[i]
        bw, bh = 196, 78
        b.append(box(x - bw / 2, y - bh / 2, bw, bh, t, s, fill=WHITE, stroke=LINE, tsize=13.5))
        x2, y2 = pos[(i + 1) % 5]
        dx, dy = x2 - x, y2 - y
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        sx, sy = x + ux * 104, y + uy * 42
        ex, ey = x2 - ux * 104, y2 - uy * 42
        b.append(path_d('M %.1f %.1f A %.1f %.1f 0 0 1 %.1f %.1f' % (sx, sy, L * 0.72, L * 0.72, ex, ey), color='#9aa0a8'))
    b.append(txt(cx, cy - 8, '可无限迭代', 15, INK, weight='700'))
    b.append(txt(cx, cy + 16, '的循环', 15, INK, weight='700'))
    b.append(txt(cx, cy + 42, '第 ④ 步最容易被跳过，', 11.5, FAINT))
    b.append(txt(cx, cy + 60, '而它的信息量也最高', 11.5, FAINT))
    save('fig-5-2-governance-loop.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 6.1
def fig_6_1():
    w, h = 960, 380
    b = []
    stages = [
        ('第一道', '原则 → 可观测量', '丢掉原则原话里的价值判断'),
        ('第二道', '事实 → 量', '丢掉事实之间的结构'),
        ('第三道', '量 → 据', '丢掉「这个数字意味着什么」'),
        ('第四道', '据 → 结论', '丢掉严重度与质量属性'),
    ]
    x0, bw, gap = 40, 200, 26
    for i, (k, t, lost) in enumerate(stages):
        x = x0 + i * (bw + gap)
        b.append(box(x, 78, bw, 112, t, None, fill=(RED_BG if i == 0 else WHITE), stroke=(RED if i == 0 else LINE), tsize=14))
        b.append(txt(x + 16, 104, k, 12, (RED if i == 0 else FAINT), 'start', '700'))
        b.append(multi(x + bw / 2, 176, [lost], size=11.5, color=FAINT, lh=16))
        if i < len(stages) - 1:
            b.append(arrow(x + bw + 3, 134, x + bw + gap - 7, 134))
    b.append(band(40, 228, 880, 62, [
        '证据链：源码 → 前端解析 → 中间模型 → 度量 → 规则 → 阈值 → 报告 → 快照。',
        '每一道转换都显式地丢掉一些东西，也因此可以被单独质疑、单独复核。'],
        fill='#faf8f3'))
    b.append(txt(480, 330, '四道转换按程序执行的先后划分，五层（事实·量·据·权·证）按在证据链上承担的角色划分',
                  11.5, FAINT))
    save('fig-6-1-pipeline.svg', w, h, '\n'.join(b))


if __name__ == '__main__':
    fig_2_1()
    fig_2_2()
    fig_3_1()
    fig_4_1()
    fig_4_2()
    fig_5_1()
    fig_5_2()
    fig_6_1()
