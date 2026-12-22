# 理解算术张量几何（ATG）：对象、两个估计、与传统方法的分界

| 项 | 内容 |
|---|---|
| 依据 | 用户要求（2026-12-22）：「在理解 openai 的算术张量几何的前提下，找到区别于传统方法、能够与 ATG 对接的方法」 |
| 计划 | `Plan/Phase1.md` V0.2 第一周主交付（V0.2 待审核） |
| 状态 | 第一周审核：通过（B+，有条件；`Audit/Week01_Review.md`）；已按审核意见修订（标「第一周审核后」）。无 Lean |
| 外部内容 | 凡转述外部论文或外部 Lean 的数学内容，一律为「外部声称，本项目未复核」。本文只转述、不复制，不导入外部代码 |
| 本项目内容 | §7 的小事实由 `scripts/atg_small_facts_check.py` 精确核对（检验，不是证明）；§8 是本项目的 L0 候选，未证明 |

**RH 未由本项目证明。** 外部 gain 是两种几何张量价格之差，不是 von Neumann 熵。「Z(β)=tr e^{-βH}=ζ(β) 不意味着谱含零点信息」。

---

## 1. 来源

外部仓库 `openai/math` 的本地只读副本 `/tmp/openai-math-probe`，提交 `d8a83e95f2784780115951f4e26343f0de305676`（2026-12-14）。以下简称：

| 简称 | 路径 |
|---|---|
| [ATG] | `preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex` |
| [SIM] | `preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex` |
| [EUC] | `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex` 等 |
| [PRICE] | `lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/Defs.lean`、`.../Price/ProductFormula.lean` |

引用按「文件 :: 标签或声明名」。PDF 未读（本机无 `pdftotext`），只读 `build/*.tex` 源文件。

---

## 2. 对象（外部声称，本项目未复核）

1. **带位置的张量**：有限数组，每条腿指定平面上的一个点。同一点上的腿按乘积基合并；一维腿可插入或删去。乘积是张量积，保留全部位置。（[SIM] :: `sec:A1`）
2. **限制**：每个点上各作用一个线性映射。各映射的矩阵元都有非负赋值时称为**整的**。同一点上的腿可以被一起处理；不同点上的腿不能被缩并（[SIM] :: `def:restriction` 后的说明）。**位置的作用就在这里：它规定哪些指标可以被一起操作。**
3. **点集 \(S\) 上的直和**：各被加项在 \(S\) 的**每一个点**上都占不相交的块。
4. **共享标签与导线**：\(D_S(q)=\sum_{j=1}^q\bigotimes_{x\in S}e_j\)；\(|S|=2\) 时称为导线。
5. **平均宽度**：\(W(S)\)（[ATG] 记作 \(\Delta(S)\)）是 \(S\) 的凸包的半周长，线段算两次，单点为 0，两点为距离。等价地 \(\Delta(I)=\sqrt{2\pi}\,\mathbb E\max_{x\in I}g\cdot x\)，\(g\) 为标准高斯向量（[ATG] :: `sec:rank-estimates` 段 “Integrating the cut bounds”）。
6. **软最大**：\(\operatorname{soft}_w(a)=w\log\sum_je^{a_j/w}\)，\(\operatorname{soft}_0=\max\)。

## 3. 张量泛函与价格链（外部声称，本项目未复核）

### 3.1 公理（[SIM] :: `def:A-price`）

在带非阿基米德加性赋值 \(\mathrm{val}\) 的域上，张量泛函 \(\Pi\) 满足三条：

| 条 | 内容 | 外部 Lean 字段（[PRICE]） |
|---|---|---|
| (i) | 乘积上可加；标量 \(\Pi(c)=-\mathrm{val}(c)\) | `FlexPrice.val_tmul`、`FlexPrice.val_smul`、`FlexPrice.val_eq_bot` |
| (ii) | 单点上的整映射不增加值 | `FlexPrice.mono_kernel` |
| (iii) | \(S\) 上的直和取 \(\operatorname{soft}_{W(S)}\) | `Price.direct`（配合 `Price.width_nonneg`、`Price.width_singleton`） |

- **几何泛函**：平凡赋值，且在点的正伸缩下一次齐次（[PRICE] :: `ColdPrice`、`ColdPrice.hom`）。
- **局部泛函**：在 \(v\mid p\) 处用赋值 \(-\lambda\log|\cdot|_v\)，\(\lambda>0\) 为尺度。

### 3.2 同时 adelic 比较（[SIM] :: `thm:A3`）

存在一个几何泛函 \(H\)，以及每个素数 \(p\) 上关于（位，尺度 1 的局部泛函）的概率律，使得对一切非零整张量 \(T\) 与一切 \(\lambda>0\)：
\[
P_\lambda(T)\le H(T),\qquad \sum_p\mathbb E_{\lambda,p}\bigl[H(T)-P_\lambda(T)\bigr]\le\lambda\,h_\infty(T),
\]
其中 \(P_\lambda(T;\mathbf x)=\lambda P_1(T;\mathbf x/\lambda)\)，\(h_\infty\) 是各复嵌入下 Frobenius 范数对数的平均。

外部 Lean 中对应的是 `ColdPrice.Sample`（字段 `upper`：整张量上局部值 ≤ 几何值）与 `ColdPrice.ProductFormulaAt`（对有限位集合加权的局部亏量和加上 \(t\cdot\)`Price.arch` 非负）。**这在外部 Lean 中是一个命题（`Prop`），不是定理**；[SIM] 给出的是纸面证明。

**两点情形**（[SIM] 引言 “Rank and height” 段）：矩阵的两条腿相距 1 时，\(H(T)=\log q\)（\(q\) 为秩），\(P(T)=\log\sum_j|d_j|_p^\lambda\)（\(d_j\) 为 Smith 因子）。这条两点公式**是外部的例子，不是本项目的结果**。本项目第一周的 `HeightDictionary.md` 是它在 \(\lambda\to\infty\) 方向上的高度版本，属于两点背景，不是 ATG 的核心。

### 3.3 记录的代价

在 \(T=\sum_xS(x)\) 上把函数 \(f\) 的值作为新腿记录在点 \(a\)，代价 \(c_\Pi=\Pi(T')-\Pi(T)\ge0\)；局部代价与几何代价的偏差由两次比较的亏量控制（[SIM] 引言 “The cost of a record” 段）。外部 gain \(e(T)\) 属于这一类：**几何张量价格之差**。

## 4. 谱点与谱空间（外部声称，本项目未复核）

1. **谱点**（Strassen）：从张量半环到 \(\mathbb R_{\ge0}\) 的、对限制单调的半环同态，保持 0 与 1。任一割的展平秩是谱点（[ATG] :: `spatial:sec:preliminaries`）。
2. **谱泛函** \(H=a\log_2\varphi\)；\(\delta(S)=H(D_S(2))\)，\(d(x,y)=\delta(\{x,y\})\) 是伪度量；移动一条 \(q\) 维腿的代价不超过 \(d(x,y)\log q\)（Lipschitz 输运，[ATG] :: `spatial:eq:price-transport`）。
3. **求和律**：共同输出空间上，\(H(\sum_{j\le l}T_j)\le\max_jH(T_j)+\delta(S)\log l\)（[ATG] :: `modular:eq:modsum`）。来源是 \(2^{H/\delta(S)}\) 在直和上**可加**。
4. **几何**：联合凸性（`spatial:lem:convexity`）；完备测地谱空间是 CAT(0)（`spatial:thm:cat0-midpoint`）；模比较下存在欧氏平坦（`modular:thm:flat`）。
5. **平面上的存在性**（[ATG] :: `thm:geometric-cost` 第一部分，引自 [EUC]）：存在相容的复谱泛函，使 \(H(D_I(d))=\Delta(I)\log d\)。这些泛函由超滤子极限与存在性论证得到，**不是显式公式**。

## 5. ATG 的两个估计（外部声称，本项目未复核）

1. **双误差定理**（[ATG] :: `thm:geometric-cost`）：若共享指标之积 \(Y=Z+G+L\)，\(Z\in2^{-b}\mathbb Z\)、\(G\in2^q\mathbb Z\) 逐元成立，则当 \(\alpha+\beta<1\) 时，\(\mathcal P(Y)-\mathcal P(Z)\) 被 \(\operatorname{diam}(S)\log D_Y\) 与 \(\Delta(S)\log3\) 控制，\(\alpha\) 由范数误差决定，\(\beta=b/(b+q)\)。推论（`cor:no-saving`）：\(Y^{\otimes n}\) 的这类近似中，某个导线积的加权导线长度 \(\ge nw(Y)-o(n)\)。
2. **adelic 比较**（§3.2）：局部亏量之和被 \(\lambda h_\infty\) 控制。
3. **域迹**：两者合用，把局部估计转成一个被 \(2^q\) 整除的非零整数，得到 Liouville 型矛盾（[ATG] :: 引言 “Diophantine approximation and the field trace”）。

本项目只关心这三件事的**形状**：一个量同时有「算术上界」（整除）与「几何下界」（谱泛函），并且需要**求和律**把多个被加项合起来。

## 6. 传统方法与 ATG 的分界

「传统方法」指：割秩（展平秩）、子式整除、行列式因子、高度。ATG 自己的 [ATG] :: `sec:rank-estimates` 就是这条路线：定理 `thm:robust-cut-rank` 用子式的绝对值上界与整除下界给出单个割的秩下界，其整除步骤与 ANTP-RH 的 `ATNP/Tensor/LocalGlobalGain.lean :: prod_pow_le_natAbs_of_minorDvd` 同类。

| 项 | 传统（割 / 子式 / 高度） | ATG（谱泛函） |
|---|---|---|
| 作用对象 | 单个割的展平矩阵 | 全部点上的带位置张量 |
| 共享标签 \(D_S(q)\) | 对割积分恰好给出 \(W(S)\log q\) | 公理给出 \(W(S)\log q\) |
| 直和 / 求和律 | **没有**：每个割上较大的被加项可以不同，积分后只能得到「和」而不是「最大值」 | 有：\(\max+\delta(S)\log l\) |
| 区分小 CW 与 GHZ | **不能**：三个割秩相同 | 能：差距随维数趋于无穷 |
| 显式性 | 完全显式、可计算 | 存在性；局部泛函由超滤子极限得到 |
| 本项目已有 | 第一周 `HeightDictionary.md`；ANTP-RH 的 `MinorDvd`、Kronecker 秩（L2） | 无 |

**两个反例**（外部给出；本项目在 §7 精确核对了其中的数值事实）：

- **直线上的三点 0、1、2**：在 {0,1} 上的 \(d\) 维标签与在 {1,2} 上的 \(d\) 维标签，各自的割积分为 \(\log_2d\)；它们在全部点上的直和，两个阈值区间的割秩都是 \(d+1\)，积分为 \(2\log_2(d+1)\)，大于求和律要求的 \(\log_2d+2\)（\(d>1\)）。
- **小 Coppersmith–Winograd 张量 \(U\) 与 GHZ \(Y=D_{\{x,w,y\}}(d)\)**（单位正三角形）：每个非平凡割上秩都是 \(d\)；但 \(\mathcal P(U)\le\log_2(d-1)+\tfrac32\log_23\)，而 \(w(Y)=\tfrac32\log_2d\)（[ATG] 引言末段）。

另有一类张量（有限阿贝尔群的子群「码」张量 \(T_C\)）上，割积分与谱值一致（[ATG] :: `app:code`）。GHZ 是码张量；小 CW 不是。**割积分只在码张量这类对象上与 ATG 对齐。**

[EUC] 引言 “Why a spectral point is needed” 段的正方形例子说明，四点上把割秩取几何平均也不是谱点（直和得到 3，可加性要求 \(2\sqrt2\)）。

**适用范围（第一周审核后加）.** 上面两个反例只说明：**割秩、割积分及其组合**在这些例子里不满足求和律，也不能区分小 CW 与 GHZ。它们不否定全部经典张量不变量（例如 Strassen 支撑泛函本身就是经典的，且不经过割）。小 CW 与 GHZ 的价格差是外部论文的结论，本项目尚未独立重建，仍为「外部声称，本项目未复核」。

**结论（L0，本项目判断）**：要与 ATG 对接，候选量必须**本身是谱点型的**（单调、乘法、直和可加），而不是割量的组合。

**目标公理的地位（第一周审核后加）.** 下列三条是**本项目为对接外部 ATG 价格链设定的目标公理**：
\[
\Pi(T\otimes U)=\Pi(T)+\Pi(U),\qquad\Pi(T\oplus U)=\operatorname{soft}_{W(S)}(\Pi(T),\Pi(U)),\qquad T\le U\Rightarrow\Pi(T)\le\Pi(U).
\]
它们不是说所有 Strassen 谱点都满足同样带几何参数的直和公式。普通半环谱点 \(\varphi\) 的直和性质是 \(\varphi(T\oplus U)=\varphi(T)+\varphi(U)\)；外部 ATG 的 \(\operatorname{soft}\) 参数来自点集的几何宽度，二者不能混为一谈。另外，「谱点存在」与「给出显式可计算的谱点」是两个问题；本项目需要的是后者，最好带 \(p\)-进局部信息。这排除了本项目第一周的高度字典作为对接对象（它是两点情形），也排除了 ANTP-RH 的饱和斜率 \(\iota\)（ANTP-RH `Research/Definitions/Month10_SaturatedSlope.md` 定理 5.1、推论 5.2：不是谱点）。

## 7. 本项目核对过的小事实

`scripts/atg_small_facts_check.py`（纯标准库；(a)(b)(c) 精确整数 / 有理运算，(d) 浮点；失败退出码 1；本机 1.7 秒）：

| 部分 | 内容 | 规模 | 结果 |
|---|---|---|---|
| (a) | 直线三点例：两个割秩都是 \(d+1\)，且 \(2\log_2(d+1)>\log_2d+2\) | \(d=2,\dots,6\) | 通过 |
| (b) | 三点上权重 \(\theta_k=(s-d_{ij})/s\)（\(s\) 为半周长，\(d_{ij}\) 为对边）非负、和为 1，且 \(s(\theta_i+\theta_j)=d_{ij}\) 对三条边都成立 | 5 个三角形（含等边、3-4-5、退化边比） | 通过 |
| (c) | 两点值 \(\varphi_c(M)=\sum_jc^{e_j}\)（\(e_j\) 为 \(p\) 处 Smith 指数，\(c=p^{-t}\)）在整映射下单调、Kronecker 积下乘法、直和下可加 | 300 个随机矩阵 | 通过 |
| (d) | **单变量 Gibbs 变分恒等式的辅助检查**：\(\max_\pi[H(\pi)-\lambda\ln p\,\mathbb E_\pi v]=\ln\sum_jp^{-\lambda v_j}\)，在 Gibbs 分布处取到，网格最大值不超过它（浮点网格）。**这不是三点 p-进 Gibbs 支撑泛函的验证**：候选使用多条边缘熵的加权和，是另一个优化问题 | 50 例 | 通过 |

(c) 检验的是外部的两点例子；(b) 说明三点上任一几何泛函对导线的取值可以用一组凸权重 \(\theta\) 与尺度 \(s\) 表示，这是 §8 定义的出发点。脚本是检验，不是证明。本脚本没有计算任意 \(g\) 下的支撑变化、\(\min_g\) 的值，也没有检验 K0–K3 的任何一般命题；这些在第二周另做（`scripts/gibbs_support_check.py`）。

## 8. 本项目的候选：p-进 Gibbs 支撑泛函（L0，未证明）

### 8.1 动机

外部的局部泛函只有存在性；三点以上没有显式 \(p\)-进局部泛函。复数域上的显式谱点有 Strassen 支撑泛函与 Christandl–Vrana–Zuiddam 量子泛函（[EUC] 引言 “Relation to earlier work” 段提到 Hirai 与 Sakabe–Doğan–Walter 澄清了两者的关系；具体关系本项目未复核）。支撑泛函的构造**不经过割**：它在张量支撑上的联合分布上取各腿边缘熵的加权和。这正是 §6 要求的「谱点型」方向。

另一方面，公理 (iii) 的 \(\operatorname{soft}_w\) 就是 Gibbs 变分原理的对偶形式：
\[
\operatorname{soft}_w(a)=\max_{\pi}\Bigl[\sum_j\pi_ja_j+w\,H(\pi)\Bigr].
\]
这是标准凸对偶，不是本项目的发现；外部 Lean 也已把局部样本称为 “thermal sample”（[PRICE] :: `ColdPrice.Sample` 的文档注释）。本项目用到的只是：**宽度 \(W(S)\) 在直和公理中扮演温度的角色，而支撑泛函里本来就有熵项**，两者可以合在同一个变分式里。

### 8.2 定义

设三点 \(x_1,x_2,x_3\) 的半周长 \(s>0\)，权重 \(\theta_k\) 如 §7(b)。对非零 \(T\in\mathbb Z_p^{n_1\times n_2\times n_3}\)、\(\lambda>0\)，令
\[
\Pi_{p,\lambda}(T)=\inf_{g\in\prod_k\mathrm{GL}_{n_k}(\mathbb Z_p)}\ \max_{\pi\in\Delta(\operatorname{supp}gT)}\Bigl[s\sum_{k=1}^3\theta_kH(\pi_k)-\lambda\ln p\ \mathbb E_\pi\,v_p\bigl((gT)_{ijk}\bigr)\Bigr],
\]
其中 \(\pi_k\) 是 \(\pi\) 的第 \(k\) 个边缘分布，\(H\) 为 Shannon 熵（自然对数）。\(g\) 只取整可逆变换，使局部一侧依赖于 \(\mathbb Z_p\) 结构。

**第一周审核后的修订.** 原稿写作 \(\min\)，未证明最小值存在，现改为 \(\inf\)。\(\Pi_{p,0}\) 由同一公式在 \(\lambda=0\) 处独立定义，不默认等于 \(\lambda\downarrow0\) 的极限。最小值的存在性与极限关系见 `Week02/LocalFunctional.md` 定理 1.3、1.4（待审核）。

### 8.3 已知的一致性（推导简单，待审核）

**第一周审核裁定：K0 的状态是「恒等变换上界已得，最小值等号未证」。** 下列各条都只是 \(g=\mathrm{id}\) 给出的上界；第二周的进展见 `Week02/LocalFunctional.md` §2。

- **标量**：\(\pi\) 为单点，值为 \(-\lambda\ln p\,v_p(c)=-\mathrm{val}(c)\)，与公理 (i) 一致。
- **共享标签**：取 \(g=\mathrm{id}\)，支撑是对角线，内层最大值在均匀分布处取到，三条边缘熵均为 \(\ln q\)，\(\sum\theta_k=1\)，给出 \(\Pi\le s\ln q=W(S)\ln q\)。反向不等式要对**一切**整基变换 \(g\) 论证（复数域上对单位张量是经典事实，\(\mathbb Z_p\) 上待做）。
- **导线**：\(\{x_i,x_j\}\) 上 \(q\) 维导线同理给出 \(\Pi\le s(\theta_i+\theta_j)\ln q=d_{ij}\ln q\)；反向待做。
- **对角情形**：\(T=\sum_jc_je_j\otimes e_j\otimes e_j\) 取 \(g=\mathrm{id}\) 时，内层变分式恰为 \(s\ln\sum_jp^{-\lambda v_j/s}=\operatorname{soft}_s(-\lambda v_j\ln p)\)，与公理 (iii) 的值一致，因此 \(\Pi\) 不超过它；等号同样要对一切 \(g\) 论证。两点、\(s=1\) 时这个值就是外部例子 \(\ln\sum_jp^{-\lambda v_j}\)（§7(d) 检验了这个恒等式）。

### 8.4 必须核对的性质（第二周，均未做）

| 编号 | 性质 | 已知困难 |
|---|---|---|
| K1 | 整限制下单调（公理 (ii)） | Strassen 的论证用一般线性群；整性与赋值项需要重做 |
| K2 | 张量积可加（公理 (i)） | 上支撑泛函一般只次乘；超乘在复数域上靠量子泛函；\(p\)-进情形未知 |
| K0 | \(D_S(q)\)、导线、对角张量上 \(\min_g\) 在 \(g=\mathrm{id}\) 处取到（§8.3 的反向不等式） | 需对一切整基变换论证 |
| K3 | 直和取 \(\operatorname{soft}_s\)（公理 (iii)） | 分块上的 Gibbs 分解应能给出，需写证明 |
| K4 | 整张量上 \(\Pi_{p,\lambda}\le H\)（`Sample.upper` 的形状） | 赋值项在整张量上非正，故 \(\Pi_{p,\lambda}\le\Pi_{p,0}\)；还需 \(\Pi_{p,0}\) 与外部 \(H\) 的比较 |
| K5 | 三角形上的乘积公式形状（`ProductFormulaAt` 的形状） | 完全未知 |
| K6 | 区分小 CW 与 GHZ | 预期：\(\lambda\to0\) 时小 CW 的值约为 \(\ln(d-1)\) 加常数，GHZ 为 \(\tfrac32\ln d\)；未计算 |
| K7-a | 列出 `ATNP/Tensor/MainModelObstruction.lean :: not_sqrt_log_lower_bound_primeMod` 的精确对象、假设和结论 | 见 §8.5 |
| K7-b | 证明候选不属于其直接适用的对象类 | 见 §8.5 |
| K7-c | 若将来试图从候选导出增长下界，重新检查能否映射回原障碍模型 | 保留为未来风险 |
| K8 | 文献 | 任意域上的支撑型泛函已有 Alman–Li–Pratt 的边支撑泛函（[EUC] 引言提及）；带赋值项的版本是否已有，未检索（N5 待查） |

### 8.5 与熵模型障碍的关系（L0）

ANTP-RH 的障碍定理说的是：主模型上任意密度矩阵族的 gain 不可能有 \(c\sqrt{\log n\#}\) 型下界，原因是 gain 被位点空间维数的对数控制。本候选与它的区别：

1. 对象不同：这里的熵是张量**支撑上的经典分布**的边缘 Shannon 熵，不是密度矩阵的 von Neumann 熵，也不是外部 gain。
2. 不主张增长下界：\(\Pi_{p,\lambda}\) 本来就被 \(s\ln\operatorname{rank}\) 型量控制，候选的用途是给出**显式局部泛函**，与外部定理 A3 的局部一侧对比，而不是从熵里得到随 \(n\#\) 增长的下界。

**措辞（第一周审核后修订）.** 可以说：该障碍定理的现有假设并未直接涵盖本候选的定义（K7-a、K7-b 完成后，见 `Week02/LocalFunctional.md` §5）。**不可以说**：本候选已经绕开了该障碍——候选既未被证明具有独立的谱点性质，也未被证明能提供任何所需的算术增益。若以后试图用 \(\Pi_{p,\lambda}\) 构造随素数增长的下界，必须重新检查（K7-c）。这一段是判断，不是证明。

## 9. 本文不声称的事

- 不声称理解了外部证明的正确性；§2–§6 的外部内容一律「外部声称，本项目未复核」。
- 不声称 §8 的候选满足任何一条公理；K0–K8 全部未做。
- 不声称 §8 是新的（N5 未查）；「Gibbs / 温度」的读法是标准凸对偶，外部已使用同类术语。
- 不声称任何与 RH、Weil 正性或「谱 = 零点」有关的结论。

**RH 未由本项目证明。**
