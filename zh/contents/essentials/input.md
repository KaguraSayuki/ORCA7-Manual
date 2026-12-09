(sec:essentials.input)=
```{index} 输入文件, 总体结构
```
# 输入文件

(sec:essentials.input.generalstructure)=
## 总体结构
输入文件通常是自由格式的 ASCII 文件，可包含以下内容：

- 一行或多行以 `!` 开头的[简单关键词行](sec:essentials.input.keywordlines)；
- 一个或多个以 `%` 开头、以 `end` 结束的[输入块](sec:essentials.input.blocks)，用于更细致地控制计算的特定方面；
- 体系的[坐标](sec:essentials.coordinates)、总电荷和自旋多重度，可在 `%coords` 块中指定，更常见的方式是写在两个 `*` 符号之间。

下面的简单输入文件包含上述三种要素：

```orca
!HF def2-TZVP

%scf
  Convergence Tight
end

*XYZ 0 1
C  0.0  0.0  0.0
O  0.0  0.0  1.13
*
```

文件中的注释以 `#` 开头。例如：

```orca
# This is a comment. Continues until the end of the line
```

也可用第二个 `#` 结束注释。下例中的 `TolE` 与 `TolMaxP` 均为用户可设置的变量：

```orca
TolE=1e-5;    #Energy conv.#  TolMaxP=1e-6; #Density conv.#
```

输入可以包含多个块，每个块将逻辑上相关的可调数据组织在一起。程序尽量为各变量选择合理的默认值，但同一默认设置不可能对所有体系都同样适用。默认值通常略偏保守，用户可针对实际体系调整截断阈值等设置，以加快计算，或按需获得更高精度。

:::{note}
- ORCA 的输入**不区分大小写**，可全部大写、全部小写或混用大小写。文件名是例外：在类 Unix 操作系统上，文件名区分大小写（例如 `%MOInp` 或 `*XYZFile` 所指定的文件名）。
- 一般而言，简单关键词与输入块的排列顺序并不重要；具体处理规则见 {ref}`sec:essentials.input.order`。
:::

(sec:essentials.input.blocks)=
## 输入块

输入块以 `%` 和块名开头，以 `end` 结束。例如：

```orca
%method
  Method HF
end
```

可用输入块见 {numref}`tab:essentials.input.blocks`。输入文件*不必*包含输入块，但若需精细控制程序行为，*可以*使用它们。多数作业仅用 {numref}`tab:essentials.input.keywordlines` 所述的简单关键词即可定义。块内变量赋值的一般形式如下：

```orca
VariableName Value
# or with an optional "=" sign
OtherVariableName = OtherValue
```

取值可以是数字、用引号括起的字符串（见下文），或预定义的别名（如上例中的 `HF`）；别名在程序内部会转换为相应的数值表示。

某些变量是数组，可按以下几种方式赋值：

```orca
Array[1]  Value1
Array[1]  Value1,Value2,Value3
Array     Value1,Value2
```

:::{note}
ORCA 使用 C++ 编写，因此数组下标一律从 0 开始。示例第一行将 `Value1` 赋给 `Array[1]`，即数组的*第二个*元素。第二行将 `Value1` 赋给 `Array[1]`、`Value2` 赋给 `Array[2]`、`Value3` 赋给 `Array[3]`。第三行将 `Value1` 赋给 `Array[0]`，将 `Value2` 赋给 `Array[1]`。
:::

字符串（例如文件名）必须用引号括起。例如：

```orca
%scf
  MOInp "MyFile.gbw"
end
```

类 Unix 系统的文件名区分大小写，即 `MYFILE.GBW` 与 `MyFile.gbw` 是不同文件。Windows 下的文件名不区分大小写。

某些块内关键词会开启嵌套子块，须额外用一个 `end` 关闭；还有一些关键词使用专门语法，与上述简单变量赋值不同。例如：

```orca
%scf
  Guess PModel  # variable assignment
  SOSCF         # nested sub-block
    Start 0.002 # variable assignment
  end           # closes the SOSCF sub-block
end

%mdci
  # special syntax
  MP2FragInter {1 1} {2 2}
end

%basis
  NewGTO        # nested sub-block
    # special syntax inside
    H "def2-SVP"
    S 1
    1 0.05 1.0
  end           # closes the NewGTO sub-block
end
```

最后，还有一类输入“块”仅设置一个变量，不用 `end` 结束，见 {numref}`tab:essentials.input.simpleblocks`。例如：

```orca
%MOInp "MyFile.gbw"
%MaxCore 3000
```

(sec:essentials.input.order)=
## 输入优先级与处理顺序

在较复杂的计算中，输入设置也可能相当繁复。了解程序内部的处理顺序有助于判断哪些设置会生效：

- 首先，程序将所有以 `!` 开头的简单输入行合并为一个字符串。
- 程序按预定义顺序查找所有已知关键词，与它们在输入文件中的排列顺序无关。
- 基组是例外：若指定两个不同的轨道基组（如 `! def2-SVP def2-TZVP`），后者优先。同一类型的辅助基组（如 `! def2/J SARC/J`）也遵循这一规则。
- 一些简单输入关键词会同时设置多个内部变量，因此一个关键词可能覆盖另一个关键词设定的选项。我们已尽量合理地处理这类情况（例如让更具体的关键词优先于更一般的关键词），但很难预见所有选项组合。
- 接下来，程序按输入块在文件中出现的顺序进行解析。
- 多数块内关键词仅控制一个变量，但也有例外。若重复指定某一关键词，采用后一次的取值。
- 原则上，同名块可以出现多次，每次设置不同的变量。然而，某些块每次开启时都会重置部分内部数据，或要求每个实例都包含某些必填内容（并覆盖前一实例的设置）。因此不建议重复使用同名块。

考虑下面的例子（不推荐这种写法）：

```orca
!def2-TZVP UKS

%method
  Functional BP86
  Correlation C_LYP
  SpecialGridAtoms[1]  26, 27
  SpecialGridIntAcc 8, 8, 8
  SpecialGridAtoms 28, 29
end

!PBE def2-SVP RKS
```

根据上述规则，可以看出该输入为何等价于以下写法：

```orca
!UKS BLYP def2-SVP

%method
  SpecialGridAtoms 28, 29, 27
  SpecialGridIntAcc 8, 8, 8
end
```

(sec:essentials.input.basename)=
## 更改默认文件基本名

ORCA 会生成若干输出文件和许多临时文件，后者在运行成功结束时删除。为避免文件名冲突，所有生成文件均使用相同前缀，称为*基本名（BaseName）*。默认取输入文件名去掉扩展名的部分，例如用 `MyJob.inp` 运行 ORCA 会生成 `MyJob.gbw`、`MyJob.properties.txt` 等文件。也可通过 `%Base` 显式设置基本名。在下例中，无论输入文件叫什么，所有生成文件的名称均以 `job1` 开头：

```orca
%Base "job1"
```

(sec:essentials.input.newjob)=
## 多步骤作业

:::{warning}
`$new_job` 是已弃用的功能。使用 `$new_job` 可能导致结果异常，或使后续计算表现反常。对于这类任务，请使用 ORCA 的 [Compound 功能](sec:workflowsautomation.compound)，它更安全，功能也强大得多。
:::

ORCA 支持在一个输入文件中定义多个作业。这项功能用于简化对同一分子执行的一系列相关计算，也可用于不同分子的计算。其设计用途包括：

- 对同一分子使用不同理论方法和／或基组计算某一性质；
- 使用相同设置计算一系列分子；
- 先优化几何结构，再计算更精确的单点能，必要时继续计算性质；
- 先通过粗略计算获得良好的起始轨道，供随后使用更大基组的计算使用。

例如，以下作业的第一步在 LDA 水平计算 BO 的 g 张量，第二步改用 BP86 泛函计算。

```orcainput
# -----------------------------------------------------
!PBE def2-SVP TightSCF KeepInts
# -----------------------------------------------------
%eprnmr GTensor 1 end

* Int 0 2
   B  0  0  0   0      0  0
   O  1  0  0   1.2049 0  0
*

# *************************************************
# ****** This starts the input for the next job   *
# *************************************************
$new_job
# --------------------------------------------------
!B3LYP def2-SVP SmallPrint ReadInts NoKeepInts
# --------------------------------------------------
%eprnmr GTensor 1 end

* Int 0 2
   B  0  0  0   0      0  0
   O  1  0  0   1.2049 0  0
*
```

使用 `$new_job` 时，当前作业继承前一作业的全部计算标志，用户只需输入有变更的设置。因此，若前一计算启用了某选项（如 RI 近似）而下一计算不需要，须自行将其关闭。此外，新作业默认将上一作业的轨道用作输入；若希望采用其他初猜，须显式指定以覆盖该默认设置。

(sec:essentials.input.blocklist)=
## 输入块一览

{numref}`tab:essentials.input.blocks` 列出已知输入块的名称及其可接受的同义词或别名。各块的关键词列在手册相应章节中，表内也给出了索引。不以 `end` 结束的“块”见 {numref}`tab:essentials.input.simpleblocks`。

:::{tabularcolumns} \Y{0.20}\Y{0.80}
:::
(tab:essentials.input.blocks)=
:::{flat-table} 输入块关键词。括号中为同义词。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 输入块
  - 说明（关键词参考）

* - `autoci`
  - 自动生成的单参考与多参考相关方法 ({numref}`sec:modelchemistries.autoci.keywords`)

* - `basis`
  - 基组 ({numref}`tab:essentials.basisset.keywords.block`)

* - `casresp`
  - CASSCF 静态线性响应 ({numref}`sec:spectroscopyproperties.casscfresp.keywords`)

* - `casscf`
  - CASSCF/NEVPT2 与 DMRG 计算 ({numref}`sec:modelchemistries.casscf.keywords`)

* - `chelpg`
  - CHELPG 电荷 ({numref}`sec:spectroscopyproperties.pop.chelpg.basicusage`)

* - `cim`
  - 分子内团簇计算 ({numref}`sec:modelchemistries.mdci.cim`)

* - `cis` (`tddft`)
  - CIS 与 TD-DFT 计算 ({numref}`sec:spectroscopyproperties.tddft.keywords`)

* - `compound`
  - Compound 作业 ({numref}`sec:workflowsautomation.compound`)

* - `conical`
  - 锥形交叉点优化 ({numref}`sec:structurereactivity.conicalintersections`)

* - `coords`
  - 原子坐标输入 ({numref}`sec:essentials.coordinates`)

* - `cosmors`
  - OpenCOSMO-RS 选项 ({numref}`sec:essentials.solvationmodels.opencosmors.keywords`)

* - `cpcm`
  - 类导体可极化连续介质模型 ({numref}`sec:essentials.solvationmodels.keyword-list.detailed`)

* - `docker`
  - 主客体对接算法 ({numref}`tab:structurereactivity.docker.keywords.block`)

* - `eda`
  - ({numref}`tab:spectroscopyproperties.nocv.keywords.block`)

* - `elprop`
  - 电性质 ({numref}`sec:spectroscopyproperties.elprop.keywords`)

* - `eprnmr`
  - EPR 和 NMR 性质 ({numref}`sec:spectroscopyproperties.properties.eprnmr`; g 张量： {numref}`tab:spectroscopyproperties.epr.g.keywords.block`, HFC: {numref}`tab:spectroscopyproperties.epr.hyperfine.keywords.block`, ZFS: {numref}`tab:spectroscopyproperties.epr.d.keywords.block`, Mössbauer: {numref}`tab:spectroscopyproperties.moessbauer.keywords.block`)

* - `esd`
  - 激发态动力学 ({numref}`sec:spectroscopyproperties.esd.keywordlist`)

* - `frag`
  - 自动片段划分流程 ({numref}`tab:essentials.fragmentation.keywords.block`)

* - `freq`
  - 振动频率 ({numref}`sec:structurereactivity.frequencies.keywords`)

* - `geom`
  - 几何优化 ({numref}`tab:structurereactivity.optimization.keywords.geom`; 扫描： {numref}`tab:geomscan.options`, TS: {numref}`tab:ts.options`)

* - `goat`
  - 全局优化算法 ({numref}`tab:structurereactivity.goat.keywords.block`)

* - `ice` (`iceci`,`cipsi`)
  - 迭代组态扩展 CI 计算 ({numref}`sec:modelchemistries.iceci.keywords`)

* - `irc`
  - 内禀反应坐标计算 ({numref}`tab:structurereactivity.irc.keywordlist`)

* - `lft`
  - 配体场理论工具 `orca_lft` ({numref}`sec:utilities.lft`)

* - `loc`
  - 轨道局域化 ({numref}`sec:utilities.loc`)

* - `mcrpa`
  - CASSCF 线性响应 ({numref}`sec:spectroscopyproperties.mcrpa.keywords`)

* - `md`
  - 分子动力学 ({numref}`tab:moldyn:commands.overview`)

* - `mdci`
  - 单参考相关方法 ({numref}`sec:modelchemistries.mdci.keywords`; RHF EOM-CC: {numref}`tab:spectroscopyproperties.eom.keywords.rhfmdciblock`, UHF EOM-CC: {numref}`tab:spectroscopyproperties.eom.keywords.uhfmdciblock`, STEOM-CC: {numref}`sec:spectroscopyproperties.steom.general`, MR-EOM-CC: {numref}`sec:modelchemistries.mreom.details`, LED: {numref}`sec:spectroscopyproperties.led.features`, ADLD/ADEX: {numref}`sec:spectroscopyproperties.led.ad.keywords`, HFLD: {numref}`tab:spectroscopyproperties.hfld.keywords.block`)

* - `mecp`
  - 最低能量交叉点优化 ({numref}`sec:structurereactivity.mecp.keywords`)

* - `method`
  - 计算方法选择及各项设置
    - 计算类型与方法类别： {numref}`tab:essentials.basics.keywords.block`
    - RI/COSX: {numref}`tab:essentials.ri.keywords.block`
    - 格点： {numref}`sec:essentials.numericalintegration.keywords`
    - CP-SCF: {numref}`sec:essentials.cpscf.keywords`
    - 冻结芯： {numref}`sec:essentials.frozencore`
    - 布居分析： {numref}`tab:spectroscopyproperties.pop.keywords.block.method`
    - DFT: {numref}`tab:modelchemistries.dft.gga.customizexc.keywords.block`
    - DFT/杂化： {numref}`tab:modelchemistries.dft.globalhybrids.customization.keywords.block`
    - DFT/长程分离： {numref}`tab:modelchemistries.dft.rangeseparatedhybrids.customization.keywords.block`
    - DFT/双杂化： {numref}`tab:modelchemistries.dft.doublehybriddft.customization.keywords.block.method`
    - DFT/LibXC: {numref}`sec:modelchemistries.dft.libxc`
    - DFT/色散： {numref}`tab:modelchemistries.dispersioncorrections.dftd.keywords.block`
    - DFT/NLC: {numref}`tab:modelchemistries.dispersioncorrections.nl.keywords.block`
    - gCP: {numref}`tab:essentials.counterpoise.gcp.keywords.block`
    - NDO: {numref}`tab:modelchemistries.semiempirical.ndo.keywords.block`
    - 原生 xTB： {numref}`tab:modelchemistries.semiempirical.nativextb.keywords.methodblock`
    - FMM: {numref}`sec:multiscalesimulations.fmm.reco`

* - `mm`
  - 分子力学力场 ({numref}`sec:modelchemistries.mm-keywords`)

* - `moist`
  - MOIST 隐式溶剂化与压力模型 ({numref}`sec:essentials.solvationmodels.moist.keywords.block`)

* - `mp2`
  - MP2 计算 ({numref}`sec:modelchemistries.mp2.standard`; DLPNO: {numref}`sec:modelchemistries.mp2.dlpno`, DLPNO/梯度： {numref}`sec:modelchemistries.mp2.dlpnograd`, DLPNO/响应： {numref}`sec:modelchemistries.mp2.dlpnoresp`, DLPNO/多层级： {numref}`sec:modelchemistries.mp2.multilevel`, OO-RI-MP2: {numref}`sec:modelchemistries.mp2.optmethod.usage`, 正则化： {numref}`sec:modelchemistries.mp2.regularized`, CSF-ROPT2: {numref}`tab:modelchemistries.ropt2.keywords.block`)

* - `mrcc`
  - 多参考 CC 计算 ({numref}`sec:modelchemistries.mrcc`)

* - `mrci`
  - 多参考 CI 计算 ({numref}`sec:modelchemistries.mrci.keywords`)

* - `mtr`
  - 简正模式轨迹或扫描 ({numref}`sec:spectroscopyproperties.tddft.scan.normalSurfaceScan`)

* - `nbo`
  - NBO 分析 ({numref}`sec:spectroscopyproperties.nbo`)

* - `ndoparas`
  - 基于 NDO 的半经验方法参数 ({numref}`tab:modelchemistries.semiempirical.ndo.paras`)

* - `neb`
  - NEB 计算 ({numref}`sec:structurereactivity.neb.keywords`)

* - `numgrad`
  - 数值梯度 ({numref}`sec:essentials.numericalgradients.numgrads`)

* - `output`
  - 输出控制 ({numref}`tab:essentials.output.printoptions.options`)

* - `pal`
  - 并行作业 ({numref}`sec:essentials.parallel`)

* - `paras`
  - 几何参数输入，等价于 `%coords` 中的 `paras` 或 `pardef` ({numref}`sec:essentials.coordinates.parascan`)

* - `plots`
  - 生成图形 ({numref}`sec:utilities.plots`)

* - `qmmm`
  - 多尺度（QM/MM）计算 ({numref}`sec:multiscalesimulations.qmmm.orca`)

* - `rel`
  - 相对论选项 ({numref}`tab:essentials.relativistic.keywords.block`; SOC: {numref}`sec:spectroscopyproperties.soc`)

* - `rocis`
  - 限制性开壳层 CIS ({numref}`sec:spectroscopyproperties.rocis.keywords`)

* - `rr`
  - 使用 `orca_asa` 计算共振拉曼光谱及吸收／荧光谱带形状 ({numref}`sec:spectroscopyproperties.asa.fitvalues`)

* - `scf`
  - SCF 过程设置 ({numref}`sec:essentials.scf`; TRAH-SCF: {numref}`sec:essentials.scf.leanscf.trah.keywords`, AVAS: {numref}`sec:modelchemistries.casscf.avas`, ROHF: {numref}`sec:modelchemistries.hftype.rohf`, 原生 xTB： {numref}`tab:modelchemistries.semiempirical.nativextb.keywords.scfblock`, $\Delta$SCF: {numref}`tab:spectroscopyproperties.deltascf.options.scfblock`, 初猜： {numref}`sec:essentials.initialguess`, 旋转 MO： {numref}`sec:essentials.initialguess.changes`)

* - `shark`
  - SHARK 积分程序包 ({numref}`sec:essentials.shark.keywords`)

* - `solvator`
  - 显式溶剂化算法 ({numref}`tab:structurereactivity.solvator.keywords.block`)

* - `symmetry` (`sym`)
  - 空间对称性识别 ({numref}`tab:essentials.symmetry.input_block_options.symmetry_block`)

* - `vpt2`
  - 振动微扰理论 ({numref}`sec:spectroscopyproperties.vpt2`)

* - `xtb`
  - `xtb` 程序接口选项 ({numref}`tab:modelchemistries.semiempirical.xtb.keywords.block`)

:::

:::{tabularcolumns} \Y{0.20}\Y{0.20}\Y{0.60}
:::
(tab:essentials.input.simpleblocks)=
:::{flat-table} 以 `%` 开头且无需用 `end` 结束的输入关键词。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词
  - 取值
  - 说明（参考章节）

* - `Base`
  - `"<BaseName>"`
  - 作业生成文件的基本名 ({numref}`sec:essentials.input.basename`)

* - `CCLib`
  - `"<FileName>"`
  - 含 ICE-CI 单粒子耦合系数的文件 ({numref}`sec:modelchemistries.iceci.cclib`)

* - `ID`
  - `"<string>"`
  - **已弃用。** 用于汇总计算能量的作业标识符 ({numref}`sec:essentials.counterpoise.bbcp`)

* - `LJCoefficients`
  - `"<FileName>"`
  - 含 PHVA 所需 Lennard--Jones 系数的文件 ({numref}`sec:structurereactivity.geomopt.partialhess`)

* - `MaxCore`
  - `4096`
  - 允许使用的最大堆内存，以 MB 计，默认为 4096 MB ({numref}`sec:essentials.memory`)

* - `MOInp`
  - `"<FileName>"`
  - 用于 `MORead` 初猜的 GBW 文件，从中读取初猜 MO ({numref}`sec:essentials.initialguess.restart`)

* - `PointCharges`
  - `"<FileName>"`
  - 用于读取外部点电荷的文件 ({numref}`sec:essentials.coordinates.pointcharges`)

:::

(sec:essentials.input.keywordlines)=
## 简单关键词行

可在一行中给出多个关键词，为通常分属不同输入块的变量赋值。这种“简单输入”采用面向行的语法：关键词行以 `!` 开头，其后可跟任意多个以空格分隔的关键词。输入文件中可以包含任意多行关键词，通常将它们写在文件开头，但并非必须如此。另见 {ref}`sec:essentials.input.order`。

```orca
! Keyword1 Keyword2
! Keyword3
```

多数简单输入关键词在本手册相应章节中有说明。{numref}`tab:essentials.input.keywordlines` 按主题列出对应章节。由于简单关键词通常与一个或多个输入块中的变量相关，也可参阅相应输入块的说明，见 {numref}`tab:essentials.input.blocks`。

:::{tabularcolumns} \Y{0.45}\Y{0.40}\Y{0.15}
:::
(tab:essentials.input.keywordlines)=
:::{flat-table} 简单输入关键词的文档索引，同时列出相关输入块。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词分组
  - 参考章节
  - 输入块

* - 计算类型与方法类别
  - {numref}`tab:essentials.basics.keywords.simple`
  - `method`

* - 基组
  - {numref}`tab:essentials.basisset.keywords.simple`
  - `basis`

* - DFT 泛函
  - - LDA: {numref}`tab:modelchemistries.dft.local`
    - GGA: {numref}`tab:modelchemistries.dft.gga`
    - 全局杂化： {numref}`tab:modelchemistries.dft.hybriddft.globalhybrids`
    - 长程分离杂化： {numref}`tab:modelchemistries.dft.rangeseparatedhybrids`
    - 全局双杂化： {numref}`tab:modelchemistries.dft.doublehybriddft.globaldoublehybrids`
    - 长程分离双杂化： {numref}`tab:modelchemistries.dft.doublehybriddft.rangeseparateddoublehybrids`
    - LibXC: {numref}`tab:modelchemistries.dft.libxc.simpleinput`
    - 非局域相关： {numref}`tab:modelchemistries.dispersioncorrections.nl.keywords.simple`
  - `method`

* - 色散校正
  - {numref}`tab:modelchemistries.dispersioncorrections.dftd.keywords.simple`
  - `method`

* - 组合（3c）方法
  - {numref}`tab:modelchemistries.3cmethods.keywords.simple`
  - 

* - 基于 NDO 的半经验方法
  - {numref}`tab:modelchemistries.semiempirical.ndo.keywords.simple`
  - `method`

* - 基于原生 xTB 的方法
  - {numref}`tab:modelchemistries.semiempirical.nativextb.keywords.simple`
  - `method`

* - 二阶 Møller--Plesset 微扰理论
  - {numref}`tab:modelchemistries.mp2.keywords.simple`
  - `mp2`

* - 通过 MDCI 实现的单参考相关方法
  - {numref}`tab:modelchemistries.mdci.keywords.simple`
  - `mdci`

* - 使用自动代码生成的相关方法（AUTOCI）
  - {numref}`sec:modelchemistries.autoci.available`
  - `autoci`

* - CASSCF
  - {numref}`tab:modelchemistries.casscf.keywords.simple`
  - `casscf`

* - 通过 MRCI 实现的多参考相关方法
  - {numref}`tab:modelchemistries.mrci.keywords.simple`
  - `mrci`

* - 采用相关波函数方法计算激发态
  - - EOM-CC: {numref}`tab:spectroscopyproperties.eom.keywords.simple`
    - STEOM-CC: {numref}`sec:spectroscopyproperties.steom`
    - 其他： {numref}`sec:spectroscopyproperties.excitedstates`
  - `mdci`

* - 初猜
  - {numref}`tab:essentials.initialguess.keywords.simple`
  - `scf`

* - SCF 过程
  - {numref}`sec:essentials.scf.keywords`
  - `scf`

* - 积分近似（RI/COSX）
  - {numref}`tab:essentials.ri.keywords.simple`
  - `method`

* - 相对论方法
  - {numref}`tab:essentials.relativistic.keywords.simple`
  - `rel`

* - 隐式溶剂化（CPCM）
  - {numref}`table:list-solvents`
  - `cpcm`

* - 隐式溶剂化与压力模型（MOIST）
  - {numref}`sec:essentials.solvationmodels.moist.keywords.simple`
  - `moist`

* - 自旋–轨道耦合算符
  - {numref}`tab:spectroscopyproperties.soc.keywords.simple`
  - `rel`

* - 数值积分格点
  - {numref}`tab:essentials.numericalintegration.keywords.block`
  - `method`

* - 积分存储与处理
  - {numref}`tab:essentials.integralhandling.keywords.simple`
  - `scf`

* - 布居分析
  - {numref}`tab:spectroscopyproperties.pop.keywords.simple`
  - `output`

* - 输出控制
  - {numref}`tab:essentials.output.simplekeywords.keywords`
  - `output`

* - 弹性带法
  - {numref}`sec:structurereactivity.neb.keywords`
  - `neb`

:::
