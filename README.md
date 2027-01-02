# 可度量的软件架构

原则、度量、坏味道与治理闭环

英文书名：**Measurable Software Architecture** — Principles, Metrics, Code Smells, and the Governance Loop

> 从 Clean Code 与可信性出发，经由架构原则、软件度量、设计坏味道与治理，
> 落到一个可以自动执行的架构分析实现：**ArchAnalyzer**。

本书不打算复述任何一本已有的教科书。它想做的是一件更具体的事：
把「架构好不好」这个长期依赖直觉与口味的判断，**拆成一串可以被测量、被复核、被回归**的量，
再把这些量重新组装成一份可以摆在评审会上的缺陷清单。

全书前五章是**理论**：每一章都独立于任何具体工具而成立，论证只依赖公开文献。
第 6 章是这些理论的**实现**，它说明的是「这样一套分析应当如何被构造出来」，
而不是某个软件的说明书。

## 许可协议

[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)](LICENSE)
[![语言](https://img.shields.io/badge/language-%E4%B8%AD%E6%96%87-blue.svg)](book/)

本作品采用 **[知识共享 署名-非商业性使用 4.0 国际（CC BY-NC 4.0）](LICENSE)** 协议发布。
SPDX 标识：`CC-BY-NC-4.0`。

- **署名（Attribution）**：转载、改编或再分发本作品（含书稿、站点与配图）时，请注明作者与出处，并链接到本仓库。
- **非商业性（NonCommercial）**：不得用于商业目的。
- 协议全文见 [LICENSE](LICENSE)，也可在 <https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans> 查看中文版说明。

## 快速开始

| 形式 | 位置 |
|---|---|
| **在线阅读（GitHub Pages）** | **https://maijun-sec.github.io/MeasurableSoftwareArchitectureBook/** |
| 本地静态站点 | [site/index.html](site/index.html) |
| Markdown 源稿 | [book/](book/) |
| 全书分节目录 | [book/SUMMARY.md](book/SUMMARY.md) |

## 这本书要处理的问题

本书把「架构好不好」这个长期依赖直觉与口味的判断，拆成一串可以被测量、被复核、被回归的量，
再把这些量重新组装成一份可以摆在评审会上的缺陷清单。全书的体例是介绍式的：
每个概念、每条度量、每种做法先讲清楚它是什么、由谁提出、怎么算，再并列陈述各家的口径差别，
最后交代读数时需要注意的地方；分歧之处由读者取舍，本书采用哪一套写成陈述。

与这一体例相配，全书的写法有五条自我约束：

1. **度量要能被第二个人独立复算。** 因此本书对每一个度量都交代三件事：它出自哪一篇论文或
   哪一份工具文档、它的口径是什么、相对文献做了哪些**有意偏离**以及偏离的后果。
2. **坏味道判据给出的是具体问题。** 一条判据的价值在于它能把「这里可能有问题」
   变成一个可执行、可追溯、可下钻的问题，而不是一顶帽子。
3. **架构原则的用法是给出取舍顺序。** 原则的价值不在于被背诵，而在于它能在冲突时指明取舍的次序。
4. **「可信」落到可验证的属性集合上。** 可靠性、可用性与可恢复性、可维护性、安全性这些属性
   应当分别度量、分别给出判据，否则「可信」只是一句形容词。
5. **工具的产出是提问。** 这条贯穿全书，也解释了为什么本书要反复区分描述性数字与规范性判据。

## 目录

- [第 0 章 前言](book/chapters/ch00-preface.md)
- [第 1 章 概念基础：Clean Code、可信性与架构](book/chapters/ch01-concepts.md)
- [第 2 章 架构原则、风格与质量属性](book/chapters/ch02-architecture-principles.md)
- [第 3 章 软件度量：历史、口径与效度](book/chapters/ch03-metrics.md)
- [第 4 章 设计坏味道：目录、批判与诊断](book/chapters/ch04-code-smells.md)
- [第 5 章 架构演化、技术债与治理闭环](book/chapters/ch05-architecture-governance.md)
- [第 6 章 架构分析度量的实现：ArchAnalyzer](book/chapters/ch06-archanalyzer.md)
- [附录 A 参考文献总表](book/chapters/appendix-references.md)
- [附录 B 度量与规则速查表](book/chapters/appendix-lookup.md)

完整的分节目录见 [SUMMARY.md](SUMMARY.md)。

## 各章交付什么

| 章 | 主题 | 读完能带走的 |
|---|---|---|
| 第 0 章 | 前言：评审结论为何难以复核、论证路线与证据链 | 一套可复核的论证要求与阅读路径 |
| 第 1 章 | 概念基础：Clean Code、可信性与架构 | 三组概念的精确边界与它们之间的张力 |
| 第 2 章 | 架构原则、风格与质量属性 | 原则的来源与各家口径；风格与模式的区分；原则到可观测量的映射 |
| 第 3 章 | 软件度量：历史、口径与效度 | 各度量族的口径、文献出处、学术分歧与效度论证 |
| 第 4 章 | 设计坏味道：目录、批判与诊断 | 坏味道目录怎么用、几组实证结果、判据标定与处置绑定 |
| 第 5 章 | 架构演化、技术债与治理闭环 | 演化成本、技术债的两本账、治理模式与门禁代价 |
| 第 6 章 | 架构分析度量的实现 | 事实—量—据—权—证的构造；模型契约与基线工程 |
| 附录 A / B | 参考文献总表与度量规则速查表 | 全书合并后的文献总表；实现侧的全量速查 |

全书正文约 19.5 万字（连同两个附录约 20.4 万），配图 17 张（全部由仓库内的脚本生成），引注文献在附录 A 合并去重后为 134 条（去重键为「题名 + 年份 + 著者 + 文献类型」，同一文献的不同版次与不同文献的同名不同年分别列出）。

## 内部工作区

`.work/` 是本书的内部工作区（审计台账、生成器与中间产物），不参与构建，由 `.bookignore` 排除，**也不随本仓库分发**：其中的 `.work/写作规范与素材索引.md`、`.work/教材体例-v2.md` 等文件是写作过程的底稿，本仓库只保留书稿正文、目录与构建配置。

- `.work/写作规范与素材索引.md`——全书的统一口径底稿（105 个度量 id、十四个学术基线常量、
  29 条规则判定式与实现事实清单）；
- `.work/审计基准与角色定义.md`——终稿的硬约束与 12 个审计角色的定义；
- `.work/r14_r23_裁定.md`——第 14–23 轮审计问题的唯一裁决口径：跨章术语与定义（A1–A13）、
  论证与承诺（B1–B8）、附录（C1–C4）、工具真值（T1–T7）与总则（G1–G8）；
- `.work/audit/`——23 轮独立审计的产出（问题清单，不直接改稿）。前 13 轮覆盖方法学、文献核查、
  结构编辑、术语一致性、深度与语体、读者定位、数据阈值核查、盲审同行、原创性与重复、
  反例与边界、全书贯通、生产排版与学术语体与论证严密性；第 14–23 轮覆盖命题与断言层级、
  可证伪性、概念边界、学习路径、数字与阈值、证据映射、示例与算例、承诺兑现链、
  引文与版权边界，以及终稿整合总审。各轮报告末尾附「处置状态」表；
- `.work/audit/disp-*.md`、`.work/audit/ledger-*.md`——第 14–23 轮的处置台账，
  逐条记录问题编号、处置、摘要与落点；其中 `ledger-chief.md` 是主编对全部未登记条目的最终裁定，
  优先于各章处置日志；
- `.work/audit/sourcing-review.md`——借鉴内容的来源复核记录：判定标准、逐项来源判定、处置结论与校验结果；
- `.work/教材体例-v2.md`——**第 26 轮起的现行体例契约**：面向学生与一线工程师的教材体，
  规定章节骨架（导读·要点·误区·自测题）、概念引入规范、出处三档与密度区间、
  表格与标点规范、坏味道条目的四段模板，以及教材体征禁用清单；
- `.work/体例修订-介绍化.md`——第 25 轮的体例契约（介绍化改写）：改写方向、句式对照表、章节模板、
  各主题应当并列陈述的来源清单、作业纪律、验收口径、波次进度与逐章字数区间的调整理由；
- `.work/final_check.py`——终稿验收脚本，一次扫描违禁词、引注悬空与未引、表号重复与缺援引、越界章号四类问题；
- `.work/finalize.py`——终稿流水线：重生成附录、构建、重建目录并复跑全部校验；
- `.work/extract.py`、`.work/gen_appendix.py`——由实现真值生成附录 B；
- `.work/merge_refs.py`——由各章参考文献小节生成附录 A；
- `.work/metric_en.json`、`.work/rule_zh.json`——度量英文全称与规则出处的对照数据集，供附录 B 生成器取用；
- `.work/check_refs_consistency.py`——跨章参考文献逐字一致性校验；
- `.work/check_density.py`——各章引注密度校验，门槛为 25%（新体例目标区间 25%~35%）；
- `.work/check_chapters.py`、`.work/check_headings.py`、`.work/check_tables.py`——字数、
  标题结构、标识符口径与表格体例的自检脚本；
- `.work/collect_disp.py`、`.work/collect_ids.py`——处置台账的解析与覆盖率核对工具；
- `.work/_作业书_第4章.md`——第 26 轮教材化改写发给作业者的体例契约（四段模板样例、引注纪律、禁用清单）；
- `.work/_merge_out.py`、`.work/_qa_refs.py`——作业产出并稿与逐段引注保全比对。

## 仓库结构

```
book/            Markdown 源稿（GitBook 风格目录结构）
  SUMMARY.md     全书分节目录
  README.md      站点首页（本书导读）
  book.json      书稿元数据（标题、作者、PDF 参数）
  chapters/      七章正文与两个附录
  images/        17 张 SVG 配图（由 tools/ 下的脚本生成）
  styles/        HonKit 主题样式表 website.css（仅用于可选的 PDF 导出）
site/            构建好的静态站点（纯 HTML，入库并由 Actions 部署到 Pages）
tools/
  build_site.py  自建站点生成器与自检脚本
  assets/        站点外壳资源：style.css（版式）与 app.js（主题、目录、搜索）
  figures.py / figures_extra.py   配图生成脚本（SVG）
.github/workflows/pages.yml   构建并发布静态站点到 GitHub Pages
LICENSE          许可协议（CC BY-NC 4.0）
```

## 构建

书稿放在 `book/` 目录，采用 GitBook 风格的目录结构（`book.json` + `SUMMARY.md` + `chapters/`），
站点由仓库内的 Python 生成器直接构建，不依赖任何 Node 工具链：

```bash
pip install -r requirements.txt   # 安装 Markdown 渲染器与语法高亮
python tools/build_site.py        # 构建到 site/ 并自检死链、题注、锚点与图示
npm run serve                     # 本地预览 (http://localhost:8000)
```

生成器在 `tools/build_site.py`，站点外壳（顶栏、左侧章节栏、正文与右侧本页目录、章末翻页、
全书搜索、深浅主题）由 `tools/assets/style.css` 与 `tools/assets/app.js` 给出，
版面结构参照 `binary_analysis` 参照站，配色沿用本书的印章红与青绿。

构建产物在 `site/` 目录，是纯静态 HTML，已随仓库入库，并由 `.github/workflows/pages.yml`
在每次推送后用同一套 Python 脚本重新构建并发布到 GitHub Pages。

如需导出 PDF，仍可使用 HonKit（`npm install && npm run pdf`）；它读取同一份 `book/` 源稿，
与站点构建互不影响。

> **关于 GitBook CLI**：官方 `gitbook-cli` 已停止维护，其 3.2.3 版需从 npm 官方源安装
> （部分镜像源尚未同步该版本）。若需使用它，可执行
> `npm install -g gitbook-cli@3.2.3` 后在项目目录运行 `gitbook serve`；
> `SUMMARY.md` 与 `book.json` 的格式两者通用，正文无需任何改动。

## 写作约定

- 各章末尾附本章参考文献，编号在章内独立；附录 A 给出合并去重后的总表。
- 前五章为纯理论：不出现具体实现的内部标识符、命令行与配置，也不出现具体语言名；
  涉及语言差异之处一律抽象为「语言事实类型」。
- 正文中出现的每一个度量 id、阈值与规则 id，均与实现严格一致；
  凡属实现自行定义的量，正文会明确标注其来源为工具自定义。
- 表格一律按章编号（形如「表 X.Y」），每张表有题注与前置引导语；第 4 章各条坏味道的判据形态、阈值来源类型与度量基础由一张总表（表 4.3）承担。
