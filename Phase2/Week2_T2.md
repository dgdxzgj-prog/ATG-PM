# 第二阶段 第二周：\(T_2\) 的扩张稳定化

| 项目 | 内容 |
|---|---|
| 状态 | **A−，有条件通过；已按审核意见修订，归档**（[`Audit/Phase2_Week2_Review.md`](../Audit/Phase2_Week2_Review.md)）。修订两处：引理 W2.9 之后写明枚举的适用范围（只对七个二次域完整；非分歧扩张的一般结论不依赖枚举）；引理 W2.8 写出强 Hensel 条件 \(v(F(y))>2v(F'(y))=3\)。不重做计算。新颖性未审核，不声称 |
| 范围 | 只研究 \(T_2=2e_{000}+e_{011}+e_{101}+e_{110}\)（\(p=2\)，\(\mathrm{Det}(T_2)=8\)，\(\kappa_2(T_2)=1/4\)，\(\nu_2(T_2)=3/4\)）；**不外推到一般张量**（§8 只作注记） |
| 依赖 | 第零步：引理 S0.4、命题 S0.5、§2.1 (iv)(v)；第一周 A、B 层：定义 W1.1、引理 W1.3、W1.4、W1.5、定理 W1.7。**不依赖第一周 C 层**（Burnol–Maculan 文献对应；C 层继续作为独立文献审计） |
| 脚本 | `scripts/phase2_t2_check.py`（Python 3.8 标准库，不导入其他脚本） |
| 新颖性 | 不声称。所用工具是初等的（Cayley 超行列式恒等式、Hensel 引理、线性规划弱对偶）；未做文献检索，不排除是已知事实 |
| RH | RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。本文与 RH 无关，不给出任何谱或零点的结论 |

---

## 0. 结论一览

记 \(L\) 为 \(\mathbb Q_2\) 的有限扩张，\(e=e_L\)，\(f=f_L\)，\(v=v_L\)，\(v(2)=1\)。定义
\[
\rho(L)=\sup_{y\in\mathcal O_L}v(2-y^2)\ \in[1,\infty]\qquad(y=0\ \text{给出}\ \rho\ge1;\ v(0)=+\infty).
\]

| 编号 | 陈述 | 证据类别 |
|---|---|---|
| 引理 W2.4 | 对一切 \(g\in G(\mathcal O_L)\)：\(\operatorname{trop}_L(gT_2)\le\rho(L)\)，从而 \(m_L(gT_2)\le\rho(L)/4\) | HAND PROOF |
| **定理 W2.5** | \(\kappa_L(T_2)=\min(\rho(L),3)/4\)，对**一切**有限 \(L/\mathbb Q_2\) | HAND PROOF（下界的构造由 (P) 符号核对） |
| 推论 W2.6（W2.1） | \(e_L\) 为奇数 \(\Rightarrow\kappa_L(T_2)=1/4\)。特别地，**一切有限非分歧扩张**都有 \(\kappa_L(T_2)=1/4\)，\(\kappa^{\mathrm{unr}}(T_2)=1/4\) | HAND PROOF |
| 命题 W2.7（W2.2） | \(\kappa_L(T_2)>1/4\iff e_L\) 为偶数 | HAND PROOF |
| 引理 W2.8 | \(\sqrt2\notin L\Rightarrow\rho(L)\le3\)，且上确界取到；\(\kappa_L(T_2)=3/4\iff\) 存在 \(y\in\mathcal O_L\) 使 \(y^2\equiv2\pmod{8\mathcal O_L}\) | HAND PROOF |
| 引理 W2.9 | \(e_L\le2\) 时，\(\min(v(2-y^2),7/2)\) 只依赖 \(y\bmod4\mathcal O_L\) | HAND PROOF |
| 命题 W2.10（W2.3） | \(L=\mathbb Q_2(\sqrt2)\)，\(g=(w,w,w)\)，\(w=\begin{pmatrix}1&\sqrt2\\1&\sqrt2-1\end{pmatrix}\)：\(m_L(gT_2)=3/4\)。故 \(\kappa_{\mathbb Q_2(\sqrt2)}(T_2)=3/4\)，\(\kappa_2^\infty(T_2)=\nu_2(T_2)=3/4\)（**第二层对 \(T_2\) 的独立证明，不依赖 C 层**） | EXACT CERTIFICATE + HAND PROOF |
| 七个二次域 | \(\kappa_L(T_2)\)：\(d=-3\)（非分歧）\(1/4\)；\(d=-1,3\)：\(3/8\)；\(d=-2,6\)：\(5/8\)；\(d=2,-6\)：\(3/4\) | 下界 EXACT CERTIFICATE；上界 HAND PROOF + EXACT EXHAUSTIVE（引理 W2.9） |
| 推论 W2.11（W2.4） | \(\kappa^{(\le1)}(T_2)=\kappa^{\mathrm{unr}}(T_2)=1/4\)；\(\kappa^{(\le E)}(T_2)=3/4\)（\(E\ge2\)）；**使 \(\kappa^{(\le E)}=\kappa_2^\infty\) 的最小 \(E\) 是 2**；\(\kappa^{\mathrm{rad}}(T_2)=3/4\)，由 \(L_2=\mathbb Q_2(\sqrt2)\) 取到；三层：**情形 (c)** | HAND PROOF |

对 \(T_2\) 的三个层次（计划 §3.1）：第一层「是」（有增益）；第二层「是」（\(\kappa_2^\infty=\nu_2=3/4\)，独立证明）；第三层「是」（二次扩张 \(\mathbb Q_2(\sqrt2)\) 达到）。属于计划 §3.1 表中的**情形 (c)**。这些结论**只针对 \(T_2\)**。

---

## 1. 记号与已用结果

- 2×2×2 记号同第零步 §1：\(\bar x=(1,1,1)-x\)；四个对径对 \(\{x_i,\bar x_i\}\)，\(P_i=X_{x_i}X_{\bar x_i}\)；\(E=\{000,011,101,110\}\)，\(O=\{001,010,100,111\}\)，\(X^E=\prod_{x\in E}X_x\)，\(X^O\) 同理；\(S=P_1+P_2+P_3+P_4\)。
- 六个单项式类：四个对径类 \(\{x,x,\bar x,\bar x\}\)（重数计入）与 \(E\)、\(O\)。\(\operatorname{trop}_L(X)=\min_c\sum_{x\in c}v(X_x)\)，取遍元素全非零的类 \(c\)。
- **能量上界（容易的一半）.** 第零步 §2.1 (iv)：对元素全非零的类 \(c\)，归一化分布 \(\pi_c\in P(\operatorname{supp}X)\)，所以 \(m_L(X)\le\frac14\sum_{x\in c}v(X_x)\)，即 \(m_L(X)\le\operatorname{trop}_L(X)/4\)。只用到 \(\pi_c\) 的边缘均匀，与系数域无关。**本文的一切上界只用这一半，不用顶点引理 B4。**
- **能量下界（LP 弱对偶）.** 若实数 \(y^{(k)}_0,y^{(k)}_1\)（\(k=1,2,3\)）满足 \(y^{(k)}_0+y^{(k)}_1=0\)，且对一切 \(x\in\operatorname{supp}X\) 有 \(v(X_x)+\sum_ky^{(k)}_{x_k}\ge c\)，则 \(m_L(X)\ge c\)。*证明.* 对 \(\pi\in P(\operatorname{supp}X)\)（每条腿的边缘为 \((1/2,1/2)\)），\(\sum_x\pi_x\sum_ky^{(k)}_{x_k}=\sum_k\frac12(y^{(k)}_0+y^{(k)}_1)=0\)，故 \(\sum_x\pi_xv(X_x)\ge\sum_x\pi_x\bigl(c-\sum_ky^{(k)}_{x_k}\bigr)=c\)。∎ 也不用顶点引理。
- 引理 S0.4：在 \(\mathbb Z[X_x]\) 中 \(\mathrm{Det}(X)=S^2-4\sum_{i<j}P_iP_j+4(X^E+X^O)\)。多项式恒等式，对任意交换环上的 \(X\) 成立。
- 引理 W1.5 第 1 步：对 \(g\in G(\mathcal O_L)\)，\(\mathrm{Det}(gX)=(\det g_1\det g_2\det g_3)^2\mathrm{Det}(X)\)。
- 定理 W1.7：\(\kappa_2(T_2)\le\kappa_L(T_2)\le\nu_2(T_2)=3/4\)。
- 引理 W1.4：\(\kappa_L\) 用 \(\mathrm{GL}\) 或 \(\mathrm{SL}\) 定义相同。下文构造的 \(w\) 有 \(\det w=-1\)，属于 \(\mathrm{GL}_2(\mathcal O_L)\)，直接适用定义 W1.1。

---

## 2. W2.1：非分歧扩张（三部分，按 V1.2.1 的硬性验收）

**命题 W2.1.** 对任意有限非分歧 \(L/\mathbb Q_2\)（剩余域 \(\mathbb F_{2^f}\)，\(f\ge1\) 任意），\(\kappa_L(T_2)=1/4\)。所以 \(\kappa^{\mathrm{unr}}(T_2)=1/4\)。

**第 1 部分（超行列式赋值）.** 对 \(g\in G(\mathcal O_L)\)，\(\det g_k\in\mathcal O_L^\times\)。由引理 W1.5 第 1 步，\(\mathrm{Det}(gT_2)=\delta^2\cdot8\)，\(\delta=\det g_1\det g_2\det g_3\) 是单位，所以 \(v_L(\mathrm{Det}(gT_2))=v_L(8)=3\)。

**第 2 部分（S0.5 逐行核对）.** 命题 S0.5 的证明用到的事实逐条列出：

| 步骤 | 用到的事实 | 在一般非分歧 \(L\) 中 |
|---|---|---|
| 引理 S0.4 | \(\mathbb Z[X]\) 中的多项式恒等式 | 成立（任意交换环） |
| 「不 \(\le1\)」即「\(\ge2\)」；「\(v(S)\ge1\)」分为 \(=1\) 与 \(\ge2\) | 赋值取整数值 | 成立：\(e_L=1\)，\(v_L(L^\times)=\mathbb Z\) |
| \(v(4P_iP_j)\ge4\) 等 | \(v(2)=1\)、超度量不等式 | 成立 |
| \(v(S^2)=2v(S)\) | 赋值的乘法性 | 成立 |

证明**没有**用到剩余域 \(\mathbb F_2\) 的任何性质（没有用到 \(\mathbb F_2^\times=\{1\}\)，也没有用到单位模 2 只有一类）。所以 S0.5 的结论对任意 \(\mathbb F_{2^f}\) 原样成立：若 \(X\in\mathcal O_L^N\)、\(v_L(\mathrm{Det}\,X)=3\)，则有元素全非零的类 \(c\) 满足 \(\sum_{x\in c}v_L(X_x)\le1\)。引理 W2.4 给出另一条更一般的论证（只要求 \(e_L\) 为奇数）。

**第 3 部分（从赋值条件到能量上界）.** 取 \(X=gT_2\)。由第 1、2 部分，存在元素全非零的类 \(c\) 使 \(\sum_{x\in c}v_L(X_x)\le1\)。由 §1 的「能量上界」，\(\pi_c\in P(\operatorname{supp}X)\)，所以
\[
m_L(gT_2)\le\sum_x\pi_{c,x}v_L(X_x)=\tfrac14\sum_{x\in c}v_L(X_x)\le\tfrac14 .
\]
对 \(g\) 取上确界：\(\kappa_L(T_2)\le1/4\)。**下界**：恒等变换。\(T_2\) 的元素在 \(\mathbb Z_2\) 中，\(v_L|_{\mathbb Q_2}=v_2\)，所以 \(m_L(T_2)=m_2(T_2)=1/4\)（第零步 §2.1 (v)；或引理 W1.3）。∎

**验收对照.** 结论对**一切** \(f\) 成立，由手写证明给出；脚本只对 \(f=2,3\) 做样本核对（EXACT SAMPLE），**不作为证明的一部分**。「超行列式赋值不变」（第 1 部分）本身推不出能量上界；能量上界来自第 2 部分的类 \(c\) 与第 3 部分的 \(\pi_c\)。

---

## 3. 一般障碍与主定理

**引理 W2.4（障碍）.** 设 \(L/\mathbb Q_2\) 有限，\(g\in G(\mathcal O_L)\)，\(X=gT_2\)，\(a=\operatorname{trop}_L(X)\)。则 \(a<\infty\)，且 \(a\le\rho(L)\)。所以 \(m_L(gT_2)\le\rho(L)/4\)。

*证明.* 由 §2 第 1 部分，\(\mathrm{Det}\,X=8\delta^2\ne0\)，\(\delta\in\mathcal O_L^\times\)。若一切 \(P_i\)、\(X^E\)、\(X^O\) 都为 0，则由引理 S0.4，\(\mathrm{Det}\,X=0\)，矛盾；所以某个类的元素全非零，\(a<\infty\)。

若 \(a\le1\)，由 \(\rho(L)\ge1\) 得结论。设 \(a>1\)。每个对径类的赋值和是 \(2v(P_i)\)，故 \(v(P_i)\ge a/2\)（\(P_i=0\) 时为 \(+\infty\)）；同理 \(v(X^E),v(X^O)\ge a\)。于是
\[
v(4P_iP_j)\ge2+a,\qquad v(4X^E),\ v(4X^O)\ge2+a,
\]
由引理 S0.4，\(v(\mathrm{Det}\,X-S^2)\ge2+a>3=v(\mathrm{Det}\,X)\)。所以 \(v(S^2)=3\)，\(v(S)=3/2\)。令 \(y=S/(2\delta)\)：\(v(y)=1/2\)，\(y\in\mathcal O_L\)，且
\[
2-y^2=\frac{8\delta^2-S^2}{4\delta^2}=\frac{\mathrm{Det}\,X-S^2}{4\delta^2},\qquad v(2-y^2)\ge(2+a)-2=a .
\]
故 \(\rho(L)\ge a\)。最后一句由 §1 的「能量上界」。∎

**构造（下界）.** 对 \(y\in\mathcal O_L\) 令
\[
w_y=\begin{pmatrix}1&y\\1&y-1\end{pmatrix},\quad\det w_y=-1,\qquad X=(w_y,w_y,w_y)\,T_2 .
\]
由作用公式 \((gT)_{ijk}=\sum g_{ia}g_{jb}g_{kc}T_{abc}\)，记 \(y_0=y\)、\(y_1=y-1\)，有 \(X_{ijk}=2+y_jy_k+y_iy_k+y_iy_j\)。\(X_x\) 只依赖 \(|x|\)：
\[
X_{000}=3y^2+2,\quad X_{001}=3y^2-2y+2,\quad X_{011}=3y^2-4y+3,\quad X_{111}=3y^2-6y+5,
\]
（其余由置换对称得到），\(\mathrm{Det}\,X=8\)。脚本 (P) 在 \(\mathbb Z[y]\) 中符号核对这些恒等式（EXACT EXHAUSTIVE）。记 \(\eta=2-y^2\)，则
\[
X_{000}=8-3\eta,\qquad X_{001}=8-3\eta-2y .
\]

**定理 W2.5.** 对一切有限扩张 \(L/\mathbb Q_2\)：
\[
\boxed{\ \kappa_L(T_2)=\frac{\min(\rho(L),3)}4\ }
\]
且上确界由某个 \(g\in G(\mathcal O_L)\) 取到（取 \(g=(w_y,w_y,w_y)\)，\(y\) 如下）。

*证明.* *上界.* 引理 W2.4 与定理 W1.7（\(\le\nu_2=3/4\)）。

*下界.* 令 \(t=\min(\rho(L),3)\)。取 \(y\in\mathcal O_L\) 使 \(v(\eta)\ge t\)：若 \(\sqrt2\in L\) 取 \(y=\sqrt2\)（\(\eta=0\)）；否则由引理 W2.8，\(\rho(L)\le3\) 且取到，取达到者。令 \(X=(w_y,w_y,w_y)T_2\)，\(c=t/4\)，每条腿的权为 \((y^{(k)}_0,y^{(k)}_1)=(-c,c)\)。则 \(\sum_ky^{(k)}_{x_k}=c(2|x|-3)\)，弱对偶条件化为
\[
v(X_x)\ge c\,(4-2|x|)\qquad(x\in\operatorname{supp}X).
\]
\(|x|\ge2\) 时右边 \(\le0\)，自动成立。\(|x|=0\)：\(v(X_{000})=v(8-3\eta)\ge\min(3,t)=t=4c\)。\(|x|=1\)：须 \(v(X_{001})\ge t/2\)。\(v(8)=3\ge t/2\)，\(v(3\eta)\ge t\ge t/2\)；\(v(2y)=1+v(y)\)：若 \(t\le2\)，\(1+v(y)\ge1\ge t/2\)；若 \(t>2\)，则 \(v(y^2)=v(2-\eta)=1\)，\(v(y)=1/2\)，\(v(2y)=3/2\ge t/2\)（\(t\le3\)）。由超度量不等式 \(v(X_{001})\ge t/2\)。所以 \(m_L(X)\ge t/4\)。∎

**注.** 下界只用到弱对偶，不用顶点引理；上界只用到 \(\pi_c\)，也不用顶点引理。\(\kappa_L(T_2)\in\frac1{4e_L}\mathbb Z\)，与命题 3.1 一致（\(\rho(L)\in\frac1{e_L}\mathbb Z\cup\{\infty\}\)）。

**推论 W2.6（\(e_L\) 奇数）.** 若 \(e_L\) 为奇数，则 \(\rho(L)=1\)，\(\kappa_L(T_2)=1/4\)。特别地，一切有限非分歧扩张（\(e_L=1\)，\(f\) 任意）、以及 \(\mathbb Q_2(2^{1/3})\)（\(e=3\)）上 \(\kappa_L(T_2)=1/4\)。

*证明.* 若 \(v(2-y^2)>1\)，则 \(v(y^2)=1\)，\(v(y)=1/2\in\frac1{e_L}\mathbb Z\)，迫使 \(e_L\) 为偶数。所以 \(e_L\) 奇数时 \(v(2-y^2)\le1\) 对一切 \(y\)，\(\rho=1\)。∎（这给出 W2.1 的第二个独立证明。）

**命题 W2.7（增益 \(\iff\) \(e_L\) 偶数）.** \(\kappa_L(T_2)>1/4\iff\rho(L)>1\iff e_L\) 为偶数。此时 \(\rho(L)\ge1+1/e_L\)，\(\kappa_L(T_2)\ge\frac14+\frac1{4e_L}\)。

*证明.* 第一个等价由定理 W2.5。\(\Rightarrow\) 由推论 W2.6。\(\Leftarrow\)：设 \(e=e_L\) 为偶数，\(\pi\) 为素元，\(2=\pi^eu\)（\(u\) 单位）。令 \(y_0=\pi^{e/2}\)，\(y_0^2=2u^{-1}\)。剩余域 \(k\) 是特征 2 的有限域，平方映射是双射，取单位 \(z\) 使 \(z^2\equiv u^{-1}\pmod\pi\)。令 \(y=y_0/z\)：\(y^2=2u^{-1}z^{-2}\)，\(u^{-1}z^{-2}\equiv1\pmod\pi\)，故 \(v(2-y^2)=1+v(1-u^{-1}z^{-2})\ge1+1/e\)。∎

**引理 W2.8（Hensel 上界与 3/4 的刻画）.** (1) 若 \(y\in\mathcal O_L\) 满足 \(v(2-y^2)>3\)，则 \(\sqrt2\in L\)。所以 \(\sqrt2\notin L\) 时 \(\rho(L)\le3\)，且（\(v\) 的值在 \(\frac1{e_L}\mathbb Z\cap[1,3]\) 中，有限个）上确界取到。(2) \(\kappa_L(T_2)=3/4\iff\rho(L)\ge3\iff\) 存在 \(y\in\mathcal O_L\) 使 \(y^2\equiv2\pmod{8\mathcal O_L}\)。

*证明.* (1) \(F(Y)=Y^2-2\)，\(F'(Y)=2Y\)。\(v(F(y))>3>1\) 推出 \(v(y^2)=1\)，\(v(y)=1/2\)，所以 \(v(F'(y))=v(2y)=1+\tfrac12=\tfrac32\)，从而
\[
v(F(y))>3=2v(F'(y)).
\]
这正是强 Hensel 条件 \(v(F(y))>2v(F'(y))\)；\(\mathcal O_L\) 完备，Hensel 引理给出 \(F\) 在 \(\mathcal O_L\) 中的根（且根 \(\equiv y\)，\(v(\sqrt2-y)>v(F'(y))\)）。（审核修订：写出 \(2v(F'(y))=3\) 这一中间步。）(2) 由定理 W2.5，\(\kappa_L=3/4\iff\min(\rho,3)=3\iff\rho\ge3\)；\(\rho\ge3\) 时上确界取到（\(\sqrt2\in L\) 时 \(y=\sqrt2\)；否则由 (1)），故存在 \(y\) 使 \(v(2-y^2)\ge3\)。∎

**引理 W2.9（\(e_L\le2\) 时的模 4 归约）.** 设 \(e_L\le2\)，\(y,y'\in\mathcal O_L\)，\(y'\equiv y\pmod{4\mathcal O_L}\)。则 \(\min(v(2-y'^2),7/2)=\min(v(2-y^2),7/2)\)。

*证明.* 写 \(y'=y+4s\)：\(2-y'^2=(2-y^2)-8sy-16s^2\)。若 \(v(y)=0\)，则 \(v(y')=0\)，两边的 \(v(2-\cdot^2)\) 都是 0。否则 \(v(y)\ge1/e_L\ge1/2\)，\(v(8sy+16s^2)\ge\min(7/2,4)=7/2\)，由超度量不等式得结论。∎

所以对 \(e_L\le2\) 且 \(\sqrt2\notin L\) 的 \(L\)：\(\rho(L)\le3<7/2\)（引理 W2.8），\(\rho(L)=\max_{y\in\mathcal O_L/4\mathcal O_L}\min(v(2-y^2),7/2)\)，是有限计算。二次域 \(\mathcal O_L=\mathbb Z_2\oplus\mathbb Z_2\omega\)，\(\mathcal O_L/4\mathcal O_L\) 有 16 个类 \(a+b\omega\)（\(a,b\bmod4\)）。

**适用范围（审核修订）.**
- *完整枚举只用于二次域.* 引理 W2.9 本身对一切 \(e_L\le2\) 成立，但 \(|\mathcal O_L/4\mathcal O_L|=4^{[L:\mathbb Q_2]}\)：只有二次域（\([L:\mathbb Q_2]=2\)）恰好是 16 个类。脚本 (Q) 只对七个二次域（六个 \(e=2,f=1\) 与 \(\mathbb Q_2(\sqrt{-3})\)，\(e=1,f=2\)）做完整的 16 类枚举。
- *非分歧扩张不依赖枚举.* \(e=1\)、\(f>1\) 时 \(|\mathcal O_L/4\mathcal O_L|=4^f\) 随 \(f\) 增长；本文**没有**对一般 \(f\) 做这种枚举。非分歧扩张的一般结论（\(\kappa_L(T_2)=1/4\)，任意 \(f\)）来自命题 W2.1 与推论 W2.6 的手写证明，**不依赖** 16 类枚举；\(\mathbb Q_2(\sqrt{-3})\)（\(f=2\)）的枚举只是对这一个域的独立核对。
- *\(e_L\ge3\) 不适用.* 引理 W2.9 的条件 \(e_L\le2\) 用于保证 \(v(y)>0\Rightarrow v(y)\ge1/2\)；\(e_L\ge3\) 的域（\(\mathbb Q_2(2^{1/3})\)、\(\mathbb Q_2(2^{1/4})\)、\(L_3\)）的结论来自推论 W2.6 或 \(\sqrt2\in L\)，不来自枚举。

---

## 4. W2.2：扩张候选表（统一 \((e,f)\) 分类）与逐域结果

\(\mathbb Q_2^\times/(\mathbb Q_2^\times)^2\) 的代表元 \(\{\pm1,\pm2,\pm3,\pm6\}\)，非平凡的七个给出七个两两不同构的二次扩张（二次扩张是 Galois 的，在 \(\bar{\mathbb Q}_2\) 中同构即相等，而平方类不同则子域不同）。其中 \(d=-3\) 非分歧（\(\mathbb Q_2(\sqrt{-3})=\mathbb Q_2(\zeta_3)\)），其余六个 \(e=2,f=1\)。\(d\in\{-1,3,2,-2,6,-6\}\) 时 \(d\not\equiv1\pmod4\)，\(\mathcal O_L=\mathbb Z_2[\sqrt d]\)，\(v(a+b\sqrt d)=v_2(a^2-db^2)/2\)。\(d=-3\) 时 \(\mathcal O_L=\mathbb Z_2[\omega]\)，\(\omega=(1+\sqrt{-3})/2\)，\(\omega^2=\omega-1\)。

| 域 | 生成多项式 | \(e\) | \(f\) | 同构 / 包含关系 | \(\rho(L)\) | 下界 \(a_L\)（证据） | 上界 \(b_L\)（证据） | \(\kappa_L(T_2)\) |
|---|---|---|---|---|---|---|---|---|
| 一切有限非分歧 \(L\) | — | 1 | 任意 | — | 1 | \(1/4\)：恒等变换（HAND PROOF） | \(1/4\)：命题 W2.1（HAND PROOF） | \(1/4\) |
| \(\mathbb Q_2(\zeta_3)=\mathbb Q_2(\sqrt{-3})\) | \(x^2+x+1\) | 1 | 2 | 唯一的二次非分歧扩张 | 1 | 同上；(C) \(y=0\)（EXACT CERTIFICATE） | 同上；(Q) 16 类枚举只是**这一个域**的独立核对（EXACT EXHAUSTIVE），一般 \(f\) 不依赖枚举 | \(1/4\) |
| \(\mathbb Q_2(\zeta_7)\) | \(x^3+x+1\) | 1 | 3 | 唯一的三次非分歧扩张 | 1 | (C) \(y=0\)（EXACT CERTIFICATE） | 命题 W2.1（HAND PROOF） | \(1/4\) |
| \(\mathbb Q_2(\sqrt{-1})\) | \(x^2+1\)（Eisenstein 形式 \(x^2+2x+2\)） | 2 | 1 | 与下列二次域两两不同构 | \(3/2\) | \(3/8\)：\(y=1+\sqrt{-1}\)（EXACT CERTIFICATE） | \(3/8\)：W2.5 + (Q)（HAND PROOF + EXACT EXHAUSTIVE） | \(3/8\) |
| \(\mathbb Q_2(\sqrt3)\) | \(x^2-3\)（Eisenstein 形式 \(x^2+2x-2\)） | 2 | 1 | 同上 | \(3/2\) | \(3/8\)：\(y=1+\sqrt3\)（EXACT CERTIFICATE） | \(3/8\)（同上） | \(3/8\) |
| \(\mathbb Q_2(\sqrt2)=L_2\) | \(x^2-2\) | 2 | 1 | 根式塔第二层 | \(\infty\) | \(3/4\)：\(y=\sqrt2\)（EXACT CERTIFICATE） | \(3/4\)：定理 W1.7（HAND PROOF） | \(3/4\) |
| \(\mathbb Q_2(\sqrt{-2})\) | \(x^2+2\) | 2 | 1 | 同上 | \(5/2\) | \(5/8\)：\(y=2+\sqrt{-2}\)（EXACT CERTIFICATE） | \(5/8\)：W2.5 + (Q) | \(5/8\) |
| \(\mathbb Q_2(\sqrt6)\) | \(x^2-6\) | 2 | 1 | 同上 | \(5/2\) | \(5/8\)：\(y=2+\sqrt6\)（EXACT CERTIFICATE） | \(5/8\)：W2.5 + (Q) | \(5/8\) |
| \(\mathbb Q_2(\sqrt{-6})\) | \(x^2+6\) | 2 | 1 | 同上；\(\sqrt2\notin L\) | 3 | \(3/4\)：\(y=\sqrt{-6}\)，\(2-y^2=8\)（EXACT CERTIFICATE） | \(3/4\)：定理 W1.7 | \(3/4\) |
| \(\mathbb Q_2(2^{1/3})\) | \(x^3-2\) | **3** | 1 | 不含 \(\sqrt2\) | 1 | (C) \(y=0\) | 推论 W2.6（HAND PROOF） | \(1/4\) |
| \(\mathbb Q_2(2^{1/4})\) | \(x^4-2\) | **4** | 1 | \(\supset\mathbb Q_2(\sqrt2)\) | \(\infty\) | \(3/4\)：\(y=\pi^2=\sqrt2\)（EXACT CERTIFICATE） | 定理 W1.7 | \(3/4\) |
| \(\mathbb Q_2(2^{1/6})=L_3\) | \(x^6-2\) | **6** | 1 | \(\supset\mathbb Q_2(\sqrt2),\ \mathbb Q_2(2^{1/3})\)；不含 \(\mathbb Q_2(2^{1/4})\)（\(4\nmid6\)） | \(\infty\) | \(3/4\)：\(y=\pi^3=\sqrt2\)（EXACT CERTIFICATE） | 定理 W1.7 | \(3/4\) |

**分类说明（V1.2 候选列表的修订）.** \(\mathbb Q_2(2^{1/6})\) 由 Eisenstein 多项式 \(x^6-2\) 生成，**完全分歧，\(e=6\)、\(f=1\)**；它既不属于 \(e=3\) 也不属于 \(e=4\) 的一类。\(e=3\) 的代表是 \(\mathbb Q_2(2^{1/3})\)，\(e=4\) 的代表是 \(\mathbb Q_2(2^{1/4})\)。计划中的候选列表已按此表改正（`Plan/Phase2.md` 第二周）。

**「首次产生增益」（V1.2.1 的定义）.** 按 \((e,f)\) 字典序：\(e=1\)（任意 \(f\)）全体无增益（命题 W2.1，覆盖全部非分歧扩张）；\(e=2\) 的**每一个**有限扩张都有增益（命题 W2.7，覆盖全部 \(e=2\) 的扩张，不只六个二次域）。所以首次增益出现在 \(e=2\)，而且这个结论有覆盖证明，不是候选列表中第一个成功的域。更强地，命题 W2.7 对**全部**有限扩张给出增益的判据：\(e_L\) 偶数。

**两种机制（计划 §3.3 Q1）.** 对 \(T_2\)：剩余域机制**没有**增益（任意 \(f\)，且在 \(e_L\) 奇数时任意 \(f\) 都没有）；增益完全来自分歧，并且只取决于 \(e_L\) 的奇偶与 \(\rho(L)\)，即 2 在 \(L\) 中「离平方数多近」。同为 \(e=2,f=1\) 的六个域取到三个不同的值 \(3/8,5/8,3/4\)，所以 \(\kappa_L(T_2)\) **不只依赖 \((e,f)\)**。混合扩张（\(e=2,f=2\) 等）由定理 W2.5 同样处理，本周未逐个列出。

---

## 5. W2.3：有限扩张达到 3/4

**命题 W2.10.** 令 \(L=\mathbb Q_2(\sqrt2)\)（\(e=2,f=1\)），
\[
w=\begin{pmatrix}1&\sqrt2\\1&\sqrt2-1\end{pmatrix}\in\mathrm{GL}_2(\mathcal O_L)\ (\det w=-1),\qquad g=(w,w,w).
\]
则 \(X=gT_2\) 的元素为 \(X_{000}=8\)，\(X_x=8-2\sqrt2\)（\(|x|=1\)），\(X_x=9-4\sqrt2\)（\(|x|=2\)），\(X_{111}=11-6\sqrt2\)；赋值依次为 \(3,\ 3/2,\ 0,\ 0\)。\(m_L(gT_2)=3/4\)。

*证明.* 元素由 §3 的公式代入 \(y=\sqrt2\)（\(y^2=2\)）。\(v(8-2\sqrt2)=v(2\sqrt2)=3/2\)（\(v(8)=3>3/2\)）；\(v_2(N(9-4\sqrt2))=v_2(81-32)=0\)，\(v_2(N(11-6\sqrt2))=v_2(121-72)=0\)。下界：每条腿权 \((-3/4,3/4)\)：\(|x|=0\)：\(3\ge3\)；\(|x|=1\)：\(3/2\ge3/2\)；其余自动成立。所以 \(m_L\ge3/4\)。上界 \(3/4\)：定理 W1.7（或 \(\operatorname{trop}=\min(3,\,2\cdot\frac32)=3\)，类 \(E\)）。∎ 脚本 (C) 精确核对（EXACT CERTIFICATE），并核对 \(c=3/4+1/8\) 时对偶条件失败（证书是紧的）。

**推论（第二层，\(T_2\)）.** \(\kappa_2^\infty(T_2)=\nu_2(T_2)=3/4\)。*证明.* \(3/4=\kappa_{\mathbb Q_2(\sqrt2)}(T_2)\le\kappa_2^\infty(T_2)\le\nu_2(T_2)=3/4\)（定理 W1.7）。∎ **这是 \(T_2\) 第二层的独立证明，不依赖第一周 C 层（Burnol–Maculan、Kempf）。** C 层若通过，它对一般 \(T\) 给出 \(\kappa_p^\infty=\nu_p\)；本推论只针对 \(T_2\)，两者结论一致，互不依赖。

**另一个达到 3/4 的域.** \(\mathbb Q_2(\sqrt{-6})\) 不含 \(\sqrt2\)（\(2/(-6)=-1/3\)，\(-3\equiv5\pmod8\) 不是平方），但 \(y=\sqrt{-6}\) 给出 \(2-y^2=8\)，\(\rho=3\)，\(X_{000}=-16\)（赋值 4），\(X_{001}=-16-2\sqrt{-6}\)（赋值 \(3/2\)），\(\operatorname{trop}=3\)，\(\kappa=3/4\)。所以「\(\sqrt2\in L\)」**不是**达到 3/4 的必要条件；正确的判据是引理 W2.8 (2)。

---

## 6. W2.4：有限达到性与最小分歧指数（三个对象分开陈述）

**推论 W2.11.**
1. \(\kappa^{(\le1)}(T_2)=\kappa^{\mathrm{unr}}(T_2)=1/4\)（命题 W2.1，对一切 \(f\)）。
2. 对 \(E\ge2\)：\(\kappa^{(\le E)}(T_2)=3/4\)。（\(\le\)：定理 W1.7；\(\ge\)：\(\mathbb Q_2(\sqrt2)\)，\(e=2\le E\)。）
3. \(\kappa_2^\infty(T_2)=3/4\)（§5 推论）。所以**使 \(\kappa^{(\le E)}(T_2)=\kappa_2^\infty(T_2)\) 的最小 \(E\) 是 2**；在次数意义下，最小次数也是 2（一次扩张即 \(\mathbb Q_2\)，\(\kappa_2=1/4\)）。
4. \(\kappa^{\mathrm{rad}}(T_2)=3/4\)：\(L_1=\mathbb Q_2\) 上为 \(1/4\)；\(L_2=\mathbb Q_2(\varpi_2)\)，\(\varpi_2^2=2\)，即 \(\mathbb Q_2(\sqrt2)\)，上为 \(3/4\)；\(n\ge2\) 时 \(L_n\supseteq L_2\)，由单调性与定理 W1.7，\(\kappa_{L_n}(T_2)=3/4\)。

三个对象 \(\kappa^{(\le E)}(T_2)\)、\(\kappa^{\mathrm{rad}}(T_2)\)、\(\kappa_2^\infty(T_2)\) 各自由上面独立的论证得到，没有用一个代替另一个。上界一侧（第 1 条）是对**一切** \(e_L\le1\) 的扩张一致的手写证明，不是有限搜索。

**第三层（计划 §3.1）.** 情形 **(c)**：\(\kappa_2^\infty(T_2)=3/4\)，由有限扩张（二次扩张 \(\mathbb Q_2(\sqrt2)\)）达到。

**不声称的内容.** 「最小 \(E=2\)」只针对 \(T_2\)。跨张量的统一分歧界（计划 §3.3 Q2）没有研究，本周的结果不构成任何统一界。

---

## 7. 脚本与证据（`scripts/phase2_t2_check.py`）

| 部分 | 内容 | 类别 |
|---|---|---|
| (P) | \(\mathbb Z[y]\) 中：\((w_y,w_y,w_y)T_2\) 的八个元素、\(\det w_y=-1\)、\(\mathrm{Det}=8\)、\(X_{000}+3\eta=8\)、\(X_{001}+3\eta+2y=8\)、\(X_{011},X_{111}\equiv y^2+1\pmod2\) | EXACT EXHAUSTIVE（多项式恒等式） |
| (Q) | 七个二次域的 \(\rho(L)\)：16 个类上 \(\min(v(2-y^2),7/2)\) 的最大值。**只覆盖这七个二次域**（\(|\mathcal O_L/4\mathcal O_L|=16\)）；非分歧扩张的一般结论不依赖它（§3 末「适用范围」） | EXACT EXHAUSTIVE（配合引理 W2.9、W2.8，是证明的一步） |
| (C) | 12 个域的显式 \(g=(w_y,w_y,w_y)\)：\(\det w=-1\)，\(v(\mathrm{Det}\,X)=3\)，\(\operatorname{trop}=\min(\rho,3)\)，对偶权 \((-c,c)\) 成立且 \(c+\frac1{4e}\) 时失败 | EXACT CERTIFICATE |
| (S) | 12 个域上各 60 个随机 \(g\in G(\mathcal O_L)\)（含 \(\det=-1\)）：\(v(\mathrm{Det}\,gT_2)=3\)，\(\operatorname{trop}\le\min(\rho,3)\)，\(e\) 奇数时 \(\le1\) | EXACT SAMPLE（证据，不是证明） |
| — | 每个域随机样本中 \(\operatorname{trop}\) 的最大值 | REPORT ONLY |
| — | 引理 W2.4、定理 W2.5、推论 W2.6、命题 W2.7、引理 W2.8、W2.9 | HAND PROOF（本文） |

运行结果：`assertions: 28 exhaustive + 63 certificate + 3840 sample = 3931, failed: 0`。

赋值的计算：二次域用范数公式 \(v=v_2(N)/2\)（\(v_2\) 在二次扩张上的唯一延拓）；Eisenstein 型 \(x^n-2\) 用 \(v(\sum a_i\pi^i)=\min(v_2(a_i)+i/n)\)；非分歧型用 \(\min v_2(a_i)\)。全部为整数精确算术，不取模。

**归约引理的地位.** (Q) 依赖的是本文新写的引理 W2.9（单个元素 \(y\) 的模 4 归约，证明三行），**不是**第一周的引理 W1.13；它与本文其余部分一起待审核。若 W2.9 不被接受，\(d=-1,3,-2,6\) 四个域只保留区间 \([a_L,3/4]\)（下界仍由证书给出），其余结论（W2.1、W2.3、W2.4、增益判据、\(d=2,-6,-3\) 三个域）不受影响。

---

## 8. 注记：不外推

引理 W2.4 的论证对任一 \(v_2(\mathrm{Det}\,T)=3\) 的整张量 \(T\) 形式上可以重复（把 \(2\) 换成 \(\mathrm{Det}(T)/4\)）。本周**不**陈述、不证明任何一般张量的结论；是否推广由第三周按计划处理（计划 §3.3、第三周）。

---

## 9. 不声称的内容

- 不声称新颖性；所用工具初等，未做文献检索。
- 不把 \(T_2\) 的结论外推到一般张量（§8）。
- 不把第一周 C 层（Burnol–Maculan）记为已通过；§5 的推论与 C 层互相独立。
- 不涉及 RH、Weil 正性或「谱 = 零点」。\(Z(\beta)=\operatorname{tr}e^{-\beta H}=\zeta(\beta)\) 不意味着谱含零点信息。**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
- 外部 openai/math 的说法：外部声称，本项目未复核；本文不引用、不导入。
