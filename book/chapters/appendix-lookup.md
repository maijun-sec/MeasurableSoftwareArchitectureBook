# 附录 B 度量与规则速查表

> 本附录的度量 id、判定式、阈值与设计属性映射由 ArchAnalyzer 仓库的真值文件**自动生成**，逐项与工具实现一致；
> 出处与偏离两列则是对仓库中文文档的转述，其中转述措辞与本书的作用域用语按本书第 1 章 1.4.4 节的四级口径统一。
> 度量的定义、文献出处与有意偏离之处见 [第 3 章](ch03-metrics.md)；
> 坏味道的判据、处方与批判见 [第 4 章](ch04-code-smells.md)。
> 继承族的三个方向：`DIT` 为继承深度（到根的距离），`NDD` 为继承宽度（直接子类数），
> `HIT` 为继承树高度（自身子树的最大层数），`AVG_NDD` 与 `AVG_HIT` 是二者在包内的平均。
> 附录内的表沿用正文的体例：题注编号为「表 B.N」，正文以「（见表 B.N）」援引。
> 表 B.4 等处引用的《度量口径》§0.6–§0.8，指本仓库的《度量口径》（docs/zh/metric-definitions.md）的相应小节；该文档的著录见附录 A。

## B.1 学术基线的十四个常量

阈值住在 `baselines/academic-baseline.yml`，规则文件按 `${常量名}` 引用，十四个常量及其出处如下（见表 B.1）。

**表 B.1 学术基线的十四个常量及其出处**

| 常量 | 值 | 出处 |
|---|---|---|
| `FEW` | 5 | 学术基线：Lanza & Marinescu《Object-Oriented Metrics in Practice》（Springer, 2006）的 FEW=5 |
| `VERY_HIGH` | 47 | 学术基线：同上，VERY_HIGH=47 |
| `TIGHT_COHESION` | 0.333 | 学术基线：同上，TIGHT_COHESION=1/3（本表记作 0.333） |
| `WOC_GOD_CLASS` | 65 | 工具文档：inFusion 帮助文档 v1.8.0 的上帝类判据，WOC>65 |
| `ATFD_FEATURE_ENVY` | 5 | 学术基线：Lanza & Marinescu 2006 的特性依恋判据，ATFD > FEW(=5) |
| `LAA_FEATURE_ENVY` | 0.333 | 学术基线：同上，LAA < 1/3 |
| `CYCLOMATIC_HIGH` | 10 | 学术基线：同上圈复杂度 CYCLO 的高档位 |
| `LOC_BLOB_CLASS` | 1000 | 工具文档：inFusion 帮助文档 v1.8.0 的臃肿类判据，LOC>1000 |
| `DEPTH_HIERARCHY_MAX` | 6 | 学术基线：继承深度上限 6（Lanza & Marinescu 2006） |
| `CPFD_MANY` | 3 | 工具文档：inFusion 帮助文档 v1.8.0 的上帝类判据只写「多 CPFD」而未给数值，3 是本工具自定 |
| `ND_RANGE_LOW` | 0.2 | 学术基线：继承宽度（NDD）的行业区间下界 0.2（inFusion 帮助文档 v1.8.0） |
| `ND_RANGE_HIGH` | 0.6 | 学术基线：继承宽度（NDD）的行业区间上界 0.6（inFusion 帮助文档 v1.8.0） |
| `HIT_RANGE_LOW` | 0.1 | 学术基线：继承深度（HIT）的行业区间下界 0.1（inFusion 帮助文档 v1.8.0） |
| `HIT_RANGE_HIGH` | 0.3 | 学术基线：继承深度（HIT）的行业区间上界 0.3（inFusion 帮助文档 v1.8.0） |

本表的「出处」列是基线文件 `sources` 字段的**中文转述**，与表 B.4 各列的转述约定一致；字段的英文原文在工具仓库的基线文件里，读者若要逐字复核实现，可以对照该文件。

这十四个常量按用途分作三类：规则文件按名引用的七个（`FEW`、`VERY_HIGH`、`TIGHT_COHESION`、`WOC_GOD_CLASS`、`CPFD_MANY`、`LOC_BLOB_CLASS`、`DEPTH_HIERARCHY_MAX`）；报告层按名读取的四个，即继承宽度与继承深度两个比值的行业区间两端（`ND_RANGE_LOW`、`ND_RANGE_HIGH`、`HIT_RANGE_LOW`、`HIT_RANGE_HIGH`），报告按这两个区间给指标金字塔里的比值定状态；判据的学术参照点三个（`ATFD_FEATURE_ENVY`、`LAA_FEATURE_ENVY`、`CYCLOMATIC_HIGH`）。

项目自适应基线（`--baseline adaptive`）把其中三个换成被测项目自身的分位数：
`VERY_HIGH` 取 WMC 的 P90，`FEW` 取类级 ATFD 的 P90，`TIGHT_COHESION` 取 TCC 的 P10；
样本少于 `minSamples = 30` 时回退到学术基线。

> 各度量族的一览表依次为：表 B.2（SIZE 族）、表 B.3（COHESION 族）、表 B.4（COUPLING 族）、表 B.5（INHERITANCE 族）、表 B.6（形态族）、表 B.7（关系族）、表 B.8（跨过程族）、表 B.9（包形态族）、表 B.10（系统族）、表 B.11（类型标记族）、表 B.12（可见性族）；每族的度量 id、中文名、英文全称、档位与出处见对应表。

## B.2 全部 113 个度量 id

各度量按台账的分组分表列出。需要分清两件事：**分组**取自台账的分类，与该度量在判据中所起的**作用域**不是同一个概念——例如 `CLUMP_PARAMS` 在台账里归入包形态族，而使用它的数据泥团判据作用域是类级。

本表覆盖的是工具度量注册表里的全部 113 个不重复度量 id，与台账逐条对应。注册表按**计算器**计数则是 117 个：`cyclo`、`loc`、`nloc`、`max_nesting` 这 4 个 id 同时属于方法作用域与类型作用域，各注册一个计算器，因此计算器数比 id 数多 4。按作用域分，方法作用域 15 个计算器、包作用域 17 个、系统作用域 15 个、类型作用域 70 个。

表中涉及作用域的措辞按本书第 1 章 1.4.4 节的四级口径书写：工具中文文档里的「类型级」对应本书的「类级」，「模块级」对应本书的「包级」。

「档」列取自 ArchAnalyzer 仓库的《度量与坏味道的出处台账》：**文献**指出自一份工具帮助文档、
一篇论文或一本坏味道目录；**派生**指由文献度量算出来的极值、均值或比值，或以某个文献度量为原型的同值形式；
**本工具自定义**指本工具为了落地判据而造的中间量，只允许支撑本身有出处的判据。
`WOC` 一行列为「派生」，是因为本工具的实现取其 WMC 的同值形式（未加 DIT 项，见该行的「本实现的偏离」列），
其文献出处仍记在「出处」列；这一取舍与第 3 章 3.3.2 节、第 6 章 6.1.1 节所登记的有意偏离是同一处。

### B.2.1 SIZE 族

「SIZE 族」的度量 id、中文名、英文全称、档位与文献出处如下（见表 B.2）。

**表 B.2 SIZE 族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `NOM` | 方法数 | Number of Methods | 文献 | Lanza & Marinescu 2006 | 含构造器；Python 的模块函数不在类型上 |
| `NOA` | 属性数（声明的字段数） | Number of Attributes | 文献 | Lanza & Marinescu 2006 | 枚举常量计入属性 |
| `NOPUBM` | 公有方法数 | Number of Public Methods | 文献 | inFusion 帮助文档 v1.8.0（public 方法数；缺陷预测文献中亦作 NPM） | Python 无访问修饰符，可见性按 PEP 8 的命名约定判定：以 `_` 开头的成员不算公开（见 §0.6） |
| `NOM_ACC` | 访问器方法数 | Number of Accessor Methods | 文献 | Lanza & Marinescu 2006 | 访问器识别由前端负责：Java 认 get/set/is/has 与同名无参方法；Python 认 `@property`；C/C++ 认只读写本类一个字段、此外什么都不做的成员：get/set/is/has 命名的，或以它交出的字段命名的（尾下划线写法） |
| `NOM_NONACC` | 非访问器方法数 | Number of Non-Accessor Methods | 文献 | Lanza & Marinescu 2006 | 同上 |
| `WMC` | 加权方法计数 | Weighted Method Count | 文献 | Chidamber & Kemerer 1994 | 含静态方法与构造器 |
| `WMC_SUB` | 子类加权方法计数 | Weighted Method Count Excluding Accessors | 文献 | Lanza & Marinescu 2006（God Class 判据的 WMC_sub） | 同上 |
| `CYCLO` | 圈复杂度 | Cyclomatic Complexity | 文献 | McCabe 1976 | 与 `WMC` 同值，两个名字都给出 |
| `WOC` | 加权类复杂度 | Weight of Class | 派生 | Lanza & Marinescu 2006（God Class 用的 WOC = WMC + DIT） | **本实现只给了 WMC 一半**：未加 DIT 项 |
| `LOC` | 代码行数 | Lines of Code | 文献 | inFusion 指标金字塔（Lanza & Marinescu 2006 提出） | 含声明行与闭合花括号行 |
| `NOC` | 类数 | Number of Classes | 文献 | Henry & Kafura 1981（包内类数） | — |
| `NOC_TREE` | 类树中的类数 | Number of Classes in the Package Tree | 文献 | Henry & Kafura 1981（包内类数） | — |

### B.2.2 COHESION 族

下表列出「COHESION 族」的度量 id、中文名、英文全称、档位与文献出处（见表 B.3）。

**表 B.3 COHESION 族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `TCC` | 紧致类内聚 | Tight Class Cohesion | 文献 | Lanza & Marinescu 2006 | 分母是参与分析的实例方法数（去静态、去构造器）。Kotlin 里编译器为属性写出的访问器会读到它服务的那个属性，因此它和别的成员一样参与配对 |
| `LCC` | 松散类内聚 | Loose Class Cohesion | 文献 | Lanza & Marinescu 2006 | 旧实现只算前两种，LCC 系统性偏低；本实现补齐第三种 uses 关系 |
| `CM_PAIRS` | 内聚方法对数 | Cohesive Method Pairs | 文献 | Lanza & Marinescu 2006（CM 家族） | — |
| `CM` | 内聚度量 | Cohesive Members | 文献 | Lanza & Marinescu 2006（CM） | — |
| `NCM` | 非内聚度量 | Non-Cohesive Members | 文献 | Lanza & Marinescu 2006（NCM） | — |
| `LCOM` | 方法间缺乏内聚（1 − LCC 口径） | Lack of Cohesion in Methods | 派生 | Lanza & Marinescu 2006（LCOM = 1 − LCC 口径） | **不是** Hitz-Montazeri 的 LCOM，也**不是** Briand 的 LCOM\*；为免误导另给 `LCOM_H` |
| `LCOM_H` | 方法间缺乏内聚（层次图口径） | Lack of Cohesion in Methods (Hitz-Montazeri Variant) | 文献 | Hitz & Montazeri 1996 | 与 `NCM` 同源，只是归一化 |

### B.2.3 COUPLING 族

「COUPLING 族」下辖的度量，其 id、中文名、英文全称、档位与文献出处如下（见表 B.4）。

**表 B.4 COUPLING 族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `ATFD` | 访问外部数据量 | Access To Foreign Data | 文献 | Lanza & Marinescu 2006 | 直接读字段与经 getter 读同权 |
| `FDP` | 数据提供者数 | Foreign Data Providers | 文献 | Lanza & Marinescu 2006 | — |
| `LAA` | 属性访问局部性 | Locality of Attribute Access | 文献 | Lanza & Marinescu 2006 | 「自身」含祖先的属性 |
| `CBO` | 耦合对象数 | Coupling Between Objects | 文献 | Chidamber & Kemerer 1994 | **不计入「在别人签名里被点名」**：否则一个到处被用的枚举会得到 100+ 的耦合度，那是使用不是耦合；「有多少人在用我」由 `FANIN` 承担 |
| `FANOUT` | 扇出 | Fan-Out | 文献 | Chidamber & Kemerer 1994 | 与 CBO 的出边口径一致（含 REFER） |
| `FANIN` | 扇入 | Fan-In | 文献 | Chidamber & Kemerer 1994 | 计入 REFER 与 INHERIT：否则只出现在别人签名里的接口会被误判成没人用 |
| `CALLERS` | 调用该方法的不同方法数 | Number of Callers | 本工具自定义 | 本工具自定义 | 语义是「高扇入瓶颈」，**不是**霰弹式修改；后者见类级 `SHARED_ATTRIBUTES`；自由函数也是行为实体，调用成员的自由函数就是它的调用者之一 |
| `EXTERNAL_CALLS` |  |  | 本工具自定义 | 方法调用的外部方法数（口径见《度量口径》§3）；判据的措辞出自 inFusion 帮助文档 v1.8.0 的 Intensive Coupling | 自由函数不算外部方法；前端没能解析出来的调用一律不计入 |
| `EXTERNAL_TYPES` |  |  | 本工具自定义 | 外部调用所集中的类型数（口径见《度量口径》§3）；判据的措辞出自 inFusion 帮助文档 v1.8.0 的 Intensive Coupling | 标准库的类型不是工程的类型，它们的调用同样不计入 |
| `UNUSED_IMPORTS` | 未使用的 import 数 | Number of Unused Imports | 文献 | inFusion 帮助文档 v1.8.0 Unnecessary Coupling 所依据的事实（计数口径见《度量口径》§0.7） | 只有前端能判定，口径见 §0.7；Go 与 C/C++ 不适用 |
| `GAGD` | 访问的全局数据数 | Global Access of Global Data | 文献 | inFusion 帮助文档 v1.8.0 GAGD（Global Access of Global Data）：一个类型读到的不同全局变量数（口径见《度量口径》§0.8） | 只有前端能判定，口径见 §0.8；Java 不适用（没有全局变量） |
| `GLOBAL_ACCESSES` | 访问的全局变量数 | Number of Global Variable Accesses | 本工具自定义 | 一个成员读到的不同全局变量数（口径见《度量口径》§0.8） | 口径见 §0.8；Java 不适用 |
| `CROSS_PACKAGE_GLOBAL_ACCESSES` | 跨包全局变量访问数 | Cross-Package Global Variable Accesses | 本工具自定义 | 一个类型读到的、属于别的包的全局变量数（口径见《度量口径》§0.8）；`GLOBAL_DATA_ACCESS` 判据所依据的事实 | `GLOBAL_DATA_ACCESS` 判据所依据的事实；口径见 §0.8 |
| `AFD` | 平均外部属性访问数 | Average Foreign Data | 文献 | Lanza & Marinescu 2006（God Class 判据） | 分母改为实例方法数，不再是全部成员 |
| `ATFD_MAX` | 最大外部数据访问数 | Maximum Access To Foreign Data | 文献 | Lanza & Marinescu 2006 | — |
| `FDP_MAX` | 最大数据提供者数 | Maximum Foreign Data Providers | 文献 | Lanza & Marinescu 2006 | — |
| `LAA_MIN` | 最小属性访问局部性 | Minimum Locality of Attribute Access | 文献 | Lanza & Marinescu 2006 | — |
| `IF` | 不稳定因子 | Instability Factor | 文献 | Martin 1994（该条著录的卷期页码无法核实，本书不据以著录；本书的出处裁定见本节末段） | — |
| `CE` | 出向耦合 | Efferent Coupling | 文献 | Martin 1994（该条著录的卷期页码无法核实，本书不据以著录；本书的出处裁定见本节末段） | 边来自四类关系（调用/签名/继承/数据），旧实现只来自跨包调用 |
| `CA` | 入向耦合 | Afferent Coupling | 文献 | Martin 1994（该条著录的卷期页码无法核实，本书不据以著录；本书的出处裁定见本节末段） | 同上 |
| `MAX_DEP_IF` | 依赖中的最大不稳定因子 | Maximum Dependency Instability | 派生 | 派生自 IF | −1 使「if ≤ 阈值」在孤立包上不触发 |
| `A` | 抽象度 | Abstractness | 文献 | Martin 1994（该条著录的卷期页码无法核实，本书不据以著录；本书的出处裁定见本节末段） | — |

### B.2.4 INHERITANCE 族

属于「INHERITANCE 族」的度量，id、中文名、英文全称、档位与文献出处如下（见表 B.5）。

**表 B.5 INHERITANCE 族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `DIT` | 继承深度 | Depth of Inheritance Tree | 文献 | Chidamber & Kemerer 1994（深度口径） | Rust 根本没有类继承，没有类型有祖先 |
| `ANCESTORS` | 继承树上的祖先个数 | Number of Ancestors | 本工具自定义 | 本工具自定义 | 同上 |
| `DESCENDANT_RATIO` | 传递后代占包内类型的比 | Descendant Ratio | 本工具自定义 | 本工具自定义 | — |
| `NDD` | 直接子类数 | Number of Direct Descendants | 文献 | Chidamber & Kemerer 1994 | 同上 |
| `HIT` | 继承树高度 | Height of Inheritance Tree | 文献 | Chidamber & Kemerer 1994 | 同上 |
| `AVG_NDD` | 平均直接子类数 | Average Number of Direct Descendants | 文献 | inFusion 指标金字塔（平均继承宽度） | 旧实现是传递后代比值；传递比值另存 `DESCENDANT_RATIO` |
| `AVG_HIT` | 平均继承树高度 | Average Height of Inheritance Tree | 文献 | inFusion 指标金字塔（平均继承深度） | 旧实现取「包内 root 的森林高度」，且有一个随机退化分支，已删 |

### B.2.5 形态族

「形态族」这一族的度量 id、中文名、英文全称、档位与文献出处如下（见表 B.6）。

**表 B.6 形态族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `NPARAM` | 参数数 | Number of Parameters | 文献 | Lanza & Marinescu 2006 | — |
| `NLOC` | 有效代码行数 | Number of Non-Comment Lines of Code | 派生 | 派生自 LOC（去掉空行与注释） | 方法级、类级、系统级三处**统一**为同一个口径（前端统计的 nloc） |
| `MAX_LOC` | 最大代码行数 | Maximum Lines of Code | 派生 | 派生自 LOC | — |
| `AVG_LOC` | 平均代码行数 | Average Lines of Code | 派生 | 派生自 LOC | — |
| `MAX_CYCLO` | 最大圈复杂度 | Maximum Cyclomatic Complexity | 派生 | 派生自 CYCLO（McCabe 1976） | — |
| `AVG_CYCLO` | 平均圈复杂度 | Average Cyclomatic Complexity | 派生 | 派生自 CYCLO（McCabe 1976） | — |
| `MAX_NESTING` | 最大嵌套深度 | Maximum Nesting Depth | 文献 | Lanza & Marinescu 2006 | 嵌套深度由各前端按语法计算 |
| `NSTATIC` | 静态成员数 | Number of Static Members | 本工具自定义 | 本工具自定义 | — |
| `NSTATIC_FIELDS` | 静态字段数 | Number of Static Fields | 本工具自定义 | 本工具自定义 | 补齐「工具类」判据对静态状态的需要 |

### B.2.6 关系族

「关系族」的度量 id、中文名、英文全称、档位与文献出处如下（见表 B.7）。

**表 B.7 关系族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `RFC` | 响应类数 | Response For Class | 文献 | Chidamber & Kemerer 1994 | — |
| `NOO` | 覆盖的方法数 | Number of Overridden Operations | 文献 | Chidamber & Kemerer 1994 | trait 实现里的成员替换掉 trait 里的成员 |
| `NOO_SUPERCLASS` | 覆盖的父类方法数 | Number of Overridden Superclass Operations | 本工具自定义（只数**父类**的覆盖，接口实现不算） | Chidamber & Kemerer 1994 | trait 不是父类 |
| `NIF` |  |  | 文献（度量本身；把抽象类当契约来算的口径由本工具定义） | inFusion 帮助文档 v1.8.0 精神分裂类判据里的「实现的接口数」 | 口径由本工具定义：没有接口的语言（C/C++ 与 Python）把抽象基类当契约，JavaScript 既没有接口也没有抽象类，所以那里的计数恒为 0 |
| `NOI` | 新增的方法数 | Number of Inherited Operations | 文献 | Chidamber & Kemerer 1994 | 承诺被兑现了，承诺里的成员要算 |
| `NNEW` | 新增的成员数 | Number of New Operations | 文献 | Lanza & Marinescu 2006 | 类型自己写的成员 |
| `INHERITED_USED` | 使用的继承成员数 | Number of Used Inherited Attributes | 文献 | Refused Bequest 判据 | 只算数据；操作另用 `INHERITED_OPS_USED` |
| `INHERITED_OPS_USED` | 使用的继承操作数 | Number of Used Inherited Operations | 文献 | Refused Bequest 判据 | 与属性分开，因为「读了父类状态」与「用了父类契约」是两个问题 |
| `ATTR` | 触碰的不同属性数 | Number of Accessed Attributes | 本工具自定义 | 本工具自定义 | — |
| `ACCESSED_TYPES` | 数据来源的类型数 | Number of Accessed Types | 本工具自定义 | 本工具自定义 | 不含继承关系 |
| `CPFD` | 提供外部数据的胶囊数 | Capsules Providing Foreign Data | 文献（度量本身；口径与数字是本工具自定） | inFusion 帮助文档 v1.8.0 God Class 判据（CPFD：提供外部数据的胶囊数）；**「不相关」的读法与阈值 3 是本工具自定的** | 「不相关」的读法与阈值 3 都是本工具自定，见 §10 偏差 16 |
| `DELEGATIONS` | 转交数 | Number of Delegations | 文献 | Fowler 1999（Middle Man） | — |
| `DUP_LINES` | 重复行数 | Number of Duplicated Lines | 文献 | Lanza & Marinescu 2006（Duplicated Code） | 判据是**连续 5 行**的规范化块，不是单行；单行口径会被 `"}` 这类噪声行主导 |
| `DUP_LINES_LOCAL` | 类型内部重复行数 | Number of Duplicated Lines Inside the Type | 本工具自定义 | 本工具自定义 | 类内复制粘贴与跨类复制粘贴分开报 |
| `DUP_LINES_SIBLING` | 兄弟重复行数 | Number of Duplicated Lines in a Sibling Type | 文献（缺陷本身；口径是本工具自定） | inFusion 帮助文档 v1.8.0 兄弟重复（Significant Sibling Duplication）所依据的事实；**计数口径与「兄弟」的读法是本工具自定的** | 三型重复分开报：类内、跨类、兄弟 |
| `DUP_RATIO` | 重复率 | Duplication Ratio | 本工具自定义 | 本工具自定义 | 分母是代码行数，不是去重后的签名数 |
| `CHAIN_LENGTH` | 消息链长度 | Chain Length | 文献 | Lanza & Marinescu 2006（NSD） | 链长 = 链上的调用数，与文献的 NSD 同口径；阈值取 5，比文献基线 4 严一档（见 §9） |
| `INHERITED_FIELDS` | 继承的字段数 | Number of Inheritable Attributes | 文献 | Refused Bequest 判据 | 供判据判断「父类确实有状态」 |
| `INHERITED_MEMBERS` |  |  | 文献（度量本身；读法由本工具定义） | inFusion 帮助文档 v1.8.0 的 Refused Parent Bequest 判据（取比例的那些继承成员）；**「继承成员」的读法由本工具定义** | 契约不算在内：接口带的是承诺而不是实现，它里面没有可继承的东西（见偏差 17）；「继承成员」的读法由本工具定义 |
| `INHERITED_REFUSED` |  |  | 文献（度量本身；口径由本工具定义） | inFusion 帮助文档 v1.8.0 的 Refused Parent Bequest 判据（既没被使用也没被重写的那些成员）；**「使用」的口径由本工具定义** | 继承来的属性被类型成员读过或写过就算被使用，继承来的操作被替换或被调用就算被使用；判据读的是这两个度量的比例，「使用」的口径由本工具定义 |

### B.2.7 跨过程族

下表列出「跨过程族」的度量 id、中文名、英文全称、档位与文献出处（见表 B.8）。

**表 B.8 跨过程族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `ATFD_W` | 加权外部数据访问数 | Weighted Access To Foreign Data | 本工具自定义（加权形式） | 本工具自定义（加权形式）；度量本身见 Hitz & Montazeri 1998；**权重（直访 2 / 访问器 1）是本工具的约定，没有可核到的出处**（本轮核实：Crossref 与 Springer Link 两个索引都查不到此前引用的 Berg & Zazworka 2012） | **权重是本工具的约定**：直访 2 / 访问器 1。**本轮核实**：此前引用的 Berg & Zazworka 2012（HITZ/METRIC）在 Crossref 与 Springer Link 两个文献索引里都查不到（对照检索有效），作者首字母也与可查记录不符，因此该引用撤下；无任何规则使用此度量 |
| `CLIENT_CLASSES` | 客户类数 | Number of Client Classes | 文献 | Lanza & Marinescu 2006（Divergent Change） | 作为「有多少种客户端」的代理指标 |
| `INDIRECT_DEPS` | 间接依赖数 | Number of Indirect Dependencies | 本工具自定义 | 本工具自定义 | 跨过程耦合的度量，CBO/FANOUT 都是一阶的 |
| `UNUSED_MEMBERS` | 未使用的成员数 | Number of Unused Members | 文献 | Fowler 1999（Speculative Generality） | 重写与访问器不算「没人用」 |
| `RECURSIVE` | 是否递归 | Recursive Flag | 本工具自定义 | 本工具自定义 | 递归是调用图里环的起点 |
| `AFFECTED_CALLERS` | 调用本类型成员的成员数 | Number of Affected Callers | 本工具自定义 | 本工具自定义 | 「改这里要动几处」 |
| `SHARED_ATTRIBUTES` | 共享的属性数 | Number of Shared Attributes | 文献 | Fowler 1999（Shotgun Surgery） | 类级判据；Fowler 意义上的「改一处要动多处」 |

### B.2.8 包形态族

「包形态族」下辖的度量，其 id、中文名、英文全称、档位与文献出处如下（见表 B.9）。

**表 B.9 包形态族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `D` | 主序列距离 | Distance from the Main Sequence | 文献 | Martin《Agile Software Development》(2002) 的主序列距离（Distance from the Main Sequence） | 偏离主序列的距离 |
| `MIF` | 包不稳定因子 | Modified Instability Factor | 本工具自定义 | 本工具自定义（**没有可核到的出处，已定案**；按 Martin 1994 的 `I = Ce/(Ce+CA)` 写，本度量等于 `1/(1+类型数/(CE+CA))`）（该条著录的卷期页码无法核实，本书不据以著录；本书的出处裁定见本节末段） | **没有可核到的出处，已定案**：第三轮检索（Crossref、Springer Link、arXiv，对照检索均有效）仍未找到可引用的原文。按 Martin 1994 的 `I = Ce / (Ce + CA)` 写，本度量等于 `1 / (1 + 类型数 / (CE + CA))`，即「按包归一化的不稳定度」；另 MOOD 家族里 `MIF` 指 Method Inheritance Factor，缩写有歧义。按工具自定义声明 |
| `PACKAGE_LOC` | 包内代码行数 | Package Lines of Code | 本工具自定义 | 本工具自定义 | — |
| `PACKAGE_CYCLO` | 包内圈复杂度 | Package Cyclomatic Complexity | 本工具自定义 | 本工具自定义 | — |
| `PACKAGE_ATTRIBUTES` | 包内字段数 | Package Attribute Count | 本工具自定义 | 本工具自定义 | 包内各类型的字段数（含全局变量）；模块的「数据」那一半：包里持有什么 |
| `PACKAGE_METHODS` | 包内方法数 | Package Method Count | 本工具自定义 | 本工具自定义 | 包内各类型的方法数（含自由函数）；模块的「行为」那一半：包做什么 |
| `DUP_LINES_PACKAGE` |  |  | 本工具自定义 | 本工具自定义 | 重复块必须写在两个不同的包里；留在同一个包里的复制是那些类型自己的重复，由 `DUPLICATED_CODE` 报 |
| `CLUMP_PARAMS` | 泥团参数数 | Clump Parameters | 文献 | Lanza & Marinescu 2006（Data Clumps） | 排除普遍类型；门槛为「≥3 个 owner」；细节见 §9 |

### B.2.9 系统族

属于「系统族」的度量，id、中文名、英文全称、档位与文献出处如下（见表 B.10）。

**表 B.10 系统族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `SYS_TYPES` | 系统类型数 | System Number of Types | 派生 | 派生自 Overview Pyramid 的类数与包数 | — |
| `SYS_PACKAGES` | 系统包数 | System Number of Packages | 派生 | 派生自 Overview Pyramid 的包数 | Rust 有 crate 根模块，程序的两个模块之上还有一层 |
| `SYS_METHODS` | 系统方法数 | System Number of Methods | 派生 | 派生自 Overview Pyramid 的方法数 | — |
| `SYS_FREE_FUNCTIONS` | 自由函数数 | System Number of Free Functions | 派生 | 派生自 Overview Pyramid 的方法数（自由函数单列） | — |
| `SYS_GLOBALS` | 全局变量数 | System Number of Global Variables | 派生 | 派生自 Overview Pyramid 的方法数（全局变量单列） | Rust 的模块计数器是 `static`，Java 的是某个类型的静态属性 |
| `SYS_LOC` | 系统代码行数 | System Lines of Code | 派生 | 派生自 Overview Pyramid 的代码行数 | — |
| `SYS_NLOC` | 系统有效代码行数 | System Non-Comment Lines of Code | 派生 | 派生自 NLOC | — |
| `SYS_COMPLEXITY` | 系统圈复杂度总量 | System Cyclomatic Complexity | 派生 | 派生自 Overview Pyramid 的圈复杂度总量 | — |
| `SYS_AVG_COMPLEXITY` | 平均圈复杂度 | System Average Cyclomatic Complexity | 派生 | 派生自 Overview Pyramid 的圈复杂度均值 | — |
| `SYS_ABSTRACTNESS` | 抽象类型占比 | System Abstractness | 派生 | 派生自 Overview Pyramid 的抽象类型占比 | Java 有抽象类，Rust 没有 |
| `SYS_AVG_FANOUT` | 平均扇出 | System Average Fan-Out | 派生 | 派生自 Overview Pyramid 的扇出 | — |
| `SYS_CALLS` | 调用总数 | System Number of Calls | 派生 | 派生自 Overview Pyramid 的调用数 | — |
| `SYS_DUPLICATION` | 系统重复率 | System Duplication Ratio | 文献 | Lanza & Marinescu 2006 | 块口径（连续 5 行），不是单行口径；包的自由函数也是系统的代码，自由函数的主人就是它的包，写在两个主人（两个类型或两个包）手里的块算复制 |
| `SYS_TYPE_DEPS` | 类型依赖数 | System Number of Type Dependencies | 派生 | 派生自模型的依赖关系 | 边来自模型的四类关系（含继承） |
| `SYS_PACKAGE_DEPS` | 包依赖数 | System Number of Package Dependencies | 派生 | 派生自模型的依赖关系 | 边来自四类关系 |

### B.2.10 类型标记族

「类型标记族」这一族的度量 id、中文名、英文全称、档位与文献出处如下（见表 B.11）。

**表 B.11 类型标记族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `IS_INTERFACE` | 是否接口 | Is Interface | 派生 | 类型种别标记（结构性谓词，不是度量） | — |
| `IS_ABSTRACT` | 是否抽象类 | Is Abstract | 派生 | 类型种别标记（结构性谓词，不是度量） | — |
| `IS_ENUM` | 是否枚举 | Is Enum | 派生 | 类型种别标记（结构性谓词，不是度量） | — |
| `IS_STRUCT` | 是否结构体 | Is Struct | 派生 | 类型种别标记（结构性谓词，不是度量） | — |
| `IS_EXPORTED` | 是否对外导出 | Is Exported | 本工具自定义 | 是否对外导出（1 / 0；前端读 `export` 修饰符，见《度量口径》§0.6） | TypeScript / JavaScript / ArkTS 三个前端与 Rust 前端填它（读 `export` 修饰符与 `pub` 关键字），其余语言恒为 0 |

### B.2.11 可见性族

「可见性族」的度量 id、中文名、英文全称、档位与文献出处如下（见表 B.12）。

**表 B.12 可见性族度量一览**

| id | 名称 | 英文全称 | 档 | 出处 | 本实现的偏离 |
|---|---|---|---|---|---|
| `NPA` | 公有属性数 | Number of Public Attributes | 文献 | 缺陷预测文献的 NPA（公开属性数；Lanza & Marinescu 2006 的目录中作 NOPA） | 可见性由前端判定，口径见 §0.6 |

包级几何的六个度量在本工具的出处台账里记作「Martin 1994」，其中 `MIF` 已被台账定案为**本工具自定义、且没有可核到的出处**（台账记载已检索过 Crossref、Springer Link 与 arXiv）。本书不单列「Martin 1994」这一条著录：本轮核对时 Crossref 无匹配、DBLP 返回反爬拦截、OpenAlex 与 Semantic Scholar 返回速率限制，其卷期页码无法核实，按本书「查不到即写无法核实」的纪律不予引用。本书对同一组几何量的出处裁定是：稳定抽象原则取自 Martin 1979，主序列的参数化形式取自 Martin 2002，见第 2 章 2.3.1 节与第 3 章 3.8 节。

## B.3 全部 38 类规则

九份语言规则集里的规则 id 合计 **37 类**（各语言的条数见表 B.15），架构层另有 `CYCLIC_DEPENDENCIES`，合计 **38 类**。

这 38 类规则的作用域、判定式、严重度、权重与所涉设计属性如下（见表 B.13）。

**表 B.13 全部规则及其判定式**

| id | 名称 | 作用域 | 判定式 | 严重度 | 权重 | 设计属性 |
|---|---|---|---|---|---|---|
| `GOD_CLASS` | God Class | TYPE | `wmc >= ${VERY_HIGH} and afd > ${FEW} and tcc < ${TIGHT_COHESION}` | MEDIUM | 1.0 | [COHESION, COUPLING, SIZE_COMPLEXITY] |
| `GOD_CLASS_INFUSION` | God Class (inFusion form) | TYPE | `woc > ${WOC_GOD_CLASS} and tcc < ${TIGHT_COHESION} and cpfd >= ${CPFD_MANY}` | MEDIUM | 1.0 | [COHESION, COUPLING, SIZE_COMPLEXITY] |
| `BLOB_CLASS` | Blob Class | TYPE | `loc > ${LOC_BLOB_CLASS} and cyclo > 100` | MEDIUM | 0.7 | [SIZE_COMPLEXITY] |
| `DATA_CLASS` | Data Class | TYPE | `noa >= 3 and nom_acc >= 4 and nom_nonacc <= 2 and wmc_sub <= 3` | LOW | 0.4 | [ENCAPSULATION] |
| `SCHIZOPHRENIC_CLASS` | Schizophrenic Class | TYPE | `tcc < 0.2 and nif > 1 and client_classes > 2` | MEDIUM | 0.8 | [COHESION, COUPLING] |
| `DISTORTED_HIERARCHY` | Distorted Hierarchy | TYPE | `dit > ${DEPTH_HIERARCHY_MAX} or ndd > 10` | MEDIUM | 0.6 | [HIERARCHIES] |
| `UNNECESSARY_COUPLING` | Unnecessary Coupling | TYPE | `unused_imports >= 1` | LOW | 0.3 | [COUPLING] |
| `UNDERUTILIZED_INTERFACE` | Underutilized Interface | TYPE | `is_interface == 1 and fanin == 0 and nom >= 1` | LOW | 0.3 | [ENCAPSULATION] |
| `EXCESSIVE_COUPLING` | Excessive Coupling | TYPE | `cbo > 20` | MEDIUM | 0.7 | [COUPLING] |
| `DATA_CLUMPS` | Data Clumps | TYPE | `clump_params >= 2` | MEDIUM | 0.8 | [COUPLING, ENCAPSULATION] |
| `REFUSED_BEQUEST` | Refused Bequest | TYPE | `ancestors >= 1 and inherited_members > 0 and inherited_refused / inherited_members > 0.5` | MEDIUM | 0.9 | [HIERARCHIES, COHESION] |
| `TRADITION_BREAKER` | Tradition Breaker | TYPE | `noo_superclass >= 1 and nnew == 0` | LOW | 0.4 | [HIERARCHIES] |
| `MIDDLE_MAN` | Middle Man | TYPE | `nom >= 2 and delegations >= nom - 1` | LOW | 0.4 | [COHESION] |
| `UTILITY_CLASS` | Utility Class | TYPE | `nom >= 3 and nstatic == nom and noa == 0` | LOW | 0.3 | [COHESION] |
| `DUPLICATED_CODE` | Duplicated Code | TYPE | `dup_lines >= 10` | MEDIUM | 0.9 | [SIZE_COMPLEXITY, COHESION] |
| `SIGNIFICANT_SIBLING_DUPLICATION` | Significant Sibling Duplication | TYPE | `dup_lines_sibling >= 10` | MEDIUM | 0.8 | [SIZE_COMPLEXITY, COHESION, HIERARCHIES] |
| `SIGNIFICANT_INTERNAL_DUPLICATION` | Significant Internal Duplication | TYPE | `dup_lines_local >= 10` | MEDIUM | 0.8 | [SIZE_COMPLEXITY, COHESION] |
| `DIVERGENT_CHANGE` | Divergent Change | TYPE | `nom >= 8 and client_classes >= 5` | MEDIUM | 0.8 | [COHESION, SIZE_COMPLEXITY] |
| `SPECULATIVE_GENERALITY` | Speculative Generality | TYPE | `nom >= 8 and unused_members >= 5` | LOW | 0.4 | [SIZE_COMPLEXITY] |
| `SHOTGUN_SURGERY` | Shotgun Surgery | TYPE | `shared_attributes >= 2 and noa >= 3` | MEDIUM | 0.9 | [COUPLING, COHESION] |
| `EXPOSED_STATE` | Exposed State | TYPE | `is_interface == 0 and is_enum == 0 and noa == npa and nom <= 2 and npa >= 3` | MEDIUM | 0.6 | [ENCAPSULATION] |
| `FEATURE_ENVY` | Feature Envy | METHOD | `fdp <= ${FEW} and atfd > ${FEW} and laa < ${TIGHT_COHESION}` | MEDIUM | 1.0 | [COUPLING, COHESION] |
| `INTENSIVE_COUPLING` | Intensive Coupling | METHOD | `external_calls > 10 and external_types <= 3` | MEDIUM | 0.8 | [COUPLING] |
| `LONG_METHOD` | Long Method | METHOD | `loc > 80` | LOW | 0.4 | [SIZE_COMPLEXITY] |
| `BLOB_OPERATION` | Blob Operation | METHOD | `cyclo > ${CYCLOMATIC_HIGH} and loc > 40` | MEDIUM | 0.8 | [SIZE_COMPLEXITY] |
| `COMPLEX_METHOD` | Complex Method | METHOD | `cyclo > 20` | LOW | 0.4 | [SIZE_COMPLEXITY] |
| `LONG_PARAMETER_LIST` | Long Parameter List | METHOD | `nparam > 5` | LOW | 0.4 | [COUPLING, ENCAPSULATION] |
| `MESSAGE_CHAINS` | Message Chains | METHOD | `chain_length >= 5` | MEDIUM | 0.8 | [COUPLING, ENCAPSULATION] |
| `DEEP_NESTING` | Deep Nesting | METHOD | `max_nesting >= 4` | MEDIUM | 0.7 | [SIZE_COMPLEXITY, COHESION] |
| `SAP_BREAKER` | SAP Breaker | PACKAGE | `ce + ca > 0 and abs(a + if - 1) > 0.3` | MEDIUM | 1.0 | [COUPLING, ENCAPSULATION] |
| `UNSTABLE_DEPENDENCIES` | Unstable Dependencies | PACKAGE | `ce + ca > 0 and if <= max_dep_if` | MEDIUM | 0.5 | [COUPLING] |
| `SIGNIFICANT_EXTERNAL_DUPLICATION` | Significant External Duplication | PACKAGE | `dup_lines_package >= 10` | MEDIUM | 0.8 | [SIZE_COMPLEXITY, COHESION] |
| `GOD_MODULE` | God Module | PACKAGE | `package_cyclo >= 470 ` | MEDIUM | 1.0 | [SIZE_COMPLEXITY] |
| `BLOB_MODULE` | Blob Module | PACKAGE | `package_loc > ${LOC_BLOB_CLASS} and package_cyclo > 100` | MEDIUM | 0.7 | [SIZE_COMPLEXITY] |
| `DATA_MODULE` | Data Module | PACKAGE | `package_attributes >= 3 and package_methods == 0 ` | LOW | 0.4 | [ENCAPSULATION] |
| `SCHIZOPHRENIC_MODULE` | Schizophrenic Module | PACKAGE | `ca >= 5 and ce >= 5` | MEDIUM | 0.8 | [COUPLING, COHESION] |
| `GLOBAL_DATA_ACCESS` | Global Data Access | TYPE | `cross_package_global_accesses >= 1` | MEDIUM | 0.4 | COUPLING |
| `CYCLIC_DEPENDENCIES` | Cyclic Dependencies | ARCHITECTURE | `minCycleSize >= 2` | HIGH | 3.0 | COUPLING |

表 B.13 的「作用域」列沿用工具规则文件的原始取值（`METHOD`、`TYPE`、`PACKAGE`、`ARCHITECTURE`）。按本书第 1 章 1.4.4 节统一的作用域四级，对应关系是：`METHOD` 对方法级、`TYPE` 对类级、`PACKAGE` 对包级、`ARCHITECTURE` 对系统级。本书全书只用这四个名称指作用域。

## B.4 每条规则的出处与阈值出处

**缺陷出处**回答「这条缺陷确实存在吗」，**阈值出处**回答「多算才算」。两者是两件事，分别记。

每条规则的缺陷出处与阈值出处分列如下（见表 B.14）。

**表 B.14 规则的缺陷出处与阈值出处**

| id | 缺陷出处 | 阈值出处 |
|---|---|---|
| `GOD_CLASS` | Lanza & Marinescu《Object-Oriented Metrics in Practice》（Springer, 2006）的上帝类判据；inFusion 帮助文档 v1.8.0 的 God Class 条目 | 学术基线（baselines/academic-baseline.yml）：VERY_HIGH=47、FEW=5、TIGHT_COHESION=1/3（Lanza & Marinescu 2006） |
| `GOD_CLASS_INFUSION` | inFusion 帮助文档 v1.8.0 的 God Class 判据（CPFD 多 ∧ WOC > 65 ∧ TCC < 1/3） | 学术基线：WOC_GOD_CLASS=65、TIGHT_COHESION=0.333（均出自 inFusion 帮助文档）；CPFD_MANY=3（文档只写「多」，数值由本工具自定）；本工具的 WOC 等同于 WMC（不含 DIT 项，见《度量口径》第 10 节偏离 2） |
| `BLOB_CLASS` | inFusion 帮助文档 v1.8.0 的 Blob Class（体量大、圈复杂度高、嵌套深） | 学术基线：LOC_BLOB_CLASS=1000；圈复杂度门限由本工具标定 |
| `DATA_CLASS` | inFusion 帮助文档 v1.8.0 的 Data Class（轻量类型、取值器与设值器或公开属性居多、复杂度低、引用多） | getter 门槛 3 依 PMD 的同名规则，其余按语言由本工具标定 |
| `SCHIZOPHRENIC_CLASS` | inFusion 帮助文档 v1.8.0 的 Schizophrenic Class（内聚低、接口多、不同调用方各自使用） | 本工具标定（inFusion 未给数字） |
| `DISTORTED_HIERARCHY` | inFusion 帮助文档 v1.8.0 的 Distorted Hierarchy（继承过窄或过深） | 学术基线：DEPTH_HIERARCHY_MAX=6（该常量的可引出处以基线文件所记为准） |
| `UNNECESSARY_COUPLING` | inFusion 帮助文档 v1.8.0 的 Unnecessary Coupling（在有导入语义的语言里：文件中引入而无人使用的导入） | 结构性判据，无阈值：出现一个无人使用的导入即记一条 |
| `UNDERUTILIZED_INTERFACE` | inFusion 帮助文档 v1.8.0 的 Underutilized Interface（对外暴露却几乎无人使用） | 本工具标定（inFusion 未给数字） |
| `EXCESSIVE_COUPLING` | inFusion 帮助文档 v1.8.0 的条目（规则文件记为 Intensive Coupling）：调用外部方法很多，且集中在少数几个类 | 本工具标定（inFusion 未给数字） |
| `DATA_CLUMPS` | Lanza & Marinescu《Object-Oriented Metrics in Practice》（Springer, 2006）的 Data Clumps；Fowler《Refactoring》的 Data Clumps | 工具自定值：文献给的是项集大小 2 至 4、支持度至少 3；本工具标定的是「同一组参数出现在多少个成员里」这一口径，生效值为 2。该生效值不在学术基线文件的十四个常量之内 |
| `REFUSED_BEQUEST` | inFusion 帮助文档 v1.8.0 的 Refused Parent Bequest；Fowler《Refactoring》的 Refused Bequest | 本工具标定（inFusion 未给数字） |
| `TRADITION_BREAKER` | inFusion 帮助文档 v1.8.0 的 Tradition Breaker；Fowler《Refactoring》 | 本工具标定（inFusion 未给数字） |
| `MIDDLE_MAN` | Fowler《Refactoring》的 Middle Man（几乎每个方法都转发给另一个类） | 本工具标定（Fowler 未给数字） |
| `UTILITY_CLASS` | Fowler《Refactoring》中 Utility Function 的类级形态；PMD 的 UseUtilityClass 规则 | 本工具标定（Fowler 与 PMD 均未给数字） |
| `DUPLICATED_CODE` | Lanza & Marinescu 2006 的 Duplicated Code；inFusion 帮助文档 v1.8.0 的三类重复（类内、跨类、兄弟之间）；Fowler《Refactoring》的 Duplicated Code | 本工具标定：重复块按连续 5 行归一，门槛 10 行 |
| `SIGNIFICANT_SIBLING_DUPLICATION` | inFusion 帮助文档 v1.8.0 三类重复之一的 Significant Sibling Duplication；Lanza & Marinescu 2006 的 Duplicated Code（跨类的重复） | 本工具标定：重复块定义同上（连续 5 行归一），门槛 10 行；「兄弟」指共享同一直接父类的类型，该读法由本工具定义 |
| `SIGNIFICANT_INTERNAL_DUPLICATION` | Significant Internal Duplication of the inFusion help documentation v1.8.0 (the code that is written twice inside one class); Duplicated Code of Lanza & Marinescu 2006 | Calibrated by this tool: the same definition as DUPLICATED_CODE (a duplicated block is a normalised block of five consecutive lines, the threshold is ten lines) |
| `DIVERGENT_CHANGE` | Fowler《Refactoring》的 Divergent Change（一个类因不同原因、以不同方式变化） | 本工具标定（Fowler 未给数字） |
| `SPECULATIVE_GENERALITY` | Fowler《Refactoring》的 Speculative Generality（为一个永远不会到来的需求保留抽象） | 本工具标定（Fowler 未给数字） |
| `SHOTGUN_SURGERY` | Fowler《Refactoring》的 Shotgun Surgery；inFusion 帮助文档 v1.8.0 的 Shotgun Surgery | 本工具标定（inFusion 未给数字） |
| `EXPOSED_STATE` | The exposed state of the Data Class family of the inFusion help documentation v1.8.0: a type that hands out every attribute it has instead of keeping it and offering accessors for it | Calibrated by this tool for Java on the public API of the JDK 25: the smallest number of public attributes at which the criterion reports at most two percent of the types of that project is 3 (it reports 5 of the 2 778 types). The shape of the criterion (every attribute public, at most two methods, no interface and no enum) is the one of the candidate of the gap list: the properties of an interface are a promise and the constants of an enum are not state |
| `FEATURE_ENVY` | Lanza & Marinescu《Object-Oriented Metrics in Practice》（Springer, 2006）的 Feature Envy（inFusion 与 iPlasma 用的是同一判据） | 学术基线：FEW=5、TIGHT_COHESION=1/3（Lanza & Marinescu 2006）。规则文件的括注写作「LAA=1/3」，而基线中并无名为 LAA 的常量，那个数以 TIGHT_COHESION 与 LAA_FEATURE_ENVY 两个名字存在 |
| `INTENSIVE_COUPLING` | inFusion 帮助文档 v1.8.0 的 Intensive Coupling 条目 | 本工具标定（inFusion 未给数字） |
| `LONG_METHOD` | Fowler《Refactoring》的 Long Method | 本工具按该语言的行宽标定 |
| `BLOB_OPERATION` | Blob Operation of the inFusion help documentation v1.8.0 (a method that is long and complicated at the same time) | Academic baseline (baselines/academic-baseline.yml): CYCLOMATIC_HIGH=10 (the high band of the cyclomatic complexity of Lanza & Marinescu 2006); the length of 40 lines is calibrated by this tool (half of the 80 lines at which a method of this language counts as long, so that the blob operation is found before the single limits are reached) |
| `COMPLEX_METHOD` | Lanza & Marinescu《Object-Oriented Metrics in Practice》（Springer, 2006）的圈复杂度 CYCLO；PMD 的 CyclomaticComplexity 规则 | 学术基线：CYCLOMATIC_HIGH=10；本工具取更严的 20 |
| `LONG_PARAMETER_LIST` | Fowler《Refactoring》的 Long Parameter List；Lanza & Marinescu《Object-Oriented Metrics in Practice》（Springer, 2006） | 本工具标定（Fowler 与文献均未给数字） |
| `MESSAGE_CHAINS` | Fowler《Refactoring》的 Message Chains；inFusion 帮助文档 v1.8.0 的 Message Chains 条目 | 工具自定值：文献给的是链长大于 3，本工具取 5。该生效值不在学术基线文件的十四个常量之内 |
| `DEEP_NESTING` | inFusion 帮助文档 v1.8.0 的 Blob Class 判据中的深层嵌套部分；Fowler《Refactoring》的 Long Method | 本工具按语言标定 |
| `SAP_BREAKER` | Martin《Design Principles and Code Packages》（1979）的稳定抽象原则（SAP）；inFusion 帮助文档 v1.8.0 的 SAP Breaker 条目 | 工具自定值：容差 0.3（inFusion 帮助文档 v1.8.0）。该生效值不在学术基线文件的十四个常量之内 |
| `UNSTABLE_DEPENDENCIES` | Martin《Design Principles and Code Packages》（1979）的稳定依赖原则（SDP）；inFusion 帮助文档 v1.8.0 的 Unstable Dependencies 条目 | 结构性判据，无阈值 |
| `SIGNIFICANT_EXTERNAL_DUPLICATION` | Significant External Duplication of the inFusion help documentation v1.8.0 (the code that two packages write twice); Duplicated Code of Lanza & Marinescu 2006 | Calibrated by this tool: the same definition as DUPLICATED_CODE (a duplicated block is a normalised block of five consecutive lines, the threshold is ten lines); the reading of 'external' (the block is written in two different packages) is defined by this tool |
| `GOD_MODULE` | The God Class criterion of Lanza & Marinescu, Object-Oriented Metrics in Practice (Springer, 2006), read at the granularity of the module: a module that carries the behaviour of ten god classes; God Module of the inFusion help documentation v1.8.0 | The anchor of the criterion is the threshold of the god class of the academic baseline (baselines/academic-baseline.yml): VERY_HIGH=47, and the module carries ten of them. The reading of the module is the package of the model, and it is defined by this tool: the model holds no module of its own |
| `BLOB_MODULE` | Blob Class of the inFusion help documentation v1.8.0 (a large body + a high cyclomatic complexity), read at the granularity of the module | Academic baseline (baselines/academic-baseline.yml): LOC_BLOB_CLASS=1000; the threshold of the complexity is the one of the criterion of the class |
| `DATA_MODULE` | Data Module of the inFusion help documentation v1.8.0 (exposes too much data + implements too little itself + too low complexity), read at the granularity of the module | The threshold of the data class of PMD (three attributes) at the granularity of the module; the reading of the module is the package of the model - a package that holds constants and no behaviour - and it is defined by this tool |
| `SCHIZOPHRENIC_MODULE` | Schizophrenic Module of the inFusion help documentation v1.8.0 (a module that many other modules use and that depends on many other modules as well), read at the granularity of the package | Calibrated by this tool: the criterion of inFusion (many modules on both sides) reads the module, and the model holds no module, so the number of the modules that use the package is the number of the packages that depend on it and the number of the modules it uses is the number of the packages it depends on. Five packages on both sides is the smallest number that does not fire on every leaf of a directory shaped project |
| `GLOBAL_DATA_ACCESS` | inFusion 帮助文档 v1.8.0 的 GAGD 族（Global Access of Global Data） | 结构判定，无阈值 |
| `CYCLIC_DEPENDENCIES` | 本工具自定义：包依赖图上的有向环 | 结构判定，环长下限 2（minCycleSize >= 2），无阈值来源 |

表中两列是规则文件 `source` 与 `thresholdSource` 两个字段的**中文转述**，供读者按语义查阅；字段的英文原文在工具仓库的规则文件里，读者若要逐字复核实现，可以对照该文件。转述遵循三条约定：学术基线常量与工具自定值分开陈述；工业帮助文档一律写作「inFusion 帮助文档 v1.8.0」；凡数值由本工具自行标定的，一律注明「本工具标定」，凡工业文档只给出区间或定性描述（如「several」「many」）的，注明其数值不在表 B.1 的十四个常量之内。

表中有两处需要特别说明。其一，`FEATURE_ENVY` 的阈值出处在规则文件里写作「FEW=5, LAA=1/3」，而基线文件中并没有名为 `LAA` 的常量：那个数实际以 `TIGHT_COHESION=0.333` 与 `LAA_FEATURE_ENVY=0.333` 两个名字存在，作用的是同一个 1/3。其二，`DEPTH_HIERARCHY_MAX=6` 在基线文件的出处栏记为 Lanza & Marinescu 2006，规则文件的括注则写作「research says that a human mind does not hold more than six levels」；后者是一句没有出处的转述，不构成文献引用，该常量的可引出处以基线文件为准。

表中另有三行的来源类型需要按本书的口径说明。规则文件的 `thresholdSource` 字段把 `DATA_CLUMPS`、`MESSAGE_CHAINS`、`SAP_BREAKER` 三条写作学术基线，但它们的生效值——参数集大小 2、链长 5、容差 0.3——都不在学术基线文件的十四个常量之内：学术资料给出的是「项集大小 2 至 4、支持度至少 3」「链长大于 3」这类区间与下限，落到本工具的生效值是本工具自行标定的。因此本表的「阈值出处」列与第 4 章表 4.3 的「阈值来源类型」列对这三行一律标作**工具自定值**，两处口径一致。

本表是查阅用的出处台账，不是门禁依据。当某条规则的缺陷出处不足以支撑把它纳入放行判定时，应当按第 3 章 3.2.8 节的分支处置：先把它降为报告项，待出处补齐或判据重新标定之后再议；不得仅凭本表把该条挂进门禁。同样，任何归一化读数都不构成门禁依据，门禁只能建立在过程不变量上（见第 6 章 6.8.3 节）。

## B.5 各语言规则集的条数

概念在某语言里根本不存在时，工具**删掉这条规则并写明理由**，而不是留一条永远不命中的死规则。

各语言规则集的条数及其差异原因如下（见表 B.15）。

**表 B.15 各语言规则集的条数与差异原因**

| 规则集 | 条数 | 差异原因 |
|---|---|---|
| Java（核心仓库自带） | 36 | Java 没有全局变量，故无 `GLOBAL_DATA_ACCESS` |
| python | 37 | 完整规则集 |
| typescript | 37 | 完整规则集 |
| javascript | 37 | 完整规则集 |
| arkts | 37 | 完整规则集 |
| kotlin | 36 | Kotlin 为每个属性写出访问器，持有三个属性的包也持有三个方法，`DATA_MODULE` 的判据在该语言上永不成立 |
| C/C++ | 36 | C/C++ 用 `#include` 而非 import，故无 `UNNECESSARY_COUPLING` |
| Go | 35 | Go 未使用的 import 是编译错误；Go 没有实现继承 |
| Rust | 36 | Rust 没有类继承，故无 `REFUSED_BEQUEST` |

## B.6 跨语言判据差异全表

下列差异直接由各前端的规则文件生成：**除表中列出的规则外，其余规则在所有语言上的判定式与 Java 基准完全一致**。
差异落在 12 条规则上：9 条改了判据，另 3 条在某语言里概念不存在，规则被删除（表中记为「不适用」）。

跨语言判据的全部差异如下（见表 B.16）。

**表 B.16 跨语言判据差异全表**

| 规则 | 语言 | 差异后的判定式 |
|---|---|---|
| `BLOB_MODULE` | C/C++、Python、TypeScript、JavaScript、ArkTS、Kotlin、Go、Rust | `package_loc > 1000 and package_cyclo > 100` |
| `BLOB_OPERATION` | Python、Go、Rust | `cyclo > ${CYCLOMATIC_HIGH} and loc > 35` |
| `BLOB_OPERATION` | ArkTS | `cyclo > ${CYCLOMATIC_HIGH} and loc > 60` |
| `DATA_CLASS` | JavaScript | `noa >= 3 and nom_acc >= 2 and nom_nonacc <= 2 and wmc_sub <= 3` |
| `DATA_CLASS` | ArkTS | `noa >= 3 and nom_acc >= 3 and nom_nonacc <= 1 and wmc_sub <= 3` |
| `DATA_CLASS` | Kotlin | `noa >= 3 and nom_acc >= 3 and nom_nonacc <= 2 and wmc_sub <= 3` |
| `DATA_CLASS` | C/C++、Python、Go、Rust | `noa >= 3 and nom_nonacc <= 2 and wmc_sub <= 3` |
| `DATA_MODULE` | C/C++、Python、TypeScript、JavaScript、ArkTS、Go、Rust | `package_attributes >= 3 and package_methods == 0` |
| `DEEP_NESTING` | Python、Go、Rust | `max_nesting >= 3` |
| `DISTORTED_HIERARCHY` | Go、Rust | `dit > 2 or ndd > 10` |
| `EXPOSED_STATE` | ArkTS | `is_interface == 0 and is_enum == 0 and noa == npa and nom <= 2 and npa >= 10` |
| `EXPOSED_STATE` | Go | `is_interface == 0 and is_enum == 0 and noa == npa and nom <= 2 and npa >= 5` |
| `EXPOSED_STATE` | Python | `is_interface == 0 and is_enum == 0 and noa == npa and nom <= 2 and npa >= 6` |
| `EXPOSED_STATE` | JavaScript | `is_interface == 0 and is_enum == 0 and noa == npa and nom <= 2 and npa >= 7` |
| `EXPOSED_STATE` | TypeScript | `is_interface == 0 and is_enum == 0 and noa == npa and nom <= 2 and npa >= 9` |
| `EXPOSED_STATE` | Kotlin | `is_interface == 0 and is_enum == 0 and noa == npa and nom_nonacc <= 2 and npa >= 5` |
| `GOD_CLASS` | Kotlin | `wmc >= ${VERY_HIGH} and afd > 2 and tcc < ${TIGHT_COHESION}` |
| `GOD_MODULE` | C/C++、Python、TypeScript、JavaScript、ArkTS、Kotlin、Go、Rust | `package_cyclo >= 470` |
| `LONG_METHOD` | ArkTS | `loc > 120` |
| `LONG_METHOD` | Python、Go、Rust | `loc > 70` |
| `LONG_PARAMETER_LIST` | Python、Kotlin、Go、Rust | `nparam > 4` |
| `SCHIZOPHRENIC_CLASS` | JavaScript | `tcc < 0.2 and client_classes > 2` |
| `TRADITION_BREAKER` | Go、Rust | `is_interface == 1 and noi >= 1 and nnew == 0` |
| `UNDERUTILIZED_INTERFACE` | C/C++、Python | `is_abstract == 1 and fanin == 0 and nom >= 1` |
| `UNDERUTILIZED_INTERFACE` | JavaScript | `is_exported == 1 and fanin == 0 and nom >= 1` |
| `UTILITY_CLASS` | Go、Rust | `nom >= 3 and noa == 0` |
| `GLOBAL_DATA_ACCESS` | Java | 不适用（概念在该语言里不存在，规则被删除） |
| `REFUSED_BEQUEST` | Go、Rust | 不适用（概念在该语言里不存在，规则被删除） |
| `UNNECESSARY_COUPLING` | C/C++、Go、Rust | 不适用（概念在该语言里不存在，规则被删除） |

## B.7 质量模型

设计属性到质量属性的映射，以及四个质量属性的权重（`quality-model.yml`）：

四个质量属性及其权重如下（见表 B.17）。

**表 B.17 质量属性的权重**

| 质量属性 | 权重 |
|---|---|
| 可理解性（UNDERSTANDABILITY） | 0.20 |
| 可维护性（MAINTAINABILITY） | 0.40 |
| 可复用性（REUSABILITY） | 0.25 |
| 可测试性（TESTABILITY） | 0.15 |

每个设计属性所贡献的质量属性如下（见表 B.18）。

**表 B.18 设计属性到质量属性的映射**

| 设计属性 | 贡献到的质量属性 |
|---|---|
| 规模与复杂度（SIZE_COMPLEXITY） | 可理解性、可维护性 |
| 封装性（ENCAPSULATION） | 可维护性、可复用性 |
| 耦合（COUPLING） | 可维护性、可复用性 |
| 内聚（COHESION） | 可维护性、可理解性 |
| 继承（HIERARCHIES） | 可复用性、可维护性 |
| 测试性（TESTABILITY） | 可测试性、可理解性 |

## B.8 度量缩写与英文全称对照表

正文在各章首次使用某个度量缩写时给出中文名；本表把全部度量的缩写、中文名与英文全称集中列出（见表 B.19），
供读者在读完正文后回查某一缩写的确切所指。「档」列的取法与表 B.2 各族表相同。

全部 113 个度量 id 的中文名、英文全称与档位如下（见表 B.19）。

**表 B.19 度量缩写与英文全称对照**

| id | 名称 | 英文全称 | 档 |
|---|---|---|---|
| `NOM` | 方法数 | Number of Methods | 文献 |
| `NOA` | 属性数（声明的字段数） | Number of Attributes | 文献 |
| `NOPUBM` | 公有方法数 | Number of Public Methods | 文献 |
| `NOM_ACC` | 访问器方法数 | Number of Accessor Methods | 文献 |
| `NOM_NONACC` | 非访问器方法数 | Number of Non-Accessor Methods | 文献 |
| `WMC` | 加权方法计数 | Weighted Method Count | 文献 |
| `WMC_SUB` | 子类加权方法计数 | Weighted Method Count Excluding Accessors | 文献 |
| `CYCLO` | 圈复杂度 | Cyclomatic Complexity | 文献 |
| `WOC` | 加权类复杂度 | Weight of Class | 派生 |
| `LOC` | 代码行数 | Lines of Code | 文献 |
| `NOC` | 类数 | Number of Classes | 文献 |
| `NOC_TREE` | 类树中的类数 | Number of Classes in the Package Tree | 文献 |
| `TCC` | 紧致类内聚 | Tight Class Cohesion | 文献 |
| `LCC` | 松散类内聚 | Loose Class Cohesion | 文献 |
| `CM_PAIRS` | 内聚方法对数 | Cohesive Method Pairs | 文献 |
| `CM` | 内聚度量 | Cohesive Members | 文献 |
| `NCM` | 非内聚度量 | Non-Cohesive Members | 文献 |
| `LCOM` | 方法间缺乏内聚（1 − LCC 口径） | Lack of Cohesion in Methods | 派生 |
| `LCOM_H` | 方法间缺乏内聚（层次图口径） | Lack of Cohesion in Methods (Hitz-Montazeri Variant) | 文献 |
| `ATFD` | 访问外部数据量 | Access To Foreign Data | 文献 |
| `FDP` | 数据提供者数 | Foreign Data Providers | 文献 |
| `LAA` | 属性访问局部性 | Locality of Attribute Access | 文献 |
| `CBO` | 耦合对象数 | Coupling Between Objects | 文献 |
| `FANOUT` | 扇出 | Fan-Out | 文献 |
| `FANIN` | 扇入 | Fan-In | 文献 |
| `CALLERS` | 调用该方法的不同方法数 | Number of Callers | 本工具自定义 |
| `EXTERNAL_CALLS` |  |  | 本工具自定义 |
| `EXTERNAL_TYPES` |  |  | 本工具自定义 |
| `UNUSED_IMPORTS` | 未使用的 import 数 | Number of Unused Imports | 文献 |
| `GAGD` | 访问的全局数据数 | Global Access of Global Data | 文献 |
| `GLOBAL_ACCESSES` | 访问的全局变量数 | Number of Global Variable Accesses | 本工具自定义 |
| `CROSS_PACKAGE_GLOBAL_ACCESSES` | 跨包全局变量访问数 | Cross-Package Global Variable Accesses | 本工具自定义 |
| `AFD` | 平均外部属性访问数 | Average Foreign Data | 文献 |
| `ATFD_MAX` | 最大外部数据访问数 | Maximum Access To Foreign Data | 文献 |
| `FDP_MAX` | 最大数据提供者数 | Maximum Foreign Data Providers | 文献 |
| `LAA_MIN` | 最小属性访问局部性 | Minimum Locality of Attribute Access | 文献 |
| `IF` | 不稳定因子 | Instability Factor | 文献 |
| `CE` | 出向耦合 | Efferent Coupling | 文献 |
| `CA` | 入向耦合 | Afferent Coupling | 文献 |
| `MAX_DEP_IF` | 依赖中的最大不稳定因子 | Maximum Dependency Instability | 派生 |
| `A` | 抽象度 | Abstractness | 文献 |
| `DIT` | 继承深度 | Depth of Inheritance Tree | 文献 |
| `ANCESTORS` | 继承树上的祖先个数 | Number of Ancestors | 本工具自定义 |
| `DESCENDANT_RATIO` | 传递后代占包内类型的比 | Descendant Ratio | 本工具自定义 |
| `NDD` | 直接子类数 | Number of Direct Descendants | 文献 |
| `HIT` | 继承树高度 | Height of Inheritance Tree | 文献 |
| `AVG_NDD` | 平均直接子类数 | Average Number of Direct Descendants | 文献 |
| `AVG_HIT` | 平均继承树高度 | Average Height of Inheritance Tree | 文献 |
| `NPARAM` | 参数数 | Number of Parameters | 文献 |
| `NLOC` | 有效代码行数 | Number of Non-Comment Lines of Code | 派生 |
| `MAX_LOC` | 最大代码行数 | Maximum Lines of Code | 派生 |
| `AVG_LOC` | 平均代码行数 | Average Lines of Code | 派生 |
| `MAX_CYCLO` | 最大圈复杂度 | Maximum Cyclomatic Complexity | 派生 |
| `AVG_CYCLO` | 平均圈复杂度 | Average Cyclomatic Complexity | 派生 |
| `MAX_NESTING` | 最大嵌套深度 | Maximum Nesting Depth | 文献 |
| `NSTATIC` | 静态成员数 | Number of Static Members | 本工具自定义 |
| `NSTATIC_FIELDS` | 静态字段数 | Number of Static Fields | 本工具自定义 |
| `RFC` | 响应类数 | Response For Class | 文献 |
| `NOO` | 覆盖的方法数 | Number of Overridden Operations | 文献 |
| `NOO_SUPERCLASS` | 覆盖的父类方法数 | Number of Overridden Superclass Operations | 本工具自定义（只数**父类**的覆盖，接口实现不算） |
| `NIF` |  |  | 文献（度量本身；把抽象类当契约来算的口径由本工具定义） |
| `NOI` | 新增的方法数 | Number of Inherited Operations | 文献 |
| `NNEW` | 新增的成员数 | Number of New Operations | 文献 |
| `INHERITED_USED` | 使用的继承成员数 | Number of Used Inherited Attributes | 文献 |
| `INHERITED_OPS_USED` | 使用的继承操作数 | Number of Used Inherited Operations | 文献 |
| `ATTR` | 触碰的不同属性数 | Number of Accessed Attributes | 本工具自定义 |
| `ACCESSED_TYPES` | 数据来源的类型数 | Number of Accessed Types | 本工具自定义 |
| `CPFD` | 提供外部数据的胶囊数 | Capsules Providing Foreign Data | 文献（度量本身；口径与数字是本工具自定） |
| `DELEGATIONS` | 转交数 | Number of Delegations | 文献 |
| `DUP_LINES` | 重复行数 | Number of Duplicated Lines | 文献 |
| `DUP_LINES_LOCAL` | 类型内部重复行数 | Number of Duplicated Lines Inside the Type | 本工具自定义 |
| `DUP_LINES_SIBLING` | 兄弟重复行数 | Number of Duplicated Lines in a Sibling Type | 文献（缺陷本身；口径是本工具自定） |
| `DUP_RATIO` | 重复率 | Duplication Ratio | 本工具自定义 |
| `CHAIN_LENGTH` | 消息链长度 | Chain Length | 文献 |
| `INHERITED_FIELDS` | 继承的字段数 | Number of Inheritable Attributes | 文献 |
| `INHERITED_MEMBERS` |  |  | 文献（度量本身；读法由本工具定义） |
| `INHERITED_REFUSED` |  |  | 文献（度量本身；口径由本工具定义） |
| `ATFD_W` | 加权外部数据访问数 | Weighted Access To Foreign Data | 本工具自定义（加权形式） |
| `CLIENT_CLASSES` | 客户类数 | Number of Client Classes | 文献 |
| `INDIRECT_DEPS` | 间接依赖数 | Number of Indirect Dependencies | 本工具自定义 |
| `UNUSED_MEMBERS` | 未使用的成员数 | Number of Unused Members | 文献 |
| `RECURSIVE` | 是否递归 | Recursive Flag | 本工具自定义 |
| `AFFECTED_CALLERS` | 调用本类型成员的成员数 | Number of Affected Callers | 本工具自定义 |
| `SHARED_ATTRIBUTES` | 共享的属性数 | Number of Shared Attributes | 文献 |
| `D` | 主序列距离 | Distance from the Main Sequence | 文献 |
| `MIF` | 包不稳定因子 | Modified Instability Factor | 本工具自定义 |
| `PACKAGE_LOC` | 包内代码行数 | Package Lines of Code | 本工具自定义 |
| `PACKAGE_CYCLO` | 包内圈复杂度 | Package Cyclomatic Complexity | 本工具自定义 |
| `PACKAGE_ATTRIBUTES` | 包内字段数 | Package Attribute Count | 本工具自定义 |
| `PACKAGE_METHODS` | 包内方法数 | Package Method Count | 本工具自定义 |
| `DUP_LINES_PACKAGE` |  |  | 本工具自定义 |
| `CLUMP_PARAMS` | 泥团参数数 | Clump Parameters | 文献 |
| `SYS_TYPES` | 系统类型数 | System Number of Types | 派生 |
| `SYS_PACKAGES` | 系统包数 | System Number of Packages | 派生 |
| `SYS_METHODS` | 系统方法数 | System Number of Methods | 派生 |
| `SYS_FREE_FUNCTIONS` | 自由函数数 | System Number of Free Functions | 派生 |
| `SYS_GLOBALS` | 全局变量数 | System Number of Global Variables | 派生 |
| `SYS_LOC` | 系统代码行数 | System Lines of Code | 派生 |
| `SYS_NLOC` | 系统有效代码行数 | System Non-Comment Lines of Code | 派生 |
| `SYS_COMPLEXITY` | 系统圈复杂度总量 | System Cyclomatic Complexity | 派生 |
| `SYS_AVG_COMPLEXITY` | 平均圈复杂度 | System Average Cyclomatic Complexity | 派生 |
| `SYS_ABSTRACTNESS` | 抽象类型占比 | System Abstractness | 派生 |
| `SYS_AVG_FANOUT` | 平均扇出 | System Average Fan-Out | 派生 |
| `SYS_CALLS` | 调用总数 | System Number of Calls | 派生 |
| `SYS_DUPLICATION` | 系统重复率 | System Duplication Ratio | 文献 |
| `SYS_TYPE_DEPS` | 类型依赖数 | System Number of Type Dependencies | 派生 |
| `SYS_PACKAGE_DEPS` | 包依赖数 | System Number of Package Dependencies | 派生 |
| `IS_INTERFACE` | 是否接口 | Is Interface | 派生 |
| `IS_ABSTRACT` | 是否抽象类 | Is Abstract | 派生 |
| `IS_ENUM` | 是否枚举 | Is Enum | 派生 |
| `IS_STRUCT` | 是否结构体 | Is Struct | 派生 |
| `IS_EXPORTED` | 是否对外导出 | Is Exported | 本工具自定义 |
| `NPA` | 公有属性数 | Number of Public Attributes | 文献 |

