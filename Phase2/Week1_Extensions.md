# 第二阶段 第一周：有限扩张的严格定义与基本定理

| 项 | 内容 |
|---|---|
| 依据 | `Plan/Phase2.md` V1.1「第一周」；第零步审核（`Audit/Phase2_Step0_Review.md`：计划通过，第零步 A− 通过，批准第一周；强制顺序为定义冻结 → 单调性、\(\mathrm{GL}/\mathrm{SL}\) 同值、证书保持 → Burnol–Maculan 对应表，然后才是 \(D\)、归约引理、精确算术） |
| 状态 | 项目方手写，L0。**第一周审核（`Audit/Phase2_Week1_Review.md`）：整体 A−，有条件通过。A 层（W1.1–W1.8）通过、B 层（W1.9–W1.13）通过，允许归档；C 层（Burnol–Maculan）暂缓通过，补证待审核**（`Phase2/Week1_LiteratureMap_Addendum.md`）。本文不重做，正文保持提交时的原样；§8 的引用链以补充报告为准 |
| 与第一阶段的关系 | B8（`Week04/Theory.md` 引理 6.0′）、B9（定理 6.2、推论 6.3）在第零步**未审核、未通过**。本文在冻结的定义下**重新证明**，不沿用、不引用它们的第一阶段版本作为依据 |
| 配套 | `Phase2/Week1_LiteratureMap.md`（Burnol–Maculan 对应表，第三项交付）；`scripts/phase2_ext_check.py` |
| 不做的事 | 不做第二周的 \(T_2\) 扩张计算；第零步 §2.5 的非分歧提示仍不是结论 |

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。** 本文是局部算术张量几何的 L0 结果，不涉及 RH。

---

## 0. 结论一览（按审核的 A/B/C 层次）

| 层 | 编号 | 内容 | 证明 |
|---|---|---|---|
| A | 定义 W1.1 | \(\kappa_L\)、\(\kappa_p^\infty\)、\(\kappa^{\mathrm{unr}}\)、\(\kappa^{(\le E)}\)、\(\kappa^{\mathrm{rad}}\) 的冻结定义 | 引用第零步 §1，只补扩张部分 |
| A | 引理 W1.2 | 同构不变（与嵌入无关） | 手写 |
| A | 引理 W1.3 | 单调性 \(\kappa_K\le\kappa_L\)（\(K\subseteq L\)），特别地 \(\kappa_p\le\kappa_L\) | 手写 |
| A | 引理 W1.4 | \(\mathrm{GL}/\mathrm{SL}\) 同值（矩阵分解 \(g=ds\)） | 手写 |
| A | 引理 W1.5 | 证书在 \(\mathcal O_L\) 上保持：\(m_L(gT)\le v_p(f(T))/\deg f\) | 手写 |
| A | 命题 W1.6 | \(\nu\) 不随 \(L\) 改变，即使允许 \(\mathcal O_L\) 系数的半不变式 | 手写（格论证） |
| A | **定理 W1.7** | \(\boxed{\kappa_p(T)\le\kappa_L(T)\le\nu_p(T)}\)，右端不依赖 \(L\) | W1.3 + W1.5 |
| A | 命题 W1.8 | 扩张版 Cartan 夹逼：\(\sup_{h\in\prod\mathrm{SL}(L)}\min v(hT)\le\kappa_L(T)\) | 手写（\(\mathcal O_L\) 上 Smith 标准形，经典） |
| B | 命题 W1.9 | 计划命题 3.1：统一顶点分母 \(D\)；每个 \(L\) 上取到；分歧指数有界的非空族上取到 | 手写；2×2×2 的 \(D=4\) 由第零步 (V′) |
| B | 注 W1.10 | 计划注 3.2：\(\kappa^{\mathrm{unr}}\) 取到；第三层 \(\iff\) 存在 \(E\) | 手写 |
| B | 命题 W1.11 | 计划定义 3.3 (i)–(iii)：\(\kappa^{\mathrm{rad}}\) 与选取无关、单调极限、等于 \(\sup_q\kappa_{\mathbb Q_p(p^{1/q})}\) | 手写 |
| B9 | 定理 W1.12 | 第一阶段定理 6.2 的重证，界写成 \(\frac12(\kappa^{\mathrm{rad}}(T)+\kappa^{\mathrm{rad}}(U))\)（观察 3.4） | 手写；推论 6.3 留第四周 |
| B | 引理 W1.13 | \(\mathcal O_L\) 上的归约引理（截断赋值、截断能量、有限模数上界） | 手写 |
| B | §7 | \(\mathcal O_L/p^M\) 的精确算术（Eisenstein 型与非分歧型） | 脚本，四类输出 |
| C | — | Burnol–Maculan：**经推导适用（暂缓通过，补证待审核）**：对一切 \(\nu_p(T)<\infty\) 的 \(T\)，\(\kappa_p^\infty(T)=\nu_p(T)\)，若获批则第二层是经典理论的推论 | `Week1_LiteratureMap.md`、`Week1_LiteratureMap_Addendum.md` |

**第一周没有发现单调性或证书保持在冻结定义下不能证明的情况**（计划的停止条件未触发）。

---

## 1. 定义冻结（第一项交付）

**第零步 §1 的定义不变**：\(v_p\)、张量格式 \((n_1,n_2,n_3)\) 与 \(N=[n_1]\times[n_2]\times[n_3]\)、群作用、均匀边缘多面体 \(P(S)\)、能量 \(m_p\)（\(P=\varnothing\) 时 \(+\infty\)）、\(\kappa_p\)、整系数半不变式（约定 C1：\(d\ge1\)；由平衡引理 \(m_k=d/n_k\)）、\(\nu_p\)、2×2×2 记号，以及约定 C2（**只研究 \(\nu_p(T)<\infty\) 的 \(T\)**）。下面只补扩张所需的部分；凡未提到的，按第零步 §1 理解。

**定义 W1.1.**
1. *域.* 固定 \(\mathbb Q_p\) 的代数闭包 \(\bar{\mathbb Q}_p\)。「有限扩张 \(L\)」指 \(\bar{\mathbb Q}_p\) 中 \(\mathbb Q_p\) 的有限子扩张（引理 W1.2 说明取遍抽象的有限扩张给出同样的值）。
2. *赋值.* \(v\) 是 \(v_p\) 在 \(\bar{\mathbb Q}_p\) 上的唯一延拓，\(v(p)=1\)；\(v_L=v|_L\) 是 \(v_p\) 在 \(L\) 上的唯一延拓。\(v_L(L^\times)=\frac1{e_L}\mathbb Z\)，\(e_L\) 是分歧指数，\(f_L\) 是剩余次数，\(e_Lf_L=[L:\mathbb Q_p]\)。\(\mathcal O_L=\{v_L\ge0\}\)，\(\pi_L\) 是素元（\(v(\pi_L)=1/e_L\)）。\(v(0)=+\infty\)。
3. *张量.* \(T\in\mathbb Z_p^N\)，经 \(\mathbb Z_p\subseteq\mathcal O_L\) 看作 \(\mathcal O_L\) 系数；**不在 \(L\) 上换张量**。
4. *群.* \(G(\mathcal O_L)=\prod_k\mathrm{GL}_{n_k}(\mathcal O_L)\)（元素与逆的元素都在 \(\mathcal O_L\) 中，等价于 \(\det g_k\in\mathcal O_L^\times\)），作用公式同第零步 §1。
5. *能量与 \(\kappa_L\).* 对 \(X\in\mathcal O_L^N\)，\(m_L(X)=\min_{\pi\in P(\operatorname{supp}X)}\sum_x\pi_xv_L(X_x)\)（\(P=\varnothing\) 时 \(+\infty\)），即第零步的 \(m_p\) 把 \(v_p\) 换成 \(v_L\)；
\[
\kappa_L(T)=\sup_{g\in G(\mathcal O_L)}m_L(gT).
\]
\(L=\mathbb Q_p\) 时 \(m_L=m_p\)、\(\kappa_L=\kappa_p\)。**不用最小赋值形式**（计划 §2.1：它恒等于 \(\min_xv(T_x)\)）。
6. *族上的上确界.*
\[
\kappa_p^\infty(T)=\sup_L\kappa_L(T),\quad
\kappa^{\mathrm{unr}}(T)=\sup_{e_L=1}\kappa_L(T),\quad
\kappa^{(\le E)}(T)=\sup_{e_L\le E}\kappa_L(T),\quad
\kappa^{\mathrm{rad}}(T)=\sup_n\kappa_{L_n}(T),
\]
其中 \(L_n=\mathbb Q_p(\varpi_n)\) 是计划定义 3.3 的递增根式塔：\(\varpi_1=p\)，\(\varpi_n^{\,n}=\varpi_{n-1}\)（\(n\ge2\)），于是 \(\varpi_n^{\,n!}=p\)。

**与第一阶段定义 6.0 的比较.** 内容相同（第一阶段记 \(K\)），本文增加 \(\kappa^{\mathrm{unr}}\)、\(\kappa^{(\le E)}\)、\(\kappa^{\mathrm{rad}}\) 并把适用范围限定为约定 C2。

---

## 2. A 层：同构不变、单调性、\(\mathrm{GL}/\mathrm{SL}\)、证书（第二项交付）

以下 \(T\in\mathbb Z_p^N\)，\(\nu_p(T)<\infty\)。

**引理 W1.2（同构不变）.** 设 \(L,L'\) 是 \(\mathbb Q_p\) 的有限扩张（不必在 \(\bar{\mathbb Q}_p\) 中），各自带 \(v_p\) 的唯一延拓，\(\sigma:L\to L'\) 是 \(\mathbb Q_p\)-同构。则 \(\kappa_L(T)=\kappa_{L'}(T)\)。特别地 \(\kappa_L\) 只依赖 \(L\) 的 \(\mathbb Q_p\)-同构类，与嵌入 \(L\hookrightarrow\bar{\mathbb Q}_p\) 的选取无关。

*证明.* \(v_{L'}\circ\sigma\) 是 \(L\) 上的赋值，限制到 \(\mathbb Q_p\) 为 \(v_p\)（\(\sigma\) 固定 \(\mathbb Q_p\)）。\(\mathbb Q_p\) 完备，\(v_p\) 在有限扩张上的延拓唯一，故 \(v_{L'}\circ\sigma=v_L\)。于是 \(\sigma(\mathcal O_L)=\mathcal O_{L'}\)，逐元素作用的 \(\sigma\) 是双射 \(G(\mathcal O_L)\to G(\mathcal O_{L'})\)。\(T\) 的元素在 \(\mathbb Q_p\) 中被 \(\sigma\) 固定，所以 \(\sigma((gT)_x)=(\sigma(g)T)_x\)：两者支撑相同、对应元素赋值相同，\(m_L(gT)=m_{L'}(\sigma(g)T)\)。对 \(g\) 取上确界。∎

**引理 W1.3（单调性）.** 若 \(K\subseteq L\) 都是有限扩张，则 \(\kappa_K(T)\le\kappa_L(T)\)。特别地（\(K=\mathbb Q_p\)）\(\kappa_p(T)\le\kappa_L(T)\)。

*证明.* \(\mathcal O_K=\mathcal O_L\cap K\)，且 \(g\in\mathrm{GL}_n(\mathcal O_K)\) 的逆也在 \(\mathcal O_K\) 中，故 \(G(\mathcal O_K)\subseteq G(\mathcal O_L)\)。对 \(g\in G(\mathcal O_K)\)，\(gT\in\mathcal O_K^N\)，支撑不依赖在哪个域中看，且 \(v_L|_K=v_K\)（两者都是 \(v|_K\)）。所以 \(m_K(gT)=m_L(gT)\le\kappa_L(T)\)；对 \(g\in G(\mathcal O_K)\) 取上确界。∎

**推论.** 有限子扩张族在包含关系下是有向的（两个有限子扩张含于它们的合成域），所以 \(\kappa_p^\infty=\lim_L\kappa_L\)（有向极限）。

**引理 W1.4（\(\mathrm{GL}/\mathrm{SL}\) 同值）.** 记 \(\kappa_L^{\mathrm{SL}}(T)=\sup_{s\in\prod_k\mathrm{SL}_{n_k}(\mathcal O_L)}m_L(sT)\)。则 \(\kappa_L^{\mathrm{SL}}(T)=\kappa_L(T)\)。

*证明.* \(\prod\mathrm{SL}_{n_k}(\mathcal O_L)\subseteq G(\mathcal O_L)\)，故 \(\le\)。反过来，设 \(g\in G(\mathcal O_L)\)。令 \(u_k=\det g_k\in\mathcal O_L^\times\)，\(d_k=\operatorname{diag}(u_k,1,\dots,1)\)，\(s_k=d_k^{-1}g_k\)。\(d_k^{-1}=\operatorname{diag}(u_k^{-1},1,\dots,1)\) 的元素在 \(\mathcal O_L\) 中，所以 \(s_k\) 的元素在 \(\mathcal O_L\) 中，且 \(\det s_k=1\)：\(s_k\in\mathrm{SL}_{n_k}(\mathcal O_L)\)，\(g_k=d_ks_k\)。逐腿作用给出
\[
(gT)_x=(d(sT))_x=\Bigl(\prod_{k:\ x_k\ \text{为第一个指标}}u_k\Bigr)(sT)_x ,
\]
（乘积取遍「\(x_k\) 是腿 \(k\) 的第一个指标」的那些 \(k\)）。单位因子不改变是否为零，也不改变赋值，所以 \(\operatorname{supp}gT=\operatorname{supp}sT\)、\(v((gT)_x)=v((sT)_x)\)，\(m_L(gT)=m_L(sT)\le\kappa_L^{\mathrm{SL}}(T)\)。不需要扩大域，也不需要单位开方。∎

**引理 W1.5（证书在 \(\mathcal O_L\) 上保持）.** 设 \(f\) 是 \(d\) 次整系数半不变式（第零步 §1 的定义：系数在 \(\mathbb Z\) 中，**不**扩大到 \(\mathcal O_L\)），\(f(T)\ne0\)。则对一切 \(g\in G(\mathcal O_L)\)：\(P(\operatorname{supp}gT)\ne\varnothing\)，且
\[
m_L(gT)\le\frac{v_L(f(gT))}{d}=\frac{v_p(f(T))}{d}.
\]

*证明.* 逐项对应第零步 §3 的表格。
1. *恒等式.* \(F(g,X)=f(gX)-\prod_k\det(g_k)^{d/n_k}f(X)\in\mathbb Z[g,X]\) 是零多项式（第零步 §3：它在 Zariski 稠密集 \(\prod\mathrm{GL}_{n_k}(\mathbb Q)\times\mathbb Q^N\) 上为零）。所以对交换环 \(\mathcal O_L\) 上的 \(g,T\) 也有 \(f(gT)=\chi(g)f(T)\)，\(\chi(g)=\prod_k\det(g_k)^{d/n_k}\in\mathcal O_L^\times\)。故 \(f(gT)\ne0\)，\(v_L(f(gT))=v_L(f(T))=v_p(f(T))\)（\(f(T)\in\mathbb Z_p\)，\(v_L\) 延拓 \(v_p\)）。
2. *超度量.* 记 \(X=gT\)，\(f(X)=\sum_ec_eX^e\)，\(c_e\in\mathbb Z\)，\(v(c_e)\ge0\)。\(f(X)\ne0\)，所以有某个 \(c_eX^e\ne0\) 满足 \(v(X^e)\le v(c_eX^e)\le v(f(X))\)（若一切非零项的赋值都 \(>v(f(X))\)，和的赋值也 \(>v(f(X))\)，矛盾）。
3. *单项式给出均匀边缘分布.* \(X^e\ne0\) 蕴含 \(e_x>0\Rightarrow X_x\ne0\)。由平衡引理（第三周引理 1.1，第零步 B1 复核：\(c_e\ne0\) 的单项式在每条腿的每个指标上次数都是 \(d/n_k\)），\(\pi=\frac1d\sum_xe_x\delta_x\in P(\operatorname{supp}X)\)。
4. \(m_L(X)\le\sum_x\pi_xv(X_x)=v(X^e)/d\le v(f(X))/d\)。∎

**命题 W1.6（\(\nu\) 不随 \(L\) 改变）.** 对有限扩张 \(L\)，令 \(\nu_L^{\mathcal O}(T)\) 为把 \(\nu_p\) 定义中的「整系数（\(\mathbb Z\)）半不变式」换成「系数在 \(\mathcal O_L\) 中、对 \(g\in\prod\mathrm{GL}_{n_k}(L)\) 满足半不变恒等式的 \(d\ge1\) 次齐次多项式」并用 \(v_L\) 得到的量。则 \(\nu_L^{\mathcal O}(T)=\nu_p(T)\)。

所以「\(\nu_p\) 不依赖 \(L\)」有两层含义：按定义（\(\mathbb Z\) 系数）它显然与 \(L\) 无关；**即使允许 \(\mathcal O_L\) 系数**，也得到同一个值。后一层在文献对应（`Week1_LiteratureMap.md` §3 第 3 步，\(L=\mathbb Q_p\) 的情形）中用到。

*证明.* 对域 \(F\supseteq\mathbb Q\) 与 \(d\ge1\)，令 \(W_d(F)\subseteq F[X]_d\) 为 \(F\) 上 \(d\) 次半不变式（连同 0）。
1. *平衡.* 若 \(0\ne f\in F[X]_d\) 满足 \(f(gX)=\prod_k\det(g_k)^{m_k}f(X)\)，取 \(g\) 在腿 \(k\) 上为 \(\lambda I\)、其余为 \(I\)：左边 \(=f(\lambda X)=\lambda^df(X)\)，右边 \(=\lambda^{n_km_k}f(X)\)，对无穷多个 \(\lambda\) 成立，故 \(m_k=d/n_k\)。所以 \(n_k\nmid d\) 时 \(W_d(F)=0\)；否则 \(W_d(F)\) 是线性方程组「\(f(gX)-\prod\det(g_k)^{d/n_k}f(X)\) 的每个系数为 0」（作为 \(F[g,X]\) 中的多项式；\(F\) 无限，「对一切 \(g\in\mathrm{GL}(F)\)」与多项式恒等式等价，理由同第零步 §3）的解空间，方程的系数在 \(\mathbb Z\) 中。线性方程组的解空间与域扩张交换：\(W_d(F)=W_d(\mathbb Q)\otimes_{\mathbb Q}F\)。
2. *格.* \(\Lambda=W_d(\mathbb Q)\cap\mathbb Z[X]_d\) 是 \(\mathbb Z[X]_d\) 的**饱和**子格：若 \(h\in\mathbb Z[X]_d\)、\(0\ne c\in\mathbb Z\)、\(ch\in\Lambda\)，则 \(h\in W_d(\mathbb Q)\)，故 \(h\in\Lambda\)。有限生成自由 \(\mathbb Z\)-模的饱和子模是直和因子（商无挠，从而自由），所以 \(\Lambda\) 的一组基 \(f_1,\dots,f_r\) 可以扩充为 \(\mathbb Z[X]_d\) 的基（单项式基的某个 \(\mathbb Z\)-基变换）。又 \(\Lambda\otimes\mathbb Q=W_d(\mathbb Q)\)（任一元素乘以分母落入 \(\Lambda\)）。
3. *\(\mathcal O_L\) 系数.* 设 \(f\in W_d(L)\) 的系数在 \(\mathcal O_L\) 中。由 1、2，\(f=\sum_ic_if_i\)，\(c_i\in L\)。\(f_1,\dots,f_r\) 是 \(\mathbb Z[X]_d\) 的某组基的一部分，从而是 \(\mathcal O_L[X]_d\) 的某组 \(\mathcal O_L\)-基的一部分；\(f\in\mathcal O_L[X]_d\) 在这组基下的坐标在 \(\mathcal O_L\) 中，所以 \(c_i\in\mathcal O_L\)。
4. 若 \(f(T)\ne0\)，则 \(v_L(f(T))\ge\min_{i:\ f_i(T)\ne0}\bigl(v(c_i)+v_p(f_i(T))\bigr)\ge\min_{i:\ f_i(T)\ne0}v_p(f_i(T))\ge d\,\nu_p(T)\)（每个 \(f_i\) 是 \(d\) 次整系数半不变式；若一切 \(f_i(T)=0\) 则 \(f(T)=0\)）。故 \(\nu_L^{\mathcal O}(T)\ge\nu_p(T)\)。反向不等式由 \(\mathbb Z\subseteq\mathcal O_L\) 与 \(v_L|_{\mathbb Q_p}=v_p\) 直接得到。∎

**定理 W1.7（扩张后的证书链）.** 对一切有限扩张 \(L\)：
\[
\boxed{\ \kappa_p(T)\ \le\ \kappa_L(T)\ \le\ \nu_p(T)\ }
\]
右端由 \(\mathbb Z\) 系数半不变式与 \(v_p\) 定义，不依赖 \(L\)（命题 W1.6：允许 \(\mathcal O_L\) 系数也不变）。因此 \(\kappa_p\le\kappa^{\mathrm{unr}},\ \kappa^{\mathrm{rad}},\ \kappa^{(\le E)}\le\kappa_p^\infty\le\nu_p\)。

*证明.* 左边是引理 W1.3（\(K=\mathbb Q_p\)）。右边：对每个 \(f(T)\ne0\) 的整系数半不变式 \(f\)，由引理 W1.5，\(m_L(gT)\le v_p(f(T))/\deg f\) 对一切 \(g\in G(\mathcal O_L)\)；先对 \(g\) 取上确界，再对 \(f\) 取下确界。族的不等式由定义与单调性。∎

---

## 3. 扩张版 Cartan 夹逼

**命题 W1.8.** 对有限扩张 \(L\)：
\[
\sup_{h\in\prod_k\mathrm{SL}_{n_k}(L)}\ \min_xv_L((hT)_x)\ \le\ \kappa_L(T)\ \le\ \nu_p(T).
\]

*证明.* 右边是定理 W1.7。左边：\(\mathcal O_L\) 是离散赋值环（主理想整环）。对 \(h_k\in\mathrm{SL}_{n_k}(L)\)，取 \(c\in L^\times\) 使 \(ch_k\) 的元素在 \(\mathcal O_L\) 中，由初等因子定理（Smith 标准形，经典）得 \(ch_k=\gamma_k\operatorname{diag}(\pi_L^{w'_a})\gamma'_k\)，\(\gamma_k,\gamma'_k\in\mathrm{GL}_{n_k}(\mathcal O_L)\)；除以 \(c\) 并把 \(c\) 的单位部分并入 \(\gamma_k\)，得
\[
h_k=\gamma_k\,\operatorname{diag}(\pi_L^{w^{(k)}_1},\dots,\pi_L^{w^{(k)}_{n_k}})\,\gamma'_k,\qquad w^{(k)}\in\mathbb Z^{n_k}.
\]
取行列式的赋值：\(0=v(\det h_k)=\frac1{e_L}\sum_aw^{(k)}_a\)，即 \(\sum_aw^{(k)}_a=0\)。\(\gamma\in G(\mathcal O_L)\) 不改变最小赋值（计划 §2.1：\(\min v(\gamma X)\ge\min v(X)\) 且对 \(\gamma^{-1}\) 同理）。记 \(X=\gamma'T\)，\(y^{(k)}_a=w^{(k)}_a/e_L\)（每条腿和为 0）：
\[
\min_xv((hT)_x)=\min_{x\in\operatorname{supp}X}\Bigl(v(X_x)+\sum_ky^{(k)}_{x_k}\Bigr)\le\sum_x\pi_x\Bigl(v(X_x)+\sum_ky^{(k)}_{x_k}\Bigr)=\sum_x\pi_xv(X_x)
\]
对任一 \(\pi\in P(\operatorname{supp}X)\)（最小值不超过加权平均；最后一步因为 \(\sum_x\pi_x\sum_ky^{(k)}_{x_k}=\sum_k\frac1{n_k}\sum_ay^{(k)}_a=0\)）。对 \(\pi\) 取最小值得 \(\le m_L(\gamma'T)\le\kappa_L(T)\)。只用到弱对偶，不需要线性规划强对偶。∎

**用途.** 显式的 \(h\in\prod\mathrm{SL}(L)\) 给出 \(\kappa_L\) 的下界（第二周的工具，计划 §4.1 末行）。与 `Week1_LiteratureMap.md` 合起来，它是第二层论证中「不需要极限交换」的原因：对每个有限 \(L\) 分别夹逼。

---

## 4. B 层：统一顶点分母与取到性

**命题 W1.9（计划命题 3.1）.** 固定格式。
0. *统一分母.* 存在正整数 \(D\)，使对**一切**非空 \(S\subseteq N\)，\(P(S)\) 的每个顶点的坐标都属于 \(\frac1D\mathbb Z\)。对 2×2×2，\(D=4\)。
1. 对每个有限扩张 \(L\)：\(\kappa_L(T)\in\frac1{De_L}\mathbb Z\cap[\min_xv_p(T_x),\nu_p(T)]\)，且由某个 \(g\in G(\mathcal O_L)\) 取到。
2. 若 \(\mathcal F\) 是非空的有限扩张族，\(e_L\le E\)（\(L\in\mathcal F\)），则 \(\{\kappa_L(T):L\in\mathcal F\}\subseteq\frac1{D\cdot E!}\mathbb Z\cap[\min v_p(T),\nu_p(T)]\) 是有限集，\(\sup_{L\in\mathcal F}\kappa_L(T)\) 由某个 \(L\in\mathcal F\) 取到。**不要求 \(\mathcal F\) 有向。**

*证明.* (0) \(P(S)=\{\pi\in\mathbb R^S:\pi\ge0,\ A_S\pi=b\}\)，\(A_S\) 的行以 \((k,a)\) 编号，元素 \([x_k=a]\in\{0,1\}\)，\(b_{(k,a)}=1/n_k\)。\(P(S)\) 有界（\(\pi\ge0\) 且总和为 1）。顶点即基本可行解：存在 \(J\subseteq S\)，\(A_S\) 的 \(J\) 列线性无关，\(\pi\) 在 \(J\) 外为 0，\(\pi_J\) 是 \(A_J\pi_J=b\) 的唯一解。取 \(|J|\) 行 \(R\) 使 \(A_{R,J}\) 可逆，由 Cramer 法则 \(\pi_J=A_{R,J}^{-1}b_R\)，坐标的分母整除 \(\det A_{R,J}\cdot\operatorname{lcm}(n_k)\)。\((S,J,R)\) 只有有限多种，取 \(D=\operatorname{lcm}(n_1,n_2,n_3)\cdot\operatorname{lcm}_{S,J,R}|\det A_{R,J}|\) 即可（也可取更小的：全部顶点坐标分母的最小公倍数）。2×2×2：第零步 (V′) 对全部 255 个非空 \(S\) 精确枚举，顶点坐标的公分母为 4（EXACT EXHAUSTIVE）。

(1) 对 \(g\in G(\mathcal O_L)\)，\(P(\operatorname{supp}gT)\ne\varnothing\)（引理 W1.5），线性函数在非空多胞形上的最小值在某个顶点取到：\(m_L(gT)=\sum_x\pi_xv_L((gT)_x)\)，\(\pi_x\in\frac1D\mathbb Z_{\ge0}\)，\(v_L((gT)_x)\in\frac1{e_L}\mathbb Z_{\ge0}\)，故 \(m_L(gT)\in\frac1{De_L}\mathbb Z\)。下界：\(m_L(gT)\ge\min_xv((gT)_x)=\min_xv(T_x)\)（平均不小于最小值；最小赋值在 \(G(\mathcal O_L)\) 下不变）。上界：定理 W1.7。所以 \(\{m_L(gT):g\}\) 含于一个有限集，上确界是最大值，由某个 \(g\) 取到。

(2) \(e_L\le E\Rightarrow\frac1{e_L}\mathbb Z\subseteq\frac1{E!}\mathbb Z\)，由 (1) 值集含于有限集 \(\frac1{D\cdot E!}\mathbb Z\cap[\min v_p(T),\nu_p(T)]\)。非空有限实数集的上确界是最大值。∎

**注 W1.10（计划注 3.2）.**
1. *非分歧族.* 由 (2)（\(E=1\)），\(\kappa^{\mathrm{unr}}(T)=\kappa_{L_0}(T)\) 对某个有限非分歧 \(L_0\)。非分歧子扩张族是有向的（\(\bar{\mathbb Q}_p\) 中两个有限非分歧子扩张的合成仍是有限非分歧的：它们分别是 \(\mathbb Q_p(\zeta_{p^a-1})\)、\(\mathbb Q_p(\zeta_{p^b-1})\)，含于 \(\mathbb Q_p(\zeta_{p^{ab}-1})\)），配合单调性：一切含 \(L_0\) 的有限非分歧 \(L\) 都有 \(\kappa_{L_0}\le\kappa_L\le\kappa^{\mathrm{unr}}=\kappa_{L_0}\)。**这只说明 \(\kappa^{\mathrm{unr}}(T)\) 被某个有限非分歧扩张取到，不给出它的值**；第零步 §2.5 的 \(\kappa^{\mathrm{unr}}(T_2)=1/4\) 仍只是提示，是第二周的第一个严格命题。
2. *第三层的等价表述.* 「存在有限 \(L\) 使 \(\kappa_L(T)=\kappa_p^\infty(T)\)」\(\iff\)「存在 \(E\) 使 \(\kappa^{(\le E)}(T)=\kappa_p^\infty(T)\)」。\(\Rightarrow\)：取 \(E=e_L\)，由 \(\kappa_L\le\kappa^{(\le E)}\le\kappa_p^\infty\)。\(\Leftarrow\)：由 (2)，\(\kappa^{(\le E)}(T)=\kappa_L(T)\) 对某个 \(e_L\le E\) 的 \(L\)。
3. *不适用的族.* 全部有限扩张与根式塔的分歧指数无界，(2) 不适用，命题 W1.9 不能证明 \(\kappa_p^\infty\) 或 \(\kappa^{\mathrm{rad}}\) 被取到。

**命题 W1.11（计划定义 3.3 (i)–(iii)）.**
- (i) 每个 \(L_n\) 与 \(\mathbb Q_p[x]/(x^{n!}-p)\) 同构，所以 \(\kappa_{L_n}\) 与 \(\varpi_n\) 的选取无关，\(\kappa^{\mathrm{rad}}\) 良定。
- (ii) \(L_{n-1}\subseteq L_n\)，\(\kappa_{L_n}(T)\) 随 \(n\) 单调不减，\(\kappa^{\mathrm{rad}}(T)=\lim_n\kappa_{L_n}(T)\)。
- (iii) 对每个 \(q\ge1\) 与 \(x^q-p\) 在 \(\bar{\mathbb Q}_p\) 中的任一根 \(\alpha\)：\(\kappa_{\mathbb Q_p(\alpha)}(T)\le\kappa_{L_q}(T)\)。因此 \(\sup_q\kappa_{\mathbb Q_p(p^{1/q})}(T)=\kappa^{\mathrm{rad}}(T)\)（左边是第一阶段的 \(\kappa^{\mathrm{ram}}\)，与根的选取无关）。

*证明.* \(x^m-p\) 是 Eisenstein 多项式，在 \(\mathbb Q_p\) 上不可约。(i) \(\varpi_n\) 是 \(x^{n!}-p\) 的根，故 \(L_n=\mathbb Q_p(\varpi_n)\cong\mathbb Q_p[x]/(x^{n!}-p)\)；不同选取给出同构的域，由引理 W1.2 值相同。(ii) \(\varpi_{n-1}=\varpi_n^{\,n}\in L_n\)；引理 W1.3。(iii) \(\beta=\varpi_q^{(q-1)!}\in L_q\) 满足 \(\beta^q=\varpi_q^{q!}=p\)，所以 \(\mathbb Q_p(\alpha)\cong\mathbb Q_p[x]/(x^q-p)\cong\mathbb Q_p(\beta)\subseteq L_q\)；由引理 W1.2、W1.3，\(\kappa_{\mathbb Q_p(\alpha)}=\kappa_{\mathbb Q_p(\beta)}\le\kappa_{L_q}\le\kappa^{\mathrm{rad}}\)。反过来 \(L_n\) 本身是 \(q=n!\) 时的 \(\mathbb Q_p(p^{1/q})\)（\(\varpi_n^{n!}=p\)），所以 \(\sup_q\ge\kappa^{\mathrm{rad}}\)。∎

\(\kappa^{\mathrm{rad}}\le\kappa_p^\infty\) 显然；**是否相等不证明、不假设**。注意 `Week1_LiteratureMap.md` 的第二层论证用到的是 \(\mathbb C_p\) 中 \(\bar{\mathbb Q}_p\) 的稠密性；根式塔的并在 \(\mathbb C_p\) 中不稠密，那个论证不能直接用于 \(\kappa^{\mathrm{rad}}\)。

---

## 5. B9 的重证：定理 6.2 以 \(\kappa^{\mathrm{rad}}\) 表述（观察 3.4）

**定理 W1.12.** 设 \(T,U\in\mathbb Z_p^N\) 同格式，\(\nu_p(T),\nu_p(U)<\infty\)，\(Z=T\oplus U\)（分块对角放置，格式 \((2n_k)\)）。则对一切 \(g\in\prod_k\mathrm{GL}_{2n_k}(\mathbb Z_p)\)：\(P(\operatorname{supp}gZ)\ne\varnothing\)，且
\[
m_p(gZ)\ \le\ \tfrac12\bigl(\kappa^{\mathrm{rad}}(T)+\kappa^{\mathrm{rad}}(U)\bigr)\ \le\ \tfrac12\bigl(\kappa_p^\infty(T)+\kappa_p^\infty(U)\bigr).
\]

*证明.* 记 \(N_k=2n_k\)。对有限扩张 \(K\) 与 \(h\in\prod\mathrm{GL}_{N_k}(K)\)，令 \(\sigma(h,Z)=\min_xv((hZ)_x)-\sum_kv(\det h_k)/N_k\)。\(\sigma\) 在 \(h_k\mapsto ch_k\)（\(c\in K^\times\)）下不变（第一项加 \(v(c)\)，第二项加 \(N_kv(c)/N_k\)），在 \(h\mapsto\gamma h\)（\(\gamma\in\prod\mathrm{GL}_{N_k}(\mathcal O_K)\)）下也不变。

*第一步（对每个 \(K\)：\(\sigma(h,Z)\le\frac12(\kappa_K(T)+\kappa_K(U))\)；三角化取自 Derksen，见 `Week04/Literature.md` §1.3）.* 可设 \(h\) 的元素在 \(\mathcal O_K\) 中。腿 1：\(h_1\) 的前 \(n_1\) 列 \(\binom{a_1}{c_1}\) 列满秩；由 \(\mathcal O_K\) 上的 Smith 标准形，存在 \(P\in\mathrm{GL}_{N_1}(\mathcal O_K)\) 使 \(P^{-1}\binom{a_1}{c_1}=\binom{r}{0}\)；以 \(P^{-1}h_1\) 代替 \(h_1\)（\(\sigma\) 不变），得 \(c_1=0\)。腿 2、3：对后 \(n_k\) 列同样处理，得右上块 \(b_2=b_3=0\)。于是 \(h_1=\bigl(\begin{smallmatrix}a_1&b_1\\0&d_1\end{smallmatrix}\bigr)\)，\(h_k=\bigl(\begin{smallmatrix}a_k&0\\c_k&d_k\end{smallmatrix}\bigr)\)（\(k=2,3\)），\(\det h_k=\det a_k\det d_k\ne0\)。在三条腿都取第一块的坐标上 \(hZ=a\cdot T\)（\(U\) 的贡献含因子 \(b_2=0\)）；都取第二块的坐标上 \(hZ=d\cdot U\)（\(T\) 的贡献含因子 \(c_1=0\)）。所以
\[
\sigma(h,Z)\le\min\bigl(\min v(aT),\min v(dU)\bigr)-\sum_k\frac{v(\det a_k)+v(\det d_k)}{2n_k}\le\tfrac12\sigma(a,T)+\tfrac12\sigma(d,U),
\]
\(\sigma(a,T)=\min v(aT)-\sum_kv(\det a_k)/n_k\)。由 Smith 标准形 \(a_k=\gamma_k\operatorname{diag}(\pi_K^{w^{(k)}})\gamma'_k\)，令 \(y^{(k)}_a=(w^{(k)}_a-\bar w^{(k)})/e_K\)（\(\bar w\) 为平均，每条腿和为 0），与命题 W1.8 的证明相同：\(\sigma(a,T)=\min_x\bigl(v((\gamma'T)_x)+\sum_ky^{(k)}_{x_k}\bigr)\le m_K(\gamma'T)\le\kappa_K(T)\)。

*第二步（\(P(\operatorname{supp}gZ)\ne\varnothing\)）.* 反设 \(S=\operatorname{supp}gZ\) 上没有均匀边缘分布。由 Farkas 引理（有理数据），存在有理 \(z\) 使 \(\sum_kz^{(k)}_{x_k}\ge0\)（\(x\in S\)）且 \(\sum_k\frac1{N_k}\sum_az^{(k)}_a<0\)；令 \(y^{(k)}_a=z^{(k)}_a-\frac1{N_k}\sum_bz^{(k)}_b\)，则每条腿和为 0，且 \(\sum_ky^{(k)}_{x_k}>0\)（\(x\in S\)）。乘以公分母得整数 \(w\)，\(\sum_kw^{(k)}_{x_k}\ge1\)。令 \(h_t=\operatorname{diag}(p^{tw})g\in\prod\mathrm{GL}_{N_k}(\mathbb Q_p)\)：\(v(\det h_{t,k})=0\)，\(\sigma(h_t,Z)\ge t+\min v(gZ)\to\infty\)。但第一步（\(K=\mathbb Q_p\)）给出 \(\sigma\le\frac12(\kappa_p(T)+\kappa_p(U))\le\frac12(\nu_p(T)+\nu_p(U))<\infty\)，矛盾。

*第三步（\(m\) 的上界只用根式塔）.* 由线性规划强对偶（经典；第一阶段命题 2.1 的形式），\(m_p(gZ)=\max_y\min_x\bigl(v((gZ)_x)+\sum_ky^{(k)}_{x_k}\bigr)\)（\(y\) 每条腿和为 0），最优解可取有理数，公分母记为 \(q\)。在 \(L_q\) 中取 \(\beta=\varpi_q^{(q-1)!}\)，\(v(\beta)=1/q\)。令 \(h=\operatorname{diag}(\beta^{qy})g\in\prod\mathrm{GL}_{N_k}(L_q)\)：\(\det\operatorname{diag}(\beta^{qy^{(k)}})=\beta^{q\sum_ay^{(k)}_a}=1\)，\(v(\det h_k)=0\)，\(\min v(hZ)=m_p(gZ)\)。由第一步（\(K=L_q\)），\(m_p(gZ)=\sigma(h,Z)\le\frac12(\kappa_{L_q}(T)+\kappa_{L_q}(U))\le\frac12(\kappa^{\mathrm{rad}}(T)+\kappa^{\mathrm{rad}}(U))\)。最后一个不等号是 \(\kappa^{\mathrm{rad}}\le\kappa_p^\infty\)。∎

**说明（观察 3.4 的回答）.**
1. 第一阶段审计 A1 的判断成立：证明只用到 \(\mathbb Q_p\)（第二步）与根式扩张（第三步）。本文直接用根式塔的 \(L_q\)，不需要命题 W1.11(iii) 的同构。
2. 若 `Week1_LiteratureMap.md` 的第二层推导获批（\(\kappa_p^\infty=\nu_p\)），则以 \(\kappa_p^\infty\) 写出的界就是 \(\frac12(\nu_p(T)+\nu_p(U))\)，不比证书多给信息；第一阶段推论 6.3 的条件 \(\kappa^\infty=\kappa_p\) 也就等于 \(\kappa_p=\nu_p\)。**\(\kappa^{\mathrm{rad}}\) 的写法是唯一可能比证书更强的形式**，条件相应地放宽为 \(\kappa^{\mathrm{rad}}=\kappa_p\)。\(\kappa^{\mathrm{rad}}\) 与 \(\nu_p\) 的关系未知。
3. 推论 6.3（O2 的条件一阶闭合）按计划在第四周（E3）重写；本文不处理。

---

## 6. B 层：\(\mathcal O_L\) 上的归约引理

记 \(L\) 为有限扩张，\(e=e_L\)，\(\pi=\pi_L\)，\(N\ge1\)，\(R_N=\mathcal O_L/\pi^N\mathcal O_L\)。

**引理 W1.13（归约引理）.**
- (a) *截断赋值.* 对 \(a\in\mathcal O_L\)，\(\tau_N(a):=\min(v(a),N/e)\) 只依赖 \(a\bmod\pi^N\)。
- (b) *同余传递.* 若 \(g,g_0\in\prod M_{n_k}(\mathcal O_L)\) 逐元素 \(g\equiv g_0\pmod{\pi^N}\)，\(T\in\mathcal O_L^N\)，则 \(gT\equiv g_0T\pmod{\pi^N}\)（逐元素）。
- (c) *截断能量.* 对 \(\bar X\in R_N^N\)，令 \(S(\bar X)=\{x:\tau_N(\bar X_x)<N/e\}\)，
\[
c_N(\bar X)=\min_{\pi\in P(S(\bar X))}\sum_x\pi_x\tau_N(\bar X_x)\quad(P=\varnothing\ \text{时}\ +\infty).
\]
对任一提升 \(X\in\mathcal O_L^N\)（\(X\bmod\pi^N=\bar X\)）：\(S(\bar X)\subseteq\operatorname{supp}X\)，在 \(S(\bar X)\) 上 \(v(X_x)=\tau_N(\bar X_x)\)，且 \(m_L(X)\le c_N(\bar X)\)。
- (d) *有限模数上界.* 
\[
\kappa_L(T)\ \le\ \max\Bigl\{c_N(\bar g\,\bar T):\ \bar g\in\prod_k\mathrm{GL}_{n_k}(R_N)\Bigr\}.
\]
所以：若对**全部** \(\bar g\in\prod_k\mathrm{GL}_{n_k}(R_N)\) 有 \(c_N(\bar g\bar T)\le c\)，则 \(\kappa_L(T)\le c\)。这把「有限模数穷举」变成关于完整 \(G(\mathcal O_L)\) 的证明的一步（计划 §4.1 第一行）。
- (e) *2×2×2.* 由顶点引理（B4，第零步复核），\(P(S)\) 的顶点是支撑含于 \(S\) 的归一化单项式分布，所以 \(c_N(\bar X)=\frac14\min\{\sum_{x\in c}\tau_N(\bar X_x):\ c\ \text{的元素都在}\ S(\bar X)\ \text{中}\}\)。\(L=\mathbb Q_2\)、\(N=2\) 时这正是第零步 §2.1 (iii) 的归约引理（\(\tau_2\) 由 \(a\bmod4\) 决定：\(0\mapsto2\)，\(2\mapsto1\)，奇数 \(\mapsto0\)）。

*证明.* (a) 设 \(a\equiv b\pmod{\pi^N}\)，即 \(v(a-b)\ge N/e\)。若 \(v(a)<N/e\)，超度量不等式给出 \(v(b)=v(a)\)；若 \(v(a)\ge N/e\)，则 \(v(b)\ge\min(v(a),v(a-b))\ge N/e\)。两种情形 \(\tau_N(a)=\tau_N(b)\)。
(b) \((gT)_x\) 是 \(g\) 的元素与 \(T\) 的元素的整系数多项式，模 \(\pi^N\) 的同余保持加法与乘法。
(c) \(x\in S(\bar X)\) 时 \(\tau_N(X_x)<N/e\)，故 \(v(X_x)=\tau_N(X_x)<\infty\)，\(X_x\ne0\)。\(P(S)\subseteq P(\operatorname{supp}X)\)（\(S\subseteq\operatorname{supp}X\) 时，\(S\) 上的分布延拓为 0 后仍是 \(\operatorname{supp}X\) 上的均匀边缘分布）。对 \(\pi\in P(S)\)：\(m_L(X)\le\sum_x\pi_xv(X_x)=\sum_x\pi_x\tau_N(\bar X_x)\)。取最小值。
(d) 对 \(g\in G(\mathcal O_L)\)，其约化 \(\bar g\) 的行列式是 \(R_N\) 中的单位（\(\det g\in\mathcal O_L^\times\)），所以 \(\bar g\in\prod\mathrm{GL}_{n_k}(R_N)\)。由 (b)，\(gT\bmod\pi^N=\bar g\bar T\)；由 (c)，\(m_L(gT)\le c_N(\bar g\bar T)\)。对 \(g\) 取上确界。（约化映射 \(\mathrm{GL}_n(\mathcal O_L)\to\mathrm{GL}_n(R_N)\) 是满射——任意提升的行列式模 \(\pi\) 非零，因而是单位——所以右边的最大值不会因为包含「不来自 \(G(\mathcal O_L)\) 的 \(\bar g\)」而变松。）
(e) 线性函数在 \(P(S)\) 上的最小值在顶点取到。∎

**适用范围与限度.**
1. (d) 只给**上界**。下界必须由显式 \(g\in G(\mathcal O_L)\) 或 \(h\in\prod\mathrm{SL}(L)\) 在 \(\mathcal O_L\) 中精确核对（计划 §4.1 末行；命题 W1.8）。
2. 若某个 \(\bar g\) 使 \(c_N(\bar g\bar T)=+\infty\)（截断后留下的支撑太小）或大于目标值，(d) 对这个 \(N\) 不给出所需的界，须加大 \(N\) 或另找论证；这时**不能**把枚举结果写成定理。
3. **规模风险.** \(|\mathrm{GL}_2(R_N)|=|\mathrm{GL}_2(\mathbb F_q)|\,q^{4(N-1)}\)，\(q=p^{f_L}\)。例如 \(p=2\)：\(e=1,f=1,N=2\) 时 96（第零步 (K′)，三元组 \(96^3\approx8.8\times10^5\)）；\(e=2,f=1,N=4\) 时 \(6\cdot2^{12}=24576\)，三元组约 \(1.5\times10^{13}\)；\(e=1,f=2,N=2\) 时 \(180\cdot4^4=46080\)。分歧扩张上要让截断阈值 \(N/e\) 超过所需的赋值，\(N\) 随 \(e\) 线性增长，直接穷举三元组不可行。第二周若需要穷举，必须先有缩小规模的论证（逐腿剪枝、对称性、或像命题 S0.5 那样的手写论证），否则按计划「计算资源限制」只做显式核对与标明为证据的小规模探索。本周**没有**做任何 \(T_2\) 的扩张枚举。

---

## 7. B 层：精确算术（`scripts/phase2_ext_check.py`）

只用标准库；输出分 EXACT EXHAUSTIVE、EXACT SAMPLE、HAND PROOF、REPORT ONLY 四类（第零步审核意见）。**脚本不对 \(T_2\) 做任何扩张计算。**

**两种整数环模型.**
- *Eisenstein 型（完全分歧）.* \(E(x)=x^e+a_{e-1}x^{e-1}+\dots+a_0\in\mathbb Z[x]\)，\(p\mid a_i\)，\(p^2\nmid a_0\)。\(\mathcal O_L=\mathbb Z_p[\pi]\)，\(\pi\) 为 \(E\) 的根，\(\{1,\pi,\dots,\pi^{e-1}\}\) 是 \(\mathbb Z_p\)-基。对 \(a=\sum_{i<e}a_i\pi^i\)（\(a_i\in\mathbb Z_p\)）：
\[
v(a)=\min_{i}\bigl(v_p(a_i)+i/e\bigr),
\]
因为各项赋值 \(v_p(a_i)+i/e\) 的小数部分 \(i/e\) 两两不同，最小值唯一，没有抵消。模 \(p^M\) 截断时（系数取模 \(p^M\)），\(v(a)<M\) 的元素赋值精确，系数全被 \(p^M\) 整除的元素只知道 \(v\ge M\)。
- *非分歧型.* \(\Phi(x)\in\mathbb Z[x]\) 首一、\(f\) 次、模 \(p\) 不可约。\(\mathcal O_L=\mathbb Z_p[\zeta]\)，基 \(\{1,\dots,\zeta^{f-1}\}\)。\(v(\sum a_i\zeta^i)=\min_iv_p(a_i)\)：若 \(p^m\) 整除一切 \(a_i\) 而不整除某个，除以 \(p^m\) 后在剩余域 \(\mathbb F_p[x]/(\bar\Phi)\) 中非零（基的像是剩余域的基）。

**脚本内容.**

| 段 | 内容 | 类别 |
|---|---|---|
| (I) | 所用的 Eisenstein 多项式满足 Eisenstein 条件；所用的 \(\Phi\) 模 \(p\) 不可约（对全部低次首一因子试除） | EXACT EXHAUSTIVE |
| (R) | 环公理（结合、交换、分配、单位元）与赋值公理（\(v(ab)=v(a)+v(b)\)、\(v(a+b)\ge\min\)）在随机元素上 | EXACT SAMPLE |
| (P) | \(e=f=1\) 的退化模型与 \(\mathbb Z/p^M\) 逐项一致（全部剩余类） | EXACT EXHAUSTIVE |
| (U) | 单位判别：\(v(a)=0\iff a\) 在 \(\mathcal O_L/p^M\) 中可逆；逆元精确计算 | EXACT SAMPLE |
| (V) | 基坐标赋值公式与范数公式 \(v(a)=v_p(N_{L/\mathbb Q_p}(a))/[L:\mathbb Q_p]\)（乘法矩阵的行列式）一致：两条独立路线 | EXACT SAMPLE |
| (N) | \(|\mathrm{GL}_2(\mathcal O_L/\pi^N)|=|\mathrm{GL}_2(\mathbb F_q)|\,q^{4(N-1)}\) 对小的 \((e,f,N)\) 逐个枚举；更大的 \(N\) 的三元组规模只报告 | 枚举 EXACT EXHAUSTIVE；规模表 REPORT ONLY |
| (G) | \(\mathrm{GL}/\mathrm{SL}\) 分解 \(g=ds\)：\(\det s=1\)，\(m_L(gT)=m_L(sT)\)（引理 W1.4） | EXACT SAMPLE（证明是 HAND PROOF） |
| (C) | 证书：\(\mathrm{Det}(gT)=(\det g_1\det g_2\det g_3)^2\mathrm{Det}(T)\) 在 \(\mathcal O_L\) 上；\(m_L(gT)\le v(\mathrm{Det}\,T)/4\)（随机 2×2×2 张量，不含 \(T_2\)） | EXACT SAMPLE（证明是 HAND PROOF） |
| (D) | \(m_L(gT)\in\frac1{4e}\mathbb Z\)（命题 W1.9(1)，2×2×2） | EXACT SAMPLE |
| (T) | 截断赋值 \(\tau_N\) 只依赖模 \(\pi^N\) 的剩余类（引理 W1.13(a)）：对小 \(N\) 的全部剩余类与随机提升 | 剩余类部分 EXACT EXHAUSTIVE；提升为 EXACT SAMPLE |
| (H) | 根式塔：\(\beta=\varpi_q^{(q-1)!}\) 满足 \(\beta^q=p\)（在 \(\mathbb Z[x]/(x^{q!}-p)\) 中精确） | EXACT EXHAUSTIVE（多项式恒等式） |

---

## 8. 第二层的状态（C 层，详见 `Week1_LiteratureMap.md` 与 `Week1_LiteratureMap_Addendum.md`）

**审核后注.** 下文引用的定理 1.16、1.17 路线在审核中未通过（R3），已放弃；补充报告改用 Maculan 第 3 章推论 4.10、定理 4.9、引理 4.12 与 Kempf 定理 1.4，结论陈述不变，等级仍为「经推导适用，待审核」。获批前第二周不采用本节结论。

由 Maculan（Mém. SMF 152，第 3 章定理 1.16 与 1.17）加上本项目的规范化推导：对一切 \(T\in\mathbb Z_p^N\)、\(\nu_p(T)<\infty\)，
\[
\sup_{h\in\prod\mathrm{SL}_{n_k}(\bar{\mathbb Q}_p)}\min v(hT)=\nu_p(T),\qquad\text{从而由命题 W1.8 与定理 W1.7：}\quad \kappa_p^\infty(T)=\nu_p(T).
\]
**结论等级：经推导适用，待审核。** 推导部分是本项目的 L0 证明，文献部分的证明未复核。若获批：
- 第二层对一切 \(T\) 成立，是经典理论的推论，第二阶段不把它列为发现；
- \(\kappa_2^\infty(T_2)=3/4>1/4=\kappa_2(T_2)\)，于是 \(T_2\) 的第一层（存在扩张增益）为「是」——**但不知道是哪个 \(L\)、增益多少**；这是第二周的问题，本周不计算；
- 第三层（是否有有限 \(L\) 达到 3/4）与 \(\kappa^{\mathrm{unr}}\)、\(\kappa^{\mathrm{rad}}\) 的值仍开放；第二周按计划观察 3.5 转向第一、三层与显式机制。

这一结论更正了第一阶段 `Week04/Literature.md` §1.2 的判断（「两者之间隔着极限交换问题，所以不能由文献推出 \(\kappa^\infty(T_2)=3/4\)」）：命题 W1.8 对每个有限 \(L\) 分别成立，再加上 \(\bar{\mathbb Q}_p\) 在 \(\mathbb C_p\) 中稠密，不需要交换极限。第一阶段文档不改动，更正记录在 `Week1_LiteratureMap.md` §5。

---

## 9. B8、B9 的处理与脚本—证明对应

| 第一阶段 | 第零步 | 本周 |
|---|---|---|
| 引理 6.0′(1) 单调 | 未审核 | 引理 W1.3（重证） |
| 引理 6.0′(2) 与嵌入无关 | 未审核 | 引理 W1.2（重证） |
| 引理 6.0′(3) \(\mathrm{GL}/\mathrm{SL}\) | 未审核 | 引理 W1.4（重证，矩阵分解写全） |
| 引理 6.0′(4) 证书 | 未审核（第零步 §3 只写了理由） | 引理 W1.5、命题 W1.6、定理 W1.7（重证，并加强为 \(\mathcal O_L\) 系数） |
| 定理 6.2 | 未审核 | 定理 W1.12（重证；界改为 \(\kappa^{\mathrm{rad}}\)） |
| 推论 6.3 | 未审核 | 第四周 E3 |

**本周全部结论都是 HAND PROOF**；脚本只承担 EXACT SAMPLE 旁证与少数 EXACT EXHAUSTIVE 的有限核对（§7 表），没有任何结论的证明依赖样本。所用经典事实：赋值延拓的唯一性；\(\mathcal O_L\) 上的初等因子定理（Smith 标准形）；Eisenstein 判别法；线性规划强对偶（只在定理 W1.12 第三步）与 Farkas 引理（第二步）；饱和子格是直和因子。

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
