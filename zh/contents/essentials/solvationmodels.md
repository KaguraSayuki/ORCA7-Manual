```{index} 隐式溶剂化
```

(sec:essentials.solvationmodels)=
# 隐式溶剂化

ORCA 提供四种隐式溶剂化计算引擎：

- **ORCA 原生实现**包括类导体极化连续介质模型（CPCM）{cite}`barone1998,garcia_neese_gcs`、SMD 模型 {cite}`marenich2009` 和 DRACO 半径 {cite}`wittmann2025draco`。详见 {ref}`sec:essentials.solvationmodels.native`。

- **openCOSMO-RS** {cite}`gerlachcosmors2022,Muellercosmors2025` 是 COSMO-RS {cite}`cosmors_1995,cosmors_1998` 的开源实现。与连续介质模型不同，COSMO-RS 用统计热力学描述液相，仅给出溶剂化自由能。ORCA 先用原生 CPCM 分别计算溶质和溶剂在导体环境中的表面电荷，再由随 ORCA 分发的 `openCOSMORS` 程序根据这些电荷计算溶剂化自由能。详见 {ref}`sec:essentials.solvationmodels.opencosmors`。

- **xTB 溶剂化模型**包括 ALPB {cite}`grimme2021alpb`、ddCOSMO {cite}`ddcosmo2013` 和 CPCM-X {cite}`cpcmx2023`，仅适用于 xTB 方法。这些模型可由外部程序 `xtb` 计算；ORCA 的原生 xTB 实现也包含 ALPB。详见 {ref}`sec:modelchemistries.semiempirical.xtb.solvation`。

- **MOIST**（Modular and Open-source Implicit Solvation Toolkit）{cite}`wittmann2026moist` 是 ORCA 7.0 新增的模块化开源隐式溶剂化工具包。MOIST 增加了光滑、无狭缝以及随电子密度变化的空腔，提供八种极化连续介质模型，涵盖 CPCM 以及考虑离子屏蔽、非线性或非局域静电效应的模型，另提供压力模型。MOIST 见 {ref}`sec:essentials.solvationmodels.moist`，压力模型见 {ref}`sec:essentials.pressuremodels`。

默认使用原生实现。
仅当请求 MOIST 独有的功能时才会调用 MOIST，例如指定 MOIST 空腔、MOIST 连续介质模型、压力模型，或提供 `%moist` 块（见 {ref}`sec:essentials.solvationmodels.moist.start`）。
未指定上述功能时，`CPCM`、`CPCMC` 和 `SMD` 始终调用原生实现。

(sec:essentials.solvationmodels.overview)=
## 概览

本节介绍如何选择溶剂化模型和空腔，并汇总全部可用的连续介质模型、空腔及压力模型，指出相应说明的位置和适用范围。
本节还列出各模型支持的计算方法和导数，以及可用的溶剂。

```{raw} html
<style>
table.engine-overview td[rowspan] {
    vertical-align: middle;
}
table.engine-overview tbody tr:not(:first-child):has(> td:nth-child(4)[rowspan]) > td,
table.engine-overview tbody tr:not(:first-child):has(> td:nth-child(4):last-child) > td {
    border-top: 2px solid var(--pst-color-primary);
}
table.cavity-overview th:nth-last-child(-n+4),
table.cavity-overview td:nth-last-child(-n+4) {
    text-align: center;
}
table.keyword-groups tbody tr:not(:first-child):has(> td[colspan]) > td {
    border-top: 2px solid var(--pst-color-primary);
}
table.centered :is(th, td):not(:first-child) {
    text-align: center;
}
</style>
```

(sec:essentials.solvationmodels.overview.models)=
### 可用模型

{numref}`table:essentials.solvationmodels.overview.routing` 列出了全部连续介质模型。

:::{raw} latex
\begingroup
\let\orcabooktabsstyle\sphinxthistablewithbooktabsstyle
\def\sphinxthistablewithbooktabsstyle{\orcabooktabsstyle\def\sphinxhline{\sphinxmidrule}}
\def\sphinxAtStartPar{\raggedright\arraybackslash\leavevmode\nobreak\hskip0pt\relax}
:::

:::{tabularcolumns} \Y{0.30}\Y{0.23}\Y{0.31}\Y{0.16}
:::
(table:essentials.solvationmodels.overview.routing)=
:::{flat-table} ORCA 中的隐式溶剂化模型。
:header-rows: 1
:class: engine-overview nocolorrows

* - 功能
  - 简单输入
  - 相关章节
  - 计算引擎
* - CPCM
  - `CPCM(solvent)`
  - {ref}`sec:essentials.solvationmodels.cpcm.detailed`
  - {rspan}`3` ORCA
* - 采用 COSMO $\varepsilon$ 函数的 CPCM
  - `CPCMC(solvent)`
  - {ref}`sec:essentials.solvationmodels.cosmo.detailed`
* - SMD
  - `SMD(solvent)`
  - {ref}`sec:essentials.solvationmodels.smd.detailed`
* - DRACO 半径
  - `DRACO`
  - {ref}`sec:essentials.solvationmodels.draco`
* - openCOSMO-RS
  - `COSMORS(solvent)`
  - {ref}`sec:essentials.solvationmodels.opencosmors`
  - openCOSMO-RS
* - ALPB[^alpbnative]
  - `ALPB(solvent)`
  - {rspan}`2` {ref}`sec:modelchemistries.semiempirical.xtb.solvation`
  - {rspan}`2` xtb
* - ddCOSMO
  - `DDCOSMO(solvent)`
* - CPCM-X
  - `CPCMX(solvent)`
* - IEF-PCM
  - `IEFPCM(solvent)`
  - {rspan}`1` {ref}`sec:essentials.solvationmodels.moist.models.iefpcm`
  - {rspan}`5` MOIST
* - SS(V)PE
  - `SSVPE(solvent)`
* - 线性化 Poisson–Boltzmann 模型（LPB）
  - `LPB(solvent)`
  - {ref}`sec:essentials.solvationmodels.moist.models.lpb`
* - 溶剂化层界面条件模型（SLIC）
  - `SLIC(solvent)`
  - {ref}`sec:essentials.solvationmodels.moist.models.slic`
* - 非局域静电模型（NLE）
  - `NONLOCAL(solvent)`
  - {ref}`sec:essentials.solvationmodels.moist.models.nonlocal`
* - 介电极化连续介质模型（DPCM）
  - `DPCM(solvent)`
  - {ref}`sec:essentials.solvationmodels.moist.models.dpcm`
:::

:::{raw} latex
\endgroup
:::

[^alpbnative]: ORCA 的原生 xTB 实现（如 `Native-GFN2-xTB`）也包含 ALPB，见 {ref}`sec:modelchemistries.semiempirical.nativextb.solvation`。

MOIST 还提供 `GSOLV`，可在一次作业中计算溶剂化自由能（见 {ref}`sec:essentials.solvationmodels.moist.gsolv`）。

{numref}`table:essentials.solvationmodels.overview.pressure` 中的压力模型用于模拟静水压力下的分子，既可用于气相，也可与 MOIST 连续介质模型结合使用（见 {ref}`sec:essentials.pressuremodels`）。

(table:essentials.solvationmodels.overview.pressure)=
:::{flat-table} ORCA 中的压力模型。
:header-rows: 1
:class: engine-overview nocolorrows

* - 功能
  - 输入
  - 相关章节
  - 计算引擎
* - 压力–体积功（pV）
  - `PV(p)`
  - {ref}`sec:essentials.pressuremodels.pv`
  - {rspan}`1` MOIST
* - GOSTSHYP
  - `GOSTSHYP(p)`
  - {ref}`sec:essentials.pressuremodels.gostshyp`
:::

(sec:essentials.solvationmodels.overview.cavities)=
### 可用空腔

空腔表面是溶质与溶剂的分界面（{numref}`fig:essentials.solvationmodels.overview.cavities`a）。
空腔内的溶质处于真空中，空腔外的溶剂则视为连续介质。
因此，空腔的大小和形状直接决定溶剂化能及其性质。

大多数空腔由原子中心球构成。
范德华（vdW）空腔是这些球的并集（b），实际应用中常对球半径作缩放。
将球形溶剂探针沿这些球滚动，还可得到另外两种表面：
探针中心的轨迹给出溶剂可及表面（SAS，图 c，也常称为缩放的 vdW 表面），
探针球面扫过的内包络则给出溶剂排除表面（SES，图 d）。
SES 光滑，没有尖棱或狭缝。

(fig:essentials.solvationmodels.overview.cavities)=
:::{subfigure} ABCD
:subcaptions: below
:gap: 8px

![(a) 溶剂（蓝色）中的溶质](../../images/moist/cavities/mol.*)
![(b) 范德华空腔：原子球（灰色）的并集](../../images/moist/cavities/vdw.*)
![(c) 溶剂可及表面（SAS，绿色）：探针中心的轨迹](../../images/moist/cavities/sas.*)
![(d) 溶剂排除表面（SES，红色）：由探针球面扫出，填平了狭缝](../../images/moist/cavities/ses.*)

3-羟基丙酸的几种空腔；蓝色圆圈表示溶剂探针。
:::

除空腔的形状外，其表面的几何性质同样重要。
两个球相交处形成尖棱：此处的表面法向量不连续，曲率无定义，表面电荷可能出现非物理的偏大值。
关于这些问题以及光滑空腔如何避免它们，见 {ref}`sec:essentials.solvationmodels.moist`（{numref}`fig:essentials.solvationmodels.moist.smoothness`）。

{numref}`table:essentials.solvationmodels.overview.cavities` 列出了所有可用空腔、各空腔支持的模型及其性质。
ORCA 原生空腔通过 `%cpcm` 块中的 `surfacetype` 选择（见 {ref}`sec:essentials.solvationmodels.gaussian_charge` 和 {ref}`sec:essentials.solvationmodels.point_charge`）；MOIST 空腔可用简单输入关键词选择，也可通过 `%moist` 块中的 `CAVITY` 指定（见 {ref}`sec:essentials.solvationmodels.moist.cavities`）。

除了能计算解析梯度和 Hessian 矩阵，空腔还必须给出**光滑的势能面（PES）**，使能量及其梯度随几何结构连续变化。
几何优化、Hessian 矩阵计算和分子动力学均依赖这一性质。
如果原子移动时表面点突然出现或消失，能量和梯度就会发生跳变，导致优化过程振荡或不收敛、数值 Hessian 矩阵不可靠，以及分子动力学模拟中能量不守恒。

:::{raw} latex
\begingroup\setlength{\tabcolsep}{4pt}
\let\orcabooktabsstyle\sphinxthistablewithbooktabsstyle
\def\sphinxthistablewithbooktabsstyle{\orcabooktabsstyle\def\sphinxhline{\sphinxmidrule}}
\def\sphinxAtStartPar{\raggedright\arraybackslash\leavevmode\nobreak\hskip0pt\relax}
:::

:::{tabularcolumns} >{\footnotesize}\Y{0.14}>{\footnotesize}\Y{0.19}>{\footnotesize}\Y{0.113}>{\footnotesize}\Y{0.075}>{\footnotesize}\Y{0.11}>{\footnotesize\centering\arraybackslash}\Y{0.093}>{\footnotesize\centering\arraybackslash}\Y{0.093}>{\footnotesize\centering\arraybackslash}\Y{0.093}>{\footnotesize\centering\arraybackslash}\Y{0.093}
:::
(table:essentials.solvationmodels.overview.cavities)=
:::{flat-table} ORCA 中的隐式溶剂化空腔。✓ 表示支持该功能，✗ 表示目前尚不支持。
:header-rows: 1
:class: engine-overview cavity-overview nocolorrows

* - 空腔
  - 输入
  - 相关章节
  - 计算引擎
  - 模型
  - 光滑势能面
  - 无狭缝
  - 解析梯度
  - 解析 Hessian 矩阵
* - iSwiG：缩放的 vdW 球，高斯电荷（ORCA 默认）[^iswig]
  - `%cpcm surfacetype vdw_gaussian`
  - {ref}`sec:essentials.solvationmodels.gaussian_charge`
  - {rspan}`3` ORCA
  - {rspan}`3` CPCM, SMD
  - ✓
  - ✗
  - ✓
  - ✓
* - GEPOL SES，高斯电荷
  - `%cpcm surfacetype gepol_ses_gaussian`
  - {ref}`sec:essentials.solvationmodels.gaussian_charge`
  - ✗
  - ✓
  - ✗
  - ✗
* - GEPOL SES，点电荷
  - `%cpcm surfacetype gepol_ses`
  - {ref}`sec:essentials.solvationmodels.point_charge`
  - ✗
  - ✓
  - ✓
  - ✓
* - GEPOL SAS，点电荷
  - `%cpcm surfacetype gepol_sas`
  - {ref}`sec:essentials.solvationmodels.point_charge`
  - ✗
  - ✓
  - ✓
  - ✓
* - SvdW-DROP（MOIST 默认）
  - `!SVDW-DROP`
  - {ref}`sec:essentials.solvationmodels.moist.cavities.svdw`
  - {rspan}`4` MOIST
  - {rspan}`3` CPCM, COSMO, IEF-PCM, SS(V)PE, LPB, SLIC, NLE, DPCM, pV, GOSTSHYP
  - ✓
  - ✓
  - ✓
  - ✗
* - Isodensity-DROP
  - `!ISODENSITY`
  - {ref}`sec:essentials.solvationmodels.moist.cavities.isodensity`
  - ✓
  - ✓
  - ✓
  - ✗
* - CFC-DROP
  - `!CFC-DROP`
  - {ref}`sec:essentials.solvationmodels.moist.cavities.cfc`
  - ✓
  - ✓
  - ✓
  - ✗
* - iSwiG：缩放的 vdW 球，高斯电荷[^iswig]
  - `!ISWIG`
  - {ref}`sec:essentials.solvationmodels.moist.cavities.iswig`
  - ✓
  - ✗
  - ✓
  - ✗
* - SvdW-MT、CFC-MT（行进四面体法，仅用作参考表面）
  - `!SVDW-MT`, `!CFC-MT`
  - {ref}`sec:essentials.solvationmodels.moist.cavities.mt`
  - CPCM, COSMO, pV, GOSTSHYP
  - ✗
  - ✓
  - ✗
  - ✗
:::

:::{raw} latex
\endgroup
:::

[^iswig]: `surfacetype vdw_gaussian` 和 `ISWIG` 指的是同一种空腔，即改进的切换高斯（iSwiG）空腔 {cite}`lange2010`，二者由不同的引擎计算。

(sec:essentials.solvationmodels.overview.capabilities)=
### 可用方法与导数

{numref}`table:essentials.solvationmodels.overview.capabilities` 列出了各溶剂化引擎支持的功能及可计算的性质。
✓ 表示支持该计算（采用解析导数），“N”表示使用数值导数，✗ 表示目前尚不支持。
表中各列对应不同引擎：ORCA 指原生 CPCM 和 SMD；xTB 指 ALPB、ddCOSMO 和 CPCM-X；MOIST 涵盖其全部连续介质模型和压力模型，因为这些计算能力取决于 MOIST 接口，而非具体模型。
openCOSMO-RS 仅能在单点上计算溶剂化自由能 $\Delta G_{\mathrm{S}}$。
行进四面体法生成的是参考离散表面，不能作为功能完备的空腔使用；采用此类表面时，MOIST 仅支持单点计算（见 {numref}`table:essentials.solvationmodels.overview.cavities`）。

:::{tabularcolumns} \Y{0.36}>{\centering\arraybackslash}\Y{0.14}>{\centering\arraybackslash}\Y{0.20}>{\centering\arraybackslash}\Y{0.15}>{\centering\arraybackslash}\Y{0.15}
:::
(table:essentials.solvationmodels.overview.capabilities)=
:::{flat-table} ORCA 各溶剂化引擎支持的方法和导数。
:header-rows: 1
:class: centered

* - 计算类型
  - ORCA
  - openCOSMO-RS
  - xTB
  - MOIST
* - 单点计算
  - ✓
  - ✓
  - ✓
  - ✓
* - 几何优化
  - ✓
  - ✗
  - ✓
  - ✓
* - 振动频率
  - ✓
  - ✗
  - N
  - N
* - TD-DFT, CIS
  - ✓
  - ✗
  - ✗
  - ✗
* - 电响应性质[^seminum]
  - ✓
  - ✗
  - ✗
  - N
* - NMR (GIAO)
  - ✓
  - ✗
  - ✗
  - ✗
* - 弛豫 MP2
  - ✓
  - ✗
  - ✗
  - ✗
* - 耦合簇[^ccmoist]
  - ✓
  - ✗
  - ✗
  - ✓
* - CASSCF
  - ✓
  - ✗
  - ✗
  - ✗
* - QM/MM、点电荷、嵌入计算
  - ✓
  - ✗
  - ✗
  - ✗
* - 原生 xTB（`Native-GFN2-xTB` 等）
  - ✓
  - ✗
  - ✗
  - ✓
:::

[^seminum]: MOIST 可通过 Compound 脚本 `semiNumericalPolarizability` 进行半数值计算（见 {ref}`sec:essentials.solvationmodels.moist.limitations`）。
[^ccmoist]: MOIST 使用 SCF 参考态的溶剂反应场；在 EOM-CC 计算中，激发态、电离态和电子附着态所感受到的均为基态反应场。

(sec:essentials.solvationmodels.overview.solvents)=
### 可用溶剂

{numref}`table:list-solvents` 列出了可按名称指定的溶剂，例如 `CPCM(water)`。
原生 CPCM 采用 293.15 K 下的介电常数 {cite}`crcchemistry2014`，氨除外，因为其沸点为 239.81 K。
MOIST 使用 Minnesota Solvation Database {cite}`marenich2012mnsol` 中的溶剂描述符；其他模型的数据来源见相应文献 {cite}`marenich2009,cpcmx2023`。
ALPB 仅适用于 xTB；ddCOSMO 和 CPCM-X 支持的溶剂见 {numref}`tab:modelchemistries.semiempirical.xtb.solvation.solvents`。

对于其他溶剂，可以通过以下描述符或文件进行定义：

- **原生 CPCM**：在 `%cpcm` 块中设置介电常数 `epsilon` 和折射率 `refrac`（见 {ref}`sec:essentials.solvationmodels.keyword-list.detailed`）。
- **SMD**：除上述参数外，还需在 `%cpcm` 块中设置 SMD 描述符，如 `soln`、`sola`、`solb` 和 `solg`（见 {ref}`sec:essentials.solvationmodels.smd.detailed`）。
- **openCOSMO-RS**：在 `%cosmors` 块中通过 `solventfilename` 指定溶剂文件（见 {ref}`sec:essentials.solvationmodels.opencosmors.keywords`）。
- **MOIST**：在 `%moist` 的 `%solvent` 子块中设置 `epsilon`、`refrac` 等描述符（见 {ref}`sec:essentials.solvationmodels.moist.solvents`）。

**溶剂总表**

:::{tabularcolumns} \Y{0.40}>{\centering\arraybackslash}\Y{0.11}>{\centering\arraybackslash}\Y{0.11}>{\centering\arraybackslash}\Y{0.16}>{\centering\arraybackslash}\Y{0.11}>{\centering\arraybackslash}\Y{0.11}
:::
(table:list-solvents)=
:::{flat-table} 原生 CPCM、SMD、openCOSMO-RS、ALPB 和 MOIST 支持的溶剂。
:header-rows: 1
:class: centered

* - 溶剂（输入名称）
  - CPCM
  - SMD
  - COSMO-RS
  - ALPB
  - MOIST
* - 1,1,1-三氯乙烷（1,1,1-trichloroethane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1,1,2-三氯乙烷（1,1,2-trichloroethane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1,2,4-三甲苯（1,2,4-trimethylbenzene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1,2-二溴乙烷（1,2-dibromoethane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1,2-二氯乙烷（1,2-dichloroethane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 乙二醇（1,2-ethanediol）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1,4-二氧六环（1,4-dioxane / dioxane）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 1-溴-2-甲基丙烷（1-bromo-2-methylpropane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-溴辛烷（1-bromooctane / bromooctane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1-溴戊烷（1-bromopentane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-溴丙烷（1-bromopropane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-丁醇（1-butanol / butanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1-氯己烷（1-chlorohexane / chlorohexane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1-氯戊烷（1-chloropentane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-氯丙烷（1-chloropropane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-癸醇（1-decanol / decanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1-氟辛烷（1-fluorooctane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1-庚醇（1-heptanol / heptanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1-己醇（1-hexanol / hexanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1-己烯（1-hexene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-己炔（1-hexyne）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-碘丁烷（1-iodobutane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-碘十六烷（1-iodohexadecane / hexadecyliodide）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1-碘戊烷（1-iodopentane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-碘丙烷（1-iodopropane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-硝基丙烷（1-nitropropane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-壬醇（1-nonanol / nonanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1-辛醇（1-octanol / octanol）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 1-戊醇（1-pentanol / pentanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 1-戊烯（1-pentene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 1-丙醇（1-propanol / propanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 2,2,2-三氟乙醇（2,2,2-trifluoroethanol）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2,2,4-三甲基戊烷（异辛烷）（2,2,4-trimethylpentane / isooctane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 2,4-二甲基戊烷（2,4-dimethylpentane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2,4-二甲基吡啶（2,4-dimethylpyridine）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2,6-二甲基吡啶（2,6-dimethylpyridine）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 2-溴丙烷（2-bromopropane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2-丁醇（2-butanol / secbutanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 2-氯丁烷（2-chlorobutane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2-庚酮（2-heptanone）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2-己酮（2-hexanone）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2-甲氧基乙醇（2-methoxyethanol / methoxyethanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 2-甲基-1-丙醇（异丁醇）（2-methyl-1-propanol / isobutanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 2-甲基-2-丙醇（叔丁醇）（2-methyl-2-propanol）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2-甲基戊烷（2-methylpentane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2-甲基吡啶（2-methylpyridine / 2methylpyridine）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 2-硝基丙烷（2-nitropropane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2-辛酮（2-octanone）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2-戊酮（2-pentanone）
  - ✓
  - ✓
  -
  -
  - ✓
* - 2-丙醇（异丙醇）（2-propanol / isopropanol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 2-丙烯-1-醇（烯丙醇）（2-propen-1-ol）
  - ✓
  - ✓
  -
  -
  - ✓
* - (E)-2-戊烯（e-2-pentene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 3-甲基吡啶（3-methylpyridine）
  - ✓
  - ✓
  -
  -
  - ✓
* - 3-戊酮（3-pentanone）
  - ✓
  - ✓
  -
  -
  - ✓
* - 4-庚酮（4-heptanone）
  - ✓
  - ✓
  -
  -
  - ✓
* - 4-甲基-2-戊酮（4-methyl-2-pentanone / 4methyl2pentanone）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 4-甲基吡啶（4-methylpyridine）
  - ✓
  - ✓
  -
  -
  - ✓
* - 5-壬酮（5-nonanone）
  - ✓
  - ✓
  -
  -
  - ✓
* - 乙酸（acetic acid / aceticacid）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 丙酮（acetone）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 乙腈（acetonitrile / mecn / ch3cn）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 苯乙酮（acetophenone）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 氨（ammonia）
  - ✓
  -
  - ✓
  -
  -
* - 苯胺（aniline）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 苯甲醚（anisole）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 苯甲醛（benzaldehyde）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 苯（benzene）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 苯甲腈（benzonitrile）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 苯甲醇（benzyl alcohol / benzylalcohol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 溴苯（bromobenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 溴乙烷（bromoethane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 三溴甲烷（bromoform）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 丁醛（butanal）
  - ✓
  - ✓
  -
  -
  - ✓
* - 丁酸（butanoic acid）
  - ✓
  - ✓
  -
  -
  - ✓
* - 丁酮（butanone）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 丁腈（butanonitrile）
  - ✓
  - ✓
  -
  -
  -
* - 乙酸丁酯（butyl ethanoate / butyl acetate / butylacetate）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 丁胺（butylamine）
  - ✓
  - ✓
  -
  -
  - ✓
* - 正丁基苯（n-butylbenzene / butylbenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 仲丁基苯（sec-butylbenzene / secbutylbenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 叔丁基苯（tert-butylbenzene / tbutylbenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 二硫化碳（carbon disulfide / carbondisulfide / cs2）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 四氯化碳（carbon tetrachloride / ccl4）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 氯苯（chlorobenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 三氯甲烷（chloroform / chcl3）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - α-氯甲苯（氯化苄）（a-chlorotoluene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 邻氯甲苯（o-chlorotoluene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 导体（conductor）
  - ✓
  -
  -
  -
  - ✓
* - 间甲酚（m-cresol / mcresol）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 邻甲酚（o-cresol）
  - ✓
  - ✓
  -
  -
  - ✓
* - 环己烷（cyclohexane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 环己酮（cyclohexanone）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 环戊烷（cyclopentane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 环戊醇（cyclopentanol）
  - ✓
  - ✓
  -
  -
  - ✓
* - 环戊酮（cyclopentanone）
  - ✓
  - ✓
  -
  -
  - ✓
* - 十氢萘（decalin）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 顺式十氢萘（cis-decalin）
  - ✓
  - ✓
  -
  -
  - ✓
* - 正癸烷（n-decane / decane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 二溴甲烷（dibromomethane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 二丁醚（dibutylether）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 邻二氯苯（o-dichlorobenzene / odichlorobenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - (E)-1,2-二氯乙烯（e-1,2-dichloroethene）
  - ✓
  - ✓
  -
  -
  - ✓
* - (Z)-1,2-二氯乙烯（z-1,2-dichloroethene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 二氯甲烷（dichloromethane / ch2cl2 / dcm）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 乙醚（diethyl ether / diethylether）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 二乙硫醚（diethyl sulfide）
  - ✓
  - ✓
  -
  -
  - ✓
* - 二乙胺（diethylamine）
  - ✓
  - ✓
  -
  -
  - ✓
* - 二碘甲烷（diiodomethane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 二异丙醚（diisopropyl ether / diisopropylether）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 顺式-1,2-二甲基环己烷（cis-1,2-dimethylcyclohexane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 二甲基二硫醚（dimethyl disulfide）
  - ✓
  - ✓
  -
  -
  - ✓
* - N,N-二甲基乙酰胺（n,n-dimethylacetamide / dimethylacetamide）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - N,N-二甲基甲酰胺（n,n-dimethylformamide / dimethylformamide / dmf）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 二甲基亚砜（dimethylsulfoxide / dmso）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 二苯醚（diphenylether）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 二丙胺（dipropylamine）
  - ✓
  - ✓
  -
  -
  - ✓
* - 正十二烷（n-dodecane / dodecane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 乙硫醇（ethanethiol）
  - ✓
  - ✓
  -
  -
  - ✓
* - 乙醇（ethanol）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 乙酸乙酯（ethyl acetate / ethylacetate / ethanoate）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 甲酸乙酯（ethyl methanoate）
  - ✓
  - ✓
  -
  -
  - ✓
* - 苯乙醚（ethyl phenyl ether / ethoxybenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 乙苯（ethylbenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 氟苯（fluorobenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 甲酰胺（formamide）
  - ✓
  - ✓
  -
  -
  - ✓
* - 甲酸（formic acid）
  - ✓
  - ✓
  -
  -
  - ✓
* - 呋喃（furan / furane）
  -
  -
  - ✓
  - ✓
  - ✓
* - 正庚烷（n-heptane / heptane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 正十六烷（n-hexadecane / hexadecane）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 正己烷（n-hexane / hexane）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 己酸（hexanoic acid）
  - ✓
  - ✓
  -
  -
  - ✓
* - 碘苯（iodobenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 碘乙烷（iodoethane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 碘甲烷（iodomethane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 异丙苯（isopropylbenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 对异丙基甲苯（p-isopropyltoluene / isopropyltoluene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 均三甲苯（mesitylene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 甲醇（methanol）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 苯甲酸甲酯（methyl benzoate）
  - ✓
  - ✓
  -
  -
  - ✓
* - 丁酸甲酯（methyl butanoate）
  - ✓
  - ✓
  -
  -
  - ✓
* - 乙酸甲酯（methyl ethanoate）
  - ✓
  - ✓
  -
  -
  - ✓
* - 甲酸甲酯（methyl methanoate）
  - ✓
  - ✓
  -
  -
  - ✓
* - 丙酸甲酯（methyl propanoate）
  - ✓
  - ✓
  -
  -
  - ✓
* - N-甲基苯胺（n-methylaniline）
  - ✓
  - ✓
  -
  -
  - ✓
* - 甲基环己烷（methylcyclohexane）
  - ✓
  - ✓
  -
  -
  - ✓
* - N-甲基甲酰胺（n-methylformamide / methylformamide）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 硝基苯（nitrobenzene / phno2）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 硝基乙烷（nitroethane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 硝基甲烷（nitromethane / meno2）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 邻硝基甲苯（o-nitrotoluene / onitrotoluene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 正壬烷（n-nonane / nonane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 正辛烷（n-octane / octane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 正十五烷（n-pentadecane / pentadecane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 含水辛醇（octanol(wet) / wetoctanol / woctanol）
  -
  -
  -
  - ✓
  - ✓
* - 戊醛（pentanal）
  - ✓
  - ✓
  -
  -
  - ✓
* - 正戊烷（n-pentane / pentane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 戊酸（pentanoic acid）
  - ✓
  - ✓
  -
  -
  - ✓
* - 乙酸戊酯（pentyl ethanoate）
  - ✓
  - ✓
  -
  -
  - ✓
* - 戊胺（pentylamine）
  - ✓
  - ✓
  -
  -
  - ✓
* - 六氟苯（perfluorobenzene / hexafluorobenzene）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 苯酚（phenol）
  - ✓
  -
  - ✓
  - ✓
  - ✓
* - 丙醛（propanal）
  - ✓
  - ✓
  -
  -
  - ✓
* - 丙酸（propanoic acid）
  - ✓
  - ✓
  -
  -
  - ✓
* - 丙腈（propanonitrile）
  - ✓
  - ✓
  -
  -
  -
* - 乙酸丙酯（propyl ethanoate）
  - ✓
  - ✓
  -
  -
  - ✓
* - 丙胺（propylamine）
  - ✓
  - ✓
  -
  -
  - ✓
* - 吡啶（pyridine）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 四氯乙烯（tetrachloroethene / c2cl4）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 四氢呋喃（tetrahydrofuran / thf）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 环丁砜（tetrahydrothiophene-s,s-dioxide / tetrahydrothiophenedioxide / sulfolane）
  - ✓
  - ✓
  -
  -
  - ✓
* - 四氢萘（tetralin）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 噻吩（thiophene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 苯硫酚（thiophenol）
  - ✓
  - ✓
  -
  -
  - ✓
* - 甲苯（toluene）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 反式十氢萘（trans-decalin）
  - ✓
  - ✓
  -
  -
  - ✓
* - 磷酸三丁酯（tributylphosphate）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 三氯乙烯（trichloroethene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 三乙胺（triethylamine）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 正十一烷（n-undecane / undecane）
  - ✓
  - ✓
  - ✓
  -
  - ✓
* - 水（water / h2o）
  - ✓
  - ✓
  - ✓
  - ✓
  - ✓
* - 二甲苯（xylene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 间二甲苯（m-xylene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 邻二甲苯（o-xylene）
  - ✓
  - ✓
  -
  -
  - ✓
* - 对二甲苯（p-xylene）
  - ✓
  - ✓
  -
  -
  - ✓
:::

(sec:essentials.solvationmodels.native)=
## ORCA 原生溶剂化模型

ORCA 原生实现了 C-PCM 和 SMD。这些模型将与分子形状相符的范德华空腔置于可极化连续介质中，可用于以下计算：

-   采用 HF、DFT 或后 HF 方法，计算分子在介电常数 $\varepsilon$ 有限的溶液中的能量。

-   采用 HF 或任一具有解析梯度的 DFT 方法，优化溶液中的分子结构。

-   使用 HF 或任一 DFT 方法的解析 Hessian 矩阵计算振动频率，前提是该方法在真空中支持相同的计算。

-   通过耦合微扰 SCF 理论计算溶剂对极化率等响应性质的影响。对于 g 张量等磁响应性质，C-PCM 的响应项为零。

-   使用含时 DFT 或 CIS 方法计算溶剂引起的跃迁能位移。除了介电常数，还须提供溶剂的折射率。

-   在多参考微扰和组态相互作用计算中，通过一阶微扰估算溶剂对各态能量和跃迁能的影响。

原生实现及其用法见 {ref}`sec:essentials.solvationmodels.cpcm.detailed`、{ref}`sec:essentials.solvationmodels.smd.detailed`、{ref}`sec:essentials.solvationmodels.draco`、{ref}`sec:essentials.solvationmodels.opencosmors` 和 {ref}`sec:essentials.solvationmodels.cc`。
xTB 溶剂化模型见 {ref}`sec:modelchemistries.semiempirical.xtb`，多尺度计算中隐式溶剂化模型的用法见 {ref}`sec:oniom`。


(sec:essentials.solvationmodels.cpcm.detailed)=
### 类导体极化连续介质模型（C-PCM）
```{index} C-PCM
```

类导体极化连续介质模型（C-PCM）是类导体表观表面电荷法的一种实现。在这类模型中，溶质位于形状近似于分子轮廓的空腔内。溶剂反应场由空腔表面的表观极化电荷描述，而这些电荷又由溶质决定。表面电荷可处理为点电荷，也可用球对称高斯分布描述 {cite}`york_gauss`。ORCA 根据电荷的处理方式构建空腔。采用点电荷时，通过 GEPOL 算法 {cite}`gepol1,gepol2,gepol3` 生成溶剂排除表面（SES）或溶剂可及表面（SAS）。采用高斯电荷时，用户可选择缩放的范德华表面或 GEPOL SES，电荷位置则按 Lebedev 求积法确定。这种方法称为高斯电荷方案 {cite}`garcia_neese_gcs`，用法详见 {ref}`sec:essentials.solvationmodels.gaussian_charge`。

在 C-PCM 中，溶剂对孤立体系的分子哈密顿量产生微扰：

$$\hat{H} = \hat{H}^0 + \hat{V}$$

其中，$\hat{H}^0$ 为孤立分子的哈密顿量，$\hat{V}$ 描述溶质与溶剂的相互作用。SCF 过程通过变分使溶质的自由能 $G$ 最小化：

$$G = \left\langle\Psi \left| \hat{H}^0 \right| \Psi \right\rangle+
\frac{1}{2} \left\langle\Psi \left| \hat{V} \right| \Psi \right\rangle$$

采用类导体边界条件时，静电势满足

$$V(\vec{r}) + \sum_i^{N_q} V_{q_i} (\vec{r}) = 0$$

其中，$V$ 和 $V_{q_i}$ 分别是溶质和极化电荷产生的静电势，$\vec{r}$ 是空腔表面上的点，$N_q$ 是溶剂化电荷总数。由此可通过下式确定极化电荷向量：

$$\mathbf{AQ = -V}
$$ (eqn:feps)

向量 $\mathbf{V}$ 的各分量是溶质在各电荷位置产生的静电势。矩阵 $\mathbf{A}$ 的元素具有不同的函数形式，具体取决于电荷的处理方式。对于点电荷：

$$A_{ii} = 1.07 \sqrt{ \frac{4\pi}{S_i} }$$

$$
A_{ij} = \frac{1}{r_{ij} }
$$ (eq:Aijp)

其中，$S_i$ 为第 $i$ 个面元的面积，$r_{ij}=\left| \vec{r}_i - \vec{r}_j \right|$。对于高斯电荷：

$$A_{ii} = \frac{\zeta_i\sqrt{2/\pi} }{F_i}$$

$$A_{ij} = \frac{\mathrm{erf}\left(\zeta_{ij}r_{ij}\right)}{r_{ij} }$$

其中，$\zeta_i$ 为第 $i$ 个高斯电荷的指数（$i$ 属于球 $I$），按 $\zeta_i=\zeta/(R_I\sqrt{w_i})$ 计算。$R_I$ 为球 $I$ 的半径，$w_i$ 为第 $i$ 个 Lebedev 网格点的权重，$\zeta$ 为针对各 Lebedev 网格分别优化的宽度参数 {cite}`york_gauss`。此外，$\zeta_{ij}=\zeta_i\zeta_j/\sqrt{\zeta_i^2+\zeta_j^2}$。函数 $F_i$ 称为切换函数，度量第 $i$ 个高斯电荷对溶剂化能的贡献，计算式为

$$F_i=\prod^{\mathrm{atoms} }_{J,i\notin J}g(\vec{r}_i,\vec{R}_J)$$

其中，$g(\vec{r}_i,\vec{R}_J)$ 为基本切换函数。ORCA 对 $g(\vec{r}_i,\vec{R}_J)$ 采用文献 {cite}`lange2010` 提出的改进切换／高斯（ISWIG）函数：

$$g(\vec{r}_i,\vec{R}_J)=1-\frac{1}{2}\left\{\mathrm{erf}\left[\zeta_i\left(R_J-r_{iJ}\right)\right]+\mathrm{erf}\left[\zeta_i\left(R_J+r_{iJ}\right)\right]\right\}$$

若 $g(\vec{r}_i,\vec{R}_J)<10^{-7}$，则将 $g$ 置为 0。

对于介电常数为 $\varepsilon$ 的溶剂，式 {eq}`eqn:feps` 写作

$$
\mathbf{AQ} = -f(\varepsilon)\mathbf{V}
$$ (eq_cpcm)

其中，$f(\varepsilon)=(\varepsilon - 1)/(\varepsilon + x)$ 为缩放函数，$x$ 的取值范围为 0–2。在 C-PCM 中，$x$ 等于 0。

使用以下输入即可启用 C-PCM：

```orca
! CPCM(solvent)
```

其中，`solvent` 为 {numref}`table:list-solvents` 所列的任一可用溶剂。



可在输入文件的 `%cpcm` 块中更细致地设置各隐式溶剂化方法及溶剂的参数。全部可用选项见 {ref}`sec:essentials.solvationmodels.keyword-list.detailed`。


关于溶质周围的空腔类型以及 ORCA 处理溶剂化电荷的方式，见 {ref}`sec:essentials.solvationmodels.gaussian_charge` 和 {ref}`sec:essentials.solvationmodels.point_charge`。
ORCA 支持两种溶剂化电荷方案：(i) 点电荷方案；(ii) 高斯电荷方案。从 ORCA 5.0 起，默认采用高斯电荷与 vdW 型空腔（`surfacetype vdw_gaussian`）的组合。更早的 ORCA 版本默认采用 `surfacetype gepol_ses` 和点电荷方案。因此，要复现 ORCA 5.0 之前版本的结果，请在 `%cpcm` 块中指定 `surfacetype gepol_ses`。MOIST 还提供无狭缝的光滑分子表面（如 SvdW-DROP 空腔），以及随电子密度变化的空腔（见 {ref}`sec:essentials.solvationmodels.moist.cavities`）。


两种电荷方案分别详见 {ref}`sec:essentials.solvationmodels.gaussian_charge` 和 {ref}`sec:essentials.solvationmodels.point_charge`。
各种电荷方案与表面组合是否支持解析梯度和解析 Hessian 矩阵，见 {numref}`table:essentials.solvationmodels.overview.cavities`。


**注 1：** 要关闭 C-PCM，须在简单输入行中写入以下关键词：

```orca
! NOCPCM
```

例如，用 `$new_job` 串联多个计算时，如果前一个计算考虑了溶剂化而下一个不需要，就须这样设置。`! NOCPCM` 仅关闭原生 C-PCM。如果此前的作业使用了 MOIST，它仍会保持启用，因此还需指定 `! NOMOIST`（见 {ref}`sec:essentials.solvationmodels.moist.start.newjob`）。

**注 2：** 如前所述，ORCA 的 C-PCM 默认使用高斯电荷与 vdW 型空腔，其实现遵循文献 {cite}`garcia_neese_gcs`。因此，在 ORCA 计算中使用 C-PCM 时，须同时引用该论文和文献 {cite}`barone1998`。使用 SMD 或 openCOSMO-RS 时也须引用文献 {cite}`garcia_neese_gcs`，因为这些计算同样依赖 C-PCM。
(sec:essentials.solvationmodels.gaussian_charge)=
#### 高斯电荷方案的使用

高斯电荷方案避免了传统点电荷面元模型中的库仑奇点。与切换函数结合使用时，该方案可产生光滑的溶剂化势，更重要的是，溶剂化势对外部微扰的导数也是光滑的。因此，强烈建议在 C-PCM 中采用该方案。高斯电荷可与两种溶质空腔表面配合使用：(1) 缩放的 vdW 表面；(2) 溶剂排除表面（SES）。各元素的原子半径按文献 {cite}`lange2010` 的方案选取。除氢采用 1.1 Å 外，有 Bondi 半径数据的元素均采用 Bondi 半径 {cite}`radii_1`。对于 Bondi 未定义半径的 16 种主族元素，采用 Mantina 等人在文献 {cite}`radii_2` 中提出的半径。这些元素是 Be、B、Al、Ca、Ge、Rb、Sr、Sb、Cs、Ba、Bi、Po、At、Rn、Fr 和 Ra。对于 Bondi 和 Mantina 均未涵盖的元素，半径取 2 Å。

-   **缩放的 vdW 空腔**

高斯电荷与缩放 vdW 空腔的组合现为 ORCA 的默认设置，因此只须在输入文件的 `%cpcm` 块中启用 C-PCM。对应设置如下（ORCA 会在内部处理，无须显式写出）：

```orca
%cpcm
  surfacetype vdw_gaussian
end
```

在该空腔中，原子 $I$ 的缩放半径 $R_I$ 按下式计算：

$$R_I=f_{scal}R_I^{\mathrm{vdW} }$$

其中，$R_I^{\mathrm{vdW} }$ 为原子 $I$ 的 vdW 半径，$f_{scal}$ 为缩放因子。根据文献 {cite}`lange2010` 的建议，该因子默认取 1.2。用户可通过输入文件 `%cpcm` 块中的 `scale_gauss` 更改此值。
程序按原子确定 C-PCM 电荷数，使空腔表面的点密度约为 5.0 个电荷/Å$^2$。对于氢原子，这相当于约 110 个点（110/$(4\pi\times 1.32^2)\approx 5.0$Å$^{-2}$）。ORCA 因此根据原子半径选择不同的离散化级别（Lebedev 网格）。这称为等点密度方案。用户可通过 `thresh_h` 和 `thresh_noth` 分别指定氢原子和非氢原子单位面积电荷数的阈值。
也可指定空腔中每个球具有固定数目的 Lebedev 点，与球半径无关。通过 `num_leb` 设置，允许值为 50、110、194、302、434、590、770、974 和 1202。ORCA 6.0 之前的版本使用这种固定点数方案。

此溶剂化方法支持解析梯度和解析 Hessian 矩阵。

-   **溶剂排除表面**

GEPOL 生成的 SES 也可与高斯电荷方案配合使用。此时，除了在原子球表面放置高斯电荷外，还会在 GEPOL 算法新增的球表面放置高斯电荷。要采用此方案，须按如下方式修改 ORCA 输入：

```orca
%cpcm
  surfacetype gepol_ses_gaussian
end
```

当用少数几层显式溶剂分子包围溶质时，通常推荐采用 SES。此时，额外的 GEPOL 球可防止连续介质溶剂填入显式溶剂分子之间或它们与溶质之间的空隙。沿溶质 vdW 型表面滚动以生成 SES 的溶剂探针球，其半径由 `rsolv` 控制。默认值为 1.30 Å，可在 `%cpcm` 块中为 `rsolv` 指定其他值。新增 GEPOL 球的最小半径由 `rmin` 控制。

此方案不支持解析梯度或解析 Hessian 矩阵，两者均须通过数值方法计算。由于 GEPOL 球与体系中原子的位置相互依赖，采用 SES 得到的解析梯度不如采用 vdW 型空腔时收敛得平滑（见文献 {cite}`garcia_neese_gcs`），可能导致优化得到错误的极小点。Hessian 矩阵也受到同样影响。为避免产生不准确的结果，ORCA 6.0 起不再支持这种表面的解析梯度和解析 Hessian 矩阵。

(sec:essentials.solvationmodels.point_charge)=
#### 点电荷方案的使用

在此方案中，溶剂化电荷视为点电荷。构成溶质空腔的球彼此相交时，程序不使用切换函数来决定交界处电荷的保留或舍弃。这两个因素会使势能面不连续，导致 SCF 能量及其导数出现数值不稳定。因此，不推荐在 C-PCM 中使用点电荷方案。若仍需使用，可选择两种溶质空腔表面：(1) 溶剂排除表面（SES）；(2) 溶剂可及表面（SAS）。

-   **溶剂排除表面**

与高斯电荷方案一样，点电荷方案也通过 GEPOL 算法生成 SES。区别在于，`surfacetype gepol_ses_gaussian` 用 Lebedev 型网格离散表面，而点电荷方案将表面划分为称作“tesserae”的球面三角形面元。剖分精细程度由 `ndiv` 控制。构建 GEPOL 空腔时，溶质中的 H、C、N、O、F、S、Cl、Br 和 I 使用为 COSMO-RS 模型优化的半径 {cite}`cosmors_radii`，其余元素使用缩放的 Bondi 半径。

要将点电荷方案与 SES 配合使用，请在 `%cpcm` 块中加入以下设置：

```orca
%cpcm
  surfacetype gepol_ses
end
```

-   **溶剂可及表面**

令一个半径为 `rsolv` 的球（代表溶剂分子）沿溶质的 vdW 表面滚动，其球心的轨迹即为此处的溶质空腔表面。与 SES 一样，所得表面也以球面三角形面元离散。要将点电荷方案与 SAS 配合使用，请在 `%cpcm` 块中加入以下设置：

```orca
%cpcm
  surfacetype gepol_sas
end
```

-   **如何缓解点电荷方案中的数值不稳定**

点电荷方案固有的数值不稳定来自电荷的点状性质，以及构成溶质空腔的球在交界处未使用切换函数。事先无法判断 SCF 能量或其导数是否会出现不连续。若仍要采用此方案，无论选择 SES 还是 SAS，均可尝试以下两种办法减轻这一问题：

-   [**更改 `ndiv`** ]{.underline}：参数 `ndiv` 控制溶质空腔中每个球的三角形面元数。调整该数目也会改变球面交界处的面元数，因而有时能避免两个点电荷过于接近，使式 {eq}`eq:Aijp` 中的矩阵元 $A_{ij}$ 发散、溶剂化电荷突然变得很大。但这一办法只可能对特定几何结构有效。对于同一体系的其他几何结构，点电荷仍可能彼此过近，因此无法保证 SCF 能量始终连续。

-   [**增大 `pmin`** ]{.underline}：此参数用于剔除间距小于 `pmin` 的电荷。`pmin` 的默认值为 0.1 a.u.（$\approx 0.0529$ Å）。增大 `pmin` 即可剔除球面交界处距离过近的电荷对。**注意：** 增大 `pmin` 时须谨慎。这样虽可避免 SCF 能量突然跳变，却可能因移除了大量代表溶剂效应的电荷而使溶质–溶剂相互作用产生系统偏差。

#### 在 C-PCM 中计算溶剂化自由能

溶剂化自由能 $\Delta G_{solv}$ 定义为溶质由气相转移到凝聚相的自由能变化，可写为（见文献 {cite}`garcia_neese_gcs` 中的式 27）：

$$
\Delta G_{solv}=E_{solv}(\vec{R}_l,\vec{R}_v)+\Delta G_{el}+\Delta G_{cav}+\Delta G_{disp}
$$ (eq_g_solv)

第一项 $E_{solv}(\vec{R}_v,\vec{R}_l)$ 是气相哈密顿量在液相态下的期望值 $E(\vec{R}_l)$ 与气相势能面上的能量 $E(\vec{R}_v)$ 之差：

$$E_{solv}(\vec{R}_v,\vec{R}_l)=E(\vec{R}_l)-E(\vec{R}_v)$$

式 {eq}`eq_g_solv` 的第二项是电子极化对 $\Delta G_{solv}$ 的贡献，由分布在溶质空腔表面（vdW 型表面或 SES）上的电荷计算得到。$\Delta G_{cav}$ 是成腔能，即在体相溶剂中形成可容纳溶质的空腔所需的可逆功；$\Delta G_{disp}$ 则表示溶质溶剂化时色散能的变化。后两项之和即为 $\Delta G_{solv}$ 中的非静电贡献 $\Delta G_{nel}$：

$$\Delta G_{nel}=\Delta G_{cav}+\Delta G_{disp}$$

在 ORCA 中，若使用 C-PCM 处理溶剂化（在输入文件中指定 `!CPCM(solvent name)`），无论采用点电荷还是高斯电荷，默认的 SCF 能量及其导数均不含非静电溶剂化贡献。若只需粗略估计 $\Delta G_{nel}$，可采用文献中根据实验数据拟合的经验公式。例如，可利用直链烷烃的水合自由能估算 $\Delta G_{nel}$ {cite}`truong1995`：

$$
\Delta G_{\text{nel} } = 1.321 + 0.0067639\times\mathrm{SASA}
$$ (eq:delta_truong)

其中 SASA 为溶剂可及表面积。对于水中的有机分子，式 {eq}`eq:delta_truong` 有时能较好地估算 $\Delta G_{nel}$；但对于水以外的溶剂，乃至水中的许多溶质，该式都不能很好地描述非静电溶剂化效应。若要在 ORCA 计算中纳入这些效应，还可采用以下两种方法：

1.  将 SMD 模型与 C-PCM 结合使用（见 {ref}`sec:essentials.solvationmodels.smd.detailed`）。这是量子化学研究中最常用的方法。

2.  用高斯电荷计算 $\Delta G_{solv}$ 中的静电贡献，并根据各溶质原子对 SASA 的贡献计算 $\Delta G_{\text{nel} }$。{cite}`garcia_neese_gcs`

在第二种方法中，成腔能 $\Delta G_{cav}$ 通过 Pierotti 和 Claverie 提出的方程计算 {cite}`pierotti1976,claverie1978`。该方法将 $\Delta G_{cav}$ 按半径比 $\overline{\mathbf{R} }$ 的幂次展开，即以溶质球半径 $R_I$ 与溶剂球半径 $R_S$ 的比值为展开变量。以原子 $I$ 为中心的溶质球的成腔能为

$$\Delta G_{cav,I}=-\mathrm{ln}(1-y)+\left(\frac{3y}{1-y}\right)\overline{\mathbf{R} }+\left[\frac{3y}{1-y}+\frac{9}{2}\left(\frac{y}{1-y}\right)^2\right]\overline{\mathbf{R} }^2+\frac{yP}{\rho_Sk_BT}\overline{\mathbf{R} }^3$$

其中 $y=8\pi\rho_SR_S^3/6$，$\rho_S$ 为溶剂密度，$\overline{\mathbf{R} }=R_I/R_S$，$T$ 为温度，$P$ 为压力。对溶剂可及表面（SAS），总成腔能 $\Delta G_{cav}$ 是各球的 $\Delta G_{cav,I}$ 的加权和，权重取决于球 $I$ 暴露的表面积 $\mathrm{SASA}_I$：

$$
\Delta G_{cav}=\sum_{i=1}^{N_{\mathrm{sph} }}\frac{\mathrm{SASA}_I}{4\pi R_I^2}\Delta G_{cav,I}=\sum_{i=1}^{N_{el} }\frac{\mathrm{SASA}_i}{4\pi R_I^2}\Delta G_{cav,i}
$$ (eq_g_cav)

上式将对构成 SAS 的全部球（共 $N_{\mathrm{sph} }$ 个）的求和改写为对 SAS 上全部面元（共 $N_{\mathrm{el} }$ 个）的求和。

对于 $\Delta G_{disp}$，假定其与各面元对 SASA 的贡献呈线性关系：

$$
\Delta G_{disp}=\sum_{i=1}^{N_{\mathrm{el} }}\sigma_I\mathrm{SASA}_i
$$ (eq_g_disp)

其中，$\sigma_I$ 为面元 $i$ 所属球 $I$ 的原子表面张力。

这种用式 {eq}`eq_g_cav` 和 {eq}`eq_g_disp` 计算 $\Delta G_{nel}$ 的方法，要求式 {eq}`eq_g_solv` 中的 $\Delta G_{el}$ 采用高斯电荷计算。若静电溶剂化效应采用 vdW 型空腔处理，该方法称为 GVDW_nel；若采用 SES 型空腔，则称为 GSES_nel。“G”表示高斯电荷，“nel”表示纳入了非静电溶剂化效应。GVDW_nel 和 GSES_nel 模型详见文献 {cite}`garcia_neese_gcs`。

GVDW_nel 和 GSES_nel 模型已针对由 H、C、N、O 构成的溶质在苯、氯仿、环己烷、辛醇、甲苯和水中的情况完成参数化。式 {eq}`eq_g_disp` 中的原子表面张力 $\sigma_I$ 及生成 SAS 所用的溶剂分子半径 $R_S$ 见文献 {cite}`garcia_neese_gcs`。使用这两种模型时，须将 `%cpcm` 块中的 `cds_cpcm` 设为 2（默认情况下，C-PCM 配合高斯电荷方案且不含非静电溶剂化效应时，`cds_cpcm` 为 0）。用 GVDW_nel 计算 $\Delta G_{solv}$ 的步骤如下：

1.  在真空中优化溶质（本例为苯甲醚）的几何结构。采用 B3LYP/def2-TZVP 水平并使用 RIJCOSX 的 DFT 计算，其输入如下：

    ```orcainput
    ! B3LYP def2-TZVP D3BJ tightopt

    %maxcore 4000

    * xyz 0 1
    C   0.66588156410505    1.19833878437922    -0.02647672759883
    C   1.95470174000504    0.69483871574862    -0.01927812843331
    C   2.17893173780041   -0.68097630146538     0.00933914777704
    C   1.09270919891774   -1.54252176637089     0.03141990372830
    C  -0.21073409652496   -1.05179390481975     0.02471602253843
    C  -0.42517201252444    0.32533458015547    -0.00499572635290
    H   0.47565631823749    2.26336213776820    -0.05012843684387
    H   2.79210971512409    1.38085300778245    -0.03749594945361
    H   3.18771596563920   -1.07149825338966     0.01433233618265
    H   1.25061585302875   -2.61357041387417     0.05495238973649
    H  -1.03877793934640   -1.74453554370491     0.04346162651229
    O  -1.65366310927299    0.90979347913477    -0.01693978807213
    C  -2.79791686738707    0.07370821312998     0.01117694976431
    H  -2.83142307710305   -0.58944196707467    -0.85867919998175
    H  -3.65619850989594    0.74176224021803    -0.00958531946332
    H  -2.82883648080292   -0.53125300761732     0.92288089996024
    *
    ```

2.  将得到的结构（`anisole.xyz`）用作随后溶液中几何优化的初始结构。本例以水为溶剂，输入如下：

    ```orcainput
    ! B3LYP def2-TZVP D3BJ tightopt CPCM(Water)

    %cpcm
      cds_cpcm 2
    end

    %maxcore 4000

    * xyzfile 0 1 anisole.xyz

    ```

3.  在溶液中体系的输出文件内查找 `FINAL SINGLE POINT ENERGY`，将其记为 $E_s$：

    ```orca
    -------------------------   --------------------
    FINAL SINGLE POINT ENERGY      -346.723542928703
    -------------------------   --------------------
    ```

4.  在真空中体系的输出文件内查找 `FINAL SINGLE POINT ENERGY`，将其记为 $E_0$：

    ```orca
    -------------------------   --------------------
    FINAL SINGLE POINT ENERGY      -346.719657761697
    -------------------------   --------------------

    ```

5.  计算得到 $\Delta G_{solv}=E_s-E_0=-0.003885$ a.u.。换算为 kcal/mol 并保留两位小数，得 $\Delta G_{solv}=-2.44$ kcal/mol，与实验值（-2.45 kcal/mol {cite}`marenich2009`）非常接近。

6.  若要查看 $\Delta G_{nel}$，可在输出的 `CPCM Solvation Model Properties` 块中找到：

    ```orca
    CPCM Solvation Model Properties:
    Surface-charge          :  -0.02580688416088
    Corrected charge        :   0.00000000000000
    Outlying charge corr.   :   0.00005046206545 Eh    0.00137 eV
    Free-energy (cav+disp)  :   0.00272597402638 Eh    0.07418 eV
    ```

其中，`Free-energy (cav+disp)` 即 $\Delta G_{nel}$，由式 {eq}`eq_g_cav` 和 {eq}`eq_g_disp` 计算。`Surface-charge` 对应位于 C-PCM 空腔外的溶质净电荷，实质上是各 C-PCM 电荷之和（未按 $f(\varepsilon)$ 缩放）。这部分多余电荷对能量和 C-PCM 电荷本身的影响，可通过所谓的腔外电荷校正来处理。ORCA 采用基于拉格朗日函数的算法计算这一校正 {cite}`pye1999`，但输出值仅供参考；SCF 能量及其导数均不计入腔外电荷效应。校正后的总电荷列于 `Corrected charge`，能量校正项列于 `Outlying charge corr.`。为方便使用，ORCA 还输出扩展名为 `.cpcm_corr` 的文件，其中给出校正后的 C-PCM 电荷。

若改用 GSES_nel 模型，只须在 `%cpcm` 块中加入 `surfacetype` `gepol_ses_gaussian`。

**[注意：]{.underline}** GVDW_nel 和 GSES_nel 模型均不支持解析 Hessian 矩阵，因为尚未实现 $\Delta G_{nel}$ 对核位移的二阶导数。

#### CPCM 各项的计算选项
```{index} C-PCM 计算项选项
```

CPCM 计算有三个主要步骤。第一步是计算量子体系在表面网格上产生的静电势：

$$V\left( \mathbf{r}_{g} \right) = \sum_{A}^{}\frac{Z_{A}}{\left| \mathbf{R}_{A} - \mathbf{r}_{g} \right|} - \sum_{\mu\nu}^{}P_{\mu\nu}\int_{}^{}{\frac{\mu(\mathbf{r})\nu(\mathbf{r})}{\left| \mathbf{r} - \mathbf{r}_{g} \right|}d\mathbf{r}}$$

$$ = \sum_{A}^{}\frac{Z_{A}}{\left| \mathbf{R}_{A} - \mathbf{r}_{g} \right|} - \sum_{\mu\nu}^{}P_{\mu\nu}\left( \mu\nu|g \right)$$

第一项对原子核求和，第二项对基函数求和。
第二步将表面静电势转换为表面屏蔽电荷 **q**。由于各 CPCM 变体在这一步的具体做法略有差异，此处不展开公式。简言之，这一步需要求解维数等于表面面元数的线性方程组，通常采用 Cholesky 分解。

第三步将各表面电荷与量子体系电子之间的相互作用求和，计入 Fock 矩阵：

$$F_{\mu\nu}^{(CPCM)} = - \sum_{g}^{}q_{q}\int_{}^{}{\frac{\mu\left( \mathbf{r} \right)\nu\left( \mathbf{r} \right)}{\left| \mathbf{r} - \mathbf{r}_{g} \right|}d\mathbf{r}}$$

$$= - \sum_{g}^{}q_{q}\left( \mu\nu|g \right)$$

此处对带有表面屏蔽电荷 $q_g$ 的面元求和。

这些计算中最耗时的是三中心静电积分 $(\mu\nu | g)$ 的求值。默认采用 SHARK 提供的高效解析积分算法，也可选择以下方法：

1)  以数值积分方法计算这些积分。
2)  分别采用 RI 密度和 RI 近似计算静电势及 Fock 矩阵贡献。
3)  对积分作多极近似，以计算静电势和 Fock 矩阵元。

可通过下列选项指定这些方法：

```orca
%cpcm UseAnalyticOnRebuild true # if true, full Fock matrix builds
                                # are done with analytic integrals
                                # (strongly recommended)

Vopt v_analytic
 # = v_multipole
 # = v_RI
 # = v_numeric
Fopt f_analytic
 # = f_multipole
 # = f_RI
 # = f_numeric
```

:::{note}
-   根据我们的经验，解析积分仍是最稳妥、最准确的选择。
-   解析积分的表现优于数值积分或多极近似。
-   RI 近似可以节省一些计算开销，但也可能引入不可忽略的误差。
:::


(sec:essentials.solvationmodels.cosmo.detailed)=
### 类导体屏蔽溶剂化模型（COSMO）

:::{note}
从 ORCA v4.0.0 起，COSMO 溶剂化模型已移除！
```{index} COSMO
```

*如需使用，请将 C-PCM 溶剂化模型与 COSMO 的 epsilon 函数组合使用！*\
可通过简写 `!CPCMC(solvent)` 指定溶剂，以启用采用 COSMO epsilon 函数的 C-PCM 模型。
:::


(sec:essentials.solvationmodels.smd.detailed)=
### SMD 溶剂化模型
```{index} SMD
```

SMD 溶剂化模型由 Cramer 和 Truhlar 课题组提出 {cite}`marenich2009`，用量子力学描述溶质分子的电荷密度，用连续介质描述与之相互作用的溶剂。模型采用溶质的完整电子密度，无须定义原子部分电荷；溶剂则表示为介电介质，在溶质–溶剂界面上具有表面张力。SMD 是一种通用溶剂化模型：只要已知溶剂或液态介质的若干关键描述符，就可用于其中任意带电或不带电的溶质。这些描述符包括介电常数、折射率、体相溶剂的表面张力，以及酸度和碱度参数。忽略浓度贡献时，模型将可观测的溶剂化自由能分为两个主要部分：

$$
\Delta G_{\mathrm{S} } = \Delta G_{\mathrm{ENP} } + \Delta G_{\mathrm{CDS} }.
$$ (eq_smdg)

在 ORCA 中，第一项为体相静电贡献，通过自洽反应场计算得到。计算采用类导体极化连续介质模型（C-PCM）处理静电相互作用，但原子半径取“内禀原子库仑半径”。第二项称为空腔–色散–溶剂结构（CDS）项，来自溶质与第一溶剂化层中溶剂分子之间的短程相互作用。该项由分别正比于溶质各原子的溶剂可及表面积的各项相加而成，比例系数称为原子表面张力，取决于几何结构。CDS 对溶剂化自由能的贡献为

$$\Delta G_{\mathrm{CDS} }=\sum_{k}^{\text{atoms} }\sigma_{k}A_{k}(\textbf{R},{R_{Z_{k} }+r_{s} }) + \sigma^{\mathrm{[M]} }\sum_{k}^{\text{atoms} }A_{k}(\textbf{R},{R_{Z_{k} }+r_{s} }),$$

其中，$\sigma_{k}$ 和 $\sigma^{\mathrm{[M]} }$ 分别为原子 $k$ 的原子表面张力和分子表面张力，$A_{k}$ 为溶剂可及表面积（SASA）。SASA 取决于几何结构 **R**、所有原子的范德华半径集合 ${R_{Z_{k} }}$ 和溶剂半径 $r_{s}$。构造可及表面时，将溶剂半径加到每个原子的范德华半径上。程序采用 Bondi 半径计算 CDS 贡献。

更多细节见 Marenich 等人的原始论文 {cite}`marenich2009`。发表使用 SMD 计算结果的工作时，应引用该论文，并同时引用介绍 ORCA 中 C-PCM 实现的文献 {cite}`garcia_neese_gcs`，因为 SMD 使用了这一实现。

SMD 可与单行列式 SCF（HF 和 DFT）及 CASSCF 方法结合，用于单点计算和几何优化。对于后 SCF 方法，溶剂化校正在参考波函数层次引入。SMD 仅由原生实现提供，MOIST 不支持。在输入文件中可通过以下方式调用 SMD：

```orca
! SMD(solvent)
```

其中，`solvent` 是 SMD 库中的 179 种溶剂之一（见 {numref}`table:list-solvents`）。
也可以在 `%cpcm` 块中指定 SMD：

```orca
%cpcm
  smd true             # turn on SMD
  SMDsolvent "solvent" # specify the name of solvent from the list
end
```

无论采用哪种调用方式，ORCA 都会根据所选溶剂自动设置相应的 SMD 默认参数。如有需要，也可在 `%cpcm` 块中手动指定 SMD 计算使用的溶剂描述符。

```orca
%cpcm
  soln      # index of refraction at optical frequencies at 293 K
  soln25    # index of refraction at optical frequencies at 298 K
  sola      # Abraham's hydrogen bond acidity
  solb      # Abraham's hydrogen bond basicity
  solg      # relative macroscopic surface tension
  solc      # aromaticity, fraction of non-hydrogenic solvent atoms
            # that are aromatic carbon atoms
  solh      # electronegative halogenicity, fraction of non-hydrogenic
            # solvent atoms that are F, Cl, or Br
 end
```

下面以水分子在水中溶剂化的输入为例：

```orcainput
! B3LYP def2-SVP tightscf SMD(water)

* xyz 0 1
O  -0.00000018976103    0.00606010894837    0.00000000004527
H   0.76098169249695   -0.58891312953082   -0.00000000000022
H  -0.76098151333900   -0.58891299029372   -0.00000000000022
*
```

在 SCF 计算开始前，程序输出以下 SMD 信息：


```orca
--------------------
CPCM SOLVATION MODEL
--------------------
CPCM parameters:
  Epsilon                                         ...      78.3550
  Refrac                                          ...       1.3328
  Rsolv                                           ...       1.3000
  Surface type                                    ... GAUSSIAN VDW
  Discretization scheme                           ... Constant charge density
    Threshold for H atoms                         ...       5.0000 (charges/Ang^2)
    Threshold for non-H atoms                     ...       5.0000 (charges/Ang^2)
  Epsilon function type                           ...         CPCM
Solvent:                                          ... WATER
SMD-CDS solvent descriptors:
  Soln                                            ...       1.3328
  Soln25                                          ...       1.3323
  Sola                                            ...       0.0000
  Solb                                            ...       0.0000
  Solg                                            ...       0.0000
  Solc                                            ...       0.0000
  Solh                                            ...       0.0000
Radii:
  Scheme                                          ... Element-dependent radii
  Radius for O  used is    2.8724 Bohr (=   1.5200 Ang.)
  Radius for H  used is    2.2677 Bohr (=   1.2000 Ang.)
Calculating surface                               ...        done! (  0.0s)
Cavity surface points                             ...          244
Cavity Volume                                     ...     130.0616
Cavity Surface-area                               ...     129.3354
Calculating surface distance matrix               ...        done! (  0.0s)
Performing Cholesky decomposition & store         ...        done! (  0.0s)
Overall time for CPCM initialization              ...                 0.0s
```

SCF 收敛后，程序输出 SMD 对总能量的贡献（标记为“SMD CDS”）。

```orca
               *****************************************************
               *                     SUCCESS                       *
               *           SCF CONVERGED AFTER  10 CYCLES          *
               *****************************************************

Recomputing exchange energy using gridx3       ... done (    0.056 sec)
Old exchange energy                            :     -1.791736873 Eh
New exchange energy                            :     -1.791694663 Eh
Exchange energy change after final integration :      0.000042211 Eh
Total energy after final integration           :    -76.335230273 Eh

SMD CDS free energy correction energy :                 1.44927     Kcal/mol
Total Energy after SMD CDS correction =               -76.332920707 Eh
             **** ENERGY FILE WAS UPDATED (water.en.tmp) ****

----------------
TOTAL SCF ENERGY
----------------

Total Energy       :        -76.33292070695327 Eh           -2077.12437 eV

Components:
Nuclear Repulsion  :          9.11286213981824 Eh             247.97359 eV
Electronic Energy  :        -85.43200537714571 Eh           -2324.72305 eV
One Electron Energy:       -123.06209110061025 Eh           -3348.68974 eV
Two Electron Energy:         37.63008572346453 Eh            1023.96669 eV
CPCM Dielectric    :         -0.01612924659271 Eh              -0.43890 eV
SMD CDS (Gcds)     :          0.00230956608299 Eh               0.06285 eV
```

ORCA 也提供 SMD18 模型 {cite}`engelageSMD18`。该模型改进了溴和碘的半径，即 C-PCM 部分构建空腔时采用的半径。研究表明，SMD18 能够准确描述溶液中的卤键相互作用。可在简单输入行中使用 `SMD18` 关键词调用：

```orca
! SMD(solvent) SMD18
```

也可通过 `%cpcm` 块调用：

```orca
%cpcm
  SMD18 true  # default = false
end
```

**[注意：]{.underline}**

-   用 SMD 计算溶剂化自由能时，按式 {eq}`eq_smdg` 计算 $\Delta G_{\mathrm{S}}$ 即可。但须注意，SMD 模型对气相和溶液相采用相同的标准浓度（1 mol/L）。如果采用 1 atm 的气相标准态，那么在将计算所得的 $\Delta G_{\mathrm{S} }$ 与实验值比较之前，须在所算得的 $\Delta G_{\mathrm{S} }$ 上加上 1.89 kcal/mol 的浓度校正项。


```{index} DRACO
```

(sec:essentials.solvationmodels.draco)=
### 连续介质溶剂化的动态半径调整（DRACO）

DRACO 通过动态缩放原有的固定原子球半径来调整溶质空腔，从而改善隐式溶剂化模型的表现，尤其是溶剂化自由能的计算精度 {cite}`Plettdraco2024`。

在这一方案中，原子 $i$ 的原始半径 $r_i$ 按下式缩放：

$$
r_{i\text{scale}} = f_{i\text{scale}}r_i
$$ (eq_dracosc)

缩放因子 $f_{i\text{scale}}$ 由下式确定：

$$
f_{i\text{scale}} = \text{erf}(a_Z(q_{\text{eff},i}-b_Z)) + 1
$$ (eq_dracof)

其中，$q_{\text{eff},i}$ 是有效部分电荷，定义为

$$
q_{\text{eff},i} = q_i + k_Zq_i\text{CN}_i
$$ (eq_dracoq)

其中，$q_i$ 是原子部分电荷。参数 $a_Z$、$b_Z$ 和 $k_Z$ 均随元素而异，$\text{CN}_i$ 为分数配位数。

对于氧原子，还需在 $f_{i\text{scale}}$ 中加入一项取决于 Abraham 氢键酸度（$\alpha$）的校正：

$$
f_{i\text{scale}}^{\text{O}} = f_{i\text{scale}} +c_{\text{O}}(0.43-\alpha)
$$ (eq_dracoo)

其中，参数 $c_{\text{O}}$ 在单独使用 C-PCM 时和在 SMD 中取值不同。式 {eq}`eq_dracoo` 的校正仅用于满足 $\alpha<0.43$ 的溶剂。

DRACO 已针对乙腈、DMSO、甲醇和水完成 C-PCM 和 SMD 参数化。式 {eq}`eq_dracof`、{eq}`eq_dracoq` 和 {eq}`eq_dracoo` 中各元素的参数见 <https://github.com/grimme-lab/DRACO>。

要将 DRACO 与 C-PCM 或 SMD 配合使用，可在简单输入行中指定以下关键词：

```orca
! CPCM(solvent) DRACO
```

或

```orca
! SMD(solvent) DRACO
```

也可通过 `%cpcm` 块启用：

```orca
%cpcm
  DRACO true
end
```

在 ORCA 中，式 {eq}`eq_dracoq` 所需的部分电荷默认用电负性均衡（EEQ）电荷模型计算，即 D4 所用的模型 {cite}`caldeweyher2019`。也可选用电荷扩展 Hückel（CEH）模型 {cite}`grimme2023AOmin`。通过 `%cpcm` 块中的以下设置选择 DRACO 的电荷模型：

```orca
%cpcm
  draco_charges ceh  # default = eeq
end
```

若选用 CEH 电荷，ORCA 须运行 XTB 计算以生成这些电荷。XTB 版本须为 6.7.1 或更高；更早版本不能生成 CEH 电荷（见 {ref}`sec:orcaarchitecture.components.components`）。式 {eq}`eq_dracoq` 中的分数配位数按 GFN2-XTB 计算所述方法求得 {cite}`grimme2019xtb`。


DRACO 可用于单点能计算（支持 CEH 和 EEQ 电荷）和几何优化（支持 EEQ 电荷）{cite}`wittmann2025draco`。目前尚未实现 DRACO 对解析 Hessian 矩阵的贡献，因此计算振动频率时应指定 `numfreq`。DRACO 仅由原生实现提供，MOIST 不支持。

使用 DRACO 时，空腔表面按每个球固定的电荷数离散化，默认每球使用 194 个 Lebedev 点。对于不采用 DRACO 的 C-PCM/SMD 计算，默认使用等点密度方案，见 {ref}`sec:essentials.solvationmodels.gaussian_charge`。固定点数对几何优化尤其重要：DRACO 的空腔球半径在每个优化步都会改变。若默认采用等点密度方案，同一原子的 Lebedev 网格可能在相邻两步发生变化，导致总能量及其梯度不连续。如确需在 DRACO 计算中使用等点密度方案，仍可在 `%cpcm` 块中指定 `DRACOisodens`：

```orca
%cpcm
  dracoisodens true  # default = false
end
```

```{index} openCOSMO-RS
```

(sec:essentials.solvationmodels.opencosmors)=
### OpenCOSMO-RS

ORCA 提供 openCOSMO-RS 接口 {cite}`gerlachcosmors2022,Muellercosmors2025`。openCOSMO-RS 是 COSMO-RS 模型 {cite}`cosmors_1995,cosmors_1998` 的开源实现。该模型广泛用于学术界和工业界的流体相热力学性质预测。

COSMO-RS 的基本思想是将液相中的分子间相互作用描述为相互作用的表面片段的系综。通过对理想导体（$\epsilon = \infty$）中的溶质和溶剂分别进行量子化学计算，得到各表面片段的性质。片段间的相互作用自由能是一组描述符的函数，其中最重要的是屏蔽电荷密度（$\sigma$）。

ORCA 所用 COSMO-RS 模型的完整说明见文献 {cite}`gerlachcosmors2022,Muellercosmors2025`，代码见 <https://github.com/TUHH-TVT>。专为 ORCA 6.0 建立的参数化方案名为 openCOSMO-RS 24a。相应的可执行程序名为 `openCOSMORS`，随 ORCA 6.0 二进制程序一同分发，由 ORCA 在需要时内部调用。

COSMO-RS 是 ORCA 中的一类特殊计算。指定 COSMO-RS 后，ORCA 对溶质和溶剂进行一系列单点能计算，再调用 openCOSMO-RS 可执行程序。计算需要提供溶质和溶剂的几何结构，最终得到溶质在该溶剂中的溶剂化自由能。具体流程如下：

1. 计算气相溶质的单点能。
2. 计算导体（$\epsilon = \infty$）中溶质的单点能。
3. 计算导体（$\epsilon = \infty$）中溶剂的单点能。
4. 调用 openCOSMO-RS 可执行程序进行 COSMO-RS 计算，求得溶剂化性质。

第 1 至第 3 步均为 BP86/def2-TZVPD 水平的 DFT 计算。ORCA 6.0 的 COSMO-RS 参数正是在这一理论水平上标定的。如下文所述，用户可以更换泛函和基组，但不建议这样做。

在第 2 和第 3 步中，为得到光滑的 $\sigma$ 分布曲线，ORCA 会舍弃面积小于 0.01 Å$^2$ 的表面片段。这两步中，构建溶质和溶剂空腔所用的某些元素半径也不同于常规 C-PCM 计算（不使用 COSMO-RS）的默认值。这是因为随附的 openCOSMO-RS 可执行程序采用针对 ORCA 6.0 的专门参数化方案，调整了 COSMO-RS 参数，也调整了 C-PCM 部分若干元素的半径。

第 4 步完成后，ORCA 输出文件将列出溶质在该溶剂中的溶剂化自由能（$\Delta G_{\mathrm{S}}$）。在 ORCA 6.0 中，openCOSMO-RS 的用途仅限于计算 $\Delta G_{\mathrm{S}}$。

(sec:essentials.solvationmodels.usecosmors)=
#### 运行 ORCA/COSMO-RS 计算
ORCA/COSMO-RS 计算由 `%cosmors` 块控制，需要输入溶质和溶剂两种结构。溶质坐标与其他计算一样直接写入输入文件。溶剂结构则有两种提供方式：

1. 从数据库读取溶剂结构。
2. 用单独的文件提供溶剂结构。

采用第一种方式时，可在简单输入行中指定溶剂：

```orca
COSMORS(Solvent)
```

也可通过 `%cosmors` 块指定：

```orca
%cosmors
  solvent "Solvent"
end
```

ORCA 内置的溶剂见 {numref}`table:list-solvents`。例如，计算水分子在乙腈中的溶剂化时，输入文件如下：

```orcainput
!COSMORS(Acetonitrile)
* xyz 0 1
O    0.00000006589375       0.00157184228646       0.00000000004493
H    0.77316868532439      -0.58666889665624      -0.00000000000005
H   -0.77316876182122      -0.58666895650640      -0.00000000000005
*
```

若自行提供溶剂结构（第二种方式），须准备一个扩展名为 **.cosmorsxyz** 的独立文件，并在 `%cosmors` 块中用 `solventfilename` 指定文件名（不含扩展名）。例如，要计算丙酮在水中的溶剂化自由能，ORCA 输入文件可写为：

```orcainput
%cosmors
  solventfilename "water"
end

* xyz 0 1
H    1.99757808828569      0.25022586507917      0.72957579847856
C    1.44666788654273      0.06088176074125     -0.18975506731892
H    1.67115809398389      0.82690156694531     -0.93346420198265
H    1.76410010378270     -0.89580894800398     -0.61702931492419
C   -0.03218812888253     -0.00668250402989      0.08117960952503
O   -0.47126229461002     -0.06383203315654      1.21590571064657
C   -0.93671505604705     -0.00759565576779     -1.12174123739234
H   -0.88761294036774      0.97611724740670     -1.59852429171257
H   -0.58940208311204     -0.73299176093053     -1.85998395179737
H   -1.96332366957567     -0.22151553828368     -0.83026305352213
*
```

溶剂（水）的结构存放在 `water.cosmorsxyz` 文件中：

```orca
3
0 1
O    0.00000006589375       0.00157184228646       0.00000000004493
H    0.77316868532439      -0.58666889665624      -0.00000000000005
H   -0.77316876182122      -0.58666895650640      -0.00000000000005
```
第一行是原子数，第二行给出电荷和自旋多重度。

COSMO-RS 的结果位于 ORCA 输出文件中 `OPENCOSMO-RS CALCULATION` 一行之后。程序首先列出理论水平、溶质和溶剂的信息。对于上述丙酮在水中的算例，输出如下：

```orca
------------------------------------------------------------------------------
                          OPENCOSMO-RS CALCULATION
------------------------------------------------------------------------------

----------------------
GENERAL INFORMATION
----------------------
Calculation method                          ... DFT
Functional                                  ... BP86
Basis set                                   ... DEF2-TZVPD

----------------------
SOLUTE INFORMATION
----------------------
Number of atoms                             ...     10
Total charge                                ...      0
Multiplicity                                ...      1

CARTESIAN COORDINATES (ANGSTROEM)
  H      1.997578    0.250226    0.729576
  C      1.446668    0.060882   -0.189755
  H      1.671158    0.826902   -0.933464
  H      1.764100   -0.895809   -0.617029
  C     -0.032188   -0.006683    0.081180
  O     -0.471262   -0.063832    1.215906
  C     -0.936715   -0.007596   -1.121741
  H     -0.887613    0.976117   -1.598524
  H     -0.589402   -0.732992   -1.859984
  H     -1.963324   -0.221516   -0.830263

----------------------
SOLVENT INFORMATION
----------------------
Solvent name                                ... water
Number of atoms                             ...      3
Total charge                                ...      0
Multiplicity                                ...      1

CARTESIAN COORDINATES (ANGSTROEM)
  O      0.000000    0.001572    0.000000
  H      0.773169   -0.586669   -0.000000
  H     -0.773169   -0.586669   -0.000000
```

随后，ORCA 列出每一步量子化学计算的最终单点能，以及相应 ORCA 输出重定向到的文件：

```orca
----------------------------------------------
Single Point Calculation (solute / gas-phase)
----------------------------------------------
Output single point calculation redirected to >test.solute_vac.lastout

FINAL SINGLE POINT ENERGY (Solute-gas-phase)     -193.233975714789

----------------------------------------------
Single Point Calculation (solute / CPCM)
----------------------------------------------
Output single point calculation redirected to >test.solute_cpcm.lastout

FINAL SINGLE POINT ENERGY (Solute-CPCM)     -193.243987123912

----------------------------------------------
Single Point Calculation (solvent / CPCM)
----------------------------------------------
Output single point calculation redirected to >test.solvent_cpcm.lastout

FINAL SINGLE POINT ENERGY (Solvent-CPCM)      -76.479155022866
```

输出上述信息后，ORCA 调用 openCOSMO-RS 可执行程序，在以下部分列出 $\Delta G_{\mathrm{S}}$：

```orca
----------------------
SOLVATION DATA
----------------------
Reference temperature             :          298.15 K
Free energy of solvation (dGsolv) : -0.006626234385 Eh   -4.158026 kcal/mol

Note: In order to calculate the free energy of the solvated solute (Gsolv),
      one should add the computed dGsolv to the "Final Gibbs free energy"
      (Gvac = H-T*S) of the solute in gas-phase. That is: Gsolv = Gvac +
      dGsolv. Here, the Gvac has been calculated previously after a frequency
      calculation of the solute at a certain level of theory and printed
      in the "THERMOCHEMISTRY" block.
```

如 COSMO-RS 输出的最后一段所述，要得到溶质在指定溶剂中的 Gibbs 自由能，应将算得的 $\Delta G_{\mathrm{S}}$ 加到气相溶质的 `Final Gibbs free energy` 上。

**[注意：]{.underline}** 上述 ORCA/openCOSMO-RS 流程对气相和溶液中的溶质使用同一结构。但随溶质及溶剂种类不同，两种环境中的结构可能相差很大。ORCA 也可以对该流程所需的三个体系分别进行结构优化，即 (1) 气相中的溶质、(2) 导体中的溶质、(3) 导体中的溶剂。为此，须通过 `dftfunc` 指定优化所用的理论水平。该设置通常专用于指定 DFT 泛函，但此处例外，允许附加优化关键词：

```orca
%cosmors
  dftfunc  "BP86 tightopt"
end
```
(sec:essentials.solvationmodels.opencosmors.sigmaprofiles)=
#### 生成 σ 分布曲线

ORCA/openCOSMO-RS 计算的一项重要输出是 σ 分布曲线（$\sigma$-profile），它是分子空腔表面片段所构成的网格上经过平均的屏蔽电荷密度值的直方图。首先，按 Klamt 等人提出的算法 {cite}`cosmors_1998` 对原始 $\sigma^*$ 值进行平均：

$$
\sigma_{i}=\frac{\sum_j\sigma_j^*\frac{r_j^2r_{\mathrm{av}}^2}{r_j^2+r_{\mathrm{av}}^2}\mathrm{exp}\left(-\frac{d_{ij}^2}{r_j^2+r_{\mathrm{av}}^2}\right)}{\sum_j \frac{r_j^2r_{\mathrm{av}}^2}{r_j^2+r_{\mathrm{av}}^2}\mathrm{exp}\left(-\frac{d_{ij}^2}{r_j^2+r_{\mathrm{av}}^2}\right)}
$$ (eq:sigmapav)

其中，$i$ 和 $j$ 为两个表面片段，$r_j$ 为片段半径（按 $r_j^2 = \mathrm{area}_j/\pi$ 计算），$r_{\mathrm{av}}$ 为平均半径，$d_{ij}$ 为片段 $i$ 与 $j$ 之间的距离。算得 $\sigma$ 值后，即可生成相应的直方图。COSMO-RS 领域通常以 $\sigma$ 值为横坐标，以表面积为纵坐标绘制 $\sigma$ 分布曲线。为此，程序采用一阶线性分配法。

ORCA 通过 `%cosmors` 块中的 `sigmaprofile` 控制是否生成 σ 分布曲线（默认为 false）：

```orca
%cosmors
  sigmaprofile true
end
```
 
默认的直方图范围为 -0.03 $e/\mathrm{Å}^2$ 至 0.03 $e/\mathrm{Å}^2$，组距为 0.001 $e/\mathrm{Å}^2$。式 {eq}`eq:sigmapav` 中的 $r_{\mathrm{av}}$ 默认为 0.50 Å，可通过 `%cosmors` 块中的 `rav` 设置。有关修改 $\sigma$ 分布曲线相关参数的更多信息，见 {ref}`sec:essentials.solvationmodels.opencosmors.keywords`。$\sigma$ 分布曲线写入扩展名为 `.sigmap` 的文件。

从 σ 分布曲线可以得到一类重要的量，即 σ 分布矩 $\sigma^l_{\mathrm{mom}}$，其定义为：

$$
\sigma^l_{\mathrm{mom}} = \sum_i^{N_{\mathrm{bin}}}P(\sigma_i)\sigma^l_i
$$ (eq:sigmamom)

其中，$P(\sigma_i)$ 是相应文件中 σ 分布曲线的纵坐标值，具有面积量纲。例如，由定义可直接看出，零阶矩 $\sigma^0_{\mathrm{mom}}$ 就是表面积。这些矩可用于计算化学势等性质。

在 ORCA/openCOSMO-RS 计算中，另一组重要的量是氢键（HB）受体和给体的 σ 分布矩 $\sigma_{\mathrm{HB,acc}}^l$ 和 $\sigma_{\mathrm{HB,don}}^l$。它们从极性的角度表征参与受体或给体相互作用的电荷量，计算式如下：

$$
\sigma^l_{\mathrm{HB,acc}} = \sum_{i,\sigma>\sigma_{\mathrm{HB,thresh}^l}}^{N_{\mathrm{bin}}}P(\sigma_i)(\sigma_i-\sigma_{\mathrm{HB,thresh}^l})
$$ (eq:sigmaHBaccmom)

$$
\sigma^l_{\mathrm{HB,don}} = \sum_{i,\sigma<-\sigma_{\mathrm{HB,thresh}^l}}^{N_{\mathrm{bin}}}P(\sigma_i)(-\sigma_i-\sigma_{\mathrm{HB,thresh}^l})
$$ (eq:sigmaHBdonmom)
其中，$\sigma_{\mathrm{HB,thresh}^1}=0.0085$（$e/\text{Å}^2$）；当 $l>1$ 时，$\sigma_{\mathrm{HB,thresh}^l}=0.006 + 0.002*l$（$e/\text{Å}^2$）。


若要求生成 σ 分布曲线，ORCA 还会在输出文件中列出直至六阶的 σ 分布矩，以及氢键受体和给体各自的前四个矩。相应的输出块如下：

```orca
----------------------
SIGMA PROFILE DATA
----------------------
Bin size (e/Angstroem^2)                    ...     0.001000
Minimum value histogram  (e/Angstroem^2)    ...    -0.030000
Maximum value histogram  (e/Angstroem^2)    ...     0.030000
Threshold for HB moments (e/Angstroem^2)    ...     0.008500

SIGMA MOMENTS                                               SOLUTE                     SOLVENT
0th order moment (Angstroems^2)             ...        42.89774635287134          89.54019530436487
1st order moment (e)                        ...         0.00007908642716          -0.00035225543460
2nd order moment (e^2/Angstroems^2)         ...         0.00605983675702           0.00449100452656
3rd order moment (e^3/Angstroems^4)         ...         0.00000388372397           0.00001761141693
4th order moment (e^4/Angstroems^6)         ...         0.00000120931937           0.00000082237932
5th order moment (e^5/Angstroems^8)         ...         0.00000000177598           0.00000000491858
6th order moment (e^6/Angstroems^10)        ...         0.00000000026904           0.00000000018778

SIGMA HB ACCEPTOR MOMENTS                                   SOLUTE                     SOLVENT
1st order moment (e)                        ...         0.07909715264534           0.06584895550735
2nd order moment (e)                        ...         0.05764863320689           0.04836743588605
3rd order moment (e)                        ...         0.03316106475459           0.02872279477034
4th order moment (e)                        ...         0.01377370094502           0.01311359258203

SIGMA HB DONOR MOMENTS                                      SOLUTE                     SOLVENT
1st order moment (e)                        ...         0.07362137544484           0.03331483253773
2nd order moment (e)                        ...         0.05118730259971           0.02308991433814
3rd order moment (e)                        ...         0.02605644557919           0.01190556623103
4th order moment (e)                        ...         0.00859401748806           0.00383290173174
```

:::{Note}

ORCA 使用的 openCOSMO-RS 24a 参数化方案是用 ORCA v7.0 之前版本中的原生 BP86 泛函建立的 {cite}`Muellercosmors2025`。该泛函的 GGA 相关部分采用 Perdew 和 Wang 重新参数化的 LDA {cite}`perdew1992physb` 来描述局域项，即 `PWLDA`（`LDAOpt C_PWLDA`）。为保持与 openCOSMO-RS 24a 一致，ORCA/openCOSMO-RS 计算仍默认采用这一定义的 BP86；自 v7.0 起，ORCA 其他模块的默认定义已不同。

:::

(sec:essentials.solvationmodels.opencosmors.keywords)=
#### OpenCOSMO-RS 关键词

ORCA 输入文件的 `%cosmors` 块中可设置以下参数：

```orca
%cosmors
  aeff              5.925  # Effective contact area between surface segments (Å^2)
  lnalpha           0.202  # Logarithm of the misfit prefactor
  lnchb             0.166  # Hydrogen bond (HB) strength parameter
  chbt              1.50   # Parameter for the temperature dependence of the HB
  sigmahb           9.61e-3 # HB threshold parameter (e/Å^2)
  rav               0.50   # Radius to average ideal screening charges in Å
  fcorr             2.40   # Parameter adjusted from dielectric screening energies
  ravcorr           1.00   # Additional radius to calculate the misfit energy in Å
  astd              41.624 # Standard surface area (normalization factor) in Å^2
  zcoord            10.0   # Coordination number
  dgsolv_eta       -4.4480 # Offset for the solv. energy calculation
  dgsolv_omegaring  0.2630 # Correction for solv. energy of molecules with rings
  temp              298.15 # Reference temperature in Kelvin
  dftfunc           "BP86" # String for the DFT functional
  dftbas            "def2-TZVPD"  # String for the basis set
  solvent           "THF"  # Solvent from the internal database
  solventfilename   "water" # Name of the .cosmorsxyz solvent file
  orbs_vac          false  # Reuse the gas-phase orbitals for the calculation
                           # involving the solute in a conductor
  sigmaprofile      true   # Print the sigma profile
  sigmapbin         0.001  # Bin size for the sigma profile in e/Å^2
  sigmapmin        -0.03   # Minimum sigma for the sigma profile in e/Å^2
  sigmapmax         0.03   # Maximum sigma for the sigma profile in e/Å^2
  sigmahbthresh     0.0085 # Threshold for sigmaHB 1st moment in e/Å^2
  maxnatomsring     24     # Maximum number of atoms per ring (default is 24)
end
```
不建议更改 COSMO-RS 参数的默认值。

```{index} PTE, PTES
```

(sec:essentials.solvationmodels.cc)=
### 耦合簇方法中的隐式溶剂化

对于采用隐式溶剂化描述的体系，耦合簇拉格朗日函数 $\mathcal{L}$ 写为 {cite}`cammi2009,caricato2011,garcia_neese_cc_cpcm`：

$$
\mathcal{L}(\Lambda,T)=\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T} H_0 \mathrm{e}^T|\psi_0\rangle+\frac{1}{2}\mathbf{\overline{Q}}(\Lambda,T)\cdot\mathbf{\overline{V} }(\Lambda,T)
$$ (eq_lag)

其中，$\psi_0$ 为参考波函数，$H_0$ 为孤立分子的哈密顿量。在 CCSD 中，算符 $T$ 由单激发和双激发定义（$T=T_1+T_2$）；$\Lambda$ 为退激发算符，用拉格朗日乘子表示：

$$
T=T_1+T_2=\sum_{ia}t_a^ia_a^+a_i+\sum_{ijab}t_{ab}^{ij}a_a^+a_b^+a_ja_i
$$ (eq_t)

$$
\Lambda=\sum_{ia}\lambda_i^aa_i^+a_a+\frac{1}{2}\sum_{ijab}\lambda_{ij}^{ab}a_i^+a_aa_j^+a_b
$$ (eq_mult)

这里，$t_a^i$ 和 $t_{ab}^{ij}$ 分别为波函数的单激发和双激发振幅，$a_i$ 和 $a_a^+$ 分别为标准的费米子湮灭算符和产生算符。用 $i,j,k,\dots$ 表示正则占据轨道，$a,b,c,\dots$ 表示虚轨道，$p,q,r\dots$ 表示一般轨道指标。

$\mathbf{\overline{Q} }$ 和 $\mathbf{\overline{V} }$ 分别是 C-PCM 算符 $\mathbf{Q}$ 和 $\mathbf{V}$ 的耦合簇期望值；这两个算符分别对应溶剂化电荷向量及各电荷位置处的溶质静电势向量。

$$
\mathbf{\overline{Q}}(\Lambda,T)=\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}\mathbf{Q}\mathrm{e}^T|\psi_0\rangle
$$ (eq_qbar1)

$$
\mathbf{\overline{V}}(\Lambda,T)=\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}\mathbf{V}\mathrm{e}^T|\psi_0\rangle
$$ (eq_vqbar1)

引入算符的正规乘积形式，即可改写式 {eq}`eq_lag`：

$$
X_N=X-\langle\psi_0|X|\psi_0\rangle=X-X_0
$$ (eq_normalf)

将上式代入式 {eq}`eq_lag`，并利用 $\mathbf{Q}$ 和 $\mathbf{V}$ 之间满足的关系式 {eq}`eq_cpcm`，即可将式 {eq}`eq_lag` 写为

$$
\begin{split}
\mathcal{L}(\Lambda,T)=&\langle\psi_0|H_0|\psi_0\rangle+\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}H_{0N}\mathrm{e}^T|\psi_0\rangle+\frac{1}{2}\mathbf{Q}_0\cdot\mathbf{V}_0+\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)+\frac{1}{2}\mathbf{\overline{Q} }_N(\Lambda,T)\cdot\mathbf{\overline{V} }_N(\Lambda,T)=\\
&=E_0+\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}H_{0N}\mathrm{e}^T|\psi_0\rangle+\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)+\frac{1}{2}\mathbf{\overline{Q} }_N(\Lambda,T)\cdot\mathbf{\overline{V} }_N(\Lambda,T)
\end{split}
$$ (eq_lag2)

其中，$\mathbf{Q}_0$ 和 $\mathbf{V}_0$ 分别是用 $\psi_0$ 波函数计算的 $\mathbf{Q}$ 和 $\mathbf{V}$ 向量，$E_0$ 为参考能量（$E_0=\langle\psi_0|H_0|\psi_0\rangle+\frac{1}{2}\mathbf{Q}_0\cdot\mathbf{V}_0$）。
根据末项 $\frac{1}{2}\mathbf{\overline{Q} }_N(\Lambda,T)\cdot\mathbf{\overline{V} }_N(\Lambda,T)$ 的计算方式，可对式 {eq}`eq_lag2` 采用不同的近似。

ORCA 提供三种 CCSD/CPCM 方案：(i) PTE、(ii) PTE(S) 和 (iii) PTES，默认采用第三种。PTE 是“微扰理论与能量”（perturbation theory and energy）的缩写，S 表示单激发。通过 `CPCMccm` 选择方案。要查看 ORCA 实际使用的 CCSD/C-PCM 方案，可在输出文件的 `ORCA-MATRIX DRIVEN CI` 块中查找以 `CPCM scheme` 开头的行：

```orca
--------------------------------------------------------------------------------
                             ORCA-MATRIX DRIVEN CI
--------------------------------------------------------------------------------

--------------------------------
AUTOMATIC CHOICE OF INCORE LEVEL
--------------------------------

Memory available                           ...   2000.00 MB
Memory needed for S+T                      ...      9.26 MB
Memory needed for J+K                      ...     18.57 MB
Memory needed for DIIS                     ...    129.61 MB
Memory needed for 3-ext                    ...     72.69 MB
Memory needed for 4-ext                    ...    486.14 MB
Memory needed for triples                  ...      0.00 MB
 -> Final InCoreLevel    ... 5

Wavefunction type
-----------------
Correlation treatment                      ...      CCSD
Single excitations                         ... ON
Orbital optimization                       ... OFF
Calculation of Lambda equations            ... ON
Calculation of Brueckner orbitals          ... OFF
Perturbative triple excitations            ... OFF
CPCM scheme                                ... PTE(S)
Calculation of F12 correction              ... OFF
```

以下各节分别介绍 ORCA 支持的 CCSD/C-PCM 方案及其用法。

(sec:essentials.solvationmodels.sec_pte)=
#### PTE 方案

在 PTE（微扰理论能量）方案中，式 {eq}`eq_lag2` 的最后一项取零（该项不依赖于 $\Lambda$ 和 $T$），因此有

$$
\mathcal{L}(\Lambda,T)=E_0+\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}H_{0N}\mathrm{e}^T|\psi_0\rangle+\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)
$$ (eq_pte_lag)

静电势 $\mathbf{\overline{V} }_N$ 可写为：

$$
\mathbf{\overline{V} }_N(\Lambda,T)=\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}\sum_{pq}\mathbf{v}_{pq}\{p^+q\}\mathrm{e}^T|\psi_0\rangle=\sum_{pq}\mathbf{v}_{pq}\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}\{p^+q\}\mathrm{e}^T|\psi_0\rangle=\sum_{pq}\mathbf{v}_{pq}\Gamma_{pq}
$$ (eq_vnlt)

这里使用了正规序算符的二次量子化形式 $\mathbf{V}_N=\sum_{pq}\mathbf{v}_{pq}\{p^+q\}$，其中 $\mathbf{v}_{pq}$ 是溶质静电势在 MO 基下的分量。矩阵 $\Gamma$ 为 CCSD 弛豫单电子密度矩阵。因此，溶剂对 $T$ 振幅方程的贡献来自 $\mathbf{\overline{V} }_N(\Lambda,T)$ 对 $\Lambda$ 振幅的导数（$\mathbf{Q}_0$ 不依赖于拉格朗日乘子）。此处，哈密顿量 $H_{0N}$ 包含一个依赖 Fock 矩阵元的项（$\sum_{pq}f_{pq}\{p^+q\}$），其函数形式与 $\mathbf{V}_N$ 相同。参考态计算中更新 Fock 矩阵时已计入 C-PCM 项，在 AO 基下该项为 $F_{\mu\nu}^{\mathrm{CPCM} }=\mathbf{Q}_0\cdot\mathbf{V}_{\mu\nu}$，因此 $\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)$ 已隐含在式 {eq}`eq_pte_lag` 中。

得到 $T$ 振幅后，总能量 $E$ 按下式计算：

$$
E=E_0+\langle\psi_0|\mathrm{e}^{-T}(H_{0N}+\mathbf{Q}_0\cdot\mathbf{V}_N)\mathrm{e}^T|\psi_0\rangle=E_0+\sum_{ia}F_{ia}t_a^i+\frac{1}{4}\sum_{ijab}\langle ij||ab\rangle\left(t_{ab}^{ij}+2t_a^it_b^j\right)
$$ (eq_ecc_pte)

因此，在 PTE 方案中，C-PCM 一方面通过 $E_0$ 中的 $\frac{1}{2}\mathbf{Q}_0\cdot\mathbf{V}_0$ 项对耦合簇能量作出贡献，另一方面通过 Fock 矩阵元 $F_{ia}$（$F_{ia}=F_{ia}^0+\mathbf{Q}_0\cdot\mathbf{v}_{ia}$）隐式作出贡献。

PTE 方案对应于 `CPCMccm 0`，适用于采用 RHF 或 UHF 参考态的正则 CCSD 和 DLPNO-CCSD。例如，用 PTE 方案对水溶液中的体系进行闭壳层参考态 DLPNO-CCSD 计算时，输入如下：

```orca

! DLPNO-CCSD cc-pVTZ cc-PVTZ/C TightSCF CPCM(Water)

%cpcm
  CPCMccm 0
end

* xyzfile 0 1 water.xyz
```

(sec:essentials.solvationmodels.sec_pte_s)=
#### PTE(S) 方案

在该方案中（S 表示单激发），式 {eq}`eq_lag2` 的最后一项依赖于 $T$ 振幅，但不依赖于 $\Lambda$ 振幅：

$$
\mathcal{L}(\Lambda,T)=E_0+\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}H_{0N}\mathrm{e}^T|\psi_0\rangle+\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)+\frac{1}{2}\mathbf{\overline{Q} }_N(T)\cdot\mathbf{\overline{V} }_N(T)
$$ (eq_pte_s_lag)

与 PTE 方案一样，C-PCM 对 $T$ 振幅方程的贡献来自式 {eq}`eq_pte_s_lag` 中的 $\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)$ 项，该项已隐含在 MO 基下的 Fock 矩阵元中。式 {eq}`eq_pte_s_lag` 的最后一项不依赖于 $\Lambda$ 振幅，因此对 $T$ 振幅方程没有贡献。不过，它通过密度矩阵 $\Gamma$ 的矩阵元 $\gamma_{ai}$ 依赖于 $T$ 振幅：

$$
\gamma_{ai}=t_a^i+\sum_{me}\left(t_{ae}^{im}-t_e^it_a^m\right)\lambda_m^e-\frac{1}{2}\sum_{mnef}\lambda_{mn}^{ef}\left(t_{ef}^{in}t_a^m+t_{af}^{mn}t_e^i\right)
$$ (eq_gai)

因此，该项以下列形式对最终能量 $E$ 作出贡献：

$$
\frac{1}{2}\mathbf{\overline{Q} }_N(T)\cdot\mathbf{\overline{V} }_N(T)=\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)
$$ (eq_pte_s_ec)

由此得到体系总能量的最终表达式：

$$
\begin{split}
E&=E_0+\langle\psi_0|\mathrm{e}^{-T}(H_{0N}+\mathbf{Q}_0\cdot\mathbf{V}_N)\mathrm{e}^T|\psi_0\rangle+\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)=\\
&=E_0+\sum_{ia}F_{ia}t_a^i+\frac{1}{4}\sum_{ijab}\langle ij||ab\rangle\left(t_{ab}^{ij}+2t_a^it_b^j\right)+\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)\end{split}
$$ (eq_ecc_pte_s)

因此，在 PTE(S) 方案中，溶剂化体系的耦合簇能量包含三项 C-PCM 贡献：(1) $E_0$ 中的 $\frac{1}{2}\mathbf{Q}_0\cdot\mathbf{V}_0$ 项；(2) 隐含在 $\sum_{ia}F_{ia}t_a^i$ 中的 $\sum_{ia}\mathbf{Q}_0\cdot\mathbf{v}_{ia}t_a^i$ 项；(3) $\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)$ 项。

在 ORCA 中，该方案适用于以 RHF 或 UHF 为参考态的正则 CCSD 和 DLPNO-CCSD。要启用此方案，请在 `%cpcm` 块中指定 `CPCMccm 1`。

```orca

! DLPNO-CCSD cc-pVTZ cc-PVTZ/C TightSCF CPCM(Water)

%cpcm
  CPCMccm 1
end

* xyzfile 0 1 water.xyz
```

(sec:essentials.solvationmodels.sec_ptes)=
#### PTES 方案

在该方案中，式 {eq}`eq_lag2` 末项中的 $\mathbf{\overline{Q} }_N$ 和 $\mathbf{\overline{V} }_N$ 均依赖于 $T$ 振幅，但只有一个依赖于 $\Lambda$ 振幅：

$$
\mathcal{L}(\Lambda,T)=E_0+\langle\psi_0|(1+\Lambda)\mathrm{e}^TH_{0N}\mathrm{e}^T|\psi_0\rangle+\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)+\frac{1}{2}\mathbf{\overline{Q} }_N(T)\cdot\mathbf{\overline{V} }_N(\Lambda,T)
$$ (eq_lptes)

C-PCM 项以两种方式进入振幅方程：与 PTE 和 PTE(S) 方案一样，通过 Fock 矩阵元隐式进入；同时，也通过 $\frac{1}{2}\mathbf{\overline{Q} }_N(T)\cdot\mathbf{\overline{V} }_N(\Lambda,T)$ 对 $\Lambda$ 的导数显式进入。若将式 {eq}`eq_lptes` 中最后一个 C-PCM 项记作 $\mathcal{L}_{\mathrm{CPCM} }$，则该项对 $T$ 振幅方程的贡献为：

$$
\frac{\partial\mathcal{L}_{\mathrm{CPCM} }}{\partial \lambda_i^a}=\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left[-\sum_jt_a^j\mathbf{v}_{ji}+\sum_bt_b^i\mathbf{v}_{ab}+\mathbf{v}_{ia}+\sum_{bj}\left(t_{ba}^{ji}-t_a^jt_b^i\right)\mathbf{v}_{bj}\right]
$$ (eq_ltesd1)

$$
\frac{\partial\mathcal{L}_{\mathrm{CPCM} }}{\partial \lambda_{ij}^{ab} }=\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left[-\frac{1}{2}\sum_kt_{ab}^{kj}\mathbf{v}_{ki}+\frac{1}{2}\sum_ct_{ac}^{ij}\mathbf{v}_{bc}-\frac{1}{2}\sum_{ck}\left(t_{ab}^{kj}t_c^i+t_{cb}^{ij}t_a^k\right)\mathbf{v}_{ck}\right]
$$ (eq_ltedd)

能量贡献的表达式与 PTE(S) 方案相同，但由于求解 $T$ 振幅的方程与 PTE(S) 略有不同，所得振幅的数值也不同。

$$
\begin{split}
E&=E_0+\langle\psi_0|\mathrm{e}^{-T}(H_{0N}+\mathbf{Q}_0\cdot\mathbf{V}_N)\mathrm{e}^T|\psi_0\rangle+\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)=\\
&=E_0+\sum_{ia}F_{ia}t_a^i+\frac{1}{4}\sum_{ijab}\langle ij||ab\rangle\left(t_{ab}^{ij}+2t_a^it_b^j\right)+\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)\end{split}
$$ (eq_ecc_ptes)

这是 ORCA 默认的 CCSD/C-PCM 方案，适用于以 RHF 或 UHF 为参考态的正则 CCSD 和 DLPNO-CCSD。该方案对应于 `%cpcm` 块中 `CPCMccm` 取 2。由于 PTES 是默认方案，输入中只需指定溶剂即可。

```orca

! DLPNO-CCSD cc-pVTZ cc-PVTZ/C TightSCF CPCM(Water)

* xyz 0 1
O  -0.00000018976103    0.00606010894837    0.00000000004527
H   0.76098169249695   -0.58891312953082   -0.00000000000022
H  -0.76098151333900   -0.58891299029372   -0.00000000000022
*
```

**CCSD/C-PCM 方案的使用说明**：

-   在 PTE(S) 和 PTES 计算中，当 T 振幅方程收敛后，程序会在 `COUPLED CLUSTER ENERGY` 块中输出 C-PCM 对总能量的显式贡献（见式 {eq}`eq_ecc_pte_s` 和 {eq}`eq_ecc_ptes`）。该能量标记为 `C-PCM corr. term`，已经计入相关能 `E(CORR)`。以上面的输入为例，相应输出如下：

    ```orca
    ----------------------
    COUPLED CLUSTER ENERGY
    ----------------------

    E(0)                                       ...    -76.066903687
    E(CORR)(strong-pairs)                      ...     -0.267203798
    E(CORR)(weak-pairs)                        ...     -0.000106106
    E(CORR)(corrected)                         ...     -0.267309904
    C-PCM corr. term (included in E(CORR))     ...     -0.000003158
    E(TOT)                                     ...    -76.334213591
    Singles Norm <S|S>**1/2                    ...      0.017784967
    T1 diagnostic                              ...      0.006287935
    ```

    这一数值仅为 C-PCM 对相关能的部分贡献；C-PCM 还通过 T 振幅对相关能作出隐式贡献。

-   对于 PTE(S) 和 PTES 方案，ORCA 已实现 C-PCM 对 $\Lambda$ 方程的贡献，因此用户可请求计算非弛豫密度。

(sec:essentials.solvationmodels.keyword-list.detailed)=
### `%cpcm` 块的完整关键词列表

可通过 `%cpcm` 块指定的参数和选项如下：

```orca
%cpcm
  epsilon             80.0    # Dielectric constant
  refrac               1.0    # Refractive index
  rsolv                1.3    # Solvent probe radius in Angstroem
                              # (for SES-type cavities)
  rmin                 0.5    # Minimal GEPOL sphere radius in Angstroem
  pmin                 0.1    # Minimal distance between two surface points
                              # in Angstroem
  fepstype            cpcm    # Epsilon function type: cpcm, cosmo
  xfeps                0.0    # X parameter for the feps scaling function
  surfacetype vdw_gaussian    # Cavity surface: gepol_ses, gepol_sas
                                                vdw_gaussian, gepol_ses_gaussian
  ndiv                   5    # Maximum depth for recursive sphere generation
  num_leb              302    # Lebedev points for the Gaussian charge scheme
  radius[N]            1.3    # Atomic radius for atomic number N in Angstroem
  AtomRadii(N,1.4)            # Atomic radius for the Nth atom in Angstroem
  scale_gauss          1.2    # Scaling factor for the atomic radii in the
                                Gaussian charge scheme
  cut_area             0.0    # Cutoff for the area of a surface segment in a.u.
                                Only valid for the Gaussian charge scheme
  cut_swf             1e-7    # Cutoff for the switching function
                                Only valid for the Gaussian charge scheme
  thresh_h             5.0    # Threshold for the charge density on a hydrogen
                                atom in charges/Å^2 (isodensity scheme)
  thresh_noth          5.0    # Threshold for the charge density on non-hydrogen
                                atoms in charges/Å^2 (isodensity scheme)
  solvent          "water"    # Solvent name (for C-PCM)
  smd                 true    # Turn on SMD
  smdsolvent     "ethanol"    # Solvent name for SMD
  soln              1.3611    # Index of refraction at optical frequencies at 293 K
  soln25            1.3593    # Index of refraction at optical frequencies at 298 K
  sola                0.37    # Abraham's hydrogen bond acidity
  solb                0.48    # Abraham's hydrogen bond basicity
  solg               31.62    # Relative macroscopic surface tension
  solc                0.00    # Aromaticity, fraction of non-hydrogenic solvent
                              # atoms that are aromatic carbon atoms
  solh                0.00    # Electronegative halogenicity, fraction of
                              # non-hydrogenic solvent atoms that are F, Cl, or Br
  SMD18              false    # Turn on SMD18
  CPCMccm                0    # Coupled-cluster/C-PCM scheme (default = 2)
  cds_cpcm               0    # Use of the GVDW_nel or GSES_nel scheme
                              # (default = 0)
  draco               true    # Turn on DRACO (default = false)
  dracoisodens       false    # Use isodensity scheme for DRACO (default = false)
  draco_charges        ceh    # Charges used within DRACO (default = eeq)
  vopt          v_analytic    # Method to calculate the ESP at the position
                              # of the charges:
                              #   v_analytic (default): via analytic ESP integrals
                              #   v_numeric: via numerical integration
                              #   v_ri: via the RI-density
                              #   v_multipole: via BUPO
 fopt           f_analytic    # Method to calculate the C-PCM contribution to the
                              # Fock or Kohn-Sham matrix:
                              #   f_analytic (default): via the ESP integrals
                              #   f_numeric: via numerical integration
                              #   f_ri: via the RI-density
                              #   f_multipole: via BUPO
end
```

```{index} MOIST, DROP, SvdW-DROP, Isodensity-DROP, CFC-DROP, iSwiG, IEF-PCM, SS(V)PE, LPB, SLIC, 非局域静电作用, DPCM, GSOLV
```

(sec:essentials.solvationmodels.moist)=
## MOIST 溶剂化模型

```{only} html
:::{image} ../../images/moist/moist-light.svg
:class: only-light
:width: 280px
:align: right
:::
:::{image} ../../images/moist/moist-dark.svg
:class: only-dark
:width: 280px
:align: right
:::
```

```{only} latex
:::{image} ../../images/moist/moist-light.svg
:width: 40%
:align: center
:::
```

MOIST（Modular and Open-source Implicit Solvation Toolkit）{cite}`wittmann2026moist` 是 ORCA 7.0 新增的开源隐式溶剂化程序库。
源代码可从 GitHub 获取：[github.com/lukaswittmann/moist](https://github.com/lukaswittmann/moist)。
关于各种空腔和模型的物理基础及推导，详见 [MOIST 文档](https://moist.readthedocs.io/)。
在 MOIST 中可按需组装连续介质模型：选定**一个空腔 $\Gamma$** 和**一组模型分量 $k$**，每个分量贡献一个在该空腔上求得的能量项：

$$
E_\mathrm{model} = \sum_k E_{\mathrm{component},k}[\Gamma, \rho] .
$$ (eq:essentials.solvationmodels.moist.energy)

分量可以是极化连续介质模型（PCM，见 {ref}`sec:essentials.solvationmodels.moist.models`），也可以是压力模型（见 {ref}`sec:essentials.pressuremodels`）。
各分量可以任意组合，并共用同一个空腔。因此，用同一组基本分量即可构造多种模型，例如：

```{only} html
:::{image} ../../images/moist/lego.svg
:width: 250px
:align: right
:::
```

```{only} latex
:::{image} ../../images/moist/lego.svg
:width: 40%
:align: center
:::
```

- 在光滑的 SvdW-DROP 空腔上使用 CPCM，这是 MOIST 的默认组合：`! CPCM(water) SVDW-DROP`。
- 将 IEF-PCM 与外加压力对应的压力–体积功结合：`! IEFPCM(water) PV(10GPa)`。
- 在 Isodensity-DROP 空腔上同时使用 CPCM 和 GOSTSHYP，使静水压力下的空腔以完全变分的方式随电子密度调整：`! CPCM(water) GOSTSHYP(50GPa) ISODENSITY`。

空腔是 MOIST 的主要特色之一（见 {ref}`sec:essentials.solvationmodels.moist.cavities`）。
连续介质模型需要通过空腔将溶质与溶剂分开（{numref}`fig:essentials.solvationmodels.moist.smoothness`a）。
目前广泛采用的范德华（vdW）空腔由原子球的并集构成（图 b）。
在两球相交处，表面出现尖棱和几何奇点：表面法向量不连续，曲率无定义；导体尖棱处的局部电场又会增强，使表面电荷可能出现非物理的偏大值。
此外，具有有限尺寸的溶剂分子无法进入这些狭缝，模型却允许溶剂在此处过于接近溶质。
这些问题均可能降低隐式溶剂化模型的准确性。采用光滑的空腔（图 c）可避免这些问题，其表面没有尖棱、狭缝或尖点。

直到最近，这类光滑空腔（如溶剂排除表面 SES 空腔）仍无法同时提供与能量一致的解析梯度和光滑的势能面（见 {numref}`table:essentials.solvationmodels.overview.cavities`）。
将参考点投影到表面进行离散化（Discretization via Reference-Onto-surface Projection，DROP）的方法现已使二者兼得。
给定解析的空腔形状函数（亦称水平集函数），DROP 可将其表面离散化，使之适用于量子化学计算，同时保留上述性质。
DROP 空腔（如 SvdW-DROP 或 Isodensity-DROP）的表面没有尖棱或狭缝，法向量与曲率处处有定义且光滑。
核发生位移或 SCF 迭代中电子密度变化时，表面点随之连续移动，不会突然出现或消失。
因此，能量及其解析导数均连续，有利于高效的几何优化和稳定的分子动力学模拟。

Isodensity-DROP 是首个具有明确界面、完全可微且光滑的等密度空腔。
该空腔随溶质电子密度自洽调整（见 {ref}`sec:essentials.solvationmodels.moist.cavities.isodensity.applications`）。

MOIST 的所有连续介质模型和压力模型均可与 DROP 空腔或 iSwiG 配合使用。

(fig:essentials.solvationmodels.moist.smoothness)=
:::{subfigure} ABC
:subcaptions: below
:gap: 8px

![(a) 溶剂中的溶质](../../images/moist/drop/mol_solv.*)
![(b) 范德华空腔：原子球的并集，球面相交处存在尖棱，并形成溶剂无法进入的狭缝](../../images/moist/drop/vdw_cav.*)
![(c) 光滑空腔（如 SvdW-DROP）：沿分子轮廓构建，没有尖棱或狭缝](../../images/moist/drop/smooth_cav.*)

同一溶质的范德华空腔与光滑空腔。
:::

:::{admonition} 引用 MOIST
:class: tip
如果您使用了 MOIST，或它对您的工作有所帮助，请引用其论文 {cite}`wittmann2026moist`。
这对我们持续开发 MOIST 很有帮助。
也请引用您实际使用的空腔、算法和模型分量的论文，以认可相应作者的贡献。例如，使用 SvdW-DROP 空腔请引用 DROP 论文 {cite}`wittmann2026drop`，使用 CPCM 请引用 CPCM 论文 {cite}`barone1998,cossi2003cpcm`。
下文各节列出了相关文献；ORCA 也会在输出末尾列出本次计算应引用的完整文献清单。
:::

(sec:essentials.solvationmodels.moist.start)=
### 入门

:::{important}
只有请求 MOIST 专有功能时才会调用 MOIST。具体而言，可在简单输入行中指定以下任一项：

- MOIST 空腔（`SVDW-DROP`、`ISODENSITY`、`CFC-DROP`、`ISWIG`）或 MT 参考表面（`SVDW-MT`、`CFC-MT`）；
- MOIST 连续介质模型（`IEFPCM`、`SSVPE`、`LPB`、`SLIC`、`NONLOCAL`、`DPCM`、`DPCM-ORIGINAL`）；
- 压力模型（`PV`、`GOSTSHYP`）；
- `MOIST`、`FASTMOIST`、`VERYFASTMOIST`、`GSOLV` 或 `SOLVENT(name)`。

在输入文件中加入 `%moist` 块同样会调用 MOIST。
此时，`CPCM(solvent)`、`CPCMC(solvent)` 和 `COSMO(solvent)` 也由 MOIST 处理。
:::

最简单的 MOIST 计算是在默认的 SvdW-DROP 空腔上使用 CPCM：

```orca
! wr2SCAN D4 def2-TZVP CPCM(water) SVDW-DROP Opt

* xyzfile 0 1 molecule.xyz
```

通过相应关键词也可选择其他 MOIST 连续介质模型。默认空腔仍为 SvdW-DROP：

```orca
! wr2SCAN D4 def2-TZVP IEFPCM(water)
```

一般做法是选择**一个空腔**和所需的**连续介质模型**，必要时再加入**压力模型**：

```orca
! wr2SCAN D4 def2-TZVP ISODENSITY IEFPCM(acetonitrile) GOSTSHYP(100GPa)
```

溶剂也可用 `SOLVENT(name)` 单独指定，例如 `! IEFPCM SOLVENT(acetonitrile)`。

所有设置也都可以在 `%moist` 块中指定，详见 {ref}`sec:essentials.solvationmodels.moist.keywords`：

```orca
%moist
  Cavity    isodensity        # svdw (default), isodensity, cfc, iswig, svdw_mt, cfc_mt
  PCMType   iefpcm            # the continuum model
  %solvent
    Name    "acetonitrile"
  end
end
```

原生实现与 MOIST 各有独立的输入方式。
若将 MOIST 与 `SMD`、`DRACO` 或 `%cpcm` 块混用，ORCA 会报错并停止。使用 MOIST 模型时，`Epsilon`、`Num_Leb`、`RadiiSet`、`Radius[Z]` 或 `AtomRadii` 等设置应写在 `%moist` 块中。

(sec:essentials.solvationmodels.moist.start.globalsettings)=
#### 溶剂化的全局设置

MOIST 的默认设置针对常见大小的分子选取，以获得准确结果。
在筛选计算或特大体系中，可以通过下列设置适当降低精度以提高速度，或增加计算开销以减少内存占用。

(sec:essentials.solvationmodels.moist.start.fastmoist)=
##### 降低计算开销（FASTMOIST、VERYFASTMOIST）

使用 r²SCAN-3c 或 $\omega$B97X-3c 等高效组合方法进行筛选时，通常希望溶剂化部分的开销尽可能低，并可接受一定的精度损失。
`FASTMOIST` 为此采用以下设置：

- 使用较小的表面网格 `MOISTGRID0`，每个原子 86 个点（见 {ref}`sec:essentials.solvationmodels.moist.start.grids`）；
- 通过 `WLeb_Prune 4` 剪除权重较小的表面点（见 {ref}`sec:essentials.solvationmodels.moist.cavities.drop`）；
- 在支持的情况下，对静电势积分采用 RI 近似（`ESP ri`，见 {ref}`sec:essentials.solvationmodels.moist.limitations`）。

```orca
! r2SCAN-3c CPCM(water) FASTMOIST
```

`VERYFASTMOIST` 进一步将网格减至每个原子 50 个点，并设置 `WLeb_Prune 5`。
这可进一步提速，精度也会相应降低。

```orca
! r2SCAN-3c CPCM(water) VERYFASTMOIST
```

:::{note}
表面点剪枝（`WLeb_Prune`）仅适用于 DROP 空腔（SvdW-DROP、Isodensity-DROP 和 CFC-DROP）。
因此，下文给出的加速效果和偏差适用于这些空腔。对于其他空腔，只有较小的网格和 `ESP ri` 生效。
:::

:::{flat-table} 17 个分子（4 个中性分子、7 个阴离子和 6 个阳离子）的 $\Delta G_\mathrm{solv}$ 相对于每原子 110 个点且不剪枝的结果的偏差。计算设置为 PBE/def2-SVP、TightSCF、CPCM(water)、SvdW-DROP。相对偏差以 $|\Delta G_\mathrm{solv}|$ 的百分数表示。
:header-rows: 1

* - 设置
  - 表面点数
  - 平均绝对偏差（kcal/mol）
  - 最大偏差（kcal/mol）
  - 平均相对偏差
  - 最大相对偏差
* - `FASTMOIST`
  - 72%
  - 0.11
  - 0.37
  - 0.27%
  - 1.75%
* - `VERYFASTMOIST`
  - 41%
  - 0.44
  - 1.36
  - 0.91%
  - 4.63%
:::

最大相对偏差出现在 $\Delta G_\mathrm{solv}$ 本身较小的体系中。对于离子，使用 `FASTMOIST` 时相对偏差低于 0.3%，使用 `VERYFASTMOIST` 时约为 1% 或更低。

(fig:essentials.solvationmodels.moist.glucagon)=
:::{figure} ../../images/moist/svdw/glucagon.svg
:width: 100%
:align: center

SvdW-DROP 空腔中的胰高血糖素（29 个残基，471 个原子）。图中剖去了空腔前部以显示内部的肽链；表面上的每个小球代表 DROP 离散化的一个表面点。
:::

对胰高血糖素（{numref}`fig:essentials.solvationmodels.moist.glucagon`，29 个残基，471 个原子）的单核计算，`FASTMOIST` 将表面点数减至默认设置的约一半，每轮 SCF 迭代的速度接近翻倍，峰值内存减少 55%；`VERYFASTMOIST` 更快，峰值内存减少 65%：

:::{flat-table} 胰高血糖素（29 个残基，471 个原子）的单核计算耗时。计算设置为 PBE-D4/def2-SVP、CPCM(water)、SvdW-DROP。表中列出每轮 SCF 迭代的耗时、连续介质（PCM）项的总耗时、计算峰值内存以及溶剂化自由能 $\Delta G_\mathrm{solv}$。
:header-rows: 1

* - 设置
  - 表面点数
  - 实际耗时（min）
  - 每轮 SCF 耗时（s）
  - PCM 项耗时（s）
  - 峰值内存（GB）
  - $\Delta G_\mathrm{solv}$ (kcal/mol)
* - 气相
  - –
  - –
  - 388
  - –
  - 3.8
  - –
* - 默认设置
  - 32,645
  - 200
  - 892
  - 5,942
  - 10.5
  - −565.7
* - `FASTMOIST`
  - 16,065
  - 114
  - 454
  - 433
  - 4.7
  - −561.8
* - `VERYFASTMOIST`
  - 8,777
  - 110
  - 437
  - 238
  - 3.7
  - −556.7
:::

采用小网格时，大部分时间用于计算静电势积分，因此选择何种连续介质模型对开销影响很小。
因此，`FASTMOIST`/`VERYFASTMOIST` 可与任意连续介质模型组合，例如用 IEF-PCM 代替 CPCM，而总开销不会显著增加。
无须更改连续介质模型的求解器。默认的迭代求解器配合稠密存储（在 `%pcm` 子块中设置 `Solver iterative` 和 `Storage dense`）已经是最快的选择。

(sec:essentials.solvationmodels.moist.start.large)=
##### 特大体系

默认情况下，连续介质模型用 $N \times N$ 的稠密矩阵存储算符，其中 $N$ 是表面点数。
因此，内存用量随溶质大小呈二次增长。例如，$N = 50\,000$ 时，一个矩阵就占用 20 GB；采用层势的模型（如 IEF-PCM、SS(V)PE）需要多个这样的矩阵。
对于*特别大*的体系，可以改为在迭代求解器的每一轮迭代中重新计算矩阵：

```orca
%moist
  %pcm
    Storage  matrix_free
  end
end
```

这样可消除按平方增长的矩阵存储需求，但由于每轮迭代都要重新计算矩阵元，计算开销会增加。
仅当内存无法容纳稠密矩阵时才应使用此设置。采用较小网格（见 {ref}`sec:essentials.solvationmodels.moist.start.grids`）或通过 `FASTMOIST`/`VERYFASTMOIST` 减少表面点数，计算开销更低。
`Storage matrix_free` 要求使用迭代求解器（默认设置 `Solver iterative`）。

{numref}`tab:essentials.solvationmodels.moist.large.storage` 比较了不同大小的肽在 SCF 计算中的耗时与内存用量。
无矩阵存储的耗时约为稠密存储的两倍，但内存用量始终低于 1 GB。稠密存储的内存用量随表面点数呈二次增长，29,000 个点约需 7 GB。
两种求解方式得到的能量相同。

(tab:essentials.solvationmodels.moist.large.storage)=
:::{flat-table} 含 83 至 503 个原子的肽采用默认稠密存储（`Storage dense`）与 `Storage matrix_free` 时的单核计算耗时和内存用量（PBE-D4/def2-SVP）。
:header-rows: 2

* - {rspan}`1` 原子数
  - {rspan}`1` 表面点数
  - {cspan}`1` 稠密存储
  - {cspan}`1` 无矩阵存储
* - 耗时（min）
  - 内存（GB）
  - 耗时（min）
  - 内存（GB）
* - 83
  - 4,877
  - 0.7
  - 0.3
  - 1.3
  - 0.2
* - 123
  - 7,175
  - 1.5
  - 0.5
  - 2.8
  - 0.2
* - 163
  - 9,473
  - 2.6
  - 0.9
  - 4.9
  - 0.2
* - 203
  - 11,771
  - 4.1
  - 1.3
  - 7.7
  - 0.2
* - 303
  - 17,516
  - 9
  - 2.7
  - 18
  - 0.3
* - 403
  - 23,261
  - 16
  - 4.6
  - 33
  - 0.5
* - 503
  - 29,006
  - 29
  - 7.1
  - 57
  - 0.7
:::

(sec:essentials.solvationmodels.moist.start.grids)=
#### 表面网格

DROP 和 iSwiG 空腔均用 Lebedev 网格离散化每个原子球。
网格大小默认随计算采用的 ORCA 积分网格（DEFGRID$n$）确定；也可以用 `MOISTGRID` 关键词单独指定，或在 `%moist` 块中用 `Num_Leb` 选择任一受支持的 Lebedev 网格点数。
`Num_Leb` 优先于 `MOISTGRID`，而 `MOISTGRID` 优先于积分网格设置。
构建空腔的开销随 Lebedev 点数线性增加。常用范围为每个原子 110 至 350 个点。

:::{flat-table} DROP 和 iSwiG 空腔的 Lebedev 网格。
:header-rows: 1

* - 积分网格
  - 溶剂化网格
  - 每个原子的 Lebedev 点数
* - –
  - `MOISTGRID0`
  - 86
* - `DefGrid1`
  - `MOISTGRID1`
  - 110
* - `DefGrid2`（默认）
  - `MOISTGRID2`
  - 170
* - `DefGrid3`
  - `MOISTGRID3`
  - 302
* - `REFGRID`
  - `MOISTGRIDREF`
  - 590
:::

行进四面体离散化方法不使用 Lebedev 网格，其网格间距在 `%mt` 子块中设置。

随网格点数增加，$\Delta G_\mathrm{solv}$ 的精度稳步提高（见 {numref}`tab:essentials.solvationmodels.moist.grids.convergence`）。
使用默认的每原子 170 个点时，$\Delta G_\mathrm{solv}$ 相对于收敛值的平均偏差为 0.2 kcal/mol，最大偏差约为 0.6 kcal/mol，即 $\Delta G_\mathrm{solv}$ 的 2%。
若需要高精度溶剂化能，使用 `MOISTGRID3`（每原子 302 个点）可使偏差减半。
对于没有对应 `MOISTGRID` 关键词的点数，可用 `Num_Leb` 设置。

(tab:essentials.solvationmodels.moist.grids.convergence)=
:::{flat-table} 17 个分子（4 个中性分子、7 个阴离子、6 个阳离子）的 $\Delta G_\mathrm{solv}$ 相对于收敛值（每原子 1202 个点）的偏差。计算设置为 PBE/def2-SVP、TightSCF、CPCM(water)、SvdW-DROP，不剪枝。表面点数以相对于默认网格（每原子 170 个点）的比值表示；相对偏差以 $|\Delta G_\mathrm{solv}|$ 的百分数表示。
:header-rows: 1

* - Lebedev 点数
  - 关键词
  - 表面点数
  - 平均绝对偏差（kcal/mol）
  - 最大偏差（kcal/mol）
  - 平均相对偏差
  - 最大相对偏差
* - 50
  - –
  - 0.36
  - 0.80
  - 2.34
  - 1.53%
  - 6.86%
* - 86
  - `MOISTGRID0`
  - 0.56
  - 0.47
  - 1.37
  - 0.91%
  - 4.08%
* - 110
  - `MOISTGRID1`
  - 0.69
  - 0.36
  - 1.04
  - 0.64%
  - 2.36%
* - 146
  - –
  - 0.88
  - 0.24
  - 0.71
  - 0.51%
  - 2.64%
* - 170
  - `MOISTGRID2` (default)
  - 1.00
  - 0.19
  - 0.58
  - 0.40%
  - 1.92%
* - 194
  - –
  - 1.12
  - 0.17
  - 0.51
  - 0.37%
  - 1.93%
* - 302
  - `MOISTGRID3`
  - 1.63
  - 0.10
  - 0.29
  - 0.19%
  - 0.91%
* - 350
  - –
  - 1.85
  - 0.08
  - 0.27
  - 0.16%
  - 0.82%
* - 434
  - –
  - 2.21
  - 0.06
  - 0.17
  - 0.12%
  - 0.54%
* - 590
  - `MOISTGRIDREF`
  - 2.88
  - 0.04
  - 0.11
  - 0.07%
  - 0.30%
:::

(sec:essentials.solvationmodels.moist.start.newjob)=
#### 多步作业中的 MOIST

:::{warning}
使用 `$new_job` 串联计算时，后续作业继承此前作业的全部 MOIST 设置。`! NoCPCM` **不能**关闭 MOIST。
若后续作业无需 MOIST，请使用 `! NOMOIST`；若先前作业还用过原生 CPCM，则应同时关闭两者：

```orca
! wr2SCAN def2-TZVP IEFPCM(water)
* xyzfile 0 1 molecule.xyz

$new_job
! wr2SCAN def2-TZVP NOMOIST NoCPCM
* xyzfile 0 1 molecule.xyz
```
:::

(sec:essentials.solvationmodels.moist.start.compound)=
#### Compound 作业中的 MOIST

:::{warning}
`%compound` 脚本（见 {ref}`sec:workflowsautomation.compound`）的每一步都是独立作业，只读取自身 `New_Step` 与 `Step_End` 之间的输入。
因此，与原生 CPCM 一样，主输入中的 MOIST 关键词和 `%moist` 块*不会*传递给各步作业。
对于每个需要使用 MOIST 的步骤，都须在该步中指定 MOIST 关键词，并按需加入 `%moist` 块：

```orca
%compound
  New_Step
    ! wr2SCAN def2-TZVP IEFPCM(water) ISODENSITY Opt
    %moist
      %drop
        Proj_Level 9
      end
    end
  Step_End
end
* xyzfile 0 1 molecule.xyz
```
:::

有些预定义 Compound 脚本通过变量接收各步的关键词，例如 `semiNumericalPolarizability` 的 `restOfInput`。此时应通过该变量传入 MOIST 关键词，例如 `"MOIST CPCM(water)"`。
预定义的 `! Compound[DFT-SOLVATION-ENERGY]` 始终使用原生 CPCM。要用 MOIST 计算 $\Delta G_\mathrm{solv}$，请使用 `GSOLV`（见 {ref}`sec:essentials.solvationmodels.moist.gsolv`）；该功能不能在 Compound 步骤内使用。

(sec:essentials.solvationmodels.moist.start.native)=
#### 与原生 CPCM 的差异

两种实现使用相同的 CPCM 模型，但默认空腔不同：原生 CPCM 采用 iSwiG，MOIST 采用 SvdW-DROP。
SvdW-DROP 论文 {cite}`wittmann2026drop` 用 90 个结构比较了不同空腔，其中包括中性体系、两性离子、带电体系和人为构造的结构（见 {numref}`table:essentials.solvationmodels.moist.start.native`）。
各空腔所得的溶剂化能十分接近：SvdW-DROP 与 SES 型空腔的差值在 1 kcal/mol 以内；iSwiG 的结果平均更负约 1 kcal/mol，因为其狭缝允许介电介质更接近溶质，连续介质的响应因而更强。
优化后的几何结构也十分接近。SvdW-DROP 和 iSwiG 所得结构之间的均方根偏差（RMSD）平均为 0.05 Å。采用这两种空腔时，所有几何优化均收敛，但 SvdW-DROP 所需步数较少。
势能面不连续的空腔（GePol-SES、行进四面体法）通常需要多得多的优化步数，且常常不能收敛。

:::{tabularcolumns} \Y{0.34}>{\centering\arraybackslash}\Y{0.18}>{\centering\arraybackslash}\Y{0.16}>{\centering\arraybackslash}\Y{0.16}>{\centering\arraybackslash}\Y{0.16}
:::
(table:essentials.solvationmodels.moist.start.native)=
:::{flat-table} 不同空腔下的 CPCM(water) 计算 {cite}`wittmann2026drop`。平均极化能 $\bar{E}_\mathrm{pol}$ 取自 79 个中性或带一个单位电荷的结构（PBE0/def2-SVP）。90 个结构的几何优化从 HF-3c 气相结构出发，在 PBE-D4/def2-SVP 水平进行；表中列出平均步数、最大步数及失败次数（250 步后仍未收敛）。所有空腔均采用原始 COSMO 半径。
:header-rows: 1
:class: centered

* - 空腔
  - $\bar{E}_\mathrm{pol}$ (kcal/mol)
  - 平均步数
  - 最大步数
  - 失败次数
* - SvdW-DROP（MOIST 默认）
  - −26.5
  - 26.1
  - 82
  - 0
* - iSwiG（原生实现默认）
  - −27.7
  - 27.4
  - 99
  - 0
* - GePol-SES
  - −27.2
  - 41.6
  - 234
  - 8
* - CFC，行进四面体法
  - −26.6
  - 55.3
  - 222
  - 33
:::

下文各节将展示光滑空腔的优点：
空腔几何形状更合理，没有狭缝和折角，表面电荷分布均匀（见 {numref}`fig:essentials.solvationmodels.moist.smoothness`），腔外电荷显著减少；势能面光滑，梯度与能量一致；GOSTSHYP 负振幅大幅减少（见 {ref}`sec:essentials.pressuremodels.cavity`）。构建空腔的开销仅略高于 iSwiG，并随原子数近似线性增长。

(sec:essentials.solvationmodels.moist.start.output)=
#### 输出及文件

计算开始时，MOIST 输出所用的空腔及其参数、各模型分量及其设置，以及各原子的半径。
MOIST 会根据 ORCA 输入自动调整部分默认值，例如根据 SCF 收敛标准调整求解器容差。这些设置列在“Defaults adapted to the ORCA input”下。

**示例：在 Isodensity-DROP 空腔上使用 IEF-PCM 和 GOSTSHYP**

```orca
------------------------------------------------------------------------------
                       _   _     _
           _ __ ___   / \ (_)___| |_     Modular and Open-source
          | '_ ` _ \ /   \| / __| __|    Implicit Solvation Toolkit
          | | | | | |     | \__ \ |_
          |_| |_| |_|\___/|_|___/\__|    v1.2.1-alpha (b6ac112)
                                         ORCA integration
------------------------------------------------------------------------------

---------------------
MOIST SOLVATION MODEL
---------------------

Threads (rank 0)            ...            1
ESP integrals               ...        point
Isodensity backend          ...        moist

Defaults adapted to the ORCA input:
  SOLVER_TOL (PCM)          ...      5.0e-10  SCF TolE 1.0e-06   (moist default: 1.0e-08)

Cavity (Isodensity-DROP):
  Level set                 ... Isodensity (internal)

Implicit surface (isodensity):
  Isovalue (rho_iso)        ...         1.00E-03
  Scale                     ...      1000.000000
  AO basis                  ... spherical
  ECP core fill             ... T

DROP Parameters:
  Discretization:
    Number of Leb. points   ...       170
  Tolerance:
    Main tolerance          ...         1.00E-10
  Projection settings:
    Projection level        ...         3 Conditional multi-tangent

Component 1 (IEF-PCM):
  Integral-equation formulation of the polarizable continuum model
  Epsilon                   ...        78.355000
  Solver                    ...         2 Iterative (GMRES)
  Storage                   ...         1 Dense

Component 2 (GOSTSHYP):
  Gaussians On Surface Tesserae To Simulate HYdrostatic Pressure
  Pressure                  ...         3.40E-04 Eh/bohr^3         10.000000 GPa

Radii:
  Scheme                    ... Element-dependent radii
  Type                      ...        GAUSS

    Num    Sym      R (A)   R (bohr)
 ------ ------ ---------- ----------
      1      H     1.3200     2.4944
      6      C     2.0400     3.8550
      7      N     1.8600     3.5149
      8      O     1.8240     3.4469

MOIST setup                 ... done in     0.0s
```

SCF 结束时，`TOTAL SCF ENERGY` 块列出 MOIST 总能量及各分量的贡献：

```orca
----------------
TOTAL SCF ENERGY
----------------

Total Energy       :        -20.93169962473820 Eh            -569.58050 eV

Components:
Nuclear Repulsion  :          0.18247508083714 Eh               4.96540 eV
Electronic Energy  :        -21.13161972965833 Eh            -575.02061 eV
One Electron Energy:        -21.13161972965833 Eh            -575.02061 eV
Two Electron Energy:          0.00000000000000 Eh               0.00000 eV
MOIST Solvation    :          0.01744502408299 Eh               0.47470 eV
   IEF-PCM         :         -0.11621514314901 Eh              -3.16237 eV
   GOSTSHYP        :          0.13366016723200 Eh               3.63708 eV
```

:::{warning}
`MOIST Solvation` 一项不能直接作为最终的溶剂化能。
它表示在分子收敛的电子密度下，各 MOIST 分量的能量之和。
环境也会改变电子密度，而分子为这一密度弛豫付出的能量已包含在电子能中。
溶剂化能是溶液中与气相中体系的总能量之差，即 $\Delta G_\mathrm{solv} = E(\text{solution}) - E(\text{gas})$。使用 `GSOLV` 可在一次作业中完成计算（见 {ref}`sec:essentials.solvationmodels.moist.gsolv`）。
关于溶剂化能各项贡献（包括几何结构弛豫）的详细讨论，见文献 {cite}`wittmann2025solvbench`。

在上述示例中，MOIST 能量为 10.9 kcal/mol，而 $\Delta G_\mathrm{solv}$ 为 20.5 kcal/mol，因为溶质电子密度的变化还贡献了 9.6 kcal/mol。
:::

每个分量分别生成一个按模型命名的 `basename.model` 文件，例如 IEF-PCM 的 `basename.iefpcm` 或 GOSTSHYP 的 `basename.gostshyp`。
文件头列出原子数和表面点数、空腔及模型设置、空腔的体积和面积，以及 MOIST 总能量、该分量的能量和单电子算符的能量。
接着列出各原子的坐标、半径和原子序数。随后每个表面点占一行，列出其位置、面积及相应模型的物理量，例如连续介质模型的静电势和表观表面电荷，或 GOSTSHYP 的压力振幅。
该文件可用于显示空腔及其表面电荷，也可用于逐点分析溶剂化能。

**示例：在 Isodensity-DROP 空腔上使用 IEF-PCM 生成的 `basename.iefpcm` 文件**。此处仅列至第一个表面点。

```orca
13           # Number of atoms
1223         # Number of surface points
13           # MOIST cavity (Isodensity-DROP)
26           # MOIST radii (GAUSS)
3            # Print level

42           # PCM type (IEF-PCM)
    78.355000000     # Epsilon
     0.000000000     # FEps X parameter (CPCM/COSMO)

   641.291607848     # Volume
   413.634525477     # Area

    -0.062138257     # MOIST energy
    -0.115668193     # IEF-PCM energy
    -0.249832296     # One-electron operator energy

#------------------------------------------------------------
# CARTESIAN COORDINATES (A.U.) + RADII (A.U.) + ATOMIC NUMBER
#------------------------------------------------------------
    -3.484787272       3.888546158       0.305001798      3.855041294  6
    -0.914514065       2.709810584      -0.338884588      3.855041294  6
    -3.745437197       3.994503102       2.386270573      2.494438484  1
    -5.033871373       2.731296770      -0.511265406      2.494438484  1
    -3.625496280       5.824476095      -0.495127144      2.494438484  1
     1.202432739       4.323428833       0.708250458      3.855041294  6
     1.420790594       6.516493806       0.025870351      3.446860451  8
     2.876654505       3.367643149       2.373628305      3.446860451  8
    -0.781704113       0.115141013       0.637631392      3.514890592  7
    -1.005069742       0.093446957       2.602644215      2.494438484  1
     0.959168294      -0.695173553       0.166900612      2.494438484  1
    -0.713636177       2.649414937      -2.432039740      2.494438484  1
    -2.206746590      -0.981750521      -0.183379024      2.494438484  1

#------------------------------------------------------------
# SURFACE POINTS (A.U.)    (Hint - charge scaled by FEps)
#   charge = dE/dphi, surface_charge = apparent surface charge q
#------------------------------------------------------------
               X                 Y                 Z              area         potential            charge          Switch_F                xi   atom    surface_charge
    -7.240898409       3.854924240       0.281592760       0.835924530       0.041882381      -0.000337394  0.92554006995938       5.163180623      0      -0.000337753
```

(sec:essentials.solvationmodels.moist.cavities)=
### 空腔

空腔界定溶质与溶剂的分界面，所有模型分量均在该界面上求值。
MOIST 提供两类空腔：

- **DROP 空腔** {cite}`wittmann2026drop`（SvdW-DROP、Isodensity-DROP、CFC-DROP）：将 Lebedev 参考网格投影到光滑的隐式表面上。
  这类空腔没有狭缝，表面光滑且完全可微。
- **iSwiG** {cite}`york_gauss,lange2010`：由原子球构成的切换高斯范德华空腔，是高斯电荷 PCM 的经典选择。

此外，**行进四面体法（MT）**生成的表面（SvdW-MT、CFC-MT）对与 DROP 相同的隐式表面进行三角剖分。
这些表面仅作为单点计算中检验 DROP 表面的参照，不具备完整空腔的全部功能（见 {ref}`sec:essentials.solvationmodels.moist.cavities.mt`）。

:::{tip}
大多数应用可选用 **SvdW-DROP**（默认）或 **Isodensity-DROP**。
SvdW-DROP 仅需原子半径即可构造无狭缝的光滑分子表面；Isodensity-DROP 的表面则随溶质电子密度而变。
二者均给出具有解析梯度的光滑势能面，且均可与所有连续介质模型和压力模型配合使用。
:::

(sec:essentials.solvationmodels.moist.cavities.drop)=
#### DROP 空腔的构造

```{only} html
:::{image} ../../images/moist/drop/drop.svg
:width: 240px
:align: right
:::
```

```{only} latex
:::{image} ../../images/moist/drop/drop.svg
:width: 40%
:align: center
:::
```

将参考点投影至表面进行离散化（DROP）{cite}`wittmann2026drop` 是离散化隐式表面的通用方法。该表面定义为水平集函数（LSF）$S(\mathbf{r})$ 的零水平集。
DROP 从范德华参考空腔出发，用 Lebedev 求积网格离散其原子球（{numref}`fig:essentials.solvationmodels.moist.drop`a）。
接着，将每个参考网格点投影到表面 $S=0$ 上（图 b），再用表面雅可比因子将其求积权重映射为该表面上的积分权重（图 c）。
这样即可在任意表面上实现光滑、可微且准确的数值求积 {cite}`wittmann2026drop`，计算开销与常规 vdW 型空腔相当。
{numref}`fig:essentials.solvationmodels.moist.drop.crown` 以 15-冠-5 为例展示 SvdW-DROP 空腔的构造过程。

```{raw} html
<div>
  <div style="flex: 1 1 0; min-width: 0; text-align: center;">
    <video src="../../_static/reference-cavity.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="参考空腔"></video>
    <p style="margin: 0.25rem 0 0;">(a) 参考空腔：等密度表面（蓝色）和用 Lebedev 网格离散的硬球范德华参考空腔（灰色虚线）</p>
  </div>
  <div style="display: flex; gap: 16px; align-items: flex-start; margin-top: 0.75rem;">
    <div style="flex: 1 1 0; min-width: 0; text-align: center;">
    <video src="../../_static/projection.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="投影"></video>
    <p style="margin: 0.25rem 0 0;">(b) 投影：每个参考求积点投影至距其最近的表面点，表面方程为 <span class="math notranslate nohighlight">\(S = 0\)</span></p>
  </div>
    <div style="flex: 1 1 0; min-width: 0; text-align: center;">
    <video src="../../_static/weight-mapping.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="权重映射"></video>
    <p style="margin: 0.25rem 0 0;">(c) 权重映射：求积权重从参考空腔上的 <span class="math notranslate nohighlight">\(\mathrm{d}A^\circ\)</span> 映射至目标表面上的 <span class="math notranslate nohighlight">\(\mathrm{d}A^\ast\)</span></p>
  </div>
  </div>
</div>
<script>
(() => {
  const videos = [...document.currentScript.previousElementSibling.querySelectorAll("video")];
  const ready = (v) => v.readyState >= 3 ? Promise.resolve()
    : new Promise((r) => v.addEventListener("canplay", r, { once: true }));
  const start = () => videos.forEach((v) => { v.currentTime = 0; v.play().catch(() => {}); });
  let ended = 0;
  videos.forEach((v) => {
    v.loop = false;
    v.pause();
    v.addEventListener("ended", () => { if (++ended === videos.length) { ended = 0; start(); } });
  });
  Promise.all(videos.map(ready)).then(start);
})();
</script>
```

(fig:essentials.solvationmodels.moist.drop)=
:::{subfigure} AAAA|BBCC
:subcaptions: below
:class-grid: d-none

![(a) 参考空腔：等密度表面（蓝色）和用 Lebedev 网格离散的硬球范德华参考空腔（灰色虚线）](../../images/moist/drop/reference-cavity.*)
![(b) 投影：每个参考求积点投影至表面 S = 0 上距其最近的点](../../images/moist/drop/projection.*)
![(c) 权重映射：求积权重从参考空腔上的 dA° 映射至目标表面上的 dA*](../../images/moist/drop/weight-mapping.*)

DROP 空腔的构造过程。
:::

与原子球的并集（vdW 空腔）不同，DROP 表面在两球相接处没有狭缝或尖棱；几何结构改变时，表面点不会突然出现或消失，能量及其解析梯度均连续。
因此 DROP 空腔适用于溶液中的能量计算、几何优化和分子动力学模拟。
对于要求表面法向量和曲率连续的模型，例如 {ref}`IEF-PCM <sec:essentials.solvationmodels.moist.models.iefpcm>`、{ref}`SLIC <sec:essentials.solvationmodels.moist.models.slic>` 和{ref}`非局域模型 <sec:essentials.solvationmodels.moist.models.nonlocal>`，这一点尤其有利。

```{raw} html
<video src="../../_static/drop_15crown5.mp4" style="display: block; width: 60%; margin: 0 auto;" autoplay loop muted playsinline aria-label="15-冠-5 的 DROP 空腔构造"></video>
```

(fig:essentials.solvationmodels.moist.drop.crown)=
:::{figure} ../../images/moist/drop/drop_15crown5.*
:width: 60%
:align: center
:class: d-none

15-冠-5 的 SvdW-DROP 空腔构造动画。
每个表面点从范德华参考空腔（蓝色）上的 Lebedev 点出发，投影到最终的 SvdW 空腔表面（红色）。
:::


各类 DROP 空腔之间只有水平集函数不同：{ref}`SvdW-DROP <sec:essentials.solvationmodels.moist.cavities.svdw>` 和 {ref}`Isodensity-DROP <sec:essentials.solvationmodels.moist.cavities.isodensity>` 采用不同的空腔表面，都由 DROP 进行离散化。
构造过程本身的设置位于 `%moist` 的 `%drop` 子块中，对所有 DROP 空腔均适用（见 {ref}`sec:essentials.solvationmodels.moist.keywords`）。
建议使用默认设置。下文介绍其中最重要的几项。

**投影。**
`Proj_Level` 用于选择将参考点投影到表面的方法：

- `3`（默认）：通过局部搜索投影每个点。对于投影位置可能不唯一的点（如凹陷区域中的点），沿多个切向方向细化搜索。
  推荐在常规情况下使用。
- `9`：先用八叉树搜索覆盖整个表面，再做局部细化。
  此选项计算开销较大，适用于以下难处理的情况：表面上有多个点到参考点的距离几乎相等，局部搜索可能错过最近点。例如，口袋状的深凹区、片段之间的狭颈（如解离过程中形成的狭颈），以及高度对称的结构。
  若几何优化不收敛，或 Isodensity-DROP 的 SCF 计算有收敛困难，设置 `Proj_Level 9` 有时会有帮助。

**容差。**
`Tolerance` 是空腔构造的主容差，DROP 的投影阈值和筛选阈值均由此导出。
它会自动适应 SCF 的能量容差（例如 `TightSCF` 或 `VeryTightSCF`），因此无须显式设定。
若手动指定，通常推荐 $10^{-10}$；对于非常严格的 SCF 或优化设置，推荐 $10^{-12}$。受浮点运算精度限制，取值约为 $10^{-14}$ 或更小时，投影可能无法收敛。

**表面点剪枝。**
DROP 保留所有投影后的参考点，包括大量最终权重很小的点，例如位于凹陷处或原子之间的点。
这些点对表面积分的贡献很小，计算开销却与其他点相同。
高精度表面求积通常需要保留这些点，但忽略它们所引入的误差往往可以忽略，见 {numref}`tab:essentials.solvationmodels.moist.drop.prune`。
对于特大体系，可通过剪除网格点提高计算速度。
`WLeb_Prune` 以光滑方式移除这些点：在切换区间内，Lebedev 权重连续衰减至零；权重低于该区间的点直接移除。
由于权重光滑变化，势能面仍然光滑，梯度也与能量保持一致。
仅 DROP 空腔支持剪枝。
级别越高，切换区间对应的权重越大，移除的点也越多。
默认的 2 级可移除百分之几的点，对结果无可测出的影响。设置 `WLeb_Prune 0` 可关闭剪枝：

(tab:essentials.solvationmodels.moist.drop.prune)=
:::{flat-table} `%drop` 中各 `WLeb_Prune` 级别对应的 Lebedev 权重切换区间、移除的表面点比例及 $\Delta G_\mathrm{solv}$ 相对于不剪枝结果的偏差。测试体系为 17 个分子（4 个中性分子、7 个阴离子、6 个阳离子）；每个原子 110 个点，采用 PBE/def2-SVP、TightSCF、CPCM(water) 和 SvdW-DROP。相对偏差以 $|\Delta G_\mathrm{solv}|$ 的百分数表示。
:header-rows: 1

* - `WLeb_Prune`
  - 切换区间（$a_0^2$）
  - 移除的点占比，平均值（范围）
  - 平均绝对偏差（kcal/mol）
  - 最大偏差（kcal/mol）
  - 平均相对偏差
  - 最大相对偏差
* - 0
  - 关闭
  - 0%
  - 0
  - 0
  - 0%
  - 0%
* - 1
  - $10^{-12}$ 至 $10^{-10}$
  - 0%
  - 0.0000
  - 0.0000
  - 0.00%
  - 0.000%
* - 2（默认）
  - $10^{-10}$ 至 $10^{-8}$
  - 2.2% (0 至 3.5%)
  - 0.0000
  - 0.0000
  - 0.00%
  - 0.000%
* - 3
  - $10^{-8}$ 至 $10^{-6}$
  - 6.5% (3.1 至 9.7%)
  - 0.0000
  - 0.0000
  - 0.00%
  - 0.000%
* - 4
  - $10^{-6}$ 至 $10^{-4}$
  - 12.6% (10.3 至 15.0%)
  - 0.0001
  - 0.0006
  - 0.00%
  - 0.009%
* - 5
  - $10^{-4}$ 至 $10^{-2}$
  - 20.0% (11.0 至 25.2%)
  - 0.0014
  - 0.022
  - 0.01%
  - 0.084%
:::

剪枝级别不超过 4 时，结果几乎不变。
第 5 级会删去权重不可忽略的点，应谨慎使用，例如先在有代表性的体系上检验剪枝的影响。

```orca
%moist
  %drop
    Proj_Level  9        # more robust projection for difficult surfaces
    Tolerance   1e-12    # tighter construction for tight SCF/optimizations
    WLeb_Prune  0        # no pruning of surface points (default: 2)
  end
end
```

(sec:essentials.solvationmodels.moist.cavities.svdw)=
#### SvdW-DROP（默认）

MOIST 默认采用平滑范德华表面（SvdW）{cite}`wittmann2026drop` 构建空腔。
它采用与范德华空腔相同的原子球，并将各球平滑地融合成一个表面，消除直接取并集时在交界处形成的棱边。
在两个或三个球的交界处，平滑融合会增大空腔体积并填平凹隙，效果与构建溶剂排除表面（SES）时使用探针球相似。
各球的融合程度由**平滑参数** $k$ 决定（{numref}`fig:essentials.solvationmodels.moist.svdw.k`）。$k$ 较大时，表面趋近于范德华表面；$k$ 较小时，空腔更平滑。
取默认值 $k = 5.5$ 时，所得空腔相当于用半径约为 1.4 Å 的溶剂探针构建的 SES。
与范德华空腔一样，SvdW-DROP 只需给定原子半径（见 {ref}`sec:essentials.solvationmodels.moist.cavities.radii` 节）。

```{raw} html
<div style="display: flex; gap: 16px; align-items: flex-start;">
  <div style="flex: 1 1 0; min-width: 0; text-align: center;">
    <img src="../../_images/svdw_k_sweep_sketch.png" style="width: 100%;" alt="平滑参数 k">
    <p style="margin: 0.25rem 0 0;">(a) 各原子球（虚线）形成的 SvdW 空腔（黑色）。从左上到右下，<span class="math notranslate nohighlight">\(k\)</span> 逐渐增大。减小 <span class="math notranslate nohighlight">\(k\)</span> 可以填平凹隙，效果类似于在构建 SES（蓝色）时增大探针半径。</p>
  </div>
  <div style="flex: 2 1 0; min-width: 0; text-align: center;">
    <video src="../../_static/svdw-smoothing_animated.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="k 值变化动画"></video>
    <p style="margin: 0.25rem 0 0;">(b) <span class="math notranslate nohighlight">\(k\)</span> 从 8 减至 2（见底部滑块）。<span class="math notranslate nohighlight">\(k\)</span> 较大时，空腔表面紧贴各球并集的边界（灰色）。随着 <span class="math notranslate nohighlight">\(k\)</span> 减小，凹隙逐渐填平，空腔向外扩展。</p>
  </div>
</div>
```

(fig:essentials.solvationmodels.moist.svdw.k)=
:::{subfigure} ABB
:subcaptions: below
:gap: 16px
:class-grid: d-none

![(a) 各原子球（虚线）形成的 SvdW 空腔（黑色）。从左上到右下，k 逐渐增大。减小 k 可以填平凹隙，效果类似于在构建 SES（蓝色）时增大探针半径。](../../images/moist/svdw/svdw_k_sweep_sketch.*)
![(b) k 从 8 减至 2（见底部滑块）。k 较大时，空腔表面紧贴各球并集的边界（灰色）。随着 k 减小，凹隙逐渐填平，空腔向外扩展。](../../images/moist/svdw/svdw-smoothing_animated.*)

对于同一组原子球，取不同平滑参数 $k$ 所得的 SvdW 空腔。
:::

因此，在分子内部，SvdW-DROP 的表现与 SES 相似，表面没有凹隙或尖锐的棱边（{numref}`fig:essentials.solvationmodels.moist.svdw`）。
当分子解离时，该表面平滑地过渡为各碎片的范德华表面，能量及其梯度在整个分离过程中均保持连续。相比之下，SES 会在碎片间逐渐收窄的缝隙中形成奇异尖点。
由于填平了凹隙，SvdW-DROP 围成的体积大于采用相同原子半径构建的范德华空腔（如 iSwiG）。
因此，所得极化能略偏正（负值的绝对值略小）。计算反应能等物理量时，不应混用由这两种空腔得到的结果。

与范德华空腔（iSwiG）和常用的 SES 空腔（GEPOL-SES、CFC）相比，SvdW-DROP 具有以下优点 {cite}`wittmann2026drop`：

- **表面电荷分布平滑。** 棱边处不会出现电荷聚集，腔外电荷比采用范德华空腔时减少 10% 以上。
- **势能面平滑。** 在解离扫描和扭转扫描中，能量及其梯度均连续，而 GEPOL-SES 和 CFC 会出现跳变。
- **几何优化稳健。** 在包含多类体系的测试集中，90 次几何优化全部收敛；使用 GEPOL-SES 和 CFC 时，失败率分别为 8.9% 和 36.7%。
- **压力计算稳健。** 对 S66x8 集进行的 528 次 GOSTSHYP 计算全部收敛；使用范德华空腔时，34.8% 的 SCF 计算未能收敛。
- **计算开销低。** 构建空腔的开销随体系规模线性增长，相对于连续介质模型本身的开销可忽略不计。

```orca
! CPCM(water) SVDW-DROP        # also: SVDW, DROP
```

平滑程度通过 `%drop` 子块中的 `SvdW_Blend_K` 设置。
减小该值可使空腔更平滑，进一步减少腔外电荷。取 `SvdW_Blend_K 4.0` 时，腔外电荷约减少四分之一 {cite}`wittmann2026drop`，这对阴离子或电子密度弥散的体系尤其有用。
增大该值可使表面趋近于范德华表面，例如可借此与采用范德华空腔的结果进行比较。
使用 SvdW-DROP 时，无需更改 DROP 构建算法本身的设置。

```orca
%moist
  %drop
    SvdW_Blend_K  4.5     # smoother cavity than the default 5.5
  end
end
```

(fig:essentials.solvationmodels.moist.svdw)=
:::{subfigure} AA|BC
:subcaptions: below
:gap: 8px

![15-冠-5](../../images/moist/svdw/15-crown-5.*)
![硝基苯](../../images/moist/svdw/nitrobenzene.*)
![三乙胺](../../images/moist/svdw/triethylamine.*)

15-冠-5、硝基苯和三乙胺的范德华空腔（iSwiG，左侧，蓝色）与 SvdW-DROP 空腔（右侧，红色）的表面网格。
SvdW-DROP 消除了范德华空腔中原子球相交处的凹隙与棱边，也消除了 15-冠-5 环内的深凹隙。
:::

(sec:essentials.solvationmodels.moist.cavities.isodensity)=
#### Isodensity-DROP

Isodensity-DROP 空腔 {cite}`wittmann2026isodensitydrop`（也称为 $\rho$-DROP）是首个完全可微且平滑的电子等密度空腔。
它根据溶质的电子密度，将下式的零水平集作为空腔表面：

$$
S(\mathbf{r}) = \alpha\,[\rho_\mathrm{iso} - \rho(\mathbf{r})] ,
$$ (eq:essentials.solvationmodels.moist.cavities.isodensity.levelset)

等密度面的默认密度值为 $\rho_\mathrm{iso} = 10^{-3}$ a.u.（由 `%drop` 中的 `Isodensity_Rho` 设置）。
文献中的常用取值介于 $4\times10^{-4}$ 与 $5\times10^{-3}$ a.u. 之间。超出此范围时，ORCA 会发出警告。
不应更改标度因子 $\alpha = 1/\rho_\mathrm{iso}$。

每次 SCF 迭代均根据当前电子密度重新构建空腔。
因此，空腔形状无需指定半径即可随溶质电子分布调整，并对溶剂和压力作出响应（{numref}`fig:essentials.solvationmodels.moist.isodensity.animations`）。
能量具有完全变分性。每种连续介质模型和压力模型都会将空腔对电子密度的响应计入 Fock 矩阵。

```{raw} html
<div style="display: flex; gap: 16px; align-items: flex-start;">
  <div style="flex: 1 1 0; min-width: 0; text-align: center;">
    <video src="../../_static/drop_cavity_cpcm.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="CPCM 溶剂化"></video>
    <p style="margin: 0.25rem 0 0;">(a) CPCM 溶剂化：开启溶剂极化后，一个原子的电子密度增加，另一个原子的电子密度减少（黄色）。空腔随密度变化，表面点根据感应表面电荷呈现蓝色（负）或红色（正）。</p>
  </div>
  <div style="flex: 1 1 0; min-width: 0; text-align: center;">
    <video src="../../_static/drop_cavity_gostshyp.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="GOSTSHYP 压力"></video>
    <p style="margin: 0.25rem 0 0;">(b) GOSTSHYP 压力：压力沿每个表面点的内法线方向作用（箭头）。各原子的电子密度受压缩的程度不同，空腔随电子密度变化，局部压力升高时表面点由白色变为红色。</p>
  </div>
</div>
<script>
(() => {
  const videos = [...document.currentScript.previousElementSibling.querySelectorAll("video")];
  const ready = (v) => v.readyState >= 3 ? Promise.resolve()
    : new Promise((r) => v.addEventListener("canplay", r, { once: true }));
  const start = () => videos.forEach((v) => { v.currentTime = 0; v.play().catch(() => {}); });
  let ended = 0;
  videos.forEach((v) => {
    v.loop = false;
    v.pause();
    v.addEventListener("ended", () => { if (++ended === videos.length) { ended = 0; start(); } });
  });
  Promise.all(videos.map(ready)).then(start);
})();
</script>
```

(fig:essentials.solvationmodels.moist.isodensity.animations)=
:::{subfigure} AB
:subcaptions: below
:gap: 16px
:class-grid: d-none

![(a) CPCM 溶剂化：开启溶剂极化后，一个原子的电子密度增加，另一个原子的电子密度减少（黄色）。空腔随密度变化，表面点根据感应表面电荷呈现蓝色（负）或红色（正）。](../../images/moist/isodensity/drop_cavity_cpcm.*)
![(b) GOSTSHYP 压力：压力沿每个表面点的内法线方向作用（箭头）。各原子的电子密度受压缩的程度不同，空腔随电子密度变化，局部压力升高时表面点由白色变为红色。](../../images/moist/pressure/drop_cavity_gostshyp.*)

Isodensity-DROP 空腔随电子密度变化的示意图。
:::

{numref}`fig:essentials.solvationmodels.moist.isodensity.scf` 以硝基苯甲酸为例说明了这一过程。每次 SCF 迭代中，空腔随电子密度变化，直至二者同时收敛。

```{raw} html
<div style="display: flex; gap: 16px; align-items: flex-start;">
  <div style="flex: 1 1 0; min-width: 0; text-align: center;">
    <video src="../../_static/nitrobenzoic_acid_cpcm.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="CPCM"></video>
    <p style="margin: 0.25rem 0 0;">(a) CPCM：表面点按感应表面电荷密度着色，蓝色表示负电荷，红色表示正电荷。</p>
  </div>
  <div style="flex: 1 1 0; min-width: 0; text-align: center;">
    <video src="../../_static/nitrobenzoic_acid_gostshyp.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="GOSTSHYP (100 GPa)"></video>
    <p style="margin: 0.25rem 0 0;">(b) 100 GPa 下的 GOSTSHYP：表面点按其对 GOSTSHYP 能量的贡献着色。</p>
  </div>
</div>
<script>
(() => {
  const videos = [...document.currentScript.previousElementSibling.querySelectorAll("video")];
  const ready = (v) => v.readyState >= 3 ? Promise.resolve()
    : new Promise((r) => v.addEventListener("canplay", r, { once: true }));
  const start = () => videos.forEach((v) => { v.currentTime = 0; v.play().catch(() => {}); });
  let ended = 0;
  videos.forEach((v) => {
    v.loop = false;
    v.pause();
    v.addEventListener("ended", () => { if (++ended === videos.length) { ended = 0; start(); } });
  });
  Promise.all(videos.map(ready)).then(start);
})();
</script>
```

(fig:essentials.solvationmodels.moist.isodensity.scf)=
::::{subfigure} AB
:subcaptions: below
:gap: 16px
:class-grid: d-none

:::{image} ../../images/moist/isodensity/nitrobenzoic_acid_cpcm.*
:alt: (a) CPCM：表面点按感应表面电荷密度着色，蓝色表示负电荷，红色表示正电荷。
:width: 100%
:::
:::{image} ../../images/moist/isodensity/nitrobenzoic_acid_gostshyp.*
:alt: (b) 100 GPa 下的 GOSTSHYP：表面点按其对 GOSTSHYP 能量的贡献着色。
:width: 100%
:::

硝基苯甲酸在 SCF 迭代过程中的 Isodensity-DROP 空腔。
::::

等密度空腔具有明确的物理意义，但此前一直缺乏平滑且可微的构建方法。
Isodensity-DROP 是首个完全可微的自洽等密度空腔 {cite}`wittmann2026isodensitydrop`，具有以下特点：

- **平滑且稳健。**
  能量、空腔性质及其梯度均随几何构型平滑变化。SCF 和几何优化的收敛表现与 SvdW-DROP 相似。
- **仅需一个物理参数。**
  空腔的唯一参数是 $\rho_\mathrm{iso}$。
- **腔外电荷较少。**
  这种空腔能以一致的方式包容弥散电子密度。对于由 21 个阴离子组成的测试集，腔外电荷的平均值和最大值比采用范德华空腔时分别降低了 38% 和 33%。对于水分子的弥散 $^1$B$_1$ 激发态，腔外电荷约减少一半。
- **压力计算稳定。**
  在 GOSTSHYP 中，按定义不会出现负振幅，且 SCF 收敛更快。对于 S66x8 集，SCF 迭代次数的中位数为 11，而采用范德华空腔和 SvdW-DROP 空腔时分别为 18 和 15。
- **开销适中。**
  采用筛选后，构建空腔的开销也近似随体系规模线性增长。
  不过，每次 SCF 迭代都要重建空腔，并计算模型的空腔响应，才能得到对 Fock 矩阵的贡献。
  因此，采用等密度空腔的总开销主要取决于模型本身及其对空腔表面的导数的计算开销。

只有在电子密度非常弥散（如带多个负电荷的阴离子），或在压力下拉伸复合物时，收敛才可能出现困难。在这些情况下，电子密度、空腔与模型势之间的耦合很强。

```orca
! CPCM(water) ISODENSITY       # also: ISODENSITY-CAVITY, ISODENSITY-DROP, RHO-DROP
```

:::{tip}
**若采用 Isodensity-DROP 空腔时 SCF 出现振荡或无法收敛**，以下 SCF 设置通常很有帮助：
用 `SlowConv` 或 `VerySlowConv` 增强阻尼（见 {ref}`sec:essentials.scf.convergence` 节），并调低 `DirectResetFreq`，使程序每隔 $n$ 次迭代完整构建一次 Fock 矩阵，其余迭代采用增量更新。设为 `1` 时，每次迭代均完整构建矩阵（见 {ref}`sec:essentials.integralhandling` 节）。
在许多情况下，用 `NoSOSCF` 关闭 SOSCF 也有帮助（见 {ref}`sec:essentials.scf.leanscf.diis.soscf` 节）。
采用这些设置可能需要更多次 SCF 迭代，因此也可提高 SCF 迭代次数上限：

```orca
! CPCM(water) GOSTSHYP(50GPa) ISODENSITY VerySlowConv NoSOSCF

%scf
  DirectResetFreq 1
  MaxIter 250
end
```
:::

使用有效芯势时，原子核附近的赝电子密度可能低于 $\rho_\mathrm{iso}$。
MOIST 会在这些核处添加短程密度，以避免形成内腔，同时保持外表面不变。

(sec:essentials.solvationmodels.moist.cavities.isodensity.applications)=
##### 应用

由固定原子半径构建的空腔，其形状与电子密度无关。
Isodensity-DROP 空腔会随密度改变，这一特性在以下情况下尤为有用。

**对溶剂的响应。**
溶剂使溶质极化，空腔随电子密度的变化而改变（{numref}`fig:essentials.solvationmodels.moist.isodensity.animations` 和 {numref}`fig:essentials.solvationmodels.moist.isodensity.scf`）。
在 SCF 过程中，空腔、电子密度和反应场一同达到自洽。

**弥散电子态。**
激发态和阴离子的电子密度可能比中性分子基态的电子密度更为弥散。
Isodensity-DROP 空腔随电子密度调整（{numref}`fig:essentials.solvationmodels.moist.isodensity.applications`a），从而以一致的方式包容各电子态的密度。
这可能导致定性上不同的结果，见 {cite}`wittmann2026isodensitydrop`。

**采用 GOSTSHYP 的压力模拟。**
以下两个性质使 Isodensity-DROP 成为 GOSTSHYP 的自然选择（见 {ref}`sec:essentials.pressuremodels.cavity` 节）：

- **无负振幅。**
    在等密度面上的每一点，密度均沿外法线方向递减。
    因此，GOSTSHYP 的法向梯度迹 $f_i$ 均为正，每个高斯函数都将电子密度向内推。
- **分子体积随压力变化。**
    当 GOSTSHYP 压缩电子密度时，空腔随之收缩（{numref}`fig:essentials.solvationmodels.moist.isodensity.applications`b）。因此，即使几何构型固定，分子体积也随压力变化。
    与 pV 项联用时，体积功也会作用于电子。
    对于由原子半径构建的空腔，体积仅随几何构型改变。

(fig:essentials.solvationmodels.moist.isodensity.applications)=
:::{subfigure} AABBB
:class-grid: equal-columns
:subcaptions: below
:gap: 16px

![(a) 弥散激发态：水分子在基态 S₀ 和第一激发态 S₁（¹B₁，MOM-ΔSCF）下的空腔（蓝色）。激发态的电子密度更弥散，因而空腔更大。](../../images/moist/isodensity/diffuse_excitation.*)
![(b) 压力：在 1 至 100 GPa 的 GOSTSHYP 压力下，丙氨酸的电子密度受到压缩，空腔随之收缩，分子体积也随之减小。](../../images/moist/isodensity/alanine_pressure.*)

随电子密度变化的 Isodensity-DROP 空腔。
:::

使用 Isodensity-DROP 时，请同时引用 DROP 论文 {cite}`wittmann2026drop` 和 Isodensity-DROP 论文 {cite}`wittmann2026isodensitydrop`。

:::{note}
Isodensity-DROP 空腔与原生 CPCM 的“等密度方案”（见 {ref}`sec:essentials.solvationmodels.gaussian_charge` 节）无关。后者根据表面电荷的目标密度选取各原子球上的 Lebedev 点数。
:::

(sec:essentials.solvationmodels.moist.cavities.cfc)=
#### CFC-DROP

COSMO 精细空腔（CFC）{cite}`klamt2018cfc` 的表面由基于原子半径的赝密度确定。该赝密度由单原子项和原子对项构成，并通过 $-\ln \mathrm{PD}(\mathbf{r})$ 定义水平集。
最初采用移动四面体算法对该表面进行离散化；CFC-DROP 采用 DROP 进行离散化，从而使其可微 {cite}`wittmann2026drop`。

```orca
! CPCM(water) CFC-DROP          # also: CFC, CFCDROP
```

(sec:essentials.solvationmodels.moist.cavities.iswig)=
#### iSwiG

改进的开关高斯（iSwiG）空腔 {cite}`lange2010` 推广了 York 和 Karplus 的高斯表面 {cite}`york_gauss`。
每个原子球均用 Lebedev 网格离散化。各网格点的权重由相邻球的误差函数开关平滑调节，使被其他球覆盖的点的权重连续趋于零。
这就是高斯电荷方案的范德华空腔，也是原生 CPCM 的默认空腔（`surfacetype vdw_gaussian`）。

```orca
! CPCM(water) ISWIG             # also: ISWIG-CAVITY, ISWIG-VDW
```

开关函数值低于截断阈值的点会被移除（阈值由 `%iswig` 子块中的 `Cut_A`、`Cut_F` 设置）。
这些是供专家调整的设置。提高阈值会使势能面不连续。
通常建议使用表面平滑的 SvdW-DROP。

(sec:essentials.solvationmodels.moist.cavities.mt)=
#### 移动四面体法（SvdW-MT、CFC-MT）

移动四面体（MT）表面仅提供空腔的部分功能。
该方法对 SvdW 或 CFC 水平集作三角剖分，再将网格划分为面积近似相等的连通面片，每个面片对应一个表面点。
这些表面仅用于在单点计算中复核同一水平集的 DROP 表面，不适于常规生产计算，原因如下：

- 计算速度**远慢于** DROP 空腔。
- 表面**不可微**，因此没有解析梯度。
- **势能面不平滑**。随着原子移动，三角剖分会发生不连续变化，导致能量出现噪声。
  因此数值梯度（`NumGrad`）也不可靠，不应用于几何优化。

此外，这些表面仅可与 CPCM、COSMO 和压力模型联用，因为其他连续介质模型还需要表面曲率。
相应参数在 `%mt` 子块中设置。
对于其他用途，请使用 DROP 空腔。ORCA 会相应地发出警告。

```orca
! CPCM(water) SVDW-MT           # also: MT, SVDWMT; CFC-MT, CFCMT
```

(sec:essentials.solvationmodels.moist.cavities.radii)=
#### 原子半径

除 Isodensity-DROP 外，所有空腔均由原子半径构建。Isodensity-DROP 也使用原子半径构建其参考空腔。
半径是空腔的属性，因此各模型组件使用相同的半径。
在 `%moist` 中用 `RadiiSet` 选择半径集：

:::{flat-table} MOIST 的半径集（`RadiiSet`）。
:header-rows: 1

* - `RadiiSet`
  - 半径
* - `gauss`
  - 1.2 × Bondi 半径（H 1.32、C 2.04、N 1.86、O 1.824 Å），与 ORCA 原生 CPCM 的默认设置相同（默认值）
* - `orca_radii`
  - 原生 CPCM 的半径，按 `Scale_Gauss` 缩放
* - `cpcm_radii`
  - MOIST 的 CPCM 半径集（H 1.30、C 2.00、N 1.83、O 1.72 Å）
* - `cosmo_radii`
  - MOIST 的 COSMO 半径集
* - `smd`
  - SMD 半径
* - `bondi`
  - Bondi 半径
:::

与原生 CPCM 相同，可分别用 `Radius[Z]` 和 `AtomRadii` 修改指定元素或单个原子的半径（单位 Å）：

```orca
%moist
  RadiiSet  gauss
  Radius[8]  1.9     # all oxygen atoms
  AtomRadii(0,2.1)   # atom 0 only
end
```

输出的设置部分列出了各元素的半径（见 {ref}`sec:essentials.solvationmodels.moist.start.output` 节）：

```orca
Radii:
  Scheme                    ... Element-dependent radii
  Type                      ...        GAUSS

    Num    Sym      R (A)   R (bohr)
 ------ ------ ---------- ----------
      1      H     1.3200     2.4944
      6      C     2.0400     3.8550
      7      N     1.8600     3.5149
      8      O     1.8240     3.4469
```

(sec:essentials.solvationmodels.moist.models)=
### 连续介质模型

MOIST 提供八种极化连续介质模型，它们共用同一空腔框架，各模型对空腔几何信息的要求见下文。
各模型均用空腔表面的表观电荷 $\mathbf{q}$ 表示极化溶剂，并由溶质在各表面点产生的静电势 $\mathbf{v}$ 确定这些电荷。SLIC、非局域模型及 DPCM 还需要该势沿外法线方向的导数 $\mathbf{v}_n = \mathbf{n}\cdot\nabla\phi$。
MOIST 按 $E_\mathrm{pol} = \tfrac12\, \mathbf{v}^\mathsf{T} \mathbf{q}$ 计算极化能。SLIC 还可加入静态势项。
该能量对电子密度的导数给出对 Fock 矩阵的贡献，其中计入了表面电荷的响应。对于 Isodensity-DROP，还计入空腔的响应。
**导体模型** CPCM 和 COSMO 求解理想导体的静电问题，再以因子 $f(\varepsilon)$ 缩放结果。
**层势模型** IEF-PCM、SS(V)PE、LPB、SLIC、非局域模型和 DPCM 使用单层算符 $\mathbf{S}$（表面电荷层产生的势）和双层算符 $\mathbf{D}$（表面偶极层产生的势）求解电介质边值问题 {cite}`cances1997iefpcm,mennucci1997ief`。
$\mathbf{D}$ 的对角元取决于空腔曲率，因此这些模型需要表面法向和曲率。所有 DROP 空腔以及 iSwiG 均提供这些量。
选择模型时可参考 {numref}`table:essentials.solvationmodels.moist.models`。
物理原理与推导见 [MOIST 文档](https://moist.readthedocs.io/en/latest/models/components/pcm/index.html)。

(table:essentials.solvationmodels.moist.models)=
:::{flat-table} MOIST 连续介质模型的选择。
:header-rows: 1

* - 应用
  - 模型
  - 物理输入量
* - 常规溶剂化计算的默认选择
  - CPCM, COSMO
  - $\varepsilon$
* - 非极性和弱极性溶剂，此时导体缩放近似的准确度最低
  - IEF-PCM, SS(V)PE
  - $\varepsilon$
* - 存在离子屏蔽效应的电解质溶液
  - LPB
  - $\varepsilon$、离子强度
* - 离子体系，且需要区分阴离子与阳离子的溶剂化行为
  - SLIC
  - $\varepsilon$, $\alpha$, $\beta$, $\gamma$
* - 水等具有局部结构的溶剂，其第一溶剂化层与体相的响应不同
  - 非局域模型（NLE）
  - $\varepsilon$, $\varepsilon_\infty$, $\lambda$
* - 复现最初的介电 PCM 结果
  - DPCM
  - $\varepsilon$
:::

每种模型都需要溶剂的介电常数（见 {ref}`sec:essentials.solvationmodels.moist.solvents` 节）。各模型特有的参数在 `%moist` 中与模型同名的子块内指定（如 `%lpb`、`%slic`、`%nonlocal`），见 {ref}`sec:essentials.solvationmodels.moist.keywords` 节。

:::{warning}
建议每次计算只使用一种连续介质模型。
MOIST 允许同时指定多个连续介质模型，并像处理所有其他组件一样将其能量相加。但每个模型都会单独计入溶剂的静电响应，因而会重复计算溶剂静电作用。

一种连续介质模型与压力模型联用则是预期用法（见 {ref}`sec:essentials.pressuremodels` 章）。
:::

(sec:essentials.solvationmodels.moist.models.conductor)=
#### CPCM 和 COSMO

```{only} html
:::{figure} ../../images/moist/pcm/drop_solvation_cpcm_static.svg
:width: 260px
:figwidth: 260px
:align: right

导体极限下的 CPCM 和 COSMO：溶质的电场线终止于表面电荷（蓝色为负，红色为正），溶剂内的电场为零。当 $\varepsilon$ 为有限值时，需对电荷进行缩放。
:::
```

```{only} latex
:::{figure} ../../images/moist/pcm/drop_solvation_cpcm_static.svg
:width: 30%
:align: center

导体极限下的 CPCM 和 COSMO：溶质的电场线终止于表面电荷（蓝色为负，红色为正），溶剂内的电场为零。当 $\varepsilon$ 为有限值时，需对电荷进行缩放。
:::
```

类导体模型先求出理想导体上的表面电荷。这些电荷产生的电势恰好抵消溶质在表面产生的电势。随后按 $f(\varepsilon)$ 缩放电荷，得到

$$
\mathbf{S} \mathbf{q} = -f(\varepsilon)\, \mathbf{v} ,
$$ (eq:essentials.solvationmodels.moist.models.conductor.charges)

其中

$$
f(\varepsilon) = \frac{\varepsilon-1}{\varepsilon} \;\text{(CPCM)} \quad\text{or}\quad
f(\varepsilon) = \frac{\varepsilon-1}{\varepsilon+\tfrac12} \;\text{(COSMO)} .
$$ (eq:essentials.solvationmodels.moist.models.conductor.scaling)

这两个缩放因子分别对应 CPCM {cite}`barone1998,cossi2003cpcm` 和 COSMO {cite}`klamt1993`。
在 $\varepsilon\to\infty$ 时，上述缩放关系严格成立；介电常数较低时，其准确度最低。
未指定溶剂时，`CPCM` 给出导体极限 $f = 1$。

```orca
! CPCM(water) SVDW-DROP
! COSMO(water) SVDW-DROP       # also: CPCMC
```

MOIST 的 CPCM 与原生 CPCM 采用相同的静电模型，但默认空腔不同（前者采用 SvdW-DROP，后者采用缩放后的范德华球），表面网格也不同，因此所得结果有所差异。

(sec:essentials.solvationmodels.moist.models.iefpcm)=
#### IEF-PCM 和 SS(V)PE

```{only} html
(fig:essentials.solvationmodels.moist.models.iefpcm)=
:::{subfigure} AB
:class-grid: equal-columns
:width: 440px
:align: right
:subcaptions: below
:gap: 16px

![(a) IEF-PCM](../../images/moist/pcm/drop_solvation_ief_static.svg)
![(b) SS(V)PE](../../images/moist/pcm/drop_solvation_ssvpe_static.svg)

IEF-PCM 和 SS(V)PE 均将溶剂视为电介质，并通过表面电荷计入体极化。两者采用同一积分方程，仅离散化方式不同。
:::
```

```{only} latex
:::{subfigure} AB
:subcaptions: below

![(a) IEF-PCM](../../images/moist/pcm/drop_solvation_ief_static.svg){width="61%"}
![(b) SS(V)PE](../../images/moist/pcm/drop_solvation_ssvpe_static.svg){width="61%"}

IEF-PCM 和 SS(V)PE 均将溶剂视为电介质，并通过表面电荷计入体极化。两者采用同一积分方程，仅离散化方式不同。
:::
```

积分方程形式的 PCM（IEF-PCM）{cite}`cances1997iefpcm,mennucci1997ief` 仅利用溶质在空腔表面产生的电势，即可求解介电边值问题，其中溶质的相对介电常数为 1，溶剂的相对介电常数为 $\varepsilon$：

$$
\Bigl[\mathbf{S} - \frac{f}{2\pi}\, \mathbf{D} \mathbf{A} \mathbf{S}\Bigr] \mathbf{q} = -f \Bigl[\mathbf{I} - \frac{1}{2\pi}\, \mathbf{D} \mathbf{A}\Bigr] \mathbf{v} ,
$$ (eq:essentials.solvationmodels.moist.models.iefpcm.charges)

其中

$$
f = \frac{\varepsilon-1}{\varepsilon+1} ,
$$ (eq:essentials.solvationmodels.moist.models.iefpcm.scaling)

式中，$\mathbf{A}$ 是由各面元面积构成的对角矩阵。

若溶质电荷分布完全位于腔内，原积分方程可严格求解这一介电问题；上述矩阵方程则引入了表面离散化误差。
在 $\varepsilon$ 较大时，CPCM 和 COSMO 的导体缩放近似可描述这一响应。
延伸到腔外的那部分电子密度会使溶剂体相极化。
IEF-PCM 将腔外电荷在表面产生的电势计入方程右端，因此通过表面电荷纳入了大部分体极化效应 {cite}`chipman2000ssvpe`。
SS(V)PE {cite}`chipman2000ssvpe` 对同一积分方程采用另一种离散化方式，其系数矩阵为对称化的 IEF-PCM 矩阵 $\mathbf{S} - \tfrac{f}{4\pi}\bigl[\mathbf{D}\mathbf{A}\mathbf{S} + (\mathbf{D}\mathbf{A}\mathbf{S})^\mathsf{T}\bigr]$，而方程右端相同 {cite}`lange2011symmetric`。
在表面网格无限细的极限下，两种模型给出相同结果。
对于低 $\varepsilon$ 溶剂，这两种模型均比导体缩放近似更准确。用法如下：

```orca
! IEFPCM(toluene)              # also: IEF-PCM
! SSVPE(toluene)               # also: SS(V)PE
```

(sec:essentials.solvationmodels.moist.models.lpb)=
#### 线性化 Poisson–Boltzmann 模型（LPB）

```{only} html
:::{figure} ../../images/moist/pcm/drop_solvation_lpb_static.svg
:width: 260px
:figwidth: 260px
:align: right

LPB：电解质中溶解的离子（圆点）作为反离子聚集在带相反电荷的表面区域。除溶剂的介电响应外，这些离子还对溶质产生额外的屏蔽作用。
:::
```

```{only} latex
:::{figure} ../../images/moist/pcm/drop_solvation_lpb_static.svg
:width: 30%
:align: center

LPB：电解质中溶解的离子（圆点）作为反离子聚集在带相反电荷的表面区域。除溶剂的介电响应外，这些离子还对溶质产生额外的屏蔽作用。
:::
```

线性化 Poisson–Boltzmann 模型 {cite}`juffer1991lpb` 描述电解质溶液。
空腔内的电势满足 Poisson 方程。空腔外的溶剂是含可移动离子的电介质，将离子的 Boltzmann 分布线性化后，电势满足 Debye–Hückel 方程 $\nabla^2\phi = \kappa^2\phi$，其衰减的特征长度为 Debye 长度 $1/\kappa$。
MOIST 采用适用于离子溶液的积分方程形式 {cite}`mennucci1997ief,cances1998ionic` 求解该问题，其中溶剂一侧的算符用屏蔽库仑核 $\mathrm{e}^{-\kappa r}/r$ 代替 $1/r$ 构建。
当 $\kappa = 0$ 时，模型退化为 IEF-PCM。
空腔表面同时也是离子可达区域的边界，模型未另设离子排斥层。
与其他线性化 Poisson–Boltzmann 模型一样，此处的线性化适用于稀电解质溶液，且要求表面电势的绝对值远小于 $k_\mathrm{B}T/e$。模型无法描述离子缔合、离子的有限尺寸或反离子层的饱和。

屏蔽作用由 Debye 长度的倒数 $\kappa$ 决定：

$$
\kappa^2 = \frac{2 N_\mathrm{A} e^2\, I}{\varepsilon\,\varepsilon_0\, k_\mathrm{B} T} ,
\qquad I = \tfrac12 \sum_i c_i z_i^2 ,
$$ (eq:essentials.solvationmodels.moist.models.lpb.debye)

其中，$c_i$ 是离子种类 $i$ 的摩尔浓度，$z_i$ 是其电荷数。
在 SI 单位制中，该式中的 $I$ 以 mol/m$^3$ 为单位，所得 $\kappa$ 以 m$^{-1}$ 为单位。ORCA 将以 mol/L 输入的 `Ionic_Strength` 乘以 $10^3$ 进行单位换算。
ORCA 根据 $\kappa$ 和溶剂温度 $I$（默认 298.15 K）计算 $T$，也可直接输入其值，单位为 Å$^{-1}$。
对于 298.15 K 的水，离子强度为 0.15 mol/L（生理盐浓度）时，$\kappa = 0.127$ Å$^{-1}$，对应的 Debye 长度为 7.8 Å；离子强度为 1 mol/L 时，Debye 长度为 3.0 Å。

```orca
! LPB(water)
%moist
  %lpb
    Ionic_Strength  0.15     # mol/L
    Temperature     298.15   # K
    # Kappa         0.127    # 1/Angstrom, instead of the ionic strength
  end
end
```

(sec:essentials.solvationmodels.moist.models.slic)=
#### 溶剂化层界面条件（SLIC）

```{only} html
:::{figure} ../../images/moist/pcm/drop_solvation_slic_static.svg
:width: 260px
:figwidth: 260px
:align: right

SLIC：第一溶剂化层（阴影部分）对溶质正电荷和负电荷的响应不同。
:::
```

```{only} latex
:::{figure} ../../images/moist/pcm/drop_solvation_slic_static.svg
:width: 30%
:align: center

SLIC：第一溶剂化层（阴影部分）对溶质正电荷和负电荷的响应不同。
:::
```

在空腔几何形状固定时，将溶质的全部电荷反号，线性电介质给出的极化能保持不变。
水则更有利于阴离子的溶剂化。对于尺寸相同的阴、阳离子，水分子中的氢原子能更靠近负电荷，而氧原子与正电荷之间的最近距离较大。
溶剂化层界面条件（SLIC）模型 {cite}`bardhan2014slic,molavitabrizi2017slic` 通过以下条件取代标准介电边界条件，以描述这种不对称性：

$$
\bigl[1 - (\varepsilon-1)\, h(E_n)\bigr]\, \partial_n\phi_\mathrm{in}
= \bigl[\varepsilon - (\varepsilon-1)\, h(E_n)\bigr]\, \partial_n\phi_\mathrm{out},
$$ (eq:essentials.solvationmodels.moist.models.slic.boundary)

其中

$$
h(E_n) = \alpha \tanh(\beta E_n - \gamma) + \mu ,
$$ (eq:essentials.solvationmodels.moist.models.slic.switching)

式中，$E_n = -\partial_n\phi_\mathrm{in}$ 为紧邻空腔表面内侧处溶质电荷与表面电荷产生的总电场沿外法线的分量，以原子单位表示。
各参数分别控制振幅（$\alpha$）、陡峭程度（$\beta$，单位为电场单位的倒数）、自变量的平移（$\gamma$）和函数值的偏移（$\mu$）。
当 $\beta$ 非零时，过渡区以 $E_n=\gamma/\beta$ 为中心，$h$ 的取值介于 $\mu-|\alpha|$ 和 $\mu+|\alpha|$ 之间。
默认值 $\mu = \alpha\tanh\gamma$ 保证 $h(0)=0$。若令 $h=0$ 处处成立，则恢复 DPCM。

对于位于球心的电荷，SLIC 将介电屏蔽电荷乘以 $1/[1-(1-1/\varepsilon)h(E_n)]$。当 $h$ 为负时，溶剂化减弱；当 $h$ 为正时，溶剂化增强。
`Phi_Static` 加入 $\phi_\mathrm{static}Q$ 项，即静态空腔电势与溶质净电荷的乘积 {cite}`molavitabrizi2017slic`。
静态空腔电势以 $E_\mathrm{h}/e$ 为单位，使阳离子和阴离子的能量沿相反方向移动。
MOIST 采用 Newton 法求解非线性方程，并要求 $2 f (\mu + |\alpha|) < 1$，其中 $f = (\varepsilon-1)/(\varepsilon+1)$。
与原始模型一样，以上极化能表达式假设 SLIC 的充电响应近似为分段线性 {cite}`bardhan2014slic`。
每一步 SCF 迭代仍须自洽求解非线性表面方程。

`Alpha`、`Beta` 和 `Gamma` 是 `%slic` 中的必填参数；`Mu` 和 `Phi_Static` 为可选参数。
{numref}`table:essentials.solvationmodels.moist.slic` 列出最初为水拟合的参数。拟合目标是显式溶剂自由能，拟合时采用经典点电荷、$\varepsilon=80$，以及用 Lennard-Jones 半径乘以 0.92 后构建的溶剂排除空腔。
Molavi Tabrizi 等人 {cite}`molavitabrizi2017slic` 的补充材料给出了九种溶剂的参数，其中包含静态电势。在 MOIST 中使用前，必须换算其电场单位并转换符号约定。
这些参数根据实验离子溶剂化能拟合，采用以 Shannon–Prewitt 晶体半径构建的 Born 球，与最初拟合时采用的溶剂排除空腔不同。

:::{note}
已发表的 SLIC 参数采用经典电荷及不同的空腔定义拟合而成。
与量子力学电子密度及 DROP 空腔联用时，必须验证这些参数的准确性。定量预测可能需要重新参数化。
:::

(table:essentials.solvationmodels.moist.slic)=
:::{flat-table} Bardhan 和 Knepley 给出的水的 SLIC 参数 {cite}`bardhan2014slic`。原文给出 $\beta = -60$，法向电场以 $e/(4\pi\,\text{Å}^2)$ 为单位；换用电场的原子单位后，该值为 $-60/(4\pi a_0^2) = -17.1$，其中 $a_0 = 0.529$ Å。原文未使用静态电势。
:header-rows: 1

* - 参数
  - 数值
  - 关键词
* - $\alpha$
  - 0.5
  - `Alpha`
* - $\beta$
  - $-17.1$ a.u.$^{-1}$
  - `Beta`
* - $\gamma$
  - $-0.5$
  - `Gamma`
* - $\mu = \alpha\tanh\gamma$
  - $-0.231$（默认值）
  - `Mu`
* - $\phi_\mathrm{static}$
  - 0
  - `Phi_Static`
:::

```orca
! SLIC(water) ISODENSITY
%moist
  %slic
    Alpha   0.5      # the parameters of Bardhan and Knepley for water,
    Beta  -17.1      #   beta converted to inverse atomic units of the field
    Gamma  -0.5
  end
end
```

采用这些参数时，{numref}`table:essentials.solvationmodels.moist.slic.test` 中阳离子的电场朝外，$h$ 为负，溶剂化能的绝对值降至 CPCM 结果的 60–70 %。
阴离子的电场朝内，$h$ 为正，溶剂化能的绝对值增大 20–30 %。

(table:essentials.solvationmodels.moist.slic.test)=
:::{flat-table} SLIC 对正负电荷的不对称响应：分别用 CPCM 和 SLIC 计算的水中溶剂化自由能（kcal/mol）。SLIC 参数见 {numref}`table:essentials.solvationmodels.moist.slic`。计算采用 PBE/def2-SVP、TightSCF 和 Isodensity-DROP。
:header-rows: 1

* - 离子
  - CPCM
  - SLIC
  - SLIC/CPCM
* - Na$^+$
  - $-124.9$
  - $-74.3$
  - 0.60
* - NH$_4^+$
  - $-85.4$
  - $-57.8$
  - 0.68
* - F$^-$
  - $-99.0$
  - $-128.3$
  - 1.30
* - Cl$^-$
  - $-77.6$
  - $-92.7$
  - 1.20
:::

请使用 SvdW-DROP 或 Isodensity-DROP 等平滑空腔。
SLIC 边界条件取决于表面处的法向电场。
在范德华空腔中，两个原子球相交形成向内凹入的接缝。此处边界靠近分子，跨过接缝时表面法向会突变。
在这些位置，依赖电场的边界条件没有物理解。阴离子的情况最为明显，因为其朝内的电场已使 $h$ 接近上界 $\mu+|\alpha|$。
此时 Newton 迭代可能不收敛，也可能收敛到伪解。

(sec:essentials.solvationmodels.moist.models.nonlocal)=
#### 非局域静电模型（NLE）

```{only} html
:::{figure} ../../images/moist/pcm/drop_solvation_nonlocal_static.svg
:width: 260px
:figwidth: 260px
:align: right

NLE：溶剂极化在长度 $\lambda$ 的范围内相关（虚线圆），并从表面向体相逐渐减弱（色带）。
:::
```

```{only} latex
:::{figure} ../../images/moist/pcm/drop_solvation_nonlocal_static.svg
:width: 30%
:align: center

NLE：溶剂极化在长度 $\lambda$ 的范围内相关（虚线圆），并从表面向体相逐渐减弱（色带）。
:::
```

在局域电介质中，一点的极化仅取决于该点的电场。
在水等形成氢键的液体中，相邻分子的取向相互关联，因此一点的极化还取决于周围的电场。
非局域模型 {cite}`hildebrandt2004nonlocal,hildebrandt2007nonlocal` 使用介电响应核 $\varepsilon(\mathbf{r}-\mathbf{r}')$ 和相关长度参数 $\lambda$ 描述这一效应。
对于空间变化快的电场，介电响应趋近于高频介电常数 $\varepsilon_\infty$；对于空间变化缓慢的电场，则趋近于静态介电常数 $\varepsilon$。因此，与介电常数为 $\varepsilon$ 的局域电介质相比，该模型对短程电场的屏蔽较弱。
MOIST 与 NESSie {cite}`kemmer2018nessie` 一样，求解由三个场构成的边界方程组。
对于电荷 $Q$，若其位于半径为 $R$ 的球形空腔中心，且溶质的相对介电常数为 1，则溶剂化能为

$$
E = \frac{Q^2}{2R}\left[\frac1\varepsilon - 1 + \left(\frac{1}{\varepsilon_\infty} - \frac{1}{\varepsilon}\right)\frac{1}{1+\nu}\right],
$$ (eq:essentials.solvationmodels.moist.models.nonlocal.born)

其中

$$
\nu = \sqrt{\varepsilon/\varepsilon_\infty}\;\frac{R}{\lambda} .
$$ (eq:essentials.solvationmodels.moist.models.nonlocal.nu)

在 $\nu\ll1$ 和 $\nu\gg1$ 两种极限下，分别得到以 $\varepsilon_\infty$ 和 $\varepsilon$ 计算的 Born 能。
因此，两种极限之间的过渡长度为 $\lambda\sqrt{\varepsilon_\infty/\varepsilon}$。对于水，取 $\lambda=20$ Å 时，该长度约为 3 Å。
因此，离子的溶剂化作用弱于局域电介质中的情形，且这种差异随离子半径增大而减小。
中性溶质的溶剂化作用可能表现出更大的相对降幅，因为其偶极场和更高阶多极场比离子的单极场衰减得更快；降幅取决于电荷分布和空腔形状。
除 $\varepsilon$ 外，模型还需要 $\varepsilon_\infty$（`Eps_Inf`，默认为溶剂折射率的平方，水为 1.78）和 $\lambda$（`Lambda`，单位为 Å，必填）。这两项均在 `%nonlocal` 中设置。
`Eps_Solute` 是腔内的介电常数。使用量子力学电子密度时应保留默认值 1。
在局域极限 $\varepsilon_\infty = \varepsilon$ 下，若设置 `Eps_Solute 1`，则除表面离散化差异外，模型退化为 IEF-PCM，能量与 $\lambda$ 无关。

对于水，Hildebrandt 等人 {cite}`hildebrandt2004nonlocal` 根据单原子离子的溶剂化能拟合得到 $\lambda = 24.13$ Å。NESSie {cite}`kemmer2018nessie` 对水采用的默认参数为 $\lambda = 20$ Å、$\varepsilon_\infty = 1.8$ 和 $\varepsilon = 78$。
这些参数未经针对中性分子的普适标定。在下文两个中性分子的例子中，它们使极性溶剂化能的绝对值显著降低。
据我们所知，其他溶剂尚无拟合得到的相关长度，此时 $\lambda$ 是模型的自由参数。

```orca
! NONLOCAL(water)   # also: NONLOCAL-PCM
%moist
  %nonlocal
    Lambda  20.0    # correlation length in Angstrom (water: 20-24)
  end
end
```

{numref}`table:essentials.solvationmodels.moist.nonlocal.test` 给出了在 SvdW-DROP 空腔上取 $\lambda = 20$ Å 时的结果。
离子的溶剂化能保留了 IEF-PCM 结果的 65–71 %，而两个中性分子仅保留 36–37 %。
作为比较，在 IEF-PCM 中取 $\varepsilon = \varepsilon_\infty$ 时，离子的相应比例为 44 %，中性分子为 29–31 %。因此，中性分子的非局域结果接近这一极限，而离子的结果约在两个极限的中间。
对于单原子离子，将 SvdW 半径（Na$^+$ 2.72、F$^-$ 1.76、Cl$^-$ 2.10 Å）代入上述球形空腔公式，所得比例与计算值相差仅几个百分点。

(table:essentials.solvationmodels.moist.nonlocal.test)=
:::{flat-table} 非局域屏蔽：采用 IEF-PCM 与非局域模型得到的水中溶剂化自由能（kcal/mol）。非局域模型采用 $\lambda = 20$ Å 和 $\varepsilon_\infty = 1.78$；计算采用 PBE/def2-SVP、TightSCF 和 SvdW-DROP。
:header-rows: 1

* - 溶质
  - IEF-PCM
  - NLE
  - NLE/IEF-PCM
* - Na$^+$
  - $-60.2$
  - $-42.6$
  - 0.71
* - NH$_4^+$
  - $-79.6$
  - $-54.0$
  - 0.68
* - F$^-$
  - $-92.7$
  - $-59.8$
  - 0.65
* - Cl$^-$
  - $-77.2$
  - $-50.5$
  - 0.65
* - 乙酰胺
  - $-9.8$
  - $-3.5$
  - 0.36
* - 硝基苯甲酸
  - $-9.6$
  - $-3.6$
  - 0.37
:::

(sec:essentials.solvationmodels.moist.models.dpcm)=
#### DPCM

介电 PCM（DPCM）{cite}`miertus1981dpcm` 是最初提出的 PCM。
它根据介电边界处法向电场的跃变，即根据溶质电势的法向导数 $\mathbf{v}_n$，确定表面电荷：

$$
\bigl[2\pi \mathbf{I} - f \mathbf{A} \mathbf{D}^\mathsf{T}\bigr] \mathbf{q} = f \mathbf{A}\, \mathbf{v}_n , \qquad f = \frac{\varepsilon-1}{\varepsilon+1} .
$$ (eq:essentials.solvationmodels.moist.models.dpcm.charges)

`DPCM` 求解上述按面积缩放后的方程，`DPCM-ORIGINAL` 求解原始文献中发表的形式：

$$
\bigl[\tfrac{2\pi}{f} \mathbf{A}^{-1} - \mathbf{D}^\mathsf{T}\bigr] \mathbf{q} = \mathbf{v}_n.
$$ (eq:essentials.solvationmodels.moist.models.dpcm.original)

在求解器的收敛精度范围内，两者给出相同的电荷。
DPCM 使用表面处的局域法向电场，忽略了腔外电子密度引起的体极化。IEF-PCM 和 SS(V)PE 则近似计入了这部分贡献。
DPCM 主要供与原始 PCM 比较，不宜用于生产计算。

```orca
! DPCM(water)
! DPCM-ORIGINAL(water)   # also: DPCMORIGINAL
```

(sec:essentials.solvationmodels.moist.models.settings)=
#### 求解器与积分设置

各连续介质模型共用以下三项技术设置。
在几乎所有情况下，默认设置都是最佳选择。

- **求解器**（`Solver`，位于 `%pcm` 子块）求解连续介质模型的线性方程组，得到表面电荷。
  `iterative`（默认）采用带块 Jacobi 预条件器的重启 GMRES，仅需计算矩阵与向量的乘积。
  `dense` 使用 LAPACK 对矩阵作一次分解，开销随表面点数的三次方增长。
  收敛阈值 `Solver_Tol` 随 SCF 能量容差设置（见 {ref}`sec:essentials.solvationmodels.moist.keywords.block` 节）。
- **存储方式**（`Storage`，位于 `%pcm` 子块）决定是否在内存中保留迭代求解器使用的矩阵。
  `dense`（默认）存储这些矩阵；`matrix_free` 在每次迭代时重新计算矩阵元。后者可为超大体系节省内存，但计算开销显著增加（见 {ref}`sec:essentials.solvationmodels.moist.start.large` 节）。
- **静电势积分**（`ESP`，位于 `%moist` 中）决定如何计算溶质在表面点产生的静电势，以及表面电荷对 Fock 矩阵的相应贡献。
  这通常是溶剂化计算中开销最大的步骤。
  - `exact`（默认）使用点电荷积分，精确计算每个表面点的电势。
    在连续介质模型的方程中，表面电荷本身仍采用高斯分布。
  - `ri` 使用 RI-J 辅助基组拟合电子密度，并据此在计算库仑矩阵的同时求取电势（Split-RI-J）。
    该方法较快，与 RI-J 一样会引入较小的密度拟合误差。
    该选项要求使用 RI-J（不与 RIJK、RI-BUPO 或 COSJ 联用）、直接 SCF 以及 RHF 或 UHF 波函数。Isodensity-DROP 空腔、GOSTSHYP、SLIC、非局域模型、DPCM 和 DPCM-ORIGINAL 除电势外还需要其他量，因此无法使用该选项。
    在满足适用条件时，`FASTMOIST` 会启用此选项。
  - `gaussian` 使用高斯函数积分，计算溶质与经高斯展宽的表面电荷之间的相互作用。
    这些积分比 `exact` 的点电荷积分开销更大。两种方法的能量差取决于空腔和网格，因此 `gaussian` 主要用于检验点电势近似。

    ```orca
    %moist
      ESP      ri          # exact (default), ri, gaussian
      %pcm
        Solver iterative   # iterative (default), dense
        Storage dense      # dense (default), matrix_free
      end
    end
    ```

(sec:essentials.solvationmodels.moist.solvents)=
### 溶剂

MOIST 从自身的溶剂表中读取介电常数、折射率及其他溶剂描述符。该表依据 Minnesota Solvation Database {cite}`marenich2012mnsol` 编制。
可用溶剂在 {numref}`table:list-solvents` 的 MOIST 列中标出，也可使用溶剂的常用别名。
MOIST 中丁腈和丙腈的名称分别为 `butyronitrile` 和 `propionitrile`。溶剂表中没有氨，但可在 `%solvent` 子块中自行定义。
可在连续介质模型关键词中指定溶剂，如 `! IEFPCM(water)`，也可用 `! SOLVENT(water)` 一次为所有组件指定溶剂。
使用 `%solvent` 子块（位于 `%moist` 中）可选定溶剂并修改个别描述符：

```orca
%moist
  %solvent
    Name            "water"
    Epsilon         78.36      # static dielectric constant
    Refrac          1.333      # refractive index
    Temperature     298.15     # K
    Ionic_Strength  0.0        # mol/L (LPB)
  end
end
```

对于表中没有的溶剂，仅需通过描述符定义。
与原生 CPCM 一样，单独指定 `! CPCM` 而不指定溶剂时，描述的是导体（$\varepsilon = \infty$）。

(sec:essentials.solvationmodels.moist.gsolv)=
### 溶剂化自由能（GSOLV）

使用 `GSOLV` 关键词可在一次运行中计算溶剂化自由能。
ORCA 将同一输入执行两次：首先在气相中计算，关闭 MOIST（作业名为 `basename_gas`），然后以气相轨道为初猜进行溶液相计算。
最后，程序输出溶剂化自由能 $\Delta G_\mathrm{solv} = E(\text{solution}) - E(\text{gas})$，并将其分解为 MOIST 各组件的能量及溶质的极化能；若使用 `Opt`，还包括溶质的弛豫能。

```orca
! wr2SCAN D4 def2-TZVP CPCM(water) SVDW-DROP GSOLV
```

`GSOLV` 可用于单点计算，也可与 `Opt`（在两相中分别优化几何构型）或 `Opt Freq` 联用。
进行频率计算时，ORCA 还会输出自由能差 $\Delta G_\mathrm{solv}(T)$ 及其电子贡献和热贡献，采用 Ben-Naim 约定（两相取相同的理想气体标准态，不作 1 atm → 1 M 校正）。
溶液相频率采用数值方法计算。
`GSOLV` 无法用于 Compound 脚本；与频率计算联用时必须指定 `Opt`。

在输出末尾，`SOLVATION FREE ENERGY (GSOLV)` 部分汇总两次作业的结果及能量分解：

```orca
-------------------------------------------------------------------------------
SOLVATION FREE ENERGY (GSOLV)
-------------------------------------------------------------------------------
Solvation                      : IEF-PCM + GOSTSHYP, Isodensity-DROP cavity
Solvent                        : WATER
Jobs                           : orca_gas (gas phase), orca (solution)
Geometry                       : input geometry in both phases

                                                   Eh       kcal/mol
E(gas)                                  -20.964420690
E(solution)                             -20.931699626
  moist energy                            0.017445165         10.947
    IEF-PCM                              -0.116215073        -72.926
    GOSTSHYP                              0.133660238         83.873
  solute polarization                     0.015275899          9.586
dGsolv = E(solution) - E(gas)             0.032721064         20.533
-------------------------------------------------------------------------------
```

(sec:essentials.solvationmodels.moist.limitations)=
### 局限与替代方法

以下方法目前尚无法与 MOIST 联用。
ORCA 遇到这些情况会停止计算，并在错误信息中说明替代方案。

- **解析 Hessian 矩阵**：请使用 `NumFreq`（与 `GSOLV` 联用时 ORCA 会自动切换）。
- **MP2、CI 和耦合簇的解析梯度**（也包括双杂化泛函的解析梯度）：请使用 `NumGrad`。
- **弛豫 MP2 密度**、轨道优化 MP2，以及轨道优化耦合簇和 Brueckner 耦合簇。
- **CIS、TD-DFT 和 ROCIS**：尚未实现线性响应溶剂化。
- **解析电响应性质**（极化率、超极化率）：对于 SCF 方法，请使用 `semiNumericalPolarizability` Compound 脚本，并在 `restOfInput` 中指定 MOIST 关键词，例如 `"MOIST CPCM(water)"`。
    `%moist` 块中的设置不会传递到该脚本的各计算步骤（见 {ref}`sec:essentials.solvationmodels.moist.start.compound` 节）。
- **采用 GIAO 的 NMR 屏蔽及其他磁性质**，以及开壳层参考态的 Fermi 接触和自旋偶极自旋–自旋耦合。
- **CASSCF** 及以其为基础的方法（NEVPT2 等）、AUTOCI、MRCI、CIPSI 和多参考 DLPNO 耦合簇。
- **QM/MM**、MM、外部点电荷（`%pointcharges`）、幽灵原子、虚原子、嵌入原子及外部方法（`ExtOpt`）：请使用原生 CPCM。
- **ADFT**、openCOSMO-RS、外部 xtb 程序及 xTB 自身的 ALPB 溶剂化模型。
    原生 xTB 方法（`Native-GFN2-xTB`、`Native-GFN1-xTB`）可以与 MOIST 联用。

此外，使用 MOIST 时，TRAH SCF 求解器会被关闭。
使用 EOM-CC 时，激发态、电离态和电子附着态均采用基态的反应场。
计算溶质电势时，速度较快的 `ESP ri` 选项另有适用条件（见 {ref}`sec:essentials.solvationmodels.moist.models.settings` 节）。

(sec:essentials.solvationmodels.moist.keywords)=
### MOIST 关键词完整列表

(sec:essentials.solvationmodels.moist.keywords.simple)=
#### 简单输入关键词

:::{raw} latex
\begingroup
\let\orcabooktabsstyle\sphinxthistablewithbooktabsstyle
\def\sphinxthistablewithbooktabsstyle{\orcabooktabsstyle
  \def\sphinxhline##1{\ifx##1\sphinxstartmulticolumn\expandafter\sphinxmidrule\fi##1}}
\def\sphinxAtStartPar{\raggedright\arraybackslash\leavevmode\nobreak\hskip0pt\relax}
:::

:::{flat-table} MOIST 的简单输入关键词。可启用 MOIST 的关键词见 {ref}`sec:essentials.solvationmodels.moist.start` 节。`CPCM`、`COSMO` 和 `MOISTGRID` 系列关键词仅在 MOIST 已启用时起作用。
:header-rows: 1
:class: keyword-groups

* - 关键词（别名）
  - 说明
* - {cspan}`1` *空腔*（每个作业选择一种）
* - `SVDW-DROP` (`SVDW`, `DROP`, `SVDWDROP`)
  - SvdW-DROP 空腔（默认）
* - `ISODENSITY` (`ISODENSITY-CAVITY`, `ISODENSITY-DROP`, `RHO-DROP`, `RHODROP`, `ISODENSITYDROP`)
  - Isodensity-DROP 空腔
* - `CFC-DROP` (`CFC`, `CFCDROP`)
  - CFC-DROP 空腔
* - `ISWIG` (`ISWIG-CAVITY`, `ISWIG-VDW`, `ISWIGVDW`)
  - iSwiG 空腔
* - `SVDW-MT` (`MT`, `SVDWMT`), `CFC-MT` (`CFCMT`)
  - 移动四面体法参考表面（仅用于单点计算，不适于生产计算）
* - {cspan}`1` *连续介质模型*（每种模型均可指定溶剂，写作 `MODEL(solvent)`）
* - `CPCM`, `COSMO` (`CPCMC`)
  - CPCM 和 COSMO；启用 MOIST 后由其接管原生 CPCM 的相应计算
* - `IEFPCM` (`IEF-PCM`), `SSVPE` (`SS(V)PE`)
  - IEF-PCM, SS(V)PE
* - `LPB`
  - 线性化 Poisson–Boltzmann 模型
* - `SLIC`
  - 溶剂化层界面条件
* - `NONLOCAL` (`NONLOCAL-PCM`)
  - 非局域静电模型
* - `DPCM`, `DPCM-ORIGINAL` (`DPCMORIGINAL`)
  - 面积缩放形式和原始形式的 DPCM
* - `SOLVENT(name)`
  - 所有组件使用的溶剂
* - {cspan}`1` *压力模型*（见 {ref}`sec:essentials.pressuremodels` 章）
* - `PV(p)`
  - 压力 `p` 下的体积功（单位为 `GPa` 或 `bar`，例如 `PV(1GPa)`）
* - `GOSTSHYP(p)`
  - 压力 `p` 下的 GOSTSHYP 模型（单位为 `GPa` 或 `bar`）
* - {cspan}`1` *其他*
* - `MOISTGRID0`, `MOISTGRID1`, `MOISTGRID2`, `MOISTGRID3`, `MOISTGRIDREF`
  - DROP 和 iSwiG 空腔的 Lebedev 网格，每个原子的点数依次为 86、110、170、302 和 590
* - `FASTMOIST`
  - 用于筛选的快速溶剂化计算：使用 `MOISTGRID0`、`WLeb_Prune 4`，并在适用时使用 `ESP ri`（见 {ref}`sec:essentials.solvationmodels.moist.start.fastmoist` 节）
* - `VERYFASTMOIST`
  - 用于大规模筛选的超快速溶剂化计算：每个原子 50 个点，使用 `WLeb_Prune 5`，并在适用时使用 `ESP ri`（见 {ref}`sec:essentials.solvationmodels.moist.start.fastmoist` 节）
* - `GSOLV`
  - 由气相作业和溶液相作业计算溶剂化自由能（见 {ref}`sec:essentials.solvationmodels.moist.gsolv` 节）
* - `MOIST`
  - 单独启用 MOIST，无需其他 MOIST 关键词
* - `NOMOIST`
  - 从当前作业起关闭 MOIST（`$new_job`）
:::

:::{raw} latex
\endgroup
:::

若未使用 `MOISTGRID` 系列关键词，也未在 `%moist` 中指定 `Num_Leb`，则 Lebedev 网格随积分网格设置。`DefGrid1`、`DefGrid2`（默认）、`DefGrid3` 和 `REFGRID` 对应的点数依次为每个原子 110、170、302 和 590。

(sec:essentials.solvationmodels.moist.keywords.block)=
#### `%moist` 输入块

以下设置均为可选项，所用模型明确标为必填的参数除外。
未指定的参数采用此处列出的 MOIST 默认值。
空腔构建和 PCM 求解器的收敛阈值随 SCF 能量容差调整。对于每一项，ORCA 取 MOIST 默认值与 $\max(10^{-13}, \min(5\times10^{-10}, 10^{-2}\,\mathrm{TolE}))$ 中较严格者。
开关参数（`Do_<model>`、`Do_PV`、`Do_GOSTSHYP`、`Debug`、`Print_Timing`）仅接受 `true` 或 `false`。
每个子块均以 `%name` 开始，并以各自的 `end` 结束。

下文分四部分展示这一输入块。所有关键词和子块均属于同一个 `%moist` 块，可以自由组合。

##### 通用设置

此处设置空腔类型、连续介质模型、溶剂和并行方式。

```orca
%moist
  # --- cavity ---------------------------------------------------------------------
  Cavity       svdw         # svdw (default), isodensity, cfc, iswig, svdw_mt, cfc_mt
  Num_Leb      194          # Lebedev points per atom; default from the grid
  RadiiSet     gauss        # gauss (default), orca_radii, cpcm_radii, cosmo_radii,
                            # smd, bondi, d3
  Scale_Gauss  1.2          # scaling of the radii, with RadiiSet orca_radii only
  Radius[8]    1.9          # radius of element Z in Angstrom
  AtomRadii(0,2.1)          # radius of atom i (counting from 0) in Angstrom

  # --- components -----------------------------------------------------------------
  PCMType      iefpcm       # cpcm, cosmo, iefpcm, ssvpe, lpb, slic, nonlocal,
                            # dpcm, dpcm_original
  Do_CPCM      false        # or switch the models on (true) or off (false)
  Do_COSMO     false
  Do_IEFPCM    true
  Do_SSVPE     false
  Do_LPB       false
  Do_SLIC      false
  Do_NONLOCAL  false
  Do_DPCM      false
  Epsilon      78.36        # dielectric constant, default from the solvent

  # --- parallelization ------------------------------------------------------------
  NThreads     4            # threads of MOIST; default: the cores of the ORCA ranks
                            # set to 1 to disable parallelization 

  %solvent                  # the solvent
    Name           "water"  # any name or alias of the solvent table, or "conductor"
    Epsilon        78.36    # static dielectric constant
    Refrac         1.333    # refractive index
    Temperature    298.15   # K (LPB)
    Ionic_Strength 0.0      # mol/L, 1:1 electrolyte (LPB)
  end
end
```

##### 空腔设置

每种空腔构建方法对应一个子块，其中的设置仅适用于该方法构建的空腔。

```orca
%moist
  %drop                      # the DROP cavities (svdw, cfc, isodensity)
    Tolerance      1e-10     # tolerance of the construction
    Proj_Level     3         # projection: 3 (default) or 9 (difficult cases)
    Proj_MaxIter   150       # iterations of the projection

    WLeb_Prune     2         # 0 (off) to 5: smoothly remove points of small weight

    All_Properties false     # compute all optional surface properties
                             # will only be printed with higher print level

    SvdW_Blend_K   5.5       # SvdW: sharpness of the blend (larger: sharper features)
    SvdW_Blend_1b  1.0       # SvdW: one-body weight
    SvdW_Blend_2b  0.0       # SvdW: two-body weight
    SvdW_Blend_3b  3.0       # SvdW: three-body weight

    CFC_A1         -15.0     # CFC: atomic-term exponent
    CFC_A2         -9.0      # CFC: pair-term exponent
    CFC_C          5.0       # CFC: pair-term coupling
    
    Isodensity_Rho 1e-3      # Isodensity: isovalue in a.u.
    Isodensity_Backend moist # Isodensity: density from MOIST (default) or ORCA
  end

  %mt                        # the marching-tetrahedra cavities (svdw_mt, cfc_mt)
    Spacing        0.2       # bohr, cell size of the mesh
    Target_Area    0.35      # bohr^2, area per surface point
    Area_Tolerance 0.1       # relative tolerance of the patch areas
    Gaussian_Scale 4.9       # initial Gaussian width scale
    Weight_Cutoff  1e-12     # smallest kept switch value
                             # and the SvdW_* and CFC_* settings of %drop
  end

  %iswig                     # the iSwiG cavity
    Cut_F          1e-10     # smallest kept switching value
    Cut_A          0.0       # bohr^2, smallest kept area; replaces Cut_F if > 0
  end
end
```

##### 连续介质模型设置

此处设置溶质电势和求解器，每种模型另有各自的子块。

```orca
%moist
  ESP          exact         # solute potential: exact (default), gaussian, ri

  %pcm                       # the solvers of the continuum models
    Storage        dense     # dense (default) or matrix_free
    Solver         iterative # iterative (GMRES, default) or dense
    Solver_MaxIter 1000
    Solver_Restart 100       # Krylov dimension before a restart
    Solver_Tol     5e-10     # relative residual

    Newton_Tol     1e-10     # SLIC only: nonlinear residual
    Newton_MaxIter 50        # SLIC only: Newton iterations
  end

  %iefpcm                    # one subblock per model: %cpcm, %cosmo, %iefpcm, %ssvpe,
    Epsilon        78.36     # %lpb, %slic, %nonlocal, %dpcm, %dpcm_original;
  end                        # Epsilon for this model only

  %lpb
    Ionic_Strength 0.15      # mol/L; required unless Kappa is given
    Temperature    298.15    # K
    Kappa          0.127     # 1/Angstrom, inverse Debye length; replaces Ionic_Strength
  end

  %slic                      # h(E_n) = alpha tanh(beta E_n - gamma) + mu
    Alpha          0.5       # required; the values are those of Bardhan and
    Beta         -17.1       #   Knepley for water, Beta in inverse atomic
    Gamma         -0.5       #   units of the field
    Mu             ...       # default alpha tanh(gamma)
    Phi_Static     0.0       # Eh/e, adds Phi_Static times the solute charge
  end

  %nonlocal
    Lambda         20.0      # Angstrom, correlation length; required (water: 20-24)
    Eps_Inf        1.78      # high-frequency permittivity, default Refrac^2
    Eps_Solute     1.0       # permittivity inside the cavity
  end
end
```

##### 压力模型设置

此处设置 {ref}`sec:essentials.pressuremodels` 章介绍的压力模型。

```orca
%moist
  Do_PV        false      # pressure-volume work
  Do_GOSTSHYP  false      # GOSTSHYP
  Pressure     1.0        # GPa, for pV and GOSTSHYP
  PV_Pressure  1.0        # GPa, for pV only
  GOSTSHYP_Pressure 1.0   # GPa, for GOSTSHYP only
end
```

`%moist` 内的 `%cpcm` 子块属于 MOIST 的 CPCM 模型，仅接受 `Epsilon`。`%moist` 外的 `%cpcm` 块属于原生 CPCM，不能与 MOIST 联用。
每个子块仅适用于相应的空腔或模型：`%drop` 仅适用于 DROP 空腔，`%mt` 仅适用于移动四面体空腔，`%iswig` 仅适用于 iSwiG，`%pcm` 仅在使用连续介质模型时生效，各模型专属的子块也仅在使用该模型时生效。
`Solvent` 并非 `%moist` 本身的关键词；应在 `%solvent` 子块中或通过 `! SOLVENT(name)` 指定溶剂。
