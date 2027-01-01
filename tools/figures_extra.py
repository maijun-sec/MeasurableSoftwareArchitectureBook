# -*- coding: utf-8 -*-
"""全书配图（第二批）：第 0—6 章的补充图示。

与 tools/figures.py 共用同一套调色板与绘图辅助，保证风格一致。
用法: python tools/figures_extra.py
产物: book/images/*.svg
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figures import *  # noqa: F401,F403

PAPER = '#fdfcfa'
TINT = '#f5f2ec'


def card(x, y, w, h, title, subs=(), fill=WHITE, stroke=LINE, tsize=14,
         ssize=11, lh=17, tcol=None):
    out = [box(x, y, w, h, '', None, fill=fill, stroke=stroke)]
    out.append(txt(x + w / 2.0, y + 28, title, tsize, tcol or INK, weight='700'))
    if subs:
        out.append(multi(x + w / 2.0, y + 52, list(subs), size=ssize, color=SOFT, lh=lh))
    return '\n'.join(out)


def head(x, y, w, h, lines, color, size=12.5):
    out = ['<rect x="%s" y="%s" width="%s" height="%s" rx="10" fill="%s"/>' % (x, y, w, h, color)]
    out.append('<rect x="%s" y="%s" width="%s" height="16" fill="%s"/>' % (x, y + h - 16, w, color))
    out.append(multi(x + w / 2.0, y + h / 2.0 - (len(lines) - 1) * 19 / 2.0 + 5,
                     list(lines), size=size, color=WHITE, lh=19, weight='700'))
    return '\n'.join(out)


# ---------------------------------------------------------------- 图 0.1
def fig_0_1():
    w, h = 960, 386
    b = []
    cols = [
        ('可复算', ['给定同一份输入，两个人', '独立计算出同一个数'],
         ['「代码质量分」，算法不公开'], RED),
        ('可比', ['同一项目、同一基线、', '同一质量模型、同一语言族', '之内才允许纵向比较'],
         ['跨项目排名，或照另一个', '项目的分布设定绝对阈值'], TEAL),
        ('可行动', ['超出阈值时，存在明确', '且代价可估的下一步'],
         ['只有排名、没有诊断与', '处方的评分'], INK),
    ]
    x0, cw, gap = 40, 280, 30
    for i, (name, mean, counter, color) in enumerate(cols):
        x = x0 + i * (cw + gap)
        b.append('<rect x="%s" y="70" width="%s" height="214" rx="10" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (x, cw, PAPER, LINE))
        b.append(head(x, 70, cw, 46, [name], color))
        b.append(label(x + 18, 142, '含义', 10.5, FAINT, 'start'))
        b.append(multi(x + cw / 2.0, 166, mean, size=11.5, color=SOFT, lh=19))
        b.append(label(x + 18, 222, '反例', 10.5, FAINT, 'start'))
        b.append(multi(x + cw / 2.0, 246, counter, size=11.5, color=RED, lh=19))
    b.append(band(40, 306, 880, 56, [
        '三条都是必要条件：任何一条不成立，这个量就不该被叫作可度量，只能作为观察记录。',
        '「可行动」这一条较少被讨论，但它决定了读数能不能导向具体动作。'],
        fill='#faf8f3'))
    save('fig-0-1-measurable-definition.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 0.2
def fig_0_2():
    w, h = 980, 430
    b = []
    steps = [
        ('愿望', ['「干净」「可信」「可维护」', '这些词各自指什么？'], '第 1 章'),
        ('结构', ['模块如何划分、依赖如何定向、', '边界如何守住？'], '第 2 章'),
        ('量化', ['什么可以测、怎么测、', '测出来的东西何时会骗人？'], '第 3 章'),
        ('判别', ['哪些组合构成一条缺陷？', '缺陷有多严重？'], '第 4 章'),
        ('制度与工具', ['如何标定、如何门禁、', '如何防止指标被博弈？'], '第 5、6 章'),
    ]
    bw, bh, base = 172, 96, 330
    for i in range(5):
        x = 30 + i * 186
        y = base - i * 50 - bh
        b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="1"/>'
                 % (x, y, bw, base - y, TINT, LINE))
    for i, (t, lines, ch) in enumerate(steps):
        x = 30 + i * 186
        y = base - i * 50 - bh
        fill = RED_BG if i == 0 else (TEAL_BG if i == 4 else WHITE)
        stroke = RED if i == 0 else (TEAL if i == 4 else LINE)
        b.append(box(x, y, bw, bh, '', None, fill=fill, stroke=stroke))
        b.append(txt(x + bw / 2.0, y + 26, t, 13.5, INK, weight='700'))
        b.append(multi(x + bw / 2.0, y + 52, lines, size=10.5, color=SOFT, lh=15))
        b.append(label(x + bw / 2.0, y + bh - 9, ch, 11, FAINT))
        if i < 4:
            b.append(txt(x + bw + 7, y + 18, '›', 20, FAINT, weight='700'))
    b.append(band(30, 348, 920, 60, [
        '五段各自回答一个问题；把它们混在一起谈，是软件工程论述中最常见的失焦方式。',
        '方向性：架构原则并不先于度量而存在，但只有被写成可判定形式的原则才配得上被检查。'],
        fill='#faf8f3'))
    save('fig-0-2-argument-route.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 1.1
def fig_1_1():
    w, h = 960, 440
    b = []
    attrs = [
        ('可用性', ['availability', '减少服务不可用的时间'], False),
        ('可靠性', ['reliability', '减少进入错误状态的机会'], False),
        ('安全性', ['safety（≠ 信息安全）', '不危及人身与财产'], False),
        ('可维护性', ['maintainability', '降低变更的代价'], True),
    ]
    means = [
        ('故障预防', ['fault avoidance', '把易变部分关在抽象之后']),
        ('故障容错', ['fault tolerance', '隔离边界、降级路径']),
        ('故障移除', ['fault removal', '验证与修错']),
        ('故障预测', ['fault prediction', '提前安排变更窗口']),
    ]
    b.append(txt(60, 62, '一组属性', 13, INK, 'start', '700'))
    for i, (t, subs, hi) in enumerate(attrs):
        x = 60 + i * 215
        b.append(card(x, 76, 190, 100, t, subs,
                      fill=(TEAL_BG if hi else WHITE), stroke=(TEAL if hi else LINE),
                      tsize=14.5, lh=16))
    b.append(label(800, 192, '本书承担的一维', 10.5, TEAL))
    b.append(txt(60, 212, '四种手段', 13, INK, 'start', '700'))
    for i, (t, subs) in enumerate(means):
        x = 60 + i * 215
        b.append(card(x, 226, 190, 100, t, subs, fill=WHITE, stroke=LINE, tsize=14.5, lh=16))
    b.append(band(60, 344, 840, 72, [
        '属性与手段是两套划分：前者说系统具备什么，后者说实现靠什么手段做到。',
        '把可维护性列进属性集，是因为系统不能被修改，就不能被修复——可维护性是其余三个属性的放大器。'],
        fill='#faf8f3'))
    save('fig-1-1-dependability.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 1.2
def fig_1_2():
    w, h = 960, 450
    b = []
    chain = [
        ('故障', 'fault', ['导致偏离的根本原因', '设计缺陷、硬件损坏、操作失误']),
        ('错误', 'error', ['偏离正确状态的那个内部状态', '故障已经发生后的表现']),
        ('失效', 'failure', ['对外可见的服务偏离', '系统层面的后果']),
    ]
    works = [
        ('① 预防', ['修上游写入逻辑']),
        ('② 检测', ['加校验、比对、断言']),
        ('③ 兜底', ['让页面优雅显示「暂不可用」']),
    ]
    for i, (cn, en, subs) in enumerate(chain):
        x = 45 + i * 310
        b.append(card(x, 76, 250, 118, cn, [en] + subs, fill=PAPER, stroke=LINE,
                      tsize=16, ssize=11, lh=17))
        if i < 2:
            b.append(arrow(x + 254, 135, x + 306, 135))
    b.append(txt(45, 228, '同一件事的三个落点', 13, INK, 'start', '700'))
    for i, (t, subs) in enumerate(works):
        x = 45 + i * 310
        b.append(card(x, 240, 250, 72, t, subs, fill=WHITE, stroke=LINE, tsize=14, lh=16))
    b.append(band(45, 336, 870, 88, [
        '资源有限时，优先保证「错误可被发现」通常比保证「失效不发生」更划算：错误层的检测代价通常是一次性的。',
        '订单例子：修上游写入逻辑是故障层的预防；加校验、比对、断言是错误层的检测；',
        '让页面优雅显示「订单暂不可用」是失效层的兜底。'],
        fill='#faf8f3'))
    save('fig-1-2-fault-error-failure.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 2.3
def fig_2_3():
    w, h = 960, 430
    b = []
    cols = [
        ('第一档', '可由结构度量较好地逼近', [
            '· 可维护性：内聚、耦合、复杂度、',
            '  依赖方向、封装面',
            '· 可理解性：规模、嵌套深度、',
            '  重复、命名一致性',
            '· 可复用性：抽象度、接口使用情况、',
            '  继承结构',
            '· 可测试性：耦合度、依赖是否可替换、',
            '  状态是否可隔离',
        ], '静态度量'),
        ('第二档', '部分可度量', [
            '· 性能：需要运行期观测；静态度量',
            '  至多给出「可能的复杂度」',
            '· 安全性：可部分依靠静态分析',
            '  （依赖、读写全局状态、暴露面）',
            '  最终取决于部署环境与信任边界',
        ], '静态度量 ＋ 运行期观测'),
        ('第三档', '基本不可由代码结构度量', [
            '· 可用性',
            '· 部署性',
            '· 可运维性',
            '· 可观测性',
            '',
            '这些属性描述运行与运维过程中的',
            '表现，代码结构至多提供先验条件',
        ], '运行与运维观测'),
    ]
    x0, cw, gap = 40, 280, 30
    for i, (k, title, lines, foot) in enumerate(cols):
        x = x0 + i * (cw + gap)
        b.append('<rect x="%s" y="64" width="%s" height="262" rx="10" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (x, cw, PAPER, LINE))
        color = RED if i == 0 else (TEAL if i == 2 else INK)
        b.append(head(x, 64, cw, 58, [k, title], color, size=12))
        b.append(multi(x + 18, 152, lines, size=10.5, color=SOFT, lh=17, anchor='start'))
        b.append('<line x1="%s" y1="286" x2="%s" y2="286" stroke="%s" stroke-width="1"/>'
                 % (x + 18, x + cw - 18, LINE))
        b.append(label(x + 18, 302, '证据来源', 10.5, FAINT, 'start'))
        b.append(txt(x + cw - 18, 302, foot, 10.5, INK, 'end', '600'))
    b.append(band(40, 344, 880, 62, [
        '第二、三档属性的名义不为一档度量提供背书：把一档指标支撑的结论写进「本系统高可用」，',
        '是架构文档中最常见的一种不诚实。'],
        fill='#faf8f3'))
    save('fig-2-3-attribute-measurability.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 3.2
def fig_3_2():
    w, h = 980, 480
    b = []
    b.append(box(415, 60, 150, 52, '规模 Z', None, fill=RED_BG, stroke=RED, tsize=14))
    b.append(box(180, 182, 160, 52, '某度量 X', None, fill=WHITE, stroke=LINE, tsize=14))
    b.append(box(640, 182, 160, 52, '缺陷 Y', None, fill=WHITE, stroke=LINE, tsize=14))
    b.append(path_d('M 460 114 C 430 158, 350 148, 292 178', color=RED))
    b.append(path_d('M 520 114 C 550 158, 630 148, 688 178', color=RED))
    b.append('<line x1="344" y1="208" x2="636" y2="208" stroke="%s" stroke-width="1.5" stroke-dasharray="6 4"/>' % SOFT)
    b.append(label(490, 200, '观测到的相关', 11.5, SOFT))
    b.append(label(490, 228, '可能完全由规模驱动', 11.5, RED))
    b.append(label(490, 266, '度量与缺陷相关，不等于度量解释缺陷。', 12.5, INK, 'middle', '600'))
    panels = [
        ('共线', ['规模会同时推高成员数、复杂度、', '耦合与继承深度；这些度量彼此高度',
                  '相关，联合判据会把同一份信息', '重复计算。'], '读数不可混比'),
        ('控制路径一：归一化', ['把度量除以规模量。', '只消除线性成分，不等价于', '严格的控制。'],
         '支持：这族度量的解释力多来自规模'),
        ('控制路径二：分层', ['按规模把样本分组，组内比较。', '依赖分组本身的正确性。'],
         '支持：结论只在组内成立'),
    ]
    for i, (t, lines, foot) in enumerate(panels):
        x = 40 + i * 305
        b.append('<rect x="%s" y="290" width="290" height="130" rx="10" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (x, PAPER, LINE))
        b.append(txt(x + 16, 318, t, 13, INK, 'start', '700'))
        b.append(multi(x + 16, 346, lines, size=10.5, color=SOFT, lh=16, anchor='start'))
        b.append(label(x + 16, 412, foot, 10, FAINT, 'start'))
    b.append(band(40, 436, 900, 42, ['度量的价值在于它在控制规模之后还剩下什么。'], fill='#faf8f3'))
    save('fig-3-2-confounding.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 4.3
def fig_4_3():
    w, h = 960, 412
    b = []
    levels = [
        ('LOW', '低', '形状可疑', '小', '有限', '#e8d5cf', INK),
        ('MEDIUM', '中', '刚越线', '中', '有限', '#d9aca2', INK),
        ('HIGH', '高', '多个独立的可疑特征同时出现', '大', '较大', '#c47f6e', WHITE),
        ('CRITICAL', '致命', '同上，且违反规模显著', '显著', '严重', RED, WHITE),
    ]
    cw, gap = 215, 20
    for i, (en, cn, ev, scale, impact, color, tcol) in enumerate(levels):
        x = 40 + i * (cw + gap)
        b.append('<rect x="%s" y="64" width="%s" height="232" rx="10" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (x, cw, PAPER, LINE))
        b.append(head(x, 64, cw, 54, [en + '　' + cn], color, size=13))
        b.append(label(x + 16, 142, '证据强度', 10.5, FAINT, 'start'))
        b.append(multi(x + 16, 164, [ev], size=10.5, color=SOFT, lh=16, anchor='start'))
        b.append('<line x1="%s" y1="192" x2="%s" y2="192" stroke="%s" stroke-width="1"/>'
                 % (x + 16, x + cw - 16, LINE))
        b.append(label(x + 16, 216, '违反规模', 10.5, FAINT, 'start'))
        b.append(txt(x + cw - 16, 216, scale, 11, INK, 'end', '600'))
        b.append(label(x + 16, 240, '潜在后果', 10.5, FAINT, 'start'))
        b.append(txt(x + cw - 16, 240, impact, 11, INK, 'end', '600'))
        b.append(label(x + 16, 278, '分档不改变启发式的性质', 10, FAINT, 'start'))
    b.append(band(40, 316, 880, 78, [
        '排序原则是「单位代价所消除的风险」：排序分值 ＝ 严重度 ÷ 估计成本（改动面、回归风险、团队熟悉度）。',
        '严重度只有与处置成本相乘才有意义：严重度不等于处置顺序——最低档往往最容易修，最高档往往最难修。',
        '把严重度直接称作优先级，会丢掉排序所需的信息。'],
        fill='#faf8f3'))
    save('fig-4-3-severity-bands.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 5.3
def fig_5_3():
    w, h = 980, 452
    b = []
    cols = [(40, 170), (170, 400), (400, 700), (700, 940)]
    heads = ['层', '阈值来源', '正确用途', '典型误用']
    for (x1, x2), t in zip(cols, heads):
        b.append(txt((x1 + x2) / 2.0, 56, t, 12.5, INK, 'middle', '700'))
    rows = [
        ('学术基线', 'academic baseline', ['文献给定值', '文献与经验研究中给出的常量'],
         ['看清项目的绝对水位，', '与外部经验对齐'],
         ['把它当作不可协商的规范，', '直接惩罚人']),
        ('项目自适应基线', 'adaptive baseline', ['样本分位数', '被测项目自身分布的分位数'],
         ['看清项目内部的相对结构，', '定位离群者'],
         ['用它做唯一的判据，', '从而看不见整体水位']),
        ('历史基线', 'historical baseline', ['样本分位数', '团队自己积累的快照序列；', '快照次数不足时属工具自定值'],
         ['看清变化，', '防止劣化'],
         ['忽略阈值差异，', '把阈值变化误读为代码变化']),
    ]
    for i, (layer, en, src, use, misuse) in enumerate(rows):
        y = 76 + i * 92
        b.append('<rect x="40" y="%s" width="900" height="84" rx="8" fill="%s" stroke="%s" stroke-width="1"/>'
                 % (y, PAPER if i % 2 == 0 else '#faf8f3', LINE))
        b.append(txt(56, y + 30, layer, 13.5, INK, 'start', '700'))
        b.append(label(56, y + 48, en, 9.5, FAINT, 'start'))
        b.append(txt(186, y + 30, src[0], 11.5, INK, 'start', '600'))
        b.append(multi(186, y + 50, src[1:], size=9.5, color=FAINT, lh=15, anchor='start'))
        b.append(multi(416, y + 30, use, size=11, color=SOFT, lh=17, anchor='start'))
        b.append(multi(716, y + 30, misuse, size=11, color=RED, lh=17, anchor='start'))
    for xv in (170, 400, 700):
        b.append('<line x1="%s" y1="70" x2="%s" y2="352" stroke="%s" stroke-width="1" stroke-dasharray="3 4"/>' % (xv, xv, LINE))
    b.append(band(40, 362, 900, 72, [
        '学术基线与自适应基线应当同时跑：只跑学术基线会得到一堆积告警，只跑自适应基线会得到一份「相对健康」的报告。',
        '三层各自回答不同的问题，不可互相替代：把三者的读数混在一张表里排序，是本节最需要防的一种误用。'],
        fill='#faf8f3'))
    save('fig-5-3-baseline-layers.svg', w, h, '\n'.join(b))


# ---------------------------------------------------------------- 图 6.2
def fig_6_2():
    w, h = 1180, 440
    b = []
    layers = [
        ('证', '这些数字能不能信', '缺则无法被继承', 340, TEAL_BG, TEAL),
        ('权', '多个缺陷如何折成一个结论', '缺则无法排期与设门禁', 460, WHITE, INK),
        ('据', '缺陷在哪里', '缺则报告退化为观察记录', 580, WHITE, INK),
        ('量', '这些事实究竟有多少', '缺则形容词无法被反驳', 700, WHITE, INK),
        ('事实', '系统里究竟有什么', '缺则结论不可证伪', 820, TINT, INK),
    ]
    cx = 450
    y = 56
    for name, q, miss, bw, fill, stroke in layers:
        x = cx - bw / 2.0
        b.append('<rect x="%s" y="%s" width="%s" height="54" rx="8" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (x, y, bw, fill, stroke))
        b.append(txt(x + 18, y + 33, name, 15, stroke if name == '证' else INK, 'start', '700'))
        b.append(txt(cx, y + 33, q, 11.5, SOFT))
        b.append(txt(x + bw - 18, y + 33, miss, 11, FAINT, 'end'))
        y += 60
    b.append(head(900, 96, 250, 44, ['「证」最常被省略'], TEAL, size=12))
    b.append(multi(916, 164, ['多数工具给出结论的同时就停下；', '报告无法被信任，也无法被继承。'],
                   size=10.5, color=SOFT, lh=16, anchor='start'))
    b.append(head(900, 216, 250, 44, ['「权」最常被省略'], INK, size=12))
    b.append(multi(916, 284, ['没有权，缺陷就只剩一个布尔值，', '评审无从讨论优先级，门禁也无从分级。'],
                   size=10.5, color=SOFT, lh=16, anchor='start'))
    b.append(band(40, 368, 1100, 52, [
        '五者之间有依赖顺序，但没有任何一件可以省略：缺一样，结论的效力就从「可复核」退化为「仅供参考」。'],
        fill='#faf8f3'))
    save('fig-6-2-five-layers.svg', w, h, '\n'.join(b))


if __name__ == '__main__':
    fig_0_1()
    fig_0_2()
    fig_1_1()
    fig_1_2()
    fig_2_3()
    fig_3_2()
    fig_4_3()
    fig_5_3()
    fig_6_2()
