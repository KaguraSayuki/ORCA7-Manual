```{index} QMMM, ONIOM
```
(sec:multiscalesimulations.qmmm.orca)=
# ORCA 多尺度方法概述

ORCA 提供五种主要的多尺度方法，适用于蛋白质、DNA、大分子、显式溶剂化体系和晶态固体等：

-   [加和式 QM/MM](sec:multiscalesimulations.add_qmmm) 适用于蛋白质和 DNA/RNA。

-   [QM1/QM2](sec:multiscalesimulations.oniom2)（双层 ONIOM）适用于小型蛋白质、RNA、大分子及显式溶剂化体系。

-   [QM1/QM2/MM](sec:multiscalesimulations.oniom3)（三层 ONIOM）适用于蛋白质和 DNA/RNA。

-   [MOL-CRYSTAL-QMMM](sec:multiscalesimulations.mol-cryst-qmmm) 适用于分子晶体。

-   [IONIC-CRYSTAL-QMMM](sec:multiscalesimulations.ionic-cryst-qmmm) 适用于半导体和绝缘体。

这些方法均与 ORCA 的其他模块集成，便于准备和执行多尺度计算。

ORCA 的多尺度功能与程序内的其他模块和工具相结合，使用户可以从量子力学计算的角度出发，高效地准备、设置和运行多尺度作业。自 6.1 版起，ORCA 提供了自动设置 QM 区和活性区的工具，详见[自动构建区域](sec:multiscalesimulations.qmmm-regions-automated)。

从输入的角度看，各方法使用一组共同的概念和关键词，本节将加以介绍。后续各节分别介绍具体方法及其余输入选项。

## 多尺度方法与 ORCA 其他功能的结合

多尺度功能可与 ORCA 的其他方法配合使用：

-   **单点计算**：可选用各种可用的电子结构方法作为 QM 方法。

-   **优化**：支持各类[几何优化](sec:structurereactivity.optimization)及各种约束，也支持过渡态优化、弛豫势能面扫描和 ScanTS 功能。可使用 L-Opt 和 L-OptH 功能，并组合各种片段优化方式（固定片段、弛豫片段、仅弛豫片段中特定元素的原子、将片段视为刚体）。

-   **过渡态与最小能量路径**：支持各种[微动弹性带计算](sec:structurereactivity.optimization.neb)（Fast-NEB-TS、NEB、NEB-CI、NEB-TS 及其 ZOOM 变体）以及内禀反应坐标计算。`MOL-CRYSTAL-QMMM` 和 `IONIC-CRYSTAL-QMMM` 尚未实现这些功能。
- 
-   **构象搜索**：可使用 ORCA 的 [GOAT](sec:structurereactivity.GOAT) 模块进行构象搜索。

-   **频率计算**：可进行常规[频率计算](sec:structurereactivity.frequencies)。必要时，ORCA 会自动启用 {ref}`sec:structurereactivity.geomopt.partialhess`（PHVA）{cite}`li2002theor` 计算。（尚未针对 `IONIC-CRYSTAL-QMMM` 测试。）

-   **分子动力学**：可将[分子动力学](sec:moldyn)（MD）模块与 QM/MM 及各种电子结构方法结合，进行 Born-Oppenheimer 分子动力学（BOMD）模拟。`MOL-CRYSTAL-QMMM` 和 `IONIC-CRYSTAL-QMMM` 尚未实现此功能。

-   **性质计算**：支持各种常规性质计算。采用静电嵌入时，周围点电荷对电子密度的扰动自动计入计算。

-   **激发态计算**：支持各种[激发态计算](sec:spectroscopyproperties.tddft)，包括 TD-DFT、EOM 方法以及单点、优化和频率计算。

## 多尺度模拟所需的设置

下面介绍基本概念。

-   **QM 原子**：用户可直接定义 QM 区，也可通过 pdb 文件中的标记定义。见 {ref}`sec:multiscalesimulations.qmmm-regions`。若要自动构建 
- QM 区并尽量减少用户输入，请参见[此处](sec:multiscalesimulations.qmmm-regions-automated)。

-    **活性原子**：用户可以选择活性区。在几何优化中，它包含参与优化的原子；在频率计算中，它包含 PHVA 中允许振动的原子；在 MD 模拟中，它包含通过运动方程推进的原子。相关背景见[活性区](sec:multiscalesimulations.qmmm-active)。下文分别介绍[自动](sec:multiscalesimulations.qmmm-regions-automated)和[显式](sec:multiscalesimulations.qmmm-regions-explicit)定义活性区的输入选项。 

ONIOM2 计算的最简用户输入如下。

```orca
!QM/XTB
%qmmm
  QMCoreAtoms {7 12} end
  ActiveCoreAtoms {7 12} end
end
*xyz 0 1
...
```

多尺度模拟中常需考虑的其他问题，程序会采用合理的默认设置自动处理，用户也可自行调整。{ref}`sec:multiscalesimulations.qmmm-boundary` 段介绍**边界处理**，即如何处理 QM 区与 MM 区之间必须切断的化学键，同时介绍过度极化的处理方法。{ref}`sec:multiscalesimulations.qmmm-embedding` 节讨论可用的**嵌入类型**。{ref}`sec:multiscalesimulations.oniom-qm2atoms` 节讨论**QM2 原子**，这些原子定义了三层 ONIOM 计算中的低理论水平区域。

下面详细介绍可用的输入选项、运行选项和其他关键词（见 {ref}`sec:multiscalesimulations.qmmm-keywords`）。

:::{Note}
如要检查 ORCA 建立的多尺度模型，可使用关键词 `! QMMMSetup`。程序会在完成多尺度计算的准备阶段后停止，无需运行整个模拟。输出中将列出 QMMM 设置，并将包含连接原子的 QM 区结构保存到 `basename_QM.xyz`。
:::

(sec:multiscalesimulations.qmmm-regions)=
## 定义 QM 区和活性区

可用三种方式指定 QM 区和活性区的原子： 

-   显式列出全部原子编号。
-   指定最重要的原子（`core` 原子），由 ORCA 确定完整的 QM 区和活性区。
-   在 PDB 文件中定义。

(sec:multiscalesimulations.qmmm-regions-explicit)=
### 显式定义 QM 区和活性区
如下例所示，可直接在输入中定义 QM 区和活性区：

```orca
%qmmm                  
 QMAtoms {0 1 2 27 28} end      # lists of atoms (counting starts from 0) or
 ActiveAtoms {0:5 16 21:30} end # ranges of atoms (range defined via start:end)
end        
*pdbfile 0 1 ubq.pdb
```

(sec:multiscalesimulations.qmmm-regions-automated)=
### 自动定义 QM 区和活性区

在 QM/MM 研究文献中，定义 QM 区和活性区的常用做法包含以下几个步骤。

#### 识别重要原子或官能团

例如：
- 直接参与成键或断键的原子。
- 对所研究的光谱性质至关重要的官能团。
- 在催化活性中起核心作用的金属离子。
- 与蛋白质结合的整个分子或配体。
- *根据需要采用其他判据。*

#### 纳入周围原子

- 将上述重要原子周围指定空间距离内的所有原子纳入相应区域。

#### 应用规则以避免人为效应

具体应确保：
- QM 区与 MM 区的边界穿过非极性单键。
- 两处 QM-MM 截断位置之间的拓扑距离（即中间 MM 区段的长度）足够大， 
- 从而避免连接原子彼此过近。

---

#### ORCA 6.1 中的自动化流程
ORCA 6.1 引入了一套自动执行上述多个步骤的方案。用户只需指定关键原子（**核心**原子），以确定 QM 区和活性区的核心部分。

ORCA 需要以下信息：
- 体系的**拓扑结构**。
- 体系内的**官能团**。

ORCA 在计算开始时使用新引入的[分片流程](sec:essentialelements.fragmentation)自动确定这些信息。程序按用户选择的分片方式，将各官能团存为独立片段。

#### 自动构建的步骤（以 QM 区为例，活性区的步骤类似）

1. 读取用户指定的 `QMCoreAtoms`。
2. 若 `QMCore_Type` 为 `Fragments`，将 `QMCoreAtoms` 扩展至这些原子所在的完整片段，得到更新后的 `QMCoreAtoms` 集合。
3. 找出 `QMCoreAtoms` 周围 `QMCore_Extension` Å 范围内的所有原子，得到 `QMAtoms`。
4. 若 `QMCoreExtension_Type` 为 `Fragments`，将 `QMAtoms` 扩展至相应的完整片段，再次更新这一集合。
5. 将用户通过 `QMAtoms` 显式指定的原子加入自动生成的集合。
6. 若 `CheckAutoFragForQMGaps` 为 `true`，检查拓扑上相近的两个 QM 原子之间是否夹有少于 `QMGap_MinLength` 个 MM 原子。若有，则将必要的连接片段加入 `QMAtoms`。
7. 若 `CheckAutoFragBoundaries` 为 `true`，确保 QM-MM 边界不截断极性键或其他不宜截断的键。
8. 重复步骤 6 和 7，直至无需再添加片段。

:::{Note}
可在输入中添加关键词 `QMMMSetup`，以检查自动生成的 QM 区（`basename_QM.xyz`），并核实实际多尺度计算所需的电荷与自旋多重度。
:::

以下示例说明如何在输入中设置 QM 区和活性区的自动构建：

```orca
! QM/XTB
! QMMMSetup # just do the preparation and stop
%qmmm
 QMCoreAtoms {2032} end
 ActiveCoreAtoms {2032} end
 frag
   FragProc NABackbone, NASideChains, FunctionalGroups, Extend, Connectivity
 end
end

*xyz 0 1
```
(fig:qmmm-autofrag_rna)=
```{figure} ../../images/qmmm-autofrag_rna.png
:width: 70%
以原子 2032 为 QMCoreAtom 时的 QM 区。左图以卡通模型显示整个体系，其中的 QM 区以球棍模型表示。右图显示含连接原子的 QM 区。 
```
上例中，配体与 RNA 结合。我们先使用[分片工具](sec:essentialelements.fragmentation)，按 RNA 特有的基团和配体的官能团定义片段，再围绕配体构建 QM 区和活动区（原子 2032 属于配体）。

```orca
! QMMMSetup # just do the preparation and stop
! QMMM
%qmmm
  ORCAFFFilename "reactant.ORCAFF.prms"
  QMCoreAtoms {183 2745} end
  ActiveCoreAtoms {183 2745} end
  frag
    FragProc SEQBACKBONE, AASCFINEGRAINED, FUNCTIONALGROUPS, EXTEND, Connectivity
    UseTopology true
    TopolFile "reactant.ORCAFF.prms"
  end
end
*pdbfile 0 1 reactant.pdb
```

(fig:qmmm-autofrag_prot)=
```{figure} ../../images/qmmm-autofrag_prot.png
:width: 70%
以原子 183 和 2745 为 QM 核心原子生成的 QM 区。左图在完整体系的卡通表示中以球棍模型显示 QM 区；右图显示包含连接原子的 QM 区。 
```
上例中，配体共价结合在蛋白质活性位点内。我们先使用[分片工具](sec:essentialelements.fragmentation)定义片段，为蛋白质指定其特有的基团，为配体和辅因子指定官能团。随后，围绕直接参与共价结合的两个关键原子构建 QM 区和活动区，即 Cys 残基的原子 `183` 和共价配体的原子 `2745`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.4}\Y{0.2}\Y{0.4}
:::

(tab:multiscalesimulations.qmmm-autofrag_keywords)=
:::{flat-table} 自动定义 QM 区和活性区的选项
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `QMCOREATOMS`
  - `{ints...}`
  - 指定 QM 区的核心原子。单个编号可按 `int int` 形式依次给出，连续编号范围可写为 `int:int`。两种写法可以组合。
* - `ACTIVECOREATOMS`
  - `{ints}`
  - 指定活性区的核心原子。
* - `Frag`
  - 定义见[此处](sec:essentialelements.fragmentation)
  - 
* - `QMCore_Type`
  - `Fragments`
  - （默认）将用户指定的原子以及它们所在片段的全部原子纳入 QM 核心区。
* - 
  - `Atoms`
  - 仅将用户指定的原子作为 QM 核心区。
* - `QMCoreExtension_Type`
  - `Fragments`
  - （默认）若某片段中至少有一个原子与 `QMCoreAtoms` 中任一原子的距离小于 `QMCore_Extension`，则将该片段的所有原子纳入 `QMAtoms`。
* - 
  - `Atoms`
  - 将与 `QMCoreAtoms` 中任一原子的距离小于 `QMCore_Extension` 的原子纳入 `QMAtoms`。
* - `QMCore_Extension`
  - `real`
  - 从 QM 核心向外扩展以得到 `QMAtoms` 的距离。默认为 `3.`。
* - `CheckAutoFragForQMGaps`
  - `true`/`false`
  - 检查两个 QM 原子之间是否存在 QM 区间隙，即二者是否通过多于 `QMGap_MinLength` 个 MM 原子在拓扑上相连。若是，则将连接片段加入 `QMAtoms`。
* - `QMGap_MinLength`
  - `0` 至 `6`
  - 两个 QM 原子之间的拓扑距离阈值，用于判断其间的 MM 原子是否构成 QM 区间隙。默认为 `3`。
* - `CheckAutoFragBoundaries`
  - `true`/`false`
  - 检查 QM-MM 键是否为非极性单键；若不是，将 MM 原子所在片段加入 `QMAtoms`。
* - `ActiveCore_Type`
  - `Fragments`
  - （默认）活性核心区包括用户指定的原子以及它们所在片段中的所有原子。
* - 
  - `Atoms`
  - 仅将用户指定的原子作为活性核心区。
* - `ActiveCoreExtension_Type`
  - `Fragments`
  - （默认）若某片段中至少有一个原子与 `ActiveCoreAtoms` 中任一原子的距离小于 `ActiveCore_Extension`，则将该片段的所有原子纳入 `ActiveAtoms`。
* - 
  - `Atoms`
  - 将与 `ActiveCoreAtoms` 中任一原子的距离小于 `ActiveCore_Extension` 的原子纳入 `ActiveAtoms`。
* - `ActiveCore_Extension`
  - `real`
  - 从活性核心向外扩展以得到 `ActiveAtoms` 的距离。默认为 `5.`。
* - `CheckAutoFragForQMGaps_Active`
  - `true`/`false`
  - 检查两个活性原子之间是否存在间隙，即二者是否通过多于 `QMGap_MinLength` 个非活性原子在拓扑上相连。若是，则将连接片段加入 `ActiveAtoms`。
* - `CheckAutoFragBoundaries_Active`
  - `true`/`false`
  - 检查活性原子与非活性原子之间的键是否为非极性单键；若不是，将非活性原子所在片段加入 `ActiveAtoms`。
:::
:::{raw} latex
\endgroup
:::


:::{Note}
自动构建也可与显式指定配合使用：通过 `QMAtoms` 和 `ActiveAtoms` 分别补充 QM 原子和活性原子。
:::

(sec:multiscalesimulations.qmmm-regions-pdb)=
### 通过 PDB 文件定义 QM 区和活性区
可按下例在 PDB 文件中定义 QM 区和活性区：

```orca
%qmmm
 Use_QM_InfoFromPDB true     # get the QMAtoms and ActiveAtoms definition from 
 Use_Active_InfoFromPDB true # the pdb file. The default for both is false.
                             # If InfoFromPDB is set to true, the QMAtoms or 
                             # ActiveAtoms input is ignored
end
*pdbfile 0 1 ubq.pdb
```

若将 `Use_QM_InfoFromPDB` 或 `Use_Active_InfoFromPDB` 设为 true，应使用 PDB 文件输入结构。在占有率列中，1 表示 QM 原子，0 表示 MM 原子。在 B 因子列中，1 表示活性原子，0 表示非活性原子。

```orca
ubq.pdb:
...
ATOM    327  N   ASP A  21      29.599  18.599   9.828  0.00  0.00      P1   N
ATOM    328  HN  ASP A  21      29.168  19.310   9.279  0.00  0.00      P1   H
ATOM    329  CA  ASP A  21      30.796  19.083  10.566  0.00  1.00      P1   C
ATOM    330  HA  ASP A  21      31.577  18.340  10.448  0.00  1.00      P1   H
ATOM    331  CB  ASP A  21      31.155  20.515  10.048  2.00  1.00      P1   C
ATOM    332  HB1 ASP A  21      30.220  21.082   9.865  2.00  1.00      P1   H
ATOM    333  HB2 ASP A  21      31.754  21.064  10.801  2.00  1.00      P1   H
ATOM    334  CG  ASP A  21      31.923  20.436   8.755  1.00  1.00      P1   C
ATOM    335  OD1 ASP A  21      32.493  19.374   8.456  1.00  1.00      P1   O
ATOM    336  OD2 ASP A  21      31.838  21.402   7.968  1.00  1.00      P1   O
ATOM    337  C   ASP A  21      30.491  19.162  12.040  0.00  0.00      P1   C
ATOM    338  O   ASP A  21      29.367  19.523  12.441  0.00  0.00      P1   O
...
```

:::{Note}
ORCA 写出的 pdb 文件不遵循 PDB 文件的 hybrid36 标准，而采用以下非标准格式：

-   第 1–99,999 个原子使用十进制编号。

-   从第 100,000 个原子起，原子编号用十六进制表示，第 100,000 个原子对应的索引为 186a0。

这样可确保索引一一对应。若要选择索引以十六进制表示的原子（索引大于 100,000），须先将该索引转换为十进制，再写入 ORCA 输入文件。另请注意，pdb 文件从 1 开始编号，ORCA 从 0 开始编号。
:::

(sec:multiscalesimulations.qmmm-active)=
## 优化、频率计算和分子动力学中的活性原子

多尺度体系可能包含数万乃至数十万个原子，而实际关注的往往只是其中一小部分。通常只优化这一部分，称为活性区，即体系中的活性部分。活性区的定义方式见 {ref}`sec:multiscalesimulations.qmmm-regions`。它通常包含数百个原子，由 QM 区及其周围的一层原子组成。频率计算沿用同一活性区定义，特别是因为优化结束后非活性原子并不处于驻点，将其纳入频率计算会引入人为效应。对数十万个原子的体系进行 MD 计算本身并无困难，但有些应用仍需区分活性与非活性部分，例如模拟溶剂液滴中的溶质并冻结最外层溶剂。

:::{Note}
若未指定活性原子，则整个体系均按活性体系处理。
:::

:::{Note}
活性区的定义也适用于 MM 计算，但必须通过 `%qmmm` 块给出。
:::

### 在冗余内坐标下进行优化

ORCA 进行 QM/MM 几何优化时，只优化活性原子的位置；这些原子的受力仍然受到周围非活性原子的影响。为使内坐标下的拟 Newton 优化平稳收敛，需要活性原子与紧邻非活性原子之间的 Hessian 矩阵元。因此，在活性原子周围加入一层非活性原子，一并纳入优化，但约束它们的位置，见 {numref}`fig:QMMM_ActiveRegion`。ORCA 可自动选取这层原子，相关设置有三种：

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.25}\Y{0.2}\Y{0.55}
:::

(tab:multiscalesimulations.qmmm-activeatoms_extend)=
:::{flat-table} 扩展活性区的选项
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `EXTENDACTIVEREGION`
  - `DISTANCE`
  - （默认）由 `Dist_AtomsAroundOpt` 决定扩展层包含哪些非活性原子。若非活性原子与活性原子的距离小于二者范德华半径之和加上 `Dist_AtomsAroundOpt`，则将该非活性原子纳入扩展层。
* - 
  - `COV_BONDS`
  - 纳入所有与活性原子共价成键的非活性原子。
* - 
  - `NO`
  - 不纳入非活性原子。
:::
:::{raw} latex
\endgroup
:::

用户也可以手动指定扩展壳层的原子，详见 {ref}`sec:multiscalesimulations.qmmm-active-freq`。

(fig:QMMM_ActiveRegion)=
```{figure} ../../images/QMMM_ActiveRegion.*

活动原子与非活动原子。图中还标出了扩展壳层，其中包含靠近活动原子的非活动原子。内坐标优化和 PHVA 均使用这一壳层。
```

活动原子的集合称为‘activeRegion’，活动原子及其周围非活动原子的集合称为‘activeRegionExt’。几何优化期间会保存下列轨迹（可关闭轨迹保存功能）。

:::{raw} latex
\begingroup
\small
:::
(tab:multiscalesimulations.qmmm-opt-trjfiles)=
:::{flat-table} 优化期间保存轨迹的文件。
:class: small
* - 文件名
  - 说明
* - `basename_trj.xyz`
  - 整个 QM/MM 体系
* - `basename.QMonly_trj.xyz`
  - 仅 QM 区域
* - `basename.activeRegion_trj.xyz`
  - 仅活动原子
* - `basename.activeRegionExt_trj.xyz`
  - 活动原子及扩展壳层
:::
:::{raw} latex 
\endgroup
:::

根据用户的要求，可将优化后的结构保存到下列文件中。

:::{raw} latex
\begingroup
\small
:::

(tab:multiscalesimulations.qmmm-opt-files)=
:::{flat-table} 保存优化后结构的文件。
:class: small
* - 文件名
  - 说明
* - `basename.pdb`
  - pdb 格式的优化后 QM/MM 体系
* - `basename.xyz`
  - 优化后的 QM/MM 体系
* - `basename.QMonly.xyz`
  - 仅 QM 区域
* - `basename.activeRegion.xyz`
  - 仅活动原子
* - `basename.activeRegionExt.xyz`
  - 活动原子及扩展壳层
:::
:::{raw} latex
\endgroup
:::

(sec:multiscalesimulations.qmmm-lopt)=
### 使用笛卡尔坐标 L-BFGS 极小化算法进行优化

活动区域很大时，在内坐标下进行拟牛顿优化的计算开销可能很高。此时使用 `L-Opt` 或 `L-OptH` 可能更为有利，详见 {ref}`sec:structurereactivity.optimization.lbfgs`。 在多尺度模拟中，将体系的一部分或其中的整个分子视作刚体也可能很有用。例如，可以优化蛋白质和水分子中氢原子的位置，同时将缺乏精确成键参数的非标准分子分别作为刚体进行弛豫。可用选项见 {ref}`sec:structurereactivity.optimization.rigidbody`。示例如下。

```orca
!QMMM L-OptH
%qmmm
 QMAtoms {22397:22423} end
 ORCAFFFilename "DNA_hexamer.ORCAFF.prms"
end
*pdbfile 0 1 DNA_ligand.pdb

%frag 
 Definition
  1 {22307:22396} end # cofactor
  2 {22397:22423} end # ligand
 end
end

%geom 
 RigidFrags {1 2} end # treat cofactor and ligand as individual rigid bodies
end
```

(sec:multiscalesimulations.qmmm-active-freq)=
### 频率计算

如果所有原子均为活动原子，指定 `!NumFreq` 时便会执行常规频率计算。如果 QM/MM 体系还包含非活动原子，程序会自动选择 {ref}`sec:structurereactivity.geomopt.partialhess`（PHVA）。此时对上述 `activeRegionExt` 执行 PHVA，并自动将扩展壳层中的原子视为“冻结”原子。由于 MM 计算缺少解析二阶导数，无法获得解析 Hessian 矩阵。 请注意，在优化之后启动新计算时，自动生成的扩展活动区域可能与优化前不同。因此，先前计算的 Hessian 矩阵（例如在优化或 NEB-TS 计算结束时得到的矩阵）可能与新的扩展活动区域不匹配。ORCA 会尝试从 `.hess` 文件中读取扩展区域的信息来解决这一问题。如果读取的信息不适用（例如，在计算 Hessian 矩阵之后改变了几何结构），应使用以下关键词手动指定扩展活动区域的原子列表。

```orca
%qmmm
 OptRegion_FixedAtoms {27 1288:1290 4400} end  # manually define the 
                                               # activeRegionExt atoms.
end
```

ORCA 已在计算 Hessian 矩阵的作业输出中打印了所需信息：

```orca
Fixed atoms used in optimizer          ... 27 1288 1289 1290 4400
```

(sec:multiscalesimulations.qmmm-neb)=
### 推弹性带计算

NEB 计算（见 {ref}`sec:structurereactivity.neb`）可以与多尺度方法结合使用，例如用于研究酶催化。在多尺度 NEB 计算开始时，程序自动构建扩展壳层。它分别根据主输入结构（“反应物”）、“产物”以及所提供的“过渡态猜测结构”的原子坐标确定活动区域的扩展壳层，再取这些壳层的并集。对于大型体系，建议在 NEB 计算中使用活动区域功能。 

:::{Note}

反应物、产物以及过渡态猜测结构（如有）中，各非活动原子的位置应完全相同。
:::

### 分子动力学

如果多尺度体系同时包含活动原子和非活动原子，MD 模拟中只有活动原子随时间演化。如果所有原子均为活动原子，则所有原子均随时间演化。输出与轨迹选项详见 {ref}`moldyn:sec_regions`。

(sec:multiscalesimulations.qmmm-boundary)=
## 边界区域

本节对 QM/MM、QM/QM2 和 QM/QM2/MM 方法均很重要。最后一种方法有两处边界，分别位于 QM 区与 QM2 区之间以及 QM2 区与 MM 区之间，两处边界均可能穿过共价键。下文仅以 QM 区与 MM 区的边界说明基本原理，同样的原理也适用于另外两处边界。

### 连接原子

ORCA 根据 QM 区域的信息和体系拓扑（取自 `ORCAFF.prms` 文件）自动生成连接原子，并将其置于 QM 原子与 MM 原子之间的键上。

:::{Important}

定义 QM、QM2 和 MM 区域时，请确保边界只穿过单键，避免切断芳香键、双键、三键等。
:::

QM 原子与连接原子之间的距离由 QM-MM 键长乘以**键长缩放因子**得到。该因子等于 QM 原子与氢原子的平衡键长（$d_{QM-H}$）除以 QM 原子与 MM 原子的平衡键长（$d_{QM-MM}$）。

对于**与氢原子的平衡键长**，ORCA 对边界区域最常见的原子（C、N、O）采用标准表值；可通过下文的关键词修改这些值。ORCA 在运行时将这些值写入一个简单的文件（`basename.H_DIST.prms`）。如有需要，用户可以针对具体原子修改相应数值，或向文件中添加其他数值，再将该文件作为 ORCA 的输入（另见 {ref}`sec:modelchemistries.mm-orcaforcefield-getHDist`）。对于 QM/QM2 和 QM/QM2/MM 方法，程序会显式计算与氢原子的平衡键长。

```orca
%qmmm
# standard equilibrium bond lengths with hydrogen can be modified
 Dist_C_HLA 1.09        # d0_C-H
 Dist_O_HLA 0.98        # d0_O-H
 Dist_N_HLA 0.99        # d0_N-H 
# file can be provided which provides the used d0_X-H values specific to all atoms
 H_Dist_FileName "QM_H_dist.txt"
end
```

### QM-MM 边界处的成键相互作用

加和耦合方案忽略 QM 区域内部的 MM 成键相互作用。然而，在边界处宜保留某些涉及 QM 原子的成键相互作用。默认情况下，ORCA 在边界处只忽略仅涉及一个 MM 原子的成键相互作用，即所有 QM1-MM1 型键伸缩、QM2-QM1-MM1 型键角弯曲和 QM3-QM2-QM1-MM1 型扭转。其他 QM-MM 混合成键相互作用（涉及两个以上 MM 原子）则计入计算。用户可通过下列关键词将上述默认忽略的相互作用计入计算。

```orca
%qmmm
 DeleteLADoubleCounting true     # Neglect bends (QM2-QM1-MM1) and torsions 
                                 # (QM3-QM2-QM1-MM1). Default true. 
 DeleteLABondDoubleCounting true # Neglect bonds (QM1-MM1)
end
```

### 电荷调整

如果 QM 原子与 MM 原子通过拓扑文件中定义的键相连，就需要修改相邻 MM 原子及其邻近原子的电荷，以免连接原子（LA）和 QM 区域的电子密度过度极化。ORCA 会根据 `%qmmm` 块中的设置自动调整电荷，并提供几种常用的防止过度极化的方案。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.6}
:::

(tab:multiscalesimulations.qmmm-chargealteration)=
:::{flat-table} 调整 QM-MM 边界电荷以防止过度极化的选项。
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明

* - `ChargeAlteration`
  - `CS`
  - （默认）电荷转移：将 MM 原子的电荷转移至 MM2 原子，使总电荷守恒。

* -
  - `RCD`
  - 电荷与偶极矩重分配：转移 MM 原子的电荷，使总电荷和总偶极矩均守恒。

* -
  - `Z0`
  - 保留原有电荷。该 MM 原子很可能导致过度极化。

* -
  - `Z1`
  - 将 MM1 原子的电荷置零（不保持总电荷守恒）。

* -
  - `Z2`
  - 将 MM1 原子及其第一近邻（MM2）原子的电荷置零（不保持总电荷守恒）。

* -
  - `Z3`
  - 将 MM1 原子及其第一近邻（MM2）和第二近邻（MM3）原子的电荷置零（不保持总电荷守恒）。

* - `Scale_RCD`
  - `real`
  - 对于 `RCD` 方案，指定转移后的电荷位于 MM1 与 MM2 之间的键上的何处。默认值为 `0.5`，即键的中点。

* - `Scale_CS`
  - `real`
  - 对于 `CS` 方案，指定转移后的电荷位于 MM2 与 MM1/MM3 之间的键上的何处。默认值为 `0.06 × bond`。
:::
:::{raw} latex
\endgroup
:::


(sec:multiscalesimulations.qmmm-embedding)=
## 嵌入类型

高层级区域与低层级区域之间的静电相互作用有两种嵌入方案可供选择。在静电嵌入方案中，QM 与 MM 体系之间的静电相互作用在 QM 层级计算。因此，MM 原子的电荷分布（或由其他低层级方法得到的电荷分布）可以使 QM 区域的电子密度发生极化。可用方案如下。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.6}
:::

(tab:multiscalesimulations.qmmm-embedding)=
:::{flat-table} 处理高、低层级区域之间静电相互作用的嵌入方案选项。
:class: footnotesize
:header-rows: 1

* - 关键词
  - 选项
  - 说明

* - `Embedding`
  - `Electrostatic`
  - （默认）在 QM 层级计算 QM 与 MM 体系之间的静电相互作用。

* -
  - `Mechanical`
  - 在 MM 层级计算 QM 与 MM 体系之间的静电相互作用。
:::
:::{raw} latex
\endgroup
:::



:::{Important}
在 QMMM 中，QM 与 MM 体系之间的 LJ 相互作用始终在 MM 层级计算。

:::

在静电嵌入方案中，可以用 FMM 算法（见文献 {cite}`Greengard1987`）加速求取 MM 部分产生的静电势，从而加快 Fock 矩阵的构建。直接在关键词行指定 FMM-QMMM 即可使用推荐的默认设置。算法参数及全部输入选项详见 {ref}`sec:multiscalesimulations.fmm`。

```orca
! FMM-QMMM
```
当 MM 部分含有超过 10,000 个原子（对于 ECM 方法，则为点电荷）时，建议使用此选项。

(sec:multiscalesimulations.qmmm-keywords)=
## 其他关键词

下文列出可在 `%qmmm` 块中设置的其他 QM/MM 计算关键词和选项。其中一些关键词也可以在 `%mm` 块中设置，见 {ref}`sec:modelchemistries.mm-keywords`。

```orca
!QMMM
%qmmm

# The extended active region, activeRegionExt, contains the atoms surrounding the 
# active atoms.
 ExtendActiveRegion distance  # rule to choose the atoms belonging 
                              # to activeRegionExt.
                              # no - do not use activeRegionExt atoms
                              # cov_bonds - add only atoms bonded covalently to 
                              # active atoms
                              # distance (default) - use a distance criterion (VDW 
                              # distance plus Dist_AtomsAroundOpt)
 Dist_AtomsAroundOpt 0.0      # in Angstrom (Default 0). Meaning only freeze atoms
                              # which touch the active atoms by their VDW spheres.
                              # only needed for ExtendActiveRegion distance
 OptRegion_FixedAtoms {27 1288:1290 4400} end  # manually define the
                                               # activeRegionExt atoms.
                                               # Default: empty list. 
                                               
# Printing options. All are true by default.
 PrintLevel 1               # Can be 0 to 4, 0=nothing, 1=normal, ...
 PrintOptRegion true        # Additionally print xyz and trj for opt region
 PrintOptRegionExt false    # Additionally print xyz and trj for extended 
                            # opt region
 PrintQMRegion true         # Additionally print xyz and trj for QM region
 PrintFullTRJ true          # Print trajectory of full system. Default true.
 PrintPDB true              # Additionally print pdb file for entire system, is 
                            # updated every iteration for optimization
 
# Computing MM nonbonded interactions within non-active region.
 Do_NB_For_Fixed_Fixed true # Compute MM-MM nonbonded interaction also for 
                            # non-active atom pairs. Default true.
# Treats all active water molecules that are treated on MM level as rigid bodies 
#  in optimization and MD simulation, see section "Rigid Water".
 Rigid_MM_Water false       #  Default false.

end
                             
*pdbfile 0 1 ubq.pdb  # structure input via pdb file, but also possible via 
                      # xyz file
```

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.25}\Y{0.2}\Y{0.45}
:::

(tab:multiscalesimulations.qmmm-keywords)=
:::{flat-table} `%qmmm` 块中也可在 `%mm` 块中设置的其他关键词。
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `ORCAFFFilename`
  - `"<filename>"`
  - ORCA 力场 prms 文件的文件名。
* - `Do_NB_For_Fixed_Fixed`
  - `true`/`false`
  - 同时计算非活动区域内的 MM-MM 非键相互作用（即非活动原子对之间的相互作用）。默认值为 `true`。对于 `GOAT` 和 `Crystal-QMMM`，默认值为 `false`。
* - `RIGID_MM_WATER`
  - `true`/`false`
  - 对活动区域中的 MM 水分子进行优化和分子动力学模拟。默认值为 `false`。
* - `ExtendActiveRegion`
  - `distance`
  - 依据距离判据（VDW 距离加上 `Dist_AtomsAroundOpt`）扩展活动区域。
* -
  - `cov_bonds`
  - 仅添加与活动原子以共价键相连的原子。
* -
  - `no`
  - 不向扩展活动区域添加任何原子。
* - `Dist_AtomsAroundOpt`
  - `<real>`
  - 使用 `ExtendActiveRegion` 时加到 VDW 半径上的距离（单位为 Å）。默认值为 `0.`。
* - `OptRegion_FixedAtoms`
  - `{ints}`
  - 用于定义扩展活动区域的原子列表。默认为空列表。
* - `PrintOptRegion`
  - `true `/` false`
  - 另外输出优化区域的 `.xyz` 和 `.trj` 文件。默认值为 `true`。
* - `PrintOptRegionExt`
  - `true `/` false`
  - 另外输出扩展优化区域的 `.xyz` 和 `.trj` 文件。默认值为 `false`。
* - `PrintPDB`
  - `true `/` false`
  - 另外输出整个体系的 `.pdb` 文件，每次优化迭代均更新。默认值为 `false`。
:::
:::{raw} latex
\endgroup
:::
