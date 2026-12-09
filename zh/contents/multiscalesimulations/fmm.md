(sec:multiscalesimulations.fmm)=
# 快速多极子法
```{index} 快速多极子法, FMM
```

快速多极子法（FMM）提出于 20 世纪 80 年代 {cite}`Greengard1987`，旨在缩短大体系中双中心相互作用的计算时间。该算法使计算耗时随粒子（原子、点电荷等）数目 $N$ 的增长由二次关系 O($N^2$) 降至准线性关系 O($N\log(N)$)。它尤其适合难以忽略的长程相互作用，例如库仑相互作用（$1/r$）。库仑作用对任何体系都至关重要，但若直接计算，所需计算量随中心数的平方增长。

ORCA 使用 FMM 加速静电嵌入的 QMMM 计算，即 FMM-QMMM（参见 {ref}`sec:multiscalesimulations.qmmm-embedding`）。

(sec:multiscalesimulations.fmm.octree)=
## 八叉树的层级结构

关于该方法已有许多详尽且适合学习的文献，例如 {cite}`Anisimov2019` 和 {cite}`Helgaker2013`。以下只介绍主要参数。

算法通过划分空间对短程和长程相互作用分别加以处理，其中长程相互作用采用近似计算（见 {ref}`sec:multiscalesimulations.fmm`）。首先将整个体系置于一个立方盒中，然后逐层将每个盒子分为 8 个子盒（层级为 $\text{L}=0 \rightarrow \text{L}=\text{L}_{\text{max}}$），由此形成八叉树结构（见 {numref}`fig:multiscalesimulations.fmm.octree.division`）。

(fig:multiscalesimulations.fmm.octree.division)=
```{figure} ../../images/FMM_treeBoxes.*
将体系划分为多个盒子的二维示意图。
```

在最深层 $\text{L}=\text{L}_{\text{max}}$，可为每个盒子定义一层最近邻盒（NN），由它们产生近场（NF，即短程部分）。其余盒子产生的静电势定义为远场（FF，即长程部分）。

$$\begin{aligned}
\forall B \;\; ,\;\; \textbf{V}_B = \textbf{V}_B^{\textbf{NF}} + \textbf{V}_B^{\textbf{FF}}
\end{aligned}$$ (eqn:multiscalesimulations.fmm.octree.boxpotential)

如 {numref}`fig:multiscalesimulations.fmm.octree.division` 所示，远场区域可进一步划分为局部远场区（LFF，绿色）和远端远场区（RFF，灰色），从而在不同层级之间建立递推关系：

$$\begin{aligned}
\forall B \;\; \textbf{V}_B^{\textbf{FF}} &= \textbf{V}_B^{{\textbf{LFF}}} + \textbf{V}_B^{\textbf{RFF}} \\
&= \textbf{V}_B^{{\textbf{LFF}}} + \textbf{W}_{\mathrm{Parent}(B)\rightarrow B}^{T} \textbf{V}_{\mathrm{Parent}(B)}^{\textbf{FF}}
\end{aligned}$$ (eqn:multiscalesimulations.fmm.octree.ffrecursion)

LFF 包括位于父盒近场内、但位于相应子盒近场之外的盒子，最多有 189 个。RFF 势则来自盒 $B$ 的父盒远场区域内的盒子。因此，每一层只需计算 LFF 项，其余部分可由父盒传递下来。

层数 $\text{L}_{\text{max}}$ 可在输入中通过 `FMMQMMM_Levels` 直接指定，也可根据 `FMMQMMM_BoxDimInp` 给出的盒子尺寸推算。该尺寸指最深层 $\text{L}_{\text{max}}$ 的盒子边长。推荐采用第二种方式（默认），边长取约 9.0 Bohr（`FMMQMMM_BoxDimInp 9.0`）。如果 `FMMQMMM_DoBoxDimOpt` 设为 `true`（默认），则在保持 $\text{L}_{\text{max}}$ 不变的前提下尽量减小盒子尺寸，以兼顾算法的精度与效率。

```orca
%method
  DoFMMQMMM            true  # turn on the use of the FMM
  FMMQMMM_BoxDimInp     9.0  # upper boundary to set up the dimension (in Bohr)
  FMMQMMM_DoBoxDimOpt  true  # optimize the box dimension
end
```

$\text{L}_{\text{max}}$ 越大，盒子越多：当 $\text{L}=2$ 时只有 64 个盒子，而 $\text{L}=6$ 时程序将生成超过 200,000 个盒子（$8^6$）。当 $\text{L}_{\text{max}} \geq 7$ 时，盒子超过 200 万个。此时可能出现内存问题，应确保有足够的可用内存（见 {ref}`sec:essentials.memory`）。

<!---
对于特别致密的体系，可将最深层 $\text{L}_{\text{max}}$ 的盒子尺寸减半以提高效率。类似地，若体系中的粒子分布稀疏，则可将最深层 $\text{L}_{\text{max}}$ 的输入盒子尺寸设为 18.0 Bohr。
-->

(sec:multiscalesimulations.fmm.ff)=
(sec:multiscalesimulations.fmm.farfield)=
## 远场相互作用的近似

在以 O(0,0,0) 为原点的空间中，令 P（$\textbf{r}_P$）为某一电荷分布（例如高斯函数的重叠分布或一组点电荷）的中心。在 P 附近取一点 A，记作 A = (q$_A$; $\textbf{r}_A$)。若为点电荷，q$_A$ 表示其电荷量；若考虑高斯重叠分布，则 q$_A = -1$。在后一种情形下，该电荷即电子的电荷，电子相对于高斯重叠分布中心的位置为 $\textbf{r}_{AP} = \textbf{r}_A - \textbf{r}_P$。同理，设 Q（$\textbf{r}_Q$）为另一电荷分布的中心，B 为 Q 附近的一点，B = (q$_B$; $\textbf{r}_B$)。记 $\textbf{r}_{QP} = \textbf{r}_Q - \textbf{r}_P$。

A 与 B 之间的库仑相互作用可表示为：

$$\begin{aligned}
U_{AB} = f\Big( \frac{1}{|\textbf{r}_A-\textbf{r}_B|} \Big)
\end{aligned}$$ (eqn:multiscalesimulations.fmm.farfield.coulombinteraction)

算法的名称源于远场相互作用的求法：对 $\frac{1}{|\textbf{r}_A-\textbf{r}_B|}$ 项作多极展开，得到

$$\begin{aligned}
\frac{1}{|\textbf{r}_A-\textbf{r}_B|} = \sum_{l=0}^{\infty} \sum^{l}_{m=-l} \sum_{j=0}^{\infty} \sum^{j}_{k=-j} (-1)^j R_{l,m}(\textbf{r}_{AP}) I_{l+j,m+k}(\textbf{r}_{QP}) R_{j,k}(\textbf{r}_{BQ})
\end{aligned}$$ (eqn:multiscalesimulations.fmm.farfield.multipoleexpansion)

该级数仅当两个中心相距足够远时才收敛，因此必须单独处理近场层。$R_{l,m}$ 与 $I_{l,m}$ 分别为经缩放的正则和非正则实心球谐函数 {cite}`Perez1996`：

$$\begin{aligned}
R_{l,m}(\textbf{r}) &= \frac{1}{\sqrt{(l-m)!(l+m)!}} \textbf{r}^{l} \sqrt{\frac{4\pi}{2l+1}} Y_{l,m}(\textbf{r}) \\
I_{l,m}(\textbf{r}) &= \sqrt{(l-m)!(l+m)!} \frac{1}{\textbf{r}^{l+1}} \sqrt{\frac{4\pi}{2l+1}} Y_{l,m}(\textbf{r})
\end{aligned}$$ (eqn:multiscalesimulations.fmm.farfield.scaledharmonics)

$Y_{l,m}$ 是角量子数为 $l$、磁量子数为 $m$ 的球谐函数。公式推导详见 {cite}`Anisimov2019`。

现在可引入电荷分布 $\textbf{Q}(\textbf{r},P)$ 以 P（$\textbf{r}_P$）为中心的多极展开：

$$\begin{aligned}
\textbf{Q}(\textbf{r},P) = f\Big(\sum_{l=0}^{\infty} \sum^{l}_{m=-l} R_{l,m}(\textbf{r}-\textbf{r}_P) \Big)
\end{aligned}$$ (eqn:multiscalesimulations.fmm.farfield.multipoledefinition)

在实际计算中，展开截断为：

$$\begin{aligned}
\textbf{Q}(\textbf{r},P) \approx f\Big(\sum_{l=0}^{{MAM}} \sum^{l}_{m=-l} R_{l,m}(\textbf{r}-\textbf{r}_P) \Big)
\end{aligned}$$ (eqn:multiscalesimulations.fmm.farfield.truncatedmultipole)

$\textbf{Q}$ 是一个向量，其分量 $Q_{l,m}$ 由一对指标（$l$，$m$）确定。对于点电荷 A（q$_A$，$\textbf{r}$），有

$$\begin{aligned}
Q_{l,m}^{A}(\textbf{r},P) = q_A \times R_{l,m}(\textbf{r}-\textbf{r}_P)
\end{aligned}$$ (eqn:multiscalesimulations.fmm.farfield.pointcharge)

对于高斯重叠分布 $\braket{\mu|\nu}$，则有

$$\begin{aligned}
Q_{l,m}^{\mu\nu}(\textbf{r},P) &= \bra{\mu}R_{l,m}(\textbf{r}-\textbf{r}_P)\ket{\nu} \\
&= \int \mu(\textbf{r}') R_{l,m}(\textbf{r}-\textbf{r}_P) \nu(\textbf{r}') \, d\textbf{r}'
\end{aligned}$$ (eqn:multiscalesimulations.fmm.farfield.gaussianoverlap)

因此，在远场中，以 $\textbf{r}_B$ 为中心的高斯重叠分布 $\braket{\mu|\nu}$ 与点电荷 A（q$_A$，$\textbf{r}_A$）之间的静电相互作用可用下式近似：

$$\begin{aligned}
\frac{\int q_A \, \mu(\textbf{r}) \nu(\textbf{r}) \, d\textbf{r}}{|\textbf{r}_A-\textbf{r}_B|} \approx \textbf{Q}^{\mu\nu}(\textbf{r}_B,P') \, \textbf{I}(\textbf{r}_{PP'}) \, \textbf{Q}^{A}(\textbf{r}_A,P)
\end{aligned}$$ (eqn:multiscalesimulations.fmm.farfield.interactionapprox)

其中 $P$ 和 $P'$ 是各自的多极展开中心，$\textbf{I}$ 为相互作用矩阵。

展开的截断参数 MAM 是所用缩放实心球谐函数的最大角动量。在本实现中，嵌入点电荷和 QM 部分的高斯重叠分布采用相同的截断阶数，可通过 `FMMQMMM_MAM` 设置。推荐使用 `FMMQMMM_MAM = 20`，以达到约 0.0001 Ha 的精度。取较低的 `MAM = 15` 时，通常可达到 mHa 精度（0.63 kcal mol$^{-1}$）。由于精度依赖于体系，建议先取 `MAM = 20`，再检查降至 15 后结果的变化。MAM 可取 1–25。

```orca
%method
  DoFMMQMMM             true  # turn on the use of the FMM
  FMMQMMM_MAM             20  # default maximum angular momentum
end
```

(sec:multiscalesimulations.fmm.vfmm)=
## 超快速多极子法（VFMM）
```{index} 超快速多极子法, VFMM
```

由于各层之间采用递推，每一层只需计算与 LFF 盒子的相互作用，就能构建盒子中心处的远场。因此，求取 $V^{\mathrm{LFF}}$ 成为算法的瓶颈。为加速这一步，可对 LFF 区域中不同盒子采用不同的 MAM 截断阶数。该选项 `FMMQMMM_DoVFMM` 默认开启。当 MAM 小于 15 时应关闭，因为此时它对精度的影响过大，而效率提升有限。

```orca
%method
  DoFMMQMMM             true  # turn on the use of the FMM
  FMMQMMM_DoVFMM        true  # use the Very Fast Multipole Method
end
```

(sec:multiscalesimulations.fmm.reco)=
## 推荐输入

采用静电嵌入时，如果体系含有超过 10,000 个点电荷（ECM）或 MM 原子（QMMM），建议启用 FMM 以加快静电势计算。不过，若使用超过 24 个处理器进行高度并行计算，且嵌入区较小，启用 FMM 的影响可能微乎其微。

:::{caution}
`FMM-QMMM` 不能替代 `QMMM` 关键词。
:::

两个主要可调量是多极展开的截断参数 MAM 和最深层（$\text{L}_{\text{max}}$）的盒子尺寸。在关键词行指定 `FMM-QMMM` 可直接采用推荐的默认参数，也可在 `%method` 块中设置相应参数：

```orca
# keyword line
! FMM-QMMM

# or through the %method block

%method
  DoFMMQMMM            true  # turn on the use of the FMM
  UseFMMQMMM           true  # turn on the use of the FMM
  # parameters:
  FMMQMMM_DoVFMM       true  # use the Very Fast Multipole Method
  FMMQMMM_MAM            20  # maximum angular momentum
  FMMQMMM_Levels          0  # number of levels set to 0; will be set automatically
                            # by box dimension
  FMMQMMM_BoxDimInp     9.0  # upper boundary to set up the dimension (in Bohr)
  FMMQMMM_DoBoxDimOpt  true  # optimize the box dimension
end
```

程序默认在输出中列出算法实际采用的参数。建议在最初几次计算时检查这些参数：

```orca
----------------------
SHARK INTEGRAL PACKAGE
----------------------

[...]

Use FMM for one center integrals with PCs

- - - - - - - FMM PARAMETERS- - - - - - - 
num PCs              75894
VFMM                  USED
MAM                   20
Input box dim        9.000
Refined box dim      5.197
Tree depth/levels      6
- - - - - - - - - - - - - - - - - - - - - 
```

可通过修改相应的输出选项来关闭此项输出。

```orca
%method
  FMMQMMM_Printing 1  # remove FMM PARAMETERS printing; default value is 2
end
```

(sec:multiscalesimulations.fmm.example)=
## 示例

在关键词行调用推荐的 FMM 参数：

```orca
! QMMM wB97X-D3BJ RIJCOSX FMM-QMMM

%qmmm
  ORCAFFFilename "file.prms"
  Embedding Electrostatic
  ChargeAlteration CS
  QMAtoms {2016:2026} end
end

*pdbfile 0 1 file.pdb
```

将 MAM 从 20（关键词行采用的值）改为 15，并使用 5 层：

```orca
! QMMM wB97X-D3BJ RIJCOSX

%method
  DoFMMQMMM             true  # turn on the use of the FMM
  UseFMMQMMM            true  # turn on the use of the FMM
  # parameters:
  FMMQMMM_DoVFMM        true  # use the Very Fast Multipole Method
  FMMQMMM_MAM             15  # maximum angular momentum
  FMMQMMM_Levels           5  # number of levels
end

%qmmm
  ORCAFFFilename "file.prms"
  Embedding Electrostatic
  ChargeAlteration CS
  QMAtoms {2016:2026} end
end

*pdbfile 0 1 file.pdb
```

指定盒子尺寸，不对其进行优化：

```orca
! QMMM wB97X-D3BJ RIJCOSX

%method
  DoFMMQMMM             true  # turn on the use of the FMM
  UseFMMQMMM            true  # turn on the use of the FMM
  # parameters:
  FMMQMMM_DoVFMM        true  # use the Very Fast Multipole Method
  FMMQMMM_MAM             15  # maximum angular momentum
  FMMQMMM_Levels           0  # number of levels
  FMMQMMM_BoxDimInp      9.0  # upper boundary to set up the dimension (in Bohr)
  FMMQMMM_DoBoxDimOpt   false # do not optimize the box dimension
end

%qmmm
  ORCAFFFilename "file.prms"
  Embedding Electrostatic
  ChargeAlteration CS
  QMAtoms {2016:2026} end
end

*pdbfile 0 1 file.pdb
```

指定盒子尺寸并要求优化：

```orca
! QMMM wB97X-D3BJ RIJCOSX

%method
  DoFMMQMMM             true  # turn on the use of the FMM
  UseFMMQMMM            true  # turn on the use of the FMM
  # parameters:
  FMMQMMM_DoVFMM        true  # use the Very Fast Multipole Method
  FMMQMMM_MAM             15  # maximum angular momentum
  FMMQMMM_Levels           0  # number of levels
  FMMQMMM_BoxDimInp      9.0  # upper boundary to set up the dimension (in Bohr)
  FMMQMMM_DoBoxDimOpt   true  # optimize the box dimension
end

%qmmm
  ORCAFFFilename "file.prms"
  Embedding Electrostatic
  ChargeAlteration CS
  QMAtoms {2016:2026} end
end

*pdbfile 0 1 file.pdb
```

(sec:multiscalesimulations.fmm.keywords)=
## 关键词

FMM 的简单输入关键词见 {numref}`tab:multiscalesimulations.fmm.keywords.simple`，主要的 `%method` 块选项汇总于 {numref}`tab:multiscalesimulations.fmm.keywords.block`。

:::{tabularcolumns} \Y{0.26}\Y{0.74}
:::
(tab:multiscalesimulations.fmm.keywords.simple)=
:::{flat-table} 快速多极子法的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `FMM-QMMM`
  - 启用静电嵌入计算的推荐 FMM 设置。此关键词不能替代 `QMMM`。

:::

:::{tabularcolumns} \Y{0.30}\Y{0.20}\Y{0.50}
:::
(tab:multiscalesimulations.fmm.keywords.block)=
:::{flat-table} 快速多极子法的 `%method` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `DoFMMQMMM`
  - `true`/`false`
  - 在静电嵌入计算中启用或关闭 FMM

* - `UseFMMQMMM`
  - `true`/`false`
  - 在静电嵌入计算中启用或关闭 FMM 的另一种开关

* - `FMMQMMM_DoVFMM`
  - `true`/`false`
  - 启用超快速多极子法（VFMM）。默认为 `true`；当 `MAM < 15` 时通常应关闭

* - `FMMQMMM_MAM`
  - `<int>`
  - 多极展开的最大角动量。可取 1–25，推荐值（也是默认值）为 `20`

* - `FMMQMMM_Levels`
  - `<int>`
  - 八叉树的层数。取 `0` 表示根据盒子尺寸自动确定层数

* - `FMMQMMM_BoxDimInp`
  - `<real>`
  - 用于确定最深层盒子尺寸的上限，单位为 Bohr。推荐取约 `9.0`

* - `FMMQMMM_DoBoxDimOpt`
  - `true`/`false`
  - 在保持 $\text{L}_{\text{max}}$ 不变的前提下优化盒子尺寸。默认为 `true`

* - `FMMQMMM_Printing`
  - `1`
  - 不在输出中打印 `FMM PARAMETERS`

* -
  - `2`
  - 默认输出级别，在输出中打印 `FMM PARAMETERS` 块

:::
