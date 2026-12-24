# ATG-PM：Arithmetic Tensor Geometry and Mathematical Physics

| 项 | 内容 |
|---|---|
| 立项 | 2026-12-22，用户决定 |
| 前身 | [ANTP-RH](https://github.com/dgdxzgj-prog/ANTP-RH)（已暂停封存，见该仓库 `Audit/Month12.md` §10）。本项目只读引用它，不修改它 |
| 状态 | 第一阶段计划 V0 审核有条件通过（B+，[`Audit/Phase1_PlanReview.md`](Audit/Phase1_PlanReview.md)），按 V0.1 启动。第一周审核 B+，有条件通过（[`Audit/Week01_Review.md`](Audit/Week01_Review.md)），计划 V0.2 修订后批准。第二周审核 B+，有条件通过（[`Audit/Week02_Review.md`](Audit/Week02_Review.md)）：[`Week02/LocalFunctional.md`](Week02/LocalFunctional.md)（候选 p-进 Gibbs 支撑泛函：K0 限于已证类；K3 部分；K2 只得次可加，为上界型候选）。第三周审核 A−，通过，须修订（[`Audit/Week03_Review.md`](Audit/Week03_Review.md)）：[`Week03/DegenerateTensors.md`](Week03/DegenerateTensors.md)（模 \(p\) 退化的最小张量 \(T_p\)、\(S_p\)；半不变式证书与一阶公式）。第四周（计划 V0.4）审核 A−，有条件通过（[`Audit/Week04_Review.md`](Audit/Week04_Review.md)）：[`Week04/Theory.md`](Week04/Theory.md)（统一证书与夹逼；\(\kappa_2(T_2)=1/4\)；\(p\) 奇的 2×2×2 正规形；直和：无条件混合基上界与 O2 的条件一阶闭合；张量积：特定类上的条件一阶结果，依赖经典定理）、[`Week04/Literature.md`](Week04/Literature.md)（文献核查；K5 为经典局部—全局上界，作为创新线停止）。**四周研发已结束；第一阶段阶段审计（计划 V0.5）待审核**：[`Audit/Phase1.md`](Audit/Phase1.md)（研究任务执行合格；未取得非平凡新定理——建议结论，由审核决定）。**第二阶段计划**：V0 审核 B+，V1 复审 A−、原则上通过（[`Audit/Phase2_PlanReview.md`](Audit/Phase2_PlanReview.md)），按三处小修订定为 V1.1：[`Plan/Phase2.md`](Plan/Phase2.md)（按审核意见 [`Audit/Phase2_PlanGuidance.md`](Audit/Phase2_PlanGuidance.md) 的次序：第零步基础复核 → 有限扩张理论 → \(T_2\) → 一般张量 → ATG 接口评估）。**计划 V1.1 已通过；第零步（第一阶段基础结论复核）已完成并通过（A−，[`Audit/Phase2_Step0_Review.md`](Audit/Phase2_Step0_Review.md)）**：[`Phase2/Step0_Foundations.md`](Phase2/Step0_Foundations.md)（B1–B7 未发现使结论失效的错误；B8、B9 未通过，由第一周重证）。**第一周（有限扩张的严格定义与基本定理）A−，有条件通过（[`Audit/Phase2_Week1_Review.md`](Audit/Phase2_Week1_Review.md)）**：A、B 层通过并归档——[`Phase2/Week1_Extensions.md`](Phase2/Week1_Extensions.md)（\(\kappa_p\le\kappa_L\le\nu_p\)；\(\mathrm{GL}/\mathrm{SL}\) 同值；统一顶点分母；\(\mathcal O_L\) 上的归约引理）；C 层暂缓，**补证待审核**——[`Phase2/Week1_LiteratureMap.md`](Phase2/Week1_LiteratureMap.md)、[`Phase2/Week1_LiteratureMap_Addendum.md`](Phase2/Week1_LiteratureMap_Addendum.md)（Burnol–Maculan：原定理 1.16/1.17 路线放弃，改用推论 4.10 + 定理 4.9 + 引理 4.12 + Kempf 定理 1.4；\(\kappa_p^\infty=\nu_p\) 仍为「经推导适用，待审核」，若获批即为经典结论）。第二轮补充（引理 E、Kempf 引用核实）同样待审核。C 层作为独立文献审计继续，不阻塞第二周。**第二周（\(T_2\) 的扩张稳定化）A−，有条件通过，已修订归档（[`Audit/Phase2_Week2_Review.md`](Audit/Phase2_Week2_Review.md)）**：[`Phase2/Week2_T2.md`](Phase2/Week2_T2.md)（\(\kappa_L(T_2)=\min(\rho(L),3)/4\)，\(\rho(L)=\sup_{y\in\mathcal O_L}v(2-y^2)\)；一切有限非分歧扩张保持 \(1/4\)；增益当且仅当 \(e_L\) 为偶数；\(\mathbb Q_2(\sqrt2)\) 上的显式证书给出 \(3/4\)，不依赖 C 层；最小分歧指数 \(E=2\)；只针对 \(T_2\)）。**第三周 A−，有条件通过，已修订归档（[`Audit/Phase2_Week3_Review.md`](Audit/Phase2_Week3_Review.md)）**：[`Phase2/Week3_General.md`](Phase2/Week3_General.md)（\(p=2\)、模 \(\pi\) 秩 \(\ge2\)、\(\mathrm{Det}\ne0\) 的 2×2×2 张量：\(\kappa_L(T)=\frac14\min(v(D),\sup_yv(D-y^2)-2)\)，\(D=\mathrm{Det}\,T\)；在 \(\mathbb Q_2(\sqrt D)\) 上达到 \(\nu_2\)；秩 1 情形开放）。**第四周 A−，有条件通过（[`Audit/Phase2_Week4_Review.md`](Audit/Phase2_Week4_Review.md)）**：[`Phase2/Week4_Interface.md`](Phase2/Week4_Interface.md)（2×2×2、\(\mathrm{Det}\ne0\)：\(\kappa_p^\infty=\nu_p\)，\([L:\mathbb Q_p]\le4\) 达到；\(\kappa^\infty\) 在 \(\otimes\) 下可加、\(\oplus\) 下平均；\(\kappa_p\) 在 \(\otimes\) 下严格超可加，\(\kappa_2(T_2\otimes T_2)\ge1\)，记为结构性限制；L0）、**第二阶段阶段审计终稿**：[`Audit/Phase2.md`](Audit/Phase2.md)（研究任务执行合格，ATG 接口未通过，建议结束当前 ATG 对接路线；审核不批准直接进入下一阶段 ATG 几何研究）。**第三阶段计划**：V0 审核 B+，有条件通过，战略方向通过、暂不批准启动（[`Audit/Phase3_PlanReview.md`](Audit/Phase3_PlanReview.md)）；第二阶段 ATG 接口研究路线结束（审核同意）。V1 再次审核 A−，有条件通过，暂不批准第一周启动（[`Audit/Phase3_PlanV1_Review.md`](Audit/Phase3_PlanV1_Review.md)）。V1.1 之后的再次审核维持 A−，有条件通过，仍不批准启动（[`Audit/Phase3_PlanV1_Recheck.md`](Audit/Phase3_PlanV1_Recheck.md)）。**V2（`d5cfc1b`，CI #22）启动审核原则上批准第一周，范围限定**（[`Audit/Phase3_Week1_Launch.md`](Audit/Phase3_Week1_Launch.md)）；**第一周 A−，有条件通过，已修订归档**（[`Audit/Phase3_Week1_Review.md`](Audit/Phase3_Week1_Review.md)）：[`Phase3/Week1_Foundations.md`](Phase3/Week1_Foundations.md)（D1–D6 手写证明；Bridge Spec S1–S11 写定稿；W1-S5：M2 取 \(\mu(H)=1\) 的 A1–A6，M3 不作 RH 接口；W1-S5/S9 共同整数接口引理，接口条件 \(\alpha_p\le\beta_p\) 为逐候选义务；R8 对应表；三项归档修订：IC 按候选与表示、例 8.5 与推论 8.4 范围分开、E7 核验表；F5 数学通过、引用核验待完成）。**E7 已写入 R5 的附加条件。第二周（纯局部 p-进研究）A−，有条件通过，已修订归档**（[`Audit/Phase3_Week2_Review.md`](Audit/Phase3_Week2_Review.md)；补依赖闭包表、W2.3 范围限定、不申请新颖性；停止条件一触发，方向 A 在非退化 2×2×2 停止）：[`Phase3/Week2_Response.md`](Phase3/Week2_Response.md)（定理 W2.1：一切 \(p\)、一切有限 \(L/\mathbb Q_p\)、\(\mathrm{Det}\,T=D\ne0\) 的 2×2×2 张量 \(\kappa_L(T)=\frac14\min(v(D),\sigma_D(L)-2v(2))\)，含模 \(p\) 秩 1；(Col) 对 \(p=2\) 与 \(p\) 奇成立；W3.8 与第一阶段猜想 5.3 获证；\(e_{\min}\) 显式；局部结果，不进入 RH 主线）。**第三周（方向 B，选定 B1：交互项的经典数据决定性）交付待审核**：[`Phase3/Week3_Interaction.md`](Phase3/Week3_Interaction.md)（\(p\) 奇：对一切 \(L\)，\(\Gamma_L(T,U)=0\)，\(\kappa_L(T\otimes U)=\nu(T)+\nu(U)\)，直和取平均，R1-int；\(p=2\) 两块零亏量时同样为 0；\(p=2\) 一般情形 \(0\le\Gamma_L\le d_L(T)+d_L(U)\)，与分歧二次域结构张量 \(S_K\) 的交互项有显式下界 \(\frac14(U_K(D_T)-U_2(D_T))\)；\(p=2\) 有亏量类 B1 本周期未完成，含 W4.11、W4.12 的特例）。RH 主线未准入。[`Plan/Phase3.md`](Plan/Phase3.md)（V2：S5 改为指数分配定理，处理对一切 \(s\) 的超额如何变成有限支撑的整数指数族；交互项评级 R1-int–R3-int 与增益基准；限制标量的对应引理；核心公式移到表外；第一周建立与 R8 E1–E7 的对应表。V1.1 已补齐 R4 的 S5、S8 要求，交互项评级 Γ-R1–Γ-R3，第五周整基变换与限制标量的封闭证明要求，\(I^+\) 各分量的严格定义 D1–D6，S5 指数分配与 S9 归一化的强制手写证明；独立的局部张量结构探索，接受 RH 需求筛选；第一周量化 Bridge Spec S1–S11 并冻结 \(I\)、\(I^+\)、\(I^+_{\mathrm{all}}\)；第二周全称命题 \(\mathrm{(Col)}\) 与 \(e_{\min}\)；第三周 B1/B2/B3 三选一；第四周内设冻结检查点与退出选项；第五周对构造类全体的否定命题；不是 RH 证明路线） |
| 验证 | `scripts/` 下全部 10 个 `*_check.py`，例如 `python3 scripts/phase2_w4_check.py`（纯标准库；CI 在每次推送时运行 `scripts/*_check.py`） |
| 日志 | [`RESEARCH_LOG.md`](RESEARCH_LOG.md) |
| Lean | 第一阶段不写 Lean。候选定理经审核后另行申请 |

**RH 未由本项目证明，也未由 ANTP-RH 证明。** 本项目第一阶段不以 RH 为目标。候选仍是「上界型泛函候选」，不称新谱点、新乘积公式。

## 研究问题

算术张量几何（ATG）能否成为一种语言，让以下三类数学结构用**同一组对象与可证明的定理**连接起来？三类结构是：算术局部约束（局部整除、Frobenius），全局几何结构（高度、乘积公式、张量积），以及谱理论（算子、迹、谱不变量）。

核心追踪对象：**同一个几何—算术量的两种独立估计**——由算术约束得到上界，由独立几何构造得到下界。第一阶段只研究这种结构在具体、可复算的对象上能否出现，不研究它能否推出 RH。

## 章程（不可协商）

1. **结构相似不是数学桥梁。** 跨领域进展只按可证明的对应定理计；类比、命名相同、数值吻合都不计。
2. **事先写定判据。** 「非平凡对应」「通过」「失败」的判据在开工前写定（见 `Plan/Phase1.md` §2），事后不加条件，也不放宽条件。
3. **外部材料。** 外部 `openai/math` 的内容凡未经本项目机械核对或独立数学验证，一律标「外部声称，本项目未复核」；不复制、不导入。外部 gain 是几何张量价格之差，不是 von Neumann 熵。立项文件不以外部证明成立为前提：H1(\(\mathbb Q\)) 在 ANTP-RH 中只有一次审核，尚无第二位独立人类读者。
4. **旧成果不重新包装。** ANTP-RH 的 GHZ、有限维熵、Bost–Connes、KMS、饱和斜率、Kronecker 秩等成果是候选工具。引用按 `文件路径 :: 声明名`，保留原证明级别（L0–L2）；只有证明了与 ATG 核心对象的严格映射，才算本项目的新进展。
5. **已知障碍必须先面对。** `ATNP/Tensor/MainModelObstruction.lean :: not_sqrt_log_lower_bound_primeMod`（L2）已排除 ANTP-RH 的 von Neumann 熵模型给出 \(\sqrt{\log m}\) 型下界。任何熵型候选必须先说明它为何不落入该障碍。
6. **谱方向的边界。** 「Z(β)=tr e^{-βH}=ζ(β) 不意味着谱含零点信息」。配分函数含 \(\zeta\) 不是零点的谱解释；不先假设存在 RH 对应的谱。
7. **证明级别。** 沿用 ANTP-RH 的 L0–L4：L0 猜想，L1 已审核的手写证明，L2 Lean 局部验证，L3 项目外独立审计，L4 完整证明链。数值实验与物理解释都不提升级别。
8. **失败如实记录。** 没有满足判据的候选定理，就记失败，不强行进入 Lean，也不把失败写成「值得进一步研究」。

## 方向优先级（第一阶段）

| 方向 | 优先级 | 理由 |
|---|---|---|
| p-adic 几何 × Arakelov 几何 | 第一 | ANTP-RH 在子式整除与 Kronecker 秩上已有 L2 定理，且有现成的具体开放问题（P58、P60） |
| 量子信息 | 第二，仅限秩型不变量 | 熵型路线已有障碍定理；展平秩 = Schmidt 秩是经典事实，不算新桥梁 |
| 谱几何、非交换几何、统计物理 | 第三 | 第一阶段只写进入条件，不开展研究 |

计划详见 [`Plan/Phase1.md`](Plan/Phase1.md)。
