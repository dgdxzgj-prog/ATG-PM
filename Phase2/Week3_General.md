# 第二阶段 第三周：平方逼近机制在 2×2×2 张量上的推广（\(p=2\)）

| 项目 | 内容 |
|---|---|
| 状态 | **A−，有条件通过；已按审核意见修订，归档**（`Audit/Phase2_Week3_Review.md`）。修订三处，不改证明与脚本：推论 W3.5 与猜想 W3.8 写明 \(\mathrm{Det}\,T\ne0\)；定理 W3.2 第 4 步补写 \(B'\ne0\) 的反证 |
| 范围 | 格式只做 2×2×2，\(p=2\)；\(p\) 奇只作对照（§7）。不涉及 4×4×4 及张量积、直和后的格式 |
| 依赖 | 第零步：引理 S0.4、§2.1 (iv)；第一周 A、B 层：定义 W1.1、引理 W1.3、W1.5；第二周：W2.5（只作一致性核对，不作前提）。**不依赖第一周 C 层**；**不依赖顶点引理 B4**（上界用 \(\pi_c\)，下界用显式对偶权） |
| 脚本 | `scripts/phase2_w3_check.py`（Python 3.8 标准库，不导入其他脚本） |
| 新颖性 | 不声称。所用工具初等（Cayley 恒等式、Hensel 引理、循环向量、线性规划弱对偶）；未做文献检索 |
| RH | RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。本文与 RH 无关 |

---

## 0. 结论一览

对有限扩张 \(L/\mathbb Q_2\)（\(v=v_L\)，\(v(2)=1\)）与 \(D\in\mathcal O_L\setminus\{0\}\)，定义
\[
\sigma_D(L)=\sup_{y\in\mathcal O_L}v(D-y^2)\in[v(D),\infty],\qquad
U_L(D)=\min\bigl(v(D),\ \sigma_D(L)-2\bigr).
\]
第二周的 \(\rho(L)\) 是 \(D=8\) 的情形：\(\sigma_8(L)=2+\rho(L)\)，\(U_L(8)=\min(\rho(L),3)\)。

| 编号 | 陈述 | 证据类别 |
|---|---|---|
| 定理 W3.1（一般上界） | 对一切 2×2×2 张量 \(T\in\mathcal O_L^N\)，\(D=\mathrm{Det}\,T\ne0\)：\(\kappa_L(T)\le U_L(D)/4\)。上界**只依赖 \(D\) 与 \(L\)** | HAND PROOF |
| 引理 W3.4（归约与 Hensel） | \(\min(v(D-y^2),v(D)+2)\) 只依赖 \(y\bmod2^M\mathcal O_L\)（\(M\ge v(D)+1\)）；\(\sqrt D\notin L\Rightarrow\sigma_D(L)\le v(D)+2\) 且取到 | HAND PROOF |
| **定理 W3.2（精确公式）** | 若某条腿的二元型 \(Q_k(T)\not\equiv0\pmod{\pi_L}\)（「模 \(\pi\) 秩 \(\ge2\)」），则 \(\kappa_L(T)=U_L(\mathrm{Det}\,T)/4\)，由显式 \(g\) 取到 | HAND PROOF；每个实例的构造为 EXACT CERTIFICATE |
| 推论 W3.3（\(L=\mathbb Q_2\)） | \(4\kappa_2(T)=v(D)-\delta\)，\(\delta=2\)（\(v(D)\) 奇）、\(1\)（\(v(D)\) 偶且 \(D/2^{v(D)}\equiv3\bmod4\)）、\(0\)（其余） | HAND PROOF + EXACT EXHAUSTIVE（\(|D|\le2048\)） |
| 推论 W3.5（稳定化） | 模 2 秩 \(\ge2\)、\(\mathrm{Det}\,T\ne0\) 的整张量：\(\kappa_{\mathbb Q_2(\sqrt D)}(T)=\nu_2(T)\)；\(\kappa_2(T)=\nu_2(T)\iff\mathbb Q_2(\sqrt D)/\mathbb Q_2\) 平凡或非分歧；**统一界**：每个这样的 \(T\) 都在某个 \(e_L\le2\)、\(f_L=1\) 的 \(L\) 上达到 \(\nu_2\)；亏量 \(\nu_2-\kappa_2\in\{0,\frac14,\frac12\}\) | HAND PROOF |
| 推论 W3.6（二次序） | \(\kappa_2(\langle O\rangle)=\bigl(2v_2(\mathfrak f)+[2\mid d_K]\bigr)/4\)（\(\operatorname{disc}O=\mathfrak f^2d_K\)） | HAND PROOF（经典算术字典，不计新颖性） |
| 注 W3.7（\(p\) 奇） | 同一机制在 \(p\) 奇时消失（4 是单位）；第一阶段定理 5.1 的证明在 \(\mathcal O_L\) 上逐字成立，无扩张增益 | HAND PROOF（逐行核对） |
| 猜想 W3.8（模 2 秩 1） | 一切 \(T\not\equiv0\pmod\pi\) 且 \(\mathrm{Det}\,T\ne0\) 的 \(T\) 都有 \(\kappa_L(T)=U_L(D)/4\) | 开放；REPORT ONLY 证据 |

**对审核的三个问题的回答.**
1. *平方逼近机制能否推广到其他 2×2×2 张量？* **能**，对全体「模 \(\pi\) 秩 \(\ge2\)」的张量（定理 W3.2），以及它们的 \(\pi\) 倍（§5 末）。\(T_2\) 是特例。
2. *是否存在由超行列式控制的局部逼近量？* **是**：\(\sigma_D(L)\)，只依赖超行列式 \(D\) 与 \(L\)。机制的来源是恒等式 \(\mathrm{Det}\equiv S^2\pmod{4\cdot(\text{trop})}\)（引理 S0.4）。
3. *能否构造具有张量运算兼容性的局部不变量？* **本周没有构造，并给出一个否定性观察**：亏量 \(\delta(D)=v(D)-U(D)\) 对 \(D\) 的乘法不可加（§8）。张量积、直和离开 2×2×2 格式，按计划第 5 条不在本周范围。**停止条件的执行**：问题 1、2 有统一对象，所以第二周的结果不只是 \(T_2\) 的特殊结构；问题 3 不强行推广。

---

## 1. 记号与已用结果

记号同第二周 §1：\(P_i\)、\(S=\sum P_i\)、\(X^E\)、\(X^O\)、六个单项式类、\(\operatorname{trop}_L\)。

- **能量上界**：\(m_L(X)\le\operatorname{trop}_L(X)/4\)（第零步 §2.1 (iv)：\(\pi_c\in P(\operatorname{supp}X)\)）。
- **能量下界（LP 弱对偶）**：若每条腿的权 \(y^{(k)}_0+y^{(k)}_1=0\)，且 \(v(X_x)+\sum_ky^{(k)}_{x_k}\ge c\) 对 \(x\in\operatorname{supp}X\)，则 \(m_L(X)\ge c\)（第二周 §1）。
- **腿的二元型**：沿腿 \(k\) 的两个切片 \(A,B\)（2×2 矩阵），\(Q_k(x,y)=\det(xA+yB)\)。\(G(\mathcal O_L)\) 作用时，腿 \(k\) 的矩阵对 \(Q_k\) 做变量替换，另外两条腿使 \(Q_k\) 乘以单位。所以「\(Q_k\not\equiv0\pmod\pi\)」在 \(G(\mathcal O_L)\) 下不变。
- **腿的置换**：\(P(S)\)、六个单项式类与 \(G=\prod\mathrm{GL}_2\) 都对三条腿对称，所以 \(m_L\)、\(\operatorname{trop}_L\)、\(\kappa_L\) 在置换腿的顺序后不变。
- **切片形式的超行列式**（脚本 (P)，\(\mathbb Z[b,c]\) 中的恒等式）：切片为 \((I,B)\) 时
\[
\mathrm{Det}=(b_{00}-b_{11})^2+4b_{01}b_{10}=(\operatorname{tr}B)^2-4\det B,\qquad 4\det(B-cI)=(\operatorname{tr}B-2c)^2-\mathrm{Det}.
\]

---

## 2. 一般上界

**定理 W3.1.** 设 \(L/\mathbb Q_2\) 有限，\(T\in\mathcal O_L^N\)，\(D=\mathrm{Det}\,T\ne0\)。对一切 \(g\in G(\mathcal O_L)\)，\(a=\operatorname{trop}_L(gT)\) 有限，且
\[
a\le v(D),\qquad a\le\sigma_D(L)-2 .
\]
所以 \(\kappa_L(T)\le U_L(D)/4\)。

*证明.* \(X=gT\)。由引理 W1.5 第 1 步，\(\mathrm{Det}\,X=\delta^2D\)，\(\delta=\prod\det g_k\in\mathcal O_L^\times\)。\(a<\infty\) 同引理 W2.4。每个对径类的赋值和为 \(2v(P_i)\)，故 \(v(P_i)\ge a/2\)；\(v(X^E),v(X^O)\ge a\)。由引理 S0.4，
\[
v(\mathrm{Det}\,X-S^2)\ge2+a .
\]
(1) \(v(S)\ge a/2\)，\(v(S^2)\ge a\)。若 \(a>v(D)\)，则 \(v(\mathrm{Det}\,X)\ge\min(a,2+a)>v(D)\)，矛盾。(2) 令 \(y=S/\delta\in\mathcal O_L\)：\(D-y^2=(\mathrm{Det}\,X-S^2)/\delta^2\)，\(v(D-y^2)\ge2+a\)，故 \(\sigma_D(L)\ge2+a\)。最后一句由能量上界。∎

与第二周引理 W2.4 的区别：这里不分 \(a\le1\)、\(a>1\) 两种情形，也不用 \(v(D)=3\)；第 (1) 条连证书上界 \(\nu_2\) 也不需要。

**注.** \(\mathrm{Det}\equiv S^2\pmod4\) 对一切张量成立，所以 \(\sigma_D(L)\ge2\)，\(U_L(D)\ge0\)。对 \(L=\mathbb Q_2\) 与整张量：\(D\equiv0,1\pmod4\)。

**引理 W3.4（归约与 Hensel）.** 设 \(D\in\mathcal O_L\setminus\{0\}\)。
1. 若 \(M\ge v(D)+1\) 为整数，\(y'\equiv y\pmod{2^M\mathcal O_L}\)，则 \(\min(v(D-y'^2),v(D)+2)=\min(v(D-y^2),v(D)+2)\)。
2. 若 \(y\in\mathcal O_L\) 满足 \(v(D-y^2)>v(D)+2\)，则 \(\sqrt D\in L\)。所以 \(\sqrt D\notin L\) 时 \(\sigma_D(L)\le v(D)+2\)，且（值在 \(\frac1{e_L}\mathbb Z\cap[v(D),v(D)+2]\) 中）上确界取到；\(\sqrt D\in L\) 时 \(\sigma_D(L)=\infty\) 由 \(y=\sqrt D\) 取到。
3. 因此 \(U_L(D)=\min(v(D),\tau-2)\)，\(\tau=\max_{y\in\mathcal O_L/2^M\mathcal O_L}\min(v(D-y^2),v(D)+2)\)，是有限计算。

*证明.* 1. \(y'=y+2^Ms\)：\(D-y'^2=(D-y^2)-2^{M+1}sy-2^{2M}s^2\)，扰动项赋值 \(\ge\min(M+1,2M)=M+1\ge v(D)+2\)（\(M\ge1\)）。2. \(v(D-y^2)>v(D)\) 推出 \(v(y)=v(D)/2\)。\(F=Y^2-D\)，\(v(F'(y))=v(2y)=1+v(D)/2\)，\(v(F(y))>v(D)+2=2v(F'(y))\)，强 Hensel 条件成立。3. 若 \(\sigma_D\ge v(D)+2\)，两边都是 \(v(D)\)；否则 \(\sigma_D=\tau\)。∎

---

## 3. 精确公式（模 \(\pi\) 秩 \(\ge2\)）

**定理 W3.2.** 设 \(L/\mathbb Q_2\) 有限，\(T\in\mathcal O_L^N\)，\(D=\mathrm{Det}\,T\ne0\)，且某个 \(Q_k(T)\) 的系数中有单位。则
\[
\boxed{\ \kappa_L(T)=\frac{U_L(D)}4=\frac14\min\Bigl(v(D),\ \sup_{y\in\mathcal O_L}v(D-y^2)-2\Bigr)\ }
\]
且上确界由显式的 \(g\in G(\mathcal O_L)\) 取到。

*证明.* 上界是定理 W3.1。下界分六步构造 \(g\)（脚本 (C) 逐步执行并精确核对）。由腿的置换不变性，设 \(k=1\)。

1. *单位值.* \(\bar Q_1\) 是剩余域 \(k_L\) 上非零的二元二次型，在 \(\mathbb P^1(k_L)\) 上至多 2 个零点，而 \(|\mathbb P^1(k_L)|\ge3\)。取本原 \((x,y)\) 使 \(Q_1(x,y)\in\mathcal O_L^\times\)，补成 \(g_1\in\mathrm{GL}_2(\mathcal O_L)\)。新切片 \(A'=xA+yB\)，\(\det A'\) 是单位。（\(k_L=\mathbb F_2\) 时 3 个点、至多 2 个零点，同样成立。）
2. *切片化为 \((I,B)\).* 腿 2 作用 \(A'^{-1}\in\mathrm{GL}_2(\mathcal O_L)\)。记 \(t=\operatorname{tr}B\)，\(D_0=t^2-4\det B\)。由 (P) 与引理 W1.5，\(D=\epsilon^2D_0\)，\(\epsilon\) 是单位，所以 \(U_L(D)=U_L(D_0)\)（\(y\mapsto\epsilon y\)）。
3. *选平移量.* 对 \(c\in\mathcal O_L\)，腿 1 作用 \(\begin{pmatrix}1&0\\-c&1\end{pmatrix}\)，切片变为 \((I,B-cI)\)。记 \(z=t-2c=\operatorname{tr}(B-cI)\)，由 (P)，\(4\det(B-cI)=z^2-D_0\)。定义
\[
\Phi(z)=\min\bigl(v(z^2-D_0)-2,\ 2v(z)\bigr),\qquad \Psi(z)=\min\bigl(v(D_0),\ v(D_0-z^2)-2\bigr).
\]
**逐点恒等式** \(\Phi=\Psi\)（对一切 \(z\in\mathcal O_L\)）：若 \(2v(z)<v(D_0)\)，则 \(v(D_0-z^2)=2v(z)\)，两边都是 \(2v(z)-2\)；若 \(2v(z)>v(D_0)\)，则 \(v(D_0-z^2)=v(D_0)\)，两边都是 \(v(D_0)-2\)；若 \(2v(z)=v(D_0)\)，两边字面相同。
由引理 W3.4，\(\sup_y\Psi(y)=U_L(D_0)\) 由某个 \(z^*\) 取到。又 \(\Psi(t)=\min(v(D_0),v(4\det B)-2)\ge0\)，所以 \(\Psi(z^*)\ge0\)，\(v(D_0-z^{*2})\ge2\)。因 \(D_0\equiv t^2\pmod4\)，\(v(t^2-z^{*2})\ge2\)；若 \(v(z^*-t)<1\)，则 \(v(z^*+t)=v((z^*-t)+2t)=v(z^*-t)\)，\(v(t^2-z^{*2})<2\)，矛盾。故 \(z^*\equiv t\pmod{2\mathcal O_L}\)，\(c^*=(t-z^*)/2\in\mathcal O_L\)。令 \(B'=B-c^*I\)。
4. *\(B'\) 模其容量不是数量矩阵.* \(B'\ne0\)：若 \(B'=0\)，则 \(B=c^*I\)，于是 \(t=\operatorname{tr}B=2c^*\)，从而 \(z^*=t-2c^*=0\)；由 (P)，\(4\det(B-c^*I)=z^{*2}-D_0\)，左边为 0，得 \(D_0=0\)，与 \(D\ne0\)、\(D=\epsilon^2D_0\) 矛盾。取 \(B'\) 中赋值最小的一个元素 \(\mu\)，\(s=v(\mu)\)，\(C=B'/\mu\in M_2(\mathcal O_L)\)，\(\bar C\ne0\)。设 \(\bar C=\bar\lambda I\)（\(\bar\lambda\ne0\)），取提升 \(\lambda\)。则 \(v(\det B')=2s\)，\(\Phi(z^*)\le v(\det B')=2s\)。令 \(c'=c^*+\mu\lambda\)，\(B''=B-c'I=\mu(C-\lambda I)\)，元素赋值都 \(\ge s+1/e_L\)，于是 \(\Phi(t-2c')\ge\min(2s+2/e_L,\ 2s+2/e_L)>2s\ge\Phi(z^*)\)。但 \(\Phi(t-2c')=\Psi(t-2c')\le U_L(D_0)=\Psi(z^*)=\Phi(z^*)\)，矛盾。所以 \(\bar C\) 不是数量矩阵。
5. *友矩阵.* 非数量的 \(\bar C\) 有循环向量 \(\bar v\in\{e_0,e_1,e_0+e_1\}\)（若 \(e_0,e_1\) 都是特征向量，特征值不同时 \(e_0+e_1\) 循环，相同时 \(\bar C\) 为数量矩阵）。\(P=[v\ \ Cv]\in\mathrm{GL}_2(\mathcal O_L)\)。腿 2 作用 \(P^{-1}\)，腿 3 作用 \(P^{\mathsf T}\)：切片 \(I\) 不变，由 Cayley–Hamilton，
\[
P^{-1}B'P=\begin{pmatrix}0&-\det B'/\mu\\ \mu&\operatorname{tr}B'\end{pmatrix}.
\]
6. *能量.* 所得 \(X\) 的元素：\(X_{000}=X_{011}=1\)，\(X_{001}=X_{010}=X_{100}=0\)，\(X_{101}=-\det B'/\mu\)，\(X_{110}=\mu\)，\(X_{111}=z^*\)。记 \(\alpha=v(X_{101})\)，\(\beta=s\)，\(\gamma=v(z^*)\)，\(c=U_L(D_0)/4\)。\(4c=\Phi(z^*)=\min(\alpha+\beta,\,2\gamma)\)。取腿权
\[
y^{(1)}=(c,-c),\quad y^{(2)}=(-q,q),\quad y^{(3)}=(q,-q),\qquad q=\begin{cases}(\alpha-\beta)/4,&\alpha<\infty\\ c-\beta/2,&\alpha=\infty\end{cases}
\]
弱对偶条件逐点为：\(x=000,011\)：\(0\ge0\)；\(x=101\)：\(\alpha\ge2c+2q\)；\(x=110\)：\(\beta\ge2c-2q\)；\(x=111\)：\(\gamma\ge2c\)。前两条在 \(\alpha<\infty\) 时都化为 \(4c\le\alpha+\beta\)，\(\alpha=\infty\) 时化为 \(0\le\beta\)；第三条即 \(4c\le2\gamma\)。所以 \(m_L(X)\ge c\)。∎

**特例.** \(T_2\) 沿腿 1 的切片为 \(\operatorname{diag}(2,1)\) 与 \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\)，\(Q_1=2x^2-y^2\)，系数 \(-1\) 是单位。所以定理 W3.2 包含第二周定理 W2.5（\(U_L(8)=\min(\rho(L),3)\)，脚本 (U) 对七个二次域核对）。两个证明的构造不同（第二周用 \((w_y,w_y,w_y)\)，这里用切片化与友矩阵），结论一致。

**\(\pi\) 倍.** \(T=\pi T'\) 时 \(m_L(\pi X)=1/e_L+m_L(X)\)，\(\mathrm{Det}(\pi T')=\pi^4\mathrm{Det}\,T'\)，且 \(\sigma_{\pi^4D'}(L)=4/e_L+\sigma_{D'}(L)\)（赋值 \(<2/e_L\) 的 \(y\) 给出 \(2v(y)<4/e_L\)；其余 \(y=\pi^2y'\)）。所以公式对 \(T\) 成立当且仅当对 \(T'\) 成立。定理 W3.2 覆盖一切「去掉 \(\pi\) 的最高幂后模 \(\pi\) 秩 \(\ge2\)」的张量。

---

## 4. \(L=\mathbb Q_2\) 与稳定化

**推论 W3.3.** 设 \(T\) 是 2×2×2 整张量，模 2 秩 \(\ge2\)，\(D=\mathrm{Det}\,T=2^ku\)（\(u\) 奇）。则 \(4\kappa_2(T)=k-\delta\)：
\[
\delta=\begin{cases}2,&k\ \text{奇},\\ 1,&k\ \text{偶},\ u\equiv3\pmod4,\\ 0,&k\ \text{偶},\ u\equiv1\pmod4.\end{cases}
\]
*证明.* \(k\) 奇：\(2v(y)\ne k\)，\(v(D-y^2)=\min(k,2v(y))\le k\)，\(\sigma=k\)，\(U=k-2\)。\(k\) 偶：只有 \(v(y)=k/2\) 的 \(y=2^{k/2}y'\) 可能超过 \(k\)，\(v(D-y^2)=k+v(u-y'^2)\)，\(y'\) 奇，\(y'^2\equiv1\pmod8\)。\(u\equiv3\pmod4\)：\(v(u-y'^2)=1\)，\(U=k-1\)；\(u\equiv5\pmod8\)：\(v=2\)，\(U=k\)；\(u\equiv1\pmod8\)：\(u\) 是平方，\(U=k\)。∎ 脚本 (K) 对 \(0<|D|\le2048\)、\(D\equiv0,1\pmod4\) 的全部 2048 个值用引理 W3.4 的枚举独立核对（EXACT EXHAUSTIVE）。（\(k=1\) 与 \(k=0,u\equiv3\) 不出现：\(D\equiv0,1\pmod4\)。）

这是第一阶段定理 5.1 在 \(p=2\) 的对应：第 3 步（\(c=\operatorname{tr}/2\)）在 \(p=2\) 不能做，损失恰为 \(\delta/4\in\{0,\frac14,\frac12\}\)。\(T_2\)：\(D=8\)，\(\delta=2\)，\(\kappa_2=1/4\)。

**推论 W3.5（稳定化）.** 本推论各条都只对**模 2 秩 \(\ge2\) 且 \(\mathrm{Det}\,T\ne0\)** 的整张量 \(T\) 陈述（\(D=\mathrm{Det}\,T\)；\(\nu_2(T)<\infty\) 与定理 W3.2 都要求 \(D\ne0\)），不覆盖超行列式为零的张量。
1. \(\kappa_L(T)=\nu_2(T)\iff\sigma_D(L)\ge v(D)+2\iff\) 存在 \(y\in\mathcal O_L\) 使 \(v(D-y^2)\ge v(D)+2\)。
2. \(\kappa_2(T)=\nu_2(T)\iff\delta=0\iff\mathbb Q_2(\sqrt D)/\mathbb Q_2\) 平凡或非分歧（\(D\in\mathbb Q_2^{\times2}(1+4\mathbb Z_2)\)）。
3. 令 \(L_T=\mathbb Q_2(\sqrt D)\)。\(\sqrt D\in L_T\)，\(\sigma=\infty\)，\(\kappa_{L_T}(T)=\nu_2(T)\)。所以 \(\kappa_2^\infty(T)=\nu_2(T)\)（第二层，**对这一类张量独立于 C 层**），由有限扩张达到（第三层，情形 (c) 或已在 \(\mathbb Q_2\) 达到）。
4. **统一界（计划 §3.3 Q2，对这一类）**：\(\delta>0\) 时 \(L_T\) 是分歧二次扩张（\(e=2,f=1\)）；\(\delta=0\) 时 \(\mathbb Q_2\) 已达到。所以每个模 2 秩 \(\ge2\) 的整张量都在某个 \(e_L\le2\)、\(f_L=1\)、\([L:\mathbb Q_2]\le2\) 的 \(L\) 上达到 \(\nu_2\)。\(E=2\) 对这一类是最优的（\(T_2\)，第二周 W2.4）。
5. （仍限于本推论的范围：模 2 秩 \(\ge2\)，\(D\ne0\)。）\(k\) 奇时：\(\kappa_L(T)>\kappa_2(T)\iff e_L\) 偶数（同第二周命题 W2.7 的证明：\(e_L\) 奇时 \(2v(y)\ne k\)；\(e_L\) 偶时取 \(y=\pi^{ke_L/2}z\)，\(z\) 为单位，使 \(v(D-y^2)>k\)）。\(k\) 偶、\(u\equiv3\pmod4\) 时 \(e_L\) 奇的扩张是否有增益，本周没有一般结论。

**推论 W3.6（二次序的结构张量）.** \(\langle O\rangle\)（第一阶段 `Week04/Theory.md` §5.3）沿腿 1 的切片含 \(I\)，模 2 秩 \(\ge2\)。写 \(\operatorname{disc}O=\mathfrak f^2d_K\)（\(d_K\) 为基本判别式；\(\operatorname{disc}O\) 为平方时记 \(d_K=1\)）。由推论 W3.3：
\[
\kappa_2(\langle O\rangle)=\frac{2v_2(\mathfrak f)+[2\mid d_K]}4,\qquad \nu_2(\langle O\rangle)=\frac{2v_2(\mathfrak f)+v_2(d_K)}4 .
\]
（\(v_2(d_K)=0\)：\(d_K\equiv1\bmod4\)，\(\delta=0\)；\(v_2(d_K)=2\)：\(d_K/4\equiv3\bmod4\)，\(\delta=1\)；\(v_2(d_K)=3\)：\(k\) 奇，\(\delta=2\)。）与第一阶段推论 5.4（\(p\) 奇：\(\kappa_p=v_p(\operatorname{disc})/4\)）对照：\(p=2\) 时分歧部分 \(v_2(d_K)\in\{2,3\}\) 被换成 1。例：\(\mathbb Z[i]\)：\(1/4\)（\(\nu=1/2\)）；\(\mathbb Z[\sqrt2]\)：\(1/4\)（\(\nu=3/4\)）；\(\mathbb Z[\sqrt{-3}]\)：\(1/2=\nu\)。**按审核对推论 5.4 的裁定，这属于经典算术字典，不计新颖性。**

---

## 5. 剩余情形：模 \(\pi\) 秩 1

三个 \(Q_k\) 都 \(\equiv0\pmod\pi\) 而 \(T\not\equiv0\pmod\pi\)（例如 \(T=e_{000}+2R\)）。这一性质在任何扩张中保持（系数赋值为正与 \(L\) 无关），所以扩张不能把它化为定理 W3.2 的情形。定理 W3.1 的上界仍然适用。

**猜想 W3.8.** 对任意有限扩张 \(L/\mathbb Q_2\) 与任意 \(T\in\mathcal O_L^N\)，若 \(T\not\equiv0\pmod{\pi_L}\) 且 \(\mathrm{Det}\,T\ne0\)，则 \(\kappa_L(T)=U_L(\mathrm{Det}\,T)/4\)。（\(U_L(D)\) 只对 \(D\ne0\) 定义；\(\mathrm{Det}\,T=0\) 时 \(\nu_2(T)=+\infty\)，不在研究范围内，约定 C2。）24 个样本不说明猜想的普遍性，也不排除秩 1 情形存在持久严格亏量。

**后注（第四周，待审核）.** `Phase2/Week4_Interface.md` 定理 W4.5 对一切 \(\mathrm{Det}\,T\ne0\) 的 2×2×2 张量（含秩 1）证明了第二层 \(\kappa_p^\infty(T)=\nu_p(T)\) 与有限达到；猜想 W3.8 关于**每个有限 \(L\)** 上的值 \(U_L/4\) 不受影响，仍开放。

证据（REPORT ONLY，不断言）：脚本 (R) 在 \(\mathbb Q_2\)、\(\mathbb Q_2(\sqrt2)\)、\(\mathbb Q_2(\sqrt{-1})\)、\(\mathbb Q_2(\sqrt{-6})\) 上各取 6 个 \(e_{000}+2R\) 型张量，随机初等变换爬山，24 个全部找到 \(\operatorname{trop}=U_L\)。另有一次性探索（未写入脚本）：\(e_{000}+2(e_{011}+e_{101}+e_{110})\)（\(D=32\)）在四个二次域上都达到 \(U_L\)。这与第一阶段猜想 5.3（\(p\) 奇的秩 1 情形）平行，同样开放。

**持久严格亏量（计划第三周第 4 条）.** 模 2 秩 \(\ge2\) 的张量**没有**持久亏量（推论 W3.5 第 3 条）。秩 1 情形没有找到候选；若猜想 W3.8 成立，由 \(L=\mathbb Q_2(\sqrt D)\) 同样没有。

---

## 6. 对计划第三周各条的回答

| 计划条目 | 回答 | 状态 |
|---|---|---|
| 1. 其他 2×2×2 张量：二次序 \(\langle O\rangle\)；模 \(p\) 秩 1 | \(\langle O\rangle\)：推论 W3.6；秩 \(\ge2\)：定理 W3.2；秩 1：猜想 W3.8 | 前两者证明；秩 1 开放 |
| 2. 奇素数与 \(p=2\) 的对比 | 定理 5.1 第 3 步（除以 2）是唯一失败处；损失 \(\delta\in\{0,1,2\}\)（推论 W3.3）；扩张通过改善平方逼近修复它（\(\sqrt D\in L\) 时完全修复） | 证明 |
| 3. 半不变式控制稳定化的条件 | 模 2 秩 \(\ge2\)：\(\kappa_L=\nu_2\iff\sigma_D(L)\ge v(D)+2\)；总能在 \([L:\mathbb Q_2]\le2\) 达到 | 证明 |
| 4. 持久严格亏量 | 秩 \(\ge2\)：不存在；秩 1：无候选（证据） | 部分证明 |
| 5. 只做 2×2×2 | 遵守 | — |

---

## 7. 注 W3.7：\(p\) 奇的对照

\(p\) 奇时 4 是单位，定理 W3.1 的论证只给出 \(a\le\sigma_D(L)\)，而 \(\sigma_D(L)\ge v(D)\)（\(y=0\)），上界退化为 \(v(D)\)，没有障碍。第一阶段定理 5.1（`Week04/Theory.md` :: 定理 5.1）的证明在任意有限 \(L/\mathbb Q_p\)（\(p\) 奇）的 \(\mathcal O_L\) 上逐行成立：第 1 步只需 \(|\mathbb P^1(k_L)|\ge4>2\)；第 3 步除以 2 在 \(\mathcal O_L\) 中可行；第 4 步「迹为零的数量矩阵只有 0」只需剩余特征 \(\ne2\)。所以 \(p\) 奇、模 \(\pi\) 秩 \(\ge2\) 时 \(\kappa_L(T)=\nu_p(T)\) 对一切 \(L\)，没有扩张增益。增益现象是 \(p=2\) 特有的，来源正是平方逼近。（本注只做逐行核对，不另写脚本。）

---

## 8. 运算兼容性：一个否定性观察

亏量 \(\delta_L(D)=v(D)-U_L(D)\in[0,2]\) 只依赖 \(D\) 与 \(L\)（不依赖张量的其他信息）。它对 \(D\) 的乘法**不可加**：在 \(\mathbb Q_2\) 上，\(\delta(8)=2\)，而 \(\delta(64)=0\)（推论 W3.3）。所以「把 \(\kappa\) 写成 \(\mathrm{Det}\) 的可加函数」在 \(p=2\) 不可能，即使某种运算使超行列式相乘。张量积、直和把 2×2×2 变成 4×4×4，超出本周格式；那里是否有可用的半不变式（第一阶段引理 6.4 的 \(\mathrm{SL}_4^3\) 不变式）留给第四周的接口评估。本周**不构造**运算兼容的局部不变量。

---

## 9. 脚本与证据（`scripts/phase2_w3_check.py`）

| 部分 | 内容 | 类别 |
|---|---|---|
| (P) | \(\mathbb Z[b_{00},b_{01},b_{10},b_{11},c]\) 中：\(\mathrm{Det}(I,B)=(b_{00}-b_{11})^2+4b_{01}b_{10}=\operatorname{tr}^2-4\det\)；\(4\det(B-cI)=(\operatorname{tr}-2c)^2-\mathrm{Det}\) | EXACT EXHAUSTIVE（恒等式） |
| (K) | 推论 W3.3 与引理 W3.4 枚举一致：\(D\equiv0,1\bmod4\)，\(0<|D|\le2048\)，共 2048 个 | EXACT EXHAUSTIVE（有限范围；推论本身是 HAND PROOF） |
| (U) | 七个二次域上 \(U_L(8)=\min(\rho(L),3)\)（与第二周一致） | EXACT EXHAUSTIVE（引理 W3.4） |
| (C) | \(\mathbb Q_2\) 与七个二次域各 12 个随机的模 \(\pi\) 秩 \(\ge2\) 张量：按定理 W3.2 的六步构造 \(g\)；核对 \(g_k\in\mathrm{GL}_2(\mathcal O_L)\)、\(X=gT\)、\(\operatorname{trop}(X)=U_L(\mathrm{Det}\,T)\)、对偶权成立 | EXACT CERTIFICATE（逐实例；一般性由手写证明） |
| (S) | 随机 \(g\)：\(\operatorname{trop}(gT)\le U_L\)（秩 \(\ge2\) 与秩 1） | EXACT SAMPLE |
| (R) | 秩 1 张量的爬山搜索 | REPORT ONLY |

运行结果：`assertions: 2058 exhaustive + 576 certificate + 768 sample = 3402, failed: 0`。

算术：在分式域 \(\mathbb Q(\sqrt d)\)（或 \(\mathbb Q\)）中以 `Fraction` 坐标精确计算，\(v=v_2(N)/[L:\mathbb Q_2]\)；\(\mathcal O_L\) 中的元素以 \(v\ge0\) 判定（二次域 \(\mathcal O_L=\mathbb Z_2+\mathbb Z_2\omega\) 是赋值环）。只覆盖 \(\mathbb Q_2\) 与七个二次域；\(e_L\ge3\) 的域本周没有数值核对，结论只来自手写证明。

---

## 10. 不声称的内容

- 不声称新颖性；推论 W3.6 属经典算术字典。
- 模 \(\pi\) 秩 1 的情形（猜想 W3.8）开放；不把爬山证据写成定理。
- 推论 W3.5 第 3 条的 \(\kappa_2^\infty=\nu_2\) 只对模 2 秩 \(\ge2\) 的张量（及其 \(\pi\) 倍）成立；一般张量的第二层仍以第一周 C 层（独立审核中）为准。
- 只做 2×2×2、\(p=2\)；不推广到更大格式。
- 不涉及 RH、Weil 正性或「谱 = 零点」。\(Z(\beta)=\operatorname{tr}e^{-\beta H}=\zeta(\beta)\) 不意味着谱含零点信息。**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
- 外部 openai/math 的说法：外部声称，本项目未复核；本文不引用、不导入。外部 gain 是两种几何张量价格之差，不是 von Neumann 熵。
