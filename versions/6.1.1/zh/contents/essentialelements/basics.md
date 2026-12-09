(sec:essentialelements.basics)=
# 基本计算设置

(sec:essentialelements.basics.runtypes)=
## 计算类型

可通过简单输入（如 `! Opt`）选择计算类型，也可设置 `%method` 中的 `RunTyp` 变量：

```orca
%method
  RunTyp  Gradient  # Single point energy and gradient
end
```

所有可用的运行类型见 {numref}`sec:essentialelements.basics.keywords`。某些运行类型仅在特定条件下自动触发，无法通过 `RunTyp` 关键词显式指定。

(sec:essentialelements.basics.hamiltonians)=
## 方法类别
ORCA 提供多类方法，包括 Hartree–Fock（HF）、密度泛函理论（DFT）和基于 NDDO 近似的半经验方法等。可通过简单输入（如 `!HF`）选择方法，也可设置 `%method` 块中的 `method` 变量：

```orca
%method
  method DFT
end
```

可用方法见 {numref}`sec:essentialelements.basics.keywords`。

(sec:essentialelements.basics.keywords)=
## 关键词

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.7}
:::

(tab:essentialelements.basics.keywords.simple)=
:::{flat-table} 基本计算设置的简单输入关键词。
:class: footnotesize
:header-rows: 1
* - 关键词
  - 说明
* - {cspan}`1` *计算类型*
* - `Energy`
  - 单点能计算（默认。别名：`SinglePoint`、`SP`）
* - `EnGrad`
  - 单点能及梯度计算（别名：`EnergyGrad`）
* - `Opt`
  - [几何优化](sec:structurereactivity.optimization)，另见 {numref}`tab:structurereactivity.optimization.keywords.simple`
* - `MD`
  - [分子动力学模拟](sec:moldyn)
* - `CIM`
  - [分子内团簇法](sec:modelchemistries.mdci.cim)计算
* - `PrintThermoChem`
  - 根据先前算得的 Hessian 矩阵进行[热化学计算](sec:structurereactivity.thermochemistry)
* - `PropertiesOnly`
  - 根据先前算得的密度[计算性质](sec:spectroscopyproperties.properties.proponly)
* - `Docker`
  - [主客体对接](sec:structurereactivity.docker)
* - `EDA`
  - [能量分解分析](sec:spectroscopyproperties.nocv)
* - `NMScan`
  - **已弃用！** 简正模式扫描（别名：`NormalModeScan`）
* - `NMGrad`
  - **已弃用！** 简正模式梯度（别名：`NMGradient`）
* - `MTR`
  - **已弃用！** 模式轨迹（别名：`MT`、`ModeTrajectory`） 
* - {cspan}`1` *方法*
* - `HF`
  - [Hartree–Fock](sec:essentialelements.hartreefock)；`RHF`、`UHF` 和 `ROHF` 还会设置[波函数类型](sec:modelchemistries.hftype)
* - `DFT`
  - [密度泛函理论](sec:modelchemistries.dft)；`RKS`、`UKS` 和 `ROKS` 同时指定[波函数类型](sec:modelchemistries.hftype)
* - `<NDO-Method>`
  - 基于 [NDO](sec:modelchemistries.semiempirical.ndo) 的方法关键词见 {numref}`tab:modelchemistries.semiempirical.ndo.keywords.simple`
* - `<XTB-Method>`
  - 基于[原生 xTB](sec:modelchemistries.semiempirical.nativextb) 的方法关键词见 {numref}`tab:modelchemistries.semiempirical.nativextb.keywords.simple`
* - `MM`
  - [分子力学](sec:modelchemistries.mm.orca)
:::
:::{raw} latex
\endgroup
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.1}\Y{0.2}\Y{0.7}
:::

(tab:essentialelements.basics.keywords.block)=
:::{flat-table} 基本计算设置的 `%method` 块输入关键词。
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `RunTyp`
  - `Energy`
  - 单点能计算（默认。别名：`SinglePoint`、`SP`）
* - 
  - `Gradient`
  - 单点能及梯度计算 
* - 
  - `Opt`
  - [几何优化](sec:structurereactivity.optimization)（别名：`Geom`、`Geometry`、`GeometryOpt`）
* - 
  - `Scan`
  - [非弛豫几何参数扫描](sec:essentialelements.coordinates.parascan)（别名：`Trajectory`）
* - 
  - `CIM`
  - [分子内团簇法](sec:modelchemistries.mdci.cim)计算
* - 
  - `NMScan`
  - **已弃用！** 简正模式扫描（别名：`NormalModeScan`）
* - 
  - `NMGrad`
  - **已弃用！** 简正模式梯度（别名：`NMGradient`、`NormalModeGradient`）
* - 
  - `MTR`
  - **已弃用！** 模式轨迹（别名：`MT`、`ModeTrajectory`） 
* - `Method`
  - `HF`
  - （默认）[Hartree–Fock](sec:essentialelements.hartreefock)
* - 
  - `DFT`
  - [密度泛函理论](sec:modelchemistries.dft)
* - 
  - `<NDO-Method>`
  - 基于 [NDO](sec:modelchemistries.semiempirical.ndo) 的方法选项见 {numref}`tab:modelchemistries.semiempirical.ndo.keywords.block`
:::
:::{raw} latex
\endgroup
:::
