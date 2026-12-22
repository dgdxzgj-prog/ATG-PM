# 第二周：p-进 Gibbs 支撑泛函——定义冻结与 K0–K8

| 项 | 内容 |
|---|---|
| 依据 | 第一周审核（B+，有条件通过；[`Audit/Week01_Review.md`](../Audit/Week01_Review.md)）规定的五关顺序 |
| 状态 | 项目方手写证明，**待审核**（L0；审核通过前不升 L1）。无 Lean |
| 脚本 | `scripts/gibbs_support_check.py`（检验，不是证明） |
| 外部内容 | 外部 ATG 的内容一律「外部声称，本项目未复核」；经典文献结果注明出处，本项目未复核其证明的也照此标注 |

**RH 未由本项目证明。** 本文不把候选称为新谱点或新局部价格。外部 gain 是两种几何张量价格之差，不是 von Neumann 熵。

---

## 0. 结论一览

| 关 | 项 | 结论 |
|---|---|---|
| 1 | 定义冻结 | 完成：用 \(\inf\) 定义；\(\lambda>0\) 时下确界可取到（定理 1.3）；\(\Pi_{p,0}\) 独立定义，并证明 \(\lim_{\lambda\downarrow0}\Pi_{p,\lambda}=\Pi_{p,0}\)（定理 1.4） |
| 2 | K0 | **对一切整基变换成立**：两点上的全部矩阵（定理 2.3）；三点对角张量，赋值任意，含共享标签（定理 2.4）；导线与导线积（命题 2.5）。另：更强的「自由对角线」命题是错的（§2.6） |
| 3 | K3 | **部分**：固定分块恒等式（引理 3.1）、上界 \(\Pi(T\oplus U)\le\operatorname{soft}_s\)（命题 3.2）、对角型与两点情形的等号（命题 3.3）。一般下界未证（O2），未见反例 |
| 4 | K1 | 两点成立（命题 4.1）；三点一般情形未证（O3） |
| 4 | K2 | 次可加（命题 4.3）；对角型、导线积、两点情形等号成立。一般等号未证（O4）。**按计划降级为「上界型泛函候选」** |
| 4 | K4 | \(\Pi_{p,\lambda}\le\Pi_{p,0}\) 及模 \(p\) 夹逼（命题 4.4）成立；与外部 \(H\) 的比较未做（O5） |
| 5 | K7 | K7-a、K7-b 完成：现有障碍定理的假设不直接涵盖本候选。K7-c 保留为风险 |
| 5 | K8 | 检索到四篇相关文献；未找到带赋值项的版本（检索范围有限，N5 待定） |
| — | 两点分类 | 候选在两点上**等于外部例子**，记为外部已有（§6） |

停止条件：K0、K3 均未失败；K2 只得到次可加，候选降为上界型。第三周是否启动，交审核决定（§9）。

---

## 1. 第一关：定义冻结

### 1.1 设定与约定

- 三点 \(x_1,x_2,x_3\)，两两距离 \(d_{ij}\)，半周长 \(s>0\)，权重 \(\theta_k=(s-d_{ij})/s\)（\(\{i,j,k\}=\{1,2,3\}\)）。由三角不等式 \(\theta_k\ge0\)，\(\sum_k\theta_k=1\)，且 \(s(\theta_i+\theta_j)=d_{ij}\)（`scripts/atg_small_facts_check.py` (b)）。
- 张量 \(T\in\mathbb Q_p^{n_1}\otimes\mathbb Q_p^{n_2}\otimes\mathbb Q_p^{n_3}\)，第 \(k\) 条腿在 \(x_k\)；\(n_k=1\) 表示该点无腿。\(G=\prod_k\mathrm{GL}_{n_k}(\mathbb Z_p)\)。
- **支撑**：\(\operatorname{supp}X=\{x:X_x\ne0\}\)。约定 \(v_p(0)=+\infty\)；零元不在支撑中，因此支撑上的赋值都有限。
- 对固定坐标的非零 \(X\)，令
\[
f_\lambda(X;\pi)=s\sum_{k=1}^3\theta_kH(\pi_k)-\lambda\ln p\sum_x\pi_xv_p(X_x),\qquad F_\lambda(X)=\max_{\pi\in\Delta(\operatorname{supp}X)}f_\lambda(X;\pi),
\]
\(H\) 为 Shannon 熵（自然对数），\(\pi_k\) 为第 \(k\) 条边缘。\(\Delta(\operatorname{supp}X)\) 是紧的，\(f_\lambda\) 连续，最大值存在。

**定义 1.1（冻结）.** 对 \(\lambda\ge0\) 与非零 \(T\)：
\[
\Pi_{p,\lambda}(T)=\inf_{g\in G}F_\lambda(gT),\qquad \Pi_{p,\lambda}(0)=-\infty .
\]
\(\Pi_{p,0}\) 按同一公式在 \(\lambda=0\) 处**独立定义**（此时 \(F_0\) 只依赖支撑），不定义为极限；二者关系见定理 1.4。

### 1.2 基本性质

**命题 1.2.** (a) \(\Pi_{p,\lambda}(hT)=\Pi_{p,\lambda}(T)\)，\(h\in G\)。(b) \(\Pi_{p,\lambda}(cT)=\Pi_{p,\lambda}(T)-\lambda v_p(c)\ln p\)，\(c\in\mathbb Q_p^\times\)。(c) \(T\) 为整张量时，\(\lambda\mapsto\Pi_{p,\lambda}(T)\) 不增。(d) \(\Pi_{p,\lambda}(T)\le s\sum_k\theta_k\ln n_k-\lambda\ln p\cdot\min_xv_p(T_x)\)。

*证明.* (a) \(G\) 是群。(b) \(cT\) 与 \(T\) 支撑相同，赋值整体平移 \(v_p(c)\)，\(\pi\) 是概率分布。(c) \(gT\) 仍为整张量，支撑上 \(v_p\ge0\)，故对固定 \(g,\pi\)，\(f_\lambda\) 对 \(\lambda\) 不增；取最大、再取最小保持不增。(d) 取 \(g=\mathrm{id}\)，\(H(\pi_k)\le\ln n_k\)，罚项 \(\ge\lambda\ln p\min v_p\)。∎

(b) 即外部公理 (i) 的标量部分。(c) 对非整张量不成立：标量 \(p^{-1}\) 的值是 \(\lambda\ln p\)，随 \(\lambda\) 递增。

### 1.3 最小值的存在性

**引理 1.3a（连续性）.** 固定有限坐标集 \(N\)，把赋值模式看成 \(v\in[0,\infty]^N\)（\(+\infty\) 表示该坐标为零），\(v\) 至少有一个有限坐标。对 \(\lambda>0\)，\(F_\lambda\) 作为 \(v\) 的函数在 \([0,\infty]^N\)（逐坐标单点紧化拓扑）上连续。

*证明.* 设 \(v^n\to v\)。下半连续：取 \(v\) 的最优 \(\pi\)（支撑在 \(v\) 的有限坐标上），\(f(\pi,v^n)\to f(\pi,v)\)。上半连续：取 \(v^n\) 的最优 \(\pi^n\)，过子列 \(\pi^n\to\pi^*\)。熵项不超过 \(C=s\sum\theta_k\ln n_k\)；取 \(v\) 的一个有限坐标处的点质量，得 \(F(v^n)\ge-\lambda\ln p\,v^n_{x_0}\)，有界。于是 \(\lambda\ln p\sum_x\pi^n_xv^n_x\) 有界，\(v^n_x\to\infty\) 的坐标上 \(\pi^n_x\to0\)，\(\pi^*\) 落在 \(v\) 的有限坐标上；其余坐标 \(v^n_x\to v_x\)，罚项下半连续。故 \(\limsup F(v^n)\le f(\pi^*,v)\le F(v)\)。∎

**定理 1.3.** \(\lambda>0\) 时 \(\inf_g\) 可以取到。\(\lambda=0\) 时也可以取到。

*证明.* \(G\) 是紧群（\(\mathrm{GL}_n(\mathbb Z_p)\) 为 profinite）。\(g\mapsto gT\) 连续；\(v_p:\mathbb Z_p\to[0,\infty]\) 在单点紧化拓扑下连续（\(x_n\to x\ne0\) 时赋值最终相等，\(x_n\to0\) 时赋值 \(\to\infty\)）。非整 \(T\) 先用命题 1.2(b) 化为整张量。由引理 1.3a，\(g\mapsto F_\lambda(gT)\) 是紧集上的连续函数。\(\lambda=0\) 时 \(F_0(gT)\) 只依赖支撑，只取有限多个值。∎

因此下文写 \(\min\)。

### 1.4 \(\lambda\downarrow0\) 的极限

**定理 1.4.** \(\lim_{\lambda\downarrow0}\Pi_{p,\lambda}(T)=\Pi_{p,0}(T)\)。

*证明.* 由命题 1.2(b)，\(\Pi_{p,\lambda}(T)=\Pi_{p,\lambda}(p^mT)+\lambda m\ln p\)，后一项随 \(\lambda\to0\) 趋于 0，故不妨 \(T\) 整。由命题 1.2(c)，极限存在且 \(\le\Pi_{p,0}(T)\)。反向：取 \(\lambda_n\downarrow0\) 与最优 \(g_n\)，过子列 \(g_n\to g^*\)。\(g\) 靠近 \(g^*\) 时 \(gT\) 在 \(\operatorname{supp}(g^*T)\) 上的元素非零且赋值与 \(g^*T\) 相同（有限个坐标，各自最终稳定）。于是 \(\operatorname{supp}(g_nT)\supseteq\operatorname{supp}(g^*T)\)，且
\[
F_{\lambda_n}(g_nT)\ \ge\ \max_{\pi\in\Delta(\operatorname{supp}g^*T)}\Bigl[s\sum\theta_kH(\pi_k)\Bigr]-\lambda_n\ln p\max_{x\in\operatorname{supp}g^*T}v_p((g^*T)_x)\ \longrightarrow\ F_0(g^*T)\ \ge\ \Pi_{p,0}(T).\ ∎
\]

### 1.5 与 Strassen 上支撑泛函的关系

Strassen 上支撑泛函（V. Strassen, *J. reine angew. Math.* 413 (1991) 127–180；定义与性质的转述见 Christandl–Vrana–Zuiddam, arXiv:1709.07851, §2.1）在域 \(\mathbb F\) 上为 \(\rho^\theta_{\mathbb F}(X)=\min_{g\in\mathrm{GL}(\mathbb F)}\max_{\pi}\sum\theta_kH(\pi_k)\)（原文以 2 为底）。按定义：
\[
\Pi_{p,0}(T)=s\cdot\min_{g\in\mathrm{GL}(\mathbb Z_p)}\max_{\pi\in\Delta(\operatorname{supp}gT)}\sum\theta_kH(\pi_k)\ \ge\ s\,\rho^\theta_{\mathbb Q_p}(T)\quad(\text{自然对数}),
\]
因为 \(\mathrm{GL}(\mathbb Z_p)\subset\mathrm{GL}(\mathbb Q_p)\)。等号是否成立未知（**O1**）。所以 \(\Pi_{p,0}\) 是 Strassen 上支撑泛函的**整基版本**，不是新对象的全新构造；候选新增的只有整基限制与赋值项。

---

## 2. 第二关：K0（对一切 \(g\in G\)）

### 2.1 两个工具

**引理 2.1（单位元约化）.** 设 \(X\) 为整张量，\(\bar X\) 为模 \(p\) 约化。对任意 \(g\in G\) 与 \(\lambda\ge0\)，
\[
F_\lambda(gX)\ \ge\ \max_{\pi\in\Delta(\operatorname{supp}\,\bar g\bar X)}s\sum\theta_kH(\pi_k).
\]
因而 \(\Pi_{p,\lambda}(X)\ge s\,\rho^\theta_{\mathbb F_p}(\bar X)\)。

*证明.* \(\operatorname{supp}(\bar g\bar X)\) 恰是 \(gX\) 中单位元（赋值 0）的位置，是 \(\operatorname{supp}(gX)\) 的子集，罚项为 0。\(G\to\prod\mathrm{GL}(\mathbb F_p)\) 是满射，故对 \(g\) 取最小即得第二式。∎

**引理 2.2（分层构造与优超）.** 设 \(w_1\ge\dots\ge w_r>0\)，\(\sum w_j=1\)，\(c_t=w_t-w_{t+1}\ge0\)（\(w_{r+1}=0\)）。设对每个 \(t\le r\)，\(\sigma_t\ge0\) 是支撑上的权重，\(\sum\sigma_t=t\)，且每条腿的边缘逐点 \(\le1\)。令 \(\pi=\sum_tc_t\sigma_t\)。则 \(\pi\) 是概率分布，且每条边缘 \(\pi_k\prec w\)（优超），从而 \(H(\pi_k)\ge H(w)\)。

*证明.* 总质量 \(\sum_tc_tt=\sum_jw_j=1\)（Abel 求和）。对任意 \(m\) 个坐标值的集合 \(K\)：\(\sum_{a\in K}\sigma_{t,k}(a)\le\min(m,t)\)，故 \(\sum_{a\in K}\pi_k(a)\le\sum_tc_t\min(m,t)=\sum_{j\le m}w_j\)。这正是 \(\pi_k\prec w\)；Shannon 熵是 Schur 凹函数。∎

脚本 (A) 用随机有理 \(w\) 精确检验了这一优超（400 个矩阵）。

### 2.2 两点：全部矩阵

**定理 2.3.** 设 \(n_3=1\)（矩阵 \(M\in M_{n_1\times n_2}(\mathbb Q_p)\)，秩 \(r\ge1\)），\(d_{12}>0\)，Smith 指数 \(e_1\le\dots\le e_r\)（\(e_j\) 可为负）。则对一切 \(\lambda\ge0\)：
\[
\Pi_{p,\lambda}(M)=d_{12}\ln\sum_{j=1}^rp^{-\lambda e_j/d_{12}}=\operatorname{soft}_{d_{12}}\bigl(-\lambda e_j\ln p\bigr)_j .
\]

*证明.* 由命题 1.2(b) 不妨 \(M\) 整。

上界：取 \(g\) 把 \(M\) 化为 Smith 形 \(\operatorname{diag}(p^{e_j})\)（\(\mathbb Z_p\) 是 PID），在对角线上取 \(\pi\)，两条边缘都等于 \(\pi\)，\(f=s(\theta_1+\theta_2)H(\pi)-\lambda\ln p\sum\pi_je_j=d_{12}H(\pi)-\dots\)；对 \(\pi\) 取最大即 Gibbs 值。

下界：对任意 \(g\)，\(M'=gM\) 的 Smith 指数仍为 \(e\)。记 \(E_t=e_1+\dots+e_t=v_p(d_t(M'))\)。某个 \(t\) 阶子式的赋值恰为 \(E_t\)；把它按置换展开，至少一项赋值 \(\le E_t\)，即存在 \(t\) 匹配（\(t\) 个支撑点，行列各不相同），赋值和 \(\tau_t\le E_t\)。取 \(\sigma_t\) 为该匹配的指示函数，满足引理 2.2 的条件。取 Gibbs 权 \(w_j\propto p^{-\lambda e_j/d_{12}}\)（随 \(j\) 不增），\(\pi=\sum c_t\sigma_t\)。则 \(H(\pi_1),H(\pi_2)\ge H(w)\)，罚项 \(\sum_tc_t\tau_t\le\sum_tc_tE_t=\sum_jw_je_j\)。于是
\(F_\lambda(M')\ge s(\theta_1+\theta_2)H(w)-\lambda\ln p\sum w_je_j=d_{12}\ln\sum_jp^{-\lambda e_j/d_{12}}\)。∎

脚本 (A)：400 个随机矩阵上 \(\tau_t\le E_t\)（精确）、优超（精确）、数值下界（浮点）全部通过。

### 2.3 三点：对角张量，赋值任意

**定理 2.4.** 设 \(T=\sum_{j=1}^qc_j\,e_j\otimes e_j\otimes e_j\)（可嵌入 \(n_k\ge q\) 维空间），\(c_j\in\mathbb Q_p^\times\)，\(e_j=v_p(c_j)\) 按升序排列。则对一切 \(\lambda\ge0\)：
\[
\Pi_{p,\lambda}(T)=s\ln\sum_{j=1}^qp^{-\lambda e_j/s}=\operatorname{soft}_s\bigl(-\lambda e_j\ln p\bigr)_j .
\]
特别地，共享标签 \(\Pi_{p,\lambda}(D_S(q))=s\ln q=W(S)\ln q\)，与 \(\lambda\)、\(p\) 无关。

*证明.* 不妨 \(T\) 整。上界取 \(g=\mathrm{id}\)，同定理 2.3。

下界。固定 \(g\)，\(X=gT=\sum_jc_j\,a_j\otimes b_j\otimes c'_j\)，其中 \(A'=[a_1,\dots,a_q]\)、\(B'\)、\(C'\) 是 \(g_k\) 的前 \(q\) 列，模 \(p\) 列满秩。\(S=\operatorname{supp}X\)，\(v_x=v_p(X_x)\)。

*第一步：分数 \(t\) 匹配。* 断言：对每个 \(t\le q\)，存在 \(\sigma_t\ge0\)（定义在 \(S\) 上），\(\sum\sigma_t=t\)，各腿边缘逐点 \(\le1\)，且 \(\sum_x\sigma_t(x)v_x\le E_t\)。

若不然，由 Farkas 引理（有理数据，可取有理证书并整体放大为整数），存在 \(y^{(k)}_a\ge0\)、\(\mu\ge0\)、\(y_0\)，使
\[
(\star)\ \ \sum_ky^{(k)}_{x_k}+\mu v_x\ge y_0\ \ (x\in S),\qquad(\star\star)\ \ \sum_{k,a}y^{(k)}_a+\mu E_t<t\,y_0 .
\]
在 \(\mathbb Q_p(z_1,\dots,z_{n_3})[\tau^{\pm1}]\) 上取 Gauss 赋值 \(w(\sum c_{m,\alpha}\tau^mz^\alpha)=\min(\mu v_p(c_{m,\alpha})+m)\)（\(z\) 的赋值为 0；这是赋值，乘法性是 Gauss 引理）。令 \(n_1\times n_2\) 矩阵
\[
N_{ab}=\sum_cz_c\,\tau^{y^{(1)}_a+y^{(2)}_b+y^{(3)}_c}X_{abc}.
\]
由 \((\star)\)，每个元素 \(w\ge y_0\)，故每个 \(t\) 阶子式 \(w\ge t\,y_0\)。

另一方面 \(N=\Delta_1\tilde N\Delta_2\)，\(\Delta_i=\operatorname{diag}(\tau^{y^{(i)}})\)，\(\tilde N=A'\operatorname{diag}(c_j\ell_j)B'^{\mathsf T}\)，\(\ell_j=\sum_cC'_{cj}z_c\tau^{y^{(3)}_c}\)。由 Cauchy–Binet，\(\tilde N\) 的 \(t\) 阶子式向量为 \(\wedge^tA'\cdot\operatorname{diag}_J(\prod_{j\in J}c_j\ell_j)\cdot(\wedge^tB')^{\mathsf T}\)。\(A'\) 的列可补成 \(\mathbb Z_p\) 基，故 \(\wedge^tA'\) 有 \(\mathbb Z_p\) 系数左逆，\(B'\) 同理；于是 \(\tilde N\) 的 \(t\) 阶子式的最小 \(w\) 不超过 \(\min_Jw(\prod_{j\in J}c_j\ell_j)\le w(\prod_{j\le t}c_j\ell_j)=\mu E_t+\sum_{j\le t}w(\ell_j)\)。\(C'\) 的前 \(t\) 列模 \(p\) 满秩，存在单射 \(\pi:\{1..t\}\to[n_3]\) 使 \(C'_{\pi(j)j}\) 为单位，故 \(w(\ell_j)\le y^{(3)}_{\pi(j)}\)。因 \(y\ge0\)，存在 \((R,R')\) 使
\[
w(\text{该子式 of }N)\le\sum_{a\in R}y^{(1)}_a+\sum_{b\in R'}y^{(2)}_b+\mu E_t+\sum_{j\le t}y^{(3)}_{\pi(j)}\le\sum_{k,a}y^{(k)}_a+\mu E_t<t\,y_0,
\]
与上一段矛盾。

*第二步.* 取 Gibbs 权 \(w_j\propto p^{-\lambda e_j/s}\)（不增），按引理 2.2 构造 \(\pi\)：三条边缘都 \(\prec w\)，罚项 \(\le\sum_tc_tE_t=\sum_jw_je_j\)。故 \(F_\lambda(X)\ge sH(w)-\lambda\ln p\sum w_je_j=s\ln\sum_jp^{-\lambda e_j/s}\)。∎

**注.** 把第一步用于任意域 \(\mathbb F\) 上的 \(g\langle q\rangle\)（去掉赋值约束、\(\mu=0\)，Gauss 赋值换成 \(\tau\) 的次数），得到 Strassen 归一化 \(\rho^\theta_{\mathbb F}(\langle q\rangle)=\log q\) 的一个直接证明。经典文献里这一条被称为可直接验证（arXiv:1709.07851 定理 2.4 后的说明）；本项目没有核对 Strassen 原文的证明方式。

### 2.4 导线与导线积

**命题 2.5（方展平引理）.** 设 \(Y\) 是域 \(\mathbb F\) 上的张量，腿集有一个二分，使对应展平是可逆方阵。则 \(\operatorname{supp}Y\) 上存在每条腿边缘都均匀的分布。

*证明.* 若不然，Farkas 给出整数 \(y^{(k)}\)：\(\sum_ky^{(k)}_{x_k}\ge0\)（\(x\in\operatorname{supp}Y\)）且 \(\sum_k\frac1{n_k}\sum_ay^{(k)}_a<0\)。把 \(Y_x\) 换成 \(\tau^{\sum_ky^{(k)}_{x_k}}Y_x\)，展平矩阵的元素是 \(\tau\) 的多项式，行列式也是多项式。另一方面它等于 \(\tau^{N\sum_k\frac1{n_k}\sum_ay^{(k)}_a}\det(\text{原展平})\)（\(N\) 为方阵阶数；腿 \(k\) 的每个取值在行或列中恰出现 \(N/n_k\) 次），指数为负、系数非零，矛盾。∎

**推论 2.6.** 设 \(X\) 为整张量，\(\bar X\) 有一个可逆的方展平。则对一切 \(\lambda\ge0\)，\(\Pi_{p,\lambda}(X)=s\sum_k\theta_k\ln n_k\)。特别地：

- 导线 \(D_{\{x_1,x_2\}}(q)\)（\(n=(q,q,1)\)）：\(\Pi_{p,\lambda}=d_{12}\ln q\)；
- 导线积 \(D_{\{x_1,x_2\}}(q)\otimes D_{\{x_2,x_3\}}(r)\)（\(n=(q,qr,r)\)，腿 2 对腿 1、3 的展平为 \(I_{qr}\)）：\(\Pi_{p,\lambda}=d_{12}\ln q+d_{23}\ln r\)。

*证明.* 上界：\(F_\lambda(X)\le F_0(X)\le s\sum\theta_k\ln n_k\)。下界：\(\bar g\bar X\) 的展平 \(=\bar g_K\cdot\text{展平}(\bar X)\cdot\bar g_{K^c}^{\mathsf T}\) 仍可逆，由命题 2.5 与引理 2.1。∎

### 2.5 K0 结论

审核要求的「恒等变换达到最小值」对共享标签、导线、对角张量（含混合赋值）都已对**一切** \(g\in G\) 证明。外部公理在这些对象上要求的值（\(W(S)\ln q\)、\(d_{ij}\ln q\)、标量直和的 \(\operatorname{soft}\)）全部取到。手写证明，待审核。

### 2.6 一个被否定的更强命题

起初试图证明更强的命题：\(\operatorname{supp}(\bar g\langle q\rangle)\) 总含「自由对角线」（\(q\) 个点，三条腿上都两两不同）。脚本 (C) 给出反例：\(q=2\)、\(p=3\) 时 110592 个 \(\bar g\) 中有 512 个不含自由对角线（\(q=3\)、\(p=3\) 随机 3000 个中有 4 个）。这些情形全部满足分数版本（三条边缘均匀的分布存在，精确单纯形判定）。所以定理 2.4 必须走分数匹配，不能走置换。

---

## 3. 第三关：K3（直和）

**引理 3.1（固定分块恒等式）.** 若 \(X\)、\(Y\) 在各点占不相交的坐标块，则 \(F_\lambda(X\oplus Y)=\operatorname{soft}_s(F_\lambda(X),F_\lambda(Y))\)。

*证明.* 支撑上的分布写成 \(\pi=\alpha\pi^X\oplus(1-\alpha)\pi^Y\)。每条边缘在两块上不相交，\(H(\pi_k)=h(\alpha)+\alpha H(\pi^X_k)+(1-\alpha)H(\pi^Y_k)\)；由 \(\sum\theta_k=1\)，熵项为 \(s\,h(\alpha)+\alpha(\cdot)+(1-\alpha)(\cdot)\)，罚项线性。对 \(\pi^X,\pi^Y\) 分别取最大，再对 \(\alpha\) 取最大，由 Gibbs 变分恒等式即得 \(\operatorname{soft}_s\)。∎

**命题 3.2（上界）.** \(\Pi_{p,\lambda}(T\oplus U)\le\operatorname{soft}_s(\Pi_{p,\lambda}(T),\Pi_{p,\lambda}(U))\)。

*证明.* 取分块对角的 \(g=g_T\oplus g_U\in G\)，用引理 3.1 与 \(\operatorname{soft}\) 的单调性。∎

**命题 3.3（已知等号）.** 下列情形 K3 的等号成立：(a) \(T,U\) 都是对角型（\(\bigoplus_ic_iD_S(q_i)\) 仍为对角张量，定理 2.4）；(b) 两点上的矩阵（定理 2.3：直和的 Smith 指数是并集，脚本 (B) 精确检验）。

**未完成（O2）.** 一般下界 \(\Pi(T\oplus U)\ge\operatorname{soft}_s(\Pi(T),\Pi(U))\) 需对**混合两块**的 \(g\) 论证。审核指出这一点，本周未解决。域上的对应命题（Strassen 上支撑泛函的直和可加性）是经典结果（转述见 arXiv:1709.07851 定理 2.4(2)）；下周第一步是检查其证明能否带上整基限制与赋值项。本周未发现反例；脚本 (E) 只检验了引理 3.1。

---

## 4. 第四关：K1、K2、K4

### 4.1 K1（整限制单调）

**命题 4.1（两点）.** 对整矩阵 \(X\)、\(Y\)（作用在 \(x_1\)、\(x_2\) 处），\(\Pi_{p,\lambda}(XMY)\le\Pi_{p,\lambda}(M)\)。

*证明.* 由 Cauchy–Binet，\(XMY\) 的每个 \(t\) 阶子式是 \(M\) 的 \(t\) 阶子式的 \(\mathbb Z_p\) 组合，故 \(E'_t\ge E_t\)，且秩 \(r'\le r\)。\(\phi(x)=p^{-cx}\) 凸且递减；由弱优超的 Tomić–Weyl 不等式（Marshall–Olkin, *Inequalities*, 3.C.1.b，经典），\(\sum_{j\le r'}\phi(e'_j)\le\sum_{j\le r'}\phi(e_j)\le\sum_{j\le r}\phi(e_j)\)。代入定理 2.3。∎

脚本 (B) 精确检验了前缀和不等式（300 例）。**三点一般情形未证（O3）**：任意整映射 \(h\) 作用后支撑整体改变，固定 \(g\) 的论证不能直接转移；域上的单调性是 Strassen 的经典结果，其论证是否兼容整基与赋值项待查。

### 4.2 K2（张量积）

**引理 4.2.** 固定坐标下 \(F_\lambda(X\otimes Y)=F_\lambda(X)+F_\lambda(Y)\)。

*证明.* \(\ge\)：取乘积分布。\(\le\)：任一 \(\pi\) 在 \(X\)、\(Y\) 坐标上的投影 \(\pi^X\)、\(\pi^Y\) 分别是两个支撑上的分布；熵的次可加性给出 \(H(\pi_k)\le H(\pi^X_k)+H(\pi^Y_k)\)，罚项 \(v_p(X_xY_y)=v_p(X_x)+v_p(Y_y)\) 线性拆开。∎

**命题 4.3（次可加）.** \(\Pi_{p,\lambda}(T\otimes U)\le\Pi_{p,\lambda}(T)+\Pi_{p,\lambda}(U)\)。

*证明.* \(g_T\otimes g_U\in G\)（Kronecker 积保持 \(\mathbb Z_p\) 可逆），用引理 4.2。∎

**等号已知的情形.** 对角型 \(\otimes\) 对角型（仍为对角型，Gibbs 和分解为乘积）；导线积（推论 2.6，含混合 \(g\)）；两点矩阵（Kronecker 积的 Smith 指数为两两之和，脚本 (B) 精确检验）。

**一般等号未证（O4）.** 这是审核预计的最难一关。域上的 Strassen 上支撑泛函在一般张量上**只知次乘**；乘法性在斜（oblique）张量上由 Strassen 证明，复数域上由 Sakabe–Doğan–Walter（arXiv:2601.21553）证明（经典 / 外部文献，本项目未复核）。正特征一般情形只知三角形边上的 \(\theta\)（arXiv:2604.01386）。所以候选的 K2 不弱于域上的已知难点。

**降级.** 按计划与审核意见：K2 只得到次可加，**候选降为「上界型泛函候选」**，不称谱点、不称局部价格。

### 4.3 K4（整张量上界）

**命题 4.4.** 对整张量 \(X\) 与一切 \(\lambda\ge0\)：
\[
s\,\rho^\theta_{\mathbb F_p}(\bar X)\ \le\ \Pi_{p,\lambda}(X)\ \le\ \Pi_{p,0}(X).
\]

*证明.* 左边是引理 2.1。右边：整张量的支撑上 \(v_p\ge0\)（约定 \(v_p(0)=\infty\) 只出现在支撑外），罚项 \(\le0\)，对每个 \(g\) 有 \(F_\lambda(gX)\le F_0(gX)\)，再取最小。∎

**未完成（O5）.** 外部 `ColdPrice.Sample` 的 `upper` 要求局部值 \(\le\) **外部给定的几何泛函** \(H\)。\(\Pi_{p,0}\) 与外部 \(H\) 的关系未知；名称相似不构成比较。外部 \(H\) 是「外部声称，本项目未复核」的存在性对象。

**观察（不作结论）.** 夹逼式说明：若 \(\bar X\) 在 \(\mathbb F_p\) 上「不退化」（\(\rho^\theta_{\mathbb F_p}(\bar X)\) 已达到 \(\Pi_{p,0}(X)/s\)），则局部值没有损失，与标量单位 \(|u|_p=1\) 类似；损失只来自模 \(p\) 的退化。

---

## 5. 第五关：K7、K8

### 5.1 K7-a：障碍定理的精确内容

`ATNP/Tensor/MainModelObstruction.lean :: not_sqrt_log_lower_bound_primeMod`（L2）。

| 项 | 内容 |
|---|---|
| 对象 | 对每个 \(n\)，主模型 `primeMod n` 上的复密度矩阵 \(\rho_n\)（位点为素数 \(p\le n\)，局部维数 \(p\)；`IsDensityMatrix`：半正定、迹 1） |
| 量 | `ATNP/Tensor/InformationGain.lean :: gainRate`：多体互信息除以位点数 |
| 结论 | 不存在 \(c>0\)、\(N_0\)，使 \(n\ge N_0\) 时 \(c\sqrt{\log n\#}\le\) `gainRate` |
| 机制 | `gainRate_le_log_primeMod`（\(\le\log n\)，由局部维数界）与 Chebyshev 下界 \(\theta(n)\ge(\log2/2)n\) |

### 5.2 K7-b：候选不属于其直接适用的对象类

候选 \(\Pi_{p,\lambda}\) 是**固定素数** \(p\) 上、\(\mathbb Q_p\) 系数张量的实值函数：没有密度矩阵，没有复 Hilbert 空间上的态，没有多体互信息，也没有以「素数 \(\le n\)」为位点、随 \(n\) 变化的族。因此：

> 该障碍定理的现有假设并未直接涵盖本候选的定义。

这**不**等于「候选已绕开该障碍」：候选既未被证明是谱点（K2 未完成），也未被证明能提供任何算术增益。

### 5.3 K7-c：保留的风险

障碍的机制是「每位点的量 \(\le\) 局部维数的对数」。候选同样满足维数界（命题 1.2(d)：\(\Pi_{p,\lambda}\le s\sum\theta_k\ln n_k\) 加标量项）。今后若有人把各素数上的候选值汇总成随 \(n\) 增长的下界，同一计数机制可能重新出现，必须重新检查是否能映射回原障碍模型。本周不做此类汇总。

### 5.4 K8：文献检索

检索时间 2026-12-22，两次网络检索（关键词：Strassen support functional arbitrary field；support functional p-adic valuation entropy）。范围有限，结论只是「本次未找到」。

| 文献 | 与本候选的关系 |
|---|---|
| V. Strassen, *J. reine angew. Math.* 413 (1991) 127–180 | 任意域上的上支撑泛函：单调、\(\langle r\rangle\) 归一、直和可加、次乘；斜张量上乘法。即候选在 \(\lambda=0\)、域基变换时的版本 |
| Christandl–Vrana–Zuiddam, arXiv:1709.07851（JAMS 2023）§2 | 上述性质的转述（定理 2.4、2.19） |
| Sakabe–Doğan–Walter, arXiv:2601.21553（2026） | 复数域上支撑泛函 = 量子泛函，是普适谱点 |
| “The edge of the asymptotic spectrum of tensors”, arXiv:2604.01386（2026） | \(\theta\) 在三角形边上时，任意域上为普适谱点，与 Harder–Narasimhan 滤链相关 |

**未找到**：带 \(p\)-进赋值罚项、限制在 \(\mathrm{GL}(\mathbb Z_p)\) 的支撑泛函。N5 仍为「待查」，不能据此称新。

**一个对第三周有用的对应（陈述层）.** \(\theta_k=0\) 当且仅当 \(d_{ij}=s\)，即 \(x_k\) 落在线段 \(x_ix_j\) 上（三点共线）。所以**共线放置**对应三角形的边，那里域上的支撑泛函已知是谱点（arXiv:2604.01386，外部文献，本项目未复核）。

---

## 6. 两点情形的分类

定理 2.3 给出：两点上候选的值为 \(d_{12}\ln\sum_jp^{-\lambda e_j/d_{12}}\)。距离为 1 时即外部 [SIM] 引言 “Rank and height” 段的 \(\log\sum_j|d_j|_p^\lambda\)。**两点情形与外部例子相同，记为外部已有，不计本项目结果。** 本项目在两点上新增的只是证明路线（分层匹配 + 优超，不经 Smith 形的唯一性），以及 K1、K2、K3 在两点上的验证（命题 3.3(b)、4.1 及 §4.2）。

---

## 7. 新与旧（按 N5 预分类，待审核）

| 结果 | 预分类 |
|---|---|
| 定理 1.3、1.4（存在性、极限） | 本项目的技术引理；性质平凡 |
| 定理 2.3（两点） | 值为外部已有；证明路线是本项目写的，可能是经典的 |
| 定理 2.4（三点对角，赋值任意） | \(e=0\) 时是 Strassen 归一化（经典）；**混合赋值的 \(p\)-进版本在本次检索中未见** |
| 命题 2.5、推论 2.6 | 单位元情形应为经典支撑泛函计算；\(\lambda\) 无关性是本候选的性质 |
| 命题 3.2、4.3、4.4 | 直接，由定义得到 |
| 命题 4.1 | 经典事实（Cauchy–Binet + 弱优超）的组合 |

没有一项申请 A1。

## 8. 脚本记录

`python3 scripts/gibbs_support_check.py`（本机 Python 3.8.2，约 70 秒）：

| 部分 | 内容 | 规模 | 结果 |
|---|---|---|---|
| (A) | 两点：\(\tau_t\le E_t\)、优超（精确）、Gibbs 下界（浮点） | 400 矩阵 | 通过 |
| (B) | 两点：K1 前缀和、K2 Kronecker 指数、K3 直和指数（精确） | 300 组 | 通过 |
| (C) | \(\operatorname{supp}(\bar g\langle q\rangle)\) 上均匀边缘分布存在（精确单纯形） | \(q=2\) 穷举（\(p=2,3\)）；\(q=3,4\) 随机 | 通过；自由对角线反例 512 + 4 个 |
| (D) | 共享标签、导线、导线积：单位元上的均匀边缘证书（精确）；对角混合赋值（数值，容差 \(10^{-5}\)） | 160 + 80 + 80；60 | 全部认证 |
| (E) | 引理 3.1、4.2 的数值检查 | 15 对 | 偏差 \(<4\times10^{-6}\) |

脚本是检验，不是证明；(D) 的对角混合赋值部分只是数值下界，不是定理 2.4 的证据链的一部分。

## 9. 状态与下一步（待审核决定）

| 编号 | 未决问题 |
|---|---|
| O1 | \(\Pi_{p,0}\) 是否等于 \(\mathbb Q_p\) 上的 Strassen 值 |
| O2 | K3 一般下界（混合块的 \(g\)） |
| O3 | K1 三点一般情形 |
| O4 | K2 一般等号（至少与域上难度相当） |
| O5 | K4 与外部 \(H\) 的比较 |

按审核的停止条件：K0 通过，K3 未失败但不完整，K2 降级。**第三周的小 CW、GHZ、W 计算是否启动，请审核决定。** 需要说明的一点：这三个张量都是 0/1 张量，若它们模 \(p\) 后在 Strassen 意义下是斜张量，由命题 4.4 与 Strassen 的斜张量定理（经典，本项目未复核）可知候选值与 \(\lambda\)、\(p\) 无关，等于域上支撑泛函的值。那样第三周的计算**不会显示任何 \(p\)-进内容**，只是重算经典值。候选中真正的 \(p\)-进内容出现在模 \(p\) 退化的张量上（如定理 2.4 的混合赋值）。建议第三周若启动，把对象换成「模 \(p\) 退化的三点张量」，或先攻 O2。

**RH 未由本项目证明。**
