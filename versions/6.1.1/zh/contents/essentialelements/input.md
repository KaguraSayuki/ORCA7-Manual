(sec:essentialelements.input)=
# 输入文件的基本结构

输入文件通常是自由格式的 ASCII 文件，可包含以下内容：
- 一个或多个以“`!`”字符开头的[“简单”关键词行](sec:essentialelements.input.keywordlines)， 
- 一个或多个以“`%`”开头、以“`end`”结尾的[输入块](sec:essentialelements.input.blocks)，用于更精细地控制计算的特定环节， 
- 体系的[坐标定义](sec:essentialelements.coordinates)、总电荷和自旋多重度，可在 `%coords` 块中指定，更常见的写法是将其置于两个“`*`”符号之间。 
  
下面的简单输入文件包含上述三种要素：

```orca
! HF def2-TZVP

%scf
   convergence tight
end

* xyz 0 1
C  0.0  0.0  0.0
O  0.0  0.0  1.13
*
```

文件中的注释以“\#”开头。例如：

```orca
# This is a comment. Continues until the end of the line
```

注释也可以用第二个“\#”结束。下例中的 `TolE` 和 `TolMaxP` 是两个可由用户指定的变量：

```orca
TolE=1e-5;    #Energy conv.#  TolMaxP=1e-6; #Density conv.#
```

输入可以包含多个块，每个块将逻辑上相关的可调数据组织在一起。程序尽量为各变量选择合理的默认值，但同一默认设置不可能对所有体系都同样适用。默认值通常略偏保守，用户可针对实际体系调整截断阈值等设置，以加快计算，或按需获得更高精度。

:::{note}
- ORCA 输入**不**区分大小写，可使用全大写、全小写或任意大小写组合。文件名（例如 `%MOInp` 或 `*XYZName` 所用的文件名）是例外，在类 Unix 操作系统中区分大小写。
- 通常，简单关键词和输入块的顺序并不重要，具体细节见 {ref}`sec:essentialelements.input.order`。
:::

(sec:essentialelements.input.blocks)=
## 输入块

输入块以“`%`”开头，后接块名，以“`end`”结束。例如：

```orca
%method  
  method HF
END
```

可用的输入块见 {numref}`sec:essentialelements.input.blocklist`。输入文件中*不必*包含任何输入块，但如果需要精细控制程序行为，*可以*使用输入块。否则，大多数作业都可用 {numref}`sec:essentialelements.input.keywordlines` 所述的简单关键词定义。块内变量赋值的一般格式如下：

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
Array  Value1,Value2
```

:::{note}
ORCA 中的数组下标始终从 0 开始（因为 ORCA 是用 C++ 编写的）。示例的第一行将值“`Value1`”赋给 `Array[1]`，即该数组的*第二个*元素。第二行将 `Value1` 赋给 `Array[1]`，将 `Value2` 赋给 `Array[2]`，将 `Value3` 赋给 `Array[3]`。第三行将 `Value1` 赋给 `Array[0]`，将 `Value2` 赋给 `Array[1]`。 
:::

字符串（例如文件名）必须用引号括起。例如：

```orca
%scf
  MOInp  "Myfile.gbw"
end
```

注意，类 Unix 系统的文件名区分大小写（即 `MYFILE.GBW` 和 `MyFile.gbw` 是不同的文件）。Windows 下的文件名不区分大小写。

有些输入块关键词会开启嵌套子块，必须另用一个 `end` 结束该子块。另一些关键词则有专门的语法，与上述简单变量赋值不同。例如：

```orca
%scf
  Guess PModel  # variable assignment
  SOSCF  # nested sub-block
    start 0.002  # variable assignment
  end  # closes the SOSCF sub-block
end
%mdci
  # special syntax
  MP2FragInter {1 1} {2 2}  
end
%basis
  NewGTO  # nested sub-block
    # special syntax inside
    H "def2-SVP"
    S 1
    1 0.05 1.0
  end  # closes the NewGTO sub-block
end
```

还有一些输入“块”只设置一个变量，不以“`end`”结束，列表见 {numref}`tab:essentialelements.input.simpleblocks`。例如：

```orca
%MOInp "MyFile.gbw"
%maxcore 3000
```

(sec:essentialelements.input.order)=
## 输入优先级与处理顺序

在较复杂的计算中，输入设置也可能相当繁复。了解程序内部的处理顺序有助于判断哪些设置会生效：

- 首先，程序将所有简单输入行（以“`!`”开头）合并为一个字符串。
- 程序按预定义顺序查找所有已知关键词，与它们在输入文件中的排列顺序无关。
- 基组是个例外。如果指定两个不同的轨道基组（如 `!` `def2-SVP` `def2-TZVP`），则后者优先。同类型的辅助基组也遵循这一规则（如 `!` `def2/J` `SARC/J`）。
- 有些简单输入关键词会设置多个内部变量，因此一个关键词可能覆盖另一个关键词设置的选项。我们已尽量合理处理大多数此类情况（例如，较“具体”的关键词应优先于较“一般”的关键词），但很难预见所有选项组合。
- 接下来，程序按输入块在文件中出现的顺序进行解析。
- 多数块内关键词仅控制一个变量，但也有例外。若重复指定某一关键词，采用后一次的取值。
- 原则上，同名块可以出现多次，每次设置不同的变量。然而，某些块每次开启时都会重置部分内部数据，或要求每个实例都包含某些必填内容（并覆盖前一实例的设置）。因此不建议重复使用同名块。

考虑下面的例子（不推荐这种写法）：

```orca
! def2-TZVP UKS
%method
  functional BP86
  correlation C_LYP
  SpecialGridAtoms[1]  26, 27
  SpecialGridIntacc 8,  8,  8
  SpecialGridAtoms 28, 29
end
! PBE def2-SVP RKS
```

根据上述规则，可以看出该输入为何等价于以下写法：

```orca
! UKS BLYP def2-SVP
%method
  SpecialGridAtoms 28, 29, 27
  SpecialGridIntacc 8,  8,  8
end
```

(sec:essentialelements.input.globalmemuse)=
## 全局内存设置
某些 ORCA 模块需要大型临时数组，尤其是使用基于波函数的方法进行电子相关计算的模块。每个模块都有独立的变量控制这些主要临时数组的大小。由于这些模块不会同时运行，ORCA 提供了全局变量 `MaxCore`，可统一设置各模块可用的临时内存。例如：

```orca
%MaxCore 2000
```

将这些临时数组的内存上限设为 2000 MB。**此上限按每个处理器核心计算**。程序的实际内存用量可能更高，因为此值仅涵盖主要工作区。因此，建议设置时将各核合计用量控制在物理内存的 75–80% 以内。如果分配的内存低于所需容量，某些内存需求较大的操作会耗时更长，而另一些操作在 `MaxCore` 不足时会直接中止。默认值为 4 GB，对大多数常规 DFT 计算已绰绰有余。对于耦合簇等计算，建议至少使用 8 GB。

(sec:essentialelements.input.basename)=
## 更改默认文件基本名

ORCA 会生成若干输出文件，以及许多在运行成功结束时删除的临时文件。为避免文件名冲突，所有生成的文件都使用相同的前缀，即*基本名（BaseName）*。通常，基本名取自去掉扩展名后的输入文件名。例如，以 `MyJob.inp` 为输入运行 ORCA 会生成 `MyJob.gbw`、`MyJob.properties.txt` 等文件。也可通过 `%base` 变量显式设置 BaseName。在下例中，无论输入文件名是什么，所有生成的文件名都以 `job1` 开头：
```orca
%base "job1"
```

(sec:essentialelements.input.newjob)=
## 多步骤作业

:::{warning}
`$new_job` 功能已弃用。使用 `$new_job` 可能导致后续计算结果不稳定、行为异常。处理此类任务时，请使用 ORCA 的 [Compound 复合作业](sec:workflowsautomatization.compound)功能，它更安全，功能也强大得多。
:::

ORCA 支持在一个输入文件中定义多个作业。这项功能用于简化对同一分子执行的一系列相关计算，也可用于不同分子的计算。其设计用途包括：

-   对同一分子使用不同的理论方法和/或基组计算某项分子性质。

-   使用相同设置对一系列分子进行计算。

-   先进行几何优化，再进行更精确的单点计算，必要时还可计算分子性质。

-   通过粗略计算获得较好的起始轨道，供后续采用较大基组的计算使用。

例如，以下作业先在 LDA 水平上计算 BO 的 g 张量，再使用 BP86 泛函计算该张量。

```{literalinclude} ../../orca_working_input/C03S04_018.inp
:language: orca
```

使用 `$new_job` 功能时，当前作业会继承上一作业的所有计算标志，用户只需输入有变化的设置。因此，如果在一次计算中启用了下一次计算不需要的标志（如启用 RI 近似），就必须自行关闭。此外，新作业默认使用上一作业的轨道作为输入。如需更改这一默认行为，必须显式指定所需的初猜。

(sec:essentialelements.input.blocklist)=
## 输入块一览

{numref}`tab:essentialelements.input.blocks` 列出了程序可识别的输入块名称及其可用的同义名称或别名。各块定义的关键词列在手册的相应章节中，表中也给出了相应的参照位置。不以 `end` 结束的“块”见 {numref}`tab:essentialelements.input.simpleblocks`。

(tab:essentialelements.input.blocks)=
:::{flat-table} 输入块关键词。括号中为同义词。
:header-rows: 1
:class: longtable
* - 输入块
  - 说明（关键词参考）
* - `autoci`
  - 自动生成的单参考与多参考相关方法 ({numref}`sec:modelchemistries.autoci.keywords`)
* - `basis`
  - 基组（{numref}`tab:essentialelements.basisset.keywords.block`）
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
  - 复合作业（{numref}`sec:workflowsautomatization.compound`）
* - `conical`
  - 锥形交叉点优化 ({numref}`sec:structurereactivity.conicalintersections`)
* - `coords`
  - 原子坐标输入（{numref}`sec:essentialelements.coordinates`）
* - `cosmors`
  - OpenCOSMO-RS 选项（{numref}`sec:essentialelements.solvationmodels.opencosmors.keywords`）
* - `cpcm`
  - 类导体可极化连续介质模型（{numref}`sec:essentialelements.solvationmodels.keyword-list.detailed`）
* - `docker`
  - 主客体对接算法 ({numref}`tab:structurereactivity.docker.keywords.block`)
* - `eda`
  - ({numref}`tab:NOCV_keywords`)
* - `elprop`
  - 电学性质（{numref}`sec:spectroscopyproperties.properties.elprop.keywords`）
* - `eprnmr`
  - EPR 和 NMR 性质（{numref}`sec:spectroscopyproperties.properties.eprnmr`；g 张量：{numref}`tab:spectroscopyproperties.epr.g.keywords.block`，HFC：{numref}`tab:spectroscopyproperties.epr.hyperfine.keywords.block`，ZFS：{numref}`tab:spectroscopyproperties.epr.D.keywords.block`，穆斯堡尔谱：{numref}`tab:spectroscopyproperties.moessbauer.keywords.block`）
* - `esd`
  - 激发态动力学（{numref}`sec:spectroscopyproperties.esd.keywordlist`）
* - `frag`
  - 自动分片流程（{numref}`tab:essentialelements.keywordlist`）
* - `freq`
  - 振动频率 ({numref}`sec:structurereactivity.frequencies.keywords`)
* - `geom`
  - 几何优化 ({numref}`tab:structurereactivity.optimization.keywords.geom`; 扫描： {numref}`tab:geomscan.options`, TS: {numref}`tab:ts.options`)
* - `goat`
  - 全局优化算法 ({numref}`tab:structurereactivity.goat.keywords.block`)
* - `ice` (`iceci`,`cipsi`)
  - 迭代组态扩展 CI 计算 ({numref}`sec:modelchemistries.iceci.keywords`)
* - `irc`
  - 内禀反应坐标计算（{numref}`sec:structurereactivity.irc.keywords`）
* - `lft`
  - 配体场理论工具 `orca_lft` ({numref}`sec:utilities.lft`)
* - `loc`
  - 轨道局域化 ({numref}`sec:utilities.loc`)
* - `mcrpa`
  - CASSCF 线性响应 ({numref}`sec:spectroscopyproperties.mcrpa.keywords`)
* - `md`
  - 分子动力学 ({numref}`tab:moldyn:commands.overview`)
* - `mdci`
  - 单参考电子相关方法（{numref}`sec:modelchemistries.mdci.keywords`；RHF EOM-CC：{numref}`tab:spectroscopyproperties.eom.options.rhfmdciblock`，UHF EOM-CC：{numref}`tab:spectroscopyproperties.eom.options.uhfmdciblock`，STEOM-CC：{numref}`sec:spectroscopyproperties.steom.general`，MR-EOM-CC：{numref}`sec:modelchemistries.mreom.details`，LED：{numref}`sec:spectroscopyproperties.led.features`，ADLD/ADEX：{numref}`sec:spectroscopyproperties.led.ad.keywords`，HFLD：{numref}`tab:spectroscopyproperties.hfld.keywords.block`）
* - `mecp`
  - 最低能量交叉点优化（{numref}`sec:structurereactivity.mecp.keywords`）
* - `method`
  - 计算方法选择及各项设置
    - 作业类型与方法类别：{numref}`tab:essentialelements.basics.keywords.block`
    - RI/COSX: {numref}`tab:essentialelements.ri.keywords.block`
    - 积分网格：{numref}`sec:essentialelements.numericalintegration.SCFkeys`
    - CP-SCF: {numref}`sec:essentialelements.cpscf`
    - 冻结芯近似：{numref}`sec:essentialelements.frozencore`
    - 布居分析： {numref}`tab:spectroscopyproperties.pop.keywords.block.method`
    - DFT: {numref}`tab:modelchemistries.dft.gga.customizexc.keywords.block`
    - DFT/杂化： {numref}`tab:modelchemistries.dft.globalhybrids.customization.keywords.block`
    - DFT/长程分离： {numref}`tab:modelchemistries.dft.rangeseparatedhybrids.customization.keywords.block`
    - DFT/双杂化： {numref}`tab:modelchemistries.dft.doublehybriddft.customization.keywords.block.method`
    - DFT/LibXC：{numref}`sec:modelchemistries.dft.libxc`
    - DFT/色散： {numref}`tab:modelchemistries.dispersioncorrections.dftd.keywords.block`
    - DFT/NLC: {numref}`tab:modelchemistries.dispersioncorrections.nl.keywords.block`
    - gCP：{numref}`tab:essentialelements.counterpoise.gcp.keywords.block`
    - NDO: {numref}`tab:modelchemistries.semiempirical.ndo.keywords.block`
    - 原生 xTB： {numref}`tab:modelchemistries.semiempirical.nativextb.keywords.methodblock`
    - FMM: {numref}`sec:multiscalesimulations.fmm.reco`
* - `mm`
  - 分子力学力场（{numref}`sec:modelchemistries.mm-keywords`）
* - `mp2`
  - MP2 计算（{numref}`sec:modelchemistries.mp2.standard`；DLPNO：{numref}`sec:modelchemistries.mp2.dlpno`，DLPNO/梯度：{numref}`sec:modelchemistries.mp2.dlpnograd`，DLPNO/响应：{numref}`sec:modelchemistries.mp2.dlpnoresp`，DLPNO/多层级：{numref}`sec:modelchemistries.mp2.multilevel`，OO-RI-MP2：{numref}`sec:modelchemistries.mp2.optmethod.usage`，正则化 MP2：{numref}`sec:modelchemistries.mp2.regularized`）
* - `mrcc`
  - 多参考 CC 计算 ({numref}`sec:modelchemistries.mrcc`)
* - `mrci`
  - 多参考 CI 计算 ({numref}`sec:modelchemistries.mrci.keywords`)
* - `mtr`
  - 简正模式轨迹/扫描（{numref}`sec:spectroscopyproperties.tddft.scan.normalSurfaceScan`）
* - `nbo`
  - NBO 分析 ({numref}`sec:spectroscopyproperties.nbo`)
* - `ndoparas`
  - 基于 NDO 的半经验方法的参数（{numref}`tab:modelchemistries.semiempirical.ndo.paras`）
* - `neb`
  - NEB 计算 ({numref}`sec:structurereactivity.neb.keywords`)
* - `numgrad`
  - 数值梯度（{numref}`sec:essentialelements.numericalgradients`）
* - `output`
  - 输出控制（{numref}`tab:essentialelements.output.printoptions.options`）
* - `pal`
  - 并行作业（{numref}`sec:essentialelements.parallel`）
* - `paras`
  - 几何参数输入，等同于 `%coords` 中的 `paras` 或 `pardef`（{numref}`sec:essentialelements.coordinates.parascan`）
* - `plots`
  - 生成图形 ({numref}`sec:utilities.plots`)
* - `qmmm`
  - 多尺度（QM/MM）计算 ({numref}`sec:multiscalesimulations.qmmm.orca`)
* - `rel`
  - 相对论选项（{numref}`tab:essentialelements.relativistic.keywords.block`；SOC：{numref}`sec:spectroscopyproperties.soc`）
* - `rocis`
  - 限制性开壳层 CIS ({numref}`sec:spectroscopyproperties.rocis.keywords`)
* - `rr`
  - 使用 `orca_asa` 计算共振拉曼光谱及吸收／荧光谱带形状 ({numref}`sec:spectroscopyproperties.asa.fitvalues`)
* - `scf`
  - SCF 过程设置（{numref}`sec:essentialelements.scfconvergence`；TRAH-SCF：{numref}`sec:essentialelements.scfconvergence.trahscf.keywords`，AVAS：{numref}`sec:modelchemistries.casscf.avas`，ROHF：{numref}`sec:modelchemistries.hftype.rohf`，原生 xTB：{numref}`tab:modelchemistries.semiempirical.nativextb.keywords.scfblock`，$\Delta$SCF：{numref}`tab:spectroscopyproperties.deltascf.options.scfblock`，初始猜测：{numref}`sec:essentialelements.initialguess`，分子轨道旋转：{numref}`sec:essentialelements.initialguess.changes`）
* - `shark`
  - SHARK 积分程序包（{numref}`sec:essentialelements.shark.keywords`）
* - `solvator`
  - 显式溶剂化算法 ({numref}`tab:structurereactivity.solvator.keywords.block`)
* - `symmetry` (`sym`)
  - 空间对称性识别（{numref}`table:symmetry_block_options`）
* - `vpt2`
  - 振动微扰理论 ({numref}`sec:spectroscopyproperties.vpt2`)
* - `xtb`
  - `xtb` 程序接口选项 ({numref}`tab:modelchemistries.semiempirical.xtb.keywords.block`)
:::

(tab:essentialelements.input.simpleblocks)=
:::{flat-table} 以 `%` 开头且无需用 `end` 结束的输入关键词。
:header-rows: 1
:class: longtable
* - 关键词
  - 取值
  - 说明（参考章节）
* - `base`
  - `"<BaseName>"`
  - 作业所生成文件的基本名（{numref}`sec:essentialelements.input.basename`）
* - `cclib`
  - `"<FileName>"`
  - 含 ICE-CI 单粒子耦合系数的文件 ({numref}`sec:modelchemistries.iceci.cclib`)
* - `id`
  - `"<string>"`
  - **已弃用！** 作业标识符，用于汇总计算所得的能量（{numref}`sec:essentialelements.counterpoise.bbcp`）
* - `ljcoefficients`
  - `"<FileName>"`
  - 含 PHVA 所需 Lennard--Jones 系数的文件 ({numref}`sec:structurereactivity.geomopt.partialhess`)
* - `maxcore`
  - `4096`
  - 可用堆内存上限，以 MB 为单位，默认值为 4 GB（{numref}`sec:essentialelements.input.globalmemuse`）
* - `moinp`
  - `"<FileName>"`
  - 提供初猜分子轨道的 GBW 文件，供 `MORead` 初猜使用（{numref}`sec:essentialelements.initialguess.restart`）
* - `pointcharges`
  - `"<FileName>"`
  - 用于读入外部点电荷的文件（{numref}`sec:essentialelements.coordinates.pointcharges`）
:::

(sec:essentialelements.input.keywordlines)=
## 简单关键词行

可以在同一行用关键词为通常分属不同输入块的变量赋值。这种“简单输入”以行为单位。关键词行以“`!`”开头，可包含任意多个以空格分隔的关键词。输入文件可包含任意多个关键词行，这些行通常放在文件开头，但位置不限。另见 {ref}`sec:essentialelements.input.order`。

```orca
! Keyword1 Keyword2
! Keyword3
```

大多数简单输入关键词在手册的相应章节中均有说明。{numref}`tab:essentialelements.input.keywordlines` 按主题列出了这些章节的引用。简单输入关键词通常与一个或多个输入块中的变量有关，因此也可查阅相应输入块的说明，见 {numref}`tab:essentialelements.input.blocks`。

(tab:essentialelements.input.keywordlines)=
:::{flat-table} 简单输入关键词的文档索引，同时列出相关输入块。
:header-rows: 1
:class: longtable
* - 关键词分组
  - 参考章节
  - 输入块
* - 计算类型与方法类别
  - {numref}`tab:essentialelements.basics.keywords.simple`
  - `method`
* - 基组
  - {numref}`tab:essentialelements.basisset.keywords.simple`
  - `basis`
* - DFT 泛函
  - - LDA: {numref}`tab:modelchemistries.dft.local`
    - GGA: {numref}`tab:modelchemistries.dft.gga`
    - 全局杂化泛函：{numref}`tab:modelchemistries.dft.hybriddft.globlhybrids`
    - 长程分离杂化： {numref}`tab:modelchemistries.dft.rangeseparatedhybrids`
    - 全局双杂化： {numref}`tab:modelchemistries.dft.doublehybriddft.globaldoublehybrids`
    - 长短程分离双杂化泛函：{numref}`tab:modelchemistries.dft.doublehybriddft.rangeseparateddoublehybrids`
    - LibXC：{numref}`tab:modelchemistries.dft.libxc.simpleinput`
    - 非局域相关： {numref}`tab:modelchemistries.dispersioncorrections.nl.keywords.simple`
  - `method`
* - 色散校正
  - {numref}`tab:modelchemistries.dispersioncorrections.dftd.keywords.simple`
  - `method`
* - 组合（3c）方法
  - {numref}`tab:modelchemistries.3cmethods.keywords.simple`
  - 
* - 基于 NDO 的半经验方法
  - {numref}`tab:modelchemistries.semiempirical.nativextb.keywords.simple`
  - `method`
* - 基于原生 xTB 的方法  
  - {numref}`tab:modelchemistries.semiempirical.ndo.keywords.simple`
  - `method`
* - 二阶 Møller–Plesset 微扰理论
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
  - - EOM-CC: {numref}`tab:spectroscopyproperties.eom.options.simple`
    - STEOM-CC: {numref}`sec:spectroscopyproperties.steom`
    - 其他： {numref}`sec:spectroscopyproperties.excitedstates`
  - `mdci`
* - 初猜
  - {numref}`tab:essentialelements.initialguess.keywords.simple`
  - `scf`
* - SCF 过程
  - {numref}`tab:essentialelements.scf.keywords.simple`
  - `scf`
* - 积分近似（RI/COSX）
  - {numref}`tab:essentialelements.ri.keywords.simple`
  - `method`
* - 相对论方法
  - {numref}`tab:essentialelements.relativistic.keywords.simple`
  - `rel`
* - 隐式溶剂化（CPCM）
  - {numref}`table:list-solvents`
  - `cpcm`
* - 自旋–轨道耦合算符
  - {numref}`tab:spectroscopyproperties.soc.keywords.simple`
  - `rel`
* - 数值积分格点
  - {numref}`tab:defgrids`
  - `method`
* - 积分存储与处理
  - {numref}`tab:essentialelements.integralhandling.keywords.simple`
  - `scf`
* - 布居分析
  - {numref}`tab:spectroscopyproperties.pop.keywords.simple`
  - `output`
* - 输出控制
  - {numref}`tab:essentialelements.output.simplekeywords.keywords`
  - `output`
* - 弹性带法
  - {numref}`sec:structurereactivity.neb.keywords`
  - `neb`
:::
    
