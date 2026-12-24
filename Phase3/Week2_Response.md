# 第三阶段 第二周：模 \(p\) 秩 1 的扩张响应谱与 \(\mathrm{(Col)}\)

| 项 | 内容 |
|---|---|
| 状态 | **A−，有条件通过；三项说明性修订后归档**（[`Audit/Phase3_Week2_Review.md`](../Audit/Phase3_Week2_Review.md)）。审核对象 `1422a23`（CI #24，run 51548176318，成功）。W2.1–W2.8 通过；(Col)、W3.8、猜想 5.3 在本文明确的非退化 2×2×2 范围内通过；停止条件一触发（审核确认）。本次只补依赖闭包表（§1.1）、W2.3 的范围限定与文献核查状态，不改数学内容 |
| 准入 | 第一周审核（[`Audit/Phase3_Week1_Review.md`](../Audit/Phase3_Week1_Review.md)）批准第二周作为**纯局部 \(p\)-进研究**启动；范围限于模 \(p\) 秩 1 的扩张响应谱与 \(\mathrm{(Col)}\)。本文结论**不自动进入 RH 主线** |
| 计划基准 | `Plan/Phase3.md` §5 第二周（V2，`d5cfc1b`；对象、\(\mathrm{(Col)}\)、\(e_{\min}\)、任务 1–3、停止条件一照原文） |
| 依赖 | 第零步：顶点引理 B4、命题 S0.3、引理 S0.4；第二阶段第一周：定义 W1.1、引理 W1.3；第三周：定理 W3.1、引理 W3.4 第 1、3 条、§5 末「\(\pi\) 倍」；第三阶段第一周：§2 定义表、引理 W1.5′、D2、D5。**不依赖**定理 W3.2 与第一阶段定理 5.1（本文的证明对它们给出另一条独立路线，见注 W2.9） |
| 脚本 | `scripts/phase3_w2_check.py`（Python 3.8 标准库，不导入其他脚本，约 45 秒） |
| 新颖性 | **不申请**（第二周审核 §3 第 3 条）。数学正确性审核与新颖性审核分开；本文只主张「本项目证明了」，不主张「首次证明」。工具初等（正规形、两类初等移动、超度量不等式）；2×2×2 张量在 \(\mathrm{GL}_2^3\) 下的轨道与 Cayley 超行列式是经典对象，未做文献检索。若将来申请新颖性，须先核查 2×2×2 张量轨道正规形、超行列式与局部平方逼近的相关文献 |
| 约束 | 不写 Lean，不修改 ANTP-RH，不重启 R8 |

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。** 本文是局部 \(p\)-进张量结果，与 RH 无关，不构成 RH 的进展。不宣称新谱点、新乘积公式、Weil 正性或「谱 = 零点」；「Z(β)=tr e^{-βH}=ζ(β) 不意味着谱含零点信息」。外部 `openai/math` 内容：外部声称，本项目未复核；外部 gain 是两种几何张量价格之差，不是 von Neumann 熵。

---

## 0. 结论一览

记 \(v(2)\)：\(p=2\) 时为 1，\(p\) 奇时为 0。对有限扩张 \(L/\mathbb Q_p\) 与 \(D\in\mathcal O_L\setminus\{0\}\)，令
\[
U^{(p)}_L(D):=\min\bigl(v(D),\ \sigma_D(L)-2v(2)\bigr),\qquad \sigma_D(L)=\sup_{y\in\mathcal O_L}v(D-y^2).
\]
\(p=2\) 时这就是第三周的 \(U_L(D)\)；\(p\) 奇时 \(\sigma_D(L)\ge v(D)\)（\(y=0\)），所以 \(U^{(p)}_L(D)=v(D)\)。

| 编号 | 陈述 | 证据 |
|---|---|---|
| **定理 W2.1（统一精确公式）** | 对一切素数 \(p\)、一切有限 \(L/\mathbb Q_p\)、一切 \(T\in\mathcal O_L^{2\times2\times2}\)，\(D=\mathrm{Det}\,T\ne0\)：\(\kappa_L(T)=U^{(p)}_L(D)/4\)，由显式 \(g\in G(\mathcal O_L)\) 取到 | HAND PROOF；每个实例的构造为 EXACT CERTIFICATE |
| 推论 W2.2（\(\mathrm{(Col)}\)） | \(p=2\)：对一切 \(T\in\mathcal T_1(2)\) 与一切有限 \(L\)，\(\kappa_L(T)=U_L(\mathrm{Det}\,T)/4\)；\(p\) 奇：对一切 \(T\in\mathcal T_1(p)\) 与一切有限 \(L\)，\(\kappa_L(T)=v_p(\mathrm{Det}\,T)/4\)。计划的候选 \(F\) 不需修改 | HAND PROOF |
| 推论 W2.3（W3.8、猜想 5.3） | 对非退化 2×2×2 张量，原 W3.8 与第一阶段猜想 5.3 在其声明的系数环、素数范围和有限扩张范围内成立（W3.8：\(p=2\)，\(\mathcal O_L\) 系数，一切有限 \(L/\mathbb Q_2\)；猜想 5.3：\(p\) 奇，\(\mathbb Z_p\) 系数，\(\mathbb Q_p\)，及其扩张版本）。不涉及其他格式或一般格式下的类似猜想 | HAND PROOF |
| 推论 W2.4（\(e_{\min}\)） | 非退化 2×2×2 整张量：\(p\) 奇时 \(e_{\min}(T)=1\)；\(p=2\) 时 \(e_{\min}(T)=1\) 当且仅当 \(v_2(D)\) 为偶数且 \(D/2^{v_2(D)}\equiv1\pmod4\)，否则 \(e_{\min}(T)=2\) | HAND PROOF；平方类代表上 EXACT EXHAUSTIVE |
| 推论 W2.5（评级） | 模 \(p\) 秩 1 的响应谱为 **R1（经典坍缩）**，\(p=2\) 与一切奇素数分别成立；连同秩 \(\ge2\) 的已知结果，**停止条件一（2×2×2 版本）触发** | 由 W2.2、W2.4 与计划 §3.3 |

**一句话.** 对非退化 2×2×2 张量，\(\kappa_L(T)\) 只依赖 \(v(\mathrm{Det}\,T)\) 与 \(\sigma_{\mathrm{Det}\,T}(L)\)，与模 \(p\) 秩无关；秩 1 情形没有分叉，没有持久严格亏量，\(e_{\min}\) 由 \(\mathrm{Det}\,T\) 的平方类决定。

**对计划任务的回答.**
1. *证明 \(\mathrm{(Col)}\) 或分叉.* 证明了 \(\mathrm{(Col)}\)，\(p=2\) 与 \(p\) 奇分别写结论（推论 W2.2）。两种情形共用一个证明，但结论分别陈述，一种不替代另一种：\(p=2\) 的 \(F\) 用到 \(\sigma_D(L)\)，\(p\) 奇的 \(F\) 只用 \(v_p(D)\)。
2. *\(e_{\min}\).* 精确值见推论 W2.4；只依赖 \([D]_p\in I(T)\)，所以不可能出现「\(I^+_{\mathrm{all}}\) 相同而 \(e_{\min}\) 不同」，没有 R3 候选。
3. *有限计算.* 只有引理 W3.4 模数内的穷举（脚本 (E)）与逐实例证书（脚本 (C)）；没有 REPORT ONLY 项，没有用搜索结果代替证明。

---

## 1. 记号与已用结果

\(L/\mathbb Q_p\) 有限，\(v\) 是 \(v_p\) 的唯一延拓（\(v(p)=1\)），\(e=e_L\)，\(\pi=\pi_L\)。张量元素记 \(t_{ijk}\)（\(i,j,k\in\{0,1\}\) 依次为腿 1、2、3）。六个单项式类与 \(\operatorname{trop}_L\) 同第二周 §1：
\[
\operatorname{trop}_L(X)=\min\Bigl(\min_{x}\bigl(2v(X_x)+2v(X_{\bar x})\bigr),\ v(X^E),\ v(X^O)\Bigr),
\]
\(x\) 取遍四对对径点 \(\{x,\bar x\}\)，\(X^E=t_{000}t_{011}t_{101}t_{110}\)，\(X^O=t_{001}t_{010}t_{100}t_{111}\)；含零元素的类不计入（\(v(0)=+\infty\)）。

- **能量 = trop/4**（第零步 B4，顶点引理）：\(m_L(X)=\operatorname{trop}_L(X)/4\)。B4 是关于多面体 \(P(S)\) 的陈述（顶点恰为支撑含于 \(S\) 的归一化单项式分布），与赋值从哪个域来无关，所以对 \(\mathcal O_L\) 系数张量照用。
- **上界.** \(p=2\)：定理 W3.1，\(\operatorname{trop}_L(gT)\le U_L(D)\)。\(p\) 奇：引理 W1.5′（第三阶段第一周 §2）与命题 S0.3（恒等式 \(f^4=f(\mathrm{GHZ})^4\mathrm{Det}^{\deg f}\) 在 \(\mathbb Z[X_x]\) 中成立，故对 \(\mathcal O_L\) 系数也有 \(\nu_L(T)=v(D)/4\)）给出 \(\kappa_L(T)\le v(D)/4\)。合写：
\[
\kappa_L(T)\le U^{(p)}_L(D)/4 . \tag{1.1}
\]
- **\(\Psi\) 与最优逼近.** 令 \(\Psi(y):=\min\bigl(v(D),\ v(D-y^2)-2v(2)\bigr)\)（\(y\in\mathcal O_L\)）。则 \(U^{(p)}_L(D)=\max_y\Psi(y)\)，且最大值取到：\(p\) 奇时 \(\Psi\le v(D)=\Psi(0)\)；\(p=2\) 时由引理 W3.4 第 1、3 条，\(\min(v(D-y^2),v(D)+2)\) 只依赖 \(y\bmod2^M\)，有限个值中取最大即得（这里不需要第 2 条的 Hensel 部分）。取到 \(U\) 的 \(y\) 称为**最优逼近**。
- **\(\Phi=\Psi\).** 令 \(\Phi(y):=\min\bigl(2v(y),\ v(D-y^2)-2v(2)\bigr)\)。则 \(\Phi=\Psi\) 逐点成立：\(2v(y)<v(D)\) 时 \(v(D-y^2)=2v(y)\)，两边都是 \(2v(y)-2v(2)\)；\(2v(y)>v(D)\) 时 \(v(D-y^2)=v(D)\)，两边都是 \(v(D)-2v(2)\)；\(2v(y)=v(D)\) 时两边都是 \(\min(v(D),v(D-y^2)-2v(2))\)。（\(p=2\) 时这就是第三周定理 W3.2 证明中的恒等式。）

### 1.1 依赖闭包（第二周审核 §3 第 1 条）

定理 W2.1 及其推论用到的全部既有结果。「系数」指该结果陈述或证明所允许的张量系数环；「任意有限 \(L\)」指是否对一切有限 \(L/\mathbb Q_p\) 成立。

| 结果 | 内容 | 素数 | 系数 | 任意有限 \(L\) | 本文用途 | 审核记录 |
|---|---|---|---|---|---|---|
| 第零步 B4（顶点引理） | \(m=\operatorname{trop}/4\)：\(P(S)\) 的顶点恰为支撑含于 \(S\) 的归一化单项式分布 | 一切 | 与系数环无关（多面体陈述，只用赋值的取值） | 是 | 下界（§3 第 1、4 步） | `Audit/Phase2_Step0_Review.md`（A−） |
| 第零步 命题 S0.3 | \(\nu=v(\mathrm{Det})/4\)；恒等式 \(f^4=f(\mathrm{GHZ})^4\mathrm{Det}^{\deg f}\) 在 \(\mathbb Z[X_x]\) 中成立 | 一切 | 原文 \(\mathbb Z_p\)；恒等式是多项式恒等式，故对 \(\mathcal O_L\) 系数同样成立（§1 第 2 条） | 是 | \(p\) 奇的上界；W2.4 | 同上 |
| 第零步 引理 S0.4 | \(\mathrm{Det}=S^2-4\sum P_iP_j+4(X^E+X^O)\) | 一切 | 任意交换环（\(\mathbb Z[X_x]\) 中的恒等式） | 是 | 经 W3.1 间接使用 | 同上 |
| 第二阶段 定义 W1.1 | 能量形式的 \(\kappa_L\)，群 \(G(\mathcal O_L)\)，\(v(p)=1\) | 一切 | \(\mathcal O_L\) | 是 | 全文的定义 | `Audit/Phase2_Week1_Review.md`（A、B 层通过） |
| 第二阶段 引理 W1.3 | \(K\subseteq L\Rightarrow\kappa_K\le\kappa_L\) | 一切 | \(\mathcal O_K\)（\(G(\mathcal O_K)\subseteq G(\mathcal O_L)\)） | 是 | W2.4 的比较 | 同上 |
| 第二阶段 定理 W3.1 | \(\operatorname{trop}_L(gT)\le U_L(D)\) | \(p=2\) | \(\mathcal O_L\)（原文 \(T\in\mathcal O_L^N\)） | 是（一切有限 \(L/\mathbb Q_2\)） | \(p=2\) 的上界 (1.1) | `Audit/Phase2_Week3_Review.md`（A−） |
| 第二阶段 引理 W3.4 第 1、3 条 | \(\min(v(D-y^2),v(D)+2)\) 只依赖 \(y\bmod2^M\)；最大值取到 | \(p=2\) | \(D\in\mathcal O_L\) | 是 | 最优逼近 \(y\) 的存在；脚本的有限枚举 | 同上 |
| 第二阶段第三周 §5 末「\(\pi\) 倍」 | \(m(\pi X)=\frac1e+m(X)\)，\(\sigma_{\pi^4D'}=\frac4e+\sigma_{D'}\) | 原文 \(p=2\)；论证只用 \(v(\pi)=1/e\)、\(\mathrm{Det}\) 的 4 次齐次性与 \(\sigma\) 的平移，§3 第 0 步对一切 \(p\) 重写 | \(\mathcal O_L\) | 是 | §3 第 0 步 | 同上（原文）；一切 \(p\) 的重写随本文审核 |
| 第三阶段第一周 引理 W1.5′ | \(\kappa_L(T)\le v(f(T))/\deg f\)（整系数半不变式 \(f\)） | 一切 | \(\mathcal O_L\)（第一周 §2 把引理 W1.5 推广到 \(\mathcal O_L\) 系数） | 是 | \(p\) 奇的上界 (1.1) | `Audit/Phase3_Week1_Review.md`（A−） |
| 第三阶段第一周 D2、D5 | 模 \(p\) 秩；\(\sigma_D(L)\) 的定义与性质 (i)–(v) | 一切 | D2：\(\mathbb Z_p\)（本文对 \(\mathcal O_L\) 系数用模 \(\pi_L\) 的同一定义）；D5：\(D\in\mathcal O_L\) | 是 | 对象的定义；\(U\) 在单位平方下不变 | 同上 |

**两种上界的覆盖范围.** \(p=2\)：W3.1 原文即对 \(\mathcal O_L\) 系数、一切有限 \(L/\mathbb Q_2\) 陈述。\(p\) 奇：W1.5′ 对 \(\mathcal O_L\) 系数、一切 \(L\) 陈述；S0.3 的恒等式在 \(\mathbb Z[X_x]\) 中成立，代入 \(f=\mathrm{Det}\)（4 次）即得 \(\kappa_L(T)\le v(D)/4\)。所以 (1.1) 不只引用了基域结论。本文**不依赖**定理 W3.2 与第一阶段定理 5.1（注 W2.9）；引理 W2.8 只用剩余域特征 2 的 Frobenius 单射，不引用外部定理。

---

## 2. 正规形与两类移动

**引理 W2.6（正规形）.** 设 \(T\in\mathcal O_L^{2\times2\times2}\)，\(T\not\equiv0\pmod\pi\)。则存在 \(g\in G(\mathcal O_L)\) 使
\[
gT=N(d,f,g,h):=e_{000}+d\,e_{011}+f\,e_{101}+g\,e_{110}+h\,e_{111},\qquad d,f,g,h\in\mathcal O_L ,
\]
且 \(\mathrm{Det}\,N=h^2+4dfg\)，\(\operatorname{trop}_L(N)=\min\bigl(2v(h),\ v(d)+v(f)+v(g)\bigr)\)。
*证明.* 取一个单位元素，用各腿的置换矩阵移到 \(000\)；腿 1 用 \(\mathrm{diag}(t_{000}^{-1},1)\) 使 \(t_{000}=1\)。记此时 \(b=t_{001},c=t_{010},e=t_{100}\)，对三条腿分别作用下三角幺幂 \(\begin{pmatrix}1&0\\-e&1\end{pmatrix},\begin{pmatrix}1&0\\-c&1\end{pmatrix},\begin{pmatrix}1&0\\-b&1\end{pmatrix}\)（各腿的作用互相交换）。脚本 (P) 在 \(\mathbb Z[b,c,d,e,f,g,h]\) 中核对：结果为 \(N(d-bc,\ f-be,\ g-ce,\ h-bg-cf-de+2bce)\)，超行列式不变。\(\mathrm{Det}\,N=h^2+4dfg\) 同样由 (P) 核对。\(\operatorname{trop}\)：\(N\) 的支撑是 \(\{000,011,101,110,111\}\)，完全落在支撑内的类只有对径对 \(\{000,111\}\)（值 \(2v(h)\)）与偶四面体（值 \(v(d)+v(f)+v(g)\)）。∎

模 \(\pi\) 秩 1 当且仅当 \(d,f,g,h\in\pi\mathcal O_L\)（\(Q_1=dz_0^2+hz_0z_1-fg\,z_1^2\)，\(Q_2,Q_3\) 对称）；以下证明**不使用**这一点。腿的置换保持正规形的形状，并置换 \((d,f,g)\)（\(d,f,g\) 分别是缺腿 1、2、3 的那个元素），\(h\) 不变。

**引理 W2.7（两类移动）.** 设 \(N=N(d,f,g,h)\)，\(D=h^2+4dfg\)。
1. **L-移动（腿 1）.** 对 \(\mu\in\mathcal O_L\)，
\[
\Bigl(\begin{pmatrix}1&\mu\\0&1\end{pmatrix},\ \begin{pmatrix}1&0\\-\mu g&1\end{pmatrix},\ \begin{pmatrix}1&0\\-\mu f&1\end{pmatrix}\Bigr)\cdot N=N(d',f,g,h'),\qquad h'=h-2\mu fg,\quad 4fg\,d'=D-h'^2 .
\]
腿 2、3 的 L-移动由腿的置换得到（把 \(fg\) 换成 \(dg\)、\(df\)）。
2. **U-移动.** 对 \(\beta,\gamma,\varepsilon\in\mathcal O_L\)，\(X=\bigl(\begin{smallmatrix}1&0\\\varepsilon&1\end{smallmatrix}\bigr)\otimes\bigl(\begin{smallmatrix}1&0\\\gamma&1\end{smallmatrix}\bigr)\otimes\bigl(\begin{smallmatrix}1&0\\\beta&1\end{smallmatrix}\bigr)\cdot N\) 的元素为
\[
t_{000}=1,\ t_{001}=\beta,\ t_{010}=\gamma,\ t_{100}=\varepsilon,\ t_{011}=d+\beta\gamma,\ t_{101}=f+\beta\varepsilon,\ t_{110}=g+\gamma\varepsilon,\ t_{111}=h+\varepsilon d+\gamma f+\beta g+\beta\gamma\varepsilon .
\]
*证明.* 多项式恒等式，脚本 (P) 精确展开核对。\(4fg\,d'=D-h'^2\)：\(d'=d+\mu h-\mu^2fg\)，展开即得。∎

**推论（L-移动后的 trop）.** 若 \(f,g\ne0\) 且 \(h'=h-2\mu fg\)，则 \(\operatorname{trop}_L(N(d',f,g,h'))=\min\bigl(2v(h'),\ v(D-h'^2)-2v(2)\bigr)=\Phi(h')=\Psi(h')\)。
*证明.* 由引理 W2.6 与 \(v(d'fg)=v(D-h'^2)-v(4)\)，\(v(4)=2v(2)\)；最后一个等号是 §1 的 \(\Phi=\Psi\)。∎

---

## 3. 定理 W2.1 的证明

由 (1.1)，只需对每个 \(T\) 构造 \(g\in G(\mathcal O_L)\) 使 \(\operatorname{trop}_L(gT)\ge U:=U^{(p)}_L(D)\)；再由 B4，\(\kappa_L(T)\ge m_L(gT)=\operatorname{trop}_L(gT)/4\ge U/4\)。

**第 0 步：\(\pi\) 倍.** 若 \(T=\pi T'\)，则 \(m_L(\pi X)=\frac1e+m_L(X)\)，\(\mathrm{Det}(\pi T')=\pi^4\mathrm{Det}\,T'\)，\(v\) 增加 \(\frac4e\)；且 \(\sigma_{\pi^4D'}(L)=\frac4e+\sigma_{D'}(L)\)（第三周 §5 末：\(v(y)<\frac2e\) 的 \(y\) 给出 \(v(\pi^4D'-y^2)=2v(y)<\frac4e\le\frac4e+\sigma_{D'}\)；其余 \(y=\pi^2y'\)。论证与 \(p\) 无关）。所以 \(U\) 也增加 \(\frac4e\)，公式对 \(T\) 成立当且仅当对 \(T'\) 成立。以下设 \(T\not\equiv0\pmod\pi\)；由引理 W2.6 与 \(G(\mathcal O_L)\) 作用只把 \(D\) 乘以单位平方（\(U\) 不变，D5 (v)），设 \(T=N(d,f,g,h)\)。记
\[
a=v(d),\ b=v(f),\ c=v(g),\ \Sigma=a+b+c,\ s=v(h).
\]

**第 1 步：平凡情形.** 若 \(\operatorname{trop}(N)\ge U\)，取 \(g=1\)。否则以下三条成立：
- (i) \(d,f,g\ne0\)：否则 \(D=h^2\)，\(\operatorname{trop}(N)=2s=v(D)\ge U\)。
- (ii) \(\Sigma<U\le v(D)\)：\(v(4dfg)=\Sigma+2v(2)\)。若 \(2s<\Sigma\)，则 \(v(D)=2s=\operatorname{trop}(N)\ge U\)，矛盾；所以 \(2s\ge\Sigma\)，\(\operatorname{trop}(N)=\Sigma<U\)；\(U\le v(D)\) 是定义。（\(p\) 奇时 \(2s=\Sigma\) 可以有抵消，\(v(D)>\Sigma\)；证明只用 \(\Sigma<U\)。）

**第 2 步：选最优逼近与符号.** 取最优逼近 \(y\)（§1），\(\Psi(y)=U\)。则：
- \(v(D-y^2)\ge U+2v(2)>\Sigma+2v(2)=v(D-h^2)\)，所以 \(v(h^2-y^2)=\Sigma+2v(2)\)，即 \(v(h-y)+v(h+y)=\Sigma+2v(2)\)。把 \(y\) 换成 \(-y\)（\(\Psi(-y)=\Psi(y)\)），可设
\[
v(h-y)\ \ge\ \tfrac\Sigma2+v(2). \tag{3.1}
\]
- \(2v(y)\ge\min\bigl(v(D),v(D-y^2)\bigr)\ge U\)，所以 \(v(y)\ge U/2>\Sigma/2\)。

**第 3 步 A：\(\max(a,b,c)\ge\Sigma/2\)（非三角情形，含等号）.** 由腿的置换设 \(a=\max\)，则 \(b+c=\Sigma-a\le\Sigma/2\)。取 \(\mu=(h-y)/(2fg)\)：由 (3.1)，\(v(\mu)\ge\frac\Sigma2+v(2)-v(2)-b-c\ge0\)。腿 1 的 L-移动给出 \(h'=y\)，由 §2 推论，\(\operatorname{trop}=\Psi(y)=U\)。

**第 3 步 B：\(\max(a,b,c)<\Sigma/2\)（严格三角情形）.** 令
\[
r=\frac{h-y}2,\qquad \rho=v(r)\ge\frac\Sigma2>\max(a,b,c),\qquad \varepsilon=-\frac rd,\ \gamma=-\frac rf,\ \beta=-\frac rg\in\mathcal O_L ,
\]
作 U-移动。记 \(\omega=dfg+r^2\)，\(E=D-y^2\)。由引理 W2.7 第 2 条，
\[
t_{011}=\frac\omega{fg},\quad t_{101}=\frac\omega{dg},\quad t_{110}=\frac\omega{df},\quad \beta\gamma\varepsilon=-\frac{r^3}{dfg},\quad t_{111}=h-3r-\frac{r^3}{dfg}.
\]
脚本 (P) 核对两个恒等式（\(h=y+2r\)）：
\[
4\omega=E-4ry,\qquad dfg\cdot t_{111}=\frac E4(y-r)-ry^2 . \tag{3.2}
\]
**估计.** \(v(E/4)\ge U\)（第 2 步），\(v(ry)\ge\frac\Sigma2+\frac U2\)，而 \(U>\Sigma\) 推出 \(U>\frac{\Sigma+U}2\)，所以
\[
v(\omega)\ \ge\ \frac{\Sigma+U}2 .
\]
\(v(y-r)\ge\min(v(y),\rho)\ge\frac\Sigma2\)，所以 (3.2) 右边的赋值 \(\ge\min\bigl(U+\frac\Sigma2,\ \frac\Sigma2+U\bigr)\)，
\[
v(t_{111})\ \ge\ U-\frac\Sigma2 .
\]
**六个类.**
- 对径对 \(\{000,111\}\)：\(2v(t_{111})\ge2U-\Sigma>U\)。
- 对径对 \(\{001,110\}\)：\(2v(\beta)+2v(t_{110})=2(\rho-c)+2(v(\omega)-a-b)=2\rho+2v(\omega)-2\Sigma\ge\Sigma+(\Sigma+U)-2\Sigma=U\)；\(\{010,101\}\)、\(\{100,011\}\) 相同。
- 偶四面体：\(v(t_{011}t_{101}t_{110})=3v(\omega)-2\Sigma\ge\frac{3U-\Sigma}2>U\)。
- 奇四面体：\(v(\beta\gamma\varepsilon)+v(t_{111})=3\rho-\Sigma+v(t_{111})\ge\frac{3\Sigma}2-\Sigma+U-\frac\Sigma2=U\)。

含零元素的类不计入，只会使最小值变大；\(\mathrm{Det}\ne0\) 时 \(\operatorname{trop}\) 有限（定理 W3.1 与引理 W1.5′ 的前提）。所以 \(\operatorname{trop}_L(X)\ge U\)。

**第 4 步.** 由 (1.1)，\(\operatorname{trop}_L(gT)=U\)，\(\kappa_L(T)=U/4\)。∎

**注.** (a) \(p\) 奇时可取 \(y=0\)：第 3 步 A 是 \(\mu=h/(2fg)\)（使 \(h'=0\)，\(d'=D/(4fg)\)）；第 3 步 B 是 \(r=h/2\)，\(\omega=D/4\)。(b) 关键是第 2 步的 (3.1)：最优逼近 \(y\) 与 \(\pm h\) 之一足够接近。它同时给出第 3 步 A 所需的整性 \(v(h-y)\ge v(2)+\Sigma-\max(a,b,c)\) 与第 3 步 B 所需的整性 \(\rho\ge\max(a,b,c)\)，所以两种情形用同一个 \(y\)。(c) 构造的每一步都是显式的有限运算；脚本 (C) 对每个实例执行并精确核对 \(g\in G(\mathcal O_L)\)、\(X=gT\)、\(\mathrm{Det}\,X=(\prod\det g_k)^2\mathrm{Det}\,T\)、\(\operatorname{trop}(X)=U\)。

---

## 4. 推论

**推论 W2.2（\(\mathrm{(Col)}\)）.** 设 \(T\in\mathcal T_1(p)\)（计划 §5 第二周的对象），\(L/\mathbb Q_p\) 有限。
- \(p=2\)：\(\kappa_L(T)=U_L(\mathrm{Det}\,T)/4=\frac14\min\bigl(v_2(\mathrm{Det}\,T),\ \sigma_{\mathrm{Det}\,T}(L)-2\bigr)\)。
- \(p\) 奇：\(\kappa_L(T)=v_p(\mathrm{Det}\,T)/4\)。

两种情形的右边都是 \(I^+(T,L)\) 的函数（\(v_p(\mathrm{Det}\,T)\in I(T)\)，\(\sigma_{\mathrm{Det}\,T}(L)\in I^+(T,L)\)），即计划的候选 \(F\)，不需修改；\(I^+\) 未修改。
*证明.* 定理 W2.1。∎

**推论 W2.3（开放猜想的解决）.** **范围（第二周审核）**：对非退化 2×2×2 张量，原 W3.8 与第一阶段猜想 5.3 在其声明的系数环、素数范围和有限扩张范围内成立；不涉及其他张量格式或一般格式下的类似猜想（§6）。
1. **猜想 W3.8**（`Phase2/Week3_General.md`）：对一切有限 \(L/\mathbb Q_2\) 与一切 \(T\in\mathcal O_L^N\)，\(T\not\equiv0\pmod{\pi_L}\)，\(\mathrm{Det}\,T\ne0\)：\(\kappa_L(T)=U_L(\mathrm{Det}\,T)/4\)。成立（定理 W2.1 的 \(p=2\) 情形，含 \(\mathcal O_L\) 系数张量）。第三周的 24 个爬山样本（REPORT ONLY）由此有了证明，不再作为证据引用。
2. **第一阶段猜想 5.3**（\(p\) 奇、模 \(p\) 秩 1：\(\kappa_p(T)=v_p(\mathrm{Det})/4\)）及其扩张版本（一切有限 \(L/\mathbb Q_p\)）成立。
3. **持久严格亏量**（第三周 §6 的问题）：非退化 2×2×2 张量都没有。\(p\) 奇时 \(\kappa_p=\nu_p\)；\(p=2\) 时 \(\kappa_{\mathbb Q_2(\sqrt D)}=\nu_2\)（\(\sigma=+\infty\)）。

**引理 W2.8（非分歧扩张）.** 设 \(L/\mathbb Q_2\) 非分歧（\(e_L=1\)），\(D\in\mathbb Z_2\setminus\{0\}\)，\(k=v_2(D)\)，\(u=D/2^k\)。则 \(\sigma_D(L)\ge k+2\) 当且仅当 \(k\) 为偶数且 \(u\equiv1\pmod4\)。
*证明.* \(\Leftarrow\)：\(y=2^{k/2}\in\mathbb Z_2\)，\(D-y^2=2^k(u-1)\)，\(v\ge k+2\)。\(\Rightarrow\)：\(e_L=1\)，赋值取整数值。若 \(k\) 为奇数，对一切 \(y\)，\(2v(y)\ne k\)，故 \(v(D-y^2)=\min(k,2v(y))\le k\)。设 \(k=2n\)，\(v(D-y^2)\ge k+2\)。则 \(v(y)=n\)（否则 \(v(D-y^2)\le2n\)），\(y=2^nz\)，\(z\) 为单位，\(v(u-z^2)\ge2\)。模 \(2\)：剩余域 \(k_L\) 特征 2，\(\bar z^2=\bar u=1\)，Frobenius 单射，\(\bar z=1\)，\(z=1+2t\)，\(z^2=1+4(t+t^2)\equiv1\pmod4\)。所以 \(u-1\in4\mathcal O_L\cap\mathbb Z_2=4\mathbb Z_2\)（\(L/\mathbb Q_2\) 非分歧，\(v(4)=2\)）。∎

**推论 W2.4（\(e_{\min}\)）.** 设 \(T\in\mathbb Z_p^{2\times2\times2}\)，\(D=\mathrm{Det}\,T\ne0\)。由定理 W2.1 与命题 S0.3（\(\nu_p(T)=v_p(D)/4\)），\(\kappa_L(T)=\nu_p(T)\iff U^{(p)}_L(D)=v(D)\iff\sigma_D(L)\ge v(D)+2v(2)\)。
1. \(p\) 奇：\(L=\mathbb Q_p\) 已满足，\(e_{\min}(T)=1\)。
2. \(p=2\)，\(v_2(D)\) 为偶数且 \(D/2^{v_2(D)}\equiv1\pmod4\)：\(L=\mathbb Q_2\) 满足（引理 W2.8），\(e_{\min}(T)=1\)。
3. \(p=2\)，其余情形：由引理 W2.8，没有非分歧的 \(L\) 满足，\(e_{\min}\ge2\)；\(D\) 不是 \(\mathbb Q_2\) 中的平方（平方满足 2 的条件），\(L=\mathbb Q_2(\sqrt D)\) 是二次扩张，\(\sigma_D(L)=+\infty\)，\(e_L\le2\)，且 \(e_L\ne1\)（否则与引理 W2.8 矛盾），所以 \(e_{\min}(T)=2\)。

所以 \(e_{\min}(T)\) 只依赖 \([D]_p\in I(T)\)，与模 \(p\) 秩无关；条件与推论 W3.5（秩 \(\ge2\)）相同。脚本 (E) 对 \(\mathbb Q_2^\times/(\mathbb Q_2^\times)^2\) 的八个类代表及其 4 倍、16 倍，在 \(\mathbb Q_2\)、非分歧二次扩张 \(\mathbb Q_2(\sqrt{-3})\) 与 \(\mathbb Q_2(\sqrt D)\) 上用引理 W3.4 的枚举独立核对（EXACT EXHAUSTIVE，有限范围；一般情形是上面的 HAND PROOF）。

**推论 W2.5（评级与停止条件）.**
1. \(\Delta_T(L)=\kappa_L(T)-\kappa_p(T)\) 与 \(D_T(L)=\nu_p(T)-\kappa_L(T)\) 都是 \(I^+(T,L)\) 的函数：\(p\) 奇时恒为 0；\(p=2\) 时 \(4D_T(L)=\max\bigl(0,\ v(D)+2-\sigma_D(L)\bigr)\in[0,2]\)。
2. **不存在 R2 分叉**：\(I^+(T_1,L)=I^+(T_2,L)\) 蕴含 \(\kappa_L(T_1)=\kappa_L(T_2)\)。**不存在 R3 候选**：\(e_{\min}\) 由 \(I(T)\) 决定，差值函数 \(L\mapsto\kappa_L(T_1)-\kappa_L(T_2)\) 在 \(I^+_{\mathrm{all}}\) 相同时恒为 0。
3. 按计划 §3.3，模 \(p\) 秩 1 的响应谱是 **R1（经典坍缩）**：\(p=2\) 成立，一切奇素数 \(p\) 成立（分别陈述，推论 W2.2）。连同秩 \(\ge2\) 的已知结果（第一周事实 A1、A2），**停止条件一（2×2×2 版本）触发**：非退化 2×2×2 的响应谱为 R1，方向 A 在 2×2×2 停止（计划 §5 第二周、§6）。实际得到的比 \(\mathrm{(Col)}\) 更强：\(\kappa_L(T)\) 只依赖 \(v(\mathrm{Det}\,T)\) 与 \(\sigma_{\mathrm{Det}\,T}(L)\)。

**注 W2.9（与已有证明的关系）.** 定理 W2.1 的证明没有用到模 \(p\) 秩，所以也覆盖秩 \(\ge2\) 的张量，给出定理 W3.2 与第一阶段定理 5.1（经注 W3.7 推广到 \(\mathcal O_L\)）的另一条证明路线（正规形 + L/U-移动，代替切片化 + 循环向量）。本文**不**以它替换已审核的证明，也不修改第一、二阶段文档；脚本 (C) 另对少量秩 \(\ge2\) 实例执行本文构造，作为一致性核对。

---

## 5. 脚本 `scripts/phase3_w2_check.py`

| 部分 | 内容 | 证据类别 |
|---|---|---|
| (P) | 多项式恒等式（\(\mathbb Q\) 上精确展开）：\(\mathrm{Det}\,N=h^2+4dfg\)；清零公式与 \(\mathrm{Det}\) 不变；L-移动公式与 \(4fg\,d'=D-h'^2\)；U-移动元素；(3.2) 的两个恒等式 | EXACT EXHAUSTIVE |
| (E) | \(e_{\min}\)：八个平方类代表 \(\times\{1,4,16\}\)（24 个 \(D\)），在 \(\mathbb Q_2\)、\(\mathbb Q_2(\sqrt{-3})\) 上 \(U=v(D)\iff\) 条件；在 \(\mathbb Q_2(\sqrt D)\) 上 \(U=v(D)\) 且 \(e=1\iff\) 条件。另：枚举限制在 \(\pi^k\mathcal O_L\)（\(k=\lceil e\,v(D)/2\rceil\)）与完整枚举一致，206 例 | EXACT EXHAUSTIVE（引理 W3.4 的模数内；一般性由 HAND PROOF） |
| (C) | 15 个域（\(\mathbb Q_2\) 及其 7 个二次扩张；\(\mathbb Q_3,\mathbb Q_5,\mathbb Q_7\)；\(\mathbb Q_3(\sqrt{-1}),\mathbb Q_3(\sqrt3),\mathbb Q_5(\sqrt2),\mathbb Q_5(\sqrt5)\)），292 个张量（严格三角、非三角、随机秩 1；\(\mathcal O_L\) 系数秩 1；少量秩 \(\ge2\)），其中 146 个 \(\operatorname{trop}(N)<U\)（走第 3 步 A 或 B）：逐实例执行 §3 的构造，核对 \(g\in G(\mathcal O_L)\)、\(X=gT\)、\(\mathrm{Det}\) 关系、\(\operatorname{trop}(X)=U\) | EXACT CERTIFICATE（逐实例；一般性由定理 W2.1） |
| (S) | 随机 \(g\)：\(\operatorname{trop}(gT)\le U\)，180 例 | EXACT SAMPLE |

**枚举的限制（脚本 (E) 与 \(U\) 的计算）.** \(2v(y)<v(D)\) 时截断值 \(\min(v(D-y^2),v(D)+2)=2v(y)<v(D)\)，而 \(y=0\) 给出 \(v(D)\)；所以最大值在 \(\pi^k\mathcal O_L\) 上取到，枚举 \(y=\pi^kz\)，\(z\) 取遍 \(\mathcal O_L/2^{M'}\)，\(v(\pi^k2^{M'})\ge M\)，仍是引理 W3.4 模数 \(2^M\) 内的穷举。

**正规形的缩放.** \(\mathrm{Det}\,N=(\prod_k\det g_k)^2\,\mathrm{Det}\,T\)，二者差一个单位平方；脚本对 \(\mathrm{Det}\,N\) 取最优逼近，并核对 \(U(\mathrm{Det}\,N)=U(\mathrm{Det}\,T)\)（D5 (v)）。

---

## 6. 范围、未做的事与 RH 主线

- **结论范围.** 只对非退化 2×2×2（\(\mathrm{Det}\ne0\)）。不涉及张量积、直和、其他格式；猜想 W4.11、问题 W4.12 不受影响，仍开放（第三周的问题）。
- **RH 主线：不进入.** 本周结果是 R1 的局部结论，没有候选整数、没有 (IC) 实例、没有 S6/S8/S10 的内容（第一周审核 §5）。不声称 RH 算术接口；R8 不重启；不修改 ANTP-RH。
- **E7（本周的外部输入）.** 本文没有使用未经本项目审核的外部定理：用到的都是已审核的项目内结论（B4、S0.3、W3.1、W3.4 第 1、3 条、W1.5′、W1.3）与初等论证（引理 W2.8 只用剩余域特征 2 的 Frobenius 单射）。第三周 §5 末的「\(\pi\) 倍」论证在第 0 步重写了一遍，不依赖其 \(p=2\) 的限定。
- **提请审核决定.** (1) 是否确认停止条件一（2×2×2 版本）触发，方向 A 在 2×2×2 停止。(2) 第三周（方向 B，交互项）是否按计划启动；本文的定理 W2.1 使交互项中块的数据只剩 \(([D]_p,\sigma_D(L))\)，可能简化 B1 的陈述，但不预判第三周结论。(3) 定理 W2.1 覆盖秩 \(\ge2\)（注 W2.9）是否需要在第二阶段文档中加后注（本文未改第二阶段文档）。
- **审核决定（第二周审核）.** (1) 确认：停止条件一触发，方向 A 在非退化 2×2×2 格式停止。(2) 批准第三周方向 B，先核查交互项的经典数据决定性（见 `Phase3/Week3_Interaction.md`）。(3) 审核未要求修改第二阶段文档；第二阶段文档保持不变。

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
