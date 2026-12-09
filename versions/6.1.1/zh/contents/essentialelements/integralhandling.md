(sec:essentialelements.integralhandling)=
# 积分处理
```{index} 积分处理
```

非零积分数目增长极快，即便对中等大小的分子使用中等规模基组，也很容易达到数亿个，因此通常无法存储全部积分。这一困难曾长期阻碍大分子的 SCF 计算。为解决存储问题，Almlöf {cite}`almloef1982comp,almloef1984advanced,almloef1995modern` 提出在*每一轮 SCF 迭代*中重新计算积分，尽管积分已是最耗时的步骤。直观上，计算耗时似乎会增至 $n_{\text{iter} }t_{\text{integrals} }$，其中 $n_{\text{iter} }$ 为迭代次数，$t_{\text{integrals} }$ 为生成非零积分所需的时间。实际并非如此，因为从一轮迭代到下一轮，只需求出 Fock 矩阵的变化量，无需重新构建整个矩阵。随着计算趋于收敛，可以跳过越来越多的积分。不过，积分计算仍占主要耗时，因此仍需设法减轻这一负担。由于积分按*批次*[^1]计算，给定壳层 $p, q, r, s$ 的一批积分的计算开销可估算为：

$$\text{cost}\approx n_{p} n_{q} n_{r} n_{s} \left({ 2l_{p} +1} \right)\left({ 2l_{q}
+1} \right)\left({ 2l_{r} +1} \right)\left({ 2l_{s} +1} \right)$$ (eqn:51)

其中，$n_{p}$ 是壳层 $p$ 中的原始函数数目，$l_{p}$ 是该壳层的角动量。数值*较大*的积分也很值得存储，因为即使密度变化很小，乘以较大积分后仍可能对 Fock 矩阵的变化产生不可忽略的贡献。

ORCA 提供两种积分处理方式，由变量 `SCFMode` 控制。在 `Conventional` 模式下，所有超过给定阈值的积分均以压缩格式存盘，可节省大量磁盘空间。在 `Direct` 模式下，每轮迭代都会重新计算双电子积分。

还有两个变量值得注意。在 `Conventional` 模式下，程序可能向磁盘写入海量数据。为控制其规模，程序首先进行一次“统计运行”，对积分文件大小作偏保守的估算。估算所需磁盘空间往往达到实际需求的两倍甚至更多。积分文件允许占用的最大磁盘空间由 `MaxDisk` 指定（单位为 MB）。

另一方面，若 `Conventional` 计算的积分文件足够小，可全部装入主存，这样能避免 I/O 瓶颈，计算也会更快。允许以此方式分配给积分的最大内存由 `MaxIntMem` 指定（单位为 MB）。如果积分文件大于 `MaxIntMem`，程序不会将任何积分读入内存驻留。

```orca
%scf
  MaxIter   100    # Max. no. of SCF iterations
  SCFMode Direct   # default, other choice: Conventional
  Thresh  1e-8     # Threshold for neglecting integrals / Fock matrix contributions
                   # Depends on the chosen convergence tolerance (in Eh).
  TCut    1e-10    # Threshold for neglecting primitive batches. If the prefactor
                   # in the integral is smaller than TCut, the contribution of the
                   # primitive batch to the total batch is neglected.
  DirectResetFreq 20   # default: 15
  MaxDisk  2500        # Max. amount of disk for 2 el. ints. (MB)
  MaxIntMem 400        # Max. amount of RAM for 2 el. ints. (MB)
end
```

`DirectResetFreq` 的值规定了在 `Direct` SCF 计算中，每增量构建多少次 Fock 矩阵后，程序完整构建一次矩阵。该值不宜过大，否则递推构建 Fock 矩阵时累积的误差会引起数值不稳定，影响 SCF 收敛。该值过小时，程序会更频繁地完整构建矩阵。由于完整构建比递推构建开销大，计算时间会明显延长。

阈值 `TCut` 和 `Thresh` 也需进一步说明。`Thresh` 决定哪些双电子积分可以忽略。若某个积分小于 `Thresh` Eh，程序既不存储该积分，也不将其用于构建 Fock 矩阵。此外，在 `Direct` SCF 计算中，程序也不计算对 Fock 矩阵的贡献小于 `Thresh` Eh 的项。

先算出积分，再发现它没有用而将其丢弃，显然浪费算力。更有效的办法是*在计算积分之前*估计其大小，最好还能得到积分绝对值的*严格上界*。Häser 和 Ahlrichs {cite}`haeser1989comp` 最先认识到，这样的上界其实很容易计算。他们证明：

$$\left|{ \left\langle { ij\left|{ kl} \right.} \right\rangle}
\right|\leqslant \sqrt{ \left\langle { ij\left|{ ij} \right.} \right\rangle}
\sqrt{ \left\langle { kl\left|{ kl} \right.} \right\rangle}
$$ (eqn:52)

其中，

$$\left\langle { ij\left|{ kl} \right.} \right\rangle=\int{ \int{ \phi_{i}
\left({ \vec{{r} }_{1} } \right)\phi_{j} \left({ \vec{{r} }_{1} }
\right)r_{12}^{-1} \phi_{k} \left({ \vec{{r} }_{2} } \right)\phi_{l} \left({\vec{{r} }_{2} } \right)d\vec{{r} }_{1} d\vec{{r} }_{2} } }
$$ (eqn:53)

因此，只要知道不等式右端的量就能计算积分的上界。这里仅涉及二指标量，即由双中心交换积分 $\left\langle { ij\left|{ ij} \right.} \right\rangle$ 组成的矩阵。这些积分易于快速计算，且均 $\geqslant$0，故开平方不会产生问题。由此可高效避免计算小积分。由于积分总是成批计算，实际采用的 Schwarz 预筛选针对的是壳层批次，而非单个基函数。具体而言，程序找出给定交换积分块中的最大交换积分，将其平方根存入*预筛选*矩阵 **K**（ORCA 将其存储在磁盘上）。在 `Direct` SCF 中，无需每轮重新计算该矩阵，只在需要时从磁盘读取。在 `Conventional` 计算中，单个基函数层次的交换积分矩阵用于估算磁盘空间需求，即前述“统计运行”。

确认某一批积分通过筛选后，即可按下式计算：

$$\left\langle { ij\left|{ kl} \right.} \right\rangle=\sum\limits_p { d_{pi}
\sum\limits_q { d_{qj} \sum\limits_r { d_{kr} \sum\limits_s { d_{sl}
\left\langle { i_{p} j_{q} \left|{ k_{r} l_{s} } \right.} \right\rangle} } }
}
$$ (eqn:54)

其中，求和指标 $p,q,r,s$ 分别遍历各基函数 $i,j,k,l$ 中的原始高斯函数，$d$ 为收缩系数。ORCA 也采用了更高效的算法。不过，当求和中有许多项可以跳过且总角动量较低时，直接用这种方法计算收缩积分仍然值得。在式 {eq}`eqn:54` 中，每批原始积分 $\left\langle { i_{p} j_{q} \left|{ k_{r} l_{s} } \right.} \right\rangle$ 都含有一个前因子 $I_{Gaussians}$，其值取决于四个高斯函数的中心位置和轨道指数。一个收缩高斯函数所含轨道指数的跨度通常相当大，因此许多批原始积分对最终积分值的贡献都可忽略。为减少开销，引入了参数 `TCut`。若公共前因子 $I_{pqrs}$ 小于 `TCut`，则跳过整批原始积分。然而，$I_{pqrs}$ *并非*原始积分真值的严格上界。因此，设置 `TCut` 时应比设置 `Thresh` 更保守。实践表明，取 `TCut=0.01*Thresh` 通常可获得足够的精度，但若怀疑积分精度不足，建议检验 `TCut` 对结果的影响。

:::{Hint}

-   如果直接 SCF 计算已接近收敛却始终无法最终收敛，原因可能是 Fock 矩阵更新过程中的数值问题：更新时累积的数值噪声妨碍了严格收敛。此时可降低 `Thresh` 和 `TCut`，也可通过 `DirectResetFreq` 提高完整重建 Fock 矩阵的频率，或同时采取两项措施。
:::

:::{Note}

-   在 `Direct` 计算中，`Thresh` 不能大于 `TolE`。若 Fock 矩阵的误差大于所要求的能量收敛精度，能量变化就无法达到 `TolE`。程序会检查这一条件。

-   全部*临时文件实际占用的磁盘空间很容易超过 `MaxDisk`。`MaxDisk` 只约束双电子积分文件。目前程序不检查其他磁盘空间需求，这些需求通常不构成限制。
:::

[^1]: 一*批*积分是由参与积分的各个壳层的全部分量组合而成的一组积分。例如，一批 $\left\langle pp|pp \right\rangle$ 积分包含四个壳层中 $p_{x}$、$p_{y}$ 和 $p_{z}$ 函数的所有可能组合，共有 $3 \times 3\times 3 \times 3 = 81$ 个积分。按批计算有很大优势，因为一批 $\left\langle pp|pp \right\rangle$ 积分中的 81 个积分共用许多中间量。

(sec:essentialelements.integralhandling.compression)=
## 压缩与存储
```{index} 积分压缩与存储
```

数据压缩与存储选项需作一些说明。在 RI-MP2、MDCI、CIS、CIS 的 (D) 校正等模块中，程序使用所谓的“矩阵容器”，即将待处理的数据以矩阵形式存入文件，通过两个索引访问。典型例子是交换算符 **K$^{\textbf{ij} }$**，其矩阵元为 $K^{ij}(a,b)=(ia|jb)$。其中，指标 $i$ 和 $j$ 表示参考态的占据轨道，$a$ 和 $b$ 表示参考态的空轨道。这类数据量可能很大（形式上按 $N^4$ 增长）。以单精度存储数值可将内存需求减半，精度损失通常很小。对于较大体系，进一步压缩数据也可能有利，例如以“打包”格式存盘。此选项需要额外的打包和解包操作，会增加一些开销。控制这些行为的简单输入关键词见 {numref}`tab:essentialelements.integralhandling.keywords.simple`。对于小分子，`UCDOUBLE` 可能是最佳选项；对于较大分子，`UCFLOAT` 或尤其是 `CFLOAT` 可能更合适。对于较大体系，压缩未必会减慢计算，因为 I/O 总量可能大幅下降，而 CPU 比磁盘快得多，打包和解包所用的时间因而可能少于读取大文件所需的时间。对于较大体系，打包可能将磁盘空间需求降至约四分之一，但迄今尚未经过广泛测试。此时，总实际运行时间取决于多种因素，包括系统总负载。因此，可能需要通过试算来确定哪组选项能使程序运行得最快。

:::{caution}
- `FLOAT` 可能引入不可接受的误差，因此计算 MP2 或 RI-MP2 的梯度或弛豫密度时，不建议使用该选项。默认使用 DOUBLE 也是出于这一原因。
- 如果已确认 `FLOAT` 的精度满足要求，使用该选项可能使存储空间和 CPU 耗时均减半。
:::

(sec:essentialelements.integralhandling.prescreening)=
## 基于距离的预筛选
```{index} 基于距离的预筛选
```

“Direct” SCF 在每次 SCF 迭代中重新计算电子排斥积分。省去这些积分的存储，使大分子的 SCF 计算成为可能，是现代量子化学的基石之一。只有预先剔除小到可忽略的积分，才能在合理时间内完成重复计算。因此，程序需要以较低的代价估算积分，据此跳过不必要的实际计算。这正是积分预筛选要解决的重要问题。由于大分子中只有 O(N) 个不可忽略的电荷分布，预筛选可将待算积分数从 O(N$^4$)（精确积分）或 O(N$^3$)（RI 积分）降至 O(N$^2$)。如果积分估计值是真实积分的严格上界，就能保证不会漏掉对 Fock 或 Kohn–Sham 矩阵的贡献超过预设精度阈值的项。

应用最广的是 Häser 和 Ahlrichs 引入的 Schwarz 估计量：

$$\left| (\mu\nu|\kappa\tau) \right|_{Schwartz} \leq \sqrt{\left( \mu\nu|\mu\nu \right)}\sqrt{\left( \kappa\tau|\kappa\tau \right)}$$

因此，计算该估计量只需预筛选矩阵

$$Q_{\mu\nu} = \sqrt{\left( \mu\nu|\mu\nu \right)}$$

这种估算的计算开销和内存需求都很小。顺带指出，由于积分以四个壳层为一批进行计算，预筛选矩阵也按壳层收缩，即取两个壳层各分量组合所对应矩阵元的最大值作为实际的预筛选矩阵元。推广到 RI 积分很直接，此处不再写出。

几乎所有量子化学程序都使用 Schwartz 估计。尽管成效显著，这种估计仍有局限。从电荷分布 $\mu\nu$ 的多极结构可以理解这一点。当距离足够远时，电荷分布 $\mu\nu$ 和 $\kappa\tau$ 之间的相互作用随距离变化的规律取决于两者的多极结构。例如，单极–单极相互作用正比于 R${-1}$（R 为两个分布中心之间的距离），偶极–偶极相互作用按 R$^{-3}$ 衰减，依此类推。显然，Schwartz 估计不含距离依赖关系，因此，对于两个本身不可忽略但相距较远的电荷分布，往往会大幅高估其相互作用积分。

(fig:integralhandling.distdepprescrI1)=
```{figure} ../../images/FN25_image1.png

Schwartz 估计大幅高估积分的示例。红线为 Schwartz 估计值，黑线为两个单中心 fs 电荷分布之间的实际相互作用随距离的变化。
```

在直接 SCF 发展的早期，另一种相关的估计量曾广为使用，即重叠估计量（OVLR 估计）。考虑双电子积分：

$$\left( \mu\nu \middle| \kappa\tau \right) = \int_{}^{}{\int_{}^{}{\frac{\mu(\mathbf{r}_{1})\nu(\mathbf{r}_{1})\kappa(\mathbf{r}_{2})\tau(\mathbf{r}_{2})}{\left| \mathbf{r}_{1} - \mathbf{r}_{2} \right|}d\mathbf{r}_{1}d\mathbf{r}_{2}}}$$

假设可用两个电荷分布之间的有效距离代替分母中的电子间距：

$$\left| \mathbf{r}_{1} - \mathbf{r}_{2} \right| \rightarrow R_{eff}$$

此时积分简化为：

$$\left( \mu\nu \middle| \kappa\tau \right) = \frac{S_{\mu\nu}S_{\kappa\tau}}{R_{eff}}$$

其中 S 为重叠积分。在所涉及壳层的各成员之间取重叠矩阵元绝对值的最大值，即得估计量：

$$\left| (\mu\nu|\kappa\tau) \right|_{OVLR} = \frac{{\widetilde{S}}_{\mu\nu}{\widetilde{S}}_{\kappa\tau}}{R_{eff}}$$

有效距离为：

$$R_{eff} = R_{\mu\nu,\kappa\tau} - {ext}_{\mu\nu} - {ext}_{\mu\nu,\kappa\tau}$$

满足以下条件时采用该估计量：

$$R_{eff} > 1$$

否则退回使用 Schwarz 估计量。式中，$R_{\mu\nu,\kappa\tau} = \left| R_{\mu\nu} - R_{\kappa\tau} \right|$ 为两个电荷分布中心之间的距离（$R_{\mu\nu} = \left\langle \mu \vee r \vee \nu \right\rangle$）；${ext}_{\mu\nu}$ 为电荷分布的空间范围，详见多极近似一节。简言之，${ext}_{\mu\nu}$ 定义了一个半径，在此半径外，乘积 $\mu(r)\nu(r)$ 为零。因此，$R_{eff} > 1$ 是可采用多极展开的判据。若满足，两电荷分布不重叠，多极估计收敛。

基于这一认识，Ochsenfeld 及其合作者开发了一系列考虑距离依赖性的积分估计量。在最初的工作中，Lambrecht 和 Ochsenfeld 对电荷分布的多极结构作了简明分析。经过一系列试验，他们提出 **QQR 估计量**，在估计本身的计算成本与剔除小贡献的效率之间取得了良好折中：

$$\left| (\mu\nu|\kappa\tau) \right|_{QQR} = \frac{Q_{\mu\nu}Q_{\kappa\tau}}{R_{eff}}$$

与前面一样，该估计量在 $R_{eff} > 1$ 时使用。它并非完全严格的上界，但因假定两个电荷分布均具有单极矩，仍相当稳妥。这里以 Schwarz 积分代替重叠积分，用以近似反映电荷分布的多极结构。

经验表明，QQR 估计剔除的积分数并未显著多于 Schwartz 估计，因此 Thomson 和 Ochenseld 提出了一种改进的估计式，称为“CSAM”，其表达式为：

$$\left| (\mu\nu|\kappa\tau) \right|_{CSAM} = Q_{\mu\nu}Q_{\kappa\tau}\max\left( T_{\mu\kappa}T_{\nu\tau},T_{\mu\tau}T_{\nu\kappa} \right)$$

其中 T 矩阵元取双中心库仑预筛选积分在相应壳层上的最大值：

$$T_{\mu\kappa} = \frac{\sqrt{(\mu\mu|\kappa\kappa)}}{\sqrt{Q_{\mu\mu}Q_{\kappa\kappa}}}$$

T 因子使积分估计值具有距离依赖性。

最后，还有一种多极估计量，它考虑各电荷分布的最低阶多极矩：

$$\left| (\mu\nu|\kappa\tau) \right|_{multipole} = max\left( \frac{M_{Lmin,m}^{\mu\nu}M_{Lmin',m'}^{\kappa\tau}}{R^{Lmin + Lmin^{'} + 1}} \right)$$

下图展示了各估计量与实际积分值的接近程度：

(fig:integralhandling.distdepprescrI2)=
```{figure} ../../images/FN25_image2.png

对采用 def2-SVP 基组的模型体系 (glycine)$_3$，比较各积分估计量与实际积分值的接近程度。
```

可见，Schwarz 估计量给出严格上界；QQR 估计量几乎也是严格上界，但并未收紧多少。OVLR 估计量看似最接近实际值，但估计结果均匀散布在正确值的上下两侧。CSAM 有时会低估积分值，整体上似乎比 QQR 略为紧致。最低阶多极矩估计的偏差极大，精度不足以实际使用。

改进的估计式能否实际节省计算时间，可从以下（甘氨酸）$_{15}$/def2-SVP 模型计算中看出：

(fig:integralhandling.distdepprescrI3)=
```{subfigure} AB
:subcaptions: below
:class-grid: outline
![](../../images/FN25_image3.png)
![](../../images/FN25_image4.png)

采用不同积分估计式时，（甘氨酸）$_{15}$ 的实际计算时间和 Hartree–Fock 总能量。
```

结果表明，只有 CSAM 能节省约 10% 的耗时，但会损失少许精度，本例的误差约为 0.01 micro-Eh。节省有限的原因与以下事实有关：双中心电荷分布的最低阶多极矩等于构成该分布的两个函数之间的重叠积分。因此，只要两个基函数有重叠，就会产生单极矩，而两个这样的电荷分布之间的相互作用仅按 R^-1^ 衰减。这种衰减太慢，对筛除小积分并无实际帮助。

可通过以下输入选择不同估计量：

```orca
%shark Prescreening Schwartz
 OVLR
 QQR
 CSAM
 Multipole
End
```

:::{note}
-   实际使用中，OVLR 和 Multipole 很不稳定，不推荐使用。
-   目前这些积分估计量尚不能用于 RI 积分。
:::

**相关文献：**

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

haeserahlrichsJCompChem1989
LambrechtOchsenfeldJCP2005
ThompsonOchsenfeldJCP2017
```

(sec:essentialelements.integralhandling.bubblepole)=
## “BubblePole”近似
```{index} BubblePole 近似, BUPO
```

经过优化，ORCA 构建 Fock 矩阵时，COSX 近似和交换相关（XC）积分的计算量均随体系大小线性增长。因此，在极大体系的渐近极限下，计算量呈二次增长的库仑项主导 Fock 矩阵的构建时间。众所周知，对积分采用分层多极近似，可将库仑项计算量的增长降至线性或近线性。这正是快速多极子方法（FMM）近似所处理的问题。ORCA 已引入 FMM 近似，用于计算嵌入计算中的点电荷贡献，显著缩短了运行时间。

将 FMM 近似也用于量子电荷分布之间的相互作用看似很有吸引力，但 ORCA 开发者采取了另一种做法。FMM 将实空间划分为分层的盒子，若满足多极展开的适用判据，就计算盒子间的多极相互作用。

尽管多位作者已证实这种方法有效，但我们认为，盒式划分不太符合化学体系的自然结构，也会引入一些问题。我们希望在另一种实现中避免这些问题。

Bubblepole（BUPO）近似采用一种不同的划分方式，以球体（“气泡”）将成组的“量子对象”完全包围起来。这些对象可以是壳层对、辅助基函数壳层或点电荷。分组依据是对象在空间上的邻近程度。壳层对和辅助壳层都是具有一定空间范围的电荷分布，分组算法必须考虑这一点。以壳层对为例，为每个筛选后保留的壳层指定壳层对中心 $R_{\mu\nu}$ 和空间范围 ${ext}_{\mu\nu}$。这些量的确切定义为 ORCA 所特有，文献中有详细论述。

BUPO 算法使用 K 均值算法的一种变体，将预设数目（例如 150 个）的对象归入每个“最底层”球。球心取所含各对象中心的算术平均位置，半径则调整到足以将所有对象连同其空间范围完整包围，从而避免概率密度“泄漏”至球外。

建立底层气泡后，再构建气泡层级，并将多极矩从一层平移到下一层。每个上层气泡包含若干下层气泡（通常约三个），直至顶层只剩一个包围整个分子的气泡。该过程仅在体系初始化时执行一次。

在 ORCA 的现有实现中，BUPO 与程序中最高效的库仑矩阵构建算法 Split-RI-J 相结合。在所得的 RI-BUPO-J 算法中，近场采用 Split-RI-J 处理，远场采用分层多极算法处理。RI-J 方法包含三个主要步骤。

将密度“投影”到辅助基组上：

$$g_{K} = \sum_{\mu\nu}^{}{P_{\mu\nu}\left( \mu\nu|K \right)}$$

求解线性方程组，得到辅助基表示下的密度：

$$P_{K} = \sum_{L}^{}{\left( V^{- 1} \right)_{KL}g_{L}}$$

构建库仑矩阵：

$$J_{\mu\nu} = \sum_{K}^{}{P_{K}\left( \mu\nu|K \right)}$$

第二步采用 Cholesky 分解，效率很高，耗时可忽略。虽然其开销不按线性增长，却比其他步骤低约三至四个数量级，因此在所有可处理的体系规模下都无足轻重。第一步将多极近似用于轨道基表示的密度，因此球中包含基组的壳层对，以及由基组展开的分子密度得到的多极矩。第三步的球中包含辅助基组的壳层对，以及由辅助基密度得到的多极矩。这种构造涉及的细节在原始论文中有详细讨论。

数值结果表明，RI-BUPO-J 的计算开销随体系规模渐近线性增长。对于线性链，其耗时与 Split-RI-J 大致在 30–40 个甘氨酸单元处交叉。对于三维体系，交叉点出现在明显更大的规模。因此，RI-BUPO/J 只有在非常大的体系中才真正优于 Split-RI-J。这反映出 Split-RI-J 的效率极高，并非 BUPO 构造存在缺陷。

(fig:integralhandling.distdepprescrI5)=
```{figure} ../../images/FN25_image5.png

对线性甘氨酸链，使用质量逐步提高的基组所得的常规 RI-J、Split-RI-J 与 RI-BUPO-J 算法的数值结果。
```

BUPO 有许多选项，但我们强烈建议保留默认设置。这些选项仅适合专家调整。

```orca
Simple Keyword line:

! RI-BUPO/J

Detailed parameter definitions: 

%shark ExtentOpt Ext_SemiNumeric. # default: how to calculate the extents
Ext_analytic
Ext_Numeric
TSphere 1e-15     # shell pair extent cut-off
MP_LAbsMax_BAS 32 # Max L allowed in BAS multipoles
MP_LAbsMin_BAS 0  # Min L allowed in BAS multipoles
MP_Lmax_BAS 10    # Bottom level expansion length
MP_Lincr_BAS 4    # Expansion length increase for
                  # subsequent bubble levels
MP_Rallow_BAS 1.0 # Far field met if effective bubble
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
End
```

**相关文献：**

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

WHITE19948
colinet2025fmm
neese2025bupo
```

(sec:essentialelements.integralhandling.angmomlimits)=
## 角动量上限 
```{index} 角动量上限与命名 
```

自 ORCA 6.1 起，能量与梯度计算的轨道基组和辅助基组均可使用最高 L=10 的函数。命名方式已改为通行的光谱学记号：

| L=0  |  1  |  2  |  3  |  4  |  5  |  6  |  7  |  8  |  9  |  10 |
|------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| S    |  P  |  D  |  F  |  G  |  H  |  I  |  K  |  L  |  M  |  N  |

:::{note}
-   不使用 j 函数！程序会拒绝这一输入。
-   出于历史原因，L 保留用于组合的 s,p 壳层。要输入 L=8 的函数，请用符号“8”代替“L”。
:::    

以下用户自定义基组示例说明如何指定角动量： 

```orca
! RHF cc-pV6Z VeryTightSCF PrintBasis PModel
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

%shark FockFlag Force_SHARK
       end

* xyz 0 1
Ne 0 0 0
*
```


(sec:essentialelements.integralhandling.keywords)=
## 关键词

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:essentialelements.integralhandling.keywords.simple)=
:::{flat-table} 积分处理相关的简单输入关键词
:header-rows: 1
:class: footnotesize
* - 关键词
  - 说明
* - `Direct`
  - 选择积分直接计算方式
* - `Conv`
  - 选择常规积分计算方式
* - `CheapInts`
  - 在直接 SCF 计算中启用低开销积分功能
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
:::
:::{raw} latex
\endgroup
:::


