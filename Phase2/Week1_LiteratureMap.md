# 第二阶段 第一周：Burnol–Maculan 文献对应表

| 项 | 内容 |
|---|---|
| 依据 | `Plan/Phase2.md` 观察 3.5 与第一周第 5 条（正式交付，C 层）；第零步审核：须写清经典理论是否已解决第二层 |
| 状态 | 项目方核对，L0。**第一周审核（`Audit/Phase2_Week1_Review.md`）：C 层暂缓通过**（R1、R4 基本通过须补充；R2 须补证；R3 未通过）。补证见 **`Phase2/Week1_LiteratureMap_Addendum.md`（待审核）**：§3 第 3 步的定理 1.16 + 1.17 路线**未闭合，已放弃**，改用推论 4.10 + 定理 4.9 + 引理 4.12 + Kempf 定理 1.4；§3 第 1、2 步与第 4 步 (a) 由补充报告 §2、§3、§5 取代，第 2 步对 Proj 的显式描述撤回。本文正文保留提交时的原样，阅读时以补充报告为准 |
| 核对范围 | 只核对**陈述与假设**；文献中的证明不复核。推导部分（§3）是本项目的 L0 证明 |
| 结论 | **经推导适用（待审核，不升级）**：对一切 \(T\in\mathbb Z_p^N\)、\(\nu_p(T)<\infty\)，\(\kappa_p^\infty(T)=\nu_p(T)\)。第二层若获批，是经典理论（按补充报告：Maculan 第 3 章推论 4.10、定理 4.9、引理 4.12，加 Kempf 定理 1.4）加本项目规范化推导的结果，**不列为本项目的发现**。获批前第二周不得采用这一结论 |

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。** 本表只涉及局部算术几何不变量论。

---

## 1. 核对过的文献与位置

| 文献 | 核对的内容 | 状态 |
|---|---|---|
| M. Maculan, *Diophantine applications of geometric invariant theory*, Mém. SMF 152 (2017)，DOI 10.24033/msmf.460 | **第 3 章**（Kempf–Ness theory in non-archimedean geometry）：§1.8 定理 1.13、注 1.14、注 1.15、定理 1.16、定理 1.17（pp. 75–76）；§4.1.3 整模型的扩展度量（pp. 103–104）；§4.2 定理 4.6（p. 105）；§4.3 定义 4.7、4.8，定理 4.9，推论 4.10，定理 4.11（pp. 106–108） | 陈述逐字读过（SMF 版文本）；证明未复核 |
| M. Maculan, *Height on GIT quotients and Kempf-Ness theory*, arXiv:1411.6786（2014） | 上书第 3 章内容的预印本版本（摘要：推广 Burnol 的构造，在 Berkovich 框架下建立 Kempf–Ness 理论以证明 Burnol 公式） | 书目已核对；编号以 SMF 版为准 |
| J.-F. Burnol, *Remarques sur la stabilité en arithmétique*, IMRN 1992, no. 6, 117–127 | Prop. 1（\(\mathbb Q_p\) 有限扩张上射影空间情形极小点的存在）、Prop. 5（基本公式取等号） | **原文未读**，只按 Maculan 的转述（推论 4.10 之后一段）；不计入结论 |

**编号更正.** 第一阶段 `Week04/Literature.md` §1.1 把定理 4.9、推论 4.10 记为「第 4 章」。SMF 版中它们在**第 3 章 §4**（§4.3，pp. 106–107）。第一阶段文档不改动，更正记在此处与 §5。

---

## 2. 对应表

每条原文结论按计划第一周第 5 条的六个核对项目填写。记号：\(k\) 为完备非阿基米德域，\(k^\circ\) 为其整数环；\(\mathcal X\)、\(\mathcal G\)、\(\mathcal L\) 为 \(k^\circ\) 上的整模型，\(X,G,L\) 为一般纤维；\(\pi:X^{ss}\to Y\) 为范畴商；\(M_D\) 为 \(Y\) 上满足 \(\pi^*M_D\cong L^{\otimes D}|_{X^{ss}}\) 的丰沛线丛（\(D\) 充分可除）；\(\|t\|_{M_D}(y)=\sup_{\pi(x)=y}\|\pi^*t\|_{L^{\otimes D}}(x)\)（§1.8 的定义）。

本项目的对应：\(k=\mathbb Q_p\)，\(k^\circ=\mathbb Z_p\)；\(\mathcal X=\mathbb P(V)\)，\(V=\mathbb Z_p^N\)（张量空间）；\(\mathcal L=\mathcal O(1)\)；\(\mathcal G=\prod_k\mathrm{SL}_{n_k,\mathbb Z_p}\)（分裂约化 \(\mathbb Z_p\)-群）逐腿线性作用；\(\Omega=\mathbb C_p\)。

| 原文 | 全部假设 | 赋值规范化 | 作用群 | 不变量 | 取上确界的域 | 结论等级 |
|---|---|---|---|---|---|---|
| **定理 1.17**（cf. 定理 4.11）：\(\|t\|_{\mathcal M_D}(y)=\sup_{\pi(x)=y}\|\pi^*t\|_{L^{\otimes D}}(x)\)，左边是整模型 \(\mathcal M_D\) 的度量，上确界取遍纤维中的 \(K\)-点 | \(k\) 是 \(\mathbb Q_p\) 的有限扩张或 \(F((t))\)；\(K\) 是 \(k\) 的代数闭包的完备化；注 1.15 的整模型设置（\(\mathcal X\) 射影、\(\mathcal G\) 约化 \(k^\circ\)-群、\(\mathcal L\) 丰沛且 \(\mathcal G\)-线性化）；\(D\) 充分可除 | 任意绝对值 \(|\cdot|\)；等式两边对 \(|\cdot|\) 齐次，取 \(v=-\log_p|\cdot|\)、\(v(p)=1\) 无影响 | \(\mathcal G=\prod\mathrm{SL}_{n_k}\) 满足（约化、\(\mathcal O(1)\) 由线性作用线性化） | 左边由整模型 \(\mathcal M_D\) 决定，即由 \(\mathbb Z_p\) 上的不变式 \(A^{\mathcal G}_D\) 决定（§3 第 2 步）；与 \(\nu_p\) 的对应须推导（§3 第 4 步） | \(K=\mathbb C_p\)；纤维上确界，不是轨道上确界 | 经推导适用（与定理 1.16 合用） |
| **定理 1.16**（cf. 定理 4.6）：\(\sup_{\pi(x')=\pi(x)}\|\pi^*t\|(x')=\sup_{g\in G(k)}\|\pi^*t\|(g\cdot x)\) | \(k\) 代数闭、非平凡赋值；定理 1.13 的两条假设（度量在 \(G\) 的某个极大紧子群下不变；\(-\log\|s\|\) 多重次调和）；\(x\in X^{ss}(k)\) | 同上 | \(G(k)=\prod\mathrm{SL}_{n_k}(\mathbb C_p)\)，**非整**；不是 \(G(\mathcal O)\) | 不涉及整结构 | \(k=\mathbb C_p\)，在其上取 \(G(\mathbb C_p)\)-轨道上确界 | 经推导适用：假设由注 1.15 验证（§3 审核点 R3） |
| **注 1.15** 与 **§4.1.3**：整模型给出的度量是连续有界的扩展度量，在 \(\mathcal G\) 对应的极大紧子群下不变，且多重次调和 | \(\mathcal X\) 射影 \(k^\circ\)-概形，\(\mathcal G\) 约化 \(k^\circ\)-群，\(\mathcal L\) 丰沛、\(\mathcal G\)-线性化 | \(\|s\|(x)=|\lambda|\)，\(s=\lambda s_0\)，\(s_0\) 是 \(\varepsilon_x^*\mathcal L\) 的生成元 | 极大紧子群对应 \(\mathcal G(\mathcal O)\) | — | 任意解析扩张，与基变换相容（§4.1.2–4.1.3） | 直接适用（验证定理 1.16 的假设；具体公式见 §3 第 1、2 步，审核点 R1、R2） |
| **定理 4.9**：半稳定点「极小」\(\iff\)「剩余半稳定」 | \(k\) 离散或平凡赋值，\(k^\circ\) universally japanese（\(\mathbb Q_p\) 的有限扩张满足，p. 107）；整模型设置 | 极小性用对偶度量 \(\|\cdot\|_{L^\vee}\) 表述 | \(G(\Omega)\)，\(\Omega\) 代数闭、非平凡赋值 | 剩余半稳定 = 约化点在剩余域上半稳定 | \(\Omega\) | 背景（定理 4.11 的证明核心）；§3 不直接使用 |
| **推论 4.10**：半稳定 \(\Omega\)-点的轨道闭包中有极小的、轨道闭的半稳定点 | 同定理 4.9 | 同上 | 同上 | — | \(\Omega\) 代数闭 | 背景；原文注明射影空间、\(k\) 为 \(\mathbb Q_p\) 有限扩张时由 Burnol Prop. 1 证明 |
| **Burnol 1992**，Prop. 1、Prop. 5 | 按 Maculan 转述：射影空间，\(k\) 为 \(\mathbb Q_p\) 的有限扩张 | 未核对 | 未核对 | 未核对 | 未核对 | **原文未读，不计入**（仅有相似性的层次也不判定） |

**定理 4.11 的补充.** 定理 1.17 是定理 4.11 的陈述（\(\|\cdot\|_{\mathcal M_D}\) 与 §4.2.1 的度量相同，于是对每个代数闭非平凡赋值的解析扩张 \(\Omega\)，\(\|t\|_{\mathcal M_D,\Omega}(y)=\sup_{\pi(x)=y}\|\pi^*t\|_{L^{\otimes D},\Omega}(x)\)，上确界取遍纤维中的半稳定 \(\Omega\)-点）。

---

## 3. 推导：\(\kappa_p^\infty=\nu_p\)（「经推导适用」，本项目 L0，待审核）

设 \(T\in\mathbb Z_p^N\)，\(\nu_p(T)<\infty\)。记 \(|\cdot|=p^{-v(\cdot)}\) 为 \(\mathbb C_p\) 上的绝对值（\(v(p)=1\)），\(\|Y\|=\max_x|Y_x|\)（\(Y\in\mathbb C_p^N\)）。\(A=\mathbb Z_p[X_x:x\in N]\)，\(A^{\mathcal G}\) 为 \(\mathcal G\)-不变式（群概形意义），\(A^{\mathcal G}_d\) 为其 \(d\) 次部分。

**第 1 步（\(\mathcal O(1)\) 的整模型度量）.** 对 \(x=[\hat x]\in\mathbb P(V)(\mathbb C_p)\) 与 \(d\) 次型 \(F\)：
\[
\|F\|_{\mathcal O(d)}(x)=\frac{|F(\hat x)|}{\|\hat x\|^d}.
\]
理由：按 §4.1.3，\(x\) 提升为 \(\mathcal O_{\mathbb C_p}\)-点 \(\varepsilon_x\)，即把 \(\hat x\) 规范化为 \(\|\hat x\|=1\)；某个坐标 \(X_j\) 满足 \(|\hat x_j|=1\)，它在 \(\varepsilon_x\) 处生成 \(\varepsilon_x^*\mathcal O(1)\)；于是 \(\|X_i\|(x)=|\hat x_i|/|\hat x_j|\)，再用乘法相容性。**审核点 R1**：这是射影空间上整模型度量的标准公式，原文没有逐字写出，由 §4.1.3 的定义推出。

**第 2 步（商一侧）.** 由 Seshadri（Maculan p. 107 引用），\(A^{\mathcal G}\) 是有限型 \(\mathbb Z_p\)-代数。取 \(D\) 充分可除，使 Veronese 子代数 \(\bigoplus_mA^{\mathcal G}_{mD}\) 由 \(A^{\mathcal G}_D\) 生成；\(A^{\mathcal G}_D\) 是有限生成无挠 \(\mathbb Z_p\)-模，从而自由，取基 \(s_1,\dots,s_r\)。则 \(\mathcal Y=\operatorname{Proj}A^{\mathcal G}\)，\(\mathcal M_D=\mathcal O(1)\)（关于 \(A^{\mathcal G}_D\) 的分次），由 \(s_j\) 生成；与第 1 步相同的论证给出：对 \(y=\pi([\hat x])\) 与 \(t\in A^{\mathcal G}_D\)，
\[
\|t\|_{\mathcal M_D}(y)=\frac{|t(\hat x)|}{\max_j|s_j(\hat x)|}.
\]
**审核点 R2**：把原文的 \(\mathcal M_D\)、\(\varphi_D\) 认同为这个具体的 \(\mathcal O(1)\) 及其整模型度量。

**第 3 步（定理 1.17 + 定理 1.16）.** \(\nu_p(T)<\infty\)，所以有整系数半不变式 \(f\) 使 \(f(T)\ne0\)；由第 4 步 (a)，\(f\in A^{\mathcal G}\)，故 \([T]\in X^{ss}\)。设 \(\deg f=d\)，则 \(f^D\in A^{\mathcal G}_{dD}\)，由 Veronese 生成性它是 \(s_j\) 的 \(d\) 次单项式的 \(\mathbb Z_p\)-组合；\(f(T)^D\ne0\)，故某个 \(s_{j_0}(T)\ne0\)。取 \(t=s_{j_0}\)，\(y=\pi([T])\)。定理 1.17（\(K=\mathbb C_p\)）与定理 1.16（\(k=\mathbb C_p\)，度量取整模型度量的基变换）给出
\[
\frac{|t(T)|}{\max_j|s_j(T)|}=\sup_{\pi(x)=y}\frac{|t(\hat x)|}{\|\hat x\|^D}=\sup_{g\in G(\mathbb C_p)}\frac{|t(gT)|}{\|gT\|^D}=|t(T)|\cdot\sup_{g\in G(\mathbb C_p)}\|gT\|^{-D}.
\]
（\(t(gT)=t(T)\)：\(t\) 是 \(\mathrm{SL}\)-不变式。）约去 \(|t(T)|\ne0\)，取 \(-\log_p\)：
\[
\min_jv(s_j(T))\;=\;D\cdot\sup_{g\in\prod\mathrm{SL}_{n_k}(\mathbb C_p)}\ \min_xv((gT)_x).\tag{\(*\)}
\]
**审核点 R3**：定理 1.16 要求 \(k\) 代数闭，所以要在 \(\mathbb C_p\) 上使用由 \(\mathbb Z_p\)-模型拉回的度量；它仍是整模型（\(\mathcal X\otimes\mathcal O_{\mathbb C_p}\)）的度量（§4.1.3 末的基变换相容性），定理 1.13 的两条假设由注 1.15 给出。需要审核者确认注 1.15 在 \(\mathcal O_{\mathbb C_p}\)（非诺特）上的适用性，或改用「\(\mathbb Z_p\) 上的度量的基变换」直接满足定理 1.13 的假设。

**第 4 步（\(\mathbb Z_p\)-不变式与 \(\nu_p\)）.**
- (a) \(A^{\mathcal G}_d\) 恰是系数在 \(\mathbb Z_p\) 中的 \(d\) 次半不变式（连同 0）。设 \(f\in A^{\mathcal G}_d\)，\(f\ne0\)。\(\mathcal G\)-不变即 \(f(sX)=f(X)\) 在 \(\mathbb Z_p[\mathrm{SL}][X]\) 中成立。对 \(g\in\prod\mathrm{GL}_{n_k}(\bar{\mathbb Q}_p)\)，取 \(\lambda_k\) 使 \(\lambda_k^{n_k}=\det g_k\)，\(s_k=\lambda_k^{-1}g_k\in\mathrm{SL}\)；\(f\) 对每条腿是 \(d\) 次齐次的（张量对每条腿线性），故 \(f(gX)=\prod_k\lambda_k^d\,f(X)\)。取 \(g_k=\zeta I\)（\(\zeta^{n_k}=1\)）得 \(\zeta^df=f\)，所以 \(n_k\mid d\)，\(\prod_k\lambda_k^d=\prod_k\det(g_k)^{d/n_k}\)：\(f\) 是半不变式（\(m_k=d/n_k\)）。反之，半不变式限制到 \(\mathrm{SL}\) 是不变的：恒等式在 \(\mathbb Q_p[\mathrm{SL}][X]\) 中成立，而 \(\mathbb Z_p[\mathrm{SL}][X]\) 无挠，故在其中成立。**审核点 R4**。
- (b) 由 (a) 与命题 W1.6（`Week1_Extensions.md`，\(L=\mathbb Q_p\)：允许 \(\mathbb Z_p\) 系数不改变 \(\nu\)）：对 \(s_j(T)\ne0\)，\(v(s_j(T))/D\ge\nu_p(T)\)。于是由 \((*)\)：
\[
\sup_{g\in\prod\mathrm{SL}(\mathbb C_p)}\min v(gT)=\min_jv(s_j(T))/D\ \ge\ \nu_p(T).
\]
- (c) 反向不等式 \(\le\) 是证书：对 \(\mathrm{SL}(\mathbb C_p)\) 的元素，\(f(gT)=f(T)\)，\(v(f(T))\ge d\min v(gT)\)（\(f\) 整系数）。所以
\[
\sup_{g\in\prod\mathrm{SL}_{n_k}(\mathbb C_p)}\ \min_xv((gT)_x)=\nu_p(T),
\]
而且 \(\nu_p(T)=\min_jv(s_j(T))/D\) 是取到的最小值（副产品，不另立结论）。

**第 5 步（从 \(\mathbb C_p\) 到有限扩张）.**
- *稠密.* \(\mathrm{SL}_n(\bar{\mathbb Q}_p)\) 在 \(\mathrm{SL}_n(\mathbb C_p)\) 中稠密：域上的 \(\mathrm{SL}_n\) 由初等矩阵 \(E_{ij}(c)=I+cE_{ij}\) 生成（Gauss 消元），把 \(s\in\mathrm{SL}_n(\mathbb C_p)\) 写成有限个 \(E_{ij}(c_l)\) 的乘积，用 \(c'_l\in\bar{\mathbb Q}_p\)（\(\bar{\mathbb Q}_p\) 在其完备化 \(\mathbb C_p\) 中稠密）逼近 \(c_l\)，乘积连续依赖于 \(c_l\)。
- *连续.* \(g\mapsto\min_xv((gT)_x)=-\log_p\|gT\|\) 在 \(\prod\mathrm{SL}(\mathbb C_p)\) 上连续（\(gT\ne0\)，\(\|\cdot\|\) 连续）。所以上确界可以只取 \(\prod\mathrm{SL}(\bar{\mathbb Q}_p)\)。
- *有限扩张.* 每个 \(h\in\prod\mathrm{SL}(\bar{\mathbb Q}_p)\) 只有有限个元素，都在某个有限扩张 \(L\) 中。由扩张版 Cartan 夹逼（`Week1_Extensions.md` 命题 W1.8），\(\min v(hT)\le\kappa_L(T)\le\kappa_p^\infty(T)\)。
- 合起来：\(\nu_p(T)=\sup_{h}\min v(hT)\le\kappa_p^\infty(T)\le\nu_p(T)\)（右边是定理 W1.7）。

**结论（L0，待审核）.** 对一切 \(T\in\mathbb Z_p^N\)、\(\nu_p(T)<\infty\)：
\[
\kappa_p^\infty(T)=\nu_p(T).
\]
**审核点汇总**：R1（\(\mathcal O(1)\) 的整模型度量公式）、R2（\(\mathcal M_D\) 的认同与公式）、R3（在 \(\mathbb C_p\) 上使用定理 1.16 的假设验证）、R4（群概形不变式 = \(\mathbb Z_p\) 系数半不变式）。第 5 步与第 4 步 (b)(c) 是初等的。

---

## 4. 两栏记录

| 文献直接推出（证明未复核） | 本项目完成的证明（L0，待审核） |
|---|---|
| 定理 1.17：整模型度量 = 纤维上确界（\(\mathbb C_p\)-点） | §3 第 1、2 步：在 \(\mathbb P(V)\)、\(\mathcal G=\prod\mathrm{SL}\) 的具体设置下把两边写成 \(\max\) 范数与 \(\mathbb Z_p\)-不变式基的公式 |
| 定理 1.16：纤维上确界 = \(G(\mathbb C_p)\)-轨道上确界 | §3 第 3 步：假设的验证（经注 1.15）与等式 \((*)\) |
| 注 1.15：整模型度量满足定理 1.13 的假设 | §3 第 4 步：\(A^{\mathcal G}\) 与整系数半不变式、\(\nu_p\) 的对应（命题 W1.6 的格论证） |
| Seshadri：\(A^{\mathcal G}\) 有限型 | §3 第 5 步：\(\mathbb C_p\to\bar{\mathbb Q}_p\to\) 有限 \(L\)（稠密、连续、命题 W1.8） |
| — | `Week1_Extensions.md` 定理 W1.7（\(\kappa_L\le\nu_p\)） |

**结论等级：经推导适用。** 只有推导获批，第二层才记为「由文献回答（经典）」。若审核认为 R1–R4 中某一点不成立而又无法补上，等级降为「仅有相似性」，第二层恢复为开放问题。

---

## 5. 对第一阶段文献判断的更正

| 第一阶段 | 更正 | 理由 |
|---|---|---|
| `Week04/Literature.md` §1.1：Maculan「第 4 章」Thm 4.9、Cor. 4.10 | 应为**第 3 章 §4.3**（pp. 106–107） | SMF 版页眉为 CHAPTER 3 |
| `Week04/Literature.md` §1.2：Burnol–Maculan 等式对 \(\mathcal O_{\mathbb C_p}\) 陈述，\(\kappa^\infty\) 是有限扩张上的上确界，「两者之间还隔着一个极限交换问题，所以不能由文献推出 \(\kappa^\infty(T_2)=3/4\)」 | 这个障碍不存在：不需要交换极限 | 命题 W1.8 对每个有限 \(L\) 分别成立；\(\bar{\mathbb Q}_p\) 稠密于 \(\mathbb C_p\)，轨道函数连续（§3 第 5 步）。若推导获批，\(\kappa_2^\infty(T_2)=\nu_2(T_2)=3/4\) |
| `Week04/Literature.md` §1.2：「\(\kappa_p\) 的指数允许是实数，即已经包含任意分歧扩张中的对角元素，所以 \(T_2\) 的差距来自整结构 \(\mathrm{GL}_2(\mathbb Z_2)\) 太小」 | 判断方向保留，但需补充：有限扩张同时扩大了整结构 \(G(\mathcal O_L)\)；第二层成立说明在 \(\bar{\mathbb Q}_p\) 的全部有限扩张上，整结构的扩大足以消除差距 | 与计划 §3.3 Q1 的表述一致 |
| `Plan/Phase2.md` 观察 3.5 引「Thm 4.9、Cor. 4.10」 | 真正给出等式的是**定理 1.16 与 1.17**（后者即定理 4.11）；4.9、4.10 是其证明的核心 | §2 表 |

第一阶段文档本身不改动。

---

## 6. 对第二、三周的影响（计划观察 3.5 的分支）

若 §3 获批：
1. 第二层对一切 \(T\) 是经典结论，第二阶段不重复证明，也不列为发现。
2. \(T_2\)：\(\kappa_2^\infty(T_2)=3/4>1/4=\kappa_2(T_2)\)，第一层的回答为「存在扩张增益」，**但增益在哪个 \(L\)、通过哪种机制（剩余域扩大还是分歧）未知**。第二周转向：非分歧族 \(\kappa^{\mathrm{unr}}(T_2)\)（第零步 §2.5 的提示作为第一个严格命题）、根式塔 \(\kappa^{\mathrm{rad}}(T_2)\)、显式稳定化机制，以及第三层（是否有有限 \(L\) 达到 3/4；由注 W1.10 化为是否存在 \(E\)）。
3. 第三周优先有限达到性（计划 §3.3 Q2）。
4. 第四周 E3：定理 W1.12 以 \(\kappa^\infty\) 写出的界退化为 \(\frac12(\nu_p(T)+\nu_p(U))\)；只有 \(\kappa^{\mathrm{rad}}\) 的写法可能多给信息。

若 §3 不获批：第二层保持开放，第二周按计划原分支进行。

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
