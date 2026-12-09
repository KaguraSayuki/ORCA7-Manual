(sec:essentialelements.output)=
# 输出控制

ORCA 提供多种选项来控制打印输出量。某些方法和计算流程会产生大量输出和数据，此时控制输出尤为重要。总体输出由 `%output` 块中的 `PrintLevel` 和 `Print[<option>]` 关键词控制。`PrintLevel` 为打印控制数组选择一组预设值。在 `PrintLevel` 之后指定 `Print` 可逐项修改这些预设值。

```orca
%output
  PrintLevel     Normal
  Print[ Flag ]  0  # turn print off
                 1  # turn print on
                 n  # some flags are more sophisticated
end
```

(sec:essentialelements.printoptions)=
## 打印选项

`PrintLevel` 和 `Print` 的各项设置详见 {numref}`tab:essentialelements.output.printoptions.options`。各 `PrintLevel` 级别控制的选项见 {numref}`tab:essentialelements.output.printoptions.printleveldefaults`。

(tab:essentialelements.output.printoptions.options)=
:::{table} `%output` 块中控制打印的输入关键词及选项。
| 关键词 | 选项 | 说明 |
|:--------------------------------|:--------------------------|:-------------------------------------------------------|
| `PrintLevel`                    | `nothing`                 | 关闭打印输出 |
|                                 | `mini`                    | 将打印级别设为 mini |
|                                 | `small`                   | 将打印级别设为 small |
|                                 | `normal`                  | 将打印级别设为 normal（默认） |
|                                 | `maxi`                    | 将打印级别设为 maxi |
|                                 | `large`                   | 将打印级别设为 large |
|                                 | `huge`                    | 将打印级别设为 huge |
|                                 | `debug`                   | 将打印级别设为 debug |
| `Print[ <option> ]`             | `P_InputFile`             | 回显输入文件 |
|                                 | `P_Cartesian`             | 打印笛卡尔坐标 |
|                                 | `P_Internal`              | 打印内坐标 |
|                                 | `P_Basis`                 | $=1:$ 打印基组信息 |
|                                 |                           | $=2:$ 同时按输入格式打印原始基函数 |
|                                 | `P_OneElec`               | 打印单电子矩阵 |
|                                 | `P_Overlap`               | 打印重叠矩阵 |
|                                 | `P_KinEn`                 | 打印动能矩阵 |
|                                 | `P_S12`                   | 打印 S$^{-1/2}$ 矩阵 |
|                                 | `P_GuessOrb`              | 打印初猜轨道 |
|                                 | `P_OrbEn`                 | $=1:$ 打印至 LUMO+9 的轨道能量 |
|                                 |                           | $=2:$ 打印所有轨道能量 |
|                                 | `P_MOs`                   | 收敛后打印 MO 系数 |
|                                 | `P_Density`               | 打印收敛的电子密度 |
|                                 | `P_SpinDensity`           | 打印收敛的自旋密度 |
|                                 | `P_EHTDetails`            | 打印扩展 Hückel 初猜的详细信息 |
|                                 | `P_SCFInfo`               | 打印 SCF 输入标志 |
|                                 | `P_SCFMemInfo`            | 打印 SCF 内存需求估算值 |
|                                 | `P_SCFIterInfo`           | $=1:$ 打印简要迭代信息 |
|                                 |                           | $=2:$ 打印较详细的迭代信息 |
|                                 |                           | $=3:$ 在直接 SCF 计算中同时打印积分计算进度 |
|                                 | `P_Fockian`               | 打印 Fock 矩阵 |
|                                 | `P_DIISMat`               | 打印 DIIS 矩阵 |
|                                 | `P_DIISError`             | 打印 DIIS 误差 |
|                                 | `P_Iter_P`                | 打印密度 |
|                                 | `P_Iter_C`                | 打印 MO 系数 |
|                                 | `P_Iter_F`                | 打印 Fock 矩阵 |
|                                 | `P_Mayer`                 | 打印 Mayer 布居分析（默认开启） |
|                                 | `P_NatPop`                | 打印自然布居分析（默认关闭） |
|                                 | `P_NPA`                   | 打印自然布居分析（默认关闭） |
|                                 | `P_Hirshfeld`             | 打印 Hirshfeld 布居分析（默认关闭） |
|                                 | `P_MBIS`                  | 打印 MBIS 布居分析（默认关闭） |
|                                 | `P_Mulliken`              | 打印 Mulliken 布居分析（默认开启） |
|                                 | `P_AtCharges_M`           | 打印 Mulliken 原子电荷 |
|                                 | `P_OrbCharges_M`          | 打印 Mulliken 轨道电荷 |
|                                 | `P_FragCharges_M`         | 打印 Mulliken 片段电荷 |
|                                 | `P_FragBondOrder_M`       | 打印 Mulliken 片段间键级 |
|                                 | `P_BondOrder_M`           | 打印 Mulliken 键级 |
|                                 | `P_ReducedOrbPop_M`       | 打印 Mulliken 约化轨道电荷 |
|                                 | `P_FragPopMO_M`           | 打印每个 MO 的 Mulliken 片段布居 |
|                                 | `P_FragOvlMO_M`           | 打印每对片段的 Mulliken 重叠布居 |
|                                 | `P_AtPopMO_M`             | 打印每个 MO 的 Mulliken 原子电荷 |
|                                 | `P_OrbPopMO_M`            | 打印每个 MO 的 Mulliken 轨道布居 |
|                                 | `P_ReducedOrbPopMO_M`     | 打印每个 MO 的 Mulliken 约化轨道布居 |
|                                 | `P_Loewdin`               | 打印 Loewdin 布居分析（默认开启） |
|                                 | `P_AtCharges_L`           | 打印 Loewdin 原子电荷 |
|                                 | `P_OrbCharges_L`          | 打印 Loewdin 轨道电荷 |
|                                 | `P_FragCharges_L`         | 打印 Loewdin 片段电荷 |
|                                 | `P_FragBondOrder_L`       | 打印 Loewdin 片段间键级 |
|                                 | `P_BondOrder_L`           | 打印 Loewdin 键级 |
|                                 | `P_ReducedOrbPop_L`       | 打印 Loewdin 约化轨道电荷 |
|                                 | `P_FragPopMO_L`           | 打印每个 MO 的 Loewdin 片段布居 |
|                                 | `P_FragOvlMO_L`           | 打印每对片段的 Loewdin 重叠布居 |
|                                 | `P_AtPopMO_L`             | 打印每个 MO 的 Loewdin 原子电荷 |
|                                 | `P_OrbPopMO_L`            | 打印每个 MO 的 Loewdin 轨道布居 |
|                                 | `P_ReducedOrbPopMO_L`     | 打印每个 MO 的 Loewdin 约化轨道布居 |
|                                 | `P_NPA`                   | 自然布居分析 |
|                                 | `P_Fragments`             | 打印片段信息 |
|                                 | `P_GUESSPOP`              | 打印初猜布居 |
|                                 | `P_UNO_FragPopMO_M`       | 打印每个 UNO 的 Mulliken 片段布居 |
|                                 | `P_UNO_OrbPopMO_M`        | 打印每个 UNO 的 Mulliken 轨道布居 |
|                                 | `P_UNO_AtPopMO_M`         | 打印每个 UNO 的 Mulliken 原子电荷 |
|                                 | `P_UNO_ReducedOrbPopMO_M` | 打印每个 UNO 的 Mulliken 约化轨道布居 |
|                                 | `P_UNO_FragPopMO_L`       | 打印每个 UNO 的 Loewdin 片段布居 |
|                                 | `P_UNO_OrbPopMO_L`        | 打印每个 UNO 的 Loewdin 轨道布居 |
|                                 | `P_UNO_AtPopMO_L`         | 打印每个 UNO 的 Loewdin 原子电荷 |
|                                 | `P_UNO_ReducedOrbPopMO_L` | 打印每个 UNO 的 Loewdin 约化轨道布居 |
|                                 | `P_UNO_OccNum`            | 打印每个 UNO 的占据数 |
|                                 | `P_AtomExpVal`            | 打印原子期望值 |
|                                 | `P_AtomBasis`             | 打印原子基组 |
|                                 | `P_AtomDensFit`           | 打印电子密度拟合结果 |
|                                 | `P_Symmetry`              | 对称性基本信息 |
|                                 | `P_Sym_Salc`              | 打印对称性处理过程 |
|                                 | `P_SCFSTABANA`            | SCF 稳定性分析的进度、收敛情况和结果 |
|                                 | `P_DFTD`                  | 打印 Grimme 色散校正信息 |
|                                 | `P_DFTD_GRAD`             | 打印 Grimme 色散校正的梯度信息 |
|                                 | `P_G1EL2EL`               | 打印单电子和双电子项对 g 张量的贡献 |
:::


各 PrintLevel 级别的默认设置如下：


(tab:essentialelements.output.printoptions.printleveldefaults)=
:::{table} 各 `PrintLevel` 级别启用的默认打印选项。
| PrintLevel | 包含的打印选项 |        |
|:-----------|:-------------------------|:-------|
| `mini`     | `P_OrbEn`                | `= 1`  |
|            | `P_Cartesian`            | `= 1`  |
|            | `P_InputFile`            | `= 1`  |
|            | `P_SCFIterInfo`          | `= 1`  |
| `small`    | 包含此前所有选项，并增加以下设置 |        |
|            | `P_SCFInfo`              | `= 1`  |
|            | `P_Mayer`                | `= 1`  |
|            | `P_MULLIKEN`             | `= 1`  |
|            | `P_AtCharges_M`          | `= 1`  |
|            | `P_ReducedOrbPop_M`      | `= 1`  |
|            | `P_Loewdin `             | `= 1`  |
|            | `P_AtCharges_L`          | `= 1`  |
|            | `P_ReducedOrbPop_L`      | `= 1`  |
|            | `P_Fragments`            | `= 1`  |
|            | `P_FragCharges_M`        | `= 1`  |
|            | `P_FragBondOrder_M`      | `= 1`  |
|            | `P_FragCharges_L`        | `= 1`  |
|            | `P_FragBondOrder_L`      | `= 1`  |
|            | `P_DFTD`                 | `= 1`  |
| `normal`   | 包含此前所有选项，并增加以下设置 |        |
|            | `P_Internal`             | `= 1`  |
|            | `P_BondOrder_L`          | `= 1`  |
|            | `P_BondOrder_M`          | `= 1`  |
|            | `P_FragPopMO_L`          | `= 1`  |
|            | `P_ReducedOrbPopMO_L`    | `= 1`  |
|            | `P_SCFIterInfo`          | `= 2 ` |
| `maxi`     | 包含此前所有选项，并增加以下设置 |        |
|            | `P_OrbEn`                | `= 2`  |
|            | `P_GuessOrb`             | `= 1`  |
|            | `P_MOs`                  | `= 1`  |
|            | `P_Density`              | `= 1`  |
|            | `P_SpinDensity`          | `= 1`  |
|            | `P_Basis`                | `= 1`  |
|            | `P_FragOVLMO_M `         | `= 1`  |
|            | `P_OrbPopMO_M`           | `= 1`  |
|            | `P_OrbCharges_M`         | `= 1`  |
|            | `P_DFTD`                 | `= 2`  |
|            | `P_DFTD_GRAD`            | `= 1`  |
| `huge`     | 包含此前所有选项，并增加以下设置 |        |
|            | `P_OneElec`              | `= 1`  |
|            | `P_Overlap`              | `= 1 ` |
|            | `P_S12`                  | `= 1`  |
|            | `P_AtPopMO_M`            | `= 1`  |
|            | `P_OrbPopMO_M`           | `= 1`  |
|            | `P_AtPopMO_L`            | `= 1`  |
|            | `P_EHTDetails`           | `= 1`  |
|            | `P_DFTD_GRAD`            | `= 2`  |
| `debug`    | 打印全部内容 |        |

:::

(sec:essentialelements.output.simplekeywords)=
## 简单输入关键词

为方便使用，ORCA 还提供了多种简单输入关键词，用于控制特定打印设置和附加输出（见 {numref}`tab:essentialelements.output.simplekeywords.keywords`）。

(tab:essentialelements.output.simplekeywords.keywords)=
:::{table} 控制特定输出的简单输入关键词。
| 关键词 | 控制的打印选项 | 说明 |
|:--------------------------------|:--------------------------|:-------------------------------------------------------------------|
| `MiniPrint`                     | `PrintLevel mini`         | 启用 mini 打印级别 |
| `SmallPrint`                    | `PrintLevel small`        | 启用 small 打印级别（默认） |
| `NormalPrint`                   | `PrintLevel normal`       | 启用 normal 打印级别 |
| `LargePrint`                    | `PrintLevel large`        | 启用 mini 打印级别 |
| `PrintMOs`                      | `Print[ p_MOs ]`          | 打印 MO 系数 |
| `NoPrintMOs`                    |                           | 关闭 MO 系数输出 |
| `PrintBasis`                    | `Print[ p_basis ]`        | 按输入格式打印基组 |
| `PrintGap`                      | `Print[ p_homolumogap ]`  | 在每次 SCF 迭代中打印 HOMO/LUMO 能隙 |
| `ReducedPop`                    |                           | 打印每个 MO 的 Loewdin 约化轨道布居 |
| `NoReducedPop`                  |                           | 关闭每个 MO 的 Loewdin 约化轨道布居输出 |
| `AIM`                           |                           | 生成 WFN 文件 |
| `XYZFILE`                       |                           | 生成 XYZ 坐标文件 |
| `PDBFILE`                       |                           | 生成 PDB 文件 |
| `UNO`                           |                           | 生成 [UHF 自然轨道](sec:modelchemistries.hftype.uhfno) |
| `NoPropFile`                    |                           | 禁止写入[性质文件](sec:property_file.detailed) |
| `KeepTransDensity`              |                           | 将跃迁密度矩阵保留在磁盘上 |
:::
