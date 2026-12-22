# ATG 定义表（第一周）

| 项 | 内容 |
|---|---|
| 依据 | `Plan/Phase1.md` V0.1 第一周第 1、5 项 |
| 日期 | 2026-12-22 |
| 状态 | 项目方初稿，待审核 |

**级别**沿用 L0–L4（`README.md` 章程第 7 条）。「Lean 定义」指 ANTP-RH 中已编译的定义，定义本身无证明级别；性质的级别单列。ANTP-RH 的路径都相对其仓库根目录，按 `文件路径 :: 声明名` 引用。外部 `openai/math` 的内容一律「外部声称，本项目未复核」。

**RH 未由本项目证明。**

---

## 1. 张量对象

| 对象 | 数学定义 | 出处 | 状态 |
|---|---|---|---|
| 3 阶张量 | \(T:\alpha\times\beta\times\gamma\to K\)，指标集有限 | `ATNP/Tensor/ArithmeticTensorSpectrum.lean :: Tensor3` | Lean 定义 |
| 整数张量的展平 | \(\flat_1T\in\mathbb Z^{\alpha\times(\beta\times\gamma)}\)，\((\flat_1T)_{a,(b,c)}=T_{abc}\)；\(\flat_2,\flat_3\) 经指标轮换 | `ATNP/Tensor/TensorMultiplicity.lean :: iflat₁`；域上 `ATNP/Tensor/ArithmeticTensorSpectrum.lean :: flat₁` | Lean 定义 |
| 基变换 | \(\mathbb Z\to K\) 的系数映射 | `ATNP/Tensor/TensorMultiplicity.lean :: castT` | Lean 定义 |
| 展平秩 | \(\operatorname{rk}_K\flat_iT\) | `ATNP/Tensor/ArithmeticTensorSpectrum.lean :: flatRank₁`、`flatRank₂`、`flatRank₃` | Lean 定义 |
| 张量积、直和 | Kronecker 型张量积；分块直和 | `ATNP/Tensor/KroneckerRank.lean :: iTensorProd`、`iTensorSum` | Lean 定义 |
| 展平与张量积相容 | \(\flat_i(T\otimes S)\) 是 \(\flat_iT\otimes\flat_iS\) 的行列重排 | `ATNP/Tensor/KroneckerRank.lean :: iflat₁_iTensorProd`（及 ₂、₃） | L2 |
| 展平秩乘性、可加性 | 张量积下展平秩相乘，直和下相加 | `ATNP/Tensor/KroneckerRank.lean :: flatRank₁_castT_iTensorProd`、`flatRank₁_castT_iTensorSum`（及 ₂、₃） | L2 |

## 2. 局部量（V0.1 约定在此冻结）

设 \(M\in\mathbb Z^{m\times n}\)，\(\rho=\operatorname{rk}_{\mathbb Q}M\)，\(p\) 为素数。

**约定（第二、三周沿用，不再改动）.**

| 约定 | 内容 |
|---|---|
| C-0 | \(d_0(M)=1\)（空行列式），\(v_p(d_0(M))=0\) |
| C-rk | \(t>\rho\) 时 \(d_t(M)=0\)；\(t>\min(m,n)\) 时同样记 \(d_t(M)=0\) |
| C-∞ | \(v_p(0)=+\infty\)；\(+\infty\) 与有限数相加仍为 \(+\infty\)，取最小时按通常序 |
| C-sat | 与 ANTP-RH 第十个月一致：\(\rho=0\) 时 \(G(M)=d_0=1\)，\(\iota(0):=0\) |

| 对象 | 定义 | 出处 | 状态 |
|---|---|---|---|
| 行列式因子 \(d_t(M)\) | 全部 \(t\times t\) 子式的非负最大公因数（按 C-0、C-rk） | 本项目定义（ANTP-RH 第十个月记作 \(\Delta_t\)） | 定义 |
| 局部精度 \(v_p(d_t(M))\) | \(d_t\) 的 \(p\) 进赋值（按 C-∞） | 本项目定义 | 定义 |
| `MinorDvd d t M` | \(d\) 整除全部 \(t\times t\) 子式；行列指标允许重复，重复时子式为 0 | `ATNP/Tensor/TensorMultiplicity.lean :: MinorDvd` | Lean 定义 |
| 整除权重 \(w_p^{(t)}(M)\) | \(\sup\{k\ge0:\ \texttt{MinorDvd}(p^k,t,M)\}\in\mathbb Z_{\ge0}\cup\{+\infty\}\) | 本项目定义 | 定义 |
| Smith 指数 | 在 \(\mathbb Z_{(p)}\) 上 \(M\) 的非零 Smith 对角元的赋值 \(e_1\le\dots\le e_\rho\)；等价地 \(e_t=v_p(d_t)-v_p(d_{t-1})\)（\(1\le t\le\rho\)） | 本项目定义；Smith 标准形见 ANTP-RH `Research/Definitions/Month10_SaturatedSlope.md` 引理 2.S | 经典 |
| 饱和指数、饱和斜率 | \(G(M)=d_\rho(M)\)；\(\iota(M)=\log G(M)/\rho\)；\(\iota_p=v_p(G)\log p/\rho\) | ANTP-RH `Research/Definitions/Month10_SaturatedSlope.md` §1 | 定义；性质 L1（第十个月审核） |

**命题 D.1（\(w_p^{(t)}=v_p(d_t)\)）.** 对一切 \(t\ge0\)，\(w_p^{(t)}(M)=v_p(d_t(M))\)。

*证明.* \(t=0\)：唯一的 \(0\times0\) 子式是 1，`MinorDvd`\((p^k,0,M)\iff p^k\mid1\iff k=0\)（`ATNP/Tensor/TensorMultiplicity.lean :: minorDvd_size_zero_iff`），故 \(w=0=v_p(1)\)。\(t\ge1\)：重复指标的子式为 0，任何整数都整除它；其余子式是通常的 \(t\times t\) 子式。故 `MinorDvd`\((p^k,t,M)\iff p^k\mid\) 每个 \(t\times t\) 子式 \(\iff p^k\mid d_t(M)\)。若 \(d_t\ne0\)，最大的 \(k\) 是 \(v_p(d_t)\)；若 \(d_t=0\)（含 C-rk），每个 \(k\) 都成立，\(w=+\infty=v_p(0)\)。∎

数值核对：`scripts/height_dictionary_check.py`（对 \(p=2,3,5\)、\(0\le t\le\min(m,n)+1\) 逐一比较）。

**三者的区别（审核第二项）.** 命题 D.1 只说明**同一个矩阵、同一阶 \(t\)** 上，\(w_p^{(t)}\) 与 \(v_p(d_t)\) 是同一个数。它**不**涉及不同阶、不同矩阵之间的关系。ANTP-RH 已用反例否定的是一条跨矩阵的朴素公式：

\[
w^{(rs)}(M\otimes N)=s\,w^{(r)}(M)+r\,w^{(s)}(N)\qquad(\text{不成立})
\]

反例为 \(M=\operatorname{diag}(1,p)\)、\(N=I_2\)、\(r=2\)、\(s=1\)：右边为 \(1\cdot1+2\cdot0=1\)，但 \(M\otimes I_2\) 有一个 \(2\times2\) 子式等于 1，左边为 0（`ATNP/Tensor/KroneckerRank.lean :: minorDvd_two_diag`、`not_minorDvd_two_diag_kronecker_one`，L2）。第二周的 L1 若成立，给出的是 \(v_p(d_t(M\otimes N))\) 的正确公式：此例 Smith 指数为 \(\{0,1\}\) 与 \(\{0,0\}\)，和的多重集为 \(\{0,0,1,1\}\)，最小两个之和为 0，与反例一致。L1 解释了反例，不恢复朴素公式。

| 对象 | 性质 | 本阶段用途 |
|---|---|---|
| \(d_t(M)\) | 整数，依赖全部 \(t\) 阶子式 | L1、L2 的研究对象 |
| \(v_p(d_t(M))\) | 局部精度 | L1、L2 的局部量 |
| `MinorDvd` | 命题（谓词） | ANTP-RH 的 Lean 接口；经命题 D.1 换成 \(v_p(d_t)\) |
| \(w_p^{(t)}(M)\) | 由 `MinorDvd` 定义的数 | 与 \(v_p(d_t)\) 相等（命题 D.1）；朴素乘法公式不成立 |

**模 \(p\) 秩下降.** 对展平矩阵，\(\operatorname{rk}_{\mathbb F_p}<\operatorname{rk}_{\mathbb Q}\iff\) `MinorDvd`\((p,\rho,\cdot)\iff v_p(d_\rho)\ge1\)（`ATNP/Tensor/TensorMultiplicity.lean :: flatRank₁_castT_zmod_lt_iff_minorDvd`，L2；第二个等价是命题 D.1）。

## 3. 全局量

| 对象 | 定义 | 出处 | 状态 |
|---|---|---|---|
| 行格 \(L(M)\) | 行的 \(\mathbb Z\) 线性组合，秩 \(\rho\) 的自由 \(\mathbb Z\) 模 | ANTP-RH 第十个月 §1 | 定义 |
| 饱和格 \(\Lambda_V=V\cap\mathbb Z^n\) | \(V=\operatorname{Row}_{\mathbb Q}M\)；ANTP-RH 记作 \(L^{\mathrm{sat}}\) | 同上 | 定义 |
| 协体积 \(\operatorname{covol}\Lambda\) | \(\det(B_\Lambda B_\Lambda^{\mathsf T})^{1/2}\)，\(B_\Lambda\) 为任一基矩阵 | ANTP-RH 第十个月 §7 | 定义；良定义 L1 |
| 子空间高度 \(H(V)\) | \(\operatorname{covol}(\Lambda_V)\)；\(H(0)=1\) | 经典（Schmidt）；本项目 `Foundations/HeightDictionary.md` | 定义 |
| Arakelov 度、斜率 | \(\widehat{\deg}\Lambda=-\log\operatorname{covol}\Lambda\)，\(\mu=\widehat{\deg}/\operatorname{rk}\) | 经典（Bost）；ANTP-RH 第十个月 §7 已用 | 定义（文献背景，未核对页码） |
| 展平高度 \(H_i(T)\) | \(H(\operatorname{Row}_{\mathbb Q}\flat_iT)\)，\(i=1,2,3\) | 本项目定义（G3 的对象） | 定义 |
| 元素高度 \(h(M)\) | \(\log\max(1,\max|M_{ij}|)\) | ANTP-RH 第十个月 §1 | 定义 |

**符号提醒.** 本项目的 \(\log H(V)=\log\operatorname{covol}\) 与 Bost 的 \(\widehat{\deg}\) 差一个负号：\(\log H(V)=-\widehat{\deg}(\Lambda_V)\)。

## 4. 外部价格链（外部声称，本项目未复核）

以下定义的文字来自 ANTP-RH 对外部只读副本的逐字机械核对（ANTP-RH `Research/External/OpenAIMath/GainComparison.md`、`Month11_MechanismAudit.md` §3.1、`ClaimInventory.md`）。这些核对只确认定义与量词，**不是独立数学验证**；本项目没有再读外部源码。

| 对象 | 内容 | 出处（外部路径，经 ANTP-RH 引用） |
|---|---|---|
| `FlexPrice` | 字段 `val`、`ultra`（非阿基米德）、`val_eq_bot`（值为 \(\bot\) 当且仅当张量为 0）、`val_tmul`（张量积可加）、`val_smul`（标量平移）、`mono_kernel`（纯核局部映射下单调不增） | `ERH/Price/Defs.lean` |
| `Price` | 加 `width_nonneg`、`width_singleton`、`direct`（分块直和 = 宽度 \(W(s)\) 下的 soft-max） | 同上 |
| `ColdPrice` | 加 `hom`（位置伸缩齐次） | 同上 |
| 乘积公式 | **不是字段**，是额外命题 `ColdPrice.ProductFormulaAt` | `ERH/Price/ProductFormula.lean` |
| gain \(e(T)\) | \(e(T)=\dfrac{J(T^+)-H(T)-\mathcal B_{\rm low}}{n}\)；`gain H J V lows y = (J.center (V.withFinal lows y) - H.center V - charge lows) / n`；\(H\) 是数域 \(K\) 上的价格，\(J\) 是 \(\mathbb Z/q\) 上的价格 | `ERH/Comparison/Gain.lean :: gain` |
| 上界 / 下界 | `ArithmeticBound`（存在一对价格使 gain 有界）；`GainLowerBound`（对任意一对价格 gain 无界） | `ERH/Activation/Statement.lean`；`ERH/Comparison/Gain.lean` |

外部 gain 是几何张量价格之差，不是 von Neumann 熵。

## 5. 已知障碍与边界

| 内容 | 出处 | 级别 |
|---|---|---|
| ANTP-RH 的 von Neumann 熵模型不能给出 \(\sqrt{\log m}\) 型下界 | `ATNP/Tensor/MainModelObstruction.lean :: not_sqrt_log_lower_bound_primeMod` | L2 |
| \(\iota\) 的上界 \(\iota\le h+\frac12\log n\) 被 Sylvester–Hadamard 矩阵取到，\(g_2\le0\) 恒成立：仅凭 \(\iota\) 与元素高度的比较不能得到严格超额 | ANTP-RH `Research/Definitions/Month10_SaturatedSlope.md` 定理 6.1、§6.2 | L1 |
| \(\iota\) 在保秩整数限制下不减，不是 Strassen 谱点 | 同上 定理 5.1、推论 5.2 | L1 |
| 「Z(β)=tr e^{-βH}=ζ(β) 不意味着谱含零点信息」 | ANTP-RH 年度结论 | — |
