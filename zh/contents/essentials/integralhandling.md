(sec:essentials.integralhandling)=
```{index} 积分处理
```
# 积分处理

非零积分数目增长极快，即便对中等大小的分子使用中等规模基组，也很容易达到数亿个，因此通常无法存储全部积分。这一困难曾长期阻碍大分子的 SCF 计算。为解决存储问题，Almlöf {cite}`almloef1982comp,almloef1984advanced,almloef1995modern` 提出在*每一轮 SCF 迭代*中重新计算积分，尽管积分已是最耗时的步骤。直观上，计算耗时似乎会增至 $n_{\text{iter} }t_{\text{integrals} }$，其中 $n_{\text{iter} }$ 为迭代次数，$t_{\text{integrals} }$ 为生成非零积分所需的时间。实际并非如此，因为从一轮迭代到下一轮，只需求出 Fock 矩阵的变化量，无需重新构建整个矩阵。随着计算趋于收敛，可以跳过越来越多的积分。不过，积分计算仍占主要耗时，因此仍需设法减轻这一负担。由于积分按*批次*[^1]计算，给定壳层 $p, q, r, s$ 的一批积分的计算开销可估算为：

$$ 
\text{cost}\approx n_{p} n_{q} n_{r} n_{s} \left({ 2l_{p} +1} \right)\left({ 2l_{q} +1} \right)\left({ 2l_{r} +1} \right)\left({ 2l_{s} +1} \right) 
$$ (eqn:essentials.integralhandling.cost)

其中，$n_{p}$ 是壳层 $p$ 中的原始函数数目，$l_{p}$ 是该壳层的角动量。数值*较大*的积分也很值得存储，因为即使密度变化很小，乘以较大积分后仍可能对 Fock 矩阵的变化产生不可忽略的贡献。

ORCA 提供两种积分处理方式，由变量 `SCFMode` 控制。在 `Conventional` 模式下，所有超过给定阈值的积分均以压缩格式存盘，可节省大量磁盘空间。在 `Direct` 模式下，每轮迭代都会重新计算双电子积分。

还有两个变量值得注意。在 `Conventional` 模式下，程序可能向磁盘写入海量数据。为控制其规模，程序首先进行一次“统计运行”，对积分文件大小作偏保守的估算。估算所需磁盘空间往往达到实际需求的两倍甚至更多。积分文件允许占用的最大磁盘空间由 `MaxDisk` 指定（单位为 MB）。

另一方面，若 `Conventional` 计算的积分文件足够小，可全部装入主存，这样能避免 I/O 瓶颈，计算也会更快。允许以此方式分配给积分的最大内存由 `MaxIntMem` 指定（单位为 MB）。如果积分文件大于 `MaxIntMem`，程序不会将任何积分读入内存驻留。

```orca
%scf
  MaxIter   100       # Max. no. of SCF iterations
  SCFMode Direct      # default, other choice: Conventional
  Thresh  1e-8        # Threshold for neglecting integrals / Fock matrix contributions
                      # Depends on the chosen convergence tolerance (in Eh).
  TCut    1e-10       # Threshold for neglecting primitive batches. If the prefactor
                      # in the integral is smaller than TCut, the contribution of the
                      # primitive batch to the total batch is neglected.
  DirectResetFreq 20  # default: 15
  MaxDisk  2500       # Max. amount of disk for 2 el. ints. (MB)
  MaxIntMem 400       # Max. amount of RAM for 2 el. ints. (MB)
end
```

在 `Direct` SCF 计算中，`DirectResetFreq` 指定执行多少次增量构建后完整重建一次 Fock 矩阵。为防止递推构建 Fock 矩阵时累积的误差导致数值不稳定，该值不宜过大，否则会影响 SCF 收敛。取值过小则完整重建过于频繁，而其开销高于递推更新，计算耗时会显著增加。

还需进一步说明阈值 `TCut` 和 `Thresh`。`Thresh` 决定哪些双电子积分可以忽略。若某个积分小于 `Thresh` Eh，就不存储该积分，也不用它构建 Fock 矩阵。此外，在 `Direct` SCF 中，也会跳过小于 `Thresh` Eh 的 Fock 矩阵贡献。

先算出积分，再发现它没有用而将其丢弃，显然浪费算力。更有效的办法是*在计算积分之前*估计其大小，最好还能得到积分绝对值的*严格上界*。Häser 和 Ahlrichs {cite}`haeser1989comp` 最先认识到，这样的上界其实很容易计算。他们证明：

$$ 
\left|{ \left\langle { ij\left|{ kl} \right.} \right\rangle} \right|\leqslant \sqrt{ \left\langle { ij\left|{ ij} \right.} \right\rangle} \sqrt{ \left\langle { kl\left|{ kl} \right.} \right\rangle} 
$$ (eqn:essentials.integralhandling.schwartz)

其中，

$$ 
\left\langle { ij\left|{ kl} \right.} \right\rangle=\int{ \int{ \phi_{i} \left({ \vec{{r} }_{1} } \right)\phi_{j} \left({ \vec{{r} }_{1} } \right)r_{12}^{-1} \phi_{k} \left({ \vec{{r} }_{2} } \right)\phi_{l} \left({\vec{{r} }_{2} } \right)d\vec{{r} }_{1} d\vec{{r} }_{2} } } 
$$ (eqn:essentials.integralhandling.eri)

因此，只要知道不等式右端的量就能计算积分的上界。这里仅涉及二指标量，即由双中心交换积分 $\left\langle { ij\left|{ ij} \right.} \right\rangle$ 组成的矩阵。这些积分易于快速计算，且均 $\geqslant$0，故开平方不会产生问题。由此可高效避免计算小积分。由于积分总是成批计算，实际采用的 Schwarz 预筛选针对的是壳层批次，而非单个基函数。具体而言，程序找出给定交换积分块中的最大交换积分，将其平方根存入*预筛选*矩阵 **K**（ORCA 将其存储在磁盘上）。在 `Direct` SCF 中，无需每轮重新计算该矩阵，只在需要时从磁盘读取。在 `Conventional` 计算中，单个基函数层次的交换积分矩阵用于估算磁盘空间需求，即前述“统计运行”。

确认某一批积分通过筛选后，即可按下式计算：

$$ 
\left\langle { ij\left|{ kl} \right.} \right\rangle=\sum\limits_p { d_{pi} \sum\limits_q { d_{qj} \sum\limits_r { d_{kr} \sum\limits_s { d_{sl} \left\langle { i_{p} j_{q} \left|{ k_{r} l_{s} } \right.} \right\rangle} } } } 
$$ (eqn:essentials.integralhandling.contractederi)

其中，求和指标 $p,q,r,s$ 分别遍历基函数 $i,j,k,l$ 的原始高斯函数，$d$ 为收缩系数。ORCA 也使用比上述方法更强的算法。不过，当总角动量较低且求和中有许多项可跳过时，按这一直接方式计算收缩积分仍然划算。在式 {eq}`eqn:essentials.integralhandling.contractederi` 中，每一批原始积分 $\left\langle { i_{p} j_{q} \left|{ k_{r} l_{s} } \right.} \right\rangle$ 都包含一个前因子 $I_{Gaussians}$，它取决于四个高斯函数的位置和轨道指数。由于一个收缩高斯函数中原始函数的指数通常跨越相当宽的范围，许多批原始积分对最终积分值的贡献微乎其微。为减少开销，引入参数 `TCut`：若公共前因子 $I_{pqrs}$ 小于 `TCut`，就跳过该批原始积分。但 $I_{pqrs}$ *并非*原始积分真实值的严格上界，因此选择 `TCut` 时应比选择 `Thresh` 更保守。实际经验表明，取 `TCut=0.01*Thresh` 通常足以保证精度；若怀疑积分精度不足，宜自行检验 `TCut` 对结果的影响。

:::{hint}

-   如果直接 SCF 计算已接近收敛却始终无法最终收敛，原因可能是 Fock 矩阵更新过程中的数值问题：更新时累积的数值噪声妨碍了严格收敛。此时可降低 `Thresh` 和 `TCut`，也可通过 `DirectResetFreq` 提高完整重建 Fock 矩阵的频率，或同时采取两项措施。
:::

:::{note}

-   在 `Direct` 计算中，`Thresh` 不能大于 `TolE`。若 Fock 矩阵的误差大于所要求的能量收敛精度，能量变化就无法达到 `TolE`。程序会检查这一条件。

-   *全部*临时文件实际占用的磁盘空间很容易超过 `MaxDisk`。`MaxDisk` 只约束双电子积分文件。目前程序不检查其他磁盘空间需求，这些需求通常不构成限制。
:::

[^1]: 一个*批次*是由参与积分的各壳层的所有分量组合所生成的一组积分。例如，对于 $\left\langle pp|pp \right\rangle$ 批次，四个壳层中 $p_{x}$、$p_{y}$ 和 $p_{z}$ 函数的所有可能组合产生 $3 \times 3\times 3 \times 3 = 81$ 个积分。按批次计算具有显著优势，因为 $\left\langle pp|pp \right\rangle$ 批次中的 81 个积分共享许多中间量。

(sec:essentials.integralhandling.compression)=
```{index} 积分压缩与存储
```
## 压缩与存储

有必要说明数据压缩与存储选项。RI-MP2、MDCI、CIS 以及 CIS 的 (D) 校正等模块使用所谓的“矩阵容器”：待处理的数据以矩阵形式存入文件，通过一对标签访问。典型例子是交换算符 **K$^{\textbf{ij} }$**，其矩阵元为 $K^{ij}(a,b)=(ia|jb)$。其中 $i$ 和 $j$ 指参考态的占据轨道，$a$ 和 $b$ 指参考态的空轨道。这类数据量可能非常大（形式上按 $N^4$ 增长）。采用单精度存储可使空间需求减半，而精度损失通常很小。对于较大的体系，进一步压缩数据（例如在磁盘上采用打包格式）也可能有利，但打包和解包会带来额外开销。控制这些行为的简单关键词见 {numref}`tab:essentials.integralhandling.keywords.simple`。对于小分子，`UCDouble` 可能最合适；对于较大分子，则可考虑 `UCFloat`，尤其是 `CFloat`。对较大体系，压缩未必会使计算变慢：总 I/O 负载可能大幅下降，而 CPU 比磁盘快得多，打包和解包所用的时间可能少于读取大文件所需的时间。对于较大体系，打包可能将磁盘需求降至约四分之一，但这一点尚未经广泛测试。影响实际运行时间的因素很多，包括系统总负载，因此可能需要通过试算确定最快的选项组合。

:::{caution}
- `Float` 有时会引入不可接受的误差，因此在计算 MP2 或 RI-MP2 梯度或弛豫密度时不推荐使用。这也是默认采用 DOUBLE 的原因。
- 若已确认 `Float` 满足精度要求，存储空间和 CPU 耗时都可能减半。
:::

(sec:essentials.integralhandling.prescreening)=
```{index} 考虑距离的积分预筛选
```
## 考虑距离的积分预筛选

“直接”SCF 在每轮 SCF 迭代中重新计算电子排斥积分。正是由于无需存储这些积分，大分子的 SCF 计算才成为可能，因此这一做法是现代量子化学的基础之一。要在合理时间内完成重复计算，必须事先排除小到可以忽略的积分。为此，程序需要一个计算成本足够低的估计量，据以决定是否跳过实际积分计算。这就是积分预筛选。大分子中只有 O(N) 个不可忽略的电荷分布，因此预筛选可将待计算的积分数从 O(N$^4$)（精确积分）或 O(N$^3$)（RI 积分）降至 O(N$^2$)。若估计量给出积分绝对值的严格上界，就能保证 Fock 或 Kohn-Sham 矩阵中超过预定精度阈值的贡献均不会被遗漏。

应用最广的是 Häser 和 Ahlrichs 引入的 Schwarz 估计量：

$$ 
\left| (\mu\nu|\kappa\tau) \right|_{Schwartz} \leq \sqrt{\left(\mu\nu|\mu\nu \right)}\sqrt{\left(\kappa\tau|\kappa\tau \right)} 
$$ (eqn:essentials.integralhandling.prescreening.schwartz)

因此，计算该估计量只需预筛选矩阵

$$ 
Q_{\mu\nu} = \sqrt{\left(\mu\nu|\mu\nu \right)} 
$$ (eqn:essentials.integralhandling.prescreening.qmunu)

该矩阵计算成本低，内存开销也小。由于积分按四个壳层组成的批次计算，预筛选矩阵也按壳层归并：取两个壳层各成员所对应元素中的最大值作为实际的预筛选矩阵元。推广到 RI 积分很直接，此处不再列式。

几乎所有量子化学程序都使用 Schwarz 估计量。尽管十分成功，它也有局限。要理解这一点，可考察电荷分布 $\mu\nu$ 的多极结构。当距离足够远时，分布 $\mu\nu$ 与 $\kappa\tau$ 之间的相互作用如何随距离变化，取决于两者的多极结构。例如，单极–单极相互作用按 R${-1}$ 衰减（R 为两分布中心的距离），偶极–偶极相互作用则按 R$^{-3}$ 衰减。Schwarz 估计量不含这种距离依赖性，因此对于两个各自不可忽略但相距很远的电荷分布，往往会大幅高估其积分。

(fig:essentials.integralhandling.prescreening.schwartz)=
```{figure} ../../images/FN25_image1.png

Schwarz 估计量大幅高估积分的示例。红线为 Schwarz 估计值，黑线为两个单中心 fs 电荷分布的实际相互作用随距离的变化。
```

在直接 SCF 发展的早期，另一种相关的估计量曾广为使用，即重叠估计量（OVLR 估计）。考虑双电子积分：

$$ 
\left(\mu\nu \middle| \kappa\tau \right) = \int_{}^{}{\int_{}^{}{\frac{\mu(\mathbf{r}_{1})\nu(\mathbf{r}_{1})\kappa(\mathbf{r}_{2})\tau(\mathbf{r}_{2})}{\left| \mathbf{r}_{1} - \mathbf{r}_{2} \right|}d\mathbf{r}_{1}d\mathbf{r}_{2}}} 
$$ (eqn:essentials.integralhandling.prescreening.ovlr.eri)

假设可用两个电荷分布之间的有效距离代替分母中的电子间距：

$$ 
\left| \mathbf{r}_{1} - \mathbf{r}_{2} \right| \rightarrow R_{eff} 
$$ (eqn:essentials.integralhandling.prescreening.ovlr.reffsub)

此时积分简化为：

$$ 
\left(\mu\nu \middle| \kappa\tau \right) = \frac{S_{\mu\nu}S_{\kappa\tau}}{R_{eff}} 
$$ (eqn:essentials.integralhandling.prescreening.ovlr.simple)

其中 S 为重叠积分。在所涉及壳层的各成员之间取重叠矩阵元绝对值的最大值，即得估计量：

$$ 
\left| (\mu\nu|\kappa\tau) \right|_{OVLR} = \frac{{\widetilde{S}}_{\mu\nu}{\widetilde{S}}_{\kappa\tau}}{R_{eff}} 
$$ (eqn:essentials.integralhandling.prescreening.ovlr)

有效距离为：

$$ 
R_{eff} = R_{\mu\nu,\kappa\tau} - {ext}_{\mu\nu} - {ext}_{\mu\nu,\kappa\tau} 
$$ (eqn:essentials.integralhandling.prescreening.reff)

满足以下条件时采用该估计量：

$$ 
R_{eff} > 1 
$$ (eqn:essentials.integralhandling.prescreening.criterion)

否则退回使用 Schwarz 估计量。式中，$R_{\mu\nu,\kappa\tau} = \left| R_{\mu\nu} - R_{\kappa\tau} \right|$ 为两个电荷分布中心之间的距离（$R_{\mu\nu} = \left\langle \mu \vee r \vee \nu \right\rangle$）；${ext}_{\mu\nu}$ 为电荷分布的空间范围，详见多极近似一节。简言之，${ext}_{\mu\nu}$ 定义了一个半径，在此半径外，乘积 $\mu(r)\nu(r)$ 为零。因此，$R_{eff} > 1$ 是可采用多极展开的判据。若满足，两电荷分布不重叠，多极估计收敛。

基于这一认识，Ochsenfeld 及其合作者开发了一系列考虑距离依赖性的积分估计量。在最初的工作中，Lambrecht 和 Ochsenfeld 对电荷分布的多极结构作了简明分析。经过一系列试验，他们提出 **QQR 估计量**，在估计本身的计算成本与剔除小贡献的效率之间取得了良好折中：

$$ 
\left| (\mu\nu|\kappa\tau) \right|_{QQR} = \frac{Q_{\mu\nu}Q_{\kappa\tau}}{R_{eff}} 
$$ (eqn:essentials.integralhandling.prescreening.qqr)

与前面一样，该估计量在 $R_{eff} > 1$ 时使用。它并非完全严格的上界，但因假定两个电荷分布均具有单极矩，仍相当稳妥。这里以 Schwarz 积分代替重叠积分，用以近似反映电荷分布的多极结构。

经验表明，QQR 估计量筛除的积分并未明显多于 Schwarz 估计量。因此，Thompson 和 Ochsenfeld 提出了一种称为 CSAM 的改进估计量：

$$ 
\left| (\mu\nu|\kappa\tau) \right|_{CSAM} = Q_{\mu\nu}Q_{\kappa\tau}\max\left(T_{\mu\kappa}T_{\nu\tau},T_{\mu\tau}T_{\nu\kappa} \right) 
$$ (eqn:essentials.integralhandling.prescreening.csam)

其中 T 矩阵元取双中心库仑预筛选积分在相应壳层上的最大值：

$$ 
T_{\mu\kappa} = \frac{\sqrt{(\mu\mu|\kappa\kappa)}}{\sqrt{Q_{\mu\mu}Q_{\kappa\kappa}}} 
$$ (eqn:essentials.integralhandling.prescreening.tmatrix)

T 因子使积分估计值具有距离依赖性。

最后，还有一种多极估计量，它考虑各电荷分布的最低阶多极矩：

$$ 
\left| (\mu\nu|\kappa\tau) \right|_{multipole} = max\left(\frac{M_{Lmin,m}^{\mu\nu}M_{Lmin',m'}^{\kappa\tau}}{R^{Lmin + Lmin^{'} + 1}} \right) 
$$ (eqn:essentials.integralhandling.prescreening.multipole)

下图展示了各估计量与实际积分值的接近程度：

(fig:essentials.integralhandling.prescreening.tightness)=
```{figure} ../../images/FN25_image2.png

对采用 def2-SVP 基组的模型体系 (glycine)$_3$，比较各积分估计量与实际积分值的接近程度。
```

可见，Schwarz 估计量给出严格上界；QQR 估计量几乎也是严格上界，但并未收紧多少。OVLR 估计量看似最接近实际值，但估计结果均匀散布在正确值的上下两侧。CSAM 有时会低估积分值，整体上似乎比 QQR 略为紧致。最低阶多极矩估计的偏差极大，精度不足以实际使用。

这些改进的估计量能否真正节省计算开销，可由 (glycine)$_{15}$/def2-SVP 模型计算考察：

(fig:essentials.integralhandling.prescreening.timings)=
```{subfigure} AB
:subcaptions: below
:class-grid: outline
![](../../images/FN25_image3.png)
![](../../images/FN25_image4.png)

采用不同积分估计量计算 (glycine)$_{15}$ 时的实际耗时与 Hartree-Fock 总能量。
```

结果表明，只有 CSAM 能节省约 10% 的耗时，但会损失少许精度，本例的误差约为 0.01 micro-Eh。节省有限的原因与以下事实有关：双中心电荷分布的最低阶多极矩等于构成该分布的两个函数之间的重叠积分。因此，只要两个基函数有重叠，就会产生单极矩，而两个这样的电荷分布之间的相互作用仅按 R^-1^ 衰减。这种衰减太慢，对筛除小积分并无实际帮助。

可通过以下输入选择不同估计量：

```orca
%shark
  Prescreening Schwartz
  Prescreening OVLR
  Prescreening QQR
  Prescreening CSAM
  Prescreening Multipole
end
```

:::{note}
-   实际使用中，OVLR 和 Multipole 很不稳定，不推荐使用。
-   目前这些积分估计量尚不能用于 RI 积分。
:::

**相关文献**

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

haeserahlrichsJCompChem1989
LambrechtOchsenfeldJCP2005
ThompsonOchsenfeldJCP2017
```

(sec:essentials.integralhandling.bubblepole)=
```{index} BubblePole 近似, BUPO
```
## “BubblePole”近似

(sec:essentials.integralhandling.bubblepole.theory)=
### 理论

ORCA 的 Fock 矩阵构建算法已经过优化，COSX 近似和交换–相关（XC）积分的计算开销都随体系规模线性增长。因此，在极大的体系中，渐近呈二次增长的库仑项成为构建 Fock 矩阵的主要耗时步骤。对积分引入分层多极近似，可将库仑项的开销降至线性或近线性增长。这正是快速多极子法（FMM）的原理。{cite}`Greengard1987, colinet2025fmm, WHITE19948` ORCA 已在嵌入计算中引入 FMM 近似来计算点电荷的贡献，显著缩短了运行时间。

将 FMM 近似也用于量子电荷分布之间的相互作用看似很有吸引力，但 ORCA 开发者采取了另一种做法。FMM 将实空间划分为分层的盒子，若满足多极展开的适用判据，就计算盒子间的多极相互作用。

尽管多位作者已证实这种方法有效，但我们认为，盒式划分不太符合化学体系的自然结构，也会引入一些问题。我们希望在另一种实现中避免这些问题。

BubblePole（BUPO）近似 {cite}`neese2025bupo` 改用球体（“泡”）划分空间。每个球完整包围一组“量子对象”。这些对象可以是壳层对、辅助基函数壳层，也可以是点电荷；若点电荷代表实空间积分格点上的电子密度，则先将它们分批。对象按空间邻近程度分组。壳层对和辅助壳层都是具有一定空间范围的电荷分布，分组算法须考虑这一范围。例如，对筛选后保留的每个壳层对，指定中心 $R_{\mu\nu}$ 和空间范围 ${ext}_{\mu\nu}$。点电荷的空间范围为零。这些量的具体定义为 ORCA 所特有，文献中有完整讨论。

BUPO 算法使用 K 均值算法的一种变体，将预设数目（例如 150 个）的对象归入每个“最底层”球。球心取所含各对象中心的算术平均位置，半径则调整到足以将所有对象连同其空间范围完整包围，从而避免概率密度“泄漏”至球外。

构建底层球后，再建立球的层级结构，把多极矩从一层平移到下一层。每个上层球包含若干下层球（通常约三个），直至最高层只有一个球包围整个分子。此过程仅在体系初始化时执行一次。

在 ORCA 的现有实现中，BUPO 与程序中最高效的库仑矩阵构建算法 Split-RI-J 相结合。在所得的 RI-BUPO-J 算法中，近场采用 Split-RI-J 处理，远场采用分层多极算法处理。RI-J 方法包含三个主要步骤。

将密度“投影”到辅助基组上：

$$ 
g_{K} = \sum_{\mu\nu}^{}{P_{\mu\nu}\left(\mu\nu|K \right)} 
$$ (eqn:essentials.integralhandling.bubblepole.gk)

求解线性方程组，得到辅助基表示下的密度：

$$ 
P_{K} = \sum_{L}^{}{\left(V^{- 1} \right)_{KL}g_{L}} 
$$ (eqn:essentials.integralhandling.bubblepole.pk)

构建库仑矩阵：

$$ 
J_{\mu\nu} = \sum_{K}^{}{P_{K}\left(\mu\nu|K \right)} 
$$ (eqn:essentials.integralhandling.bubblepole.jmunu)

第二步采用 Cholesky 分解，效率很高，耗时可忽略。虽然其开销不按线性增长，却比其他步骤低约三至四个数量级，因此在所有可处理的体系规模下都无足轻重。第一步将多极近似用于轨道基表示的密度，因此球中包含基组的壳层对，以及由基组展开的分子密度得到的多极矩。第三步的球中包含辅助基组的壳层对，以及由辅助基密度得到的多极矩。这种构造涉及的细节在原始论文中有详细讨论。

数值结果表明，RI-BUPO-J 的计算开销随体系规模渐近线性增长。对于线性链，其耗时与 Split-RI-J 大致在 30–40 个甘氨酸单元处交叉。对于三维体系，交叉点出现在明显更大的规模。因此，RI-BUPO/J 只有在非常大的体系中才真正优于 Split-RI-J。这反映出 Split-RI-J 的效率极高，并非 BUPO 构造存在缺陷。

(fig:essentials.integralhandling.bubblepole.scaling)=
```{figure} ../../images/FN25_image5.png

对线性甘氨酸链，使用质量逐步提高的基组所得的常规 RI-J、Split-RI-J 与 RI-BUPO-J 算法的数值结果。
```

BUPO 还可与球链算法的一种变体结合，用于计算 Fock 或 Kohn-Sham 矩阵的库仑相互作用贡献（COSJ）。这种半数值方法分两步进行：

首先解析计算壳层对产生的势：

$$ 
V_{g}^{\mu\nu} = \int dr\frac{\mu\left(r\right)\nu\left(r\right)}{\left|r - r_{g}\right|} 
$$ (eqn:essentials.integralhandling.bubblepole.vgmunu)

再通过数值求和得到库仑矩阵元：

$$ 
J_{\mu\nu} = \sum_{g\in \mathcal{G}}w_{g}\rho_{g}^{\mathrm{tot}}V_{g}^{\mu\nu}\,, 
$$ (eqn:essentials.integralhandling.bubblepole.cosj)

这里，$g$ 为实空间格点集 $\mathcal{G}$ 中的格点指标，$w_{g}$ 是表示相应格点体积元的权重，$\rho_{g}^{\mathrm{tot}}$ 为格点上的总电子密度。与文献中常见的 COSJ 算法在概念上的区别是，这里计算壳层对产生的势，而非常规做法中的总密度产生的势。这实际上对调了半数值方法中的解析积分与数值积分，是与 BUPO 结合所必需的。

BUPO 用于 COSJ 的第二步。ORCA 将实空间格点划分为若干批次 $\mathcal{B}$，以便高效并行处理。对格点的求和可写为

$$ 
\sum_{g\in \mathcal{G}} = \sum_{\mathcal{B}\subseteq \mathcal{G}}\sum_{g\in \mathcal{B}}\,. 
$$ (eqn:essentials.integralhandling.bubblepole.gridbatches)

BUPO 层级结构最底层球中的对象就是这些预先划定的格点批次。除此之外，组合算法的运行方式与前述相同。

(sec:essentials.integralhandling.bubblepole.basicusage)=
### 基本用法

可用简单输入关键词 `!RI-BUPO/J` 启用 BUPO 近似。其他 BUPO 选项可在 `%shark` 块中控制，但我们**不建议**修改默认值。

```orca
!RI-BUPO/J
```

各参数的详细定义如下：

```orca
%shark 
  ExtentOpt Ext_SemiNumeric. # default: how to calculate the extents
  Ext_Analytic
  Ext_Numeric
  TSphere 1e-15     # shell pair extent cut-off
  MP_LAbsMax_BAS 32 # Max L allowed in BAS multipoles
  MP_LAbsMin_BAS 0  # Min L allowed in BAS multipoles
  MP_LMax_BAS 10    # Bottom level expansion length
  MP_Lincr_BAS 4    # Expansion length increase for
                    # subsequent bubble levels
  MP_RAllow_BAS 1.0 # Far field met if effective bubble
                    # distance larger than this (Bohrs)
  MP_TScreen_BAS 1e-10  # Multipole elimination threshold
  MP_ClusterDim_BAS 150 # Number of objects bottom level bubble
  MP_ClusterDim2_BAS 3  # Number of bubbles in super-bubble
                        # in higher level of the hierarchy
  MP_NLevels_BAS 15     # Max number of bubble levels in the
                        # hierarchy
# these parameters apply to the first step of RI-BUPO-J
# the same variables exist w.r.t. the auxbasis using the
# postfix \_AUX and apply to the second step of RI-BUPO-J
end
```

(sec:essentials.integralhandling.angmomlimits)=
```{index} 角动量上限与命名
```
## 角动量上限

自 ORCA 6.1 起，能量与梯度计算的轨道基组和辅助基组均可使用最高 L=10 的函数。命名方式已改为通行的光谱学记号：

:::{tabularcolumns} \Y{0.12}\Y{0.088}\Y{0.088}\Y{0.088}\Y{0.088}\Y{0.088}\Y{0.088}\Y{0.088}\Y{0.088}\Y{0.088}\Y{0.096}
:::
(tab:essentials.integralhandling.angmomlimits)=
:::{flat-table} L = 10 及以下各角动量的光谱学记号。
:header-rows: 1

* - L = 0
  - 1
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
  - 8
  - 9
  - 10

* - S
  - P
  - D
  - F
  - G
  - H
  - I
  - K
  - L
  - M
  - N

:::

:::{note}
-   不使用 j 函数！程序会拒绝这一输入。
-   出于历史原因，L 保留用于组合的 s,p 壳层。要输入 L=8 的函数，请用符号“8”代替“L”。
:::    

以下用户自定义基组示例说明如何指定角动量：

```orcainput
!RHF cc-pV6Z VeryTightSCF PrintBasis PModel

%basis

# Basis set for element : Ne
NewGTO Ne
S 11
  1 902400.0000000000 0.0000064569
  2 135100.0000000000 0.0000501790
  3 30750.0000000000 0.0002638325
  4 8710.0000000000 0.0011134543
  5 2842.0000000000 0.0040396234
  6 1026.0000000000 0.0130374676
  7 400.1000000000 0.0377405416
  8 165.9000000000 0.0967943419
  9 72.2100000000 0.2108241400
 10 32.6600000000 0.3586501519
 11 15.2200000000 0.3985795167
S 11
  1 902400.0000000000 -0.0000045125
  2 135100.0000000000 -0.0000351554
  3 30750.0000000000 -0.0001851517
  4 8710.0000000000 -0.0007804845
  5 2842.0000000000 -0.0028452422
  6 1026.0000000000 -0.0092079116
  7 400.1000000000 -0.0271417038
  8 165.9000000000 -0.0715447701
  9 72.2100000000 -0.1678190251
 10 32.6600000000 -0.3267206864
 11 15.2200000000 -0.4994236511
S 1
  1 7.1490000000 1.0000000000
S 1
  1 2.9570000000 1.0000000000
S 1
  1 1.3350000000 1.0000000000
S 1
  1 0.5816000000 1.0000000000
S 1
  1 0.2463000000 1.0000000000
P 5
  1 815.6000000000 0.0014608751
  2 193.3000000000 0.0126013201
  3 62.6000000000 0.0668956161
  4 23.6100000000 0.2559896696
  5 9.7620000000 0.7470043852
P 1
  1 4.2810000000 1.0000000000
P 1
  1 1.9150000000 1.0000000000
P 1
  1 0.8476000000 1.0000000000
P 1
  1 0.3660000000 1.0000000000
P 1
  1 0.1510000000 1.0000000000
D 1
  1 13.3170000000 1.0000000000
D 1
  1 5.8030000000 1.0000000000
D 1
  1 2.5290000000 1.0000000000
D 1
  1 1.1020000000 1.0000000000
D 1
  1 0.4800000000 1.0000000000
F 1
  1 10.3560000000 1.0000000000
F 1
  1 4.5380000000 1.0000000000
F 1
  1 1.9890000000 1.0000000000
F 1
  1 0.8710000000 1.0000000000
G 1
  1 8.3450000000 1.0000000000
G 1
  1 3.4170000000 1.0000000000
G 1
  1 1.3990000000 1.0000000000
H 1
  1 6.5190000000 1.0000000000
H 1
  1 2.4470000000 1.0000000000
I 1
  1 4.4890000000 1.0000000000
K 1
  1 3.0000000000 1.0000000000
# This would be L, but we cannot use the letter L
# because this is used for combined S-P shells
  8 1
  1 3.5000000000 1.0000000000
  M 1
1 2.0000000000 1.0000000000
  N 1
1 1.0000000000 1.0000000000
 end;
end

%shark 
  FockFlag Force_Shark
end

*XYZ 0 1
Ne 0 0 0
*
```


(sec:essentials.integralhandling.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:essentials.integralhandling.keywords.simple)=
:::{flat-table} 积分处理的简单输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `Direct`
  - 选择直接积分计算

* - `Conv`
  - 选择常规积分计算

* - `CheapInts`
  - 在直接 SCF 计算中启用低成本积分功能

* - `NoCheapInts`
  - 关闭上述功能

* - `KeepInts`
  - 常规模式计算结束后保留磁盘上的积分

* - `ReadInts`
  - 从先前的常规模式计算读取已有积分

* - `Float`
  - 以单精度格式存储数值（SCF、RI-MP2、CIS、CIS(D)、MDCI）

* - `Double`
  - 以双精度格式存储数值（默认）

* - `UCFloat`
  - 矩阵容器使用单精度存储，不压缩数据

* - `CFloat`
  - 矩阵容器使用单精度存储，并压缩数据

* - `UCDouble`
  - 矩阵容器使用双精度存储，不压缩数据

* - `CDouble`
  - 矩阵容器使用双精度存储，并压缩数据

* - `RI-BUPO/J`
  - 启用 BUPO 近似
:::

:::{tabularcolumns} \Y{0.28}\Y{0.22}\Y{0.50}
:::
(tab:essentials.integralhandling.keywords.block)=
:::{flat-table} `%shark` 块中与积分处理有关的输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - {cspan}`2` **考虑距离的预筛选：**

* - `Prescreening`
  - `Schwartz`
  - 选择预筛选估计量

* -
  - `OVLR`
  -

* -
  - `QQR`
  -

* -
  - `CSAM`
  -

* -
  - `Multipole`
  -

* - {cspan}`2` **BUPO:**
  
* - `ExtentOpt`
  - `Ext_SemiNumeric`
  - 指定 BUPO 如何计算电荷分布的空间范围

* -
  - `Ext_Analytic`
  -

* -
  - `Ext_Numeric`
  -

* - `TSphere`
  - `<real>`
  - 壳层对空间范围的截断阈值

* - `MP_LAbsMax_BAS`
  - `<int>`
  - BAS 多极展开允许的最大 L

* - `MP_LAbsMin_BAS`
  - `<int>`
  - BAS 多极展开允许的最小 L

* - `MP_LMax_BAS`
  - `<int>`
  - 最底层的展开长度

* - `MP_LIncr_BAS`
  - `<int>`
  - 每升高一层球层级时展开长度的增量

* - `MP_RAllow_BAS`
  - `<real>`
  - 判定远场的球间有效距离阈值，单位为 bohr

* - `MP_TScreen_BAS`
  - `<real>`
  - 筛除多极项的阈值

* - `MP_ClusterDim_BAS`
  - `<int>`
  - 一个最底层球包含的对象数

* - `MP_ClusterDim2_BAS`
  - `<int>`
  - 一个上层球包含的下层球数

* - `MP_NLevels_BAS`
  - `<int>`
  - 层级结构中球的最大层数

:::
