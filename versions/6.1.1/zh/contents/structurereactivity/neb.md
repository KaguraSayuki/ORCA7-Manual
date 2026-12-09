```{index} 微动弹性带法, 微动弹性带法; NEB
```
(sec:structurereactivity.neb)=
# 微动弹性带法
## 理论

微动弹性带（NEB）法 {cite}`Mills1995,Jonsson1998,Henkelman2000a` 用于寻找势能面（PES）上连接两个局部能量极小点的最小能量路径（MEP），由此估算这一转变的活化能。以下将这两个极小点分别称为反应物和产物。路径上可以有一个或多个能量极大点，每个极大点对应于势能面上的一个一阶鞍点。与本征向量跟踪法相比，NEB 法的优势在于它所找到的鞍点必然连接给定的反应物态和产物态。最小能量路径常用来表示两态之间转变的反应坐标。关于下述方法及其实现的进一步讨论，见文献 {cite}`Asgeirsson2021`。

用户需指定反应物与产物的构型。将反应物能量极小点的结构写入常规 ORCA 输入文件，产物结构则放在单独的 .xyz 文件中（关键词：*neb_end_xyzfile*）。应事先优化反应物与产物的构型，使它们分别弛豫至势能面上的能量极小点，见 {ref}`sec:structurereactivity.optimization.geometry`。也可通过 'preopt_ends' 关键词完成这一步。准备两个结构时，务必使同一原子在两个构型文件中的排列位置（即索引）一致，确保反应物与产物的原子一一对应。

两个极小点之间的离散路径用 $M$ 个体系构型表示，每个构型称为一个映像，即 $\textbf{R} = [r_0, r_1, ..., r_{M-1}]$。两端点（反应物与产物）之间的中间映像数由用户指定。经验上，取 $M=7-12$，即每个能量极大点配备 $5-10$ 个中间映像，通常足以分辨路径和鞍点。映像更少时计算也常能收敛并给出准确结果，但对于具有多个极大点或较长拖尾的复杂路径，可能需要更多映像。NEB 计算利用各映像处的路径切线确定原子力垂直于当前路径的分量，以此迭代移动中间映像，使其逼近 MEP；端点映像通常保持固定。每次迭代都需要计算各中间映像的能量与原子力。NEB 的主要优势之一是各映像可并行计算，其电子结构计算可分配到多个处理器上（并行细节见下文）。虽然总 CPU 时间与映像数成正比，但增加离散路径中的映像数，有时可减少收敛至 MEP 所需的迭代次数。

各映像处的路径切向量 $\hat{\tau}_i$ 有两种估算方式（关键词：*tangent*）：原始估算法 {cite}`Jonsson1998` 和数值上更稳定的改进估算法 {cite}`Henkelman2000a`（默认）。在原始方法中，映像 $i$ 处的切向量取连接该映像的两条线段方向向量的线性组合：

$$\tau_i = \dfrac{r_{i+1}-r_{i} }{|r_{i+1}-r_{i}|} + \dfrac{r_{i}-r_{i-1} }{|r_{i}-r_{i-1}|}$$

在改进方法中，使用从当前映像指向能量较高的相邻映像的线段，即

$$\tau_i =
    \begin{cases}
      \tau^+ & \text{if E$_{i+1} $ $>$ E$_i$ $>$ E$_{i-1} $}\\
      \tau^- & \text{if E$_{i+1} $ $<$ E$_i$ $<$ E$_{i-1} $}\\
    \end{cases}$$

其中 $\tau^+ = r_{i+1}-r_i$，$\tau^- = r_{i}-r_{i-1}$。若映像 $i$ 恰好位于路径上的能量极值处，则改用通向两个相邻映像的线段向量的能量加权平均：

$$\tau_i =
    \begin{cases}
      \tau^+\Delta V^\text{max}_i + \tau^- \Delta V^\text{min}_i & \text{if E$_{i+1} $ $>$ E$_{i-1} $}\\
      \tau^+\Delta V^\text{min}_i + \tau^- \Delta V^\text{max}_i & \text{if E$_{i+1} $ $<$ E$_{i-1} $}\\
    \end{cases}$$

其中各参数的含义如下：

$$\begin{aligned}
\Delta V^\text{max}_i = \max(|E_{i+1}-E_{i}|, |E_{i-1}-E_i|)\\
\Delta V^\text{max}_i = \min(|E_{i+1}-E_{i}|, |E_{i-1}-E_i|)\end{aligned}$$

随后将切向量归一化，即 $\hat{\tau}_i = \tau_i/|\tau_i|$。得到准确的切向量估计后，按下式计算垂直于路径的原子力分量：

$$F_i^\perp = F_i - \left(F_i\cdot \hat{\tau}_i\right)\hat{\tau}_i$$

在自由端点 NEB 法中，端点映像与中间映像同时优化，即全部 $M$ 个映像均可移动。ORCA 提供三种自由端点 NEB 变体（关键词：*free_end*、*free_end_type*）：（i）将端点限制在同一条或各自不同的等能线上移动 {cite}`Zhu2007,Asgeirsson2018`；（ii）按原子力垂直于路径的分量移动端点；（iii）按完整原子力移动端点。第一种变体可分别将“反应物”和“产物”端点限制在两条不同的等能线上，以限定路径的范围。两条等能线的能量分别为 $E_0$（由 *free_end_ec* 指定）和 $E_1$（由 *free_end_ec_end* 指定）。如果映像因势能面的曲率而偏离等能线，就用谐和约束项将其拉回 {cite}`Asgeirsson2018`。谐和约束的刚度由用户通过 *free_end_kappa* 指定。必须仔细选择等能线的能量和约束强度，否则路径可能出现折角。第二种变体不限定端点的范围，而是直接使其移向 MEP。若端点已位于 MEP 附近，这种处理通常适用，路径上也较少出现折角。第三种变体则将端点分别优化至反应物和产物的能量极小点。

## 弹簧力

为控制映像沿路径的分布，在相邻映像之间引入沿路径切向作用的弹簧力 {cite}`Jonsson1998`：

$$F^{\text{sp},\parallel}_i = \left(k_{i}^\text{sp}|r_{i+1}-r_{i}|-k_{i-1}^\text{sp}|r_i - r_{i-1}|\right)\hat{\tau}_i$$

弹簧力的大小由表征刚度的弹簧常数 $k^\text{sp}$ 控制。弹簧常数（关键词：*springconst*）的典型取值范围为 0.01 Eh/Bohr$^2$ 至 1.0 Eh/Bohr$^2$。若对所有相邻映像对采用相同的弹簧常数，映像将沿路径等距分布。也可选用能量加权弹簧常数（关键词：*energy_weighted*），以提高高能区域的映像密度 {cite}`Henkelman2000b,Asgeirsson2021`。在能量加权的 NEB 计算中，根据映像的相对能量在下限（关键词：*springconst*）与上限（关键词：*springconst2*）之间调整弹簧常数，具体公式为

$$\begin{aligned}
k^{\text{sp} }_i &=\left\{  \begin{array}{@{}ll@{} }
    (1-\alpha_i)k_{\text{u} } + \alpha_i k_\text{l}, & \text{if} E_i > E_\text{ref} \\
    k_l, & \text{otherwise}
  \end{array}\right.\\
  \alpha_i &= \frac{E_\text{max} - E_i}{E_{\text{max} }-E_\text{ref} }\end{aligned}$$

其中 $k_{\text{u} }$ 和 $k_{\text{l} }$ 分别为弹簧常数的上限与下限。$E_\text{max}$ 是当前估计的路径最高能量，$E_i$ 是线段 $i$ 所连接的两个映像中较高的能量，$E_\text{ref}$ 则是两个端点极小值中较高的能量。能量加权弹簧通常能改善势垒区域的切向量估计，从而提高计算稳定性。若反应势垒较窄，或路径具有较长的“能量拖尾”（如某些重排或解离反应），能量加权弹簧可能尤为重要。弹簧常数的选择会影响计算行为，特别是达到收敛所需的迭代次数。自 ORCA 4.2 起，还可通过 *springtype* 选用其他弹簧力形式，即原始弹簧力 {cite}`Jonsson1998` 和理想弹簧力 {cite}`Maras2016`。原始弹簧力通过在相邻映像的每个对应自由度之间设置弹簧来估算。对于理想弹簧，根据各映像当前位置的线性插值，为每个映像指定一个沿路径的理想位置；各映像通过弹簧力与其理想位置相互作用。目前理想弹簧尚不能与能量加权弹簧常数配合使用。

NEB 计算默认只保留平行于路径的弹簧力分量。为提高计算稳定性，也可通过 *perpspring* 关键词加入部分垂直于路径的弹簧力。该分量有助于拉直路径，适用于能量极值较多且离散分辨率较低的复杂路径。引入垂直分量时，始终采用开关函数对其缩放，依据可以是（i）向 MEP 收敛的程度（'tan' 函数）{cite}`Sheppard08`，（ii）相邻映像所成的夹角（'cos' 函数）{cite}`Jonsson1998`，或两者的组合。垂直弹簧力可减少迭代次数、消除路径折角，但加入这一分量后，映像可能不再收敛于 MEP。另一种选择是使用改进的 DNEB 方法 {cite}`DNEB2005,Sheppard08`。

## NEB 法的优化与收敛

在标准 NEB 计算中，有效力是垂直于路径的原子力分量与平行于路径的弹簧力分量之和：

$$F^\text{NEB}_i = F^\perp_i  + F^{\text{sp},\parallel}_i$$

如 {numref}`fig:neb-forces` 所示，沿有效力方向移动各映像，即可使路径趋近 MEP。

(fig:neb-forces)=
:::{figure} ../../images/neb-forces.*

NEB 优化过程中，取某次迭代路径上的三个映像，示出其有效力 $F^\text{NEB}$ 及两个分量 $F^\perp_i$ 和 $F^{\text{sp},\parallel}_i$。图引自文献 {cite}`Asgeirsson2021b`。
:::


可通过 *opt_method* 选用三种优化方法之一：速度投影优化（VPO）{cite}`Jonsson1998`、快速惯性弛豫法（FIRE）{cite}`Bitzek2006` 和 L-BFGS {cite}`LBFGS`。在远离 MEP 的区域，VPO 和 FIRE 较为稳健；当映像已接近 MEP 时，L-BFGS 收敛更快。FIRE 和 VPO 均有局部与全局两种实现（关键词：*local*）。在局部实现中，每个映像独立执行优化步；在全局实现中，整条弹性带被视为一个点。所有优化方法都采用固定的“信赖半径”：如果某一优化步的最大笛卡尔分量的绝对值超过用户设定的阈值（关键词：*maxmove*），则按比例缩小整个位移向量。对于 L-BFGS，用户可通过 *lbfgs_memory* 调整用于构造近似 Hessian 矩阵的历史步数。若希望优化更为保守，还可通过 *lbfgs_restart_on_maxmove* 指定在尝试过大步长时清除历史记录。

判断中间映像是否收敛，要同时考察垂直于路径的原子力的最大笛卡尔分量绝对值和均方根值，即 $\max(|\textbf{F}^\perp|), \text{RMS}(\textbf{F}^\perp)$。当映像位于 MEP 上时，原子力垂直于路径的分量为零。该力最大分量的典型容差为 $1\cdot10^{-3}$ Eh/Bohr。均方根值的容差通常取最大分量容差的 1/2 或 1/3。有时需对最大分量采用更严格的容差，例如 $5\cdot 10^{-4}$ Eh/Bohr，甚至 $2 \cdot 10^{-4}$ Eh/Bohr。允许的最大优化步数由关键词 'maxiter' 指定。

每次迭代后，各映像的构型均写入 '\_trj.xyz' 文件（见 basename_MEP$\_$ALL_trj.xyz）。该文件可用于排查计算不收敛的原因。

```{index} 微动弹性带法; CI-NEB
```
## 攀爬映像 NEB 法（CI-NEB）

为使能量最高的映像更准确地收敛到 MEP 上（最高的）能量极大点，可使用 NEB 方法的爬升映像变体（CI-NEB）。{cite}`Henkelman2000b` 在 CI-NEB 方法中，作用于爬升映像（即 $i=\text{ci}$）的有效力 $F^\text{NEB}$ 改写为：

$$F_\text{ci}^\text{NEB} = F_\text{ci} - 2\left(F_\text{ci}\cdot \hat{\tau}_\text{ci}\right)\hat{\tau}_\text{ci}$$

攀爬映像沿路径向上爬升，同时沿垂直于路径的方向向下弛豫。换言之，沿切线对应的一个自由度使能量极大化，而沿其余所有自由度使能量极小化。攀爬映像所受的有效力不含弹簧力，因此其两侧的映像密度会有所不同。只要切向量估计足够准确，攀爬映像就会严格收敛至路径上的最高能量点。{numref}`fig:cineb-mb` 以一个简单的二维能量函数为例，说明攀爬映像 NEB 法的工作原理。

(fig:cineb-mb)=
:::{figure} ../../images/cineb_mb.*

CI-NEB 法在二维 Müller-Brown 势能面 $E(x,y)$ 上的计算示意图。{cite}`Muller1979` 计算从反应物（**R**）和产物（**P**）能量极小点之间的线性插值路径开始，取 $M=10$。各映像沿垂直于当前路径（红色曲线）的方向移动，直到收敛至最小能量路径（白色虚线）。攀爬映像准确定位了路径上能量较高的一阶鞍点（标为 **SP**）。插图展示了优化过程中的能量剖面：对每个优化步或选定的优化步，将沿路径的插值能量绘为位移的函数。图引自文献 {cite}`Asgeirsson2021b`。
:::

可以等到垂直于路径的原子力降至用户指定的阈值（关键词：*tol$\_$turn$\_$on$\_$ci*）以下，再启用攀爬映像。此时程序将当前路径上能量最高的映像转为攀爬映像。对 VPO 优化而言，通常在 NEB 计算初期、甚至一开始就启用攀爬映像最为高效。对 L-BFGS，建议等路径已部分收敛至 MEP 后再启用 CI-NEB，例如在垂直力降至约 0.01–0.02 Eh/Bohr 时启用。如果 MEP 上有两个或更多能量极大点，NEB 计算早期选中的攀爬映像可能并不靠近最高的极大点。此时程序可在后续迭代中自动改选攀爬映像。对于无势垒反应，不启用攀爬映像。计算成功完成后，CI-NEB 的攀爬映像坐标写入 '\_NEB-CI$\_$converged.xyz'，普通 NEB 的最高能量映像坐标写入 '\_NEB-HEI$\_$converged.xyz'。

CI-NEB 可通过监测所有映像上的力或仅监测攀爬映像上的力来判断收敛（关键词：*convtype*）。如果目标是定位连接反应物态与产物态的最高能量鞍点，可采用后一种判据，大幅减少计算量。对攀爬映像，需同时监测原子力的最大笛卡尔分量绝对值与均方根值，即 $\max(|\textbf{F}_\text{ci}|), \text{RMS}(\textbf{F}_\text{ci})$。若监测 CI-NEB 中所有映像的收敛情况，通常可为普通映像采用比攀爬映像宽松的容差。默认情况下，普通映像的容差是攀爬映像的 10 倍；可用 *tol_scale* 更改这一倍数。为使攀爬映像充分收敛至鞍点，原子力最大分量绝对值的容差通常可设为 $5\cdot 10^{-4}$ Eh/Bohr。

## 生成初始路径

在任何 NEB 或 CI-NEB 计算中，如何生成反应物与产物能量极小点之间的初始路径都是关键问题之一（关键词：*interpolation*）。推荐采用依赖于映像的成对势（IDPP）法 {cite}`IDPP2014`。另一种更简单的方法是在笛卡尔坐标下线性插值。无论采用哪种方法，用户都应检查初始路径（见文件 basename$\_$initial$\_$path_trj.xyz），确认路径合理。

默认情况下，程序根据共价键连接关系识别端点结构中的片段。若任一端点结构中检测到两个片段，程序会自动调整该结构，使片段间距不超过指定上限，默认为 3.5 Å。

笛卡尔坐标线性插值可能导致原子重叠，使初始原子力很大，甚至引起 SCF 迭代发散。IDPP 法对反应物和产物极小点结构中相邻原子的成对距离进行插值，再生成一条尽可能符合这些距离的路径，从而缓解上述问题。由于原子对距离的数目远多于原子坐标数，需要通过极小化以下目标函数来确定初始路径：

$$
S_\kappa^{\text{IDPP} }( r_i) = \sum_A^M \sum^M_{B > A} w(d_{AB}) \left(d_{AB}^\kappa - d_{AB}\right)^2
$$ (eq:idpp)

其中，$d_{AB}$ 为原子 $A$ 与 $B$ 在中间映像 $i$ 中的间距。$d^\kappa_{AB}$ 为同一映像中原子 $A$ 与 $B$ 之间的理想插值距离。权重函数 $w$ 使较短的键长具有较大权重，从而抑制不必要的断键。该权重函数为 $w = (d_{\text{AB} })^{-4}$。IDPP 路径可避免原子重叠，与笛卡尔坐标线性插值相比，还可能得到更接近 MEP 的路径{cite}`IDPP2014`。求取 IDPP 路径时，先在两个端点结构的笛卡尔坐标之间作线性插值，再以此为起点，用 IDPP 目标函数进行 NEB 计算。由于无需进行电子结构计算，这一步的计算量很小。初始路径可能出现共价键断裂，也可能远离最优 MEP。遇到这种情况，默认算法会自动识别并重新生成一条不同的 IDPP 初始路径。如此反复，直到得到一条没有多余化学键变化的初始路径，或用尽所有初始路径选项后选出最佳初始路径。无论如何，用户在开始 NEB 计算前都应检查初始路径。用户可通过与 'idpp' 相关的关键词调整 IDPP 计算设置，但默认值应可满足大多数应用的需要。注意，IDPP 使用的长度单位为埃，而非原子单位。求取原子 $A$ 与 $B$ 在映像 $i$ 中的理想插值距离矩阵 $d_{AB,\ i}^\kappa\,$，最简单的方法是按下式作线性插值：

$$
d_{AB,\ i}^\kappa = d_{AB}^{initial} + P_{i} * \left(d_{AB}^{final} - d_{AB}^{initial}\right)\,,
$$

其中，$P_{i} = \frac{i}{n_{im} - 1}$ 表示映像 $i$ 在路径上的位置，取值从 0（初始映像）到 1（最终映像），$n_{im}$ 为映像总数。

由于线性距离插值未必理想，也可选择考虑原子间成键情况的分段线性距离插值方案。对于初始和最终映像，若原子 $A$、$B$ 之间的距离满足 $d_{AB} < t_{bond} = t_{c}\left(R_{A}^{cov} + R_{B}^{cov}\right)\,,$，则判定两原子成键。输入因子 $t_{c}$ 控制成键判定距离，默认为 1.3；$R_{X}^{cov}$ 为原子 $X$ 的共价半径。如果仅在一个端点结构中判定两原子成键，则对距离作两段线性插值，以求得 $d_{AB, i}^{\kappa}$。第一段在成键端点的原子间距与 $t_{bond}$ 之间插值，第二段在 $t_{bond}$ 与断键端点的原子间距之间插值。两段在路径位置 $P_{join}$ 处相接，其默认值 0.5 对应两端点映像间路径的中点。若两原子在初始结构中成键、在最终结构中不成键，插值公式为：

$$
d_{AB,\ i}^{\kappa} = \begin{cases} d_{AB}^{initial} 
+ \frac{P_{i}\left(t_{bond} - d_{AB}^{initial}\right)}{P_{join}}\,,\ \hspace{11pt}\text{if}\ P_{i} < P_{join}\\
d_{AB}^{final} - \frac{(1 - P_{i})\left(d_{AB}^{final} - t_{bond}\right)}{\left(1.0 - P_{join}\right)}\,,\ \text{if}\ P_{i} \geq P_{join}\,.\end{cases}
$$

若两原子在最终结构中成键、在初始结构中不成键，插值公式为：

$$
d_{AB,\ i}^{\kappa} = \begin{cases} d_{AB}^{initial} 
- \frac{P_{i}\left(d_{AB}^{initial} - t_{bond}\right)}{1 - P_{join}}\,,\ \hspace{11pt}\text{if}\ P_{i} < 1 - P_{join}\\
d_{AB}^{final} + \frac{(1 - P_{i})\left(t_{bond} - d_{AB}^{final}\right)}{P_{join}}\,,\ \text{if}\ P_{i} \geq 1 - P_{join}\,.\end{cases}
$$

在多数情况下，采用这种分段线性插值后，原子间距在成键区的增加比在非键区更慢，因而能更细致地描述断键过程，即键长变化对能量影响最大的区域。若间距在非键区的变化反而比在成键区更慢，程序会退回到常规线性距离插值。

对于较棘手的体系，即使从两个端点结构之间的笛卡尔坐标线性插值出发，进行 IDPP NEB 计算，也可能得不到合理的初始路径。例如，线性插值可能使某些原子在中间映像中彼此过于接近，导致即使用 IDPP 目标函数完成 NEB 优化，仍然出现断键。此时可避免线性插值，改从两个端点出发向路径中依次添加映像，通常能得到合理的初始路径。这种方法称为序贯 IDPP（S-IDPP）{cite}`Schmerwitz2024a`。两端各有一组映像，每组内部采用相同的弹簧常数，而两组之间采用较小的弹簧常数，使组间距离大于组内映像间距。先通过 NEB 计算使最靠近路径中心的映像收敛，再在最靠近中心的两个映像之间、距已收敛映像适当的位置加入新映像。重复这一过程，直至达到指定的映像数。对最靠近中心的映像使用改进的切向量定义，始终将它们视作路径上的极值点，即取通向相邻映像的归一化距离向量的平均值。用于构建 S-IDPP 初始路径的映像数可以不同于随后进行电子结构计算的 NEB 映像数。在 S-IDPP 中采用偶数个映像有时更有利，因为此时初始路径的正中没有映像；随后再通过一次 IDPP NEB 计算调整为所需的奇数个映像。此选项默认开启，也可关闭。若体系涉及较大基团的大幅转动，在 S-IDPP 计算中使用双倍映像数可提高稳健性。程序随后会自动移除一半映像，再进行涉及电子结构计算的 NEB 优化。双倍映像选项默认关闭。

程序会检查按所选设置生成的初始路径，判断是否有不必要的断键或成键。若原子 $A$ 与 $B$ 的距离满足 $d_{AB} < t_{bond} = t_{c}\left(R_{A}^{cov} + R_{B}^{cov}\right)\,,$，则判定二者成键。其中，$t_{c}$ 是控制成键判定距离的输入因子，默认为 1.3；$R_{X}^{cov}$ 为原子 $X$ 的共价半径。如果原子 $A$ 和 $B$ 在两端点的连接关系相同，则它们之间沿途发生的任何连接变化均视为多余。如果两端点的连接关系不同，则只允许变化一次，初始路径上其余的连接变化均视为多余。只要路径上出现多余的连接变化，程序就会系统地改变 S-IDPP 设置以生成更多初始路径，直至找到不含多余变化的路径。超参数搜索遍历 *SIDPP_Reparam*、*SIDPP_Energy_Weighted_Tangent*、*SIDPP_Even_NIm, SIDPP_Double_NIm*、*SIDPP_Ideal_Springconst* 的设置，并为 *SIDPP_Tol_MaxF* 尝试四个值（0.05、0.01、0.005、0.001）；除用户所选设置外，共有 128 种组合。一旦找到不含多余连接变化的初始路径，就终止搜索。极少数情况下，所有候选初始路径都存在多余变化，程序默认选取多余变化最少的路径。若希望此时中止计算以便自行检查初始路径，可设置 *SIDPP_HyperSearch_StrictConnectivity*。

:::{note}
在某些情况下，例如分子中位阻很大的基团发生转动时，反应可能必须沿 MEP 先断开一个键、随后再使其形成。因此，按上述判据完全排除“多余”连接变化的初始路径未必总是所需的路径。
:::

用户有时对鞍点构型已有初步判断，或已通过较低理论水平的计算估计了反应路径。使用 'NEB_TS_XYZFile' 关键词，可在生成初始路径时将指定的中间构型作为一个映像纳入其中。由于该映像会在 NEB 计算中与其他中间映像一起优化，初猜不必十分准确。

如果检查初始路径时发现问题，例如出现不必要的断键，通常可在初始插值中加入一个合理的构型来避免这类问题。如果 NEB 计算在指定的最大迭代次数内未能收敛至 MEP（或鞍点），还可从 'allxyz' 文件（见 basename_MEP.allxyz）重启计算；程序会在每次优化迭代后将该文件写入磁盘。使用先前 CI-NEB 的输出启动普通 NEB 计算，或反过来操作时，弹性带可能需要若干次迭代来调整映像分布，具体取决于所选的弹簧类型和 NEB 方法。

如果 GFN-xTB 方法能较好地描述该体系，也可在 XTB 水平生成初始路径。关键词 'XTB0'、'XTB1'、'XTB2' 分别对应 GFN0-xTB {cite}`pracht2019xtb`、GFN-xTB {cite}`grimme2017xtb` 和 GFN2-xTB {cite}`grimme2019xtb`。此时，先在选定的 XTB 水平上进行 NEB 计算，以改进 IDPP 初始路径。若该计算成功，则将 XTB 水平所得的整条 MEP 用作初始路径；若未成功，则采用原先的 IDPP 初始路径。

另一种利用 XTB 的选项是 'XTBTS'（'XTB0TS'、'XTB1TS' 或 'XTB2TS'）。此时在 XTB 水平上进行 NEB-CI 计算，以改进 IDPP 初始路径。若计算成功，则以所得攀爬映像结构作为过渡态初猜，再分两段生成最终采用的 IDPP 初始路径：先由反应物连至过渡态初猜，再由过渡态初猜连至产物。如果 XTB 水平的 NEB-CI 计算未成功，则使用原先的 IDPP 初始路径。

## 消去平动和转动自由度

对分子体系进行 NEB 和 CI-NEB 计算时，应通过投影消去对应于体系整体转动和平动的六个自由度（线性分子为五个）。这一操作可在计算开始时执行，也可在每个优化步执行（关键词：*quatern*）。后一种情况下，先将各映像的几何中心平移至原点，再用四元数法 {cite}`marko2016` 构造旋转矩阵，使相邻两个映像之间的均方根偏差最小。随后，视是否采用固定中心（关键词：*fix_center*）而定，各映像或保持在该位置，或平移回原来的位置。每个优化步均对每一对相邻映像重复此过程。此外，还将 NEB 有效力的合力置零（关键词：*remove_extern_force*）{cite}`removetranslation1998`。

```{index} 微动弹性带法; NEB 优化
```
(sec:structurereactivity.optimization.neb)=
## 使用微动弹性带法进行优化 

综上，微动弹性带（NEB）方法用于寻找势能面上连接给定反应物和产物态极小点的最小能量路径（MEP）。首先生成初始路径，用一组离散的原子构型表示，称为体系的映像。映像数由用户指定，必须足够多，以保证路径有足够的分辨率。Ásgeirsson 等人的文章{cite}`Asgeirsson2021`和 {ref}`sec:structurereactivity.neb` 一节详细介绍了 ORCA 中的实现，后者还列出了输入选项。NEB 方法最常用于寻找势能面上连接给定初态和终态的路径中能量最高的鞍点，以确定相应的过渡态。爬升映像 NEB（CI-NEB）可严格收敛到一阶鞍点：能量最高的映像沿路径切线向能量升高的方向移动，同时沿正交方向向低能处弛豫。寻找一阶鞍点的另一种方法是 NEB-TS，它先以较宽松的收敛阈值进行 CI-NEB 计算，再切换到 OptTS 方法，直至收敛到鞍点。对于复杂反应，若 ScanTS 方法失效，或必须通过二维弛豫势能面扫描才能为 OptTS 找到合适的初始猜测结构，这种组合方法可能是合适的选择。对于路径拖尾很长的复杂过渡态，zoomNEB 变体是合适的选择。有关 ORCA 中各种 NEB 变体的详细信息，请参阅 {ref}`sec:structurereactivity.neb` 一节。

在最简单的用法中，NEB、NEB-CI 和 NEB-TS 只需要反应物与产物的构型（一个通过 xyz 块给出，另一个通过关键词 neb_end_xyzfile 指定）：

```orca
!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI
        # or !Fast-NEB-TS  (corresponds to IDPP-TS defined
	# in the NEB-TS manuscript)
        # or !Loose-NEB-TS (corresponds to default NEB-TS
	# in the NEB-TS manuscript)
%neb
 neb_end_xyzfile "final.xyz"
end
```

以下以乙酸分子内质子转移为例，说明如何运行 NEB-TS。最简输入如下：

```orca
!XTB NEB-TS
%neb
 neb_end_xyzfile "final.xyz"
end

*xyz 0 1
C      0.416168     0.038758    -0.014077
C      0.041816     0.011798     1.439610
O      1.524458     0.176600    -0.453888
O     -0.654209    -0.127881    -0.803857
H     -0.391037    -0.126036    -1.737478
H     -0.913438     0.507022     1.585301
H     -0.057787    -1.026455     1.750845
H      0.819515     0.485425     2.030252
*
```

其中，final.xyz 保存对应的产物结构，即质子位于另一个氧原子上的结构。

此处的初始路径合理，经过五次 NEB 迭代后即可启用攀爬映像（CI）计算。

```
Starting iterations:

Optim.  Iteration  HEI  E(HEI)-E(0)  max(|Fp|)   RMS(Fp)    dS
Switch-on CI threshold               0.020000
   LBFGS     0      4    0.081017    0.073897   0.018915  3.2882
   LBFGS     1      5    0.070244    0.056668   0.013913  3.2770
   LBFGS     2      5    0.062934    0.038972   0.008763  3.3376
   LBFGS     3      5    0.057358    0.032076   0.006535  3.3950
   LBFGS     4      4    0.053260    0.019015   0.003599  3.4826

Image 4 will be converted to a climbing image in the next iteration (max(|Fp|)<0.0200)

Optim.  Iteration  CI   E(CI)-E(0) max(|Fp|)   RMS(Fp)    dS     max(|FCI|)   RMS(FCI)
Convergence thresholds             0.020000   0.010000            0.002000    0.001000
```

再经过几次迭代，CI 计算即收敛：

```
*********************H U R R A Y*********************
***        THE NEB OPTIMIZATION HAS CONVERGED     ***
*****************************************************
```

随后程序输出 MEP 汇总信息：

```
---------------------------------------------------------------
                         PATH SUMMARY              
---------------------------------------------------------------
All forces in Eh/Bohr.

Image Dist.(Ang.)    E(Eh)   dE(kcal/mol)  max(|Fp|)  RMS(Fp)
  0     0.000     -14.45993      0.00       0.00011   0.00004
  1     0.426     -14.44891      6.91       0.00092   0.00033
  2     0.652     -14.42864     19.63       0.00084   0.00038
  3     0.805     -14.41132     30.50       0.00075   0.00027
  4     0.932     -14.40562     34.08       0.00057   0.00018 <= CI
  5     1.044     -14.41047     31.03       0.00057   0.00024
  6     1.153     -14.42200     23.80       0.00103   0.00034
  7     1.280     -14.43666     14.60       0.00098   0.00037
  8     1.476     -14.45106      5.56       0.00106   0.00033
  9     1.869     -14.45988      0.03       0.00013   0.00006
```

程序还会输出最高能量映像（或攀爬映像）的详细信息：

```
---------------------------------------------------------------
               INFORMATION ABOUT SADDLE POINT     
---------------------------------------------------------------

Climbing image                            ....  4 
Energy                                    ....  -14.40561577 Eh
Max. abs. force                           ....  9.5976e-04 Eh/Bohr

-----------------------------------------
  SADDLE POINT (ANGSTROEM)
-----------------------------------------
C      0.040867     0.007347    -0.497635 
C     -0.075595     0.017879     0.979075 
O      1.122340     0.126074    -1.145534 
O     -0.928470    -0.137946    -1.298318 
H      0.165808    -0.021676    -2.055704 
H     -0.996979     0.514720     1.271668 
H     -0.116377    -1.013504     1.327873 
H      0.788406     0.507105     1.418575 

-----------------------------------------
  FORCES (Eh/Bohr)
-----------------------------------------
C     -0.000646    -0.000111     0.000086
...

-----------------------------------------
  UNIT TANGENT
-----------------------------------------
C     -0.246569    -0.031821    -0.019359
...

 => Unit tangent is an approximation to the TS mode at the saddle point

Next a TS optimization is performed on the CI from the NEB run.
```

最后进行过渡态优化。优化结束后，将过渡态结构纳入路径，更新 MEP 信息：

```
---------------------------------------------------------------
                      PATH SUMMARY FOR NEB-TS             
---------------------------------------------------------------
All forces in Eh/Bohr. Global forces for TS.

Image     E(Eh)   dE(kcal/mol)  max(|Fp|)  RMS(Fp)
  0     -14.45993     0.00       0.00011   0.00004
  1     -14.44891     6.91       0.00092   0.00033
  2     -14.42864    19.63       0.00084   0.00038
  3     -14.41132    30.50       0.00075   0.00027
  4     -14.40562    34.08       0.00057   0.00018 <= CI
 TS     -14.40562    34.08       0.00033   0.00013 <= TS
  5     -14.41047    31.03       0.00057   0.00024
  6     -14.42200    23.80       0.00103   0.00034
  7     -14.43666    14.60       0.00098   0.00037
  8     -14.45106     5.56       0.00106   0.00033
  9     -14.45988     0.03       0.00013   0.00006
```

此处同时输出 TS 与 CI，以便比较。

## 路径的重新参数化

在某些情况下，每隔 $N$ 次迭代沿路径重新分布映像会有帮助（类似于弦方法 {cite}`E2002`；关键词：*reparam*）。程序根据坐标和路径切向量，用一次或三次多项式对路径进行插值，然后沿插值路径均匀布置映像。用户可指定 $N$，也可通过 *reparam_type* 选择插值类型。若路径分辨率较高，切向量估计也较准确，三次插值通常效果更好；线性插值对切向量的依赖较弱，通常更稳健。

## 可供分析的输出

每次迭代后，程序利用能量及原子力沿路径的切向分量进行分段三次多项式插值，得到沿路径的能量剖面 {cite}`Henkelman2000a`。插值可以揭示中间映像之间的 MEP 特征。每个优化步的插值结果均写入 'interp' 文件（见 basename.interp）。NEB 和 CI-NEB 计算的开销可能很大。若需分析计算出了什么问题，可查看 '.log' 文件，其中记录了计算类型、能量、路径长度、弹簧力、原子力等信息。

## 重要警告信息

优化过程中会执行若干检查，以便及时发现问题。其中一项是计算沿路径依次通过前一映像、当前映像和后一映像的两条线段之间的转角。若转角过大，例如超过 90$^\circ$，则切向量估计很可能已不准确，需要提高路径分辨率。若转角接近 180$^\circ$，映像次序可能已经错乱。特别是在后一种情况下，可以考虑终止计算，在下一次计算中增加中间映像数。已有计算中的部分信息（例如鞍点初猜）仍可用于新计算。

另一个需要留意的问题是路径上是否存在中间极小点。如果连续 $M$ 次迭代都观察到中间极小点（$M$ 由用户指定），程序会警告路径上可能存在中间极小点。此时应检查计算状态、路径及收敛情况。如果计算进展正常并趋于收敛，最好让它运行至结束。不过，一般而言，最好以中间极小点为界，对其两侧的 MEP 分别进行 NEB 计算。当该中间势阱相对于反应物和产物的能量极小点都很深时，尤其应如此处理。

在这种情况下，选取最接近该疑似中间极小点的映像并进行结构优化，再将所得构型用作后续 CI-NEB 计算的初态或终态。

## 并行运行

若输入指定的进程数（NProcs）大于 1，NEB 会自动以多进程模式启动：

NProcs \<= NImages

: NProcs 个进程同时独立处理 NProcs 个映像，每个映像分配 1 个进程。取 NProcs = X\*NImages（例如 X = 1 或 0.5）。

NProcs \> NImages

：NProcs 个进程处理 NImage 个映像，每个映像由 (NProcs/ NImages) 个进程处理。若要为每个映像的计算分配多于 1 个进程，请取 NProcs = X\*NImages（例如 X = 2, 3, 4, \...）。

注意：在第二种情况下，如果使用多个计算节点，需要定义 ORCA 专用环境变量 RSH_COMMAND，告诉 NEB 驱动程序如何连接各节点（设为 'rsh' 或 'ssh'）。此设置未必适用于所有排队系统。

如果能量和力的计算很快（例如采用半经验方法时），为每个映像分配多个进程并无收益。启动和结束 MPI 所花的时间可能超过并行处理节省的时间。

```{index} 微动弹性带法; Zoom-NEB
```
## Zoom-NEB

ORCA 的这一实现包含初步版本的 Zoom-NEB（Z-NEB）方法，旨在提高鞍点附近的路径分辨率，从而比常规 CI-NEB 更精确地定位鞍点。Z-NEB 自动分两步执行。第一步先进行 CI-NEB 计算，使路径粗略收敛至 MEP。随后识别路径上最高能量极大点的邻域，在该区域内重新布置一组映像。第二步从这条新路径启动自由端点 CI-NEB 计算，按照原子力垂直于路径的分量优化端点，使第二次 CI-NEB 计算的端点也收敛至 MEP。为保持 CI-NEB 的并行方式，两次计算采用相同数量的可移动映像。

```{index} 微动弹性带法; NEB-TS
```
(sec:structurereactivity.neb.nebts)=
## NEB-TS

将双端方法（如 NEB）与单端方法（如本征向量跟踪法）相结合，可能是搜索鞍点最高效的方式。ORCA 将 EW-CI-NEB 与 EF P-RFO（本征向量跟踪分区有理函数优化）相结合，称为 NEB-TS 方法 {cite}`Asgeirsson2021`。

在 NEB-TS 中，先用 EW-CI-NEB 使路径部分收敛至 MEP，由此逼近鞍点；当攀爬映像达到规定的容差时，即停止沿 MEP 优化各映像。如 {numref}`fig:nebts-mb` 所示，随后以攀爬映像为后续本征向量跟踪计算提供较准确的初猜构型，并依据攀爬映像处的切向量选择待跟踪的本征向量。此时的切向量应已能较准确地近似鞍点处的不稳定模式。本征向量跟踪所需的初始 Hessian 矩阵可解析计算（若相应方法支持），也可采用 Almlöf 经验 Hessian 矩阵 {cite}`fischer1992phys`。若采用 Almlöf 矩阵，则利用攀爬映像两侧相邻映像上的原子力，通过有限差分估算攀爬映像处的曲率，并据此缩放所选本征向量对应的本征值，使本征向量跟踪计算从具有正确曲率特征的 Hessian 矩阵出发。本征向量跟踪计算的设置可通过常规的 '%geom' 块修改。

(fig:nebts-mb)=
:::{figure} ../../images/nebts_mb.*

NEB-TS 方法在二维 Müller-Brown 势能面 $E(x,y)$ 上的计算示意图 {cite}`Muller1979`。从反应物与产物能量极小点之间的线性插值路径出发，取 $M=10$。CI-NEB 算法使各映像沿垂直于当前路径（红色曲线）的方向移动，直到路径粗略收敛至最小能量路径（白色虚线）。此时攀爬映像提供了鞍点的近似构型，以此启动本征向量跟踪分区有理函数优化，即可快速而准确地定位路径上能量较高的一阶鞍点。图引自文献 {cite}`Asgeirsson2021`。
:::

```{index} 微动弹性带法; FAST-NEB-TS, 微动弹性带法; LOOSE-NEB-TS
```
## FAST-NEB-TS 与 LOOSE-NEB-TS

自首次实现 NEB-TS 以来，我们进一步研究了多种设置与变体，见 {cite}`Asgeirsson2021`。根据这些结果，ORCA 实现了两种新算法及其配套收敛阈值。FAST-NEB-TS 对应论文中的 IDPP-TS，LOOSE-NEB-TS 对应论文定义的 NEB-TS 默认设置。这两种方法的稳健性略低，但所需的 NEB 循环次数显著减少。

## NEB / NEB-TS 与 TD-DFT

NEB 与 NEB-TS 算法现也可与 TD-DFT 配合使用。 例如，以下输入

```orca
! NEB-TS
%neb 
 product "product.xyz"
end
%tddft
 NRoots 1
 IRoot 1
end
```

不仅计算第一激发态的 MEP 和过渡态，还会在 NEB 收敛后输出沿该 MEP 的激发态和基态能量：

```orca
-----------------------------------------
Image    E0      Root  1
-----------------------------------------
  0   -67.203     0.000
  1   -66.443     1.517
  2   -54.382     5.774
  3   -42.483    10.473
  4   -32.798    14.323
  5   -28.056    16.108
  6   -34.102    13.915
  7   -48.125     8.249
  8   -64.188     2.212
  9   -67.066     0.018
```

也可以在基态势能面上进行 NEB-TS 计算，同时获取激发态势能面的信息，输入如下： at the same time gain information on the excited PES via the input:

```orca
! NEB-TS
%neb 
 product "product.xyz"
end
%tddft
 NRoots 1
 IRoot 0
end
```

在该 NEB 计算过程中，只求取基态能量和梯度。待 NEB 收敛后，再为每个映像计算所需的激发态能量，由此得到 MEP 上各态的能量排序：

```orca
-----------------------------------------
Image    E0      Root  1
-----------------------------------------
  0     0.000   121.545
  1     6.281   128.198
  2    21.434   143.835
  3    35.437   151.581
  4    43.223   155.579
  5    43.235   155.501
  6    35.472   151.495
  7    21.498   143.715
  8     6.395   128.060
  9     0.166   121.425
```

```{index} 微动弹性带法; NEB 关键词
```
(sec:structurereactivity.neb.keywords)=
## 关键词汇总

可使用以下关键词：

```orca
! NEB           # NEB calculation
! NEB-CI        # Climbing Image NEB calculation
! NEB-TS        # NEB calculation plus subsequent TS optimization
! FAST-NEB-TS   # NEB calculation with one iteration only plus subsequent TS opt.
! LOOSE-NEB-TS  # NEB calculation with default convergence criteria
                # from NEB-TS paper
! TIGHT-NEB-TS  # NEB calculation with tighter convergence criteria plus 
                # subsequent TS optimization
! ZOOM-NEB      # NEB calculation plus zoomed NEB calculation
! ZOOM-NEB-CI   # Climbing Image NEB plus zoomed climbing image NEB calculation
! ZOOM-NEB-TS   # NEB calculation plus zoomed NEB calculation plus subsequent
                #  TS optimization
! NEB-IDPP      # IDPP (Initial Path) NEB calculation - for estimation of path
                #  length
%neb
   Product "product.xyz" # product structure. Input is mandatory.
   NImages  8         # default 8. Number of images without fixed endpoints, 
                      #  for free_end total number of images
   PrintLevel   1     # default 1. Normal printout. Use 0 for no printout, higher 
                      #  numbers (<=4) for more detailed printout.
                      
   TS "TSGuess.xyz"   # Provide guess for the TS structure. Images 
                                  #  are interpolated between reactant and TS guess
                                  #  and between TS guess and product.
   NEB_TS_Image     3 # default -1. Number of the image the TS guess is used for.
                      #  If not defined (=-1), the image which gives lowest RMSD
                      #  for all image distances is used.
                      
 # Restart option: After each iteration the NEB method stores all image 
 # structures in an .allxyz file. In case of an abort this file can be used 
 # for a restart. File should contain the structures for all images.
   Restart_ALLXYZFile "NEB1.allxyz"# use the trajectory from file if filename is 
                                   #  provided 

 # Alternatively, NEB can be started on user-prepared wavefunctions for each image.
 # The names of these wavefunction files should consist of a user-chosen basename
 # and the extension '_imN.gbw', where N is the image number.
 # The basename should be provided in the input, ORCA will add extension '_imN.gbw' 
   Restart_GBW_BaseName "NEB2"     # use the wavefunctions from file NEB2_imN.gbw  

 # Check SCF convergence: If true, SCF convergence is checked for and 
 # calculation aborts if: 
 # -any of the images does not show SCF convergence in four subsequent cycles.
 # -any of the images does not show SCF convergence in two subsequent cycles
 #  after the gradient is converged.
   CheckSCFConv     true           # default true  
   
 # PDB file input format:
   Product_PDBFile  "product.pdb"  # Product structure in pdb format. If this is
                                   #  given, xyz does not need to be given.
   TS_PDBFile       "TSGuess.pdb"  # TS guess structure in pdb format. If this is 
                                   #  given, xyz does not need to be given. 
   Free_End         false          # Use free-end NEB. In this case the NImages 
                                   #  corresponds to the total number of images.
   PreOpt           false          # do optimization of reactant and product in  
                                   #  internal coordinates before NEB starts
   NSteps_FoundIntermediate  30    # Number of steps the intermediate has to be 
                                   #  present
   AbortIf_FoundIntermediate false # If an intermediate is found abort the run.
   NPTS_Interpol    10             # Number of abscissa in cubic polynomial 
                                   #  interpolation   
   Interpolation    IDPP           # Method to generate the images based on the 
                                   #  reactant, product (and potentially TS guess)
                                   # linear 
                                   # IDPP 
                                   # XTB0TS  - TS on GFN0-xTB level 
                                   # XTB0    - entire path on GFN0-xTB level 
                                   # XTB1TS  - TS on GFN1-xTB level 
                                   # XTB1    - entire path on GFN1-xTB level 
                                   # XTB2TS   - TS on GFN2-xTB level 
                                   # XTB2     - entire path on GFN2-xTB level 
   Prepare_Frags    true           # Analyze endpoint structures for fragments.
                                   #  If two fragments are detected in an
                                   #  endpoint structure, reduce distance to
                                   #  maximum distance given by Max_Frag_Dist
   Max_Frag_Dist    3.5            # Maximum allowed fragment distance. If they
                                   #  are farther apart, reduce the distance to
                                   #  this value (Ang.)
   Bond_Cutoff      1.2            # Factor to multiply sum of covalent radii of
                                   #  two atoms by. If the distance is smaller
                                   #  than the result, the atoms are considered
                                   #  bonded.
                                   
  # The formulation used to estimate the tangent to the path
   Tangent improved                # improved (default)
                                   # original

  # The type of the spring interaction parallel to the path. Original springs apply 
  # spring interaction between each degree of freedom of adjacent images, while 
  # 'image' springs apply a spring interaction between the images
  # Spring type  
   SpringType image                # image / distance (default)
                                   # dof / original
                                   # ideal                                    
   SpringConst  0.01               # The spring constant used to scale the spring 
                                   #  forces parallel to the path. If energy-
				   #  weighted springs are used. This parameter
				   #  gives the lower bound value of the spring
				   #  constant     
   SpringConst2 0.1                # If energy-weighted spring forces are used.
                                   #  This parameters give the value for the upper
                                   #  bound value of the spring constant.
   Energy_Weighted true            # Employ energy-weighted springs. When 
                                   #  energy-weighted springs are used, the
                                   #  images tend to accumlate in higher energy
                                   #  regions of the path. 
   
  # The type of the spring interaction perpendicular to the path. The perpendicular
  # spring is introduced via a scaling function: cos, tan, costan, which all use 
  # the spring component perpendicular to the path. 
  # DNEB is the doubly nudged elastic band method.                                 
   PerpSpring    no                # no      (default)   
                                   # cos        
                                   # tan        
                                   # cosTan
                                   # DNEB 
                                    
    LLT_Cos true                   # Enables the cos-type spring force 
                                   #  acting perpendicular to the band.
   
  # Translational and rotational degrees of freedom
  Quatern     always           # no, 
                               # startonly
                               # always (default)
  # Fix_center specifies whether the centroid of each image should be
  # constrained to the origin of the coordinate system or to the center 
  # of each image individually.   
  Fix_center  True                

  # Fix_center specifies whether the centroid of each image should be
  # constrained to the origin of the coordinate system or to the center 
  # of each image individually.   
  Remove_extern_Force  True    # Removes the net effective NEB force before
                               #  translation of the path
  
  # Options for Free-End NEB
   Free_End_Type    Perp       # Type of optimization of endpoints in free-end
                               #  NEB.
                               # contour - constrain endpoints to a fixed
                               #  contour with energy EC, see below
                               # perp - allow end points to move according to
                               #  perp. spring force
                               # full - allow to move according to full force,
                               #  i.e. relax to energy minimum
   Free_End_EC                 # Energy contour value for image 0 - needed for
                               #  free_end_type = contour
   Free_End_EC_End             # Energy contour value for image N - needed for
                               #  free_end_type = contour
   Free_End_Kappa              # harmonic restraint term - needed for
                               #  free_end_type = contour
   
                                    
 # Monitor convergence for all images or only the CI.                       
 # Convergence type
   ConvType all                    # all   (default)
                                   # CIOnly  

   CI false                        # Do Climbing image NEB

   NEB_TS false                    # Do CI NEB and subsequent TS opt.
                      
 # Convergence tolerance. In Eh / Bohr (except Tol_Scale ).
   Tol_MaxFP_I      1.e-3  # Default. The convergence tolerance for the 
                           #  maximum component of the atomic force 
                           #  perpendicular to the path.
   Tol_RMSFP_I      5.e-4  # Default. The convergence tolerance for the rms
                           #  atomic force perpendicular to the path. Only
                           #  applies to regular images.
   Tol_MaxF_CI      2.e-3  # The convergence tolerance for the maxmimum 
                           #  component of the atomic force acting on the CI. 
                           #  Only applies to (ZOOM-)NEB-CI/-TS calculations.
                           #  Default is 5.e-4 (-CI) and 2.e-3 (-TS)
   Tol_RMSF_CI      1.e-3  # The convergence tolerance for the rms atomic 
                           #  force acting on the CI. Only applies to (ZOOM-)NEB-CI.
                           #  Default is 2.5e-4 (-CI) and 1.e-3 (-TS)
   Tol_Turn_On_CI   2.e-2  # Thresholds for max. atomic force for switching on 
                           #  CI in (ZOOM-)NEB-CI and (ZOOM-)NEB-TS. 
                           #  Defaults: 0.02 for LBFGS, 0.2 for VPO and FIRE
   Tol_Scale        10.0   # For convergence type 'all' the user can scale 
                           #  the convergence tolerance of the regular images 
                           #  relative to the CI values using this 
                           #  multiplicative factor. Only applies to (ZOOM-)NEB-CI
                           #  and (ZOOM-)NEB-TS calculations.
   
  # Interpolation and redistribution of the path is performed every 'reparam' 
  # iterations. The type of interpolation is set by reparam_type.
   Reparam_type linear   # Cubic
                         # Linear (default)
   Reparam 0             # No. of iterations after which the path should be 
                         #  reparametrized
                         #  0 (default) means: reparametrization is off
   Tol_Reparam 0.0       # User-defined threshold at which the path should be 
                         #  reparametrized
                         # 0.0 (default) means: reparametrization is off 
  # The optimization method used to converge the band on the MEP / saddle point. 
  # The L-BFGS is more aggressive and efficient, but also more error-prone. 
  # VPO is conservative and robust.
   Opt_Method LBFGS      # LBFGS   (default)          
                         # VPO   
                         # FIRE
                         # BFGS  
                   
 # Options Optim. Method
   Maxmove  0.1    # maximum component allowed per step. Default is 0.1 (LBFGS) 
                   # and 0.2 (VPO / FIRE)
   Stepsize 1.0    # multiplicative factor to scale the size of the step in each 
                   # optimization cycle.
                   # Default is 1.0 (LBFGS) and 0.5 (VPO / FIRE)
   MaxIter  500    # Maximum number of iterations.
                   # 500 for LBFGS, 1000 for VPO / FIRE.
   Local    false  # Use local optimization. 
                   # Default is false for NEB, but true for (ZOOM-)NEB-CI/-TS.
                         
 # Options LBFGS 
   LBFGS_Mem      20    # the number of previous steps to be kept in memory and 
                        # used to construct the approximate Hessian matrix.
   LBFGS_DR 1.e-3       # Size of the finite difference step taken at the 
                        # initialization of L-BFGS
   LBFGS_Restart_On_Maxmove true  # Re-initialize L-BFGS for the next step when 
                                  # the 'max-move' limit is reached.
   LBFGS_Reparam_On_Restart false # Re-parametrize when L-BFGS is re-initialized
   LBFGS_Precondition true        # If true, then after initialization, the curvature
                                  # curvature along direction of the force is
				  # estimated and used to determine the first step

 # FIRE parameters 
   FIRE_INITIAL_DAMP 0.1   # Initial value for the damping factor
   FIRE_DAMP_DECR"   0.99  # Decrease of the damping factor
   FIRE_STEP_INCR"   1.1   # Factor to increase the stepsize
   FIRE_STEP_DECR"   0.5   # Factor to decrease the stepsize
   FIRE_MAX_STEP"    5.0   # Default is 10 x Stepsize
   FIRE_RETENTION"   5     # Retention before starting acceleration 

 # Options Zoom
   Tol_Turn_On_Zoom  0.1   # use ZOOM-NEB(-CI/TS)
   Zoom_Offset       1     # if manual selection is chosen, how many
                           #  images away from CI should be chosen
   Zoom_Auto         true  # automatically select zoom region
   Zoom_Alpha        0.5   # determines how much of the barrier 
                           #  zoom-auto should select
   Zoom_Interpolation      # linear (default)
                           # cubic
   Zoom_PrintFullTrj       # print full trajectory including fixed region 
                           # during Zoom
   
 # Set of parameters to adjust the IDPP pre-optimization when generating the
 # the initial path.

 # Options IDPP 
   IDPP_NMax                     7000  # maximum number of cycles allowed in IDPP
   IDPP_Tol_MaxF                 0.01  # tolerance on the maximum component of the
                                       #  atomic force perpendicular to the path.
                                       #  For S-IDPP, this setting is used in the
                                       #  final IDPP optimization after all images
                                       #  have been added to the path
   IDPP_ksp                      1.0   # spring constant used to scale the spring
                                       #  force parallel to the path.
   IDPP_Alpha                    0.01  # multiplicative factor to scale the size
                                       #  of the step in each opt. cycle
   IDPP_MaxMove                  0.05  # maximum component allowed per step
   IDPP_Debug                    false # will print out the convergence of IDPP 
                                       #  and also the optimization trajectory and
                                       #  the log file for the IDPP run.
   IDPP_Quatern                  true  # Whether quaternions should be used in the
                                       #  IDPP optimization
  # Interpolation scheme between the endpoint images to use for the pairwise atom
  # distances to obtain the ideal distances. Bilinear identifies bonded atoms in
  # one endpoint structure that are not bonded in the other and leads to a smaller
  # change in the bond distance in the bonded region than in the non-bonded one.
   IDPP_Dist_Interpolation             # Linear (default)
                                       # Bilinear
   IDPP_Bilinear_Partition       0.5   # Path position at which to join the two
                                       # linear distance interpolations. The 
                                       # default corresponds to the midpoint 
                                       # of the path.
   SIDPP                         false # Whether the IDPP optimization should use a
                                       # Cartesian linear interpolation initial
                                       # guess or sequentially add images to the
                                       # path
   SIDPP_Tol_MaxF                0.01  # Tolerance on the maximum component of the
                                       #  atomic force perpendicular to the path
                                       #  acting on the images closest to the 
                                       #  center of the path. This setting defines 
                                       #  when new images are added to the path
   SIDPP_Reparam                 true  # Whether to reparameterize the path once
                                       #  after all images have been added to it
                                       #  (uses Reparam_type setting) before the
                                       #  final IDPP optimization of the full path
   SIDPP_Energy_Weighted_Tangent false # Whether to use an energy weight in the
                                       #  tangent definition of the images closest
                                       #  to the center of the path
   SIDPP_Even_NIm                true  # Whether to perform S-IDPP with one image
                                       #  less than requested until all images
                                       #  have been added to the path and then
                                       #  add the last image afterwards. This
                                       #  setting increases robustness of the
                                       #  method since no image is placed in the
                                       #  center of the path during image addition
   SIDPP_Double_NIm              false # Whether to perform S-IDPP with twice the
                                       #  amount of images and then remove half of
                                       #  them automatically. This setting
                                       #  increases robustness of the method for
                                       #  systems involving very heavy rotations of
                                       #  large groups
   SIDPP_Ideal_Springconst       false # Whether the spring constant between the
                                       #  images closest to the center of the path
                                       #  should be scaled according to the ratio
                                       #  of the number of images that have been
                                       #  placed on the path already and the
                                       #  requested number of images. This is a
                                       #  more aggressive setting pulling the
                                       #  images closest to the center of the path
                                       #  together more.

   SIDPP_HyperSearch             true  # Check connectivity of initial path
                                       #  and perform hypersearch for S-IDPP
                                       #  initial path with minimal
                                       #  unnecessary connectivity changes?

   SIDPP_HyperSearch_StrictConnectivity
                                 false # Abort if no initial path with no
                                       #  unnecessary connectivity changes
                                       #  is found? Otherwise, use the one
                                       #  with the fewest
 
 # Extra Output options   
   Monitor_Internals # Up to three internal coordinates can be defined 
      {B 0 1}        # for which the values are printed during the NEB run.
      {B 1 5}        #  Possible are (B)onds, (A)ngles, (D)ihedrals and (I)mpropers
   end 
 end
```

输出文件如下：

-   构型与轨迹文件：

    -   basename_initial_path_trj.xyz：NEB 作业开始时，在最小化反应物与产物结构之间的 RMSD 后生成的初始路径。

    -   basename_MEP_trj.xyz：最终收敛的 MEP 轨迹。

    -   basename_MEP_ALL_trj.xyz：每次 NEB 优化迭代后，各映像的构型都会追加到此文件。

    -   basename_trj.xyz：过渡态优化的轨迹。

    -   basename_MEP.allxyz：续算文件，包含 NEB 或 NEB-CI 最近一次迭代所得的各映像构型。

    -   basename_NEB-CI_converged.xyz：NEB-CI 计算成功完成后的攀爬映像构型。

    -   basename_NEB-HEI_converged.xyz：NEB 计算成功完成后的最高能量映像构型。

    -   basename.xyz：通过过渡态优化得到的鞍点构型。

-   日志文件：

    -   basename.interp：NEB/NEB-CI 优化过程中每次迭代所得路径的插值能量剖面。

    -   basename.interp.final：NEB/NEB-CI 优化收敛后的路径能量剖面。

    -   basename.log：通用日志文件，记录能量、力和步长等运行信息。
