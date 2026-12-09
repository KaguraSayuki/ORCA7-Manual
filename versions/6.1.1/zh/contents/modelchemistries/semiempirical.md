```{index} 半经验方法
```

(sec:modelchemistries.semiempirical)=
# 半经验方法

半经验量子力学方法（SQM）适用于许多超大体系。这类方法采用专门设计的近似，大幅降低计算成本，同时在化学空间的广大区域内保持合理精度。它们尤其适合用 [NEB-TS](sec:structurereactivity.neb.nebts) 模拟反应路径，或在 ONIOM 等[多尺度方法](sec:modelchemistries.mm.orca)中定义 SQM 区域。

```{index} NDO, CNDO, INDO, NDDO, MNDO
```

(sec:modelchemistries.semiempirical.ndo)=
## 忽略微分重叠：CNDO、INDO 和 NDDO

ORCA 目前已实现多种基于“忽略微分重叠”近似 {cite}`pople1970approx,sedlej1985semi` 的方法，可计算能量和解析梯度，包括 AM1{cite}`dewar1985am`、PM3{cite}`stewart1989comp`、MNDO{cite}`dewar1977theor,thiel1992theor,dewar1977am` 以及 CNDO、INDO 和 NDDO 的其他变体。MNDO、AM1 和 PM3 由 Dewar 课题组开发，仅适用于主族元素，其参数经过优化，以重现分子结构和能量性质。早期的 CNDO/1,2 和 INDO/1,2 由 Pople 课题组开发 {cite}`pople1965chem,pople1966chem,santry1968am,santry1967chem,pople1967chem,clack1972chem,clack1974mol,clack1974theor,boehm1981theor`，旨在粗略模拟极小基组的*从头算*结果。Zerner 课题组的方法（ZINDO/1,2 和 ZINDO/S）与这些早期方法密切相关，对过渡金属也有良好的参数化 {cite}`ridley1973theor,bacon1979theor,zerner1980am,anderson1986inorg,anderson1990inorg,anderson1991int,zerner1990reviews,zerner1992metal,zerner1996metal,cory1991chem,kotzian1992theor`。ZINDO/1 适用于几何优化，ZINDO/2 的适用性稍差。ZINDO/S 在中等规模的组态相互作用计算中就能给出良好的电子激发态结果，也已成功用于计算大型过渡金属配合物的电子和自旋分布 {cite}`anderson1991int,zerner1990reviews,zerner1992metal,zerner1996metal,cory1991chem,kotzian1992theor`。ORCA 中实现的 ZNDDO/1,2 是相应 INDO 方法的直接扩展，未改变任何参数。NDDO 近似对库仑相互作用的描述略为准确，这些方法也因此受益 {cite}`nieke1984theor,koehler1972zchem`。初步使用经验表明，在计算过渡金属配合物结构时，这些方法优于相应的 INDO 方法，但总体上仍有类似的不足。上述所有方法均提供解析梯度，可用较低的计算成本获得合理的分子结构，或初步了解所研究体系的行为。切勿使用 ZINDO/S（或 CNDO/S）进行结构优化。这些方法无法准确描述核间排斥，因此用它们优化结构没有意义，还会导致严重错误的结果。

:::{tip}
虽然 ORCA 尚未实现 PM6、RM1 等较新的 MNDO 方法，但可通过 ORCA 的[外部优化器功能](sec:structurereactivity.optimization.externaloptimizer)和 [MOPAC](https://github.com/openmopac/mopac) 使用这些方法。从 [ORCA 外部工具 GitHub 仓库](https://github.com/ORCAQuantumChemistry/orca-external-tools)下载相应的封装脚本，即可接入 [MOPAC](https://github.com/openmopac/mopac)，为 ORCA 提供能量和梯度。
:::

(sec:modelchemistries.semiempirical.ndo.basicusage)=
### 基本用法

使用简单输入关键词 `!MNDO`、`!AM1` 和 `!PM3`，即可分别调用基于 NDDO 的 MNDO、AM1 和 PM3 方法。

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
   METHOD   INDO
   VERSION  INDO_1
end
```

也可通过 `METHOD` 直接指定相应的参数化方案。

```orca
%method
   METHOD   INDO_1
end
```

:::{note}
也可将半经验方法与 MP2 结合使用（仅限能量计算），例如同时设置 `Method AM1` 和 `DoMP2 true`。这样能否改善半经验计算的结果尚有疑问，但 ORCA 支持这种用法。
:::

(sec:modelchemistries.semiempirical.ndo.customparams)=
### 自定义参数

可通过 `%ndoparas` 块直接修改内置的半经验参数。任何元素特有的参数都可通过数组“P”定义：

```orca
%ndoparas  
   P[<atomic number>,<parameter number>] <real>
end
```

例如，可将碳（Z = 6）的第 25 号参数，即共振积分参数 BS（s 壳层的 β），设为 20 eV：

```orca
%ndoparas  
   P[6,25] 20
end
```

下文列出了所有可修改的参数，其中大多数仅对专业用户有用。最常修改的是 β 参数（编号 25 至 28）。多数程序要求在此输入负值，但按 ORCA 对共振积分的定义，β 取正值。


:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.3}\Y{0.4}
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
   * - {cspan}`2` *共振积分参数（单位为 eV）：*
   * - `BS`
     - `25`
     - s 壳层的 β 参数
   * - `BP`
     - `26`
     - p 壳层的 β 参数
   * - `BD`
     - `27`
     - d 壳层的 β 参数
   * - `BF`
     - `28`
     - f 壳层的 β 参数
   * - {cspan}`2` *基态电子数：*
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
   * - {cspan}`2` *单中心排斥积分（γ，单位为 eV）：*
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
   * - {cspan}`2` *Slater–Condon 参数（单位为 eV）：*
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
   * - {cspan}`2` *Dewar 型模型的核间排斥参数：*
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
   * - {cspan}`2` *MNDO/d 的核吸引/排斥参数：*
   * - `RHO`
     - `68`
     - 
   * - {cspan}`2` *自旋–轨道耦合参数：*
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
:::{raw} latex
\endgroup
:::


“分子”参数也在 `%ndoparas` 块中设置，使用“`INTFA`”（“相互作用因子”）；

```orca
%ndoparas  
   INTFA[PP_PI] 0.585
  # The interaction factors exist for
  #  ss_sigma
  #  sp_sigma
  #  sd_sigma
  #  pp_sigma
  #  pd_sigma
  #  dd_sigma
  #  pp_pi
  #  pd_pi
  #  dd_pi
  #  dd_delta
  # the parameter entering the Coulomb integrals
  # in INDO/S
   FGAMMA 1.2
end
```
(sec:modelchemistries.semiempirical.ndo.keywords)=
### 关键词

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.7}
:::

(tab:modelchemistries.semiempirical.ndo.keywords.simple)=
:::{flat-table} 基于 NDO 的方法的简单输入关键词
:class: footnotesize
:header-rows: 1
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
:::{raw} latex
\endgroup
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.6}
:::

(tab:modelchemistries.semiempirical.ndo.keywords.block)=
:::{flat-table} 基于 NDO 的方法的 `%method` 块输入关键词
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `METHOD`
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
  - 启用 CNDO，须设置 `VERSION`
* -
  - `INDO`
  - 启用 INDO，须设置 `VERSION`
* -
  - `NDDO`
  - 启用 NDDO，须设置 `VERSION`
* - `VERSION`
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
:::{raw} latex
\endgroup
:::

```{index} GFN-xTB（外部接口）
```

(sec:modelchemistries.semiempirical.xtb)=
## 扩展紧束缚方法：GFN0-xTB、GFN-xTB、GFN2-xTB

ORCA 提供与 Grimme 及其合作者开发的 xtb 程序的接口，可使用广泛应用的 GFN0-xTB、GFN-xTB 和 GFN2-xTB 哈密顿量进行各类计算。{cite}`grimme2017xtb,grimme2019xtb,pracht2019xtb` 使用该接口时，用户须自行准备 Grimme 课题组提供的可执行文件。xtb 程序包可免费下载，地址为
<https://github.com/grimme-lab/xtb/releases>。有关
`xtb` 独立程序及其配套工具的详细用法，见 <https://xtb-docs.readthedocs.io/en/latest/contents.html>。ORCA 仅使用 `bin/xtb` 文件。请将其复制到其他 ORCA 可执行文件所在的目录，并重命名为 `otool_xtb`。

:::{warning}
- 请使用 `xtb` 6.7.1 或更高版本。旧版本已无法与 ORCA 完全兼容，或缺少某些功能，例如可能无法调用溶剂化模型。此外，Windows 用户还应将 `libiomp5md.dll` 从 XTB 目录复制到 ORCA 目录。
- 在 Linux 上，`xtb` 接口要求默认 shell（即 `/bin/sh`）符合 POSIX 标准，例如可用 `bash` 或 `dash`，不能使用 `csh` 或 `tcsh`。
:::

使用关键词 `GFN0-xTB`、`GFN-xTB` 和 `GFN2-xTB` 可调用相应的 xTB 方法。使用 `GFN-FF` 可调用 GFN-FF 通用力场：

```orca
! GFN0-xTB  # Synonym: XTB0
```
```orca
! GFN-xTB  # Synonym: XTB1
```
```orca
! GFN2-xTB  # Synonym: XTB2
```
```orca
! GFN-FF # Synonym: XTBFF
```

以下计算可与 XTB 配合使用：

-   单点能计算

-   能量和梯度计算

-   几何优化，包括各类约束和弛豫势能面扫描等

-   微扰弹性带计算

-   数值频率计算

-   内禀反应坐标

-   分子动力学计算

-   QM/MM 计算

:::{Note}

-   XTB0 是一种非自洽紧束缚方法。尽管其速度是 XTB1 和 XTB2 的数倍，精度通常却低于这两种方法，有时甚至低于 XTBFF。根据我们的经验，仅当 XTB1 和 XTB2 对所研究的体系均给出定性错误的结果时，才建议使用 XTB0。

-   XTB0、XTB1 和 XTB2 也可用于在 XTB 水平上生成初始路径或计算初始过渡态结构，二者均可作为后续更高理论水平 NEB 计算的输入。详见 {ref}`sec:structurereactivity.neb` 一节。
:::

(sec:modelchemistries.semiempirical.xtb.solvation)=
### xTB 中的溶剂化

xTB 计算支持三种隐式溶剂化模型： 
1. 解析线性化 Poisson–Boltzmann（ALPB）溶剂化模型{cite}`grimme2021alpb`
2. 区域分解 COSMO（ddCOSMO）{cite}`ddcosmo2013`
3. 扩展类导体可极化连续介质模型（CPCM-X）。{cite}`cpcmx2023` 

可用简单输入关键词调用这些模型：

```orca
! ALPB(solvent) # use ALPB
```
```orca
! DDCOSMO(solvent) # use ddCOSMO
```
```orca
! CPCMX(solvent) # use CPCMX
```

其中 `solvent` 可取 {numref}`tab:modelchemistries.semiempirical.xtb.solvation.solvents` 中为相应模型列出的任一溶剂。

也可通过 `%xtb` 块调用这些模型，下面以 ALPB 为例：

```orca
%xtb
  DOALPB true
  ALPBSOLVENT "water"
end
```
:::{raw} latex
\begingroup
\footnotesize
:::

(tab:modelchemistries.semiempirical.xtb.solvation.solvents)=
:::{table} `xtb` 各隐式溶剂化模型支持的溶剂
:class: footnotesize
|  溶剂             |  ALPB     |   ddCOSMO  |   CPCM-X  |
|:---------------------|:---------:|:----------:|:---------:|
|	1,2,4-三甲苯	|		|		|	X	|
|	1,2-二氯乙烷	|		|		|	X	|
|	1,4-二氧六环 / 二氧六环	|	X	|	X	|		|
|	1-丁醇 / 正丁醇	|		|		|	X	|
|	1-氯己烷 / 氯己烷	|		|		|	X	|
|	1-癸醇 / 正癸醇	|		|		|	X	|
|	1-氟辛烷	|		|		|	X	|
|	1-庚醇 / 正庚醇	|		|		|	X	|
|	1-己醇 / 正己醇	|		|		|	X	|
|	1-碘十六烷 / 碘代十六烷	|		|		|	X	|
|	1-壬醇 / 正壬醇	|		|		|	X	|
|	1-辛醇 / 正辛醇	|	X	|	X	|	X	|
|	1-戊醇 / 正戊醇	|		|		|	X	|
|	1-丙醇 / 正丙醇	|		|		|	X	|
|	2,2,4-三甲基戊烷 / 异辛烷	|		|		|	X	|
|	2,6-二甲基吡啶	|		|		|	X	|
|	2-丁醇 / 仲丁醇	|		|		|	X	|
|	2-甲氧基乙醇 / 甲氧基乙醇	|		|		|	X	|
|	2-甲基-1-丙醇 / 异丁醇	|		|		|	X	|
|	2-甲基吡啶 / 2methylpyridine	|		|		|	X	|
|	2-丙醇 / 异丙醇	|		|		|	X	|
|	4-甲基-2-戊酮 / 4methyl2pentanone	|		|		|	X	|
|	乙酸 / aceticacid	|		|		|	X	|
|	丙酮	|	X	|	X	|		|
|	乙腈 / mecn / ch3cn	|	X	|	X	|	X	|
|	苯乙酮	|		|		|	X	|
|	苯胺	|	X	|	X	|	X	|
|	苯甲醚	|		|		|	X	|
|	苯甲醛	|	X	|	X	|		|
|	苯	|	X	|	X	|	X	|
|	苯甲腈	|		|		|	X	|
|	苯甲醇 / benzylalcohol	|		|		|	X	|
|	溴苯	|		|		|	X	|
|	溴乙烷	|		|		|	X	|
|	三溴甲烷	|		|		|	X	|
|	丁酮	|		|		|	X	|
|	乙酸丁酯 / 醋酸丁酯 / butylacetate	|		|		|	X	|
|	正丁基苯 / 丁基苯	|		|		|	X	|
|	仲丁基苯 / secbutylbenzene	|		|		|	X	|
|	叔丁基苯 / tbutylbenzene	|		|		|	X	|
|	二硫化碳 / carbondisulfide / cs2	|	X	|	X	|	X	|
|	四氯化碳 / ccl4	|		|		|	X	|
|	氯苯	|		|		|	X	|
|	氯仿 / chcl3	|	X	|	X	|	X	|
|	导体	|		|	X	|		|
|	间甲酚 / mcresol	|		|		|	X	|
|	环己烷	|		|		|	X	|
|	环己酮	|		|		|	X	|
|	十氢萘	|		|		|	X	|
|	正癸烷 / 癸烷	|		|		|	X	|
|	二溴甲烷	|		|		|	X	|
|	二丁醚	|		|		|	X	|
|	邻二氯苯 / odichlorobenzene	|		|		|	X	|
|	二氯甲烷 / ch2cl2 / dcm	|	X	|	X	|	X	|
|	乙醚 / diethylether	|	X	|	X	|	X	|
|	二异丙醚 / diisopropylether	|		|		|	X	|
|	N,N-二甲基乙酰胺 / 二甲基乙酰胺	|		|		|	X	|
|	N,N-二甲基甲酰胺（n,n-dimethylformamide / dimethylformamide / dmf）	|	X	|	X	|	X	|
|	dimethylsulfoxide / dmso	|	X	|	X	|	X	|
|	diphenylether	|		|		|	X	|
|	n-dodecane / dodecane	|		|		|	X	|
|	ethanol	|	X	|	X	|	X	|
|	乙酸乙酯（ethyl acetate / ethylacetate / ethanoate）	|	X	|	X	|	X	|
|	苯乙醚（ethyl phenyl ether / ethoxybenzene）	|		|		|	X	|
|	ethylbenzene	|		|		|	X	|
|	fluorobenzene	|		|		|	X	|
|	furan / furane	|	X	|	X	|		|
|	n-heptane / heptane	|		|		|	X	|
|	n-hexadecane / hexadecane	|	X	|	X	|	X	|
|	n-hexane / hexane	|	X	|	X	|	X	|
|	iodobenzene	|		|		|	X	|
|	isopropylbenzene	|		|		|	X	|
|	p-isopropyltoluene / isopropyltoluene	|		|		|	X	|
|	mesitylene	|		|		|	X	|
|	methanol	|	X	|	X	|	X	|
|	n-methylformamide / methylformamide	|		|		|	X	|
|	nitrobenzene / phno2	|		|		|	X	|
|	nitroethane	|		|		|	X	|
|	nitromethane / meno2	|	X	|	X	|	X	|
|	o-nitrotoluene / onitrotoluene	|		|		|	X	|
|	n-nonane / nonane	|		|		|	X	|
|	n-octane / octane	|		|		|	X	|
|	n-pentadecane / pentadecane	|		|		|	X	|
|	水饱和辛醇（octanol(wet) / wetoctanol / woctanol）	|	X	|	X	|		|
|	n-pentane / pentane	|		|		|	X	|
|	perfluorobenzene / hexafluorobenzene	|		|		|	X	|
|	phenol	|	X	|	X	|		|
|	pyridine	|		|		|	X	|
|	tetrachloroethene / c2cl4	|		|		|	X	|
|	tetrahydrofuran / thf	|	X	|	X	|	X	|
|	四氢噻吩-S,S-二氧化物 / 四氢噻吩二氧化物 / 环丁砜	|		|		|	X	|
|	tetralin	|		|		|	X	|
|	toluene	|	X	|	X	|	X	|
|	tributylphosphate	|		|		|	X	|
|	triethylamine	|		|		|	X	|
|	n-undecane / undecane	|		|		|	X	|
|	water / h2o	|	X	|	X	|	X	|
|	xylene	|		|		|	X	|
:::

:::{raw} latex
\endgroup
:::

:::{Note}
-   作业在多个节点上运行时，XTB 工具实际使用的核数可能少于通过 pal 关键词指定的核数。
:::


### 关键词


:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.7}
:::

(tab:modelchemistries.semiempirical.xtb.keywords.simple)=
:::{flat-table} 扩展紧束缚方法的简单输入关键词
:class: footnotesize
:header-rows: 1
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
* - `GFN1-XTB`
  - 启用 GFN1-xTB
* - `XTB2`
  - 启用 GFN2-xTB
* - `GFN2-XTB`
  - 启用 GFN2-xTB
* - `XTBFF`
  - 启用 GFN-FF
* - `GFN-FF`
  - 启用 GFN-FF
* - `ALPB(<solvent>)`
  - 为 `<solvent>` 启用 ALPB 溶剂化模型，例如 ALPB(Water)
* - `DDCOSMO(<solvent>)`
  - 为 `<solvent>` 启用 DDCOSMO 溶剂化模型，例如 DDCOSMO(Water)
* - `CPCMX(<solvent>)`
  - 为 `<solvent>` 启用 CPCMX 溶剂化模型，例如 CPCMX(Water)
:::
:::{raw} latex
\endgroup
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.6}
:::

(tab:modelchemistries.semiempirical.xtb.keywords.block)=
:::{flat-table} 扩展紧束缚方法的 `%xtb` 块输入关键词
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `XTBINPUTSTRING`
  - `"<string>"`
  - 解析字符串并将其传入 `otool_xtb` 调用
* - `XTBINPUTSTRING2`
  - `"<string>"`
  - 解析字符串并将其传入 `otool_xtb` 调用
* - `NPROCS`
  - `<integer>`
  - 设置运行 `otool_xtb` 所用的处理器数，默认采用 ORCA 的 `PAL` 设置
* - `MAXCORE`
  - `<integer>`
  - 为运行 `xtb` 预留的内存（单位为 MB），默认采用 ORCA 的 `maxcore` 设置
* - `ACCURACY`
  - `<real>`
  - 设置 `otool_xtb` 中 `--acc` 的精度，默认为 ORCA 的精度值 × 1.e6
* - `DOALPB`
  - `true`/`false`
  - 在 `xtb` 计算中启用 ALPB 溶剂化模型
* - `ALPBSOLVENT`
  - `"<solvent>"`
  - 指定 ALPB 使用的 `<solvent>`
* - `DODDCOSMO`
  - `true`/`false`
  - 在 `xtb` 计算中启用 DDCOSMO 溶剂化模型
* - `DDCOSMOSOLVENT`
  - `"<solvent>"`
  - 指定 DDCOSMO 使用的 `<solvent>`
* - `EPSILON`
  - `<real>`
  - 设置介电常数，仅适用于 ddCOSMO
* - `DOCPCMX`
  - `true`/`false`
  - 在 `xtb` 计算中启用 CPCMX 溶剂化模型
* - `CPCMXSOLVENT`
  - `"<solvent>"`
  - 指定 CPCMX 使用的 `<solvent>`
* - `ETEMP`
  - `<real>`
  - 设置 `otool_xtb` 中的电子温度 `--etemp`
:::
:::{raw} latex
\endgroup
:::

```{index} GFN-xTB（原生实现）
```

(sec:modelchemistries.semiempirical.nativextb)=
## 原生 GFN-xTB 和 GFN2-xTB
:::{versionadded} 6.1.0
GFN1-xTB 和 GFN2-xTB 的原生实现
:::

ORCA 原生实现了 GFN-xTB 和 GFN2-xTB。与 `xtb` 程序接口不同，原生 xTB 实现可使用 ORCA 的 {ref}`SCF <sec:essentialelements.scfconvergence>` 和 {ref}`绘图 <sec:utilities.plots>` 功能。 

可用简单关键词 `!Native-GFN-xTB` 和 `!Native-GFN2-xTB` 调用原生 xTB 方法：

```orca
! Native-GFN-xTB  # Synonym: Native-GFN1-xTB, Native-XTB1
```
```orca
! Native-GFN2-xTB # Synonym: Native-XTB2
```

:::{warning}
为根据原子电荷和多极矩快速重启 SCF，原生 xTB 方法会写出 `basename.xtbw` 文件。如有这样的 `.xtbw` 文件，程序会使用它代替 `.gbw` 文件重启。
:::

(sec:modelchemistries.semiempirical.nativecustomparam)=
### 自定义参数化

原生实现可读取名为 `basename.xtb.json` 的 JSON 参数文件，以使用自定义半经验参数。该文件与 dxtb 程序使用的 JSON 文件格式相同（见 [dxtb 文档](https://dxtb.readthedocs.io/en/latest/)），可通过写出内部参数生成。可在 `%method` 块中开启或关闭半经验参数的读取和写出：

```orca
%method
  XTBParamFile "orca.xtb.json" # set parameter filename to orca.xtb.json
  WriteXTBParam true      # if true: write parameters to orca.xtb.json file
  WriteXTBParamDry false  # if true: write parameters to orca.xtb.json file
                          # and exit
  ReadXTBParam false      # if true: read parameters from orca.xtb.json file
end
```

默认按计算的基名命名参数文件（`basename.xtb.json`），也可通过 method 块中的 `XTBParamFile` 选项指定其他文件名。若只需用默认参数生成参数文件，可设置 `WriteXTBParamDry true` 进行试运行。 

:::{warning}
原生 xTB 实现不支持更改基组。 
:::

(sec:modelchemistries.semiempirical.nativextb.spinpol)=
### 自旋极化的原生 xTB
原始 GFNn-xTB 方法的能量表达式与自旋无关，因此即使对开壳层体系也通常使用 RHF/RKS 型波函数。由于能量表达式不含自旋，较高自旋多重度的电子态总是比相应低自旋态能量更高。自旋极化 xTB 方法弥补了这一不足。其自旋极化变体 {cite}`grimme2023spxtb` 称为 spGFN1-xTB 和 spGFN2-xTB，引入了简单的格点内自旋相关项，可稳定高自旋态，使 xTB 可用于筛选可能的高自旋组态。

可通过简单关键词 `!Native-spGFN1-xTB` 和 `!Native-spGFN2-xTB` 调用原生自旋极化 xTB 方法：

```orca
! Native-spGFN1-xTB  # Synonym: Native-spGFN-xTB, Native-spXTB1
```
```orca
! Native-spGFN2-xTB # Synonym: Native-spXTB2
```

自旋极化项仅影响高自旋态。与 RHF/RKS 型计算相比，所用的 UHF/UKS 型波函数需要进行两次 Fock 矩阵对角化，而非一次，因此计算成本约为原来的两倍。

(sec:modelchemistries.semiempirical.nativextb.scf)=
### 原生 xTB 的 SCF 计算
原生 xTB 方法默认采用专用 SCF 设置，以模拟 `xtb` 程序的 SCF 过程，并覆盖 ORCA 的所有其他 SCF 设置。这些设置利用了 xTB 的特性，尤其是仅凭原子电荷和多极矩即可构造 Fock 矩阵。因此，对于 xTB 方法，专用 SCF 设置通常比 ORCA 的默认 SCF 更快。不过，ORCA 的默认 SCF 更稳健，在 `xtb` 的 SCF 无法收敛的困难算例中仍有可能收敛。

要改用 ORCA 的标准 SCF 功能，请在 `%scf` 块中将 `UseXTBMixer` 设为 false：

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
### 原生 xTB 的 FOD 计算
为更好地描述静态相关，xTB 方法默认采用[有限温度 SCF](sec:essentialelements.scf.finitetemp)，电子温度为 300 K。默认不输出相应的[分数占据数加权密度（FOD）](sec:spectroscopyproperties.fod)，因为 300 K 的电子温度过低，此时的 FOD 不宜用作诊断指标。在 `%scf` 输入块中将 `XTBFOD` 设为 true 即可输出 FOD。与其他方法一样，可通过 `SmearTemp` 关键词控制电子温度：

```orca
%scf
  XTBFOD true    # if true: Enable FOD printout and add FOD to density container
  SmearTemp 5000 # 5000 K is typically used for FOD plots with xTB methods
end
```

(sec:modelchemistries.semiempirical.nativextb.solvation)=
### 原生 xTB 中的溶剂化模型
xTB 的原生实现包含 ALPB 溶剂化模型，可选溶剂与 `xtb` 程序相同（{ref}`见上表 <tab:modelchemistries.semiempirical.xtb.solvation.solvents>`）。该模型通过简单关键词输入控制，所用关键词与外部 ALPB 实现相同：

```orca
! ALPB(solvent) # use ALPB
```

 原生实现也可与 ORCA 提供的其他{ref}`溶剂化模型 <sec:essentialelements.solvationmodels>`配合使用。但相对于 xTB 计算本身，CPCM 和 SMD 模型的计算开销较大，因此推荐使用较快的 ALPB 溶剂化模型。 

(sec:modelchemistries.semiempirical.nativextb.keywords)=
### 关键词

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.7}
:::

(tab:modelchemistries.semiempirical.nativextb.keywords.simple)=
:::{flat-table} 原生扩展紧束缚方法的简单输入关键词
:class: footnotesize
:header-rows: 1
* - 关键词
  - 说明
* - `NATIVE-XTB`
  - 启用原生 GFN2-xTB
* - `NATIVE-spXTB`
  - 启用原生 spGFN2-xTB
* - `NATIVE-XTB1`
  - 启用原生 GFN1-xTB
* - `NATIVE-spXTB1`
  - 启用原生 spGFN1-xTB
* - `NATIVE-GFN-XTB`
  - 启用原生 GFN1-xTB
* - `NATIVE-spGFN-XTB`
  - 启用原生 spGFN1-xTB
* - `NATIVE-GFN1-XTB`
  - 启用原生 GFN1-xTB
* - `NATIVE-spGFN1-XTB`
  - 启用原生 spGFN1-xTB
* - `NATIVE-XTB2`
  - 启用原生 GFN2-xTB
* - `NATIVE-spXTB2`
  - 启用原生 spGFN2-xTB
* - `NATIVE-GFN2-XTB`
  - 启用原生 GFN2-xTB
* - `NATIVE-spGFN2-XTB`
  - 启用原生 spGFN2-xTB
* - `ALPB(<solvent>)`
  - 为 `<solvent>` 启用 ALPB 溶剂化模型，例如 ALPB(Water)
:::
:::{raw} latex
\endgroup
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.3}\Y{0.5}
:::

(tab:modelchemistries.semiempirical.nativextb.keywords.methodblock)=
:::{flat-table} 原生扩展紧束缚方法的 `%method` 块输入关键词
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `WRITEXTBPARAM`
  - `true/false`
  - 将半经验参数写入 xtb.json 文件
* - `WRITEXTBPARAMDRY`
  - `true/false`
  - 将半经验参数写入 xtb.json 文件后终止运行
* - `READXTBPARAM`
  - `true/false`
  - 从 xtb.json 文件读取半经验参数
* - `XTBPARAMFILE`
  - `"filename.xtb.json"`
  - 将 xtb.json 文件的名称指定为“filename.xtb.json”
:::
:::{raw} latex
\endgroup
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.6}
:::

(tab:modelchemistries.semiempirical.nativextb.keywords.scfblock)=
:::{flat-table} 原生扩展紧束缚方法的 `%scf` 块输入关键词
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `XTBFOD`
  - `true/false`
  - 启用 FOD 输出
* - `UseXTBMixer`
  - `true/false`
  - 采用与 `xtb` 类似的特殊 SCF 设置
:::
:::{raw} latex
\endgroup
:::


