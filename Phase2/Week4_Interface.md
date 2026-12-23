# 第二阶段 第四周：张量积、直和与 ATG 接口评估

| 项目 | 内容 |
|---|---|
| 状态 | **A−，有条件通过**（[`Audit/Phase2_Week4_Review.md`](../Audit/Phase2_Week4_Review.md)）：W4.1–W4.10 通过，可归档；W4.11、W4.12 保持开放。提交 `1e03c0d`（CI #17，run 51240812199，成功）。本次只按审核补写适用范围，不改数学内容 |
| 主线 | 按第三周审核建议（`Audit/Phase2_Week3_Review.md` §3）：**不构造新泛函**，研究平方逼近量（\(\kappa_L\)、\(U_L\)）在张量积、直和下的行为；不能证明的兼容性如实记为结构性限制。在此基础上按计划 §4.3 给出 E1–E5 的状态 |
| 范围 | 块为 2×2×2，\(\mathrm{Det}\ne0\)；\(T\otimes U\)、\(T\oplus U\) 为 4×4×4。§2 的引理与定理 W4.3 对一切 \(n\) 成立；定理 W4.9 对一切格式成立。不做其他格式的系统计算 |
| 依赖 | 第零步：命题 S0.3、§3；第一周 A、B 层：定义 W1.1、引理 W1.3、W1.5，定理 W1.7，命题 W1.8；第二周命题 W2.10；第三周推论 W3.3、W3.5；第一阶段 `Week04/Theory.md` :: 命题 6.1、定理 5.1。经典工具：线性规划强对偶与 Farkas 引理（与定理 W1.12 第二、三步相同）、Kronecker 积的行列式公式。**不依赖第一周 C 层，不依赖 Kempf、Seshadri（第一阶段命题 6.7）** |
| 脚本 | `scripts/phase2_w4_check.py`（Python 3.8 标准库，不导入其他脚本） |
| 新颖性 | 不声称。§2 是「单位张量在 \(p\)-进意义下半稳定」的初等证明，§3 是 2×2×2 的 GHZ 轨道论证，§5 是限制标量（Weil restriction）的一个能量版本；三者的思想都可能是经典的，**未做文献检索**，交审核判断 |
| RH | RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。本文与 RH 无关 |

---

## 0. 结论一览

| 编号 | 陈述 | 证据类别 |
|---|---|---|
| 引理 W4.1、W4.2 | 离散赋值环上列变换三角化；存在 \(w\in\mathcal O_K^n\) 使 \(\sum_iv((Mw)_i)\le v(\det M)\)，各项非零。**对任意剩余域（含 \(\mathbb F_2\)）成立** | HAND PROOF |
| **定理 W4.3（\(\langle n\rangle\) 的 \(p\)-进半稳定性）** | 对任意 \(p\)、有限 \(K/\mathbb Q_p\)、\(h\in\prod_k\mathrm{GL}_n(K)\)：\(n\cdot\min_xv((h\langle n\rangle)_x)\le\sum_kv(\det h_k)\)。能量形式：推论 W4.3′ | HAND PROOF |
| 引理 W4.4（GHZ 轨道） | 域 \(F\supseteq\mathbb Q_p\)，\(\sqrt{\mathrm{Det}\,T}\in F\)，\(\mathrm{Det}\,T\ne0\)：\(T=h\cdot\mathrm{GHZ}\)，\(h\in\mathrm{GL}_2(F)^3\)，\((\prod\det h_k)^2=\mathrm{Det}\,T\)；构造性 | HAND PROOF |
| **定理 W4.5（2×2×2 的第二、三层）** | 对**一切** \(p\) 与**一切** \(\mathrm{Det}\,T\ne0\) 的 2×2×2 张量（含模 \(p\) 秩 1）：存在 \(\zeta\)，\(\zeta^4=\mathrm{Det}\,T\)，使 \(\kappa_{\mathbb Q_p(\zeta)}(T)=\nu_p(T)\)。故 \(\kappa_p^\infty=\nu_p\)，由 \([L:\mathbb Q_p]\le4\) 的 \(L\) 达到；**2×2×2 不存在持久严格亏量**。**只对 2×2×2；不是一般格式的第二层定理** | HAND PROOF；79 个张量的 EXACT CERTIFICATE |
| 命题 W4.6（超可加） | \(m_L(X\otimes Y)=m_L(X)+m_L(Y)\)，\(m_L(X\oplus Y)=\frac12(m_L(X)+m_L(Y))\)；故 \(\kappa_L(T\otimes U)\ge\kappa_L(T)+\kappa_L(U)\)，\(\kappa_L(T\oplus U)\ge\frac12(\kappa_L(T)+\kappa_L(U))\) | HAND PROOF（第一阶段命题 6.1 移到 \(\mathcal O_L\)） |
| **定理 W4.7（上界，不用 4×4×4 不变式）** | 一切 \(p\)、\(L\)、\(g\in\prod\mathrm{GL}_4(\mathcal O_L)\)：\(m_L(g(T\otimes U))\le\nu_p(T)+\nu_p(U)\)，\(m_L(g(T\oplus U))\le\frac12(\nu_p(T)+\nu_p(U))\) | HAND PROOF |
| **推论 W4.8（E2、E3 的 \(\kappa^\infty\) 层）** | \(\kappa_p^\infty(T\otimes U)=\kappa_p^\infty(T)+\kappa_p^\infty(U)\)，\(\kappa_p^\infty(T\oplus U)=\frac12(\kappa_p^\infty(T)+\kappa_p^\infty(U))\)，有限达到。\(p\) 奇且两块模 \(p\) 秩 \(\ge2\) 时在 \(\mathbb Q_p\) 上已成立：**第一阶段定理 6.6 去掉条件 (U\(_p\))**。数值上与超行列式的乘法性一致，不产生超出 \(\nu_p\) 的局部信息 | HAND PROOF |
| **定理 W4.9（限制标量）** | \(K=\mathbb Q_p(\pi)\)，\(\pi\) 是 \(e\) 次 Eisenstein 多项式的根（故 \(K\) 完全分歧；不是任意有限扩张），\(S_K\) 为 \(\mathcal O_K=\mathbb Z_p[\pi]\) 在基 \(1,\dots,\pi^{e-1}\) 下的结构张量。对任意格式的 \(T\)：\(\kappa_p(T\otimes S_K)\ge\kappa_K(T)+\frac{e-1}{2e}\) | HAND PROOF；EXACT CERTIFICATE（两例） |
| **推论 W4.10（有限层的严格超可加）** | \(p=2\)，\(K\) 为六个分歧二次域之一：\(\kappa_K(T)>\kappa_2(T)\Rightarrow\kappa_2(T\otimes S_K)>\kappa_2(T)+\kappa_2(S_K)\)。例：\(\kappa_2(T_2\otimes T_2)\ge1>\frac12\)；\(\kappa_2(T_2\otimes S_{\mathbb Q_2(i)})\ge\frac58>\frac12\)。**\(\kappa_p\) 在张量积下不可加** | HAND PROOF + EXACT CERTIFICATE |
| 猜想 W4.11 | \(p=2\)，2×2×2 的 \(T\)（模 2 秩 \(\ge2\)），\(K\) 分歧二次：\(\kappa_2(T\otimes S_K)=\kappa_K(T)+\frac14\) | 开放；REPORT ONLY（3 例） |
| 问题 W4.12 | 有限层直和：\(\kappa_L(T\oplus U)=\frac12(\kappa_L(T)+\kappa_L(U))\)？\(\kappa_2(T_2\oplus T_2)\in[\frac14,\frac34]\) | 开放；REPORT ONLY（3 例都停在平均值） |

**对第三周审核建议的回答.**
- *平方逼近量在张量积下的行为.* 两层结论相反。在 \(\kappa^\infty\) 层，亏量对 2×2×2 完全消失（定理 W4.5），张量积可加（推论 W4.8）。在固定的域上，亏量**不**可加：张量因子 \(S_K\) 起到扩张 \(K\) 的作用（定理 W4.9），使 \(\kappa_2(T_2\otimes T_2)\) 至少为 1，而 \(2\kappa_2(T_2)=\frac12\)。第三周 §8「\(\delta(8)=2,\ \delta(64)=0\)」的数值观察在这里有了张量层面的对应：\(T_2\otimes T_2\) 的亏量 \(\nu-\kappa_2\le\frac12\)，小于两个因子的亏量之和 1。
- *直和.* \(\kappa^\infty\) 层可加（平均）。有限层没有找到增益，也没有证明（问题 W4.12）。
- *结构性限制（如实记录）.* 平方逼近亏量不是一个在固定域上与 \(\otimes\) 兼容的局部不变量。与 \(\otimes\)、\(\oplus\) 兼容的是 \(\kappa^\infty\)，而它在 2×2×2 上等于 \(\nu_p=v_p(\mathrm{Det})/4\)，不携带超出超行列式的信息。

**E1–E5 状态**（§7；进入下一阶段与否由独立审核决定）：

| 判据 | 状态 | 研究任务完成 | 接口通过（项目方建议，由审核判定） |
|---|---|---|---|
| E1 定义稳健 | A、B 层结构成立；C 层未升级（2×2×2 由定理 W4.5 绕过） | 是 | A、B 层是；C 层否 |
| E2 张量积 | \(\kappa^\infty\)：2×2×2 块上结构成立；\(\kappa_p\)：结构受阻（推论 W4.10） | 是 | 建议**不计**：成立的类上 \(\kappa^\infty=\nu_p\) |
| E3 直和 | \(\kappa^\infty\)：2×2×2 块上结构成立；有限层尚未解决 | 是（\(\kappa^\infty\) 层） | 建议**不计**：理由同 E2 |
| E4 局部—全局 | 定义域、有限性、高度上界已证；严格陈述可归结为 \(\mathrm{Det}\) 的分解与 2-进平方类 | 是 | 否 |
| E5 ATG 对应 | 只作陈述层对照 | 是 | 不设 |

---

## 1. 记号

- 张量积：\(T\) 格式 \((n_k)\)，\(U\) 格式 \((n'_k)\)，\((T\otimes U)_{(x,y)}=T_xU_y\)，腿 \(k\) 的指标 \((x_k,y_k)\mapsto n'_kx_k+y_k\)。对矩阵，\((A\otimes B)_{(i,i'),(j,j')}=A_{ij}B_{i'j'}\)，于是 \((g\otimes g')(T\otimes U)=(gT)\otimes(g'U)\)。
- 直和：同格式 \(T,U\)，\(T\oplus U\) 分块对角放置，\(T\) 占指标 \(0,\dots,n_k-1\)。\((g\oplus g')(T\oplus U)=(gT)\oplus(g'U)\)。
- \(\langle n\rangle=\sum_{i<n}e_{iii}\)。\(\mathrm{GHZ}=\langle2\rangle=e_{000}+e_{111}\)，\(\mathrm{Det}(\mathrm{GHZ})=1\)。按上面的编号，\(\mathrm{GHZ}\otimes\mathrm{GHZ}=\langle4\rangle=\mathrm{GHZ}\oplus\mathrm{GHZ}\)。
- \(v\)：\(v_p\) 在 \(\bar{\mathbb Q}_p\) 上的延拓，\(v(p)=1\)。其余同第一周定义 W1.1。

---

## 2. 单位张量的 \(p\)-进半稳定性

**引理 W4.1（三角化）.** 设 \(K/\mathbb Q_p\) 有限，\(M\in\mathrm{GL}_n(K)\)。存在 \(\gamma\in\mathrm{GL}_n(\mathcal O_K)\) 使 \(B=M\gamma\) 是下三角矩阵。

*证明.* 对行归纳。第 1 行非零；取其中赋值最小的元素，交换它所在的列与第 1 列（置换矩阵属于 \(\mathrm{GL}_n(\mathcal O_K)\)）。对 \(j>1\)，第 \(j\) 列减去第 1 列的 \(M_{1j}/M_{11}\) 倍；比值的赋值 \(\ge0\)，所以这个初等矩阵属于 \(\mathrm{GL}_n(\mathcal O_K)\)。第 1 行变为 \((M_{11},0,\dots,0)\)。右下 \((n-1)\) 阶块可逆（\(\det M=M_{11}\det(\text{块})\)），只用第 \(2,\dots,n\) 列做同样的变换，不改变第 1 行。∎

**引理 W4.2（线性型之积）.** 设 \(M\in\mathrm{GL}_n(K)\)。存在 \(w\in\mathcal O_K^n\)，使 \((Mw)_i\ne0\)（\(i=1,\dots,n\)）且
\[
\sum_iv((Mw)_i)\le v(\det M).
\]

*证明.* 由引理 W4.1，\(M=B\gamma^{-1}\)，\(B\) 下三角，\(v(\det M)=\sum_iv(B_{ii})\)。依次选 \(t_i\in\{0,1\}\)：记 \(c_i=\sum_{j<i}B_{ij}t_j\)；若 \(c_i\ne0\) 且 \(v(c_i)\le v(B_{ii})\)，取 \(t_i=0\)，则 \((Bt)_i=c_i\)；否则取 \(t_i=1\)，则 \((Bt)_i=c_i+B_{ii}\)，其赋值为 \(v(B_{ii})\)（\(c_i=0\) 或 \(v(c_i)>v(B_{ii})\)）。两种情形都有 \((Bt)_i\ne0\)、\(v((Bt)_i)\le v(B_{ii})\)。令 \(w=\gamma t\in\mathcal O_K^n\)，则 \(Mw=Bt\)。∎

**说明.** 证明不用剩余域的大小：每一步只在 \(\{0,1\}\) 中选择，\(\mathbb F_2\) 也成立。

**定理 W4.3.** 设 \(p\) 任意，\(K/\mathbb Q_p\) 有限，\(n\ge1\)，\(h=(h_1,h_2,h_3)\in\prod_k\mathrm{GL}_n(K)\)。则 \(h\langle n\rangle\ne0\)，且
\[
n\cdot\min_xv\bigl((h\langle n\rangle)_x\bigr)\ \le\ \sum_{k=1}^3v(\det h_k).
\]

*证明.* 记 \(Z=h\langle n\rangle\)，\(Z_{abc}=\sum_i(h_1)_{ai}(h_2)_{bi}(h_3)_{ci}\)。对 \(w\in\mathcal O_K^n\) 令 \(Z(w)_{ab}=\sum_cw_cZ_{abc}\)，则
\[
Z(w)=h_1\operatorname{diag}(h_3^{\mathsf T}w)\,h_2^{\mathsf T},\qquad \det Z(w)=\det h_1\det h_2\prod_i(h_3^{\mathsf T}w)_i .
\]
由引理 W4.2（\(M=h_3^{\mathsf T}\)）取 \(w\) 使 \(\prod_i(h_3^{\mathsf T}w)_i\ne0\) 且其赋值 \(\le v(\det h_3)\)。于是 \(\det Z(w)\ne0\)（特别地 \(Z\ne0\)），且
\(v(\det Z(w))\le\sum_kv(\det h_k)\)。另一方面 \(w\) 整，\(Z(w)\) 的元素赋值 \(\ge\min v(Z)\)；\(\det Z(w)\) 展开式的每一项是 \(n\) 个元素之积，赋值 \(\ge n\min v(Z)\)。所以 \(n\min v(Z)\le v(\det Z(w))\)。∎

**推论 W4.3′（能量形式）.** 设 \(L\subseteq M\) 是 \(\mathbb Q_p\) 的有限扩张，\(Z\in\mathcal O_L^{n\times n\times n}\)，且 \(Z=H\langle n\rangle\)，\(H\in\prod_k\mathrm{GL}_n(M)\)。则对一切 \(g\in\prod_k\mathrm{GL}_n(\mathcal O_L)\)：\(P(\operatorname{supp}gZ)\ne\varnothing\)，且
\[
m_L(gZ)\le\frac1n\sum_kv(\det H_k).
\]

*证明.* 记 \(X=gZ=(gH)\langle n\rangle\)，\(\sum_kv(\det(g_kH_k))=\sum_kv(\det H_k)=:s\)。
(1) 若 \(P(\operatorname{supp}X)=\varnothing\)，由 Farkas 引理（同定理 W1.12 第二步），存在整数权 \(w^{(k)}\)，每条腿和为 0，使 \(\sum_kw^{(k)}_{x_k}\ge1\)（\(x\in\operatorname{supp}X\)）。令 \(h_t=\operatorname{diag}(p^{tw})\,gH\)：\(\sum_kv(\det h_{t,k})=s\)，\(\min v(h_t\langle n\rangle)\ge\min v(X)+t\)。\(t\to\infty\) 与定理 W4.3 矛盾。
(2) 由线性规划强对偶（第一阶段命题 2.1 的形式），存在有理权 \(y^{(k)}\)，每条腿和为 0，使 \(m_L(X)=\min_{x\in\operatorname{supp}X}\bigl(v(X_x)+\sum_ky^{(k)}_{x_k}\bigr)\)。取公分母 \(q\)，\(M'=M(\beta)\)，\(\beta^q=p\)，\(v(\beta)=1/q\)。令 \(d_k=\operatorname{diag}(\beta^{qy^{(k)}})\)：\(\det d_k=\beta^{q\sum_ay^{(k)}_a}=1\)，\(\min v((dgH)\langle n\rangle)=\min v(dX)=m_L(X)\)。由定理 W4.3（域 \(M'\)），\(m_L(X)\le s/n\)。∎

**与第一阶段命题 6.7 的关系.** 第一阶段用 Kempf 的最优去稳定化与 Seshadri 的几何约化性得到「存在整系数 \(\mathrm{SL}_4^3\) 不变式 \(F\)，\(F(\langle4\rangle)\) 是 \(p\)-进单位」(U\(_p\))，再用它控制 \(\otimes\)。本周的用途（定理 W4.7）只需要推论 W4.3′，**不需要任何 4×4×4 不变式**。一次性探索（REPORT ONLY，未写入脚本）：度数 8 的 Levi-Civita 缩并不变式（三条腿各把 8 个副本分成两组 4 个，35×35 种取法）在 \(\langle4\rangle\) 处的值只有 \(0,\pm24\)；\(24\) 对 \(p\ge5\) 是单位，所以这些不变式对 \(p\ge5\) 给出 (U\(_p\)) 的显式见证，对 \(p=2,3\) 不给出。本文不使用它。

---

## 3. 2×2×2：第二层与第三层

**引理 W4.4（GHZ 轨道）.** 设 \(F\) 是特征 0 的域，\(T\in F^{2\times2\times2}\)，\(D=\mathrm{Det}\,T\ne0\)，且 \(D\) 在 \(F\) 中是平方。则存在 \(h\in\mathrm{GL}_2(F)^3\) 使 \(T=h\cdot\mathrm{GHZ}\)，且 \((\det h_1\det h_2\det h_3)^2=D\)。

*证明.* 由半不变性（第零步 §3），对 \(g\in\mathrm{GL}_2(F)^3\)，\(\mathrm{Det}(gT)=(\prod\det g_k)^2D\)。
1. 沿腿 1 的切片 \(A,B\)，\(Q(x,y)=\det(xA+yB)\)。若 \(Q\equiv0\)，则切片为 \((A,B)\) 的一切组合都退化，经腿 1 变换后切片为 \((A',0)\) 或类似形式，\(\mathrm{Det}=0\)（第三周 (P)：切片 \((I,B)\) 时 \(\mathrm{Det}=\operatorname{tr}^2B-4\det B\) 是 \(Q\) 的判别式；一般情形由半不变性化为此式），矛盾。\(F\) 无限，取 \((x_0,y_0)\) 使 \(Q(x_0,y_0)\ne0\)，补成腿 1 的可逆矩阵，新切片 \(A'=x_0A+y_0B\) 可逆。腿 2 作用 \(A'^{-1}\)：切片为 \((I,C)\)。
2. \(\mathrm{Det}=(\operatorname{tr}C)^2-4\det C=\epsilon^2D\)（\(\epsilon\) 为已作用矩阵的行列式之积），是 \(F\) 中的非零平方，所以 \(C\) 的特征多项式有两个不同的根 \(\lambda_1,\lambda_2\in F\)（特征 0，可除以 2）。取特征向量组成 \(P\in\mathrm{GL}_2(F)\)，腿 2 作用 \(P^{-1}\)、腿 3 作用 \(P^{\mathsf T}\)：切片 \(M\mapsto P^{-1}MP\)，变为 \((I,\operatorname{diag}(\lambda_1,\lambda_2))\)。
3. 腿 1 作用 \(\frac1{\lambda_1-\lambda_2}\begin{pmatrix}-\lambda_2&1\\\lambda_1&-1\end{pmatrix}\)（行列式 \(\frac{-1}{\lambda_1-\lambda_2}\ne0\)）：新切片为 \(\operatorname{diag}(1,0)\) 与 \(\operatorname{diag}(0,1)\)，即 \(\mathrm{GHZ}\)。
所有变换合起来是 \(g\in\mathrm{GL}_2(F)^3\)，\(gT=\mathrm{GHZ}\)；\(h=g^{-1}\)。由 \(1=\mathrm{Det}(\mathrm{GHZ})=(\prod\det g_k)^2D\) 得 \((\prod\det h_k)^2=D\)。∎

**规范化.** GHZ 的稳定子含 \(\{(\operatorname{diag}(a_k,b_k))_k:\ a_1a_2a_3=b_1b_2b_3=1\}\) 与「三条腿同时交换两个指标」（每条腿行列式 \(-1\)）。用前者可使 \(\det h_2=\det h_3=1\)；用后者可改变 \(\prod\det h_k\) 的符号。所以对任意选定的平方根 \(\sqrt D\)，可设 \(\det h_2=\det h_3=1\)、\(\det h_1=\sqrt D\)。

**定理 W4.5.** 设 \(p\) 任意，\(T\in\mathbb Z_p^{2\times2\times2}\)，\(D=\mathrm{Det}\,T\ne0\)。取 \(\sqrt D\in\bar{\mathbb Q}_p\) 与 \(\zeta\) 使 \(\zeta^2=\sqrt D\)（所以 \(\zeta^4=D\)），\(L=\mathbb Q_p(\zeta)\)，\([L:\mathbb Q_p]\le4\)。则
\[
\kappa_L(T)=\nu_p(T)=\frac{v_p(D)}4 .
\]
因此 \(\kappa_p^\infty(T)=\nu_p(T)\)（第二层），且由有限扩张达到（第三层）；每个这样的 \(T\) 在某个 \([L:\mathbb Q_p]\le4\)（故 \(e_L\le4\)）的 \(L\) 上达到 \(\nu_p\)。

*证明.* \(\sqrt D=\zeta^2\in L\)。由引理 W4.4 与规范化，\(T=h\cdot\mathrm{GHZ}\)，\(h\in\mathrm{GL}_2(L)^3\)，\(\det h_2=\det h_3=1\)，\(\det h_1=\sqrt D=\zeta^2\)。令
\[
s=(\zeta h_1^{-1},\ h_2^{-1},\ h_3^{-1})\in\mathrm{SL}_2(L)^3\qquad(\det(\zeta h_1^{-1})=\zeta^2/\det h_1=1).
\]
则 \(sT=\zeta\cdot\mathrm{GHZ}\)，\(\min_xv((sT)_x)=v(\zeta)=v_p(D)/4\)。由命题 W1.8，\(\kappa_L(T)\ge v_p(D)/4\)；由定理 W1.7 与命题 S0.3，\(\kappa_L(T)\le\nu_p(T)=v_p(D)/4\)。∎

**适用范围（第四周审核）.** 定理 W4.5 只对 2×2×2、\(\mathrm{Det}\,T\ne0\)；不是一般格式的第二层定理。

**说明.**
1. *与 C 层的关系.* 对 2×2×2，第一周 C 层要回答的第二层（\(\kappa_p^\infty=\nu_p\)）现在有独立的初等证明，不依赖 Burnol–Maculan、Kempf 或 Kempf–Ness。C 层对一般格式的结论等级不变。
2. *与第二、三周的一致性.* 模 2 秩 \(\ge2\) 时第三周已证 \(L=\mathbb Q_2(\sqrt D)\)（\(e\le2\)）就够；定理 W4.5 的 \(e\le4\) 是对**一切**张量（含秩 1）的统一界，对秩 \(\ge2\) 不是最优。\(T_2\)：\(\zeta=2^{3/4}\)，\(L=\mathbb Q_2(2^{1/4})\supseteq\mathbb Q_2(\sqrt2)\)，与命题 W2.10 一致。\(p\) 奇、模 \(p\) 秩 1（第一阶段猜想 5.3）的第二层也由此得到。
3. *第三周计划第 4 条（持久严格亏量）.* 对 2×2×2、\(\mathrm{Det}\ne0\)、任意 \(p\)：**不存在**。猜想 W3.8 关于每个有限 \(L\) 上的值 \(U_L/4\) 不受影响，仍开放；若它成立，秩 1 也只需 \(e_L\le2\)。
4. *证书.* 脚本 (K) 在 \(L=\mathbb Q_2(2^{1/4})\)（\(x^4-2\)，Eisenstein）中对 \(T_2\) 与全部 78 个 \(\mathrm{Det}=2^k\)（\(k\ge1\)）的 \(e_{000}+2R\)（\(R\in\{0,1\}^7\)，模 2 秩 1）构造 \(s\)，精确核对 \(\det s_k=1\)、\(sT=\zeta\,\mathrm{GHZ}\)、\(v(\zeta)=k/4\)（EXACT CERTIFICATE，每个张量的下界证明）。

---

## 4. 张量积与直和：\(\kappa^\infty\) 层

**命题 W4.6.** 设 \(L\) 有限，\(X,Y\) 的系数在 \(\mathcal O_L\) 中，各自支撑上有均匀边缘分布。则 (a) \(m_L(X\otimes Y)=m_L(X)+m_L(Y)\)；(b) \(X,Y\) 同格式时 \(m_L(X\oplus Y)=\frac12(m_L(X)+m_L(Y))\)。因此 \(\kappa_L(T\otimes U)\ge\kappa_L(T)+\kappa_L(U)\)，\(\kappa_L(T\oplus U)\ge\frac12(\kappa_L(T)+\kappa_L(U))\)。

*证明.* 第一阶段命题 6.1 的证明逐字适用，赋值换成 \(v_L\)：(a) 「\(\le\)」用乘积分布；「\(\ge\)」把两边的对偶最优权相加（线性规划强对偶）。(b) 均匀边缘迫使两块各有质量 \(\frac12\)。推论取 \(g_T\otimes g_U\)、\(g_T\oplus g_U\in\prod\mathrm{GL}(\mathcal O_L)\)。∎ 脚本 (L) 精确核对 12 对样本（EXACT SAMPLE）。

**定理 W4.7.** 设 \(p\) 任意，\(T,U\in\mathbb Z_p^{2\times2\times2}\)，\(\mathrm{Det}\,T\cdot\mathrm{Det}\,U\ne0\)。则对一切有限 \(L\) 与 \(g\in\prod_k\mathrm{GL}_4(\mathcal O_L)\)：\(P(\operatorname{supp}g(T\otimes U))\) 与 \(P(\operatorname{supp}g(T\oplus U))\) 非空，且
\[
m_L\bigl(g(T\otimes U)\bigr)\le\nu_p(T)+\nu_p(U),\qquad m_L\bigl(g(T\oplus U)\bigr)\le\tfrac12\bigl(\nu_p(T)+\nu_p(U)\bigr).
\]

*证明.* 令 \(K=L(\sqrt{\mathrm{Det}\,T},\sqrt{\mathrm{Det}\,U})\)。由引理 W4.4，\(T=h\cdot\mathrm{GHZ}\)，\(U=h'\cdot\mathrm{GHZ}\)，\(h,h'\in\mathrm{GL}_2(K)^3\)，\(\sum_kv(\det h_k)=\frac12v_p(\mathrm{Det}\,T)\)，\(h'\) 同理。
- \(T\otimes U=(h\otimes h')\langle4\rangle\)，\(\det(h_k\otimes h'_k)=\det(h_k)^2\det(h'_k)^2\)，\(\sum_kv(\det(h_k\otimes h'_k))=v_p(\mathrm{Det}\,T)+v_p(\mathrm{Det}\,U)\)。
- \(T\oplus U=(h\oplus h')\langle4\rangle\)，\(\det(h_k\oplus h'_k)=\det h_k\det h'_k\)，和为 \(\frac12(v_p(\mathrm{Det}\,T)+v_p(\mathrm{Det}\,U))\)。

代入推论 W4.3′（\(n=4\)），再用 \(\nu_p=v_p(\mathrm{Det})/4\)（命题 S0.3）。∎

**说明.** 直和一侧重新得到第一周定理 W1.12 对 2×2×2 块的结论，并推广到 \(\mathcal O_L\)，界直接写成 \(\nu\)（W1.12 的 \(\kappa^{\mathrm{rad}}\) 写法对 2×2×2 不比 \(\nu\) 更强：定理 W4.5 之后 \(\kappa^{\mathrm{rad}}\) 与 \(\nu\) 的关系仍未定，但上界已由 \(\nu\) 达到，见推论 W4.8）。张量积一侧不经过 4×4×4 半不变式，所以不依赖 (U\(_p\))。脚本 (U) 对三对块各 5 个随机 \(g\in\mathrm{GL}_4(\mathbb Z)^3\) 精确核对（EXACT SAMPLE）。

**推论 W4.8.** 设 \(T,U\) 如定理 W4.7。
1. \(\kappa_p^\infty(T\otimes U)=\kappa_p^\infty(T)+\kappa_p^\infty(U)=\nu_p(T)+\nu_p(U)\)，\(\kappa_p^\infty(T\oplus U)=\frac12(\kappa_p^\infty(T)+\kappa_p^\infty(U))\)。两者都在 \(L=L_TL_U\)（定理 W4.5 的两个域的合成，\([L:\mathbb Q_p]\le16\)）上达到。\(p=2\) 且两块模 2 秩 \(\ge2\) 时可取 \(L=\mathbb Q_2(\sqrt{\mathrm{Det}\,T},\sqrt{\mathrm{Det}\,U})\)（推论 W3.5）。
2. \(p\) 奇，两块都满足第一阶段定理 5.1 的条件（某条腿 \(Q_k\not\equiv0\pmod p\)）：\(\kappa_p(T\otimes U)=\kappa_p(T)+\kappa_p(U)=\frac14v_p(\mathrm{Det}\,T\,\mathrm{Det}\,U)\)，\(\kappa_p(T\oplus U)=\frac12(\kappa_p(T)+\kappa_p(U))\)。这是第一阶段定理 6.6 的 \(\kappa\) 等式，**去掉了条件 (U\(_p\))**，因而不再依赖 Kempf、Seshadri。
3. \(p=2\)，两块模 2 秩 \(\ge2\) 且 \(\delta(\mathrm{Det}\,T)=\delta(\mathrm{Det}\,U)=0\)（推论 W3.3）：同 2，在 \(\mathbb Q_2\) 上成立。

*证明.* 1：\(\ge\) 由命题 W4.6 在 \(L\) 上与定理 W4.5（\(\kappa_L=\nu\) 对两块）；\(\le\) 由定理 W4.7 对一切 \(L\)。2、3：两块在 \(\mathbb Q_p\) 上已有 \(\kappa_p=\nu_p\)（定理 5.1；推论 W3.3），同样夹逼。∎

**边界（第四周审核）.** 推论 W4.8 第 1 条中 \(\kappa_p^\infty=\nu_p=\frac14v_p(\mathrm{Det})\)，所以稳定化后的可加性与超行列式的乘法性一致。它证明了运算兼容性，但没有产生超出不变式赋值的局部信息，不能认定为 ATG 新价格的构造。

**O2 一阶的适用范围（计划第四周第 3 条）.** 第一阶段推论 6.3 的条件是 \(\kappa^\infty=\kappa_p\)（对两块）。由定理 W4.5，对 2×2×2 块这个条件等价于 \(\kappa_p=\nu_p\)：\(p\) 奇时模 \(p\) 秩 \(\ge2\) 即可；\(p=2\) 时模 2 秩 \(\ge2\) 且 \(\delta=0\)。\(T_2\) 不满足条件；\(T_2\oplus T_2\) 的一阶 O2 等价于 \(\kappa_2(T_2\oplus T_2)=\frac14\)，即问题 W4.12 的一个特例，仍开放。第一阶段 §6.1 的一阶改写需要「对一切 \(g\) 有均匀边缘分布且 \(m\) 有上界」，定理 W4.7 对 \(T\otimes U\)、\(T\oplus U\) 给出这两点。（\(\Pi_{p,\lambda}\) 及其一阶改写是第一阶段的结论，第二阶段没有复核，这里只说明条件如何变化。）

---

## 5. 有限层：限制标量与严格超可加

**引理 W4.9a（Eisenstein 基）.** 设 \(\varphi\in\mathbb Z_p[x]\) 是 \(e\) 次 Eisenstein 多项式，\(\pi\) 是它的根，\(K=\mathbb Q_p(\pi)\)。则 \(v(\pi)=1/e\)，\(K/\mathbb Q_p\) 完全分歧、次数 \(e\)，且对 \(c_k\in\mathbb Q_p\)，
\[
v\Bigl(\sum_{k<e}c_k\pi^k\Bigr)=\min_k\bigl(v_p(c_k)+k/e\bigr),\qquad \mathcal O_K=\bigoplus_{k<e}\mathbb Z_p\pi^k .
\]

*证明.* \(\pi^e=-\sum_{k<e}a_k\pi^k\)，\(p\mid a_k\)，\(p^2\nmid a_0\)：若 \(v(\pi)\ne1/e\)，比较两边的最小赋值项可得矛盾（标准论证），故 \(v(\pi)=1/e\)；\(\varphi\) 不可约，\([K:\mathbb Q_p]=e\)，\(e_K\ge e\)，故 \(e_K=e\)。\(v_p(c_k)+k/e\) 对不同的 \(k\) 模 1 互不相同，最小值唯一，所以和的赋值等于最小值。于是 \(\sum c_k\pi^k\in\mathcal O_K\iff v_p(c_k)\ge-k/e>-1\iff c_k\in\mathbb Z_p\)。∎

**定义.** \(\lambda_k:\mathcal O_K\to\mathbb Z_p\) 为基 \(1,\pi,\dots,\pi^{e-1}\) 下的第 \(k\) 个坐标。\(S_K\in\mathbb Z_p^{e\times e\times e}\)，\((S_K)_{ijk}=\lambda_k(\pi^{i+j})\)（\(\mathcal O_K\) 的结构张量）。对 \(X\in\mathcal O_K^{n_1\times n_2\times n_3}\)，令 \(R(X)\in\mathbb Z_p^{(n_1e)\times(n_2e)\times(n_3e)}\)，
\[
R(X)_{(a,i),(b,j),(c,k)}=\lambda_k\bigl(\pi^{i+j}X_{abc}\bigr)\qquad(\text{指标 }(a,i)\mapsto ae+i).
\]

**引理 W4.9b.**
1. 若 \(T\) 的系数在 \(\mathbb Z_p\) 中，\(R(T)=T\otimes S_K\)。
2. 对 \(g\in\prod_k\mathrm{GL}_{n_k}(\mathcal O_K)\)，存在 \(G\in\prod_k\mathrm{GL}_{n_ke}(\mathbb Z_p)\) 使 \(R(gX)=G\cdot R(X)\)。
3. \(m_p(R(X))\ge m_K(X)+\frac{e-1}{2e}\)。

*证明.* 1：\(\lambda_k(\pi^{i+j}T_{abc})=T_{abc}\lambda_k(\pi^{i+j})\)。
2：记 \([z]\in M_e(\mathbb Z_p)\) 为乘 \(z\) 的矩阵，\(z\pi^i=\sum_{i'}[z]_{i'i}\pi^{i'}\)。\(z\mapsto[z]\) 与 \(z\mapsto[z]^{\mathsf T}\) 都是环同态（\(\mathcal O_K\) 交换）。腿 1：\(\pi^{i+j}(g_1)_{aa'}X_{a'bc}=\sum_{i'}[(g_1)_{aa'}]_{i'i}\pi^{i'+j}X_{a'bc}\)，取 \(\lambda_k\) 得 \(G_1\) 的块为 \([(g_1)_{aa'}]^{\mathsf T}\)；腿 2 同理；腿 3：\(\lambda_k((g_3)_{cc'}u)=\sum_{k'}[(g_3)_{cc'}]_{kk'}\lambda_{k'}(u)\)，\(G_3\) 的块为 \([(g_3)_{cc'}]\)。\(G_k\) 是 \(g_k\) 在逐元素环同态 \(M_{n_k}(\mathcal O_K)\to M_{n_ke}(\mathbb Z_p)\) 下的像，\(g_k^{-1}\) 的像是它的逆，所以 \(G_k\in\mathrm{GL}_{n_ke}(\mathbb Z_p)\)。
3：由引理 W4.9a，\(v_p(\lambda_k(u))\ge v(u)-k/e\)，所以
\[
v_p\bigl(R(X)_{(a,i),(b,j),(c,k)}\bigr)\ge v(X_{abc})+\frac{i+j-k}e .
\]
设 \(y^{(k)}\) 是 \(X\) 的对偶最优权（每条腿和为 0，\(v(X_x)+\sum_ky^{(k)}_{x_k}\ge m_K(X)\) 于 \(\operatorname{supp}X\)；线性规划强对偶）。记 \(\bar a=\frac{e-1}{2e}\)，令
\[
Y^{(1)}_{(a,i)}=y^{(1)}_a-\tfrac ie+\bar a,\quad Y^{(2)}_{(b,j)}=y^{(2)}_b-\tfrac je+\bar a,\quad Y^{(3)}_{(c,k)}=y^{(3)}_c+\tfrac ke-\bar a .
\]
每条腿和为 0（\(\sum_{i<e}(\frac ie-\bar a)=0\)）。在 \(R(X)\) 的支撑上（它含于 \(\operatorname{supp}X\times[e]^3\)），
\(v_p(R_x)+\sum Y\ge v(X_{abc})+\sum_ky^{(k)}+\bar a\ge m_K(X)+\bar a\)。由弱对偶得结论。∎

**定理 W4.9.** 设 \(K/\mathbb Q_p\) 如引理 W4.9a，\(T\) 为任意格式的整张量。则
\[
\kappa_p(T\otimes S_K)\ \ge\ \kappa_K(T)+\frac{e-1}{2e}.
\]

*证明.* 对 \(g\in G(\mathcal O_K)\)：\(R(gT)=G\cdot R(T)=G\cdot(T\otimes S_K)\)，\(G\in G(\mathbb Z_p)\)（引理 W4.9b 1、2），故 \(\kappa_p(T\otimes S_K)\ge m_p(R(gT))\ge m_K(gT)+\frac{e-1}{2e}\)（3）。对 \(g\) 取上确界。∎

**适用范围（第四周审核）.** 定理 W4.9 只对由 Eisenstein 多项式生成、取定整基 \(1,\pi,\dots,\pi^{e-1}\) 的完全分歧扩张陈述；\(S_K\) 依赖这组基（换基得到 \(\mathrm{GL}_e(\mathbb Z_p)^3\)-等价的张量，\(\kappa_p\) 不变）。非分歧或一般有限扩张没有对应的陈述。

**解释.** \(T\otimes S_K\) 是把 \(T\) 看成 \(\mathcal O_K\) 上的张量后「限制标量」到 \(\mathbb Z_p\) 所得的张量。\(\mathcal O_K\) 上的变换都是 \(\mathbb Z_p\) 上的变换，所以 \(\mathbb Z_p\) 上的 \(T\otimes S_K\) 至少看得到 \(K\) 上的 \(T\) 的能量，外加基 \(1,\dots,\pi^{e-1}\) 的赋值差带来的 \(\frac{e-1}{2e}\)。

**推论 W4.10.** 设 \(p=2\)，\(K\) 是六个分歧二次域 \(\mathbb Q_2(\sqrt d)\)（\(d\in\{-1,3,2,-2,6,-6\}\)）之一，\(\pi=\sqrt d\)（\(d=\pm2,\pm6\)）或 \(1+\sqrt d\)（\(d=-1,3\)），对应 Eisenstein 多项式 \(x^2-d\) 或 \(x^2-2x+1-d\)。
1. \(S_K\) 沿腿 1 的切片含单位矩阵（模 2 秩 \(\ge2\)），\(\mathrm{Det}\,S_K=\operatorname{disc}\varphi=4d\)，由推论 W3.3，\(\kappa_2(S_K)=\frac14=\frac{e-1}{2e}\)（\(d=\pm2,\pm6\)：\(k=3\)，\(\delta=2\)；\(d=-1,3\)：\(k=2\)，\(u=d\equiv3\pmod4\)，\(\delta=1\)）。
2. 对任意格式的整张量 \(T\)：若 \(\kappa_K(T)>\kappa_2(T)\)，则 \(\kappa_2(T\otimes S_K)>\kappa_2(T)+\kappa_2(S_K)\)。
3. 例（第二周：\(\kappa_K(T_2)=\frac38,\frac58,\frac34\)，都 \(>\frac14=\kappa_2(T_2)\)）：
   - \(K=\mathbb Q_2(\sqrt2)\)：\(S_K=e_{000}+e_{011}+e_{101}+2e_{110}\)，在腿 1、2 上交换两个指标即得 \(T_2\)。所以 \(\kappa_2(T_2\otimes T_2)\ge\frac34+\frac14=1\)，而 \(2\kappa_2(T_2)=\frac12\)。上界 \(\kappa_2(T_2\otimes T_2)\le\frac32\)（定理 W4.7）。
   - \(K=\mathbb Q_2(i)\)：\(\kappa_2(T_2\otimes S_K)\ge\frac38+\frac14=\frac58>\frac12\)。
   - \(\kappa_2(S_{\mathbb Q_2(i)}\otimes S_{\mathbb Q_2(i)})\ge\kappa_{\mathbb Q_2(i)}(S_{\mathbb Q_2(i)})+\frac14=\frac12+\frac14=\frac34>\frac12\)（\(\mathrm{Det}=-4\)，\(\sqrt{-4}=2i\in K\)，推论 W3.5 第 3 条给出 \(\kappa_K=\nu_2=\frac12\)）。

*证明.* 1 如所述。2 由定理 W4.9 与 1。3 由 2 与第二周命题 W2.10、定理 W2.5。∎

脚本 (R)：对两个域核对 \(R(T)=T\otimes S_K\)、随机 \(g\) 的 \(R(gX)=G\cdot R(X)\)（\(G\) 整、行列式为 2-进单位）；对 \(g=(w,w,w)\)（命题 W2.10 的 \(w_y\)，\(y=\pi\)）核对 \(X=gT_2\) 的对偶权 \((-c,c)\)、\(R(X)=G\cdot(T_2\otimes S_K)\) 与 \(R(X)\) 的对偶权 \(Y\)（EXACT CERTIFICATE）。所得变换下的精确能量恰为 \(1\) 与 \(\frac58\)。

**结论（E2 有限层）.** \(\kappa_p\) 在张量积下**不可加**，可以严格超可加；这是一个证明了的反例（结构受阻）。机制是限制标量：一个张量因子可以扮演扩张域的角色。第三周的平方逼近亏量因此不是固定域上与 \(\otimes\) 兼容的不变量。

**猜想 W4.11.** \(p=2\)，\(T\) 为模 2 秩 \(\ge2\)、\(\mathrm{Det}\,T\ne0\) 的 2×2×2 整张量，\(K\) 为分歧二次域：\(\kappa_2(T\otimes S_K)=\kappa_K(T)+\frac14\)。证据（REPORT ONLY，一次性爬山，未写入脚本；脚本 (H) 只做 150 步的短程演示）：\(T_2\otimes T_2\)（4 次独立、各 4000 步，最大值 1）、\(T_2\otimes S_{\mathbb Q_2(i)}\)（\(\frac58\)）、\(S_{\mathbb Q_2(i)}\otimes S_{\mathbb Q_2(i)}\)（\(\frac34\)），都恰好停在推论 W4.10 的下界。若猜想对 \(T_2\otimes T_2\) 成立，其亏量 \(\nu_2-\kappa_2=\frac12\)，等于单个 \(T_2\) 的亏量。卡点：4×4×4 上没有类似引理 S0.4 的障碍恒等式；证书 \(\nu\) 只给 \(\frac32\)。

**问题 W4.12（有限层直和）.** 对 2×2×2 块，是否 \(\kappa_L(T\oplus U)=\frac12(\kappa_L(T)+\kappa_L(U))\)？已证：\(\frac12(\kappa_L(T)+\kappa_L(U))\le\kappa_L(T\oplus U)\le\frac12(\nu_p(T)+\nu_p(U))\)（命题 W4.6、定理 W4.7）；\(\kappa_2(T_2\oplus T_2)\in[\frac14,\frac34]\)。证据（REPORT ONLY）：\(T_2\oplus T_2\)（3 组共 9 次爬山）、\(T_2\oplus S_{\mathbb Q_2(i)}\) 都停在平均值 \(\frac14\)。限制标量不适用：\(T\oplus T=T\otimes\mathrm{GHZ}\)，而 \(\mathrm{GHZ}\) 是分裂代数 \(\mathbb Z_p\times\mathbb Z_p\) 的结构张量（\(e=1\)，增益 \(0\)）。卡点：同 W4.11，缺少 4×4×4 的障碍论证。

**K2 一阶（条件说明）.** 按第一阶段 §6.1 的一阶改写（第一阶段结论，第二阶段未复核），K2 等号在一阶上 \(\iff\kappa_p(T\otimes U)\le\kappa_p(T)+\kappa_p(U)\)。推论 W4.10 说明 \(T_2\otimes T_2\)（\(p=2\)）不满足右边；所需的「对一切 \(g\) 有均匀边缘分布且 \(m\) 有上界」由定理 W4.7 给出。所以若沿用第一阶段的改写，K2 一阶等号对 \(T_2\otimes T_2\) 不成立。

---

## 6. E4：局部—全局

**定义域与有限性.** \(T\) 为整系数张量（\(\mathbb Z\) 中），存在整系数半不变式 \(f\) 使 \(f(T)\ne0\)。则 \(f(T)\in\mathbb Z\setminus\{0\}\)，对每个 \(p\)，\(0\le\kappa_p^\infty(T)\le\nu_p(T)\le v_p(f(T))/\deg f\)（定理 W1.7）。所以只有 \(p\mid f(T)\) 的有限多项非零，且
\[
\sum_p\kappa_p^\infty(T)\ln p\ \le\ \sum_p\nu_p(T)\ln p\ \le\ \frac1{\deg f}\sum_pv_p(f(T))\ln p=\frac{\ln|f(T)|}{\deg f}.
\]
\(f(T)=\pm1\) 时右边为 0，所有局部项都为 0（\(\kappa_p^\infty\ge0\)：能量是赋值的平均，\(T\) 整）。∎

**严格陈述（2×2×2）.** 设 \(T\in\mathbb Z^{2\times2\times2}\)，\(D=\mathrm{Det}\,T\ne0\)。
1. \(\sum_p\kappa_p^\infty(T)\ln p=\frac14\ln|D|\)（定理 W4.5、命题 S0.3）。
2. 若对每个 \(p\mid D\)，\(T\) 模 \(p\) 秩 \(\ge2\)，则 \(\sum_p\kappa_p(T)\ln p=\frac14\ln|D|-\frac{\delta(D)}4\ln2\)，\(\delta\) 为推论 W3.3 的亏量（\(2\nmid D\) 时 \(\delta=0\)）。
*证明.* 1 逐项相加。2：\(p\nmid D\) 时 \(\kappa_p=\nu_p=0\)；\(p\) 奇、\(p\mid D\) 时第一阶段定理 5.1（第三周注 W3.7）；\(p=2\) 时推论 W3.3。∎

**可行性分析.** 两式都只由 \(D\) 的素因子分解与 \(D\) 的 2-进平方类（\(D/2^{v(D)}\bmod4\) 与 \(v(D)\) 的奇偶性）决定，属于计划 §4.3 所说「可以归结为整数素因子分解」的一类，与第一阶段 K5 同型。**E4：研究任务完成，接口未通过。** 秩 1 的块在有限层需要猜想 W3.8 或第一阶段猜想 5.3，即使成立也仍是同一类陈述。4×4×4 的张量积与直和在有限层的值未知（W4.11、W4.12），那里是否会出现不能归结为分解的量，本周没有结论。

---

## 7. E1–E5 评估（计划 §4.3）

| 判据 | 已证明的内容 | 状态 | 研究任务完成 | 接口通过（建议） |
|---|---|---|---|---|
| E1 定义稳健 | 第一周 A 层（W1.1–W1.8）、B 层（W1.9–W1.13）经审核通过；第二至四周的用法逐条对照（下表）。C 层（Burnol–Maculan、Kempf 引用链）未升级；对 2×2×2，C 层要回答的第二层由定理 W4.5 独立给出 | A、B 层结构成立；C 层尚未解决 | 是 | A、B 层是；C 层否 |
| E2 张量积 | \(\kappa^\infty\)：一切 \(p\)、一切 \(\mathrm{Det}\ne0\) 的 2×2×2 块上可加（推论 W4.8），包含 \(\kappa_2<\nu_2\) 的 \(T_2\)；不依赖 Kempf–Seshadri。\(\kappa_p\)：\(T_2\otimes T_2\) 严格超可加（推论 W4.10） | \(\kappa^\infty\)：结构成立（2×2×2 块）；\(\kappa_p\)：结构受阻 | 是 | **建议不计**。成立的类上 \(\kappa^\infty=\nu_p=v_p(\mathrm{Det})/4\)，可加性与 \(\mathrm{Det}\) 的乘法性同值；证明虽不经过 4×4×4 半不变式，但数值上没有超出 \(\nu\) 的内容。计划 §3.3 Q3 的担心在 2×2×2 上落空，但也没有产生新的信息。由审核判定 |
| E3 直和 | \(\kappa^\infty\)：同 E2（平均）；O2 一阶条件化为 \(\kappa_p=\nu_p\)；有限层问题 W4.12 开放 | \(\kappa^\infty\)：结构成立；有限层：尚未解决 | 是（\(\kappa^\infty\) 层）；有限层否 | 建议不计，理由同 E2 |
| E4 局部—全局 | 定义域、有限性、高度上界、\(f(T)=\pm1\)；2×2×2 的两个严格陈述 | 结构成立，但可归结为分解 | 是 | 否（不满足「不能归结为整数素因子分解」） |
| E5 ATG 对应 | 只作陈述层对照（§8） | — | 是 | 不设 |

**E1 的用法对照.**

| 定义或基本定理 | 第二至四周的用法 | 一致性 |
|---|---|---|
| 定义 W1.1（能量形式的 \(\kappa_L\)，\(G(\mathcal O_L)\)，\(v(p)=1\)） | 第二周 W2.5、第三周 W3.2、本周 W4.5–W4.10 | 一致；本周所有下界都是 \(G(\mathcal O_L)\) 中的显式变换或 \(\mathrm{SL}(L)\) 证书（命题 W1.8） |
| 约定 C2（只研究 \(\nu_p<\infty\)） | 第三周审核要求在 W3.5、W3.8 写明 \(\mathrm{Det}\ne0\)；本周各条都假设 \(\mathrm{Det}\ne0\) | 一致 |
| 定理 W1.7（\(\kappa_L\le\nu_p\)） | 本周 W4.5 的上界 | 一致 |
| 命题 W1.8（\(\mathrm{SL}(L)\) 下界） | 本周 W4.5 的下界 | 一致 |
| 命题 W1.9（取到性） | 第二、三周的上确界取到 | 一致 |
| 定理 W1.12（直和上界） | 本周定理 W4.7 对 2×2×2 块给出更直接的版本 | 一致 |
| 经典工具 | 线性规划强对偶、Farkas 引理（W1.12、W4.3′、W4.6、W4.9b）；Smith 标准形（W1.8）；Kronecker 积行列式 | 标明为经典依赖 |

---

## 8. E5：与外部 ATG 的陈述层对照

外部 openai/math 的价格公理链：**外部声称，本项目未复核**；本项目不复制、不导入。外部 gain 是两种几何张量价格之差，不是 von Neumann 熵。只记录本项目一侧已证明的事实，及它们与「价格在张量运算下的行为」这一类陈述的关系：

| 本项目一侧（已证明，待审核） | 若外部一侧要求…… | 对照结论 |
|---|---|---|
| \(\kappa^\infty\) 在 2×2×2 块的 \(\otimes\) 下可加、\(\oplus\) 下取平均（推论 W4.8） | 价格在 \(\otimes\) 下可加 | \(\kappa^\infty\) 在这一类上满足，但它等于 \(v_p(\mathrm{Det})/4\)，是不变式理论的量 |
| \(\kappa_p\) 在 \(\otimes\) 下严格超可加（推论 W4.10） | 在固定基域上的价格可加 | \(\kappa_p\) 不满足；作为固定基域上的价格候选，这是结构性限制 |
| 定理 W4.9（限制标量） | — | 只说明：在固定基域上，张量因子可以替代域扩张 |

不据此判断外部链的任何命题的真假；不把对照写成本项目的定理。

---

## 9. 脚本与证据（`scripts/phase2_w4_check.py`）

| 部分 | 内容 | 类别 |
|---|---|---|
| (A) | 引理 W4.1、W4.2：\(p=2,3\)，\(n=2,3,4\)，各 40 个随机有理矩阵；三角化、\(\gamma\) 整且行列式为单位、\(w\) 整、各项非零、逐项 \(v((Mw)_i)\le v(B_{ii})\)、总和 \(\le v(\det M)\) | EXACT SAMPLE（引理为 HAND PROOF） |
| (B) | 定理 W4.3：同样范围各 25 组 \(h\)；恒等式 \(Z(w)=h_1\operatorname{diag}(h_3^{\mathsf T}w)h_2^{\mathsf T}\) | EXACT SAMPLE |
| (G) | 引理 W4.4 的构造：30 个随机整张量，在 \(\mathbb Q(\sqrt D)\)（或 \(D\) 为平方时在 \(\mathbb Q\)）中精确核对 \(gT=\mathrm{GHZ}\)、\((\prod\det g_k)^2D=1\) | EXACT SAMPLE |
| (K) | 定理 W4.5：\(L=\mathbb Q_2(2^{1/4})\) 中 79 个张量（\(T_2\) 与全部 \(\mathrm{Det}=2^k\) 的 \(e_{000}+2R\)）的 \(s\in\mathrm{SL}_2(L)^3\) | EXACT CERTIFICATE |
| (L) | 命题 W4.6：12 对 | EXACT SAMPLE |
| (R) | 引理 W4.9b 的 1、2（两个域）；推论 W4.10 的两个证书；\(S_{\mathbb Q_2(\sqrt2)}\) 与 \(T_2\) 的指标交换 | 1、2 为 EXACT SAMPLE；证书为 EXACT CERTIFICATE；交换为 EXACT EXHAUSTIVE |
| (U) | 定理 W4.7：三对块（\(T_2,T_2\)；\(T_2,S_{\mathbb Q_2(i)}\)；\(T_2,e_{000}+2(e_{011}+e_{101}+e_{110})\)），各 5 个随机 \(g\)，\(\otimes\) 与 \(\oplus\) | EXACT SAMPLE |
| (H) | 150 步爬山演示 | REPORT ONLY |

运行结果：`assertions: 1 exhaustive + 83 certificate + 874 sample = 958, failed: 0`。能量用精确有理单纯形（Bland 规则）计算。猜想 W4.11、问题 W4.12 的 4000 步爬山是一次性运行，没有写入脚本（CI 时间）。

---

## 10. 不声称的内容

- 不声称新颖性；§2、§3、§5 的思想可能是经典的（单位张量的半稳定性、GHZ 轨道、限制标量），未做文献检索。
- 定理 W4.5 只对 2×2×2；一般格式的第二层仍以第一周 C 层为准。猜想 W3.8 与第一阶段猜想 5.3 在**固定域**上的值仍开放。
- 推论 W4.8 只对 2×2×2 块；不推广到一般格式的张量积、直和。
- \(\kappa_2(T_2\otimes T_2)\) 的精确值、有限层直和（W4.11、W4.12）开放；爬山证据不写成定理。
- 推论 W4.10 是 \(\kappa_p\) 可加性的反例，**不是**接口进展；E2、E3 的 \(\kappa^\infty\) 层结论建议不计为接口通过（§7）。
- 不涉及 RH、Weil 正性或「谱 = 零点」。\(Z(\beta)=\operatorname{tr}e^{-\beta H}=\zeta(\beta)\) 不意味着谱含零点信息。**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
- 外部 openai/math：外部声称，本项目未复核；本文不引用、不导入。
