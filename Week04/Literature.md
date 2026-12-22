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
| M. Maculan, *Diophantine applications of geometric invariant theory* | Mém. Soc. Math. France 152 (2017)，149 页，DOI 10.24033/msmf.460（阶段审计核对） | 第 1 章：\(v\)-进不稳定度量 \(\iota_v\)；非阿基米德处 \(\iota_v(x)=0\) 当且仅当 \(x\) 剩余半稳定（Prop. 1.4；该书中「Proposition 1.4」编号出现两次，此处指第 1 章的一条）。第 4 章：极小点 \(\iff\) 剩余半稳定（Thm 4.9，假设 \(k^\circ\) universally japanese）；代数闭非平凡赋值域上，半稳定点的轨道闭包中有剩余半稳定的极小点（Cor. 4.10，把 Burnol Prop. 1 推广到 Berkovich 框架） | 书目与 Thm 4.9、Cor. 4.10 的编号已在 SMF 版核对；证明未复核 |
| J.-B. Bost, *Semi-stability and heights of cycles* | Invent. Math. 118 (1994), 223–254，DOI 10.1007/BF01231533 | 半稳定 Chow 点的高度下界 | 书目已核对；内容未读 |
| S.-W. Zhang, *Heights and reductions of semi-stable varieties* | Compositio Math. 104 (1996), 77–105 | 用 Burnol 与 Seshadri 处理非阿基米德处的稳定约化；半稳定簇的高度 | 书目、引言已核对 |
| H. Chen, *Concerning the semistability of tensor products in Arakelov geometry* | J. Math. Pures Appl.，DOI 10.1016/j.matpur.2012.09.009；卷期未核对 | Arakelov 几何中张量积的半稳定性（K2 方向的线索） | 只核对了题目与 DOI |

### 1.2 与本项目对象的关系

- **不稳定度量与 \(\kappa_p\).** `Week04/Theory.md` 推论 2.2 的左端 \(\sup_{h\in\mathrm{SL}(\mathbb Q_p)}\min v_p(hT)\) 是 \(\mathbb Q_p\)-有理点上的不稳定度量（取 \(\max\) 范数，取对数并变号），右端 \(\nu_p\) 是整不变式给出的局部高度项。Burnol–Maculan 的基本公式在**代数闭域** \(\mathbb C_p\) 上把两者等同起来（按我们对陈述的理解，未逐行核对）。
- 本项目的 \(\kappa_p\) 是受 \(\mathbb Z_p\) 整结构约束的能量型量，位于有理点轨道优化和整不变式证书之间（审核措辞；不称「非阿基米德 Kempf–Ness 不变量」）。与两端相比有两处不同：(i) 群是 \(\mathrm{GL}(\mathbb Z_p)\)，不是 \(\mathrm{GL}(\mathcal O_{\mathbb C_p})\)；(ii) 指数允许是实数（命题 2.1 的对偶），即已经包含任意分歧扩张中的对角元素。所以命题 4.1（\(\kappa_2(T_2)=1/4<\nu_2=3/4\)）中的差距**不是**来自指数的分数化，而是来自整结构 \(\mathrm{GL}_2(\mathbb Z_2)\) 太小。Burnol–Maculan 的等式是对 \(\mathcal O_{\mathbb C_p}\) 那样的非离散赋值环陈述的，而 \(\kappa^\infty\) 是有限扩张上离散赋值环的上确界，两者之间还隔着一个极限交换问题；所以**不能**由文献推出 \(\kappa^\infty(T_2)=3/4\)。\(\kappa^\infty(T_2)\in[1/4,3/4]\) 未定，作为下一阶段的问题（`Audit/Phase1.md` §A5），不预设答案。
- **第三周 N5 的线索**（「Burnol 1992、Bost 1994、Zhang 1994」）：Zhang 的相关论文是 1996 年 Compositio，不是 1994。第三周文档的年份照原样保留，在此更正。

### 1.3 Derksen 的 G-稳定秩

| 文献 | 书目 | 核对 |
|---|---|---|
| H. Derksen, *The G-stable rank for tensors and the cap set problem* | Algebra & Number Theory 16 (2022), no. 5, 1071–1097，DOI 10.2140/ant.2022.16.1071；arXiv:2002.08435（阶段审计核对期刊版；命题 3.8 在期刊版中编号相同） | 定义 1.3、命题 3.8 的陈述与证明文本已读；证明未独立复核 |

- **定义（转述）.** 对常张量 \(v\)，\(\operatorname{rk}^G_\alpha(v)=\inf\sum_i\alpha_i\operatorname{val}_t(\det g_i(t))/\operatorname{val}_t(g(t)v)\)，\(g(t)\in G(K[[t]])\)（在 \(K((t))\) 上可逆）。这是 \(t\)-进赋值下的「不稳定斜率」。
- **命题 3.8（直和可加）.** 证明的关键一步：对混合两块的 \(g(t)\)，用 \(K[[t]]\) 上的 Smith 标准形左乘可逆矩阵，把腿 1 的左下块、其余腿的右上块消成 0，于是两块的投影分别只依赖 \(a\cdot v\) 与 \(d\cdot w\)，\(\det g_i=\det a_i\det d_i\)。
- **本项目的使用.** `Week04/Theory.md` 定理 6.2 把这一三角化搬到 \(\mathcal O_K\)（\(K/\mathbb Q_p\) 有限）上，并用于 \(\kappa\) 的「加法形式」\(\sigma(h,Z)=\min v(hZ)-\sum_kv(\det h_k)/N_k\)，而非 Derksen 的比值形式。由此得到一阶 O2。技术来自 Derksen；改写与完整证明是本项目写的，按 N5 记为「已知技术的移植」。
- **差别.** Derksen 处理的是域 \(K\) 上的常张量，赋值来自形式变量 \(t\)；本项目处理的是 \(\mathbb Z_p\) 上的张量本身，赋值来自元素。两者的精确对应（例如 \(\kappa_p\) 是否等于某个 \(\mathbb Z_p\)-版本的 G-稳定秩）没有建立。

### 1.4 其他

| 文献 | 用途 | 核对 |
|---|---|---|
| G. Kempf, *Instability in invariant theory*, Ann. of Math. (2) 108 (1978), no. 2, 299–316，DOI 10.2307/1971168 | 完全域上的 Hilbert–Mumford 判据与最优去稳定化；`Theory.md` 命题 6.7 | 书目已核对（阶段审计）；「完全域、任意特征」经 Derksen 文中的转述核对；原文未读，所用结论的定理编号**未核对** |
| C. S. Seshadri, *Geometric reductivity over arbitrary base*, Adv. Math. 26 (1977), no. 3, 225–274，DOI 10.1016/0001-8708(77)90041-X | Theorem 1（基环上的几何约化性）；**Proposition 7 (2)**：约化群概形 \(G/S\)、有限个半稳定几何点 \(x_i\)，存在 \(S(V)^G\) 中正次数齐次元 \(F\) 使 \(F(x_i)\ne0\)。`Theory.md` 命题 6.7 改用后者 | 书目与这两条的陈述已核对（阶段审计，出版社页面文本）；证明未复核。第四周原写的「\(p^r\) 次幂可提升」没有对应到具体编号，不再引用 |

---

## 2. 2×2×2 整数立方体与二次序

| 文献 | 书目 | 本项目用到的内容 | 核对 |
|---|---|---|---|
| M. Bhargava, *Higher composition laws I: A new view on Gauss composition, and quadratic generalizations* | Ann. of Math. (2) 159 (2004), no. 1, 217–250，DOI 10.4007/annals.2004.159.217 | 见下表 | 书目与下表各定理的陈述已从 Annals 版全文核对（阶段审计）；证明未复核 |
| M. M. Wood, *Gauss composition over an arbitrary base* | Adv. Math. 226 (2011), 1756–1771，arXiv:1007.5285 | 任意基环上二元二次型与「二次代数 + 可迹模」的对应（Thm 1.4），与基变换相容 | 书目与定理陈述已核对 |

**Bhargava 的相关定理（阶段审计 A3 补充；审核要求准确书目、定理编号、假设）.** 记号：立方体 \(A\in\mathbb Z^2\otimes\mathbb Z^2\otimes\mathbb Z^2\)，\(\Gamma=\mathrm{SL}_2(\mathbb Z)^3\)，\(Q^A_i(x,y)=-\det(M_ix-N_iy)\)（\(M_i,N_i\) 为沿第 \(i\) 个方向的两片），三者判别式相同，记 \(\operatorname{Disc}(A)\)（即 Cayley 超行列式）。

| 编号（原文位置） | 假设 | 结论 |
|---|---|---|
| Theorem 1（§2.2） | \(D\equiv0,1\pmod4\)；\(Q_{\mathrm{id},D}\) 本原且由某个立方体三重给出 | 判别式 \(D\) 的本原二次型 \(\mathrm{SL}_2(\mathbb Z)\)-类上唯一的群结构，使「立方体律」\([Q^A_1]+[Q^A_2]+[Q^A_3]=[Q_{\mathrm{id},D}]\) 成立（\(Q^A_i\) 本原时）；等价于 Gauss 合成 |
| Theorem 2（§2.3） | 同上；**射影**立方体：三个 \(Q^A_i\) 都本原 | 判别式 \(D\) 的射影立方体的 \(\Gamma\)-类成群，\([A]\mapsto[Q^A_i]\) 是同态；单位元为三重对称立方体 \(A_{\mathrm{id},D}\)（式 (3)） |
| Theorem 11（§3.3） | 非退化立方体（\(\operatorname{Disc}\ne0\)） | 非退化 \(\Gamma\)-轨道 \(\leftrightarrow\) 同构类 \((S,(I_1,I_2,I_3))\)：\(S\) 为判别式 \(\operatorname{Disc}(A)\) 的定向二次环，\((I_1,I_2,I_3)\) 为平衡理想三元组；\(Q^A_i\) 是 \(I_i\) 的范数型 |
| Theorem 12（§3.3） | 射影立方体 | Theorem 11 限制为群同构 \(\mathrm{Cl}(\mathbb Z^2\otimes\mathbb Z^2\otimes\mathbb Z^2;D)\cong\mathrm{Cl}^+(S(D))\times\mathrm{Cl}^+(S(D))\) |

**与本项目正规形的精确关系.**
1. **基环与群不同.** Bhargava 在 \(\mathbb Z\) 上、群为 \(\Gamma=\mathrm{SL}_2(\mathbb Z)^3\)；定理 5.1 在 \(\mathbb Z_p\)（\(p\) 奇）上、群为 \(\mathrm{GL}_2(\mathbb Z_p)^3\)。所以定理 5.1 不是 Theorem 11/12 的推论，Theorem 11/12 也不是定理 5.1 的推论；本项目没有调用 Bhargava 的任何定理。把 Theorem 11 搬到 \(\mathbb Z_p\) 需要任意基环上的版本（Wood 的工作处理的是二次型的情形，立方体的任意基版本本项目没有核对）。
2. **假设不同.** Theorem 2/12 要求「射影」（三个 \(Q^A_i\) 都本原）；定理 5.1 只要求**一条**腿的 \(Q_k\) 模 \(p\) 非零，即 \(Q_k\) 在 \(p\) 处本原。\(T_p\)（三条腿都是 \(Q_k=px^2-y^2\)）满足两者。正规形本身在 \(e\ge1\) 时就不射影：\(Q_1=x^2-p^{2e}\beta y^2\) 本原，而 \(Q_2=p^e(\beta x^2-y^2)\)、\(Q_3\) 同理被 \(p^e\) 整除；定理 5.1 对它仍适用。
3. **正规形的对应.** 定理 5.1 的正规形的两片是 \(I\) 与 \(p^e\begin{pmatrix}0&\beta\\1&0\end{pmatrix}\)，与 Bhargava 式 (3) 中 \(D\equiv0\pmod4\) 的单位立方体 \(A_{\mathrm{id},D}\)（两片 \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\)、\(\begin{pmatrix}1&0\\0&D/4\end{pmatrix}\)）形状相同，至多差坐标重排与 \(\mathbb Z_p^\times\) 中的因子。按 Theorem 11 的字典，这对应 \(\mathbb Z_p\) 上的二次环 \(\mathbb Z_p[t]/(t^2-p^{2e}\beta)\) 及平凡理想三元组；\(\mathbb Z_p\) 上的 Picard 群平凡，这与「一切模 \(p\) 秩 \(\ge2\) 的轨道都含这一形状」相容。这一段是**解释**，不是证明。
4. **新颖性.** 推论 5.4 是判别式的 \(p\) 部分，审核归为经典算术字典。定理 5.1 的证明是本项目的初等证明，内容预计属于上述框架的局部情形，不申请新颖性。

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

**结论.** **K5 记为经典局部—全局上界**，不计入新成果，不写成乘积公式，也不写成 ATG 接口。第四周审核裁定：K5 作为创新线**停止**。二次序的等式是判别式的素因子分解，不是新的全局公式。

**边界说明.** 上式中的 \(\sum_p(\cdot)\ln p\) 只是整数的素因子分解，与 \(\zeta\) 的 Euler 积或谱解释无关。「Z(β)=tr e^{-βH}=ζ(β) 不意味着谱含零点信息」。

---

## 4. 新旧分类（N5，第三、四周结果；第四周审核后按裁定修订，统一分类见 `Audit/Phase1.md` §A4）

| 结果 | 分类 | 理由 |
|---|---|---|
| 第三周引理 1.1、1.2 在 \(\lambda=0\) | 经典 | 半稳定 \(\Rightarrow\) 均匀边缘（Hilbert–Mumford / 矩映射多面体的组合形式） |
| 第三周引理 1.2 的赋值版本、`Theory.md` 定理 1.2、推论 2.2 | 形状经典 | Burnol–Maculan 不稳定度量与不变式高度的不等式方向，是基本公式的一侧（按陈述，未逐行核对） |
| \(\kappa_p\)（\(\mathrm{GL}(\mathbb Z_p)\) 上的能量版本）与一阶公式（第三周定理 2.1） | **已查文献中未找到同一对象**；不申请新颖性 | 与 Burnol 的 \(\iota_v\)、Derksen 的 G-稳定秩同型但不相同；对应关系未建立。检索范围有限，见 §1 |
| 顶点引理（`Theory.md` 引理 3.1） | 预计经典 | 2×2×2 均匀边缘多面体（三维运输多面体的小情形）的顶点，组合文献中应有；未检索到具体出处 |
| 命题 4.1（\(\kappa_2(T_2)<\nu_2\)） | 具体计算；新旧未定 | 可解释为 \(\mathbb Z_2[\sqrt2]\) 的分歧现象 |
| 定理 5.1 | 内容预计经典 | Bhargava 参数化的局部类比（§2 精确关系）；证明是本项目写的初等证明 |
| 推论 5.4 | **经典算术字典**（审核裁定，新颖性不批准） | 判别式的 \(p\) 部分 |
| 定理 6.2（无条件混合基上界）、推论 6.3（O2 的条件一阶闭合） | 已知技术的移植 | 三角化来自 Derksen 命题 3.8 |
| 定理 6.6（K2 一阶，条件于 (U\(_p\))） | 条件一阶结果；新颖性不批准 | 不得写成「张量积可加性已证明」 |
| 引理 6.4 | 标准论证 | 不变式环 \(\mathbb Q[\mathrm{Det}]\) 加环面权的计算 |
| 命题 6.7 | 经典 | 单位张量在任意特征下半稳定；Kempf、Seshadri |
| K5（命题 7.1 及 §3 的加强） | 经典局部—全局上界 | 见 §3 |

**没有一项申请 A1。** 候选仍是「上界型泛函候选」，不称新谱点、新乘积公式、完整局部价格或已实现的 ATG 接口。

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
