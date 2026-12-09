```{index} QMMM, QM/QM2, QM/QM2/MM, 加和式, 减和式
```
(sec:multiscalesimulations.molecules)=
# 分子体系的多尺度模拟

对于蛋白质、DNA、大分子和显式溶剂化体系等分子体系，ORCA 提供三种方法，可根据体系大小以及能否获得力场参数进行选择。

-   [加和式 QM/MM](sec:multiscalesimulations.add_qmmm) 是纯加和式 QMMM 方法。

-   [QM1/QM2](sec:multiscalesimulations.oniom2) 是减和式双层 ONIOM 方法。

-   [QM1/QM2/MM](sec:multiscalesimulations.oniom3) 是三层方法：QM1 与 QM2 层采用减和式组合，QM2/MM 层间则采用加和式 QMMM。

(sec:multiscalesimulations.add_qmmm)=
## 加和式 QMMM

在加和式 QMMM 方案中，MM 区内部的相互作用，以及 QM 原子与 MM 原子之间的成键相互作用和 Lennard-Jones（LJ）相互作用，均用力场参数描述。因此，计算的 MM 部分必须提供力场参数。
ORCA 目前支持常用的 **CHARMM**、**AMBER** 和 **Open Force Field** 力场（见 {ref}`sec:modelchemistries.mm-orcaforcefield`），并提供工具，可将这些力场的参数文件[转换](sec:modelchemistries.mm-orcaforcefield.prms-convff)为 ORCA 力场文件格式。

(sec:multiscalesimulations.qmmm-orcaforcefield)=
### 基本用法

以下示例给出了加和式 QM/MM 计算所需的最简输入。用关键词 `ORCAFFFilename` 指定力场文件名：

```orca
!QMMM
%qmmm
 QMAtoms {0 1 2 27 28} end
 ORCAFFFilename "UBQ.ORCAFF.prms"
end
```

:::{Note}
QM/MM、QM/QM2/MM 和 IONIC-CRYSTAL-QMMM 计算需要提供 `ORCAFF.prms` 文件，QM/QM2 和 `MOL-CRYSTAL-QMMM` 计算则无需提供。
:::

(sec:oniom)=
## ONIOM 方法概述

对于原子数多达 10000 的大体系，或生物分子中需要较大 QM 区的情况，ORCA 提供 QM/QM2 和 QM/QM2/MM 方法。两者的具体特点见后文，这里先介绍共同的概念与关键词。减和式方法对体系的不同部分分别采用高水平（QM）和低水平（QM2）方法。相对于 QM-MM 方法，这样处理有以下优点：

-   QM2 方法能够描述极化，与高水平区域之间的相互作用因而更准确。

-   用 QM2 水平描述的原子不需要 MM 参数。

(sec:multiscalesimulations.oniom-qm2methods)=
### 可用的 QM2 方法

ORCA 内置了多种可用于 QM2 层的方法，并允许自定义方法：

-   半经验方法（`AM1`、`PM3`）

-   扩展紧束缚方法（`XTB0`、`XTB1`、`XTB`〔或 `XTB2`〕、`g-xTB`）

-   复合方法（`HF-3c`、`PBEh-3c`、`r2SCAN-3c`）

-   用户自定义的 QM2 方法

各方法对应的关键词如下：

:::{tabularcolumns} \Y{0.48}\Y{0.52}
:::
(tab:multiscalesimulations.oniom-qm2options)=
:::{flat-table} 通过简单关键词为 QM/QM2 和 QM/QM2/MM 选择 QM2 方法
:header-rows: 1
:class: normalsize

* - QM/QM2
  - QM/QM2/MM
* - `!QM/XTB`
  - `!QM/XTB/MM`
* - `!QM/XTB1`
  - `!QM/XTB1/MM`
* - `!QM/XTB0`
  - `!QM/XTB0/MM`
* - `!QM/g-XTB`
  - `!QM/g-xTB/MM`
* - `!QM/GFN-FF`
  - `!QM/GFN-FF/MM`
* - `!QM/HF-3C`
  - `!QM/HF-3C/MM`
* - `!QM/PBEH-3C`
  - `!QM/PBEH-3C/MM`
* - `!QM/R2SCAN-3C`
  - `!QM/R2SCAN-3C/MM`
* - `!QM/PM3`
  - `!QM/PM3/MM`
* - `!QM/AM1`
  - `!QM/AM1/MM`
:::

:::{important}
g-xTB 目前处于实验阶段，只能使用其专用可执行文件运行，可从 Grimme 课题组的 [GitHub 仓库](https://github.com/grimme-lab/g-xtb)获取。因此，需用相应的可执行文件替换 `otool_xtb`，或相应设置环境变量 `XTBEXE`。注意，此实验版本尚不具备其他 xTB 方法的全部功能，例如不支持溶剂化。
:::

用户可按以下方式自定义低水平方法：

```orca
!QM/QM2          or   !QM/QM2/MM   
%qmmm
  QM2CUSTOMMETHOD "B3LYP"
  QM2CUSTOMBASIS "def2-SVP def2/J"
end
```

也可提供自定义的 QM2 方法和基组文件：

```orca
!QM/QM2  or  !QM/QM2/MM   
%qmmm
  QM2CustomFile "myQM2Method.txt" # File should be available 
                                  # in working directory
end
```

自定义 QM2 方法文件可包含所需的输入内容，例如文件 myQM2Method.txt：

```orca
!cc-pVDZ HF TightSCF NOSOSCF KDIIS
%basis
  NewAuxJKGTO Mg "AutoAux" end
end
```

:::{Note}

在 QM2Custom 选项中只需指定方法（包括收敛设置）和基组。并行、内存、溶剂化等其他设置均由 ORCA 自行处理。
:::

### 高水平区与低水平区之间的静电相互作用

默认采用静电嵌入，即高水平体系受到低水平（QM2）体系原子点电荷的作用。这些点电荷由全体系的低水平（QM2）计算得到。确定原子电荷时可采用以下方法：

(tab:multiscalesimulations.oniom-qm2-chargemethod)=
:::{table} 确定 QM2 原子电荷的方法选项
:class: normalsize
| 关键词 | 选项 |
|:----------------|:----------------|
| `Charge_Method` | `Hirshfeld`（默认） |
|                 | `MBIS`                |
|                 | `CHELPG`              |
|                 | `Mulliken`            |
|                 | `Loewdin`（QM2 为 AM1 或 PM3 时的默认值） |
:::

可通过以下关键词缩放 QM2 点电荷：

```orca
%qmmm
  Scale_QM2Charges_MMAtom 1. # default is 1.
end
```

### 边界区域

高、低水平区之间的边界可能穿过共价键。为了识别并合理处理这些共价键，程序会在计算开始时为较大的 QM2 体系生成拓扑，可用以下关键词选择生成方法：

(tab:multiscalesimulations.oniom-qm2-autoff)=
:::{table} 为完整体系（QM/QM2）或中层体系（QM/QM2/MM）生成初始拓扑的选项
:class: normalsize
| 关键词 | 选项 |
|:----------------|:----------------|
| `AutoFF_QM2_Method` | `Simple_Eq`（默认） |
|                     | `XTB`             |
|                     | `XTB1`            |
|                     | `XTB0`            |
|                     | `GFNFF`           |
|                     | `HF3C`            |
|                     | `PBEH3C`          |
|                     | `R2SCAN3C`        |
|                     | `PM3`             |
|                     | `AM1`             |
|                     | `QM2`             |
:::

:::{Note}

如果选择任一 XTB 方法作为 AutoFF_QM2_Method，请确保 ORCA PATH 中包含 otool_xtb 可执行文件，见 {ref}`sec:modelchemistries.semiempirical.xtb`。
:::

(sec:multiscalesimulations.oniom2)=
## 减和式 QM/QM2 方法（ONIOM2）

QM/QM2 是一种方便的多尺度计算方法，无需预先准备参数。这是一种减和式 QM-QM 方法，对关注的区域采用高精度方法处理，对体系其余部分采用较低精度的方法。其实现遵循文献 {cite}`Mayhall2010` 等工作所述的思路。

使用方式与常规 QM 计算相似。以丙酸中的质子转移为例，可按如下方式建模：

```orcainput
!QM/XTB BP86 def2-TZVP def2/J
!Fast-NEB-TS NumFreq
!pal8
%qmmm
  QMAtoms {0:3} end
end
%neb
 product "propionicAcid_prod.xyz"
 preopt true
end
*xyz 0 1
H       -0.738352472      0.000000000     -5.836214279
O       -0.738352472     -0.587240971     -5.061536853
O       -0.738352472      1.434717404     -4.069730302
C       -0.738352472      0.227304724     -3.975502162
C       -0.738352472     -0.566448428     -2.687358498
H        0.133951528     -1.231202352     -2.710760176
H       -1.610656472     -1.231202352     -2.710760176
C       -0.738352472      0.318369069     -1.443687014
H       -0.738352472     -0.294739868     -0.538164669
H        0.142397528      0.965221387     -1.423275731
H       -1.619102472      0.965221387     -1.423275731
*
```

产物结构文件（propionicAcid_prod.xyz）如下：

```orca
11
C3H6O2
H       -0.738352472      1.628728096     -5.020130139
O       -0.738352472     -0.587240971     -5.061536853
O       -0.738352472      1.434717404     -4.069730302
C       -0.738352472      0.227304724     -3.975502162
C       -0.738352472     -0.566448428     -2.687358498
H        0.133951528     -1.231202352     -2.710760176
H       -1.610656472     -1.231202352     -2.710760176
C       -0.738352472      0.318369069     -1.443687014
H       -0.738352472     -0.294739868     -0.538164669
H        0.142397528      0.965221387     -1.423275731
H       -1.619102472      0.965221387     -1.423275731
```

从输入可以看出，与常规计算相比，唯一区别是需要通过 `QMAtoms` 或 `QMCoreAtoms` 关键词定义高水平区。

### 体系电荷与自旋多重度

两个子体系可具有不同的整数电荷和自旋多重度，务必正确指定。在坐标区段中给出的电荷与多重度属于高水平区（`QMAtoms`）。用户还需定义整个体系的电荷与多重度：总电荷为高、低水平部分的电荷之和，多重度则取整个体系的自旋多重度。

```orca
%qmmm
  QMAtoms {0:3} end # high level region
  Charge_Total  0   # charge of the full system. Default 0.
  Mult_Total    1   # multiplicity of the full system. Default 1.
end
*xyz 0 1            # charge and mult. of the high level region, i.e. atoms 0 to 3
```

### 溶剂化

QM/QM2 计算中可计入隐式溶剂化效应。对于 QM/XTB，可采用解析线性化 Poisson-Boltzmann（`ALPB`）溶剂化模型、区域分解 COSMO（`ddCOSMO`）或扩展类导体可极化连续介质模型（`CPCM-X`）。若未指定 XTB，ORCA 则使用 C-PCM。只需在输入文件中添加相应标志。QM2 区使用 XTB 时：

```orca
!QM/XTB ALPB(Water)

or

!QM/XTB DDCOSMO(Water)

or

!QM/XTB CPCMX(Water)
```

QM2 区不使用 XTB 时：

```orca
!QM/HF-3c CPCM(Water)
```

若指定 `ddCOSMO`（XTB）或 `C-PCM`（非 XTB），可选择两种 ONIOM 与隐式溶剂化相结合的方案 {cite}`oniom_pcm`：

-   **C-PCM/B：** 首先在大体系的 QM2 计算中计入溶剂效应。计算结束后，将大体系空腔表面的溶剂化电荷作为点电荷，用于随后对小体系进行的低水平和高水平计算。

-   **C-PCM/C：** 仅在大体系的 QM2 计算中计入溶剂效应。

可通过 `qmmm` 块中的 `solv_scheme` 选择方案：

```orca
%qmmm
solv_scheme CPCM_B   # CPCM_B (default)
                     # CPCM_C
end
```

在 QM/XTB 方法中，若请求 ALPB 或 CPCM-X 模型，则仅在大体系的 QM2 计算中计入溶剂效应，处理方式与 C-PCM/C 相同。

(sec:multiscalesimulations.oniom3)=
## QM/QM2/MM 方法（ONIOM3）

QM/QM2/MM 对 QM-QM2 部分采用减和方案，对（QM-QM2）与 MM 之间的相互作用采用加和方案。对于生物分子和显式溶剂化体系，如果需要很大的 QM 区，可使用这种方法。体系划分为高水平区（QM）、低水平区（QM2）和分子力学区（MM）。

(sec:multiscalesimulations.oniom-qm2atoms)=
### QM2 原子

进行 QM/QM2/MM 计算时必须指定 QM2 原子。可以直接定义：

```orca
%qmmm                        
 QMAtoms {0:4} end           # list of QM atoms (counting starts from 0) or
 QM2Atoms {5:22} end         # list of QM2 atoms
end                          # an atom should not occur in both lists
*pdbfile 0 1 ubq.pdb
```

也可通过 PDB 文件的占有率列指定（见 {ref}`sec:multiscalesimulations.qmmm-regions`）。

:::{Note}
在占有率列中填入 2 即可标识 QM2 原子。采用这种方式时，必须将 `Use_QM2_InfoFromPDB` 设为 true。
:::

### 体系电荷与自旋多重度

高、低水平子体系可以具有不同的整数电荷和自旋多重度，务必正确指定。坐标区段中指定的是高水平区（`QMAtoms`）的电荷和多重度。用户还须给出中层体系的电荷和多重度：电荷取高、低水平区电荷之和，多重度则取两区合并后的整体自旋多重度。MM 区的电荷由所用力场提供的 MM 参数确定。

```orca
%qmmm
  QMAtoms {0:3} end # high level region
  Charge_Medium 0   # charge of the medium system. Default 0.
  Mult_Medium   1   # multiplicity of the medium system.  Default 0.
end
*xyz 0 1            # charge and mult. of the high level region, i.e. atoms 0 to 3
```

### 基本用法

QM/QM2/MM 计算的输入示例如下：

```orca
!QM/HF-3c/MM Opt B3LYP def2-TZVP def2/J NumFreq
%qmmm
 ORCAFFFilename "peptideChain.ORCAFF.prms"
 QMAtoms {16:33 68:82} end
 QM2Atoms {0:12 83:104} end
 ActiveAtoms { 0:38 65:120} end
 Charge_Medium 0
end
*pdbfile -1 1 peptideChain.pdb
```
