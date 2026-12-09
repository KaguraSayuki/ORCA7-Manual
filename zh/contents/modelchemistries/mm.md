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

-   **结构优化**：可进行各类[几何优化](sec:structurereactivity.optimization)，包括施加各种约束、优化过渡态、进行弛豫势能面扫描或使用 ScanTS。也可使用 L-Opt 和 L-OptH，并组合使用各类片段优化方式：固定片段、弛豫片段、仅弛豫片段内特定元素的原子，或将片段作为刚体处理。

-   **过渡态与最小能量路径**：MM 方法不能描述断键和成键，但构象变化或色散驱动的反应可完全在 MM 水平上研究。此类任务可使用 ORCA 的[弹性带法](sec:structurereactivity.optimization.neb)。

-   **构象搜索**：可用 ORCA 的 [GOAT](sec:structurereactivity.GOAT) 模块搜索构象。

-   **频率计算**：可进行常规[频率计算](sec:structurereactivity.frequencies)。如有需要，ORCA 会自动启用 {ref}`sec:structurereactivity.geomopt.partialhess`（部分 Hessian 振动分析，PHVA）{cite}`li2002theor`。此功能尚未针对 `IONIC-CRYSTAL-QMMM` 进行测试。

-   **分子动力学**：可通过[分子动力学](sec:moldyn)（MD）模块，使用 MM 进行 Born-Oppenheimer 分子动力学（BOMD）计算。

:::{Important}

MM 计算也可指定[活性区域](sec:multiscalesimulations.qmmm-active)，须通过 `%qmmm` 块[定义](sec:multiscalesimulations.qmmm-regions)。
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

-   **修改力场参数**：可在 ORCA 力场文件中直接修改特定原子或特定键的参数，灵活调整力场。这对过渡金属配合物等化学体系尤其有用。

-   **标准和非标准配体**：可方便地替换体系中的配体或添加新配体，见 {ref}`sec:modelchemistries.mm-orcaforcefield.prms`。

(sec:modelchemistries.mm-orcaforcefield.prms)=
### 生成与修改 ORCA 力场文件

获得 ORCAFF.prms 文件后，可按分子将其拆分为多个文件，也可为非标准分子生成新的 ORCAFF.prms 文件，再合并各个文件。下文分别说明。

(sec:modelchemistries.mm-orcaforcefield.prms-convff)=
#### 用 convff 将其他格式转换为 ORCAFF.prms

使用 -convff 标志，orca_mm 模块可将 CHARMM 的 psf 和 prm 文件、AMBER 的 prmtop 文件或 openff toolkit 的 xml 文件（Open Force Field，与 AMBER 兼容）转换为 ORCAFF 文件。输入选项如下：

```orca
orca_mm -convff <optional:-verbose> <FFInput> <PSFFILE> <PRMFILE(S)>

Keywords:
          <FFInput> = -CHARMM
          <FFInput> = -AMBER
          <FFInput> = -OPENMM
```

对于 CHARMM 拓扑，若已使用 QwikMD、psfgen 或其他 VMD 工具为包含标准残基的体系生成 psf 文件，转换时须同时提供 psf 文件及相应的 prm 文件：

```orca
CHARMM example:
orca_mm -convff -CHARMM 1C1E.psf par_all36_prot.prm toppar_water_ions_namd.str
```

ORCA 也可将 Amber 拓扑转换为 ORCAFF 文件，此时只需 prmtop 文件：

```orca
AMBER example:
orca_mm -convff -AMBER complex.prmtop
```

对于 openff toolkit 生成的与 AMBER 兼容的 xml 拓扑，转换为 ORCAFF 格式只需提供 xml 文件：

```orca
OPENFF example:
orca_mm -convff -OPENMM complex.xml
```

#### 用 splitff 拆分力场文件

一个 ORCAFF.prms 文件可拆分成多个文件。例如，QWikMD 生成的 psf 文件可能包含配体等非标准分子。可先拆出配体的参数，将配体质子化，再用 orca_mm 的 makeff 选项生成简单的 ORCAFF.prms 文件，最后用 mergeff 将新的配体 ORCAFF.prms 文件并入主体体系的力场文件。只能按彼此没有成键连接的片段拆分文件。

输入选项如下：

```orca
orca_mm -splitff <optional:-verbose> <ORCAFFFILE> <A1> <optional:A2> ... 

Keywords:

          <ORCAFFFILE>  = ORCA forcefield file.
          <A1>          = Atom number of first atom of fragment that should belong 
                           to a new ORCA forcefield file
          <A2>          = Atom number of first atom of fragment that should belong 
                           to a new ORCA forcefield file
          ...           = More split atoms possible
          Note that atoms start counting at 1.
          
Example:
orca_mm -splitff 1C1E_substrate_noH.ORCAFF.prms 7208
```

:::{Important}
传给 `orca_mm` 的原子索引从 1 开始！
:::

#### 用 mergeff 合并力场文件

如果 ORCA 计算需要合并多个 ORCAFF.prms 文件，例如标准分子和非标准分子各自的文件，可使用 mergeff。

输入选项如下：

```orca
orca_mm -mergeff <optional:-verbose> <ORCAFFFILE1> <ORCAFFFILE2> ... 

Keywords:

          <ORCAFFFILE1>   = First ORCA forcefield file
          <ORCAFFFILE2>   = Second ORCA forcefield file
          ...             = More ORCA forcefield files possible
          
Example:
orca_mm -mergeff 1C1E.ORCAFF.prms substrate_withH.ORCAFF.prms
```

#### 用 repeatff 重复力场文件

需要将同一个 ORCAFF.prms 文件的内容重复多次时，可使用 repeatff。

输入选项如下：

```orca
orca_mm -repeatff <optional:-verbose> <ORCAFFFILE> <A>
          <ORCAFFFILE>      = ORCA forcefield file.
          <A>               = Factor (integer) defining how often this forcefield file should be repeated.
          
Example:
orca_mm -mergeff methanol.ORCAFF.prms 580
```

例如，给分子添加溶剂时，需要在溶质周围加入多个溶剂分子。可先将溶剂的力场参数重复 N 次，再将溶质的 prms 文件与所得的溶剂 prms 文件合并。

#### 用 splitpdb 拆分 PDB 文件

拆分 ORCAFF.prms 文件时，还需相应拆分 pdb 文件。可将其拆分成任意数目的独立文件。

该命令可与 splitff 配合使用。

输入选项如下：

```orca
orca_mm -splitpdb <optional:-verbose> <PDBFILE> <A1> <optional:A2> ... 

Keywords:

          <PDBFILE> = PDB file.
          <A1>      = Atom number of first atom of fragment that should belong 
                       to a new ORCA forcefield file
          <A2>      = Atom number of first atom of fragment that should belong 
                       to a new ORCA forcefield file
          ...       = More split atoms possible
          Note that atoms start counting at 1.
          
Example:
orca_mm -splitpdb 1C1E_substrate_noH.pdb 7208
```

#### 用 mergepdb 合并 PDB 文件

当 ORCA 计算需要合并多个 PDB 文件时，可使用 mergepdb。例如，可合并蛋白质与一个或多个配体；也可将从复合物中取出并修改过的配体重新并入复合物的 PDB 文件。

该命令可与 mergeff 配合使用。

输入选项如下：

```orca
orca_mm -mergepdb <optional:-verbose> <1PDBFILE> <2PDBFILE> ... 

Keywords:

          <1PDBFILE>   = First PDB file
          <2PDBFILE>   = Second PDB file
          ...          = More PDB files possible
          
Example:
orca_mm -mergepdb 1C1E.pdb substrate_withH.pdb
```

(sec:modelchemistries.mm-orcaforcefield-makeff)=
#### 用 makeff 生成简单力场

orca_mm 工具可为分子生成近似力场，并以 ORCAFF.prms 格式保存。其中 LJ 系数取自 UFF 参数，部分电荷来自简单的 PBE 或 XTB 计算。所得拓扑的精度不及原始 CHARMM 拓扑，但可用于近似描述该分子。可将该分子置于 QM 区（此时至少具备所需的 LJ 系数），也可将其作为非活性旁观分子放在 MM 区中离研究区域较远的位置。后一种情况下，由于缺少成键参数，该分子必须保持非活性。不过，仍可在 MM 水平上将其作为刚体优化，调整它相对于周围环境的位置和取向，见 {ref}`sec:structurereactivity.optimization.lbfgs` 及其在 QM/MM 计算中的用法 {ref}`sec:multiscalesimulations.qmmm-lopt`。

输入选项如下：

```orca
orca_mm -makeff <optional:-verbose> <XYZ/PDBFILE> <optional:-C CHARGE> 
                <optional:-M MULT> <optional:-nproc N> <optional:-CHARGE_OPTIONS>

Keywords:

          <CHARGE>              = charge of system
          <MULT>                = multiplicity of system
          <-nproc N>            = number of processors (Default 1) 
          <-CHARGE_OPTIONS>     =   Structure            Charge calculation
               <-PBE>                input                     PBE
               <-PBEOpt>             PBE opt.                  PBE
               <-PBEOptH>            PBE H-opt.                PBE
               <-XTB>                input                     XTB
               <-XTBOpt>             XTB opt.                  XTB
               <-XTBOptH>            XTB H-opt.                XTB
               <-XTBOptPBE>          XTB opt.                  PBE
               <-noChargeCalc>       distribute net charge evenly

               PBE Opt and SP level: RI-PBE/def2-SVP CPCM(Water), CHELPG charges
               XTB Opt and SP level: GFN2-XTB GBSA(Water), Mulliken partial charges
          
Example:
orca_mm -makeff substrate_withH.xyz -M 2 -XTBOptPBE
```

ORCA 根据简单的距离规则生成键，从而确定应在何处向 QM 和 MM 原子之间添加连接原子，另见 {ref}`sec:multiscalesimulations.qmmm-boundary`。对于使用 makeff 生成 ORCAFF.prms 的分子，建议将整个分子置于 QM 区或整个置于 MM 区，除非已妥善处理电荷分布，使 QM 和 MM 子体系均具有整数电荷。

(sec:modelchemistries.mm-orcaforcefield-getHDist)=
#### 用 getHDist 获取原子与氢之间的标准键长

定义连接原子时，ORCA 内置了 C、N 和 O 分别与氢成键的标准键长，用户也可修改，见 {ref}`sec:multiscalesimulations.qmmm-boundary`。若 QM-MM 边界的 QM 侧有其他类型的原子，则必须指定其到连接原子的距离。为此可向 ORCA 提供文件，列出各类原子与氢之间的标准键长。可用以下命令生成该文件：

输入选项如下：

```orca
orca_mm -getHDist <optional:-verbose> <XYZ/PDBFILE>
          
Example:
orca_mm -getHDist 1C1E.xyz
```

随后可修改此文件、补入所需数值，并将其指定为 QMMM 计算的输入。

(sec:modelchemistries.mm-orcaforcefield-ioniccrystal)=
#### 为 IONIC-CRYSTAL-QMMM 创建 ORCAFF.prms 文件

进行 IONIC-CRYSTAL-QMMM 计算（见 {ref}`sec:multiscalesimulations.ionic-cryst-qmmm`）需要包含初始电荷和连接关系的 ORCAFF.prms 文件。如果没有使用 `orca_crystalprep` 工具（见 {ref}`sec:utilities.crystalprep`）准备这类计算，也可通过以下命令直接生成 ORCAFF.prms 文件：

```orca
orca_mm -makeff <XYZ/PDBFILE> -CEL <ELEMENT1> <OXIDATION_STATE1> 
                              -CEL <ELEMENT2> <OXIDATION_STATE2>

Keywords:

          <ELEMENT1>             = element name
          <OXIDATION_STATE1>     = formal oxidation state of element 1
          ...                    = More elements possible
          
Example:
orca_mm -makeff na4cl4.xyz -CEL Na 1.0 -CEL Cl -1.0
```

这里的 na4cl4.xyz 是超胞结构文件，可包含数万个原子。

:::{Note}

对于含有多种氧化态、情况较为复杂的超胞（如 Co$_3$O$_4$），可用 {ref}`sec:utilities.crystalprep` 工具方便地生成 ORCAFF.prms 文件。
:::

(sec:modelchemistries.nonbondint)=
## 非键相互作用的计算

(sec:modelchemistries.nonbondint.fs)=
### 有限体系

对于含数十万个原子的超大体系，MM 计算的瓶颈可能是非键相互作用的计算；QM/MM 计算采用快速 QM 方法（如 XTB、AM1）或 QM 区很小时也可能如此。ORCA 的 MM 实现提供了多种加速非键计算的方案。其中两种截断长程相互作用，另一种适用于设置了活性区域的计算，即仅使体系的一部分参与运动或优化。有关活性区域的更多说明见 {ref}`sec:multiscalesimulations.qmmm-active`。

(sec:modelchemistries.nonbondint.fs.force-switch)=
#### LJ 相互作用的力切换

LJ 相互作用的力切换方案（见文献 {cite}`steinbach1996`）使用平滑切换函数，在外截断距离 `LJCutOffOuter` 处平滑截断 LJ 势能。如果关闭切换，LJ 相互作用不会在 `LJCutOffOuter` 处截断。`LJCutOffInner` 指定切换函数开始起作用的距离，使范德华势在 `LJCutOffOuter` 处平滑降为零，并保证力在 `LJCutOffOuter` 处也连续地降为零。`LJCutOffInner` 必须始终小于 `LJCutOffOuter`。

```orca
%mm
 SwitchForceLJ true       # Use the switch force scheme for the LJ interaction.
                          # Default: true. 
 LJCutOffInner 10.        # Distance (in Ang). Default: 10 Ang.
 LJCutOffOuter 12.        # Distance (in Ang). Default: 12 Ang.
end
```

(sec:modelchemistries.nonbondint.fs.force-shifting)=
#### 静电相互作用的力平移

静电相互作用的力平移方案（见文献 {cite}`steinbach1996`）使静电势在截断距离 `CoulombCutOff` 处降为零。若关闭平移，静电相互作用不会在 `CoulombCutOff` 处截断。

```orca
%mm
 ShiftForceCoulomb true   # Use the shift force scheme for the Coulomb interaction.
                          # Default: true. 
 CoulombCutOff 12.        # Distance (in Ang). Default: 12 Ang.
end
```

(sec:modelchemistries.nonbondint.fs.neglet-nonint-nonactive-region)=
#### 忽略非活性区域内部的非键相互作用

在结构优化和 MD 模拟中使用活性区域（见 {ref}`sec:multiscalesimulations.qmmm-active`）时，对两个原子均非活性的原子对，可忽略其 MM 非键相互作用而不损失结果精度。只要非活性原子在两个结构中的位置相同，所得相对能量也是正确的。如果非活性区域中的原子位置不同，则应在最后的单点能计算中计入全部非键相互作用。此选项默认关闭。


```orca
%mm
 Do_NB_For_Fixed_Fixed true # Compute MM-MM nonbonded interaction also for 
                            # non-active atom pairs. Default true.
end
```


```{index} 周期性边界条件
```
(sec:modelchemistries.nonbondint.pbc)=
### 周期性边界条件

从 7.0 版起，ORCA 支持结合最小镜像约定的周期性边界条件（PBC）。对于短程非键项，计算原子 $i$ 和 $j$ 之间的距离时，使用 $j$ 的所有周期镜像中最靠近 $i$ 的一个：

(fig:modelchemistries.nonbondint.pbc.figure-mic)=
```{figure} ../../images/pbc/pbc-mic.*
:width: 90%
:align: center

周期体系中的最小镜像约定。
```

(sec:modelchemistries.nonbondint.pbc.box)=
#### 定义模拟盒

ORCA 支持三斜模拟盒。模拟盒由三个盒矢量的长度 $a$、$b$、$c$ 及夹角定义：$\alpha$ 为 $\mathbf{b}$ 与 $\mathbf{c}$ 的夹角，$\beta$ 为 $\mathbf{a}$ 与 $\mathbf{c}$ 的夹角，$\gamma$ 为 $\mathbf{a}$ 与 $\mathbf{b}$ 的夹角。ORCA 根据这些值构建模拟盒，使矢量 $\mathbf{a}$ 沿 $x$ 轴、矢量 $\mathbf{b}$ 位于 $xy$ 平面内：

$$
\mathbf{a}=(a,0,0), \qquad \mathbf{b}=(b\cos\gamma,\; b\sin\gamma,\; 0), \qquad \mathbf{c}=(c_x,\,c_y,\,c_z),
$$ (eqn:modelchemistries.pbc.box.eq1)

其中

$$
\begin{aligned}
c_x &= c\cos\beta, 
\\
c_y &= c\,(\cos\alpha-\cos\beta\cos\gamma)/\sin\gamma
\\
c_z &= \sqrt{c^2-c_x^2-c_y^2}.
\end{aligned}
$$ (eqn:modelchemistries.pbc.box.eq2)

此外，模拟盒不能过度倾斜，须满足：

$$
|b\cos\gamma| \leq \frac{a}{2}, \quad |c\cos\beta| \leq \frac{a}{2}, \quad |c_y| \leq \frac{b\sin\gamma}{2}.
$$ (eqn:modelchemistries.pbc.box.eq3)

(sec:modelchemistries.nonbondint.pbc.cutoff)=
#### 选择截断距离

最小镜像约定要求，截断非键相互作用的半径 $R_c$ 不得超过最短盒矢量长度的一半，否则会同时计入多个镜像：

$$
R_c < \frac{1}{2}\operatorname{min}(|a|, |b|, |c|)
$$ (eqn:modelchemistries.pbc.cutoff.eq1)

为保证只需考虑中心盒周围的 26 个盒子，还须满足：

$$
R_c < \frac{1}{2}\operatorname{min}(a_x, b_y, c_z)
$$ (eqn:modelchemistries.pbc.cutoff.eq2)

若使用基于网格的原子对搜索，还须满足以下条件：

$$
R_c < \frac{d_{\alpha}}{2.5} 
$$ (eqn:modelchemistries.pbc.cutoff.eq3)

其中，$d_{\alpha}$ 是晶胞相对两面间的距离。网格搜索将模拟盒划分为宽度至少为 $R_c/2$ 的子格：

$$
n_{\alpha} = \lfloor \frac{d_{\alpha}}{(R_{c}/2)} \rfloor = \lfloor \frac{2d_{\alpha}}{R_{c}} \rfloor
$$ (eqn:modelchemistries.pbc.cutoff.eq10)

每个原子只需与邻近子格中的原子比较，搜索范围最多延伸两个子格。因此，每个方向至少需要五个子格，式 {eq}`eqn:modelchemistries.pbc.cutoff.eq3` 保证了这一条件。这样便可跳过远超截断距离的原子，建立原子对列表的成本从简单搜索的 $O(N^2)$ 降至 $O(N)$。因此默认采用网格搜索。

(fig:modelchemistries.pbc.cutoff.figure-gridsearch)=
```{figure} ../../images/pbc/pbc-gridsearch.*
:width: 100%
:align: center

基于网格的原子对搜索。
```

:::{tip}
若库仑和 Lennard-Jones 相互作用使用同一截断距离（`PBCCutoffCoul` = `PBCCutoffLJ`），只需建立一份共用的原子对列表；若截断距离不同，则须分别建表，计算成本也随之增加。
:::

(sec:modelchemistries.nonbondint.pbc.spme)=
#### 长程相互作用：平滑粒子网格 Ewald 方法

平滑粒子网格 Ewald（SPME）方法 {cite}`essmann1995spme` 可处理周期体系中的静电和色散等长程相互作用。其基本思想是将缓慢且有条件收敛的求和改写为两个快速且绝对收敛的级数，即实空间直接求和与 Fourier 空间倒格求和，再加一个校正项。该求和仅对总电荷为零的晶胞有定义，因此体系必须电中性。
对于静电相互作用，总能量为 $E_\text{Coul}=E_\text{Coul,dir}+E_\text{Coul,rec}+E_\text{Coul,corr}$，各项如下：

$$
E_{\text{Coul,dir}} = \frac{1}{2} \sum_{n}^{*} \sum_{i,j=1}^{N} \frac{q_i q_j \operatorname{erfc}(\beta |\mathbf{r}_j-\mathbf{r}_i+\mathbf{n}|)}{|\mathbf{r}_j-\mathbf{r}_i+\mathbf{n}|},
$$ (eqn:modelchemistries.pbc.spme.eq1)

$$
E_{\text{Coul,rec}} = \frac{1}{2 \pi V} \sum_{\mathbf{m}\neq 0} \frac{\operatorname{exp}(-\pi^2\mathbf{m}^2/\beta^2)}{\mathbf{m}^2}S_q(\mathbf{m})S_q(-\mathbf{m}),
$$ (eqn:modelchemistries.pbc.spme.eq2)

$$ 
E_{\text{Coul,corr}} = - \frac{1}{2} \sum_{(i,j) \in M} \frac{q_iq_j \operatorname{erf}(\beta|\mathbf{r}_i-\mathbf{r}_j|)}{|\mathbf{r}_i-\mathbf{r}_j|} - \frac{\beta}{\sqrt{\pi}}\sum_{i=1}^{N}q_i^2
$$ (eqn:modelchemistries.pbc.spme.eq3) 

其中，$N$ 为原子数，$V$ 为模拟盒体积，$\mathbf{n}$ 为晶格矢量，$q_i$ 为原子电荷，$\mathbf{r}_i$ 为原子 $i$ 的位置，$\mathbf{m}$ 为倒格矢量，$S_q(\mathbf{m}) = \sum_j q_j\, e^{2\pi i \mathbf{m}\cdot\mathbf{r}_j}$ 为结构因子。式 {eq}`eqn:modelchemistries.pbc.spme.eq1` 中的星号表示：对于 $\mathbf{n}=0$，略去 $i=j$ 或 $(i,j) \in M$ 的项。这里 $M$ 称为*排除原子对列表*，包含不计算非键相互作用的原子对。具体而言，间隔一根或两根共价键的原子对（分别为 1-2 和 1-3 对）属于 $M$；间隔三根共价键的原子（1-4 对）则采用缩放参数或专门指定的参数计算相互作用。若两个原子之间有多条不同长度的连接路径（如小环），则按最短路径分类。由于倒空间求和包含所有原子对，$E_\text{Coul,corr}$ 的第一项扣除排除原子对的倒空间贡献，第二项通常称为*自能*，用于扣除各电荷与自身的相互作用。直接求和按因子 $s_{14}$ 缩放 1-4 对的相互作用；倒空间求和包含其完整相互作用，因此校正项还须扣除倒空间贡献中多计的 $1-s_{14}$ 部分。参数 $\beta$ 调节直接求和与倒空间求和之间的计算量分配，不改变总能量。它由截断距离 $R_c$ 和容差 $\varepsilon_\text{C}$（`PBCEpsilonCoul`）决定：

$$
\operatorname{erfc}(\beta R_c) = \varepsilon_\text{C} .
$$ (eqn:modelchemistries.pbc.spme.eq4)

较小的容差（较大的 $\beta$）使直接求和更准确，但倒空间求和需要更密的网格。

倒空间求和在网格上进行：先通过 B 样条插值将原子电荷分配到网格上，再用三维快速 Fourier 变换（FFT）求和，计算成本为 $O(N\log N)$。精度取决于网格间距和 B 样条的阶数。
ORCA 的 FFT 实现要求各方向上的网格点数均为 2 的幂。因此，ORCA 取能使网格间距不超过 `MaxSpacingFFT` 指定值的最小 2 的幂，输出中列出的实际间距可能小于指定值。
由于使用了网格插值，所有原子所受的 SPME 倒空间力之和不严格为零，会导致质心缓慢地作布朗运动。因此，按照文献 {cite}`essmann1995spme` 的建议，程序从每个原子所受的力中扣除平均净力。

对色散作用可导出类似的方程。

原子 $i$ 与 $j$ 之间的 Lennard-Jones（LJ）相互作用为 $C_{12,ij}/r^{12} - C_{6,ij}/r^6$。其中只有色散项用 SPME 处理；排斥项衰减足够快，可全部在截断距离内计算。

在静电计算中，每对原子的相互作用取决于两个原子电荷的乘积 $q_iq_j$。类似地，色散的 SPME 形式要求每对原子的系数可写为两个原子量的乘积：

$$
C_{6,ij} = \lambda_i \lambda_j, \qquad \lambda_i = C_{6,ii}^{1/2},
$$ (eqn:modelchemistries.pbc.spme.eq5)

其中，$\lambda_i$ 所起的作用相当于原子 $i$ 的电荷。几何组合规则严格满足这一条件。此时，色散能与静电能一样分为三项：

$$
E_{\text{LJ,dir}} = \frac{1}{2} \sum_{\mathbf{n}}^{*} \sum_{i,j=1}^{N} [ \frac{C_{12,ij}}{r^{12}} - C_{6,ij}\,\frac{g_6(\beta r)}{r^6}], \qquad r = |\mathbf{r}_j-\mathbf{r}_i+\mathbf{n}|,
$$ (eqn:modelchemistries.pbc.spme.eq6)

$$
E_{\text{LJ,rec}} = -\frac{\pi^{3/2}}{3V} \sum_{\mathbf{m}} S_\lambda(\mathbf{m})S_\lambda(-\mathbf{m}) [ (\frac{\beta^3}{2} - \beta\pi^2\mathbf{m}^2) \operatorname{exp}(-\pi^2\mathbf{m}^2/\beta^2) + \pi^{7/2}|\mathbf{m}|^3 \operatorname{erfc}(\frac{\pi|\mathbf{m}|}{\beta})],
$$ (eqn:modelchemistries.pbc.spme.eq7)

$$
E_{\text{LJ,corr}} = \frac{1}{2} \sum_{(i,j)\in M} \lambda_i\lambda_j\,\frac{1-g_6(\beta r_{ij})}{r_{ij}^6} + \frac{\beta^6}{12}\sum_{i=1}^{N}\lambda_i^2 ,
$$ (eqn:modelchemistries.pbc.spme.eq8)

其中

$$
g_6(x) = e^{-x^2}\left(1 + x^2 + \frac{x^4}{2}\right),
$$ (eqn:modelchemistries.pbc.spme.eq9)

$S_\lambda(\mathbf{m}) = \sum_j \lambda_j\, e^{2\pi i\,\mathbf{m}\cdot\mathbf{r}_j}$，倒空间求和包含 $\mathbf{m}=0$，$M$ 包含排除的原子对。式 {eq}`eqn:modelchemistries.pbc.spme.eq6` 中的星号表示：在 $\mathbf{n}=0$ 时，略去 $i=j$ 或 $(i,j)\in M$ 的项。与库仑相互作用一样，每对原子相互作用的 $g_6$ 部分计入直接求和，其余 $1-g_6$ 部分计入倒空间求和；校正项扣除排除原子对的倒空间贡献及自相互作用。色散的分拆参数与静电项类似，由截断距离和容差 $\varepsilon_\text{LJ}$（`PBCEpsilonLJ`）确定：$g_6(\beta R_c) = \varepsilon_\text{LJ}$。

对于 Lorentz-Berthelot 等其他组合规则，系数不能直接因式分解。Lorentz-Berthelot 系数须展开为七个可因式分解的项，每项各需一个结构因子和一次倒空间求和，即共需七次 FFT {cite}`essmann1995spme`。ORCA 采用几何系数 $\lambda_i\lambda_j$ 仅计算一次倒空间求和（式 {eq}`eqn:modelchemistries.pbc.spme.eq7`），而将下述差值

$$
\Delta C_{6,ij} = C_{6,ij} - \lambda_i \lambda_j
$$ (eqn:modelchemistries.pbc.spme.eq10)

按 Wennberg 等人的方法 {cite}`wennberg2013geomcomb`{cite}`wennberg2015deltac6` 在直接求和中校正，得到

$$
E_{\text{LJ,dir}} = \frac{1}{2} \sum_{\mathbf{n}}^{*} \sum_{i,j=1}^{N} \left[ \frac{C_{12,ij}}{r^{12}} - C_{6,ij}\,\frac{g_6(\beta r)}{r^6} - \Delta C_{6,ij}\,\frac{1-g_6(\beta r)}{r^6} \right].
$$ (eqn:modelchemistries.pbc.spme.eq11)

最后一项扣除用 $\lambda_i\lambda_j$ 计算的倒空间贡献，代之以采用实际系数 $C_{6,ij}$ 计算的贡献，使截断范围内每对原子的直接项与倒空间项相加后恰为 $-C_{6,ij}/r^6$。截断距离之外的色散仍用几何系数近似处理。由于这只涉及长程部分，误差相对于总能量很小，计算效率却显著提高。采用几何组合规则时，$\Delta C_{6,ij}=0$，式 {eq}`eqn:modelchemistries.pbc.spme.eq11` 即化为式 {eq}`eqn:modelchemistries.pbc.spme.eq6`。

在库仑与 Lennard-Jones 相互作用的实现中，1-4 对倒空间贡献的校正位置不同。两者的倒空间求和最初都包含未经缩放的贡献。对于库仑相互作用，多计的倒空间贡献由式 {eq}`eqn:modelchemistries.pbc.spme.eq3` 的校正项扣除；对于 Lennard-Jones 相互作用，相应校正则通过 $\Delta C_6$ 项直接施加在实空间求和中。因此，式 {eq}`eqn:modelchemistries.pbc.spme.eq8` 只校正 1-2 对和 1-3 对的贡献。

在较高输出级别下，ORCA 还会输出柔性分子的非键相互作用应力张量 $V\boldsymbol\Pi$（原子维里）{cite}`essmann1995spme`。目前该量仅供诊断，尚未用于其他计算。

(sec:modelchemistries.nonbondint.pbc.basicusage)=
#### 基本用法

```orcainput
! MM

%mm
ORCAFFFilename  "system.ORCAFF.prms"
DoPBC           true
CellLengthA     20.0
CellLengthB     20.0
CellLengthC     20.0
CellAngleAlpha  90.0
CellAngleBeta   90.0
CellAngleGamma  90.0
end

*xyzfile 0 1 system.xyz
```

PBC 模块可用于几何优化和简单的分子动力学模拟（例如，周期体系尚不支持 NPT 系综）。目前尚不支持 QM/MM 计算。使用关键词 `! ENGRAD` 还可计算梯度；如需将其输出到文件中，应将 `PrintLevel` 设为大于 `2` 的值。

(sec:modelchemistries.mm-rigid-TIP3P)=
## 刚性水分子

TIP3P 水模型可能因其参数化方式而需要作为刚体处理，请查阅所用力场的具体规定。
ORCA 提供了一个关键词，可对所有活性 MM 水分子自动施加刚性约束。
在几何优化和 MD 模拟中，可用以下关键词约束这些水分子的键长和键角：

```orca
%mm
 Rigid_MM_Water false       # Default: false. 
end
```

(sec:modelchemistries.mm-keywords)=
## MM 模块的可用关键词

下表列出 mm 块内与 MM 计算相关的全部关键词。

:::{tabularcolumns} \Y{0.3}\Y{0.2}\Y{0.5}
:::
(tab:modelchemistries.mm-keywords-table)=
:::{flat-table} `%mm` 块输入关键词
:class: footnotesize
:class: longtable
:header-rows: 1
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
  - 输出级别可取 0 至 4，0 表示无输出，1 表示常规输出，依此类推。
:::


一部分 MM 关键词也可通过 qmmm 块设置，见
{ref}`sec:multiscalesimulations.qmmm-keywords`。

:::{tabularcolumns} \Y{0.3}\Y{0.2}\Y{0.5}
:::
(tab:modelchemistries.mm-keywords-and-qmmm-keywords-table)=
:::{flat-table} 也可通过 `%qmmm` 块设置的 `%mm` 块关键词
:class: footnotesize
:class: longtable
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `ORCAFFFilename`
  - `"<filename>"`
  - ORCA 力场 prms 文件名。
* - `Do_NB_For_Fixed_Fixed`
  - `true`/`false`
  - 在非活性区域内也计算 MM-MM 非键相互作用，即计算非活性原子对的相互作用。默认为 `true`；对 `GOAT` 和 `Crystal-QMMM`，默认为 `false`。
* - `RIGID_MM_WATER`
  - `true`/`false`
  - 对活性 MM 水分子进行刚性优化和 MD 模拟。默认为 `false`。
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
  - 用于定义扩展活性区域的原子列表。默认为空列表。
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

:::{tabularcolumns} \Y{0.3}\Y{0.2}\Y{0.5}
:::
(tab:modelchemistries.pbc-keywords-table)=
:::{flat-table} `%mm` 块中与周期性边界条件相关的关键词
:class: footnotesize
:class: longtable
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `DoPBC`
  - `true`/`false`
  - 将体系作为周期体系处理（默认值：false）。
* - `CellLengthA`
  - `<real>`
  - 晶胞矢量 $\mathbf{a}$ 的长度（Å）。
* - `CellLengthB`
  - `<real>`
  - 晶胞矢量 $\mathbf{b}$ 的长度（Å）。
* - `CellLengthC`
  - `<real>`
  - 晶胞矢量 $\mathbf{c}$ 的长度（Å）。
* - `CellAngleAlpha`
  - `<real>`
  - 晶胞矢量 $\mathbf{b}$ 与 $\mathbf{c}$ 的夹角 $\alpha$（度）。
* - `CellAngleBeta`
  - `<real>`
  - 晶胞矢量 $\mathbf{a}$ 与 $\mathbf{c}$ 的夹角 $\beta$（度）。
* - `CellAngleGamma`
  - `<real>`
  - 晶胞矢量 $\mathbf{a}$ 与 $\mathbf{b}$ 的夹角 $\gamma$（度）。
* - `PBCCutoffCoul`
  - `<real>`
  - 库仑相互作用的实空间截断距离（Å；默认值：9.0）。
* - `PBCCutoffLJ`
  - `<real>`
  - Lennard-Jones 相互作用的实空间截断距离（Å；默认值：9.0）。
* - `PBCEpsilonCoul`
  - `<real>`
  - 库仑直接求和在截断距离处的相对容差，决定库仑项的 Ewald 分拆参数 $\beta$（默认值：1e-5）。
* - `PBCEpsilonLJ`
  - `<real>`
  - LJ 直接求和在截断距离处的相对容差，决定 LJ 项的 Ewald 分拆参数 $\beta$（默认值：1e-5）。
* - `MaxSpacingFFT`
  - `<real>`
  - 最大网格间距，由此确定最少网格点数（Å；默认值：1.2）。LJ 与库仑项共用网格。
* - `BsOrder`
  - `<int>`
  - B 样条阶数（默认值：4）。
* - `PotShift`
  - `true`/`false`
  - 平移势能，使其在截断距离处为零（默认值：false）。
* - `PBCPairSearch`
  - `0`/`1`
  - 构建原子对列表的算法：0 为简单搜索，1 为网格搜索（默认值：1）。
* - `PrintLevel`
  - `<int>`
  - 输出级别可取 0 至 4：0 无输出，1 最少，2 常规，3 详细，4 调试。
:::
