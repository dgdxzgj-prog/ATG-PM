# 第三周（V0.3）：模 \(p\) 退化的最小张量

| 项 | 内容 |
|---|---|
| 依据 | 第二周审核（B+，有条件通过；[`Audit/Week02_Review.md`](../Audit/Week02_Review.md)）；`Plan/Phase1.md` §0.3 与第三周（V0.3） |
| 状态 | 项目方手写证明，L0，**待审核**。无 Lean |
| 脚本 | `scripts/degenerate_check.py`（检验，不是证明；EXACT 与 FLOATING POINT 两段分开输出） |
| 记号 | 沿用 `Week02/LocalFunctional.md`：\(F_\lambda\)、\(\Pi_{p,\lambda}\)、\(s\)、\(\theta_k\)、\(G=\prod_k\mathrm{GL}_{n_k}(\mathbb Z_p)\)；\(\mu:=\lambda\ln p\)；\(M:=s\sum_k\theta_k\ln n_k\)（维数上界） |

**RH 未由本项目证明。** 本文不把候选称为新谱点、完整局部价格或已实现的 ATG 接口。外部内容一律「外部声称，本项目未复核」；外部 gain 是两种几何张量价格之差，不是 von Neumann 熵。

---

## 0. 结论一览

| 任务 | 结论 |
|---|---|
| 停止条件 | **未触发**：找到了模 \(p\) 退化、夹逼非平凡、赋值项在一阶上有精确影响的最小张量，2×2×2（\(T_p\)）和 2×2×3（\(S_p\)）各一个 |
| 工具 | 半不变式证书（引理 1.2）：整系数半不变式 \(f\) 非零时，\(\Pi_{p,\lambda}(T)\ge M-\mu\,v_p(f(T))/d\)，对一切 \(g\) 成立 |
| 一阶公式 | 定理 2.1：三个 \(\theta_k>0\) 时，\(\Pi_{p,\lambda}(T)=M-\mu\,\kappa_p(T)+o(\lambda)\)，其中 \(\kappa_p(T)\in[0,v_p(f(T))/d]\) 是一个可达到的最大最小值 |
| \(T_p=p\,e_{000}+e_{011}+e_{101}+e_{110}\) | 模 \(p\) 是 W；\(\mathrm{Det}=4p\)。\(p\) 奇时 \(\kappa_p=1/4\)，所以 \(\Pi_{p,\lambda}(T_p)=s\ln2-\tfrac{\lambda}{4}\ln p+o(\lambda)\)。夹逼非平凡当且仅当三个 \(\theta_k>0\)（共线放置时值恒为 \(s\ln2\)） |
| \(S_p=e_{000}+e_{111}+p\,e_{012}+e_{102}\)（2×2×3） | \(f_6=p\)，对一切素数 \(p\)：\(\kappa_p=1/6\)，\(\Pi_{p,\lambda}(S_p)=M-\tfrac{\lambda}{6}\ln p+o(\lambda)\) |
| 大 \(\lambda\) | \(T_p\)：上界在 \(\mu\ge\mu_0\) 时等于 \(s\,w(\theta)\)（正三角形：\(\mu_0=\ln2\)，\(s\,w=\tfrac32\ln3-\ln2\)）。下界闭合到 \(s\,w\) **依赖 Strassen 的斜张量定理**（经典，本项目未复核） |
| O2 | **仍开放**。条件特例（依赖 Strassen 可加性）；数值搜索 120 个混合块 \(g\) 未见反例；没有构造出反例 |
| 对照 | GHZ 维数饱和，值已钉住；W 不饱和，值的闭合依赖 Strassen；cw₂ 饱和性未证（随机抽样未见反例）。三者都不显示 \(p\)-进内容（GHZ 已证，W、cw₂ 为条件结论） |
| K5 | 只做探索：局部损失之和 \(\le(\lambda/d)\ln|f(T)|\)，2×2×2 上 \(\le\lambda(\ln\|T\|_F-\tfrac12\ln2)\)。**不是乘积公式** |
| N5 | 预计与算术 GIT（半稳定点的高度）有关，未核对，待查。（第四周部分核查：`Week04/Literature.md` §4） |

---

## 1. 半不变式证书

### 1.1 定义与平衡引理

**定义 1.1.** 设 \(f\in\mathbb Z[T_x:x\in N]\)（\(N=[n_1]\times[n_2]\times[n_3]\)）是 \(d\) 次齐次多项式，\(f\ne0\)。若存在整数 \(m_1,m_2,m_3\)，使得对一切 \(g\in\prod_k\mathrm{GL}_{n_k}(\mathbb Q)\) 有多项式恒等式
\[
f(gT)=\chi(g)f(T),\qquad \chi(g)=\prod_k\det(g_k)^{m_k},
\]
则称 \(f\) 为**整系数半不变式**。恒等式对 \(\mathbb Q\) 成立，系数是整数，所以对任意交换环上的 \(g\) 也成立（多项式恒等式）。对 \(g\in G\)，\(\det g_k\in\mathbb Z_p^\times\)，故 \(v_p(f(gT))=v_p(f(T))\)。

**引理 1.1（平衡）.** 整系数半不变式的每个系数非零的单项式 \(T^e=\prod_xT_x^{e_x}\) 都是平衡的：对每条腿 \(k\) 与每个取值 \(a\in[n_k]\)，\(\sum_{x:x_k=a}e_x=d/n_k\)。

*证明.* 取 \(g_k=\operatorname{diag}(t_1,\dots,t_{n_k})\)，其余 \(g_j=I\)。\(T^e\) 变为 \(\prod_at_a^{c_a}\,T^e\)，其中 \(c_a=\sum_{x:x_k=a}e_x\)；而 \(\chi(g)=(\prod_at_a)^{m_k}\)。不同单项式线性无关，比较系数得：对每个系数非零的 \(e\)，\(\prod_at_a^{c_a}=\prod_at_a^{m_k}\) 作为 \(t\) 的 Laurent 单项式恒等，即 \(c_a=m_k\) 对一切 \(a\)。对 \(a\) 求和：\(n_km_k=\sum_xe_x=d\)。∎

### 1.2 证书引理

**引理 1.2（半不变式证书）.** 设 \(f\) 是 \(d\) 次整系数半不变式，\(T\in\mathbb Q_p^{n_1}\otimes\mathbb Q_p^{n_2}\otimes\mathbb Q_p^{n_3}\)，\(f(T)\ne0\)。则对每个 \(g\in G\)，\(\operatorname{supp}(gT)\) 上存在每条边缘都均匀的分布 \(\pi\)，且
\[
\sum_x\pi_x\,v_p((gT)_x)\ \le\ \frac{v_p(f(T))}{d}.
\]
因此对一切 \(\lambda\ge0\)：
\[
\Pi_{p,\lambda}(T)\ \ge\ M-\lambda\ln p\cdot\frac{v_p(f(T))}{d},\qquad \Pi_{p,0}(T)=M .
\]
若 \(T\) 是整张量且 \(f(T)\in\mathbb Z_p^\times\)，则对一切 \(\lambda\ge0\)，\(\Pi_{p,\lambda}(T)=M\)（没有局部损失）。

*证明.* \(f(gT)=\chi(g)f(T)\ne0\)，\(v_p(f(gT))=v_p(f(T))\)。记 \(X=gT\)，按 \(X\) 的元素展开 \(f(X)=\sum_ec_e(g)X^e\)。（第四周审核修订）系数 \(c_e(g)\) 一般取在 \(\mathbb Z_p\) 中，例如把 \(g\) 的元素吸收进系数、改按 \(T\) 的元素展开时就是这样；论证只用到 \(v_p(c_e(g))\ge0\)。在这里按 \(X\) 的元素展开，\(c_e(g)=c_e\) 就是 \(f\) 本身的整数系数，自然满足这一点。由超度量不等式，非零项中至少有一项满足 \(v_p(X^e)\le v_p(c_e(g))+v_p(X^e)\le v_p(f(X))\)，且 \(X^e\ne0\)。令 \(\pi=\frac1d\sum_xe_x\delta_x\)：\(e_x>0\) 蕴含 \((gT)_x\ne0\)，所以 \(\pi\) 支撑在 \(\operatorname{supp}(gT)\) 上；由引理 1.1，每条边缘都是 \(1/n_k\)；能量 \(\frac1d\sum_xe_xv_p((gT)_x)=v_p((gT)^e)/d\le v_p(f(T))/d\)。代入 \(F_\lambda\)：\(F_\lambda(gT)\ge M-\lambda\ln p\,v_p(f(T))/d\)。\(\lambda=0\) 时下界是 \(M\)，上界 \(M\) 来自命题 1.2(d)。单位情形：\(f(T)\) 是单位，则某个单项式是单位，\(T\) 有单位元素，\(\min v_p=0\)，命题 1.2(d) 给出上界 \(M\)。∎

这把第二周的推论 2.6（可逆方展平）推广了：可逆方展平的行列式就是一个整系数半不变式（\(d=N\)，单位值）。

### 1.3 两个具体半不变式

**命题 1.3（2×2×2 超行列式）.** 把 \(T\) 沿第 3 条腿切成 \(A=T_{\cdot\cdot0}\)、\(B=T_{\cdot\cdot1}\)，令 \(\beta(A,B)=a_{00}b_{11}+b_{00}a_{11}-a_{01}b_{10}-b_{01}a_{10}\)（\(\det(A+B)=\det A+\beta(A,B)+\det B\)）。定义
\[
\mathrm{Det}(T)=\beta(A,B)^2-4\det A\det B,
\]
即二元二次型 \(\det(xA+yB)\) 的判别式。则 \(\mathrm{Det}\) 是 4 次整系数半不变式，\(\chi(g)=(\det g_1\det g_2\det g_3)^2\)，系数的最大公因数为 1，且与 Cayley 超行列式公式相同。

*证明.* \(g_1,g_2\) 把 \(xA+yB\) 变为 \(g_1(xA+yB)g_2^{\mathsf T}\)，二次型乘以 \(\det g_1\det g_2\)，判别式（系数的二次式）乘以 \((\det g_1\det g_2)^2\)。\(g_3\) 对 \((A,B)\) 作线性替换，二次型的变量作 \(g_3^{\mathsf T}\) 替换，判别式乘以 \(\det(g_3)^2\)。展开与 Cayley 公式一致、12 个单项式全部平衡、系数最大公因数为 1：脚本 (P) 精确验证（多项式展开）。∎

**命题 1.4（2×2×3 的六次半不变式）.** 把 \(T\) 沿第 3 条腿切成 \(T_0,T_1,T_2\)（\(2\times2\)），\(q(z)=\det(\sum_cz_cT_c)\) 是三元二次型，Hesse 矩阵 \(H_{cc}=2\det T_c\)，\(H_{cd}=\beta(T_c,T_d)\)（\(c\ne d\)）。则 \(\det H\) 是偶数系数多项式，
\[
f_6(T)=\tfrac12\det H
\]
是 6 次整系数半不变式，\(\chi(g)=(\det g_1\det g_2)^3(\det g_3)^2\)。

*证明.* 偶性：按置换展开 \(\det H\)，含对角元的项都是偶数；不含对角元的只有两个 3-循环，二者相等（\(H\) 对称），和为 \(2H_{01}H_{12}H_{02}\)。半不变性：\(g_1,g_2\) 使 \(q\) 乘以 \(\det g_1\det g_2\)，\(H\) 同乘，\(\det H\) 乘以 \((\det g_1\det g_2)^3\)；\(g_3\) 把切片换成 \(T'_c=\sum_e(g_3)_{ce}T_e\)，故 \(q_{g_3T}(z)=q_T(g_3^{\mathsf T}z)\)，\(H\mapsto g_3Hg_3^{\mathsf T}\)，\(\det H\) 乘以 \(\det(g_3)^2\)。脚本 (P)、(H)：66 个单项式全部平衡，内容恰为 2；300 组随机整数 \(g\) 精确验证半不变性。∎

**引理 1.5（范数界）.** 对实 2×2×2 张量，\(|\mathrm{Det}(T)|\le\|T\|_F^4/4\)，GHZ 处取等号。

*证明.* 在 \(2\times2\) 矩阵空间（Frobenius 内积）上令 \(J\begin{pmatrix}m_{00}&m_{01}\\m_{10}&m_{11}\end{pmatrix}=\begin{pmatrix}m_{11}&-m_{10}\\-m_{01}&m_{00}\end{pmatrix}\)。\(J\) 是带符号的置换，正交、对称、\(J^2=I\)，且 \(\beta(A,B)=\langle A,JB\rangle\)，\(\langle A,JA\rangle=2\det A\)。所以 \(\mathrm{Det}=\langle A,JB\rangle^2-\langle A,JA\rangle\langle B,JB\rangle\)。按 \(J\) 的 \(\pm1\) 特征空间正交分解 \(A=P+Q\)、\(B=R+S\)，记 \(p=|P|,q=|Q|,r=|R|,s'=|S|\)，则 \(\|T\|_F^2=p^2+q^2+r^2+s'^2\)，
\[
\mathrm{Det}=(\langle P,R\rangle-\langle Q,S\rangle)^2-(p^2-q^2)(r^2-s'^2).
\]
上界：\(\mathrm{Det}\le(pr+qs')^2-(p^2-q^2)(r^2-s'^2)=(ps'+qr)^2\le(p^2+q^2)(r^2+s'^2)\le\|T\|_F^4/4\)。下界：\(\mathrm{Det}\ge-(p^2-q^2)(r^2-s'^2)\ge-(p^2+q^2)(r^2+s'^2)\ge-\|T\|_F^4/4\)。GHZ：\(\mathrm{Det}=1\)，\(\|T\|_F^2=2\)。∎

脚本 (A) 在 2000 个随机整数张量上精确检验 \(16\,\mathrm{Det}^2\le\|T\|_F^8\)。（第二周以前的脚本只断言了较弱的常数 \(1/2\)。）

---

## 2. 一阶公式

**定义 2.1.** 对整张量 \(X\)，若 \(\operatorname{supp}X\) 上有均匀边缘分布，令
\[
m_p(X)=\min\Bigl\{\sum_x\pi_xv_p(X_x):\ \pi\in\Delta(\operatorname{supp}X),\ \text{每条边缘均匀}\Bigr\}.
\]
（线性规划，在顶点处取到。）在引理 1.2 的条件下令 \(\kappa_p(T)=\sup_{g\in G}m_p(gT)\)。

**定理 2.1（一阶公式）.** 设三个 \(\theta_k>0\)，\(T\) 是整张量，\(f\) 是 \(d\) 次整系数半不变式，\(f(T)\ne0\)。则 \(\kappa_p(T)\) 可以取到，\(0\le\kappa_p(T)\le v_p(f(T))/d\)，且当 \(\lambda\downarrow0\) 时
\[
\Pi_{p,\lambda}(T)=M-\lambda\ln p\cdot\kappa_p(T)+o(\lambda).
\]

*证明.* *取到.* 由引理 1.2，每个 \(m_p(gT)\) 有定义且 \(\le v_p(f(T))/d\)。支撑 \(S\subseteq N\) 只有有限种，每个多面体 \(P(S)=\{\pi\in\Delta(S):\text{边缘均匀}\}\) 只有有限个有理顶点；取所有顶点的公分母 \(D\)。\(m_p(gT)\) 是某个顶点上的整数加权和，属于 \(\frac1D\mathbb Z_{\ge0}\cap[0,v_p(f(T))/d]\)，这是有限集，故上确界取到，记 \(g^*\)。

*统一下界（第四周审核修订，单列）.* 对**每个** \(g\in G\)：由引理 1.2（\(f(gT)\ne0\)），\(\operatorname{supp}(gT)\) 上的均匀边缘分布集合 \(P(\operatorname{supp}gT)\) 非空。它是有限维空间中的非空紧多面体，\(\pi\mapsto\sum_x\pi_xv_p((gT)_x)\) 是其上的线性函数，所以最小值 \(m_p(gT)\) 由某个 \(\pi_g\in P(\operatorname{supp}gT)\) 取到。\(\pi_g\) 的三条边缘都均匀，熵项恰为 \(M\)，于是对一切 \(\lambda\ge0\)：
\[
F_\lambda(gT)\ \ge\ M-\lambda\ln p\,m_p(gT)\ \ge\ M-\lambda\ln p\,\kappa_p(T).
\]
对 \(g\) 取下确界，得到对一切 \(\lambda\ge0\)（不只是渐近）成立的
\[
\boxed{\ \Pi_{p,\lambda}(T)\ \ge\ M-\lambda\ln p\,\kappa_p(T).\ }
\]

*上界.* 记 \(X=g^*T\)，\(A(\pi)=s\sum\theta_kH(\pi_k)\)，\(E(\pi)=\sum\pi_xv_p(X_x)\)，\(\Delta=\Delta(\operatorname{supp}X)\)。因三个 \(\theta_k>0\)，\(A(\pi)\le M\)，等号当且仅当三条边缘都均匀，所以 \(\arg\max A=P(\operatorname{supp}X)\)，\(\min_{\arg\max A}E=m_p(X)=\kappa_p(T)=:\kappa\)。取 \(F_\lambda(X)\) 的最优 \(\pi_\lambda\)。由下界 \(A(\pi_\lambda)-\lambda\ln p\,E(\pi_\lambda)\ge M-\lambda\ln p\,\kappa\)，得 \(A(\pi_\lambda)\to M\)，所以 \(\pi_\lambda\) 的极限点都在 \(\arg\max A\) 中；\(E\) 在 \(\Delta\) 上连续（支撑上赋值有限），故 \(\liminf_{\lambda\to0}E(\pi_\lambda)\ge\kappa\)。于是
\[
\frac{F_\lambda(X)-M}{\lambda}+\kappa\ln p=\frac{A(\pi_\lambda)-M}{\lambda}+\ln p\,(\kappa-E(\pi_\lambda))\le\ln p\,(\kappa-E(\pi_\lambda)),
\]
上极限 \(\le0\)。结合下界，\(F_\lambda(X)=M-\lambda\ln p\,\kappa+o(\lambda)\)，而 \(\Pi_{p,\lambda}(T)\le F_\lambda(X)\)。

*合并.* 统一下界与上界给出 \(M-\lambda\ln p\,\kappa\le\Pi_{p,\lambda}(T)\le M-\lambda\ln p\,\kappa+o(\lambda)\)。∎

**推论 2.2（单位基钉住）.** 若 \(m_p(T)=v_p(f(T))/d\)，则 \(\kappa_p(T)=v_p(f(T))/d\)：一阶斜率由 \(g=\mathrm{id}\) 处的线性规划精确确定。

**推论 2.3（筛选条件）.** 在定理 2.1 的条件下，若 \(\kappa_p(T)>0\)，则 \(\rho^\theta_{\mathbb F_p}(\bar T)<\Pi_{p,0}(T)/s\)。

*证明.* 小 \(\lambda>0\) 时 \(\Pi_{p,\lambda}(T)<M=\Pi_{p,0}(T)\)；由 K4 夹逼（`Week02/LocalFunctional.md` 命题 4.4），\(s\rho^\theta_{\mathbb F_p}(\bar T)\le\Pi_{p,\lambda}(T)\)。∎

所以审核给的筛选条件 \(\rho^\theta_{\mathbb F_p}(\bar T)<\Pi_{p,0}(T)/s\) 可以用一个线性规划来验证，不必计算 \(\rho^\theta_{\mathbb F_p}\)：只需 \(m_p(gT)>0\) 对某个 \(g\) 成立。

**注.** \(\theta_k=0\) 的情形（共线放置）定理不适用：\(\arg\max A\) 只要求两条边缘均匀，集合更大，斜率可能为 0（§3.2 的例子正是如此）。

---

## 3. 2×2×2：\(T_p=p\,e_{000}+e_{011}+e_{101}+e_{110}\)

### 3.1 基本数据

- \(\mathrm{Det}(T_p)=4p\)（Cayley 公式中只有 \(4a_{000}a_{011}a_{101}a_{110}\) 一项非零）。所以 \(v_p(\mathrm{Det})=1\)（\(p\) 奇）或 \(3\)（\(p=2\)）；对奇素数 \(\ell\ne p\)，\(\mathrm{Det}\) 是 \(\ell\)-进单位，由引理 1.2 在 \(\ell\) 处没有局部损失。
- 模 \(p\) 约化 \(\bar T_p=e_{011}+e_{101}+e_{110}=:W'\)，即 W 张量（每条腿交换 \(0\leftrightarrow1\)，交换矩阵在 \(\mathrm{GL}_2(\mathbb Z_p)\) 中）。**支撑变化**：\(\operatorname{supp}T_p\) 有 4 个点，\(\operatorname{supp}\bar T_p\) 丢掉 \(000\)，剩 3 个点。
- 脚本 (C)：系数 \(\{0,1,p,p^2\}\) 的全部 2×2×2 张量中，\(p=3\) 时 \(v_3(\mathrm{Det})=1\) 的有 1172 个，全部是 W 型。\(p=2\) 时 \(v_2(\mathrm{Det})\ne1\) 对一切整张量成立：\(\mathrm{Det}=\beta^2-4\det A\det B\equiv\beta^2\pmod 4\)，\(\beta\) 奇则 \(\mathrm{Det}\) 奇，\(\beta\) 偶则 \(4\mid\mathrm{Det}\)。
- **支撑最小性**（第四周审核修订：限定范围）. 在 2×2×2 整张量中，Cayley 超行列式赋值为 1（\(v_p(\mathrm{Det}(T))=1\)）的张量至少有 4 个支撑点；\(T_p\) 在这一类中达到最小值。这不是对一切维数、一切张量的绝对最小性断言。由引理 1.1，\(\mathrm{Det}\) 的单项式是平衡的 4 元多重集；支撑 \(\le3\) 个点时，唯一可能非零的单项式是一对对径点（\(x\) 与其补 \(\bar x\)）的平方 \(T_x^2T_{\bar x}^2\)，而 3 个点至多含一对对径点。所以 \(\mathrm{Det}=\pm\)（系数）\(\cdot(T_xT_{\bar x})^2\)，其中 Cayley 公式里平方项的系数是 1，故 \(\mathrm{Det}=(T_xT_{\bar x})^2\) 或 0，\(v_p\) 为偶数或 \(\infty\)。\(T_p\) 有 4 个点，达到下限。

### 3.2 筛选条件：当且仅当三个 \(\theta_k>0\)

**命题 3.1.** (a) 三个 \(\theta_k>0\) 时，\(\rho^\theta_{\mathbb F_p}(\bar T_p)=\rho^\theta_{\mathbb F_p}(W')<\ln2=\Pi_{p,0}(T_p)/s\)，即筛选条件成立。(b) 若某个 \(\theta_k=0\)（\(x_k\) 在另两点连线段上），则 \(\rho^\theta_{\mathbb F_p}(W')=\ln2\)，从而对一切 \(\lambda\)、\(p\)：\(\Pi_{p,\lambda}(T_p)=s\ln2\)，候选看不到任何 \(p\)-进内容。

*证明.* (a) \(\rho^\theta\le\) 单位基处的值 \(w(\theta):=\max_{\pi\in\Delta(\operatorname{supp}W')}\sum\theta_kH(\pi_k)\)。\(W'\) 的支撑上，第 \(k\) 条边缘是 \((\pi_{x^{(k)}},1-\pi_{x^{(k)}})\)，\(x^{(k)}\) 是第 \(k\) 个坐标为 0 的那个点。三条边缘同时均匀需要三个 \(\pi_x=1/2\)，总和 \(3/2\ne1\)，不可能（脚本 (W) 精确确认）。最大值在紧集上取到，且至少一条边缘不均匀，该边缘熵 \(<\ln2\)，它的 \(\theta_k>0\)，故 \(w(\theta)<\ln2\)。
(b) 设 \(\theta_3=0\)，\(\theta_1+\theta_2=1\)。对任意 \(\bar g\in\prod\mathrm{GL}_2(\mathbb F_p)\)，令 \(X=\bar gW'\)，\(N(z)=\sum_cz_cX_{\cdot\cdot c}\)。对 \(W'\)，\(N_{W'}(z)=\begin{pmatrix}0&z_1\\z_1&z_0\end{pmatrix}\)，\(\det=-z_1^2\ne0\)；\(N(z)=\bar g_1N_{W'}(\bar g_3^{\mathsf T}z)\bar g_2^{\mathsf T}\)，行列式仍是非零多项式。按置换展开，某个置换 \(\sigma\) 使 \(N_{a\sigma(a)}(z)\ne0\)（\(a=0,1\)），即存在 \(c_a\) 使 \((a,\sigma(a),c_a)\in\operatorname{supp}X\)。这两点上的均匀分布使腿 1、2 的边缘均匀，熵项 \(=\ln2\)。故 \(\rho^\theta_{\mathbb F_p}(W')=\ln2\)；由引理 2.1（第二周），\(\Pi_{p,\lambda}(T_p)\ge s\ln2\)；上界 \(s\ln2\) 由命题 1.2(d)。\(W'\) 对三条腿对称，其他 \(\theta_k=0\) 同理。∎

脚本 (W)：\(\mathbb F_2\) 上全部 216 个 \(\bar g\)、\(\mathbb F_3\) 上随机 1500 个 \(\bar g\)，任两条腿的均匀边缘分布都存在（精确）。

### 3.3 一阶：\(\lambda\) 的精确影响

**命题 3.2.** \(m_p(T_p)=1/4\)，唯一的均匀边缘分布是 \(\operatorname{supp}T_p\) 上的均匀分布。

*证明.* 设四点 \(000,011,101,110\) 的质量为 \(a,b,c,d\)。腿 1、2、3 取值 0 的质量分别是 \(a+b\)、\(a+c\)、\(a+d\)，都须为 \(1/2\)；相加得 \(3a+(b+c+d)=3/2\)，又 \(a+b+c+d=1\)，故 \(a=1/4\)，\(b=c=d=1/4\)。能量 \(=a\cdot1=1/4\)。∎

**推论 3.3.** 设三个 \(\theta_k>0\)。
- \(p\) 奇：\(m_p(T_p)=1/4=v_p(\mathrm{Det})/4\)，由推论 2.2，\(\kappa_p(T_p)=1/4\)，
\[
\Pi_{p,\lambda}(T_p)=s\ln2-\frac{\lambda}{4}\ln p+o(\lambda).
\]
- \(p=2\)：\(\kappa_2(T_2)\in[1/4,3/4]\)。脚本 (M) 在 40 个随机 \(g\) 上得到的 \(m_2(gT_2)\) 都不超过 \(1/4\)，但精确值未证。

这就是审核要找的对象：**模 \(p\) 真正退化（约化为 W）、夹逼非平凡，且赋值项对候选值有精确的一阶影响**。由推论 2.3，筛选条件也由此直接得到。

### 3.4 全部 \(\lambda\)：界与阈值

**命题 3.4.** 设三个 \(\theta_k>0\)，\(p\) 奇，\(\mu=\lambda\ln p\)。
(a) 对一切 \(\lambda\ge0\)，
\[
\max\Bigl(s\ln2-\frac\mu4,\ s\rho^\theta_{\mathbb F_p}(W')\Bigr)\ \le\ \Pi_{p,\lambda}(T_p)\ \le\ F_\lambda(T_p).
\]
(b) \(F_\lambda(T_p)\) 只依赖 \(\mu\)，关于 \(\mu\) 凸且不增；存在有限的 \(\mu_0(\theta)\)，使 \(\mu\ge\mu_0\) 时 \(F_\lambda(T_p)=s\,w(\theta)\)，\(\mu<\mu_0\) 时 \(F_\lambda(T_p)>s\,w(\theta)\)。
(c) 正三角形（\(\theta_k=1/3\)，边长 1，\(s=3/2\)）：\(w=H(1/3,2/3)=\ln3-\frac23\ln2\)，\(s\,w=\frac32\ln3-\ln2\approx0.954771\)，\(\mu_0=\ln2\)，即 \(\lambda_0=\ln2/\ln p\)。

*证明.* (a) 引理 1.2（\(f=\mathrm{Det}\)，\(d=4\)）与引理 2.1（第二周）；上界取 \(g=\mathrm{id}\)。(b) 单位基下只有 \(000\) 处赋值为 1，其余为 0，故 \(F\) 只依赖 \(\mu\)；凸、不增是线性函数取最大的结果。不放质量在 \(000\) 上得 \(F\ge s\,w\)。三个 \(\theta_k>0\) 时，\(W'\) 上的最优分布 \(\pi^*\) 的各点质量都为正（熵在边界的导数无穷）。KKT：\(\pi^*\)（\(000\) 处为 0）是 \(F_\lambda(T_p)\) 的最优解，当且仅当 \(000\) 处的偏导数 \(s\sum_k\theta_k(-\ln\pi^*_k(0)-1)-\mu\) 不超过 \(W'\) 支撑点上的公共偏导数值。左边有限、随 \(\mu\) 线性下降，所以阈值 \(\mu_0\) 有限。(c) 对称性与凹性给出 \(\pi^*\) 均匀（各 \(1/3\)），每条边缘为 \((1/3,2/3)\)。\(W'\) 点处偏导数 \(=s[\frac13\ln3+\frac23\ln\frac32]-s\)，\(000\) 处 \(=s\ln3-s-\mu\)。阈值条件 \(\mu\ge s(\frac23\ln3-\frac23\ln\frac32)=s\cdot\frac23\ln2=\ln2\)。∎

**条件结论.** 若 \(\rho^\theta_{\mathbb F_p}(W')=w(\theta)\)（W 在标准基下支撑是自由的、斜的；这是 Strassen 斜张量定理的推论，经典，本项目未复核），则 \(\mu\ge\mu_0\) 时 \(\Pi_{p,\lambda}(T_p)=s\,w(\theta)\)。这时候选在 \(\lambda\) 上从 \(s\ln2\) 下降到 \(s\rho^\theta(W)\)，两端分别是 GHZ 型与 W 型的经典值。**\(0<\mu<\mu_0\) 的中间段只有上下界，精确值未知。**

**数值（脚本 (D)，浮点，Frank–Wolfe 间隙 \(<10^{-6}\)；正三角形）**

| \(\mu=\lambda\ln p\) | Det 下界 \(s\ln2-\mu/4\) | \(F_\lambda(T_p)\)（上界） |
|---|---|---|
| 0 | 1.039721 | 1.039721 |
| 0.2747（\(p=3,\lambda=0.25\)） | 0.971058 | 0.985157 |
| 0.4024（\(p=5,\lambda=0.25\)） | 0.939131 | 0.969283 |
| 0.5493（\(p=3,\lambda=0.5\)） | 0.902394 | 0.958273 |
| \(\ge\ln2\) | — | 0.954771 \(=s\,w\) |

- 不同 \(p\) 的上界、下界都只是 \(\mu\) 的函数（\(p=3,5,7\) 在 \(\lambda=0.8\lambda_0\) 处的上界都是 0.958022）。\(\Pi\) 本身可能通过 \(\min_g\) 另外依赖 \(p\)；随机 \(g\) 搜索（每个 \(p\) 30 个）没有找到比 \(g=\mathrm{id}\) 更小的值。
- \(p=2\)：同样的上界曲线（\(\lambda_0=1\)），但 Det 下界的斜率是 \(-3\mu/4\)，一阶没有钉住。
- 阈值：脚本 (T) 在 \(p=3,5,7\) 上确认 \(1.02\lambda_0\) 处上界 \(=s\,w\)、\(0.8\lambda_0\) 处 \(>s\,w\)（浮点断言）。

---

## 4. 2×2×3：\(S_p=e_{000}+e_{111}+p\,e_{012}+e_{102}\)

**命题 4.1.** 对一切素数 \(p\)：\(f_6(S_p)=p\)；\(\operatorname{supp}S_p\) 上唯一的均匀边缘分布是 \((\pi_{000},\pi_{111},\pi_{012},\pi_{102})=(\frac13,\frac13,\frac16,\frac16)\)，\(m_p(S_p)=1/6=v_p(f_6)/6\)。因此三个 \(\theta_k>0\) 时 \(\kappa_p(S_p)=1/6\)，
\[
\Pi_{p,\lambda}(S_p)=s\bigl(\theta_1\ln2+\theta_2\ln2+\theta_3\ln3\bigr)-\frac{\lambda}{6}\ln p+o(\lambda),
\]
且筛选条件 \(\rho^\theta_{\mathbb F_p}(\bar S_p)<\Pi_{p,0}(S_p)/s\) 成立。

*证明.* 切片：\(T_0=E_{00}\)，\(T_1=E_{11}\)，\(T_2=pE_{01}+E_{10}\)。\(\det T_0=\det T_1=0\)，\(\det T_2=-p\)，\(\beta(T_0,T_1)=1\)，\(\beta(T_0,T_2)=\beta(T_1,T_2)=0\)。\(H=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-2p\end{pmatrix}\)，\(\det H=2p\)，\(f_6=p\)。分布：腿 3 的三个取值分别只出现在 \(\{000\}\)、\(\{111\}\)、\(\{012,102\}\)，故 \(\pi_{000}=\pi_{111}=1/3\)，\(\pi_{012}+\pi_{102}=1/3\)；腿 1 取 0 的点是 \(000,012\)，\(\frac13+\pi_{012}=\frac12\)，得 \(\pi_{012}=\pi_{102}=1/6\)。能量 \(=\pi_{012}\cdot1=1/6\)。其余由推论 2.2、2.3 得到。\(p=2\) 也成立，因为 \(f_6\) 已除去内容 2。∎

- 模 \(p\) 支撑：\(\{000,111,012,102\}\to\{000,111,102\}\)。\(p=1\) 的形式对象 \(S_1\) 是一般位置的 2×2×3 张量（\(f_6=1\)，单位，无损失）。
- 脚本 (H)：随机系数 \(\{0,1,p,p^2\}\)（\(p=3,5\)）中 \(v_p(f_6)=1\) 的样本里，支撑 \(\le7\) 的 24 个有 20 个在单位基处一阶钉住（\(m_p=1/6\)）；其余 4 个 \(m_p(T)=0\)，此时 \(\kappa_p\in[0,1/6]\)，未定。

---

## 5. O2（K3 一般下界）

**结论：仍开放。没有证明，也没有找到反例。**

1. **条件特例.** 若 \(\Pi_{p,\lambda}(T)=s\rho^\theta_{\mathbb F_p}(\bar T)\) 且 \(\Pi_{p,\lambda}(U)=s\rho^\theta_{\mathbb F_p}(\bar U)\)（两者都在夹逼的下端），则 O2 对 \((T,U)\) 成立，前提是承认 Strassen 上支撑泛函的直和可加性 \(2^{\rho(A\oplus B)}=2^{\rho(A)}+2^{\rho(B)}\)（经典，转述见 arXiv:1709.07851 定理 2.4，本项目未复核）。证明：\(\Pi(T\oplus U)\ge s\rho(\bar T\oplus\bar U)=\operatorname{soft}_s(s\rho(\bar T),s\rho(\bar U))=\operatorname{soft}_s(\Pi(T),\Pi(U))\)。这覆盖 GHZ 型（\(\mathrm{Det}\) 为单位）的张量，但**不覆盖** \(T_p\)：小 \(\lambda\) 时 \(\Pi(T_p)>s\rho(W)\)。
2. **无条件的已知等号**（第二周命题 3.3）：对角型、两点矩阵。
3. **为何本周的工具不够.** 设三个 \(\theta_k>0\)，\(T\)、\(U\) 的维数分别为 \((n_k)\)、\((m_k)\)。若 \(T\oplus U\) 上有非零的整系数半不变式，则由引理 1.2，\(\Pi_{p,0}(T\oplus U)=s\sum\theta_k\ln(n_k+m_k)\)。但 K3 上界（第二周命题 3.2）与维数上界给出 \(\Pi_{p,0}(T\oplus U)\le s\ln(\prod n_k^{\theta_k}+\prod m_k^{\theta_k})\)，而 Hölder 不等式给出 \(\prod(n_k+m_k)^{\theta_k}\ge\prod n_k^{\theta_k}+\prod m_k^{\theta_k}\)，等号当且仅当 \((n_k)\propto(m_k)\)。所以**维数不成比例时，\(T\oplus U\) 上的一切整系数半不变式都为零**，引理 1.2 不能用。维数成比例时（如 \(T_p\oplus T_p\)，4×4×4），引理 1.2 原则上可用，需要 4×4×4 的半不变式及其在 \(T_p\oplus T_p\) 上的赋值，本周没有做。一般情形下，混合两块的 \(g\) 需要一个随 \(g\) 变化的证书，本周没有构造出来。
4. **数值搜索**（脚本 (E)，浮点）：\(T_p\oplus T_p\)、\(T_p\oplus\mathrm{GHZ}\)、\(T_p\oplus1\)，\(p=3,5\)，\(\lambda=0.5,2\)，共 120 个混合块的 \(g\)。以已证下界的 \(\operatorname{soft}_s\) 为目标，最坏余量为 \(-6.7\times10^{-2}\)（负数表示没有违反）。这只说明没找到反例。
5. **最小反例的搜索范围**：本周只搜索了 2×2×2 块的直和；更小的结构（标量与 2×2×2 的直和）也包含在内，没有发现违反。

---

## 6. 对照：GHZ、W、cw₂（先判饱和，不重做数值优化）

| 张量 | 维数饱和？ | 结论 |
|---|---|---|
| GHZ \(=e_{000}+e_{111}\) | **是**（对角线长 2 = 每条腿维数） | \(\mathrm{Det}=1\)；对一切 \(\lambda,p\)，\(\Pi=s\ln2\)（定理 2.4 或引理 1.2）。已钉住，不计算 |
| W（\(=\)cw₁） | **否**（三个 \(\theta_k>0\) 时 \(\rho^\theta<\ln2\)，命题 3.1(a)） | 所有元素是单位：\(s\rho^\theta_{\mathbb F_p}(W)\le\Pi_{p,\lambda}(W)\le s\,w(\theta)\)，两端都与 \(\lambda,p\) 无关；闭合依赖 Strassen（条件）。不做数值优化 |
| cw₂ \(=\sum_{i=1,2}(e_{0ii}+e_{i0i}+e_{ii0})\) | 单位基处有均匀边缘分布（各点 \(1/6\)）；对一切 \(\bar g\) 是否仍有，**未证** | 脚本 (W)：\(\mathbb F_2\)、\(\mathbb F_3\) 各 300 个随机 \(\bar g\) 全部有均匀边缘分布（精确）。若饱和，则对一切 \(\lambda,p\)，\(\Pi=s\ln3\) |

结论：三个对照张量要么已被 K4 钉住（GHZ），要么只差一个经典定理（W），要么只差饱和性（cw₂）。在这三种情况下候选都**不显示任何 \(p\)-进内容**。这证实了第二周的判断：\(p\)-进内容只在模 \(p\) 退化的张量上出现。

---

## 7. K5（探索，不是乘积公式）

**命题 7.1.** 设 \(T\) 是整数系数张量，\(f\) 是 \(d\) 次整系数半不变式，\(f(T)\ne0\)。对每个素数 \(p\)，令局部损失 \(\ell_p(T)=M-\Pi_{p,\lambda}(T)\)。则
\[
0\le\ell_p(T)\le\lambda\ln p\cdot\frac{v_p(f(T))}{d},\qquad p\nmid f(T)\Rightarrow\ell_p(T)=0,\qquad \sum_p\ell_p(T)\le\frac{\lambda}{d}\ln|f(T)|.
\]
2×2×2 时（\(f=\mathrm{Det}\)，引理 1.5）：\(\sum_p\ell_p(T)\le\lambda\bigl(\ln\|T\|_F-\tfrac12\ln2\bigr)\)。

*证明.* 非负：整张量 \(\min v_p\ge0\)，命题 1.2(d)。上界：引理 1.2。求和：\(\sum_pv_p(f(T))\ln p=\ln|f(T)|\)（非零整数）。2×2×2：\(\ln|\mathrm{Det}|\le4\ln\|T\|_F-\ln4\)。∎

- 例：\(\sum_q\ell_q(T_p)\le\frac\lambda4\ln(4p)\)，损失只可能出现在 \(q=p\) 与 \(q=2\)。一阶上，\(q=p\)（奇）处的损失恰为 \(\frac\lambda4\ln p\)，达到 \(\mathrm{Det}\) 中 \(p\) 部分的上界；\(q=2\) 处未定。
- **这只是一个上界**：局部损失的总和被一个阿基米德量（\(\ln|f(T)|\)，进而 \(\ln\|T\|_F\)）控制。这是「局部 \(\le\) 全局」型的不等式，与 ANTP-RH 的 `ATNP/Tensor/LocalGlobalGain.lean :: prod_pow_le_natAbs_of_minorDvd`（L2）形状相同，**不是乘积公式**，也没有反向不等式。它与外部 `ProductFormulaAt`（外部声称，本项目未复核）的关系没有研究，不能凭形状比较。

---

## 8. 新与旧（按 N5 预分类，待审核）

| 结果 | 预分类 |
|---|---|
| 引理 1.1（平衡） | 经典（不变式的权为零） |
| 引理 1.2 在 \(\lambda=0\) | 预计经典：半稳定 \(\Rightarrow\) 均匀边缘（矩映射多面体含均匀点）的组合版本 |
| 引理 1.2 的赋值版本、定理 2.1、\(\kappa_p\) | 本次未检索到；形状接近算术 GIT 中半稳定点的局部高度（检索线索：Burnol 1992、Bost 1994、Zhang 1994，**内容未核对**）。N5 待查 |
| 命题 1.3、1.4 | 经典（Cayley 超行列式；三元二次型判别式） |
| 引理 1.5 | 常数 \(1/4\) 的证明是本项目写的，结论可能经典 |
| 命题 3.1–3.4、4.1 | 具体计算；条件部分依赖 Strassen |
| 命题 7.1 | 直接推论；形状是经典的局部—全局不等式 |

**没有一项申请 A1。** 候选仍是「上界型泛函候选」，不称谱点、局部价格或 ATG 接口。

### 8.1 本项目独立证明与依赖经典定理的结论（第四周审核修订）

| 本项目独立证明（L0，手写，待审核升级） | 依赖经典定理、本项目未复核（**不计入本项目独立成果**） |
|---|---|
| 引理 1.1、1.2、1.5；命题 1.3、1.4 | W 的大 \(\lambda\) 闭合 \(\Pi_{p,\lambda}(T_p)=s\,w(\theta)\)（\(\mu\ge\mu_0\)）：依赖 Strassen 斜张量定理 |
| 定理 2.1（含统一下界）、推论 2.2、2.3 | W 对照的值 \(\Pi_{p,\lambda}(W)=s\,w(\theta)\)：同上 |
| 命题 3.1（筛选当且仅当不共线）、3.2、推论 3.3（\(p\) 奇） | O2 条件特例（§5 第 1 条）：依赖 Strassen 直和可加性 |
| 命题 3.4 的 (a)(b)(c)（上下界、阈值） | |
| 命题 4.1（\(S_p\)） | |
| §5 第 3 条（维数不成比例时直和上半不变式全为零） | |
| 命题 7.1（K5 上界） | |

## 9. 脚本记录

`python3 scripts/degenerate_check.py`（本机 Python 3.8.2，约 130 秒）。输出分两段：EXACT（精确断言 10681 条，0 失败）与 FLOATING POINT（浮点断言 7 条，0 失败）。

| 部分 | 内容 | 类型 |
|---|---|---|
| (P) | \(\mathrm{Det}\)、\(f_6\) 的多项式展开：单项式平衡、内容、与 Cayley 公式一致 | 精确 |
| (A) | \(\mathrm{Det}\) 半不变性；\(16\mathrm{Det}^2\le\|T\|_F^8\)，GHZ 取等号（2000 例） | 精确 |
| (B) | 引理 1.2 证书，2×2×2（520 组） | 精确 |
| (C) | 系数 \(\{0,1,p,p^2\}\) 的 2×2×2 张量按 \((v_p(\mathrm{Det}),\text{约化类型})\) 计数，\(p=2,3\) 穷举 | 精确 |
| (M) | \(m_p(T_p)=1/4\)，\(p=2,3,5,7\)；随机 \(g\) 下 \(m_p(gT_p)\le v_p(\mathrm{Det})/4\) | 精确（顶点枚举） |
| (H) | \(f_6\) 半不变性（300）、证书（192）、\(v_p(f_6)=1\) 样本 | 精确 |
| (W) | GHZ、W′、cw₂ 的饱和性检查 | 精确 |
| (D) | \(T_p\) 的上下界曲线、随机 \(g\) 搜索、共线放置 | 浮点（报告） |
| (T) | 阈值 \(\lambda_0=\ln2/\ln p\) | 浮点（断言，余量 \(10^{-4}\)） |
| (E) | K3 混合块搜索 | 浮点（断言） |

脚本是检验，不是证明。

## 10. 状态与下一步（待审核决定）

| 项 | 状态 |
|---|---|
| 审核要求的最小张量 | 找到：\(T_p\)（2×2×2）、\(S_p\)（2×2×3）。一阶影响精确，筛选条件成立 |
| \(T_p\) 中间段 \(0<\mu<\mu_0\) | 只有上下界 |
| \(T_p\) 大 \(\lambda\) 端 | 条件于 Strassen |
| \(\kappa_2(T_2)\) | 未定，\([1/4,3/4]\)。（第四周：\(=1/4\)，见 `Week04/Theory.md` 命题 4.1） |
| O1–O5 | 全部开放；O2 有条件特例，无反例。（第四周：O2 一阶情形见 `Week04/Theory.md` 定理 6.2、推论 6.3） |
| cw₂ 饱和性 | 未证 |

本周在此停下，等待审核。第四周按计划是阶段审计；是否先做 O2 或 \(T_p\) 中间段，请审核决定。

**RH 未由本项目证明。**
