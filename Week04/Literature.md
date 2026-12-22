# 第四周：文献核查、ATG 对接检验与新旧分类

| 项 | 内容 |
|---|---|
| 依据 | 第三周审核（[`Audit/Week03_Review.md`](../Audit/Week03_Review.md)）第 5 条：文献核查（算术 GIT、半不变式高度、\(p\)-进张量不变量）；ATG 对接检验（K5） |
| 核对程度 | 「已核对」只指：书目信息，以及下文引用的那一条定义或命题的陈述（来自原文或作者主页文本）。**证明一律未复核。** 未能确认的发表信息标「未核对」 |
| 配套 | `Week04/Theory.md` |

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。** 外部 `openai/math` 内容一律「外部声称，本项目未复核」；外部 gain 是两种几何张量价格之差，不是 von Neumann 熵。

---

## 1. 算术 GIT 与非阿基米德 Kempf–Ness

### 1.1 文献

| 文献 | 书目 | 本项目用到的内容 | 核对 |
|---|---|---|---|
| J.-F. Burnol, *Remarques sur la stabilité en arithmétique* | IMRN 1992, no. 6, 117–127，DOI 10.1155/S1073792892000138 | GIT 商上的高度 = 射影空间上的高度 + 局部误差项；\(\mathbb Q_p\) 有限扩张上射影空间情形的「极小点」存在（Prop. 1），基本公式取等号（Prop. 5） | 书目已核对；内容按 Maculan 的转述，原文未读 |
| M. Maculan, *Diophantine applications of geometric invariant theory* | 作者主页文本；发表信息未核对 | 第 1 章：\(v\)-进不稳定度量 \(\iota_v\)；非阿基米德处 \(\iota_v(x)=0\) 当且仅当 \(x\) 剩余半稳定（Prop. 1.4）。第 4 章：极小点 \(\iff\) 剩余半稳定（Thm 4.9）；代数闭非平凡赋值域上，半稳定点的轨道闭包中有剩余半稳定的极小点（Cor. 4.10，把 Burnol Prop. 1 推广到 Berkovich 框架） | 陈述已核对（主页文本）；证明未复核 |
| J.-B. Bost, *Semi-stability and heights of cycles* | Invent. Math. 118 (1994), 223–254，DOI 10.1007/BF01231533 | 半稳定 Chow 点的高度下界 | 书目已核对；内容未读 |
| S.-W. Zhang, *Heights and reductions of semi-stable varieties* | Compositio Math. 104 (1996), 77–105 | 用 Burnol 与 Seshadri 处理非阿基米德处的稳定约化；半稳定簇的高度 | 书目、引言已核对 |
| H. Chen, *Concerning the semistability of tensor products in Arakelov geometry* | J. Math. Pures Appl.，DOI 10.1016/j.matpur.2012.09.009；卷期未核对 | Arakelov 几何中张量积的半稳定性（K2 方向的线索） | 只核对了题目与 DOI |

### 1.2 与本项目对象的关系

- **不稳定度量与 \(\kappa_p\).** `Week04/Theory.md` 推论 2.2 的左端 \(\sup_{h\in\mathrm{SL}(\mathbb Q_p)}\min v_p(hT)\) 是 \(\mathbb Q_p\)-有理点上的不稳定度量（取 \(\max\) 范数，取对数并变号），右端 \(\nu_p\) 是整不变式给出的局部高度项。Burnol–Maculan 的基本公式在**代数闭域** \(\mathbb C_p\) 上把两者等同起来（按我们对陈述的理解，未逐行核对）。
- 本项目的 \(\kappa_p\) 位于两端之间，有两处不同：(i) 群是 \(\mathrm{GL}(\mathbb Z_p)\)，不是 \(\mathrm{GL}(\mathcal O_{\mathbb C_p})\)；(ii) 指数允许是实数（命题 2.1 的对偶），即已经包含任意分歧扩张中的对角元素。所以命题 4.1（\(\kappa_2(T_2)=1/4<\nu_2=3/4\)）中的差距**不是**来自指数的分数化，而是来自整结构 \(\mathrm{GL}_2(\mathbb Z_2)\) 太小。若 Burnol–Maculan 的等式成立，则在足够大的扩张 \(K\) 上 \(\kappa_K(T_2)\) 应达到 \(3/4\)；本项目没有验证这一点（`Week04/Theory.md` 中 \(\kappa^\infty(T_2)\) 未定）。
- **第三周 N5 的线索**（「Burnol 1992、Bost 1994、Zhang 1994」）：Zhang 的相关论文是 1996 年 Compositio，不是 1994。第三周文档的年份照原样保留，在此更正。

### 1.3 Derksen 的 G-稳定秩

| 文献 | 书目 | 核对 |
|---|---|---|
| H. Derksen, *The G-stable rank for tensors and the cap set problem* | arXiv:2002.08435；期刊版信息未核对 | 定义 1.3、命题 3.8 的陈述与证明文本已读；证明未独立复核 |

- **定义（转述）.** 对常张量 \(v\)，\(\operatorname{rk}^G_\alpha(v)=\inf\sum_i\alpha_i\operatorname{val}_t(\det g_i(t))/\operatorname{val}_t(g(t)v)\)，\(g(t)\in G(K[[t]])\)（在 \(K((t))\) 上可逆）。这是 \(t\)-进赋值下的「不稳定斜率」。
- **命题 3.8（直和可加）.** 证明的关键一步：对混合两块的 \(g(t)\)，用 \(K[[t]]\) 上的 Smith 标准形左乘可逆矩阵，把腿 1 的左下块、其余腿的右上块消成 0，于是两块的投影分别只依赖 \(a\cdot v\) 与 \(d\cdot w\)，\(\det g_i=\det a_i\det d_i\)。
- **本项目的使用.** `Week04/Theory.md` 定理 6.2 把这一三角化搬到 \(\mathcal O_K\)（\(K/\mathbb Q_p\) 有限）上，并用于 \(\kappa\) 的「加法形式」\(\sigma(h,Z)=\min v(hZ)-\sum_kv(\det h_k)/N_k\)，而非 Derksen 的比值形式。由此得到一阶 O2。技术来自 Derksen；改写与完整证明是本项目写的，按 N5 记为「已知技术的移植」。
- **差别.** Derksen 处理的是域 \(K\) 上的常张量，赋值来自形式变量 \(t\)；本项目处理的是 \(\mathbb Z_p\) 上的张量本身，赋值来自元素。两者的精确对应（例如 \(\kappa_p\) 是否等于某个 \(\mathbb Z_p\)-版本的 G-稳定秩）没有建立。

### 1.4 其他

| 文献 | 用途 | 核对 |
|---|---|---|
| G. Kempf, *Instability in invariant theory*, Ann. of Math. 108 (1978) | 完全域上的 Hilbert–Mumford 判据与最优去稳定化；`Theory.md` 命题 6.7 | 书目与「完全域、任意特征」这一点经 Derksen 文中的转述核对；原文未读 |
| C. S. Seshadri, *Geometric reductivity over arbitrary base*, Adv. Math. 26 (1977) | 不变式的 \(p^r\) 次幂可提升；`Theory.md` 命题 6.7 | 书目按记忆，**未核对** |

---

## 2. 2×2×2 整数立方体与二次序

| 文献 | 书目 | 本项目用到的内容 | 核对 |
|---|---|---|---|
| M. Bhargava, *Higher composition laws I* | Ann. of Math. 159 (2004), 217–250 | 2×2×2 整数立方体 \(\mapsto\) 三个二元二次型，判别式相同，等于 Cayley 超行列式；射影立方体 \(\leftrightarrow\) 二次序中的平衡理想类三元组 | 书目按记忆，**未核对**；内容为经典转述 |
| M. M. Wood, *Gauss composition over an arbitrary base* | Adv. Math. 226 (2011), 1756–1771，arXiv:1007.5285 | 任意基环上二元二次型与「二次代数 + 可迹模」的对应（Thm 1.4），与基变换相容 | 书目与定理陈述已核对 |

**关系.** `Week04/Theory.md` 定理 5.1 的正规形 \(e_{000}+e_{011}+p^e\beta e_{101}+p^ee_{110}\) 与结构张量 \(\langle O\rangle\) 同属 Bhargava 参数化在局部环 \(\mathbb Z_p\) 上的情形（类群平凡）。定理 5.1 的条件（**一条**腿的二次型模 \(p\) 非零）比 Bhargava 的「射影」（三条腿的二次型都本原）弱。本项目只用到定理 5.1 证明中写出的初等步骤，没有调用 Bhargava 或 Wood 的定理。推论 5.4（\(p\) 奇时 \(\kappa_p(\langle O\rangle)=v_p(\operatorname{disc}O)/4\)）在这一框架下很可能是已知内容的另一种说法：判别式的 \(p\) 部分。

---

## 3. ATG 对接检验：K5

**审核要求.** 若 K5 对外部价格链没有独立推论，就记为经典局部—全局上界。

**第四周对 K5 的加强.** 设 \(T\) 是整数系数张量，\(f\) 是在 \(T\) 上非零的整系数半不变式，局部损失 \(\ell_p=M-\Pi_{p,\lambda}(T)\)。则：
- 对一切 \(\lambda\)：\(\ell_p\le\lambda\ln p\,\kappa_p(T)\le\lambda\ln p\,\nu_p(T)\)（`Theory.md` 定理 1.2）；
- 一阶上：\(\ell_p=\lambda\ln p\,\kappa_p(T)+o(\lambda)\)；
- 因此 \(\sum_p\kappa_p(T)\ln p\le\sum_p\nu_p(T)\ln p\le\frac1d\ln|f(T)|\)；
- 2×2×2、\(p\) 奇且模 \(p\) 秩 \(\ge2\) 时，第一个不等号逐项取等（定理 5.1）；对二次序的结构张量，奇素数部分取等：\(\sum_{p\ \text{奇}}\kappa_p\ln p=\frac14\ln|\operatorname{disc}O|_{\text{奇部分}}\)（推论 5.4）；
- \(p=2\) 处可以严格（命题 4.1）。

**检验.**

| 问题 | 回答 |
|---|---|
| 这是乘积公式吗？ | **不是**。取等号的情形只是整数 \(\mathrm{Det}(T)\) 的分解 \(|\mathrm{Det}|=\prod_pp^{v_p(\mathrm{Det})}\)，即 \(\mathbb Q\) 上乘积公式对一个整数的应用。没有出现新的阿基米德项，也没有反向不等式把局部损失之和与独立的几何量联系起来 |
| 对外部价格链（`FlexPrice` → `Price` → `ColdPrice`，`ProductFormulaAt`；外部声称，本项目未复核）有独立推论吗？ | **没有找到**。外部 gain 是两种几何张量价格之差；本项目的 \(\sum_p\ell_p\) 只被 \(\ln|f(T)|\) 从上方控制，这个上界来自整数的素因子分解，不涉及外部价格的任何一项。它不给外部价格链提供下界，也不推出 `ProductFormulaAt` |
| 与 ANTP-RH 的关系 | 形状与 `ATNP/Tensor/LocalGlobalGain.lean :: prod_pow_le_natAbs_of_minorDvd`（L2）相同：局部整除之积 \(\le\) 阿基米德大小。把子式换成半不变式，是同一个经典事实 |

**结论.** **K5 记为经典局部—全局上界**，不计入新成果，不写成乘积公式，也不写成 ATG 接口。二次序的等式是判别式的素因子分解，不是新的全局公式。

**边界说明.** 上式中的 \(\sum_p(\cdot)\ln p\) 只是整数的素因子分解，与 \(\zeta\) 的 Euler 积或谱解释无关。「Z(β)=tr e^{-βH}=ζ(β) 不意味着谱含零点信息」。

---

## 4. 新旧分类（N5，第三、四周结果；待审核）

| 结果 | 分类 | 理由 |
|---|---|---|
| 第三周引理 1.1、1.2 在 \(\lambda=0\) | 经典 | 半稳定 \(\Rightarrow\) 均匀边缘（Hilbert–Mumford / 矩映射多面体的组合形式） |
| 第三周引理 1.2 的赋值版本、`Theory.md` 定理 1.2、推论 2.2 | 形状经典 | Burnol–Maculan 不稳定度量与不变式高度的不等式方向，是基本公式的一侧（按陈述，未逐行核对） |
| \(\kappa_p\)（\(\mathrm{GL}(\mathbb Z_p)\) 上的能量版本）与一阶公式（第三周定理 2.1） | **已查文献中未找到同一对象**；不申请新颖性 | 与 Burnol 的 \(\iota_v\)、Derksen 的 G-稳定秩同型但不相同；对应关系未建立。检索范围有限，见 §1 |
| 顶点引理（`Theory.md` 引理 3.1） | 预计经典 | 2×2×2 均匀边缘多面体（三维运输多面体的小情形）的顶点，组合文献中应有；未检索到具体出处 |
| 命题 4.1（\(\kappa_2(T_2)<\nu_2\)） | 具体计算；新旧未定 | 可解释为 \(\mathbb Z_2[\sqrt2]\) 的分歧现象 |
| 定理 5.1、推论 5.4 | 内容预计经典 | Bhargava–Wood 参数化的局部情形；证明是本项目写的初等证明 |
| 定理 6.2、推论 6.3 | 已知技术的移植 | 三角化来自 Derksen 命题 3.8 |
| 引理 6.4 | 标准论证 | 不变式环 \(\mathbb Q[\mathrm{Det}]\) 加环面权的计算 |
| 命题 6.7 | 经典 | 单位张量在任意特征下半稳定；Kempf、Seshadri |
| K5（命题 7.1 及 §3 的加强） | 经典局部—全局上界 | 见 §3 |

**没有一项申请 A1。** 候选仍是「上界型泛函候选」，不称新谱点、新乘积公式、完整局部价格或已实现的 ATG 接口。

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
