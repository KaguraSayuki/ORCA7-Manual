```{index} 晶体 QMMM
```
(sec:multiscalesimulations.cryst-qmmm)=
# CRYSTAL-QMMM

ORCA 提供两种用于模拟扩展体系的 CRYSTAL-QMMM 方法：

-   [MOL-CRYSTAL-QMMM](sec:multiscalesimulations.mol-cryst-qmmm) 适用于分子晶体。

-   [IONIC-CRYSTAL-QMMM](sec:multiscalesimulations.ionic-cryst-qmmm) 适用于半导体和绝缘体。

本节介绍两种方法共有的概念和关键词。ORCA 是面向分子的程序，无法进行周期性计算，但过去已有研究借助嵌入团簇模型，用 ORCA 模拟离子固体的特定性质（例如文献 {cite}`Dittmer2019`）。自 ORCA 5 起提供的 CRYSTAL-QMMM 方法简化了此类嵌入团簇计算的准备与运行。用户需提供足够大、能够代表该晶体的超胞结构，并给出 QM 原子列表。QM 区应位于超胞中心区域。QM 原子嵌入超胞的其余部分，即周围的 MM 原子中；这些 MM 原子以原子中心点电荷表示，对 QM 计算产生影响。下面说明如何得到这些电荷。

(sec:multiscalesimulations.cryst-qmmm-charge-conv)=
## QM 区与 MM 区之间的电荷收敛

CRYSTAL-QMMM 方法的核心思想是使 QM 原子与 MM 原子的电荷达到自洽收敛。为此，根据 QM 原子的 CHELPG 电荷自洽更新 MM 电荷。`IONIC-CRYSTAL-QMMM` 的这一做法源于文献 {cite}`Dittmer2019`，`MOL-CRYSTAL-QMMM` 的做法源于文献 {cite}`Bjornsson2012`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.2}\Y{0.4}
:::

(tab:multiscalesimulations.cryst-qmmm-charge-conv)=
:::{flat-table} `!IONIC-CRYSTAL-QMMM` 或 `MOL-CRYSTAL-QMMM` 的电荷收敛设置关键词
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `Conv_Charges`
  - `true`/`false`
  - 是否采用电荷收敛方案。默认为 `true`。
* - `Conv_Charges_MaxNCycles`
  - `<int>`
  - 电荷收敛迭代次数上限。MOL-CRYSTAL-QMMM 默认为 `30`，IONIC-CRYSTAL-QMMM 默认为 `50`。
* - `Conv_Charges_ConvThresh`
  - `<real>`
  - 相邻两轮电荷迭代之间，各原子类型的最大电荷变化所用的收敛阈值（默认：`0.01`）。
* - `Scale_FormalCharge_MMAtom`
  - `<real>`
  - 在 CRYSTAL-QMMM 的 QM 部分计算中，MM 原子电荷乘以此因子。默认为 `1.`。
:::
:::{raw} latex
\endgroup
:::




几何优化时，电荷收敛迭代可以只在开始时执行、每隔 N 个几何步执行，或在每个几何步执行，通过以下关键词设置：

```orca
%geom
  ReConvCharge 1 # default is 1. Redo charge convergence scheme every N steps.
end
```

达到电荷收敛后，收敛电荷会写入 `basename.convCharges.ORCAFF.prms`。后续计算可使用相同或不同的电子结构设置，通过以下关键词组合复用该文件：

```orca
!IONIC-CRYSTAL-QMMM    or    !MOL-CRYSTAL-QMMM
%qmmm
  Conv_Charges false
  ORCAFFFilename "firstjob.convCharges.ORCAFF.prms"
end
```

## MM-MM 相互作用

与其他多尺度方法（QMMM、QM/QM2、QM/QM2/MM）不同，这里仅将 MM 区视为对 QM 区的微扰。由于 MM-MM 相互作用（成键和非键作用）不会影响 QM-MM 相互作用，程序不计算它们。因此，在 CRYSTAL-QMMM 的优化、频率等计算中，活性区应仅包含 QM 区原子。

## 准备 CRYSTAL-QMMM 计算

可使用 {ref}`sec:utilities.crystalprep` 模块准备 CRYSTAL-QMMM 所需的结构与输入文件。

(sec:multiscalesimulations.mol-cryst-qmmm)=
## MOL-CRYSTAL-QMMM

此方法采用加和式 QM/MM 方案，QM 区与 MM 区之间只有非键相互作用。两区之间的 Lennard-Jones 相互作用采用 UFF 力场的范德华参数计算。电荷收敛迭代从所有 MM 原子电荷均为零开始，直到 QM 原子的 CHELPG 电荷和 MM 点电荷达到自洽。

`MOL-CRYSTAL-QMMM` 所需的输入结构是由相同分子单元重复排列而成的超胞。各分子内部的原子排序必须一致，且各分子单元的原子应逐个单元连续列出。`MOL-CRYSTAL-QMMM` 作业的最简输入如下。

```orca
%qmmm
  NUnitCellAtoms 16      # provide the number of atoms per molecular subunit
  QMAtoms {160:175} end  # QM atoms, should be in central part of the supercell. 
                         # Must be at least one complete molecular subunit.
end
```

:::{Note}
对分子晶体，假定整个超胞由电荷均为零的重复单元构成。QM 区应由一个或多个这样的电中性单元组成。
:::

### 扩展 QM 区

ORCA 可通过 `HFLayers` 关键词将 QM 区扩展一层或多层分子亚单元。原先由 `QMAtoms` 输入定义的 QM 区称为 QM 核心区。使用 `HFLayers` 时，ORCA 将 QM 核心区周围指定层数的分子亚单元纳入 QM 区，并按距离判据识别各层分子亚单元。

```orca
%qmmm
  HFLayers 0                       # default 0
  HFLayerGTO "LANL2DZ"             # default. Use this basis set for the 
                                   # HFLayer atoms
  HFLayerECP "HayWadt"             # default. Use these ECPs for the HFLayer atoms
  Conv_Charge_UseQMCoreOnly true   # only use the QM core region for the charge 
                                   # convergence scheme
end
```

HFLayer 可视为所关注的分子单元（最初的 QM 原子）与周围分子单元之间的缓冲区。使用 `HFLayers` 的理由包括：

-   在使用 `HFLayers` 的 DLPNO 计算中，程序自动启用 DLPNO 多层级功能。`HFlayer` 的分子构成单独的片段，只在 HF 水平处理，不参与后 HF 计算。

-   `HFLayers` 也可用于非 DLPNO 计算。此时 HFLayer 分子与其他 QM 分子以相同方式纳入 QM 计算，但单独定义这一层便于为其中的分子选用不同的基组和有效芯势（ECP）。

-   QM 核心区的计算电荷通常比靠近 MM 点电荷的 HFLayer 原子电荷更能反映实际情况。因此，在电荷收敛方案中仅采用 QM 核心区的原子电荷，可得到更合理的电荷分布。

-   必要时可由用户指定 HFLayer 原子。此时请确保选入完整的分子单元。

```orca
%qmmm
  HFLayerAtoms {0:15} end
end
```

:::{Note}

`HFLayers` 这一名称容易引起误解。严格地说，仅当 `MOL-CRYSTAL-QMMM` 与 `DLPNO` 方法（例如 `DLPNO-CCSD(T)`、`DLPNO-MP2`、`DLPNO-B2PLYP`）配合使用时，HF 层原子才在 HF 水平处理。对于 DFT 等其他方法，HF 层原子与 QM 核心区原子采用相同的电子结构方法处理。
:::

### 基本用法

以下是一个 `MOL-CRYSTAL-QMMM` 计算示例：

```orcainput
! MOL-CRYSTAL-QMMM
! PBE def2-SVP Opt NumFreq
%qmmm
 NUnitCellAtoms 13
 QMAtoms {221:233} end                   
 ActiveAtoms {221:233} end  
end
*xyzfile 0 1 Ala_SC.xyz
```

(sec:multiscalesimulations.ionic-cryst-qmmm)=
## IONIC-CRYSTAL-QMMM

此方法采用嵌入团簇模型，QM 区只与周围 MM 原子上的点电荷相互作用。与 `MOL-CRYSTAL-QMMM` 不同，这里不计算 QM 区与 MM 区之间的 Lennard-Jones 相互作用。电荷收敛迭代从初始 MM 电荷（即从 ORCAFF.prms 文件读入的电荷）出发，直至 QM 原子的 CHELPG 电荷与 MM 点电荷达到自洽。

### 边界区域

对于离子晶体，需要在 QM 区与 MM 原子点电荷之间引入边界区，以避免电子从团簇中非物理地泄漏，并处理 QM 区表面的悬挂键。边界区由封端有效芯势（cECP）构成，放置在紧邻 QM 区的 MM 原子位置上。ORCA 通过分析超胞内原子的连接关系，识别 QM 区周围各原子层。第一层由直接与 QM 原子成键的原子组成，第二层由与第一层原子直接成键的原子组成，依此类推。在电荷收敛迭代中，这些 cECP 的电荷按与 MM 原子电荷相同的方式确定。

```orca
%qmmm
  ECPLayerECP "SDD"              # cECPs used for the boundary region
  ECPLayers 3                    # Number of cECP layers around the QM region. 
                                 # Default is 3.
  Scale_FormalCharge_ECPAtom 1.  # default is 1. Charges on cECPs are scaled by 
                                 # this factor
end
```

### 扩展 QM 区

ORCA 可通过 `HFLayers` 关键词，将最初由 QMAtoms 指定的 QM 区（即 QM 核心区）向外扩展一层或多层原子。指定 `HFLayers` 后，QM 核心区周围指定层数内的原子将被纳入 QM 区。各原子层的识别方式与上述 ECPLayers 相同。

```orca
%qmmm
  HFLayers 0                       # default 0
  HFLayerGTO "LANL2DZ"             # default. Use this basis set for the
                                   # HFLayer atoms
  HFLayerECP "HayWadt"             # default. Use these ECPs for the HFLayer atoms
  Conv_Charge_UseQMCoreOnly true   # only use the QM core region for the charge 
                                   # convergence scheme
end
```

HFLayer 可视为所关注的原子（最初的 QM 原子）与周围 cECP 和 MM 点电荷环境之间的缓冲区。使用 `HFLayers` 的理由包括：

-   在采用 `HFLayers` 的 DLPNO 计算中，程序自动启用 DLPNO 多层级功能。HFLayer 原子构成单独的片段，仅在 HF 水平处理，不参与后 HF 计算。

-   QM 核心区的计算电荷通常比靠近 cECP 和 MM 点电荷的 HFLayer 原子电荷更合理，这对高电荷体系尤其重要。因此，在电荷收敛方案中仅采用 QM 核心区的原子电荷，更能反映实际的电荷分布。

-   必要时，用户可自行定义 HFLayer 原子：

```orca
%qmmm
  HFLayerAtoms {29:35} end
end
```

-   HFLayer 的电荷由程序根据其中各原子的形式电荷自动计算。必要时，用户也可直接指定 HFLayer 的电荷。

```orca
%qmmm
  Charge_HFLayer 10 # by default it is computed automatically based on the 
                    # formal charges from the ORCAFF.prms file
end
```

:::{Note}

`HFLayers` 这一名称容易引起误解。严格地说，仅当 `IONIC-CRYSTAL-QMMM` 与 DLPNO 方法（例如 `DLPNO-CCSD(T)`、`DLPNO-MP2`、`DLPNO-B2PLYP`）配合使用时，HF 层原子才在 HF 水平处理。对于 DFT 等其他方法，HF 层原子与 QM 核心区原子采用相同的电子结构方法处理。
:::

### 整个超胞的净电荷

对于离子晶体，QM 区以及整个超胞中的各类原子数目可能不相等，因此 QM 区的净电荷可能不为零。在电荷收敛迭代中向 MM 原子赋予点电荷时，QM 区电荷、ECP 层电荷与 MM 原子电荷的总和因而可能偏离超胞应有的电荷。为使全体系总电荷等于超胞的目标电荷，程序会对所有 MM 原子（包括边界原子）的电荷施加相同的偏移量。

```orca
%qmmm
  Charge_Total  0         # default 0. Total charge of the supercell
  EnforceTotalCharge true # enforce the total charge by shifting MM charges
end
```

通过指定 `OuterPCLayers` 的层数，可将电荷平移限制在超胞外围的 MM 原子上。若 `OuterPCLayers` 设为 1，则仅对超胞最外层的原子施加电荷偏移；最外层按原子的连接关系识别。若 `OuterPCLayers` 大于 2，则与最外层相连的原子也被纳入电荷平移范围，依此类推。

```orca
%qmmm
  OuterPCLayers 0         # default 0, i.e. charge shifting for all MM atoms
end
```

:::{Note}

可选择让程序自动指定 QM 核心区的电荷。这会覆盖 xyz 或 pdb 区段中给出的电荷。

```orca
%qmmm
  AutoDetectQCCharge false # default is false
end
```
:::

### 输入示例

`IONIC-CRYSTAL-QMMM` 计算的最简示例如下：

```orcainput
! IONIC-CRYSTAL-QMMM 
! NMR
! PBE pcSseg-2 def2/JK def2-svp/C
%qmmm
  QMAtoms {0:6} end
  ORCAFFFilename "nacl6.ORCAFF.prms"
  CHARGE_TOTAL    0
end
*xyzfile -5 1 nacl6.xyz
```

(sec:multiscalesimulations.ionic-cryst-pdb)=
### PDB 文件中记录的 QM 区和 MM 区

保存的 PDB 文件在占有率列中使用以下数值：

(tab:multiscalesimulations.ionic-cryst-pdb-occ)=
:::{table} Ionic-Crystal-QMMM 计算中 PDB 文件所存各项的含义
:class: normalsize
| 数值         | 说明       |
|:----------------|:----------------|
| `0` | 以周围点电荷表示的 MM 原子 |
| `1` | QM 核心区原子 |
| `2` | HFLayer 原子 |
| `3` | cECPs           |
| `4` | OuterPCLayer 原子（MM 原子的子集）。若定义了这一范围，则仅对这些原子施加电荷偏移，以满足总电荷要求。 |
:::