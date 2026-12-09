```{index} 耦合簇与组态相互作用理论（MDCI）, 耦合簇, 组态相互作用, MDCI
```

(sec:modelchemistries.mdci)=
# 耦合簇与组态相互作用理论（MDCI）

除[二阶 Møller-Plesset 理论（MP2）](sec:modelchemistries.mp2)外，ORCA 还提供多种计算单点能的单参考电子相关方法。对于闭壳层体系，参考行列式限于 RHF 或 RKS；对于开壳层体系，则采用 UHF 或 UKS 行列式，也支持准限制性轨道（QRO）{cite}`neese2006am`。这些方法的计算开销都较高，但当参考行列式适合作为多体波函数展开的起点时，可以获得准确的结果。这些方法均在本节主要介绍的 `orca_mdci` 模块中实现。MDCI 是“矩阵驱动的组态相互作用”（matrix driven configuration interaction）的缩写。这一技术性名称强调的是：要高效实现 CCSD、QCISD 等方法，需要将其写成矩阵运算的形式，因为几乎所有计算机都能以接近峰值的性能执行这类运算。

近年来，ORCA 还通过[自动代码生成，在 `orca_autoci` 模块中实现了多种高阶单参考电子相关方法及相应的性质计算](sec:modelchemistries.autoci)。该模块遵循类似的设计原则。{cite}`krupicka2017ORCA_AGE,lechner2024code` 下面先简要介绍 ORCA 所实现方法的理论基础。


(sec:modelchemistries.mdci.theory)=
## 理论
```{index} 组态相互作用方法的层级
```

从完整的 CI 激发层级出发，波函数展开为

$$\left| \Psi \right\rangle=\left| 0 \right\rangle+\left| S \right\rangle+\left|D
\right\rangle+\left| T \right\rangle+\left| Q \right\rangle+...
$$ (eqn:116)

其中，$\left| 0 \right\rangle$ 为单行列式参考态，S、D、T、Q、… 分别表示在自旋轨道层面相对于该行列式的单、双、三、四及更高阶激发。按惯例，$i,j,k,l$ 表示 $\left| 0 \right\rangle$ 中的占据轨道，$a,b,c,d$ 表示未占据分子轨道，$p,q,r,s$ 表示一般分子轨道。二次量子化激发算符 $a_{i}^{a} =a_{a}^{\dagger} a_{i}$ 作用于 $\left| 0 \right\rangle$，得到激发行列式 $\left| \Phi_i^a \right\rangle$，它在 $\left| \Psi \right\rangle$ 中的展开系数为 $C_{a}^{i}$。变分方程为

$$\left\langle { \Phi_{i}^{a} \left|{ H-E_{0} } \right|0+S+D} \right\rangle=E_{\text{C} } C_{a}^{i} -\left\langle { \Phi_{i}^{a} \left|{ H-E_{0} } \right|T}
\right\rangle$$ (eqn:117)

$$\left\langle { \Phi_{ij}^{ab} \left|{ H-E_{0} } \right|0+S+D} \right\rangle=E_{\text{C} } C_{ab}^{ij} -\left\langle { \Phi_{ij}^{ab} \left|{ H-E_{0} }
\right|T+Q} \right\rangle$$ (eqn:118)

::: center
*其余方程将三激发与单激发至五激发等组态耦合，依此类推。*
:::

总能量为参考能量 $E_{0} =\left\langle {0\left| H \right|0} \right\rangle$ 与下式所给相关能之和：

$$E_{\text{C} } =\left\langle { 0\left| H \right|S+D} \right\rangle$$ (eqn:119)

要用上式求相关能，必须知道精确的单激发和双激发振幅。若将级数截断至单、双激发，可以忽略方程右端含高阶激发的项（得到 CISD），也可以近似处理它们的影响，但这样便失去了 CI 方法的变分性质（如 CCSD、QCISD 和 CEPA 方法）。将单体和双体激发算符分别定义为 $\hat{{C} }_{1} =\sum\nolimits_{ia}
{C_{a}^{i} a_{i}^{a} }$ 和 $\hat{{C} }_{2} =\frac{1}{4}\sum\nolimits_{ijab}
{C_{ab}^{ij} a_{ij}^{ab} }$ 后，可用非连通项近似三激发和四激发：

$$\left| T \right\rangle=\hat{{C} }_{1} \hat{{C} }_{2} \left|0 \right\rangle$$ (eqn:120)

$$\left|Q \right\rangle=\frac{1}{2}\hat{{C} }_{2}^{2} \left|0 \right\rangle$$ (eqn:121)

众所周知，CCSD 方程还包含许多由 $\hat{{C} }_{1}$ 算符各次幂产生的非连通贡献。（按耦合簇理论的惯例，通常用 $t_{a}^{i} ,t_{ab}^{ij}$ 等表示簇振幅，用 $\hat{{T} }_{n}$ 表示 $n$ 体簇算符；这里采用 CI 的表述。）要由式 {eq}`eqn:117`–{eq}`eqn:121` 导出 CEPA 型方程，最直观的做法是用复合指标重新标记单、双激发：用 $P$ 表示内部指标（$i$）或（*ij*），用 $x$ 表示（$a$）或（*ab*）。所用近似如下：

$$\hspace{-2cm}
\frac{1}{2}\left\langle { \Phi_{P}^{x} \left|{ \left({ H-E_{0} }
\right)\hat{{C} }_{2}^{2} } \right|0} \right\rangle=\frac{1}{2}\sum\limits_{QRyz} { C_{y}^{Q} C_{z}^{R} \left\langle { \Phi
_{P}^{x} \left|{ H-E_{0} } \right|\Phi_{QR}^{yz} } \right\rangle}
$$ (eqn:122)

$$\hspace{0.5cm}
\approx C_{x}^{P} \sum\limits_{Qy} { C_{y}^{Q} \left\langle { \Phi_{P}^{x} \left| H
\right|\Phi_{PQ}^{xy} } \right\rangle}
$$ (eqn:123)

$$\hspace{5.2cm}
=C_{x}^{P} \sum\limits_{Qy} { C_{y}^{Q} \left\langle { 0\left| H \right|\Phi_{Q}^{y} }
\right\rangle} -C_{x}^{P} \sum\limits_{Qy\cup Px} { C_{y}^{Q} \left\langle {0\left| H \right|\Phi_{Q}^{y} } \right\rangle}
$$ (eqn:124)

$$\approx C_{x}^{P} \left({ E_{\text{C} } -\sum\limits_{Q\cup P} { \varepsilon_{Q} } }
\right)$$ (eqn:125)

第二行的近似是仅保留 *Qy* 或 *Rz* 等于 *Px* 的项（这会破坏酉不变性）；第四行的近似是只考虑内部指标中“违反排斥原理”（EPV）的项。符号 $Qy\cup Px$ 表示 *Qy* 与 *Px* 有交集，即两者含有共同的轨道指标；$\varepsilon_{Q}$ 为对相关能。必须从相关能中减去 EPV 项，因为相应双激发不可能发生：参考行列式中相应占据轨道上的电子已经被激发出去，或相应空轨道已经接收了激发电子。将式 {eq}`eqn:125` 代入式 {eq}`eqn:118` 后，$C_{x}^{P} E_{C}$ 抵消，实际取而代之的是“部分相关能”$\sum\nolimits_{Q\cup P} { \varepsilon_{Q} }$。

这样所得方程具有对角元发生位移的（“缀饰的”）CISD 方程形式，即 $\left\langle { \Phi_{P}^{x} \left|{ H-E_{0}
+\Delta } \right|0+S+D} \right\rangle=0$。若不采用上述第二项近似，则得到 Malrieu 的 (SC)$^{2}$-CISD 方法。{cite}`parr1994density,ridley1973theor,bacon1979theor,zerner1980am,anderson1986inorg` 否则得到 CEPA/3，其位移为

$$-\Delta_{ab}^{ij} =\sum\limits_k { (\varepsilon_{ik} +\varepsilon_{jk} ) }
-\varepsilon_{ij}
$$ (eqn:126)

令 $-\Delta_{ab}^{ij} =\varepsilon_{ij}$ 即得到 CEPA/2，而 CEPA/1 取 CEPA/2 与 CEPA/3 位移的平均值。正如 Ahlrichs {cite}`ahlrichs1979comp` 所指出的，关于单激发应采用何种位移，文献中似乎尚无共识。直接沿用上述做法，可得

$$\left\langle { \Phi_{i}^{a} \left|{ \left({ H-E_{0} }
\right)\hat{{C} }_{1} \hat{{C} }_{2} } \right|0} \right\rangle\approx
C_{a}^{i} \left({ E_{\text{C} } -2\sum\limits_k { \varepsilon_{ik} } } \right)$$ (eqn:127)

这给出了非连通三激发对单激发的相应影响。这里假设 $\hat{{C} }_{1}$ 中只有单激发 $\left|\Phi_i^a \right\rangle$ 对该位移有贡献。若 $\left| 0 \right\rangle$ 为 HF 行列式，在相同的 CEPA 近似下，根据 Brillouin 定理，非连通三激发在双激发投影中的贡献为零。假设所有对相关能均相等（但 $\varepsilon_{ii} =0)$，即可导出平均化的 CEPA 模型。正如 Gdanitz {cite}`gdanitz2001int` 此前所讨论的，CEPA/1 的平均位移为 $\frac{2}{n}E_{\text{C} }$，CEPA/3 的平均位移为 $E_{\text{C} } \frac{4n-6}{n\left({ n-1} \right)}$，其中 $n$ 是参与相关计算的电子数。两者恰好分别是平均耦合电子对泛函（ACPF {cite}`gdanitz1988chem`）和平均二次耦合簇（AQCC {cite}`szalay1993chem`）方法所用的位移。然而，对式 {eq}`eqn:127` 的单激发位移取平均得到 $\frac{4}{n}E_{\text{C} }$，这也是在 $n$ 很大时展开 AQCC 位移所得的首项。鉴于 ACPF 在某些情况下不稳定，Gdanitz 提议对单激发采用 AQCC 位移，对双激发保留原有 ACPF 位移，并将这一新方法称为 ACPF/2 {cite}`gdanitz1988chem`。根据上述论证，我们认为直接取 $\frac{4}{n}E_{\text{C} }$ 作为单激发位移，与 ACPF 的思路最为一致。我们将其称为 NACPF。

容易证明，对下列修正的相关能泛函作变分即可得到这些平均化模型：

$$E_{\text{C} } =\frac{\left\langle { 0+S+D\left|{ H-E_{0} } \right|0+S+D}
\right\rangle}{1+g_{s} \left\langle { S\vert S} \right\rangle+g_{D}
\left\langle { D\vert D} \right\rangle}
$$ (eqn:128)

其中 g$_{S}$ 和 g$_{D}$ 是统计因子，按具体方法取 $\frac{4}{n}$、$\frac{2}{n}$ 或 $\frac{4n-6}{n\left({ n-1} \right)}$。因此，与 CEPA 模型不同，这些平均化模型满足驻值原理，并具有酉不变性。但从局域化内部轨道的角度看，假设各对相关能相等显然仅在很有限的范围内有效，理应更细致地处理各个电子对。Ahlrichs 及其合作者提出了 CPF 方法 {cite}`ahlrichs1985chem`，巧妙地在保持驻值原理的同时，实现了与 CEPA 方法十分接近的电子对处理方式。在该方法中，相关能泛函写为

$$E_{\text{C} } =2\sum\limits_{Px} { \frac{\left\langle { \Phi_{p}^{x} \left| H
\right|0} \right\rangle}{N_{P} } } +\sum\limits_{PQxy} { \frac{\left\langle {\Phi_{p}^{x} \left|{ H-E_{0} } \right|\Phi_{Q}^{y} } \right\rangle}{\sqrt{ N_{P} N_{Q} } } }
$$ (eqn:129)

其中

$$N_{P} =1+\sum\limits_Q { T_{PQ} \sum\limits_y { (C_{y}^{Q} )^{2} } }
$$ (eqn:130)

对于电子对 $P=$（*ij*）和 $Q=(kl)$，拓扑矩阵取为 {cite}`kendall1997theor`

$$T_{PQ} =\frac{\delta_{ik} +\delta_{il} }{2n_{i} }+\frac{\delta_{jk}
+\delta_{jl} }{2n_{j} }
$$ (eqn:131)

其中 $n_{i}$ 是参考行列式中轨道 $i$ 上的电子数。形式上，将始于轨道 $i$ 的单激发对应于 $P=(ii)$。在自旋轨道层面，$n_{i} =1$；对于闭壳层空间轨道，$n_{i} =2$。将同一拓扑矩阵代入 $\Delta_{P} =\sum\nolimits_Q { T_{PQ}
\varepsilon_{Q} }$，即可恢复式 {eq}`eqn:127` 中双激发的 CEPA/1 位移。适当调整 $T_{PQ}$ 矩阵即可得到与其他 CEPA 模型相对应的 CPF 方法。我们的程序已实现这些方法，下文仿照 CEPA 模型将其称为 CPF/1、CPF/2 和 CPF/3（CPF/1 $\equiv$ CPF）。正如 Ahlrichs 及其合作者所讨论的，对 CPF 泛函作变分可得到与 CEPA 方程十分相似的方程，因此可以沿用同一思路，只需对 CISD 程序稍加修改即可实现。Ahlrichs 等人指出，CEPA/1 与 CPF/1 给出的能量应十分接近。我们已独立验证，在大多数情形下，两种方法预测的总能量相差不到 0.1 mEh。

VCEPA 是 CPF 的另一种选择，同样基于能量泛函的变分优化 {cite}`kollmar2010mol`。对 VCEPA 泛函应用变分原理，所得方程比 CPF 方程更接近 CEPA 方程，因此所得能量实际上与相应的 CEPA 值几乎无法区分。仿照 CEPA 和 CPF，各变体分别称为 VCEPA/1、VCEPA/2 和 VCEPA/3。程序还提供严格满足大小广延性的能量泛函 SEOI，它在占据轨道子空间和虚轨道子空间各自内部的酉变换下保持不变 {cite}`kollmar2011chem2`（尚未实现开壳层版本）。

单激发同样是一个需要仔细处理的问题。单激发对相关能的贡献比例不大，但单激发系数过大会造成不稳定，并使结果变差。此外，线性响应性质高度依赖单激发的有效能量，因此均衡处理单激发十分重要。CEPA 和 CPF 方法实际上将单、双激发的对角能量下移，因此当某个激发的有效能量接近甚至低于参考能量时，就可能出现不稳定性。在 CPF 方法中，这表现为分母 $N_{P}$ 过小。基于 CPF 分母过小这一判断，Chong 和 Langhoff 提出了 MCPF 方法，其中采用的平均方式比 ($N_{P}N_{Q})^{1/2}$ 稍复杂一些 {cite}`chong1986chem`。[^1]不过，这项修改完全基于数值考量，缺少物理或数学上的论证。根据式 {eq}`eqn:127` 和 NACPF 的表现，我们认为对单激发应采用 Ahlrichs 等人提出的 $T_{PQ}$ 的两倍。在这一仅作轻微修改的方法中，拓扑矩阵 $T_{PQ}$ 按如下方式调整，我们称之为 NCPF/1：

$$T_{ij,kl} =\frac{\delta_{ik} +\delta_{il} }{2n_{i} }+\frac{\delta_{jk}
+\delta_{jl} }{2n_{j} }
$$ (eqn:132a)

$$T_{ij,k} =0
$$ (eqn:132b)

$$T_{i,kl} =2\frac{\delta_{ik} +\delta_{il} }{n_{i} }
$$ (eqn:132c)

$$T_{i,k} =0
$$ (eqn:132d)

（注意，这样选取时 $T_{PQ} \ne T_{QP}$。）因此，根据对 CEPA 近似的分析，将单激发对双激发的影响置零，同时也将单激发对单激发的影响置零。这样处理是合理的，因为两个单激发的乘积是双激发，已经包含在单、双激发（SD）空间中，因此这些乘积均不可能属于外部空间。关于单激发的这一推理也可直接推广至各 CEPA 变体以及 NCPF/2 和 NCPF/3。

在耦合电子对方法中，用适应电子相关的轨道代替 Hartree-Fock 轨道，从而消去单激发，即可避免上述因引入单激发而产生的歧义。有两种选择：（a）Brueckner 轨道；（b）通过对轨道变分优化电子能量而得到的优化轨道。两种方案都曾用于仅含双激发的耦合簇方法（CCD）{cite}`scuseria1987chem,handy1989chem`，后来又推广到耦合电子对方法 {cite}`kollmar2010theor`。对于 CCD，轨道优化需求解所谓的 $\Lambda$ 方程（或称 Z 矢量方程）{cite}`salter1989chem`。不过，也有开销更低的方案，即用一个简单的解析公式近似 Z 矢量 {cite}`kollmar2011chem1`。

Huntington 和 Nooijen 提出的参数化耦合簇方法（pCCSD）{cite}`huntington2010chem` 也是一个颇具吸引力的选择。它兼具耦合电子对类方法的精度（至少对能量和能量差而言，通常优于 CCSD）与耦合簇方法较高的稳定性。全面的数值测试 {cite}`huntingtonsubmitted` 表明，尤其是 pCCSD(-1,1,1)（即 pCCSD/1a）和 pCCSD(-1.5,1,1)（即 pCCSD/2a），在高精度计算热化学中很有潜力。在输入首行加入简单关键词 `pCCSD/1a` 或 `pCCSD/2a` 即可使用这些方法。如 {ref}`sec:modelchemistries.mdci.localcorrelation` 所述，对于 RHF 和 UHF 参考态，也可用简单关键词 `DLPNO-pCCSD/1a` 调用 pCCSD/1a 的 DLPNO 变体。

(sec:modelchemistries.mdci.closedshell)=
### 闭壳层方程

从自旋轨道转到闭壳层行列式的空间轨道，即可得到这里实际采用的工作方程。Saebo、Meyer 和 Pulay 运用生成态形式，为 CISD 问题推导出一组计算效率很高的方程 {cite}`pulay1984chem`。Werner 及其合作者讨论了 CCSD 和 QCISD 情形下类似的一组矩阵方程 {cite}`hampel1992chem`，MOLPRO 中的实现以效率尤高著称。Scuseria 等人发表了 CISD 和 CCSD 方法等价的显式方程 {cite}`scuseria1988chem`。[^2]对于残差“矢量”$\mathbf{\sigma}$，双激发方程为（$i\leqslant j$，$a,b$ 取所有值）：

$$\begin{array}{l}
 \sigma_{ab}^{ij} =K_{ab}^{ij} +K\left({ \mathrm{\mathbf{C} }^{ij} } \right)_{ab}
+\left\{{ \mathrm{\mathbf{F} }^{V}\mathrm{\mathbf{C} }^{ij}+\mathrm{\mathbf{C} }^{ij}\mathrm{\mathbf{F} }^{V} }
\right\}_{ab} -\sum\limits_k { \left\{{ F_{jk} C_{ab}^{ik} +F_{ik}
C_{ab}^{kj} } \right\}} +\sum\limits_{kl} { K_{kl}^{ij} C_{ab}^{kl} } \\
\hspace{1cm}
+\sum\limits_k { \left\{{ \left({ 2\mathrm{\mathbf{C} }^{ik}
-\mathrm{\mathbf{C} }^{ik+} } \right)\left({ \mathrm{\mathbf{K} }^{kj}
-\frac{1}{2}\mathrm{\mathbf{J} }^{kj} } \right)+\left({ \mathrm{\mathbf{K} }^{ik}
-\frac{1}{2}\mathrm{\mathbf{J} }^{ik} } \right)\left({ 2\mathrm{\mathbf{C} }^{kj}
-\mathrm{\mathbf{C} }^{kj+} } \right)} \right\}_{ab} } \\
\hspace{2cm}
-\sum\limits_k { \left\{{\frac{1}{2}\mathrm{\mathbf{C} }^{ik+}\mathrm{\mathbf{J} }^{jk+}
+\frac{1}{2}\mathrm{\mathbf{J} }^{ik}\mathrm{\mathbf{C} }^{kj+}
+\mathrm{\mathbf{J} }^{jk}\mathrm{\mathbf{C} }^{ik}
+\mathrm{\mathbf{C} }^{kj}\mathrm{\mathbf{J} }^{ik+} } \right\}_{ab} } \\
\hspace{3cm}
 +C_{a}^{i}F_{b}^{j} +C_{b}^{j} F_{a}^{i} -\sum\limits_k { \left\{{ K_{ka}^{ji}
C_{b}^{k} +K_{kb}^{ij} C_{a}^{k} } \right\}} +\left\{{ \mathrm{\mathbf{K} }^{ia}\mathrm{\mathbf{C} }^{j}+\mathrm{\mathbf{K} }^{ja}\mathrm{\mathbf{C} }^{i} } \right\}_{b} \\
\hspace{4cm}
-\Delta ^{ij}C_{ab}^{ij}
\end{array}$$ (eqn:133)

单激发方程为：

$$\begin{array}{l}
 \sigma_{a}^{i} =F_{a}^{i} +\left\{{ \mathrm{\mathbf{F} }^{V}\mathrm{\mathbf{C} }^{i} }\right\}_{a} -\sum\limits_j { F_{ij} C_{a}^{j} } -\sum\limits_{jkb} { \left({ 2K_{jb}^{ik} -J_{jb}^{ik} } \right)C_{ba}^{kj} } \\
 \hspace{1cm}
+\sum\limits_j { \left\{{ \left({ 2\mathrm{\mathbf{K} }^{ij}
-\mathrm{\mathbf{J} }^{ij} } \right)\mathrm{\mathbf{C} }^{j}+\mathrm{\mathbf{F} }^{j}
\left({ 2\mathrm{\mathbf{C} }^{ij+}-\mathrm{\mathbf{C} }^{ij} } \right)+\left\langle {\left({ 2\mathrm{\mathbf{K} }^{ia}-\mathrm{\mathbf{K} }^{ia+} } \right)\mathrm{\mathbf{C} }^{ij+} } \right\rangle} \right\}_{a} } \\
\hspace{2cm}
-\Delta^{i}C_{a}^{i}
 \end{array}
$$ (eqn:134)

其中采用如下定义：

$$K\left({ \mathrm{\mathbf{C} }^{ij} } \right)_{ab} =\sum\limits_{cd} { \left({ ac\vert
bd} \right)C_{cd}^{ij} }
$$ (eqn:135)

$$K_{rs}^{pq} =\left({ pr\vert qs} \right)$$ (eqn:136)

$$J_{rs}^{pq} =\left({ pq\vert rs} \right)$$ (eqn:137)

$$\left\langle\mathrm{\mathbf{AB} } \right\rangle=\sum\limits_{pq} { A_{pq} B_{qp} }
$$ (eqn:138)

双电子积分采用 (11|12) 记号，**F** 是闭壳层 Fock 算符，**F** $^{V}$ 为其虚轨道子块。这里不假设 Brillouin 定理成立。在适当之处，已将振幅 $C_{a}^{i} ,\,C_{ab}^{ij}$ 分别汇集为矢量 $\mathrm{\mathbf{C} }^{i}$ 和矩阵 $\mathrm{\mathbf{C} }^{ij}$。位移 $\Delta^{i}$ 和 $\Delta^{ij}$ 取决于所用方法。ORCA 实现的各方法所采用的定义见 {numref}`tab:modelchemistries.mdci.closedshell.shift`。


(tab:modelchemistries.mdci.closedshell.shift)=
:::{list-table} 本章所述各类单、双激发方法采用的对角位移。$\varepsilon_i$ 和 $\varepsilon_{ij}$ 分别表示单激发和双激发带来的相关能增量。CPF 类方法的部分分母 $N_i$ 和 $N_{ij}$ 由式 {eq}`eqn:130` 定义。
:header-rows: 1
:stub-columns: 1

* - 方法
  - 双激发位移
  - 单激发位移

* - CISD
  - $E_{\text{C} }$
  - $E_{\mathbf{C} }$ 
* - CEPA/0
  - 0
  - 0
* - CEPA/1
  - $\frac{1}{2}(\varepsilon_{i} +\varepsilon_{j} )+\frac{1}{4}\sum\limits_k { (\varepsilon_{ik} +\varepsilon_{jk} ) }$
  - $\frac{1}{2}\varepsilon_{ii} +\frac{1}{2}\sum\limits_k { \varepsilon_{ik} }$
* - CEPA/2
  - $\delta_{ij} \varepsilon_{i} +\varepsilon_{ij}$
  - $\varepsilon_{i} +\varepsilon_{ii}$ 
* - CEPA/3
  - $(\varepsilon_{i} +\varepsilon_{j} )-\delta_{ij} \varepsilon_{i} -\varepsilon_{ij} +\frac{1}{2}\sum\limits_k { (\varepsilon_{ik} +\varepsilon_{jk} ) }$
  - $\varepsilon_{i} +\sum\limits_k { \varepsilon_{ik} }$ 
* - NCEPA/1
  - $\frac{1}{4}\sum\limits_k { (\varepsilon_{ik} +\varepsilon_{jk} ) }$
  - $\varepsilon_{ii} +\sum\limits_k { \varepsilon_{ik} }$ 
* - NCEPA/2
  - $\varepsilon_{ij}$
  - $2\varepsilon_{ii}$ 
* - NCEPA/3
  - $-\varepsilon_{ij} +\frac{1}{2}\sum\limits_k { (\varepsilon_{ik} +\varepsilon_{jk} ) }$
  - $2\sum\limits_k { \varepsilon_{ik} }$ 
* - CPF/1
  - $N_{ij} \left\{{ \frac{1}{2}(\frac{\varepsilon_{i} }{N_{i} }+\frac{\varepsilon_{j} }{N_{j} })+\frac{1}{4}\sum\limits_k { (\frac{\varepsilon_{ik} }{N_{ik} }+\frac{\varepsilon_{jk} }{N_{jk} }) } } \right\}$
  - $N_{i} \left\{{ \frac{1}{2}\frac{\varepsilon_{ii} }{N_{ii} }+\frac{1}{2}\sum\limits_k { \frac{\varepsilon_{ik} }{N_{ik} } } } \right\}$
* - CPF/2
  - $N_{ij} \left\{{ \delta_{ij} \frac{\varepsilon_{i} }{N_{i} }+\frac{\varepsilon_{ij} }{N_{ij} } } \right\}$
  - $N_{i} \left\{{ \frac{\varepsilon_{i} }{N_{i} }+\frac{\varepsilon_{ii} }{N_{ii} } } \right\}$
* - CPF/3
  - $N_{ij} \left\{{ \frac{\varepsilon_{i} }{N_{i} }\left({ 1-\delta_{ij} } \right)+\frac{\varepsilon_{j} }{N_{j} }-\frac{\varepsilon_{ij} }{N_{ij} }+\frac{1}{2}\sum\limits_k { (\frac{\varepsilon_{ik} }{N_{ik} }+\frac{\varepsilon_{jk} }{N_{jk} }) } } \right\}$
  - $N_{i} \left\{{ \frac{\varepsilon_{i} }{N_{i} }+\sum\limits_k { \frac{\varepsilon_{ik} }{N_{ik} } } } \right\}$

* - NCPF/1
  - $\frac{1}{4}N_{ij} \sum\limits_k { (\frac{\varepsilon_{ik} }{N_{ik} }+\frac{\varepsilon_{jk} }{N_{jk} }) }$
  - $N_{i} \left\{{ \frac{\varepsilon_{ii} }{N_{ii} }+\sum\limits_k { \frac{\varepsilon_{ik} }{N_{ik} } } } \right\}$

* - NCPF/2
  - $N_{ij} \frac{\varepsilon_{ij} }{N_{ij} }$
  - $2N_{i} \frac{\varepsilon_{ii} }{N_{ii} }$ 
* - NCPF/3
  - $N_{ij} \left\{{ -\frac{\varepsilon_{ij} }{N_{ij} }+\frac{1}{2}\sum\limits_k { (\frac{\varepsilon_{ik} }{N_{ik} }+\frac{\varepsilon_{jk} }{N_{jk} }) } } \right\}$
  - $2N_{i} \sum\limits_k { \frac{\varepsilon_{ik} }{N_{ik} } }$ 
* - ACPF
  - $\frac{2}{n}E_{\text{C} }$
  - $\frac{2}{n}E_{\text{C} }$ 
* - ACPF/2
  - $\frac{2}{n}E_{\text{C} }$
  - $\left[{ 1-\frac{(n-3)(n-2) }{n(n-1) }} \right]E_{\text{C} }$ 
* - NACPF
  - $\frac{2}{n}E_{\text{C} }$
  - $\frac{4}{n}E_{\text{C} }$ 
* - AQCC
  - $\left[{ 1-\frac{(n-3)(n-2) }{n(n-1) }} \right]E_{\text{C} }$
  - $\left[{ 1-\frac{(n-3)(n-2) }{n(n-1) }} \right]E_{\text{C} }$ 
:::

QCISD 方法需要稍作修改。我们发现，最方便的理解方式是将非线性项的作用视为对式 {eq}`eqn:133` 和式 {eq}`eqn:134` 中积分的“缀饰”。这一观点接近 Heully 和 Malrieu 最近的论述，甚至可能为计算激发态和纳入连通三激发开辟新的途径 {cite}`heully2006mol`。缀饰后的积分为

$$\bar{{F} }_{ik} =F_{ik} +\sum\limits_l { \left\langle { \mathrm{\mathbf{C} }^{il}\left({ 2\mathrm{\mathbf{K} }^{kl}-\mathrm{\mathbf{K} }^{kl+} } \right)}\right\rangle}
$$ (eqn:139)

$$\bar{{F} }_{ab} =F_{ab} -\sum\limits_{kl} { \left\{{ \mathrm{\mathbf{C} }^{kl}\left({2\mathrm{\mathbf{K} }^{kl}-\mathrm{\mathbf{K} }^{kl+} } \right)} \right\}_{ab} }
$$ (eqn:140)

$$\bar{{F} }_{kc} =F_{kc} +\sum\limits_l { \left({ 2\mathrm{\mathbf{K} }^{kl}-\mathrm{\mathbf{K} }^{kl+} } \right)\mathrm{\mathbf{C} }^{l} }
$$ (eqn:141)

$$\bar{{K} }_{kl}^{ij} =K_{kl}^{ij} +\left\langle { \mathrm{\mathbf{K} }^{kl}\mathrm{\mathbf{T} }^{kl+} } \right\rangle$$ (eqn:142)

$$\bar{{K} }_{ab}^{ij} =K_{ab}^{ij} +\sum\limits_k { \left\{{ \mathrm{\mathbf{C} }^{ik}\left({ \mathrm{\mathbf{K} }^{kj}-\frac{1}{2}\mathrm{\mathbf{K} }^{jk} }
\right)+\mathrm{\mathbf{C} }^{ki}\mathrm{\mathbf{K} }^{kj} } \right\}_{ab} }
$$ (eqn:143)

$$\bar{{J} }_{ab}^{ij} =J_{ab}^{ij} +\sum\limits_k { \left\{{ \mathrm{\mathbf{C} }^{ki}\mathrm{\mathbf{K} }^{jk} } \right\}_{ab} }
$$ (eqn:144)

CCSD 方法也可写成类似形式，但需要额外的 15 项，此处不再列出。这些项可直接查阅我们关于 LPNO-CCSD 方法的论文 {cite}`neese2009chem`。

从自旋轨道转为空间轨道时，位移的定义有一个较为微妙的问题。例如，在生成态形式中，CEPA/2 位移变为

$$-\left\langle { \tilde{{\Phi } }_{ij}^{ab} \vert \Delta^{ij} \vert \Psi }
\right\rangle=C_{ab}^{ij} \left({ \frac{1}{3}\varepsilon_{ij}^{\alpha
\alpha } +\frac{2}{3}\varepsilon_{ij}^{\alpha \beta } }
\right)+C_{ba}^{ij} \left({ -\frac{1}{3}\varepsilon_{ij}^{\alpha \alpha }
+\frac{1}{3}\varepsilon_{ij}^{\alpha \beta } } \right)$$ (eqn:145)

其中 $\tilde{{\Phi } }_{ij}^{ab}$ 为逆变组态态函数，见 Pulay 等人 {cite}`salter1989chem`。平行自旋电子对和反平行自旋电子对的能量分别为

$$\varepsilon_{ij}^{\alpha \alpha } =\frac{1}{2}\sum\limits_{ab} { \left[{K_{ab}^{ij} -K_{ba}^{ij} } \right]\left({ C_{ab}^{ij} -C_{ba}^{ij} }
\right)}
$$ (eqn:146)

$$\varepsilon_{ij}^{\alpha \beta } =\frac{1}{2}\sum\limits_{ab} { K_{ab}^{ij}
C_{ab}^{ij} }
$$ (eqn:147)

这种表述可以保证基于空间轨道和基于自旋轨道的两种实现严格等价。只有在平行自旋与反平行自旋电子对的相关能相等时，才会得到 {numref}`tab:modelchemistries.mdci.closedshell.shift` 中的 CEPA/2 位移，而这一条件并不现实。不过，对于 CPF 方法，我们未能保持同样的等价性，因为生成态形式所定义的电子对是平行自旋与反平行自旋电子对的组合。为尽可能保持内部一致性，我们采纳了 Ahlrichs 等人的建议，在所实现的 CEPA 和 CPF 方法中使用式 {eq}`eqn:131` 的拓扑矩阵 $T_{PQ}$ 或其相应形式。

(sec:modelchemistries.mdci.openshell)=
### 开壳层方程

我们采用三种互不冗余的自旋组合（$\alpha \alpha$、$\beta \beta$、$\alpha \beta$），分别优化各组的双激发振幅。对相应的自旋轨道方程积分消去自旋变量，即可得到自旋非限制形式的方程。实现非限制性 QCISD 和 CCSD 时，我们沿用了自旋限制情形下的策略，即采用缀饰积分。所得方程较为繁复，这里不再逐一列出 {cite}`hansen2011chem`。

注意，自旋非限制性 CEPA 位移的定义与上述自旋限制形式不同（见 Kollmar 等人的工作 {cite}`hansen2011chem`）。对于 CEPA/1 和 VCEPA/1（当然也包括 CEPA/0），可以对位移作一致的自旋适配；除此之外，对闭壳层分子采用自旋限制与非限制形式进行 CEPA 计算，所得能量会略有不同。由于在 CEPA 各变体中，变体 1 的精度也最高 {cite}`neese2009acc`，我们建议在耦合电子对类计算中采用变体 1。如果采用变体 2 或 3，且反应同时涉及闭壳层和开壳层分子，则计算反应能时应统一使用自旋非限制形式。

对于开壳层电子相关方法，参考行列式的选择尤须斟酌 {cite}`neese2011biol`。只有参考行列式本身已能较好描述体系的电子结构，单参考相关方法才会给出可靠结果。然而，UHF 参考波函数存在自旋污染，可能使结果失真并导致收敛困难。采用准限制性轨道（QRO）{cite}`neese2006am,heully2006mol` 可以避免这一问题，因为相应的零阶波函数是 $\hat{{S} }^{2}$ 算符的本征函数，不会出现严重的自旋污染。耦合电子对和耦合簇方程仍按自旋非限制形式求解，但能量会比以自旋极化的 UHF 行列式为参考所得的结果略高。此外，对于较难处理的体系，尤其是过渡金属配合物，采用 Kohn-Sham（KS）轨道代替 HF 轨道往往更有利。

(sec:modelchemistries.mdci.moduleuse)=
## 基本用法

`orca_mdci` 中的耦合簇和 CI 方法支持 RHF 和 UHF 参考态。该实现效率较高，适用于大规模计算。模块的基本用法如下。

```orca
!  METHOD
# where METHOD is:
#   CCSD CCSD(T) QCISD QCISD(T) CPF/n NCPF/n CEPA/n NCEPA/n
#   (n=1,2,3 for all variants) ACPF NACPF AQCC CISD

!  AOX-METHOD
# computes contributions from integrals with 3- and 4-external
# labels directly from AO integrals that are pre-stored in a
# packed format suitable for efficient processing

!  AO-METHOD
# computes contributions from integrals with 3- and 4-external
# labels directly from AO integrals. Can be done for integral
# direct and conventional runs. In particular, the conventional
# calculations can be very efficient

!  MO-METHOD   (this is the default)
# performs a full four index integral transformation. This is
# also often a good choice

!  RI-METHOD
# selects the RI approximation for all integrals. Rarely advisable

!  RI34-METHOD
# selects the RI approximation for the integrals with 3- and 4-
# external labels
#
# The module has many additional options that are documented
# later in the manual.

! RCSinglesFock
! RIJKSinglesFock
! NoRCSinglesFock
! NoRIJKSinglesFock
# Keywords to select the way the so-called singles Fock calculation
# is evaluated. The first two keywords turn on, the second two turn off
# RIJCOSX or RIJK, respectively.
```


:::{note}
- MDCI 模块采用与 MP2 相同的 FrozenCore 选项。
- 自 ORCA 4.2 起，开壳层 CCSD(T) 还计入一项称为“四阶双激发–三激发校正”的贡献。要复现早期版本的结果，应使用以下关键词设置：

  ```orca
  %mdci    
    Include_4thOrder_DT_in_Triples  false
  end
  ```
- 如果体系没有 alpha 虚轨道，即使存在 beta 虚轨道，MDCI 模块也无法处理。这种情况通常只会在使用最小基组时出现。
:::

这些方法的计算开销很高：各方法的计算量均按 O(N$^6$) 增长，若计算三激发校正则为 O(N$^7$)。以非限制性行列式为参考的计算，其开销约为闭壳层计算的 3 倍；若还要计算三激发，则约为 6 倍。这在一定程度上限制了适用规模。在目前可用的个人计算机上，处理 300–400 个基函数是可行的；若愿意投入较长时间并充分利用硬件，可能达到 500–600 个基函数。如果参与相关计算的电子不太多，采用 AO 直接法时甚至可能达到 800–900 个基函数。


:::{tip}
-   对小分子采用较大基组时，MO-METHOD 通常效率最高，适用规模大致可到 300 个基函数。若按常规方式存储积分，AO-METHOD 的效率可能更高。

-   对于大规模计算（\>300 个基函数），AO-METHOD 是合适的选择。但如果采用 ANO 等高度收缩的基组，应以常规积分模式运行。

-   AOX-METHOD 的效率通常略低于 MO-METHOD 或 AO-METHOD。

-   RI-METHOD 很少是效率最高的选项。如果积分变换耗时过长，可指定 `%mdci trafotype trafo_ri`，也可选择 RI-METHOD 并设置 `%mdci kcopt kc_ao`。

-   对于控制单激发 Fock 项计算的关键词（RCSinglesFock 等），程序通常会自行选择该项的求值方法。有关该项的含义及其计算选项，见 {ref}`sec:modelchemistries.mdci.SF`。
:::

以采用 cc-pVDZ 基组的丝氨酸计算为例，可具体比较这些方法。对于需要较高水平电子相关处理的计算，cc-pVDZ 已接近适用基组大小的下限。求解方程所需的时间列于 {numref}`tab:modelchemistries.mdci.basic.time`，由此可得以下结论：

-   只要积分可以存下，且计算机的 I/O 系统没有成为瓶颈，进行耦合簇类计算通常以完整积分变换最为高效。该变换的标度为 O(N$^5$)，而后续步骤的标度分别为 O(N$^6$) 和 O(N$^7$)。

-   基于 AO 的耦合簇计算在效率上相差不大。对于更大的基组，即虚轨道数与占据轨道数之比更大时，计算时间的比较会更有利于 AO 实现。AO 直接法所需的磁盘空间小得多。不过，对于积分计算开销很大的基组，直接法的额外耗时会超过本例所示的程度。因此，如果磁盘空间允许，常规存储积分是合适的选择。

-   基于 AOX 与基于 AO 的计算速度基本相同，但 AOX 所需的磁盘空间是后者的四倍，因此已基本淘汰；保留 AOX 实现仅出于历史原因。

-   基于 RI 的耦合簇方法明显较慢。虽然能节省一些磁盘空间，但在占主导耗时的步骤中执行效率较低。

-   CCSD 的开销最多比 QCISD 高 10%。最新的 AO 实现能高效处理耦合簇方程中较棘手的项。

-   CEPA 比 CCSD 快的幅度通常也只略高于 20%。许多情况下 CEPA 的结果优于 CCSD，此时相对于更严格的 CCSD(T)，采用 CEPA 可切实节省计算开销。

-   计入三激发时，关于 MO 与 AO 实现的比较，基本上仍可得出与 CCSD 相同的结论。

ORCA 进行这类计算的效率较高，但使用正则分子轨道时，这些严格方法的适用范围仍明显受限。ORCA 实现了局域耦合簇方法的若干新变体，可按线性标度计算实际的大分子体系，详见 {ref}`sec:modelchemistries.mdci.localcorrelation`。

(tab:modelchemistries.mdci.basic.time)=
:::{table} 丝氨酸采用 cc-pVDZ 基组时求解耦合簇或耦合电子对方程的计算时间（分钟）

| 方法 | SCFMode | 时间（分钟） |
|:--------------:|:--------:|:-----------:|
| **MO-CCSD**    | `Conv`   | 38.2        |
| **AO-CCSD**    | `Conv`   | 47.5        |
| **AO-CCSD**    | `Direct` | 50.8        |
| **AOX-CCSD**   | `Conv`   | 48.7        |
| **RI-CCSD**    | `Conv`   | 64.3        |
| **AO-QCISD**   | `Conv`   | 44.8        |
| **AO-CEPA/1**  | `Conv`   | 40.5        |
| **MO-CCSD(T)** | `Conv`   | 147.0       |
| **AO-CCSD(T)** | `Conv`   | 156.7       |
:::

上述方法均旨在描述 Hartree-Fock 行列式在波函数中占主导地位的体系的动态相关。其中 CISD 最不理想，因为它不具有大小一致性，实用价值因而很有限。最严格的是 CCSD(T) 和 QCISD(T)；对于较难处理的情形，前者更稳定，因此可能更值得优先选用。[^3]这类计算可以得到非常准确的结果，但前提是使用大基组。用双 ζ 基组进行 CCSD(T) 计算的意义可能不大（见 {numref}`tab:modelchemistries.mdci.basic.constants`）。要得到有意义的结果，基组质量至少应达到 def2-TZVP(-f) 一类，更可取的是 def2-TZVPP（或 cc-pVTZ、ano-pVTZ）。若追求高精度，则需使用四 ζ 甚至更大的基组，此时该方法只适用于较小的体系。

以 N$_2$ 分子的势能面为例。我们分别使用 TZVP、TZVPP 和 QZVP 三种基组进行研究，输入如下：

```orcainput
! TZVPP CCSD(T) 
%paras R= 1.05,1.13,8
       end
* xyz 0 1
N 0 0 0
N 0 0 {R}
*
```

若要进一步提高精度，还需引入相对论效应，尤其要计入芯电子相关。[^4]


(tab:modelchemistries.mdci.basic.constants)=
:::{list-table} 用耦合簇方法计算的 N2 光谱常数。
:header-rows: 1
:stub-columns: 1

* - 方法
  - 基组
  - $\mathrm{R}_\mathbf{e}$ (pm) 
  - $\omega_{\mathbf{e} }$ (cm$^{\mathbf{-1} }$)
  - $\omega_{\mathbf{e} }$ x$_{\mathbf{e\, } }$(cm$^{\mathbf{-1} }$) 
* - CCSD(T)
  - SVP
  - 111.2
  - 2397
  - 14.4
* - 
  - TZVP
  - 110.5
  - 2354
  - 14.9 
* - 
  - TZVPP
  - 110.2
  - 2349
  - 14.1 
* - 
  - QZVP
  - 110.0 
  - 2357
  - 14.3 
* - 
  - ano-pVDZ
  - 111.3
  - 2320
  - 14.9 
* - 
  - ano-pVTZ
  - 110.5
  - 2337
  - 14.4 
* - 
  - ano-pVQZ
  - 110.1
  - 2351
  - 14.5
* - **CCSD**
  - QZVP
  - 109.3
  - 2437
  - 13.5 
* - **实验值**
  - 
  - **109.7** 
  - **2358.57**
  - **14.32**
:::

从 {numref}`tab:modelchemistries.mdci.basic.constants` 可见，要获得高精度，尤其是准确的振动频率，既要计入连通三激发，也要采用大基组（TZVP 的结果好得有些偶然）。尽管这里只举了一例，该结论具有更广泛的适用性。对于性态良好的体系，充分发挥 CCSD(T) 的精度时，键长误差约为 0.2 pm，谐振频率误差可低于 10 cm$^{-1}$，原子化能误差为几 kcal/mol。[^5]值得注意的是，Ahlrichs 基组在这些计算中表现出色，甚至略优于构造复杂得多的 ANO 基组。

:::{note}
仅凭“耦合簇”这一名称不能保证计算质量。只有结合大基组，并且 HF 近似能为体系提供良好的零阶（0$^{th}$）起点时，才可获得准确结果。
:::

(sec:modelchemistries.mdci.frozencore)=
### 冻结芯选项
```{index} MDCI; 冻结芯选项
```

耦合簇计算默认采用冻结芯（FC）近似，即不将芯电子纳入电子相关处理，因为芯电子的动态相关通常对相对能量影响很小。

在简单输入行中使用 `! FrozenCore` 或 `! NoFrozenCore`，即可开启或关闭冻结芯近似。更多说明及其他选项见 {ref}`sec:essentials.frozencore` 和 {ref}`sec:modelchemistries.mdci.dlpnocorepno`。


(sec:modelchemistries.mdci.SF)=
### 单激发 Fock 项

大多数 MDCI 计算中都有一个与 SCF Fock 矩阵十分相似的中间量，可采用类似的方法高效计算。下面简要说明这个称为单激发 Fock 项的量。对于闭壳层体系，其形式为

$$G(\mathbf{t}_1)_{pq}=\sum_{jb}t_b^j(2(pq|jb)-(pj|qb))=\sum_{\mu\nu}c_\mu^pc_\nu^qG(\mathbf{t}_1)_{\mu\nu},$$

单激发 Fock 矩阵可由原子轨道（AO）基中对应的矩阵 $G(\mathbf{t}_1)_{\mu\nu}$ 变换得到：

$$G(\mathbf{t}_1)_{\mu\nu}=\sum_{jb}t_b^j(2(\mu\nu|jb)-(\mu j|\nu b))=\sum_{\kappa\tau}P(\mathbf{t}_1)_{\kappa\tau}(2(\mu\nu|\kappa\tau)-(\mu\kappa|\nu \tau)),
$$ (eq:sfock)

其中

$$P(\mathbf{t}_1)_{\kappa\tau}=\sum_{jb}t_b^jc_\kappa^jc_\tau^b$$

在单激发 Fock 计算中起到类似 SCF 密度矩阵的作用。对于单激发库仑项（$J(\mathbf{t}_1)_{\mu\nu}$），可以先将密度对称化（$\tilde{P}(\mathbf{t}_1)_{\kappa\tau}=P(\mathbf{t}_1)_{\kappa\tau}+P(\mathbf{t}_1)_{\tau\kappa}$），再采用恒等分解近似：

$$J(\mathbf{t}_1)_{\mu\nu}=\sum_{\kappa\tau}\tilde{P}(\mathbf{t}_1)_{\kappa\tau}(\mu\nu|\kappa\tau)\approx\sum_{AB}\sum_{\kappa\tau}\tilde{P}(\mathbf{t}_1)_{\kappa\tau}(\mu\nu|r_{12}^{-1}|A)V_{AB}^{-1}(B|r_{12}^{-1}|\kappa\tau),$$

其中，$A, B$ 为 RI/DF 辅助拟合基组中的基函数。对称化已包含式 {eq}`eq:sfock` 中的因子 2。由于采用的是对称密度，计算单激发库仑项时可以沿用 SCF 计算中的高效程序，见 {ref}`sec:essentials.ri.rij` 和 {ref}`sec:essentials.ri.splitrij`。

对于交换项（$K(\mathbf{t}_1)_{\mu\nu}$），一种做法是使用 COSX 近似（见 {ref}`sec:essentials.ri.rijcosx`）：

$$K(\mathbf{t}_1)_{\mu\nu}=\sum_{\kappa\tau}P(\mathbf{t}_1)_{\kappa\tau}(\mu\kappa|\nu\tau)\approx\sum_gQ_{\mu g}\sum_{\tau}A_{\nu\tau}(\mathbf{r}_g)\sum_{\kappa}P(\mathbf{t}_1)_{\kappa\tau}X_{\kappa g},$$

COSX 程序也能处理非对称密度，因此这里可以像 SCF 计算一样使用它。

另一种做法是用 RI 近似处理交换项（RIK）：

$$K(\mathbf{t}_1)_{\mu\nu}=\sum_{j\kappa\tau}c_\kappa^jC(\mathbf{t}_1)_\tau^j(\mu\kappa|\nu\tau)\approx\sum_{jAB}(\mu j|r_{12}^{-1}|A)V_{AB}^{-1}(B|r_{12}^{-1}|\nu\tilde{j}),$$

其中

$$C(\mathbf{t}_1)^j_\tau=\sum_{b}t_b^jc_\tau^b,$$

而 $\tilde{j}$ 是用 $C(\mathbf{t}_1)$ 变换得到的“轨道”。

将这些近似组合起来，完整的单激发 Fock 项有两种近似处理方式：用简单关键词 RCSinglesFock 调用 RIJCOSX，或用 RIJKSinglesFock 调用 RIJK，见 {ref}`sec:modelchemistries.mdci.moduleuse`。对于正则方法和 LPNO 方法，程序默认选用与 SCF 计算相同的近似。DLPNO2013 默认采用 RIJCOSX，而在 DLPNO 中，通过 SinglesFockUsePNOs 还会使用 PNO 计算单激发 Fock 项，见 {ref}`sec:modelchemistries.mdci.localcorrelation`。可通过 method 块中的关键词更改这一行为。

```orca
%method RIJKSinglesFock 1   # 0 false, 1 true
        RCSinglesFock   0   # 0 false, 1 true
end
```



(sec:modelchemistries.mdci.densities)=
## 耦合簇密度
```{index} 耦合簇; 密度
```

在 Hartree-Fock 或 DFT 计算中，密度矩阵的求取很简单，在求解自洽场方程时即可自动得到。但耦合簇理论和 MP2 理论并非如此。对于耦合簇理论，其根本原因是，在如下期望值中展开指数算符 $e^{\hat T}$ 时，

$$D_{pq}^{} = \frac{\langle\Psi |E_p^q|\Psi\rangle }{\langle\Psi |\Psi\rangle }
= \frac{\langle e^{\hat T}\Psi _0|E_p^q|e^{\hat T}\Psi _0\rangle }{\langle e^{\hat T}\Psi _0|e^{\hat T}\Psi_0\rangle }$$

只有穷尽所有可能的激发阶数，展开才会终止，即参考行列式 $\Psi _0$（通常为 HF 行列式）中的全部电子都从占据轨道空间激发到虚轨道空间。这里 $D_{pq}^{}$ 表示一阶密度矩阵，$E_p^q$ 是对自旋取迹的二次量子化轨道替换算符，$\hat T$ 为簇算符。因此，直接应用这些方程的代价过高。不过，可以展开指数算符并仅保留线性项，由此定义线性化密度。其形式与线性化耦合簇理论（CEPA/0）计算密度的形式一致，区别在于这里使用收敛的耦合簇振幅求值。这种密度易于计算，开销很低，因而可以在耦合簇计算中顺便得到。不过，严格遵循耦合簇理论的人通常不会将其视为该理论所定义的密度。

耦合簇理论从响应理论的角度定义密度。设在哈密顿量中加入如下形式的微扰：

$$ H_{}^{(\lambda)} = \lambda \sum\nolimits_{pq} {h_{pq}^\lambda E_p^q} $$

于是，总能量的一阶导数总可以写成

$$ \frac{{dE}}{{d\lambda}} = \sum\limits_{pq} {D_{pq}^{\text{(response)}}h_{pq}^\lambda}$$

这一结果给出了所谓的响应密度 $D_{pq}^{\text{(response)}}$。在 CC 理论中，能量并非通过对能量泛函作变分优化而得到，因此必须用如下拉格朗日函数代替能量：

$$ L_{CC}= \langle \Phi_0 | \bar H | \Phi_0 \rangle + \sum_\eta \lambda_\eta \langle \Phi_\eta | \bar H | \Phi_0 \rangle
 + \sum_{ai} f_{ai} z_{ai}$$

这里 $\langle \Phi_\eta |$ 表示任一激发行列式（单激发、双激发、三激发等）。拉格朗日乘子有两组：$z_{ai}$ 保证受微扰的波函数满足 Hartree-Fock 条件，即使 Fock 矩阵的非对角块为零；$\lambda_{\eta}$ 保证用于求振幅的耦合簇投影方程成立。当两组条件均满足时，耦合簇拉格朗日函数的值就等于耦合簇能量。可使耦合簇拉格朗日函数相对于乘子 $z_{ai}$ 和 $\lambda_{\eta}$ 取驻值。响应密度由下式定义：

$$ \frac{dL_{CC}}{d\lambda} = \sum_{pq}D_{pq}^{\text{(response) }}h_{pq}^\lambda $$

此式中的密度 $D_{pq}$ 与由期望值得到的密度具有不同的性质。例如，响应密度矩阵的本征值可能小于 0 或大于 2。不过，在实际应用中，响应密度是耦合簇理论所能提供的最佳“密度”。

耦合簇响应密度的计算相当复杂，因为还需要求解额外的方程组来确定 $z_{ai}$ 和 $\lambda_{\eta}$。如果只求解 $\lambda_{\eta}$ 的方程，所得结果称为“未弛豫”耦合簇密度；如果两组方程都求解，则称为“弛豫”耦合簇密度。在大多数应用中，弛豫密度所额外计入的轨道弛豫效应对耦合簇密度的影响很小。这是因为耦合簇方程包含单激发算符的指数 $e^{\hat T_1} = \exp (\sum_{ai} t_a^iE_i^a)$，已计入了大部分轨道弛豫效应。实际上，若以算符 $\hat\kappa  = \sum_{ai} \kappa_a^i(E_i^a - E_a^i)$ 取代 $\hat T_1$，就能完整描述轨道弛豫，由此得到“轨道优化耦合簇理论”（OOCC）。

确定系数 $\lambda_{\eta}$ 的方程（Lambda 方程）与耦合簇振幅方程本身同样复杂。因此，计算未弛豫耦合簇密度矩阵的开销约为仅计算耦合簇能量的两倍。实际开销略低于两倍，因为合理组织程序即可复用部分中间项，而且线性的 Lambda 方程比非线性振幅方程更容易收敛。

ORCA 可对闭壳层和开壳层体系求解 Lambda 方程，计算未弛豫耦合簇密度。若需要完全弛豫的耦合簇密度，ORCA 还提供轨道优化的双激发耦合簇方法（OOCCD）。由于其中采用 $\hat\kappa$ 算符代替 $\hat T_1$，所得密度矩阵与完全弛豫的 CCSD 密度矩阵并不严格等价，但两者的结果非常接近。如果预计轨道弛豫效应较大，宜选用 OOCCD。

在 ORCA 中，可用以下关键词指定所需的耦合簇密度：

```orca
#
# coupled-cluster density
#
%mdci  density   none
                 linearized
                 unrelaxed
                 orbopt
       end
```

这些选项可与 CCSD 或 QCISD 配合使用。在 OOCCD 情形下，由于没有单激发，QCISD 与 CCSD 等价。注意，此处**不提供** CCSD(T) 的未弛豫密度。

除了在 mdci 块中将密度选项设为 "orbopt"，还可以用以下关键词调用 OOCCD：

```orca
! OOCCD
```

可用简单关键词 `!OOCCD(T)` 请求对 OOCCD 能量施加微扰三激发校正。目前仅支持 RHF 参考态。

```orca
! OOCCD(T)
```


(sec:modelchemistries.mdci.staticdynamic)=
## 静态相关与动态相关
```{index} 静态相关, 动态相关
```

下面通过一个简单例子，看看对单个 HF 行列式难以描述的体系“误用”单参考电子相关方法会怎样。扭转乙烯 C$_2$H$_4$ 的双键就会遇到这种情形。扭转角为 90$^{\circ}$ 时，体系具有双自由基特征，应使用多参考方法描述（见 {ref}`sec:modelchemistries.casscf`）。

(fig:modelchemistries.mdci.t1)=
```{figure} ../../images/61.*

沿 C$_2$H$_4$ 扭转坐标的刚性扫描。插图为 CCSD 计算的 T$_1$ 诊断值。
```

如 {numref}`fig:modelchemistries.mdci.t1` 所示，当扭转角接近 90$^{\circ}$ 时，能量急剧升高。HF 曲线实际上并不连续，在 90$^{\circ}$ 处出现尖点。简单的 CASSCF(2,2) 计算就可消除这一问题，得到平滑的势能面。在 CASSCF(2,2) 基础上用 MRACPF 方法进一步处理动态相关，输入如下：

```orcainput
#
# twisting the double bond of C2H4
#
! SV(P) def2-TZVP/C SmallPrint NoPop MRACPF
%casscf nel         2
        norb        2
        mult        1
        nroots      1
        TrafoStep  RI
        end
%mrci   tsel 1e-10
        tpre 1e-10
        end
%method scanguess pmodel
        end
%paras  R= 1.3385
        Alpha=0,180,18
        end
* int 0 1
C  0  0  0  0      0   0
C  1  0  0 {R}     0   0
H  1  2  0 1.07  120   0
H  1  2  3 1.07  120 180
H  2  1  3 1.07  120 {Alpha}
H  2  1  3 1.07  120 {Alpha+180}
*
```

这是该问题的参考计算。RHF 曲线与 MRACPF 参考曲线相差很远，而 CASSCF 曲线已十分接近。因此，动态相关对于这个问题并不重要；之所以看起来重要，只是因为 RHF 行列式不是合适的起点。MP2 的相关能不足以弥补 RHF 的误差。CCSD 虽有所改善，但仍达不到定量精度。CCSD(T) 曲线则与 MRACPF 曲线非常接近，甚至两者的总能量也仅相差至多 2–3 mEh（见 {numref}`fig:modelchemistries.mdci.mracpf` 的插图）。这里实际上是用强有力的 CCSD(T) 方法处理一个并不适合它的多参考体系。尽管如此，CCSD(T) 在本例中的成功也表明，它即使面对棘手情形仍可相当稳定。对 CCSD 和 CCSD(T) 而言，所谓的“T$_1$ 诊断”[^6]可以起到预警作用，见 {numref}`fig:modelchemistries.mdci.mracpf`。经验上，若诊断值大于 0.02，就不宜信赖计算结果。在本例中，尽管 T$_1$ 诊断值在扭转角 90$^{\circ}$ 附近急剧增大，但尚未达到这一临界值。

(fig:modelchemistries.mdci.mracpf)=
```{figure} ../../images/62.*

沿 C$_2$H$_4$ 扭转坐标比较 CCSD(T) 与 MRACPF 的总能量。插图显示能量差 E(MRACPF)-E(CCSD(T))。
```

不计三激发时，CCSD 的计算开销最高，其次是 QCISD（开销低 $\sim$10%），其余方法的开销则大致可降至 CCSD 的一半左右。精度最高的方法通常是 CCSD(T)。但若省略三激发，这一结论就不再明确：在这种情况下，耦合电子对方法，特别是 CPF/1 和 NCPF/1[^7]，可与 CCSD 媲美。

换一个角度考察类似问题：使 F$_2$ 的单键解离。众所周知，RHF 近似对于这个分子完全失效，甚至会预测它不能成键。这里所用的基组同样太小，不足以给出定量结果，但足以说明原理。

首先，用 MRACPF 方法生成“参考”势能面：

```orcainput
! def2-SV def2-SVP/C MRACPF
%casscf nel    2 
        norb   2 
        nroots 1 
        mult   1
        end
%mrci   tsel    1e-10 
        tpre    1e-10
        end
%paras  R= 3.0,1.3,35
        end
* xyz 0 1
F 0 0 0
F 0 0 {R}
*
```

注意，此处从长键长向短键长扫描。这样有助于程序找到正确的势能面，因为在较远距离处，$\sigma$ 与 $\sigma^{\ast}$ 轨道能量接近，均落在 CASSCF 计算所需的 $2\times2$ 窗口内（见 {ref}`sec:modelchemistries.casscf`）。从 MRACPF 与 CASSCF 曲线的比较可见，MRACPF 引入的动态相关十分重要，它使解离渐近线相对于势能极小值的高度（粗略地说就是结合能）改变了近一倍（见 {numref}`fig:modelchemistries.mdci.f2-mracpdf`）。
在极小值附近（键长大致在 2.0 Å 以内），CCSD(T) 与 MRACPF 曲线吻合得几乎无法区分。超过这一距离后，CCSD(T) 结果开始发散，表现出非物理行为，而多参考方法能够描述直至解离极限的整个势能面。CCSD 曲线在定性上合理，但定量误差明显：预测的平衡键长过短，解离能过高。因此，即便对于这样一个看似“简单”的分子，连通三激发的作用也十分重要。在这种并不理想的情况下，简单得多的 CEPA 方法表现得相当好：与 CCSD 或 CASSCF 相比，其预测的平衡键长和解离能更接近 MRACPF 参考结果。在本例中，CEPA/1 和 CEPA/2 似乎都给出了正确的结果。

(fig:modelchemistries.mdci.f2-mracpdf)=
```{figure} ../../images/63.*

用若干单参考方法计算的 F$_2$ 分子势能面，与 MRACPF 参考结果比较。
```

(sec:modelchemistries.mdci.anos)=
## 电子相关计算的基组：以原子自然轨道为例

在 HF 和 DFT 计算中，生成并处理双电子排斥积分通常是整项计算中开销最大的步骤。因此，最高效的做法是采用收缩程度较低的基组，并尽量减少原始函数的数目。在这方面，Ahlrichs 基组（SVP、TZVP、TZVPP、QZVP、def2-TZVPP、def2-QZVPP）可能是最佳选择。也可使用极化一致基组 pc-1 至 pc-4，但它们仅适用于 H 至 Ar。对于大分子，这类基组还有利于高效预筛选积分，从而提高计算效率。

在 CCSD 和 CCSD(T) 等高水平电子相关计算中，情况有所不同：计算量随基函数数目急剧增加，因此实际可处理的基函数数目通常有限。此外，由于基组中含有重新计算代价高昂的高角动量函数，计算往往采用常规积分存储模式。因此宜采用不同的基组设计思路：尽量减少基函数数目，同时尽可能提高每个基函数的精度。这正是原子自然轨道（ANO）基组的设计思想。这类基组由包含电子相关的原子计算生成；对于给定角动量，每个收缩基函数都使用该角动量的整套原始函数。因此，这些基组的收缩程度高、积分开销大，但原子自然轨道为分子计算提供了十分合适的基。ORCA 内置了一套准确且系统的 ANO 基组（ano-pV$n$Z，$n=$ D、T、Q、5）。相关一致基组（cc-pV$n$Z，$n=$ D、T、Q、5、6 等）的设计采用了类似策略。这些基组也采用一般收缩，但“主”轨道最外层的原始函数和极化函数保持不收缩。

下面以标准几何结构下的 H$_2$CO 分子为例，用不同基组计算 SCF 能量和相关能，从而详细考察这一问题。评价结果时，应结合基函数数目和总耗时来看总能量。从下表可见，在相同基数下（双 ζ、三 ζ 和四 ζ 的基数分别为 2、3 和 4），ANO 基组给出的 SCF 能量明显最低。ORCA 自 2.7.0 起提供专门优化的 ANO 积分程序，使用后，计算开销甚至并不比标准基组高出多少。在所测试的 12 种基组中，ANO 基组给出的相关能也最好。因此，ANO 基组很适合高水平电子相关计算，尤其是在较小的 DZ/TZ 级别上，优势更为明显。

(tab.modelchemistries.mdci.basissets)=
:::{list-table} 用于高水平电子相关计算的不同基组比较
:header-rows: 1
:stub-columns: 1

* - 基组
  - 基函数数目
  - E(SCF)
  - E$_{\mathbf{C} }$(CCSD(T))
  - E$_{\mathbf{tot} }$(CCSD(T))
  - 总耗时


* - cc-pVDZ
  - 38
  - -113.876184
  - -0.34117952
  - -114.217364
  - 2 
* - cc-pVTZ
  - 88
  - -113.911871
  - -0.42135475
  - -114.333226
  - 40 
* - cc-pVQZ
  - 170
  - -113.920926
  - -0.44760332
  - -114.368529
  - 695
* - def2-SVP
  - 38
  - -113.778427
  - -0.34056109
  - -114.118988
  - 2
* - def2-TZVPP
  - 90
  - -113.917271
  - -0.41990287
  - -114.337174
  - 46
* - def2-QZVPP
  - 174
  - -113.922738
  - -0.44643753
  - -114.369175
  - 730
* - pc-1
  - 38
  - -113.840092
  - -0.33918253
  - -114.179274
  - 2 
* - pc-2
  - 88
  - -113.914256
  - -0.41321906
  - -114.327475
  - 43 
* - pc-3
  - 196
  - -113.922543
  - -0.44911659
  - -114.371660
  - 1176 
* - ano-pVDZ
  - 38
  - -113.910571
  - -0.35822337
  - -114.268795
  - 12 
* - ano-pVTZ
  - 88
  - -113.920389
  - -0.42772994
  - -114.348119
  - 113 
* - ano-pVQZ
  - 170
  - -113.922788
  - -0.44995355
  - -114.372742
  - 960
:::

(fig:modelchemistries.mdci.basisseterror)=
```{figure} ../../images/64.*

高水平电子相关计算中，各基组相对于 ano-pVQZ 基组的能量误差（单位为 Eh）。
```

{numref}`tab:modelchemistries.mdci.basissets2` 给出另一个例子：用 MP2 方法优化 N$_2$ 分子时，不同基组对所得结构的影响。*（这些计算完成得较早，当时还没有 ano-pVnZ 基组。现在则会优先采用 ano-pVnZ。）*

这里质量最高的基组是 QZVP，它给出的总能量也最低。不过，该基组包含最高至 g 型的函数，计算开销很大。如果像 TZVPP 那样省去 g 函数和一组 f 函数，计算结果便会受到可察觉的影响，键长会高估 0.2 pm。虽然变化很小，但对这类基准计算仍有意义。TZVP 基组缺少第二组 d 函数，却只在键长、结合能和电离势上引入了出乎意料的小误差。相比之下，若考察总能量，省去第二组 d 函数相对于 TZV(2d,2p) 的代价超过 20 mEh，相对于更大的 TZVPP 则代价更高。

较小的 DZP 类基组给计算键长带来的误差可达 1–2 pm，这再次表明此类基组对于分子的电子相关计算确实太小。ANO-DZP 基组过于偏重原子的描述，而通常针对分子设计的 DZP 基组（如 SVP）中，d 函数是为描述极化而设计的，难以兼顾相关效应，因为描述相关所需的 d 函数比极化用的 d 函数更紧。考虑到 SVP 基组的计算成本很低，其表现相当好。略显意外的是，尽管它给出的绝对能量较高，整体表现却略优于 cc-pVDZ。

考察 MP2 水平计算的结合能（未经零点能校正），可以看到基本相同的趋势：最大的 QZVP 基组给出最大的结合能，而较小基组则低估结合能。DZP 类基组的误差相当大（$\approx$ 2 eV），因此使用时应当谨慎。

(tab:modelchemistries.mdci.basissets2)=
:::{list-table} 不同基组在电子相关计算中的比较。
:header-rows: 1
:stub-columns: 1

* - 基组
  - R$_{\mathbf{eq} }$ (pm)
  - E(2N-N$_{\mathbf{2} }$) (eV)
  - IP(N/N$^{\mathbf{+} }$) (eV)
  - E(MP2) (Eh)

* - SVP
  - 112.2
  - 9.67
  - 14.45
  - **-109.1677**
* - cc-pVDZ
  - 112.9
  - 9.35
  - 14.35
  - **-109.2672**
* - TZVP
  - 111.5
  - 10.41
  - 14.37
  - **-109.3423**
* - TZV(2d,2p)
  - 111.4
  - 10.61
  - 14.49
  - **-109.3683**
* - TZVPP
  - 111.1
  - 10.94
  - 14.56
  - **-109.3973**
* - QZVP
  - 110.9
  - 11.52
  - 14.60
  - **-109.4389**
 
:::

(sec:modelchemistries.CCsDiagnostic)=
## 耦合簇 S 诊断
```{index} 耦合簇; S 诊断
```

人们提出了多种用于耦合簇计算的诊断指标，以判断体系的“多参考”特征。遗憾的是，使用最广泛的是“T1 诊断”。我们一直认为，T1 诊断与多参考特征无关；它衡量的是轨道在动态相关场中的弛豫程度。虽然这一数值可以反映 Hartree-Fock 近似对给定体系的适用程度，但必须明确指出，它与 CC 波函数可能试图描述的多组态特征无关。关于我们如何区分多参考与单参考特征，参见 Izsak 等人的论文。

ORCA 还提供另一种耦合簇诊断指标，即 Perdersen 等人提出的“S 诊断”。这一指标确实可以衡量多参考特征。它适用于以 RHF 或 UHF 为参考的正则 CCSD 计算，调用方式如下：

```orca
%mdci DoSDiagnostic true
end
```

**相关文献**

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

liakos2011cu2o2
IzsakJCTC2023
FaulstichJPCA2023
```
```{index} F12-MP2, F12-CCSD(T), 显式相关, 耦合簇; F12, MP2; F12
```
(sec:modelchemistries.mdci.expcorrelation)=
## 显式相关方法：F12-MP2 和 F12-CCSD(T)


与基组外推相比，显式相关理论在物理上可能更令人满意。该方法在波函数拟设中加入显含电子间坐标的项，“显式相关”一名即由此而来。最初引入的是电子间距的线性项（R12 方法）。后来发现，采用电子间距的其他函数，如指数函数，可以得到更好的结果（F12 方法）。这些方法即使搭配小得多的轨道基组，也能得到接近基组极限的相关能。

使用这些方法时需注意以下几点：

-   使用专用轨道基组通常更有利。这类基组的开发仍处于早期阶段。对于一部分元素，已有 cc-pV$n$Z-F12 基组（$n=$ D、T、Q），建议选用。尽管名称中分别标有双 ζ、三 ζ 或四 ζ，它们实际上比相应的常规基组大不少。

-   除轨道基组外，还必须指定一套近乎完备的辅助基组，即所谓的“CABS”基组。与上述三种基组配套的名称为 cc-pV$n$Z-F12-CABS。对于未被覆盖的元素，需自行提供 CABS 基组。ORCA 读入 CABS 基组的方式与 RI 辅助基组类似，只需在输入中将 "AUX" 替换为 "CABS"。也有工具可根据任意轨道基组自动构造 CABS，例如 AutoCABS {cite}`semidalas2022autocabs`。

-   将 RI 近似与 F12 结合使用时，还需要第三套基组。可以采用常规的 "/C" 辅助基组，但建议选择高一级的辅助基组，例如将 cc-pVTZ/C 拟合基组与 cc-pVDZ-F12 搭配。

-   同时使用 RIJCOSX 或 RI-JK 完全可行，此时还应提供第四套基组用于库仑拟合。

-   支持 RHF 和 UHF，尚不支持 ROHF（不过，使用 QRO 可进行类似于 ROHF 的计算）。

-   目前不提供梯度。

显式相关 MP2 计算的用法很直接。以下以给定几何结构下的水分子为例：

```orcainput
#
! F12-MP2 cc-pVDZ-F12 cc-pVDZ-F12-CABS  VeryTightSCF PModel 

* xyz 0 1
    O    0.000000000000     0.000000000000     0.369372944000 
    H    0.783975899000     0.000000000000    -0.184686472000 
    H   -0.783975899000     0.000000000000    -0.184686472000 
*
```

结合 RI 近似时，输入类似：

```orcainput
#
! F12-RI-MP2 cc-pVDZ-F12 cc-pVDZ-F12-CABS cc-pVTZ/C VeryTightSCF PModel 

* xyz 0 1
    O    0.000000000000     0.000000000000     0.369372944000 
    H    0.783975899000     0.000000000000    -0.184686472000 
    H   -0.783975899000     0.000000000000    -0.184686472000 
*
```

输出可按如下方式解读：

```orca
-----------------
RI-MP2-F12 ENERGY
-----------------

EMP2 correlation Energy            :      -0.241038994909
F12 correction                     :      -0.054735459470
                                        -----------------
MP2 basis set limit estimate       :      -0.295774454379

Hartree-Fock energy                :     -76.057963800414
(2)_S CABS correction to EHF       :      -0.003475342535
                                        -----------------
HF basis set limit estimate        :     -76.061439142949

MP2 total energy before F12        :     -76.299002795323
Total F12 correction               :      -0.058210802005
                                        -----------------
Final basis set limit MP2 estimate :     -76.357213597328
```

输出由几部分组成。第一部分先列出在轨道基组中得到的常规 (RI-)MP2 相关能，再列出加性的 MP2 校正。两者相加，得到 MP2 相关能在基组极限下的估计值。第二部分估计作为参考的 SCF 能量中的误差，即“(2)_S CABS”校正。将这一校正加到 SCF 能量上，可估计 SCF 的基组极限。该校正通常略有不足，但残余误差变化得很平滑。最后，将校正后的相关能与校正后的 SCF 能量相加，即得 F12 对基组极限总能量的估计值。

下面将一些计算结果与外推结果比较：

```orca
#
# Correlation energies of the water molecule: extrapolation versus F12
#
# cc-pVDZ MP2: -0.201380894
#      T     : -0.261263141
#      Q     : -0.282661311
#     T/Q    : -0.298276192
#     Q/5    : -0.300598282
#  F12-DZ    : -0.295775804
#  RI-F12-DZ : -0.295933560 (cc-pVDZ/C)
#              -0.295774489 (cc-pVTZ/C)
#  F12-TZ    : -0.299164006
#  RI-F12-TZ : -0.299163478 (cc-pVQZ/C)
#  F12-QZ    : -0.300130086
```

可以看到，外推与 F12 计算的相关能收敛到同一数值（本例中其大小约为 300 mEh）。最佳外推结果仍低于 F12 结果（这种高低比较主要对变分计算有意义）。不过，这次外推的计算代价很高，而且 F12 的少量残余误差变化平滑，在计算能量差时会相互抵消。即使只用双 ζ 级别的 F12 基组（此处的“双 ζ”应作较宽泛的理解），与基组极限相关能的偏差也已在 5 mEh 以内；采用三 ζ 级别的 F12 基组，偏差更可降至 1 mEh 以内。

F12 计算的额外开销相当大，因为还需求五类双电子积分。不仅要在 CABS 空间和原始轨道基组（OBS）空间中计算积分，还需要混合 Fock 矩阵。因此，一个实际问题是：与常规四 ζ 计算相比，双 ζ 的 F12 计算是否更省时？答案是否定的。考虑到计算近似 MP2 与 SCF 能量的多种方案，我们曾详细研究如何最高效地求得 MP2 基组极限能量。结果表明，仅以耗时衡量，MP2 首选基组外推与 RI-JK 相结合的方案。{cite}`liakos2013basissetMP2` 不过，F12-MP2 给出的能量差更可靠。与 RI-JK 或 RIJCOSX 结合后，F12-MP2 在计算效率上也具有竞争力。

对于耦合簇方法，情况有所不同：F12 方法优于外推，是首选方法。

耦合簇理论中 F12 的用法非常相似：

```orca
# the keywords
! F12-CCSD(T) # or "!CCSD(T)-F12"
# optional parameter for the max. number of
# iterations in the CABS Singles iterations
%method
F12CABSSingles_MaxIter 100 # default 
end

```

ORCA 的一项特色是可以仅对 F12 部分使用 RI 近似，从而大幅节省时间。相应关键词为：

```orca
! F12/RI-CCSD(T) # or "!CCSD(T)-F12/RI"
```

其余用法与前述 F12-MP2 相同。


```{index} 基组外推
```
(sec:modelchemistries.mdci.basissetextrapolation)=
## 自动外推至基组极限


:::{note}

-   此功能已弃用。它可能仍可使用，但我们不再主动维护这部分代码。进行基组外推时，请使用[相应的 Compound 脚本](https://github.com/ORCAQuantumChemistry/CompoundScripts/tree/main/EnergyExtrapolation)。
:::

如上一节所述，电子相关计算的一大难题是向基组极限收敛得很慢。解决办法之一是使用显式相关方法，另一种是采用基组外推。外推需要重复执行若干步骤，因此 ORCA 内置了一些自动化流程，目前仅支持能量。外推需要使用按系统方式构造的基组序列，例如 cc-pV$n$Z、aug-cc-pV$n$Z 或相应的 ANO 基组。这里 $n$ 是基数：双 ζ 基组为 2，三 ζ 基组为 3，依此类推。

假设 HF 能量按下式收敛至基组极限：

$$E_{\mathrm{SCF} }^{(X) } = E_{\mathrm{SCF} }^{(\infty) } + A \exp\left(-\alpha \sqrt{X}\right)$$ (eqn:1)

其中，$E_{\mathrm{SCF} }^{(X) }$ 为采用基数为 $X$ 的基组所得的 SCF 能量，$E_{\mathrm{SCF} }^{(\infty) }$ 为基组极限下的 SCF 能量，$A$ 和 $\alpha$ 为常数。ORCA 采用两点外推，因此 $A$ 和 $\alpha$ 中必须有一个已知。这里将 $A$ 作为待定参数，将 $\alpha$ 作为取决于所用基组的已知常数。

假设相关能按下式收敛：

$$E_{\mathrm{corr} }^{(\infty) } = \frac{X^{\beta} E_{\mathrm{corr} }^{(X) } - Y^{\beta} E_{\mathrm{corr} }^{(Y) }}{X^{\beta} - Y^{\beta} }
$$ (eq:2)

$\beta$ 的理论值为 3.0。不过，Truhlar 发现，在 2/3 外推中，$\beta = 2.4$ 的效果明显更好，我们也证实了这一点。

我们已针对若干基组确定了 $\alpha$ 和 $\beta$ 的最优值 {cite}`neese2011jctc`：

(tab11)=
:::{table} 
|                     | [$\alpha_{\mathbf{23} }$]{style="color: white"} | [$\beta_{\mathbf{23} }$]{style="color: white"} | [$\alpha_{\mathbf{34} }$]{style="color: white"} | [$\beta_{\mathbf{34} }$]{style="color: white"} |
|:-------------------:|:-----------------------------------------------:|:----------------------------------------------:|:-----------------------------------------------:|:----------------------------------------------:|
|    **cc-pV*n*Z**    |                      4.42                       |                      2.46                      |                      5.46                       |                      3.05                      |
|     **pc-*n***      |                      7.02                       |                      2.01                      |                      9.78                       |                      4.09                      |
|      **def2**       |                      10.39                      |                      2.40                      |                      7.88                       |                      2.97                      |
|   **ano-pV*n*Z**    |                      5.41                       |                      2.43                      |                      4.48                       |                      2.97                      |
| **saug-ano-pV*n*Z** |                      5.48                       |                      2.21                      |                      4.18                       |                      2.83                      |
| **aug-ano-pV*n*Z**  |                      5.12                       |                      2.41                      |                                                 |                                                |
:::

由于 2/3 外推的 $\beta$ 值均接近 2.4，我们统一取 2.4。同样，3/4 及更高基数的外推均取 $\beta=3$。对于 $\alpha$，则始终采用各基组对应的优化值。

使用关键词 `! Extrapolate(X/Y,basis)` 时，`X` 和 `Y` 为两个相邻的基数，`basis` 指定基组类型（可取 `cc`、`aug-cc`、`cc-core`、`ano`、`saug-ano`、`aug-ano` 或 `def2`）。ORCA 用两套基组分别计算 SCF 能量，以及按需计算的 MP2 或 MDCI 能量，然后对 SCF 部分和相关部分分别外推。

该关键词也可写为 `! Extrapolate(n,basis)`，其中 `n` 是要使用的能量值个数。程序将从双 ζ 基组开始，依次用 `n` 个基数进行计算，再用各对相邻基组作外推。例如，`! Extrapolate(3,CC)` 会分别用 cc-pVDZ、cc-pVTZ 和 cc-pVQZ 进行计算，然后给出 cc-pVDZ/cc-pVTZ 和 cc-pVTZ/cc-pVQZ 两种组合的外推结果。

以在 B3LYP/TZVP 水平优化几何结构的 H2O 分子为例。参考值中的 HF 能量采用解除收缩的 aug-cc-pV6Z 基组计算，相关能则由 cc-pV5Z/cc-pV6Z 外推得到。结果为：

```orca
E(SCF,CBS)           = -76.066958 Eh
EC(CCSD(T),CBS)      =  -0.30866 Eh
Etot(CCSD(T),CBS)    = -76.37561 Eh
```

现在来看外推能带来怎样的改善：

```orcainput
!CCSD(T) Extrapolate(2/3) TightSCF Conv Bohrs
* int 0 1
O 0 0 0  0 0 0
H 1 0 0  1.81975 0 0
H 1 2 0  1.81975 105.237 0
*
```

注意：

-   RI-JK 和 RIJCOSX 近似均可与这一选项配合使用，也可采用 RI-MP2。程序自动选择辅助基组，用户不能更改。

-   其他基组选择、外部定义的基组等均会被忽略；自动流程仅适用于默认基组！

-   后缀为 "core" 的基组含有描述芯电子相关的函数。程序默认认为使用这类基组意味着也要将芯电子纳入相关计算，因此会关闭冻结芯近似。可以在 method 块中覆盖这一设置，例如使用 `%method frozencore fc_electrons end`。

-   目前只对单点能实现了外推，尚不支持梯度外推，因此不能用这一流程优化几何结构。

-   采用外推时，必须使用非常严格的 SCF 收敛标准。对于开壳层方法，还需格外谨慎。

所得结果如下：

```orca
Alpha(2/3)     :  4.420 (SCF Extrapolation)
Beta(2/3)      :  2.460 (correlation extrapolation)

SCF energy with basis cc-pVDZ:            -76.026430944
SCF energy with basis cc-pVTZ:            -76.056728252
Extrapolated CBS SCF energy (2/3) :       -76.066581429 (-0.009853177) 

MDCI energy with basis cc-pVDZ:             -0.214591061
MDCI energy with basis cc-pVTZ:             -0.275383015
Extrapolated CBS correlation energy (2/3) : -0.310905962 (-0.035522947)

Estimated CBS total energy (2/3) :          -76.377487391
```

可见，总能量的误差确实大幅减小。再来看更严格的 3/4 外推：

```orca
Alpha(3/4)     :  5.460 (SCF Extrapolation)
Beta(3/4)      :  3.050 (correlation extrapolation)

SCF energy with basis cc-pVTZ:              -76.056728252
SCF energy with basis cc-pVQZ:              -76.064381269
Extrapolated CBS SCF energy (3/4) :         -76.066687152 (-0.002305884) 

MDCI energy with basis cc-pVTZ:              -0.275383016
MDCI energy with basis cc-pVQZ:              -0.295324345
Extrapolated CBS correlation energy (3/4) :  -0.309520368 (-0.014196023)

Estimated CBS total energy (3/4) :           -76.376207520
```

根据我们的经验，ANO 基组与 cc 系列基组的外推表现相似。因此，使用 `Extrapolate(3,ANO) ` 重复整个计算，可得：

```orca
Estimated CBS total energy (2/3) :           -76.377652792
Estimated CBS total energy (3/4) :           -76.376983433
```

对于 3/4 外推，该结果与估算的 CCSD(T) 基组极限能量相差不到 1 mEh；对于 2/3 外推，偏差也在 2 mEh 以内。

对于较大的分子，计算瓶颈是采用较大基组进行的 CCSD(T) 计算。为避免这一代价高昂甚至无法承受的步骤，可以按下式估计基组极限下的 CCSD(T) 能量：

$$E_{\mathrm{corr} }^{(\mathrm{CCSD(T) };Y) } \approx E_{\mathrm{corr} }^{(\mathrm{CCSD(T) };X) } + E_{\mathrm{corr} }^{(\mathrm{MP2};\infty) } - E_{\mathrm{corr} }^{(\mathrm{MP2};X) }
 $$ (eq:3)

这里假定 MP2 和 CCSD(T) 的基组依赖性相近。随后可以照前述方式外推。另一种常规做法是直接采用下式，Hobza 及其合作者已广泛使用这一方法：

$$E_{\mathrm{total} }^{(\mathrm{CCSD(T) };\mathrm{CBS}) } \approx E_{\mathrm{SCF} }^{(Y) } + E_{\mathrm{corr} }^{(\mathrm{CCSD(T) };X) } + E_{\mathrm{corr} }^{(\mathrm{MP2};\infty) } - E_{\mathrm{corr} }^{(\mathrm{MP2};X) }
 $$ (eq:4)

相应的关键词为：

```orcainput
! ExtrapolateEP2(2/3,ANO,MP2) TightSCF Conv Bohrs
* int 0 1
O 0 0 0  0 0 0
H 1 0 0  1.81975 0 0
H 1 2 0  1.81975 105.237 0
*
```

输出如下：

```orca
Alpha     :  5.410 (SCF Extrapolation)
Beta      :  2.430 (correlation extrapolation)

SCF energy with basis ano-pVDZ:              -76.059178452
SCF energy with basis ano-pVTZ:              -76.064774379
Extrapolated CBS SCF energy :                -76.065995735 (-0.001221356) 

MP2 energy with basis ano-pVDZ:               -0.219202871
MP2 energy with basis ano-pVTZ:               -0.267058634
Extrapolated CBS correlation energy :         -0.295568604 (-0.028509970)

CCSD(T) correlation energy with basis ano-pVDZ: -0.229478341
CCSD(T) - MP2 energy with basis ano-pVDZ:       -0.010275470

Estimated CBS total energy :                   -76.371839809
```

所估计的相关能相当接近基组极限，偏差在 3 mEh 以内。
the basis set limit.

使用 `ExtrapolateEP2(n/m,bas,[method, method-details]) ` 关键词可将上述方法推广：原则上，可以用其他可用的电子相关方法代替 MP2，详见文献 {cite}`liakos2012jphyschema`。可选参数 `method` 可取 MP2 或 DLPNO-CCSD(T)，默认为后者。若使用 DLPNO-CCSD(T)，可在 `method-details` 中请求 `LoosePNO`、`NormalPNO` 或 `TightPNO`。

$$E_{\mathrm{corr} }^{(\mathrm{CCSD(T) };CBS) } \approx E_{\mathrm{corr} }^{(\mathrm{CCSD(T) };X) } + E_{\mathrm{corr} }^{(\mathrm{M};CBS) }(X,X+1) - E_{\mathrm{corr} }^{(\mathrm{M};X) }
 $$ (eq:5)

这里 M 表示所选用的电子相关方法。仍以上述水分子为例，用 DLPNO-CCSD(T)（目前的默认方法）代替 MP2 时，输入如下：

```orcainput
! ExtrapolateEP2(2/3,cc,DLPNO-CCSD(T)) TightSCF Conv Bohrs
* int 0 1
O 0 0 0  0 0 0
H 1 0 0  1.81975 0 0
H 1 2 0  1.81975 105.237 0
*
```

相应的输出为：

```orca
Alpha     :  4.420 (SCF Extrapolation)
Beta      :  2.460 (correlation extrapolation)

SCF energy with basis cc-pVDZ:              -76.026430944
SCF energy with basis cc-pVTZ:              -76.056728252
Extrapolated CBS SCF energy :               -76.066581429 (-0.009853177) 

MDCI energy with basis cc-pVDZ:              -0.214429497
MDCI energy with basis cc-pVTZ:              -0.275299699
Extrapolated CBS correlation energy :        -0.310868368 (-0.035568670)

CCSD(T) correlation energy with basis cc-pVDZ: -0.214548320
CCSD(T) - MDCI energy with basis cc-pVDZ:      -0.000118824

Estimated CBS total energy :                  -76.377568621
```

这一结果与基组极限相差不到 2 mEh。最后，研究表明 {cite}`liakos2012jphyschema`，对于开销较低的方法 M，用基数 $X+1$ 和 $X+2$ 外推，比用 $X$ 和 $X+1$ 外推效果更好。

$$E_{\mathrm{corr} }^{(\mathrm{CCSD(T) };CBS) } \approx E_{\mathrm{corr} }^{(\mathrm{CCSD(T) };X) } + E_{\mathrm{corr} }^{(\mathrm{M};CBS) }(X+1,X+2) - E_{\mathrm{corr} }^{(\mathrm{M};X) }
 $$ (eq:6)

可通过 `ExtrapolateEP3(bas,[method,method-details]) ` 关键词进行这一计算：

```orca
! ExtrapolateEP3(CC) TightSCF Conv Bohrs
```

相应的输出为：

```orca
Alpha     :  5.460 (SCF Extrapolation)
Beta      :  3.050 (correlation extrapolation)

SCF energy with basis cc-pVDZ:               -76.026430944
SCF energy with basis cc-pVTZ:               -76.056728252
SCF energy with basis cc-pVQZ:               -76.064381269
Extrapolated CBS SCF energy :                -76.066687152 (-0.002305884) 

MDCI energy with basis cc-pVDZ:               -0.214429497
MDCI energy with basis cc-pVTZ:               -0.275299699
MDCI energy with basis cc-pVQZ:               -0.295229871
Extrapolated CBS correlation energy :         -0.309417951 (-0.014188080)

CCSD(T) correlation energy with basis cc-pVDZ: -0.214548319
CCSD(T) - MDCI energy with basis cc-pVDZ:      -0.000118822

Estimated CBS total energy :                  -76.376223926
```

对于 ExtrapolateEP2 和 ExtrapolateEP3 关键词，默认的低成本方法是采用 `NormalPNO` 阈值的 DLPNO-CCSD(T)。也可选用 MP2，或采用 `LoosePNO` 或 `TightPNO` 设置的 DLPNO-CCSD(T)。


```{index} 分子内簇方法
```
(sec:modelchemistries.mdci.cim)=
## 分子内簇方法（CIM）

分子内簇（CIM）方法是 Li 及其合作者于 2002 年提出的一种线性标度局域相关方法。{cite}`CIM2002` 近年，Li、Piecuch、Kállay 等研究组进一步改进了这一方法。{cite}`CIM2006,CIM2009,CIM2011,CIM2014,CIM2018` CIM 的思路源于 Förner 及其合作者早期提出的局域相关方法。{cite}`CIM1985` 闭壳层分子的总相关能可写成各个占据局域分子轨道（LMO）相关能之和。

$$E_\text{corr}=\sum\limits_{i}^{occ}{E_{i} }=\sum\limits_{i}^{occ}{\frac{1}{4}\sum\limits_{j,ab} { \langle ij||ab\rangle } T_{ab}^{ij} }
$$ (eqn:4)

每个占据 LMO 仅与邻近的占据 LMO 和虚分子轨道相关。因此，要重现某个占据 LMO 的相关能，只需在相关计算中纳入一部分占据和虚 LMO。通过在不同子体系内计算，即可得到全部 LMO 的相关能，无需对整个分子进行相关计算。

ORCA 的 CIM 实现以 Guo 及其合作者提出的算法为基础，并作了几处改进。{cite}`CIM2014,CIM2018`
1. 为避免在实空间按距离截断，算法采用微分重叠积分（DOI）作为筛选依据。CIM 方法仅用一个参数 CIMTHRESH 控制 CIM 子体系的构建。如果 LMO *i* 与 LMO *j* 之间的 DOI 大于 CIMTHRESH，就将 LMO *j* 纳入 *i* 的分子轨道域。将 *i* 附近所有满足条件的 LMO 纳入后，即得到分子轨道 *i* 的子体系。CIMTHRESH 的默认值为 0.001。如需更高精度，必须收紧 CIMTHRESH。

2. 自 ORCA 4.1 起，算法也考虑先前忽略的 LMO *i* 与其分子轨道域外各 LMO 之间的相关作用，并利用偶极矩积分近似估算这些弱相关。该校正显著改善了 CIM 对三维蛋白质体系的计算结果，可恢复约 99.8% 的相关能。

CIM 可调用不同的单参考相关方法计算子体系。ORCA 提供 CIM-RI-MP2、CIM-CCSD(T)、CIM-DLPNO-MP2 和 CIM-DLPNO-CCSD(T)。已有研究表明，CIM-RI-MP2 和 CIM-DLPNO-CCSD(T) 能够高效、准确地计算含数千个原子的超大分子的相关能。{cite}`CIM2018`\
在 ORCA 中使用 CIM 很简单。CIM-RI-MP2 的输入如下：

```orcainput
#
# CIM-RI-MP2 calculation
#
! RI-MP2 cc-pVDZ cc-pVDZ/C CIM
%CIM
  CIMTHRESH 0.0005  # Default value is 0.001
end

* xyzfile 0 1 CIM.xyz
```

CIM-DLPNO-CCSD(T) 的输入如下：

```orcainput
#
# CIM-DLPNO-CCSD calculation
#
! DLPNO-CCSD(T) cc-pVDZ  cc-pVDZ/C CIM
* xyzfile 0 1 CIM.xyz
```

CIM 的并行效率已显著提高。{cite}`CIM2018` 除构建轨道域时的少数子步骤外，CIM 算法均可达到很高的并行效率。由于所采用的并行策略，自 ORCA 4.1 起，并行版本不再支持 Windows 平台。未来也将把 CIM 从闭壳层体系推广到开壳层（多参考）体系。

```{index} DLPNO, DLPNO; 局域相关
```
(sec:modelchemistries.mdci.localcorrelation)=
## 局域相关（DLPNO）

ORCA 提供了功能强大的“基于域的局域对自然轨道”（DLPNO）近似，{cite}`riplinger2013dlpno-ccsd` 它是“局域对自然轨道”（LPNO）拟设的推广。{cite}`neese2009chem,neese2009acc,neese2009lpno-cepa,hansen2011chem` 这些方法通过一系列可控近似，将计算效率提高数个数量级，同时使结果尽可能接近正则耦合簇计算结果。此类计算通常可恢复正则相关能的 99.8% 至 99.9%。还可进一步提高精度，但所需的计算代价最终会大幅增加。采用默认截断阈值时，对于绝大多数具有化学意义的能量差，与同一基组下的正则计算结果相比，误差小于 1 kcal/mol。

自 ORCA 6.0 起，程序不再支持 LPNO 各变体，因为其中若干步骤具有较高的计算标度（最高达 $N^5$），而 DLPNO 具有线性标度，精度也相近。{numref}`fig:modelchemistries.mdci.localcorrelation.dlpno-scaling` 比较了 LPNO-CCSD 与 DLPNO-CCSD。几乎在所有情况下，DLPNO-CCSD 的速度都不低于 LPNO-CCSD。对于超过约 60 个原子的分子，其优势尤为明显。我们在 2013 年的第二篇论文中加入了三激发校正。如 {numref}`fig:modelchemistries.mdci.localcorrelation.dlpno-scaling` 的 (a) 图所示，该校正呈现完全线性的标度。对于大体系，它仅使 DLPNO-CCSD 计算耗时增加约 10%–20%，因此凡是能够完成 DLPNO-CCSD 计算的体系，都可以加入这一校正。自 2016 年起，整个 DLPNO-CCSD(T) 算法均已实现线性标度。由 {numref}`fig:modelchemistries.mdci.localcorrelation.dlpno-scaling` 的 (b) 图可见，当体系达到约 300 个原子时，线性标度算法相对于 DLPNO2013-CCSD(T) 的改进开始变得显著。

(fig:modelchemistries.mdci.localcorrelation.dlpno-scaling)=
:::{subfigure} AB
:subcaptions: below
:class-grid: outline

![(a) DLPNO2013 的计算标度](../../images/DLPNO-Scaling1.*)
![(b) DLPNO 的计算标度](../../images/DLPNO-Scaling2.*)

a) 正则 CCSD、LPNO-CCSD 和 DLPNO2013-CCSD(T) 方法的计算标度。图中只有 DLPNO2013-CCSD 和 DLPNO2013-CCSD(T) 能用于大分子。体系达到约 60 个原子时，DLPNO2013-CCSD 相对于 LPNO-CCSD 的优势才显现出来。
b) DLPNO2013-CCSD(T)、DLPNO-CCSD(T) 以及采用 RIJCOSX 的 RHF 的计算标度。图中只有 DLPNO-CCSD(T) 能用于真正的大分子。它比 DLPNO2013 版本更快，其耗时曲线甚至在约 400 个原子处与 RHF 相交。

:::

2013 年，借助 DLPNO-CCSD(T) 方法，人们首次对完整蛋白质进行了 CCSD(T) 水平的计算（含 650 多个原子的 Crambin，见 {numref}`fig:modelchemistries.mdci.localcorrelation.dlpno-crambin`）。在单个 CPU 上使用双 ζ 基组时，DLPNO2013-CCSD(T) 约需 4 周，而 DLPNO-CCSD(T) 仅需约 4 天。使用 DLPNO-CCSD(T)，即使采用三 ζ 基组，也能在合理时间内完成计算，在 4 个 CPU 上耗时 2 周。

(fig:modelchemistries.mdci.localcorrelation.dlpno-crambin)=
```{figure} ../../images/DLPNO-Crambin.*

Crambin 蛋白质的结构。这是首个采用 CCSD(T) 水平的从头算方法研究的蛋白质。
```

LPNO 和 DLPNO 的实现都与 RI 近似密切相关，因此计算时*必须*指定拟合基组。选取原则与 RI-MP2 相同：针对 MP2 优化的辅助基组也适用于 PNO 计算。同一个作业可以指定多套辅助基组，程序会将它们正确分配给相应的计算步骤。

以下原创研究论文详细阐述了 LPNO 和 DLPNO 方法的理论：

-   F. Neese, A. Hansen, D. G. Liakos：利用截断的对自然轨道基组对单、双激发耦合簇方法作高效而准确的局域近似。{cite}`neese2009chem`

-   F. Neese, A. Hansen, F. Wennmohs, S. Grimme：利用耦合电子对模型进行高精度理论化学计算。{cite}`neese2009acc`

-   F. Neese, F. Wennmohs, A. Hansen：耦合电子对方法的高效、准确局域近似——重新启用对自然轨道方法的尝试。{cite}`neese2009lpno-cepa`

-   D. G. Liakos, A. Hansen, F. Neese：采用局域对自然轨道耦合对方法和耦合簇方法的并行实现研究分子间弱相互作用。{cite}`liakos2011openshell-pno`

-   A. Hansen, D. G. Liakos, F. Neese：利用对自然轨道处理高自旋开壳层分子的高效、准确的局域单参考相关方法。{cite}`hansen2011chem`

-   C. Riplinger, F. Neese：一种基于对自然轨道的高效、近线性标度局域耦合簇方法。{cite}`riplinger2013dlpno-ccsd`

-   C. Riplinger, B. Sandhoefer, A. Hansen, F. Neese：采用对自然轨道的局域耦合簇计算中的自然三激发。{cite}`riplinger2013dlpno-t`

-   C. Riplinger, P. Pinski, U. Becker, E. F. Valeev, F. Neese：稀疏映射——降低电子结构方法计算标度的系统框架。II. 基于域的线性标度对自然轨道耦合簇理论。{cite}`riplinger2016ldlpno-ccsd-t`

-   D. Datta, S. Kossmann, F. Neese：利用基于域的局域对自然轨道耦合簇理论的解析能量导数计算一阶分子性质。{cite}`datta2016dlpno-ccsd-lambda`

-   M. Saitow, U. Becker, C. Riplinger, E. F. Valeev, F. Neese：一种新的线性标度、高效而准确的开壳层理论——基于域的对自然轨道单、双激发耦合簇理论。{cite}`saitow2016odlpno-ccsd`
    
-   Y. Guo, C. Riplinger, U. Becker, D.G. Liakos, Y. Minenkov, L. Cavallo 和 F. Neese：基于域的局域对自然轨道单、双激发耦合簇方法（DLPNO-CCSD(T)）的改进线性标度微扰三激发校正。{cite}`Guo_DLPNO(T1)_2018`

因此，这里只介绍这些方法的几个主要设计原则和特点：

1.   任何分子的相关能都可以写成各电子对相关能之和。每个电子对由参考行列式中一对占据轨道的内部指标（$ij$）标记。如果轨道（$i$）和（$j$）经过局域化，电子对相关能 $\epsilon_{ij}$ 就会随距离迅速衰减。通常，轨道（$i$）和（$j$）之间每多隔一个化学键，电子对相关能就减小约一个数量级。因此，只要能合理估算电子对相关能，并选取适当的截断阈值，就能从高水平计算中排除许多电子对。对相关能有显著贡献的电子对数目仅随体系大小线性增长。

2.   估算电子对相关能的自然选择是二阶多体微扰理论（MP2）。然而，正则 MP2 的计算量随分子大小的五次方增长，从理论和计算角度看都缺乏吸引力。RI-MP2 的计算量前因子很小，因此可在相当大的体系范围内以较低成本估算电子对相关能。不过，采用局域化内部轨道时，必须将 MP2 能量表达式改写成线性方程组。另一种做法是将正则虚轨道与局域化内部轨道结合，并忽略纯内部 Fock 矩阵元 F($i$,$k$) 和 F($k$,$j$) 产生的耦合项。这样得到的近似相当合理，在 ORCA 中称为“半正则 MP2”。早期的 LPNO 方法用它生成初猜，但对 DLPNO 而言，这种方法同样缺乏吸引力。

3.   DLPNO 构造初猜的方法更为精细。虚空间由投影原子轨道（PAO）张成。每个局域内部轨道（$i$）都对应一个原子域，电子对（$ij$）则对应两个轨道（$i$）和（$j$）的原子域的并集。PAO 按这些域分配。采用“半局域”近似，可以很好地逼近半正则 MP2 能量，且计算量呈线性标度。将这些方程迭代至自洽以消去耦合项 F($i$,$k$) 和 F($k$,$j$)，即可得到完整的局域 MP2 方法（LMP2 或 L-MP2）。只要域足够大，就能以任意精度逼近正则 MP2 能量，同时保持计算资源需求的线性标度。这是 DLPNO 默认采用的方法。

4.   高自旋开壳层 DLPNO 基本沿用闭壳层版本的策略，从而以与闭壳层理论一致的方式高效生成开壳层 PNO。在开发 UHF-LPNO-CCSD 时，我们发现，用非限制性 MP2（UMP2）定义开壳层 PNO 会带来几个问题：（1）对于 $\alpha$-$\alpha$ 电子对，无法定义 $\beta$ 自旋轨道的 PNO，反之亦然；（2）无法为单占轨道恰当地定义对角 PNO；（3）在闭壳层极限下，所得 PNO 空间与闭壳层 LPNO 框架下的 PNO 空间并不相同。然而，要在 LPNO 基中编程实现非限制性 CCSD 的全部项，就需要这些 PNO。因此，UHF-LPNO-CCSD 的实现省略了若干项，这些项在许多情况下对相关能的贡献较小。由此，即使在闭壳层极限下，UHF-LPNO-CCSD 与 RHF-LPNO-CCSD 的结果也不完全相同。此外，依据半正则 UMP2 的电子对能量筛选弱对，有时会使闭壳层态与开壳层态受到不够均衡的处理，导致反应能误差较大。为解决这些问题，高自旋开壳层 DLPNO-CCSD 在半正则 NEVPT2 框架中生成 PNO，该方法在闭壳层极限下平滑趋近相应的 RHF-MP2 方法。自 ORCA 4.0 起提供的开壳层 DLPNO-CCSD 包含完整的开壳层 CCSD 方程组，是 RHF-DLPNO-CCSD 的自然推广。

5.   要获得高效的局域电子结构方法，仅凭截断参数（ORCA 中称为 $T_\mathrm{CutPairs}$）筛选电子对还不够。Pulay 最初提出，将从内部轨道（$i$）和（$j$）出发的激发限制在轨道对（$ij$）对应的域内。这一方案效果良好，Werner、Schütz 及其合作者经过多年工作已使其实现臻于完善。{cite}`WernerSchuetzCCSD,WernerSchuetzT,schutz2003linear,schutz2002new` 然而，为了恢复至少 99.9% 的正则相关能，必须选用较大的域，因而此类计算的前因子较大。

6.   因此，ORCA 开发者转而采用 Meyer、Kutzelnigg、Staemmler 及其合作者在 20 世纪 70 年代初成功运用的“对自然轨道”（PNO）方法。{cite}`meyer1971ionization,ahlrichs1975pno,meyer1973pno,werner1976pno` Loewdin 在 1955 年的奠基性论文中指出，就虚空间所含单粒子函数的数目而言，自然轨道（单粒子密度矩阵的本征函数）能使相关波函数以最快的速度收敛。大量研究已证明，近似自然轨道在这方面几乎与真正的自然轨道同样有效，而求得后者需要知道精确波函数。对多粒子体系作近似相关处理时，采用整个体系的近似自然轨道成效有限，但对自然轨道的效果则很好。England 及其合作者最早提出将对自然轨道用作相关计算的基，当时称之为“赝自然轨道”。Meyer 在其开创性工作中一直沿用这一名称。

7.   PNO 是给定电子对的近似自然轨道。要生成 PNO，需构造该电子对的单粒子密度矩阵 $D_{ij}$。其本征函数即为 PNO，相应的本征值为 PNO 占据数。构造方式有很多种，所得 PNO 集会略有差异。一种实用而自然的近似是用 MP2 振幅以期望值的形式构造该密度，即采用“未弛豫”MP2 密度。随后用第二个阈值（在 ORCA 中为 $T_\mathrm{CutPNO}$）决定计算纳入哪些 PNO。占据数 $< T_\mathrm{CutPNO}$ 的 PNO 将被忽略。

8.   属于同一电子对的 PNO 构成一组正交归一轨道。属于不同电子对的 PNO 则不满足这种正交归一关系，彼此存在重叠。由于 PNO 始终与所有占据轨道正交，这种非正交性带来的困难比预想的少。实际上，基于 PNO 的相关计算方程与正则方程的复杂程度几乎相同。

9.   这些电子对密度有一个优点：当电子对的相互作用减弱时，对密度也随之减小，因此只需极少数 PNO 即可描述弱对的相关效应。这样得到的波函数 PNO 展开极为紧凑，需要考虑的显著激发振幅数目仅随体系大小线性增长。

10.  PNO 的一大特点是能“自适应”于所要描述的相关效应。物理上需要多大程度的离域，它们就可以离域到什么程度，无需预先假定其空间位置。当然，PNO 与它们所描述的相关内部轨道分布在同一空间区域，否则就不会对相关能产生贡献。

11.  在迭代局域 MP2 中，首先根据半正则振幅，以 `TCutPNO` $\times$ `LMP2ScaleTCutPNO` 为截断阈值，构造一组用于 MP2 计算的 PNO。所得 PNO 空间的大小应与 DLPNO-MP2 相当。迭代收敛后，从这一较大 PNO 基中的局域 MP2 迭代振幅生成一组较小的 PNO，用于表示 CCSD 双激发振幅。单激发振幅所需的 PNO 截断必须保守得多，因此始终使用半正则 MP2 振幅生成这部分 PNO。

12.  利用上述特点，可以选取足够宽的域，用域内的 PAO 和辅助拟合函数（用于 RI 近似）展开 PNO。在 ORCA 中，第三个重要的截断参数 $T_\mathrm{CutMKN}$ 控制这一步。这构成了 DLPNO 方法的基础。在早期的 LPNO 方法中，PNO 按正则虚轨道展开，$T_\mathrm{CutMKN}$ 仅用于 PNO 的局域拟合。在线性标度 DLPNO 实现中，用 PAO 展开 PNO 时所取的域由 $T_\mathrm{CutDO}$ 控制。

13.  PNO 展开的显著优势在于，随着基组趋于完备，PNO 将收敛到一组明确定义的轨道。因此，扩大轨道基组时，每个电子对所需的 PNO 数目仅略有增加。换言之，采用大基组进行相关计算的成本并不会比小基组高出很多。因此，基组越大，PNO 相对于正则计算的优势就越明显。这一点尤为重要，因为有意义的相关计算需要足够大且灵活的基组。

14.  综上，DLPNO 和 LPNO 计算仅由三个含义明确的截断参数控制：a）$T_\mathrm{CutPairs}$ 决定哪些电子对参与耦合对或耦合簇迭代；b）$T_\mathrm{CutPNO}$ 决定给定电子对保留多少个 PNO；c）$T_\mathrm{CutMKN}$ 决定展开 PNO 的域有多大。对于线性标度 DLPNO 计算，域大小由 $T_\mathrm{CutDO}$ 控制。

15.  截断必然会给结果引入一定误差。不过，有了 LMP2 结果，就可以补偿 $T_\mathrm{CutPairs}$ 和 $T_\mathrm{CutPNO}$ 引起的误差。ORCA 将这项校正加到最终相关能中，使结果十分接近正则值（达到 mEh 或更高精度）。对于 $T_\mathrm{CutMKN}$，最好选用保守值；取 1e$-$3 至 1e$-$4 时，域的大小约为 20–30 个原子，足以进行准确计算。

16.  请注意，LPNO 和 DLPNO 方法均未引入实空间截断。我们在方法开发中有意避免这样做，坚持以波函数或能量参数为依据进行所有截断。我们认为，这种做法最为客观，无需引入“化学直觉”或任何先入之见。

17.  DLPNO 采用一种高效的筛选机制。首先用多极展开估算电子对相关能，该步骤具有二次标度，但速度极快，即使对整个蛋白质也只需数秒。只有当估算值足够大时，才考虑用 LMP2 处理该电子对。对于能量贡献为 1e$-$6 Eh 或更小的电子对，偶极–偶极估算通常已能给出很好的描述。具体而言，估算能量 $< 0.01 \times T_\mathrm{CutPairs}$ 的电子对会被剔除，其多极估算能量之和则加到最终相关能中。即使对大分子，这些校正往往也极小，对能量影响甚微。多极估算的重要作用在于保证 MP2 处理具有线性标度。在 ORCA 或 DLPNO 的术语中，随后未通过电子对预筛选的电子对称为“弱对”。它们在三激发校正的计算中仍然起作用。

18.  三激发贡献的计算较为复杂，而且由于 (T) 贡献本身就是微扰量，没有另一个可供使用的微扰估算值。尽管 (T) 贡献远小于 CCSD 相关能，各种局域近似和 PNO 近似引入的误差仍可能相当显著。我们发现，要得到足够准确的结果，还必须纳入至少含一个 LMP2“弱对”的三激发，并对弱对采用其 LMP2 振幅。
    
### 基本用法

DLPNO 方法使用简单，用户只需留意少数细节：

```orca
# Local Pair Natural Orbital Test
! cc-pVTZ cc-pVTZ/C DLPNO-CCSD TightSCF
%maxcore 2000

# these are the default values - they need not to be touched!
%mdci  TCutPNO   3.33e-7   # cutoff for PNO occupation numbers. This
                           # is the main truncation parameter
       TCutPairs 1e-4  # cut-off for estimated pair correlation energies.
                       # This exploits the locality in the internal space
       TCutMKN   1e-3  # this is a technical parameter here that controls
                       # the domain size for the local fit to the PNOs.
		       # It is conservative.
       end

* xyz 0 1
... (coordinates)
*
```

LPNO 方法的用法原先与相应的正则方法完全相同。LPNO 的设计目标是重现正则计算结果，包括基组重叠误差（BSSE），因此不宜将其视为新的模型化学。相比之下，基于域的局域相关方法确实构成了一种新的模型化学，其性质与原方法有所不同。

某些情况下可能需要调整计算精度。通过广泛的基准测试，我们确定了几套合理的默认参数，可在简单输入行中通过 `LoosePNO`、`NormalPNO` 和 `TightPNO` 关键词选用。{cite}`liakos2015pno-defaults`

推荐按下例使用这些关键词控制 DLPNO 计算精度。通常不建议在指定关键词后再手动更改各项阈值。

```orca
# Tight settings for increased accuracy, e.g. when investigating
# weak interactions or conformational equilibria
! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T) TightPNO TightSCF

# OR: Default settings (no need to give NormalPNO explicitly)
# Useful for general thermochemistry
! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T) NormalPNO TightSCF

# OR: Loose settings for rapid estimates
! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T) LoosePNO TightSCF

%maxcore 2000

* xyz 0 1
... (coordinates)
*
```

自 ORCA 4.0 起，默认 DLPNO 算法采用文献 {cite}`riplinger2016ldlpno-ccsd-t` 所述的线性标度实现。为便于比较，仍可将 DLPNO- 前缀换成 DLPNO2013 前缀，调用文献 {cite}`riplinger2013dlpno-ccsd` 和 {cite}`riplinger2013dlpno-t` 中最初的 DLPNO 实现。

```orca
# DLPNO-CCSD(T) calculation using the 2013 implementation
! cc-pVTZ cc-pVTZ/C DLPNO2013-CCSD(T)

# DLPNO-CCSD(T) calculation using the linear-scaling implementation
! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T)

* xyz 0 1
... (coordinates)
*
```

直至 ORCA 4.0，DLPNO-CCSD 的微扰三激发校正均采用“半正则”近似。结果表明，该近似对大多数体系都很准确。不过，在少数情况下（尤其是 HOMO–LUMO 能隙较小时），即使 DLPNO-CCSD 本身仍很准确，半正则近似也可能引入较大误差。为提高微扰三激发校正的精度，自 4.1 版起，程序提供了改进的方法 DLPNO-CCSD(T1)。{cite}`Guo_DLPNO(T1)_2018` 在 DLPNO-CCSD(T1) 中，三激发振幅通过迭代求得，因此能更准确地重现正则 (T) 能量。

这里需要区分 ORCA 输入文件与论文中的命名。输入中，DLPNO-CCSD(T) 调用半正则微扰三激发校正，DLPNO-CCSD(T1) 调用改进的迭代近似。我们近期的论文 {cite}`Guo_DLPNO(T1)_2018` 则将半正则微扰三激发校正称为 DLPNO-CCSD(T0)，将改进的迭代方法称为 DLPNO-CCSD(T)。以下输入示例对 DLPNO-CCSD 施加改进的迭代微扰三激发校正：

```orca
# DLPNO-CCSD(T1) calculation using the iterative triples correction
! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)

%mdci
      TNOSCALES  10.0 #TNO truncation scale for strong triples,
                      # TNOSCALES*TCutTNO. Default setting is 10.0 
      TNOSCALEW 100.0 #TNO truncation scale for weak triples,
                      # TNOSCALEW*TCutTNO Default setting is 100.0
      TriTolE    1e-4 #(T) energy convergence tolerance
                      # Default setting is 1e-4
%end
* xyz 0 1
... (coordinates)
*
```

自 ORCA 4.2 起，开壳层 DLPNO-CCSD 也可采用改进的迭代微扰三激发校正。开壳层 DLPNO-CCSD(T) 使用的关键词与闭壳层相同。

自 ORCA 4.0 起，程序在 2016 版 RHF-DLPNO-CCSD 的算法框架上实现了高自旋开壳层 DLPNO-CISD/QCISD/CCSD。现行的 UHF-DLPNO-CCSD 是 UHF-LPNO-CCSD 的后继方法，也是 RHF-DLPNO-CCSD 的自然推广。新开发的 UHF-DLPNO 与 UHF-LPNO 有一个显著区别：用于闭壳层体系时，UHF-DLPNO 给出与 RHF 版本完全相同的结果，而 UHF-LPNO 不具备这一性质。程序用法很简单，如下所示：

```orca
# (1) In case of ROHF reference
! ROHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

# (2) In case of UHF reference, the QROs are constructed first and used for
#     the open-shell DLPNO-CCSD computations
! UHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

# (3) In case that UKS is specified, the QROs are constructed first and used as
#     "unconverged" UHF orbitals for the open-shell DLPNO-CCSD computations.
#     This approach is useful when the converged UHF wavefunction is qualitatively
#     wrong but the UKS wavefunction is not
! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO
```

:::{note}

DLPNO-CISD/QCISD/CCSD 适用于闭壳层和高自旋开壳层体系，不适用于自旋极化体系，例如开壳层单重态或反铁磁耦合的过渡金属簇。以开壳层单重态 UHF/UKS 波函数为起点进行 DLPNO-CISD/QCISD/CCSD 计算，得到的结果会与相应的闭壳层单重态计算相似，因为 DLPNO 实际采用的是由准限制性轨道（QRO）构成的闭壳层行列式。对于其他自旋极化体系，计算结果同样可能出现定性错误。此时，采用 UHF-LPNO-CCSD 或 DLPNO-NEVPT2 更为合适。
:::

开壳层 DLPNO 与闭壳层 DLPNO-CCSD 使用相同的截断参数。与闭壳层版本一样，开壳层 DLPNO-CCSD 可恢复超过 99.9 $\%$ 的正则 CCSD 相关能。{numref}`fig:modelchemistries.mdci.localcorrelation.dlpno-scaling-2` 给出了三重态直链烷烃的 UHF-DLPNO-CCSD 和 RIJCOSX-UHF 计算耗时。

(fig:modelchemistries.mdci.localcorrelation.dlpno-scaling-2)=
```{figure} ../../images/DLPNO-triplet-alkane.*

对三重态直链烷烃（$C_{n}H_{\text{2n + 2}}$）采用 def2-TZVPP 基组及默认冻结芯设置时，RIJCOSX-UHF 和 UHF-DLPNO-CCSD 的计算耗时。计算在单个集群节点上使用 4 个 CPU 核和 128 GB 内存。
```

这些体系在一定程度上属于最有利于发挥 DLPNO 性能的理想情形，但对于其中较大的体系，前置的 RIJCOSX-UHF 显然是决定总耗时的步骤。在开壳层 DLPNO 实现中，单占分子轨道（SOMO）既纳入占据空间，在前置的积分变换步骤中也纳入 PNO 空间。因此，SOMO 越多，PNO 积分变换和 DLPNO-CCSD 迭代的计算量就可能越大。以下分别以三重态的 \[NiFe\] 氢化酶活性位点模型和高自旋态的放氧复合物（OEC）为例，见
图 [7](#fig:modelchemistries.mdci.localcorrelation.dlpno-hydro){reference-type="ref" reference="fig:modelchemistries.mdci.localcorrelation.dlpno-hydro"} 和图 [8](#fig:modelchemistries.mdci.localcorrelation.dlpno-OEC){reference-type="ref" reference="fig:modelchemistries.mdci.localcorrelation.dlpno-OEC"}。采用 def2-TZVPP 基组和
`NormalPNO` 设置时，在单个集群节点上使用 Xeon E5-2670 的 4 个 CPU 核，对 \[NiFe\] 氢化酶（{numref}`fig:modelchemistries.mdci.localcorrelation.dlpno-hydro`）进行一次单点计算约需 45 小时。
采用相同设置，OEC 化合物（{numref}`fig:modelchemistries.mdci.localcorrelation.dlpno-OEC`）的单点计算耗时 44 小时，尽管它的原子轨道（AO）基函数数目更少：氢化酶活性位点模型和 OEC 分别含有 4007 和 2606 个 AO 基函数。当体系含有超过 10 个 SOMO 时需格外谨慎，因为增加 SOMO 可能大幅增大计算量的前因子。此外，如果 SOMO 遍布整个分子骨架，各电子对的域可能完全无法截断，也就无法通过域截断获得加速。

(fig:modelchemistries.mdci.localcorrelation.dlpno-hydro)=
```{figure} ../../images/hydro_t.*

[NiFe] 氢化酶中包含第二配位层的 Ni-Fe 活性中心。整个模型由 180 个原子组成。
```

(fig:modelchemistries.mdci.localcorrelation.dlpno-OEC)=
```{figure} ../../images/oec.*

光系统 II 中处于 S${}_2$ 态的放氧复合物（OEC）模型，含 238 个原子。该 OEC 在高自旋态下共有 13 个 SOMO。
```

闭壳层 DLPNO-CCSD 已实现轨道未弛豫密度的计算，可据此解析计算多极矩、电场梯度等一阶性质。为高精度重现常规 CCSD 的未弛豫性质，可能需要使用比默认设置更严格的阈值。建议参阅文献 {cite}`datta2016dlpno-ccsd-lambda`。按通常方式请求计算未弛豫密度即可：

```orca
%MDCI Density Unrelaxed End
```

使用 (D)LPNO 方法时应注意以下几点：

-   DLPNO 和 LPNO 均必须采用 RI 近似，因此必须提供用于相关计算的拟合基组。

-   DLPNO-CCSD(T) 适用于闭壳层或高自旋开壳层体系。对开壳层体系进行 DLPNO 计算时，最好启用 UCO 选项。如果前置 SCF 收敛到破缺对称解，DLPNO-CCSD 的结果可能缺乏物理意义。

-   开壳层 DLPNO 定义开壳层 PNO 的策略与 LPNO 不同。这保证了在闭壳层极限下，其 PNO 空间趋于相应的闭壳层空间，而开壳层 LPNO 不具备这一性质。因此，在闭壳层极限下，开壳层 DLPNO 与 RHF 版本给出的相关能至少在小数点后三位内一致。开壳层体系也可使用记作 (T) 的微扰三激发校正。

-   以 QRO 构建的 Slater 行列式为参考，对开壳层体系进行正则或 DLPNO 计算时，应特别注意 QRO 的轨道能量。有时最高 SOMO 的能量会高于最低虚分子轨道（VMO），或者最高双占分子轨道（DOMO）的能量会高于最低 SOMO。在这些情况下，CEPA/QCISD/CCSD 迭代可能难以收敛，甚至发散。应首先检查电荷和自旋多重度是否正确。如果二者都正确，可能还需要更合适的起始轨道，也需要一点运气！除仔细选择起始轨道外（特别是当默认的 HF 轨道有严重自旋污染等定性缺陷时，可以改用 DFT 轨道），调整 `%mdci` 块中 DIIS 展开空间的最大维数（`MaxDIIS`）和能级移位（`LShift`）也可能在一定程度上改善收敛性。

-   闭壳层和开壳层体系均可使用 DLPNO-CCSD(T)-F12 和 DLPNO-CCSD(T1)-F12（迭代三激发）。这些方法在 DLPNO-CCSD(T) 相关能计算的基础上加入微扰 F12 校正。F12 部分与正则 RI-F12 方法一样采用 RI 近似（见 {ref}`sec:modelchemistries.mdci.expcorrelation`），因此应与 CC 和 F12 两部分均采用 RI 近似的方法比较。F12 校正仅占 DLPNO-CCSD(T)-F12 相关能总计算时间（不计 SCF）的很小一部分，通常为 10–30%。因此，F12 校正与原 DLPNO 方法具有相同的线性或近线性标度。此外，F12 步骤没有引入新的截断参数，保留了 DLPNO 方法的黑箱特性。强烈推荐 F12D 近似，其计算成本低于需要双重 RI 求和的 F12 方法。关键词为 DLPNO-CCSD(T)-F12D、DLPNO-CCSD(T)-F12、DLPNO-CCSD(T1)-F12D、DLPNO-CCSD(T1)-F12、DLPNO-CCSD-F12D 和 DLPNO-CCSD-F12。
    
-   用户可在 %mdci 块中调整三个阈值。（a）$T_\text{CutPNO}\hspace{-0.25mm}$ 控制每个电子对的 PNO 数目，是最关键的参数，默认值为 $3.33\times 10^{-7}$。（b）$T_\text{CutPairs}\hspace{-0.25mm}$ 控制以微扰估算筛选重要电子对的过程，默认值为 $10^{-4}$。（c）$T_\text{CutMKN}\hspace{-0.25mm}$ 是控制各电子对拟合基组大小的技术参数，默认值为 $10^{-3}$。这些默认值都较为保守，通常无需调整。DLPNO-CCSD 的所有截断均与这三个参数关联，其他截断设置几乎不需要改动（因此也没有逐一写入文档 :) ）。

-   需要调整精度时，首选 `LoosePNO/NormalPNO/TightPNO` 关键词。此外，`TightPNO` 会在生成 MP2 初猜时启用完整的迭代处理（DLPNO-MP2），其他设置则采用半正则 MP2 计算。{numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno` 和 {numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno-2013` 分别列出了当前（2016 年版）及早期（2013 年版）实现所用的阈值。

-   与所有使用截断的方法一样，得到的势能面接近光滑，但并非完全光滑。已有成功计算数值梯度的报道。

-   DLPNO 可与 RIJCOSX、RI-JK、ANO 基组及基组外推配合使用，也支持常规积分处理。

-   这些方法在大基组下表现出色。基于波函数的*从头算*方法要取得准确结果，需要使用大基组，此时 DLPNO 仍能保持高效率。这是高效开展计算化学应用的前提。

-   对 LPNO-CCSD 而言，约 1000 个基函数属于常规计算规模，约 1500 个基函数仍可计算，而 2000–2500 个基函数已是高性能计算机上的极限。DLPNO-CCSD 可以处理大得多的体系。两者几乎不存在效率交叉点：DLPNO-CCSD 基本上始终比 LPNO-CCSD 高效，从约 50 个原子起差距就很明显。截至本文撰写时，规模最大的 DLPNO-CCSD 计算包含 $>$ 1000 个原子和超过 20000 个基函数！

-   较大的主内存虽非必需，却能显著加快初始积分变换（由 %mdci 块中的 MaxCore 控制，见 {ref}`sec:modelchemistries.mdci.localcorrelation`）。

-   开壳层版本的计算成本约为相应闭壳层版本的两倍。

-   目前不提供解析梯度。

-   闭壳层 DLPNO-CCSD 可计算未弛豫密度，从而求得一阶性质。

以下异构化反应似乎尤其难用 DFT 准确描述，可作为示例：

(fig:modelchemistries.mdci.isomer-educt)=
```{figure} ../../images/65.*
```

异构化后生成：

(fig:modelchemistries.mdci.isomer-product)=
```{figure} ../../images/66.*
```

采用 def2-TZVP 基组（约 240 个基函数）所得的闭壳层计算结果如下：

(tab12)=
:::{table} 
| **方法** | **能量差（kcal/mol）** | **耗时（min）** |
|:------------|:--------------------------------:|:--------------:|
| CCSD(T)     |              -14.6               |      92.4      |
| CCSD        |              -18.0               |      55.3      |
| LPNO-CCSD   |              -18.6               |      20.0      |
| CEPA/1      |              -12.4               |      42.2      |
| LPNO-CEPA/1 |              -13.5               |      13.4      |
:::

这些结果体现了两点典型特征：（a）LPNO 方法与正则结果的差异在 1 kcal/mol 以内；（b）CEPA 比 CCSD 更接近 CCSD(T)。此例的加速比为 2–5，并不特别高，但计算规模也相当小。对更大的体系，LPNO 方法相对于相应正则方法的加速比可达 $>$ 100–1000 的量级。


```{index} DLPNO; PNO 的选择
```
(sec:modelchemistries.mdci.localcorrelation.selectpnos)=
### PNO 的选择

默认选取占据数大于 $T_\mathrm{CutPNO}$ 的所有 PNO。我们称之为**占据数判据**。

ORCA 7.0 新增两个判据，可更严格地选择 PNO，从而提高精度：

- **能量判据**：
  对每个电子对，比较采用 PNO 子集与采用完整 PAO 集计算的 LMP2 电子对相关能。逐一加入 PNO，直至前者与后者的比值超过阈值 $T_\mathrm{En}$。

  能量判据可单独使用（`Energy`），也可与占据数判据结合使用（`OccNum_En`）：
  ```orca
  %mdci
      PNOSelection   Energy
      TCutEn 0.99
      #PNOSelection   OccNum_En
  end
  ```

- **迹判据**：
  对每个电子对逐一加入 PNO，直至 PNO 子集的占据数之和与完整 PAO 集对应的占据数之和的比值超过阈值 $T_\mathrm{PNOTrace}$。
  迹判据只能与占据数判据和能量判据同时使用（`All`）：
  ```orca
  %mdci
      PNOSelection   All
      TCutEn 0.99
      TCutPNOTrace 0.99
  end
  ```

联用多个判据时，只要满足其中任意一个，就选取该 PNO。

为减少需要调整的输入参数，ORCA 7.0 提供了两个新的简单关键词（见 {numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno-2026`）：

- `NormalPNO/2026`
- `TightPNO/2026`

二者均结合上述三个选择判据（`PNOSelection All`），以提高精度。

:::{warning}
`NormalPNO/2026` 和 `TightPNO/2026` 均以迭代 MP2 初猜构造 PNO，开壳层计算目前尚不支持这种初猜。
因此，我们建议仅在闭壳层计算中使用 `*PNO/2026` 关键词。
:::

下面以 ISOL18 {cite}`sorathia2024pnoccsdt` 和 S66 {cite}`resac2011chem` 基准集的 CCSD(T) 相对能量为例，展示 `TightPNO/2026`（见 {numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno-2026`）带来的精度提升。

(fig:modelchemistries.mdci.localcorrelation.dlpno-2026-isol18)=
```{figure} ../../images/DLPNO-2026-ISOL18.*

采用 `TightPNO` 和 `TightPNO/2026` 时，DLPNO 对 CCSD(T)/cc-pVTZ 反应能的误差。
```

(fig:modelchemistries.mdci.localcorrelation.dlpno-2026-s66)=
```{figure} ../../images/DLPNO-2026-S66.*

采用 `TightPNO` 和 `TightPNO/2026` 时，DLPNO 对 CCSD(T)/haug-cc-pVTZ 非共价相互作用能的误差。
```

`*PNO/2026` 关键词的精度提升需要付出更高的计算代价。根据我们迄今的经验，DLPNO-CCSD(T) 计算的耗时为相应标准 `*PNO` 设置的 2 至 4 倍。

```{index} DLPNO; 关键词, TCutPairs, TCutPNO
```
(sec:modelchemistries.mdci.localcorrelation.keywords)=
### 关键词

除非研究十分特殊的问题，用户只需考虑调整 $T_\mathrm{CutPairs}$、$T_\mathrm{CutPNO}$ 和 $T_\mathrm{CutMKN}$ 三个阈值。
推荐通过指定 `TightPNO`、`NormalPNO` 或 `LoosePNO` 关键词控制计算精度，通常无需逐一修改截断阈值。

:::{tabularcolumns} \Y{0.16}\Y{0.13}\Y{0.13}\Y{0.14}\Y{0.13}\Y{0.18}\Y{0.13}
:::
(tab:modelchemistries.mdci.localcorrelation.keywords.dlpno)=
:::{flat-table} DLPNO 耦合簇方法的精度设置（当前版本）。
:header-rows: 1
:class: footnotesize

* - 设置
  - $T_\text{CutPairs}$
  - $T_\text{CutDO}$
  - $T_\text{CutPNO}$
  - $T_\text{CutMKN}$
  - MP2 电子对处理方式
  - 局域化方法
* - LoosePNO
  - $10^{-3}$
  - $2 \times 10^{-2}$
  - $1.00\times 10^{-6}$
  - $10^{-3}$
  - 半正则
  - AHFB
* - NormalPNO
  - $10^{-4}$
  - $1 \times 10^{-2}$
  - $3.33\times 10^{-7}$
  - $10^{-3}$
  - 完全迭代
  - AHFB
* - MediumPNO{cite}`hansen2023mediumpno`
  - $10^{-5}$
  - $1 \times 10^{-2}$
  - $3.33\times 10^{-7}$
  - $10^{-3}$
  - 完全迭代
  - IAOIBO
* - TightPNO
  - $10^{-5}$
  - $5 \times 10^{-3}$
  - $1.00\times 10^{-7}$
  - $10^{-3}$
  - 完全迭代
  - AHFB
* - VeryTightPNO
  - $10^{-6}$
  - $5 \times 10^{-3}$
  - $1.00\times 10^{-8}$
  - $10^{-4}$
  - 完全迭代
  - AHFB
:::

:::{tabularcolumns} \Y{0.16}\Y{0.10}\Y{0.10}\Y{0.13}\Y{0.10}\Y{0.10}\Y{0.13}\Y{0.08}\Y{0.10}
:::
(tab:modelchemistries.mdci.localcorrelation.keywords.dlpno-2026)=
:::{flat-table} 高精度 DLPNO 耦合簇关键词对应的附加设置。
:header-rows: 1
:class: footnotesize

* - 设置
  - 局域化方法
  - PNO 选择
  - $T_\text{CutPNOSingles}$
  - MP2 电子对处理方式
  - (T) 处理方式
  - $T_\text{ScaleMP2Pairs}$
  - $T_\text{En}$
  - $T_\text{PNOTrace}$
* - NormalPNO/2026
  - IAOIBO
  - All
  - $3.33 \times 10^{-10}$
  - 完全迭代
  - 迭代
  - 0.01
  - 0.990
  - 0.990
* - TightPNO/2026
  - IAOIBO
  - All
  - $1\times 10^{-10}$
  - 完全迭代
  - 迭代
  - 0.1
  - 0.997
  - 0.999
:::

:::{tabularcolumns} \Y{0.18}\Y{0.18}\Y{0.21}\Y{0.18}\Y{0.25}
:::
(tab:modelchemistries.mdci.localcorrelation.keywords.dlpno-2013)=
:::{flat-table} DLPNO 耦合簇方法的精度设置（已弃用的 2013 年版）。
:header-rows: 1
:class: footnotesize

* - 设置
  - $T_\text{CutPairs}$
  - $T_\text{CutPNO}$
  - $T_\text{CutMKN}$
  - MP2 电子对处理方式
* - LoosePNO
  - $10^{-3}$
  - $1.00\times 10^{-6}$
  - $10^{-3}$
  - 半正则
* - NormalPNO
  - $10^{-4}$
  - $3.33\times 10^{-7}$
  - $10^{-3}$
  - 半正则
* - TightPNO
  - $10^{-5}$
  - $1.00\times 10^{-7}$
  - $10^{-4}$
  - 完全迭代
:::

根据以上说明，即可理解下列 LPNO 和 DLPNO 计算中可调节的各项截断参数。

通常无需单独更改阈值。默认设置合理，在计算成本与精度之间取得了良好平衡。

```orca
%mdci TCutPairs        1e-4   # cut-off for the pair truncation
      TCutPNO       3.33e-7   # cut-off for the PNO truncation
      TCutDO           1e-2   # cut-off for the DLPNO domain construction
      TCutMKN          1e-3   # cut-off for the local fit
                              # for DLPNO2013: also domain construction
                              #   remaining options, tied to the three main
			      #   cut-offs, EXPERTS ONLY!
      PNOSelection   OccNum   # Options: OccNum (default), Energy, OccNum_En, All
      TCutEn 0.99             # cut-off for energy-criterion selection
      TCutPNOTrace 0.99       # cut-off for trace-criterion selection
      Localize         true   # flag for using localized orbitals
      LocMet           AHFB   # Localization method.
                              # Options: PM, FB, IAOIBO, IAOBOYS, NEWBOYS, AHFB
      LocTol           1e-6   # Absolute threshold for the localization procedure
                              # Automatically adjusted by default.
      LocTolRel        1e-8   # Relative threshold for the localization procedure
      LocMaxIter        128   # Maximum number of localization iterations
      LocRandom           1   # default, take random seed for any localization
                              # For internal orbitals: choose best of 32
			      # localizations. Switched off for AHFB
                          0   # take constant seed for any localization
			      # (for testing)
      LocNAttempts       np   # number of localization attempts
                              # default: number of processes, minimum 8, if 
                              # randomize true 1, if randomize false
                              # any number larger or equal np, if randomize true
                             
      PNONorm       MP2Norm   # default, old IEPANorm can also be used
                                (near identical results)
      NrMP2Pairs_Trip     1   # number of MP2 pairs to be included in the triples
                                calculation
      PAOOverlapThresh 1e-8   # generation of non-redundant PAOs from
                              # redundant ones
      UseFullLMP2Guess false  # Use iterative full LMP2 (for DLPNO)
      SinglesFockUsePNOs true # compute the Singles Fock matrix (SFM) in PNOs.
                              # DLPNO2013: default for SinglesFockUsePNOs is false,
                              #    by default RIJCOSX is used for the SFM, except
                              #    when RIJK is given. In that case the RIJK-SFM
			      #    is used.
      LMP2MaxIter        50   # max no of iterations in the MP2 equations
      LMP2TolE         1e-7   # LMP2 energy convergence tolerance
      LMP2TolR         5e-7   # LMP2 residual convergence tolerance
      LMP2ScaleTCutPNO        # PNO cutoff for LMP2 is: TCutPNO*LMP2ScaleTCutPNO
                              # Default: TCutPNO(DLPNO-MP2)/TCutPNO(DLPNO-CCSD)
                              # with respective TCutPNOs specific to
			      # Loose/Normal/TightPNO
      LMP2FCut         1e-5   # LMP2 neglect cut-off for
                                off-diagonal Fock matrix elements
      TCutTNO             0   # Cut-off for triples natural orbitals (0=automatic)
      TCutPNOSingles     -1   # -1= use 0.03*TCutPNO
      TCutPreScr         -1   # -1= use 0.01*TCutPairs for
                                multipole estimate based screening
      TCutDeloc         0.1   # delocalization threshold for specification
                                of extended domains.
                                Necessary because PAOs are not strictly localized
      TCutOSV          1e-6   # orbital specific virtuals used for pre-screening.
                                No critical
      TScaleMP2Pairs    0.1
      TScaleMKNStrong    10
      TScaleMKNWeak     100
```

对较大体系采用较严阈值时，磁盘读写可能成为 DLPNO 计算的瓶颈。如果 RAM 充足，将部分积分存储在内存中会有所帮助。使用以下设置：

```orca
%mdci 
     StorageType Shared
end
```

ORCA 将尝试把某些频繁使用的积分存入共享内存。内存不足时，ORCA 会转为使用磁盘存储。**注意：** 此设置仅在所有进程均位于同一节点时有效。

### 注意事项

(sec:modelchemistries.mdci.localcorrelation.localization)=
#### 轨道局域化

-  默认通过 Foster-Boys 方法结合增广 Hessian 收敛算法（`AHFB`）得到 DLPNO 所用的[局域化轨道](sec:utilities.loc)。

-   默认情况下，局域化收敛阈值（`LocTol`）与 SCF 梯度收敛阈值（`TolG`）成固定比例。因此，选择特定的 SCF 收敛设置（例如 `TightSCF`），也能确保局域化轨道达到相应的收敛精度。显式指定 `LocTol` 的值可覆盖这一默认关系。

-   增广 Hessian 收敛算法的一个重要特点是会系统地逼近局域化函数的局部极大值，尽管无法保证达到全局极大值。常规局域化方法（`FB`）则可能停在鞍点等位置。在不利情况下，这可能使 DLPNO 能量偏差达数 kJ/mol，也可能降低结果的可重复性。

-   其他局域化方法（如 Pipek-Mezey）尚未实现类似的处理，也可能遇到与 FB 收敛算法相同的问题。

-   `AHFB` 收敛算法不使用随机化。

以下选项可重现 ORCA 4.0 的旧版默认轨道局域化设置：

```orca
%MDCI
  LocMet    FB
  LocTol    1.0e-6
  LocRandom 1
End
```

以下说明仅适用于使用随机化的方法（`FB`、`PM`、`IAOIBO`、`IAOBOYS`）：

-   一般而言，采用不同初猜进行多次局域化可获得更好的 DLPNO 结果。不同的初猜通过随机化（LocRandom）生成。

-   然而，初猜随机化可能使每次计算得到不同的局域化分子轨道。即使在同一台计算机上重复运行，相关能也可能有小于 1 kJ/mol 的差异。

-   可以关闭随机化（LocRandom 0），使同一台计算机上的重复计算给出相同的相关能。在不同计算机上，即使关闭随机化，仍可能出现小于 1 kJ/mol 的差异。

-   将 LocNAttempts 设为更大的值，有望进一步提高相关能的可重复性。

(sec:modelchemistries.mdci.localcorrelation.canonicalresults)=
#### 重现正则计算结果

以下输入展示了如何设置 DLPNO 计算以精确重现正则 RI-MP2 结果。这些设置仅用于说明，当局域近似取相应极限时，所得结果与正则结果一致，不建议用于实际计算。如果进一步将 $T_\mathrm{CutPNO}$ 设为零，就能得到正则 RI-CCSD 结果，但这样计算效率极低，因此此处不这样做。

```orcainput
#
! def2-SV(P) def2/JK def2-SVP/C RI-JK DLPNO-CCSD VeryTightSCF RI-MP2

# obtain a result that only contains errors from the PNO approximation
# but no others
%mdci TCutPairs        0
      TCutMKN          0
      UseFullLMP2Guess true
      LMP2FCut         1e-9
      LMP2MaxIter      25
      LMP2TolE         1e-10
      LMP2TolR         1e-11
      PAOOverlapThresh 1e-9
      end

! Bohrs
* xyz 0 1
   C  -1.505246952209632    1.048213673267046   -3.005665895986369
   C   1.289678561934891    0.246429688933291   -3.259735682020124
   C   2.834670835163566    1.157307360133605   -0.990383454919828
   C   1.924119415395082   -0.128330938291771    1.465070676514038
   C  -0.931529472233802   -0.722841293992075    1.397639867298547
   C  -2.347670084056626    1.213332291655600   -0.217984867773136
   H   2.084955694093313    0.973408301535989   -5.037750251258102
   H   1.426532559234904   -1.831017720289521   -3.371063003813707
   H  -1.795307501459984    2.891278294563413   -3.927855043896308
   H  -2.709613973668925   -0.308515546176734   -4.026627646697411
   H  -4.404246093821399    0.941639912907262   -0.071175054238094
   H  -1.962867323232915    3.122079490952855    0.528101313545138
   H  -1.245096579039474   -2.621186110634707    0.594784162223769
   H  -1.699155144887690   -0.782162821007662    3.328959985756973
   H   2.347109421287126    1.104305785540561    3.087624818244846
   H   2.990679065503112   -1.888017241218143    1.775287572161196
   H   4.862301668284708    0.796425411350593   -1.279131939569907
   H   2.634027658640572    3.226752635113244   -0.827936424652650
*
```

```{index} DLPNO; 半芯层轨道
```
(sec:modelchemistries.mdci.dlpnocorepno)=
### 在相关处理中纳入芯轨道或半芯轨道

在某些化学应用中，必须将部分或全部化学芯电子或半芯电子纳入相关处理。此时，对含有这些电子的电子对需采用更严格的 TCutPNO 阈值。这已是 DLPNO 计算的默认行为。

例如，可以关闭冻结芯近似，将全部电子纳入相关处理。此时，程序默认对涉及化学芯电子的所有电子对和单激发使用更严格的阈值。强烈建议使用专门针对内层电子相关优化的基函数。

```orcainput
! DLPNO-CCSD(T) def2-SVP def2-SVP/C NoFrozenCore
%mdci TSCALEPNO_CORE 0.01 # scaling factor for TCutPNO for electron pairs and 
                          # Singles involving chemical core electrons 
      end
* xyz 0 1
   Ti   0.0001595288      0.0000775041      0.0000000000
   F    1.7595996122      0.0000634675     -0.0000000011
   F   -0.5865076471      1.6586935196      0.0000000018
   F   -0.5866248292     -0.8294172469     -1.4362516915
   F   -0.5866248311     -0.8294172443      1.4362516907
*
```

也可用能量窗口选择要处理的化学芯电子。凡涉及指定窗口内化学芯电子的电子对和单激发，均受 TScalePNO_CORE 控制。

```orcainput
! DLPNO-CCSD(T) def2-SVP def2-SVP/C
%method 
  FrozenCore  FC_EWIN
end
%mdci
  EWIN -40, 10000
end
* xyz 0 1
   Ti   0.0001595288      0.0000775041      0.0000000000
   F    1.7595996122      0.0000634675     -0.0000000011
   F   -0.5865076471      1.6586935196      0.0000000018
   F   -0.5866248292     -0.8294172469     -1.4362516915
   F   -0.5866248311     -0.8294172443      1.4362516907
*
```

{numref}`table:ccore` 汇总了上述示例中受 TScalePNO_Core 影响的电子数。

(table:ccore)=
:::{table} TiF$_4$ 示例中纳入 DLPNO 计算且受 TScalePNO_Core 影响的化学芯电子数
|                      |                         |                |                   |
|:---------------------|:-----------------------:|:--------------:|:-----------------:|
| 关键词 | 化学芯电子 | | 价电子 |
| | 冻结 | 纳入相关计算$^{a}$ | |
| FrozenCore（默认） | 18 | 0 | 40 |
| NoFrozenCore         |            0            |       18       |        40         |
| EWIN -40, 10000      |           16            |       2        |        40         |

:::

::: scriptsize
$^{a}$ 使用 TScalePNO_Core。
:::

对每种元素，ORCA 默认采用具有化学意义的芯电子数。如前所述，这些默认值决定哪些电子对受 TScalePNO_Core 影响。用户也可通过 NewNCore 关键词修改特定元素的化学芯电子数。

```orcainput
! DLPNO-CCSD(T) def2-SVP def2-SVP/C NoFrozenCore
%method
   NewNCore Ti 8 end
end
* xyz 0 1
   Ti   0.0001595288      0.0000775041      0.0000000000
   F    1.7595996122      0.0000634675     -0.0000000011
   F   -0.5865076471      1.6586935196      0.0000000018
   F   -0.5866248292     -0.8294172469     -1.4362516915
   F   -0.5866248311     -0.8294172443      1.4362516907
*
```

上例将 Ti 的化学芯电子数设为 8。

自 ORCA 6.0 起，DLPNO 计算默认对涉及第一过渡系金属 3s 和 3p 轨道的“半芯”电子对采用更严格的 TCutPNO 阈值。{cite}`altun2023exploring` 这既能显著提高结果的精度，也能在体系增大时提高计算效率（见参考文献）。若要重现旧版本的结果，需要将第一过渡系金属的半芯轨道数从当前默认值 8 改为旧默认值 0。下面以 Zn 原子为例，在 method 块中使用 NewNSemiCore 关键词进行设置：

```orca
%method NewNSemiCore Zn 0 end end
```

:::{note}
-   由有效芯势（ECP）替代的电子自然不纳入相关处理。

-   使用 ECP 时，NewNCore 的数值必须计入 ECP 所代表的电子。例如，某元素的 ECP 代表 60 个电子，而相关计算还需另外冻结 8 个电子，则应将 NewNCore 设为 68。

-   纳入相关处理的化学芯电子轨道与价电子轨道分别进行局域化，以避免芯轨道和价轨道混合。
:::

```{index} 多层次计算
```
(sec:modelchemistries.mdci.multilevel)=
## 多层次计算

在许多应用中，所研究的过程只发生在体系内一个相对较小的区域。对于这类问题，量子力学/分子力学（QM/MM）组合方法已被证明十分有效，尤其适合模拟酶促反应。各种 QM/MM 方法的基本思想都是以 QM 水平处理体系中的一小块区域，以 MM 水平处理其余部分。另一种选择是 QM/QM 方法，即对体系的不同部分采用不同水平的量子力学方法。量子力学计算比以分子力学处理更耗费资源，因此全量子方法的适用范围受到限制。尽管如此，QM/QM 与 QM/MM 相比仍有明显优势。例如，它无需为分子力学部分提供力场参数，因而可处理的化学体系类型不受这方面的限制。QM 与 MM 区域交界处常见的问题也不会出现。最后，QM/MM 的精度受 MM 处理的限制，而全量子计算预期能达到更高的精度。

ORCA 的 QM/QM 计算可采用以下方法：

-   采用 `TightPNO` 阈值的 DLPNO-CCSD(T)

-   采用 `NormalPNO` 阈值的 DLPNO-CCSD(T)

-   采用 `LoosePNO` 阈值的 DLPNO-CCSD(T)

-   DLPNO-CCSD

-   DLPNO-MP2

-   HF

用户可在输入中定义任意数目的[片段](#sec:essentials.fragmentation)，并分别指定各片段以及不同片段间相互作用所用的理论水平。程序随后根据局域化分子轨道的 Mulliken 布居，将各轨道归属到相应片段。

以下示例计算苯二聚体：各单体按 MP2 水平处理，两个单体间的相互作用则按 TightPNO DLPNO-CCSD(T) 水平处理。更贴近实际的应用实例见文献 {cite}`Sparta2017`。

```orcainput
! DLPNO-CCSD(T) Def2-SVP Def2-SVP/C
%mdci
  UseFullLmp2Guess True
  TightPNOFragInter  {1 2}
  MP2FragInter  {1 1} {2 2}
end

*xyz 0 1
C(1)       1.393      0.000      0.0
H(1)       2.474      0.000      0.0
C(1)       0.695      1.206      0.0
H(1)       1.238      2.143      0.0
C(1)      -0.695      1.206      0.0
H(1)      -1.238      2.143      0.0
C(1)      -1.393      0.000      0.0
H(1)      -2.474      0.000      0.0
C(1)      -0.695     -1.206      0.0
H(1)      -1.238     -2.143      0.0
C(1)       0.695     -1.206      0.0
H(1)       1.238     -2.143      0.0
C(2)       2.333      1.33       3.5
H(2)       3.414      1.33       3.5
C(2)       1.635      2.536      3.5
H(2)       2.178      3.473      3.5
C(2)       0.245      2.536      3.5
H(2)      -0.298      3.473      3.5
C(2)      -0.453      1.33       3.5
H(2)      -1.534      1.33       3.5
C(2)       0.245      0.124      3.5
H(2)      -0.298     -0.813      3.5
C(2)       1.635      0.124      3.5
H(2)       2.178     -0.813      3.5
*
```

-   计算相互作用能时，孤立苯单体的能量应按二聚体计算中该单体的精度水平计算。对上例而言，即采用具有完整 LMP2 初猜的 MP2。

多层次计算的所有可用设置如下。

```orca
# The one-keyword line defines the default method for the multi-level calculation.
# Options here are DLPNO-CCSD(T) or DLPNO-CCSD with the addition of the
# LoosePNO, NormalPNO and TightPNO keyword
!DLPNO-CCSD(T)

# The below given keywords define the changes with respect to the
# above given default method. The user should take care that each intra- or
# interfragment combination is defined only once (unlike in the
# example given below)

%mdci 
  LoosePNOFragInter {1 1} {2 2}     # use LoosePNO settings for the intrafragment
                                    # pair energies of fragments 1 and 2
  NormalPNOFragInter {1 2}          # use NormalPNO settings for the interfragment
                                    # pair energies between fragment 1 and 2
  TightPNOFragInter {1 3}           # use TightPNO settings for the interfragment
                                    # pair energies between fragment 1 and 3
  NormalPNOTightPairFragInter {1 2} # use NormalPNO settings but with TCutPairs 
                                    # 1.e-5 for the interfragment pair energies 
                                    # between fragment 1 and 2
  LoosePNOTightPairFragInter {1 3}  # use LoosePNO settings but with TCutPairs 1.e-5
                                    # for the interfragment pair energies between 
                                    # fragment 1 and 3
  NoTriplesFragments  1, 2          # if all MOs of a triple are located on fragment
                                    # 1 and / or 2, the triple is neglected
  MP2FragInter  {1 1} {2 2}         # compute the intrafragment pair energies of
                                    # fragments 1 and 2 on MP2 level
  HFFragInter  {1 1} {2 2}          # compute the intrafragment energies on HF 
  UseFullLmp2Guess false            # level default = false,
                                    # if MP2FragInter is used: default = true
end

*xyz 0 1
C(1)       1.393      0.000      0.0
H(1)       2.474      0.000      0.0
...
```

(sec:modelchemistries.mdci.multilevelipea)=
## IP-EOM-DLPNO-CCSD 和 EA-EOM-DLPNO-CCSD 的多层次计算

在 IP-EOM-DLPNO-CCSD 和 EA-EOM-DLPNO-CCSD 中，可以用多层方法考虑环境效应。多层 IP-EOM-CCSD 的典型输入如下：

```orcainput
! IP-EOM-DLPNO-CCSD TightSCF NORMALPNO def2-SVP def2-SVP/C def2/J RIJCOSX

%mdci
nroots 4
DTOl 1e-7
NORMALPNOFragInter { 1 1}
LOOSEPNOFragInter { 1 1}
HFFRAGMENTINTERACTION { 2 2}
end

*xyz 0 1
C(1)       2.782064    -1.456235     0.000000
C(1)       1.478695    -0.729491     0.000000
C(1)       0.274461    -1.343436     0.000000
N(1)      -0.914790    -0.659079     0.000000
C(1)      -0.988897     0.709718     0.000000
N(1)       0.241239     1.324758     0.000000
H(1)       0.224165     2.335424     0.000000
C(1)       1.507368     0.726274     0.000000
O(1)       2.518005     1.411594     0.000000
O(1)      -2.043648     1.337449     0.000000
H(1)      -1.808257    -1.143873     0.000000
H(1)       0.182931    -2.420317     0.000000
H(1)       2.626386    -2.532891     0.000000
H(1)       3.370859    -1.183830    -0.874506
H(1)       3.370859    -1.183830     0.874506
O(2)      -3.661424    -0.883408     0.000000
H(2)      -3.462053     0.068032     0.000000
H(2)      -4.615649    -0.964529     0.000000
*
```

这里的示例是结合了一个水分子的胸腺嘧啶。胸腺嘧啶作为主片段，水作为环境。所得输出如下：

```orca
----------------------
EOM-CCSD RESULTS (RHS)
----------------------

IROOT=  1:  0.322826 au     8.785 eV   70852.1 cm**-1
  Amplitude    Excitation
  -0.689911    37 -> x
Percentage singles character=     96.89

IROOT=  2:  0.364959 au     9.931 eV   80099.2 cm**-1
  Amplitude    Excitation
  -0.689956    35 -> x
Percentage singles character=     95.49

IROOT=  3:  0.378175 au    10.291 eV   82999.9 cm**-1
  Amplitude    Excitation
  -0.691827    36 -> x
Percentage singles character=     93.93

IROOT=  4:  0.403845 au    10.989 eV   88633.7 cm**-1
  Amplitude    Excitation
  -0.690254    34 -> x
Percentage singles character=     96.55
```

采用 `NormalPNO` 设置进行完整的 IP-EOM-DLPNO-CCSD 计算，结果如下：

```orca
IROOT=  1:  0.322576 au     8.778 eV   70797.3 cm**-1
  Amplitude    Excitation
   0.689734    37 -> x
Percentage singles character=     96.88

IROOT=  2:  0.364691 au     9.924 eV   80040.3 cm**-1
  Amplitude    Excitation
  -0.689947    35 -> x
Percentage singles character=     95.50

IROOT=  3:  0.377966 au    10.285 eV   82954.0 cm**-1
  Amplitude    Excitation
  -0.691801    36 -> x
Percentage singles character=     93.94

IROOT=  4:  0.402497 au    10.953 eV   88337.9 cm**-1
  Amplitude    Excitation
  -0.690138    34 -> x
Percentage singles character=     96.50
```

多层 IP-EOM-DLPNO-CCSD 的结果与标准方法十分吻合。EOM 方法尚不支持 $MP2FragInter$ 处理。要获得合理的精度，发生电离的片段（上例中的胸腺嘧啶）应尽可能按最高水平处理，主片段（胸腺嘧啶）与环境（水）之间的相互作用则应采用中等精度。在几乎所有情况下，环境本身均可采用 $HFFragInter$。由于 Koopmans 近似能为电离势（IP）提供很好的零阶估计，因此可以通过检查 HF 占据轨道确定主片段的大小。与电离态相比，电子附着态的局域性弱得多，因此多层 EA-EOM-DLPNO-CCSD 所需的阈值比 IP 方法严格得多。多层 EA-EOM-DLPNO-CCSD 的典型输入如下：

```orcainput
! EA-EOM-DLPNO-CCSD NORMALPNO  ma-def2-SVP RIJCOSX aug-cc-pVDZ/C def2/J

%mdci
  NRoots             4
  FollowCIS          true
  TCutPNOSingles     1e-12
  MaxIter            2000
  DTol               1e-7
  NDAV               10
  NormalPNOFragInter { 1 1 }
  LoosePNOFragInter  { 1 2 } { 2 2 }
end

* xyz 0 1
N(1)   -1.114   -0.934   -3.554
C(1)   -0.343   -0.202   -4.483
H(1)   -0.668   -0.311   -5.520
C(1)   0.635   1.107   -2.633
O(1)   1.241   2.018   -2.013
N(1)   0.022   0.050   -1.776
H(1)   -0.069   0.339   -0.800
C(1)   -0.975   -0.782   -2.233
O(1)   -1.697   -1.422   -1.333
C(1)   1.087   1.852   -4.986
H(1)   1.673   2.594   -4.418
H(1)   1.771   1.340   -5.697
H(1)   0.348   2.403   -5.609
H(1)   -1.823   -1.635   -3.888
N(2)   -4.904   -4.773   -4.958
H(2)   -4.634   -3.987   -5.572
C(2)   -4.875   -4.201   -3.599
C(2)   -3.704   -3.226   -3.310
H(2)   -5.818   -3.646   -3.423
H(2)   -4.859   -5.012   -2.850
O(2)   -3.026   -2.826   -4.301
H(2)   -4.078   -5.386   -5.029
O(2)   -3.559   -2.899   -2.077
H(2)   -2.494   -2.057   -1.754
C(2)   0.440   0.898   -4.018
end
```

这是一个胸腺嘧啶–甘氨酸复合物，以胸腺嘧啶为主片段，以甘氨酸为环境。与标准 EA-EOM-DLPNO-CCSD 一样，计算电子亲和能（EA）时需要采用更严格的 $TCutPNOSingles$。各片段的 $TCutPNOSingles$ 将根据各自的 $TCutPNO$ 自动调整。输出如下：

```orca
----------------------
EOM-CCSD RESULTS (RHS)
----------------------

IROOT=  1: -0.039822 au    -1.084 eV   -8739.9 cm**-1
  Amplitude    Excitation
   0.689012     x ->  53
Percentage singles character=     93.33

IROOT=  2:  0.025156 au     0.685 eV    5521.0 cm**-1
  Amplitude    Excitation
  -0.614385     x ->  54
   0.139410     x ->  55
   0.297903     x ->  59
Percentage singles character=     96.86

IROOT=  3:  0.044569 au     1.213 eV    9781.7 cm**-1
  Amplitude    Excitation
   0.116867     x ->  54
   0.684240     x ->  55
Percentage singles character=     98.16

IROOT=  4:  0.053677 au     1.461 eV   11780.7 cm**-1
  Amplitude    Excitation
   0.695211     x ->  56
Percentage singles character=     98.12
```

所得结果与标准 EA-EOM-DLPNO-CCSD 方法十分吻合。

```orca
----------------------
EOM-CCSD RESULTS (RHS)
----------------------

IROOT=  1: -0.038862 au    -1.057 eV   -8529.3 cm**-1
  Amplitude    Excitation
  -0.689412     x ->  53
Percentage singles character=     93.47

IROOT=  2:  0.025448 au     0.692 eV    5585.2 cm**-1
  Amplitude    Excitation
  -0.654101     x ->  54
   0.131404     x ->  55
   0.207630     x ->  59
Percentage singles character=     97.47

IROOT=  3:  0.044651 au     1.215 eV    9799.8 cm**-1
  Amplitude    Excitation
   0.112183     x ->  54
   0.684562     x ->  55
Percentage singles character=     98.17

IROOT=  4:  0.053780 au     1.463 eV   11803.3 cm**-1
  Amplitude    Excitation
   0.695635     x ->  56
Percentage singles character=     98.16
```

为使多层 EA-EOM-CCSD 达到合理精度，环境及片段间相互作用至少应按 $LoosePNOFragInter$ 水平处理。

(sec:modelchemistries.mdci.eom)=
## 激发态（EOM/STEOM/ADC）
激发态计算见 {ref}`sec:spectroscopyproperties.excitedstates`。

```{index} MDCI; 关键词
```
(sec:modelchemistries.mdci.keywords)=
## 关键词

简单输入行可用的关键词见 {numref}`tab:modelchemistries.mdci.keywords.simple`。
`%mdci` 块的选项如下：

```orca
%mdci 
  citype CISD     # CI singles+doubles
    QCISD    # quadratic CI (singles+doubles)
    CCSD     # coupled-cluster singles+doubles
    CEPA_1   # coupled-electron pair approximation ''1''
    CEPA_2   #
    CEPA_3   #
    NCEPA_1  # our slightly modified versions of CEPA
    NCEPA_2  # and CPF
    NCEPA_3  #
    NCPF_1   #
    NCPF_2   #
    NCPF_3   #
    ACPF     # averaged coupled-pair functional
    ACPF_2   # Gdanitz modification of it
    NACPF    # our modification of it
    AQCC     # Szalay + Bartlett
    SEOI     # a strictly size extensive energy functional
             # maintaining unitary invariance (not yet
             # available for UHF)
             
   ewin -3,1e3   # orbital energy window to determine which
                 # MOs are included in the treatment
                 # (respects settings in %method block)
   Singles true  # include single excitations in the
                 # treatment (default true)
   Triples 0     # (T) correction in CCSD(T)/QCISD(T)
                 # default is no triples
           1     # Algorithm 1 (lots of memory, fast)
           2     # Algorithm 2 (less memory, about 2x slower, 
                 # not yet available for UHF)
   Brueckner true   # use Brueckner orbitals
                    # (default false)
   Denmat none       # no evaluation of density matrices
          linearized # density matrix obtained by retaining
                     # only CEPA_0-like terms, i.e., those
                     # linear in the excitation amplitudes
          unrelaxed  # unrelaxed density matrices, i.e.,
                     # density matrices without orbital
                     # relaxation
          orbopt     # perform orbital optimization yielding
                     # fully relaxed density matrices (if
                     # citype chosen as CCSD or QCISD this option
                     # implies evaluation of the Z vector).
                     # (default: linearized)
   ZSimple true     # simplified evaluation of the Z vector
                    # in case of orbital optimized CCD
                    # (citype chosen as CCSD or QCISD and
                    # Denmat as orbopt) by using an
                    # analytical formula
           false    # explicit solution of Z vector
                    # equations
                    # in case of orbital optimized CCD
                    # (default: false)
   UseQROs          # use of quasi-restricted orbitals
                    # (default false)
   Localize 0    # use localized MOs. Presently very little
                 # use is made of locality. It may help
                 # for interpretations. Localization is
                 # incompatible with the (T) correction
            PM   # Use Pipek-Mezey localized MOs
            FB   # use Foster-Boys localized MOs
   NatOrbIters 0 # Perform natural orbital iterations.
                 # default is none. Not possible for CCSD
                 # and QCISD
   pCCSDAB       # the three parameters for parametrized
   pCCSDCD       # coupled-cluster (default is 1.0 which
   pCCSDEF       # corresponds to normal CCSD
   # this defines how the rate limiting step is handled
   # MO and AOX need lots of disk and I/O but if they
   # can be done they are fast
   KCOpt KC_MO    # Perform full 4-index transformation
         KC_AOBLAS# AO direct with BLAS (preferred)
                  # (not yet available for UHF, switch to KC_AOX)
         KC_AO    # AO direct handling of 3,4 externals
                  # (not yet available for UHF, switch to KC_AOX)
         KC_RI    # RI approximation of 3,4 externals 
                  # (not yet available for UHF)
         KC_RI2   # Alternative RI (not recommended)
                  # (not yet available for UHF)
         KC_AOX   # Do it from stored AO exchange integrals
   PrintLevel 2   # Control the amount of output. For 3 and
                  # higher things like pair correlation
                  # energies are printed.
   MaxIter 35     # Max. number of iterations
   # How the integral transformation is done.
   # Note that it is fine to do AOX or AO or AOBLAS
   # together with trafo_ri
   TrafoType trafo_jk # Partial trafo to J+K operators
             trafo_ri   # RI transformation of all
                        # integrals up to 2-externals
                        # (3-ext for (T))and rest on the
                        # fly
             trafo_full # Full four index transformation.
                        # Automatically chosen for
                        # KCOpt=KC_MO
   MaxCore 350 # Memory in MB - used for integral
                   # trafos and batching and for storage of
                   # integrals and amplitudes
                   # don't be too generous
   STol  1e-5      # Max. element of the residual vector
                  # for convergence check
   LShift 0.3     # Level shift to be used in update of
                  # coefficients
   MaxDIIS  7     # Max number of DIIS vectors to be stored
   # this lets you control how much and what is residing
   # in central memory. May speed up things. Note that
   # MaxCore is not respected here 
   InCore   0   # nothing in core
            1   #  + sigma-vector and amplitudes (default)
            2   #  + Jij(a,b) Kij(a,b) operators
            3   #  + DIIS vectors
            4   #  + 3-external integral Kia(b,c)
            5   #  + 4-external integrals Kab(c,d)
                # this is identical to ALL
            # the default is AUTO which means that incore
            # is chosen based on MaxCore
    
    #---------------------------------
    # DLPNO specific settings:  
    # See local correlation section!
    #---------------------------------
    
end
```

:::{tabularcolumns} \Y{0.2}\Y{0.8}
:::

(tab:modelchemistries.mdci.keywords.simple)=
:::{flat-table} MDCI 模块的简单输入关键词。
:header-rows: 1
:class: footnotesize
* - 关键词
  - 说明
* - {cspan}`1` *正则方法选择*
* - `CCSD`
  - 单、双激发耦合簇方法
* - `CCSD(T)`
  - 在上述方法中加入微扰三激发校正
* - `CCSD-F12`
  - 带 F12 校正的 CCSD
* - `CCSD(T)-F12`
  - 带 F12 校正的 CCSD(T)
* - `CCSD-F12/RI`
  - 带 RI-F12 校正的 CCSD
* - `CCSD-F12D/RI`
  - 带 RI-F12 校正的 CCSD，采用计算成本较低的 D 近似
* - `CCSD(T)-F12/RI`
  - 带 RI-F12 校正的 CCSD(T)
* - `CCSD(T)-F12D/RI`
  - 带 RI-F12 校正的 CCSD(T)，采用计算成本较低的 D 近似
* - `QCISD`
  - 二次组态相互作用
* - `QCISD(T)`
  - 在上述方法中加入微扰三激发校正
* - `QCISD-F12`
  - 带 F12 校正的 QCISD
* - `QCISD(T)-F12`
  - 带 F12 校正的 QCISD(T)
* - `QCISD-F12/RI`
  - 带 RI-F12 校正的 QCISD
* - `QCISD(T)-F12/RI`
  - 带 RI-F12 校正的 QCISD(T)
* - `NCPF/1`
  - 一种“新”的修正耦合对泛函
* - `CEPA/1`
  - 耦合电子对近似
* - `NCEPA/1`
  - 与 NCPF/1 对应的 CEPA 方法
* - `RI-CEPA/1-F12`
  - 带 F12 校正的 RI-CEPA
* - `MP3`
  - MP3 能量
* - `SCS-MP3`
  - Grimme 改进的 MP3 方法
* - {cspan}`1` *正则方法的积分处理*
* - `AOX-<Method>`
  - 从预存的 AO 积分计算含 3 个或 4 个外部指标的积分
* - `AO-<Method>`
  - 即时计算含 3 个或 4 个外部指标的贡献
* - `MO-<Method>`
  - （默认）执行完整的四指标积分变换
* - `RI-<Method>`
  - 对所有积分采用 RI 近似
* - `RI34-<Method>`
  - 对含 3 个或 4 个外部指标的积分采用 RI 近似
* - {cspan}`1` *局域相关方法选择*
* - `DLPNO-CCSD`
  - 基于域的局域对自然轨道单、双激发耦合簇方法
* - `DLPNO-CCSD(T)`
  - 加入微扰三激发的 DLPNO-CCSD
* - `DLPNO-CCSD(T1)`
  - 加入迭代微扰三激发的 DLPNO-CCSD
* - `DLPNO-CCSD-F12`
  - 带 F12 校正的 DLPNO-CCSD，采用 C 近似的高效形式
* - `DLPNO-CCSD-F12/D`
  - 采用 D 方案的 DLPNO-CCSD-F12（计算成本低于 C 近似）
* - `DLPNO-CCSD(T)-F12`
  - 带 F12 校正的 DLPNO-CCSD(T)，采用 C 近似的高效形式
* - `DLPNO-CCSD(T)-F12/D`
  - 采用 D 方案的 DLPNO-CCSD(T)-F12（计算成本低于 C 近似）
* - `DLPNO-CCSD(T1)-F12`
  - 带 F12 校正的 DLPNO-CCSD(T1)，采用 C 近似的高效形式
* - `DLPNO-CCSD(T1)-F12/D`
  - 采用 D 方案的 DLPNO-CCSD(T1)-F12（计算成本低于 C 近似）
* - {cspan}`1` *局域相关精度控制*
* - `LoosePNO`
  - 选用宽松的 DLPNO 阈值（见 {numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno`）
* - `NormalPNO`
  - 选用默认的 DLPNO 阈值（见 {numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno`）
* - `NormalPNO/2026`
  - 精度略高于默认 DLPNO 阈值（见 {numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno-2026`）
* - `MediumPNO`
  - 选用 Hansen 等人提出的中等 DLPNO 阈值（见 {numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno`）。{cite}`hansen2023mediumpno`
* - `TightPNO`
  - 选用严格的 DLPNO 阈值（见 {numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno`）
* - `TightPNO/2026`
  - 精度高于严格 DLPNO 阈值（见 {numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno-2026`）
* - `VeryTightPNO`
  - 选用非常严格的 DLPNO 阈值（见 {numref}`tab:modelchemistries.mdci.localcorrelation.keywords.dlpno`）
* - `DLPNO-HFC1`
  - 为 DLPNO-CCSD 超精细耦合常数计算收紧截断阈值
* - `DLPNO-HFC2`
  - 截断设置比 `DLPNO-HFC1` 更严格
:::

[^1]: 尽管这种方法过去曾得到相当广泛的应用，ORCA 并未实现它。我们建议使用本程序的 NCPF/1。
[^2]: 我们的耦合簇实现很大程度上以这篇出色的论文为基础。文中的方程已得到广泛验证，确认无误。
[^3]: T1 算符的指数作用实质上可使参考波函数的轨道充分弛豫。QCISD 模型没有包含这一效应，其单激发残差中至多包含一个线性的 T1T2 项。因此，当 Hartree-Fock 波函数不是理想的起点，而静态相关又不是主要问题时，CCSD 明显优于 QCISD。这种情况在过渡金属配合物中并不少见。



[^4]: 要描述芯电子相关，仅把芯轨道纳入相关计算还不够，还需要专门用于描述芯电子相关的芯极化函数。针对少数元素，这些函数已在 cc-pCVxZ（X=D,T,Q,5,6）基组中标准化。


[^5]: 然而，近年来人们逐渐认识到，即使是 CCSD(T)，其表观上的高精度也得益于误差抵消。完整的 CCSDT 方法（完全纳入三激发）的表现通常反而不如 CCSD(T)。这是因为 (T) 校正在一定程度上低估了三激发效应，从而补偿了忽略连通四激发所造成的误差。对于要求极高精度的量子化学计算，连通四激发也必须考虑。在可预见的未来，将这类方法用于更具化学研究意义的分子，前景仍不十分乐观……


[^6]: 其定义为 $\left\|T_1\right\|/N^{1/2}$，其中 T$_1$ 为单激发振幅，N 为参与相关计算的电子数。原始文献为 {cite}`lee1989`。


[^7]: “N”系列方法由文献 {cite}`wennmohs2008` 提出，为 ORCA 独有。请注意，本程序的 NCPF/1 与文献 {cite}`chong1986chem` 中的 MCPF 方法不同。我们更倾向采用的原始 CPF 方法出自文献 {cite}`ahlrichs1985chem`。关于耦合对方法及其基本思想，还可参阅综述 {cite}`lawley1987`。

