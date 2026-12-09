```{index} MM, 分子力学
```

(sec:modelchemistries.mm.orca)=
# 分子力学

从 4.2 版开始，ORCA 内置了独立的分子力学（MM）实现。

进行 MM 计算所需的最简输入如下。

```orca
!MM
%mm
 ORCAFFFilename "UBQ.ORCAFF.prms"
end
```

本节介绍 MM 的用法、基本关键词和选项，具体包括：

-   可与 MM 计算结合使用的其他功能

-   ORCA 力场文件的基本结构

-   支持的力场

-   如何生成 ORCA 力场文件

-   如何修改 ORCA 力场文件

-   如何加快 MM 计算

-   其他 MM 选项和关键词

QM/MM 计算所涉及的其他重要选项见 {ref}`sec:multiscalesimulations.qmmm.orca`。

## 将 MM 模块与 ORCA 的其他功能结合使用

ORCA 最初引入分子力学是为了支持多尺度模拟。MM 也可独立使用，例如进行低成本的结构预优化。

可使用以下 ORCA 功能：

-   **单点计算**：可进行简单的 MM 计算，也可进行 [QM/MM 计算](sec:multiscalesimulations.qmmm.orca)。

-   **优化**：支持各类[几何优化](sec:structurereactivity.optimization)及各种约束，也支持过渡态优化、弛豫势能面扫描和 ScanTS 功能。可使用 L-Opt 和 L-OptH 功能，并组合各种片段优化方式（固定片段、弛豫片段、仅弛豫片段中特定元素的原子、将片段视为刚体）。

-   **过渡态与最小能量路径**：MM 方法不能描述断键和成键，但构象变化或色散驱动的反应可完全在 MM 水平上研究。此类任务可使用 ORCA 的[弹性带法](sec:structurereactivity.optimization.neb)。

-   **构象搜索**：可使用 ORCA 的 [GOAT](sec:structurereactivity.GOAT) 模块进行构象搜索。

-   **频率计算**：可进行常规[频率计算](sec:structurereactivity.frequencies)。必要时，ORCA 会自动启用 {ref}`sec:structurereactivity.geomopt.partialhess`（PHVA）{cite}`li2002theor` 计算。（尚未针对 `IONIC-CRYSTAL-QMMM` 测试。）

-   **分子动力学**：可通过[分子动力学](sec:moldyn)（MD）模块，使用 MM 进行 Born-Oppenheimer 分子动力学（BOMD）计算。

:::{Important}

MM 计算也可定义[活动区域](sec:multiscalesimulations.qmmm-active)，且必须通过 `%qmmm` 块进行[定义](sec:multiscalesimulations.qmmm-regions)。
:::

(sec:modelchemistries.mm-orcaforcefield)=
## ORCA 中的分子力学力场

QM/MM 计算的 MM 部分需要力场参数。ORCA 使用自己的参数文件格式（ORCA 力场文件 ORCAFF.prms），其中包含按原子指定的非键相互作用参数：

-   部分电荷

-   Lennard-Jones（LJ）系数

以及以下成键相互作用的参数：

-   键伸缩

-   键角弯曲

-   Urey-Bradley 项

-   二面角

-   非正常二面角

-   CMAP 项（主链交叉项，目前未使用）

原子电荷、平衡键长和力常数等单项参数均可直接在 ORCA 力场文件中修改。

### 支持的力场类型

QM/MM 计算的 MM 部分需要力场参数。ORCA 在内部使用自己的力场文件格式，文件名为 `basename.ORCAFF.prms`。ORCA 提供了将其他常用力场转换为该格式的工具。目前支持以下来源：

-   **CHARMM psf 文件**：即 CHARMM 力场的蛋白质结构文件。可使用常用的分子可视化软件 [VMD](https://www.ks.uiuc.edu/Research/vmd/) 及其扩展工具 [psfgen](https://www.ks.uiuc.edu/Research/vmd/plugins/psfgen/)、[QwikMD](http://www.ks.uiuc.edu/Research/qwikmd/) 或可与 ORCA 配合使用的 [fftk](http://www.ks.uiuc.edu/Research/vmd/plugins/fftk/) 生成 psf 文件。psf 文件记录所有原子的原子类型和成键相互作用，但不含这些相互作用的参数。参数存储在独立文件中，常见扩展名为 prm，也可能是 par 或 str。CHARMM 参数文件随 VMD 一同安装，也可[直接下载](http://mackerell.umaryland.edu/charmm_ff.shtml)。

-   **AMBER prmtop 文件**：即 AMBER 力场的拓扑文件。为标准或非标准分子生成 prmtop 文件的方法见 [AMBER 教程](https://ambermd.org/tutorials/)。

-   **Open Force Field**：使用来自 [Open Force Field Initiative](http://openforcefield.org/) 的 xml 文件。利用 openff-toolkit，可为中小型非标准分子方便地生成与 AMBER 力场兼容的 xml 拓扑文件。参见[操作示例](https://github.com/openforcefield/openff-toolkit/blob/master/examples/using_smirnoff_with_amber_protein_forcefield/BRD4_inhibitor_benchmark.ipynb)。

-   **中小型分子的简单力场**：也可由 orca_mm 模块生成简单的近似 ORCAFF.prms 文件。更多选项见 {ref}`sec:modelchemistries.mm-orcaforcefield-makeff`。

采用这一设计有以下优点：

-   *修改力场参数**：可在 ORCA 力场文件中直接修改特定原子或特定键的参数，灵活调整力场。这对过渡金属配合物等化学体系尤其有用。

-   *标准和非标准配体**：可方便地替换体系中的配体或添加新配体，见 {ref}`sec:modelchemistries.mm-orcaforcefield.prms`。

(sec:modelchemistries.mm-orcaforcefield.prms)=
### 生成与修改 ORCA 力场文件

获得 ORCAFF.prms 文件后，可按分子将其拆分为多个文件，也可为非标准分子生成新的 ORCAFF.prms 文件，再合并各个文件。下文分别说明。

(sec:modelchemistries.mm-orcaforcefield.prms-convff)=
#### 用 convff 将其他格式转换为 ORCAFF.prms

使用 -convff 标志，orca_mm 模块可将 CHARMM 的 psf 和 prm 文件、AMBER 的 prmtop 文件或 openff toolkit 的 xml 文件（Open Force Field，与 AMBER 兼容）转换为 ORCAFF 文件。输入选项如下：

```orca
orca_mm -convff <optional:-verbose> <FFInput> <PSFFILE> <PRMFILE(S)>

参数说明：
          <FFInput> = -CHARMM
          <FFInput> = -AMBER
          <FFInput> = -OPENMM
```

对于 CHARMM 拓扑，若已使用 QwikMD、psfgen 或其他 VMD 工具为包含标准残基的体系生成 psf 文件，转换时须同时提供 psf 文件及相应的 prm 文件：

```orca
CHARMM 示例：
orca_mm -convff -CHARMM 1C1E.psf par_all36_prot.prm toppar_water_ions_namd.str
```

ORCA 也可将 Amber 拓扑转换为 ORCAFF 文件，此时只需 prmtop 文件：

```orca
AMBER 示例：
orca_mm -convff -AMBER complex.prmtop
```

对于 openff toolkit 生成的与 AMBER 兼容的 xml 拓扑，转换为 ORCAFF 格式只需提供 xml 文件：

```orca
OPENFF 示例：
orca_mm -convff -OPENMM complex.xml
```

#### 用 splitff 拆分力场文件

一个 ORCAFF.prms 文件可拆分成多个文件。例如，QWikMD 生成的 psf 文件可能包含配体等非标准分子。可先拆出配体的参数，将配体质子化，再用 orca_mm 的 makeff 选项生成简单的 ORCAFF.prms 文件，最后用 mergeff 将新的配体 ORCAFF.prms 文件并入主体体系的力场文件。只能按彼此没有成键连接的片段拆分文件。

输入选项如下：

```orca
orca_mm -splitff <optional:-verbose> <ORCAFFFILE> <A1> <optional:A2> ... 

参数说明：

          <ORCAFFFILE>  = ORCA 力场文件。
          <A1>          = 待写入新 ORCA 力场文件的片段中， 
                           第一个原子的编号
          <A2>          = 待写入新 ORCA 力场文件的片段中， 
                           第一个原子的编号
          ...           = 可继续指定其他片段的起始原子
          原子编号从 1 开始。
          
示例：
orca_mm -splitff 1C1E_substrate_noH.ORCAFF.prms 7208
```

#### 用 mergeff 合并力场文件

如果 ORCA 计算需要合并多个 ORCAFF.prms 文件，例如标准分子和非标准分子各自的文件，可使用 mergeff。

输入选项如下：

```orca
orca_mm -mergeff <optional:-verbose> <ORCAFFFILE1> <ORCAFFFILE2> ... 

参数说明：

          <ORCAFFFILE1>   = 第一个 ORCA 力场文件
          <ORCAFFFILE2>   = 第二个 ORCA 力场文件
          ...             = 可继续指定其他 ORCA 力场文件
          
示例：
orca_mm -mergeff 1C1E.ORCAFF.prms substrate_withH.ORCAFF.prms
```

#### 用 repeatff 重复力场文件

需要将同一个 ORCAFF.prms 文件的内容重复多次时，可使用 repeatff。

输入选项如下：

```orca
orca_mm -repeatff <optional:-verbose> <ORCAFFFILE> <A>
          <ORCAFFFILE>      = ORCA 力场文件。
          <A>               = 此力场文件的重复次数（整数）。
          
示例：
orca_mm -mergeff methanol.ORCAFF.prms 580
```

例如，给分子添加溶剂时，需要在溶质周围加入多个溶剂分子。可先将溶剂的力场参数重复 N 次，再将溶质的 prms 文件与所得的溶剂 prms 文件合并。

#### 用 splitpdb 拆分 PDB 文件

拆分 ORCAFF.prms 文件时，还需相应拆分 pdb 文件。可将其拆分成任意数目的独立文件。

该命令可与 splitff 配合使用。

输入选项如下：

```orca
orca_mm -splitpdb <optional:-verbose> <PDBFILE> <A1> <optional:A2> ... 

参数说明：

          <PDBFILE> = PDB 文件。
          <A1>      = 待写入新 ORCA 力场文件的片段中， 
                       第一个原子的编号
          <A2>      = 待写入新 ORCA 力场文件的片段中， 
                       第一个原子的编号
          ...       = 可继续指定其他片段的起始原子
          原子编号从 1 开始。
          
示例：
orca_mm -splitpdb 1C1E_substrate_noH.pdb 7208
```

#### 用 mergepdb 合并 PDB 文件

当 ORCA 计算需要合并多个 PDB 文件时，可使用 mergepdb。例如，可合并蛋白质与一个或多个配体；也可将从复合物中取出并修改过的配体重新并入复合物的 PDB 文件。

该命令可与 mergeff 配合使用。

输入选项如下：

```orca
orca_mm -mergepdb <optional:-verbose> <1PDBFILE> <2PDBFILE> ... 

参数说明：

          <1PDBFILE>   = 第一个 PDB 文件
          <2PDBFILE>   = 第二个 PDB 文件
          ...          = 可继续指定其他 PDB 文件
          
示例：
orca_mm -mergepdb 1C1E.pdb substrate_withH.pdb
```

(sec:modelchemistries.mm-orcaforcefield-makeff)=
#### 用 makeff 生成简单力场

orca_mm 工具可为分子生成近似力场，并以 ORCAFF.prms 格式保存。其中 LJ 系数取自 UFF 参数，部分电荷来自简单的 PBE 或 XTB 计算。所得拓扑的精度不及原始 CHARMM 拓扑，但可用于近似描述该分子。可将该分子置于 QM 区（此时至少具备所需的 LJ 系数），也可将其作为非活性旁观分子放在 MM 区中离研究区域较远的位置。后一种情况下，由于缺少成键参数，该分子必须保持非活性。不过，仍可在 MM 水平上将其作为刚体优化，调整它相对于周围环境的位置和取向，见 {ref}`sec:structurereactivity.optimization.lbfgs` 及其在 QM/MM 计算中的用法 {ref}`sec:multiscalesimulations.qmmm-lopt`。

输入选项如下：

```orca
orca_mm -makeff <optional:-verbose> <XYZ/PDBFILE> <optional:-C CHARGE> 
                <optional:-M MULT> <optional:-nproc N> <optional:-CHARGE_OPTIONS>

参数说明：

          <CHARGE>              = 体系总电荷
          <MULT>                = 体系的自旋多重度
          <-nproc N>            = 处理器数（默认为 1） 
          <-CHARGE_OPTIONS>     =   结构            电荷计算
               <-PBE>                输入结构                     PBE
               <-PBEOpt>             PBE 优化结构                  PBE
               <-PBEOptH>            仅用 PBE 优化氢原子                PBE
               <-XTB>                输入结构                     XTB
               <-XTBOpt>             XTB 优化结构                  XTB
               <-XTBOptH>            仅用 XTB 优化氢原子                XTB
               <-XTBOptPBE>          XTB 优化结构                  PBE
               <-noChargeCalc>       均匀分配净电荷

               PBE 优化与单点计算级别： RI-PBE/def2-SVP CPCM(Water), CHELPG 电荷
               XTB 优化与单点计算级别： GFN2-XTB GBSA(Water), Mulliken 部分电荷
          
示例：
orca_mm -makeff substrate_withH.xyz -M 2 -XTBOptPBE
```

ORCA 根据简单的距离规则生成键，从而确定应在何处向 QM 和 MM 原子之间添加连接原子，另见 {ref}`sec:multiscalesimulations.qmmm-boundary`。对于使用 makeff 生成 ORCAFF.prms 的分子，建议将整个分子置于 QM 区或整个置于 MM 区，除非已妥善处理电荷分布，使 QM 和 MM 子体系均具有整数电荷。

(sec:modelchemistries.mm-orcaforcefield-getHDist)=
#### 用 getHDist 获取原子与氢之间的标准键长

定义连接原子时，ORCA 内置了 C、N 和 O 分别与氢成键的标准键长，用户也可修改，见 {ref}`sec:multiscalesimulations.qmmm-boundary`。若 QM-MM 边界的 QM 侧有其他类型的原子，则必须指定其到连接原子的距离。为此可向 ORCA 提供文件，列出各类原子与氢之间的标准键长。可用以下命令生成该文件：

输入选项如下：

```orca
orca_mm -getHDist <optional:-verbose> <XYZ/PDBFILE>
          
示例：
orca_mm -getHDist 1C1E.xyz
```

随后可修改此文件、补入所需数值，并将其指定为 QMMM 计算的输入。

(sec:modelchemistries.mm-orcaforcefield-ioniccrystal)=
#### 为 IONIC-CRYSTAL-QMMM 创建 ORCAFF.prms 文件

进行 IONIC-CRYSTAL-QMMM 计算（见 {ref}`sec:multiscalesimulations.ionic-cryst-qmmm`）需要包含初始电荷和连接关系的 ORCAFF.prms 文件。如果没有使用 `orca_crystalprep` 工具（见 {ref}`sec:utilities.crystalprep`）准备这类计算，也可通过以下命令直接生成 ORCAFF.prms 文件：

```orca
orca_mm -makeff <XYZ/PDBFILE> -CEL <ELEMENT1> <OXIDATION_STATE1> 
                              -CEL <ELEMENT2> <OXIDATION_STATE2>

参数说明：

          <ELEMENT1>             = 元素名称
          <OXIDATION_STATE1>     = 元素 1 的形式氧化态
          ...                    = 可继续指定其他元素
          
示例：
orca_mm -makeff na4cl4.xyz -CEL Na 1.0 -CEL Cl -1.0
```

这里的 na4cl4.xyz 是超胞结构文件，可包含数万个原子。

:::{Note}

对于含有多种氧化态、情况较为复杂的超胞（如 Co$_3$O$_4$），可用 {ref}`sec:utilities.crystalprep` 工具方便地生成 ORCAFF.prms 文件。
:::

## 加速非键相互作用计算

对于含数十万个原子的超大体系，MM 计算的瓶颈可能是非键相互作用的计算；QM/MM 计算采用快速 QM 方法（如 XTB、AM1）或 QM 区很小时也可能如此。ORCA 的 MM 实现提供了多种加速非键计算的方案。其中两种截断长程相互作用，另一种适用于设置了活性区域的计算，即仅使体系的一部分参与运动或优化。有关活性区域的更多说明见 {ref}`sec:multiscalesimulations.qmmm-active`。

### LJ 相互作用的力切换

对 LJ 相互作用采用力切换（见文献 {cite}`steinbach1996`）时，使用平滑切换函数，使 LJ 势能在外截断距离 `LJCutOffOuter` 处平滑截断。若将切换设为 false，则不在 `LJCutOffOuter` 处截断 LJ 相互作用。参数 `LJCutOffInner` 指定切换函数开始起作用的距离，使范德华势在距离 `LJCutOffOuter` 处平滑降至 0，同时保证力在 `LJCutOffOuter` 处连续降至零。注意，`LJCutOffInner` 必须始终小于 `LJCutOffOuter`。

```orca
%mm
 SwitchForceLJ true       # Use the switch force scheme for the LJ interaction.
                          # Default: true. 
 LJCutOffInner 10.        # Distance (in Ang). Default: 10 Ang.
 LJCutOffOuter 12.        # Distance (in Ang). Default: 12 Ang.
end
```

### 静电相互作用的力平移

静电相互作用的力平移方案（见文献 {cite}`steinbach1996`）使静电势在截断距离 `CoulombCutOff` 处降为零。若关闭平移，静电相互作用不会在 `CoulombCutOff` 处截断。

```orca
%mm
 ShiftForceCoulomb true   # Use the shift force scheme for the Coulomb interaction.
                          # Default: true. 
 CoulombCutOff 12.        # Distance (in Ang). Default: 12 Ang.
end
```

### 忽略非活性区域内部的非键相互作用

在结构优化和 MD 模拟中使用活性区域（见 {ref}`sec:multiscalesimulations.qmmm-active`）时，对两个原子均非活性的原子对，可忽略其 MM 非键相互作用而不损失结果精度。只要非活性原子在两个结构中的位置相同，所得相对能量也是正确的。如果非活性区域中的原子位置不同，则应在最后的单点能计算中计入全部非键相互作用。此选项默认关闭。

```orca
%mm
 Do_NB_For_Fixed_Fixed true # Compute MM-MM nonbonded interaction also for 
                            # non-active atom pairs. Default true.
end
```

(sec:modelchemistries.mm-rigid-TIP3P)=
## 刚性水分子

TIP3P 水模型可能因其参数化方式而需要作为刚体处理，请查阅所用力场的具体规定。 ORCA 提供了一个关键词，可对所有活性 MM 水分子自动施加刚性约束。 在几何优化和 MD 模拟中，可用以下关键词约束这些水分子的键长和键角：

```orca
%mm
 Rigid_MM_Water false       # Default: false. 
end
```

(sec:modelchemistries.mm-keywords)=
## MM 模块可用的关键词

下表列出 mm 块内与 MM 计算相关的全部关键词。 

:::{tabularcolumns} \Y{0.3}\Y{0.2}\Y{0.5}
:::
(tab:modelchemistries.mm-keywords-table)=
:::{flat-table} `%mm` 块输入关键词
:header-rows: 1
:class: longtable
:class: footnotesize
* - 关键词
  - 选项
  - 说明
* - `ShiftForceCoulomb`
  - `true`/`false`
  - 长程静电：采用力平移方案，默认为 true。该方案平移库仑势，使其在截断距离处为零。
* - `CoulombCutOff`
  - `<real>`
  - 距离（Å）。默认值：12 Å。
* - `SwitchForceLJ`
  - `true`/`false`
  - 启用力切换方案，默认为 true。LJ 相互作用在 `LJCutOffInner` 以内保持原样。在 `LJCutOffInner` 至 `LJCutOffOuter` 之间对 LJ 势施加平滑切换函数，使力在 `LJCutOffOuter` 处连续地降至零。
* - `LJCutOffInner`
  - `<real>`
  - 距离（Å）。默认值：10 Å。
* - `LJCutOffOuter`
  - `<real>`
  - 距离（Å）。默认值：12 Å。
* - `DielecConst`
  - `<real>`
  - 计算静电相互作用所用的介电常数。默认值：1。
* - `Coulomb14Scaling`
  - `<real>`
  - 1,4 原子对静电相互作用的缩放因子。默认值：1。
* - `PrintLevel`
  - `<int>`
  - 输出选项：取值为 0 至 4，0 表示无输出，1 表示常规输出，……
:::


一部分 MM 关键词也可通过 qmmm 块设置，见 {ref}`sec:multiscalesimulations.qmmm-keywords`。

:::{tabularcolumns} \Y{0.3}\Y{0.2}\Y{0.5}
:::
(tab:modelchemistries.mm-keywords-and-qmmm-keywords-table)=
:::{flat-table} 下列 `%mm` 块的输入关键词也可在 `%qmmm` 块中使用。
:class: footnotesize
:class: longtable
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `ORCAFFFilename`
  - `"<filename>"`
  - ORCA 力场 prms 文件的文件名。
* - `Do_NB_For_Fixed_Fixed`
  - `true`/`false`
  - 在非活性区域内也计算 MM-MM 非键相互作用，即计算非活性原子对的相互作用。默认为 `true`；对 `GOAT` 和 `Crystal-QMMM`，默认为 `false`。
* - `RIGID_MM_WATER`
  - `true`/`false`
  - 对活动区域中的 MM 水分子进行优化和分子动力学模拟。默认值为 `false`。
* - `ExtendActiveRegion`
  - `distance`
  - 将活性区域扩展为 activeRegionExt 的方案，另见[活性区域](sec:multiscalesimulations.qmmm-active)。`distance` 表示采用距离判据（范德华距离加 `Dist_AtomsAroundOpt`）。
* - 
  - `cov_bonds`
  - 仅添加与活性原子共价成键的原子。
* - 
  - `no`
  - 不向 activeRegionExt 添加任何原子。
* - `Dist_AtomsAroundOpt`
  - `<real>`
  - 在 `ExtendActiveRegion` 中加到范德华距离上的距离，单位为 Å。默认为 `0.`。
* - `OptRegion_FixedAtoms`
  - `{ints}`
  - 用于定义扩展活动区域的原子列表。默认为空列表。
* - `PrintOptRegion`
  - `true`/`false`
  - 额外输出优化区域的 xyz 和 trj 文件。默认为 `true`。
* - `PrintOptRegionExt`
  - `true`/`false`
  - 额外输出扩展优化区域的 xyz 和 trj 文件。默认为 `false`。
* - `PrintPDB`
  - `true`/`false`
  - 额外输出整个体系的 pdb 文件，几何优化时每轮迭代更新。默认为 `false`。
:::

