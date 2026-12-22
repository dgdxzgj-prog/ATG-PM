# 第二阶段 第一周 C 层补充报告：Burnol–Maculan 对应的 R1–R4 补证

| 项 | 内容 |
|---|---|
| 依据 | 第一周审核（`Audit/Phase2_Week1_Review.md` §4）：C 层暂缓通过；R1、R4 基本通过须补充表述，R2 补证后通过，**R3 尚未通过，是关键问题**；只针对 C 层提交本报告，不重做第一周 |
| 补充对象 | `Phase2/Week1_LiteratureMap.md` §3（第 1–4 步）。该文 §1、§2、§4–§6 不改动；§3 中被本报告取代的部分见 §6 的对照表 |
| 状态 | 项目方手写，L0，**待审核**。核对范围照旧：只核对文献的**陈述与假设**，文献中的证明不复核 |
| 结论（本报告提出，待审核） | R3 的**原路线**（定理 1.16 + 定理 1.17 + 注 1.15）**未闭合，放弃**。改用**新路线**：Maculan 第 3 章推论 4.10、定理 4.9、引理 4.12，加上一条经典 GIT 结果（Kempf 1978 定理 1.4）与初等的连续性论证。新路线用到的 Maculan 陈述，其假设**全部只涉及 \(\mathbb Q_p\)、\(\mathbb Z_p\) 上的整模型**，\(\mathbb C_p\) 只作为陈述中允许的代数闭扩张出现。结论等级仍为**经推导适用（待审核）**，不升级 |
| 仍须审核者确认的引用 | (c1) Kempf 定理 1.4：**原文正文未读**，按 arXiv:1012.3967 定理 2 的转述引用（§4.6）；第二轮补充了作者摘要与另外三处二手陈述，编号不一致，见 §4.8；(c2) §4.3.2 一处 OCR 缺损的读法（§3.2）。两处都写明了依赖的范围 |
| 第二轮（计划 V1.2 审核后） | §4.8：第 E 步改写为独立的**引理 E**（补出情形 \([T]\in G\cdot x_0\) 与嵌入表示一步）；Kempf 引用按审核三问逐项核实。**R3 仍待审核，不升级** |

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。** 本报告只涉及局部算术几何不变量论；第二层若获批，也是经典理论的推论，不列为本项目的发现。

---

## 0. R1–R4 处理一览

| 审核点 | 审核要求 | 本报告的处理 | 验收标准（供审核） | 位置 |
|---|---|---|---|---|
| R1 整模型度量公式 | 明确引用第 3 章 §4.1.3 的定义与基变换相容性，不只称「标准公式」 | 逐条引用 §4.1.3 的定义（p. 103）、基变换句（p. 103）、\(u_{\mathcal L}\) 的定义与基公式（p. 104）、命题 4.3（p. 104）；在 \(\mathbb P(V)\)、\(\mathcal O(d)\) 上逐步算出三种量。说明新路线只用 p. 104 的基公式 | 每个公式都能对到原文的一个编号陈述及其假设；本项目的计算只用到 \(\Gamma(\mathbb P^{N-1}_{\mathbb Z_p},\mathcal O(D))=\mathbb Z_p[X]_D\) 与超度量不等式 | §2 |
| R2 \(\mathcal M_D\) 与 Proj 线丛 | 线丛的具体构造；生成截面与所选基的关系；模型度量一致 | 引用 §4.3.1 的构造（p. 107）、§4.3.2 的认同 \(\Gamma(\mathcal Y,\mathcal M_D)\simeq\Gamma(\mathcal X,\mathcal L^{\otimes D})^{\mathcal G}\)（p. 108）；取 \(A^{\mathcal G}_D\) 的 \(\mathbb Z_p\)-基 \(s_j\)，得 \(u_{\mathcal M_D}(\hat\pi(x))=\max_j|s_j(\hat x)|\)。新路线**只用到单向包含**，并说明原 §3 第 2 步对 Proj 的显式描述不再需要，撤回 | 认同的出处与 OCR 读法有三处原文旁证；单向包含足以完成 §4 第 D 步 | §3 |
| R3 \(\mathbb C_p\) 上的假设 | 「原文假设 ⇒ 本项目整模型 ⇒ 定理适用」的严格引用链；处理不变性、多重次调和性、非诺特的 \(\mathcal O_{\mathbb C_p}\)；解决不了不要硬性通过 | 原路线：列出已支持与未支持的部分，判定**未闭合，放弃**。新路线：第 A–F 步，每步列出所引陈述的全部假设与逐项核对；非诺特问题与 Ω-点 / Berkovich 点的相容问题单独处理 | 新路线不使用定理 1.13、1.16、1.17、4.6、4.11，因而不需要在 \(\mathbb C_p\) 上验证不变性或多重次调和性；所引陈述的假设只涉及 \((\mathbb Q_p,\mathbb Z_p)\)；唯一的外部经典结果（Kempf）在 §4.6 单列 | §4 |
| R4 不变式与半不变式 | 区分群概形意义的 \(\mathbb Z_p\)-不变与对 \(\mathbb Q_p\)-有理点成立的恒等式；明确使用 Zariski 稠密性与坐标环无挠性 | 命题 R4：四个条件（群概形不变 / \(\mathbb Q_p\) 上的余作用恒等式 / 对 \(\mathbb Q_p\)-有理点成立 / \(\mathbb Z_p\) 系数半不变式）等价，每个箭头写明用的是无挠性、Zariski 稠密性还是多项式恒等式 | 每个箭头独立可查；无挠性与稠密性的证明（或经典出处）写全 | §5 |

---

## 1. 设置与记号

- \(k=\mathbb Q_p\)，\(k^\circ=\mathbb Z_p\)；\(\Omega=\mathbb C_p\)，绝对值 \(|\cdot|\)，\(|p|=p^{-1}\)，\(v=-\log_p|\cdot|\)（\(v(p)=1\)）。
- 格式 \((n_1,\dots,n_r)\)，\(N=\prod_k[n_k]\)；\(V=\mathbb Z_p^N\)，坐标 \(X_x\)（\(x\in N\)）；\(\|\hat y\|=\max_x|\hat y_x|\)（\(\hat y\in\mathbb C_p^N\)）。
- \(\mathcal X=\mathbb P(V)=\operatorname{Proj}\mathbb Z_p[X_x:x\in N]\)（点 = 直线），\(\mathcal L=\mathcal O(1)\)。\(\Gamma(\mathcal X,\mathcal L^{\otimes d})=\mathbb Z_p[X]_d\)（\(d\) 次型；Hartshorne, *Algebraic Geometry*, II 命题 5.13，对任意系数环成立）。
- \(\mathcal G=\prod_k\mathrm{SL}_{n_k,\mathbb Z_p}\)，经张量表示 \(\rho:\mathcal G\to\mathrm{GL}(V)\) 逐腿线性作用于 \(V\)，从而作用于 \(\mathcal X\)，并线性化 \(\mathcal L\)。
- 一般纤维记直体字母：\(X=\mathbb P^{N-1}_{\mathbb Q_p}\)，\(G=\prod\mathrm{SL}_{n_k,\mathbb Q_p}\)，\(L=\mathcal O(1)\)。
- \(A=\bigoplus_d\mathbb Z_p[X]_d\)，\(A^{\mathcal G}_d=\Gamma(\mathcal X,\mathcal L^{\otimes d})^{\mathcal G}\)（群概形意义的不变式，§5）；\(A^G_d=(\mathbb Q_p[X]_d)^G\)。
- \(X^{ss}\subseteq X\)：半稳定开集，\(X^{ss}=\bigcup\{D_+(f):f\in A^G_d,\ d\ge1\}\)。

**比值函数.** 固定下文 §3.1 选定的 \(D\) 与 \(A^{\mathcal G}_D\) 的 \(\mathbb Z_p\)-基 \(s_1,\dots,s_r\)。对 \(\hat y\in\mathbb C_p^N\setminus\{0\}\) 令
\[
R(\hat y)=\frac{\max_j|s_j(\hat y)|}{\|\hat y\|^D}.
\]
\(s_j\) 是 \(D\) 次齐次的，所以 \(R(c\hat y)=R(\hat y)\)（\(c\in\mathbb C_p^\times\)），\(R\) 在 \(\mathbb P(V)(\mathbb C_p)\) 上有定义；分子分母都连续、分母不为 0，所以 \(R\) 连续（\(\mathbb P(V)(\mathbb C_p)\) 取 \(\mathbb C_p^N\setminus\{0\}\) 的商拓扑）；\(s_j\) 的系数在 \(\mathbb Z_p\) 中，由超度量不等式 \(|s_j(\hat y)|\le\|\hat y\|^D\)，所以 \(0\le R\le1\)。**本报告要证的核心等式是 \(\sup_{g\in G(\mathbb C_p)}R(gT)=1\)**（§4 第 F 步把它化为赋值）。

---

## 2. R1：整模型度量（原文位置与计算）

### 2.1 原文

| 原文 | 内容 | 假设 |
|---|---|---|
| 第 3 章 §4.1.3（p. 103），定义 | \(k\) 非阿基米德，\(X\) 真，\(\mathcal X\) 为真 \(k^\circ\)-模型，\(\mathcal L\) 为其上的可逆层。对解析扩张 \(K\) 与 \(x\in X(K)\)，由赋值判别法 \(x\) 提升为 \(\varepsilon_x:\operatorname{Spec}K^\circ\to\mathcal X\)；取 \(\varepsilon_x^*\mathcal L\) 的生成元 \(s_0\)，对 \(s=\lambda s_0\) 定义 \(\|s\|_{\mathcal L,K}(x)=|\lambda|_K\) | \(\mathcal X\) 在 \(k^\circ\) 上真 |
| 同上，基变换句（p. 103） | 「若 \(K\) 是解析扩张，则 \(\|\cdot\|_{\mathcal L}\circ\mathrm{pr}_{K/k}\) 是 \(\mathcal L\) 拉回到 \(\mathcal X_{K^\circ}=\mathcal X\times_{k^\circ}K^\circ\) 所对应的扩展度量」；同段：该构造与可逆层的运算（对偶、张量幂）相容 | 同上 |
| p. 103–104，\(\theta\) 与 \(u_{\mathcal L}\) | 设 \(k\) 平凡或离散赋值、\(\mathcal L\) 极丰沛。\(\theta:\mathbb V(L^\vee)\to\hat X=\operatorname{Spec}\bigoplus_d\Gamma(X,L^{\otimes d})\)；对 \(x\in\hat X^{an}\)，\(u_{\mathcal L}(x)=\sup_{f\in\Gamma(\mathcal X,\mathcal L)}|f(x)|\)；**对 \(k^\circ\)-模 \(\Gamma(\mathcal X,\mathcal L)\) 的一组基 \(f_1,\dots,f_n\)，\(u_{\mathcal L}(x)=\max_i|f_i(x)|\)** | \(k\) 离散赋值；\(\mathcal L\) 极丰沛 |
| 命题 4.3（p. 104） | \(\mathcal L\) 由整体截面生成且极丰沛时，\(\|\cdot\|_{L^\vee}=u_{\mathcal L}\circ\theta\) | 同上，另加整体生成 |

本项目：\(k=\mathbb Q_p\) 离散赋值；\(\mathcal X=\mathbb P^{N-1}_{\mathbb Z_p}\) 在 \(\mathbb Z_p\) 上射影，从而真；\(\mathcal O(D)\)（\(D\ge1\)）极丰沛且由整体截面生成。**全部假设成立，都只涉及 \(\mathbb Q_p\)、\(\mathbb Z_p\)。**

### 2.2 计算

\(\mathbb V(L^\vee)=\operatorname{Spec}_X\operatorname{Sym}L\) 是重言线丛，它在 \([\hat y]\) 上的非零点就是 \(\hat y\) 的非零倍数；\(\theta\) 把它送到锥 \(\hat X=\mathbb A^N\) 中的同一个向量。

1. **\(u\) 的值（新路线唯一用到的公式）.** \(\Gamma(\mathcal X,\mathcal O(D))=\mathbb Z_p[X]_D\) 以 \(D\) 次单项式 \(X^\alpha\) 为 \(\mathbb Z_p\)-基。由 p. 104 的基公式，对锥上的 \(\mathbb C_p\)-点（Veronese 嵌入后的 \(\hat y\)）
\[
u_{\mathcal O(D)}(\hat y)=\max_{|\alpha|=D}|\hat y^\alpha|=\|\hat y\|^D .
\]
（\(\le\)：每个因子 \(\le\|\hat y\|\)；\(=\)：取 \(\alpha=De_{x^*}\)，\(|\hat y_{x^*}|=\|\hat y\|\)。）
2. **对偶度量.** 命题 4.3（\(D=1\)，基 \(X_x\)）：\(\|\hat y\|_{L^\vee}=\max_x|\hat y_x|=\|\hat y\|\)。
3. **\(\mathcal O(d)\) 的度量.** 由 §4.1.2 的对偶度量定义与秩 1 的对偶关系，\(\|X_i\|_{\mathcal O(1)}([\hat y])=|\hat y_i|/\|\hat y\|\)；由与张量幂的相容性，\(\|F\|_{\mathcal O(d)}([\hat y])=|F(\hat y)|/\|\hat y\|^d\)。直接按 §4.1.3 的定义算出同一结果（原 §3 第 1 步）：把 \(\hat y\) 规范化为 \(\|\hat y\|=1\) 即得 \(\varepsilon_x\)，取 \(|\hat y_j|=1\) 的坐标 \(X_j\) 作生成元。两条算法一致。
4. **基变换.** 以上对任意解析扩张 \(K\)（包括 \(\mathbb C_p\)）成立：§4.1.3 的定义本身对一切解析扩张 \(K\) 给出，基变换句说明它等于 \(\mathcal X_{K^\circ}\) 的模型度量。

**新路线对 R1 的依赖**：只有第 1 条（§4 第 D 步）。第 2、3 条只用于解释「极小」的含义（§4.2 注），逻辑上不需要。

---

## 3. R2：\(\mathcal M_D\)、商一侧的截面与基

### 3.1 构造（原文）

| 原文 | 内容 |
|---|---|
| §4.3.1（p. 106–107） | \(k\) 完备、离散或平凡赋值；\(\mathcal G\) 是约化 \(k^\circ\)-群，作用于平坦射影 \(k^\circ\)-概形 \(\mathcal X\)，带丰沛 \(\mathcal G\)-线性化可逆层 \(\mathcal L\)；\(k^\circ\) universally japanese（定义 4.7）。则（Seshadri）\(A^{\mathcal G}=\bigoplus_d\Gamma(\mathcal X,\mathcal L^{\otimes d})^{\mathcal G}\) 是有限型 \(k^\circ\)-代数；\(\mathcal X^{ss}\) 为半稳定开集，\(\mathcal Y\) 为其范畴商，\(\pi:\mathcal X^{ss}\to\mathcal Y\)；对 \(D\) 充分可除，\(\mathcal M_D\) 是 \(\mathcal Y\) 上由 \(\mathcal L^{\otimes D}\) 得到的丰沛线丛，\(\phi_D:\pi^*\mathcal M_D\to\mathcal L^{\otimes D}|_{\mathcal X^{ss}}\) 是 \(\mathcal G\)-等变同构 |
| §4.2.2（p. 106） | 取 \(D\) 使 \(L^{\otimes D}\)、\(M_D\) 极丰沛；锥 \(\hat X=\operatorname{Spec}A_D\)、\(\hat Y=\operatorname{Spec}A^G_D\)（\(A_D=\bigoplus_d\Gamma(X,L^{\otimes dD})\)，\(A^G_D=\bigoplus_d\Gamma(Y,M_D^{\otimes d})=\bigoplus_d\Gamma(X,L^{\otimes dD})^G\)）；\(\hat\pi:\hat X\to\hat Y\) **由包含 \(A^G_D\subseteq A_D\) 诱导** |
| §4.3.2（p. 108） | 「认同 \(\Gamma(\mathcal Y,\mathcal M_D)\simeq\Gamma(\mathcal X,\mathcal L^{\otimes D})^{\mathcal G}\) 给出包含 \(\Gamma(\mathcal Y,\mathcal M_D)\subset\Gamma(\mathcal X,\mathcal L^{\otimes D})\)」，从而 \(u_{\mathcal M_D}(\hat\pi(x))\le u_{\mathcal L^{\otimes D}}(x)\)；且由命题 4.3，\(\|\cdot\|_{\mathcal M_D}=u_{\mathcal M_D}\circ\theta_{\mathcal M_D}\) |

**固定 \(D\).** 取 \(D\ge1\) 使 §4.3.2 的要求成立（\(\mathcal L^{\otimes D}=\mathcal O(D)\) 对一切 \(D\ge1\) 极丰沛；\(\mathcal M_D\) 存在且极丰沛对 \(D\) 充分可除成立，原文陈述）。最终结论与 \(D\) 无关。

### 3.2 OCR 读法（审核点 c2）

所用文本是 SMF 版的文字提取，§4.3.2 该句读作「Γ(Y, MD) ≃ Γ(X, L) G」，花体与指数 \(D\) 丢失。本报告读作 \(\Gamma(\mathcal Y,\mathcal M_D)\simeq\Gamma(\mathcal X,\mathcal L^{\otimes D})^{\mathcal G}\)，即整模型上的认同。旁证有三处：(i) 同句后半「包含 \(\Gamma(\mathcal Y,\mathcal M_D)\subset\Gamma(\mathcal X,\mathcal L^{\otimes D})\)」带有 \(D\)；(ii) 命题 4.5 的证明：「每个整体截面 \(t\in\Gamma(Y,M_D)\) 经 \(\phi_D\) 对应于 \(\Gamma(X,L^{\otimes D})\) 中的 \(G\)-不变截面」；(iii) 引理 4.12 的证明取「\(\mathcal G\)-不变截面 \(f\in\Gamma(\mathcal X,\mathcal L^{\otimes D})\)」，且 \(f(x)\in\Omega^\circ\) 是单位，说明截面是整的。另外，\(u_{\mathcal M_D}\) 定义为 \(\sup_{g\in\Gamma(\mathcal Y,\mathcal M_D)}|g(y)|\)；若 \(\Gamma\) 是 \(k\)-向量空间，上确界恒为 \(+\infty\)，所以这里只能是整模型的截面。

### 3.3 截面与基

- \(A^{\mathcal G}_D\subseteq\mathbb Z_p[X]_D\) 是有限秩自由 \(\mathbb Z_p\)-模的子模，\(\mathbb Z_p\) 是主理想整环，故自由。取基 \(s_1,\dots,s_r\)。由命题 R4（§5），\(s_j\) 恰是 \(\mathbb Z_p\) 系数的 \(D\) 次半不变式（\(\mathbb Z_p\)-基意义下）。
- **单向包含已足够.** 对 \(t\in\Gamma(\mathcal Y,\mathcal M_D)\)，记 \(\tilde t\in A^{\mathcal G}_D\) 为它在 §4.3.2 包含下的像。\(\hat\pi\) 是包含 \(A^G_D\subseteq A_D\) 的 Spec，所以 \(t(\hat\pi(x))=\tilde t(x)\)（这是定义，不是额外的事实）。写 \(\tilde t=\sum_jc_js_j\)，\(c_j\in\mathbb Z_p\)，由超度量不等式：
\[
u_{\mathcal M_D}(\hat\pi(\hat y))=\sup_{t}|\tilde t(\hat y)|\ \le\ \max_j|s_j(\hat y)|.\tag{R2}
\]
若认同是同构（原文的说法），则 \(s_j\) 也是 \(\Gamma(\mathcal Y,\mathcal M_D)\) 的基，由 p. 104 的基公式 (R2) 取等号。**§4 第 D 步只用 (R2) 的不等号。**
- **模型度量一致.** 由命题 4.3（应用于 \((\mathcal Y,\mathcal M_D)\)，原文 §4.3.2 已写出）与认同，\(\mathcal M_D\) 的模型度量为 \(\|t\|_{\mathcal M_D}(\pi[\hat y])=|\tilde t(\hat y)|/\max_j|s_j(\hat y)|\)，与原 §3 第 2 步的公式一致。**新路线不使用 \(\|\cdot\|_{\mathcal M_D}\)，也不使用定理 4.11（两种度量相等）。**
- **撤回.** 原 §3 第 2 步「\(\mathcal Y=\operatorname{Proj}A^{\mathcal G}\)，\(\mathcal M_D=\mathcal O(1)\)（关于 \(A^{\mathcal G}_D\) 的分次），由 \(s_j\) 生成」需要 Veronese 生成性与 \(\Gamma(\operatorname{Proj},\mathcal O(1))\) 的饱和性，当时没有写全。新路线不需要它，撤回，不再作为论证的一部分。

---

## 4. R3：关键接口

### 4.1 原路线的状态：未闭合，放弃

原 §3 第 3 步用定理 1.16 把纤维上确界换成 \(G(\mathbb C_p)\)-轨道上确界。定理 1.16 要求**基域 \(k\) 本身**代数闭、非平凡赋值，并满足定理 1.13 的两条假设（度量在 \(G\) 的某个极大紧子群下不变；\(-\log\|s\|\) 多重次调和）。所以必须取 \(k=\mathbb C_p\)，在 \(\mathcal X_{\mathcal O_{\mathbb C_p}}\) 的模型度量上验证这两条。

| 需要的事实 | 已读部分能否支持 |
|---|---|
| 拉回到 \(\mathbb C_p\) 的度量就是 \(\mathcal X_{\mathcal O_{\mathbb C_p}}\) 的模型度量 | **能**：§4.1.3 基变换句 |
| 在「\(\mathcal G\) 对应的极大紧子群」下不变 | **部分**：\(\|g\hat y\|=\|\hat y\|\)（\(g\in\prod\mathrm{SL}(\mathcal O_{\mathbb C_p})\)）是初等的；但「极大紧子群」是 Berkovich 解析子群（定义 2.21、命题 2.22），在 \(k^\circ=\mathcal O_{\mathbb C_p}\) 上它与 \(\mathcal G(\mathcal O_{\mathbb C_p})\) 的对应没有逐条核对 |
| 多重次调和 | **不能**：注 1.15 由推论 4.4 得到这一条，而推论 4.4、命题 4.3 所在段落假设「\(k\) 平凡或离散赋值」（p. 103）；对 \(k=\mathbb C_p\) 不在陈述范围内。已读部分也没有找到「多重次调和性在基变换下保持」的陈述 |

所以「原文假设 ⇒ 本项目整模型 ⇒ 定理 1.16 适用」这条链在多重次调和一环断开。按审核意见，不硬性通过：**原路线放弃**，定理 1.13、1.16、1.17、4.6、4.11 在新路线中都不使用。

### 4.2 新路线：陈述

**命题 R3.** 设 \(T\in\mathbb Z_p^N\)，\(\nu_p(T)<\infty\)。则
\[
\sup_{g\in\prod_k\mathrm{SL}_{n_k}(\mathbb C_p)}\ \min_xv((gT)_x)\;=\;\frac{\min_jv(s_j(T))}{D}\;=\;\nu_p(T).
\]
这就是原 §3 的等式 \((*)\) 与第 4 步 (b)(c) 的合并；原 §3 第 5 步（稠密、连续、命题 W1.8、定理 W1.7）不变，接上即得 \(\kappa_p^\infty(T)=\nu_p(T)\)（§6）。

证明分六步。A、E、F 是本项目的论证；B、C、D 是 Maculan 的陈述加假设核对；E 另用一条经典 GIT 结果。

### 4.3 所引陈述及其假设的逐项核对

| 原文 | 陈述（本项目用到的部分） | 全部假设 | 本项目 |
|---|---|---|---|
| §4.3.1 总设置（p. 106–107） | — | \(k\) 完备、离散或平凡赋值；\(\mathcal G\) 约化 \(k^\circ\)-群；\(\mathcal X\) 平坦射影 \(k^\circ\)-概形；\(\mathcal L\) 丰沛、\(\mathcal G\)-线性化；\(k^\circ\) universally japanese | \(\mathbb Q_p\) 完备离散赋值 ✓；\(\prod\mathrm{SL}_{n_k,\mathbb Z_p}\) 是分裂约化 \(\mathbb Z_p\)-群（Chevalley 群；SGA 3 XIX 2.7 的意义：光滑仿射，几何纤维连通约化）✓；\(\mathbb P^{N-1}_{\mathbb Z_p}\) 平坦射影 ✓；\(\mathcal O(1)\) 丰沛，由线性表示 \(\rho\) 线性化 ✓；\(\mathbb Z_p\) universally japanese：p. 107 原文「\(k\) 为 \(\mathbb Q_p\) 的有限扩张时成立」（EGA IV 7.7.4），\(k=\mathbb Q_p\) 本身即是 ✓ |
| 定义 4.8（p. 107） | \(\Omega\)-点的「极小」「剩余半稳定」；Berkovich 点 \(x\in X^{an}\) 的这两个性质定义为其关联 \(\Omega'\)-点的性质，\(\Omega'\) 是 \(\hat\kappa(x)\) 的代数闭包的完备化 | \(\Omega\) 是 \(k\) 的解析扩张，代数闭，非平凡赋值 | \(\Omega=\mathbb C_p\) ✓ |
| 推论 4.10（p. 107） | 半稳定 \(x\in X(\Omega)\) 的轨道闭包中有一个半稳定、**极小**、轨道（在 \(X^{ss}\) 中）**闭**的点 \(x_0\in X(\Omega)\) | 定理 4.9 的假设；\(\Omega\) 同上 | ✓（同上两行） |
| 定理 4.9（p. 107） | 半稳定 \(x\in X^{an}\)：极小 \(\iff\) 剩余半稳定 | \(k^\circ\) universally japanese；§4.3.1 设置 | ✓ |
| 引理 4.12，(1)⇒(2)（p. 108） | \(x\in\hat X^{an}\) 不在顶点上，\([x]\) 剩余半稳定 \(\Rightarrow\) \(u_{\mathcal L^{\otimes D}}(x)=u_{\mathcal M_D}(\hat\pi(x))\) | §4.3.2：\(D\) 使 \(\mathcal L^{\otimes D}\)、\(\mathcal M_D\) 极丰沛 | ✓（§3.1 的 \(D\)） |

**结论：新路线所引的每条 Maculan 陈述，其假设只涉及 \((k,k^\circ,\mathcal G,\mathcal X,\mathcal L)=(\mathbb Q_p,\mathbb Z_p,\prod\mathrm{SL},\mathbb P(V),\mathcal O(1))\)；\(\Omega=\mathbb C_p\) 只作为陈述中的参数出现。**

### 4.4 证明

**A（\([T]\) 半稳定）.** \(\nu_p(T)<\infty\)，所以有 \(\mathbb Z\) 系数半不变式 \(f\)，\(\deg f=d\ge1\)，\(f(T)\ne0\)。由命题 R4（(iv)⇒(i)），\(f\in A^{\mathcal G}_d\subseteq A^G_d\)。于是 \([T]\in D_+(f)\subseteq X^{ss}\)，\([T]\in X^{ss}(\mathbb C_p)\)。

**B（推论 4.10）.** 得 \(x_0\in X^{ss}(\mathbb C_p)\)：极小，轨道 \(G\cdot x_0\) 在 \(X^{ss}_{\mathbb C_p}\) 中闭，且 \(x_0\) 在 \(G\cdot[T]\) 的闭包中。
*「闭包」的读法.* 原文没有说明是 Zariski 闭包还是解析闭包。本报告只用较弱的读法：**\(x_0\) 属于 \(G(\mathbb C_p)\cdot[T]\) 在 \(X^{ss}_{\mathbb C_p}\) 中的 Zariski 闭包**。若原文指解析闭包（或 Berkovich 闭包与 \(X(\mathbb C_p)\) 之交），由于 Zariski 闭集在解析拓扑下也闭，Zariski 读法仍然成立。

**C（定理 4.9；Ω-点与 Berkovich 点的相容）.** 设 \(\xi\in X^{an}\) 是 \(x_0\) 的像，\(\hat\kappa(\xi)\subseteq\mathbb C_p\) 是其完备剩余域（等距嵌入）。令 \(\Omega'\) 为 \(\hat\kappa(\xi)\) 的代数闭包的完备化。
- \(\hat\kappa(\xi)\) 的代数闭包可嵌入代数闭的 \(\mathbb C_p\)，且嵌入等距（完备域上绝对值向代数扩张的延拓唯一）；延拓到完备化，得等距嵌入 \(\iota:\Omega'\to\mathbb C_p\)。
- 像 \(\iota(\Omega')\) 完备，从而在 \(\mathbb C_p\) 中闭。它含有一个代数闭的、含 \(\mathbb Q_p\) 的子域，所以含 \(\bar{\mathbb Q}_p\)（\(\mathbb Q_p\) 在 \(\mathbb C_p\) 中的代数闭包）。\(\bar{\mathbb Q}_p\) 在 \(\mathbb C_p\) 中稠密，故 \(\iota\) 满射：\(\Omega'\cong\mathbb C_p\)（在 \(\hat\kappa(\xi)\) 上等距同构），且 \(\iota\) 把 \(\xi\) 的关联 \(\Omega'\)-点送到 \(x_0\)。
- 不同的 \(\iota\) 相差 \(\mathbb C_p\) 的一个等距自同构 \(\sigma\)。「极小」「剩余半稳定」只由 \(\mathbb Z_p\) 上的数据 \((\mathcal X,\mathcal G,\mathcal L)\) 与绝对值定义，\(\sigma\) 保持 \(|\cdot|\)、\(\mathcal O_{\mathbb C_p}\) 及其极大理想、\(G(\mathbb C_p)\)，所以两个性质在 \(\sigma\) 下不变。

因此 \(x_0\) 作为 \(\mathbb C_p\)-点极小 \(\iff\) \(\xi\) 极小（定义 4.8）。由定理 4.9，\(\xi\) 剩余半稳定。**取 \(\Omega=\mathbb C_p\) 时，Ω-点与 Berkovich 点之间没有需要比较的第二个域**（原计划的审核点 R3′-b 由此消去）。

**D（引理 4.12 ⇒ \(R(x_0)=1\)）.** 取 \(x_0\) 的代表 \(\hat y_0\in\mathbb C_p^N\setminus\{0\}\)，令 \(x\in\hat X^{an}\) 为其 Veronese 像（坐标 \(\hat y_0^\alpha\)，\(|\alpha|=D\)），不在顶点上，\([x]=\xi\)。由引理 4.12 (1)⇒(2)、§2.2 第 1 条与 (R2)：
\[
\|\hat y_0\|^D=u_{\mathcal O(D)}(x)=u_{\mathcal M_D}(\hat\pi(x))\ \le\ \max_j|s_j(\hat y_0)|\ \le\ \|\hat y_0\|^D .
\]
所以 \(R(x_0)=1\)。

*注（「极小」的具体含义，不参与论证）.* 由 §2.2 第 2 条，定义 4.8 的极小性就是：对一切 \(g\in G(\mathbb C_p)\)，\(\|\hat y_0\|\le\|g\hat y_0\|\)。第 D 步说的是：轨道上范数最小的点，其范数由不变式基 \(s_j\) 精确给出。这是非阿基米德 Kempf–Ness 的内容，本报告引用而不复核。

**E（从轨道闭包到解析收敛）.** 只用 Zariski 闭包，需要把它换成 \(\mathbb C_p\) 上的解析收敛。
1. *仿射 \(G\)-稳定开集.* \(x_0\) 半稳定，取齐次 \(f\in A^G_{d'}\)（\(d'\ge1\)）使 \(f(\hat y_0)\ne0\)。令 \(X_f=D_+(f)\subseteq X_{\mathbb C_p}\)：它是仿射的（Hartshorne II 命题 2.5(b)），是 \(\mathbb P^{N-1}_{\mathbb C_p}\) 的开子簇，从而既约不可约；\(f\) 是 \(G\)-不变式，故 \(X_f\) 是 \(G\)-稳定的；\(X_f\subseteq X^{ss}\)。
2. *相关的点都在 \(X_f\) 中.* \(f\) 在 \(G\cdot x_0\) 上处处非零，故 \(Y:=G\cdot x_0\subseteq X_f\)；\(Y\) 在 \(X^{ss}\) 中闭，从而在 \(X_f\) 中闭（取既约结构，是闭的 \(G\)-稳定子簇）。\(G\cdot[T]\) 在 \(X^{ss}\) 中的闭包含 \(x_0\in X_f\)，而 \(X_f\) 开，所以 \(G\cdot[T]\) 与 \(X_f\) 相交；\(X_f\) 是 \(G\)-稳定的，于是 \([T]\in X_f\)。\(G\cdot[T]\) 在 \(X_f\) 中的闭包等于它在 \(X^{ss}\) 中的闭包与 \(X_f\) 之交，含 \(x_0\)，所以与 \(Y\) 相交。
3. *Kempf 定理 1.4（§4.6）.* 设 \(k\) 是特征 0 的代数闭域，\(G\) 是连通约化群，\(X\) 是仿射 \(G\)-簇，\(Y\) 是闭的 \(G\)-稳定子簇，闭点 \(x\) 的轨道闭包与 \(Y\) 相交；则有单参数子群 \(\gamma\) 使 \(\lim_{t\to0}\gamma(t)x\) 在 \(X\) 中存在且属于 \(Y\)。适用：\(\mathbb C_p\) 代数闭、特征 0 ✓；\(G_{\mathbb C_p}=\prod\mathrm{SL}_{n_k}\) 连通约化 ✓；\(X_f\) 仿射 \(G\)-簇 ✓；\(Y\) ✓；\([T]\) 是闭点 ✓。得 \(\gamma:\mathbb G_m\to G_{\mathbb C_p}\) 与 \(h\in G(\mathbb C_p)\)，使 \(\lim_{t\to0}\gamma(t)[T]=h\cdot x_0\)（「极限存在」指 \(t\mapsto\gamma(t)[T]\) 延拓为态射 \(\tilde\gamma:\mathbb A^1\to X_f\)，极限为 \(\tilde\gamma(0)\)）。
4. *初等的收敛.* \(\mathbb C_p\) 上 \(\gamma\) 的作用可对角化：\(V_{\mathbb C_p}=\bigoplus_{m\in\mathbb Z}V_m\)，\(\gamma(t)\) 在 \(V_m\) 上乘以 \(t^m\)。写 \(\hat T=\sum_m\hat T_m\)，\(m_0=\min\{m:\hat T_m\ne0\}\)。对 \(t\ne0\)，\([\gamma(t)\hat T]=[\sum_mt^{m-m_0}\hat T_m]\)。态射 \(\varphi:\mathbb A^1\to\mathbb P(V)\)，\(t\mapsto[\sum_mt^{m-m_0}\hat T_m]\)，在 \(\mathbb G_m\) 上与 \(\tilde\gamma\)（复合包含 \(X_f\subseteq\mathbb P(V)\)）一致（\(t=0\) 处分量 \(\hat T_{m_0}\ne0\)，\(t\ne0\) 处 \(\gamma(t)\) 可逆，所以两边都良定）。\(\mathbb P(V)\) 分离，\(\mathbb A^1\) 既约且 \(\mathbb G_m\) 在其中稠密，所以 \(\varphi=\tilde\gamma\)，\(h\cdot x_0=[\hat T_{m_0}]\)。取 \(t_n=p^n\)：
\[
p^{-nm_0}\gamma(p^n)\hat T=\sum_mp^{\,n(m-m_0)}\hat T_m\ \longrightarrow\ \hat T_{m_0}\qquad(\text{在 }\mathbb C_p^N\text{ 中}).
\]
令 \(g_n=h^{-1}\gamma(p^n)\in G(\mathbb C_p)\)。\(h^{-1}\) 是可逆线性映射，所以 \(p^{-nm_0}g_n\hat T\to h^{-1}\hat T_{m_0}\ne0\)，后者代表 \(x_0\)。\(R\) 在 \(\mathbb C_p^N\setminus\{0\}\) 上连续且标度不变，所以
\[
R(g_n\hat T)\ \longrightarrow\ R(x_0)=1 .
\]

**F（化为赋值）.** 由命题 R4，\(s_j\) 是 \(\prod\mathrm{SL}\)-不变式（多项式恒等式），所以 \(s_j(g\hat T)=s_j(\hat T)\)（\(g\in G(\mathbb C_p)\))。取 \(\log_p\)：
\[
\log_pR(g\hat T)=D\cdot\min_xv((g\hat T)_x)-\min_jv(s_j(T)).
\]
- 由 E，\(R(g_n\hat T)\to1\)：于是 \(\max_j|s_j(T)|>0\)，且 \(\min_xv((g_nT)_x)\to\min_jv(s_j(T))/D\)。
- 由 \(R\le1\)：对一切 \(g\)，\(\min_xv((gT)_x)\le\min_jv(s_j(T))/D\)。
- 合起来：\(\sup_{g\in G(\mathbb C_p)}\min_xv((gT)_x)=\min_jv(s_j(T))/D\)。
- \(s_j(T)\ne0\) 的 \(s_j\) 是 \(\mathbb Z_p\) 系数的 \(D\) 次半不变式（命题 R4），由命题 W1.6（`Phase2/Week1_Extensions.md` :: 命题 W1.6，\(L=\mathbb Q_p\)），\(v(s_j(T))/D\ge\nu_p(T)\)。所以左边 \(\ge\nu_p(T)\)。
- 反向是证书（原 §3 第 4 步 (c)，不变）：对 \(\mathbb Z\) 系数半不变式 \(f\) 与 \(g\in\prod\mathrm{SL}(\mathbb C_p)\)，\(f(gT)=f(T)\)，\(v(f(T))\ge\deg f\cdot\min_xv((gT)_x)\)。所以左边 \(\le\nu_p(T)\)。

命题 R3 得证（L0，待审核）。\(\square\)

### 4.5 非诺特的 \(\mathcal O_{\mathbb C_p}\)

审核要求说明非诺特的 \(\mathcal O_{\mathbb C_p}\) 不会使结论失效。新路线中：
1. **本项目没有在 \(\mathcal O_{\mathbb C_p}\) 上构造模型，也没有在 \(\mathbb C_p\) 上验证任何度量假设。** 本项目自己的论证（A、E、F 及 §2.2、§3.3 的计算）只用到 \(\mathbb C_p\)-点、\(\mathbb C_p\) 上的代数几何（\(X_f\)、单参数子群、权分解）和 \(\mathbb C_p^N\) 上的范数连续性。
2. **所引陈述的假设只涉及 \(\mathbb Z_p\)**（§4.3 表）。\(\Omega\) 在陈述中取遍一切代数闭、非平凡赋值的解析扩张。这样的 \(\Omega\) 的值群可除，从而不离散，\(\Omega^\circ\) **都不是诺特环**。所以推论 4.10、定理 4.9 的陈述本身就是针对非诺特的 \(\Omega^\circ\) 作出的；取 \(\Omega=\mathbb C_p\) 是代入，不是外推。原路线的问题恰在于要把 \(\mathcal O_{\mathbb C_p}\) 当作基环 \(k^\circ\) 本身，新路线没有这一步。
3. **原文证明内部**确实在 \(\Omega^\circ\) 上操作：推论 4.10 的证明第一句「扩张标量，设 \(k=\Omega\)」，并用 \(\Omega^\circ\) 上的平坦性与引理 4.13；定理 4.9 的证明用 \(\Omega^\circ\) 的 Hensel 性。这些证明属于文献，按本项目的核对规则不复核，照实记录。

### 4.6 外部经典结果：Kempf 定理 1.4（审核点 c1）

| 项 | 内容 |
|---|---|
| 原文 | G. Kempf, *Instability in invariant theory*, Ann. of Math. (2) **108** (1978), no. 2, 299–316，定理 1.4 |
| 本项目读到的版本 | **原文未读**。按 arXiv:1012.3967（*Affine embeddings of a reductive group*）定理 2 的转述引用，该文明确标注「[11], Theorem 1.4」，[11] 即上述 Kempf 论文。该文的全文约定：基域代数闭、特征 0，\(G\) 连通约化 |
| 转述的陈述 | 设 \(X\) 是仿射 \(G\)-簇，\(Y\) 是闭的 \(G\)-稳定子簇，闭点 \(x_0\) 的轨道闭包与 \(Y\) 相交；则有单参数子群 \(\gamma\) 使 \(\lim_{t\to0}\gamma(t)x_0\in Y\) |
| 用法 | 只在第 E 步第 3 条用一次，代数闭特征 0 的域取 \(\mathbb C_p\) |
| 同类经典结果 | 代数闭域上的 Hilbert–Mumford–Richardson 型结论（Mumford, GIT 第 2 章；Richardson、Birkes）。**这些原文也未读**，只作为背景，不计入引用链 |
| 风险 | 若审核要求读原文：Kempf 原文是对完美域陈述的（按 arXiv:1012.3967 第 6 节的描述），比本项目所需（代数闭、特征 0）更一般，预计不会产生适用性问题；但在读原文之前，这一环只按转述成立 |

### 4.7 新路线的审核点

| 编号 | 内容 | 状态 |
|---|---|---|
| R3′-a | §4.3 表的假设核对 | 已逐项写出，待审核 |
| R3′-b | Ω-点与 Berkovich 点的相容（「极小」「剩余半稳定」） | 第 C 步：取 \(\Omega=\mathbb C_p\) 时 \(\Omega'\cong\mathbb C_p\) 等距且保持关联点，问题消去；待审核 |
| R3′-c | Kempf 定理 1.4（编号见 §4.8） | 原文正文未读；作者摘要与四处二手陈述一致（§4.8）；待审核 |
| R3′-f | 引理 E（从 Zariski 闭包到解析收敛） | 独立陈述与证明见 §4.8，补出情形 \([T]\in G\cdot x_0\) 与嵌入表示一步；待审核 |
| R3′-d | 推论 4.10 中「闭包」的读法 | 只用较弱的 Zariski 读法（第 B 步）；待审核 |
| R3′-e | §4.3.2 的 OCR 读法 | 三处旁证，且只用单向包含（§3.2、§3.3）；待审核 |

### 4.8 第二轮补充：引理 E 的独立陈述与 Kempf 引用的核实（计划 V1.2 审核后）

计划 V1.2 审核（`Audit/Phase2_PlanV12_Review.md` 三.2）：R3 仍待审核；Kempf 原文须核实三点；第 E 步是新路线中最关键的自建论证，应作为独立引理审核，不能因引用了 Kempf 而自动通过。

**引理 E（独立陈述，L0，待审核）.** 设 \(T\in\mathbb Z_p^N\)，\([T]\in X^{ss}(\mathbb C_p)\)；设 \(x_0\in X^{ss}(\mathbb C_p)\)，轨道 \(G\cdot x_0\) 在 \(X^{ss}_{\mathbb C_p}\) 中闭，且 \(x_0\) 属于 \(G\cdot[T]\) 在 \(X^{ss}_{\mathbb C_p}\) 中的 Zariski 闭包。则存在 \(g_n\in G(\mathbb C_p)\) 与 \(c_n\in\mathbb C_p^\times\)，使 \(c_ng_n\hat T\to\hat y_0\)（在 \(\mathbb C_p^N\) 中），其中 \(\hat y_0\) 是 \(x_0\) 的某个代表。特别地，对 \(\mathbb C_p^N\setminus\{0\}\) 上任一连续、标度不变的函数 \(\Phi\)，\(\Phi(g_n\hat T)\to\Phi(\hat y_0)\)。

引理 E 不涉及「极小」「剩余半稳定」或任何度量；它只用 \(\mathbb C_p\) 上的代数几何与 \(\mathbb C_p^N\) 的范数拓扑。第 D 步（\(R(x_0)=1\)）与引理 E 是两个独立的环节：前者引用 Maculan，后者引用 Kempf。

*证明.*
- **情形 1：\([T]\in G\cdot x_0\).** 设 \([T]=h\cdot x_0\)。取 \(g_n=h^{-1}\)：\(h^{-1}\hat T\) 是 \(x_0\) 的一个代表，命题平凡成立。
- **情形 2：\([T]\notin G\cdot x_0\).**
  - (E1) 仿射 \(G\)-稳定开集 \(X_f\)、\(Y:=G\cdot x_0\subseteq X_f\) 闭、\([T]\in X_f\)、\(G\cdot[T]\) 在 \(X_f\) 中的闭包与 \(Y\) 相交：同第 E 步第 1、2 条。另有 \([T]\notin Y\)。
  - (E2) 嵌入表示。仿射 \(G\)-簇 \(X_f\) 可以 \(G\)-等变地闭嵌入某个有限维表示 \(W\)（经典：坐标环中一组生成元张成的有限维 \(G\)-稳定子空间，见 arXiv:1012.3967 第 6 节对 Kempf 引理 1.1 的转述）。\(Y\) 在 \(X_f\) 中闭，从而在 \(W\) 中闭；\(G\cdot[T]\) 在 \(W\) 中的闭包包含在 \(X_f\) 中（\(X_f\) 闭），所以它与 \(Y\) 相交。
  - (E3) Kempf（下面的核实表）：存在单参数子群 \(\gamma:\mathbb G_m\to G_{\mathbb C_p}\)，使 \(\lim_{t\to0}\gamma(t)[T]\) 存在且属于 \(Y\)。**极限落在 \(Y=G\cdot x_0\) 本身**：取的闭集就是闭轨道 \(G\cdot x_0\)，不是更大的闭不变集合（审核问题 (3)）。极限在 \(W\) 中存在，而 \(X_f\) 在 \(W\) 中闭，所以极限也在 \(X_f\) 中（由 \(\mathbb A^1\to W\) 经过闭子概形 \(X_f\)：\(\mathbb G_m\) 的像在 \(X_f\) 中，\(\mathbb A^1\) 既约，\(\mathbb G_m\) 在 \(\mathbb A^1\) 中稠密）。写极限为 \(h\cdot x_0\)，\(h\in G(\mathbb C_p)\)。
  - (E4) 初等收敛：同第 E 步第 4 条（权分解、\(\mathbb P(V)\) 分离、\(t_n=p^n\)），得 \(p^{-nm_0}\gamma(p^n)\hat T\to\hat T_{m_0}\)，\([\hat T_{m_0}]=h\cdot x_0\)。令 \(g_n=h^{-1}\gamma(p^n)\)、\(c_n=p^{-nm_0}\)，则 \(c_ng_n\hat T\to h^{-1}\hat T_{m_0}\)，它是 \(x_0\) 的代表。\(\square\)

**Kempf 引用的核实（审核问题 (1)–(3)）.**

| 来源 | 读到的内容 | 性质 |
|---|---|---|
| Kempf 论文**摘要**（作者本人，经 PostPrint 收录页） | 对任意闭 \(G\)-不变子集 \(S\)，称 \(v\) 为 \(S\)-不稳定若 \(\overline{Gv}\) 与 \(S\) 相交；「\(v\) 是 \(S\)-不稳定的当且仅当有单参数子群 \(\lambda\)，使 \(v\) 对诱导的 \(\mathbb G_m\)-作用是 \(S\)-不稳定的」；代数闭域上 \(S=\{0\}\) 的情形见 Mumford 第 2 章；**本文对任意 \(S\)、完美基域证明（定理 4.2）** | 作者摘要；正文未读 |
| arXiv:1012.3967 定理 2 | 标为「[Kempf] 定理 1.4」：仿射 \(G\)-簇、闭 \(G\)-稳定子簇 \(Y\)、闭点轨道闭包与 \(Y\) 相交 ⇒ 有 \(\gamma\) 使 \(\lim\gamma(t)x_0\in Y\)；全文约定代数闭、特征 0、\(G\) 连通约化 | 二手转述 |
| arXiv:0708.0477（Bate–Martin–Röhrle–Tange 方向的论文，ar5iv） | 把「[K] 定理 1.4」称为 Hilbert–Mumford 定理：有余特征把 \(G\cdot x\) 带到 \(\overline{G\cdot x}\setminus G\cdot x\) 的点；「[K] 定理 3.4」：\(S\) 为闭 \(G\)-子概形、\(x\notin S\)、\(S\) 与 \(\overline{G\cdot x}\) 相交时，最优余特征类非空，\(\alpha_{S,x}(\lambda)>0\iff\lim\lambda(t)x\in S\)（[K] 引理 3.1） | 二手转述 |
| MathOverflow 480777（回答） | 完美域 \(k\)、仿射 \(G\)-簇、\(Y\subseteq\overline{Gx}\) 闭 \(G\)-不变 ⇒ 有 \(k\)-单参数子群使 \(\lim\in Y(k)\)；出处 Kempf 推论 4.3（及 Rousseau 1978） | 二手转述 |
| Proc. Japan Acad. **86**（2010），定理 2.2.1 前后 | 叙述 Kempf 定理的简化形式：完美域、仿射簇、\(Y\subseteq\overline{G\cdot v}\setminus G\cdot v\) 闭 \(G\)-不变 ⇒ 有 \(\lambda\) 与 \(y\in Y\) 使 \(\lambda(t)v\to y\) | 二手转述 |

| 审核问题 | 核实结果 |
|---|---|
| (1) 是否确实给出所需的单参数子群 | 五处来源一致：对闭 \(G\)-稳定集 \(S\) 与轨道闭包和 \(S\) 相交的点，存在 \(\lambda\) 使 \(\lim_{t\to0}\lambda(t)x\) 存在且属于 \(S\)。摘要的「对诱导 \(\mathbb G_m\)-作用 \(S\)-不稳定」形式等价于这一形式：\(\mathbb G_m\)-轨道 \(t\mapsto\sum t^mv_m\) 若同时含正、负权分量则是闭的（此时 \(S\) 与轨道相交，\(v\in S\)，与 \(x\notin S\) 矛盾）；否则闭包只多出 \(t\to0\) 或 \(t\to\infty\) 的一个极限点，必要时把 \(\lambda\) 换成 \(\lambda^{-1}\) |
| (2) 假设是否匹配 | 本项目：\(\mathbb C_p\) 代数闭（完美）、特征 0；\(G=\prod\mathrm{SL}\) 连通约化；\(X_f\) 仿射（摘要的表示形式经 (E2) 的嵌入覆盖）；\(S=Y\) 闭 \(G\)-稳定；\([T]\notin Y\)（情形 2；有的版本要求 \(x\notin S\) 或 \(Y\subseteq\overline{Gx}\setminus Gx\)，都满足：\(Y\) 是闭轨道，\(Y\subseteq\overline{G[T]}\)，\(G\cdot[T]\cap Y=\varnothing\)） |
| (3) 极限是否落在 \(G\cdot x_0\) | 是，按构造：\(S\) 取的就是闭轨道 \(G\cdot x_0\) |
| **编号** | **不一致**：arXiv:1012.3967 把一般 \(S\) 的形式记为定理 1.4；Kempf 摘要说一般 \(S\)、完美域是定理 4.2；MathOverflow 记为推论 4.3；ar5iv 0708.0477 把定理 1.4 记为 \(S=\overline{G\cdot x}\setminus G\cdot x\) 的形式。本报告改引为「Kempf 1978 定理 1.4 或定理 4.2／推论 4.3（编号以原文为准）」。所需的是一般 \(S\) 的形式，摘要明确说它在原文中证明 |
| 原文正文 | **仍未读**。本项目所在环境无法取得 Ann. of Math. 原文 |

**状态.** 引理 E 的自建部分（E1、E2 的约化、E4）是 L0，待审核。Kempf 一环由作者摘要与四处二手陈述一致支持，但正文与准确编号未核对，R3′-c 仍为**待审核**。R3 整体仍为**待审核**；\(\kappa_2^\infty(T_2)=3/4\) 不作为第二周的前提。

---

## 5. R4：群概形不变式、坐标环与有理点

**命题 R4.** 设 \(f\in\mathbb Z_p[X]_d\)，\(d\ge1\)，\(f\ne0\)。下列条件等价：
- (i) **群概形意义的 \(\mathcal G\)-不变**：在 \(\mathbb Z_p[\mathcal G]\otimes_{\mathbb Z_p}\mathbb Z_p[X]\) 中 \(f(\rho(g)X)=f(X)\)（余作用恒等式；即 \(f\in A^{\mathcal G}_d\)）；
- (ii) 同一恒等式在 \(\mathbb Q_p[G]\otimes_{\mathbb Q_p}\mathbb Q_p[X]\) 中成立；
- (iii) **对 \(\mathbb Q_p\)-有理点成立**：对一切 \(g\in G(\mathbb Q_p)=\prod\mathrm{SL}_{n_k}(\mathbb Q_p)\) 与 \(\hat y\in\mathbb Q_p^N\)，\(f(g\hat y)=f(\hat y)\)；
- (iv) **\(\mathbb Z_p\) 系数半不变式**：对每个 \(k\) 有 \(n_k\mid d\)，且在 \(\mathbb Z_p[\prod\mathrm{GL}_{n_k}][X]\) 中 \(f(gX)=\prod_k\det(g_k)^{d/n_k}f(X)\)。

（\(g\cdot f=f\circ g^{-1}\) 还是 \(f\circ g\) 的约定不影响不变式的集合。）

*证明.*

**(i)⇔(ii)：坐标环无挠.** \(\mathbb Z_p[\mathrm{SL}_n]=\mathbb Z_p[x_{ij}]/(\det-1)\) 无挠：若 \(p\,h=(\det-1)q\)，模 \(p\) 得 \((\det-1)\bar q=0\)；\(\mathbb F_p[x_{ij}]\) 是整环且 \(\det-1\not\equiv0\)，所以 \(\bar q=0\)，\(q=pq'\)，\(h=(\det-1)q'\)。主理想整环上无挠等价于平坦，平坦模的张量积平坦，所以 \(M:=\mathbb Z_p[\mathcal G]\otimes\mathbb Z_p[X]\) 无挠，\(M\to M\otimes\mathbb Q_p=\mathbb Q_p[G]\otimes\mathbb Q_p[X]\) 单射。(i) 中两边之差在 \(M\) 中，其像是 (ii) 中两边之差。

**(ii)⇒(iii)：取值.** 恒等式在 \(\mathbb Q_p[G]\otimes\mathbb Q_p[X]\) 中成立，在每个 \(\mathbb Q_p\)-点取值即可。

**(iii)⇒(ii)：Zariski 稠密.** 写 \(F=f(\rho(g)X)-f(X)=\sum_\alpha c_\alpha X^\alpha\)，\(c_\alpha\in\mathbb Q_p[G]\)。
- 由 (iii)，对固定的 \(g\in G(\mathbb Q_p)\)，多项式 \(F(g,\cdot)\) 在 \(\mathbb Q_p^N\) 上处处为 0。\(\mathbb Q_p\) 无限，所以它是零多项式，即每个 \(c_\alpha\) 在 \(G(\mathbb Q_p)\) 上为 0。
- **\(G\) 整.** 对任意域 \(K\)，\(\det-1\) 在 \(K[x_{ij}]\) 中不可约：若 \(\det-1=PQ\)，每个变量的次数为 1，所以每个变量恰好只出现在一个因子中。若同一行的 \(x_{1a}\in P\)、\(x_{1b}\in Q\)，则 \(PQ\) 含 \(x_{1a}x_{1b}\) 的单项式，而 \(\det\) 没有这样的单项式，矛盾。列同理。所以全部变量在同一个因子中，另一个因子是常数。于是 \(\mathrm{SL}_n\) 几何整，几何整概形之积整，\(G=\prod\mathrm{SL}_{n_k,\mathbb Q_p}\) 整（特别地既约）。
- **\(G(\mathbb Q_p)\) Zariski 稠密.** 大胞腔：乘法 \(U^-\times T\times U^+\to\mathrm{SL}_n\)（下三角幺幂 × 行列式 1 的对角 × 上三角幺幂）是到开集「顺序主子式都非零」上的同构（LDU 分解，分量是主子式的有理函数）。这个开集同构于 \(\mathbb A^a\times\mathbb G_m^{n-1}\times\mathbb A^b\)，在 \(\mathbb Q_p\) 无限时其 \(\mathbb Q_p\)-点 Zariski 稠密（非零 Laurent 多项式在无限域上不恒为 0）。非空开集在不可约的 \(\mathrm{SL}_n\) 中稠密，乘积同理。经典出处：Borel, *Linear Algebraic Groups*, 推论 18.3（完美无限域上连通约化群的有理点稠密）。
- \(c_\alpha\) 在稠密集 \(G(\mathbb Q_p)\) 上为 0，而 \(G\) 既约，所以 \(c_\alpha=0\)，(ii) 成立。

**(ii)⇒(iv)：多项式恒等式.** (ii) 是坐标环中的恒等式，因此对任意 \(\mathbb Q_p\)-代数的点成立，特别是对 \(G(\bar{\mathbb Q}_p)\)。
- *整除.* 取第 \(k\) 条腿 \(g_k=\zeta I\)（\(\zeta\) 是 \(n_k\) 次本原单位根，\(\det=1\)），其余腿为单位阵；张量在第 \(k\) 条腿上乘以 \(\zeta\)，即整体乘以 \(\zeta\)，所以 \(f(\zeta\hat y)=\zeta^df(\hat y)=f(\hat y)\)。\(f\ne0\)，故 \(\zeta^d=1\)，\(n_k\mid d\)。
- *半不变.* 对 \(g\in\prod\mathrm{GL}_{n_k}(\bar{\mathbb Q}_p)\)，取 \(\lambda_k\) 使 \(\lambda_k^{n_k}=\det g_k\)，令 \(s_k=\lambda_k^{-1}g_k\in\mathrm{SL}_{n_k}(\bar{\mathbb Q}_p)\)。第 \(k\) 条腿乘以 \(\lambda_k\) 使张量乘以 \(\lambda_k\)，\(f\) 是 \(d\) 次齐次的，所以
\[
f(g\hat y)=\prod_k\lambda_k^d\,f(s\hat y)=\prod_k\lambda_k^d\,f(\hat y)=\prod_k\det(g_k)^{d/n_k}f(\hat y).
\]
- *提升为恒等式.* 令 \(F'=f(gX)-\prod_k\det(g_k)^{d/n_k}f(X)\in\mathbb Z_p[g^{(k)}_{ij}][X]\)。\(\prod_k\det(g_k)\cdot F'\) 在 \(\bar{\mathbb Q}_p\) 上处处为 0（\(\det=0\) 处因子为 0，其余处由上式），\(\bar{\mathbb Q}_p\) 无限，所以它是零多项式；多项式环是整环，\(\prod\det\ne0\)，故 \(F'=0\)。在 \(\mathbb Z_p[\prod\mathrm{GL}][X]\) 中也是 0（它是 \(\mathbb Z_p[g_{ij}][X]\) 的元素在 \(\det\) 处的局部化，仍无挠）。

**(iv)⇒(i)：限制.** \(\mathcal G\) 的余作用是 \(\prod\mathrm{GL}\) 的余作用沿 \(\mathbb Z_p[\prod\mathrm{GL}]\to\mathbb Z_p[\mathcal G]\)（\(\det g_k\mapsto1\)）的像。(iv) 的恒等式在此同态下变为 (i)。这一步不需要无挠性。\(\square\)

**附带.** 同一论证（(i)⇔(ii) 的局部化）给出 \(A^G_d=A^{\mathcal G}_d\otimes\mathbb Q_p\)：对 \(f\in A^G_d\)，取 \(m\) 使 \(p^mf\in\mathbb Z_p[X]_d\)，(ii) 对 \(p^mf\) 成立，从而 (i) 成立。所以 \(X^{ss}\) 是 \(\mathcal X^{ss}\) 的一般纤维（第 A 步、第 E 步用到）。

**与 \(\nu_p\) 的关系**（不变）：\(\nu_p\) 用 \(\mathbb Z\) 系数半不变式定义；由命题 W1.6（`Phase2/Week1_Extensions.md` :: 命题 W1.6），允许 \(\mathbb Z_p\)（乃至 \(\mathcal O_L\)）系数得到同一个值。

---

## 6. 合成结论与对原 §3 的替换

**结论（L0，待审核；等级：经推导适用）.** 对一切 \(T\in\mathbb Z_p^N\)、\(\nu_p(T)<\infty\)：由命题 R3 与原 §3 第 5 步（\(\mathrm{SL}_n(\bar{\mathbb Q}_p)\) 在 \(\mathrm{SL}_n(\mathbb C_p)\) 中稠密，\(g\mapsto\min v(gT)\) 连续，命题 W1.8 扩张版 Cartan 夹逼，定理 W1.7 \(\kappa_L\le\nu_p\)），
\[
\kappa_p^\infty(T)=\nu_p(T).
\]
特别地，若获批，\(\kappa_2^\infty(T_2)=\nu_2(T_2)=3/4\)。

| 原 `Week1_LiteratureMap.md` §3 | 本报告 | 变化 |
|---|---|---|
| 第 1 步：\(\mathcal O(d)\) 的度量公式（R1，「标准公式」） | §2：逐条引用 §4.1.3 定义、基变换句、p. 104 基公式、命题 4.3；新路线只用 \(u_{\mathcal O(D)}=\|\cdot\|^D\) | 补出处；依赖减少 |
| 第 2 步：\(\mathcal Y=\operatorname{Proj}A^{\mathcal G}\)，\(\mathcal M_D=\mathcal O(1)\) 的显式描述与度量（R2） | §3：§4.3.1、§4.3.2 的构造与认同；只用单向包含 (R2) | Proj 的显式描述**撤回**（不再需要） |
| 第 3 步：定理 1.17 + 定理 1.16（R3） | §4：推论 4.10 + 定理 4.9 + 引理 4.12 + Kempf 定理 1.4 + 初等收敛 | **原路线放弃**（§4.1），整步替换 |
| 第 4 步 (a)：不变式 = 半不变式（R4） | §5 命题 R4 | 补出无挠性、Zariski 稠密性两处 |
| 第 4 步 (b)(c) | §4 第 F 步 | 内容不变，并入 |
| 第 5 步：\(\mathbb C_p\to\bar{\mathbb Q}_p\to\) 有限 \(L\) | 不变 | — |

**原文对应表（`Week1_LiteratureMap.md` §2）的相应更正**（该文件只在头表加指向本报告的说明，正文不改）：
- 定理 1.16 一行的「经推导适用」应读作**未使用（原路线放弃）**；定理 1.17 一行同样未使用。
- 定理 4.9、推论 4.10 两行的「背景；§3 不直接使用」应读作**直接使用**（假设核对见本报告 §4.3）；另增引理 4.12（(1)⇒(2)）一行，以及 §4.6 的 Kempf 定理 1.4（经转述）。

**两栏记录（替换原 §4 中与 R1–R4 有关的行）.**

| 文献直接推出（证明未复核） | 本项目完成的证明（L0，待审核） |
|---|---|
| 推论 4.10：极小、轨道闭的 \(x_0\) 存在 | 第 A 步：\([T]\) 半稳定（经命题 R4） |
| 定理 4.9：极小 ⇒ 剩余半稳定 | 第 C 步：\(\Omega=\mathbb C_p\) 时 Ω-点与 Berkovich 点的相容 |
| 引理 4.12 (1)⇒(2)：\(u_{\mathcal L^{\otimes D}}=u_{\mathcal M_D}\circ\hat\pi\) | 第 D 步：\(u\) 在 \(\mathbb P(V)\) 上的计算与单向包含，得 \(R(x_0)=1\) |
| §4.3.2 认同（单向包含）；p. 104 基公式 | §2、§3 的计算 |
| Kempf 定理 1.4（**原文未读**，经 arXiv:1012.3967 定理 2 转述） | 第 E 步：仿射 \(G\)-稳定开集的选取、权分解、解析收敛 |
| — | 第 F 步、命题 R4、原 §3 第 5 步 |

---

## 7. 未做与不声称的事

- 不复核 Maculan、Kempf 的证明；Burnol 原文仍未读，不计入。
- 不把 \(\kappa_p^\infty=\nu_p\) 写成本项目的发现；若获批，记为「由文献回答（经典），推导为本项目 L0」。
- 本报告不升级 C 层。在 R1–R4（含 R3′-a 至 R3′-e）获批之前，第二层仍记为**待审核**，第二周不得采用 \(\kappa_2^\infty(T_2)=3/4\)。
- 若审核认为新路线某一环不成立且无法补上（例如要求读 Kempf 原文而结论不符），等级降为「仅有相似性」，第二层恢复为开放问题，第二周按计划原分支进行。
- 没有新增计算；脚本不变。

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
