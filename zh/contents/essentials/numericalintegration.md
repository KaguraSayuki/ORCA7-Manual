(sec:essentials.numericalintegration)=
```{index} 数值积分, 格点
```
# 数值积分格点

许多量子化学方法（例如常规 DFT）都在预设格点上进行数值积分。通常采用 Becke 方法将各原子的格点组合成分子格点。每个原子的格点依据针对该原子优化的参数构建，由分别定义的角向和径向两部分组成。

从 5.0 版开始，ORCA 使用新的数值求积方案 [DEFGRIDs](sec:essentials.numericalintegration.defgrid)。它沿用了旧格点的基本思想，但采用机器学习方法并辅以最终的手动优化，为周期表前 6 个周期的所有原子确定了最优参数，再据此外推第 7 周期的参数。详见文献 {cite}`Helmich-Paris2021a`。我们还发现，[COSX](sec:essentials.ri.rijcosx) 和 DFT 对格点的总体要求不同，因此分别优化了这两类格点。

以下各节介绍 DEFGRIDs 的基本原理及其构建方法。

:::{tip}
某些 DFT 泛函，如 Minnesota 系列（M06-2X、M06 等）或 SCAN 系列，对数值积分格点的选择更为敏感。{cite}`lehtola2022numstab`。
:::

(sec:essentials.numericalintegration.anggrid)=
```{index} 角向格点
```
## 角向格点

角向格点决定用于描述球面对称性的格点数。最常用的方案是不同阶数的 Lebedev 格点，可通过 `%method` 块中的 `AngularGrid` 变量控制。未剪枝的各个 `AngularGrid` 取值与 Lebedev 格点的对应关系列于下方。也可通过 `AngularGrid 0` 选择 Treutler 和 Ahlrich 提出的较简单的 Gauss-Legendre 角向格点 {cite}`treutler1994chem`。该格点默认取 $0.4 n_r$ 个 $\theta$ 方向的点，$\phi$ 方向的点数则按避免两极附近格点过密的原则选取。Gauss-Legendre 格点的效率通常低于 Lebedev 格点，但在特定应用需要构建极大格点集时很有用。

:::{important}
ORCA 默认通过格点剪枝提高积分效率。因此，在默认设置下，`AngularGrid` 标志的数值表示相应的角向格点方案，详见 {numref}`sec:essentials.numericalintegration.gridpruning`。
:::

```orca
%method
# XC angular grids
  AngularGrid   1    #Lebedev50
                2    #Lebedev110
                3    #Lebedev194
                4    #Lebedev302
                5    #Lebedev434 
                6    #Lebedev590 
                7    #Lebedev770 
                0    #SimpleGrid
end
```

对于 COSX，可通过 `AngularGridX` 指定角向格点，其后依次列出所用的各套角向格点。

```orca
%method
  # COSX angular grids
  AngularGridX   1,1,2,4,5  # the first three are used in the SCF
                            # the 4th in the MP2 gradient and
                            # the 5th for MP2 second derivatives
end
```

(sec:essentials.numericalintegration.radgrid)=
```{index} 径向格点方案
```
## 径向格点

给定原子的径向格点数（$n_r$）按 Krack 和 Köster 最先提出的方程确定：

$$ 
n_r = (15 \times \varepsilon - 40) + b \times ROW
$$ (eqn:essentials.numericalintegration.radgrid.nr)

其中，$\varepsilon$ 在 ORCA 中称为该格点的 `IntAcc`，$b$ 为可调数值，`ROW` 表示该原子所属元素在周期表中的周期数。原始公式将 $b$ 设为 $5$，这里则对其作了优化，其值随上述 `AngularGrid` 方案略有变化。

```orca
%method
  # XC radial grids
  IntAcc  5  
end
```

与旧格点方案一样，`IntAcc` 每增加 $1$，各原子的径向格点数就增加 $15$。下表列出针对各角向格点优化的 `IntAcc` 值：

:::{tabularcolumns} \Y{0.34}\Y{0.33}\Y{0.33}
:::
(tab:essentials.numericalintegration.radgrid.intacc)=
:::{flat-table} 针对交换–相关格点和 COSX 格点优化的 `IntAcc` 参数。
:header-rows: 1
:class: footnotesize

* - AngularGrid
  - XC
  - COSX

* - **1**
  - 4.004
  - 3.816

* - **2**
  - 4.004
  - 4.020

* - **3**
  - 4.159
  - 4.338

* - **4**
  - 4.388
  - 4.871

* - **5**
  - 4.629
  - 4.871

* - **6**
  - 4.959
  - 4.871

* - **7**
  - 4.959
  - 4.871

:::

确定径向点数 $n_r$ 后，对 Gauss-Chebyshev 求积节点施加 Treutler 和 Ahlrich 的 M3 映射，即可得到实际的径向格点：

$$ 
r = \frac{\xi}{\ln 2} \ln \frac{2}{1-x}
$$ (eqn:essentials.numericalintegration.radgrid.mapping)

其中 $-1 \le x \le 1$，格点的中点（$x=0$）对应的径向坐标为 $\xi$。各类原子的 $\xi$ 参数也分别经过优化。

对于 COSX，可通过 `IntAccX` 及其后的数值列表控制径向格点数。

```orca
%method
  # COSX radial grids
  IntAccX        3.56,-1,4.5,-1,-1  # if a -1 is given, the default IntAcc is used.
                                    # the first three are used in the SCF
                                    # the 4th in the MP2 gradient and
                                    # the 5th for MP2 second derivatives
end
```

(sec:essentials.numericalintegration.gridpruning)=
```{index} 格点剪枝
```
## 格点剪枝

大多数方案采用格点剪枝，在重要区域之外减少积分点，无需在整个原子上都使用同一套角向格点。ORCA 最基本的剪枝方案将原子格点划分为五个区域，各区采用的 Lebedev 格点数如下：

:::{tabularcolumns} \Y{0.18}\Y{0.164}\Y{0.164}\Y{0.164}\Y{0.164}\Y{0.164}
:::
(tab:essentials.numericalintegration.gridpruning.regions)=
:::{flat-table} ORCA 使用的角向格点方案。表中数值表示各区域采用的 Lebedev 格点数。
:header-rows: 1
:class: footnotesize

* - AngularGrid
  - 区域 1
  - 区域 2
  - 区域 3
  - 区域 4
  - 区域 5

* - **1**
  - 14
  - 26
  - 50
  - 50
  - 26

* - **2**
  - 14
  - 26
  - 50
  - 110
  - 50

* - **3**
  - 26
  - 50
  - 110
  - 194
  - 110

* - **4**
  - 26
  - 110
  - 194
  - 302
  - 194

* - **5**
  - 26
  - 194
  - 302
  - 434
  - 302

* - **6**
  - 50
  - 302
  - 434
  - 590
  - 434

* - **7**
  - 110
  - 434
  - 590
  - 770
  - 590

:::

各区域间的分界值已对所有原子分别优化并确定。上述基本剪枝方法通过减少近核区以及远离成键区的格点数提高了效率，但若基组含近核极化函数或弥散高斯函数，这样的格点分布可能并不理想。因此，ORCA 默认采用自适应剪枝，在此类情况下自动改进格点。该方法通过分析位置算符的期望值 $\langle \hat r \rangle$ 识别芯层极化、弥散函数及径向变化陡峭的基组轨道，并据此调整格点。这时格点数可能增加 10–20%，但所得结果会明显改善。

格点剪枝可在 `%method` 块中控制。

```orca
%method
  GridPruning     Adaptive      # default (and recommended)
                  OldPruning    # the old pruning pre ORCA 5.0
                  Unpruned      # no Pruning
  HGridReduced    true          # Reduce grids for H and He by one
                                # unit (default and recommended)
  BFCut           1e-10         # basis fcn. cut. Is adjusted according to
                                # convergence tolerances
  WeightCut       1e-14         # grid weight cut. default: 1e-14
end
```


(sec:essentials.numericalintegration.furtheroptions)=
```{index} 数值积分细节与选项
```
## 其他选项

还有一些选项可以修改默认格点设置。不过，ORCA 会根据体系及方法的具体要求自适应调整格点，通常无需手动修改。

(sec:essentials.numericalintegration.furtheroptions.specialgrid)=
```{index} SpecialGrid 选项
```
### `SpecialGrid`

有时只有少数原子需要更高的积分精度，无需整体加密格点。ORCA 提供基本的 `SpecialGrid` 设置，可单独提高这些原子的径向积分精度，其余原子仍采用已选定的格点。

```orca
%method
  # a maximum of 64 assignments can be made
  #  in = 0 : no changes are made
  #  in > 0 : the grid will be changed for all atoms with
  #           atomic number=in to IntAcc=an
  #  in < 0 : only the specific n'th atom will have its
  #           IntAcc value changed to an
  SpecialGridAtoms  i1, i2, i3,..., in;
  SpecialGridIntAcc a1, a2, a3,..., an;
end
```

:::{note}
从 ORCA 5.0 起，除非有非常具体的理由，通常无需使用此选项。程序构建格点时已将基组考虑在内，并会按需自动扩展格点。
:::

(sec:essentials.numericalintegration.gridothers)=
```{index} TD-DFT, CP-SCF, Hessian 矩阵格点
```
## 特定方法的格点控制

对于 TD-DFT、CP-SCF 或 Hessian 矩阵计算等方法，格点可在相应的输入块中或通过专用关键词控制。

(sec:essentials.numericalintegration.gridothers.tddft)=
### TD-DFT 和 CIS 的格点选项

CIS 或 TD-DFT 所用的格点可以在各自的输入块中更改：

```orca
%tddft  # or %cis, they are equivalent
  # XC grids
  IntAccXC 3.467
  GridXC   1

  # COSX grids
  IntAccX  3.076
  GridX    1
end
```

(sec:essentials.numericalintegration.gridothers.cpscf)=
### CP-SCF 的格点选项

CP-SCF 的格点在 `%method` 块中修改：

```orca
%method
  # XC grids
  Z_IntAccXC  3.467
  Z_GridXC    1

  # COSX grids
  Z_IntAccX   3.076
  Z_GridX     1
  Z_GridX_RHS 2
end
```

:::{note}
`Z_GridX_RHS` 仅用于 MP2，其数值在此具有不同的含义：它指定从 SCF 使用的 COSX 格点中选择哪一套，而非指定 `AngularGrid` 方案。默认选择第二套 COSX 格点。
:::

(sec:essentials.numericalintegration.gridothers.hessian)=
### Hessian 矩阵的格点选项

计算 Hessian 矩阵中 DFT 项的 XC 格点自动设为比 SCF 格点高一级。由于涉及二阶导数项，我们发现此处使用略密的 XC 格点效果更好。COSX 格点可自由更改：

```orca
%freq
  HessGridX = 2,2,2,2
end
```

这四个数分别对应 Hessian 矩阵计算中 COSX 的各项用途，详见 {ref}`sec:structurereactivity.frequencies`。

(sec:essentials.numericalintegration.gridothers.nonlocal)=
### 非局域泛函的格点选项

默认非局域格点（用于 VV10 等泛函）由 `AngularGrid 2` 定义，建议保留该设置。如需调整，可使用以下设置：

```orca
%method
  # non-local grids
  VdwAngularGrid  2         # same scheme as the SCF ones
  VdwIntAcc       5.0       # determines no. of radial points
  VdwGridPruning  Adaptive  # default
  VdwDistTCut     10        # cutoff distance between grid points, in angstroem
end
```


(sec:essentials.numericalintegration.defgrid)=
```{index} DEFGRID
```
## DEFGRID 格点方案

DEFGRID 是 ORCA 中最新的格点方案。与旧方案相比，其主要优势是在格点数相同的情况下，精度和稳健性均显著提高。{cite}`Helmich-Paris2021a` 通过对能量、几何结构、频率、激发能和性质进行广泛测试，我们开发了三种新选项：`!DEFGRID1`、`!DEFGRID2` 和 `!DEFGRID3`。这些方案会自动设定计算中用到的全部格点。DEFGRID1 的表现大体相当于 ORCA 5.0 之前的默认设置，但更为稳健。DEFGRID2 是 ORCA 的默认设置，预计对各类应用均能将误差控制在足够低的水平。DEFGRID3 是开销较大的高质量格点方案，以极大规模的格点集为参照时，其结果已接近格点极限。作为参考选项，`!REFGRID` 会生成非常密、结果基本收敛的格点，但计算开销也大幅增加。

:::{note}
对于 TD-DFT 和 CP-SCF，XC 与 COSX 的 `IntAcc` 分别取 3.467 和 3.067，区别于常规默认值。这些计算允许采用较小的数值，从而提高整体速度。
:::

从 {numref}`tab:essentials.numericalintegration.defgrid` 可见，默认 SCF XC 格点现由 `AngularGrid 4` 定义，结束时不再额外执行一次最终积分。默认 COSX 使用 1,2,3 格点方案；其中第三套 COSX 格点用于 SCF 收敛后更新能量，以及计算梯度。


:::{tabularcolumns} \Y{0.24}\Y{0.15}\Y{0.15}\Y{0.15}\Y{0.16}
:::
(tab:essentials.numericalintegration.defgrid)=
:::{flat-table} `DEFGRID1`、`DEFGRID2`、`DEFGRID3` 和 `REFGRID` 的详细格点设置。
:header-rows: 1
:class: footnotesize

* * 设置项
  * DEFGRID1
  * DEFGRID2
  * DEFGRID3
  * REFGRID

* - {cspan}`4` **SCF:**

* * `GridPruning`
  * `Adaptive`
  * `Adaptive`
  * `Adaptive`
  * `Unpruned`

* * `HGridReduced`
  * `true`
  * `true`
  * `true`
  * `false`

* * `AngularGrid`
  * `3`
  * `4`
  * `6`
  * `7`

* * `IntAcc`
  * `-1`
  * `-1`
  * `-1`
  * `10`

* * `AngularGridX`
  * `1,1,2,3,1`
  * `1,2,3,4,2`
  * `2,3,4,4,3`
  * `7,7,7,7,7`

* * `IntAccX`
  * `-1,-1,-1,-1,-1`
  * `-1,-1,-1,-1,-1`
  * `-1,-1,-1,-1,-1`
  * `10,10,10,10,10`

* - {cspan}`4` **非局域项：**

* * `VdWGridPruning`
  * `Adaptive`
  * `Adaptive`
  * `Adaptive`
  * `Unpruned`

* * `VdwAngularGrid`
  * `1`
  * `2`
  * `3`
  * `7`

* * `VdwIntAcc`
  * `-1`
  * `-1`
  * `-1`
  * `10`

* - {cspan}`4` **TD-DFT & CIS:**

* * `GridX`
  * `1`
  * `1`
  * `2`
  * `7`

* * `IntAccX`
  * `3.067`
  * `3.067`
  * `3.067`
  * `10`

* * `GridXC`
  * `1`
  * `1`
  * `3`
  * `7`

* * `IntAccXC`
  * `3.467`
  * `3.467`
  * `3.467`
  * `10`

* - {cspan}`4` **CP-SCF:**

* * `Z_GridX`
  * `1`
  * `1`
  * `2`
  * `7`

* * `Z GridXC`
  * `1`
  * `1`
  * `3`
  * `7`

* * `Z_GridX_RHS`
  * `2`
  * `2`
  * `2`
  * `3`

* * `Z_IntAccX`
  * `3.067`
  * `3.067`
  * `3.067`
  * `10`

* * `Z_IntAccXC`
  * `3.467`
  * `3.467`
  * `3.467`
  * `10`

* - {cspan}`4` **Hessian 矩阵：**

* * `HessGridX`
  * `3,3,-1,3`
  * `2,2,-1,3`
  * `3,3,-1,3`
  * `3,3,3,3`
:::

(sec:essentials.numericalintegration.whenchangedefault)=
```{index} 默认格点选择
```
## 何时需要更改默认格点？

默认格点引入的误差通常很小，能满足大多数应用的需要。采用默认的 `!DEFGRID2` 对 GMTKN55 测试集进行基准测试后，我们得到的 DFT 误差（相对于参考格点）约为 $0.01 \pm 0.03$ kcal/mol，COSX 误差（相对于解析积分）为 $0.05 \pm 0.10$ kcal/mol。我们还对几何结构、激发能和频率进行了基准测试，各项误差均一贯较低。

不过，以下情形仍可能需要更精细的格点：

- 需要确信能量误差低于 0.2 kcal/mol；
- 处理带大量负电荷的阴离子（$<-3$）；
- 研究十分微弱的分子间相互作用；
- 处理不寻常的电子结构；
- 处理大型共轭体系，如类石墨烯结构和大型多环芳香体系。

必要时可使用 `!DEFGRID3`。它采用规模很大且较为保守的格点集，设计上涵盖上述几乎所有情形。`!DEFGRID1` 的格点规模则接近旧版 ORCA 的默认值，但精度仍有所提高。

(sec:essentials.numericalintegration.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.28}\Y{0.72}
:::
(tab:essentials.numericalintegration.keywords.simple)=
:::{flat-table} 数值积分格点的简单输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `DEFGRID1`
  - 选择 DEFGRID1 格点方案

* - `DEFGRID2`
  - 选择 DEFGRID2 格点方案（默认）

* - `DEFGRID3`
  - 选择 DEFGRID3 格点方案
:::

:::{tabularcolumns} \Y{0.28}\Y{0.22}\Y{0.50}
:::
(tab:essentials.numericalintegration.keywords.block)=
:::{flat-table} 数值积分格点的 `%method` 块输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - {cspan}`2` **XC 格点（`%method`）：**

* - `AngularGrid`
  - `0`
  - 使用简单的 Gauss-Legendre 角向格点

* -
  - `1`
  - 使用角向格点方案 1，即 Lebedev50

* -
  - `2`
  - 使用角向格点方案 2，即 Lebedev110

* -
  - `3`
  - 使用角向格点方案 3，即 Lebedev194

* -
  - `4`
  - 使用角向格点方案 4，即 Lebedev302

* -
  - `5`
  - 使用角向格点方案 5，即 Lebedev434

* -
  - `6`
  - 使用角向格点方案 6，即 Lebedev590

* -
  - `7`
  - 使用角向格点方案 7，即 Lebedev770

* - `IntAcc`
  - `5.0`
  - 控制径向格点数

* - {cspan}`2` **COSX 格点：**

* - `AngularGridX`
  - `1,1,2,4,5`
  - 定义 COSX 角向格点方案。前三套用于 SCF，第四套用于 MP2 梯度，第五套用于 MP2 二阶导数

* - `IntAccX`
  - `3.56,-1,4.5`
  - 定义 COSX 的 IntAcc 值。设为 `-1` 时采用默认值。

* - {cspan}`2` **通用选项：**

* - `NThetaMax`
  - `0.4`
  - `AngularGrid = 0` 时乘在 $n_r$ 上的系数

* - `GridPruning`
  - `Adaptive`
  - 使用自适应格点剪枝（默认）

* -
  - `OldPruning`
  - 使用旧格点剪枝方案

* -
  - `Unpruned`
  - 关闭格点剪枝

* - `HGridReduced`
  - `true`/`false`
  - 将 H 和 He 的格点降低一级。默认为 `true`（推荐）

* - `BFCut`
  - `1e-10`
  - 基函数截断阈值，按收敛容差调整

* - `WeightCut`
  - `1e-14`
  - 格点权重截断阈值

* - `SpecialGridAtoms`
  - `i1, i2, i3,...,in`
  - 指定采用特殊径向格点设置的原子。最多允许指定 64 项。`in = 0` 时不作更改。`in > 0` 时，对所有原子序数等于 `in` 的原子设置 `IntAcc = an`。`in < 0` 时，仅将指定的第 n 个原子的 `IntAcc` 改为 `an`。

* - `SpecialGridIntAcc`
  - `a1, a2, a3,...,an`
  - 定义相应的特殊 IntAcc 值

* - {cspan}`2` **CP-SCF:**

* - `Z_IntAccXC`
  - `3.467>`
  - CP-SCF 的 XC 径向积分精度 IntAcc

* - `Z_GridXC`
  - `1`
  - CP-SCF 的 XC 角向格点

* - `Z_IntAccX`
  - `3.076`
  - CP-SCF 的 COSX 径向积分精度 IntAcc

* - `Z_GridX`
  - `1`
  - CP-SCF 的 COSX 角向格点

* - `Z_GridX_RHS`
  - `2`
  - 在 MP2 相关计算中，指定方程右端使用哪一套 SCF COSX 格点

* - {cspan}`2` **非局域方法：**

* - `VdwAngularGrid`
  - `2`
  - 非局域泛函的角向格点方案

* - `VdwIntAcc`
  - `5.0`
  - 非局域泛函的径向格点精度

* - `VdwGridPruning`
  - `Adaptive`
  - 对非局域格点进行自适应剪枝（默认）

* - `VdwDistTCut`
  - `10`
  - 非局域格点之间的截断距离，单位为 Ångström

:::

:::{tabularcolumns} \Y{0.28}\Y{0.22}\Y{0.50}
:::
(tab:essentials.numericalintegration.keywords.freq)=
:::{flat-table} Hessian 矩阵计算中 COSX 格点的 `%freq` 块输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `HessGridX`
  - `2,2,2,2`
  - 定义 Hessian 矩阵计算所用的 COSX 格点

:::

:::{tabularcolumns} \Y{0.28}\Y{0.22}\Y{0.50}
:::
(tab:essentials.numericalintegration.keywords.tddftcis)=
:::{flat-table} 数值积分格点的 `%tddft` 和 `%cis` 块输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `IntAccXC`
  - `3.467`
  - `%tddft` 或 `%cis` 的 XC 径向积分精度 IntAcc

* - `GridXC`
  - `1`
  - `%tddft` 或 `%cis` 的 XC 角向格点

* - `IntAccX`
  - `3.076`
  - `%tddft` 或 `%cis` 的 COSX 径向积分精度 IntAcc

* - `GridX`
  - `1`
  - `%tddft` 或 `%cis` 的 COSX 角向格点

:::
