# 第二阶段 第零步审核意见（存档）

| 项 | 内容 |
|---|---|
| 审核对象 | `Plan/Phase2.md` V1.1；`Phase2/Step0_Foundations.md`；`scripts/phase2_step0_check.py`（提交 `3fae25f`，CI #11 run 51073291597） |
| 结论 | 计划 V1.1：**通过**。第零步：**A−，通过**。**批准第二阶段第一周启动** |
| 存档说明 | 审核意见原文没有完整保存在仓库中；下面按意见的条目整理，措辞尽量保留原意。整理稿由项目方写，若与原文有出入，以原文为准 |

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**

---

## 1. 计划 V1.1

- 内容通过。
- **仓库版本信息不一致**：审核者看到的计划头部仍是 V1、「第零步未开始」。要求同步头部与状态行，并增加「版本—提交」记录表。
- 项目方核对（第一周处理时）：`origin/master` 上 `Plan/Phase2.md` 自 `3fae25f` 起头部已是 V1.1、状态为「第零步已完成，待审核」；审核者看到的可能是较早的版本（`8e0b806`）。无论如何，按意见改写状态（V1.1 已通过；第零步已完成并通过；第一周已提交待审核）并补版本—提交表（计划文档头部）。

## 2. 第零步

- 评级 A−，通过。
- B3（\(\nu_p=v_p(\mathrm{Det})/4\) 的不依赖不变式环的证明，命题 S0.3）与 B5（\(\kappa_2(T_2)=1/4\) 的两条独立路线）得到肯定。
- 命题 S0.5 是 L0，不申请原创性（与第三周 \(\mathrm{Det}\equiv\beta^2\pmod4\) 同类）。
- **脚本分类**：输出与文档统一用四类：EXACT EXHAUSTIVE、EXACT SAMPLE、HAND PROOF、REPORT ONLY。(H) 的方框部分与随机部分、(S) 是样本，不能标为 EXACT 而不加区分。
- **B8、B9 未审核**：第一周必须重证，不得报告为已通过。
- **§2.5 非分歧扩张的提示**（\(\kappa^{\mathrm{unr}}(T_2)=1/4\)）不是结论；列为第二周的第一个严格命题。

## 3. 第一周的顺序（强制）

| 顺序 | 交付 | 通过要求 |
|---|---|---|
| 1 | \(\kappa_L\) 定义冻结 | 与第零步的能量定义一致；引用第零步的定义，不重新定义 |
| 2 | 单调性、\(\mathrm{GL}/\mathrm{SL}\) 同值、证书保持 | 完整手写证明；须同时证明 \(\kappa_p\le\kappa_L\) 与 \(\kappa_L\le\nu_p\)，右端不依赖 \(L\)。即 \(\boxed{\kappa_p(T)\le\kappa_L(T)\le\nu_p(T)}\) |
| 3 | Burnol–Maculan 文献对应表 | 写清经典理论是否已经解决第二层 |

完成上述三项之后，再做统一顶点分母 \(D\)、扩张版归约引理与精确算术实现。

## 4. 限制

- 不开始第二周的 \(T_2\) 扩张计算。
- 第一周的结果是 L0，不是 RH 进展。

## 5. 处理记录

| 意见 | 处理 | 位置 |
|---|---|---|
| 版本信息 | 头部、状态行改写；增加版本—提交表 | `Plan/Phase2.md` 头部 |
| 四类输出 | 第零步脚本按四类计数与输出（EXACT EXHAUSTIVE 273、EXACT SAMPLE 14728、共 15001）；文档 §4 对应表改用四类；第一周脚本同样分类 | `scripts/phase2_step0_check.py`、`Phase2/Step0_Foundations.md` §4、`scripts/phase2_ext_check.py` |
| B8、B9 | 标为「未通过」；第一周重证 | `Phase2/Step0_Foundations.md` §0；`Phase2/Week1_Extensions.md` §2–§3、§9 |
| §2.5 | 标为「不是结论」 | `Phase2/Step0_Foundations.md` §2.5 |
| 第一周顺序 | 按 1→2→3，再做 \(D\)、归约引理、算术 | `Phase2/Week1_Extensions.md`、`Phase2/Week1_LiteratureMap.md` |

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
