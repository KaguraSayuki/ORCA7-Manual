```{index} 恒等分解（RI）
```

(sec:essentials.ri)=
# 恒等分解（RI）

恒等分解（RI）也称为密度拟合，是加速库仑项和交换项计算的一种成熟而高效的方法。{cite}`whitten1973chem,baerends1973chem,dunlap1979chem,vanalsenoy1988comp,kendall1997theor,eichkorn1995chem,eichkorn1997theor` 对库仑贡献与 Hartree-Fock 交换贡献可采用不同的近似（参见 [Hartree-Fock](sec:essentials.hartreefock) 和[杂化 DFT](sec:modelchemistries.dft.hybriddft)）。可用方案包括 [RI-J](sec:essentials.ri.rij)、[Split-RI-J](sec:essentials.ri.splitrij)、[RIJONX](sec:essentials.ri.rijonx)、[RI-JK](sec:essentials.ri.rijk) 和 [RIJCOSX](sec:essentials.ri.rijcosx)。

:::{admonition} ORCA 中使用 RI 的注意事项
:class: note
* 使用任何 RI 近似都需选择足够大的[辅助基组](sec:essentials.basisset.aux)。
* [非杂化 DFT](sec:modelchemistries.dft.gga) 默认采用 [Split-RI-J](sec:essentials.ri.splitrij)，辅助基组为 `def2/J`。
* [杂化 DFT](sec:modelchemistries.dft.hybriddft) 默认采用 [RIJCOSX](sec:essentials.ri.rijcosx)，辅助基组为 `def2/J`。
* [标量相对论哈密顿算符](../essentials/relativistic.md)与全电子基组联用时，可选用 `SARC/J` 作为通用[辅助基组](../essentials/basisset.md)。其他选项见[基组一节](sec:essentials.basisset)。
* RI 引入的误差很小，因此通常推荐使用。计算提速后，大体系也可以使用更大的[基组](../essentials/basisset.md)，从而显著改善结果。
* 可用 `!NoRI` 关闭默认启用的 RI 近似（不推荐）。
* 若不希望最终结果依赖 RI 近似，一种合理但步骤稍多的做法是先将 RI-J 计算收敛，再以所得轨道为初猜，用精确库仑项完成计算。后者通常只需几轮迭代即可收敛，总耗时应仍少于从头使用精确库仑项直至收敛的计算。
:::

```{index} RI-J
```
(sec:essentials.ri.rij)=
## RI-J

:::{Note}
这是非杂化 DFT 的默认设置！可用 `!NoRI` 关闭。
:::

只要分子规模不是特别大，所谓的“RI 近似”就能显著加快 DFT 计算。

RI 是“恒等分解”（resolution of the identity）的缩写。简而言之，由*基函数乘积*产生的电荷分布用一组*辅助基函数*的线性组合来近似：

$$
\phi_{i} \left({ \vec{{r} }} \right)\phi_{j} \left({ \vec{{r} }}
\right)\approx \sum\limits_k { c_{k}^{ij} \eta_{k} (\mathrm{\mathbf{r} }) }
$$ (eqn:essentials.ri.rij.basisfunction)

展开系数 $c_{k}^{ij}$ 可以用多种方式确定。Almlöf 及其合作者 {cite}`vahtras1993chem` 指出，在近似计算电子排斥积分时，最佳选择是使*残余电荷分布的自排斥能*最小。

:::{note}
RI 方法的基本理论由来已久。至少从 20 世纪 60 年代末起，就已有人使用类似 RI 的近似，主要用于 LEDO、PDDO 和 MADO 等“近似从头算方法”。20 世纪 70 年代中后期，Baerends、Dunlap 等人也将这类近似用于密度泛函理论 {cite}`baerends1973chem, dunlap1979chem, vanalsenoy1988comp, whitten1973chem`。
:::

定义残余电荷分布

$$
R_{ij} \equiv \phi_{i} \left({ \vec{{r} }} \right)\phi_{j} \left({\vec{{r} }} \right)-\sum\limits_k { c_{k}^{ij} \eta_{k} \left({ \vec{{r} }}
\right)}
$$ (eqn:essentials.ri.rij.rij)

及其库仑自排斥量

$$
T_{ij} =\int{ \int{ R_{ij} \left({ \vec{{r} }} \right)\frac{1}{\left|{\vec{{r} }-{\vec{{r} }}'} \right|}R_{ij} \left({ \vec{{r} }}
\right)d^{3}rd^{3}{r}'} }
$$ (eqn:essentials.ri.rij.tij)

求使 $T_{ij}$ 最小的系数，得到

$$
\mathrm{\mathbf{c} }^{ij} =\mathrm{\mathbf{V} }^{-1}\mathrm{\mathbf{t} }^{ij}
$$ (eqn:essentials.ri.rij.cij)

其中，

$$
t_{k}^{ij} =\left\langle { \phi_{i} \phi_{j} \left|{ r_{12}^{-1} }
\right|\eta_{k} } \right\rangle
$$ (eqn:essentials.ri.rij.tk)

$$
V_{ij} =\left\langle { \eta_{i} \left|{ r_{12}^{-1} } \right|\eta_{j} }\right\rangle
$$ (eqn:essentials.ri.rij.vij)

于是，通常的双电子积分可写成

$$
\begin{aligned}
  \left\langle { \phi_{i} \phi_{j} \left|{ r_{12}^{-1} } \right|\phi_{k}
    \phi_{l} } \right\rangle &\approx \sum\limits_{p,q} { c_{p}^{ij} c_{q}^{kl} V_{pq} } \\
  &=\sum\limits_{p,q} {V_{pq} \sum\limits_r { \left({ \mathrm{\mathbf{V} }^{-1} } \right)_{pr} t_{r}^{ij} }
    \sum\limits_s { \left({ \mathrm{\mathbf{V} }^{-1} } \right)_{qs} t_{s}^{kl} } } \\
  &=\sum\limits_{r,s}
    {\left({ \mathrm{\mathbf{V} }^{-1} } \right)_{rs} t_{r}^{ij} t_{s}^{kl} }
\end{aligned}
$$ (eqn:essentials.ri.rij.twoelectronintegral)

相应的总库仑能为

$$
\begin{aligned}
  E_{J} &=\sum\limits_{i,j} { \sum\limits_{k,l} { P_{ij} P_{kl} \left\langle {\phi_{i} \phi_{j} \left|{ r_{12}^{-1} } \right|\phi_{k}
    \phi_{l} }\right\rangle} } \\
  &\approx \sum\limits_{i,j} { \sum\limits_{k,l} { P_{ij} P_{kl} \sum\limits_{r,s} { 
    \left({ \mathrm{\mathbf{V} }^{-1} } \right)_{rs} t_{r}^{ij} t_{s}^{kl} } } } \\
  &=\sum\limits_{r,s} { \left({ \mathrm{\mathbf{V} }^{-1} } \right)_{rs} }
    \underbrace{ \sum\limits_{i,j} { P_{ij} t_{r}^{ij} } }_{\mathrm{\mathbf{X} }_{r}}
    \underbrace{ \sum\limits_{k,l} { P_{kl} t_{s}^{kl} } }_{\mathrm{\mathbf{X} }_{s}}
\end{aligned}
$$ (eqn:essentials.ri.rij.coulombenergy) 

其中，$\mathrm{\mathbf{P} }$ 是总密度矩阵。

Kohn-Sham 矩阵中的库仑贡献也可按类似方式计算。这一近似有显著优势：需要存储的量只有二指标矩阵 $\mathrm{\mathbf{V} }^{-1}$ 和三指标辅助积分 $t_{r}^{ij}$，与存储四指标排斥积分列表相比，空间需求大幅下降。此外，二指标和三指标电子排斥积分比四指标积分更容易计算，进一步缩短了耗时。通过简单的向量和矩阵运算即可快速构建库仑能及其对 Kohn-Sham 矩阵的贡献，节省大量时间。这是因为每个辅助基函数 $\eta_{k} \left({ \vec{{r} }} \right)$ 都参与许多电荷分布 $\phi_{i} \left({\vec{{r} }} \right)\phi_{j} \left({ \vec{{r} }} \right)$ 的展开。遗憾的是，类似策略较难应用于 Hartree-Fock 交换项，即使采用，收益也较小。

如果辅助基组 $\left\{\eta \right\}$ 足够大，这一近似也十分准确。DFT 对 XC 部分的数值积分本就会因数值噪声而产生一定误差，有时还相当明显；因此库仑部分出现相近量级的误差通常可以接受，对整体精度的影响不大。此外，RI 引入的误差一般远小于基组不完备误差。因此，建议对纯密度泛函使用 RI。不过，不宜直接混用 RI 与非 RI 计算所得的绝对总能量，因为总能量误差会累积并随分子规模增大，而相对能量中的误差则往往相互抵消。

下一节介绍几种辅助基组，其选择取决于展开分子轨道所用的主 GTO 基组 [^cholesky]。RI 需要对辅助基的度量矩阵 $\mathbf{V}$ 求逆。由于计算量按 O(N$^{3}$) 增长，且辅助基规模较大，这往往是整个计算中最耗时的矩阵运算。不过，ORCA 采用高效的 Cholesky 分解，在单点计算的初始化阶段只需执行一次，因此这一步在实际计算中通常不会成为问题。

在 ORCA 中，可用以下输入启用或关闭 RI 近似：

```orca
%method
  RI  on   # do use the RI-J approximation
      off  # do not use the RI-J approximation
end
```

:::{Note}
使用 RI 时，*必须*指定辅助基组（在 `%basis` 块中或使用相应的简单关键词），或使用简单关键词 `!AutoAux`。
:::

[^cholesky]: 这一过程中较为棘手的一步是对辅助积分矩阵 V 求逆，因为该矩阵很容易变得很大。矩阵求逆的开销按 $O(N^3)$ 增长，对大分子可能相当耗时。不过，ORCA 在整个计算中只需执行一次这一步骤，而一些其他程序要求拟合密度精确再现电子数，因而每轮迭代都要进行类似操作。ORCA 使用 Cholesky 分解而不显式求逆，避免在线性方程组求解中造成不必要的瓶颈。

```{index} Split-RI-J
```
(sec:essentials.ri.splitrij)=
## Split-RI-J

Split-RI-J 是 RI-J 算法的改进实现。它与标准 RI 算法给出相同的库仑能，但当基组含有大量高角动量函数（d、f、g 函数）时，速度明显更快。对于小基组，两种算法几乎没有差别，只是 Split-RI-J 占用的内存更多。不过，即使约有 2000 个基函数，Split-RI-J 所需的额外内存也只有约 13 MB，对现代硬件而言微不足道。

使用简单关键词 `!Split-RI-J` 即可启用 Split-RI-J 算法。

:::{Note}
-   使用 `!RI` 启用 RI 时，默认采用 Split-RI-J 算法。若不希望使用 Split-RI-J，请同时指定 `!NoSplit-RI-J`。
:::


```{index} RIJONX
```
(sec:essentials.ri.rijonx)=
## RIJONX 

另一种方案是仅对库仑项使用 RI 方法，对交换项仍采用常规处理。该方法称为 RIJONX，因为对大分子而言，交换项的计算量应趋于随体系规模线性增长。在 Hartree-Fock 和杂化 DFT 计算中，可通过 `!RIJONX` 关键词启用此方法。

```orca
! HF RIJONX
```

对辅助基组的要求与常规 RI-J 方法相同。


```{index} RIJCOSX
```
(sec:essentials.ri.rijcosx)=
## RIJCOSX 

纯泛函与杂化泛函在运行时间上的巨大差距促使我们研究 Hartree-Fock 交换项的近似计算方法。最终提出的方法称为“球链”交换（COSX）近似，可视为伪谱方法的一种变体。其基本思路是，计算双电子积分时，对第一个电子在格点上进行数值积分，对第二个电子（涉及库仑奇点）进行解析积分。算法与理论细节见文献 {cite}`neese2009chemphys` 和 {cite}`Helmich-Paris2021a`。将这一交换项处理方式与用于库仑项的 [Split-RI-J](sec:essentials.ri.splitrij) 方法结合（因此需要库仑拟合基组），便得到可加速 Hartree-Fock 和杂化 DFT 计算的 RIJCOSX 近似。除 DFT 积分格点外，它还引入一套额外的格点，后者通常小得多。

:::{note}
RIJCOSX 是杂化 DFT 的默认设置（可用 `!NoCOSX` 关闭），但 Hartree-Fock 计算默认不启用。
:::

使用规模大、精度高的基组时，加速尤其显著，我们观察到的最高加速比达 60 倍。该过程的计算量基本上随体系规模线性增长，因此可高效地进行大规模高精度计算。ORCA 中几乎各处均可使用 RIJCOSX 近似。在默认设置下，总能量及能量差的误差量级约为 0.05 $\pm$ 0.1 kcal mol$^{-1}$ 或更小。使用比默认更密的格点，或在最后一轮 SCF 迭代中停用该近似，可进一步减小误差。键长受到的影响不到 1 pm，键角误差小于零点几度，柔性二面角的误差约为 1 度。就已有的有限测试而言，默认设置下振动频率的误差约为 0.1 波数。

这一近似旨在高效计算交换型矩阵的矩阵元，详见文献 {cite}`Helmich-Paris2021a, neese2009chemphys`：

$$
K_{\mu \nu } =\sum\limits_{\kappa \tau } { P_{\kappa \tau } } (\mu \kappa
\vert \nu \tau )
$$ (eqn:essentials.ri.rijcosx.kmunu)

其中，$\mathrm{\mathbf{P} }$ 是某种密度型矩阵（不一定对称），双电子积分在基组 $\{\varphi \}$ 上定义为：

$$
(\mu \kappa \vert \nu \tau )=\int{ \mu (\mathrm{\mathbf{r} }_{1} )\kappa (\mathrm{\mathbf{r} }_{1} )\nu (\mathrm{\mathbf{r} }_{2} )\tau (\mathrm{\mathbf{r} }_{2} )r_{12}^{-1} }
d\mathrm{\mathbf{r} }_{1} d\mathrm{\mathbf{r} }_{2}
$$ (eqn:essentials.ri.rijcosx.twoelectronintegrals)

此处采用的近似可写为：

$$K_{\mu \nu } \approx \sum\limits_g { X_{\mu g} } \sum\limits_\tau{A_{\upsilon \tau } (\mathrm{\mathbf{r} }_{g} ) } \sum\limits_\kappa{ P_{\kappa \tau
} X_{\kappa g} }
$$ (eqn:essentials.ri.rijcosx.kmunuapprox)

指标 $g$ 对应格点 $\mathrm{\mathbf{r} }_{g}$，并有：

$$
X_{\kappa g} =w_{g}^{1/2} \kappa (\mathrm{\mathbf{r} }_{g} )
$$ (eqn:essentials.ri.rijcosx.xkappag)

$$
A_{\upsilon \tau } (\mathrm{\mathbf{r} }_{g} )=\int{ \frac{\nu (\mathrm{\mathbf{r} })\tau
(\mathrm{\mathbf{r} }) }{\vert \mathrm{\mathbf{r} }-\mathrm{\mathbf{r} }_{g} \vert }d\mathrm{\mathbf{r} }}
$$ (eqn:essentials.ri.rijcosx.aupsilontau)

其中 $w_{g}$ 表示格点权重。因此，第一次积分采用数值方法，第二次积分以解析方式完成。注意，这会破坏双电子积分的厄米性。

式 {eq}`eqn:essentials.ri.rijcosx.kmunuapprox` 适宜分三步计算：

$$
F_{\tau g} =(\mathrm{\mathbf{PX} })_{\tau g}
$$ (eqn:essentials.ri.rijcosx.ftau)

$$
G_{\nu g} =\sum\limits_\tau{ A_{\nu \tau } (\mathrm{\mathbf{r} }_{g} )F_{\tau g} }
$$ (eqn:essentials.ri.rijcosx.gnu)

$$
K_{\mu \nu } =(\mathrm{\mathbf{XG} }^{+})_{\mu \nu }
$$ (eqn:essentials.ri.rijcosx.kmunueval)

这种形式与 Friesner 及其合作者自 20 世纪 80 年代中期起系统开发和讨论的伪谱方法非常相似。该伪谱方法已用于商业量子化学软件 Jaguar。此处的主要区别在于，Friesner 的表述中以最小二乘拟合算符 $Q_{\kappa g}$ 取代 $X_{\kappa g}$。ORCA 也实现了类似的拟合过程，且与 Friesner 的伪谱方法不同，无需专门优化格点。其基本思想是将数值重叠积分“拟合”到解析重叠积分，从而消除基组空间内的格点误差。由这种方法的性质可知，重叠拟合预计在较大基组下效果更好。


(sec:essentials.ri.rijcosx.basicusage)=
### 基本用法

可通过 `!RIJCOSX` 关键词启用 RIJCOSX 近似：

```orca
! HF RIJCOSX 
```

RIJCOSX 默认采用 `def2/J` [辅助基组](../essentials/basisset.md)。由于 SCF 拟合基与电子相关拟合基的要求很不相同，涉及电子相关时还须另行指定[相关辅助基组](../essentials/basisset.md)，例如在 [RI-MP2](../modelchemistries/MP2.md) 或[双杂化 DFT](sec:modelchemistries.dft.doublehybriddft) 计算中。

```orca
! RI-MP2 def2-TZVPP def2/J def2-TZVPP/C RIJCOSX
```

:::{Note}
这是杂化 DFT 的默认设置！可使用 `!NoCOSX` 关闭 COSX 部分。
:::

```{index} COSX26
```
(sec:essentials.ri.rijcosx.cosx26)=
### COSX26：COSX 的另一种实现

COSX 交换贡献既可用标准实现计算，也可使用 **COSX26**，即通过简单关键词 `!COSX26` 选用的优化实现。两者均基于上述半数值交换近似：一次积分在 COSX 格点上完成，库仑势积分则解析计算。任一实现与库仑项的 RI-J 处理结合，都得到 RIJCOSX。因此，COSX26 **没有**定义新的电子结构近似，也无需使用不同的辅助基组。

COSX26 在 SHARK 框架内重新组织了交换积分的生成、筛选及矩阵缩并，尤其注重利用高效的分块矩阵运算，减少构建交换矩阵时不必要的工作。COSX 格点、数值精度参数、重叠拟合（S 拟合）及相关积分对称性设置的选择均同样适用。请求 COSX26 不会改变解析导数或性质的可用性；这些仍取决于电子结构方法及其支持的功能。

COSX26 为**可选**实现，默认仍采用标准 COSX 实现。例如，杂化 DFT 计算可用以下输入选用 COSX26：

```orcainput
! B3LYP def2-TZVPP def2/J RIJCOSX COSX26 TightSCF
* xyzfile 0 1 molecule.xyz
```

Hartree-Fock 计算默认不启用 RIJCOSX，因此应同时指定 `RIJCOSX` 和 `COSX26`：

```orcainput
! RHF def2-TZVPP def2/J RIJCOSX COSX26 TightSCF
* xyzfile 0 1 molecule.xyz
```

:::{note}
**某些步骤自动使用标准 COSX 实现。** 即使指定了 `!COSX26`，程序在计算**解析梯度**、**显式 Hessian 矩阵**及**几何微扰方程右端项（GeoPert RHS）**时也会跳过 COSX26。基准测试表明，现有 COSX 实现在这些任务上效率更高。因此，程序会在相应阶段自动使用标准 COSX 代码，而同一计算中的其他交换项求值仍可使用 COSX26。这是出于性能考虑，**不影响梯度、Hessian 矩阵或响应性质的可用性**。
:::

在许多计算中，COSX26 能缩短交换项求值时间。但加速比并不固定，而是显著取决于轨道基组的规模与收缩方式、分子体系、硬件架构和并行运行条件。尤其不能假定在单处理器或中等规模体系上测得的加速比，在大得多的体系或大量 MPI 进程上仍然相同。对于开销较大的正式计算，宜选取有代表性的输入，保持格点与收敛阈值相同，对两种实现作比较。两者都是数值交换算法，实现细节可能引起能量与导数的微小差异。评估数值精度时可使用下文介绍的格点与拟合设置。

(sec:essentials.ri.rijcosx.gradient)=
### RIJCOSX 梯度

给定交换矩阵后，交换能可由下式得到（为简洁起见，此处略去对各自旋情形的求和）：

$$
E_{\text{X} } =\frac{1}{2}\sum\limits_{\mu \nu } { P_{\mu \nu } K_{\mu \nu } (\mathrm{\mathbf{P} }) }
$$ (eqn:essentials.ri.rijcosx.gradient.ex)

早期对 COSX 交换能梯度的近似处理仅计入部分导数：

$$
\frac{\partial E_{X} }{\partial \lambda }\approx 2\sum\limits_g
{\sum\limits_{\mu \nu } { \frac{\partial F_{\mu g} }{\partial \lambda } } }
 G_{\nu g}
$$ (eqn:essentials.ri.rijcosx.gradient.exapprox)

其中，

$$
\frac{\partial F_{\mu g} }{\partial \lambda }=w_{g}^{1/2} \sum\limits_\kappa{P_{\kappa \mu } \frac{\partial X_{\mu g} }{\partial \lambda } }
$$ (eqn:essentials.ri.rijcosx.gradient.fmu)

上式见最初介绍该实现的论文 {cite}`neese2009chemphys`。

当前实现的 COSX 解析梯度包含所有贡献的导数，包括格点权重、重叠拟合矩阵以及 $F$ 和 $G$ 中间量的导数。这显著改善了梯度的一致性与数值平滑性。若需作比较，可用以下设置恢复早期的近似梯度（不推荐）：

```orca
%method
  COSXGradType grad_n
  UseQGradFit false
end
```

(sec:essentials.ri.rijcosx.grids)=
### COSX 数值格点

熟悉该方法的用户可进一步细调交换积分格点的参数：

```orca
%method
  IntAccX  Acc1, Acc2, Acc3
  GridX    Ang1, Ang2, Ang3
end
```

这里涉及三套格点：最小的格点集 (Acc1, Ang1) 用于初始 SCF 迭代，中等格点集 (Acc2, Ang2) 用于随后直至 SCF 结束的迭代，最大的格点集 (Acc3, Ang3) 用于最终能量和梯度计算。可用 `UseFinalGridX` 启用或关闭最后一套格点，但一般不建议更改。格点构建的详细说明见 {ref}`sec:essentials.numericalintegration`。

(sec:essentials.ri.rijcosx.sfitting)=
### S 拟合参数

可通过以下输入修改重叠拟合参数：

```orca
%method
  UseSFitting false   # Same as NoSFitting in the simple input
                      # (Default is true)
  UseQGradFit false   # Uses the SCF fitting matrix for gradient calculations
                      # (Default is true)
end
```

对于 HF 和 MP2 梯度，重叠拟合也无需指定额外关键词即可使用。`UseQGradFit` 使梯度计算与能量计算使用相同的拟合矩阵，这是默认行为。

(sec:essentials.ri.rijcosx.partialcontraction)=
### 部分收缩方案

对于一般收缩基组，可在计算交换矩阵时使用部分收缩（pc）的中间原子轨道基组，从而提高效率且不改变结果 {cite}`Helmich-Paris2021a`。视基组和元素种类而定，加速可达多个数量级。出于测试或基准比较的目的，可通过以下标志在原始基组中计算 K 矩阵：

```orca
%method
  COSX_PartialContraction false   # No intermediate basis for generally contracted shells
                                  # (Default is true)
end
```


(sec:essentials.ri.rijcosx.fullsymmetry)=
### 恢复完整对称性

默认 COSX 算法的半数值积分方案会破坏双电子积分的置换对称性。我们发现，这一缺陷常导致迭代算法出现收敛问题，多参考理论尤为如此 {cite}`Helmich-Paris2022`。可通过以下输入选项保留双电子积分完整的八重置换对称性：

```orca
%method
  COSX_IntSymmetry Full      # Fully symmetrized integrals
                   Standard  # Original COSX algorithm
end
```

完全对称化算法往往可提高数值稳定性，TRAH-CASSCF 和 CASSCF 线性响应计算默认启用此算法。不过，其额外开销取决于 $\mathbf{F}$ 中间量的数目，而所需 $\mathbf{F}$ 中间量的数目又取决于密度矩阵的对称性（对称 S、反对称 A 或非对称 N）以及是否采用重叠拟合，如下表所示。

:::{tabularcolumns} \Y{0.32}\Y{0.33}\Y{0.35}
:::
(tab:essentials.ri.rijcosx.fullsymmetry)=
:::{flat-table} 每个密度矩阵对应的 COSX $\mathbf{F}$ 中间量数目
:header-rows: 1
:class: footnotesize

* - S 拟合
  - P 的对称性（S、A、N）
  - $\mathbf{F}$ 中间量数目

* - 否
  - S / A
  - 1
* - 否
  - N
  - 2
* - 是
  - S / A
  - 2
* - 是
  - N
  - 4
:::

对于对称（S）和反对称（A）密度，最后分别对交换矩阵作对称化和反对称化处理，可将所需 $\mathbf{F}$ 中间量的数目减半。实际开销通常不随 $\mathbf{F}$ 中间量数目线性增加，因为耗时的解析积分（$A_{\nu\tau}(\mathbf{r}_g)$）只计算一次，再与额外的 $\mathbf{F}$ 中间量缩并。按我们的经验，完全对称化算法的耗时约为原算法的 1.2 至 1.5 倍。

(sec:essentials.ri.rijcosx.convergence)=
### COSX 格点与收敛问题

**收敛问题的表现：** SCF 收敛行为不规则，常从第一步开始，也可能到后期才出现。能量值异常，跃变可达“百万 Hartree”量级。启用重叠拟合时，还可能遇到报错“`Error in Cholesky inversion of numerical overlap`”。

当所选格点难以充分表示基组时，可能出现收敛问题。这相当于格点上的线性相关问题（见 {ref}`sec:essentials.lindep`）。这里讨论的格点问题常伴随基组线性相关，但二者并非必然同时出现。最直接的处理办法是增加积分格点数，但这样做并非总是合适或可行。

避开 Cholesky 求逆问题的一种办法是关闭重叠拟合（`!NoSFitting`）。这样做只是忽略了仍然存在的数值问题。重叠拟合使用数值重叠矩阵及其逆，因此对线性相关更为敏感，关闭拟合后计算可能得以收敛。这或许是实用的变通办法，却不能彻底解决问题，因为它以数值误差足够小为前提。

另一方面，与处理基组线性相关的办法类似，重叠拟合也提供了相应工具。可以检查数值重叠矩阵的本征值，并筛除较小者。遗憾的是，这一筛选参数没有普适的确定方法，典型值可参见 {ref}`sec:essentials.lindep`。

控制求逆及拟合矩阵构造方法的参数如下：

```orca
%method
  SFitInvertType Cholesky    # Cholesky inversion (default)
                 Cholesky_Q  # Cholesky + full Q matrix
                 Diag        # Inversion via diagonalization
                 Diag_Q      # Diag + full Q matrix
  SInvThresh     1e-8        # Inversion threshold for Diag and Diag_Q (default 1e-8)
end
```

默认采用最快的 Cholesky 分解进行求逆。理想情况下，若基组线性无关，重叠矩阵就非奇异。对于奇异矩阵，Cholesky 分解将失败。即使基函数的解析重叠矩阵非奇异，数值重叠矩阵也可能出现线性相关，因此需要独立的参数处理格点所致的问题。可以用对角化（`Diag`）代替 Cholesky 分解，并通过阈值 `SInvThresh` 筛除本征值低于阈值的本征向量。Cholesky 和对角化均提供“完整 Q”方案（`Cholesky_Q` 和 `Diag_Q`），即使用更精确的、未经截断的拟合矩阵。

```{index} RI-JK
```
(sec:essentials.ri.rijk)=
## RI-JK

RI-JK 近似最初由 Kendall 和 Früchtl 提出 {cite}`kendall1997theor`，对库仑项与 Hartree-Fock 交换项均采用密度拟合。与 RIJCOSX 不同，交换矩阵完全由解析积分计算，无需数值交换格点。它需要专为同时拟合库仑项和交换项设计的辅助基组（见 {ref}`sec:essentials.basisset`）。例如，Karlsruhe 基组可选用 `def2/JK` 或 `def2/JKsmall`。`def2/J` 等库仑拟合基组不适合替代交换拟合基组。

对于受支持的参考态类型和计算设置，RI-JK 可用于 Hartree-Fock 和杂化 DFT 的单点能、**解析梯度与解析 SCF Hessian 矩阵**计算。因此，几何优化、解析振动频率计算以及 SCF 稳定性分析也可使用 RI-JK。求导时一致地沿用相同的积分近似，采用 RI-JK 本身并不要求使用数值微分。

RI-JK 同时支持直接和常规两种积分处理模式。常规实现可以复用积分中间量，并在构建交换矩阵时采用高效的分块矩阵缩并。内存充足时，这种做法往往适合结构紧凑或规模适中的体系，也适合一般收缩轨道基组。当磁盘空间或内存成为主要限制时，直接实现可能更合适。效率最高的方案取决于体系与硬件。

与 RIJCOSX 相比，RI-JK 避免了数值交换格点的误差，通常能使能量随分子几何结构平滑变化。其精度仍取决于辅助基组的完备性。对于空间上延展的大体系，RIJCOSX 往往具有优势，但不存在普适的性能交叉点：基组的收缩方式、分子的紧密程度、积分的实现方式和并行扩展性均会影响两者的相对性能。

:::{note}
* RI-JK 需要**同时**适用于库仑与交换拟合的辅助基组（`AuxJK`），如 `def2/JK`。须为所用轨道基组和哈密顿算符选取适当的辅助基组。
* RI-JK 可用于限制性和非限制性 SCF 计算。非限制性计算需要两个与自旋有关的交换矩阵，因此交换项的工作量可能明显高于限制性计算。
* SCF 支持解析 Hessian 矩阵，并不意味着所有后 SCF 方法或所有选项组合都支持解析 Hessian 矩阵。其他限制见各方法的相应章节。
:::

(sec:essentials.ri.rijk.basicusage)=
### 基本用法

可用 `!RIJK` 或 `!RI-JK` 选择 RI-JK：

```orca
! RHF def2-TZVPP def2/JK RIJK
```

几何优化与解析频率计算可沿用相同的 RI-JK 近似：

```orca
! RHF def2-TZVPP def2/JK RIJK Opt
```

```orca
! RHF def2-TZVPP def2/JK RIJK AnFreq
```

```{index} RI 积分变换, RITrafo, RI3IndexMO, RI4IndexMO
```
(sec:essentials.ri.ritrafo)=
## 响应与激发态计算中变换到 MO 基的 RI 积分

在 CIS/TDA、RPA/TD-DFT、耦合微扰 SCF（CP-SCF）以及 SCF 稳定性计算中，迭代矩阵–向量乘积所含的积分贡献可以用多种方式计算。除了直接积分构建，ORCA 还可将 RI 积分**一次性**变换到分子轨道（MO）基，随后在各轮迭代、不同的根或不同微扰中复用。对中等规模分子，只要内存足够，这往往是最快的方法。

有两种相关的表示方式。在**四指标 MO** 方案中，程序由 RI 近似重构选定的 MO 双电子积分块，将其存储以供后续响应计算复用。在**三指标 MO** 方案中，将 RI 三指标积分变换到 MO 基，保留其因子分解形式。示意如下：

$$
(pq|rs)_\mathrm{RI}=\sum_P B^P_{pq}B^P_{rs},
$$

其中 $B^P_{pq}$ 表示经度量正交化的三指标 MO 积分。四指标方案以存储相关四指标 MO 积分块为代价，可大幅加快反复执行的响应矩阵–向量乘法。保留三指标表示可避免显式构建这些四指标块，但在迭代中需要额外的缩并运算。哪种方案更合适，取决于根或方程右端项的数目、轨道基和辅助基的维数、可用内存与硬件。

### 简单输入关键词

`RITrafo` 或其同义词 `RI4IndexMO` 选择四指标实现，`RI3IndexMO` 选择三指标实现。可对所有支持的任务使用这些选项，也可通过后缀 `(CIS)`、`(CPSCF)` 或 `(STAB)` 将其限定于某一类任务。

| 适用范围 | 四指标 MO 表示 | 三指标 MO 表示 |
|---|---|---|
| 所有支持的任务 | `RITrafo` 或 `RI4IndexMO` | `RI3IndexMO` |
| CIS/TDA 与 RPA/TD-DFT | `RITrafo(CIS)` 或 `RI4IndexMO(CIS)` | `RI3IndexMO(CIS)` |
| 电、磁性质的 CP-SCF／响应计算 | `RITrafo(CPSCF)` 或 `RI4IndexMO(CPSCF)` | `RI3IndexMO`（全局变通设置，见下文） |
| SCF 稳定性分析 | `RITrafo(STAB)` 或 `RI4IndexMO(STAB)` | `RI3IndexMO(STAB)` |

每个选项都有加 **`NO` 前缀**的形式，可关闭相应方案，例如 `NoRITrafo`、`NoRI4IndexMO(CIS)`、`NoRI3IndexMO(CPSCF)` 或 `NoRITrafo(STAB)`。不带限定后缀的选项作用于上述所有任务类型，带括号的选项仅作用于指定类型。例如，使用 `RITrafo(CIS)` 无需改变为 CP-SCF 或稳定性分析选定的积分处理方式。

:::{warning}
当前解析器对任务专用开关 `RI3IndexMO(CPSCF)` 的处理存在不一致：对其中一个使用响应积分的模块，它设置的是四指标标志，而不是三指标标志。在修正之前，不应依赖此开关来确保整个 CP-SCF 过程一致使用三指标算法。不带后缀的 `RI3IndexMO` 能为所有相关响应模块正确设置三指标标志，但也会改变 CIS/TDA、RPA/TD-DFT 和稳定性计算。仅当可以接受这一更广的作用范围时才使用它。四指标选项 `RITrafo(CPSCF)`/`RI4IndexMO(CPSCF)` 不受影响。
:::

积分变换方案与 SCF 库仑／交换近似的选择相互独立。必须具备合适的 RI 拟合基组；需要精确重构交换积分时，选取适当的 `/JK` 基组较为稳妥。见 {ref}`sec:essentials.basisset.aux.auxjk`。

例如，要在 CIS/TDA 计算中使用已存储的、经 RI 近似的四指标 MO 积分，可写为：

```orcainput
! RHF RIJK def2-TZVPP def2/JK RITrafo(CIS)

%cis
  NRoots 5
end

* xyzfile 0 1 molecule.xyz
```

要改用因子分解的三指标 MO 方案，请将 `RITrafo(CIS)` 换为 `RI3IndexMO(CIS)`。同样的选项也适用于以 ROHF 为参考态的 TDA 和 RPA 计算（见 CIS/TD-DFT 一章）。

:::{note}
* 这些选项控制**积分表示与响应算法**，不改变所选的电子结构近似。在同一 RI 近似下，除数值效应外，各种途径应收敛到相同的结果。
* 采用变换积分的方案，需先付出生成和变换积分的开销。若仅有一个右端项，或体系非常大，直接积分计算可能更合适。含有许多激发态或多个 CP-SCF 右端项的计算尤其适合复用变换后的积分。
:::

(sec:essentials.ri.speedcomparison)=
## RIJCOSX 与 RI-JK 的性能

[RIJCOSX](sec:essentials.ri.rijcosx) 与 [RI-JK](sec:essentials.ri.rijk) 的性能显著依赖于体系规模、轨道基组、收缩方案、硬件及并行运行条件。{numref}`tab:essentials.ri.speedcomparison` 中的历史比较展示了文献 {cite}`Kossmann2009` 所用实现与计算机架构下的表现，其中的绝对耗时与性能交叉点不宜作为当今计算的普遍预测。
:::{tabularcolumns} \Y{0.20}\Y{0.16}\Y{0.16}\Y{0.16}\Y{0.16}\Y{0.16}
:::
(tab:essentials.ri.speedcomparison)=
:::{flat-table} 历史耗时比较：$\text{(gly)}_{2}$、$\text{(gly)}_{4}$ 和 $\text{(gly)}_{8}$ 完整 SCF 计算的实际耗时，单位为秒。数据取自文献 {cite}`Kossmann2009`，对应于该研究所用的硬件和程序实现。
:header-rows: 1
:class: footnotesize

* - 
  - 
  - def2-SVP
  - def2-TZVP(-df)
  - def2-TZVPP
  - def2-QZVPP

* - $\text{(gly)}_{2}$
  - *默认*
  - 105
  - 319
  - 2574
  - 27856
* - 
  - *RI-JK*
  - 44
  - 71
  - 326
  - 3072
* - 
  - *RIJCOSX*
  - 70
  - 122
  - 527
  - 3659
* - $\text{(gly)}_{4}$
  - *默认*
  - 609
  - 1917
  - 13965
  - 161047
* - 
  - *RI-JK*
  - 333
  - 678
  - 2746
  - 30398
* - 
  - *RIJCOSX*
  - 281
  - 569
  - 2414
  - 15383
* - $\text{(gly)}_{8}$
  - *默认*
  - 3317
  - 12505
  - 82774
  - 
* - 
  - *RI-JK*
  - 3431
  - 5452
  - 16586
  - 117795
* - 
  - *RIJCOSX*
  - 1156
  - 2219
  - 8558
  - 56505
:::

上表说明了两种方法各自的适用性。对于较小或紧凑的体系，RI-JK 可具有很强的竞争力，而 RIJCOSX 在大体系中受益于良好的规模扩展性。不过，对某些轨道基组，或在稠密矩阵乘法经过高度优化的处理器上，常规 RI-JK 交换算法可能表现尤为出色。在其他机器上，特别是使用多个并行进程时，两者的相对性能可能大不相同。因此，适宜用有代表性的计算测试两种方法，而不宜仅凭固定的基组或分子规模阈值作选择。RIJCOSX 在 SCF 过程中还支持增量构建 Fock 矩阵，而常规 RI-JK 交换算法不采用这种增量构建交换矩阵的方式。


(sec:essentials.ri.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.35}\Y{0.65}
:::
(tab:essentials.ri.keywords.simple)=
:::{flat-table} RI 近似的简单输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `RI`
  - 启用 [RI-J](sec:essentials.ri.rij)（默认采用 [Split-RI-J](sec:essentials.ri.splitrij)）
* - `NoRI`
  - 关闭 RI 处理
* - `SplitRIJ`, `Split-RI-J`
  - 启用 [Split-RI-J](sec:essentials.ri.splitrij)
* - `NoSplitRIJK`, `NoSplit-RI-J`
  - 关闭 [Split-RI-J](sec:essentials.ri.splitrij)
* - `RIJONX`, `RIJDX`
  - 启用 [RIJONX](sec:essentials.ri.rijonx)
* - `RIJCOSX`
  - 启用 [RIJCOSX](sec:essentials.ri.rijcosx)
* - `NoRIJCOSX`, `NoCOSX`
  - 关闭 RIJCOSX，转而启用 RIJONX
* - `RIJK`, `RI-JK`
  - 对库仑和交换拟合启用 [RI-JK](sec:essentials.ri.rijk)
* - `COSX26`
  - 选用可选的 [COSX26 实现](sec:essentials.ri.rijcosx.cosx26)计算半数值交换项（默认仍为标准 COSX）
* - `RITrafo`, `RI4IndexMO`
  - 对 CIS/TDA、RPA/TD-DFT、CP-SCF／响应以及稳定性分析使用[经 RI 变换的四指标 MO 积分块](sec:essentials.ri.ritrafo)
* - `RI3IndexMO`
  - 对上述任务使用[变换后的三指标 MO RI 积分](sec:essentials.ri.ritrafo)
* - `RITrafo(CIS)`, `RI4IndexMO(CIS)`, `RI3IndexMO(CIS)`
  - 将相应的积分变换选项限定于 CIS/TDA 和 RPA/TD-DFT
* - `RITrafo(CPSCF)`, `RI4IndexMO(CPSCF)`
  - 为电、磁性质的 CP-SCF／响应任务选择四指标 MO 方案
* - `RI3IndexMO(CPSCF)`
  - 为 CP-SCF 选择三指标表示（当前受解析器缺陷影响；若适用，可使用全局设置 `RI3IndexMO`）
* - `RITrafo(STAB)`, `RI4IndexMO(STAB)`, `RI3IndexMO(STAB)`
  - 将相应选项限定于稳定性分析
* - `NoRITrafo`、`NoRI4IndexMO`、`NoRI3IndexMO`（也可带任务后缀）
  - 在全局范围或对所选任务关闭相应的变换积分方案
* - `NoSFitting`
  - 关闭 [S 拟合](sec:essentials.ri.rijcosx.sfitting)
:::

:::{tabularcolumns} \Y{0.30}\Y{0.22}\Y{0.48}
:::
(tab:essentials.ri.keywords.block)=
:::{flat-table} `%method` 块中与 RI 近似有关的输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `RI`
  - `on`/`off`
  - 启用或关闭 RI（默认：Split-RI-J）
* - `IntAccX`
  - `<Acc1, Acc2, Acc3>`
  - 控制交换格点的精度参数（参见[数值积分](sec:essentials.numericalintegration.keywords)）
* - `GridX`
  - `<Ang1, Ang2, Ang3>`
  - 控制交换格点参数（参见[数值积分](sec:essentials.numericalintegration.keywords)）
* - `UseSFitting`
  - `true`/`false`
  - 启用 [S 拟合](sec:essentials.ri.rijcosx.sfitting)（默认：true）
* - `SFitInvertType`
  - `Cholesky`
  - 使用 Cholesky 求逆（默认）
* - 
  - `Cholesky_Q`
  - 使用 Cholesky 分解及完整 Q 矩阵
* - 
  - `Diag`
  - 通过对角化求逆
* - 
  - `Diag_Q`
  - 采用对角化及完整 Q 矩阵
* - `SInvThresh`
  - `<real>`
  - Diag 和 Diag_Q 的求逆阈值（默认：1e-8）
* - `UseQGradFit`
  - `true`/`false`
  - 梯度计算采用 SCF 拟合矩阵（默认：true）
* - `COSX_PartialContraction`
  - `true`/`false`
  - 对一般收缩壳层启用中间基组（默认：true）
* - `COSX_IntSymmetry`
  - `full`
  - 使用完全对称化的积分
* - 
  - `standard`
  - 使用原始 COSX 算法
:::
