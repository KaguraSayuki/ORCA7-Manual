(sec:essentialelements.numericalintegration)=
# 数值积分

从 5.0 版起，ORCA 采用了新的数值求积方案。其基本思路与旧网格相同，但我们采用机器学习方法，并在最后进行人工优化，确定了周期表前六个周期所有元素的最优原子参数，再据此外推得到第七周期的参数。详见文献 {cite}`Helmich-Paris2021a`。我们还发现，COSX 和 DFT 对网格的总体要求不同，因此分别优化了两类网格。

新方案的主要优势在于，即使网格点数相同，其精度和稳健性也显著优于旧方案。我们通过测试能量、几何结构、振动频率、激发能和性质，开发了 DEFGRID1、DEFGRID2 和 DEFGRID3 三种新方案，可自动设置计算中使用的所有网格。DEFGRID1 的表现与旧版默认设置基本相同，但更稳健。DEFGRID2 是新的默认方案，预计可使各类应用中的误差都足够小。DEFGRID3 的网格质量更高，计算开销也更大；以极大的网格为参照，其结果已接近网格极限。

要切换默认的 DEFGRID2 网格，只需在主输入中加入 !DEFGRID1 或 !DEFGRID3。

还需注意，凡是需要 Hartree–Fock 交换项的 DFT 计算，现在都默认采用 COSX 近似。任何时候均可用 !NOCOSX 将其关闭。

# 数值积分网格详解

与其他常用网格方案一样，ORCA 采用 Becke 方法将一组原子网格组合成分子网格。每个原子网格都根据针对该原子优化的参数构建，由分别定义的角向和径向两部分组成。

从 ORCA 5.0 起，整个方案都作了更新，但我们尽量使其与旧方案保持一致。下面先介绍这些网格的总体构建方式。

(sec:essentialelements.numericalintegration.anggrid)=
## 角向网格方案

多数方案并非在整个原子范围内使用同一角向网格，而是采用所谓的网格裁剪，以减少关键区域以外的网格点数。ORCA 也采用这一做法。在当前方案中，每个原子网格分为五个区域，各区所用 Lebedev 网格的点数如下：

(tab:anggridscheme)=
:::{table} ORCA 使用的角向格点方案。表中数值表示各区域采用的 Lebedev 格点数。

| AngularGrid | 区域 1| 区域 2 | 区域 3 | 区域 4 | 区域 5 |
|:------------|:-------:|:--------:|:--------:|:--------:|:--------:|
| **1**       |   14    |   26     |   50     |   50     |   26     |
| **2**       |   14    |   26     |   50     |   110    |   50     |
| **3**       |   26    |   50     |   110    |   194    |   110    |
| **4**       |   26    |   110    |   194    |   302    |   194    |
| **5**       |   26    |   194    |   302    |   434    |   302    |
| **6**       |   50    |   302    |   434    |   590    |   434    |
| **7**       |   110   |   434    |   590    |   770    |   590    |
:::

各区域之间的分界值均经过优化，且已为所有原子确定。ORCA 中的 AngularGrid 标志用于选择其中一种方案。

(sec:essentialelements.numericalintegration.radgrid)=
## 径向网格方案

给定原子的径向点数（$n_r$）由 Krack 和 Köster 最早提出的下式确定：

$$n_r = (15 \times \varepsilon - 40) + b \times ROW$$

其中，$\varepsilon$ 在 ORCA 中称为该网格的 IntAcc，b 为任意数，ROW 表示该原子在周期表中所属的周期。原公式将 $b$ 设为 $5$，这里则对其进行了优化，取值随上述 AngularGrid 方案略有变化。

与旧网格方案一样，IntAcc 每增加 $1$，原子网格就增加 $15$ 个径向点。针对每种角向网格优化得到的 IntAcc 值如下：

(tab:intaccs)=
:::{table} 交换-相关网格和 COSX 网格优化后的 IntAcc 参数。

| AngularGrid | XC | COSX |
|:-----------------------------------------|:-------------------------------:|:---------------------------------:|
| **1**      |              4.004              |3.816|
| **2**      |              4.004              |4.020|
| **3**      |              4.159              |4.338|
| **4**      |              4.388              |4.871|
| **5**      |              4.629              |4.871|
| **6**      |              4.959              |4.871|
| **7**      |              4.959              |4.871|

:::

确定径向点数 $n_r$ 后，再通过 Gauss–Chebyshev 求积和 Treutler 与 Ahlrichs 提出的 M3 映射构建实际的径向网格：

$$r = \frac{\xi}{ln 2} ln \frac{2}{1-x}$$

其中 $-1 \le x \le 1$，格点的中点（$x=0$）对应的径向坐标为 $\xi$。各类原子的 $\xi$ 参数也分别经过优化。

(sec:essentialelements.numericalintegration.defgrid)=
## DEFGRID 格点方案

基于上述定义，下面给出各 DEFGRID 方案的 AngularGrid 和 IntAcc 设置，两者分别确定原子网格的角向和径向部分。详见文献 {cite}`Helmich-Paris2021a`。

(tab:defgrids)=
:::{table} ORCA 各计算环节使用的角向网格方案。XC 与 COSX 网格以斜杠分隔，多种 COSX 网格方案以逗号分隔。

| 网格名称    | SCF         | TD-DFT | CP-SCF | MP2 梯度 | MP2 二阶导数 |
|:-------------|:-----------:|:------:|:------:|:--------:|:----------:|
| **DEFGRID1** | 3 / 1, 1, 2 | 1 / 1  | 1 / 1  | 3        | 1          |
| **DEFGRID2** | 4 / 1, 2, 3 | 1 / 1  | 1 / 1  | 4        | 4          |
| **DEFGRID3** | 6 / 2, 3, 4 | 3 / 2  | 3 / 2  | 5        | 4          |
:::

注：TD-DFT 和 CP-SCF 的 XC 网格与 COSX 网格分别采用 3.467 和 3.067 作为 IntAcc，取代默认值。这些计算允许使用较小的 IntAcc 值，从而提高整体计算速度。

例如，由 {numref}`tab:defgrids` 可见，SCF 的默认 XC 网格现采用 AngularGrid 4（计算结束时不再额外积分）。COSX 默认采用 1,2,3 网格方案，其中第三个 COSX 网格用于在 SCF 收敛后更新能量，也用于计算梯度。

(sec:essentialelements.numericalintegration.detailsandoptions)=
## 其他细节与选项

**新的自适应裁剪方案。** 当前裁剪方案在靠近原子核及远离成键区的位置使用较稀疏的网格。但如果基组包含靠近原子核的极化函数或弥散高斯函数，这样的网格可能不够精细。

为改善上述情形下的网格，ORCA 现在默认采用自适应裁剪方案。该方案通过分析位置算符的期望值 $\langle \hat r  \rangle$，识别芯层极化、弥散函数及径向变化陡峭的基组轨道，并相应调整网格。在这些情况下，网格点数可能增加 10–20%，但结果会显著改善。要使用非自适应方案，只需设置 %METHOD GRIDPRUNING OLDPRUNING END。要完全取消网格裁剪，请将 GRIDPRUNING 设为 UNPRUNED。

**更简单的 Gauss–Legendre 角向网格。** 将 AngularGrid 设为 $0$，即可按 Treutler 和 Ahlrichs 的建议 {cite}`treutler1994chem`，构建 Gauss–Legendre 角向网格以替代 Lebedev 网格。$\theta$ 方向的点数默认为 $0.4 n_r$，$\phi$ 方向的点数则按避免网格点在两极附近过密的原则选取。

这类网格的效率通常低于 Lebedev 网格，但适用于需要构建极大网格的特定应用。

**SpecialGrid 选项。** 有时只需提高某些特定原子的积分精度，无须加密整个网格。ORCA 提供了一种简单的方法，可提高少数原子的径向积分精度，其余原子仍采用原先选定的网格。

```orca
%METHOD
   # a maximum of 64 assignments can be made
   #  in = 0 : no changes are made
   #  in > 0 : the grid will be changed for all atoms with
   #           atomic number=in to IntAcc=an
   #  in < 0 : only the specific n'th atom will have its
   #           IntAcc value changed to an
   SpecialGridAtoms  i1, i2, i3,...,in;
   SpecialGridIntAcc a1,a2,a3,...,an;
END
```

注：从 ORCA 5.0 起，除非有非常特殊的原因，通常无须使用此选项。构建网格时已考虑所用基组，必要时会自动扩展网格。

(sec:essentialelements.numericalintegration.SCFkeys)=
## SCF 网格关键词列表

下面完整列出 SCF 网格选项，包括 XC 积分专用关键词、COSX 积分专用关键词，以及适用于所有网格的通用关键词：

```orca
%METHOD
# XC grids
AngularGrid    1    #Lebedev50
               2    #Lebedev110
               3    #Lebedev194
               4    #Lebedev302
               5    #Lebedev434 
               6    #Lebedev590 
               7    #Lebedev770 
               0    #SimpleGrid 
IntAcc         5.0  # determines no. of radial points

# COSX grids
AngularGridX   1,1,2,4,5    # the first three are used in the SCF
                            # the 4th in the MP2 gradient and
                            # the 5th for MP2 second derivatives
IntAccX        3.56,-1,4.5  # if a -1 is given, the default IntAcc is used.

# General
NThetaMax      0.4          # only for AngularGrid=0, multiplier for nr
GridPruning    Unpruned     # no Pruning
               OldPruning   # the old pruning
               Adaptive     # default (and recommended)
HGridReduced   true         # Reduce grids for H and He by one
                            # unit (default and recommended)
BFCut          1e-10        # basis fcn. cut. Is adjusted according to
                            # convergence tolerances
WeightCut      1e-14        # grid weight cut. default: 1e-14
END
```

(sec:essentialelements.numericalintegration.gridothers)=
## 更改 TD-DFT、CP-SCF 和 Hessian 矩阵计算的网格

**TD-DFT。** CIS 或 TD-DFT 使用的网格可在各自的输入块中更改：

```orca
%TDDFT  # or %CIS, they are equivalent
  # XC grids
  IntAccXC 3.467
  GridXC   1

  #COSX grids
  IntAccX  3.076
  GridX    1
END
```

**CP-SCF。** CP-SCF 网格可在 %METHOD 块中更改：

```orca
%METHOD 
  # XC grids
  Z_IntAccXC  3.467
  Z_GridXC    1

  #COSX grids
  Z_IntAccX   3.076
  Z_GridX     1
  Z_GridX_RHS 2
END
```

注：Z_Grid_RHS 仅用于 MP2，此处数值的含义不同。它指定从 SCF 所用的 COSX 网格中选取哪一个，而非指定 AngularGrid 方案。默认使用第二个 COSX 网格。

**Hessian 矩阵。** 计算 Hessian 矩阵中 DFT 项所用的 XC 网格会自动设为比 SCF 网格高一级。我们发现，由于涉及二阶导数项，此处使用稍精细的 XC 网格效果更好。COSX 网格可自由更改：

```orca
%FREQ 
  HessGridX = 2,2,2,2
END
```

这四个数分别对应 Hessian 矩阵计算中 COSX 的各项用途，详见 {ref}`sec:structurereactivity.frequencies`。

**非局域泛函（VV10 等）。** 默认的非局域网格由 AngularGrid 2 定义，通常不建议更改。如需更改，可使用以下设置：

```orca
%METHOD
  # non-local grids
  VdwAngularGrid    2        # same scheme as the SCF ones
  VdWIntAcc         5.0      # determines no. of radial points
  VdwGridPruning    Adaptive # default
  VdwDistTCut       10       # cutoff distance between grid points, in angstroem
END
```

(sec:essentialelements.numericalintegration.whenchangedefault)=
## 何时需要更改默认格点？

一般而言，默认网格引入的误差较小，对大多数应用而言可以接受。使用默认的 !DEFGRID2 在 GMTNK55 测试集上进行基准测试时，我们发现 DFT 相对于参考网格的误差约为 $0.01 \pm 0.03$ kcal/mol，COSX 相对于解析积分的误差为 $0.05 \pm 0.10$ kcal/mol。我们还对几何结构、激发能和振动频率进行了基准测试，各项误差均较小。

不过，以下情形仍可能需要更精细的格点：

-   需要确信能量误差低于 0.2 kcal/mol；

-   处理带大量负电荷的阴离子（$<-3$）；

-   研究十分微弱的分子间相互作用；

-   处理不寻常的电子结构；

-   处理大型共轭体系，如类石墨烯结构和大型多环芳香体系。

必要时可使用 !DEFGRID3。该方案采用很大的网格，设置较为保守，旨在覆盖上述几乎所有情形。相比之下，!DEFGRID1 的网格规模接近旧版 ORCA 的默认网格，但精度有所提高。
