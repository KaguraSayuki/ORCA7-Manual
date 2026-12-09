```{index} 恒等分解（RI）
```

(sec:essentialelements.ri)=
# 恒等分解（RI）

恒等分解（RI）又称密度拟合，是一种成熟、高效的 DFT 计算加速技术。{cite}`whitten1973chem,baerends1973chem,dunlap1979chem,vanalsenoy1988comp,kendall1997theor,eichkorn1995chem,eichkorn1997theor` RI 有多种变体，可用于处理库仑项和 Hartree–Fock 交换项（参见 [Hartree–Fock](sec:essentialelements.hartreefock) 和[杂化 DFT](sec:modelchemistries.dft.hybriddft)）。ORCA 提供的选项包括 [RI-J](sec:essentialelements.ri.rij)、[Split-RI-J](sec:essentialelements.ri.splitrij)、[RIJONX](sec:essentialelements.ri.rijonx)、[RI-JK](sec:essentialelements.ri.rijk) 和 [RIJCOSX](sec:essentialelements.ri.rijcosx)。 

:::{admonition} ORCA 中使用 RI 的注意事项
:class: note
* 任何 RI 近似都需要选用足够大的[辅助基组](sec:essentialelements.basisset.aux)。
* [非杂化 DFT](sec:modelchemistries.dft.gga) 默认采用 [Split-RI-J](sec:essentialelements.ri.splitrij)，辅助基组为 `def2/J`。
* [杂化 DFT](sec:modelchemistries.dft.hybriddft) 默认采用 [RIJCOSX](sec:essentialelements.ri.rijcosx)，辅助基组为 `def2/J`。
* 当[标量相对论哈密顿算符](../essentialelements/relativistic.md)与全电子基组配合使用时，可选用 `SARC/J` 作为通用[辅助基组](../essentialelements/basisset.md)。其他选项见[基组一节](sec:essentialelements.basisset)。
* RI 引入的误差很小，因此通常建议使用。计算加速后，还可将更大的[基组](../essentialelements/basisset.md)用于大型
体系，从而显著改善计算结果。
* 可用 `!NORI` 关键词关闭默认启用的 RI 近似（不推荐！）。
* 如果不希望最终结果依赖 RI 近似，一种合理但稍显繁琐的做法是先使 RI-J 计算收敛，再将
所得轨道用作精确计算库仑项时的初猜。这样通常只需几次迭代即可收敛，总耗时应仍短于从一开始就精确计算库仑项直至收敛的做法。
:::

(sec:essentialelements.ri.rij)=
## RI-J
```{index} RI-J
```

:::{Note}
这是非杂化 DFT 的默认设置！可用 `!NORI` 关闭。
:::

只要分子规模不是特别大，所谓的“RI 近似”就能显著加快 DFT 计算。

RI 是“恒等分解”（resolution of the identity）的缩写。简而言之，由*基函数乘积*产生的电荷分布用一组*辅助基函数*的线性组合来近似：

$$\phi_{i} \left({ \vec{{r} }} \right)\phi_{j} \left({ \vec{{r} }}
\right)\approx \sum\limits_k { c_{k}^{ij} \eta_{k} (\mathrm{\mathbf{r} }) }
$$ (eqn:15)

展开系数 $c_{k}^{ij}$ 可以用多种方式确定。Almlöf 及其合作者 {cite}`vahtras1993chem` 指出，在近似计算电子排斥积分时，最佳选择是使*残余电荷分布的自排斥能*最小。

:::{note}
RI 方法的理论基础早已为人所知。至少从 20 世纪 60 年代末起，类似 RI 近似的方法就已投入使用，主要用于 LEDO、PDDO 和 MADO 等“近似从头算方法”。20 世纪 70 年代中后期，Baerends、Dunlap 等人也将这类方法用于密度泛函理论 {cite}`baerends1973chem, dunlap1979chem, vanalsenoy1988comp, whitten1973chem`
:::

定义残余电荷分布

$$R_{ij} \equiv \phi_{i} \left({ \vec{{r} }} \right)\phi_{j} \left({\vec{{r} }} \right)-\sum\limits_k { c_{k}^{ij} \eta_{k} \left({ \vec{{r} }}
\right)}
$$ (eqn:16)

和

$$T_{ij} =\int{ \int{ R_{ij} \left({ \vec{{r} }} \right)\frac{1}{\left|{\vec{{r} }-{\vec{{r} }}'} \right|}R_{ij} \left({ \vec{{r} }}
\right)d^{3}rd^{3}{r}'} }
$$ (eqn:17)

求使 $T_{ij}$ 最小的系数，得到

$$\mathrm{\mathbf{c} }^{ij} =\mathrm{\mathbf{V} }^{-1}\mathrm{\mathbf{t} }^{ij}
$$ (eqn:18)

其中，

$$t_{k}^{ij} =\left\langle { \phi_{i} \phi_{j} \left|{ r_{12}^{-1} }
\right|\eta_{k} } \right\rangle$$ (eqn:19)

$$V_{ij} =\left\langle { \eta_{i} \left|{ r_{12}^{-1} } \right|\eta_{j} }\right\rangle$$ (eqn:20)

于是，通常的双电子积分可写成

$$\begin{aligned}
  \left\langle { \phi_{i} \phi_{j} \left|{ r_{12}^{-1} } \right|\phi_{k}
    \phi_{l} } \right\rangle &\approx \sum\limits_{p,q} { c_{p}^{ij} c_{q}^{kl} V_{pq} } \\
  &=\sum\limits_{p,q} {V_{pq} \sum\limits_r { \left({ \mathrm{\mathbf{V} }^{-1} } \right)_{pr} t_{r}^{ij} }
    \sum\limits_s { \left({ \mathrm{\mathbf{V} }^{-1} } \right)_{qs} t_{s}^{kl} } } \\
  &=\sum\limits_{r,s}
    {\left({ \mathrm{\mathbf{V} }^{-1} } \right)_{rs} t_{r}^{ij} t_{s}^{kl} }
\end{aligned}
$$ (eqn:21)

相应的总库仑能为

$$\begin{aligned}
  E_{J} &=\sum\limits_{i,j} { \sum\limits_{k,l} { P_{ij} P_{kl} \left\langle {\phi_{i} \phi_{j} \left|{ r_{12}^{-1} } \right|\phi_{k}
    \phi_{l} }\right\rangle} } \\
  &\approx \sum\limits_{i,j} { \sum\limits_{k,l} { P_{ij} P_{kl} \sum\limits_{r,s} { 
    \left({ \mathrm{\mathbf{V} }^{-1} } \right)_{rs} t_{r}^{ij} t_{s}^{kl} } } } \\
  &=\sum\limits_{r,s} { \left({ \mathrm{\mathbf{V} }^{-1} } \right)_{rs} }
    \underbrace{ \sum\limits_{i,j} { P_{ij} t_{r}^{ij} } }_{\mathrm{\mathbf{X} }_{r}}
    \underbrace{ \sum\limits_{k,l} { P_{kl} t_{s}^{kl} } }_{\mathrm{\mathbf{X} }_{s}}
\end{aligned}
$$ (eqn:23) 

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

[^cholesky]: 该过程中较棘手的一步是对辅助积分矩阵 V 求逆，因为这一矩阵很容易变得非常大。矩阵求逆的计算量为 $O(N^3)$，因此对大分子而言相当耗时。ORCA 在整个计算中只执行一次这项操作，而其他一些程序要求拟合结果同时精确再现电子数，因此每次迭代都要执行类似操作。从 ORCA 2.2.09 起，程序采用 Cholesky 分解代替矩阵求逆，消除了求解线性方程组时的瓶颈。

(sec:essentialelements.ri.splitrij)=
## Split-RI-J

ORCA 自 2.2.09 版起实现了改进的 RI 算法 Split-RI-J。它给出的库仑能与标准 RI 算法相同。当基组含有大量高角动量函数（d、f、g 函数）时，Split-RI-J 明显更快。对于小基组，两种算法几乎没有差别，只是 Split-RI-J 比标准 RI 占用更多内存。即使计算涉及约 2000 个基函数，Split-RI-J 也只需额外约 13 MB 内存，对现代硬件而言微不足道。

使用简单关键词 `!Split-RI-J` 即可启用 Split-RI-J 算法。目前 Split-RI-J 仅适用于 SCF 和梯度计算。

:::{Note}
-   使用 `!RI` 启用 RI 时，默认采用 Split-RI-J 算法。若不希望使用 Split-RI-J，请同时指定 `!NoSplit-RI-J`。
:::

(sec:essentialelements.ri.rijonx)=
## RIJONX 

另一种方案是仅对库仑项使用 RI 方法，对交换项仍采用常规处理。该方法称为 RIJONX，因为对大分子而言，交换项的计算量应趋于随体系规模线性增长。在 Hartree-Fock 和杂化 DFT 计算中，可通过 `!RIJONX` 关键词启用此方法。

```orca
! HF RIJONX
```

对辅助基组的要求与常规 RI-J 方法相同。

```{index} RIJCOSX
```

(sec:essentialelements.ri.rijcosx)=
## RIJCOSX 

纯泛函与杂化泛函的计算耗时相差很大，这促使我们研究 Hartree–Fock 交换项的近似处理。我们最终提出了“球链”交换（COSX）近似，可将其视为赝谱思想的一种变体。其基本做法是，对双电子积分中的第一个电子坐标在格点上进行数值积分，对第二个电子坐标则进行解析积分，后者涉及库仑奇点。算法和理论细节见文献 {cite}`neese2009chemphys` 和 {cite}`Helmich-Paris2021a`。将这一处理与计算库仑项的 [Split-RI-J](sec:essentialelements.ri.splitrij) 方法结合（因此需要库仑拟合基组！），便得到 RIJCOSX 近似，可用于加速 Hartree–Fock 和杂化 DFT 计算。除 DFT 积分格点外，该方法还引入一套格点，其规模通常小得多。

:::{note}
从 ORCA 5 起，杂化 DFT 默认启用 RIJCOSX（可用 `!NOCOSX` 关闭），而 HF 默认不启用。
:::

这种方法的加速效果非常显著，尤其是在使用高精度大基组时，我们观察到的加速比最高达 60！其计算量基本呈线性增长，因而可以高效地进行大规模、高精度计算。程序中几乎处处都可使用 RIJCOSX 近似。默认设置下，总能量和能量差的误差为 0.05 $\pm$ 0.1 kcal mol$^{-1}$ 量级或更小。采用比默认格点更密的格点，或在最后一次 SCF 迭代中关闭该近似，均可进一步减小误差。键长误差不到 1 pm，键角误差小于零点几度，柔性二面角的误差约为 1 度。根据有限的测试，默认设置下振动频率的误差约为 0.1 波数。

这一近似旨在高效计算交换型矩阵的矩阵元，详见文献 {cite}`Helmich-Paris2021a, neese2009chemphys`：

$$K_{\mu \nu } =\sum\limits_{\kappa \tau } { P_{\kappa \tau } } (\mu \kappa
\vert \nu \tau )
$$ (eqn:25)

其中，$\mathrm{\mathbf{P} }$ 是某种密度型矩阵（不一定对称），双电子积分在基组 $\{\varphi \}$ 上定义为：

$$(\mu \kappa \vert \nu \tau )=\int{ \mu (\mathrm{\mathbf{r} }_{1} )\kappa (\mathrm{\mathbf{r} }_{1} )\nu (\mathrm{\mathbf{r} }_{2} )\tau (\mathrm{\mathbf{r} }_{2} )r_{12}^{-1} }
d\mathrm{\mathbf{r} }_{1} d\mathrm{\mathbf{r} }_{2}
$$ (eqn:26)

此处采用的近似可写为：

$$K_{\mu \nu } \approx \sum\limits_g { X_{\mu g} } \sum\limits_\tau{A_{\upsilon \tau } (\mathrm{\mathbf{r} }_{g} ) } \sum\limits_\kappa{ P_{\kappa \tau
} X_{\kappa g} }
$$ (eqn:27)

指标 $g$ 对应格点 $\mathrm{\mathbf{r} }_{g}$，并有：

$$X_{\kappa g} =w_{g}^{1/2} \kappa (\mathrm{\mathbf{r} }_{g} )
$$ (eqn:28)

$$A_{\upsilon \tau } (\mathrm{\mathbf{r} }_{g} )=\int{ \frac{\nu (\mathrm{\mathbf{r} })\tau
(\mathrm{\mathbf{r} }) }{\vert \mathrm{\mathbf{r} }-\mathrm{\mathbf{r} }_{g} \vert }d\mathrm{\mathbf{r} }}
$$ (eqn:29)

其中 $w_{g}$ 表示格点权重。因此，第一次积分采用数值方法，第二次积分以解析方式完成。注意，这会破坏双电子积分的厄米性。

式 {eq}`eqn:27` 宜分三步计算：

$$F_{\tau g} =(\mathrm{\mathbf{PX} })_{\tau g}
$$ (eqn:30)

$$G_{\nu g} =\sum\limits_\tau{ A_{\nu \tau } (\mathrm{\mathbf{r} }_{g} )F_{\tau g} }
$$ (eqn:31)

$$K_{\mu \nu } =(\mathrm{\mathbf{XG} }^{+})_{\mu \nu }
$$ (eqn:32)

这些方程与赝谱法十分相似。自 20 世纪 80 年代中期以来，Friesner 及其合作者对赝谱法进行了广泛的发展和讨论，商业量子化学软件包 Jaguar 也提供该方法。此处的主要区别在于，Friesner 的公式以最小二乘拟合算符 $Q_{\kappa g}$ 取代了 $X_{\kappa g}$。ORCA 也实现了类似的拟合过程，与 Friesner 的赝谱法不同，它无需专门优化的格点。其基本思想是将数值重叠积分“拟合”到解析重叠积分，以消除基组空间内的格点误差。根据重叠拟合本身的特点，预计基组越大，拟合效果越好。


(sec:essentialelements.ri.rijcosx.basicusage)=
### 基本用法

可通过 `!RIJCOSX` 关键词启用 RIJCOSX 近似：

```orca
! HF RIJCOSX 
```

RIJCOSX 默认使用 `def2/J` [辅助基组](../essentialelements/basisset.md)。由于 SCF 拟合与电子相关拟合对基组的要求差异很大，涉及后者时还须另行指定[相关辅助基组](../essentialelements/basisset.md)。[RI-MP2](../modelchemistries/MP2.md) 和[双杂化 DFT](sec:modelchemistries.dft.doublehybriddft) 就是这样的例子。

```orca
! RI-MP2 def2-TZVPP def2/J def2-TZVPP/C RIJCOSX
```

:::{Note}
这是杂化 DFT 的默认设置！可用 `!NOCOSX` 关键词关闭 COSX 部分。
:::

(sec:essentialelements.ri.rijcosx.gradient)=
### RIJCOSX 梯度

给定交换矩阵后，交换能可由下式得到（为简洁起见，此处略去对各自旋情形的求和）：

$$E_{\text{X} } =\frac{1}{2}\sum\limits_{\mu \nu } { P_{\mu \nu } K_{\mu \nu } (\mathrm{\mathbf{P} }) }
$$ (eqn:33)

在 ORCA 6 之前，COSX 能量贡献的梯度按下式近似计算：

$$\frac{\partial E_{X} }{\partial \lambda }\approx 2\sum\limits_g
{\sum\limits_{\mu \nu } { \frac{\partial F_{\mu g} }{\partial \lambda } } }
 G_{\nu g}
$$ (eqn:34)

其中

$$\frac{\partial F_{\mu g} }{\partial \lambda }=w_{g}^{1/2} \sum\limits_\kappa{P_{\kappa \mu } \frac{\partial X_{\mu g} }{\partial \lambda } }
$$ (eqn:35)

上式见最初介绍该实现的论文 {cite}`neese2009chemphys`。

从 ORCA 6 起，改为计算这一能量分量的完整导数，包含各项的导数，即格点权重的导数、S 拟合矩阵的导数，以及 $F$ 和 $G$ 的所有导数[^a]。因此，梯度更准确，数值噪声也更小。如需恢复此前的近似处理（不推荐），只需设置：

[^a]:  相关理论尚未发表，但即将发表。

```orca
%method
  cosxgradtype grad_n
  useqgradfit false
end
```

(sec:essentialelements.ri.rijcosx.grids)=
### COSX 数值格点

熟悉该方法的用户可进一步细调交换积分格点的参数：

```orca
%method
  IntAccX  Acc1, Acc2, Acc3
  GridX    Ang1, Ang2, Ang3
end
```

计算涉及三套格点：初始 SCF 迭代使用最小格点（Acc1、Ang1），随后使用中等格点（Acc2、Ang2）直至 SCF 结束，最终能量和梯度则使用最大格点（Acc3、Ang3）计算。可用 `UseFinalGridX` 启用或关闭最后一套格点，但通常不建议更改此设置。格点构造的更多细节见 {ref}`sec:essentialelements.numericalintegration`。 

(sec:essentialelements.ri.rijcosx.sfitting)=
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

重叠拟合也适用于 HF 和 MP2 梯度，无需指定额外关键词。参数 `UseQGradFit` 使梯度计算与能量计算采用同一拟合矩阵，这是自 ORCA 6 起的默认设置。

(sec:essentialelements.ri.rijcosx.partialcontraction)=
### 部分收缩方案

从 ORCA 5.0 起，计算交换矩阵时可采用部分收缩（pc）的原子轨道基作为中间基，从而高效处理一般收缩基组，且不影响结果 {cite}`Helmich-Paris2021a`。视基组和元素种类而定，计算速度可提高多个数量级。为进行测试或基准比较，可使用以下标志在原基组中计算 K 矩阵：

```orca
%method
  COSX_PartialContraction false   # No intermediate basis for generally contracted shells
                                  # (Default is true)
end
```
(sec:essentialelements.ri.rijcosx.fullsymmetry)=
### 恢复完整对称性

默认 COSX 算法采用的半数值积分方案破坏了双电子积分的置换对称性。我们发现，这一缺陷常常导致迭代算法出现收敛问题，对多参考理论尤其如此 {cite}`Helmich-Paris2022`。从 ORCA 6.0 起，可使用以下输入选项保留双电子积分完整的八重置换对称性：

```orca
%method
  COSX_IntSymmetry Full      # Fully symmetrized integrals
                   Standard  # Original COSX algorithm
end
```

完全对称化算法往往可提高数值稳定性，TRAH-CASSCF 和 CASSCF 线性响应计算默认启用此算法。不过，其额外开销取决于 $\mathbf{F}$ 中间量的数目，而所需 $\mathbf{F}$ 中间量的数目又取决于密度矩阵的对称性（对称 S、反对称 A 或非对称 N）以及是否采用重叠拟合，如下表所示。

(tab:cosx-full-sym)=
:::{table} 每个密度矩阵对应的 COSX $\mathbf{F}$ 中间量数目

| S 拟合                   | P 的对称性（S、A、N）                | $\mathbf{F}$ 中间量的数目      |
|:----------------------------|:------------------------------------|:-------------------------------|
| 否                          | S / A                               | 1                              |
| 否                          | N                                   | 2                              |
| 是                         | S / A                               | 2                              |
| 是                         | N                                   | 4                              |
:::

对于对称（S）和反对称（A）密度，我们在最后分别对交换矩阵作对称化和反对称化处理，从而将 $\mathbf{F}$ 中间量的数目减半。实际计算开销通常不会随 $\mathbf{F}$ 中间量数目线性增长，因为耗时的解析积分（$A_{\nu\tau}(\mathbf{r}_g)$）只需计算一次，随后便可与额外的 $\mathbf{F}$ 中间量收缩。根据我们的经验，完全对称化算法的计算开销约为原算法的 1.2 至 1.5 倍。

(sec:essentialelements.ri.rijcosx.convergence)=
### COSX 格点与收敛问题

**收敛问题的表现：**收敛过程不稳定，通常从第一步 SCF 迭代开始，也可能到后期才出现。此时能量值异常，跳变可达“百万哈特里”量级。若已启用重叠拟合，还可能出现错误信息“Error in Cholesky inversion of numerical overlap”。

当所选格点难以充分表示基组时，可能出现收敛问题。这相当于格点上的线性相关问题，参见 {ref}`sec:essentialelements.lindep`。这里讨论的格点问题常与基组线性相关同时出现，但并非总是如此。最直接的处理方法是增加积分格点数，但这一做法有时并不理想，或不可行。

避开 Cholesky 求逆问题的一种办法是关闭重叠拟合（`!NoSFitting`）。这样做只是忽略了仍然存在的数值问题。重叠拟合使用数值重叠矩阵及其逆，因此对线性相关更为敏感，关闭拟合后计算可能得以收敛。这或许是实用的变通办法，却不能彻底解决问题，因为它以数值误差足够小为前提。

重叠拟合也提供了一种处理线性相关问题的方法，与前述基组处理方法类似。可以检查数值重叠矩阵的本征值，并筛除过小的本征值。筛选阈值没有通用的确定方法，典型取值可参见 {ref}`sec:essentialelements.lindep`。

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

(sec:essentialelements.ri.rijk)=
## RI-JK
```{index} RI-JK
```

Kendall 和 Früchtl 开发的 RI-JK 是另一种在杂化 DFT 或 HF 计算中加速 HF 交换项计算的算法{cite}`kendall1997theor`。它对库仑项和交换项均采用 RI 近似，可较好地近似 Hartree–Fock 交换矩阵。这种近似很难达到很高的精度，但当分子足够“紧密”时，与直接 SCF 相比可显著节省时间。为此有专用的辅助基组（见 {ref}`sec:essentialelements.basisset` 一节）。ORCA 已实现 RI-JK 的 SCF 单点能计算，但尚不支持梯度计算。对小分子，RI-JK 的加速效果优于 [RIJCOSX](sec:essentialelements.ri.rijcosx)；对中等大小的分子（如 $(\text{gly})_{4}$），两者相近；对更大的分子，RI-JK 的效率低于 RIJCOSX。详细比较见 {numref}`sec:essentialelements.ri.speedcomparison`。RI-JK 的误差通常小于 1 mEh，且变化十分平滑（比 [RIJCOSX](sec:essentialelements.ri.rijcosx) 更平滑）。因此，使用大基组进行小规模计算时，RI-JK 是合适的选择；对大分子进行大规模计算时，[RIJCOSX](sec:essentialelements.ri.rijcosx) 更好。

:::{note}
*   RI-JK 需要较大的辅助基组。对于 [Karlsruhe 基组](../essentialelements/basisset.md)，可选用通用的 `def2/JK` 和 `def2/JKsmall` 基组。两者规模都较大，精度也较高。

*   在 UHF 中使用 RI-JK 的计算开销约为在 RHF 中的两倍。RIJCOSX 没有这一特点。

*   RI-JK 可用于常规计算和直接计算，也适用于 ANO 基组。对 ANO 基组，建议采用常规模式。
:::

(sec:essentialelements.ri.rijk.basicusage)=
### 基本用法

可用 `!RI-JK` 关键词启用 RI-JK 近似：

```orca
! RHF def2/JK RI-JK
```

(sec:essentialelements.ri.speedcomparison)=
## RIJCOSX 与 RI-JK 的速度比较

[RIJCOSX](sec:essentialelements.ri.rijcosx) 与 [RI-JK](sec:essentialelements.ri.rijk) 方法的比较见 {numref}`tab:essentialelements.ri.speedcomparison`。

(tab:essentialelements.ri.speedcomparison)=
:::{table} $\text{(gly)}_{2}$、$\text{(gly)}_{4}$ 和 $\text{(gly)}_{8}$ 完成一次完整 SCF 计算的实际耗时比较（单位：秒）。数据取自文献 {cite}`Kossmann2009`。
|                            |           | **def2-SVP**| **def2-TZVP(-df)**| **def2-TZVPP** | **def2-QZVPP** |
|:--------------------------:|:---------:|:-----------:|:-----------------:|:--------------:|:--------------:|
| **$\text{(gly)}_{2}$**     | *默认* | 105         | 319               | 2574           | 27856          |
|                            |  *RI-JK*  | 44          | 71                | 326            | 3072           |
|                            | *RIJCOSX* | 70          | 122               | 527            | 3659           |
| **$\text{(gly)}_{4}$**     | *默认* | 609         | 1917              | 13965          | 161047         |
|                            |  *RI-JK*  | 333         | 678               | 2746           | 30398          |
|                            | *RIJCOSX* | 281         | 569               | 2414           | 15383          |
| **$\text{(gly)}_{8}$**     | *默认* | 3317        | 12505             | 82774          |                |
|                            |  *RI-JK*  | 3431        | 5452              | 16586          | 117795         |
|                            | *RIJCOSX* | 1156        | 2219              | 8558           | 56505          |
:::

数据表明，对小分子而言，[RI-JK](sec:essentialelements.ri.rijk) 近似的效率最高。对于 $\text{(gly)}_{4}$，这一优势已不再明显。基组不超过 def2-TZVPP 时，[RI-JK](sec:essentialelements.ri.rijk) 和 [RIJCOSX](sec:essentialelements.ri.rijcosx) 的速度几乎相同；采用 def2-QZVPP 时，[RIJCOSX](sec:essentialelements.ri.rijcosx) 的速度已是 [RI-JK](sec:essentialelements.ri.rijk) 的两倍。对于 $\text{(gly)}_{8}$ 这样的大分子，采用小基组时，[RI-JK](sec:essentialelements.ri.rijk) 的加速效果不明显，但采用大基组时仍快于常规四指标积分计算。[RIJCOSX](sec:essentialelements.ri.rijcosx) 则始终更快：使用 def2-TZVPP 时加速比约为 10，使用 def2-QZVPP 时可达 50–60。此时其速度同样是 [RI-JK](sec:essentialelements.ri.rijk) 的两倍。

(sec:essentialelements.ri.keywords)=
## 关键词
```{index} 恒等分解关键词
```

(tab:essentialelements.ri.keywords.simple)=
:::{table} RI 近似的简单输入关键词。
| 关键词                         | 说明                                                                                                           |
|:--------------------------------|:----------------------------------------------------------------------------------------------------------------------|
| `RI`                            | 启用 [RI-J](sec:essentialelements.ri.rij)（默认采用 [Split-RI-J](sec:essentialelements.ri.splitrij)）      |
| `NORI`                          | 禁用 RI 处理                                                                                              |
| `SplitRIJ`, `Split-RI-J`        | 启用 [Split-RI-J](sec:essentialelements.ri.splitrij)                                                             |
| `NoSplitRIJK`, `NoSplit-RI-J`   | 启用 [Split-RI-J](sec:essentialelements.ri.splitrij)                                                             |
| `RIJONX`, `RIJDX`               | 启用 [RIJONX](sec:essentialelements.ri.rijonx)                                                                   |
| `RIJCOSX`, `RIJDX`              | 启用 [RIJCOSX](sec:essentialelements.ri.rijcosx)                                                                 |
| `NORIJCOSX`, `NOCOSX`           | 禁用 RIJCOSX，改用 RIJONX                                                                     |
| `RIJK`, `RI-JK`                 | 启用 [RI-JK](sec:essentialelements.ri.rijk)                                                                      |
| `NoSFitting`                    | 禁用 [SFitting](sec:essentialelements.ri.rijcosx.sfitting)                                                     |
:::

(tab:essentialelements.ri.keywords.block)=
:::{table} `%method` 块中与 RI 近似有关的输入关键词。
| 关键词                         | 选项              | 说明                                                                      |
|:--------------------------------|:---------------------|:---------------------------------------------------------------------------------|
| `RI`                            | `on`/`off`           | 启用或禁用 RI（默认采用 Split-RI-J）                                   |
| `IntAccX`                       | `<Acc1, Acc2, Acc3>` | 控制交换积分网格的精度参数（参见[数值积分](sec:essentialelements.numericalintegration.SCFkeys)）  |
| `GridX`                         | `<Ang1, Ang2, Ang3>` | 控制交换积分网格参数（参见[数值积分](sec:essentialelements.numericalintegration.SCFkeys)）  |
| `UseSFitting`                   | `true`/`false`       | 启用 [SFitting](sec:essentialelements.ri.rijcosx.sfitting)（默认值为 true）  |
| `SFitInvertType`                | `Cholesky`           | 采用 Cholesky 分解求逆（默认）                                                |
|                                 | `Cholesky_Q`         | 采用 Cholesky 分解求逆并使用完整 Q 矩阵                                                    |
|                                 | `Diag`               | 通过对角化求逆                                          |
|                                 | `Diag_Q`             | 通过对角化求逆并使用完整 Q 矩阵                                        |
| `SInvThresh`                    | `<real>`             | Diag 和 Diag_Q 的求逆阈值（默认值为 1e-8）                          |
| `UseQGradFit`                   | `true`/`false`       | 在梯度计算中启用 SCF 拟合矩阵（默认值为 true）           |
| `COSX_PartialContraction`       | `true`/`false`       | 对一般收缩壳层启用中间基组（默认值为 true）     |
| `COSX_IntSymmetry`              | `full`               | 使用完全对称化的积分                                                  |
|                                 | `standard`           | 使用原始 COSX 算法                                                      |
:::
