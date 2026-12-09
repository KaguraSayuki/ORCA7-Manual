(sec:modelchemistries.semiempirical)=
```{index} 半经验方法, SQM
```
# 半经验方法

半经验量子力学方法（SQM）适于处理许多超大体系。通过有针对性地引入近似，这些方法能大幅降低计算成本，同时在广泛的化学空间内保持合理精度。它们特别适合用 [NEB-TS](sec:structurereactivity.neb.nebts) 模拟反应路径，或在 ONIOM 等[多尺度方法](sec:modelchemistries.mm.orca)中定义 SQM 区域。

(sec:modelchemistries.semiempirical.ndo)=
```{index} NDO, CNDO, INDO, NDDO, MNDO, AM1, PM3, 半经验方法; NDO, 半经验方法; CNDO, 半经验方法; INDO, 半经验方法; NDDO, 半经验方法; MNDO, 半经验方法; AM1, 半经验方法; PM3
```
## 忽略微分重叠：CNDO、INDO 和 NDDO

ORCA 目前可用多种基于“忽略微分重叠”近似 {cite}`pople1970approx,sedlej1985semi` 的方法计算能量及解析梯度，包括 AM1 {cite}`dewar1985am`、PM3 {cite}`stewart1989comp`、MNDO {cite}`dewar1977theor,thiel1992theor,dewar1977am` 以及 CNDO、INDO 和 NDDO 的其他变体。MNDO、AM1 和 PM3 源于 Dewar 课题组的工作，仅适用于主族元素；其参数经过优化，以重现分子结构和能量学性质。较早的 CNDO/1,2 和 INDO/1,2 由 Pople 课题组开发 {cite}`pople1965chem,pople1966chem,santry1968am,santry1967chem,pople1967chem,clack1972chem,clack1974mol,clack1974theor,boehm1981theor`，设计目的是近似模拟极小基组的*从头算*结果。Zerner 课题组的方法（ZINDO/1,2 和 ZINDO/S）与这些早期方法关系密切，同时也针对过渡金属进行了充分的参数化 {cite}`ridley1973theor,bacon1979theor,zerner1980am,anderson1986inorg,anderson1990inorg,anderson1991int,zerner1990reviews,zerner1992metal,zerner1996metal,cory1991chem,kotzian1992theor`。

ZINDO/1 适于几何优化，ZINDO/2 在这方面稍逊。ZINDO/S 在适中规模的组态相互作用计算中能给出良好的电子激发态结果，也已成功用于计算大型过渡金属配合物的电子分布和自旋分布 {cite}`anderson1991int,zerner1990reviews,zerner1992metal,zerner1996metal,cory1991chem,kotzian1992theor`。ORCA 中的 ZNDDO/1,2 是相应 INDO 方法的直接扩展，未更改任何参数，但采用 NDDO 近似后，对库仑相互作用的描述略为准确 {cite}`nieke1984theor,koehler1972zchem`。初步经验表明，计算过渡金属配合物的结构时，这些方法优于相应的 INDO 方法，但总体上仍存在类似缺陷。上述各方法均有解析梯度，可用较低成本获得合理的分子结构，或初步了解所研究体系的行为。不过，切勿将 ZINDO/S（或 CNDO/S）用于结构优化：这些方法不能准确描述核间排斥，用于优化没有物理意义，会给出严重错误的结果。

:::{tip}
ORCA 尚未内置 PM6 或 RM1 等较新的 MNDO 方法，但可通过 ORCA 的[外部优化器功能](sec:structurereactivity.optimization.externalmethods)调用 [MOPAC](https://github.com/openmopac/mopac) 来使用它们。[MOPAC](https://github.com/openmopac/mopac) 可通过相应的封装脚本向 ORCA 提供能量和梯度；该脚本可从 [ORCA 外部工具 GitHub 仓库](https://github.com/ORCAQuantumChemistry/orca-external-tools)下载。
:::

(sec:modelchemistries.semiempirical.ndo.basicusage)=
### 基本用法

基于 NDDO 的 MNDO、AM1 和 PM3 方法可分别通过简单输入关键词 `!MNDO`、`!AM1` 和 `!PM3` 调用。

```orca
!MNDO
```

```orca
!AM1
```

```orca
!PM3
```

可在 `%method` 块中进一步指定这些方法及其他方法。例如，采用 INDO/1 参数集的 INDO 计算可写为：

```orca
%method
  Method  INDO
  Version INDO_1
end
```

也可将相应的参数化方案直接指定为 `Method`：

```orca
%method
  Method INDO_1
end
```

:::{note}
半经验方法还可与 MP2 结合（仅能计算能量），例如设置 `Method AM1` 和 `DoMP2 true`。这是否能改善半经验计算结果尚有疑问，但 ORCA 支持这种组合。
:::

(sec:modelchemistries.semiempirical.ndo.customparams)=
### 自定义参数

可通过 `%ndoparas` 块直接修改内置半经验参数。各元素的参数均可用数组 `P` 定义：

```orca
%ndoparas
  P[<atomic number>,<parameter number>] <real>
end
```

例如，可将碳（Z = 6）的共振积分参数 BS（s 壳层的 beta 参数，编号 25）设为 20 eV：

```orca
%ndoparas
  P[6,25] 20
end
```

下表列出可修改的全部参数，其中大部分主要供专家使用。最常修改的是 beta 参数（编号 25 至 28）。多数程序要求在这里输入负值；ORCA 对共振积分采用的定义则使 beta 参数为正值。

:::{tabularcolumns} \Y{0.30}\Y{0.20}\Y{0.50}
:::
(tab:modelchemistries.semiempirical.ndo.paras)=
:::{flat-table} 可在 `%ndoparas` 块中设置的参数
:header-rows: 1
:class: longtable
:class: footnotesize

* - 参数
  - 编号
  - 说明

* - {cspan}`2` *芯积分（eV）*

* - `US`
  - `0`
  -

* - `UP`
  - `1`
  -

* - `UD`
  - `2`
  -

* - `UF`
  - `3`
  -

* - {cspan}`2` *基组参数（双 ζ）*

* - `NSH`
  - `4`
  - 该元素的壳层数

* - `NZS`
  - `5`
  - s 壳层的 Slater 型轨道数

* - `ZS1`
  - `6`
  - 第一个指数

* - `ZS2`
  - `7`
  - 第二个指数

* - `CS1`
  - `8`
  - 第一个收缩系数

* - `CS2`
  - `9`
  - 第二个收缩系数

* - `NZP`
  - `10`
  - p 壳层的 Slater 型轨道数

* - `ZP1`
  - `11`
  -

* - `ZP2`
  - `12`
  -

* - `CP1`
  - `13`
  -

* - `CP2`
  - `14`
  -

* - `NZD`
  - `15`
  - d 壳层的 Slater 型轨道数

* - `ZD1`
  - `16`
  -

* - `ZD2`
  - `17`
  -

* - `CD1`
  - `18`
  -

* - `CD2`
  - `19`
  -

* - `NZF`
  - `20`
  - f 壳层的 Slater 型轨道数

* - `ZF1`
  - `21`
  -

* - `ZF2`
  - `22`
  -

* - `CF1`
  - `23`
  -

* - `CF2`
  - `24`
  -

* - {cspan}`2` *共振积分参数（eV）*

* - `BS`
  - `25`
  - s 壳层的 beta 参数

* - `BP`
  - `26`
  - p 壳层的 beta 参数

* - `BD`
  - `27`
  - d 壳层的 beta 参数

* - `BF`
  - `28`
  - f 壳层的 beta 参数

* - {cspan}`2` *基态电子数*

* - `NEL`
  - `29`
  - 电子总数（整数）

* - `NS`
  - `30`
  - s 壳层的分数占据数

* - `NP`
  - `31`
  - p 壳层的分数占据数

* - `ND`
  - `32`
  - d 壳层的分数占据数

* - `NF`
  - `33`
  - f 壳层的分数占据数

* - {cspan}`2` *单中心排斥积分（gamma，单位为 eV）*

* - `GSS`
  - `34`
  -

* - `GSP`
  - `35`
  -

* - `GSD`
  - `36`
  -

* - `GSF`
  - `37`
  -

* - `GPP`
  - `38`
  -

* - `GPD`
  - `39`
  -

* - `GPF`
  - `40`
  -

* - `GDD`
  - `41`
  -

* - `GDF`
  - `42`
  -

* - `GFF`
  - `43`
  -

* - {cspan}`2` *Slater-Condon 参数（eV）*

* - `F2PP`
  - `44`
  -

* - `F2PD`
  - `45`
  -

* - `F2DD`
  - `46`
  -

* - `F4DD`
  - `47`
  -

* - `G1SP`
  - `48`
  -

* - `G1PD`
  - `49`
  -

* - `G2SD`
  - `50`
  -

* - `G3PD`
  - `51`
  -

* - `R1SPPD`
  - `52`
  -

* - `R2SDPP`
  - `53`
  -

* - `R2SDDD`
  - `54`
  -

* - {cspan}`2` *Dewar 型模型的核间排斥参数*

* - `NR1`
  - `55`
  -

* - `NR2`
  - `56`
  -

* - `NR3`
  - `57`
  -

* - `NR4`
  - `58`
  -

* - `NR5`
  - `59`
  -

* - `NR6`
  - `60`
  -

* - `NR7`
  - `61`
  -

* - `NR8`
  - `62`
  -

* - `NR9`
  - `63`
  -

* - `NR10`
  - `64`
  -

* - `NR11`
  - `65`
  -

* - `NR12`
  - `66`
  -

* - `NR13`
  - `67`
  -

* - {cspan}`2` *MNDO/d 的核吸引与排斥参数*

* - `RHO`
  - `68`
  -

* - {cspan}`2` *自旋–轨道耦合参数*

* - `SOCP`
  - `69`
  - p 壳层的自旋–轨道耦合

* - `SOCD`
  - `70`
  - d 壳层的自旋–轨道耦合

* - `SOCF`
  - `71`
  - f 壳层的自旋–轨道耦合

:::

“分子”参数同样在 `%ndoparas` 块中设置，使用 `IntFA`（“相互作用因子”）：

```orca
%ndoparas
  IntFA[PP_PI] 0.585
  # The interaction factors exist for
  #  SS_SIGMA
  #  SP_SIGMA
  #  SD_SIGMA
  #  PP_SIGMA
  #  PD_SIGMA
  #  DD_SIGMA
  #  PP_PI
  #  PD_PI
  #  DD_PI
  #  DD_DELTA
  # the parameter entering the Coulomb integrals
  # in INDO/S
  FGamma 1.2
end
```

(sec:modelchemistries.semiempirical.ndo.keywords)=
### 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:modelchemistries.semiempirical.ndo.keywords.simple)=
:::{flat-table} 基于 NDO 的方法的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `AM1`
  - 启用 AM1

* - `PM3`
  - 启用 PM3

* - `MNDO`
  - 启用 MNDO

* - `ZINDO/1`
  - 启用 ZINDO/1

* - `ZINDO/2`
  - 启用 ZINDO/2

* - `ZINDO/S`
  - 启用 ZINDO/S

* - `ZNDDO/1`
  - 启用 ZNDDO/1

* - `ZNDDO/2`
  - 启用 ZNDDO/2

:::

:::{tabularcolumns} \Y{0.24}\Y{0.20}\Y{0.56}
:::
(tab:modelchemistries.semiempirical.ndo.keywords.block)=
:::{flat-table} 基于 NDO 的方法的 `%method` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `Method`
  - `AM1`
  - 启用 AM1

* -
  - `PM3`
  - 启用 PM3

* -
  - `MNDO`
  - 启用 MNDO

* -
  - `CNDO_1`
  - 启用 CNDO/1

* -
  - `CNDO_2`
  - 启用 CNDO/2

* -
  - `CNDO_S`
  - 启用 CNDO/S

* -
  - `INDO_1`
  - 启用 INDO/1

* -
  - `INDO_2`
  - 启用 INDO/2

* -
  - `INDO_S`
  - 启用 INDO/S

* -
  - `ZINDO_1`
  - 启用 ZINDO/1

* -
  - `ZINDO_2`
  - 启用 ZINDO/2

* -
  - `ZINDO_S`
  - 启用 ZINDO/S

* -
  - `ZNDDO_1`
  - 启用 ZNDDO/1

* -
  - `ZNDDO_2`
  - 启用 ZNDDO/2

* -
  - `CNDO`
  - 启用 CNDO，需设置 `Version`

* -
  - `INDO`
  - 启用 INDO，需设置 `Version`

* -
  - `NDDO`
  - 启用 NDDO，需设置 `Version`

* - `Version`
  - `CNDO_1`
  - 将 CNDO 的参数集设为 `CNDO_1`

* -
  - `CNDO_2`
  - 将 CNDO 的参数集设为 `CNDO_2`

* -
  - `CNDO_S`
  - 将 CNDO 的参数集设为 `CNDO_S`

* -
  - `INDO_1`
  - 将 INDO 的参数集设为 `INDO_1`

* -
  - `INDO_2`
  - 将 INDO 的参数集设为 `INDO_2`

* -
  - `INDO_S`
  - 将 INDO 的参数集设为 `INDO_S`

* -
  - `ZINDO_1`
  - 将 INDO 的参数集设为 `ZINDO_1`

* -
  - `ZINDO_2`
  - 将 INDO 的参数集设为 `ZINDO_2`

* -
  - `ZINDO_S`
  - 将 INDO 的参数集设为 `ZINDO_S`

* -
  - `ZNDDO_1`
  - 将 NDDO 的参数集设为 `ZNDDO_1`

* -
  - `ZNDDO_2`
  - 将 NDDO 的参数集设为 `ZNDDO_2`

* -
  - `MNDO`
  - 将 NDDO 的参数集设为 `MNDO`

* -
  - `AM1`
  - 将 NDDO 的参数集设为 `AM1`

* -
  - `PM3`
  - 将 NDDO 的参数集设为 `PM3`

:::

(sec:modelchemistries.semiempirical.xtb)=
```{index} GFN0-xTB（接口调用）, GFN1-xTB（接口调用）, GFN2-xTB（接口调用）, 半经验方法; GFN0-xTB（接口调用）, 半经验方法; GFN1-xTB（接口调用）, 半经验方法; GFN2-xTB（接口调用）
```
## 扩展紧束缚方法：GFN0-xTB、GFN1-xTB 和 GFN2-xTB

ORCA 可调用 Grimme 等人开发的 xtb 程序，以常用的 GFN0-xTB、GFN1-xTB 和 GFN2-xTB 哈密顿算符进行多种计算。{cite}`grimme2017xtb,grimme2019xtb,pracht2019xtb` 用户须提供 Grimme 课题组的可执行文件。软件包可从 GitHub 发布页免费下载，`xtb` 独立程序及配套工具的用法见 `xtb` 文档。ORCA 只使用 `bin/xtb` 文件，请将其复制到其他 ORCA 可执行文件所在目录，并重命名为 `otool_xtb`。

:::{warning}
- 请使用 6.7.1 或更高版本的 `xtb`。旧版不能完全兼容 ORCA，或缺少某些功能，例如无法调用溶剂化模型。Windows 用户还应将 `libiomp5md.dll` 从 XTB 目录复制到 ORCA 目录。
- 在 Linux 上，`xtb` 接口要求默认 shell（即 `/bin/sh`）符合 POSIX 标准，例如可用 `bash` 或 `dash`，不能使用 `csh` 或 `tcsh`。
:::

可通过 `GFN0-xTB`、`GFN-xTB` 和 `GFN2-xTB` 关键词调用相应的 xTB 方法，通过 `GFN-FF` 调用 GFN-FF 通用力场：

```orca
!GFN0-xTB  # Synonym: XTB0
```

```orca
!GFN-xTB  # Synonym: XTB1
```

```orca
!GFN2-xTB  # Synonym: XTB2
```

```orca
!GFN-FF  # Synonym: XTBFF
```

```orca
!g-xTB
```

:::{important}
g-xTB 尚属实验性方法，必须使用其专用可执行文件，可从 Grimme 课题组的 [GitHub 仓库](https://github.com/grimme-lab/g-xtb)获取。须用该文件替换 `otool_xtb`，或设置 `XTBEXE` 环境变量指向该文件。此实验版本尚不支持其他 xTB 方法的全部功能，例如溶剂化。
:::

xTB 可用于以下计算：

- 单点能
- 能量和梯度
- 几何优化，包括各类约束和弛豫势能面扫描等
- 弹性带法计算
- 数值频率计算
- 内禀反应坐标计算
- 分子动力学计算
- QM/MM 计算

:::{note}
- GFN0-xTB 是非自洽紧束缚方法。它比 GFN1-xTB 和 GFN2-xTB 快数倍，但精度通常低于这两种方法，有时甚至不及 GFN-FF。根据我们的经验，仅当 GFN1-xTB 和 GFN2-xTB 对目标体系均出现定性错误时才推荐使用 GFN0-xTB。
- GFN0-xTB、GFN1-xTB 和 GFN2-xTB 还可用于生成初始路径或在 xTB 水平计算初始过渡态结构，供后续更高理论水平的 NEB 计算使用。详情见 {ref}`sec:structurereactivity.neb`。
:::

(sec:modelchemistries.semiempirical.xtb.solvation)=
### xTB 中的溶剂化

xTB 计算支持三种隐式溶剂化模型：

1. 解析线性化 Poisson-Boltzmann（ALPB）溶剂化模型 {cite}`grimme2021alpb`
2. 区域分解 COSMO（ddCOSMO）{cite}`ddcosmo2013`
3. 扩展类导体可极化连续介质模型（CPCM-X）{cite}`cpcmx2023`

可用简单输入关键词调用这些模型：

```orca
!ALPB(solvent)  # use ALPB
```

```orca
!DDCOSMO(solvent)  # use ddCOSMO
```

```orca
!CPCMX(solvent)  # use CPCMX
```

其中 `solvent` 可取 {numref}`tab:modelchemistries.semiempirical.xtb.solvation.solvents` 中为相应模型列出的任一溶剂。

也可通过 `%xtb` 块调用，以下以 ALPB 为例：

```orca
%xtb
  DoALPB true
  ALPBSolvent "water"
end
```

:::{tabularcolumns} \Y{0.56}\Y{0.14}\Y{0.15}\Y{0.15}
:::
(tab:modelchemistries.semiempirical.xtb.solvation.solvents)=
:::{flat-table} `xtb` 各隐式溶剂化模型支持的溶剂
:header-rows: 1
:class: footnotesize

* - 溶剂
  - ALPB
  - ddCOSMO
  - CPCM-X

* - `1,2,4-trimethylbenzene`
  - 
  - 
  - X

* - `1,2-dichloroethane`
  - 
  - 
  - X

* - `1,4-dioxane`, `dioxane`
  - X
  - X
  - 

* - `1-butanol`, `butanol`
  - 
  - 
  - X

* - `1-chlorohexane`, `chlorohexane`
  - 
  - 
  - X

* - `1-decanol`, `decanol`
  - 
  - 
  - X

* - `1-fluorooctane`
  - 
  - 
  - X

* - `1-heptanol`, `heptanol`
  - 
  - 
  - X

* - `1-hexanol`, `hexanol`
  - 
  - 
  - X

* - `1-iodohexadecane`, `hexadecyliodide`
  - 
  - 
  - X

* - `1-nonanol`, `nonanol`
  - 
  - 
  - X

* - `1-octanol`, `octanol`
  - X
  - X
  - X

* - `1-pentanol`, `pentanol`
  - 
  - 
  - X

* - `1-propanol`, `propanol`
  - 
  - 
  - X

* - `2,2,4-trimethylpentane`, `isooctane`
  - 
  - 
  - X

* - `2,6-dimethylpyridine`
  - 
  - 
  - X

* - `2-butanol`, `secbutanol`
  - 
  - 
  - X

* - `2-methoxyethanol`, `methoxyethanol`
  - 
  - 
  - X

* - `2-methyl-1-propanol`, `isobutanol`
  - 
  - 
  - X

* - `2-methylpyridine`, `2methylpyridine`
  - 
  - 
  - X

* - `2-propanol`, `isopropanol`
  - 
  - 
  - X

* - `4-methyl-2-pentanone`, `4methyl2pentanone`
  - 
  - 
  - X

* - `acetic acid`, `aceticacid`
  - 
  - 
  - X

* - `acetone`
  - X
  - X
  - 

* - `acetonitrile`, `mecn`, `ch3cn`
  - X
  - X
  - X

* - `acetophenone`
  - 
  - 
  - X

* - `aniline`
  - X
  - X
  - X

* - `anisole`
  - 
  - 
  - X

* - `benzaldehyde`
  - X
  - X
  - 

* - `benzene`
  - X
  - X
  - X

* - `benzonitrile`
  - 
  - 
  - X

* - `benzyl alcohol`, `benzylalcohol`
  - 
  - 
  - X

* - `bromobenzene`
  - 
  - 
  - X

* - `bromoethane`
  - 
  - 
  - X

* - `bromoform`
  - 
  - 
  - X

* - `butanone`
  - 
  - 
  - X

* - `butyl ethanoate`, `butyl acetate`, `butylacetate`
  - 
  - 
  - X

* - `n-butylbenzene`, `butylbenzene`
  - 
  - 
  - X

* - `sec-butylbenzene`, `secbutylbenzene`
  - 
  - 
  - X

* - `tert-butylbenzene`, `tbutylbenzene`
  - 
  - 
  - X

* - `carbon disulfide`, `carbondisulfide`, `cs2`
  - X
  - X
  - X

* - `carbon tetrachloride`, `ccl4`
  - 
  - 
  - X

* - `chlorobenzene`
  - 
  - 
  - X

* - `chloroform`, `chcl3`
  - X
  - X
  - X

* - `conductor`
  - 
  - X
  - 

* - `m-cresol`, `mcresol`
  - 
  - 
  - X

* - `cyclohexane`
  - 
  - 
  - X

* - `cyclohexanone`
  - 
  - 
  - X

* - `decalin`
  - 
  - 
  - X

* - `n-decane`, `decane`
  - 
  - 
  - X

* - `dibromomethane`
  - 
  - 
  - X

* - `dibutylether`
  - 
  - 
  - X

* - `o-dichlorobenzene`, `odichlorobenzene`
  - 
  - 
  - X

* - `dichloromethane`, `ch2cl2`, `dcm`
  - X
  - X
  - X

* - `diethyl ether`, `diethylether`
  - X
  - X
  - X

* - `diisopropyl ether`, `diisopropylether`
  - 
  - 
  - X

* - `n,n-dimethylacetamide`, `dimethylacetamide`
  - 
  - 
  - X

* - `n,n-dimethylformamide`, `dimethylformamide`, `dmf`
  - X
  - X
  - X

* - `dimethylsulfoxide`, `dmso`
  - X
  - X
  - X

* - `diphenylether`
  - 
  - 
  - X

* - `n-dodecane`, `dodecane`
  - 
  - 
  - X

* - `ethanol`
  - X
  - X
  - X

* - `ethyl acetate`, `ethylacetate`, `ethanoate`
  - X
  - X
  - X

* - `ethyl phenyl ether`, `ethoxybenzene`
  - 
  - 
  - X

* - `ethylbenzene`
  - 
  - 
  - X

* - `fluorobenzene`
  - 
  - 
  - X

* - `furan`, `furane`
  - X
  - X
  - 

* - `n-heptane`, `heptane`
  - 
  - 
  - X

* - `n-hexadecane`, `hexadecane`
  - X
  - X
  - X

* - `n-hexane`, `hexane`
  - X
  - X
  - X

* - `iodobenzene`
  - 
  - 
  - X

* - `isopropylbenzene`
  - 
  - 
  - X

* - `p-isopropyltoluene`, `isopropyltoluene`
  - 
  - 
  - X

* - `mesitylene`
  - 
  - 
  - X

* - `methanol`
  - X
  - X
  - X

* - `n-methylformamide`, `methylformamide`
  - 
  - 
  - X

* - `nitrobenzene`, `phno2`
  - 
  - 
  - X

* - `nitroethane`
  - 
  - 
  - X

* - `nitromethane`, `meno2`
  - X
  - X
  - X

* - `o-nitrotoluene`, `onitrotoluene`
  - 
  - 
  - X

* - `n-nonane`, `nonane`
  - 
  - 
  - X

* - `n-octane`, `octane`
  - 
  - 
  - X

* - `n-pentadecane`, `pentadecane`
  - 
  - 
  - X

* - `octanol(wet)`, `wetoctanol`, `woctanol`
  - X
  - X
  - 

* - `n-pentane`, `pentane`
  - 
  - 
  - X

* - `perfluorobenzene`, `hexafluorobenzene`
  - 
  - 
  - X

* - `phenol`
  - X
  - X
  - 

* - `pyridine`
  - 
  - 
  - X

* - `tetrachloroethene`, `c2cl4`
  - 
  - 
  - X

* - `tetrahydrofuran`, `thf`
  - X
  - X
  - X

* - `tetrahydrothiophene-s,s-dioxide`, `tetrahydrothiophenedioxide`, `sulfolane`
  - 
  - 
  - X

* - `tetralin`
  - 
  - 
  - X

* - `toluene`
  - X
  - X
  - X

* - `tributylphosphate`
  - 
  - 
  - X

* - `triethylamine`
  - 
  - 
  - X

* - `n-undecane`, `undecane`
  - 
  - 
  - X

* - `water`, `h2o`
  - X
  - X
  - X

* - `xylene`
  - 
  - 
  - X

:::

:::{note}
- 当作业跨多个节点运行时，XTB 工具实际使用的核数可能少于 `PAL` 关键词指定的核数。
:::

(sec:modelchemistries.semiempirical.xtb.keywords)=
### 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:modelchemistries.semiempirical.xtb.keywords.simple)=
:::{flat-table} 扩展紧束缚方法的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `XTB`
  - 启用 GFN2-xTB

* - `XTB0`
  - 启用 GFN0-xTB

* - `GFN0-XTB`
  - 启用 GFN0-xTB

* - `XTB1`
  - 启用 GFN1-xTB

* - `GFN-XTB`
  - 启用 GFN1-xTB

* - `XTB2`
  - 启用 GFN2-xTB

* - `GFN2-XTB`
  - 启用 GFN2-xTB

* - `XTBFF`
  - 启用 GFN-FF

* - `GFN-FF`
  - 启用 GFN-FF

* - `g-xTB`
  - 启用 g-xTB。此功能为实验性质，须使用专用 g-xTB 可执行文件。

* - `ALPB(<solvent>)`
  - 对 `<solvent>` 启用 ALPB 溶剂化模型，例如 `ALPB(Water)`

* - `DDCOSMO(<solvent>)`
  - 对 `<solvent>` 启用 DDCOSMO 溶剂化模型，例如 `DDCOSMO(Water)`

* - `CPCMX(<solvent>)`
  - 对 `<solvent>` 启用 CPCMX 溶剂化模型，例如 `CPCMX(Water)`

:::

:::{tabularcolumns} \Y{0.24}\Y{0.22}\Y{0.54}
:::
(tab:modelchemistries.semiempirical.xtb.keywords.block)=
:::{flat-table} 扩展紧束缚方法的 `%xtb` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `XTBInputString`
  - `"<string>"`
  - 向 `otool_xtb` 调用传递一个字符串

* - `XTBInputString2`
  - `"<string>"`
  - 向 `otool_xtb` 调用传递第二个字符串

* - `NProcs`
  - `<integer>`
  - 设置运行 `otool_xtb` 的处理器数，默认采用 ORCA 的 `PAL` 设置

* - `MaxCore`
  - `<integer>`
  - 为 `xtb` 运行预留的内存（MB），默认采用 ORCA 的 `maxcore` 设置

* - `Accuracy`
  - `<real>`
  - 设置 `otool_xtb` 中 `--acc` 的精度，默认为 ORCA 精度 × 1.e6

* - `DoALPB`
  - `true`/`false`
  - 在 `xtb` 计算中启用 ALPB 溶剂化模型

* - `ALPBSolvent`
  - `"<solvent>"`
  - 设置 ALPB 使用的溶剂 `<solvent>`

* - `DoDDCOSMO`
  - `true`/`false`
  - 在 `xtb` 计算中启用 DDCOSMO 溶剂化模型

* - `DDCOSMOSolvent`
  - `"<solvent>"`
  - 设置 DDCOSMO 使用的溶剂 `<solvent>`

* - `Epsilon`
  - `<real>`
  - 设置介电常数，仅适用于 ddCOSMO

* - `DoCPCMX`
  - `true`/`false`
  - 在 `xtb` 计算中启用 CPCMX 溶剂化模型

* - `CPCMXSolvent`
  - `"<solvent>"`
  - 设置 CPCMX 使用的溶剂 `<solvent>`

* - `ETemp`
  - `<real>`
  - 通过 `otool_xtb` 中的 `--etemp` 设置电子温度

:::

(sec:modelchemistries.semiempirical.nativextb)=
```{index} GFN1-xTB（原生实现）, GFN2-xTB（原生实现）, 半经验方法; GFN1-xTB（原生实现）, 半经验方法; GFN2-xTB（原生实现）
```
## 原生 GFN-xTB 和 GFN2-xTB

:::{versionadded} 6.1.0
GFN1-xTB 和 GFN2-xTB 的原生实现
:::

ORCA 内置 GFN-xTB 和 GFN2-xTB。相比外部 `xtb` 程序接口，原生实现还可使用 ORCA 的 {ref}`SCF <sec:essentials.scf>` 和 {ref}`绘图 <sec:utilities.plots>` 功能。

可用简单关键词 `!Native-GFN-xTB` 和 `!Native-GFN2-xTB` 调用原生 xTB 方法：

```orca
!Native-GFN-xTB  # Synonym: Native-GFN1-xTB, Native-XTB1
```

```orca
!Native-GFN2-xTB  # Synonym: Native-XTB2
```

:::{warning}
为根据原子电荷和多极矩快速重启 SCF，原生 xTB 方法会写出 `basename.xtbw` 文件。如有这样的 `.xtbw` 文件，程序会使用它代替 `.gbw` 文件重启。
:::

(sec:modelchemistries.semiempirical.nativextb.customparam)=
### 自定义参数化

原生实现可从名为 `basename.xtb.json` 的 JSON 参数文件读取自定义半经验参数。其格式与 dxtb 程序使用的 JSON 文件相同（见 [dxtb 文档](https://dxtb.readthedocs.io/en/latest/)），可通过写出内部参数来生成。在 `%method` 块中可启用或关闭参数读写：

```orca
%method
  XTBParamFile "orca.xtb.json" # set parameter filename to orca.xtb.json
  WriteXTBParam true      # if true: write parameters to orca.xtb.json file
  WriteXTBParamDry false  # if true: write parameters to orca.xtb.json file
                          # and exit
  ReadXTBParam false      # if true: read parameters from orca.xtb.json file
end
```

参数文件默认以计算任务的基本名称命名（`basename.xtb.json`），也可在 `%method` 块中用 `XTBParamFile` 指定其他名称。若只需从默认参数生成参数文件，请设置 `WriteXTBParamDry true`。

:::{warning}
原生 xTB 实现不支持更改基组。
:::

(sec:modelchemistries.semiempirical.nativextb.spinpol)=
```{index} spGFN1-xTB（原生实现）, spGFN2-xTB（原生实现）, 半经验方法; spGFN1-xTB（原生实现）, 半经验方法; spGFN2-xTB（原生实现）
```
### 自旋极化的原生 xTB

原始 GFNn-xTB 方法的能量表达式与自旋无关，因此即使对开壳层体系也通常使用 RHF/RKS 型波函数。由于能量表达式不含自旋，较高自旋多重度的电子态总是比相应低自旋态能量更高。自旋极化 xTB 方法弥补了这一不足。其自旋极化变体 {cite}`grimme2023spxtb` 称为 spGFN1-xTB 和 spGFN2-xTB，引入了简单的格点内自旋相关项，可稳定高自旋态，使 xTB 可用于筛选可能的高自旋组态。

可通过简单关键词 `!Native-spGFN1-xTB` 和 `!Native-spGFN2-xTB` 调用原生自旋极化 xTB 方法：

```orca
!Native-spGFN1-xTB  # Synonym: Native-spGFN-xTB, Native-spXTB1
```

```orca
!Native-spGFN2-xTB  # Synonym: Native-spXTB2
```

自旋极化项只影响高自旋态。与 RHF/RKS 型计算相比，计算成本约增加一倍，因为所用 UHF/UKS 型波函数需要进行两次 Fock 矩阵对角化，而非一次。

(sec:modelchemistries.semiempirical.nativextb.scf)=
### 原生 xTB 的 SCF 计算

原生 xTB 默认采用模拟 `xtb` 程序 SCF 流程的专用设置，覆盖 ORCA 的其他全部 SCF 设置。这些设置利用了 xTB 的特性，尤其是仅用原子电荷和多极矩即可构建 Fock 矩阵。因此，对 xTB 而言，专用 SCF 通常比 ORCA 默认 SCF 更快。不过，默认 SCF 更稳健，在 `xtb` SCF 无法收敛的困难情形下可能成功。

若要改用标准 ORCA SCF，请在 `%scf` 块中将 `UseXTBMixer` 设为 `false`：

```orca
%scf
  UseXTBMixer false    # if true (default): special xTB SCF is used
end
```

ORCA 默认 SCF 往往能使难处理的电子结构收敛，但应谨慎使用这些结果。必须强制 SCF 收敛时，GFNn-xTB 哈密顿算符往往不足以描述所研究的体系。此时应检查 Mulliken 电荷是否合理；通过前述参数文件略微调整元素对参数也可能有所帮助。

:::{warning}
xTB 方法的所有 SCF 迭代均采用直接方式。
:::

(sec:modelchemistries.semiempirical.nativextb.fod)=
### 原生 xTB 的 FOD 分析

为更好地考虑静态相关，xTB 默认采用[有限温度 SCF](sec:essentials.scf.leanscf.specialfeatures.finitetemp)，电子温度为 300 K。由于 300 K 太低，不适合用相应的[分数占据数加权密度（FOD）](sec:spectroscopyproperties.fod)作诊断，程序默认不输出 FOD。在 `%scf` 输入块中将 `XTBFOD` 设为 `true` 即可启用 FOD 输出。与其他方法一样，可用 `SmearTemp` 关键词控制电子温度：

```orca
%scf
  XTBFOD true    # if true: enable FOD printout and add FOD to density container
  SmearTemp 5000 # 5000 K is typically used for FOD plots with xTB methods
end
```

(sec:modelchemistries.semiempirical.nativextb.solvation)=
### 原生 xTB 中的溶剂化

原生 xTB 实现包含 ALPB 溶剂化模型，其可用溶剂与 `xtb` 程序相同（{ref}`见上表 <tab:modelchemistries.semiempirical.xtb.solvation.solvents>`）。控制关键词与外部 ALPB 相同，可通过简单关键词输入：

```orca
!ALPB(solvent)  # use ALPB
```

原生实现也可与 ORCA 的其他 {ref}`溶剂化模型 <sec:essentials.solvationmodels>` 结合使用。不过，与 xTB 计算本身相比，CPCM 和 SMD 模型的成本相当高，因此推荐使用更快的 ALPB 溶剂化模型。

(sec:modelchemistries.semiempirical.nativextb.keywords)=
### 关键词

:::{tabularcolumns} \Y{0.34}\Y{0.66}
:::
(tab:modelchemistries.semiempirical.nativextb.keywords.simple)=
:::{flat-table} 原生扩展紧束缚方法的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `Native-xTB`
  - 启用原生 GFN2-xTB

* - `Native-spxTB`
  - 启用原生 spGFN2-xTB

* - `Native-xTB1`
  - 启用原生 GFN1-xTB

* - `Native-spxTB1`
  - 启用原生 spGFN1-xTB

* - `Native-GFN-xTB`
  - 启用原生 GFN1-xTB

* - `Native-spGFN-xTB`
  - 启用原生 spGFN1-xTB

* - `Native-GFN1-xTB`
  - 启用原生 GFN1-xTB

* - `Native-spGFN1-xTB`
  - 启用原生 spGFN1-xTB

* - `Native-xTB2`
  - 启用原生 GFN2-xTB

* - `Native-spxTB2`
  - 启用原生 spGFN2-xTB

* - `Native-GFN2-XTB`
  - 启用原生 GFN2-xTB

* - `Native-spGFN2-XTB`
  - 启用原生 spGFN2-xTB

* - `ALPB(<solvent>)`
  - 对 `<solvent>` 启用 ALPB 溶剂化模型，例如 `ALPB(Water)`

:::

:::{tabularcolumns} \Y{0.26}\Y{0.28}\Y{0.46}
:::
(tab:modelchemistries.semiempirical.nativextb.keywords.methodblock)=
:::{flat-table} 原生扩展紧束缚方法的 `%method` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `WriteXTBParam`
  - `true`/`false`
  - 将半经验参数写入 xtb.json 文件

* - `WriteXTBParamDry`
  - `true`/`false`
  - 将半经验参数写入 xtb.json 文件，然后终止运行

* - `ReadXTBParam`
  - `true`/`false`
  - 从 xtb.json 文件读取半经验参数

* - `XTBParamFile`
  - `"filename.xtb.json"`
  - 将 xtb.json 文件名指定为 `"filename.xtb.json"`

:::

:::{tabularcolumns} \Y{0.24}\Y{0.24}\Y{0.52}
:::
(tab:modelchemistries.semiempirical.nativextb.keywords.scfblock)=
:::{flat-table} 原生扩展紧束缚方法的 `%scf` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `XTBFOD`
  - `true`/`false`
  - 启用 FOD 输出

* - `UseXTBMixer`
  - `true`/`false`
  - 使用类似 `xtb` 的专用 SCF 设置

:::
