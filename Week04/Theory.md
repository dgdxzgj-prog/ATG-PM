# 第四周：理论闭合与核心问题

| 项 | 内容 |
|---|---|
| 依据 | 第三周审核（A−，通过，须修订；[`Audit/Week03_Review.md`](../Audit/Week03_Review.md)）；`Plan/Phase1.md` §0.4 |
| 状态 | 项目方手写证明，L0，**待审核**。无 Lean |
| 脚本 | `scripts/week4_check.py`（检验，不是证明；EXACT 段断言，REPORT 段只报告搜索结果） |
| 记号 | 沿用 `Week03/DegenerateTensors.md`：\(m_p(X)\)、\(\kappa_p(T)=\sup_{g\in G}m_p(gT)\)、\(M\)、\(\mu=\lambda\ln p\)。2×2×2 张量的切片：沿腿 \(k\) 取 \(x_k=0,1\) 两片 \(A,B\)（\(2\times2\)），**腿 \(k\) 的二元型** \(Q_k(x,y)=\det(xA+yB)\)；三个 \(Q_k\) 的判别式都等于 \(\mathrm{Det}(T)\)（Cayley，经典） |

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。** 本文不宣称新谱点、新乘积公式、完整局部价格或已实现的 ATG 接口。外部内容一律「外部声称，本项目未复核」；外部 gain 是两种几何张量价格之差，不是 von Neumann 熵。

---

## 0. 结论一览

| 项 | 结论 | 性质 |
|---|---|---|
| 统一证书 | \(\nu_p(T):=\inf_f v_p(f(T))/\deg f\)（\(f\) 取遍在 \(T\) 上非零的整系数半不变式）。对一切 \(g\)、一切 \(\lambda\)：\(m_p(gT)\le\kappa_p(T)\le\nu_p(T)\)，\(\Pi_{p,\lambda}(T)\ge M-\mu\kappa_p(T)\ge M-\mu\nu_p(T)\) | 独立证明 |
| 线性规划对偶 | \(m_p(X)=\max_y\min_{x\in\operatorname{supp}X}\bigl(v_p(X_x)+\sum_ky^{(k)}_{x_k}\bigr)\)，\(y\) 取遍每条腿和为 0 的实向量 | 经典 LP 对偶 |
| Cartan 夹逼 | \(\sup_{h\in\prod\mathrm{SL}_{n_k}(\mathbb Q_p)}\min_xv_p((hT)_x)\le\kappa_p(T)\le\nu_p(T)\) | 独立证明（用经典 Cartan 分解） |
| 2×2×2 顶点引理 | 均匀边缘多面体的顶点恰是 6 个归一化 \(\mathrm{Det}\) 单项式；\(m_p(X)=\operatorname{trop}_p(X)/4\) | 有限精确计算 + 面论证 |
| \(\kappa_2(T_2)\) | \(=1/4<\nu_2(T_2)=3/4\)。**半不变式一般不能钉住 \(\kappa_p\)** | 独立证明（有限穷举） |
| \(p\) 奇的 2×2×2 | 若某条腿的 \(Q_k\not\equiv0\pmod p\)，则 \(\kappa_p(T)=v_p(\mathrm{Det}\,T)/4\)，有显式 \(g\)。\(T\equiv0\pmod p\) 可约化。**剩余：\(T\) 模 \(p\) 秩恰为 1 的情形，开放**（搜索 186 例全部钉住，未证） | 独立证明 + 开放部分 |
| 二次序的结构张量 | \(p\) 奇时 \(\kappa_p(\langle O\rangle)=v_p(\operatorname{disc}O)/4\)，对一切二次序与一切奇素数；\(p=2\) 有亏量（\(\langle\mathbb Z[\sqrt2]\rangle\)） | 独立证明 |
| 核心问题：直和 | **无条件**：同格式 \(T,U\)、一切混合 \(g\)：\(m(g(T\oplus U))\le\frac12(\kappa^\infty(T)+\kappa^\infty(U))\)，\(\kappa^\infty\) 是证书族在一切 \(\mathcal O_K\) 上的最优值（定理 6.2，改写自 Derksen 的三角化论证）。\(\kappa^\infty=\kappa_p\) 时（如 \(p\) 奇、模 \(p\) 秩 \(\ge2\) 的 2×2×2，含 \(T_p\)），**O2 在一阶上成立**；并且 \(\Pi_{p,0}(T\oplus U)=M\) | 独立证明 |
| 核心问题：张量积 | 在 \(\langle4\rangle\) 上取 \(p\)-进单位值的 \(\mathrm{SL}_4^3\) 整不变式族，在 \(\otimes\)、\(\oplus\) 下都精确分解为 \(\mathrm{Det}\) 的乘积（引理 6.4，独立证明）。由此 \(p\) 奇、两块模 \(p\) 秩 \(\ge2\) 时 **K2 等号在一阶上成立** | 族非空依赖经典定理（Kempf、Seshadri），**K2 一阶结论不计入独立成果** |
| O2、O4（对一切 \(\lambda\)） | 仍开放 | — |

---

## 1. 统一证书

**定义 1.1.** 对整张量 \(T\)，令
\[
\nu_p(T)=\inf\Bigl\{\frac{v_p(f(T))}{\deg f}:\ f\ \text{整系数半不变式（第三周定义 1.1）},\ f(T)\ne0\Bigr\}\in\mathbb Q_{\ge0}\cup\{+\infty\}.
\]

**定理 1.2（统一证书）.** 若 \(\nu_p(T)<\infty\)，则对一切 \(g\in G\)：\(\operatorname{supp}(gT)\) 上有均匀边缘分布，且
\[
m_p(gT)\le\kappa_p(T)\le\nu_p(T),\qquad \Pi_{p,\lambda}(T)\ \ge\ M-\mu\,\kappa_p(T)\ \ge\ M-\mu\,\nu_p(T)\quad(\forall\lambda\ge0).
\]

*证明.* 对每个使 \(f(T)\ne0\) 的 \(f\) 用第三周引理 1.2，得 \(m_p(gT)\le v_p(f(T))/\deg f\)；对 \(f\) 取下确界。第二个不等式是第三周定理 2.1 的统一下界。∎

**命题 1.3（2×2×2）.** \(\mathrm{Det}(T)\ne0\) 时 \(\nu_p(T)=v_p(\mathrm{Det}\,T)/4\)。

*证明.* \(\mathrm{SL}_2^3\) 在 \(\mathbb Q^2\otimes\mathbb Q^2\otimes\mathbb Q^2\) 上的不变式环是 \(\mathbb Q[\mathrm{Det}]\)（Cayley，经典）。半不变式限制到 \(\mathrm{SL}_2^3\) 是不变式，所以整系数半不变式都是 \(c\,\mathrm{Det}^k\)，\(c\in\mathbb Q\)。\(\mathrm{Det}\) 的系数最大公因数为 1（第三周命题 1.3），故 \(c\,\mathrm{Det}^k\) 整系数当且仅当 \(c\in\mathbb Z\)，\(v_p(c\,\mathrm{Det}^k(T))/4k\ge v_p(\mathrm{Det}\,T)/4\)，\(f=\mathrm{Det}\) 取到。∎

---

## 2. 线性规划对偶与 Cartan 夹逼

**命题 2.1（对偶形式）.** 设 \(X\) 的支撑上有均匀边缘分布，\(v_x=v_p(X_x)\)。则
\[
m_p(X)=\max\Bigl\{\min_{x\in\operatorname{supp}X}\Bigl(v_x+\sum_ky^{(k)}_{x_k}\Bigr):\ y^{(k)}\in\mathbb R^{n_k},\ \textstyle\sum_ay^{(k)}_a=0\Bigr\}.
\]

*证明.* 原问题：\(\min\sum\pi_xv_x\)，\(\pi\ge0\)，\(\sum_{x:x_k=a}\pi_x=1/n_k\)。对偶：\(\max\sum_k\frac1{n_k}\sum_az^{(k)}_a\)，约束 \(\sum_kz^{(k)}_{x_k}\le v_x\)（\(x\in\operatorname{supp}X\)）。原问题可行且有界，强对偶成立（经典）。令 \(c_k=\frac1{n_k}\sum_az^{(k)}_a\)、\(y^{(k)}_a=c_k-z^{(k)}_a\)，则 \(\sum_ay^{(k)}_a=0\)，且 \(\min_x(v_x+\sum_ky^{(k)}_{x_k})\ge\sum_kc_k\)＝对偶目标；反之由 \(y\) 令 \(z^{(k)}_a=c_k-y^{(k)}_a\)，\(\sum c_k=\min_x(\cdots)\)，得到同值的对偶可行解。∎

**解释.** \(y^{(k)}\) 是腿 \(k\) 上对角矩阵 \(\operatorname{diag}(p^{y^{(k)}_a})\) 的指数，\(\sum_ay^{(k)}_a=0\) 即行列式为 1。\(v_x+\sum_ky^{(k)}_{x_k}\) 就是作用后第 \(x\) 个元素的赋值。所以 \(m_p(X)\) 是「用实指数对角 \(\mathrm{SL}\) 元素作用后，最小赋值的最大值」。

**推论 2.2（Cartan 夹逼）.**
\[
\sup_{h\in\prod_k\mathrm{SL}_{n_k}(\mathbb Q_p)}\ \min_xv_p((hT)_x)\ \le\ \kappa_p(T)\ \le\ \nu_p(T).
\]

*证明.* 右边是定理 1.2。左边：由 Cartan 分解（经典），\(h_k=k_ka_kk'_k\)，\(k_k,k'_k\in\mathrm{GL}_{n_k}(\mathbb Z_p)\)，\(a_k=\operatorname{diag}(p^{y^{(k)}_a})\)，\(y^{(k)}\in\mathbb Z^{n_k}\)，\(\sum_ay^{(k)}_a=0\)。\(\mathrm{GL}(\mathbb Z_p)\) 不改变最小赋值，所以 \(\min v_p(hT)=\min v_p(a\,k'T)=\min_x(v_p((k'T)_x)+\sum_ky^{(k)}_{x_k})\le m_p(k'T)\le\kappa_p(T)\)（命题 2.1，取整数 \(y\)）。∎

左端是 \(\mathbb Q_p\)-有理点上的 Kempf–Ness 型不稳定度量，右端是不变式给出的值。文献中的对应见 `Week04/Literature.md` §1：Burnol（1992）与 Maculan 的非阿基米德 Kempf–Ness 理论在**代数闭域 \(\mathbb C_p\)** 上给出等式（文献陈述，本项目未逐行核对）。\(\kappa_p\) 位于两端之间，是 \(\mathbb Z_p\)-整结构下的版本。§4 说明 \(\mathbb Z_p\) 上右端不等式可以严格。

---

## 3. 2×2×2 顶点引理

把 \(\mathrm{Det}\) 的 12 个单项式按支撑（4 元多重集）分为 6 类：4 对对径点 \(\{x,x,\bar x,\bar x\}\)（\(\bar x\) 为补），两个四面体 \(E=\{000,011,101,110\}\)、\(O=\{001,010,100,111\}\)。归一化（每个点的质量为出现次数 / 4）得 6 个分布：对径点对各 \(1/2\)，四面体各点 \(1/4\)。对 \(X\)，令
\[
\operatorname{trop}_p(X)=\min\{v_p(X^e):\ e\ \text{取遍上述 6 类},\ X^e\ne0\}.
\]

**引理 3.1（顶点）.** 对每个 \(S\subseteq\{0,1\}^3\)，均匀边缘多面体 \(P(S)\) 的顶点恰是支撑含于 \(S\) 的那些归一化单项式分布。因此 \(m_p(X)=\operatorname{trop}_p(X)/4\)。

*证明.* \(P(S)=P(\{0,1\}^3)\cap\{\pi_x=0:x\notin S\}\) 是 \(P(\{0,1\}^3)\) 的面，面的顶点是原多面体中落在面上的顶点。\(P(\{0,1\}^3)\) 的顶点由脚本 (V) 精确枚举（全部基本可行解，有理算术），恰为上述 6 个分布；(V) 同时对全部 255 个 \(S\) 直接枚举核对。线性函数在多面体上的最小值在顶点取到，顶点 \(e/4\) 处的能量为 \(v_p(X^e)/4\)。∎

这把第三周定理 2.1 中的 \(\kappa_p\) 化为组合量：\(\kappa_p(T)=\frac14\sup_g\operatorname{trop}_p(gT)\)。与 \(\nu_p=v_p(\mathrm{Det})/4\) 比较：超度量不等式给出 \(\operatorname{trop}_p(gT)\le v_p(\mathrm{Det}\,T)\)，等号缺失**恰好**来自 \(\mathrm{Det}(gT)\) 展开中最低赋值项的抵消。

---

## 4. \(\kappa_2(T_2)=1/4\)：证书一般不能钉住

**命题 4.1.** \(T_2=2e_{000}+e_{011}+e_{101}+e_{110}\)。\(\kappa_2(T_2)=1/4\)，而 \(\nu_2(T_2)=v_2(8)/4=3/4\)。

*证明.* \(\ge\)：\(\operatorname{trop}_2(T_2)=1\)（四面体 \(E\)）。\(\le\)：设某个 \(g\in\mathrm{GL}_2(\mathbb Z_2)^3\) 使 \(\operatorname{trop}_2(gT_2)\ge2\)。取 \(g_0\equiv g\pmod4\)，元素在 \(\{0,1,2,3\}\) 中；\(g_0T_2\equiv gT_2\pmod 4\)。若 \(g_0T_2\) 有某个单项式 \(e\)，其各元素在 \(g_0T_2\) 中赋值之和 \(\le1\)，则这些元素赋值都 \(\le1\)，模 4 决定，在 \(gT_2\) 中赋值相同，于是 \(\operatorname{trop}_2(gT_2)\le1\)，矛盾。脚本 (K) 穷举 \(\mathrm{GL}_2(\mathbb Z/4)^3\) 的全部 \(96^3=884736\) 个三元组：每个 \(g_0\) 都有这样的单项式（截断到 2 的 trop 最大值为 1）。∎

所以 \(\kappa_p<\nu_p\) 可以发生；第三周推论 3.3 的区间 \([1/4,3/4]\) 由此闭合在下端。由 \(T_2\cong\langle\mathbb Z_2[\sqrt2]\rangle\)（§5.3）看，这是 \(p=2\) 处二次序的分歧现象。

---

## 5. \(p\) 奇：一阶斜率由 \(\mathrm{Det}\) 决定（模 \(p\) 秩 \(\ge2\) 时）

**定理 5.1.** 设 \(p\) 奇，\(T\) 是 2×2×2 整张量，\(\mathrm{Det}(T)\ne0\)，且某条腿的二元型 \(Q_k\not\equiv0\pmod p\)。则存在显式的 \(g\in\mathrm{GL}_2(\mathbb Z_p)^3\)，使
\[
gT=e_{000}+e_{011}+p^e\beta\,e_{101}+p^e\,e_{110}\qquad(\text{腿 }k\text{ 排在第一位}),
\]
其支撑是四面体 \(E\)，\(2e+v_p(\beta)=v_p(\mathrm{Det}\,T)\)。因此 \(\kappa_p(T)=\nu_p(T)=v_p(\mathrm{Det}\,T)/4\)；三个 \(\theta_k>0\) 时
\[
\Pi_{p,\lambda}(T)=s\ln2-\frac{\lambda}{4}\,v_p(\mathrm{Det}\,T)\ln p+o(\lambda).
\]

*证明.* 不妨 \(k=1\)，切片 \(A,B\)（\(x_1=0,1\)），矩阵下标 \((x_2,x_3)\)。
1. \(Q_1\) 模 \(p\) 是非零二次型，在 \(\mathbb P^1(\mathbb F_p)\) 的 \(p+1\ge4\) 个点中至多有 2 个零点，所以有本原 \((x,y)\) 使 \(\det(xA+yB)\in\mathbb Z_p^\times\)。把 \((x,y)\) 补成 \(g_1\in\mathrm{GL}_2(\mathbb Z_p)\)，新切片 \(A'=xA+yB\)（行列式为单位）与 \(B'\)。
2. 腿 2 作用 \(A'^{-1}\in\mathrm{GL}_2(\mathbb Z_p)\)：切片变为 \(I\) 与 \(B''=A'^{-1}B'\)。
3. 腿 1 作用 \(\begin{pmatrix}1&0\\-c&1\end{pmatrix}\)，\(c=\operatorname{tr}B''/2\in\mathbb Z_p\)（\(p\) 奇）：切片变为 \(I\) 与 \(B_0=B''-cI\)，\(\operatorname{tr}B_0=0\)。
4. 此时 \(\mathrm{Det}\) 等于 \(\det(xI+yB_0)\) 的判别式乘一个单位，即 \(\mathrm{Det}(T)=u\cdot(-4\det B_0)\)，\(u\in\mathbb Z_p^\times\)。由 \(\mathrm{Det}\ne0\)，\(B_0\ne0\)。写 \(B_0=p^eC\)，\(C\not\equiv0\pmod p\)，\(\operatorname{tr}C=0\)。\(\bar C\) 非零且迹为 0；\(p\) 奇时迹为 0 的数量矩阵只有 0，故 \(\bar C\) 不是数量矩阵，有循环向量 \(v\)：\(v,Cv\) 模 \(p\) 线性无关。\(P=[v\ Cv]\in\mathrm{GL}_2(\mathbb Z_p)\)，\(P^{-1}CP=\begin{pmatrix}0&\beta\\1&0\end{pmatrix}\)，\(\beta=-\det C\)（Cayley–Hamilton，\(C^2=\beta I\)）。腿 2 作用 \(P^{-1}\)、腿 3 作用 \(P^{\mathsf T}\)：\(I\) 不变，\(B_0\mapsto p^e\begin{pmatrix}0&\beta\\1&0\end{pmatrix}\)。这就是所述形式。
5. 支撑是 \(E\) 的四个点（\(\beta\ne0\) 因 \(\mathrm{Det}\ne0\)）。第三周命题 3.2 的计算说明 \(E\) 上唯一的均匀边缘分布是均匀分布，能量 \((0+0+v_p(p^e\beta)+v_p(p^e))/4=(2e+v_p(\beta))/4\)。而 \(\mathrm{Det}(gT)=4p^{2e}\beta\)，\(v_p=2e+v_p(\beta)=v_p(\mathrm{Det}\,T)\)。于是 \(m_p(gT)=\nu_p(T)\)，由定理 1.2，\(\kappa_p=\nu_p\)。一阶公式由第三周定理 2.1。∎

脚本 (C)：\(p=3,5,7\) 各 1500 个随机张量，模 \(p\) 秩 \(\ge2\) 的 2659 个全部按上述步骤化为正规形，\(g\) 整、可逆，\(\operatorname{trop}=v_p(\mathrm{Det})\)（精确）。第四周探索中遗留的 \(p=5\) 例 \(e_{001}+e_{010}+e_{100}+5e_{110}+25e_{111}\)（\(\mathrm{Det}=125\)，单位基处 \(\operatorname{trop}=2\)）由此解决：\(g\) 见脚本输出，正规形 \(e_{000}+e_{011}+\tfrac{125}4e_{101}+e_{110}\)，\(\kappa_5=3/4\)。

**推论 5.2（约化）.** 若 \(T\equiv0\pmod p\)，写 \(T=pU\)：\(m_p(g\,pU)=1+m_p(gU)\)，\(\mathrm{Det}(pU)=p^4\mathrm{Det}(U)\)，所以「\(\kappa_p=v_p(\mathrm{Det})/4\)」对 \(T\) 成立当且仅当对 \(U\) 成立。

**剩余情形（开放）.** 三个 \(Q_k\) 模 \(p\) 都恒为零而 \(T\not\equiv0\)。（这等价于 \(\bar T\) 秩恰为 1；该等价用到 \(\bar{\mathbb F}_p\) 上 2×2×2 轨道分类，经典，定理 5.1 不依赖它。）

**猜想 5.3.** \(p\) 奇、\(\bar T\) 秩为 1 时，仍有 \(\kappa_p(T)=v_p(\mathrm{Det}\,T)/4\)。

证据（脚本 (R)，只报告，不断言）：\(p=3,5,7\) 各前 60 个这类样本，175 个在单位基处已钉住，其余 5 个由随机初等变换爬山找到 \(g\)；第四周探索中一度未解决的 6 个 \(p=5\) 样本（\(v_5(\mathrm{Det})\) 为 7–12），加长搜索后全部达到 \(v_5(\mathrm{Det})\)。爬山在模 \(p^{v+3}\) 下运算，可能把高赋值元素截成 0，所以只作报告。

### 5.3 二次序的结构张量

对 \(O=\mathbb Z[t]/(t^2-at-b)\)，乘法 \(O\times O\to O\) 在基 \(1,t\) 下的结构张量（输入、输入、输出）为
\[
\langle O\rangle=e_{000}+e_{011}+e_{101}+b\,e_{110}+a\,e_{111},\qquad \mathrm{Det}\langle O\rangle=a^2+4b=\operatorname{disc}O
\]
（脚本 (S) 精确核对）。腿 1 取 0 的切片是 \(I\)，所以 \(Q_1\) 模任何 \(p\) 都非零。

**推论 5.4.** 对一切二次序 \(O\) 与一切奇素数 \(p\)：\(\kappa_p(\langle O\rangle)=v_p(\operatorname{disc}O)/4\)。因此 \(\sum_{p\ \text{奇}}\kappa_p(\langle O\rangle)\ln p=\frac14\ln|\operatorname{disc}O|_{\text{奇部分}}\)。

\(p=2\)：\(T_p\) 在腿 1、2 交换 \(0\leftrightarrow1\) 后等于 \(\langle\mathbb Z[\sqrt p]\rangle\)（脚本 (S)），故 \(\kappa_2(\langle\mathbb Z[\sqrt2]\rangle)=1/4<v_2(8)/4\)（命题 4.1）。其他二次序在 \(p=2\) 的值本周只做了探索性计算，不入结论。

这与 Bhargava 的 2×2×2 整数立方体理论（立方体的超行列式是三个二元二次型的公共判别式；结构张量对应单位理想类）相吻合，见 `Week04/Literature.md` §2。定理 5.1 的正规形是这一理论在 \(\mathbb Z_p\) 上（类群平凡）的局部版本；本项目只用到上面写出的初等步骤。

---

## 6. 核心问题：张量积、直和与统一下界

> 审核的核心问题：能否找到一种半不变式族，使其在张量积下具有可控行为，并且能为一般直和混合基变换提供统一下界？

### 6.1 无条件的一侧

**命题 6.1.** 对任意 \(X,Y\)（各自支撑上有均匀边缘分布）：
(a) \(m_p(X\otimes Y)=m_p(X)+m_p(Y)\)；
(b) 若 \(X,Y\) 维数相同，分块对角放置时 \(m_p(X\oplus Y)=\frac12(m_p(X)+m_p(Y))\)。
因此 \(\kappa_p(T\otimes U)\ge\kappa_p(T)+\kappa_p(U)\)，\(\kappa_p(T\oplus U)\ge\frac12(\kappa_p(T)+\kappa_p(U))\)。

*证明.* (a) \(\le\)：乘积分布。\(\ge\)：取 \(X,Y\) 的对偶最优解 \(y,y'\)（命题 2.1），令 \(Y^{(k)}_{(a,a')}=y^{(k)}_a+y'^{(k)}_{a'}\)，每条腿和为 0；在 \(x\otimes x'\) 处 \(v_x+v_{x'}+\sum_k Y^{(k)}=(v_x+\sum y)+(v_{x'}+\sum y')\ge m(X)+m(Y)\)。(b) 腿 1 上前 \(n\) 个指标只出现在 \(X\) 块，均匀边缘迫使 \(X\) 块总质量 \(1/2\)，块内归一化后仍是均匀边缘分布；反之两块的最优分布各乘 \(1/2\) 拼起来可行。推论：取 \(g_T\otimes g_U\) 或 \(g_T\oplus g_U\)。∎

脚本 (L) 精确核对 40 对。

**一阶改写.** 设三个 \(\theta_k>0\)，且各张量上有非零的整系数半不变式（\(\Pi_{p,0}=M\)）。
- K2 等号（O4）在一阶上 \(\iff\kappa_p(T\otimes U)\le\kappa_p(T)+\kappa_p(U)\)。（第二周命题 4.3 已有 \(\Pi(T\otimes U)\le\Pi(T)+\Pi(U)\)。）
- 2×2×2 块，O2 在一阶上（即 \(\Pi(T\oplus U)-\operatorname{soft}_s(\Pi(T),\Pi(U))\ge o(\lambda)\)）\(\iff\kappa_p(T\oplus U)\le\frac12(\kappa_p(T)+\kappa_p(U))\)。理由：\(\operatorname{soft}_s(s\ln2-\mu\kappa_T,\,s\ln2-\mu\kappa_U)=s\ln4-\frac\mu2(\kappa_T+\kappa_U)+O(\mu^2)\)。

两者都只差**上界**方向。直和的上界方向可以无条件地证明（§6.2）；张量积的上界方向本周只得到条件结论（§6.3）。

### 6.2 直和：混合基变换的三角化（无条件）

约定：支撑上没有均匀边缘分布时 \(m(X)=+\infty\)（与命题 2.1 的对偶无界一致）。对有限扩张 \(K/\mathbb Q_p\)（赋值规范化为 \(v(p)=1\)，整数环 \(\mathcal O_K\)），令 \(\kappa_K(T)=\sup_{g\in G(\mathcal O_K)}m(gT)\)，\(\kappa^{\infty}(T)=\sup_K\kappa_K(T)\)。显然 \(\kappa_p\le\kappa_K\le\kappa^\infty\)；证书（第三周引理 1.2）在 \(\mathcal O_K\) 上逐字成立，所以 \(\kappa^\infty\le\nu_p\)。

**定理 6.2（直和上界）.** 设 \(T,U\) 是同一格式 \((n_k)\) 的整张量，\(\kappa^\infty(T),\kappa^\infty(U)<\infty\)。则对 \(Z=T\oplus U\)（分块对角放置）与一切 \(g\in G=\prod\mathrm{GL}_{2n_k}(\mathbb Z_p)\)：\(\operatorname{supp}(gZ)\) 上有均匀边缘分布，且
\[
m(gZ)\ \le\ \tfrac12\bigl(\kappa^\infty(T)+\kappa^\infty(U)\bigr).
\]
因此 \(\Pi_{p,0}(Z)=M\)，\(\kappa_p(Z)\le\frac12(\kappa^\infty(T)+\kappa^\infty(U))\)，且第三周定理 2.1 的结论对 \(Z\) 成立（其证明只用到「对一切 \(g\) 有均匀边缘分布」与「\(m(gZ)\) 有上界」）。

*证明.* 记 \(N_k=2n_k\)。对 \(K\) 与 \(h\in\prod\mathrm{GL}_{N_k}(K)\)，令
\[
\sigma(h,Z)=\min_xv((hZ)_x)-\sum_k\frac{v(\det h_k)}{N_k}.
\]
\(\sigma\) 在 \(h_k\mapsto ch_k\)（\(c\in K^\times\)）下不变，故可设 \(h\) 的元素在 \(\mathcal O_K\) 中；在 \(h\mapsto\gamma h\)（\(\gamma\in G(\mathcal O_K)\)）下也不变。

*第一步（\(\sigma\) 的上界；Derksen 的三角化，见 `Week04/Literature.md` §1.3）.* 设 \(h\) 整。腿 1：\(h_1\) 的前 \(n_1\) 列 \(\binom{a_1}{c_1}\) 列满秩；\(\mathcal O_K\) 是离散赋值环，由 Smith 标准形，存在 \(P\in\mathrm{GL}_{N_1}(\mathcal O_K)\) 使 \(P^{-1}\binom{a_1}{c_1}=\binom{r}{0}\)。以 \(P^{-1}h_1\) 代替 \(h_1\)（\(\sigma\) 不变），得 \(c_1=0\)。腿 2、3：对后 \(n_k\) 列 \(\binom{b_k}{d_k}\) 同样处理，得 \(b_2=b_3=0\)。此时
\[
h_1=\begin{pmatrix}a_1&b_1\\0&d_1\end{pmatrix},\qquad h_k=\begin{pmatrix}a_k&0\\c_k&d_k\end{pmatrix}\ (k=2,3).
\]
\(hZ\) 在「三条腿都取第一块」的坐标上等于 \(a\cdot T+(b_1\otimes b_2\otimes b_3)U=a\cdot T\)（\(b_2=0\)），在「都取第二块」的坐标上等于 \((c_1\otimes c_2\otimes c_3)T+d\cdot U=d\cdot U\)（\(c_1=0\)），且 \(\det h_k=\det a_k\det d_k\)，\(a_k,d_k\) 可逆。于是
\[
\sigma(h,Z)\le\min\bigl(\min v(aT),\min v(dU)\bigr)-\sum_k\frac{v(\det a_k)+v(\det d_k)}{2n_k}\le\tfrac12\sigma(a,T)+\tfrac12\sigma(d,U),
\]
其中 \(\sigma(a,T)=\min v(aT)-\sum_kv(\det a_k)/n_k\)（\(\min\le\) 平均值）。由 Cartan 分解 \(a_k=\gamma_k\operatorname{diag}(\pi^{w^{(k)}})\gamma'_k\)（\(\gamma,\gamma'\in G(\mathcal O_K)\)，\(\pi\) 为素元），\(\sigma(a,T)=\min_x\bigl(v((\gamma'T)_x)+\sum_k(w^{(k)}_{x_k}-\bar w^{(k)})v(\pi)\bigr)\le m(\gamma'T)\le\kappa_K(T)\)（命题 2.1 的弱对偶，\(\bar w^{(k)}\) 为平均值）。所以 \(\sigma(h,Z)\le\frac12(\kappa_K(T)+\kappa_K(U))\le\frac12(\kappa^\infty(T)+\kappa^\infty(U))=:B\)。

*第二步（均匀分布存在）.* 若某个 \(g\in G\) 使 \(S=\operatorname{supp}(gZ)\) 上没有均匀边缘分布，由 Farkas 引理（LP 不可行的对偶），存在有理 \(y\)，每条腿和为 0，使 \(\sum_ky^{(k)}_{x_k}>0\) 对一切 \(x\in S\)；乘以公分母得整数 \(w\)，\(\sum_kw^{(k)}_{x_k}\ge1\)。令 \(h_t=\operatorname{diag}(p^{tw})g\)：\(\det\) 的赋值为 0，\(\sigma(h_t,Z)\ge t\to\infty\)，与第一步矛盾。

*第三步（\(m\) 的上界）.* 对 \(g\in G\)，\(m(gZ)\) 的对偶最优解 \(y\)（命题 2.1）可取为有理数，分母记为 \(q\)。取 \(K=\mathbb Q_p(p^{1/q})\)，\(\pi=p^{1/q}\)，\(h=\operatorname{diag}(\pi^{qy})g\)：\(v(\det h_k)=0\)，\(\min v(hZ)=\min_x(v((gZ)_x)+\sum_ky^{(k)}_{x_k})=m(gZ)\)。所以 \(m(gZ)=\sigma(h,Z)\le B\)。

最后，\(m(gZ)\) 取值于有限集（第三周定理 2.1 的证明）且有上界 \(B\)，故定理 2.1 的论证逐字适用。∎

**推论 6.3（O2 在一阶上成立；无条件）.** 设三个 \(\theta_k>0\)，\(T,U\) 同格式，\(\kappa^\infty(T)=\kappa_p(T)\)，\(\kappa^\infty(U)=\kappa_p(U)\)。则
\[
\kappa_p(T\oplus U)=\tfrac12(\kappa_p(T)+\kappa_p(U)),\qquad \Pi_{p,\lambda}(T\oplus U)=\operatorname{soft}_s\bigl(\Pi_{p,\lambda}(T),\Pi_{p,\lambda}(U)\bigr)+o(\lambda).
\]
条件 \(\kappa^\infty=\kappa_p\) 在 \(\kappa_p=\nu_p\) 时自动成立，所以适用于：
- \(p\) 奇、2×2×2、某条腿 \(Q_k\not\equiv0\pmod p\)（定理 5.1），包括 \(T_p\)、一切二次序的结构张量；
- 有单位值整系数半不变式的张量（\(\kappa=\nu=0\)），如 GHZ。

例：\(T_p\oplus T_p\)、\(T_p\oplus\mathrm{GHZ}\) 的一阶斜率为 \(-\frac14\ln p\)、\(-\frac18\ln p\)（\(p\) 奇）。

*证明.* \(\ge\)：命题 6.1(b)。\(\le\)：定理 6.2。一阶式：§6.1 的改写（\(\Pi_{p,0}\) 的三个值都等于各自的 \(M\)，由定理 6.2 与证书）。∎

**说明.** 这一论证只控制最小赋值，因为最小赋值在 \(G(\mathcal O_K)\) 左乘下不变；\(F_\lambda\) 本身不具有这种不变性，所以三角化不能直接用于全部 \(\lambda\)。O2 的全 \(\lambda\) 形式仍开放。\(p=2\) 时 \(\kappa^\infty(T_2)\in[1/4,3/4]\) 未定，推论 6.3 不适用于 \(T_2\)。

### 6.3 张量积：经由单位张量的不变式族（条件结论）

记 \(\langle4\rangle=\sum_{i=0}^3e_{iii}\)（4×4×4）。按脚本中的编号，\(\mathrm{GHZ}\otimes\mathrm{GHZ}=\mathrm{GHZ}\oplus\mathrm{GHZ}=\langle4\rangle\)（脚本 (O)）。

**引理 6.4（分解）.** 设 \(F\in\mathbb Z[Z_{ijk}]\) 是 4×4×4 张量上 \(D\) 次齐次的 \(\mathrm{SL}_4^3\) 不变式。则 \(F\) 是第三周意义下的整系数半不变式，且对一切 2×2×2 张量 \(T,U\)：
\[
F(T\otimes U)=c\,\mathrm{Det}(T)^{D/4}\mathrm{Det}(U)^{D/4},\qquad F(T\oplus U)=c\,\mathrm{Det}(T)^{D/8}\mathrm{Det}(U)^{D/8},\qquad c=F(\langle4\rangle)\in\mathbb Z
\]
（指数不是整数时对应的一边为 0，此时 \(c=0\)）。

*证明.* 半不变性：中心 \(\zeta I\)（\(\zeta^4=1\)）作用于一条腿使 \(F\) 乘 \(\zeta^D\)，所以 \(F\ne0\) 时 \(4\mid D\)；在 \(\bar{\mathbb Q}\) 上把 \(g_k\) 写成 \((\det g_k)^{1/4}\) 乘 \(\mathrm{SL}_4\) 元素，得 \(F(gZ)=\prod_k\det(g_k)^{D/4}F(Z)\)。
张量积：\(P(T,U)=F(T\otimes U)\) 关于 \(T\)、\(U\) 各为 \(D\) 次齐次；对 \(g,g'\in\mathrm{SL}_2^3\)，\(g\otimes g'\in\mathrm{SL}_4^3\)，故 \(P(gT,g'U)=P(T,U)\)。双齐次的 \(\mathrm{SL}_2^3\times\mathrm{SL}_2^3\) 不变式是两边不变式的张量积（群分别作用在两个因子上），而 \(D\) 次不变式只有 \(\mathbb Q\,\mathrm{Det}^{D/4}\)（命题 1.3 的证明），所以 \(P=c\,\mathrm{Det}(T)^{D/4}\mathrm{Det}(U)^{D/4}\)。代入 \(T=U=\mathrm{GHZ}\)（\(\mathrm{Det}=1\)）得 \(c=F(\langle4\rangle)\)。
直和：\(P(T,U)=F(T\oplus U)\) 在分块对角的 \(\mathrm{SL}_2^3\times\mathrm{SL}_2^3\) 下不变；在每条腿上的 \(\tau_t=\operatorname{diag}(t,t,t^{-1},t^{-1})\in\mathrm{SL}_4\) 下，\(T\oplus U\mapsto t^3T\oplus t^{-3}U\)。把 \(P\) 按双次数 \((a,b)\)（\(a+b=D\)）分解，不变性给出 \(t^{3(a-b)}=1\) 对一切 \(t\)，故只剩 \(a=b=D/2\) 的部分，同理它等于 \(c'\mathrm{Det}(T)^{D/8}\mathrm{Det}(U)^{D/8}\)，\(c'=F(\mathrm{GHZ}\oplus\mathrm{GHZ})=F(\langle4\rangle)\)。∎

**条件 (U\(_p\)).** 存在 \(\mathrm{SL}_4^3\) 的整系数齐次不变式 \(F\)，使 \(F(\langle4\rangle)\in\mathbb Z_p^\times\)。

**推论 6.5.** 设 (U\(_p\)) 成立，\(T,U\) 是 2×2×2 整张量，\(\mathrm{Det}\,T\cdot\mathrm{Det}\,U\ne0\)。则 \(F(T\otimes U)\ne0\)、\(F(T\oplus U)\ne0\)，且
\[
\nu_p(T\otimes U)\le\nu_p(T)+\nu_p(U),\qquad \nu_p(T\oplus U)\le\tfrac12(\nu_p(T)+\nu_p(U)).
\]
于是对一切 \(\lambda\) 与**一切**（包括混合两块的）\(g\)：
\[
\Pi_{p,\lambda}(T\oplus U)\ \ge\ s\ln4-\frac{\mu}{8}\bigl(v_p(\mathrm{Det}\,T)+v_p(\mathrm{Det}\,U)\bigr),\qquad
\Pi_{p,\lambda}(T\otimes U)\ \ge\ s\ln4-\frac{\mu}{4}\bigl(v_p(\mathrm{Det}\,T)+v_p(\mathrm{Det}\,U)\bigr).
\]

*证明.* 由引理 6.4，\(v_p(F(T\oplus U))/D=0+\frac18(v_p\mathrm{Det}\,T+v_p\mathrm{Det}\,U)=\frac12(\nu_p(T)+\nu_p(U))\)（命题 1.3），张量积同理；代入定理 1.2。∎

直和一侧，推论 6.5 给出的是 \(\nu\) 的平均，弱于定理 6.2（\(\kappa^\infty\le\nu\)），且依赖 (U\(_p\))；保留它是因为它显示同一个不变式族同时控制 \(\otimes\) 与 \(\oplus\)。

**定理 6.6（K2 的一阶情形；条件于 (U\(_p\))）.** 设 \(p\) 奇，(U\(_p\)) 成立，\(T,U\) 都满足定理 5.1 的条件，三个 \(\theta_k>0\)。则
\[
\kappa_p(T\otimes U)=\kappa_p(T)+\kappa_p(U)=\tfrac14v_p(\mathrm{Det}\,T\cdot\mathrm{Det}\,U),
\]
所以 K2 等号在一阶上成立：\(\Pi(T\otimes U)=\Pi(T)+\Pi(U)+o(\lambda)\)。例如 \(T_p\otimes T_p\)、\(T_p\otimes\mathrm{GHZ}\) 的斜率为 \(-\frac12\ln p\)、\(-\frac14\ln p\)。

*证明.* \(\ge\)：命题 6.1(a)。\(\le\)：\(\kappa\le\nu\)（定理 1.2）、推论 6.5、定理 5.1（\(\nu=\kappa\) 对 \(T,U\)）。一阶式由第三周定理 2.1 与 §6.1 的改写。∎

脚本 (O)：\(T_p\oplus T_p\)、\(T_p\oplus\mathrm{GHZ}\)、\(T_p\otimes T_p\)、\(T_p\otimes\mathrm{GHZ}\)，\(p=3,5\)，单位基处界取到且是紧的；120 个随机 \(g\in\mathrm{GL}_4(\mathbb Z)^3\)（混合两块）上 \(m_p(gZ)\le\) 界（精确）。

**命题 6.7（(U\(_p\)) 对一切 \(p\) 成立；依赖经典定理，不计入独立成果）.**

*证明梗概.* (i) 在 \(k=\bar{\mathbb F}_p\) 上 \(\langle n\rangle\) 对 \(\mathrm{SL}_n^3\) 半稳定。若不然，由 Hilbert–Mumford 判据与 Kempf 的最优去稳定化理论（Kempf, *Ann. of Math.* 108 (1978)，任意特征的完全域，经典），存在最优 1-参数子群 \(\lambda\)，其抛物子群 \(P(\lambda)\) 包含 \(\langle n\rangle\) 的稳定化子，且 \(P(\lambda)\) 的每个极大环面中都有一个最优 \(\lambda\)。稳定化子含环面 \(T'=\{(D_1,D_2,D_3)\ \text{对角},\ D_1D_2D_3=I\}\)；\(T'\) 到每个因子的投影是整个对角环面，所以 \(T'\) 的中心化子是对角环面，含 \(T'\) 的极大环面只有它。于是可取 \(\lambda\) 对角，权 \(w^{(k)}\)（\(\sum_iw^{(k)}_i=0\)）使每个支撑点 \(e_{iii}\) 的权 \(w^{(1)}_i+w^{(2)}_i+w^{(3)}_i>0\)；对 \(i\) 求和得 \(0>0\)，矛盾。(ii) 于是有 \(\bar{\mathbb F}_p\) 上的齐次不变式在 \(\langle n\rangle\) 处非零；对 Galois 共轭取积得 \(\mathbb F_p\) 上的不变式 \(f\)（\(\langle n\rangle\) 是 \(\mathbb F_p\)-有理点，值仍非零）。(iii) Seshadri 的几何约化性（*Adv. Math.* 26 (1977)，经典）：\(f\) 的某个 \(p^r\) 次幂是一个整系数不变式 \(F\) 的约化。于是 \(F(\langle n\rangle)\equiv f(\langle n\rangle)^{p^r}\not\equiv0\pmod p\)。∎

这三步都用到本项目未复核的经典定理，故定理 6.6 归入「依赖经典定理」一栏（§8）。可以用一个显式的 4×4×4 不变式（并核对其在 \(\langle4\rangle\) 处的值）取代命题 6.7，使定理 6.6 对具体的 \(p\) 变成无条件结论；本周没有做。

### 6.4 回答与限度

**回答.**
- **直和（混合基变换的统一下界）：能，且无条件。** 起作用的不是某个具体的半不变式，而是 \(\kappa^\infty\)，即证书族在一切 \(\mathcal O_K\) 上给出的最优值。定理 6.2 对一切混合 \(g\) 给出 \(m(gZ)\le\frac12(\kappa^\infty(T)+\kappa^\infty(U))\)；当 \(\kappa^\infty=\kappa_p\)（例如 \(\kappa_p=\nu_p\)）时，O2 在一阶上成立（推论 6.3）。
- **张量积（可控行为）：2×2×2 块上能，但条件于经典定理。** 在 \(\langle4\rangle\) 处取 \(p\)-进单位值的 \(\mathrm{SL}_4^3\) 整不变式族，在 \(\otimes\)、\(\oplus\) 下都精确分解为 \(\mathrm{Det}\) 的乘积（引理 6.4）。由此 \(p\) 奇、两块模 \(p\) 秩 \(\ge2\) 时，K2 等号在一阶上成立（定理 6.6）。族非空依赖 Kempf、Seshadri（命题 6.7）。

**限度.**
1. 只在一阶上。O2、O4 作为对一切 \(\lambda\) 的命题仍开放：一阶下界关于 \(\mu\) 是线性的，而 \(\operatorname{soft}_s\) 是「对数—平均—指数」，不小于平均值，二者只在一阶上吻合；定理 6.2 的三角化只控制最小赋值，不控制 \(F_\lambda\)。
2. \(p=2\) 时 \(\kappa_2<\nu_2\) 可以发生（命题 4.1），证书钉不住；\(\kappa^\infty(T_2)\) 未定，\(\kappa_2(T_2\oplus T_2)\in[1/4,\ \frac12(\kappa^\infty(T_2)+\kappa^\infty(T_2))]\subseteq[1/4,3/4]\)。
3. 维数不成比例的直和：定理 6.2 的论证需要同格式（\(\min\le\) 平均值时两块的权重须在各条腿上相同）；第三周 §5 第 3 条说明此时一切整系数半不变式为零。本路线不适用。
4. 一般格式的张量积：\(F(T\otimes U)\) 是一对张量的不变式，但不一定是固定不变式的单项式；2×2×2 之所以干净，是因为 \(\mathrm{SL}_2^3\) 的不变式环由一个元素生成。
5. 模 \(p\) 秩为 1 的块需要猜想 5.3。

---

## 7. 与第三周的衔接

| 第三周项 | 第四周状态 |
|---|---|
| \(\kappa_2(T_2)\in[1/4,3/4]\) | \(=1/4\)（命题 4.1） |
| \(\kappa_p\) 是否等于 \(v_p(f)/d\) | 一般否（\(p=2\)）；\(p\) 奇、2×2×2、模 \(p\) 秩 \(\ge2\) 时是（定理 5.1） |
| O2：4×4×4 半不变式「原则上可用，本周没有做」 | 一阶 O2 改由三角化无条件证明（定理 6.2、推论 6.3）；4×4×4 不变式在 \(T\oplus U\)、\(T\otimes U\) 上的值由引理 6.4 给出，存在性依赖命题 6.7 |
| N5 | 部分核查：`Week04/Literature.md` |
| K5 | ATG 对接检验：`Week04/Literature.md` §3 |

---

## 8. 独立证明与依赖经典定理的结论

| 本项目独立证明（L0，手写，待审核） | 依赖经典定理、本项目未复核（**不计入独立成果**） |
|---|---|
| 定理 1.2、命题 1.3（用 Cayley 不变式环，经典事实，不是定理级依赖） | 命题 6.7：(U\(_p\)) 对一切 \(p\)（Hilbert–Mumford、Kempf 1978、Seshadri 1977） |
| 命题 2.1、推论 2.2（LP 对偶、Cartan 分解为教科书事实） | 定理 6.6（K2 一阶）：经由命题 6.7 |
| 引理 3.1（有限精确计算 + 面论证） | Burnol–Maculan 在 \(\mathbb C_p\) 上的等式（只作背景，未使用） |
| 命题 4.1（有限穷举） | |
| 定理 5.1、推论 5.2、5.4 | |
| 命题 6.1；定理 6.2、推论 6.3（O2 一阶；三角化技术取自 Derksen，见 `Week04/Literature.md` §1.3，本项目改写到 \(\mathcal O_K\) 与 \(\kappa\) 上并给出完整证明） | |
| 引理 6.4、推论 6.5（以 (U\(_p\)) 为假设） | |

**开放**：猜想 5.3（模 \(p\) 秩 1）；O1、O3；O2、O4 的全 \(\lambda\) 形式；\(p=2\) 的一般情形（含 \(\kappa^\infty(T_2)\)）；显式 4×4×4 不变式。

## 9. 脚本记录

`python3 scripts/week4_check.py`（本机 Python 3.8.2，约 160 秒）。EXACT 段 20448 条断言，0 失败；REPORT 段只报告。

| 部分 | 内容 | 类型 |
|---|---|---|
| (V) | 顶点引理：全部 255 个支撑；\(m_p=\operatorname{trop}_p/4\)（900 例） | 精确 |
| (L) | \(m(X\otimes Y)=m(X)+m(Y)\)、分块直和取平均（40 对，界取到且低 \(10^{-3}\) 不可行） | 精确 |
| (O) | 定理 6.4 的四例：单位基处紧；120 个混合 \(g\) 上不超过界 | 精确 |
| (K) | \(\kappa_2(T_2)=1/4\)：\(\mathrm{GL}_2(\mathbb Z/4)^3\) 全部 884736 个三元组 | 精确（穷举） |
| (S) | 结构张量 \(\mathrm{Det}=a^2+4b\)；\(T_p\) 的重标号 | 精确 |
| (C) | 定理 5.1 的构造：\(p=3,5,7\)，2659 例；第四周 \(p=5\) 例 | 精确 |
| (R) | 模 \(p\) 秩 1 的爬山搜索 | 只报告 |

脚本是检验，不是证明。

**RH 仍未由 ANTP-RH 或 ATG-PM 项目证明。**
