# 第三阶段 第三周：张量积交互项的经典数据决定性（方向 B，目标 B1）

| 项 | 内容 |
|---|---|
| 状态 | 项目方手写，L0，**待第三周审核** |
| 准入 | 第二周审核（[`Audit/Phase3_Week2_Review.md`](../Audit/Phase3_Week2_Review.md)）批准第三周方向 B，**先收窄目标**：检查 \(\Gamma_p(T,U)\) 是否完全由经典数据决定。保持独立于 RH 主线的局部研究身份 |
| 计划基准 | `Plan/Phase3.md` §5 第三周（V2，`d5cfc1b`；B1/B2/B3 三选一、选定规则、失败判据、停止时限）、§3.3.1（R1-int–R3-int）、§1.2（已知部分照用） |
| **选定目标** | **B1（经典数据决定性）**。本周内不切换目标 |
| 块类与素数 | 块：\(\mathbb Z_p\) 系数、\(\mathrm{Det}\ne0\) 的 2×2×2 张量（含模 \(p\) 秩 1）。素数：**\(p\) 奇与 \(p=2\) 分别陈述、分别裁定**（沿用计划第二周的约定，一种情形的结论不替代另一种） |
| 目标陈述 | 对每个有限 \(L/\mathbb Q_p\)，存在 \(\Phi_L\) 使 \(\Gamma_L(T,U)=\Phi_L\bigl(I^+(T,L),I^+(U,L)\bigr)\)（计划 §3.3.1 R1-int 的第一种写法；取 \(L=\mathbb Q_p\) 即 \(\Gamma_p\)，并推出第二种写法） |
| 失败判据 | 找到同一经典数据下 \(\Gamma\) 不同的一对（须手写证明两侧的值）；或本周期结束时没有证明 |
| 停止时限 | 第三周这一个「提交—审核」周期，不延长 |
| 依赖 | 见 §1.1 依赖表 |
| 脚本 | `scripts/phase3_w3_check.py`（Python 3.8 标准库，不导入其他脚本，约 20 秒） |
| 新颖性 | 不申请。本周定理是已审核结论（W2.1、W4.6、W4.7、W4.9）的组合 |
| 约束 | 不写 Lean，不修改 ANTP-RH，不重启 R8 |

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。** 本文是局部 \(p\)-进张量结果，不构成 RH 的进展，不进入 RH 主线。不宣称新谱点、新乘积公式、Weil 正性或「谱 = 零点」；「Z(β)=tr e^{-βH}=ζ(β) 不意味着谱含零点信息」。外部 `openai/math` 内容：外部声称，本项目未复核；外部 gain 是两种几何张量价格之差，不是 von Neumann 熵。

---

## 0. 结论一览

记号：\(D_T=\mathrm{Det}\,T\)；\(\nu(T)=v_p(D_T)/4\)（命题 S0.3）；\(U_L(D)=U^{(p)}_L(D)=\min\bigl(v(D),\sigma_D(L)-2v(2)\bigr)\)（第二周 §0）；亏量 \(d_L(T):=\nu(T)-\kappa_L(T)=\bigl(v(D_T)-U_L(D_T)\bigr)/4\)；\(\Gamma_L(T,U)=\kappa_L(T\otimes U)-\kappa_L(T)-\kappa_L(U)\)。

| 编号 | 陈述 | 证据 |
|---|---|---|
| **定理 W3-1（\(p\) 奇：交互项消失）** | \(p\) 奇，一切有限 \(L/\mathbb Q_p\)，一切块 \(T,U\)：\(\kappa_L(T\otimes U)=\nu(T)+\nu(U)\)，\(\Gamma_L(T,U)=0\)；\(\kappa_L(T\oplus U)=\frac12(\nu(T)+\nu(U))\) | HAND PROOF；逐实例 EXACT CERTIFICATE |
| 推论 W3-1′ | \(p\) 奇时 B1 成立，\(\Phi_L\equiv0\)：**R1-int**。第二阶段问题 W4.12 对 \(p\) 奇的一切非退化块（含秩 1）与一切 \(L\) 成立 | HAND PROOF |
| **定理 W3-2（\(p=2\)：零亏量类）** | \(p=2\)，\(L\) 有限，\(d_L(T)=d_L(U)=0\)（即 \(\sigma_{D_T}(L)\ge v(D_T)+2\)，\(U\) 同）：\(\Gamma_L(T,U)=0\)，\(\kappa_L(T\oplus U)=\frac12(\nu(T)+\nu(U))\)。\(L=\mathbb Q_2\) 时条件即两块都满足引理 W2.8 的判据 | HAND PROOF；逐实例 EXACT CERTIFICATE |
| 命题 W3-3（\(p=2\)：数据区间） | 一切 \(L\)、一切块：\(0\le\Gamma_L(T,U)\le d_L(T)+d_L(U)\)；两端都是 \(I^+(\cdot,L)\) 的函数 | HAND PROOF |
| **定理 W3-4（\(p=2\)：与 \(S_K\) 的交互项下界）** | \(K\) 为六个分歧二次域之一（Eisenstein 基 \(1,\pi\)），\(S_K\) 为结构张量：\(\kappa_2(T\otimes S_K)\ge\frac14\bigl(U_K(D_T)+1\bigr)\)，从而 \(\frac14\bigl(U_K(D_T)-U_2(D_T)\bigr)\le\Gamma_2(T,S_K)\le d_2(T)+d_2(S_K)\)。特别地，\(U_K(D_T)>U_2(D_T)\) 时严格超可加 | HAND PROOF；84 个实例的 EXACT CERTIFICATE |
| 结论 W3-5（B1 在 \(p=2\) 的状态） | **本周期未完成**：有亏量的块对上 \(\Gamma_L\) 只确定到区间；该类包含第二阶段开放的 W4.11（\(T_2\otimes T_2\)）与 W4.12（\(T_2\oplus T_2=T_2\otimes\mathrm{GHZ}\)）。未找到反例；在现有工具下也不可能得到反例（§5.2） | 开放；卡点见 §5 |

**一句话.** \(p\) 奇时交互项恒为零（交互项坍缩，R1-int）；\(p=2\) 时在两块都没有亏量的类上也恒为零，一般情形被夹在两个经典数据函数之间，下界在许多情形严格为正，但精确值需要 4×4×4 张量的新上界，本周期没有得到。

**对审核建议的回答.** 审核要求「检查 \(\Gamma_p(T,U)\) 是否完全由两块张量的经典数据及其张量积后的经典数据决定」。按计划 §3.3.1，比较只针对**块**的冻结数据；积格式（4×4×4）的经典数据本阶段未冻结，本文不使用。\(p\) 奇与 \(p=2\) 零亏量类的回答是「**是**，且只需块的数据（\(\Phi\equiv0\)）」；\(p=2\) 有亏量类的回答是「**尚未判定**」。本文没有按联合 LP 对偶路线（B3）寻找反例：审核把它列为「若答案为否」之后的步骤，而本周没有得到「否」；计划也规定周内不切换目标。

---

## 1. 记号与已用结果

块 \(T,U\in\mathbb Z_p^{2\times2\times2}\)，\(D_T D_U\ne0\)；\(T\otimes U\)、\(T\oplus U\) 为 4×4×4（索引 \((2a+a',2b+b',2c+c')\) 与块对角）；\(G_4=\prod_k\mathrm{GL}_4\)。\(L/\mathbb Q_p\) 有限，\(v(p)=1\)。

### 1.1 依赖表

| 结果 | 内容 | 素数 | 系数 | 任意有限 \(L\) | 审核记录 |
|---|---|---|---|---|---|
| 第三阶段 定理 W2.1 | \(\kappa_L(T)=U_L(D_T)/4\)，由显式 \(g\in G(\mathcal O_L)\) 取到 | 一切 | \(\mathcal O_L\) | 是 | `Audit/Phase3_Week2_Review.md`（A−） |
| 第三阶段 引理 W2.8 | \(L/\mathbb Q_2\) 非分歧：\(\sigma_D(L)\ge v(D)+2\iff v(D)\) 偶且 \(D/2^{v(D)}\equiv1\pmod4\) | \(p=2\) | \(D\in\mathbb Z_2\) | 非分歧 \(L\) | 同上 |
| 第零步 命题 S0.3 | \(\nu=v(\mathrm{Det})/4\) | 一切 | \(\mathbb Z_p\) | — | `Audit/Phase2_Step0_Review.md`（A−） |
| 第零步 引理 S0.4 | \(\mathrm{Det}\equiv S^2\pmod 4\)（恒等式） | 一切 | 任意交换环 | — | 同上 |
| 第二阶段 命题 W4.6 | \(m_L(X\otimes Y)=m_L(X)+m_L(Y)\)，\(m_L(X\oplus Y)=\frac12(m_L(X)+m_L(Y))\)；故 \(\kappa_L(T\otimes U)\ge\kappa_L(T)+\kappa_L(U)\)，\(\kappa_L(T\oplus U)\ge\frac12(\kappa_L(T)+\kappa_L(U))\) | 一切 | \(\mathcal O_L\) | 是 | `Audit/Phase2_Week4_Review.md`（W4.1–W4.10 通过） |
| 第二阶段 定理 W4.7 | 一切 \(g\in G_4(\mathcal O_L)\)：\(m_L(g(T\otimes U))\le\nu(T)+\nu(U)\)，\(m_L(g(T\oplus U))\le\frac12(\nu(T)+\nu(U))\) | 一切 | 块为 \(\mathbb Z_p\) 系数 | 是 | 同上 |
| 第二阶段 定理 W4.9 | \(K=\mathbb Q_p(\pi)\)，\(\pi\) 为 \(e\) 次 Eisenstein 多项式之根：\(\kappa_p(T\otimes S_K)\ge\kappa_K(T)+\frac{e-1}{2e}\)（任意格式的整张量 \(T\)） | 一切 | \(\mathbb Z_p\) | 只对基域 \(\mathbb Q_p\) 陈述；\(K\) 须完全分歧、取 Eisenstein 基 | 同上 |
| 第三阶段第一周 \(I,I^+,I^+_{\mathrm{all}}\) | 冻结的经典数据（计划 §3.2，D1–D6） | 一切 | \(\mathbb Z_p\) | — | `Audit/Phase3_Week1_Review.md`（A−） |

W4.6、W4.7、W4.9 的证明用到线性规划强对偶（第一周 E7 核验表 E7-7，出处核验待完成）与 Farkas 引理（同类经典输入，E7 表未单列，出处同样待核验）；本文不引入其他外部输入。

### 1.2 两个简单事实

**引理 W3-0（对称性）.** \(\kappa_L(T\otimes U)=\kappa_L(U\otimes T)\)，\(\Gamma_L(T,U)=\Gamma_L(U,T)\)。
*证明.* 令 \(P\) 为 \(\{0,1,2,3\}\) 上的置换 \(2a+a'\mapsto2a'+a\) 的置换矩阵，\(P\in\mathrm{GL}_4(\mathbb Z)\)。\((P,P,P)\cdot(T\otimes U)=U\otimes T\)，而 \(G_4(\mathcal O_L)\) 的作用保持 \(\kappa_L\)。∎

**引理 W3-0′（\(p=2\) 的可实现性）.** 对 \(T\in\mathbb Z_2^{2\times2\times2}\)，\(\mathrm{Det}\,T\equiv0\) 或 \(1\pmod4\)；反之每个 \(D\equiv0,1\pmod4\)、\(D\ne0\) 都是某个块的超行列式。
*证明.* 由引理 S0.4，\(\mathrm{Det}\,T\equiv S^2\pmod4\)，而平方模 4 为 0 或 1。反之取 \(h\in\{0,1\}\)，\(h^2\equiv D\pmod4\)，正规形 \(N(1,1,(D-h^2)/4,h)\) 的超行列式为 \(h^2+4\cdot(D-h^2)/4=D\)（第二周引理 W2.6）。∎

（因此 \(U_2(D_T)\ge0\)：\(\sigma_{D_T}(\mathbb Q_2)\ge2\)。脚本 (D) 对模 4 的全部 \(4^8\) 个张量核对 \(\mathrm{Det}\bmod4\in\{0,1\}\)。）

---

## 2. \(p\) 奇：交互项消失

**定理 W3-1.** 设 \(p\) 奇，\(L/\mathbb Q_p\) 有限，\(T,U\in\mathbb Z_p^{2\times2\times2}\)，\(D_TD_U\ne0\)。则
\[
\kappa_L(T\otimes U)=\nu(T)+\nu(U),\qquad \kappa_L(T\oplus U)=\tfrac12\bigl(\nu(T)+\nu(U)\bigr),\qquad \Gamma_L(T,U)=0 .
\]
*证明.* 由定理 W2.1（\(p\) 奇，\(U_L(D)=v(D)\)），\(\kappa_L(T)=v(D_T)/4=\nu(T)\)，且由显式 \(g\in G(\mathcal O_L)\) 取到；\(U\) 同，取 \(g'\)。
下界：\(g\otimes g'=(g_k\otimes g'_k)_k\in G_4(\mathcal O_L)\)（Kronecker 积，行列式 \((\det g_k)^2(\det g'_k)^2\) 为单位），\((g\otimes g')(T\otimes U)=gT\otimes g'U\)；由命题 W4.6 (a)，\(m_L(gT\otimes g'U)=m_L(gT)+m_L(g'U)=\nu(T)+\nu(U)\)。所以 \(\kappa_L(T\otimes U)\ge\nu(T)+\nu(U)\)。直和用块对角的 \(g\oplus g'\) 与 W4.6 (b)，得 \(\kappa_L(T\oplus U)\ge\frac12(\nu(T)+\nu(U))\)。
上界：定理 W4.7 对一切 \(g\in G_4(\mathcal O_L)\) 给出相反的不等式；取上确界。
最后，\(\Gamma_L(T,U)=\nu(T)+\nu(U)-\nu(T)-\nu(U)=0\)。∎

**推论 W3-1′.** (1) \(p\) 奇时 B1 成立，\(\Phi_L\equiv0\)（与 \(L\) 无关），评级 **R1-int**；交互项不含任何经典数据之外的信息，且连块的数据也不需要。(2) 第二阶段问题 W4.12（有限层直和 \(\kappa_L(T\oplus U)=\frac12(\kappa_L(T)+\kappa_L(U))\)）对 \(p\) 奇的一切非退化块（含模 \(p\) 秩 1）与一切 \(L\) 成立。(3) \(\kappa_L\) 在 \(\otimes\) 下可加、在 \(\oplus\) 下取平均，数值上等于超行列式的乘法性（\(v(D_T)+v(D_U)\)），与推论 W4.8 的边界说明同理，不产生超出不变式赋值的局部信息。

推论 W4.8 第 2 条已对「两块模 \(p\) 秩 \(\ge2\)」的情形给出 \(\Gamma_p=0\)；本定理去掉秩的条件并推广到一切 \(L\)，新增的输入只有定理 W2.1。

---

## 3. \(p=2\)：零亏量类与数据区间

**定理 W3-2.** 设 \(p=2\)，\(L/\mathbb Q_2\) 有限，块 \(T,U\) 满足 \(d_L(T)=d_L(U)=0\)，即 \(\sigma_{D_T}(L)\ge v(D_T)+2\) 且 \(\sigma_{D_U}(L)\ge v(D_U)+2\)。则 \(\Gamma_L(T,U)=0\)，\(\kappa_L(T\otimes U)=\nu(T)+\nu(U)\)，\(\kappa_L(T\oplus U)=\frac12(\nu(T)+\nu(U))\)。
*证明.* 由定理 W2.1，\(\kappa_L(T)=U_L(D_T)/4=v(D_T)/4=\nu(T)\)，由显式 \(g\) 取到；其余同定理 W3-1 的证明。∎

**适用情形.** (a) \(L=\mathbb Q_2\)（或任一非分歧 \(L\)）：由引理 W2.8，条件即「\(v_2(D_T)\) 为偶数且 \(D_T/2^{v_2(D_T)}\equiv1\pmod4\)」，\(U\) 同。(b) \(L\supseteq\mathbb Q_2(\sqrt{D_T},\sqrt{D_U})\)：\(\sigma=+\infty\)，条件自动成立（与推论 W4.8 第 1 条一致）。在零亏量类上 B1 成立，\(\Phi_L\equiv0\)，**R1-int**。

**命题 W3-3（数据区间）.** 设 \(p=2\)，\(L\) 有限，\(T,U\) 为任意块。则
\[
0\ \le\ \Gamma_L(T,U)\ \le\ d_L(T)+d_L(U)=\tfrac14\bigl(v(D_T)-U_L(D_T)\bigr)+\tfrac14\bigl(v(D_U)-U_L(D_U)\bigr),
\]
\[
0\ \le\ \kappa_L(T\oplus U)-\tfrac12\bigl(\kappa_L(T)+\kappa_L(U)\bigr)\ \le\ \tfrac12\bigl(d_L(T)+d_L(U)\bigr).
\]
两端都只依赖 \(v(D)\) 与 \(\sigma_D(L)\)，是 \(I^+(\cdot,L)\) 的函数。
*证明.* 下界：命题 W4.6。上界：定理 W4.7 给出 \(\kappa_L(T\otimes U)\le\nu(T)+\nu(U)\)，再减去 \(\kappa_L(T)+\kappa_L(U)=\frac14(U_L(D_T)+U_L(D_U))\)（定理 W2.1）。直和同理。∎

**注.** 命题 W3-3 说明 B1 在 \(p=2\) 的全部未决内容都在有亏量的块对上，且 \(\Gamma_L\le d_L(T)+d_L(U)\le1\)（\(4d_L\le2\)，第二周推论 W2.5 第 1 条）。

---

## 4. \(p=2\)：与分歧二次域结构张量的交互项

六个分歧二次域 \(K=\mathbb Q_2(\sqrt d)\)，\(d\in\{2,-2,6,-6,-1,3\}\)；\(\pi=\sqrt d\)（\(d=\pm2,\pm6\)，Eisenstein 多项式 \(x^2-d\)）或 \(\pi=1+\sqrt d\)（\(d=-1,3\)，\(x^2-2x+1-d\)），\(\mathcal O_K=\mathbb Z_2[\pi]\)。\(S_K\) 为 \(\mathcal O_K\) 在基 \(1,\pi\) 下的结构张量（第二阶段推论 W4.10 的记号）。

**引理 W3-4a.** \(\mathrm{Det}\,S_K=\mathrm{disc}(1,\pi)=(\pi-\pi')^2=4d\)；\(v_2(\mathrm{Det}\,S_K)=3\)（\(d=\pm2,\pm6\)）或 \(2\)（\(d=-1,3\)）；\(U_2(4d)=1\)，所以 \(\kappa_2(S_K)=\frac14\)，\(d_2(S_K)=\frac12\) 或 \(\frac14\)。
*证明.* 超行列式等于判别式由脚本 (D) 对六个 \(K\) 精确核对（\(\pi-\pi'=2\sqrt d\)）。\(U_2(4d)\)：\(y\) 为奇数时 \(v(4d-y^2)=0\)。\(y=2y'\) 时 \(4d-y^2=4(d-y'^2)\)。\(d=\pm2,\pm6\)：\(y'\) 奇则 \(d-y'^2\) 为奇数，赋值和为 2；\(y'\) 偶则 \(v(d-y'^2)=1\)，和为 3。\(d=-1,3\)：\(y'\) 奇则 \(d-y'^2\equiv2\pmod 8\)（\(y'^2\equiv1\)），和为 3；\(y'\) 偶则 \(d-y'^2\) 为奇数，和为 2。所以 \(\sigma_{4d}(\mathbb Q_2)=3\)，\(U_2(4d)=\min(v(4d),1)=1\)。由定理 W2.1，\(\kappa_2(S_K)=\frac14\)。∎

\(K=\mathbb Q_2(\sqrt2)\) 时 \(S_K\) 在腿 1、2 上交换指标即 \(T_2\)（第二阶段推论 W4.10；脚本 (D) 复核）。

**定理 W3-4.** 对一切块 \(T\in\mathbb Z_2^{2\times2\times2}\)，\(D_T\ne0\)，与上述六个 \(K\)：
\[
\kappa_2(T\otimes S_K)\ \ge\ \tfrac14\bigl(U_K(D_T)+1\bigr),\qquad
\tfrac14\bigl(U_K(D_T)-U_2(D_T)\bigr)\ \le\ \Gamma_2(T,S_K)\ \le\ d_2(T)+d_2(S_K).
\]
特别地，若 \(U_K(D_T)>U_2(D_T)\)（即 \(\kappa_K(T)>\kappa_2(T)\)），则 \(\kappa_2(T\otimes S_K)>\kappa_2(T)+\kappa_2(S_K)\)。
*证明.* \(K/\mathbb Q_2\) 完全分歧，\(e=2\)，由 Eisenstein 多项式生成并取基 \(1,\pi\)，满足定理 W4.9 的前提；\(T\) 是 \(\mathbb Z_2\) 系数的整张量。W4.9 给出 \(\kappa_2(T\otimes S_K)\ge\kappa_K(T)+\frac14\)。由定理 W2.1（\(L=K\)，\(T\in\mathbb Z_2^{2\times2\times2}\subseteq\mathcal O_K^{2\times2\times2}\)），\(\kappa_K(T)=U_K(D_T)/4\)。减去 \(\kappa_2(T)=U_2(D_T)/4\)（W2.1）与 \(\kappa_2(S_K)=\frac14\)（引理 W3-4a）得下界；上界是命题 W3-3。最后一句：\(U_K(D_T)>U_2(D_T)\) 时下界为正。∎

**与第二阶段的关系.** 推论 W4.10 的条件「\(\kappa_K(T)>\kappa_2(T)\)」原是对每个 \(T\) 单独验证的假设（第二阶段只对 \(T_2\)、\(S_{\mathbb Q_2(i)}\) 写出）。由定理 W2.1，它变成 \(D_T\) 的显式条件 \(U_K(D_T)>U_2(D_T)\)，对一切块成立。脚本 (D) 列出可实现的 \(D\in\{1,5,4\cdot\{1,3,5,7\},16\cdot\{1,3,5,7\},8\cdot\{1,3,5,7\},32\cdot\{1,3,5,7\}\}\) 的下端点：\(D\) 满足引理 W2.8 判据时为 0；\(D=4u\)（\(u\equiv3\pmod4\)）及其 4 倍时为 \(\frac18\)（\(d=\pm2,\pm6\)）或 \(\frac14\)（\(d=-1,3\)）；\(v(D)\) 为奇数时为 \(\frac18,\frac38,\frac12\)，取决于 \(D\) 与 \(d\) 的平方类。

**例.** \(T_2\otimes T_2=T_2\otimes S_{\mathbb Q_2(\sqrt2)}\)（第二个因子在腿 1、2 上交换指标）：\(\Gamma_2(T_2,T_2)\in[\frac12,1]\)，即 \(\kappa_2(T_2\otimes T_2)\in[1,\frac32]\)（与推论 W4.10 相同）。\(T_2\otimes S_{\mathbb Q_2(i)}\)：\(\Gamma_2\in[\frac18,\frac34]\)，即 \(\kappa_2\in[\frac58,\frac54]\)。\(\mathrm{GHZ}\otimes S_K\cong S_K\oplus S_K\)：\(\Gamma_2(\mathrm{GHZ},S_K)\in[0,d_2(S_K)]\)。

**对称性的一致性核对.** 由引理 W3-0，对 \(T=S_{K'}\)、\(U=S_K\)，两个下界 \(U_K(\mathrm{Det}\,S_{K'})\) 与 \(U_{K'}(\mathrm{Det}\,S_K)\) 都可用。脚本 (D) 核对六个域的全部 36 个有序对上二者相等，所以交换因子不给出更好的下界；也说明定理 W3-4 的下界与对称性相容。

**证书.** 脚本 (R) 对 14 个块（\(T_2\)、\(\mathrm{GHZ}\)、六个 \(S_{K'}\)、非分歧的 \(S_{\mathbb Z_2[\zeta_3]}\)、三个随机秩 1、两个随机秩 \(\ge2\)）与六个 \(K\) 共 84 个实例：用定理 W2.1 的构造得 \(g\in G(\mathcal O_K)\)，精确 LP 核对 \(m_K(gT)=U_K(D_T)/4\)；构造 \(G\in G_4(\mathbb Z_2)\)（\(z\mapsto[z]^{\mathsf T}\) 或 \([z]\)），核对 \(R(gT)=G\cdot(T\otimes S_K)\)；精确 LP 核对 \(m_2(R(gT))\ge\frac14(U_K(D_T)+1)\) 且 \(\le\nu(T)+\nu(S_K)\)。其中 48 个实例的下端点严格为正。84 个实例中 \(m_2(R(gT))\) 都恰好等于下界；这只是轨道中一个特定张量的值，**不是** \(\kappa_2\) 的上界信息，不作为任何猜想的证据。

---

## 5. B1 在 \(p=2\) 有亏量类上的状态

### 5.1 未完成的部分

设 \(\mathcal D_L\) 为「至少一块在 \(L\) 上有正亏量」的块对。在 \(\mathcal D_L\) 上，本周只得到命题 W3-3 的区间与定理 W3-4 的下界。\(\mathcal D_{\mathbb Q_2}\) 包含第二阶段的两个开放问题：
- \((T_2,T_2)\)：\(\Gamma_2\in[\frac12,1]\)；精确值即猜想 W4.11 在 \(T=T_2\)、\(K=\mathbb Q_2(\sqrt2)\) 的特例。
- \((T_2,\mathrm{GHZ})\)：\(T_2\otimes\mathrm{GHZ}\) 与 \(T_2\oplus T_2\) 相差各腿同一个指标置换，\(\Gamma_2(T_2,\mathrm{GHZ})=\kappa_2(T_2\oplus T_2)-\frac14\in[0,\frac12]\)；精确值即问题 W4.12 的特例。

所以 B1 在 \(p=2\) 的完整解决至少要回答 W4.11 与 W4.12 的这两个特例。按失败判据，**B1 在 \(p=2\) 本周期没有证明**。

### 5.2 为什么现有工具既不能证明也不能否定

- **经典数据纤维不止一个轨道.** \(I^+_{\mathrm{all}}\) 不分类 \(G(\mathbb Z_2)\)-轨道：\(A=e_{000}+8e_{111}\) 与 \(B=N(2,2,4,0)=e_{000}+2e_{011}+2e_{101}+4e_{110}\) 的超行列式都是 64，模 2 秩都是 1，容量都是 0，所以 \(I^+_{\mathrm{all}}(A)=I^+_{\mathrm{all}}(B)\)；但腿 1 展平的 2×4 矩阵的 2×2 子式的最小赋值分别为 3 与 1，这是 \(G(\mathbb Z_2)\) 与单位标量下的不变量，所以二者不等价（脚本 (D)）。因此 B1 不是同义反复：\(\Gamma\) 是轨道的函数，但未必是 \(I^+_{\mathrm{all}}\) 的函数。（这一对在 \(\mathbb Q_2\) 上零亏量，\(\Gamma\) 与零亏量块配对时为 0，本身不构成分叉。）
- **否定需要新的上界.** 否定 B1 要对同一纤维中的两对证明 \(\Gamma\) 的精确值且不同。在 \(\mathcal D_L\) 上，现有唯一的上界是 W4.7 的 \(\nu(T)+\nu(U)\)；所以一对的 \(\Gamma\) 能被精确确定，只有当某个下界证书达到 \(\nu(T)+\nu(U)\)，此时 \(\Gamma=d_L(T)+d_L(U)\)，是数据的函数。两对都这样确定时 \(\Gamma\) 相等。因此在现有工具下不可能得到反例；任何反例都需要至少一对的、低于 \(\nu\) 的 4×4×4 上界。
- **证明也需要新工具.** 证明 B1 要么对 \(\mathcal D_L\) 给出低于 \(\nu\) 的上界（第二阶段 W4.11、W4.12 的卡点：4×4×4 上没有类似引理 S0.4 的障碍恒等式），要么证明下界总能达到 \(\nu\)（即 \(\Gamma=d_L(T)+d_L(U)\)）。后者与第二阶段的爬山记录（REPORT ONLY：\(T_2\otimes T_2\) 停在 1，\(T_2\oplus T_2\) 停在 \(\frac14\)）不一致，本周没有尝试。
- **单腿收缩的尝试（记录，未成功）.** 对 \(X=g(T\otimes U)\) 与对偶权 \(y\)，沿一条腿收缩得到四次型 \(q(w)=\det\sum_cw_cX_{\cdot\cdot c}\)，可得 \(4m_L(X)\le v(q(w'))\)（\(w'\) 取遍一个协体积为 0 的格）。对 2×2×2 的 \(T_2\)，同一论证给出 \(\kappa_2(T_2)\le\frac14\)。但对 \(T_2\otimes T_2\)，\(q\) 是两个二元范数型之积，因 \(\mathbb Q_2(\sqrt2)\otimes\mathbb Q_2(\sqrt2)\) 分裂而在一个二维子空间上恒为零，基向量求和的估计退化；格上的混合估计本周没有完成。只作为卡点记录，不作为结论。

### 5.3 若 W4.11 的扩张形式成立

由定理 W2.1，猜想 W4.11 的右边 \(\kappa_K(T)+\frac14\) 变成 \(\frac14(U_K(D_T)+1)\)。若它对一切块（不只秩 \(\ge2\)）成立，则 \(\Gamma_2(T,S_K)=\frac14(U_K(D_T)-U_2(D_T))\)，是 \(I^+_{\mathrm{all}}(T)\) 与 \(K\) 的函数，与 B1 相容。这只是条件陈述；W4.11 仍开放，本文不把它当作已证事实。

---

## 6. 评级、停止条件与路线

| 子类 | B1 | 评级（计划 §3.3.1） |
|---|---|---|
| \(p\) 奇，一切块，一切 \(L\) | 成立，\(\Phi_L\equiv0\)（定理 W3-1） | **R1-int** |
| \(p=2\)，两块在 \(L\) 上零亏量 | 成立，\(\Phi_L\equiv0\)（定理 W3-2） | **R1-int** |
| \(p=2\)，至少一块有亏量 | 未判定；区间与显式正下界（命题 W3-3、定理 W3-4） | 不评级；没有 R2-int 候选（没有经手写证明的纤维内分叉） |

- **失败判据.** \(p\) 奇：未触发（B1 已证）。\(p=2\)：「本周期结束时没有证明」触发，限于有亏量类。
- **停止条件二.** 条件是「所选目标不能完成，且只有孤立的超可加例子、没有统一定理或可检验分类」。本周 \(p=2\) 的目标未完成，但有统一定理（W3-2、W3-3、W3-4）与可检验的严格超可加判据（\(U_K(D_T)>U_2(D_T)\)），不是只有孤立例子。**提请审核裁定**：建议把方向 B 在 \(p=2\) 有亏量类上记为开放并停止，不扩大计算，不在第三阶段内转入 B2 或 B3。
- **B3 的线索（只记录）.** 定理 W3-4 给出相对可加基准 (a) 的、由显式整基变换实际取到的严格增益（\(\Gamma_2(T,S_K)>0\)）。但下端点是经典数据的函数，不构成反坍缩；按计划只有 R2-int 之后才谈 R3-int，所以这不是 R3-int 候选，也不是 R4 的输入。
- **RH 主线：不进入.** 本周没有候选整数、没有 (IC) 实例、没有 S6/S8/S10 的内容。交互项在 \(p\) 奇时恒为零、在 \(p=2\) 时被经典数据夹住，都不提供 RH 所需的共同整数候选或独立的阿基米德小性。R8 不重启，不修改 ANTP-RH。
- **E7.** 本周只用已审核的项目内结论（§1.1）；其中 W4.6、W4.7、W4.9 所依赖的线性规划对偶（E7-7）与 Farkas 引理的出处核验仍待完成。没有使用未核验的新外部输入。

**提请审核决定.**
1. 是否确认 \(p\) 奇的 B1（R1-int）与 \(p=2\) 零亏量类的 B1（R1-int），以及推论 W3-1′ 对问题 W4.12 的 \(p\) 奇部分的解决。
2. \(p=2\) 有亏量类：是否按停止条件二把方向 B 在该类上记为开放并停止。
3. 是否按计划进入第四周 4a（一般格式的检查点：选格式、核对不变式环、冻结 \(I\)、\(I^+\)，在任何新计算之前提交审核）。

---

## 7. 脚本 `scripts/phase3_w3_check.py`

| 部分 | 内容 | 证据类别 |
|---|---|---|
| (D) | 六个 \(S_K\)：\(\mathrm{Det}=4d\)，\(U_2=1\)，\(\kappa_2(S_K)=\frac14\)；\(S_{\mathbb Q_2(\sqrt2)}\) 交换指标即 \(T_2\)；模 4 的 \(4^8\) 个张量 \(\mathrm{Det}\bmod4\in\{0,1\}\)；36 个有序对 \(U_K(\mathrm{Det}\,S_{K'})=U_{K'}(\mathrm{Det}\,S_K)\)；纤维例子 \(e_{000}+8e_{111}\) 与 \(N(2,2,4,0)\)；可实现 \(D\) 的定理 W3-4 下端点表（引理 W3.4 模数内的枚举） | EXACT EXHAUSTIVE |
| (O) | \(p\) 奇：\(\mathbb Q_3,\mathbb Q_5,\mathbb Q_7,\mathbb Q_3(\sqrt{-1}),\mathbb Q_5(\sqrt5)\) 各 6 对块（秩 1 与秩 \(\ge2\) 混合）：W2.1 构造的 \(g,g'\)，精确 LP 得 \(m(gT)=\nu(T)\)、\(m(g'U)=\nu(U)\)、\(m(gT\otimes g'U)=\nu(T)+\nu(U)\)、\(m(gT\oplus g'U)=\frac12(\nu(T)+\nu(U))\)；每域第一对另核对 \(gT\otimes g'U=(g\otimes g')(T\otimes U)\)，\(g\otimes g'\in G_4(\mathcal O_L)\) | EXACT CERTIFICATE（逐实例；配合定理 W4.7 即得该对 \(\Gamma_L=0\)） |
| (Z) | \(p=2\) 零亏量类：\(\mathbb Q_2,\mathbb Q_2(\sqrt{-3}),\mathbb Q_2(\sqrt2)\) 各 4 对，同 (O) | EXACT CERTIFICATE |
| (R) | 84 个 (块, \(K\)) 实例，见 §4「证书」 | EXACT CERTIFICATE |
| (H) | 限制标量的约定：随机 \(g\in\mathrm{GL}_2(\mathcal O_K)^3\)、随机 \(X\)，\(R(gX)=G\cdot R(X)\)，\(G\in G_4(\mathbb Z_2)\)，18 例 | EXACT SAMPLE |

合计 180 + 2226 + 18 = 2424 项，0 失败。没有 REPORT ONLY 项；§5.2 的单腿收缩尝试只是手算，不在脚本中。

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
