# 高度字典：子式整除与子空间高度（第一周）

| 项 | 内容 |
|---|---|
| 依据 | `Plan/Phase1.md` V0.1 第一周第 2、3 项；计划审核第二节第 1 条 |
| 日期 | 2026-12-22 |
| 状态 | 项目方初稿，待审核 |
| 数值核对 | `scripts/height_dictionary_check.py`（检验，不是证明） |

**先说结论.** 计划 §1 的「观察」**不是新观察**。ANTP-RH 第十个月已经证明了它的两半：\(G(M)=d_\rho(M)=[L^{\mathrm{sat}}:L]\)（`Research/Definitions/Month10_SaturatedSlope.md` 定理 2.1）与 \(\operatorname{covol}(L)=G(M)\operatorname{covol}(L^{\mathrm{sat}})\)（同文定理 7.1），两者都是 L1（第十个月审核：B-0 理论整理通过），而且对一般秩成立。V0 计划没有注意到这一点，是计划的疏漏。本文按审核要求把公式分满行秩、一般秩两种情形写清楚，补上整数基的取得方式与一个不经 Smith 形的引理，再写出乘积公式形式与比较；**数学内容属于经典字典（N5 不满足），其主体在 ANTP-RH 中已是 L1**。§6 据此对第三周提出调整建议，交审核决定。

**RH 未由本项目证明。**

---

## 1. 定义

\(V\subset\mathbb Q^n\) 为 \(r\) 维子空间（\(r\ge1\)），\(\Lambda_V=V\cap\mathbb Z^n\)。

- \(\Lambda_V\) 是 \(\mathbb Z^n\) 的子群，故为自由 \(\mathbb Z\) 模；它张成 \(V\)（\(V\) 有一组有理基，乘公分母得整数基），秩为 \(r\)。
- **高度** \(H(V)=\operatorname{covol}(\Lambda_V)=\det(SS^{\mathsf T})^{1/2}\)，\(S\in\mathbb Z^{r\times n}\) 为 \(\Lambda_V\) 的任一基矩阵。换基 \(S\mapsto US\)（\(U\in GL_r(\mathbb Z)\)）使 Gram 行列式乘 \(\det(U)^2=1\)，故良定义。约定 \(H(0)=1\)。
- **\(H(V)\ge1\).** \(SS^{\mathsf T}\) 是正定整数矩阵，行列式是正整数。

这是经典的有理子空间高度（Schmidt, *On heights of algebraic subspaces and diophantine approximations*, Ann. of Math. 85 (1967)；Bombieri–Gubler, *Heights in Diophantine Geometry* 第 2 章线性子空间高度部分。**出处未核对页码与节号**）。

**行列式因子在幺模变换下不变**（下面反复使用）：若 \(X\in\mathbb Z^{k\times m}\)，则由 Cauchy–Binet，\(XM\) 的每个 \(t\) 阶子式是 \(M\) 的 \(t\) 阶子式的整系数组合，故 \(d_t(M)\mid d_t(XM)\)；右乘同理。对 \(U\in GL_m(\mathbb Z)\) 两个方向都成立，得 \(d_t(UM)=d_t(M)\)。

## 2. 满行秩情形

**定理 A.** 设 \(M\in\mathbb Z^{r\times n}\)，\(\operatorname{rk}M=r\ge1\)，\(V=\operatorname{Row}_{\mathbb Q}M\)。则
\[
H(V)=\frac{\det(MM^{\mathsf T})^{1/2}}{d_r(M)},\qquad
\det(MM^{\mathsf T})=\sum_{|C|=r}\det(M_{\cdot,C})^2 .
\]

*证明.* 第二个等式是 Cauchy–Binet。取 Smith 标准形 \(M=UDW\)，\(U\in GL_r(\mathbb Z)\)，\(W\in GL_n(\mathbb Z)\)，\(D=(\operatorname{diag}(s_1,\dots,s_r)\mid0)\)，\(s_i\ge1\)（ANTP-RH 第十个月引理 2.S）。记 \(w_1,\dots,w_n\) 为 \(W\) 的行。

1. **饱和格.** \(V=\operatorname{span}_{\mathbb Q}(s_iw_i)_{i\le r}=\operatorname{span}_{\mathbb Q}(w_1,\dots,w_r)\)。若 \(x\in V\cap\mathbb Z^n\)，令 \(y=xW^{-1}\in\mathbb Z^n\)（\(W^{-1}\) 是整数矩阵），则 \(x=\sum_jy_jw_j\)；\(w_j\) 线性无关且 \(x\in\operatorname{span}(w_1,\dots,w_r)\)，故 \(j>r\) 时 \(y_j=0\)。所以 \(\Lambda_V=\bigoplus_{i\le r}\mathbb Zw_i\)。
2. **行格.** \(L(M)=L(DW)=\bigoplus_{i\le r}\mathbb Z\,s_iw_i\)（左乘幺模矩阵不改变行格），指数 \([\Lambda_V:L(M)]=s_1\cdots s_r=d_r(D)=d_r(M)\)。
3. **协体积.** \(M\) 的 \(r\) 行是 \(L(M)\) 的基，\(\operatorname{covol}L(M)=\det(MM^{\mathsf T})^{1/2}\)；同秩子格满足 \(\operatorname{covol}L(M)=[\Lambda_V:L(M)]\operatorname{covol}\Lambda_V\)（过渡矩阵行列式的绝对值等于指数）。三式合并。∎

（第 1、2 步即 ANTP-RH 第十个月定理 2.1，第 3 步即定理 7.1。）

## 3. 一般秩情形

设 \(M\in\mathbb Z^{m\times n}\)，\(\operatorname{rk}M=r\ge1\)，可以 \(m>r\)。此时 \(\operatorname{rk}(MM^{\mathsf T})=r<m\)，**\(MM^{\mathsf T}\) 奇异**，定理 A 的分子不能直接用。

**例（审核给出）.** \(M=\begin{pmatrix}2&0\\0&2\\2&2\end{pmatrix}\)，\(r=2\)，\(\det(MM^{\mathsf T})=0\)。

**行格的整数基.** \(L(M)\) 是 \(\mathbb Z^n\) 中秩 \(r\) 的自由 \(\mathbb Z\) 模。基矩阵 \(B\in\mathbb Z^{r\times n}\)（\(r\) 行、行满秩、\(L(B)=L(M)\)）可以这样取得：

- **Smith 形**：\(M=UDW\) 时 \(L(M)=L(DW)=\bigoplus_{i\le r}\mathbb Z\,s_iw_i\)，取 \(B\) 的行为 \(s_iw_i\)（\(i\le r\)）；
- **Hermite 标准形**（算法上更直接）：对 \(M\) 做整数行变换（交换、加整数倍、乘 \(-1\)），化成行阶梯形，去掉零行。行变换是幺模的，不改变行格；非零行恰为 \(r\) 行。`scripts/height_dictionary_check.py :: hnf_rows` 用的就是这种方法。

不同的基矩阵相差 \(GL_r(\mathbb Z)\) 的左乘，故 \(\det(BB^{\mathsf T})\) 与 \(d_r(B)\) 与基的选取无关。

**引理 B.1.** \(d_r(B)=d_r(M)\)。

*证明.* \(M\) 的行在 \(L(B)\) 中，故 \(M=XB\)，\(X\in\mathbb Z^{m\times r}\)；\(B\) 的行在 \(L(M)\) 中，故 \(B=YM\)，\(Y\in\mathbb Z^{r\times m}\)。由 §1 的 Cauchy–Binet 论证，\(d_r(B)\mid d_r(XB)=d_r(M)\)，\(d_r(M)\mid d_r(YM)=d_r(B)\)。两者都是正整数（秩为 \(r\)），故相等。∎（此证明不用 Smith 形。）

**定理 B.** 在上述记号下，
\[
\boxed{\ \log H(V)=\tfrac12\log\det(BB^{\mathsf T})-\log d_r(M)\ }
\]
且 \(\tfrac12\log\det(BB^{\mathsf T})=\log\operatorname{covol}L(M)\) 只依赖于行格。

*证明.* \(B\) 行满秩，\(\operatorname{Row}_{\mathbb Q}B=\operatorname{Row}_{\mathbb Q}M=V\)。对 \(B\) 用定理 A，得 \(H(V)=\det(BB^{\mathsf T})^{1/2}/d_r(B)\)；再用引理 B.1。∎

**例续.** Hermite 形 \(B=2I_2\)，\(\det(BB^{\mathsf T})=16\)；\(M\) 的三个 \(2\times2\) 子式为 \(4,4,-4\)，\(d_2(M)=4\)；\(H(V)=4/4=1\)。确实 \(V=\mathbb Q^2\)，\(\Lambda_V=\mathbb Z^2\)。

**不能做的替换.** 任取 \(M\) 的 \(r\) 个线性无关行组成 \(B'\)，一般只得到 \(L(M)\) 的子格 \(L(B')\)，指数可以大于 1。

- 对 \(B'\) **自身**用定理 A 仍然正确：\(H(V)=\det(B'B'^{\mathsf T})^{1/2}/d_r(B')\)，因为行空间相同。
- 但**把 \(B'\) 的 Gram 行列式与 \(d_r(M)\) 混用是错的**，误差因子恰为 \([L(M):L(B')]\)。例：\(M=\begin{pmatrix}2&0\\3&0\end{pmatrix}\)，\(r=1\)，取 \(B'=(2,0)\)：\(\det(B'B'^{\mathsf T})^{1/2}/d_1(M)=2/1=2\)，而 \(H(V)=1\)；\([L(M):L(B')]=[\mathbb Z(1,0):\mathbb Z(2,0)]=2\)。

数值核对：`scripts/height_dictionary_check.py` 对全部 \(2\times3\)、元素在 \([-2,2]\) 中的 15625 个矩阵，以及 500 个随机矩阵（满行秩与秩亏两类），比较定理 A、定理 B、引理 B.1、Cauchy–Binet 与 \(H\ge1\)，0 失败；饱和格用 \(p\) 饱和化独立计算，不经待检公式；审核例与混用反例单独检查。

## 4. 乘积公式形式

设 \(B\in\mathbb Z^{r\times n}\) 行满秩，Plücker 向量 \(P=(\det B_{\cdot,C})_{|C|=r}\in\mathbb Z^{\binom nr}\setminus\{0\}\)。令 \(\|P\|_\infty:=\|P\|_2\)（阿基米德位取欧氏范数），\(\|P\|_p:=\max_C|P_C|_p=p^{-v_p(d_r(B))}\)。则定理 A 可写成
\[
\log H(V)=\log\|P\|_2+\sum_p\log\|P\|_p
=\underbrace{\log\operatorname{covol}L(B)}_{g}-\underbrace{\sum_pv_p(d_r(B))\log p}_{\ell}.
\]
同一子空间的两个行满秩矩阵的 Plücker 向量相差一个非零有理数因子，乘积公式 \(\prod_v|c|_v=1\) 使右边与矩阵选取无关。于是「全局量 \(g\) − 局部量 \(\ell\) = 高度 \(\ge0\)」：**局部整除的总量由阿基米德量控制，差额恰是高度**。

## 5. 与 ANTP-RH Lean 定理的对照

`ATNP/Tensor/LocalGlobalGain.lean :: prod_pow_le_natAbs_of_minorDvd`（L2）：任意整数矩阵 \(M\)、任意阶 \(r\)、有限素数集 \(s\)，若 `MinorDvd`\((p^{k_p},r,M)\)（\(p\in s\)），则对任一非零 \(r\) 阶子式 \(\Delta\) 有 \(\prod_{p\in s}p^{k_p}\le|\Delta|\)。

| 方面 | Lean 定理 | 高度字典 |
|---|---|---|
| 局部假设 | `MinorDvd`\((p^{k_p},r,M)\)，由命题 D.1 等价于 \(k_p\le v_p(d_r(M))\) | \(\ell=\log d_r\) 本身 |
| 阿基米德一侧 | 单个非零子式 \(|\Delta|\) | 全体子式的 \(L^2\) 范数 \(\|P\|_2\) |
| 形式 | 不等式 | 等式，差额为 \(\log H(V)\ge0\) |
| 阶 \(r\) | 任意（可小于秩） | \(r=\) 秩；\(r<\) 秩时对应的全局对象是复合矩阵 \(\wedge^rM\)，不是子空间，本文不处理 |

当 \(r=\operatorname{rk}M=\) 行数时，两者合成一条链：
\[
\prod_{p\in s}p^{k_p}\ \Big|\ d_r(M),\qquad d_r(M)\le\min_{\Delta\ne0}|\Delta|\le\|P\|_2=d_r(M)\,H(V).
\]
这条链在 ANTP-RH 中已写过（第十个月命题 6.3 注明它与 Lean 定理是「同一不等式链在 gcd 层面的写法」）。本文新增的只是把松弛量明确为 \(\log H(V)\)。

**双边估计模板（计划 §2.3）对 \((\ell,g)\) 的填写.**

| 项 | 内容 |
|---|---|
| 对象 | 行满秩整数矩阵 \(M\)，或其行格 |
| 算术上界 | \(\ell\le g\)（即 \(H\ge1\)） |
| 几何上界 | \(g\le\sum_i\log\|M_{i\cdot}\|_2\le r\bigl(h(M)+\tfrac12\log n\bigr)\)（Hadamard；ANTP-RH 第十个月定理 6.1，且被 Sylvester–Hadamard 矩阵取到） |
| 独立几何下界 | **无**。没有不依赖局部信息、迫使 \(H(V)\) 小（从而 \(\ell\) 接近 \(g\)）的构造 |
| 张量积 | \(\ell\)：ANTP-RH 第十个月定理 3.1（L1）；\(g\)：Gram 行列式的 Kronecker 公式（初等）；见 §6 |
| 局部分解 | \(\ell=\sum_pv_p(d_r)\log p\)，有限和 |
| 与乘积公式 | §4 的等式 |

只有上界、没有独立下界，按计划 §2.3 不能形成矛盾机制。这与 ANTP-RH 第十个月「\(g_2\le0\) 恒成立、方向 B 停止」的结论一致。

## 6. 重合审计与对第三周的建议（交审核决定）

| 计划条目 | ANTP-RH 已有 | 剩余 |
|---|---|---|
| §1 观察（满行秩、一般秩） | 第十个月定理 2.1、7.1（L1），已含一般秩 | 无新数学；本文只补表述（§2、§3） |
| 第三周 G1（张量积高度公式） | 局部一半 = 第十个月定理 3.1：\(G(M\otimes N)=G(M)^{\rho'}G(N)^{\rho}\)（L1） | 阿基米德一半：\(L(A\otimes B)\) 的基是 \(a_i\otimes b_j\)，Gram 矩阵为 \((AA^{\mathsf T})\otimes(BB^{\mathsf T})\)，故 \(\operatorname{covol}L(A\otimes B)=\operatorname{covol}L(A)^{r'}\operatorname{covol}L(B)^{r}\)（初等）。两半合并即 G1。**这条路线不需要单独证明饱和性** \((V\otimes W)\cap\mathbb Z^{nn'}=\Lambda_V\otimes\Lambda_W\)：\(H(V\otimes W)\) 直接由行格的协体积除以 \(d_{\mathrm{top}}\) 得到。数值抽查：56 对随机行满秩矩阵，用独立饱和化计算 \(H(V\otimes W)=H(V)^{\dim W}H(W)^{\dim V}\) 与 Gram 行列式的 Kronecker 公式，0 失败（检验，不是证明；正式证明在第三周） |
| 第三周 G2（不产生净增益） | 局部一半同上；第十个月提案 (ii) 已有同类观察：\(h(M\otimes N)=h(M)+h(N)\)，\(\iota/h\) 在张量积下取中间值 | 用 \(g\) 代替 \(h\) 的交叉形式；以及计划 §2.1 第 (iii) 步（对外部价格链的推论） |
| 第三周第 4 项（\(\iota\) 与斜率的关系） | 第十个月定理 7.2 后注：\(\iota=\mu(L^{\mathrm{sat}})-\mu(L)\)（Bost 斜率差）；定理 7.2 还给出 ANTP-RH 接口 `ATNP/Tensor/ArithmeticGain.lean :: configGain` 取 \(H=J=\log\operatorname{covol}\) 的精确实例 | **已回答**，第三周不必再做 |
| 第三周 G3（三展平高度关系） | 第十个月只对每个展平单独定义 \(\iota_i(T)\) 并证明张量积下各自可加；**没有研究三个展平之间的关系** | 全部 |

**建议.** 第三周把 G1、G2 压缩为一份简短的推论说明（引用第十个月定理 3.1、7.1，加上 Gram 行列式的 Kronecker 公式），把主要时间放在 G3。这与审核「把第三周当成寻找 ATG 区别于经典高度理论之处的一周」的意见一致。是否调整，由审核决定；在审核决定前不改计划正文。

## 7. \(e(T)\) 的定位（陈述层；外部内容为「外部声称，本项目未复核」）

外部 gain \(e(T)=\bigl(J(T^+)-H(T)-\mathcal B_{\rm low}\bigr)/n\) 是两种价格之差减去费用再归一化（`Foundations/Definitions.md` §4）。外部 gain 是几何张量价格之差，不是 von Neumann 熵。

1. **形状上的对应已在 ANTP-RH 中有严格实例**：第十个月定理 7.2 在 ANTP-RH 自己的接口 `configGain`（形如 \((J-H-c)/n\)）中取两个「价格」都为 \(\log\operatorname{covol}\)，分别作用于 \(L\) 与 \(L^{\mathrm{sat}}\)，得到 \(\iota\) 的精确等式。这说明本文的 \((g,\ell,H)\) 能**放进 gain 的形状**；它不说明 \(\log\operatorname{covol}\) 是外部意义下的价格。
2. **\(\log\operatorname{covol}\) 与外部价格公理在陈述层不相容**（按 ANTP-RH 审计文档对字段含义的概述，本项目未读外部源码）：
   - `val_tmul` 要求张量积下可加；\(\log\operatorname{covol}L(A\otimes B)=r'\log\operatorname{covol}L(A)+r\log\operatorname{covol}L(B)\) 是加权的，不是可加的。按秩归一化的斜率在张量积下可加，但
   - `direct` 要求直和是 soft-max（不小于最大值）；斜率在直和下是按秩的加权平均（不大于最大值），方向相反；\(\log\operatorname{covol}\) 在直和下可加，也不是 soft-max。
   - `val_eq_bot` 要求零张量取 \(\bot\)；零格的协体积按约定为 1，\(\log\) 为 0，不是 \(\bot\)。
   - 单调性：ANTP-RH 第十个月推论 5.2 已指出 \(\iota\) 在保秩整数限制下的单调方向与价格相反。
3. **\(e(T)\) 中两种价格分别在 \(K\) 与 \(\mathbb Z/q\) 上，本文的 \(g,\ell\) 分别在 \(\mathbb R\) 与 \(\mathbb Z_{(p)}\) 上.** 这是形状相似，按章程第 1 条不是桥梁，不计入任何判据。

**结论（L0，陈述层）**：本文的高度量与外部价格是**不同对象**；能否由局部高度构造出满足外部价格公理的量，是开放问题，留给第四周 A3 对照。

**RH 未由本项目证明。**
