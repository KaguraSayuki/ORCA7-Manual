```{index} QMMM, 接口
```
(sec:multiscalesimulations.qmmminterfaces.interfaces)=
# 通过 ORCA 接口进行 QM/MM 计算

在几乎任何 QM/MM 环境中，都可以方便地将 ORCA 接入并作为 QM 计算引擎。ORCA 可从外部文件读取一组点电荷（见 {ref}`sec:essentials.coordinates.pointcharges`），并以清晰的格式向驱动程序返回计算能量和梯度所需的全部信息。我们课题组使用过四种不同的 QM/MM 环境：ChemShell、Gromacs、pDynamo 和 NAMD。下文分别介绍这些接口。本手册不作详尽说明，仅给出可运行的最简示例，主要涉及 QM/MM 计算中 QM 部分的技术细节。体系的初始准备请参阅相应驱动程序的文档。

## ORCA 与 Gromacs

我们与 Gromacs 软件包的开发者合作开发了 ORCA 接口。该接口适用于 Gromacs 4.0.4 至 4.5.5 版。

如上所述，初始设置须在 Gromacs 中完成。在 QM/MM 计算中，Gromacs 调用 ORCA 获取 QM 原子的能量和梯度。此接口可用于 Gromacs 软件包支持的所有作业类型，例如优化、分子动力学和自由能计算。此外，我们为几何优化实现了一种微迭代方案：在 Gromacs 的 `.mdp` 文件中设置 `bOpt = yes` 即可启用。此时每当 Gromacs 调用 ORCA，ORCA 都会执行一次 QM 几何优化。优化期间，ORCA 还会计算 QM 原子与 MM 原子之间的 Lennard-Jones 相互作用，并冻结边界原子。这一微迭代方案也可用于过渡态优化。若已有合理的过渡态初猜结构，可在优化 MM 体系的同时，通过微迭代让 ORCA 对 QM 体系进行过渡态优化。由于每个微迭代步都计算 Hessian 矩阵的代价很高，可在 ORCA 输入中用 `read_temp_Hess` 指定使用上一步更新后的 Hessian 矩阵。

为使用户能灵活指定 QM 作业设置，相关信息单独写在纯文本文件 `GromacsBasename.ORCAINFO` 中。当 Gromacs 生成 ORCA 输入时，会将该文件的内容与坐标、点电荷、Lennard-Jones 系数和计算类型（`EnGrad`、`Opt`、`TSOpt`）等信息合并。

以下是 Gromacs 生成的典型输入文件。在每个 Gromacs 优化步中，ORCA 都对 QM 部分进行完整优化，而非仅计算一次能量和梯度。

```orcainput
# Optimization step in the Lennard-Jones and point charges field of the MM atoms
! QMMMOpt

# file containing the Lennard Jones coefficients for the Lennard-Jones interaction
%LJCoefficients "temp.LJ"
# file containing the point charges for the electrostatic interaction
%pointcharges "temp.pc"

%geom
    # calculate the exact Hessian before the first optimization step
    Calc_Hess true
    # in case of a TS optimization the updated Hessian of the previous
    # TS optimization run is read instead of calculating a new one
    read_temp_Hess true
 end
```


:::{Note}

-   使用 `bOpt` 或 `bTS` 时，须处理跨越边界的附加项。可将 Q2-Q1-M1-M2 构型的二面角项置零，也可固定相应的 Q2 原子。

-   若要在 ORCA 中施加约束，也须在 Gromacs 的计算设置中施加相同约束。

-   若 QM 与 MM 体系之间没有化学键，使用 `bOpt` 优化 QM 体系时可能遇到收敛问题。例如，步长过大会使 QM 原子过于接近 MM 原子。可将少数选定 QM 原子的笛卡尔坐标作为附加坐标纳入内坐标集，并为其指定 Hessian 对角元，以避免这一问题。仅应对边界区域中的少数原子这样处理。

```orca
%geom
    # add the Cartesian position of atoms 2 and 4 to the
    # set of internal coordinates with a diagonal Hessian value of 0.1
    Hess_Internal
    {C 2 D 0.1}
    {C 4 D 0.1}
    end
end
```
:::
 
## ORCA 与 pDynamo

[pDynamo 文档](https://sites.google.com/site/pdynamomodeling/)简要介绍了与该库的接口。pDynamo 与 ORCA 同样通过纯文本文件交换信息。为实现与上文相似的功能，我们扩展了接口，使其可原样接收文本块并生成更复杂的 ORCA 输入文件。我们还在 pDynamo 中实现了输出 Lennard-Jones 参数文件的功能。

以下示例计算一条人工设计的小肽的 QM/MM 能量，其中一个氨基酸的侧链采用 QM 方法处理。本例在调用 ORCA 期间会执行完整的几何优化。

```python
import os
import pCore
import pBabel
import pMolecule
import pMoleculeScripts

# Read the initial coordinates from the .pdb file.
system = pMoleculeScripts.PDBFile_ToSystem(
        "1UAO.pdb", modelNumber=1, useComponentLibrary=True)

# Instantiate the required models.
mmmodel = pMolecule.MMModelOPLS("protein")
nbmodel = pMolecule.NBModelORCA()
qcmodel = pMolecule.QCModelORCA(
        command=os.getenv("ORCA_COMMAND"),
        deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo",
        job="chignolin", run=True)

# Assign the models to the system.
system.DefineMMModel(mmmodel)
system.DefineQCModel(
        qcmodel, qcSelection=pCore.Selection([35, 36, 37, 34, 40, 41]))
system.DefineNBModel(nbmodel)
system.electronicState = pMolecule.ElectronicState(
        charge=-1, multiplicity=1)

# Print a summary and calculate the energy.
system.Summary()
system.Energy()
```

执行上述 Python 程序后，将生成 `chignolin.inp`、`chignolin.pc` 和 `chignolin.lj` 等文件，并调用 ORCA。生成的 ORCA 输入文件如下。

```orcainput
! bp86 def2-svp qmmmopt/pdynamo
% geom
    constraints
        {C 0 C}
        {C 1 C}
        end
    end

% pointcharges "chignolin.pc"
% ljcoefficients "chignolin.lj"
* xyz -1 1
H                  -1.0637532468        1.1350324675        2.4244220779
C                  -0.5230000000        0.6870000000        3.2490000000
C                   0.4180000000        1.7240000000        3.8660000000
O                  -0.0690000000        2.7620000000        4.2830000000
O                   1.6090000000        1.4630000000        3.9110000000
H                  -1.2240000000        0.3460000000        3.9970000000
H                   0.0550000000       -0.1510000000        2.8890000000
*
```

这里有几点需要说明。由于在 `header` 变量中指定了关键词 `qmmm/pdynamo`，pDynamo 库会自动在 ORCA 输入中添加 `constraint` 块，冻结连接原子及与之成键的 QM 原子。它还会生成包含全部 Lennard-Jones 参数的 `chignolin.lj` 文件。该文件与 Gromacs 生成的文件略有不同，主要内容如下。

```orca
# number of atoms  combination rule
138 0
#      x            y             z          sigma       epsilon   id
   -6.778000    -1.424000     4.200000     3.250000     0.711280   -1
   -6.878000    -0.708000     2.896000     3.500000     0.276144   -1
   -5.557000    -0.840000     2.138000     3.750000     0.439320   -1
...
    0.433000     0.826000     0.502000     2.960000     0.878640   -1
   -0.523000     0.687000     3.249000     3.500000     0.276144    1
    0.418000     1.724000     3.866000     3.750000     0.439320    2
   -0.069000     2.762000     4.283000     2.960000     0.878640    3
    1.609000     1.463000     3.911000     2.960000     0.878640    4
   -2.259000    -0.588000     1.846000     0.000000     0.000000   -1
   -1.795000     2.207000     2.427000     2.500000     0.125520   -1
   -1.224000     0.346000     3.997000     2.500000     0.125520    5
    0.055000    -0.151000     2.889000     2.500000     0.125520    6
   -0.311000     2.922000     0.557000     3.250000     0.711280   -1
...
   -1.387000    -2.946000     5.106000     2.500000     0.125520   -1
# number of special pairs
22
#        atom1        atom2    factor
          34           32     0.000000
          35           39     0.500000
          40           31     0.000000
          41           30     0.500000
          41           32     0.500000
          36           31     0.500000
          40           32     0.500000
          40           39     0.500000
          34           31     0.000000
          35           30     0.500000
          34           11     0.500000
          34           38     0.500000
          41           31     0.000000
          37           31     0.500000
          34           33     0.500000
          34           39     0.000000
          40           30     0.500000
          41           39     0.500000
          34           30     0.000000
          35           31     0.000000
          34           42     0.500000
          35           32     0.500000
```

第一行的第二个数表示计算 Lennard-Jones 相互作用时采用的组合规则。0 表示采用几何平均（OPLS 力场），1 表示采用 Lorentz-Berthelot 规则（AMBER 力场）。最后一列的 `id` 对 MM 原子取 -1，对 QM 原子则等于其原子编号。本例中，用作连接原子的氢原子编号为 0。文件的最后一块列出原子对及缩放其 Lennard-Jones 相互作用的因子。该因子通常为 1；相隔一根或两根键的原子对取零，相隔三根键的原子对则取决于力场，本例中为 0.5。

ORCA 优化成功完成后，结果传回 pDynamo 库，随后由 pDynamo 报告体系的 QM/MM 总能量。通过该接口可执行哪些 QM/MM 计算，取决于 pDynamo 库自身支持的功能，其适用范围相当广泛。

## ORCA 与 NAMD

自 2.12 版起，NAMD 可以进行混合 QM/MM 计算。有关全部可用关键词、计算设置、教程以及计划推出的 VMD 图形界面的详细信息，见 [NAMD 网站](http://www.ks.uiuc.edu/~rcbernardi/QMMM/)。

与其他 NAMD 计算类似，QM/MM 计算使用 PDB 文件指定活性区。以下示例将一个在 N$\epsilon$ 位质子化的组氨酸侧链选为 QM 区。可用文件的占有率列或 B 因子列标明哪些原子属于 QM 区、哪些原子由力场处理；另一列则以类似方式标记连接 QM 区与 MM 区的原子。必须在 NAMD 输入中通过 `qmColumn` 和 `qmBondColumn` 明确指定各列的用途。

    ...
    ATOM   1737  CA  HSE P 117      14.762  47.946  31.597  1.00  0.00      PROT C
    ATOM   1738  HA  HSE P 117      14.751  47.579  32.616  0.00  0.00      PROT H
    ATOM   1739  CB  HSE P 117      14.129  49.300  31.501  1.00  1.00      PROT C
    ATOM   1740  HB1 HSE P 117      14.407  49.738  30.518  0.00  1.00      PROT H
    ATOM   1741  HB2 HSE P 117      13.024  49.194  31.509  0.00  1.00      PROT H
    ATOM   1742  ND1 HSE P 117      13.899  51.381  32.779  0.00  1.00      PROT N
    ATOM   1743  CG  HSE P 117      14.572  50.261  32.582  0.00  1.00      PROT C
    ATOM   1744  CE1 HSE P 117      14.615  52.043  33.669  0.00  1.00      PROT C
    ATOM   1745  HE1 HSE P 117      14.356  53.029  34.064  0.00  1.00      PROT H
    ATOM   1746  NE2 HSE P 117      15.678  51.318  33.982  0.00  1.00      PROT N
    ATOM   1747  HE2 HSE P 117      16.369  51.641  34.627  0.00  1.00      PROT H
    ATOM   1748  CD2 HSE P 117      15.706  50.183  33.335  0.00  1.00      PROT C
    ATOM   1749  HD2 HSE P 117      16.451  49.401  33.388  0.00  1.00      PROT H
    ATOM   1750  C   HSE P 117      13.916  47.000  30.775  0.00  0.00      PROT C
    ATOM   1751  O   HSE P 117      12.965  46.452  31.334  0.00  0.00      PROT O
    ...

注意事项：

-   若需设置多个 QM 区，可用大于 1 的整数标识不同区域。

-   选择 QM 区和 MM 区时不能拆分电荷组。拆分后，分属两侧的部分可能各自带有非整数电荷。由于每次 QM 迭代都会更新 QM 原子的部分电荷，这可能使体系总电荷在 MD 模拟过程中发生变化。

-   NAMD 的多种设置都会用到占有率列和 B 因子列。如果同一模拟中有两种设置需要使用这些列，可通过关键词 `qmParamPDB` 指定哪个 PDB 文件存储 QM 原子和边界键的信息。

-   NAMD 计划在后续版本中提供一组脚本，以简化 QM 原子的选择和 PDB 文件的写入。

启动计算必须设置 `qmForces on`。若使用 ORCA，须指定 `qmSoftware "orca"`，用 `qmExecPath` 给出可执行文件的路径，并用 `qmBaseDir` 指定运行目录。通过 `qmConfigLine` 可将方法和其他设置从 NAMD 传给 ORCA。这些行将复制到 ORCA 输入文件的开头，可包含简单输入关键词或块输入。应使用 `engrad` 关键词以确保计算梯度。

QM 区的几何结构（包括指定的连接原子）和 MM 点电荷会自动复制到 ORCA 输入文件中。可用 `qmMult` 和 `qmCharge` 分别指定自旋多重度和电荷，后者也可由 NAMD 根据 MM 参数自动确定。由于 NAMD 在一次 QM/MM 计算中可处理多个 QM 区，因此每个区域都需要相应的电荷和多重度。只有一个 QM 区时，输入形式如下：

    qmMult          "1 1"
    qmCharge        "1 0"

目前有两种电荷模式可选：Mulliken 和 CHELPG。需在 NAMD 输入的 `QMChargeMode` 和传给 ORCA 的 `qmConfigLine` 中分别指定所选模式。还可选择不同的嵌入方案、点电荷方案和切换函数，此处不再展开。另一个有用的功能是通过 `QMPrepProc` 在首次执行 QM 程序前调用辅助程序，或通过 `QMSecProc` 在每次执行 QM 程序后调用辅助程序。调用时均传入 QM 输入文件的完整路径和文件名，例如可借此在 QM/MM-MD 过程中保存所需数值。

需要强调的是，这两个程序都在持续开发。最新信息请查阅 ORCA 论坛或 NAMD 网站。
