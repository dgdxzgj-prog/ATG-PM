# ATG-PM 第一阶段计划（V0.5：四周研发已结束，阶段审计中）

| 项 | 内容 |
|---|---|
| 依据 | 用户立项意见（2026-12-22）；用户决定：p-adic / Arakelov 优先，量子信息仅限秩型不变量，第一阶段不写 Lean。**V0.2 依据**：用户要求「在理解 openai 的算术张量几何的前提下，找到区别于传统方法、能够与 ATG 对接的方法」 |
| 审核 | V0 计划审核：**有条件通过，B+**，修订后启动（[`Audit/Phase1_PlanReview.md`](../Audit/Phase1_PlanReview.md)）。V0.1 按七项修订清单修改，修改处标「V0.1」。**V0.2 改动见 §0；第一周审核（B+，有条件通过，[`Audit/Week01_Review.md`](../Audit/Week01_Review.md)）裁定「修订后批准」，§4 边界按审核原文修订，第二周按五关顺序执行。第二周审核（B+，有条件通过，[`Audit/Week02_Review.md`](../Audit/Week02_Review.md)）：第三周改为 V0.3，见 §0.3。第三周审核（A−，通过，须修订，[`Audit/Week03_Review.md`](../Audit/Week03_Review.md)）：第四周改为 V0.4，见 §0.4。第四周审核（A−，有条件通过，[`Audit/Week04_Review.md`](../Audit/Week04_Review.md)）：四周研发结束，转入阶段审计，不直接进入第五周，见 §0.5** |
| 状态 | **第一周至第四周：已完成并已审核**（B+、B+、A−、A−）。**阶段审计：已提交**（[`Audit/Phase1.md`](../Audit/Phase1.md)，提交 `75a889c`）。审核对第二阶段的意见是「方向正确，研究次序需调整」（[`Audit/Phase2_PlanGuidance.md`](../Audit/Phase2_PlanGuidance.md)）；第二阶段计划 V0 审核 B+、有条件通过（[`Audit/Phase2_PlanReview.md`](../Audit/Phase2_PlanReview.md)），V1 复审 A−、原则上通过，定为 V1.1（[`Plan/Phase2.md`](Phase2.md)）；第零步已完成并通过（A−，[`Phase2/Step0_Foundations.md`](../Phase2/Step0_Foundations.md)）；第二阶段第一周 A−、有条件通过（A、B 层通过；C 层补证待审核，[`Phase2/Week1_LiteratureMap_Addendum.md`](../Phase2/Week1_LiteratureMap_Addendum.md)）；第二周已批准启动（[`Audit/Phase2_Week2_Launch.md`](../Audit/Phase2_Week2_Launch.md)；C 层不阻塞），第二周 A−、有条件通过并归档（[`Phase2/Week2_T2.md`](../Phase2/Week2_T2.md)）；第三周 A−、有条件通过并归档（[`Phase2/Week3_General.md`](../Phase2/Week3_General.md)）；第四周 A−、有条件通过（[`Phase2/Week4_Interface.md`](../Phase2/Week4_Interface.md)）；第二阶段阶段审计终稿已提交（[`Audit/Phase2.md`](../Audit/Phase2.md)：研究任务执行合格，ATG 接口未通过，建议结束当前 ATG 对接路线）；第三阶段计划 V0 审核 B+、有条件通过（[`Audit/Phase3_PlanReview.md`](../Audit/Phase3_PlanReview.md)），V1 再次审核 A−、有条件通过（[`Audit/Phase3_PlanV1_Review.md`](../Audit/Phase3_PlanV1_Review.md)），再次审核维持 A−（[`Audit/Phase3_PlanV1_Recheck.md`](../Audit/Phase3_PlanV1_Recheck.md)），V2（`d5cfc1b`）启动审核原则上批准第一周，范围限定（[`Audit/Phase3_Week1_Launch.md`](../Audit/Phase3_Week1_Launch.md)），第一周 A−、有条件通过并修订归档（[`Audit/Phase3_Week1_Review.md`](../Audit/Phase3_Week1_Review.md)；E7 写入 R5），第二周 A−、有条件通过并修订归档（[`Audit/Phase3_Week2_Review.md`](../Audit/Phase3_Week2_Review.md)；停止条件一触发），第三周方向 B 选定 B1，交付 [`Phase3/Week3_Interaction.md`](../Phase3/Week3_Interaction.md) 待审核，RH 主线未准入（[`Plan/Phase3.md`](Phase3.md)）。与 [`RESEARCH_LOG.md`](../RESEARCH_LOG.md) 一致 |
| 周期 | 四个研究周期（称第一至四周），以「提交—审核」为单位，不是日历周。全部提交日期为 2026-12-22：第一周 `daabb89`/`4e32260`，第二周 `af131be`，第三周 `c038db4`，第四周 `62bcaf4`；阶段审计为下一次提交 |
| 前身引用 | ANTP-RH 只读，按 `文件路径 :: 声明名` 引用，保留原证明级别 |
| 交付形式 | 手写证明（Markdown）、可独立复算的 Python 脚本、审计文档。无 Lean |

**RH 未由本项目证明。** 第一阶段不以 RH 为目标；任何结果都不写成 RH 进展。

---

## 0. V0.2 改动（修订后批准）

**原因.** 读外部论文后确认：V0.1 的主线（高度字典、L1/L2 局部 Smith 公式、G1/G2 张量积高度）都属于**割 / 子式 / 高度**这一传统路线。外部 ATG 自己在 [ATG] `sec:rank-estimates` 里已经走过这条路线，并说明它缺少求和律、不能区分小 CW 与 GHZ（`Foundations/ATG_Understanding.md` §6）。第一周的高度字典只是外部两点例子的高度版本。照 V0.1 继续，第二、三周的结果大概率都是经典字典，且与 ATG 的核心（谱泛函）接不上。

**改动.**

| 项 | V0.1 | V0.2 |
|---|---|---|
| 第一周主交付 | 定义表、高度字典 | **`Foundations/ATG_Understanding.md`**（ATG 的对象、两个估计、与传统方法的分界）；定义表、高度字典降为两点背景 |
| 第二周 | L1、L2 局部 Smith 公式 | **显式局部泛函**：候选 p-进 Gibbs 支撑泛函的 K0–K4、两点情形的分类（哪些是外部已有的） |
| 第三周 | G1、G2、G3（高度） | **三点精确计算**：小 CW、GHZ、W 张量上的候选值；K5、K6；与割积分的差 |
| 第四周 | 审计 | 不变 |
| G1–G3、L1、L2 | 主线 | **移出主线**，保留在附录 A 备查；只在新主线需要时调用 |

**判据不变.** §2 的 N1–N5、A1–A5、两栏最终报告照旧，不放宽。

**边界调整（须审核同意）.** §4 原写「不研究统计物理」「不做熵型量子信息模型」。候选泛函使用张量支撑上经典分布的 Shannon 熵与 Gibbs 变分原理，这是凸分析工具，不是统计物理模型；它与 `not_sqrt_log_lower_bound_primeMod` 的关系按章程第 5 条先写在 `ATG_Understanding.md` §8.5。若审核认为这仍越界，第二周退回附录 A 的 L1、L2。

**审核裁定（第一周审核）.** 允许，但严格限缩范围；§4 按审核原文修订。审核同时指出：候选确实是熵型数学泛函，不能因称其为凸分析工具就说它不涉及熵模型。

## 0.3 V0.3 改动（第三周；第二周审核批准）

**原因.** V0.2 第三周计划在小 CW、GHZ、W 上计算候选值。第二周发现：这三个张量都是 0/1 张量，单位基下没有非单位元素；若它们维数饱和，或者夹逼式 \(s\rho^\theta_{\mathbb F_p}(\bar X)\le\Pi_{p,\lambda}\le\Pi_{p,0}\) 能用额外的上界闭合，候选值就与 \(\lambda\)、\(p\) 无关，只是经典支撑泛函的重算，看不到任何 \(p\)-进内容。候选的 \(p\)-进内容只可能出现在**模 \(p\) 退化**的张量上。审核同意改变第三周对象。

**改动.**

| 项 | V0.2 第三周 | V0.3 第三周 |
|---|---|---|
| 主对象 | 小 CW、GHZ、W | 模 \(p\) 真正退化的最小张量：2×2×2、2×2×3，系数取 \(0,1,p,p^2\) |
| 筛选 | 无 | \(\rho^\theta_{\mathbb F_p}(\bar T)<\Pi_{p,0}(T)/s\)（夹逼非平凡） |
| CW、GHZ、W | 主计算 | 对照：先判断是否维数饱和；K4 已钉住值的不重做数值优化 |
| K3 | 无 | 先攻 O2：证明一般下界，或构造最小反例 |
| K5 | 小例子数值探查 | 只做探索，不得写乘积公式 |
| 交付 | `Week03/ThreePoint.md` | `Week03/DegenerateTensors.md`、`scripts/degenerate_check.py` |

**判据不变.** §2 的 N1–N5、A1–A5 照旧。

## 0.4 V0.4 改动（第四周；第三周审核批准）

**原因.** 第三周审核要求第四周不盲目扩大例子族，集中做理论闭合、文献核查与 ATG 对接检验，并回答核心问题：「能否找到一种半不变式族，使其在张量积下具有可控行为，并且能为一般直和混合基变换提供统一下界？」原计划第四周的阶段审计（`Audit/Phase1.md`）需要这些结果作为输入，故顺延。

| 项 | V0.3 第四周 | V0.4 第四周 |
|---|---|---|
| 主任务 | 阶段审计 | 理论闭合（一阶证明、统一证书）；文献核查；K5 对接检验；核心问题 |
| 阶段审计 | 第四周交付 `Audit/Phase1.md` | 顺延，何时进行由审核决定 |
| 交付 | `Audit/Phase1.md` | `Audit/Week03_Review.md`、`Week04/Theory.md`、`Week04/Literature.md`、`scripts/week4_check.py`；第三周文档按审核修订 |

**判据不变.** §2 的 N1–N5、A1–A5 照旧。**措辞限制**：不宣称新谱点、新乘积公式。

## 0.5 V0.5 改动（第四周审核：A−，有条件通过）

**审核裁定.** 第三周修订通过，维持 A−；第四周 A−，有条件通过。第一阶段四周研发结束，转入正式阶段审计；**不直接进入第五周扩展**（[`Audit/Week04_Review.md`](../Audit/Week04_Review.md)）。

| 项 | V0.4 | V0.5 |
|---|---|---|
| 当前任务 | 第四周研究 | 三项必须修订（\(\kappa^\infty\) 的严格定义；O2 措辞；本计划元数据）与阶段审计 A1–A5 |
| 阶段审计 | 顺延，时间由审核决定 | **现在进行**，交付 `Audit/Phase1.md` |
| 第五周 / 第二阶段 | — | 不开始；第二阶段方向只在 `Audit/Phase1.md` §A5 中作为建议提出，由审核决定 |
| 本文件元数据 | 标题「四周，V0.4」；「周期」行只写「2026-12-22 起第一周；四周」，不含状态 | 标题、「状态」「周期」两行按实际进度改写，与 `RESEARCH_LOG.md` 一致 |

**元数据核查记录.** 审核指出本文件仍写「四周 V0，待审核」「审核批准后起算四周」「未启动」。在提交 `62bcaf4` 的本文件（及远端 `origin/master`）中逐字检索，这三处字样均未找到；它们是本文件 V0 版本（`30a1093`）第 1 行「（四周，V0，待审核）」与第 6 行「审核批准后起算四周；未启动」的原文，自 `daabb89` 起已不在本文件中（审核看到的可能是旧版本）。无论来源如何，V0.4 的头表确实没有写出各周的完成与审核状态，「周期」一行也容易被读成「从 2026-12-22 起算四个日历周」。V0.5 按上表改写；全文再次检索，上述三处字样不存在。

---

## 1. 出发点：ANTP-RH 留下的具体事实

以下是计划所依赖的已有结果，级别照原项目：

| 事实 | 出处 | 级别 |
|---|---|---|
| 局部整除的全局累积：若 \(p^{k_p}\) 整除 \(M\) 的全部 \(r\times r\) 子式，则对任一非零 \(r\times r\) 子式 \(\Delta\)，\(\prod_p p^{k_p}\le|\Delta|\) | `ATNP/Tensor/LocalGlobalGain.lean :: prod_pow_le_natAbs_of_minorDvd` | L2 |
| 秩下降素数之积不超过 \(|\Delta|\) | `ATNP/Tensor/LocalGlobalGain.lean :: prod_le_natAbs_of_rank_drop` | L2 |
| Kronecker 秩乘性；张量积 / 直和的展平秩 | `ATNP/Tensor/KroneckerRank.lean :: rank_kronecker`、`flatRank₁_castT_iTensorProd`、`flatRank₁_castT_iTensorSum` | L2 |
| 子式整除在 Kronecker 积下的传递 | `ATNP/Tensor/KroneckerRank.lean :: MinorDvd.dvd_of_kronecker`、`det_kronecker_submatrix`、`minorDvd_iflat₁_iTensorProd_iff` | L2 |
| Frobenius 型二元对的精度刻画 | `ATNP/Tensor/LocalGlobalGain.lean :: frobPair_precision_iff`、`minorDvd_iflat₁_frobPair_iff` | L2 |
| 熵模型障碍：\(\sqrt{\log m}\) 型下界不可能 | `ATNP/Tensor/MainModelObstruction.lean :: not_sqrt_log_lower_bound_primeMod` | L2 |
| 饱和斜率 \(\iota\) 在保秩整数限制下不减，不是 Strassen 谱点，不满足乘积公式 | ANTP-RH `Research/Definitions/Month10_SaturatedSlope.md` 定理 5.1、推论 5.2 | L1 |
| 外部路线中乘积公式是 GB-3 与 GB-4 唯一可靠的区别；价格公理链 `FlexPrice` → `Price` → `ColdPrice`，乘积公式是额外命题 `ProductFormulaAt` | ANTP-RH `Research/External/OpenAIMath/Month11_MechanismAudit.md` §A3 | 声明级文本追踪；外部数学内容为「外部声称，本项目未复核」 |
| 未解决：直和高精度子式权重公式；一般 Kronecker 积 \(p\)-进子式权重精确公式 | ANTP-RH `Research/UnresolvedProblems.md` P58、P60 | 开放 |

**观察（L0，第一周核对）**：第一行的不等式是 \(\mathbb Q\) 上乘积公式的整数特例（局部整除之积 ≤ 阿基米德大小）。经典的 Arakelov / Schmidt 高度给出它的精确形式：对**行满秩** \(M\in\mathbb Z^{r\times n}\)，行空间 \(V\) 的高度（饱和格 \(V\cap\mathbb Z^n\) 的协体积）满足
\[
\log H(V)=\log\|\wedge^r M\|_2-\log d_r(M),
\]
其中 \(d_r(M)\) 是全部 \(r\times r\) 子式的最大公因数，\(\|\wedge^rM\|_2^2=\det(MM^{\mathsf T})\)（Cauchy–Binet）。**V0.1**：一般秩 \(M\in\mathbb Z^{m\times n}\)（秩 \(r<m\)）时 \(MM^{\mathsf T}\) 奇异，不能直接代入；须先取行格 \(L(M)\) 的整数基矩阵 \(B\in\mathbb Z^{r\times n}\)，用 \(\log H(V)=\frac12\log\det(BB^{\mathsf T})-\log d_r(M)\)（见 `Foundations/HeightDictionary.md`）。于是「全局量 − 局部量 = 高度 ≥ 0」。这是计划的支点：ANTP-RH 的子式整除框架很可能就是子空间高度的局部部分。若属实，这是**字典**，按 §2 不算非平凡对应；它的价值在于把问题放进一个有现成理论（斜率、逐次极小、Siegel 引理）的框架。

---

## 2. 开工前写定的判据

### 2.1 「非平凡跨领域对应定理」（N1–N5，全部满足才算）

- **N1 对象独立**：两侧对象在各自领域中已有标准定义，不是为了匹配而新造的。
- **N2 陈述精确**：量词、参数范围、适用对象全部写明。
- **N3 证明实质**：证明用到两侧的结构，不是改名或展开定义。
- **N4 有新推论**：推出一个只看任一侧都看不出的结论（新不等式、新障碍或新计算）。
- **N5 不是已知结果**：若在标准文献中已有，则记为「经典字典」，不计入非平凡；查不到文献时写明检索范围，交审核判断。

**V0.1：G1、G2 的预先定位。** G1（张量积高度公式）预计是经典高度的乘法性质，默认记为经典字典。G2（张量积不产生净增益）是 G1 与局部 Smith 公式的直接推论，**不自动满足 N4**。G2 按三步评估，只有第三步成功才可申请 N4：(i) 证明它是正确的结构性障碍（含退化情形）；(ii) 检索是否已有一般理论；(iii) 判断它对外部 ATG 价格链是否产生新的推论。

### 2.2 阶段验收（照用户意见，量化）

| 编号 | 要求 | 判据 |
|---|---|---|
| A1 | 至少一个非平凡跨领域对应定理 | 满足 N1–N5，有完整手写证明，经审核 |
| A2 | 至少一个可独立复算的具体模型 | 脚本只用精确整数 / 有理运算，自带判定，失败返回非零退出码；另附手算小例 |
| A3 | 与外部 ATG 原始定理的关系明确 | 逐条写出：同一对象、相似对象、无关；外部一侧一律标「外部声称，本项目未复核」 |
| A4 | 边界 | 不把物理解释、数值实验、经典字典或形式化的局部定理计作 RH 证明或 RH 进展 |
| A5 | 失败报告 | A1 不满足时，写明哪些候选因哪条判据失败 |

**V0.1：最终报告分两栏，不合并。**

| 栏 | 判据 | 可能结论 |
|---|---|---|
| 研究任务执行 | A2–A5 | 合格 / 不合格 |
| 非平凡新定理 | A1 | 取得 / 未取得 |

A1 未取得而 A2–A5 合格时，写作「研究任务执行合格；未取得非平凡新定理」。有价值的负面结果（例如经审核的障碍型结论）在第一栏中如实列出，不因 A1 未取得而写成「项目没有进展」，也不因此升格为 A1。

### 2.3 双边估计模板

每个候选量 \(\mathcal G\) 都按同一张表记录，空格照实写「无」：

| 项 | 内容 |
|---|---|
| 对象 | \(\mathcal G\) 作用的具体数学对象 |
| 算术上界 | 由局部约束得到的上界及其证明 |
| 独立几何下界 | 不使用素数分布假设的下界及其证明 |
| 张量积行为 | 可加 / 次可加 / 无规律（附证明或反例） |
| 局部分解 | 是否 \(\mathcal G=\sum_v\mathcal G_v\) |
| Frobenius 放大 | 是否存在、放大倍数 |
| 与高度 / 乘积公式的关系 | 等式、不等式或无 |

只有上界、没有独立下界的量，不能形成矛盾机制，单独记录。

---

## 3. 四周安排

### 第一周：ATG 数学基础重建

**目标**：一张完整的定义表，加上 §2 判据的冻结。

1. **定义表**：张量对象（3 阶整数张量、展平、`castT`）、子式整除 `MinorDvd`、模 \(p\) 展平秩、行列式因子 \(d_t\)、Smith 指数、饱和斜率 \(\iota\)；外部价格链（`FlexPrice`、`Price`、`ColdPrice`、`ProductFormulaAt`、gain \(e(T)\)）。每项四栏：数学定义、出处（ANTP-RH 的 `文件路径 :: 声明名`，或外部文件路径）、证明级别、复核状态。外部项一律「外部声称，本项目未复核」。
2. **§1 观察的核对**：写出 Schmidt 高度公式的完整证明，并查文献出处；与 `prod_pow_le_natAbs_of_minorDvd` 逐项对照，说明两者差在哪里（单个子式 vs 全体子式的 \(L^2\) 范数）。**V0.1**：满行秩与一般秩**分别**给出公式；一般秩须说明行格整数基 \(B\) 的取得方式（Smith 或 Hermite 标准形），证明 \(d_r(B)=d_r(M)\)，并说明不能把 Gram 行列式简单替换（\(MM^{\mathsf T}\) 奇异；任取 \(r\) 个线性无关行得到的子格一般不等于行格）。
5. **V0.1 约定冻结**（第二、三周沿用）：\(d_0(M)=1\)、\(v_p(d_0)=0\)；\(t>\operatorname{rk}M\) 时 \(d_t(M)=0\)、\(v_p(0)=+\infty\)；区分行列式因子 \(d_t\)、`MinorDvd`、整除权重 \(w_p^{(t)}\) 三个对象，写入定义表。
3. **e(T) 的定位**：外部 gain 是两种几何张量价格之差。写清它与 §1 的高度量是否同类，只做陈述层比较，不复核外部证明。
4. **谱几何与统计物理的进入条件**（各一页，不开展研究）：写出这两个方向在第二阶段启动前必须先具备的具体可证命题形状；第一阶段不做。

**交付**：`Foundations/Definitions.md`、`Foundations/HeightDictionary.md`、`Foundations/EntryConditions.md`。**V0.2 追加主交付**：`Foundations/ATG_Understanding.md` 与 `scripts/atg_small_facts_check.py`；前三份降为两点背景。
**终止条件**：§1 的高度公式若在核对中出错，停止第二、三周的 Arakelov 部分，改为只做 p-adic 部分，并记录原因。

### 第二周（V0.2）：显式局部泛函

**目标**：对 `Foundations/ATG_Understanding.md` §8 的候选 \(\Pi_{p,\lambda}\)，先判断定义站不站得住，再逐项检查公理；证不出的给出反例或明确卡点。**按审核规定的五关顺序执行，前一关未过不进入后一关的结论。**

1. **第一关：冻结定义**。明确 \(p\)-进支撑与赋值约定（\(v_p(0)=+\infty\)，支撑只含非零元）；用 \(\inf\) 定义，证明或说明最小值的存在性；\(\Pi_{p,0}\) 独立定义，写清它与 \(\lambda\downarrow0\) 极限的关系。
2. **第二关：K0**。对共享标签、导线、对角张量，证明恒等变换确实达到最小值（对**一切** \(g\in\prod\mathrm{GL}(\mathbb Z_p)\)）。发现反例立即停止当前候选。
3. **第三关：K3**。先证固定分块表示下的 Gibbs 分解，再证任意允许基变换下的完整直和公式；前者不能当作后者。
4. **第四关：K1、K2、K4**。整限制单调、张量积行为、局部上界分别检查。K2 若只能证次可加，立即降级为上界型泛函。K4 不能只凭名称与外部几何泛函比较。
5. **第五关：K7、K8**。K7 分 a（障碍定理的精确对象、假设、结论）、b（候选不属于其直接适用的对象类）、c（未来风险）；K8 文献检索，区分已有理论与本项目新增内容。两点情形若与外部例子相同，明确记为外部已有。
6. **脚本**：`scripts/gibbs_support_check.py`，小维数精确或可控精度计算；检验，不是证明。

**交付**：`Week02/LocalFunctional.md`、脚本及运行记录。
**终止条件**：K0 或 K3 失败，停止第三周的候选值计算，提交反例或失败分析。K2 失败但 K0、K3 成立，可保留候选作为上界型泛函，但不得称为完整谱点。第三周的小 CW、GHZ、W 计算以第二周的定义和必要公理得到确认为前提。

### 第三周（V0.3）：模 \(p\) 退化张量（已完成，审核 A−）

**目标**：找到一个真正模 \(p\) 退化、同时使 \(p\)-进赋值项产生非平凡影响的最小张量。

1. **O2**：证明 K3 一般下界，或构造最小反例。
2. **退化张量**：按 \(\rho^\theta_{\mathbb F_p}(\bar T)<\Pi_{p,0}(T)/s\) 筛选，只保留夹逼非平凡的张量。
3. **最小测试族**：2×2×2、2×2×3，系数 \(0,1,p,p^2\)；比较不同 \(p\)、\(\lambda\)，记录模 \(p\) 支撑如何变化。
4. **对照**：CW、GHZ、W。先判断是否维数饱和；K4 已钉住值的，不重做数值优化。
5. **K5**：只做探索，不写乘积公式。

**交付**：`Week03/DegenerateTensors.md`、`scripts/degenerate_check.py`。
**停止条件**：若找不到模 \(p\) 退化且夹逼非平凡的张量，记录搜索失败，不扩大模型。
**措辞限制**：不把候选称为新谱点、完整局部价格或已实现的 ATG 接口。

### 第三周（V0.2，已由 V0.3 取代，保留备查）：三点精确计算

**目标**：在三点上检验候选能否做到传统方法做不到的事（§6 的两条分界）。

1. **小 CW 与 GHZ**（K6）：单位正三角形上，\(\lambda\to0\) 与 \(\lambda>0\) 两种情形的候选值；与三个割秩、割积分逐项对照。
2. **W 张量**：同上；W 张量不是码张量，是割积分与谱值可能分离的第二个例子。
3. **直线三点例**：候选值是否满足求和律，而割积分不满足。
4. **K5（乘积公式形状）**：在小例子上数值探查 \(\sum_p\)（局部亏量）与 \(\lambda h_\infty\) 的关系；只报告现象与猜想，不写成定理。
5. **饱和斜率 \(\iota\) 的对照**：保留为一段说明（\(\iota\) 不是谱点，与候选是不同对象）。

**交付**：`Week03/ThreePoint.md`、复算脚本。
**终止条件**：小 CW 与 GHZ 上候选值的差不随维数增长，则候选在「区分传统方法」这一点上失败，照实记录。

### 第四周（V0.4）：理论闭合、文献、ATG 对接（已完成，审核 A−，有条件通过）

1. **审核修订**：第三周引理 1.2 的系数环；定理 2.1 的统一下界；最小性限定；依赖 Strassen 的结论单列。
2. **理论闭合**：统一证书 \(\kappa_p\le\nu_p\)；\(m_p\) 的线性规划对偶形式；Cartan 夹逼；2×2×2 上 \(\kappa_p\) 的确定（\(p=2\) 与 \(p\) 奇分开）。
3. **核心问题**：半不变式族在 \(\otimes\)、\(\oplus\) 下的行为；混合基变换的统一下界；K2、O2 的一阶形式。
4. **文献核查**：算术 GIT（Burnol、Bost、Zhang、Maculan）、2×2×2 立方体（Bhargava、Wood）、张量的赋值型不稳定度量（Derksen）。未读原文的标「未核对」。
5. **K5 对接检验**：对外部价格链没有独立推论时，记为经典局部—全局上界。

**交付**：`Audit/Week03_Review.md`、`Week04/Theory.md`、`Week04/Literature.md`、`scripts/week4_check.py`。
**停止条件**：理论闭合中若发现第三周定理 2.1 有误，先停下提交更正。
**措辞限制**：不宣称新谱点、新乘积公式；「RH 仍未由 ANTP-RH 或 ATG-PM 项目证明」。

### 阶段审计与决策（原第四周；V0.4 顺延；V0.5：现在进行）

**V0.5 追加（第四周审核的 A1–A5）**：A1 检查全部手写证明，重点定理 5.1、定理 6.2、推论 6.3；A2 检查脚本，精确断言与搜索报告分开，确认可复算；A3 文献归属（Burnol、Maculan、Derksen、Bhargava、Wood、Kempf、Seshadri）；A4 统一分类（独立证明 / 经典移植 / 数值探索 / 开放猜想）；A5 下一阶段方向（建议，不预设答案）。下列 1–5 条照旧执行，合并写入 `Audit/Phase1.md`。注意：审核的 A1–A5（审计任务）与 §2.2 的 A1–A5（验收判据）编号重合，`Audit/Phase1.md` 中前者写作「审计 A1」等，后者写作「验收 A1」等。

1. **按判据逐条打分**：每个候选命题对 N1–N5 逐条给出满足 / 不满足 / 待文献核查，附理由；结论按 §2.2 两栏分别写。
2. **双边估计总表**：哪些量有独立下界，哪些只有上界；明确写出「本阶段是否找到了满足双边估计的对象」。
3. **与外部 ATG 的关系**（A3）：逐条对照外部价格链与本阶段对象。
4. **复算**：所有脚本在干净环境中重跑，记录 Python 版本与依赖；失败照实记录。
5. **第二阶段建议**：只在 A1 满足时提议方向；不满足时提交失败报告，由审核决定是否继续 ATG-PM。若某个命题已有完整手写证明并经审核，可申请 Lean 形式化，但不在本阶段执行。

**交付**：`Audit/Phase1.md`。

---

## 4. 不做的事

- 不写 Lean；不修改 ANTP-RH 仓库。
- 不研究谱几何、非交换几何、统计物理（第一阶段只写进入条件）。
- **边界（第一周审核原文）**：第一阶段允许使用张量支撑上的经典概率分布、Shannon 边缘熵和 Gibbs 变分恒等式，作为构造 p-adic 支撑泛函的凸分析工具。不开展统计物理研究，不引入密度矩阵、von Neumann 熵、KMS 状态、配分函数或热力学解释作为研究对象。不以熵函数的渐近增长作为 RH 或 ATG 增益的下界证明。候选是熵型数学泛函，这一点不因称其为凸分析工具而改变。
- 不做熵型量子信息模型。候选与 `not_sqrt_log_lower_bound_primeMod` 的关系只能写「现有假设并未直接涵盖」，不能写「已绕开」（`Foundations/ATG_Understanding.md` §8.5，`Week02/LocalFunctional.md` §5）。
- 不复制、不导入外部 `openai/math`。
- 不把经典字典、数值吻合或物理解释写成新成果；不写成 RH 进展。

## 5. 风险

| 风险 | 可能性 | 处理 |
|---|---|---|
| 第二、三周结果全部是经典事实 | 高 | 按 N5 记为字典；A1 不满足即写失败报告 |
| G2 成立，但只说明张量积路线走不通 | 中 | 这本身是障碍型结论，按 N4 评估 |
| G3（3 阶张量三展平高度）没有可证的形状 | 高 | 只报告穷举结果与猜想，不硬写定理 |
| 外部价格与高度量无法在陈述层对齐 | 中 | A3 照实写「不同对象」 |
| V0.2 候选只是上界型（K2 只得次可加） | 高 | 照实降级；仍可作为外部局部泛函的显式上界记录，不计 A1 |
| V0.2 候选在两点或三点上已被文献覆盖（K8） | 中 | 按 N5 记为已知，计入第一栏 |
| \(\min_g\) 难以精确计算，第三周只能给出上界 | 中 | 只报告上界与 \(g=\mathrm{id}\) 处的值，不写成精确值 |

---

## 附录 A：V0.1 原第二、三周（V0.2 移出主线，保留备查）

以下文字照 V0.1 保留，不再作为主线任务。

### A · 第二周：p-adic 方向——局部公式

**目标**：把 P58、P60 的局部问题在 \(\mathbb Z_{(p)}\) 上一次处理掉。

1. **候选命题 L1（Kronecker 积的局部精确公式）**：设 \(A,B\) 为整数矩阵，在 \(\mathbb Z_{(p)}\) 上的 Smith 指数分别为 \(a_1\le\dots\le a_r\)、\(b_1\le\dots\le b_{r'}\)。则对每个 \(t\)，\(v_p(d_t(A\otimes B))\) 等于多重集 \(\{a_i+b_j\}\) 中最小的 \(t\) 个之和。
   证明思路：\(\mathbb Z_{(p)}\) 是离散赋值环，\(A=UDV\)，\(A\otimes B=(U\otimes U')(D\otimes D')(V\otimes V')\)，行列式因子在可逆变换下不变；\(D\otimes D'\) 每行每列至多一个非零元，其 \(t\) 阶行列式因子可直接算出。
   **V0.1**：`LocalFormulas.md` 必须用一张表区分 \(d_t\)、\(v_p(d_t)\)、`MinorDvd`、\(w_p^{(t)}\)，并说明 L1 **不是** ANTP-RH 中已被反例否定的朴素公式 \(w^{(rs)}(M\otimes N)=s\,w^{(r)}(M)+r\,w^{(s)}(N)\)（`ATNP/Tensor/KroneckerRank.lean :: minorDvd_two_diag`、`not_minorDvd_two_diag_kronecker_one`）；应当用 L1 解释该反例。
2. **候选命题 L2（直和的局部公式）**：对 \(0\le t\le\operatorname{rk}A+\operatorname{rk}B\)，\(v_p(d_t(A\oplus B))=\min\bigl\{v_p(d_s(A))+v_p(d_u(B)) : s+u=t,\ 0\le s\le\operatorname{rk}A,\ 0\le u\le\operatorname{rk}B\bigr\}\)，即 P58 的直和高精度公式。**V0.1**：沿用第一周冻结的约定（\(d_0=1\)，超秩为 0，\(v_p(0)=+\infty\)）；\(t>\operatorname{rk}A+\operatorname{rk}B\) 时两边均为 \(+\infty\)，单独说明；\(s=0\) 或 \(u=0\) 的边界逐一检查。
3. **Frobenius 放大**：用 L1 重新计算 `frobPair` 的 Kronecker 幂，回答「张量幂下局部精度增长多快」，与 `frobPair_precision_iff` 对照。
4. **复算模型**：`scripts/local_smith.py`，精确整数 Smith 标准形，随机与穷举两种检验，自带判定。脚本是检验，不是证明。

**交付**：`Week02/LocalFormulas.md`（L1、L2 手写证明）、脚本及运行记录。
**预期与诚实标注**：L1、L2 大概率是经典交换代数事实（N5 不满足），作为局部字典记录。它们若成立，ANTP-RH 的 P58、P60 可在重启时据此处理；本项目不修改 ANTP-RH。

### A · 第三周：Arakelov 方向——全局公式与双边估计

**目标**：把第二周的局部公式与阿基米德一侧拼成全局公式，然后找第一个可能满足 N4 的结果。

1. **候选命题 G1（张量积下的高度公式）**：对子空间 \(V\subset\mathbb Q^n\)、\(W\subset\mathbb Q^{n'}\)，
   \(\log H(V\otimes W)=\dim W\cdot\log H(V)+\dim V\cdot\log H(W)\)。
   等价地，归一化高度（斜率）在张量积下可加。证明分两半：局部一半由第二周 L1 的顶阶情形给出，阿基米德一半由 Gram 行列式的 Kronecker 公式给出。**V0.1 假设须写明**：\(\mathbb Q^n\otimes\mathbb Q^{n'}=\mathbb Q^{nn'}\) 取标准基 \(e_i\otimes e'_j\)；标准整数格 \(\mathbb Z^n\otimes\mathbb Z^{n'}=\mathbb Z^{nn'}\)；标准欧氏内积（使 \(e_i\otimes e'_j\) 正交规范）；需证明饱和性 \((V\otimes W)\cap\mathbb Z^{nn'}=(V\cap\mathbb Z^n)\otimes(W\cap\mathbb Z^{n'})\)，不得默认。预先定位为经典字典。
2. **候选命题 G2（张量积不产生净增益）**：对行满秩 \(A\)（\(r\) 行）、\(B\)（\(r'\) 行），记局部量 \(\ell=\log d_{\mathrm{top}}\)、阿基米德量 \(g=\log\operatorname{covol}L(\cdot)=\frac12\log\det(\cdot\,\cdot^{\mathsf T})\)。由 L1 顶阶情形与 Gram 行列式的 Kronecker 公式，\(\ell(A\otimes B)=r'\ell(A)+r\ell(B)\)，\(g(A\otimes B)=r'g(A)+rg(B)\)。
   **V0.1 退化情形**：对整数行满秩矩阵 \(0\le\ell\le g\)，且 \(g=0\) 时 \(\ell=0\)，比值为 \(0/0\)。主陈述改为不含除法的交叉形式：对任意 \(\lambda\ge0\)，若 \(\ell(A)\le\lambda g(A)\) 且 \(\ell(B)\le\lambda g(B)\)，则 \(\ell(A\otimes B)\le\lambda g(A\otimes B)\)；比值形式只在 \(g(A),g(B)>0\) 时作为推论给出。
   **V0.1 定位**：按 §2.1 的三步评估，不自动计为 N4。
3. **G3：三展平高度关系（V0.1 升为独立探索任务）**。对 \(T\in\mathbb Z^{a\times b\times c}\)，展平 \(M_1(T)\in\mathbb Z^{a\times bc}\)、\(M_2(T)\in\mathbb Z^{b\times ac}\)、\(M_3(T)\in\mathbb Z^{c\times ab}\)，\(H_i(T)=H(\operatorname{Row}_{\mathbb Q}M_i(T))\)。研究：(a) 三个高度之间是否有普遍关系；(b) 是否有严格不等式而非恒等式；(c) 哪些结构导致等号（含 \(T\) 为 Kronecker / 直和分解的情形，可由 G1 与直和公式核对）；(d) 是否存在不可分解张量，使三个高度之间出现矩阵（二阶）情形无法表现的关系；(e) 这种关系能否联系外部 ATG 的几何 gain（陈述层，外部声称，本项目未复核）。小维数穷举只用来找反例和提出猜想，不作为一般定理的证明。第三周把重点放在这里：寻找 ATG 区别于经典高度理论之处，而不只是验证 G1、G2。
4. **饱和斜率的对照**：ANTP-RH 第十个月的 \(\iota\) 不满足乘积公式。用本周框架说明 \(\iota\) 与高度、斜率的关系：是同一个量的局部部分、不同的量，还是无关。
5. **量子信息（仅限秩型不变量）**：整数系数纯态的 Schmidt 秩在模 \(p\) 约化下下降的素数，其 \(\log p\) 之和不超过高度型量。这是 `prod_le_natAbs_of_rank_drop` 的重述，按 N5 记为经典字典；只有出现超出重述的结论时才进一步研究。

**交付**：`Week03/GlobalFormulas.md`、`Week03/TwoSidedTable.md`（按 §2.3 为每个候选量填表）、复算脚本。
**终止条件**：G1 或 G2 出现反例，则暂停 G3，先分析反例。


**RH 未由本项目证明。**
