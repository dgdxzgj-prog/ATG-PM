# 第三阶段 第一周：基础复核、定义冻结与 Bridge Spec

| 项 | 内容 |
|---|---|
| 状态 | **A−，有条件通过；已按审核意见修订，归档**（[`Audit/Phase3_Week1_Review.md`](../Audit/Phase3_Week1_Review.md)）。修订三处，不改证明：(1) §8.1 把 (IC) 写成逐候选、逐表示的定义性陈述；(2) §8.3 分开写明推论 8.4 与例 8.5 的范围，例 8.5 不推广为普遍否定定理；(3) §9.1 增加 E7 核验表。F5 的数学内容通过，外部引用核验待完成。启动依据：V2 启动审核（[`Audit/Phase3_Week1_Launch.md`](../Audit/Phase3_Week1_Launch.md)） |
| 计划基准 | `Plan/Phase3.md` V2，提交 `d5cfc1b`，CI #22（run 51505302932，成功），固定链接 `https://github.com/dgdxzgj-prog/ATG-PM/blob/d5cfc1b/Plan/Phase3.md`。本文凡写「计划」均指该提交 |
| 不在范围 | 第二周秩 1 响应谱、第三周交互项、第四周一般格式、第五周构造类研究；任何 RH 主线的重启；R8 的重启 |
| 约束 | 不写 Lean，不启动新计算，不写新脚本，不修改 ANTP-RH（只读，按 `文件路径 :: 声明名` 引用）。本文的证明都是手写；所引用的已有脚本结果保留原证据标签 |
| 记号 | 解析侧指数记 \(\alpha_p\)，张量侧下界记 \(\beta_p\)（启动审核 §2 第 1 条）；计划中两处共用的 \(a_p\) 不再使用。M2 的测度取规范化 \(\mu(H)=1\)（§7.1） |

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。** 本文是局部张量结构与 RH 缺口规范的基础整理，不是 RH 的进展。不宣称新谱点、新乘积公式、Weil 正性或「谱 = 零点」；「Z(β)=tr e^{-βH}=ζ(β) 不意味着谱含零点信息」。外部 `openai/math` 内容：外部声称，本项目未复核；外部 gain 是两种几何张量价格之差，不是 von Neumann 熵。

---

## 0. 结论一览

| # | 任务（启动审核 §3） | 结论 | 证据 | 位置 |
|---|---|---|---|---|
| 1 | 基础复核 | 第一、二阶段已审核结论的依赖表；**未发现错误**（停止条件五不触发） | 复核 | §1、§3 |
| 2 | 定义冻结 | \(\kappa_L,\nu_p,\nu_w,m_L,U_L,\mathcal K_T,\Delta_T,D_T,d_p,\Gamma_L,e_{\min}\) 的定义与适用范围 | 定义 | §2 |
| 3 | D1–D6 | 全部给出手写证明；D1 的变换公式写定为行向量约定；D5 (iii) 改用 Hensel 界给出统一证明 | HAND PROOF | §5 |
| 4 | Bridge Spec | S1–S11 写定；(F1)、(F5)、(F6)、(F7) 证明；量纲表；S7 的逻辑地位写明 | HAND PROOF + 定义 | §6 |
| 5 | W1-S5 | M2（\(\mu(H)=1\)，含 M1）的 A1–A6；自包含的 Chebyshev 界；M1、M2 的必要条件；M3 的逐 \(s\) 陈述 | HAND PROOF | §7 |
| 6 | W1-S5/S9 | 接口引理：\(0\le\beta_p\le v_p(N)\)、支撑有限、\(\sum\beta_p\log p\le\log\lvert N\rvert\)；接口条件 (IC) \(\alpha_p\le\beta_p\) 是**逐候选的证明义务**，本周没有候选 | HAND PROOF | §8 |
| 7 | R8 对应表 | S1–S11 与 E1–E7、X1–X6 逐项核对；**E7 未被 Bridge Spec 覆盖**，建议增补 | 原文核对 | §9 |
| 8 | 测度尺度 | 采用 \(\mu(H)=1\)，由整数 \(M\) 承担尺度 | 定义 | §7.1 |
| 9 | 交付 | 本文；准入门槛逐条自评 | — | §12 |

**一句话.** S5（M2）与 S9 分别证明；二者的共同整数接口归结为一个逐候选的不等式 \(\alpha_p\le\beta_p\)，它是必要条件而不是充分条件（例 8.5）；M3 不能形成超出单个 \(s\) 的全局总量，不作为 RH 接口。是否据此进入第二周由审核裁定（§12）。

---

## 1. 定理依赖表（任务 1）

审核等级照录原审核文件，不因本文升级。「依赖」列只列经典输入与跨文件引用。

| 结论 | 位置 | 审核 | 证据 | 依赖 |
|---|---|---|---|---|
| 定义汇总；约定 C1（\(\deg f\ge1\)）、C2（只研究 \(\nu_p<\infty\)） | `Phase2/Step0_Foundations.md` §1 | 第零步 A−，通过 | 定义 | 平衡引理（第一阶段第三周引理 1.1） |
| \(\nu_p=v_p(\mathrm{Det})/4\)（2×2×2） | 同上 :: 命题 S0.3 | 同上 | HAND PROOF | 半不变性的多项式恒等式（第零步 §3）；不用 Cayley 不变式环与 Gauss 引理 |
| Cayley 型恒等式；\(v_2(\mathrm{Det})=3\) 的障碍 | 同上 :: 引理 S0.4、命题 S0.5、推论 S0.6 | 同上 | HAND PROOF；恒等式由脚本 (H) 精确展开 | Cayley 公式（第一阶段第三周命题 1.3，精确展开核对） |
| \(p\) 奇正规形 | `Week04/Theory.md` :: 定理 5.1 | 第一阶段 A−；第零步 B6 重读无缺口 | HAND PROOF | 无 |
| \(\kappa_L\)、\(\kappa_p^\infty\)、\(\kappa^{\mathrm{unr}}\)、\(\kappa^{(\le E)}\)、\(\kappa^{\mathrm{rad}}\) 的定义 | `Phase2/Week1_Extensions.md` :: 定义 W1.1 | 第一周 A−，A 层通过 | 定义 | 赋值延拓的唯一性（经典） |
| 同构不变、单调、GL/SL 同值、证书在 \(\mathcal O_L\) 上保持、\(\nu\) 不随 \(L\) 变、证书链、Cartan 夹逼 | 同上 :: 引理 W1.2–W1.5、命题 W1.6、定理 W1.7、命题 W1.8 | 同上 | HAND PROOF | W1.8 用 \(\mathcal O_L\) 上 Smith 标准形（经典） |
| 有界分歧族、\(\kappa^{\mathrm{rad}}\)、直和上界、归约引理 | 同上 :: 命题 W1.9–定理 W1.12、引理 W1.13 | 第一周 B 层通过 | HAND PROOF | — |
| C 层（Burnol–Maculan 对应） | `Phase2/Week1_LiteratureMap.md`、`…_Addendum.md` | **暂缓，无独立结论** | — | 文献，本项目未核对全部 |
| \(T_2\) 的扩张剖面 \(\kappa_L(T_2)=\min(\rho(L),3)/4\) | `Phase2/Week2_T2.md` :: 定理 W2.5、推论 W2.11 | 第二周 A−，有条件通过，归档 | HAND PROOF + EXACT CERTIFICATE | 引理 W1.13 |
| 一般上界、归约与 Hensel、精确公式、\(L=\mathbb Q_2\)、稳定化、二次序 | `Phase2/Week3_General.md` :: 定理 W3.1、引理 W3.4、定理 W3.2、推论 W3.3、W3.5、W3.6 | 第三周 A−，有条件通过，修订后归档 | HAND PROOF；W3.3 另有 EXACT EXHAUSTIVE | Hensel 引理（经典） |
| \(p\) 奇时定理 5.1 在 \(\mathcal O_L\) 上逐字成立 | 同上 :: 注 W3.7 | 同上 | HAND PROOF（逐行核对） | 定理 5.1 |
| 三角化、\(\langle n\rangle\) 半稳定、GHZ 轨道、第二三层、超可加、上界、\(\kappa^\infty\) 层、限制标量、严格超可加 | `Phase2/Week4_Interface.md` :: W4.1–W4.10 | 第四周 A−，有条件通过；W4.1–W4.10 通过 | HAND PROOF；W4.5、W4.9、W4.10 另有 EXACT CERTIFICATE | 第一阶段命题 6.1（W4.6）；LP 强对偶（W4.6 的「\(\ge\)」） |
| R8 的单点与短 \(H\) 命题、平均恒等式、Mertens 型估计 | `ANTP-RH/Research/MonthlyPlans/Month12/R8_Reductions.md` :: 命题 2、推论 2′、命题 4、引理 M（K1） | ANTP-RH 第十二个月第二、三周审核：通过或关闭（见原文首表） | HAND PROOF（未形式化） | 只读引用 |

**复核结论.** 逐条重读上表中本文要用到的陈述（§4、§5、§7、§8 的每一处引用），**未发现第一、二阶段已审核结论的错误**；停止条件五不触发。发现两处需要写明的约定，都不改变结论：(a) D1 的变换公式在计划中写作 \(Q_k(T)\circ g_k^{\mathsf T}\)，「转置与否按切片约定核定」，本文按行向量写定（§5.1）；(b) 定义 W1.1 的 \(\kappa_L\) 只对 \(\mathbb Z_p\) 系数张量写出，第三周与 S9 用到 \(\mathcal O_L\) 系数张量，本文 §2 把定义逐字推广（证明不变）。

---

## 2. 统一定义表（任务 2）

固定 \(\bar{\mathbb Q}_p\)；\(L\) 取遍其中 \(\mathbb Q_p\) 的有限子扩张；\(v\) 是 \(v_p\) 的唯一延拓，\(v(p)=1\)，\(v(0)=+\infty\)；\(e_L,f_L\)、\(\pi_L\) 同定义 W1.1。格式 \((n_1,n_2,n_3)\)，\(N=[n_1]\times[n_2]\times[n_3]\)。

| 记号 | 定义 | 适用范围 | 出处 |
|---|---|---|---|
| \(m_L(X)\) | \(\min_{\pi\in P(\operatorname{supp}X)}\sum_x\pi_xv(X_x)\)，\(P=\varnothing\) 时 \(+\infty\) | \(X\in\mathcal O_L^N\)，任意格式 | 第零步 §1；W1.1 第 5 条 |
| \(\kappa_L(X)\) | \(\sup_{g\in G(\mathcal O_L)}m_L(gX)\)，\(G(\mathcal O_L)=\prod_k\mathrm{GL}_{n_k}(\mathcal O_L)\) | \(X\in\mathcal O_L^N\)，\(\nu_L(X)<\infty\)（约定 C2）。\(X\in\mathbb Z_p^N\) 时即 W1.1；\(\kappa_p=\kappa_{\mathbb Q_p}\) | W1.1；本文推广到 \(\mathcal O_L\) 系数 |
| \(\nu_p(T)\) | \(\inf\{v_p(f(T))/\deg f\}\)，\(f\) 取遍 \(\deg f\ge1\) 的整系数（\(\mathbb Z\)）齐次半不变式且 \(f(T)\ne0\) | \(T\in\mathbb Z_p^N\) | 第零步 §1 |
| \(\nu_L(X)\)，S9 中记 \(\nu_w(X)\) | 同上，\(v_p\) 换成 \(v\)，\(X\in\mathcal O_L^N\)（S9 中 \(L=K_w\)） | \(X\in\mathcal O_L^N\)；系数仍取 \(\mathbb Z\) | 计划 (F6)；\(X\in\mathbb Z_p^N\) 时 \(\nu_L(X)=\nu_p(X)\)（\(v\) 延拓 \(v_p\)；允许 \(\mathcal O_L\) 系数也不变，命题 W1.6） |
| \(\kappa_p^\infty\)，\(\kappa^{\mathrm{rad}}\) 等 | 定义 W1.1 第 6 条 | 同 W1.1 | W1.1 |
| \(\sigma_D(L)\) | \(\sup_{y\in\mathcal O_L}v(D-y^2)\in[0,+\infty]\) | \(D\in\mathcal O_L\setminus\{0\}\) | 第三周 §0；D5 |
| \(U_L(D)\) | \(\min(v(D),\sigma_D(L)-2)\)；\(\sigma=+\infty\) 时 \(U_L=v(D)\) | 同上；只对 \(p=2\) 有精确公式意义（W3.2） | 第三周 §0 |
| \(\mathcal K_T(L)\) | \(\kappa_L(T)\)，作为 \(L\) 的函数（响应函数） | 非退化 2×2×2（计划约定 \(\mathrm{Det}\ne0\)） | 计划意见 §A |
| \(\Delta_T(L)\) | \(\kappa_L(T)-\kappa_p(T)\)；非负（引理 W1.3） | 同上 | 计划 §5 第一周 |
| \(D_T(L)\) | \(\nu_p(T)-\kappa_L(T)\)；非负（定理 W1.7） | 同上 | 同上 |
| \(d_p(T)\) | \(\nu_p(T)-\kappa_p(T)=D_T(\mathbb Q_p)\) | \(\nu_p<\infty\) | 计划 §1.2 |
| \(\Gamma_L(T,U)\) | \(\kappa_L(T\otimes U)-\kappa_L(T)-\kappa_L(U)\)；\(\Gamma_p=\Gamma_{\mathbb Q_p}\) | \(T,U\) 及 \(T\otimes U\) 都满足 C2 | 计划 §3.3.1 |
| \(e_{\min}(T)\) | \(\min\{e_L:\ \kappa_L(T)=\nu_p(T)\}\) | **只对非退化 2×2×2**；集合非空由 W4.5 | 计划 §5 第二周 |

**定义的推广不改变证明.** 对 \(X\in\mathcal O_L^N\)，引理 W1.5 的第 1–4 步不使用「\(X\) 的系数在 \(\mathbb Z_p\) 中」：第 1 步的多项式恒等式对交换环 \(\mathcal O_L\) 成立，第 2–4 步只用超度量不等式与平衡引理。所以对 \(\deg f=d\ge1\) 的整系数半不变式、\(f(X)\ne0\)、\(g\in G(\mathcal O_L)\)，
\[
m_L(gX)\le\frac{v(f(gX))}d=\frac{v(f(X))}d,\qquad\text{从而}\qquad\kappa_L(X)\le\nu_L(X).
\]
（记为引理 W1.5′；它就是计划 (F6) 后一个不等号。）

**\(e_{\min}\) 的已知范围（HAND PROOF，已审核结论的组合）.** 设 \(T\) 是非退化 2×2×2 整张量。(i) \(e_{\min}(T)\le4\)：定理 W4.5 给出 \([L:\mathbb Q_p]\le4\) 的 \(L\)，\(e_L\le[L:\mathbb Q_p]\)。(ii) \(p=2\)、模 2 秩 \(\ge2\)：\(e_{\min}\le2\)（推论 W3.5 第 4 条）。(iii) \(p\) 奇、模 \(p\) 秩 \(\ge2\)：\(e_{\min}=1\)（§4 事实 A2 给出 \(\kappa_p=\nu_p\)）。秩 1 时 \(e_{\min}\) 的精确值是第二周的问题，本周不研究。

---

## 3. 开放问题表（任务 1）

| 编号 | 陈述 | 现状 | 本阶段归属 |
|---|---|---|---|
| 猜想 W3.8 | \(p=2\)，\(T\in\mathcal O_L^N\)，\(T\not\equiv0\pmod{\pi_L}\)，\(\mathrm{Det}\ne0\)：\(\kappa_L(T)=U_L(\mathrm{Det}\,T)/4\) | 开放（24 例 REPORT ONLY） | 第二周（\(\mathbb Z_2\) 系数部分进入 (Col)） |
| 第一阶段猜想 5.3 | \(p\) 奇、模 \(p\) 秩 1：\(\kappa_p(T)=v_p(\mathrm{Det})/4\) | 开放 | 第二周（扩张版本） |
| 猜想 W4.11 | \(p=2\)，模 2 秩 \(\ge2\)，\(K\) 分歧二次：\(\kappa_2(T\otimes S_K)=\kappa_K(T)+\frac14\) | 开放（3 例 REPORT ONLY） | 第三周若选用须证明 |
| 问题 W4.12 | \(\kappa_L(T\oplus U)=\frac12(\kappa_L(T)+\kappa_L(U))\)？\(\kappa_2(T_2\oplus T_2)\in[\frac14,\frac34]\) | 开放 | 同上 |
| 精确值 | \(\kappa_2(T_2\otimes T_2)\in[1,\frac32]\)；\(\kappa_2(T_2\oplus T_2)\) | 开放 | 同上 |
| 一般格式第二层 | 一般格式上 \(\kappa_p^\infty=\nu_p\)？ | 背景猜测（计划 §1.3），不作前置 | 第四周只作背景 |
| \(\kappa^{\mathrm{rad}}\) 与 \(\kappa_p^\infty\) | 是否相等 | 未定（W4.5 后对 2×2×2 上界由 \(\nu\) 达到，\(\kappa^{\mathrm{rad}}\) 本身未定） | 不设任务 |
| C 层 | Burnol–Maculan 对应的独立结论 | 暂缓（V0 审核事项 5） | 不设任务 |

---

## 4. 计划 §1 的已证事实（任务 1；HAND PROOF = 已审核结论的直接组合）

以下 \(T\in\mathbb Z_p^{2\times2\times2}\)，\(D=\mathrm{Det}\,T\ne0\)，\(r_p(T)\) 为 D2 的模 \(p\) 秩。

**事实 A1（\(p=2\)，秩 \(\ge2\)）.** 若 \(r_2(T)=2\)，则对一切有限 \(L/\mathbb Q_2\)：\(\kappa_L(T)=U_L(D)/4\)。
*证明.* 由 D2（§5.2），对 \(\mathbb Z_2\) 系数张量「某个 \(Q_k\not\equiv0\pmod2\)」等价于「某个 \(Q_k\) 的系数中有 \(\mathcal O_L\) 的单位」，即定理 W3.2 的假设。∎

**事实 A2（\(p\) 奇，秩 \(\ge2\)）.** 若 \(r_p(T)=2\)，则对一切有限 \(L/\mathbb Q_p\)：\(\kappa_L(T)=\kappa_p(T)=\nu_p(T)=v_p(D)/4\)。
*证明.* 下界：定理 5.1 给出 \(g\in\mathrm{GL}_2(\mathbb Z_p)^3\) 使 \(m_p(gT)=v_p(D)/4\)，即 \(\kappa_p(T)\ge v_p(D)/4\)；引理 W1.3 给出 \(\kappa_L\ge\kappa_p\)。上界：定理 W1.7 与命题 S0.3。（注 W3.7 说明定理 5.1 的证明在 \(\mathcal O_L\) 上逐字成立；这里只需 \(\mathbb Q_p\) 上的构造与单调性。）∎

**推论（响应函数是 \(I^+\) 的函数）.** 在 A1、A2 的子类上，\(L\mapsto\kappa_L(T)\) 是 \(I^+(T,L)\) 的函数：A2 中只依赖 \(v_p(D)\in I(T)\)；A1 中只依赖 \(\sigma_D(L)\) 与 \(v(D)\)，二者都在 \(I^+(T,L)\) 中（§5.5 进一步说明它们都由类 \([D]_L\) 决定）。

**事实 B1（一切非退化）.** 存在 \(L\)，\([L:\mathbb Q_p]\le4\)，\(\kappa_L(T)=\nu_p(T)\)。这就是定理 W4.5（\(L=\mathbb Q_p(\zeta)\)，\(\zeta^4=D\)）。

**事实 B2（\(\Gamma\) 的已知部分）.** 设 \(T,U\) 为非退化 2×2×2 整张量。
1. \(\Gamma_L(T,U)\ge0\)：命题 W4.6（任意格式，只要两块都有均匀边缘分布，C2 下成立）。
2. \(\Gamma_p(T,U)\le d_p(T)+d_p(U)\)：定理 W4.7 取 \(L=\mathbb Q_p\) 并对 \(g\) 取上确界，\(\kappa_p(T\otimes U)\le\nu_p(T)+\nu_p(U)\)；两边减去 \(\kappa_p(T)+\kappa_p(U)\)。
3. \(\Gamma_p=0\)：\(p\) 奇且两块 \(r_p=2\)；或 \(p=2\)、两块 \(r_2=2\) 且 \(\delta=0\)（推论 W4.8 第 2、3 条）。由第 2 条，此时 \(d_p(T)=d_p(U)=0\)，上界为 0，与第 1 条夹逼。∎

**背景猜测（不是事实）.** 「一切格式上 \(\kappa_p^\infty=\nu_p\)」只是计划 §1.3 的未经审核背景猜测；B1 只对 2×2×2 证明。

---

## 5. 经典数据 D1–D6 的手写证明（任务 3）

记号：\(T\) 的元素 \(a=t_{000},b=t_{001},c=t_{010},d=t_{011},e=t_{100},f=t_{101},g=t_{110},h=t_{111}\)（下标 \(t_{x_1x_2x_3}\)）。\(g=(g_1,g_2,g_3)\) 的作用 \((gT)_{ijk}=\sum(g_1)_{ia}(g_2)_{jb}(g_3)_{kc}T_{abc}\)（第零步 §1）。

### 5.1 D1：\(Q_k\) 与基变换

**定义（写定切片约定）.** 腿 \(k\) 的切片 \(S^{(k)}_0,S^{(k)}_1\) 是固定 \(x_k=0,1\) 后的 2×2 矩阵，行指标为另两条腿中编号较小者，列指标为较大者。\(Q_k(T)(z)=\det(z_0S^{(k)}_0+z_1S^{(k)}_1)\)，\(z=(z_0,z_1)\) 为行向量。显式地
\[
Q_1=(ad-bc)z_0^2+(ah+de-bg-cf)z_0z_1+(eh-fg)z_1^2,\qquad
Q_2=(af-be)z_0^2+(ah+cf-bg-de)z_0z_1+(ch-dg)z_1^2 .
\]

**命题 D1(a)（基变换）.** 对交换环 \(R\) 上的 \(T\) 与 \(g\in\prod_k\mathrm{GL}_2(R)\)，\(\{i,j,k\}=\{1,2,3\}\)，\(i<j\)：
\[
Q_k(gT)(z)=\det g_i\,\det g_j\cdot Q_k(T)(z\,g_k).
\]
按列向量写即 \(Q_k(T)\circ g_k^{\mathsf T}\)，与计划的写法一致。
*证明.* 取 \(k=1\)。由作用公式，\((gT)_{a'\cdot\cdot}=g_2\bigl(\sum_a(g_1)_{a'a}S^{(1)}_a\bigr)g_3^{\mathsf T}\)。所以
\[
z_0(gT)_{0\cdot\cdot}+z_1(gT)_{1\cdot\cdot}=g_2\Bigl(\sum_a(zg_1)_aS^{(1)}_a\Bigr)g_3^{\mathsf T},
\]
取行列式即得。\(k=2\)：\((gT)_{\cdot b'\cdot}=g_1\bigl(\sum_b(g_2)_{b'b}S^{(2)}_b\bigr)g_3^{\mathsf T}\)，同理；\(k=3\) 同理（\(g_1,g_2\) 在两侧）。∎

**命题 D1(b)（三个判别式相同）.** \(\mathrm{disc}\,Q_1(T)=\mathrm{disc}\,Q_2(T)=\mathrm{disc}\,Q_3(T)\)，作为 \(\mathbb Z[a,\dots,h]\) 中的多项式。
*证明.* 记 \(u=ah-bg\)，\(v=de-cf\)。\(Q_1,Q_2\) 的中间系数为 \(u+v\)、\(u-v\)，平方差为 \(4uv\)。另一方面
\[
(ad-bc)(eh-fg)-(af-be)(ch-dg)=adeh+bcfg-acfh-bdeg=(ah-bg)(de-cf)=uv .
\]
所以 \(\mathrm{disc}\,Q_1-\mathrm{disc}\,Q_2=4uv-4uv=0\)。对腿 3：令 \(T'_{x_1x_2x_3}=T_{x_1x_3x_2}\)（交换腿 2、3，即 \(b\leftrightarrow c\)、\(f\leftrightarrow g\)）。按切片约定 \(Q_3(T)=Q_2(T')\)；而 \(\mathrm{disc}\,Q_1\) 的表达式在 \(b\leftrightarrow c,f\leftrightarrow g\) 下不变，故 \(\mathrm{disc}\,Q_3(T)=\mathrm{disc}\,Q_2(T')=\mathrm{disc}\,Q_1(T')=\mathrm{disc}\,Q_1(T)\)。∎

**与 Cayley 超行列式的关系.** \(\mathrm{Det}\) 在第零步 §1 中定义为 Cayley 超行列式；\(\mathrm{Det}=\beta(A,B)^2-4\det A\det B=\mathrm{disc}\,Q_1\) 是一个多项式恒等式，由第零步脚本 (H) 从 \(\beta(A,B)^2-4\det A\det B\) 出发独立符号展开、与 Cayley 公式逐项核对（引理 S0.4 的证明；有限个单项式的精确比较，是完整证明）。所以 \(\mathrm{disc}\,Q_k(T)=\mathrm{Det}\,T\)（\(k=1,2,3\)）。计划要求「Cayley，经典，第一周核对引用」：本文不依赖文献，只依赖上述精确展开与 D1(b)。

### 5.2 D2：模 \(p\) 秩

**定义.** \(r_p(T)=0\) 若 \(T\equiv0\pmod p\)；\(r_p(T)=1\) 若 \(T\not\equiv0\) 且 \(Q_1,Q_2,Q_3\equiv0\pmod p\)（指系数）；否则 \(r_p(T)=2\)（「秩 \(\ge2\)」）。

**命题 D2.** (a) \(r_p\) 在 \(G(\mathbb Z_p)\) 与单位标量下不变。(b) 对 \(T\in\mathbb Z_p^N\) 与任意有限 \(L\)，把「模 \(p\)」换成「模 \(\pi_L\)」得到同一个 \(r_p\)。(c) \(D\ne0\) 时 \(r_p(T)=0\) 当且仅当 \(c_p(T)\ge1\)。
*证明.* (a) \(gT\) 的元素是 \(T\) 的元素的 \(\mathbb Z_p\) 线性组合，\(T=g^{-1}(gT)\) 亦然，故 \(T\equiv0\iff gT\equiv0\pmod p\)。由 D1(a)，\(Q_k(gT)\) 的系数是 \(Q_k(T)\) 系数的 \(\mathbb Z_p\) 线性组合乘单位 \(\det g_i\det g_j\)，反向用 \(g^{-1}\)；故 \(Q_k(T)\equiv0\iff Q_k(gT)\equiv0\)。单位标量：\(Q_k(\lambda T)=\lambda^2Q_k(T)\)。(b) 对 \(x\in\mathbb Z_p\)，\(v(x)\in\mathbb Z_{\ge0}\cup\{\infty\}\)，故 \(v(x)>0\iff v(x)\ge1\)，即 \(\pi_L\mid x\iff p\mid x\)。\(T\) 与 \(Q_k(T)\) 的系数都在 \(\mathbb Z_p\) 中。(c) 定义。∎

### 5.3 D3：容量

**命题 D3.** \(c_p(T)=\min_xv_p(T_x)\in\mathbb Z_{\ge0}\)（\(T\ne0\)）在 \(G(\mathbb Z_p)\) 与单位标量下不变。
*证明.* \(gT\) 的元素是整系数组合，\(c_p(gT)\ge c_p(T)\)；用 \(g^{-1}\) 得反向不等式。单位标量不改变赋值。∎

### 5.4 D4：\(\mathrm{Det}\) 的类

**引理 D4.** 对交换环 \(R\)、二元二次型 \(Q(z)=\alpha z_0^2+\beta z_0z_1+\gamma z_1^2\)、\(h\in M_2(R)\)、\(\lambda\in R\)：\(\mathrm{disc}(Q\circ h)=\det(h)^2\,\mathrm{disc}\,Q\)（\((Q\circ h)(z)=Q(zh)\)），\(\mathrm{disc}(\lambda Q)=\lambda^2\mathrm{disc}\,Q\)。
*证明.* 两式都是 \(\mathbb Z[\alpha,\beta,\gamma,h_{ij},\lambda]\) 中的多项式恒等式，只需在 \(\mathbb Q\) 上验证。在 \(\mathbb Q\) 上 \(Q(z)=zSz^{\mathsf T}\)，\(S=\begin{pmatrix}\alpha&\beta/2\\\beta/2&\gamma\end{pmatrix}\)，\(\mathrm{disc}\,Q=-4\det S\)；\(Q(zh)=z(hSh^{\mathsf T})z^{\mathsf T}\)，\(\det(hSh^{\mathsf T})=\det(h)^2\det S\)。第二式显然。∎

**命题 D4.** \(\mathrm{Det}(gT)=\prod_k(\det g_k)^2\,\mathrm{Det}\,T\)，\(\mathrm{Det}(\lambda T)=\lambda^4\mathrm{Det}\,T\)。所以 \([D]_p\in\mathbb Q_p^\times/(\mathbb Z_p^\times)^2\) 与 \([D]_L\in L^\times/(\mathcal O_L^\times)^2\) 在 \(G(\mathbb Z_p)\) 与单位标量下不变。
*证明.* \(\mathrm{Det}=\mathrm{disc}\,Q_1\)（§5.1）。由 D1(a)，\(Q_1(gT)=\det g_2\det g_3\cdot(Q_1(T)\circ g_1)\)，用引理 D4 两次。\(Q_1(\lambda T)=\lambda^2Q_1(T)\)，判别式乘 \(\lambda^4\)。\(\prod_k\det g_k\) 与 \(\lambda^2\) 是单位，所以类不变。∎

### 5.5 D5：\(\sigma_D(L)\)

设 \(D\in\mathbb Z_p\setminus\{0\}\)（D5 只用于 \(D=\mathrm{Det}\,T\)），\(L\) 有限。

**命题 D5.**
1. \(\sigma_D(L)\ge v(D)\ge0\)。
2. \(\sigma_D(L)=+\infty\) 当且仅当 \(D\) 是 \(L\) 中的平方；此时由 \(y=\sqrt D\in\mathcal O_L\) 取到。
3. 否则 \(\sigma_D(L)\le v(D)+2v(2)\)，取值于 \(\frac1{e_L}\mathbb Z\)，且上确界取到。
4. \(L\subseteq L'\Rightarrow\sigma_D(L)\le\sigma_D(L')\)；\(L\) 与 \(L'\) 共轭（\(\mathbb Q_p\)-同构）时相等。
5. \(\sigma_{u^2D}(L)=\sigma_D(L)\)（\(u\in\mathcal O_L^\times\)）；所以 \(\sigma\) 在 \(G(\mathbb Z_p)\) 与单位标量下不变，且只依赖类 \([D]_L\)。

*证明.* 1. 取 \(y=0\)；\(D\in\mathbb Z_p\)。
2. 若 \(D=r^2\)，\(r\in L\)，则 \(v(r)=v(D)/2\ge0\)，\(r\in\mathcal O_L\)，\(v(D-r^2)=\infty\)。反向见 3。
3. 设 \(D\) 不是 \(L\) 中的平方，\(y\in\mathcal O_L\)。若 \(v(D-y^2)>v(D)\)，则 \(v(y^2)=v(D)\)，\(v(y)=v(D)/2\)。令 \(F(Y)=Y^2-D\)，\(v(F'(y))=v(2)+v(D)/2\)。若又有 \(v(F(y))>2v(F'(y))=v(D)+2v(2)\)，Hensel 引理（\(\mathcal O_L\) 完备，经典）给出 \(F\) 在 \(\mathcal O_L\) 中的根，矛盾。所以对一切 \(y\)，\(v(D-y^2)\le v(D)+2v(2)\)；且 \(D-y^2\ne0\)，\(v(D-y^2)\in\frac1{e_L}\mathbb Z\cap[0,v(D)+2v(2)]\)，这是有限集，上确界是最大值，取到。由此 \(\sigma_D(L)<\infty\)，2 的反向成立。（\(p=2\) 时即引理 W3.4 第 2 条；\(p\) 奇时 \(v(2)=0\)，\(\sigma_D(L)=v(D)\)。计划的 (iii) 原写「局部常值」，本证明改用 Hensel 界，结论相同且对一切 \(p\) 统一。）
4. \(\mathcal O_L\subseteq\mathcal O_{L'}\) 且 \(v\) 相同，上确界取在更大的集合上。共轭：\(\tau:L\to L'\) 为 \(\mathbb Q_p\)-同构，由延拓唯一性 \(v\circ\tau=v\)，\(\tau(\mathcal O_L)=\mathcal O_{L'}\)，\(\tau(D)=D\)，故 \(v(D-\tau(y)^2)=v(\tau(D-y^2))=v(D-y^2)\)。
5. \(v(u^2D-y^2)=v(D-(y/u)^2)\)，\(y\mapsto y/u\) 是 \(\mathcal O_L\) 的双射。由 D4，\(\mathrm{Det}(gT)\)、\(\mathrm{Det}(\lambda T)\) 与 \(D\) 差一个单位平方。若 \([D_1]_L=[D_2]_L\)，则 \(D_2=u^2D_1\)，\(\sigma\) 相同。∎

**与第二阶段一致.** \(U_L(D)=\min(v(D),\sigma_D(L)-2)\)，\(\sigma=+\infty\) 时为 \(v(D)\)，即第三周 §0 的定义。

**冗余说明（不改变冻结集合）.** 由 5，\(\sigma_D(L)\) 与 \(v(D)\) 都是 \([D]_L\) 的函数；\(v_p(D)\) 是 \([D]_p\) 的函数。计划规定第一周「不增加新的不变量」，本文也不删去冗余分量：它们不改变 \(I^+\) 的比较结果（相同的 \([D]_L\) 给出相同的 \(\sigma\)），保留只为可读。

### 5.6 D6：\(I^+\) 的比较

**命题 D6.** (a) \(I(T)\)、\(I^+(T,L)\) 的每个分量都在计划 §3.2 的等价关系下不变，所以 \(I\)、\(I^+\)、\(I^+_{\mathrm{all}}\) 是等价类上的函数。(b) 对共轭的 \(L,L'\)：\(I^+(T_1,L)=I^+(T_2,L)\iff I^+(T_1,L')=I^+(T_2,L')\)。
*证明.* (a) 由 D2–D5：\(r_p\)、\(c_p\)、\([D]_p\)、\([D]_L\)、\(\sigma_D(L)\) 都不变；\(v_p(D)\) 由 \([D]_p\) 决定；\(e_L,f_L\) 与 \(T\) 无关；\(Q_k(T)\bmod p\) 是否为零（D2）不变。(b) \(\tau:L\to L'\) 诱导 \(L^\times/(\mathcal O_L^\times)^2\to L'^\times/(\mathcal O_{L'}^\times)^2\) 的同构，固定 \(D_1,D_2\in\mathbb Q_p\)，所以 \([D_1]_L=[D_2]_L\iff[D_1]_{L'}=[D_2]_{L'}\)；\(\sigma\) 由 D5 第 4 条相等；\(e,f\) 相同。∎
比较只在同一个 \(L\) 上进行；不同 \(L\) 之间只比较 \(\sigma\) 与 \(e_L,f_L\)，不定义跨域的类比较（计划 D6，照录）。

**D1–D6 结论.** 全部成立，未发现定义错误；门槛「D1–D6 存在错误」不触发。

---

## 6. Bridge Spec：写定稿（任务 4；交审核冻结）

记号取自 `ANTP-RH/Research/MonthlyPlans/Month12/R8_Reductions.md` §1（只读）：\(q\ge2\)，\(B=\log q\)；\(J\ge2\)（引用 `RoundStatement` 时 \(J\ge10^5\)），\(b\ge2\)；\(m=b^J\)，\(X=m^2b^{100}\)，\(U=Xb^2\)；band、`RegularL`、core \(\subseteq L\subseteq[1/b,b]\)；\(0\le w(p)\le\frac{\log p}p\)；\(P(s)=\{p:(s/X)p\in\mathrm{core}\}\subseteq[X/(bs),Xb/s]\)；\(F(\log s)=\sum_{p\in P(s)}w(p)\)；`BandExcess`（\(d=1\)）：对一切 \(s\in H\)，\(F(\log s)\ge B+\frac bm\)。

### 6.1 字段

| 字段 | 写定内容 |
|---|---|
| S1 参数与层次 | 照用 `Month12.md` §2.3 的五层与要求 1–3（层 0 绝对常数；层 1 \(q,J\)；层 2 \(b\ge b_0(q,J)\) 与 \(m,X\)；层 3 \(H,d,w\) 与 \(L\)、core；层 4 \(s\in H\)）。候选须逐项登记所在层与依赖：张量 \(X_i\)、数域 \(K_i\)、半不变式 \(f_i\)、整数 \(N\)；S5 的 \(M\)、\(\mu\)、常数 \(c\)、所用模式；S6 的 \(H(X)\) 的全部参数。默认层次：\(M\) 在层 2（§7.6），\(\mu\) 与 \(\alpha_p\) 在层 3，\(\beta_p\) 与 \(N\) 同层。\(N\) 在层 \(\le2\) 时，接口条件 (IC)（§8）须对一切层 3 数据成立 |
| S2 解析侧超额 | 公式 (F0)。单位为加权素数和（与 \(w\) 同单位），相对主项 \(B\) 计量；不是 nat |
| S3 素数范围 | 只有 \(p\in P(s)\)（core 内）进入 \(F\)。M2 中进入 \(\alpha_p\) 的素数都在 \(P_*=[X/b^2,Xb^2]\)（A2）。core 外、\(L\) 内与 \(L\) 外的素数不进入 \(\alpha_p\)；候选若在这些素数上另有赋值，记入 \(\beta_p\) 与 \(v_p(N)\)，不记入 \(\mathcal A\) |
| S4 统一量纲 | 高度单位 nat，(F1)。三种口径：整数指数 \(\alpha_p,\beta_p,v_p(N)\)；求和量 \(\mathcal A\)（nat）；归一化比 \(\mathcal A/h(N)\) 或 \(\mathcal A/H\)。量纲表见 §6.3 |
| S5 指数分配 | §7：模式 M2（\(\mu(H)=1\)，含 M1）的 A1–A6；M3 只登记逐 \(s\) 陈述，不作 RH 接口（§7.5）。\(\mathcal A:=\sum_p\alpha_p\log p\) |
| S6 高度预算 | 登记义务（格式冻结，不是具体上界）：候选写出显式 \(H(X)=H_{\mathrm{main}}+H_{\mathrm{err}}\) 并证明 (F3)；(a) 全部参数；(b) 每个参数的层次不晚于 \(N\)；(c) 机制符合 E3（Schwarz、Siegel 或 Padé 型，写明定理、假设、主项、误差），不得只凭节点间距、Stirling 公式或一般增长估计；(d) 不以张量数据为小性来源（CP3） |
| S7 缺口不等式 | (F4) 与三项充分条件。**逻辑地位**：由 (IC) 与 §8 引理，\(\mathcal A\le\log\lvert N\rvert\le H\) 对一切候选恒成立；所以「满足 S7」指在 `RegularL`、`BandExcess` 与登记的参数范围下**证明** \(\mathcal A>H\)，从而得出矛盾（R8 的反证结构）。S7 不是可以在真实配置中实现的性质 |
| S8 超额进入 | 照用 E4：超额进入非零性或局部下界，且该侧不能无条件证明。须写明 S5 模式；M1 与 M3 不满足必要条件（§7.4、§7.5）；候选不依赖层 3、4 的量时直接判定不满足 |
| S9 张量代入 | 归一化 \(v_w(p)=1\)。(F5)–(F7) 及其证明见 §6.2；\(\beta_p\) 的定义与接口见 §8。\(\nu_p,d_p,\Gamma_p\) 等只能经 \(\beta_p\) 进入整数对象；张量随 \(X\) 变化时它们是 \(X\) 的函数，不预设 \(O(1)\) |
| S10 跨素数耦合 | CP1 构造依赖层 3 或 4；CP2 局部下界不是各素数处由构造本身付费的下界之和（不落入 X6）；CP3 有独立于张量数据的 E3 型阿基米德上界。缺一即不进入 RH 主线 |
| S11 排除清单 | X1–X6 照用（`Month12.md` §2.2，含末段「排除清单只针对已写定的形状」与「X1 不扩大」）。X7 草案：「局部下界由张量半不变式的值付费」（第五周否定命题若成立才定稿；例 8.6 是它在单个半不变式上的平凡情形） |

### 6.2 核心公式与证明

(F0) S2：
\[
\mathcal B(X):=\frac bm=b^{1-J}=X^{-\frac{J-1}{2J+100}}.
\]
*核对.* \(X=b^{2J+100}\)，\(\log_X(b^{1-J})=\frac{1-J}{2J+100}\)。

(F1) S4：对 \(N\in\mathbb Z\setminus\{0\}\)，\(h(N):=\log\lvert N\rvert=\sum_pv_p(N)\log p\)。
*证明.* 算术基本定理：\(\lvert N\rvert=\prod_pp^{v_p(N)}\)，只有有限个 \(v_p(N)\ne0\)；取对数。∎

(F2) S4：\(\mathcal A:=\sum_p\alpha_p\log p\)，\(\alpha_p\in\mathbb Z_{\ge0}\)，支撑有限（A1、A2）。计划 (F2) 中的约束「\(a_p\le v_p(N)\)」现在拆成 (IC) \(\alpha_p\le\beta_p\) 与引理 8.2 \(\beta_p\le v_p(N)\)。

(F3)、(F4)：照计划 §3.1.1，其中 \(\mathcal S(X)=M\)（§7.1），\(\mathcal A_{\mathrm{main}}=MB\)，\(\mathcal A_{\mathrm{exc}}=M\frac bm\)，\(\mathcal A_{\mathrm{round}}=-R_\mu\)。

(F5) S9 (a)：对数域 \(K\)、\(\alpha\in K^\times\)、素数 \(p\)，
\[
v_p\bigl(N_{K/\mathbb Q}(\alpha)\bigr)=\sum_{w\mathrel{\mid}p}[K_w:\mathbb Q_p]\,v_w(\alpha),\qquad v_w(p)=1 .
\]
*证明.* 两条经典事实（Neukirch，*Algebraic Number Theory*，第二章 (4.8) 与 (8.3)；编号凭记忆，未逐页核对原书，按 E7 的要求列为待核对出处，见 §9.1 E7-1）：(i) \(K\otimes_{\mathbb Q}\mathbb Q_p\cong\prod_{w\mid p}K_w\)（作为 \(\mathbb Q_p\)-代数，\(K\) 经各完备化嵌入）；(ii) 对有限扩张 \(E/\mathbb Q_p\)，\(v_p\) 在 \(E\) 上的唯一延拓是 \(v_E(\alpha)=v_p(N_{E/\mathbb Q_p}(\alpha))/[E:\mathbb Q_p]\)。由此：\(N_{K/\mathbb Q}(\alpha)\) 是乘法映射 \(m_\alpha\) 在 \(\mathbb Q\)-向量空间 \(K\) 上的行列式；行列式与基域扩张交换，所以它等于 \(m_\alpha\otimes1\) 在 \(K\otimes\mathbb Q_p\) 上的行列式；经 (i) 的分解，\(m_\alpha\otimes1\) 是各因子上 \(m_\alpha\) 的直和，行列式相乘：\(N_{K/\mathbb Q}(\alpha)=\prod_wN_{K_w/\mathbb Q_p}(\alpha)\)。取 \(v_p\) 并用 (ii)。∎

(F6) S9 (b)：对 \(X\in\mathcal O_{K_w}^N\)，\(\nu_w(X)\) 按 §2 定义，则对每个 \(\deg f\ge1\)、\(f(X)\ne0\) 的整系数半不变式，
\[
v_w(f(X))\ \ge\ \deg f\cdot\nu_w(X)\ \ge\ \deg f\cdot\kappa_w(X),\qquad \nu_w(X)\ge0 .
\]
*证明.* 前一不等号：\(\nu_w\) 是下确界，\(f\) 在被取下确界的集合中。后一不等号：引理 W1.5′（§2），\(\kappa_w\le\nu_w\)。非负：\(f\) 整系数、\(X\) 整，\(f(X)\in\mathcal O_{K_w}\)。∎

(F7) S9 (c)：对 \(N=N_{K/\mathbb Q}(f(X))\ne0\)（\(X\in\mathcal O_K^N\)，\(f\) 如上），
\[
v_p(N)\ \ge\ \Bigl\lceil\deg f\sum_{w\mathrel{\mid}p}[K_w:\mathbb Q_p]\,\nu_w(X)\Bigr\rceil .
\]
*证明.* 由 (F5)、(F6)（把 \(X\) 经 \(K\hookrightarrow K_w\) 看作 \(\mathcal O_{K_w}\) 系数张量），\(v_p(N)\ge\deg f\sum_w[K_w:\mathbb Q_p]\nu_w(X)\)；左边是整数，故不小于右边的上整。∎ 以 \(\kappa_w\) 代 \(\nu_w\) 得较弱、可由显式基变换证书化的下界。

### 6.3 量纲表

| 量 | 类型或单位 | 说明 |
|---|---|---|
| \(h(N)\)、\(\mathcal A\)、\(\mathcal A_{\mathrm{main}}\)、\(\mathcal A_{\mathrm{exc}}\)、\(\mathcal A_{\mathrm{round}}\)、\(H\)、\(H_{\mathrm{main}}\)、\(H_{\mathrm{err}}\)、\(R_\mu\)、\(R_s\)、\(\theta\) | nat | 对数高度 |
| \(B\)、\(\mathcal B(X)\)、\(w(p)\)、\(F(\log s)\) | 加权素数和 | 只能经 S5 乘 \(M\) 换成 nat |
| \(M\)、\(\mathcal S(X)=M\) | 正整数，换算因子 | \(M\cdot(\text{加权素数和})\) 的单位为 nat（A3） |
| \(\alpha_p\)、\(\beta_p\)、\(v_p(N)\) | 非负整数 | 乘 \(\log p\) 后求和为 nat |
| \(\kappa_w\)、\(\nu_w\)、\(d_p\)、\(\Gamma_L\) | 赋值单位（\(v_w(p)=1\)），有理数 | 只经 (F7) 与 §8 的 \(\beta_p\) 进入整数对象 |
| \(\mathcal A/h(N)\)、\(\mathcal A/H\)、\(c_0\)、\(c\) | 无量纲 | 归一化增益与常数 |

V0 中「\(O(1)\) 赋值与 \(X^{-1/2+o(1)}\) 比较」的写法已删去（计划 §3.1）；本表把这一点写成规则：赋值单位与加权素数和不能直接比较，必须分别经 \(\beta_p\) 与 \(\alpha_p\) 换成整数指数。

---

## 7. W1-S5：指数分配定理（任务 5、8）

### 7.1 测度尺度：规范化 \(\mu(H)=1\)

启动审核 §2 第 2 条指出：不约束质量时，放大 \(\mu\) 就放大解析侧指数与超额，而张量侧没有相应的赋值能力。本文采用**规范化**：\(\mu\) 是 \(H\) 上的 Borel 概率测度，\(\mu(H)=1\)，整体尺度只由整数 \(M\) 承担，\(\mathcal S(X)=M\)。不采用「一般测度 + 质量上界」的方案：一般测度 \(\mu\) 与 \(\mu/\mu(H)\) 只差尺度 \(\mu(H)\)，并入 \(M\) 后 \(M\mu(H)\) 一般不是整数，规范化在不损失一般性的同时保持 \(M\) 为整数。最终是否可用仍由 (IC) 判定（§8），不能只靠调整 \(M\) 满足 A5。

规范化后的一个直接上界：\(c_p(\mu)\le1\)，\(w(p)\le\frac{\log p}p\)，所以
\[
\alpha_p\le\Bigl\lfloor\frac Mp\Bigr\rfloor\qquad\text{对一切}\ p. \tag{7.1}
\]

### 7.2 M2 的陈述与证明

**设定.** 假设 `RegularL`（于是 core 是 band，core \(\subseteq[1/b,b]\)）；\(H\subseteq[1/b,b]\) 为 band；\(\mu\) 为 \(H\) 上的 Borel 概率测度；整数 \(M\ge1\)。令 \(P_*=[X/b^2,Xb^2]\)，
\[
c_p(\mu):=\mu\{s\in H:\ p\in P(s)\},\qquad \alpha_p:=\Bigl\lfloor\frac{M\,c_p(\mu)\,w(p)}{\log p}\Bigr\rfloor .
\]

**可测性.** \(\{s\in H:p\in P(s)\}=H\cap\frac Xp\,\mathrm{core}\)，core 是有限个闭区间之并，所以这是 Borel 集，\(c_p(\mu)\) 有定义。对 \(s\in H\)，\(P(s)\subseteq[X/(bs),Xb/s]\subseteq P_*\)，故 \(F(\log s)=\sum_{p\in P_*}w(p)\mathbf 1[s\in\tfrac Xp\mathrm{core}]\) 是有限个有界 Borel 函数之和，\(\mu\)-可积。

**定理 7.1（M2）.** 在上述设定下：
- **A1** \(\alpha_p\in\mathbb Z_{\ge0}\)。
- **A2** \(\alpha_p\ne0\Rightarrow p\in P_*\)；所以 \(\#\{p:\alpha_p\ne0\}<\infty\)。
- **A3** \(\displaystyle\sum_p\alpha_p\log p=M\int_HF(\log s)\,d\mu(s)-R_\mu\)，\(R_\mu:=\sum_p\Bigl\{\frac{Mc_p(\mu)w(p)}{\log p}\Bigr\}\log p\)，\(0\le R_\mu<\theta(Xb^2)\)。
- **A4** 若另有 `BandExcess`（\(d=1\)）在 \(\mu\)-几乎处处的 \(s\) 上成立（特别地，在 \(H\) 上处处成立），则
\[
\mathcal A=\sum_p\alpha_p\log p\ \ge\ \underbrace{MB}_{\mathcal A_{\mathrm{main}}}+\underbrace{M\tfrac bm}_{\mathcal A_{\mathrm{exc}}=\mathcal S(X)\mathcal B(X)}\ \underbrace{-\,R_\mu}_{\mathcal A_{\mathrm{round}}},\qquad\mathcal A_{\mathrm{exc}}>0 .
\]
- **A5** \(\lvert\mathcal A_{\mathrm{round}}\rvert=R_\mu<\theta(Xb^2)<(\log4)\,Xb^2\)。对 \(c\in(0,1)\)，若
\[
M\ \ge\ \frac{(\log4)\,X\,b\,m}{c},
\]
则 \(\lvert\mathcal A_{\mathrm{round}}\rvert<c\,\mathcal S(X)\mathcal B(X)\)，从而 \(\mathcal A>MB+(1-c)M\frac bm\)。
- **A6** 层次见 §7.6。

*证明.* A1：\(c_p\ge0\)、\(w\ge0\)、\(M\ge1\)，向下取整为非负整数。
A2：\(\alpha_p\ne0\) 蕴含 \(c_p(\mu)>0\)，从而存在 \(s\in H\) 使 \(p\in P(s)\subseteq P_*\)。\(P_*\) 是有界区间，只含有限个素数。
A3：对 \(p\in P_*\) 记 \(x_p=Mc_p(\mu)w(p)/\log p\)，\(\alpha_p=x_p-\{x_p\}\)。对 \(p\notin P_*\)，\(c_p(\mu)=0\)，\(\alpha_p=0\)，\(\{x_p\}=0\)。所以
\[
\sum_p\alpha_p\log p=M\sum_{p\in P_*}c_p(\mu)w(p)-R_\mu,\qquad
\sum_{p\in P_*}c_p(\mu)w(p)=\sum_{p\in P_*}w(p)\int_H\mathbf 1[p\in P(s)]\,d\mu=\int_HF(\log s)\,d\mu ,
\]
有限和与积分交换。\(R_\mu\ge0\) 显然；\(R_\mu\le\sum_{p\in P_*}\{x_p\}\log p\)，若 \(P_*\) 含素数则每项 \(<\log p\)，\(R_\mu<\sum_{p\in P_*}\log p\le\theta(Xb^2)\)；若不含则 \(R_\mu=0<\theta(Xb^2)\)（\(Xb^2\ge2\)）。
A4：\(F(\log s)\ge B+\frac bm\) 对 \(\mu\)-几乎处处的 \(s\) 成立，\(\mu(H)=1\)，故 \(\int F\,d\mu\ge B+\frac bm\)；代入 A3。\(\mathcal A_{\mathrm{exc}}=Mb/m>0\)。
A5：由引理 7.2，\(\theta(Xb^2)<(\log4)Xb^2\)。条件给出 \((\log4)Xb^2\le cM\frac bm\)。代入 A4。∎

**引理 7.2（Chebyshev 型上界，自包含）.** 对整数 \(n\ge1\)，\(\prod_{p\le n}p\le4^{n-1}\)。所以对实数 \(x\ge1\)，\(\theta(x)\le(\lfloor x\rfloor-1)\log4<x\log4\)。
*证明.* 对 \(m\ge1\)：\(\binom{2m+1}m=\binom{2m+1}{m+1}\)，两者都是 \(\sum_k\binom{2m+1}k=2^{2m+1}\) 的项，所以 \(\binom{2m+1}m\le4^m\)。素数 \(p\in[m+2,2m+1]\) 整除 \((2m+1)!\) 而不整除 \(m!\,(m+1)!\)，所以整除 \(\binom{2m+1}m\)，故 \(\prod_{m+2\le p\le2m+1}p\le4^m\)。对 \(n\) 归纳：\(n=1\)：空积为 \(1=4^0\)；\(n=2\)：\(2\le4\)。\(n\ge4\) 为偶数：\(n\) 不是素数，\(\prod_{p\le n}p=\prod_{p\le n-1}p\le4^{n-2}\)。\(n=2m+1\ge3\)：\(\prod_{p\le n}p=\prod_{p\le m+1}p\cdot\prod_{m+2\le p\le2m+1}p\le4^m\cdot4^m=4^{n-1}\)（\(m+1<n\) 用归纳假设）。∎
计划 A5 要求「核对 Chebyshev 型上界的出处」：本文给出自包含证明，不依赖文献。

**M1** 是 \(\mu=\delta_{s_0}\)（\(s_0\in H\)）的特例，\(\mu(H)=1\) 自动成立；A1–A5 照用，\(c_p=\mathbf 1[p\in P(s_0)]\)，A4 只需 `BandExcess` 在 \(s_0\) 处成立。

### 7.3 必要条件的适用前提

以下 §7.4、§7.5 的必要条件都来自 `R8_Reductions.md` :: 命题 2、推论 2′，**只在其权重假设下成立**：存在 \(\kappa\in(0,1]\) 使 \(w(p)\ge\kappa\frac{\log p}p\) 对 \(p\in[X/b^2,U]\)（例如 \(w_0\)，\(\kappa=\frac12\)），且 \(b\ge b_2=\max(q,e^{(B+1)/(2\kappa)+2})\)。候选若只对不满足该假设的权重陈述，本节的必要条件不适用，须另行分析并登记。

### 7.4 M1、M2 的必要条件

**命题 7.3（M1）.** 在 §7.3 的前提下，只通过「`RegularL`，且在某一个 \(s_0\) 处 `BandExcess`」使用解析假设的论证（允许所构造的对象依赖 \(s_0\)、\(L\)、core）不能导出矛盾。所以 M1 下 S7 不可能被证明，S8「该侧不能无条件证明」不满足；M1 只用作换算格式的检验，不支持 R4、R5。
*证明.* 推论 2′ 第一句：该前提由真实配置满足。∎

**命题 7.4（M2）.** 在 §7.3 的前提下，设论证只通过「`RegularL`，且 `BandExcess` 在 \(\operatorname{supp}\mu\) 上成立」使用解析假设。若 \(\operatorname{supp}\mu\) 含于某个 band \(H'\subseteq[1/b,b]\)，\(\log H'\) 的直径 \(\le\varepsilon_0=\frac1{16U}\)，则该论证不能导出矛盾。所以进入 S7、S8 的 M2 候选须 \(\operatorname{supp}\mu\) 的对数直径 \(>\varepsilon_0\)（必要，不充分）。
*证明.* 命题 2 对 \(H'\) 给出 \(L\)、core，使 `RegularL` 与 `BandExcess`（在 \(H'\supseteq\operatorname{supp}\mu\) 上）成立；\(\mu\) 看作 \(H'\) 上的概率测度，A1–A5 照用。论证的前提在这一真实配置中成立。∎

**X2 对照义务.** M2 的 \(\int F\,d\mu\) 是 `BandExcess` 的平均。\(\mu\) 取对数尺度上的均匀测度时，`R8_Reductions.md` :: 命题 4 把它写成 \(\psi\) 型窗口增量的积分；只经这种平均使用 `BandExcess` 的候选须对照 X2（命题 4「范围」段）。这是登记义务，不是本周的结论。

### 7.5 M3：逐 \(s\) 陈述与全局总量

**设定.** \(P_H:=\bigcup_{s\in H}P(s)\subseteq P_*\)；\(\alpha^{(3)}_p:=\lfloor Mw(p)/\log p\rfloor\)（\(p\in P_H\)），其余为 0。

**命题 7.5（M3 的逐 \(s\) 陈述）.** A1、A2 成立。对每个 \(s\in H\)：
\[
\sum_{p\in P(s)}\alpha^{(3)}_p\log p=M\,F(\log s)-R_s,\qquad 0\le R_s<\sum_{p\in P(s)}\log p\le\theta(Xb^2);
\]
在 `BandExcess` 下右边 \(\ge M(B+\frac bm)-R_s\)；\(\mathcal S(X)=M\)；A5 的条件与 M2 相同。
*证明.* 与定理 7.1 的 A3 相同，\(c_p\) 换成 \(\mathbf 1[p\in P(s)]\)。\(P(s)\ne\varnothing\)：`BandExcess` 给出 \(F(\log s)>0\)。∎

**命题 7.6（M3 的全局总量）.** 记 \(\mathcal A^{(3)}=\sum_{p\in P_H}\alpha^{(3)}_p\log p\)。
1. 对每个 \(s\in H\)，\(\mathcal A^{(3)}\ge M(B+\frac bm)-R_s\)；由逐 \(s\) 陈述求和或取最大所得的下界，每一个都只用到 `BandExcess` 在**一个** \(s\) 处成立。
2. 在 §7.3 的前提下，只通过第 1 条的下界使用解析假设的论证不能导出矛盾（命题 7.3）。
3. \(\mathcal A^{(3)}\) 中 \(P_H\setminus P(s)\) 的部分没有由 `BandExcess` 给出的下界，也不能分解为主项与超额：它依赖 \(P_H\) 的结构，`BandExcess` 不控制它。
*证明.* 1：\(\alpha^{(3)}\ge0\)，\(P(s)\subseteq P_H\)，用命题 7.5。2：推论 2′。3：`BandExcess` 只是对每个 \(F(\log s)\) 的下界，不涉及 \(P(s)\) 之外的素数。∎

**结论（门槛「M3 的逐 \(s\) 约束无法形成有效全局总量」）.** M3 的逐 \(s\) 约束只形成与 M1 相同强度的全局下界。**M3 不作为 RH 接口**；它只作为逐 \(s\) 的换算格式登记。候选若要用 \(\mathcal A^{(3)}\) 的更强下界，须另证该下界，此时它是新的分配规则，须按定理 7.1 的格式登记并证明 A1–A6。

### 7.6 A6：层次

| 量 | 层 | 依赖 | 说明 |
|---|---|---|---|
| \(c\) | 0 或 1 | 绝对常数或 \((q,J)\) | A5 的比例 |
| \(M\) | 2 | \(q,J,b,c\) | 取 \(M=\lceil(\log4)Xbm/c\rceil\) 满足 A5；不依赖 \(H,w\)、core、\(s\) |
| \(\mu\) | 3 | \(H\)、\(w\)、\(L\)、core | 不得依赖 \(s\)（层 4）；M1 时 \(s_0\) 若取自 \(H\) 的任意点则在层 4 |
| \(c_p(\mu)\)、\(\alpha_p\) | 3 | \(M\)、\(\mu\)、\(w\)、core | M1 时在层 4 |
| \(\alpha^{(3)}_p\) | 3 | \(M\)、\(w\)、\(H\)、core | 不依赖 \(s\) |

与 S1、E1 兼容：没有在某层使用更后层才选定的量（`Month12.md` §2.3 要求 1）。

**W1-S5 结论.** M2（含 M1）的 A1–A6 与 M3 的逐 \(s\) 陈述都有 HAND PROOF；取整误差由 A5 显式控制（门槛「M2 取整误差无法控制」不触发）；必要条件：M1 不可用，M2 须 \(\operatorname{supp}\mu\) 对数直径 \(>\varepsilon_0\) 并对照 X2，M3 不作 RH 接口。

---

## 8. W1-S5/S9：共同整数指数接口（任务 6）

### 8.1 对象与记号

**候选整数.** 一个候选登记一个表示
\[
N=\prod_{i=1}^rN_{K_i/\mathbb Q}\bigl(f_i(X_i)\bigr)\ne0, \tag{8.1}
\]
\(K_i\) 为数域（可取 \(\mathbb Q\)），\(X_i\in\mathcal O_{K_i}^{N_i}\) 是某个格式的张量，\(f_i\) 是该格式上 \(\deg f_i\ge1\) 的整系数齐次半不变式，每个因子非零。（这是第五周构造类 \(\mathcal C\) 的元素形状；本引理不需要 \(\mathcal C\) 的封闭引理。）

**两组指数.**
- 解析指数 \(\alpha_p\)：定理 7.1 的 M2 分配（含 M1），只依赖 \(M,\mu,w\)、core。
- 张量指数
\[
\beta_p:=\sum_{i=1}^r\Bigl\lceil\deg f_i\sum_{w\mathrel{\mid}p}[K_{i,w}:\mathbb Q_p]\,\nu_w(X_i)\Bigr\rceil ,
\]
依赖 (8.1) 的表示（不只依赖 \(N\)）。

**接口条件 (IC).** 对一切素数 \(p\)：\(\alpha_p\le\beta_p\)。

**定义 8.0（(IC) 的对象；归档修订）.** (IC) 是对**一个候选及其登记的一个表示** (8.1) 陈述的条件，不是对整数 \(N\) 本身的条件：
1. \(\beta_p\) 由表示 (8.1) 的数据 \((K_i,X_i,f_i)_{i\le r}\) 计算；同一个整数 \(N\) 的不同表示可以给出不同的 \(\beta_p\)。
2. 每个候选必须登记所用的表示，并对**该表示**证明 (IC)。
3. 一个表示不满足 (IC)，**不**推出同一整数的一切表示都不满足 (IC)；反之，一个表示满足 (IC) 也只对该表示成立。
以下「候选满足 (IC)」都指「候选及其登记的表示满足 (IC)」。

### 8.2 接口引理

**引理 8.1.** 对 (8.1) 的每个因子，\(\nu_w(X_i)\) 有限且 \(\ge0\)。
*证明.* \(f_i(X_i)\ne0\)，所以 \(\nu_w(X_i)\le v_w(f_i(X_i))/\deg f_i<\infty\)；非负见 (F6)。∎

**引理 8.2（张量侧）.** 对 (8.1)：(1) \(0\le\beta_p\le v_p(N)\) 对一切 \(p\)；(2) \(\#\{p:\beta_p\ne0\}<\infty\)；(3) \(\sum_p\beta_p\log p\le\log\lvert N\rvert\)。
*证明.* (1) 非负由引理 8.1。由 (F7) 对每个因子，\(v_p(N_{K_i/\mathbb Q}(f_i(X_i)))\ge\lceil\cdots\rceil\)；对 \(i\) 求和，\(v_p\) 可加。(2) \(N\ne0\)，只有有限个 \(v_p(N)\ne0\)，由 (1) 其余 \(\beta_p=0\)。(3) 由 (1) 与 (F1)。∎

**定理 8.3（共同整数指数接口）.** 设 M2 分配（\(\mu(H)=1\)）与 (8.1) 的候选满足 (IC)。则：
1. \(0\le\alpha_p\le\beta_p\le v_p(N)\) 对一切 \(p\)，且 \(\alpha,\beta\) 都有限支撑（A2、引理 8.2）。
2. \(\displaystyle\mathcal A=\sum_p\alpha_p\log p\le\sum_p\beta_p\log p\le\log\lvert N\rvert\)。
3. 若另有 `BandExcess`（\(\mu\)-几乎处处）：\(M(B+\frac bm)-R_\mu\le\log\lvert N\rvert\)。若另有 S6 的上界 \(\log\lvert N\rvert\le H(X)\)，则
\[
M\Bigl(B+\frac bm\Bigr)-R_\mu\ \le\ H(X). \tag{8.2}
\]
所以对登记的参数范围证明 \(H(X)<M(B+\frac bm)-\theta(Xb^2)\)，就从 `RegularL`、`BandExcess`、(IC)、S6 导出矛盾——这正是 S7 的内容（§6.1 S7 的逻辑地位）。
*证明.* 1、2 由 (IC) 与引理 8.2。3 由 2 与定理 7.1 A4，再用 \(R_\mu<\theta(Xb^2)\)。∎

这回答了启动审核 §2 第 1 条的五项：(1) 记号分开；(2) \(\alpha\)、\(\beta\) 对应同一个 \(N\) 由 (IC) 的陈述方式保证（\(\beta\) 由 \(N\) 的表示 (8.1) 计算，(IC) 对这一个 \(N\) 陈述）；(3)–(5) 即定理 8.3 第 1、2 条。**(IC) 本身是逐候选的证明义务**：它比较层 3 的解析数据（\(w\)、core、\(\mu\)）与候选的张量数据，本周没有候选，所以没有实例化。

### 8.3 推论与例

**推论 8.4（与 \(b\) 无关的候选不可能）.** 设 \(N\) 只依赖层 \(\le1\) 的量（从而与 \(b\) 无关），\(c\in(0,1)\)，\(M\) 满足 A5。则对充分大的 \(b\)，在 `BandExcess` 下 (IC) 不成立。
*证明.* 由 A5，\(\mathcal A>MB>0\)，所以某个 \(\alpha_p\ge1\)，且由 A2，\(p\ge X/b^2=b^{2J+98}\)。(IC) 与引理 8.2 给出 \(p\mid N\)。\(b^{2J+98}>\lvert N\rvert\) 时不可能。∎
所以候选至少依赖层 2；S8、CP1 另要求依赖层 3 或 4。

**推论 8.4 的范围（归档修订）.** 只在 A5 与 `BandExcess` 之下、对与 \(b\) 无关（只依赖层 \(\le1\)）的候选成立；结论对**任何表示**都成立，因为证明只用到 \(p\mid N\)（由引理 8.2 (1)，对每个表示都有 \(\beta_p\le v_p(N)\)）。它不是关于依赖层 2 及以上的候选的结论。

**例 8.5（(IC) 必要而不充分：全局上界整数）.** 令 \(N_{\mathrm{u}}:=\prod_{p\in P_*}p^{\lfloor M/p\rfloor}\)（只依赖层 2）。它可以写成 (8.1)：取 \(r=1\)、\(K=\mathbb Q\)、1×1×1 格式、\(X=(N_{\mathrm u})\)、\(f(X)=X\)（1×1×1 上的半不变式，\(\chi(g)=g_1g_2g_3\)），此时 \(\nu_p(X)=v_p(N_{\mathrm u})\)（1×1×1 的整系数半不变式是 \(cX^k\)，\(c\in\mathbb Z\setminus\{0\}\)），\(\beta_p=v_p(N_{\mathrm u})\)。
1. 由 (7.1)，(IC) 对**一切**层 3 数据（\(H,w\)、core、\(\mu\)）成立。
2. 设 \(b>e^5\)，\(c\in(0,1)\)，\(M\) 满足 A5。则 \(\log N_{\mathrm u}>\mathcal A\)，对一切满足 `RegularL` 的 \(w\)、core、\(\mu\) 无条件成立（不用 `BandExcess`）。所以对 \(N_{\mathrm u}\)，S7 要求的 \(\mathcal A>H\ge\log N_{\mathrm u}\) 与这一无条件不等式相反：任何证明它的论证本身已经不经 \(N_{\mathrm u}\) 从前提导出矛盾，\(N_{\mathrm u}\) 不提供任何信息。
*证明.* 1：(7.1)。2：用 `R8_Reductions.md` :: 引理 M（K1，自包含，已审核）：\(\lvert S(x)-\log x\rvert<2\)（\(x\ge2\)），\(S(x)=\sum_{p\le x}\frac{\log p}p\)。一方面 \(\log N_{\mathrm u}\ge M\sum_{p\in P_*}\frac{\log p}p-\theta(Xb^2)>M(4\log b-4)-\theta(Xb^2)\)。另一方面 \(F(\log s)\le\sum_{X/(bs)\le p\le Xb/s}\frac{\log p}p<2\log b+4+1\)（区间左端点若为素数多计一项 \(\frac{\log y}y<1\)），由 A3，\(\mathcal A\le M\int F\,d\mu<M(2\log b+5)\)。相减：\(\log N_{\mathrm u}-\mathcal A>M(2\log b-9)-\theta(Xb^2)\)；由 A5 的条件 \(\theta(Xb^2)<cMb/m<M\)，右边 \(>M(2\log b-10)>0\)。∎
这个整数的局部赋值完全由构造本身付费，超额不出现在任何一侧，属于 X6 的形状（S10 CP2）。它说明：**(IC) 只保证 \(\alpha\) 被同一个整数承接，不保证缺口不等式**；真正的约束在 S6、S7、S8。

**例 8.5 的范围（归档修订）.** 这是**一个具体整数** \(N_{\mathrm u}\) 及其一个具体表示（1×1×1、\(f(X)=X\)）的例子，结论是「(IC) 不是充分条件」。它**不**推广成普遍否定定理：不推出满足 (IC) 的候选都不提供信息，也不推出依赖层 2 的候选都不可能。与推论 8.4 的范围分开：推论 8.4 是 A5、`BandExcess` 下对与 \(b\) 无关候选的否定结论；例 8.5 是对一个依赖层 2 的具体整数的观察。

**例 8.6（单个半不变式不提供超出整数本身的信息）.** 2×2×2、\(f=\mathrm{Det}\)、\(X\in\mathcal O_K^{2\times2\times2}\)，\(\mathrm{Det}\,X\ne0\)。命题 S0.3 的恒等式 \(f^4=f(\mathrm{GHZ})^4\mathrm{Det}^{\deg f}\) 在 \(\mathbb Z[X_x]\) 中成立，所以对 \(\mathcal O_{K_w}\) 系数也有 \(v_w(f(X))=v(f(\mathrm{GHZ}))+\frac{\deg f}4v_w(\mathrm{Det}\,X)\ge\frac{\deg f}4v_w(\mathrm{Det}\,X)\)，等号在 \(f=\mathrm{Det}\) 时成立，\(\nu_w(X)=v_w(\mathrm{Det}\,X)/4\)。于是 \(\beta_p=\bigl\lceil\sum_w[K_w:\mathbb Q_p]v_w(\mathrm{Det}\,X)\bigr\rceil=v_p(N_{K/\mathbb Q}(\mathrm{Det}\,X))\)：张量侧下界恰好等于整数本身的赋值。这是 X7 草案在单个半不变式上的平凡情形；一般情形（\(\mathcal C\) 全体）是第五周的任务，本周不证明。

**W1-S5/S9 结论.** 接口引理（引理 8.2、定理 8.3）有 HAND PROOF；(IC) 是每个候选必须单独证明的条件，本周没有候选，因此**接口在结构上成立、在实例上未建立**。

---

## 9. Bridge Spec 与 R8 入口判据的对应表（任务 7）

逐项核对 `ANTP-RH/Research/MonthlyPlans/Month12.md` §二 2.1（E1–E7）、2.2（X1–X6）、2.3（参数依赖表）原文；不凭名称推定。

| Bridge Spec | 对应的 R8 条件 | 关系与差别 | 证明或定义位置 | 状态 |
|---|---|---|---|---|
| S1 | E1（量词依赖）与 §2.3 | E1 要求登记 \(N\) 对 \(s\) 的依赖并填 §2.3；S1 照用 §2.3 五层与要求 1–3，另登记 \(M\)、\(\mu\)、\(c\)、张量数据的层次。E1 的「完整定义，不含适当选取」由 S9 的显式表示 (8.1) 承担 | §6.1 S1；§7.6 | 已核对；部分对应（S1 更细） |
| S2 | E6（超额尺度 \(X^{-1/2+o(1)}\)） | E6 只写数量级；S2 给出精确值 (F0) 与单位 | §6.2 (F0) | 已核对；部分对应 |
| S3 | 无直接条目；E5 的「core 局部主项」 | 第三阶段新增的记账规则；E5 只计 core 主项与之相容 | §6.1 S3 | 第三阶段新增，不是 R8 条件 |
| S4 | 无 | 第三阶段新增（统一量纲） | §6.2 (F1)、§6.3 | 第三阶段新增，不是 R8 条件 |
| S5 | 部分对应 E4、E6；必要条件来自推论 2′、命题 2、命题 4 | R8 没有指数分配定理；S5 把 E4 的「超额进入局部下界」写成精确换算，把取整误差纳入 E6 的误差预算 | §7 | 已核对；部分对应 |
| S6 | E3 | 机制要求逐字照用；S6 另加 CP3（不以张量数据为小性来源）与层次登记，严于 E3 | §6.1 S6 | 已核对；S6 更严 |
| S7 | E5 + E6 | E5 要求 \(\frac{\text{core 局部主项}}{\text{阿基米德主项}}\ge c_0>0\)；S7 (i) 另要求 \(\mathcal A_{\mathrm{main}}\ge H_{\mathrm{main}}\)。E6 只要求列出误差，S7 (iii) 要求证明误差小于超额项。S7 严于 E5、E6 | §6.1 S7；计划 (F4) | 已核对；S7 更严 |
| S8 | E4 + E2 | E4 逐字照用；E2 的「非零性是否用到超额」由 S8 的「超额进入非零性或局部下界」部分覆盖；非零性本身由 S9 的 \(N\ne0\) 要求承担 | §6.1 S8 | 已核对；部分对应 |
| S9 | E1（「代数整数取范数后的整数」） | E1 只允许取范数；S9 给出范数公式与张量下界 (F5)–(F7) 及接口 §8，属第三阶段新增内容 | §6.2、§8 | 已核对；部分对应 |
| S10 | E1/§2.3（CP1）、X6（CP2）、E3（CP3） | 三条分别是已有条件在跨素数耦合类上的重述，无新增判据 | §6.1 S10 | 已核对 |
| S11 | X1–X6 | 照用原文（含末段两条限定）；X7 是第三阶段新增草案，未定稿 | §6.1 S11 | 已核对；X7 待第五周 |
| — | **E7（外部输入）** | Bridge Spec 没有对应字段。计划的一般规则（外部内容「外部声称，本项目未复核」、经典结果注明出处）只是部分相关，不是 S 字段 | — | **Bridge Spec 未覆盖** |

**规则核对.** (1) E1–E6 都至少出现在一行中；E7 标为「Bridge Spec 未覆盖」。(2) S3、S4 标为「第三阶段新增，不是 R8 条件」。(3) 部分对应的差别都已写明。

**建议（由审核决定）.** 把 E7 作为 R5 的附加条件写入冻结版本：「R5 另须满足 E7：不使用外部未核验结论，经典结果列出出处」。项目方不自行修改冻结集合。

**审核决定（归档修订）.** 第一周审核采纳，冻结措辞为：「R5 除满足 S1–S10 外，还必须满足 E7：所有外部引用的数学定理、文献和证明输入均有可核验出处；未核验内容不得作为证明前提；经典结果必须标明来源和适用条件。」已写入 `Plan/Phase3.md` §3.3 的 R5。

### 9.1 E7 核验表（归档修订）

本文引用而**未逐页核验**的外部出处，以及未在本项目内独立审核的输入。已有手写证明的项只核对引用是否准确、假设是否匹配。「状态」只描述出处核验，不改变数学结论的审核等级。

| # | 引用 | 本文用途 | 所用版本与适用条件 | 本项目的独立论证 | 出处核验状态 |
|---|---|---|---|---|---|
| E7-1 | Neukirch，*Algebraic Number Theory*，第二章 (4.8)（\(K\otimes\mathbb Q_p\cong\prod_{w\mid p}K_w\)）与 (8.3)（赋值延拓 \(v_E=v_p\circ N_{E/\mathbb Q_p}/[E:\mathbb Q_p]\)） | (F5) 的证明 | \(K\) 数域，\(p\) 素数；\(E/\mathbb Q_p\) 有限扩张 | 无（两条事实作为输入） | **待核验**：编号凭记忆，书目版次与条目编号未逐页核对。核验前 (F5) 的结论按审核意见「数学通过、引用待核验」处理，不作为 R5 的证明前提 |
| E7-2 | Hensel 引理（强形式） | §5.5 D5 (iii)；第二阶段引理 W3.4 第 2 条 | \(\mathcal O_L\) 完备离散赋值环，\(F\in\mathcal O_L[Y]\)，\(y\in\mathcal O_L\)，\(v(F(y))>2v(F'(y))\) ⇒ \(F\) 在 \(\mathcal O_L\) 中有根 \(\equiv y\)。本文只用于 \(F=Y^2-D\) | 无（作为经典输入；可用 Newton 迭代自证，本周不补） | **待核验**：未指定书目与条目。所用假设与上式逐项匹配（\(v(F'(y))=v(2)+v(D)/2\)） |
| E7-3 | `R8_Reductions.md` :: 命题 2 | 命题 7.4（M2 的必要条件） | 原文假设：\(q\ge2\)，\(J\ge2\)，\(d\in\mathbb N\)，\(\kappa\in(0,1]\)，\(w\ge0\) 且 \(\kappa\frac{\log p}p\le w(p)\)（\(p\in[X/b^2,U]\)），\(b\ge b_2=\max(q,e^{(B+1)/(2\kappa)+2})\)，band \(H\subseteq[1/b,b]\) 的对数直径 \(\le\varepsilon_0=\frac1{16U}\) | ANTP-RH 内部手写证明，已审核（只读） | **引用已核对**（本次重读原文）：§7.3 的前提与原文一致；原文另有 \(q\ge2\)、\(J\ge2\)、\(d\in\mathbb N\)、\(w\ge0\) 四条，在 ANTP-RH 的设定中恒成立，§7.3 补记于此 |
| E7-4 | 同上 :: 推论 2′ | 命题 7.3（M1）、命题 7.6 第 2 条 | 假设同命题 2（\(b\ge b_2\)，\(s_0\in[1/b,b]\)） | 同上 | **引用已核对**：两处只用推论 2′ 第一句（单点前提由真实配置满足），与原文一致 |
| E7-5 | 同上 :: 命题 4 | §7.4 的 X2 对照义务 | \(I\subseteq[-\log b,\log b]\) 为区间，\(C\) 为有限个区间之并，\(w\ge0\) | 同上 | **引用已核对**：本文只登记对照义务，不使用其结论作证明前提 |
| E7-6 | 同上 :: 引理 M（K1） | 例 8.5 第 2 条 | 对实数 \(x\ge2\)：\(\lvert S(x)-\log x\rvert<2\)。原文证明用 Legendre 公式与 \(\theta(n)\le n\log4\)，后者引 Mathlib（`Chebyshev.theta_le_log4_mul_x`） | ANTP-RH 内部证明，已审核；\(\theta(n)\le n\log4\) 另有本文引理 7.2 的自包含证明 | **引用已核对**；Mathlib 条目是机器核验的外部输入，本文未重新核对其版本 |
| E7-7 | 赋值延拓的唯一性；\(\mathcal O_L\) 上的 Smith 标准形；线性规划强对偶 | 只作为已审核结论（定义 W1.1、命题 W1.8、W4.6）的依赖，见 §1 | 各自的标准假设（完备域的有限扩张；PID；有限维可行 LP） | 无 | **待核验**：未指定书目。本文不直接使用它们作新的证明前提 |
| E7-8 | Cayley 不变式环、Gauss 引理 | 不使用 | — | 命题 S0.3 与脚本 (H) 的精确展开替代 | 不需要 |
| E7-9 | Chebyshev 型上界 | 引理 7.2（A5） | — | 本文自包含证明 | 不需要 |

**结论.** E7-1、E7-2、E7-7 的出处待核验；在核验之前，它们不得作为任何 R5 候选的证明前提（冻结措辞第二句）。本周的结论中只有 (F5) 直接依赖待核验出处（E7-1），状态如审核所定：数学通过，引用待核验。

**进入 R8 第二周条件的对照.** `Month12.md` §2.1 末段：E1–E5 全部手写论证，§2.3 依赖表完整，E6 已列出，E7 满足。按上表，满足 S1–S10 且满足 E7 的候选覆盖这一条件；所以「R5 + E7」才构成 R8 的重启输入。本阶段不预期达到，也不声称获得 R8 重启资格。

---

## 10. 筛选记录（计划 §5 第一周第 9 条）

### 10.1 第 2 类：Placed / networked tensors（只写准入分析）

| 字段 | 回答 |
|---|---|
| 代数载体 | 张量加上额外结构（位置、网络、图）；格式与系数环未写定 |
| 经典数据 | 未写定：需要在额外结构下冻结 \(I\)、\(I^+\) 的对应物，本阶段没有 |
| 反坍缩签名 | 无具体预期 |
| 轨道控制 | **准入前置条件**：额外结构在合法变换（\(G(\mathcal O_L)\) 与所选的结构自同构）下的不变性证明；人为指定的几何代价不准入 |
| 局部增益 | 未知 |
| Bridge Spec | 没有登记 S1 层次、S5 模式、S9 代入式；若进入，S9 的 \(\beta_p\) 只能来自整系数半不变式（§8），额外结构须说明如何进入 (8.1) |
| 失败条件 | 不变性证不出，或额外结构的代价不是由合法变换诱导的 |
| 当前等级 | R0（没有写出完整定义）；本阶段不做计算 |

### 10.2 第 3 类：多重与跨素数耦合（S10 条件）

准入条件为 S10 的 CP1–CP3（§6.1），并加上本周得到的两条：(i) 由推论 8.4，候选至少依赖层 2，CP1 要求依赖层 3 或 4；(ii) 由例 8.5，满足 (IC) 的整数可以完全由构造付费（X6），所以 CP2 必须对 \(\beta_p\) 的来源逐素数说明：\(\beta_p\ge\alpha_p\) 在 \(p\in P_*\) 上的成立依赖于哪一部分层 3 数据。当前等级 R0（无候选）；具体构造审查在第五周。

---

## 11. 冻结清单（任务 4、8 的交付；审核通过后冻结）

| 对象 | 冻结内容 | 位置 |
|---|---|---|
| \(I\)、\(I^+\)、\(I^+_{\mathrm{all}}\)、等价关系 | 计划 §3.2 原文，不增不减 | 计划 §3.2 |
| D1–D6 | 定义照计划；D1 的变换公式按行向量写定；D5 (iii) 的证明改用 Hensel 界 | §5 |
| R0–R5、R1-int–R3-int | 计划 §3.3、§3.3.1 原文 | 计划 |
| Bridge Spec S1–S11 | §6.1 的写定稿与 §6.2 的公式；(F2) 的 \(a_p\) 改为 \(\alpha_p\)，约束拆为 (IC) 与引理 8.2 | §6 |
| S5 | M2（\(\mu(H)=1\)，含 M1）为唯一的 RH 接口模式；M3 只作逐 \(s\) 格式登记 | §7 |
| 接口 | \(\alpha_p\)、\(\beta_p\) 与 (IC)；R4 的 S5、S9 须连同 (IC) 一起成立 | §8 |
| R8 对应表 | §9；E7 的增补待审核决定 | §9 |
| 定义表 | §2 | §2 |

**提请审核决定的三点.** (1) 是否把 E7 写入 R5（§9）——**已采纳**，冻结措辞见 §9。(2) 是否在 R4 的文字中明确「S5、S9 须经 (IC) 对同一个 \(N\) 成立」（本文已按此执行，计划原文没有）。(3) 是否接受 M3 不作 RH 接口的结论（§7.5）。

**未结案.** C 层（第二阶段第一周）仍暂缓独立结论，在依赖表（§1）中标为未结案；§3 的开放问题不在本周处理。

---

## 12. 准入门槛自评（启动审核 §4；项目方建议，由审核裁定）

| 门槛 | 本周结果 | 是否触发 |
|---|---|---|
| S5、S9 分别证明，且共同指数接口成立 ⇒ 可以进入第二周 | S5（M2 的 A1–A6）与 S9（(F5)–(F7)）都有 HAND PROOF；接口引理与定理 8.3 有 HAND PROOF；(IC) 是逐候选义务，本周无候选可实例化 | 由审核裁定「接口成立」是否包括尚未实例化的 (IC) |
| S5 通过但 S5/S9 不能对应同一整数 ⇒ 只允许纯局部研究 | 没有出现「不能对应」的证明；对应关系的一般形式已证，实例待候选 | 未触发 |
| M2 取整误差无法控制 ⇒ 不进入 RH 主线 | A5 给出显式控制（引理 7.2 自包含） | 未触发 |
| M3 逐 \(s\) 约束无法形成有效全局总量 ⇒ M3 不作 RH 接口 | 命题 7.6：只形成与 M1 同强度的全局下界 | **触发（只对 M3）**：M3 不作 RH 接口 |
| D1–D6 存在错误 ⇒ 暂停 | 未发现错误 | 未触发 |
| R8 对应关系未完成 ⇒ 不得声称 R8 重启资格 | 对应表完成；E7 未覆盖，建议增补 | 对应表完成；本阶段不声称 R8 重启资格 |

**项目方建议.** 第二周（秩 1 扩张响应谱）按计划作为局部研究进行；第二至四周的任何候选进入 RH 主线，须在第五周对该候选证明 (IC)（连同 S6、S8、S10），不以本周的结构性引理代替。若审核认为「接口成立」须有实例，则第二周按「纯局部研究」进行——第二周的研究内容本身不变，只是结论不进入 RH 主线。

**本周没有做的事.** 没有新计算、没有新脚本、没有 Lean，没有修改 ANTP-RH，没有重启 R8，没有开始第二周及以后的任何任务。

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
