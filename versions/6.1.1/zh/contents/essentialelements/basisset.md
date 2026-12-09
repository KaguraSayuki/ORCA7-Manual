```{index} 基组
```

(sec:essentialelements.basisset)=
# 基组

ORCA 内置了大量[轨道基组](sec:essentialelements.basisset.builtin)和[辅助基组](sec:essentialelements.basisset.aux)，以及可与之配合使用的多种[有效芯势（ECP）](sec:essentialelements.basisset.ecps)。对于 [ZORA、DKH 或 X2C 等标量相对论方法](sec:essentialelements.relativistic)，还提供专用的[相对论基组](sec:essentialelements.basisset.builtin.rel)。其他基组可[从外部文件读取](sec:essentialelements.basisset.file)。大多数内置基组和 ECP 来自 Basis Set Exchange{cite}`bse2019` 或其前身 EMSL 基组库。ORCA 的基组输入格式与“GAMESS-US”格式密切相关。

(sec:essentialelements.basisset.basicusage)=
## 基本用法

在 ORCA 中，使用轨道基组和辅助基组最简单的方式是通过简单输入关键词指定。所有可用的轨道基组关键词见 {numref}`sec:essentialelements.basisset.builtin`，所有辅助基组选项见 {numref}`sec:essentialelements.basisset.aux`。例如，可通过 `def2-TZVP` 关键词调用 Karlsruhe def2-TZVP 基组。

```orca
! def2-TZVP
```

:::{note}
某些基组默认对重元素使用[有效芯势](sec:essentialelements.basisset.ecps)，例如 [Karlsruhe def2](sec:essentialelements.basisset.builtin.def2) 使用 `def2-ECP`。如何显式指定 ECP 见 {numref}`sec:essentialelements.basisset.ecps`。
:::

[恒等分解（RI）](sec:essentialelements.ri) 所需的[辅助基组](sec:essentialelements.basisset.aux)也可用同样的方式指定。本例使用 Weigend 的通用 `def2/J` 辅助基组。

```orca
! def2-TZVP def2/J
```

:::{note}
许多计算默认启用 RI，例如[杂化 DFT](sec:modelchemistries.dft.hybriddft) 计算默认启用 [RIJCOSX](sec:essentialelements.ri.rijcosx)。因此，除非另有指定，程序也会自动调用 `def2/J` 辅助基组。标量相对论计算默认使用 `SARC/J`。
:::

(par:essentialelements.basisset.basicusage.aux)=
RI 使用的辅助基组分为三个独立的设置项： 
- `AuxJ` 是 [RI-J](sec:essentialelements.ri.rij)、[RIJDX/RIJONX](sec:essentialelements.ri.rijonx) 和 [RIJCOSX](sec:essentialelements.ri.rijcosx) 近似所用的库仑拟合基组。
- `AuxJK` 是 [RI-JK](sec:essentialelements.ri.rijk) 用于拟合库仑项和交换项的基组。
- `AuxC` 用于后 SCF 动态电子相关方法中基于 RI 生成积分的步骤，例如 [RI-MP2](sec:modelchemistries.mp2.ri)、[DLPNO-MP2](sec:modelchemistries.mp2.dlpno) 和 [DLPNO-CC](sec:modelchemistries.mdci.localcorrelation)。

最后，[F12 方法](sec:modelchemistries.mdci.expcorrelation)除需要[专用轨道基组](sec:essentialelements.basisset.builtin.f12)（有时还需要 `AuxC`）外，还需要互补辅助基组（`CABS`），例如：

```orca
! F12-RI-MP2 cc-pVDZ-F12 cc-pVDZ-F12-CABS cc-pVTZ-F12-MP2Fit
```

在简单输入行用关键词指定辅助基组时，程序会将其分配给对应的设置项。也可以在 `%basis` 块中显式指定每一类基组以及 ECP。例如，通过这种方式可将“/JK”基组指定为 `AuxJ`。

```orca
%basis
  Basis "def2-TZVP"         # The orbital expansion basis set
  ECP   "def2-ECP"          # Effective core potential
  AuxJ  "def2/J"            # RI-J auxiliary basis set
  AuxJK "def2/JK"           # RI-JK auxiliary basis set
  AuxC  "def2-TZVP/C"       # Auxiliary basis set for correlated 
                            # calculations, e.g. RI-MP2
  CABS  "cc-pVDZ-F12-OptRI" # complementary auxiliary basis set 
                            # for F12 calculations
end
```

(par:essentialelements.basisset.basicusage.decontract)=
如有需要，可通过简单输入（例如 `! DECONTRACT`）或在 `%basis` 块中使用下列相应关键词，对所有基组解除收缩。采用一般收缩的基组中，不同收缩函数可能包含相同的原始高斯函数。程序会去除重复项，确保每个原始函数仅保留一次，从而避免冗余。

```orca
%basis
  DecontractBas   false  # if chosen "true" the program will
                         # decontract the orbital basis set
  DecontractAuxJ  false  # if "true" - decontract the AuxJ basis set
  DecontractAuxJK false  # if "true" - decontract the AuxJK basis set
  DecontractAuxC  false  # if "true" - decontract the AuxC basis set
  DecontractCABS  true   # if "false" - do not decontract the CABS
  Decontract      false  # if "true" - decontract all basis sets
end
```

:::{tip}
- 通常可将基组[指定给特定元素](sec:essentialelements.basisset.element)、单个[原子](sec:essentialelements.basisset.atom)，甚至[结构片段](sec:essentialelements.basisset.fragments)。
- 任何内置基组都可通过 [`orca_exportbasis` 工具](sec:utilities.exportbasis)导出。
- ORCA 通常在输出开头列出内置基组的参考文献，`orca_exportbasis` 也会输出这些文献。
:::

:::{warning}
对于所有基组，ORCA 均使用纯 d 和 f 函数（5D 和 7F，而非笛卡尔 6D 和 10F）。与其他程序的结果比较时，须考虑这一差异，尤其是对采用笛卡尔 (6D) 函数优化的 Pople 型基组。
:::

(sec:essentialelements.basisset.builtin)=
## 轨道基组

下文概述 ORCA 内置的各系列基组，如 [Karlsruhe def2](sec:essentialelements.basisset.builtin.def2) 和[相关一致性](sec:essentialelements.basisset.builtin.cc)基组，并列出各基组适用的元素。若重元素需要使用 [ECP](sec:essentialelements.basisset.ecps)，相应表项会注明。通过简单输入或 `%basis` 块中的 `basis` 关键词选择该基组时，程序默认调用相应的 ECP。

(sec:essentialelements.basisset.builtin.pople)=
### Pople 基组

ORCA 提供多种 Pople 系列基组。所有可用的 Pople 型基组见 {numref}`tab:essentialelements.basisset.builtin.pople`。

:::{admonition} Pople 基组的命名约定
:class: note
* \* 或 (d) 表示为 H 以外的所有原子添加一组第一极化层函数
* \*\* 或 (d,p) 表示为所有原子添加一组第一极化层函数
* 其他组合有 (2d)、(2df)、(2d,p)、(2d,2p)、(2df,2p)、(2df,2pd)
* “G”前的 $+$ 表示为 H 以外的所有原子添加弥散函数（例如 6-31$+$G）
* “G”前的 $++$ 表示为所有原子添加弥散函数。仅适用于已对 H 添加极化函数的情形，例如 6-31$++$G(d,p)
:::


:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.1}\Y{0.1}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.pople)=
:::{flat-table} 可用的 Pople 型基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 基组
  - 元素
  - ECP
  - 说明
* - `STO-3G`
  - H--I
  - \--
  - 极小基组
* - `3-21G`
  - H–Cs
  - \--
  - 
* - `3-21GSP`
  - H–Ar
  - \--
  - 
* - `4-22GSP`
  - H–Ar
  - \--
  - 
* - `6-31G`
  - H–Zn
  - \--
  - 
* - `6-31G*`
  - H–Kr
  - \--
  - 
* - `m6-31G`
  - Sc–Cu
  - \--
  - 针对 3d 过渡金属（Sc--Cu）修订的 6-31G 基组
* - `m6-31G*`
  - Sc–Cu
  - \--
  - 
* - `6-31G**`
  - H–Zn
  - \--
  - 
* - `6-31G(d)`
  - H–Zn
  - \--
  - 
* - `6-31G(d,p)`
  - H–Zn
  - \--
  - 
* - `6-31G(2d)`
  - H–Zn
  - \--
  - 
* - `6-31G(2d,p)`
  - H–Zn
  - \--
  - 
* - `6-31G(2d,2p)`
  - H–Zn
  - \--
  - 
* - `6-31G(2df)`
  - H–Zn
  - \--
  - 
* - `6-31G(2df,2p)`
  - H–Zn
  - \--
  - 
* - `6-31G(2df,2pd)`
  - H–Zn
  - \--
  - 
* - `6-31+G*`
  - H–Kr
  - \--
  - 
* - `6-31+G**`
  - H–Zn
  - \--
  - 
* - `6-31+G(d)`
  - H–Zn
  - \--
  - 
* - `6-31+G(d,p)`
  - H–Zn
  - \--
  - 
* - `6-31+G(2d)`
  - H–Zn
  - \--
  - 
* - `6-31+G(2d,p)`
  - H–Zn
  - \--
  - 
* - `6-31+G(2d,2p)`
  - H–Zn
  - \--
  - 
* - `6-31+G(2df)`
  - H–Zn
  - \--
  - 
* - `6-31+G(2df,2p)`
  - H–Zn
  - \--
  - 
* - `6-31+G(2df,2pd)`
  - H–Zn
  - \--
  - 
* - `6-31++G**`
  - H–Zn
  - \--
  - 
* - `6-31++G(d,p)`
  - H–Zn
  - \--
  - 
* - `6-31++G(2d,p)`
  - H–Zn
  - \--
  - 
* - `6-31++G(2d,2p)`
  - H–Zn
  - \--
  - 
* - `6-31++G(2df,2p)`
  - H–Zn
  - \--
  - 
* - `6-31++G(2df,2pd)`
  - H–Zn
  - \--
  - 
* - `6-311G`
  - H–Br
  - \--
  - 
* - `6-311G*`
  - H–Br
  - \--
  - 
* - `6-311G**`
  - H–Br
  - \--
  - 
* - `6-311G(d)`
  - H–Br
  - \--
  - 
* - `6-311G(d,p)`
  - H–Br
  - \--
  - 
* - `6-311G(2d)`
  - H–Br
  - \--
  - 
* - `6-311G(2d,p)`
  - H–Br
  - \--
  - 
* - `6-311G(2d,2p)`
  - H–Br
  - \--
  - 
* - `6-311G(2df)`
  - H–Br
  - \--
  - 
* - `6-311G(2df,2p)`
  - H–Br
  - \--
  - 
* - `6-311G(2df,2pd)`
  - H–Br
  - \--
  - 
* - `6-311G(3df)`
  - H–Br
  - \--
  - 
* - `6-311G(3df,3pd)`
  - H–Br
  - \--
  - 
* - `6-311+G*`
  - H–Br
  - \--
  - 
* - `6-311+G**`
  - H–Br
  - \--
  - 
* - `6-311+G(d)`
  - H–Br
  - \--
  - 
* - `6-311+G(d,p)`
  - H–Br
  - \--
  - 
* - `6-311+G(2d)`
  - H–Br
  - \--
  - 
* - `6-311+G(2d,p)`
  - H–Br
  - \--
  - 
* - `6-311+G(2d,2p)`
  - H–Br
  - \--
  - 
* - `6-311+G(2df)`
  - H–Br
  - \--
  - 
* - `6-311+G(2df,2p)`
  - H–Br
  - \--
  - 
* - `6-311+G(2df,2pd)`
  - H–Br
  - \--
  - 
* - `6-311+G(3df)`
  - H–Br
  - \--
  - 
* - `6-311+G(3df,2p)`
  - H–Br
  - \--
  - 
* - `6-311+G(3df,3pd)`
  - H–Br
  - \--
  - 
* - `6-311++G**`
  - H–Br
  - \--
  - 
* - `6-311++G(d,p)`
  - H–Br
  - \--
  - 
* - `6-311++G(2d,p)`
  - H–Br
  - \--
  - 
* - `6-311++G(2d,2p)`
  - H–Br
  - \--
  - 
* - `6-311++G(2df,2p)`
  - H–Br
  - \--
  - 
* - `6-311++G(2df,2pd)`
  - H–Br
  - \--
  - 
* - `6-311++G(3df,3pd)`
  - H–Br
  - \--
  - 
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.ahlrichs)=
### Ahlrichs 基组
```{index} Ahlrichs 基组
```

ORCA 内置的早期 Ahlrichs 基组既包括全电子基组，也包括对 Rb 之后所有元素自动采用 def-ECP 的基组。可用的 Ahlrichs 基组见 {numref}`tab:essentialelements.basisset.builtin.ahlrichs`，经相对论重收缩的变体见 {numref}`sec:essentialelements.basisset.builtin.rel.ahlrichs`。

:::{note}
早期 ORCA 版本（ORCA <4.0）使用下列双重和三重 $\zeta$ 基组关键词时，也会为 Rb-I 元素加载全电子基组。这些 Rb-I 基组源自 Turbomole 库的非相对论全电子基组（如“TZVPAlls”）。**这种自动替换方式现已弃用**。目前仍可在下列关键词前加上“old-”前缀以复现旧版本的行为，例如 `old-TZVP`。
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.ahlrichs)=
:::{flat-table} 可用的 Ahlrichs 全电子基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 基组
  - 元素
  - ECP
  - 说明

* - `SV`
  - H–Kr
  - \--
  - 价层双重 ζ 基组。
* - `SV(P)`
  - H–Kr
  - \--
  - 价层双重 ζ 基组，仅对重元素添加极化函数。
* - `SVP`
  - H–Kr
  - \--
  - 极化价层双重 ζ 基组。
* - `TZV`
  - H–Kr
  - \--
  - 价层三重 ζ 基组。
* - `TZV(P)`
  - H–Kr
  - \--
  - 价层三重 ζ 基组，对重元素添加极化函数。
* - `TZVP`
  - H–Kr
  - \--
  - 极化价层三重 ζ 基组。
* - `TZVPP`
  - H–Kr
  - \--
  - 双重极化三重 ζ 基组。
* - `QZVP`
  - H–Kr
  - \--
  - 极化价层四重 ζ 基组。
* - `QZVPP`
  - H–Kr
  - \--
  - 双重极化四重 ζ 基组。
* - `def-SV(P)`
  - H–Lr
  - `def-ECP`（Rb–Lr）
  - 价层双重 ζ 基组，仅对重元素添加极化函数。
* - `def-SVP`
  - H–Lr
  - `def-ECP`（Rb–Lr）
  - 极化价层双重 ζ 基组。
* - `def-TZVP`
  - H–Lr
  - `def-ECP`（Rb–Lr）
  - 含极化函数的价层三重 ζ 基组。
* - `def-TZVPP`
  - H–Lr
  - `def-ECP`（Rb–Lr）
  - 双重极化三重 ζ 基组。
* - *最小增广*（采用 Truhlar 等人的方案{cite}`Zheng:2010iz`）
* - `ma-def-TZVP`
  - Fr–Lr
  - `def-ECP`（Fr–Lr）
  - 最小增广的 def-TZVP 基组。
* - *旧版定义（不推荐使用！）*
* - `old-SV`
  - H--I
  - \--
  - 
* - `old-SV(P)`
  - H--I
  - \--
  - 
* - `old-SVP`
  - H--I
  - \--
  - 
* - `old-TZV`
  - H--I
  - \--
  - 
* - `old-TZV(P)`
  - H--I
  - \--
  - 
* - `old-TZVP`
  - H--I
  - \--
  - 
* - `old-TZVPP`
  - H--I
  - \--
  - 
:::

:::{raw} latex
\endgroup
:::


(sec:essentialelements.basisset.builtin.def2)=
### Karlsruhe def2 基组
```{index} def2 基组
```

Karlsruhe def2 系列价层极化基组对 **H-Kr** 采用全电子描述，对 **Rb-Rn** 自动加载 Stuttgart-Dresden [有效芯势](sec:essentialelements.basisset.ecps)。可用的 Karlsruhe def2 基组见 {numref}`tab:essentialelements.basisset.builtin.def2`，经相对论重收缩的变体见 {numref}`sec:essentialelements.basisset.builtin.rel.def2`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.def2)=
:::{flat-table} 可用的 Karlsruhe def2 基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 基组
  - 元素
  - ECP
  - 说明

* - `def2-SVP`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 极化价层双重 $\zeta$。
* - `def2-SV(P)`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - `def2-SVP` 略去少量极化函数的版本。
* - `def2-TZVP`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 极化价层三重 $\zeta$ 基组。对主族元素而言与较早的 def-TZVPP 很相似，对 H 则与 TZVP 很相似。
* - `def2-TZVP(-f)`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - `def2-TZVP` 在主族元素上去除 f 极化函数的版本。
* - `def2-TZVPP`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 双重极化价层三重 $\zeta$。
* - `def2-QZVP`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 极化价层四重 $\zeta$。
* - `def2-QZVPP`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 双重极化价层四重 $\zeta$。
* - *弥散*（Rappoport 等人{cite}`Rappoport:2010kr,Rappoport:2021ln`）
* - `def2-SVPD`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 用于性质计算的弥散 def2-SVP 基组
* - `def2-TZVPD`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 用于性质计算的弥散 def2-TZVP 基组
* - `def2-TZVPPD`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 用于性质计算的弥散 def2-TZVPP 基组
* - `def2-QZVPD`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 用于性质计算的弥散 def2-QZVP 基组
* - `def2-QZVPPD`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 用于性质计算的弥散 def2-QZVPP 基组
* - *最小增广*（采用 Truhlar 等人的方案{cite}`Zheng:2010iz`）
* - `ma-def2-SVP`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 最小增广的 def2-SVP 基组。
* - `ma-def2-SV(P)`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 最小增广的 def2-SV(P) 基组。
* - `ma-def2-mSVP`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 最小增广的 def2-mSVP 基组。
* - `ma-def2-TZVP`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 最小增广的 def2-TZVP 基组。
* - `ma-def2-TZVP(-f)`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 最小增广的 def2-TZVP(-f) 基组。
* - `ma-def2-TZVPP`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 最小增广的 def2-TZVPP 基组。
* - `ma-def2-QZVPP`
  - H–Rn
  - `def2-ECP`（Rb–Rn）
  - 最小增广的 def2-QZVPP 基组。
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.dhf)=
### Karlsruhe dhf 基组
这些基组由 def2-XVP 基组衍生而来，仅对 5s、6s、4d、5d 元素和碘作了小幅修改。{cite}`Weigend2010-dhf-XVP`其优化采用修订版 Dirac–Fock 有效芯势（`dhf-ECP`），而非 Wood–Boring 有效芯势（`def2-ECP`）。对于 H–Kr，这些基组与相应的 [def2-XVP](sec:essentialelements.basisset.builtin.def2) 基组等价。也有适用于双分量方法的版本，如 `dhf-TZVP-2c`，**但 ORCA 目前尚未实现此类方法**。可用的 Karlsruhe dhf 基组见 {numref}`tab:essentialelements.basisset.builtin.dhf`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.dhf)=
:::{flat-table} 可用的 dhf 基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 基组
  - 元素
  - ECP
  - 说明

* - `dhf-SV(P)`
  - H–Rn
  - `dhf-ECP`（Rb–Rn）
  - 基于 def2-SV(P)
* - `dhf-SVP`
  - H–Rn
  - `dhf-ECP`（Rb–Rn）
  - 基于 def2-SVP
* - `dhf-TZVP`
  - H–Rn
  - `dhf-ECP`（Rb–Rn）
  - 基于 def2-TZVP
* - `dhf-TZVPP`
  - H–Rn
  - `dhf-ECP`（Rb–Rn）
  - 基于 def2-TZVPP
* - `dhf-QZVP`
  - H–Rn
  - `dhf-ECP`（Rb–Rn）
  - 基于 def2-QZVP
* - `dhf-QZVPP`
  - H–Rn
  - `dhf-ECP`（Rb–Rn）
  - 基于 def2-QZVPP
* - *双分量版本：*
* - `dhf-SVP-2c`
  - H–Rn
  - `dhf-ECP-2c`（Rb–Rn）
  - 基于 def2-SVP
* - `dhf-TZVP-2c`
  - H–Rn
  - `dhf-ECP-2c`（Rb–Rn）
  - 基于 def2-TZVP
* - `dhf-TZVPP-2c`
  - H–Rn
  - `dhf-ECP-2c`（Rb–Rn）
  - 基于 def2-TZVPP
* - `dhf-QZVP-2c`
  - H–Rn
  - `dhf-ECP-2c`（Rb–Rn）
  - 基于 def2-QZVP
* - `dhf-QZVPP-2c`
  - H–Rn
  - `dhf-ECP-2c`（Rb–Rn）
  - 基于 def2-QZVPP
:::
:::{raw} latex
\endgroup
:::


(sec:essentialelements.basisset.builtin.jensen)=
### Jensen 基组

```{index} Jensen 基组
```

Jensen 的极化一致性基组采用一般收缩形式，包括多种通用和专用变体。可用的 Jensen 基组见 {numref}`tab:essentialelements.basisset.builtin.jensen`。{cite}`jensen2001a, jensen2002a, jensen2004a, jensen2007a, jensen2012a, jensen2014a, jensen2015a`

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.jensen)=
:::{flat-table} 可用的 Jensen 基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 基组
  - 元素
  - ECP
  - 说明

* - `pc-0`
  - H–Ca、Ga–Kr
  - \--
  -
* - `pc-1`
  - H–Kr
  - \--
  - 
* - `pc-2`
  - H–Kr
  - \--
  - 
* - `pc-3`
  - H–Kr
  - \--
  - 
* - `pc-4`
  - H–Kr
  - \--
  - 
* - `aug-pc-0`
  - H–Ca、Ga–Kr
  - \--
  - `pc-0` 添加弥散函数的版本
* - `aug-pc-1`
  - H–Kr
  - \--
  - `pc-1` 添加弥散函数的版本
* - `aug-pc-2`
  - H–Kr
  - \--
  - `pc-2` 添加弥散函数的版本
* - `aug-pc-3`
  - H–Kr
  - \--
  - `pc-3` 添加弥散函数的版本
* - `aug-pc-4`
  - H–Kr
  - \--
  - `pc-4` 添加弥散函数的版本
* - *分段收缩版本：*
* - `pcseg-0`
  - H–Kr
  - \--
  - 
* - `pcseg-1`
  - H–Kr
  - \--
  - 
* - `pcseg-2`
  - H–Kr
  - \--
  - 
* - `pcseg-3`
  - H–Kr
  - \--
  - 
* - `pcseg-4`
  - H–Kr
  - \--
  - 
* - `aug-pcseg-0`
  - H–Kr
  - \--
  - `pcseg-0` 添加弥散函数的版本
* - `aug-pcseg-1`
  - H–Kr
  - \--
  - `pcseg-1` 添加弥散函数的版本
* - `aug-pcseg-2`
  - H–Kr
  - \--
  - `pcseg-2` 添加弥散函数的版本
* - `aug-pcseg-3`
  - H–Kr
  - \--
  - `pcseg-3` 添加弥散函数的版本
* - `aug-pcseg-4`
  - H–Kr
  - \--
  - `pcseg-4` 添加弥散函数的版本
* - *针对核磁屏蔽常数优化：*
* - `pcSseg-0`
  - H–Kr
  - \--
  - 
* - `pcSseg-1`
  - H–Kr
  - \--
  - 
* - `pcSseg-2`
  - H–Kr
  - \--
  - 
* - `pcSseg-3`
  - H–Kr
  - \--
  - 
* - `pcSseg-4`
  - H–Kr
  - \--
  - 
* - `aug-pcSseg-0`
  - H–Kr
  - \--
  - `pcSseg-0` 添加弥散函数的版本
* - `aug-pcSseg-1`
  - H–Kr
  - \--
  - `pcSseg-1` 添加弥散函数的版本
* - `aug-pcSseg-2`
  - H–Kr
  - \--
  - `pcSseg-2` 添加弥散函数的版本
* - `aug-pcSseg-3`
  - H–Kr
  - \--
  - `pcSseg-3` 添加弥散函数的版本
* - `aug-pcSseg-4`
  - H–Kr
  - \--
  - `pcSseg-4` 添加弥散函数的版本
* - *针对自旋–自旋耦合常数优化：*
* - `pcJ-0`
  - H–He、B–Ne、Al–Ar
  - \--
  - 
* - `pcJ-1`
  - H–He、B–Ne、Al–Ar
  - \--
  - 
* - `pcJ-2`
  - H–He、B–Ne、Al–Ar
  - \--
  - 
* - `pcJ-3`
  - H–He、B–Ne、Al–Ar
  - \--
  - 
* - `pcJ-4`
  - H–He、B–Ne、Al–Ar
  - \--
  - 
* - `aug-pcJ-0`
  - H–He、B–Ne、Al–Ar
  - \--
  - `pcJ-0` 添加弥散函数的版本
* - `aug-pcJ-1`
  - H–He、B–Ne、Al–Ar
  - \--
  - `pcJ-1` 添加弥散函数的版本
* - `aug-pcJ-2`
  - H–He、B–Ne、Al–Ar
  - \--
  - `pcJ-2` 添加弥散函数的版本
* - `aug-pcJ-3`
  - H–He、B–Ne、Al–Ar
  - \--
  - `pcJ-3` 添加弥散函数的版本
* - `aug-pcJ-4`
  - H–He、B–Ne、Al–Ar
  - \--
  - `pcJ-4` 添加弥散函数的版本
* - *针对超精细耦合常数优化：*
* - `pcH-1`
  - H、He、B–Ne、Al–Ar
  - \--
  - 
* - `pcH-2`
  - H、He、B–Ne、Al–Ar
  - \--
  - 
* - `pcH-3`
  - H、He、B–Ne、Al–Ar
  - \--
  - 
* - `pcH-4`
  - H、He、B–Ne、Al–Ar
  - \--
  - 
* - `aug-pcH-1`
  - H、He、B–Ne、Al–Ar
  - \--
  - `pcH-1` 添加弥散函数的版本
* - `aug-pcH-2`
  - H、He、B–Ne、Al–Ar
  - \--
  - `pcH-2` 添加弥散函数的版本
* - `aug-pcH-3`
  - H、He、B–Ne、Al–Ar
  - \--
  - `pcH-3` 添加弥散函数的版本
* - `aug-pcH-4`
  - H、He、B–Ne、Al–Ar
  - \--
  - `pcH-4` 添加弥散函数的版本
* - *针对芯能级光谱优化：*
* - `pcX-1`
  - Li–Ar
  - \--
  - 
* - `pcX-2`
  - Li–Ar
  - \--
  - 
* - `pcX-3`
  - Li–Ar
  - \--
  - 
* - `pcX-4`
  - Li–Ar
  - \--
  - 
* - `aug-pcX-1`
  - Li–Ar
  - \--
  - `pcX-1` 添加弥散函数的版本
* - `aug-pcX-2`
  - Li–Ar
  - \--
  - `pcX-2` 添加弥散函数的版本
* - `aug-pcX-3`
  - Li–Ar
  - \--
  - `pcX-3` 添加弥散函数的版本
* - `aug-pcX-4`
  - Li–Ar
  - \--
  - `pcX-4` 添加弥散函数的版本
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.hgbs)=
### 类氢高斯基组

Lehtola 以模拟真实原子和分子的单电子模型体系为基础，构建了精度高、可迁移性广的类氢高斯基组（HGBS）。{cite}`lehtola2020hgbs`可用的 HGBS 基组见 {numref}`tab:essentialelements.basisset.builtin.hgbs`。

:::{admonition} HGBS 基组的命名约定
:class: note
* $m$：表示能量优化阈值 $10^{-m}$
* P$n$：表示极化壳层数
* $A$：表示显式添加弥散函数进行增广
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.hgbs)=
:::{flat-table} Karlsruhe HGBS、HGBSP、AHGBS 和 AHGBSP 基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 基组
  - 元素
  - ECP
  - 说明

* - `HGBS-5`
  - H–Og
  - \--
  - 
* - `HGBS-7`
  - H–Og
  - \--
  - 
* - `HGBS-9`
  - H–Og
  - \--
  - 
* - `HGBSP1-5`
  - H–Og
  - \--
  - {rspan}`8` 极化版本
* - `HGBSP1-7`
  - H–Og
  - \--
* - `HGBSP1-9`
  - H–Og
  - \--
* - `HGBSP2-5`
  - H–Og
  - \--
* - `HGBSP2-7`
  - H–Og
  - \--
* - `HGBSP2-9`
  - H–Og
  - \--
* - `HGBSP3-5`
  - H–Og
  - \--
* - `HGBSP3-7`
  - H–Og
  - \--
* - `HGBSP3-9`
  - H–Og
  - \--
* - `AHGBS-5`
  - H–Og
  - \--
  - {rspan}`2` 添加弥散函数的增广版本
* - `AHGBS-7`
  - H–Og
  - \--
* - `AHGBS-9`
  - H–Og
  - \--
* - `AHGBSP1-5`
  - H–Og
  - \--
  - {rspan}`8` 增添弥散函数的极化版本
* - `AHGBSP1-7`
  - H–Og
  - \--
* - `AHGBSP1-9`
  - H–Og
  - \--
* - `AHGBSP2-5`
  - H–Og
  - \--
* - `AHGBSP2-7`
  - H–Og
  - \--
* - `AHGBSP2-9`
  - H–Og
  - \--
* - `AHGBSP3-5`
  - H–Og
  - \--
* - `AHGBSP3-7`
  - H–Og
  - \--
* - `AHGBSP3-9`
  - H–Og
  - \--
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.sapporo)=
### Sapporo 基组
```{index} Sapporo 基组
```

Sapporo 系列基组以日本札幌市命名，由分段收缩的全电子高斯基组组成，最高达四重 $\zeta$ 级别。{cite}`yamamoto1992sapporo,  noro2003sapporo, noro2012sapporo`这些基组旨在以紧凑的规模获得高精度，主要用于相关波函数方法的计算。另有针对标量相对论 DKH3 哈密顿算符优化的变体。可用的 Sapporo 基组见 {numref}`tab:essentialelements.basisset.builtin.sapporo`，相对论变体见 {numref}`sec:essentialelements.basisset.builtin.rel.sapporo`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.sapporo)=
:::{flat-table} 可用的 Sapporo 基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 基组
  - 元素
  - ECP
  - 说明
* - `Sapporo-DZP-2012`
  - H–Xe
  - \--
  - 
* - `Sapporo-TZP-2012`
  - H–Xe
  - \--
  -
* - `Sapporo-QZP-2012`
  - H–Xe
  - \--
  - 
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.partridge)=
### Partridge 基组

Partridge 系列为非收缩基组，以 RHF 基态能量为目标优化而得。{cite}`partridge1987chem, partridge1989chem`可用的 Partridge 基组见 {numref}`tab:essentialelements.basisset.builtin.partridge`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.partridge)=
:::{flat-table} 可用的 Partridge 基组。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - ECP
  - 说明

* - `Partridge-1`
  - H、Li–Sr
  - \--
  - 
* - `Partridge-2`
  - H、Li–Kr
  - \--
  - 
* - `Partridge-3`
  - H、Li–Zn
  - \--
  - 
* - `Partridge-4`
  - Sc–Zn
  - \--
  - 
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.crenb)=
### CRENB 基组

Christiansen-Ross-Ermler-Nash-Bursten（CRENB）基组和[有效芯势](sec:essentialelements.basisset.ecps)适用于大多数元素。{cite}`pacios1985crenbla, hurley1986crenblb, lajohn1987crenblc, ross1990crenbld, ross1994crenble, ermler1991crenblf, nash1997crenblg`尽管这些 ECP 最初是为描述自旋–轨道耦合（SOC）相互作用而设计的，**ORCA 目前尚未实现使用 ECP 的 SOC 计算**。可用的 CRENB 基组见 {numref}`tab:essentialelements.basisset.builtin.crenb`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.crenb)=
:::{flat-table} 可用的 CRENB 基组。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - ECP
  - 说明

* - `CRENBL`
  - H、Li–Og
  - `CRENBL-ECP`（Li–Og）
  - *与*小芯* ECP 配合使用的*大*基组版本
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.lanl)=
### LANL 基组
```{index} LANL 基组
```

Hay 和 Wadt 于 1985 年首次提出洛斯阿拉莫斯国家实验室（LANL）基组和[有效芯势](sec:essentialelements.basisset.ecps)。{cite}`hay1985chem, wadt1985ecp, hay1985ecpb`随后又有研究提出了极化变体{cite}`ehlers1993lanlf, check2001lanldp`，Roy 等人进一步扩展了这些基组{cite}`roy2008chem`。可用的 LANL 基组见 {numref}`tab:essentialelements.basisset.builtin.lanl`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.lanl)=
:::{flat-table} 可用的 LANL 基组。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - ECP
  - 说明
* - `LANL08`
  - Na–La、Hf–Bi
  - `HayWadt`（Na–La、Hf–Bi）
  - 未收缩
* - `LANL08(f)`
  - Sc–Cu、Y–Ag、La、Hf–Au
  - `HayWadt`（Sc–Cu、Y–Ag、La、Hf–Au）
  - 未收缩加极化函数
* - `LANL2DZ`
  - H、Li–La、Hf–Bi、U–Pu
  - `HayWadt`（Na–La、Hf–Bi、U–Pu）
  - 双重 $\zeta$，H--Ne 使用 D95V
* - `LANL2TZ`
  - Sc–Zn、Y–Cd、La、Hf–Hg
  - `HayWadt`（Sc–Zn、Y–Cd、La、Hf–Hg）
  - 三重 $\zeta$
* - `LANL2TZ(f)`
  - Sc–Cu、Y–Ag、La、Hf–Au
  - `HayWadt`（Sc–Cu、Y–Ag、La、Hf–Au）
  - 三重 $\zeta$，加极化函数
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.cc)=
### 相关一致基组
```{index} Dunning 基组
```

Dunning 及其合作者开创了相关一致性基组，此后又发展出多种变体。这些基组是相关波函数方法中使用最广泛的基组之一，尤其适合[基组外推](sec:modelchemistries.mdci.basissetextrapolation)。可用的相关一致性基组见 {numref}`tab:essentialelements.basisset.builtin.cc`，相对论变体见 {numref}`sec:essentialelements.basisset.builtin.rel.cc`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.15}\Y{0.45}
:::
(tab:essentialelements.basisset.builtin.cc)=
:::{flat-table} 可用的相关一致基组。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - ECP
  - 说明
* - `cc-pVDZ`
  - H–Ar、Ca–Kr
  - \--
  - Dunning 相关一致极化双重 $\zeta$
* - `cc-pVTZ`
  - H–Ar、Ca–Kr、Y、Ag、Au
  - \--
  - Dunning 相关一致极化三重 $\zeta$
* - `cc-pVQZ`
  - H–Ar、Ca–Kr
  - \--
  - Dunning 相关一致极化四重 $\zeta$
* - `cc-pV5Z`
  - H–Ar、Ca–Kr
  - \--
  - Dunning 相关一致极化五重 $\zeta$
* - `cc-pV6Z`
  - H–He、Be–Ne、Al–Ar
  - \--
  - Dunning 相关一致极化六重 $\zeta$
* - `aug-cc-pVDZ`
  - H–Ar、Sc–Kr
  - \--
  - `cc-pVDZ` 添加弥散函数的版本
* - `aug-cc-pVTZ`
  - H–Ar、Sc–Kr、Ag、Au
  - \--
  - `cc-pVTZ` 添加弥散函数的版本
* - `aug-cc-pVQZ`
  - H–Ar、Sc–Kr
  - \--
  - `cc-pVQZ` 添加弥散函数的版本
* - `aug-cc-pV5Z`
  - H–Ar、Sc–Kr
  - \--
  - `cc-pV5Z` 添加弥散函数的版本
* - `aug-cc-pV6Z`
  - H–He、B–Ne、Al–Ar
  - \--
  - `cc-pV6Z` 添加弥散函数的版本

* - *含紧 d 函数：*
* - `cc-pVD(+d)Z`
  - Na–Ar
  - \--
  - 
* - `cc-pVT(+d)Z`
  - Na–Ar
  - \--
  - 
* - `cc-pVQ(+d)Z`
  - Na–Ar
  - \--
  - 
* - `cc-pV5(+d)Z`
  - Na–Ar
  - \--
  - 
* - `aug-cc-pVD(+d)Z`
  - Al–Ar
  - \--
  - `cc-pVD(+d)Z` 添加弥散函数的版本
* - `aug-cc-pVT(+d)Z`
  - Al–Ar
  - \--
  - `cc-pVT(+d)Z` 添加弥散函数的版本
* - `aug-cc-pVQ(+d)Z`
  - Al–Ar
  - \--
  - `cc-pVQ(+d)Z` 添加弥散函数的版本
* - `aug-cc-pV5(+d)Z`
  - Al–Ar
  - \--
  - `cc-pV5(+d)Z` 添加弥散函数的版本
* - `aug-cc-pV6(+d)Z`
  - Al–Ar
  - \--
  - `cc-pV6(+d)Z` 添加弥散函数的版本

* - *按 Truhlar 等人的方案部分增广{cite}`papajak2011`:*
* - `apr-cc-pV(Q+d)Z`
  - H–Ar
  - \--
  - 在 Li--Ca 上添加 sp 弥散函数
* - `may-cc-pV(T+d)Z`
  - H–Ar
  - \--
  - 在 Li--Ca 上添加 sp 弥散函数
* - `may-cc-pV(Q+d)Z`
  - H–Ar
  - \--
  - 在 Li--Ca 上添加 spd 弥散函数
* - `jun-cc-pV(D+d)Z`
  - H–Ar
  - \--
  - 在 Li--Ca 上添加 sp 弥散函数
* - `jun-cc-pV(T+d)Z`
  - H–Ar
  - \--
  - 在 Li--Ca 上添加 spd 弥散函数
* - `jun-cc-pV(Q+d)Z`
  - H–Ar
  - \--
  - 在 Li--Ca 上添加 spdf 弥散函数
* - `jul-cc-pV(D+d)Z`
  - H–Ar
  - \--
  - 在 Li--Ca 上添加 spd 弥散函数
* - `jul-cc-pV(T+d)Z`
  - H–Ar
  - \--
  - 在 Li--Ca 上添加 spdf 弥散函数
* - `jul-cc-pV(Q+d)Z`
  - H–Ar
  - \--
  - 在 Li--Ca 上添加 spdfg 弥散函数
* - `maug-cc-pV(D+d)Z`
  - H–Ar
  - \--
  - 等同于 `jun-cc-pV(D+d)Z`
* - `maug-cc-pV(T+d)Z`
  - H–Ar
  - \--
  - 等同于 `may-cc-pV(T+d)Z`
* - `maug-cc-pV(Q+d)Z`
  - H–Ar
  - \--
  - 等同于 `apr-cc-pV(Q+d)Z`

* - *用于芯–价电子相关的芯极化基组：*
* - `cc-pCVDZ`
  - H–Ar、Ca、Ga–Kr
  - \--
  - 对 H 和 He 等同于 `cc-pVDZ`
* - `cc-pCVTZ`
  - H–Ar、Ca、Ga–Kr
  - \--
  - 对 H 和 He 等同于 `cc-pVTZ`
* - `cc-pCVQZ`
  - H–Ar、Ca、Ga–Kr
  - \--
  - 对 H 和 He 等同于 `cc-pVQZ`
* - `cc-pCV5Z`
  - H–Ar、Ca、Ga–Kr
  - \--
  - 对 H 和 He 等同于 `cc-pV5Z`
* - `cc-pCV6Z`
  - H–He、B–Ne、Al–Ar
  - \--
  - 对 H 和 He 等同于 `cc-pV6Z`
* - `aug-cc-pCVDZ`
  - H–Ar、Ga–Kr
  - \--
  - `cc-pCVDZ` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pVDZ`
* - `aug-cc-pCVTZ`
  - H–Ar、Ga–Kr
  - \--
  - `cc-pCVTZ` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pVTZ`
* - `aug-cc-pCVQZ`
  - H–Ar、Ga–Kr
  - \--
  - `cc-pCVQZ` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pVQZ`
* - `aug-cc-pCV5Z`
  - H–Ar、Ga–Kr
  - \--
  - `cc-pCV5Z` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pV5Z`
* - `aug-cc-pCV6Z`
  - H–He、B–Ne、Al–Ar
  - \--
  - `cc-pCV6Z` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pV6Z`

* - *含加权芯函数的芯极化基组*:
* - `cc-pwCVDZ`
  - H–Ar、Ca、Ga–Kr
  - \--
  - 对 H 和 He 等同于 `cc-pVDZ`
* - `cc-pwCVTZ`
  - H–Ar、Ca–Kr、Ag、Au
  - \--
  - 对 H 和 He 等同于 `cc-pVTZ`
* - `cc-pwCVQZ`
  - H–Ar、Ca–Kr
  - \--
  - 对 H 和 He 等同于 `cc-pVQZ`
* - `cc-pwCV5Z`
  - H–Ar、Ca–Kr
  - \--
  - 对 H 和 He 等同于 `cc-pV5Z`
* - `aug-cc-pwCVDZ`
  - H–Ar、Ga–Kr
  - \--
  - `cc-pwCVDZ` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pVDZ`
* - `aug-cc-pwCVTZ`
  - H–Ar、Sc–Kr、Ag、Au
  - \--
  - `cc-pwCVTZ` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pVTZ`
* - `aug-cc-pwCVQZ`
  - H–Ar、Sc–Kr
  - \--
  - `cc-pwCVQZ` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pVQZ`
* - `aug-cc-pwCV5Z`
  - H–Ar、Sc–Kr
  - \--
  - `cc-pwCV5Z` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pV5Z`

* - *赝势（ECP）版本：*
* - `cc-pVDZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra、U
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - 
* - `cc-pVTZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra、U
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - 
* - `cc-pVQZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra、U
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - 
* - `cc-pV5Z-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - 
* - `aug-cc-pVDZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - `cc-pVDZ-PP` 添加弥散函数的版本
* - `aug-cc-pVTZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - `cc-pVTZ-PP` 添加弥散函数的版本
* - `aug-cc-pVQZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - `cc-pVQZ-PP` 添加弥散函数的版本
* - `aug-cc-pV5Z-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - `cc-pV5Z-PP` 添加弥散函数的版本
* - `cc-pCVDZ-PP`
  - Ca、Sr、Ba、Ra
  - `SK-MCDHF-RSC`（Ca、Sr、Ba、Ra）
  - 
* - `cc-pCVTZ-PP`
  - Ca、Sr、Ba、Ra
  - `SK-MCDHF-RSC`（Ca、Sr、Ba、Ra）
  - 
* - `cc-pCVQZ-PP`
  - Ca、Sr、Ba、Ra
  - `SK-MCDHF-RSC`（Ca、Sr、Ba、Ra）
  - 
* - `cc-pCV5Z-PP`
  - Ca、Sr、Ba、Ra
  - `SK-MCDHF-RSC`（Ca、Sr、Ba、Ra）
  - 
* - `aug-cc-pCVDZ-PP`
  - Ca、Sr、Ba、Ra
  - `SK-MCDHF-RSC`（Ca、Sr、Ba、Ra）
  - `cc-pCVDZ-PP` 添加弥散函数的版本
* - `aug-cc-pCVTZ-PP`
  - Ca、Sr、Ba、Ra
  - `SK-MCDHF-RSC`（Ca、Sr、Ba、Ra）
  - `cc-pCVTZ-PP` 添加弥散函数的版本
* - `aug-cc-pCVQZ-PP`
  - Ca、Sr、Ba、Ra
  - `SK-MCDHF-RSC`（Ca、Sr、Ba、Ra）
  - `cc-pCVQZ-PP` 添加弥散函数的版本
* - `aug-cc-pCV5Z-PP`
  - Ca、Sr、Ba、Ra
  - `SK-MCDHF-RSC`（Ca、Sr、Ba、Ra）
  - `cc-pCV5Z-PP` 添加弥散函数的版本
* - `cc-pwCVDZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra、U
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - 
* - `cc-pwCVTZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra、U
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - 
* - `cc-pwCVQZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra、U
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - 
* - `cc-pwCV5Z-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - 
* - `aug-cc-pwCVDZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - `cc-pwCVDZ-PP` 添加弥散函数的版本
* - `aug-cc-pwCVTZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - `cc-pwCVTZ-PP` 添加弥散函数的版本
* - `aug-cc-pwCVQZ-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - `cc-pwCVQZ-PP` 添加弥散函数的版本
* - `aug-cc-pwCV5Z-PP`
  - Ca、Cu–Kr、Sr–Xe、Ba、Hf–Rn、Ra
  - `SK-MCDHF-RSC`（Ca、Cu–Kr、Sr–Xe、Ba、Hf–Ra、U）
  - `cc-pwCV5Z-PP` 添加弥散函数的版本

* - *针对超精细耦合常数优化：* 
* - `aug-cc-pVTZ-J`
  - H、B–F、Al–Cl、Sc–Zn、Se
  - \--
  - Sauer 为精确计算超精细耦合开发的基组

* - *W4 理论：*
* - `haV(T+d)Z`
  - H–Ar
  - \--
  - `cc-pVTZ`（H–Be、Na、Mg）、`aug-cc-pVTZ`（B–Ne）、`aug-cc-pVT(+d)Z`（Al–Ar）
* - `haV(Q+d)Z`
  - H–Ar
  - \--
  - `cc-pVQZ`（H–Be、Na、Mg）、`aug-cc-pVQZ`（B–Ne）、`aug-cc-pVQ(+d)Z`（Al–Ar）
* - `haV(5+d)Z`
  - H–Ar
  - \--
  - `cc-pV5Z`（H–Be、Na、Mg）、`aug-cc-pV5Z`（B–Ne）、`aug-cc-pV5(+d)Z`（Al–Ar）
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.f12)=
### F12 基组
```{index} F12 基组
```

这些是用于 [F12 计算](sec:modelchemistries.mdci.expcorrelation)的专用轨道基组（比常规的双重、三重和四重 ζ 基组更大！）。可用的 F12 基组见 {numref}`tab:essentialelements.basisset.builtin.f12`。所需的互补辅助基组（CABS）见 {numref}`tab:essentialelements.basisset.aux.cabs`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.f12)=
:::{flat-table} F12 基组。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - ECP
  - 说明
* - `cc-pVDZ-F12`
  - H–Ar
  - \--
  - 
* - `cc-pVTZ-F12`
  - H–Ar
  - \--
  - 
* - `cc-pVQZ-F12`
  - H–Ar
  - \--
  - 

* - *芯极化：*
* - `cc-pCVDZ-F12`
  - Li–Ar
  - \--
  - 
* - `cc-pCVTZ-F12`
  - Li–Ar
  - \--
  - 
* - `cc-pCVQZ-F12`
  - Li–Ar
  - \--
  - 

* - *赝势（ECP）版本：*
* - `cc-pVDZ-PP-F12`
  - Ga–Kr、In–Xe、Tl–Rn
  - `SK-MCDHF-RSC`（Ga–Kr、In–Xe、Tl–Rn）
  - 
* - `cc-pVTZ-PP-F12`
  - Ga–Kr、In–Xe、Tl–Rn
  - `SK-MCDHF-RSC`（Ga–Kr、In–Xe、Tl–Rn）
  - 
* - `cc-pVQZ-PP-F12`
  - Ga–Kr、In–Xe、Tl–Rn
  - `SK-MCDHF-RSC`（Ga–Kr、In–Xe、Tl–Rn）
  - 
:::
:::{raw} latex
\endgroup
:::


(sec:essentialelements.basisset.builtin.ano)=
### 原子自然轨道基组
```{index} ANO 基组
```

原子自然轨道（ANO）是一类特殊的基组，由使球对称的相关原子密度矩阵对角化的一组正交归一轨道构成。其设计思想是让每个基函数尽可能多地包含信息，以便在基函数数目给定时获得尽可能好的结果。这对相关计算尤为重要，因为基函数数目比原始高斯函数数目更为关键。ORCA 提供若干用 cc-pV6Z 的原始高斯函数构建的 ANO 基组（缺少 cc-pV6Z 时采用 pc-4）。{cite}`neese2011jctc`这些基组精度很高，在基函数数目相同的情况下明显优于相应的 cc-pV$n$Z 基组（但所含原始高斯函数多得多）。可用的 ANO 基组见 {numref}`tab:essentialelements.basisset.builtin.ano`。

:::{note}
* **aug-ANO-pV$n$Z：**全面增广，所加的极化函数组为 spd、spdf、
spdfg。计算开销几乎与高一级的基组相当。实际上，aug-ANO-pV$n$Z $=$ ANO-pV($n+1$)Z 去掉最高角动量极化函数后所得的基组。
* **saug-ANO-pV$n$Z：**仅增广一组 sp
函数。这可显著提高 SCF 能量的精度，但对相关能没有这种效果。
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.1}\Y{0.6}
:::
(tab:essentialelements.basisset.builtin.ano)=
:::{flat-table} 可用的原子自然轨道（ANO）基组。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - ECP
  - 说明

* - `ANO-SZ`
  - H–Ar、Sc–Zn
  - \--
  - 
* - `ANO-pVDZ`
  - H–Ar、Sc–Zn
  - \--
  - 
* - `ANO-pVTZ`
  - H–Ar、Sc–Zn
  - \--
  - 
* - `ANO-pVQZ`
  - H–Ar、Sc–Zn
  - \--
  - 
* - `ANO-pV5Z`
  - H–Ar、Sc–Zn
  - \--
  - 
* - `ANO-pV6Z`
  - H–Ar、Sc–Zn
  - \--
  - 
* - `aug-ANO-pVDZ`
  - H–Ar、Sc–Zn
  - \--
  - `ANO-pVDZ` 添加弥散函数的版本
* - `aug-ANO-pVTZ`
  - H–Ar、Sc–Zn
  - \--
  - `ANO-pVTZ` 添加弥散函数的版本
* - `aug-ANO-pVQZ`
  - H–Ar、Sc–Zn
  - \--
  - `ANO-pVQZ` 添加弥散函数的版本
* - `aug-ANO-pV5Z`
  - H–Ar、Sc–Zn
  - \--
  - `ANO-pV5Z` 添加弥散函数的版本
* - `saug-ANO-pVDZ`
  - H–Ar、Sc–Zn
  - \--
  - `ANO-pVDZ` 添加一组弥散 sp 函数的版本
* - `saug-ANO-pVTZ`
  - H–Ar、Sc–Zn
  - \--
  - `ANO-pVTZ` 添加一组弥散 sp 函数的版本
* - `saug-ANO-pVQZ`
  - H–Ar、Sc–Zn
  - \--
  - `ANO-pVQZ` 添加一组弥散 sp 函数的版本
* - `saug-ANO-pV5Z`
  - H–Ar、Sc–Zn
  - \--
  - `ANO-pV5Z` 添加一组弥散 sp 函数的版本
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.ano.efficient)=
#### 使用 ANO 基组进行高效计算

ANO 基组通常采用“一般收缩”，即对于给定的角动量，该角动量的所有原始高斯函数都参与构成该角动量的每个基函数。只有在原始高斯函数集足够大时，采用 ANO 才有意义，因此，除非在积分算法中采取专门措施，否则计算开销很容易变得很大。ORCA 提供适用于非相对论计算的高精度 ANO 基组，以及针对 ANO 基组的专用算法。即便如此，积分计算的开销仍然很大，只有将所有积分存储在磁盘上并按需重复使用，才能实现高效计算。

目前仅可使用[内置 ANO 基组](tab:essentialelements.basisset.builtin.ano)进行 ANO 计算。这些基组由 cc-pV6Z 的原始高斯函数构建，因此计算相当耗时。

:::{hint}
不建议使用 ANO 进行几何优化，因为效率会*非常*低。
:::

建议按以下方式使用 ANO：

```orcainput
! ano-pVTZ Conv TightSCF CCSD(T)
%maxcore 2000 
* int 0 1
C  0 0 0    0   0   0
O  1 0 0  1.2   0   0
H  1 2 0  1.1 120   0
H  1 2 3  1.1 120 180
*
```

所得结果如下：

```orca
ano-pVTZ:
E(SCF) = -113.920388785
E(corr)=   -0.427730189
```

作为比较，cc-pVTZ 的结果为：

```orca
cc-pVTZ:
E(SCF) = -113.911870901
E(corr)=   -0.421354947
```

因此，与相同规模的 cc 基组相比，采用 ANO 基组得到的 SCF 能量约低 8–9 mEh，相关能低近 2 mEh。ANO 结果通常比 cc 结果更接近基组极限，外推效果也很好（见 {ref}`sec:modelchemistries.mdci.basissetextrapolation` 节）。

需要注意的是，此作业会存储全部积分。视所用系统和可接受的耗时而定，这种做法可用于最多约含 300–500 个基函数的计算。ORCA 的电子相关计算模块已经重写，能够高效处理这些已存储的积分。因此，也可以使用 `! MO-CCSD(T) ` 或 `! AO-CCSD(T) `，两者的效率都很高。

不过，生成并存储全部四指标积分很快就会成为沉重负担。因此，将 ANO 基组与 RI-JK 技术结合使用尤其有效。例如：

```orca
! ano-pVTZ cc-pVTZ/JK RI-JK Conv TightSCF RI-CCSD(T)
```

这种做法对 SCF 很有效，即使采用 ANO 基组，也能高效完成规模大得多的计算。RI-MP2 计算同样可以高效进行。然而，对于 CCSD(T) 等高阶相关方法，顺理成章的选择是 RI-CCSD(T)，但其效率明显低于基于 AO 或 MO 的 CCSD(T)（耗时约为后者的两倍）。为此，ORCA 实现了一种混合方法，利用 RI 近似生成全部四指标积分。可通过关键词 "RI-AO" 启用该方法：

```orca
! ano-pVTZ cc-pVTZ/JK RI-AO Conv TightSCF AO-CCSD(T)
```

在这种情况下，AO-CCSD(T) 和 MO-CCSD(T) 都能高效运行。当然，这仍未解决四指标积分的存储瓶颈。如果存储确实成为制约因素，就必须使用 RI-CCSD(T)。本例的总能量误差小于 0.1 mEh。

:::{warning}
常规 RI 计算不支持使用第二套拟合基组，尝试这样做会得到不一致的结果。因此，请只使用一套辅助基组！
:::

(sec:essentialelements.basisset.builtin.misc)=
### 其他基组与专用基组

其他可用的专用基组及杂项基组见 {numref}`tab:essentialelements.basisset.builtin.misc`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::

(tab:essentialelements.basisset.builtin.misc)=
:::{flat-table} 可用的其他基组和专用基组。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - ECP
  - 说明

* - `D95`
  - H, Li, B--Ne, Al--Cl
  - \--
  - Dunning 双重 $\zeta$ 基组 
* - `D95p`
  - H, Li, B--Ne, Al--Cl
  - \--
  - `D95` 的极化版本
* - `EPR-II`
  - H, B--F
  - \--
  - Barone 用于 EPR 计算的双重 $\zeta$ 基组
* - `EPR-III`
  - H, B--F
  - \--
  - Barone 用于 EPR 计算的三重 $\zeta$ 基组
* - `IGLO-II`
  - H, B--F, Al--Cl
  - \--
  - Kutzelnigg 用于 NMR 和 EPR 计算的基组。
* - `IGLO-III`
  - H, B--F, Al--Cl
  - \--
  - Kutzelnigg 用于 NMR 和 EPR 计算的较大基组。
* - `UGBS`
  - H--Th, Pu--Am, Cf--Lr
  - \--
  - 通用高斯基组。
* - `CP`
  - Sc–Zn
  - \--
  - 
* - `CP(PPP)`
  - Sc–Zn
  - \--
  - 
* - `Wachters+f`
  - Sc–Cu
  - \--
  - 
* - `W1-mtsmall`
  - H–Ar
  - \--
  - W1 理论基组
* - `W1-DZ`
  - H–Ar
  - \--
  - W1 理论基组
* - `W1-TZ`
  - H–Ar
  - \--
  - W1 理论基组
* - `W1-QZ`
  - H–Ar
  - \--
  - W1 理论基组
* - `W1-Opt`
  - H–Ar
  - \--
  - W1 理论基组
* - `MINI`
  - H--Ca
  - \--
  - Huzinaga 的极小基组。
* - `MINIS`
  - H--Ca
  - \--
  - MINI 的缩放版本
* - `MIDI`
  - H--Na, Al--K
  - \--
  - Huzinaga 的价层双重 $\zeta$ 基组
* - `MINIX`
  - H–Lr
  - `def-ECP`（Rb–Lr）
  - Grimme 组合多种小基组而成（见 {numref}`tab:modelchemistries.3cmethods.minix`），用于 [HF-3c](sec:modelchemistries.3cmethods.hf3c)。
* - `def2-mSVP`
  - H–Lr
  - `def2-ECP`（Rb--Rn），`def-ECP`（Fr--Lr）
  - 用于 [PBEh-3c](sec:modelchemistries.3cmethods.pbeh3c) 和 [B3LYP-3c](sec:modelchemistries.3cmethods.b3lyp3c)
* - `def2-mTZVP`
  - H–Lr
  - `def2-ECP`（Rb--Rn），`def-ECP`（Fr--Lr）
  - 用于 [B97-3c](sec:modelchemistries.3cmethods.b973c)
* - `def2-mTZVPP`
  - H–Lr
  - `def2-ECP`（Rb--Rn），`def-ECP`（Fr--Lr）
  - 用于 [r²SCAN-3c](sec:modelchemistries.3cmethods.r2scan3c)
* - `vDZP`
  - H–Rn
  - `vDZP-ECP`（B--Rn）
  - Grimme 等人针对分子优化的极化价层双重 $\zeta$ 基组，用于 [$\omega$B97X-3c](sec:modelchemistries.3cmethods.wb97x3c)。{cite}`grimme2022wb97x3c`
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.rel)=
## 相对论基组

采用 [DKH](sec:essentialelements.relativistic.dkh)、[ZORA](sec:essentialelements.relativistic.zora) 或 [X2C](sec:essentialelements.relativistic.x2c) 方法进行标量相对论计算时，通常需要专门优化或重新收缩的基组，详见 {ref}`sec:essentialelements.relativistic.basissets`。ORCA 提供多种适用的基组，包括重新收缩的 [Karlsruhe](sec:essentialelements.basisset.builtin.rel.def2) 基组、[SARC](sec:essentialelements.basisset.builtin.rel.sarc) 和 [SARC2](sec:essentialelements.basisset.builtin.rel.sarc2) 基组，以及多种经过优化的全电子[相关一致性](sec:essentialelements.basisset.builtin.rel.cc)基组。可用的辅助基组选项包括 `SARC/J` 和 `AutoAux` 等，见 {numref}`sec:essentialelements.basisset.aux`。

(sec:essentialelements.basisset.builtin.rel.ahlrichs)=
### 重收缩 Ahlrichs 基组
```{index} DKS 基组, ZORA 基组
```

原始 Ahlrichs 基组经相对论重新收缩后的可用变体见 {numref}`tab:essentialelements.basisset.builtin.rel.ahlrichs`。有关带有 "old-" 前缀的旧版定义的由来，见 {ref}`sec:essentialelements.basisset.builtin.ahlrichs` 节。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.rel.ahlrichs)=
:::{flat-table} 相对论重收缩 Ahlrichs 基组。RH 表示相对论哈密顿量。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - RH
  - 说明

* - `DKH-SV(P)`
  - H–Kr
  - DKH2
  - 
* - `DKH-SVP`
  - H–Kr
  - DKH2
  - 
* - `DKH-TZV(P)`
  - H–Kr
  - DKH2
  - 
* - `DKH-TZVP`
  - H–Kr
  - DKH2
  - 
* - `DKH-TZVPP`
  - H–Kr
  - DKH2
  - 
* - `DKH-QZVP`
  - H–Kr
  - DKH2
  - 
* - `DKH-QZVPP`
  - H–Kr
  - DKH2
  -
* - `ZORA-SV(P)`
  - H–Kr
  - ZORA
  - 
* - `ZORA-SVP`
  - H–Kr
  - ZORA
  - 
* - `ZORA-TZV(P)`
  - H–Kr
  - ZORA
  - 
* - `ZORA-TZVP`
  - H–Kr
  - ZORA
  - 
* - `ZORA-TZVPP`
  - H–Kr
  - ZORA
  - 
* - `ZORA-QZVP`
  - H–Kr
  - ZORA
  - 
* - `ZORA-QZVPP`
  - H–Kr
  - ZORA
  - 
* - *旧版定义（不推荐使用！）*
* - `old-DKH-SV(P)`
  - H--I
  - DKH2
  - 
* - `old-DKH-SVP`
  - H--I
  - DKH2
  - 
* - `old-DKH-TZV(P)`
  - H--I
  - DKH2
  - 
* - `old-DKH-TZVP`
  - H--I
  - DKH2
  - 
* - `old-DKH-TZVPP`
  - H--I
  - DKH2
  - 
* - `old-ZORA-SV(P)`
  - H--I
  - ZORA
  - 
* - `old-ZORA-SVP`
  - H--I
  - ZORA
  - 
* - `old-ZORA-TZV(P)`
  - H--I
  - ZORA
  - 
* - `old-ZORA-TZVP`
  - H--I
  - ZORA
  - 
* - `old-ZORA-TZVPP`
  - H--I
  - ZORA
  - 
:::
:::{raw} latex
\endgroup
:::


(sec:essentialelements.basisset.builtin.rel.def2)=
### 重收缩 Karlsruhe def2 基组

全电子 def2 基组适用于 [DKH](sec:essentialelements.relativistic.dkh) 和 [ZORA](sec:essentialelements.relativistic.zora) 的版本见 {numref}`tab:essentialelements.basisset.builtin.rel.def2`。这些基组保留原始 def2 基组的指数，但对每种角动量仅保留一个收缩函数（因此基组规模略大），收缩系数适用于相应的标量相对论哈密顿算符。这些基组可与较重元素的 [SARC](sec:essentialelements.basisset.builtin.rel.sarc) 和 [SARC2](sec:essentialelements.basisset.builtin.rel.sarc2) 基组配合使用。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.4}\Y{0.2}\Y{0.2}\Y{0.2}
:::
(tab:essentialelements.basisset.builtin.rel.def2)=
:::{flat-table} 相对论重收缩 Karlsruhe 基组。RH 表示相对论哈密顿量。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - RH
  - 说明

* - `DKH-def2-SVP`
  - H–Kr
  - DKH2
  - 
* - `DKH-def2-SV(P)`
  - H–Kr
  - DKH2
  - 
* - `DKH-def2-TZVP`
  - H–Kr
  - DKH2
  - 
* - `DKH-def2-TZVP(-f)`
  - H–Kr
  - DKH2
  - 
* - `DKH-def2-TZVPP`
  - H–Kr
  - DKH2
  - 
* - `DKH-def2-QZVPP`
  - H–Kr
  - DKH2
  -
* - `ZORA-def2-SVP`
  - H–Kr
  - ZORA
  - 
* - `ZORA-def2-SV(P)`
  - H–Kr
  - ZORA
  - 
* - `ZORA-def2-TZVP`
  - H–Kr
  - ZORA
  - 
* - `ZORA-def2-TZVP(-f)`
  - H–Kr
  - ZORA
  - 
* - `ZORA-def2-TZVPP`
  - H–Kr
  - ZORA
  - 
* - `ZORA-def2-QZVPP`
  - H–Kr
  - ZORA
  - 
* - *最小增广*（采用 Truhlar 等人的方案{cite}`Zheng:2010iz`）
* - `ma-DKH-def2-SVP`
  - H–Kr
  - DKH2
  -
* - `ma-DKH-def2-SV(P)`
  - H–Kr
  - DKH2
  -
* - `ma-DKH-def2-TZVP`
  - H–Kr
  - DKH2
  -
* - `ma-DKH-def2-TZVP(-f)`
  - H–Kr
  - DKH2
  -
* - `ma-DKH-def2-TZVPP`
  - H–Kr
  - DKH2
  -
* - `ma-DKH-def2-QZVPP`
  - H–Kr
  - DKH2
  -
* - `ma-ZORA-def2-SVP`
  - H–Kr
  - ZORA
  -
* - `ma-ZORA-def2-SV(P)`
  - H–Kr
  - ZORA
  -
* - `ma-ZORA-def2-TZVP`
  - H–Kr
  - ZORA
  -
* - `ma-ZORA-def2-TZVP(-f)`
  - H–Kr
  - ZORA
  -
* - `ma-ZORA-def2-TZVPP`
  - H–Kr
  - ZORA
  -
* - `ma-ZORA-def2-QZVPP`
  - H–Kr
  - ZORA
  -
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.rel.sarc)=
### SARC 基组
```{index} SARC 基组
```

分段收缩的全电子相对论收缩（SARC）基组适用于 DKH2 和 ZORA 哈密顿算符。{cite}`Pantazis2008,Buehl2008,Pantazis2009,Pantazis2011,Pantazis2012,Rolfes2020` 可用的 SARC 基组见 {numref}`tab:essentialelements.basisset.builtin.rel.sarc`。

:::{tip}
对于镧系元素体系的波函数计算，特别推荐使用极化函数更丰富的 [SARC2 基组](sec:essentialelements.basisset.builtin.rel.sarc) {cite}`aravenaSARC2`。
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.rel.sarc)=
:::{flat-table} 相对论 SARC 基组。 RH 表示相对论哈密顿量。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - RH
  - 说明
* - `SARC-DKH-SVP`
  - Hf--Hg
  - DKH2
  - 
* - `SARC-DKH-TZVP`
  - Rb--Rn, Ac--Lr
  - DKH2
  - 
* - `SARC-DKH-TZVPP`
  - Rb--Rn, Ac--Lr
  - DKH2
  - 
* - `SARC-ZORA-SVP`
  - Hf--Hg
  - ZORA
  - 
* - `SARC-ZORA-TZVP`
  - Rb--Rn, Ac--Lr
  - ZORA
  - 
* - `SARC-ZORA-TZVPP`
  - Rb--Rn, Ac--Lr
  - ZORA
  - 
:::
:::{raw} latex
\endgroup
:::

:::{note}
*SARC/J 是适用于所有 SARC 轨道基组的通用库仑拟合辅助基组。*
:::

(sec:essentialelements.basisset.builtin.rel.sarc2)=
### SARC2 基组

用于镧系元素的 SARC2 基组是价层四重 ζ 品质的 SARC 基组，含有经 NEVPT2 优化的 (3g2h) 极化函数。{cite}`aravenaSARC2` 这些基组适合用相关波函数方法进行高精度计算。可用的 SARC2 基组见 {numref}`tab:essentialelements.basisset.builtin.rel.sarc2`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.rel.sarc2)=
:::{flat-table} 相对论 SARC2 基组。 RH 表示相对论哈密顿量。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - ECP
  - 说明

* - `SARC2-DKH-QZV`
  - La--Lu
  - DKH2
  - 
* - `SARC2-DKH-QZVP`
  - La--Lu
  - DKH2
  - 
* - `SARC2-ZORA-QZV`
  - La--Lu
  - ZORA
  - 
* - `SARC2-ZORA-QZVP`
  - La--Lu
  - ZORA
  - 
:::
:::{raw} latex
\endgroup
:::

:::{note}
每套基组都配有一套大型专用 /JK 辅助基组，用于同时拟合库仑项和交换项（参见 {numref}`tab:essentialelements.basisset.aux.auxjk`）。
:::

(sec:essentialelements.basisset.builtin.rel.karlsruhex2c)=
### Karlsruhe x2c 基组

采用 X2C 哈密顿算符计算时，可使用覆盖至 Rn 的全电子基组。{cite}`Weigend2017-x2c-XVP` 带 "-s" 后缀的变体（如 `x2c-TZVPall-s`）增添了紧致函数，用于 NMR 屏蔽常数计算。{cite}`Weigend2019-x2c-XVP-s` 带 "-2c" 后缀的变体（如 `x2c-TZVPall-2c`）用于包含自旋–轨道耦合的双分量计算（**注意，*ORCA* 尚未实现双分量计算**）。该系列可用的基组见 {numref}`tab:essentialelements.basisset.builtin.rel.karlsruhex2c`。

:::{tip}
这些基组可与 `x2c/J` 或 `AutoAux` 辅助基组选项配合使用。
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.rel.karlsruhex2c)=
:::{flat-table} 针对 x2c 哈密顿量优化的 Karlsruhe 基组。{cite}`Weigend2017-x2c-XVP` RH 表示相对论哈密顿量。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - RH
  - 说明
* - `x2c-SV(P)all`
  - H–Rn
  - X2C
  - 
* - `x2c-SVPall`
  - H–Rn
  - X2C
  - 
* - `x2c-TZVPall`
  - H–Rn
  - X2C
  - 
* - `x2c-TZVPPall`
  - H–Rn
  - X2C
  - 
* - `x2c-QZVPall`
  - H–Rn
  - X2C
  - 
* - `x2c-QZVPPall`
  - H–Rn
  - X2C
  -
* - *针对 NMR 屏蔽常数优化*{cite}`Weigend2019-x2c-XVP-s`
* - `x2c-SV(P)all-s`
  - H–Rn
  - X2C
  - 
* - `x2c-SVPall-s`
  - H–Rn
  - X2C
  - 
* - `x2c-TZVPall-s`
  - H–Rn
  - X2C
  - 
* - `x2c-TZVPPall-s`
  - H–Rn
  - X2C
  - 
* - `x2c-QZVPall-s`
  - H–Rn
  - X2C
  - 
* - `x2c-QZVPPall-s`
  - H–Rn
  - X2C
  - 
* - *双分量版本*（尚无匹配的哈密顿量！）
* - `x2c-SV(P)all-2c`
  - H–Rn
  - SO-X2C
  - 
* - `x2c-SVPall-2c`
  - H–Rn
  - SO-X2C
  - 
* - `x2c-TZVPall-2c`
  - H–Rn
  - SO-X2C
  - 
* - `x2c-TZVPPall-2c`
  - H–Rn
  - SO-X2C
  - 
* - `x2c-QZVPall-2c`
  - H–Rn
  - SO-X2C
  - 
* - `x2c-QZVPPall-2c`
  - H–Rn
  - SO-X2C
  - 
* - `x2c-QZVPall-2c-s`
  - H–Rn
  - SO-X2C
  - 
* - `x2c-QZVPPall-2c-s`
  - H–Rn
  - SO-X2C
  - 
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.rel.sapporo)=
### 相对论 Sapporo 基组

针对 DKH3 哈密顿算符和有限核模型优化的 [Sapporo 基组](sec:essentialelements.basisset.builtin.sapporo)相对论变体见 {numref}`tab:essentialelements.basisset.builtin.rel.sapporo`。

:::{raw} latex
\begingroup
\footnotesize
:::
:::{tabularcolumns} \Y{0.3}\Y{0.1}\Y{0.1}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.rel.sapporo)=
:::{flat-table} 相对论 Sapporo 基组。 RH 表示相对论哈密顿量。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - RH
  - 说明

* - `Sapporo-DKH3-DZP-2012`
  - K--Rn
  - DKH3
  - 针对 DKH3 和有限大小的原子核优化
* - `Sapporo-DKH3-TZP-2012`
  - K--Rn
  - DKH3
  - 
* - `Sapporo-DKH3-QZP-2012`
  - K--Rn
  - DKH3
  - 
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.builtin.rel.cc)=
### 相对论相关一致 基组

[相关一致性基组](sec:essentialelements.basisset.builtin.cc)的相对论变体见 {numref}`tab:essentialelements.basisset.builtin.rel.cc`。

:::{raw} latex
\begingroup
\footnotesize
:::
:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.1}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.rel.cc)=
:::{flat-table} 相对论相关一致基组。 RH 表示相对论哈密顿量。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - RH
  - 说明

* - `cc-pVDZ-DK`
  - H–Ar、Sc–Kr
  - DKH2
  - 
* - `cc-pVTZ-DK`
  - H--Ar, Sc--Kr, Y--Xe, Hf--Rn
  - DKH2
  - 
* - `cc-pVQZ-DK`
  - H--Ar, Sc--Kr, In--Xe, Tl--Rn
  - DKH2
  - 
* - `cc-pV5Z-DK`
  - H–Ar、Sc–Kr
  - DKH2
  - 
* - `cc-pVDZ-DK3`
  - U
  - DKH3
  - 用于 3 阶 DKH
* - `cc-pVTZ-DK3`
  - U
  - DKH3
  - 
* - `cc-pVQZ-DK3`
  - U
  - DKH3
  - 
* - `aug-cc-pVDZ-DK`
  - H–Ar、Sc–Kr
  - DKH2
  - `cc-pVDZ-DK` 添加弥散函数的版本
* - `aug-cc-pVTZ-DK`
  - H--Ar, Sc--Kr, Y--Xe, Hf--Rn
  - DKH2
  - `cc-pVTZ-DK` 添加弥散函数的版本
* - `aug-cc-pVQZ-DK`
  - H--Ar, Sc--Kr, In--Xe, Tl--Rn
  - DKH2
  - `cc-pVQZ-DK` 添加弥散函数的版本
* - `aug-cc-pV5Z-DK`
  - H–Ar、Sc–Kr
  - DKH2
  - `cc-pV5Z-DK` 添加弥散函数的版本
* - `cc-pwCVDZ-DK`
  - H--Be, Na--Mg, Ca--Zn
  - DKH2
  - 对 H 和 He 等同于 `cc-pVDZ-DK`
* - `cc-pwCVTZ-DK`
  - H--Be, Na--Mg, Ca--Zn, Y--Xe, Hf--Rn
  - DKH2
  - 对 H 和 He 等同于 `cc-pVTZ-DK`
* - `cc-pwCVQZ-DK`
  - H--Be, Na--Mg, Ca--Zn, In--Xe, Tl--Rn
  - DKH2
  - 对 H 和 He 等同于 `cc-pVQZ-DK`
* - `cc-pwCV5Z-DK`
  - H--Be, Na--Mg, Ca--Zn
  - DKH2
  - 对 H 和 He 等同于 `cc-pV5Z-DK`
* - `cc-pwCVDZ-DK3`
  - U
  - DKH3
  - 
* - `cc-pwCVTZ-DK3`
  - U
  - DKH3
  - 
* - `cc-pwCVQZ-DK3`
  - U
  - DKH3
  - 
* - `aug-cc-pwCVDZ-DK`
  - H--Be, Na--Mg, Sc--Zn
  - DKH2
  - `cc-pwCVDZ-DK` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pVDZ-DK`
* - `aug-cc-pwCVTZ-DK`
  - H--Be, Na--Mg, Sc--Zn, Y--Xe, Hf--Rn
  - DKH2
  - `cc-pwCVTZ-DK` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pVTZ-DK`
* - `aug-cc-pwCVQZ-DK`
  - H--Be, Na--Mg, Sc--Zn, In--Xe, Tl--Rn
  - DKH2
  - `cc-pwCVQZ-DK` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pVQZ-DK`
* - `aug-cc-pwCV5Z-DK`
  - H--Be, Na--Mg, Sc--Zn
  - DKH2
  - `cc-pwCV5Z-DK` 添加弥散函数的版本，对 H 和 He 等同于 `aug-cc-pV5Z-DK`
:::
:::{raw} latex
\endgroup
:::

### 相对论收缩 ANO 基组

Roos 等人针对 DKH2 哈密顿算符开发了相对论收缩 ANO 基组。完整列表见 {numref}`tab:essentialelements.basisset.builtin.rel.ano`。

:::{raw} latex
\begingroup
\footnotesize
:::
:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(tab:essentialelements.basisset.builtin.rel.ano)=
:::{flat-table} 相对论收缩 ANO 基组。 RH 表示相对论哈密顿量。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 基组
  - 元素
  - RH
  - 说明

* - `ANO-RCC-Full`
  - H--Cm
  - DKH2
  - 完整的 ANO-RCC 基组。
* - `ANO-RCC-DZP`
  - H--Cm
  - DKH2
  - `ANO-RCC-Full` 的双重 $\zeta$ 收缩形式。
* - `ANO-RCC-TZP`
  - H--Cm
  - DKH2
  - `ANO-RCC-Full` 的三重 $\zeta$ 收缩形式。
* - `ANO-RCC-QZP`
  - H--Cm
  - DKH2
  - `ANO-RCC-Full` 的四重 $\zeta$ 收缩形式。
:::
:::{raw} latex
\endgroup
:::

```{index} AuxJ, AuxJK, AuxC, CABS
```
(sec:essentialelements.basisset.aux)=
## 辅助基组
```{index} 辅助基组
```

[恒等分解（RI）](sec:essentialelements.ri)技术可加速多种类型的计算。使用任何 RI 方法时，除了选定的[轨道基组](sec:essentialelements.basisset.builtin)，还需指定合适的辅助基组。ORCA 为 [`AuxJ`](tab:essentialelements.basisset.aux.auxj)、[`AuxJK`](tab:essentialelements.basisset.aux.auxjk)、[`AuxC`](tab:essentialelements.basisset.aux.auxc) 和 [`CABS`](tab:essentialelements.basisset.aux.cabs) 提供了多种内置辅助基组，还提供了名为 [AutoAux](sec:essentialelements.basisset.aux.autoaux) 的辅助基组自动生成方法。也可从外部文件读取辅助基组，详见 {numref}`sec:essentialelements.basisset.file`。

:::{note}
`AuxJ`、`AuxJK`、`AuxC` 和 `CABS` 的区别及正确指定方式见[上文](par:essentialelements.basisset.basicusage.aux)。
:::

(sec:essentialelements.basisset.aux.auxj)=
### 库仑拟合辅助基组（`AuxJ`）
{numref}`tab:essentialelements.basisset.aux.auxj` 所列的辅助基组适用于 [RI-J](sec:essentialelements.ri.rij)、[RIJDX/RIJONX](sec:essentialelements.ri.rijonx) 和 [RIJCOSX](sec:essentialelements.ri.rijcosx) 近似。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.25}\Y{0.25}\Y{0.5}
:::
(tab:essentialelements.basisset.aux.auxj)=
:::{flat-table} 可用的库仑拟合辅助基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词 
  - 元素
  - 说明
* - `def2/J` 
  - H–Lr
  - Weigend 的“通用”库仑拟合基组，适用于所有 [def2](sec:essentialelements.basisset.builtin.def2) 和 [def](sec:essentialelements.basisset.builtin.ahlrichs) 型基组。其前提是对 Kr 之后的元素使用 ECP（请勿与 DKH/ZORA/X2C 配合使用）。
* - `def2-mTZVP/J` 
  - H–Lr
  -  
* - `def2-mTZVPP/J` 
  - H--Lr
  -
* - `x2c/J` 
  - H–Rn
  - Weigend 为全电子 [x2c-XVPall](sec:essentialelements.basisset.builtin.rel.karlsruhex2c) 基组开发的库仑拟合基组
* - `SARC/J` 
  - H--Rn, Ac--Lr
  - 用于全电子计算的通用库仑拟合基组。对截至 Kr 的元素采用解除收缩的 def2/J，对周期表中的其余元素采用我们自行开发的辅助基组。在 DKH 或 ZORA 计算中，适合与[重新收缩的全电子 def2](sec:essentialelements.basisset.builtin.rel.def2) 基组（截至 Kr）及较重元素的 [SARC](sec:essentialelements.basisset.builtin.rel.sarc) 基组配合使用。
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.aux.auxjk)=
### 库仑与交换拟合辅助基组（`AuxJK`）
```{index} AuxJK
```

{numref}`tab:essentialelements.basisset.aux.auxjk` 所列的辅助基组针对 [RI-JK](sec:essentialelements.ri.rijk) 近似进行了优化。它们也可可靠地用于 [RI-J](sec:essentialelements.ri.rij)、[RIJDX/RIJONX](sec:essentialelements.ri.rijonx) 或 [RIJCOSX](sec:essentialelements.ri.rijcosx)，但此时必须在 `%basis` 块中将其指定给 `AuxJ`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.25}\Y{0.25}\Y{0.5}
:::
(tab:essentialelements.basisset.aux.auxjk)=
:::{flat-table} 可用的库仑与交换拟合辅助基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词 
  - 元素
  - 说明
* - `def2/JK` 
  - H–Rn
  - 用于所有 [def2](sec:essentialelements.basisset.builtin.def2) 基组的库仑项与交换项联合拟合
* - `def2/JKsmall` 
  - H--Ra, Th--Lr
  - `def2/JK` 的精简版本
* - `cc-pVTZ/JK` 
  - H, B--F, Al--Cl, Ga--Br
  - {rspan}`2` 配合相应的 cc-pV$n$Z 轨道基组使用
* - `cc-pVQZ/JK` 
  - H, B--F, Al--Cl, Ga--Br
* - `cc-pV5Z/JK` 
  - H, B--F, Al--Cl, Ga--Br
* - `aug-cc-pVTZ/JK` 
  - H, B--F, Al--Cl, Ga--Br
  - {rspan}`2` 配合相应的 aug-cc-pV$n$Z 轨道基组使用
* - `aug-cc-pVQZ/JK` 
  - H, B--F, Al--Cl, Ga--Br
* - `aug-cc-pV5Z/JK` 
  - H, B--F, Al--Cl, Ga--Br
* - `SARC2-DKH-QZV/JK` 
  - La--Lu
  -
* - `SARC2-DKH-QZVP/JK` 
  - La--Lu
  -
* - `SARC2-ZORA-QZV/JK` 
  - La--Lu
  -
* - `SARC2-ZORA-QZVP/JK` 
  - La--Lu
  -
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.aux.auxc)=
### 相关方法的辅助基组（`AuxC`）
适用于后 (CAS)SCF 动态电子相关方法的辅助基组见 {numref}`tab:essentialelements.basisset.aux.auxc`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.25}\Y{0.25}\Y{0.5}
:::
(tab:essentialelements.basisset.aux.auxc)=
:::{flat-table} 可用于相关方法的辅助基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词 
  - 元素
  - 说明
* - `def2-SVP/C` 
  - H–Rn
  - {rspan}`7` 配合相应的 def2 轨道基组使用
* - `def2-TZVP/C` 
  - H–Rn
* - `def2-TZVPP/C` 
  - H–Rn
* - `def2-QZVPP/C` 
  - H–Rn
* - `def2-SVPD/C` 
  - H--La, Hf--Rn
* - `def2-TZVPD/C` 
  - H--La, Hf--Rn
* - `def2-TZVPPD/C` 
  - H--La, Hf--Rn
* - `def2-QZVPPD/C` 
  - H--La, Hf--Rn
* - `cc-pVDZ/C` 
  - H–Ar、Ga–Kr
  - {rspan}`4` 配合相应的 cc-pV$n$Z 轨道基组使用
* - `cc-pVTZ/C` 
  - H–Ar、Sc–Kr
* - `cc-pVQZ/C` 
  - H–Ar、Sc–Kr
* - `cc-pV5Z/C` 
  - H–Ar、Ga–Kr
* - `cc-pV6Z/C` 
  - H–He、B–Ne、Al–Ar
* - `aug-cc-pVDZ/C`
  - H--He, Be--Ne, Mg--Ar, Ga--Kr
  - {rspan}`4` 配合相应的 aug-cc-pV$n$Z 轨道基组使用
* - `aug-cc-pVTZ/C`
  - H--He, Be--Ne, Mg--Ar, Sc--Kr
* - `aug-cc-pVQZ/C`
  - H--He, Be--Ne, Mg--Ar, Sc--Kr
* - `aug-cc-pV5Z/C`
  - H--Ne, Al--Ar, Ga--Kr
* - `aug-cc-pV6Z/C` 
  - H–He、B–Ne、Al–Ar
* - `cc-pwCVDZ/C` 
  - H--He, B--Ne, Al--Ar, Ga--Kr
  - {rspan}`3` 配合相应的 cc-pwCV$n$Z 轨道基组使用，对 H 和 He 等同于 `cc-pV$n$Z/C`
* - `cc-pwCVTZ/C` 
  - H--He, B--Ne, Al--Ar, Sc--Kr
* - `cc-pwCVQZ/C` 
  - H--He, B--Ne, Al--Ar, Ga--Kr
* - `cc-pwCV5Z/C` 
  - H--Ne, Al--Ar
* - `aug-cc-pwCVDZ/C` 
  - H--He, B--Ne, Al--Ar, Ga--Kr
  - {rspan}`3` 配合相应的 aug-cc-pwCV$n$Z 轨道基组使用，对 H 和 He 等同于 `aug-cc-pV$n$Z/C` 
* - `aug-cc-pwCVTZ/C` 
  - H--He, B--Ne, Al--Ar, Sc--Kr
* - `aug-cc-pwCVQZ/C` 
  - H--He, B--Ne, Al--Ar, Ga--Kr
* - `aug-cc-pwCV5Z/C` 
  - H--Ne, Al--Ar
* - `cc-pVDZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
  - {rspan}`2` 配合相应的 cc-pV$n$Z-PP 轨道基组使用
* - `cc-pVTZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
* - `cc-pVQZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
* - `aug-cc-pVDZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
  - {rspan}`2` 配合相应的 aug-cc-pV$n$Z-PP 轨道基组使用
* - `aug-cc-pVTZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
* - `aug-cc-pVQZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
* - `cc-pwCVDZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
  - {rspan}`2` 配合相应的 cc-pwCV$n$Z-PP 轨道基组使用
* - `cc-pwCVTZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
* - `cc-pwCVQZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
* - `aug-cc-pwCVDZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
  - {rspan}`2` 配合相应的 aug-cc-pwCV$n$Z-PP 轨道基组使用
* - `aug-cc-pwCVTZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
* - `aug-cc-pwCVQZ-PP/C` 
  - Cu--Kr, Y--Xe, Hf--Rn
* - `cc-pVDZ-F12-MP2Fit` 
  - H–Ar
  - {rspan}`2` 配合相应的 cc-pV$n$Z-F12 轨道基组使用
* - `cc-pVTZ-F12-MP2Fit` 
  - H–Ar
* - `cc-pVQZ-F12-MP2Fit` 
  - H–Ar
* - `cc-pVDZ-PP-F12-MP2Fit` 
  - Ga–Kr、In–Xe、Tl–Rn
  - {rspan}`2` 配合相应的 cc-pV$n$Z-PP-F12 轨道基组使用
* - `cc-pVTZ-PP-F12-MP2Fit` 
  - Ga–Kr、In–Xe、Tl–Rn
* - `cc-pVQZ-PP-F12-MP2Fit` 
  - Ga–Kr、In–Xe、Tl–Rn
* - `cc-pCVDZ-F12-MP2Fit` 
  - Li–Ar
  - {rspan}`2` 配合相应的 cc-pCV$n$Z-F12 轨道基组使用
* - `cc-pCVTZ-F12-MP2Fit`
  - Li–Ar
* - `cc-pCVQZ-F12-MP2Fit` 
  - Li–Ar
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.aux.cabs)=
### F12 的互补辅助基组（`CABS`）
[F12 方法](sec:modelchemistries.mdci.expcorrelation)可用的 CABS 选项见 {numref}`tab:essentialelements.basisset.aux.cabs`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.25}\Y{0.25}\Y{0.5}
:::
(tab:essentialelements.basisset.aux.cabs)=
:::{flat-table} F12 方法可用的互补辅助基组。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词 
  - 元素
  - 说明
* - `cc-pVDZ-F12-CABS` 
  - H, B--Ne, Al--Ar
  - {rspan}`2` 配合相应的 cc-pV$n$Z-F12 轨道基组使用
* - `cc-pVTZ-F12-CABS` 
  - H, B--Ne, Al--Ar
* - `cc-pVQZ-F12-CABS` 
  - H, B--Ne, Al--Ar
* - `cc-pVDZ-F12-OptRI` 
  - H–Ar
  - {rspan}`2` 与上方的 cc-pV$n$Z-F12-CABS 基组相同
* - `cc-pVTZ-F12-OptRI`
  - H–Ar
* - `cc-pVQZ-F12-OptRI` 
  - H–Ar
* - `cc-pVDZ-PP-F12-OptRI` 
  - Ga–Kr、In–Xe、Tl–Rn
  - {rspan}`2` 配合相应的 cc-pV$n$Z-PP-F12 轨道基组使用
* - `cc-pVTZ-PP-F12-OptRI` 
  - Ga–Kr、In–Xe、Tl–Rn
* - `cc-pVQZ-PP-F12-OptRI` 
  - Ga–Kr、In–Xe、Tl–Rn
* - `aug-cc-pVDZ-PP-OptRI` 
  - Cu--Zn, Ag--Cd, Au--Hg
  - {rspan}`3` 配合相应的 aug-cc-pV$n$Z-PP-F12 轨道基组使用
* - `aug-cc-pVTZ-PP-OptRI` 
  - Cu--Zn, Ag--Cd, Au--Hg
* - `aug-cc-pVQZ-PP-OptRI` 
  - Cu--Zn, Ag--Cd, Au--Hg
* - `aug-cc-pV5Z-PP-OptRI` 
  - Cu--Zn, Ag--Cd, Au--Hg
* - `cc-pCVDZ-F12-OptRI` 
  - Li–Ar
  - {rspan}`2` 配合相应的 cc-pCV$n$Z-PP-F12 轨道基组使用
* - `cc-pCVTZ-F12-OptRI` 
  - Li–Ar
* - `cc-pCVQZ-F12-OptRI` 
  - Li–Ar
* - `aug-cc-pwCVDZ-PP-OptRI`
  - Cu--Zn, Ag--Cd, Au--Hg
  - {rspan}`3` 配合相应的 aug-cc-pwCV$n$Z-PP-F12 轨道基组使用
* - `aug-cc-pwCVTZ-PP-OptRI`
  - Cu--Zn, Ag--Cd, Au--Hg
* - `aug-cc-pwCVQZ-PP-OptRI`
  - Cu--Zn, Ag--Cd, Au--Hg
* - `aug-cc-pwCV5Z-PP-OptRI`
  - Cu--Zn, Ag--Cd, Au--Hg
:::
:::{raw} latex
\endgroup
:::

```{index} AutoAux
```
(sec:essentialelements.basisset.aux.autoaux)=
### 自动生成辅助基组（AutoAux）

如果所选轨道基组没有配套的辅助基组，可使用关键词 `AutoAux` 让 ORCA 自动生成。其指定方式与其他拟合基组相同：可在 `%basis` 块中将其设为 `AuxJ/AuxJK/AuxC` 变量的值，也可在简单输入行中将其作为独立关键词（此时三个 Aux 位置均使用相同的拟合基组）。也可为单个元素或原子指定 `AutoAux`，见 {ref}`sec:essentialelements.basisset.element` 和 {ref}`sec:essentialelements.basisset.atom` 节。生成的基组可用于库仑项、交换项和相关项的拟合，精度与优化的辅助基组相当，但规模可达后者的两倍。{cite}`autoaux` `AutoAux` 的可用设置及其默认值见 {numref}`tab:essentialelements.basisset.keywords.block`。

:::{note} 
ORCA 3.1 的生成流程与此有显著差异，所得结果也不同！为保持兼容性，仍可在 `%basis` 块中设置 `OldAutoAux true` 以使用旧版流程。 
:::

请注意，如果轨道基组含有弥散函数（如 aug-cc-pVXZ 系列基组），AutoAux 拟合基组中的函数可能线性相关或近似线性相关。此时，库仑度量矩阵的 Cholesky 分解会失败，程序很可能崩溃。可使用 `!PrintBasis` 打印有问题的辅助基组，再手动删除最弥散的 s 型和/或 p 型函数，通常即可解决问题。程序还提供了一种自动解决方案，见 {ref}`sec:essentialelements.basisset.lindep-pcd` 节。


```{index} 有效芯势（ECP）
```

(sec:essentialelements.basisset.ecps)=
## 有效芯势

自 2.8.0 版起，ORCA 支持有效芯势（ECP）。对于含重元素的体系，ECP 可作为标量相对论全电子计算的良好替代方案。这一结论适用于几何优化和能量计算，但对性质计算未必成立。

芯层基函数通常高度收缩且具有化学惰性，采用 ECP 可将这些函数从计算中消去，降低计算量。ECP 计算仅使用价层基组，因此采用了冻结芯近似。芯轨道的贡献由有效单电子算符 $U^{\text{core} }$ 描述，它取代芯电子与价电子的相互作用，并计及电子的不可区分性。其径向部分 $U_l(r)$ 通常表示为高斯函数的线性组合，角向依赖性则通过角动量投影算符 $|S^l_m\rangle$ 引入。

$$U^{\text{core} } = U_L(r) + \sum\limits_{l=0}^{L-1} \sum\limits_{m=-l}^{l}\left|S^l_m \rangle \left[U_l(r) - U_L(r)\right]\langle S^l_m\right|$$

$$U_l = \sum\limits_k d_{kl}r^{n_{kl} } \exp (-\alpha_{kl}r^2)$$ 

最大角动量 $L$ 通常定义为 $l_{\text{max} }^{\text{atom} } + 1$。多位作者已发表计算 ECP 积分所需的参数 $n_{kl}$、$\alpha_{kl}$ 和 $d_{kl}$，其中包括著名的 Los Alamos（LANL）{cite}`hay1985chem` 和 Stuttgart–Dresden（SD）{cite}`fuentealba1982chem,szentpaly1982chem,fuentealba1983phys,stoll1984chem,fuentealba1985phys,dolg1987chem,igel1988mol,dolg1989chem,schwerdtfeger1989chem,dolg1989theor,andrae1990theor,kaupp1991chem,kuechle1991mol,dolg1991chem,dolg1992chem,bergner1993mol,dolg1993phys,dolg1993theor,haeussermann1993mol,kuechle1994chem,nicklass1995chem,leininger1996chem,leininger1996chemlett,leininger1997chem,schautz1998theor,wang1998theor,metz2000chem,metz2000theor,martin2001chem,cao2001chem,stoll2002comput,cao2002molec,peterson2003chem,petersonEtAl2003chem,figgen2005chem,lim2005chem,peterson2005theor,yang2005theor,lim2006chem,peterson2006phys,peterson2007chem,moritz2007theor,moritz2008theor,huelsen2009theor,figgen2009chem,weigand2009theor` 参数集。根据 ECP 的具体参数化方式，可以在其余部分均采用非相对论处理的计算中，以半经验方式计入相对论效应。将 $U^{\text{core} }$ 引入电子哈密顿算符会产生两类 ECP 积分：最大角动量对应的势 $U_L$ 产生局域积分（或 1 型积分），投影势项产生半局域积分（或 2 型积分）。ORCA 按照 Flores-Moreno 等人发表的方案{cite}`flores2006comput`计算这些积分。

ORCA 的内置 ECP 库提供了一系列可直接调用的 ECP 参数及配套基组（关键词列表见 {numref}`table:ECP_keywords`）。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.2}\Y{0.5}
:::
(table:ECP_keywords)=
:::{flat-table} ORCA 内置 ECP 及其配套基组的关键词总览。
:header-rows: 1
:class: footnotesize

* - ECP 关键词
  - 芯电子数[^coresize]
  - 元素
  - 价层基组
* - {cspan}`3` *推荐*
* - {rspan}`1` `def-ECP`
  - 78
  - Fr--Ra
  - {rspan}`1` Karlsruhe def2 基组：\
    def-SV(P), def-SVP, def-TZVP, def-TZVPP, ma-def-TZVP\
    MINIX
* - 60
  - Ac--Lr
* - {rspan}`3` `def2-ECP`
  - 28
  - Rb--Xe
  - {rspan}`3` Karlsruhe 基组：\
    def2-SVP, def2-TZVP, etc.\
    def2-SVPD, def2-TZVPD, etc.\
    ma-def2-SVP, ma-def2-TZVP, etc.
* - 46
  - Cs--La
* - 28
  - Ce--Lu
* - 60
  - Hf--Rn
* - {rspan}`5` `SK-MCDHF-RSC`
  - 10
  - Ca, Cu--Kr
  - {rspan}`5` 相关一致基组:\
    cc-pV$n$Z-PP, aug-cc-pV$n$Z-PP, cc-pCV$n$Z-PP, aug-cc-pCV$n$Z-PP, cc-pwCV$n$Z-PP, aug-cc-pwCV$n$Z-PP ($n=$ D, T, Q, 5) cc-pV$n$Z-PP ($n=$ D, T, Q)
* - 28
  - Sr--Xe
* - 46
  - Ba
* - 60
  - Hf--Rn
* - 78
  - Ra
* - 60
  - U
* - {rspan}`7` `HayWadt`[^lanl]
  - 10
  - Na--Cu
  - {rspan}`7` LANL 基组:\
    LANL2DZ, LANL2TZ, LANL2TZ(f), LANL08, LANL08(f)
* - 18
  - Zn
* - 28
  - Ga--Ag
* - 36
  - Cd
* - 46
  - In--La
* - 60
  - Hf--Au
* - 68
  - Hg--Tl
* - 78
  - Pb--Bi, U--Pu
* - {rspan}`2` `dhf-ECP`
  - 28
  - Rb--Xe
  - {rspan}`2` Karlsruhe dhf 基组: dhf-SVP, dhf-TZVP 等
* - 46
  - Cs--Ba
* - 60
  - Hf--Rn, U
* - {rspan}`5` `vDZP-ECP`
  - 2
  - B--Mg
  - {rspan}`5` vDZP\
    *专为配合 vDZP 使用而汇编*
* - 10
  - Al--Zn
* - 28
  - Ga--Cd
* - 46
  - In--Lu
* - 60
  - Hf--Hg
* - 78
  - Tl--Rn
* - {rspan}`9` `CRENBL-ECP`
  - 2
  - Li--Mg
  - {rspan}`9` CRENBL
* - 10
  - Al--Zn
* - 28
  - Rb--Cd
* - 36
  - In--Xe
* - 46
  - Cs--La
* - 54
  - Ce--Lu
* - 60
  - Hf-Hg
* - 68
  - Tl-Rn
* - 78
  - Fr-Ts
* - 92
  - Og
* - {cspan}`3` *旧版定义*
* - {rspan}`4` `def2-SD`
  - 28,MWB
  - Rb--Cd
  - {rspan}`4`
* - 28,MDF[^legacy1]
  - In--Xe
* - 46,MWB
  - Cs--La
* - 60,MWB
  - Hf--Pt
* - 60,MDF[^legacy2]
  - Au--Rn
* - {rspan}`7` `def-SD`
  - 28,MWB
  - Rb--Cd
  - {rspan}`7`
* - 46,MWB
  - In--La
* - 28,MWB
  - Ce--Lu
* - 60,MWB
  - Hf--Pt
* - 60,MDF[^legacy2]
  - Au, Hg, Rn
* - 78,MWB
  - Tl--At
* - 78,MDF
  - Fr, Ra
* - 60,MWB
  - Ac--Lr
* - {rspan}`13` `SDD`
  - 2,SDF
  - Li, Be
  - {rspan}`13`
* - 2,MWB
  - B--Ne
* - 10,SDF
  - Na, Mg
* - 10,MWB
  - Al--Ca
* - 10,MDF
  - Sc--Ni
* - 10,MWB
  - Cu-Zn
* - 28,MWB
  - Ga--Sr
* - 28,MHF
  - Y--Cd
* - 28,MDF
  - Ge--Br, Rb--Xe
* - 46,MWB
  - In--Ba
* - 28,MWB
  - La--Lu
* - 60,MWB
  - Hf--Hg
* - 78,MWB
  - Tl--Rn
* - 60,MWB
  - Ac--Lr
* - {rspan}`7` `LANL1`
  - 10
  - Na–Ar
  - {rspan}`7`
* - 18
  - K--Zn
* - 28
  - Ga--Kr
* - 36
  - Rb--Cd
* - 46
  - In--Xe
* - 54
  - Cs--La
* - 68
  - Hf--Tl
* - 78
  - Pb, Bi
* - {rspan}`3` `LANL2`
  - 10
  - K--Cu
  - {rspan}`3`
* - 28
  - Rb--Ag
* - 46
  - Cs--La
* - 60
  - Hf--Au
:::
:::{raw} latex
\endgroup
:::

[^coresize]: 在适用的情况下，表中还列出参考方法和数据（S：单价电子离子；M：中性原子；HF：Hartree–Fock；WB：准相对论；DF：相对论）。
[^lanl]: 对应 LANL2；没有 LANL2 时，对应 LANL1。
[^legacy1]: I 使用 OLD-SD(28,MDF)，以与 TURBOMOLE 兼容。
[^legacy2]: Au、Hg 使用 OLD-SD(60,MDF)，以与 TURBOMOLE 兼容。

:::{note}
指定某些基组时，ORCA 会自动分配匹配的 ECP（使用 `NewGTO` 关键词时除外）。例如，def2 系列基组使用 `def2-ECP`。其他基组见[基组表中的相应条目](sec:essentialelements.basisset.builtin)。
:::

指定 ECP 最简单的方法是在简单输入行中使用 ECP 关键词。ECP 关键词本身*仅*指定有效芯势，不指定价层基组！例如，可以显式指定 ECP 的名称：

```orca
! def2-TZVP def2-SD
```

这样就会按上表的定义分配 def2-SD ECP。如果没有 def2-SD 关键词，ORCA 默认使用 def2-ECP。

可以在 `%basis` 块中使用 `ECP` 和 `NewECP` 关键词指定 ECP，如下例所示：

```orca
%basis
  ECP       "def2-ECP"     # All elements (for which the ECP is defined)
  NewECP Pt "def2-SD" end  # Different ECP for Pt
end
```

几何结构定义中可用另一种形式的 `NewECP` 关键词为单个原子指定 ECP：

```orca
* xyz ...
  ...
  S   0.0  0.0  0.0  NewECP "SDD" end
  ...
*
```

请注意，这些关键词同样只影响 ECP，不影响价层基组！

如果用 `NewGTO` 关键词更改了某一元素或原子的基组（见上文 {ref}`sec:essentialelements.basisset.element` 和 {ref}`sec:essentialelements.basisset.atom`），可能需要移除该元素或原子的 ECP。可使用 `DelECP` 关键词：对元素，在 `%basis` 块中指定；对单个原子，在坐标输入中指定：

```orca
! LANL2DZ                   # Uses HayWadt ECPs by default, starting from Na
%basis
  NewGTO S "def2-TZVP" end  # All-electron up to Kr
  DelECP S                  # Remove HayWadt ECP
end
* xyz ...
...
Cu   0.0  0.0  0.0  
  DelECP                    # Remove HayWadt ECP
  NewGTO "def2-QZVPP" end   # All-electron up to Kr
...
*
```

要移除所有默认加载的 ECP（例如未选择全局基组时），可使用简单输入关键词 `!NoECP`。

(sec:essentialelements.basisset.ecps.manual)=
### 手动输入 ECP 参数

手动指定 ECP 参数时，在 `NewECP` 关键词后依次给出使用该 ECP 的元素、要替代的芯电子数（N_core）和最大角动量（lmax）。最后逐一给出构成角动量相关势 U$_l$ 的各个壳层的定义，即完成 ECP 的指定。

```orca
%basis 
    NewECP <element>
      N_core <number of core electrons>
      lmax <max. angular momentum>
      [shells]
    end
end
```

对每个 ECP 壳层，先给出角动量 $l$，再给出原始函数数目。随后逐个指定原始函数：每个函数均给出顺序编号，以及相应的指数 $a_{kl}$、展开系数 $d_{kl}$ 和径向幂次 $n_{kl}$。

```orca
# ECP shell 
      l <number of primitives>
      1    a1l    d1l    n1l
      2    a2l    d2l    n3l
      ...
```

以钒的 SD(10,MDF) 为例。该名称表示这是一种 Stuttgart–Dresden 型 ECP，替代 10 个芯电子，由中性原子的相对论计算导出。它包含 4 个壳层，角动量分别为 s、p、d 和 f。注意，f 壳层的展开系数为 0.0，因此对该有效芯势没有任何贡献。这是所有 SD 势的典型特征（但 TURBOMOLE 等程序包的情况可能有所不同，因为它们不支持任意角动量的 ECP，因而使用原始参数组重新收缩后的形式）。

```orca
%basis 
  # ECP SD(10,MDF) for V 
  # M. Dolg, U. Wedig, H. Stoll, H. Preuss,
  # J. Chem. Phys. 86, 866 (1987).  
  NewECP V 
    N_core 10 
    lmax f 
    s 2 
      1      14.4900000000    178.4479710000  2 
      2       6.5240000000     19.8313750000  2 
    p 2 
      1      14.3000000000    109.5297630000  2 
      2       6.0210000000     12.5703100000  2 
    d 2 
      1      17.4800000000    -19.2196570000  2 
      2       5.7090000000     -0.6427750000  2 
    f 1 
      1       1.0000000000      0.0000000000  2 
  end
end
```

### ECP 与幽灵原子
```{index} 幽灵原子 - 基组
```

在输入中定义幽灵原子时（见 {ref}`sec:essentialelements.coordinates.special`），默认**不会**给这些原子添加 ECP。如确有需要，请在 `%basis` 块中添加 `GhostECP true`。

```orca
%basis 
 GhostECP true
 AllowGhostECP true # synonym
end
```

(sec:essentialelements.basisset.embeddingpotentials)=
### ECP 嵌入

在团簇模型计算中，有时需要嵌入势来描述边界处原本会被忽略的排斥项 {cite}`giordano2001surf`。为简化这类计算，ORCA 提供了简便的 ECP 嵌入写法：

```orca
*xyz ...
# atom>  charge x    y    z    optional ECP declaration
Zr>      4.0    0.0  0.0  0.0  NewECP "SDD" end
...
*
```

在坐标段中，在元素符号后加上尖括号“\>”，即可声明这种无核 ECP 中心。ORCA 将嵌入 ECP 当作点电荷处理，因此接下来须给出电荷。然后按常规方式指定无核 ECP 中心的坐标，坐标后还可以显式指定 ECP。使用 ECP 嵌入时，通常应进行单点计算。如果确实需要几何优化，请务必为无核 ECP 中心显式设置笛卡尔坐标约束。


(sec:essentialelements.basisset.element)=
## 为指定元素设置或添加基函数

要为某种元素指定新基组，请使用以下写法：

```orca
%basis
  NewGTO 8    # New basis for oxygen.
# NewGTO O    # This works as well.
   S   3      # s-shell
    1  910.10034975         0.03280967
    2  137.19711335         0.23422391
    3   30.85279077         0.81490980
   0   2      # also an s-shell
    1     1.72885887         0.27389659
    2     0.39954770         0.79112437
   P   1
    1     8.35065975         1.00000000
  end
end
```

为简便并保持一致，此处采用与[基组文件](sec:essentialelements.basisset.file)相同的输入格式。第一行给出要添加的壳层的角动量（用整数或标签 s、p、d、f、g、h、i、k 表示）和原始函数的数目。随后每个原始函数占一行，依次给出 (a) 原始函数的序号（1, 2, 3, ...）、(b) 原始函数的指数和 (c) 收缩系数（未归一化）。也可在第一行的原始函数数目之后添加 `SCALE X` 语句，指示对基函数指数进行缩放。

:::{warning}
- ORCA 始终使用球谐高斯函数。 
- 角动量 7 标记为“k”；按通行的光谱学约定，没有 j 壳层。
- 其他程序有时将合并的 s 和 p 壳层称为“L 壳层”。`NewGTO` 格式不支持这种合并壳层。为避免混淆，角动量为 8 的壳层只能用数字指定，不能用标签“l”。
:::

要向某元素已有的基组添加基函数（例如希望更换标准极化函数的配置），请使用 `AddGTO` 而非 `NewGTO`。在 `NewGTO` 或 `AddGTO` 中也可以使用内置基组的简称。例如：

```orca
%basis
  NewGTO 8    # new basis for oxygen
   "6-31G"
    D  1 
    1  0.4  1.0
  end
end
```

本例为氧指定 6-31G 基组，并在该基组中添加一个指数为 0.4 的极化函数。

注意，`NewGTO` 关键词不会更改指定元素的 ECP；要更改 ECP，必须使用 `NewECP` 或 `DelECP`（见 {ref}`sec:essentialelements.basisset.ecps`）。

RI 计算的辅助基组也采用类似机制：

```orca
%basis
  NewAuxJGTO 8    # new auxiliary basis for oxygen
    s  1 
    1  350  1.0
    ... etc
  end
  AddAuxJGTO 8   # add a shell to the auxiliary basis for 
                # oxygen
    D  1 
    1  0.8  1.0
  end
end
```

可以针对任一类辅助基组指定新的基函数。`NewAuxCGTO`、`AddAuxCGTO`、`NewAuxJKGTO`、`AddAuxJKGTO`、`NewCABSGTO` 和 `AddCABSGTO` 的用法相同。`NewAuxGTO` 和 `AddAuxGTO` 分别等同于 `NewAuxJGTO` 和 `AddAuxJGTO`，即它们仅影响库仑辅助基组（`AuxJ`）！

(sec:essentialelements.basisset.atom)=
## 为单个原子设置或添加基函数

有时需要为分子中的某个原子指定特定基组，使它与同种元素的其他原子采用不同基组。ORCA 允许在坐标段（`%coords`、`*xyz` 等）中进行这种设置。格式与上文相同，具体如下例所示：

```orca
*int 0 1
  C  0 0 0 0.00   0.0   0.00
   AddGTO
     D  1 
      1  1.0  1.0
   end
  O  1 0 0 1.13   0.0   0.00
   NewGTO
     "6-311G"
     D  1 
      1  1.2  1.0
   end
*
```

本例给第一个碳原子添加了一个指数为 1.0 的 d 壳层，将氧原子的基组改为 `6-311G`，并为氧额外添加了一个指数为 1.2 的 d 函数。

类似地，可使用关键词 `NewAuxJGTO`、`AddAuxJGTO`、`NewAuxCGTO`、`AddAuxCGTO`、`NewAuxJKGTO`、`AddAuxJKGTO`、`NewCABSGTO`、`AddCABSGTO` 为单个原子指定或添加 `AUX` 基函数。

使用 `AutoAux` 时请注意：若更改了某个原子的基组并希望生成拟合基组，则必须在坐标段中为其再次指定 `AutoAux`，即使简单输入行或 `%basis` 块中已有该关键词。例如：

```orcainput
! def2-SVP def2/JK
%basis
  NewAuxJKGTO H
    "AutoAux"
  end
end
*xyz 0 1
  O  0.00 0.00 0.00
  H -0.25 0.93 0.00
  H  0.96 0.00 0.00
   AddGTO
     P 1
      1 1.6 1.0
     D 1
      1 1.0 1.0
   end
   NewAuxJKGTO
     "AutoAux"
   end
*
```

此处氧原子使用 def2-SVP 基组和 def2/JK 拟合基组。第一个氢原子使用 def2-SVP 基组和自动生成的拟合基组。第二个氢原子在 def2-SVP 基组上额外添加两个极化函数，并使用自动生成的、更大的拟合基组，以涵盖这两个函数的贡献。

:::{Tip}
指定自定义基组时，最好输出基组信息（使用 `%output print[p_basis] 2 end` 或简写 `!PrintBasis`），检查设置是否正确。
:::

(sec:essentialelements.basisset.fragments)=
## 为片段指定基组和 ECP

在多层次计算或 QM/QM 计算中，为不同[片段](sec:essentialelements.fragmentation)指定不同基组可能更方便。可在 `%basis` 块中使用关键词 `FragBasis`、`FragAuxJ`、`FragAuxJK`、`FragAuxC`、`FragCABS` 和 `FragECP`，在关键词后依次给出片段编号（从 1 开始！）以及 ORCA 库中的标准基组或 ECP（见 {numref}`sec:essentialelements.basisset.builtin` 和 {numref}`table:ECP_keywords`）。注意，与 `NewGTO` 关键词不同，`FragBasis` 在适用时也会更改 ECP。片段基组设置优先于全局或按元素指定的设置（{numref}`sec:essentialelements.basisset.element`），而单个原子的设置（{numref}`sec:essentialelements.basisset.atom`）又优先于片段设置。如果为片段指定 AutoAux，即使在坐标部分更改了基组，也会根据各原子实际选用的轨道基组生成辅助基组。但如果仅针对元素或在简单输入中指定 AutoAux，辅助基组就会在分配片段基组之前生成，这不符合预期，因此必须为该片段再次指定 AutoAux。示例如下：

```orca
! PrintBasis BP86 NoIter
! def2-SVP def2/J
%basis
  FragBasis 1 "def2-TZVP"
  FragBasis 2 "cc-pVTZ-PP"
  FragAuxJ  2 "AutoAux"
  FragECP   3 "SK-MCDHF-RSC"
  FragAuxJ  3 "def2/JK"
end
*xyz 0 1
  H(1) 0 0 0
  I(1) 0 0 1.6
  H(2) 0 5 0   NewGTO "cc-pVTZ" end
  I(2) 0 5 1.6
  H(3) 5 0 0
  I(3) 5 0 1.6
*
# Final basis sets:
# Atom Basis      ECP          AuxJ
# 0H   def2-TZVP  def2-ECP     def2/J
# 1I   def2-TZVP  def2-ECP     def2/J
# 2H   cc-pVTZ    -            AutoAux(cc-pVTZ)
# 3I   cc-pVTZ-PP SK-MCDHF-RSC AutoAux(cc-pVTZ-PP)
# 4H   def2-SVP   -            def2/JK
# 5I   def2-SVP   SK-MCDHF-RSC def2/JK
```

也可从文件读取特定片段的基组。语法类似，使用关键词 `ReadFragBasis`、`ReadFragAuxJ`、`ReadFragAuxJK`、`ReadFragAuxC`、`ReadFragCABS` 和 `ReadFragECP`。此时，输入字符串应指定一个已有的 GAMESS-US 格式基组文件（见 {ref}`sec:essentialelements.basisset.file`）。上述其他细节（例如有关 ECP 和 AutoAux 的说明）在此同样适用。

:::{Note}
-  有关片段划分的详细说明，见[片段的指定](#sec:essentialelements.fragmentation)一节。
:::

(sec:essentialelements.basisset.file)=
## 从文件中读取基组

通过 `GTOName`、`GTOAuxJName`、`GTOAuxJKName`、`GTOAuxCName` 和 `GTOCABSName` 变量（`GTOAuxName` 是 `GTOAuxJName` 的同义词），可从 ASCII 文件读取基组。这样便可构建或修改常用的标准基组，并方便地加载到程序中。

```orca
%basis
  GTOName      = "MyBasis.bas"      # read orbital basis
  GTOAuxJName  = "MyAuxJBasis.bas"  # read Coulomb-fitting basis
  GTOAuxJKName = "MyAuxJKBasis.bas" # read Coulomb- and exchange-fitting basis
  GTOAuxCName  = "MyAuxCBasis.bas"  # read correlation-fitting basis
  GTOCABSName  = "MyCABSBasis.bas"  # read complementary auxiliary basis set
end
```

注意：在 Windows 下指定目录时，每个反斜杠都必须连写两次，程序才能正确识别！文件格式采用 EMSL 库 {cite}`basissets` 中的 GAMESS-US 格式。以下摘录 Buenker 等人 {cite}`mitin1996chem,mitin1997comp` 的 `3-21GSP` 基组的一部分，以说明该格式：

```orca
!                         lines in the beginning with '!' or '#' are comments
! BASIS="3-21GSP"
!Elements                             References                                
!--------                             ----------                                
! H - Ne: A.V. Mitin, G. Hirsch, R. J. Buenker, Chem. Phys. Lett. 259, 151 (1996)
! Na - Ar: A.V. Mitin, G. Hirsch, R. J. Buenker, J. Comp. Chem. 18, 1200 (1997). 
!
$DATA        ! Optional
HYDROGEN     ! (3s) -> [2s]      Element symbols are also recognized
 S   2
  1           4.50036231         0.15631167
  2           0.68128924         0.90466909
 S   1
  1           0.15137639         1.00000000
CARBON       ! (6s,3p) -> [3s,2p]                                
 S   3
  1         499.24042249         0.03330322
  2          75.25419194         0.23617745
  3          16.86538669         0.81336259
 L   2       ! L shells are a s and a p shell with identical exponents
  1           0.89739483         0.24008573         0.46214684
  2           0.21746772         0.81603757         0.66529098
 L   1
  1           4.52660451         1.00000000         1.00000000
$END         ! Optional
```

辅助基组的文件格式完全相同。也可用 `orca_exportbasis` 工具以 GAMESS-US 格式导出基组（见 {ref}`sec:utilities.exportbasis`）。若要读入 ORCA 通过 `!PrintBasis` 输出的基组，须先删除其中的 `NewGTO` 和 `end` 关键词。

:::{warning}
- 角动量 7 标记为“k”；按通行的光谱学约定，没有 j 壳层。
- 为避免与合并的 s 和 p 壳层混淆，角动量为 8 的壳层只能用数字指定，不能用标签“l”。
:::

(sec:essentialelements.lindep)=
## 线性相关
```{index} 基组的线性相关
```

前面各节介绍了如何在分子内的不同位置（通常以原子为中心）放置适当参数化的函数，从而构建所需的分子基组。虽然选择函数参数时已尽量降低出现冗余的可能性，但数值精度有限，而且这些参数还取决于分子几何结构，因此无法预先完全排除冗余。所谓冗余，是指在给定参数（包括几何结构）下，这些基函数张成的子空间也能由数目更少的*线性无关*基函数完全张成。线性相关（冗余）的函数集可能导致数值不稳定。通常通过寻找重叠矩阵的零特征值来识别线性相关。正交化需要用到重叠矩阵（或相关矩阵）的逆；如果未妥善处理接近零的特征值，求逆就会成为病态问题，导致 SCF 过程数值不稳定。

因此，处理线性相关的关键参数是判断重叠矩阵特征值为零的阈值。可以用下列关键词更改它：

```orca
%scf
  sthresh 1e-6 # default 1e-7
end
```

上述参数没有严格的取值限制，合理范围通常在 1e-5 和 1e-8 之间（默认为 1e-7）。采用 1e-9 甚至更低的值也可能正常收敛，但接近零的特征值所对应的矢量可能给结果引入数值噪声。对于难处理的情况，1e-6 的阈值往往效果较好；如果继续增大阈值，就可能舍弃越来越多的函数，影响与其他计算结果的可比性。要查看小特征值的情况，请在输出中查找以下内容：

```orca
Diagonalization of the overlap matrix:
Smallest eigenvalue                        ... -1.340e-17
Time for diagonalization                   ...    0.313 sec
Threshold for overlap eigenvalues          ... 1.000e-07
Number of eigenvalues below threshold      ... 1
Smallest eigenvalue above threshold        ... 6.013e-07
Time for construction of square roots      ...    0.073 sec
Total time needed                          ...    0.387 sec
```

这里列出最小特征值、当前使用的重叠阈值，以及特征值低于该阈值而将被舍弃的函数数目。建议在 SCF 收敛后核对轨道能量中的零值项数是否与舍弃的函数数目相同。请注意，对于零特征值对应的函数，*不施加能级位移*！

如果从基组中删除了冗余矢量，使用 `! MORead NoIter` 时，`SThresh` 必须与原计算相同，否则结果不一致。使用 `! MORead` 时仍可调整 `SThresh`，但需再进行几次 SCF 迭代。

(sec:essentialelements.basisset.lindep-diffsthresh)=
### 接近线性相关时的自动调整

从 ORCA6 起，可用关键词 DiffSThresh 控制何时自动收紧积分截断参数 Thresh 和 TCut：当重叠矩阵出现小本征值时触发。我们发现，这对某些使用弥散基组的计算很重要。当上文所示的“最小本征值”低于该阈值时，这两个参数将分别至少收紧至 `Thresh=1e-12` 和 `TCut=1e-13`。如果截断参数已经更严格，例如使用 `!VeryTightSCF` 时，则不作调整。

经验表明，这些数值能有效降低噪声并提高 SCF 的稳健性，因此默认启用上述调整。DiffSThresh 的默认值为 1e-6；如不需要自动调整，可在输入中设置 `%SCF DiffSThresh -1 END` 将其关闭。

(sec:essentialelements.basisset.lindep-pcd)=
### 移除冗余基函数

虽然上述方法通常可以消除轨道基组中的线性相关，但 RI 辅助基组并不以同样的方式正交化。程序通过对辅助基组的库仑度量矩阵作 Cholesky 分解（CD）求解 RI 线性方程组。若辅助基组有冗余，CD 会失败，程序通常随之中止。ORCA 实现了一种简单的解决办法：对度量矩阵作带主元的 Cholesky 分解（PCD），达到指定阈值时停止，然后在计算开始时从基组中删除对零空间有贡献的壳层。对任一基组均可指定此操作，度量可选重叠度量或库仑度量。对于 AuxJ/AuxJK/AuxC 基组，使用库仑度量最合适。可用 `!PrintBasis` 查看截断后的基组。对于同一种元素，某些原子上的函数可能被删除，而其他原子上的同类函数仍然保留。只要阈值足够低，即仅删除真正冗余的函数，这就不应影响结果的分子对称性。

```orca
%basis
  PCDTrimBas   Overlap # Trim the orbital basis in the overlap metric
  PCDTrimAuxJ  Coulomb # Trim the AuxJ basis in the Coulomb metric
  PCDTrimAuxJK Coulomb # Trim the AuxJK basis in the Coulomb metric
  PCDTrimAuxC  Coulomb # Trim the AuxC basis in the Coulomb metric
  PCDThresh    -1      # Threshold for the PCD: chosen automatically if <0
end
```

(sec:essentialelements.basisset.methods)=
## 各类方法需要哪些基组？

ORCA 提供多种方法，以及大量可配套使用的[轨道基组](sec:essentialelements.basisset.builtin)和[辅助基组](sec:essentialelements.basisset.aux)。纯 [DFT](sec:modelchemistries.dft) 泛函（GGA 或 meta-GGA）只需计算库仑积分，而[杂化 DFT](sec:modelchemistries.dft.hybriddft)、HF（以及所有后 HF 电子相关方法，如 [MP2](sec:modelchemistries.mp2) 和[耦合簇方法](sec:modelchemistries.mdci)）、[CASSCF](sec:modelchemistries.casscf)（以及 [NEVPT2](sec:modelchemistries.nevpt2)）均需计算库仑积分和交换积分。
- 这些方法都需要轨道基组（`<basis>`）。
- 如果对库仑积分使用 RI（[RI-J](sec:essentialelements.ri.rij)、[RIJDX/RIJONX](sec:essentialelements.ri.rijonx)、[RIJCOSX](sec:essentialelements.ri.rijcosx)），则需要 `AuxJ`（通常为 `<basis>/J` 或 `def2/J`）。
- 如果交换积分也使用 RI（[RI-JK](sec:essentialelements.ri.rijk)），则需改用 `AuxJK`（通常为 `<basis>/JK` 或 `def2/JK`）。
- 如果在后 SCF 相关方法中使用 RI 生成积分，如 [RI-MP2](sec:modelchemistries.mp2.ri)（包括[双杂化 DFT](sec:modelchemistries.dft.doublehybriddft)）、[DLPNO-MP2](sec:modelchemistries.mp2.dlpno) 和 [DLPNO-CC](sec:modelchemistries.mdci.localcorrelation)，则还需要 `AuxC`（通常为 `<basis/C>`）。
- [F12 方法](sec:modelchemistries.mdci.expcorrelation)使用专用轨道基组（`<basis>-F12`），还需要 `CABS`（通常为 `<basis>-F12-CABS` 或 `<basis>-F12-OptRI`）。

{numref}`tab:essentialelements.basisset.methods` 汇总了部分方法和近似所需的辅助基组。

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:essentialelements.basisset.methods)=
:::{table} 基组和 ECP 的简单输入关键词。
:class: footnotesize
| 方法          | 近似     | 基组                                                       |
|:----------------|:------------------|:-----------------------------------------------------------------|
| HF              | NoRI（默认）    | `<basis>`                                                        |
| HF              | RIJONX 或 RIJCOSX | `<basis>` + `<basis>/J`                                          |
| HF              | RI-JK             | `<basis>` + `<basis>/JK`                                         |
| 纯 DFT        | RI（默认）      | `<basis>` + `<basis>/J`                                          |
| 杂化 DFT      | NoRI              | `<basis>`                                                        |
| 杂化 DFT      | RIJCOSX（默认） | `<basis>` + `<basis>/J`                                          |
| 杂化 DFT      | RI-JK             | `<basis>` + `<basis>/JK`                                         |
| CASSCF/NEVPT2   |                   | `<basis>`                                                        |
| CASSCF/NEVPT2   | RI-JK             | `<basis>` + `<basis>/JK`                                         |
| CASSCF/NEVPT2   | RIJCOSX           | `<basis>` + `<basis>/J` + `<basis>/C`                            |
| CASSCF/NEVPT2   | TrafoStep RI      | `<basis>` + `<basis>/JK` 或 `<basis>/C`                          |
| NEVPT2-F12      | TrafoStep RI      | `<basis>-F12` + `<basis>-F12-CABS` + `<basis>/JK` 或 `<basis>/C` |
| TDDFT           |                   | `<basis>`                                                        |
| MP2             |                   | `<basis>`                                                        |
| RI-MP2          |                   | `<basis>` + `<basis>/C`                                          |
| RI-MP2          | RI-JK             | `<basis>` + `<basis>/C` + `<basis>/JK`                           |
| F12-MP2         |                   | `<basis>-F12` + `<basis>-F12-CABS`                               |
| F12-RI-MP2      |                   | `<basis>-F12` + `<basis>-F12-CABS` + `<basis>/C`                 |
| DLPNO-MP2       |                   | `<basis>` + `<basis>/C`                                          |
| DLPNO-MP2       | RIJCOSX           | `<basis>` + `<basis>/C` + `<basis>/J`                            |
| F12-DLPNO-MP2   |                   | `<basis>-F12` + `<basis>-F12-CABS` + `<basis>/C`                 |
| CCSD            |                   | `<basis>`                                                        |
| RI-CCSD         |                   | `<basis>` + `<basis>/C`                                          |
| DLPNO-CCSD      |                   | `<basis>` + `<basis>/C`                                          |
| DLPNO-CCSD      | RIJCOSX           | `<basis>` + `<basis>/C` + `<basis>/J`                            |
| F12-CCSD        |                   | `<basis>-F12` + `<basis>-F12-CABS`                               |
| F12-RI-CCSD     |                   | `<basis>-F12` + `<basis>-F12-CABS` + `<basis>/C`                 |
| F12-RI-CCSD     | RI-JK             | `<basis>-F12` + `<basis>-F12-CABS` + `<basis>/C` + `<basis>/JK`  |
:::
:::{raw} latex
\endgroup
:::

(sec:essentialelements.basisset.keywords)=
## 关键词
```{index} 基组关键词
```


:::{raw} latex
\begingroup
\footnotesize
:::
(tab:essentialelements.basisset.keywords.simple)=
:::{table} 基组和 ECP 的简单输入关键词。
:class: footnotesize
| 关键词             | 说明                                                                                                                 |
|:--------------------|:----------------------------------------------------------------------------------------------------------------------------|
| `<BasisName>`       | 为所有元素指定相应的[轨道基组](sec:essentialelements.basisset.builtin)                            |
| `<AUXJName>`        | 为所有元素指定相应的[`AuxJ` 基组](sec:essentialelements.basisset.aux.auxj)                           |
| `<AUXJKName>`       | 为所有元素指定相应的[`AuxJK` 基组](sec:essentialelements.basisset.aux.auxjk)                         |
| `<AUXCName>`        | 为所有元素指定相应的[`AuxJC` 基组](sec:essentialelements.basisset.aux.auxc)                          |
| `<CABSName>`        | 为所有元素指定相应的[`CABS`](sec:essentialelements.basisset.aux.cabs)                                     |
| `AutoAux`           | 自动生成 AuxJ、AuxJK 和 AuxC 辅助基组（见 {numref}`sec:essentialelements.basisset.aux.autoaux`）|
| `<ECPName>`         | 为所有已定义相应 ECP 的元素指定该 ECP                                                           |
| `NoECP`             | 移除默认 ECP                                                                                                      |
| `Decontract`        | 解除所有基组（轨道基组和辅助基组）的收缩                                                                           |
| `DecontractBas`     | 解除轨道基组的收缩                                                                                           |
| `NoDecontractBas`   | 不解除基组的收缩                                                                                             |
| `DecontractAuxJ`    | 解除 AuxJ 基组的收缩                                                                                               |
| `NoDecontractAuxJ`  | 不解除 AuxJ 基组的收缩                                                                                            |
| `DecontractAuxJK`   | 解除 AuxJK 基组的收缩                                                                                              |
| `NoDecontractAuxJK` | 不解除 AuxJK 基组的收缩                                                                                           |
| `DecontractAuxC`    | 解除 AuxC 基组的收缩                                                                                               |
| `NoDecontractAuxC`  | 不解除 AuxC 基组的收缩                                                                                            |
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
(tab:essentialelements.basisset.keywords.block)=
:::{flat-table} `%basis` 块中用于基组和 ECP 的输入关键词。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 关键词
  - 选项
  - 说明
* - `Basis`
  - `"<BasisName>"`
  - 定义[轨道基组](sec:essentialelements.basisset.builtin)
* - `AuxJ`
  - `"<AuxName>"`
  - 定义[J 辅助基组](sec:essentialelements.basisset.aux.auxj)
* - `AuxJK`
  - `"<AuxName>"`
  - 定义[JK 辅助基组](sec:essentialelements.basisset.aux.auxjk)
* - `AuxC`
  - `"<AuxName>"`
  - 定义[相关计算辅助基组](sec:essentialelements.basisset.aux.auxc)
* - `CABS`
  - `"<CABSName>"`
  - 定义 F12 计算所用的[互补辅助基组](sec:essentialelements.basisset.aux.cabs)
* - `ECP`
  - `"<ECPName>"`
  - 为所有具有相应 [ECP](sec:essentialelements.basisset.ecps) 的元素指定该 ECP
* - `GhostECP`
  - `false`
  - 在幽灵原子上启用 ECP
* - `AllowGhostECP`
  - `false`
  - 等同于 `GhostECP`
* - {cspan}`2` 解除收缩的选项
* - `Decontract`
  - `false`
  - 若为 `true`，解除所有基组的收缩
* - `DecontractBas`
  - `false`
  - 若为 `true`，解除轨道基组的收缩
* - `DecontractAuxJ`
  - `false`
  - 若为 `true`，解除 AuxJ 基组的收缩
* - `DecontractAuxJK`
  - `false`
  - 若为 `true`，解除 AuxJK 基组的收缩
* - `DecontractAuxC`
  - `false`
  - 若为 `true`，解除 AuxC 基组的收缩
* - `DecontractCABS`
  - `true`
  - 若为 `false`，保留 CABS 的收缩
* - {cspan}`2` 按元素设置基组（见 {numref}`sec:essentialelements.basisset.element`）
* - `NewGTO`
  - `<Element> "<BasisName>" <shells> End`  
  - 通过内置名称、自定义壳层或两者结合，为该元素定义新的 `Basis` 
* - `AddGTO`
  - `<Element> <shells> End`
  - 向该元素的基组添加 GTO 壳层
* - `NewAuxJGTO`
  - `<Element> "<AuxName>" <shells> End`
  - 通过内置名称、自定义壳层或两者结合，为该元素定义新的 `AuxJ`
* - `AddAuxJGTO`
  - `<Element> <shells> End`
  - 向该元素的 `AuxJ` 添加 GTO 壳层
* - `NewAuxJKGTO`
  - `<Element> "<AuxName>" <shells> End`
  - 通过内置名称、自定义壳层或两者结合，为该元素定义新的 `AuxJK`
* - `AddAuxJKGTO`
  - `<Element> <shells> End`
  - 向该元素的 `AuxJK` 添加 GTO 壳层
* - `NewAuxCGTO`
  - `<Element> "<AuxName>" <shells> End`
  - 通过内置名称、自定义壳层或两者结合，为该元素定义新的 `AuxC`
* - `AddAuxCGTO`
  - `<Element> <shells> End`
  - 向该元素的 `AuxC` 添加 GTO 壳层
* - `NewCABSGTO`
  - `<Element> "<CABSName>" <shells> End`
  - 通过内置名称、自定义壳层或两者结合，为该元素定义新的 `CABS`
* - `AddCABSGTO`
  - `<Element> <shells> End`
  - 向该元素的 `CABS` 添加 GTO 壳层
* - {rspan}`1` `NewECP`
  - `<Element> "<ECPName>" End`
  - 为该元素指定新的内置 ECP
* - `<Element> <shells> End`
  - 为元素手动定义新的 ECP（见 {numref}`sec:essentialelements.basisset.ecps.manual`）
* - `DelECP`
  - `<Element>`
  - 移除该元素的 ECP
* - {cspan}`2` 按片段设置基组（见 {numref}`sec:essentialelements.basisset.fragments`） 
* - `FragBasis`
  - `<FragID> "<BasisName>"`
  - 为片段定义 `Basis`
* - `FragAuxJ`
  - `<FragID> "<AuxName>"`
  - 为片段定义 `AuxJ`
* - `FragAuxJK`
  - `<FragID> "<AuxName>"`
  - 为片段定义 `AuxJK`
* - `FragAuxC`
  - `<FragID> "<AuxName>"`
  - 为片段定义 `AuxC`
* - `FragCABS`
  - `<FragID> "<CABSName>"`
  - 为片段定义 `CABS`
* - `FragECP`
  - `<FragID> "<ECPName>"`
  - 为片段定义 `ECP`
* - `ReadFragBasis`
  - `<FragID> "<filename.bas>"`
  - 从文件中读取片段的 `Basis`
* - `ReadFragAuxJ`
  - `<FragID> "<filename.bas>"`
  - 从文件中读取片段的 `AuxJ`
* - `ReadFragAuxJK`
  - `<FragID> "<filename.bas>"`
  - 从文件中读取片段的 `AuxJK`
* - `ReadFragAuxC`
  - `<FragID> "<filename.bas>"`
  - 从文件中读取片段的 `AuxC`
* - `ReadFragCABS`
  - `<FragID> "<filename.bas>"`
  - 从文件中读取片段的 `CABS`
* - `ReadFragECP`
  - `<FragID> "<filename.bas>"`
  - 从文件中读取片段的 `ECP`
* - {cspan}`2` 从文件读取基组（见 {numref}`sec:essentialelements.basisset.file`）
* - `GTOName`
  - `<filename.bas>`
  - 从文件中读取轨道基组
* - `GTOAuxJName`
  - `<filename.bas>`
  - 从文件中读取 `AuxJ`
* - `GTOAuxName`
  - `<filename.bas>`
  - 等同于 `GTOAuxJName`
* - `GTOAuxJKName`
  - `<filename.bas>`
  - 从文件中读取 `AuxJK`
* - `GTOAuxCName`
  - `<filename.bas>`
  - 从文件中读取 `AuxC`
* - `GTOCABSName`
  - `<filename.bas>`
  - 从文件中读取 `CABS`
* - {cspan}`2` 消除线性相关性（见 {numref}`sec:essentialelements.basisset.lindep-pcd`）
* - `PCDTrimBas`
  - `Overlap`
  - 按重叠度量删减轨道基组
* - `PCDTrimAuxJ`
  - `Coulomb`
  - 按库仑度量删减 AuxJ 基组
* - `PCDTrimAuxJK`
  - `Coulomb`
  - 按库仑度量删减 AuxJK 基组
* - `PCDTrimAuxC`
  - `Coulomb`
  - 按库仑度量删减 AuxC 基组
* - `PCDThresh`
  - `-1`
  - PCD 阈值（合理范围为 1e-16 至 1e-10）；若为 `<0`，则自动选取
* - {cspan}`2` AutoAux 相关关键词（见 {numref}`sec:essentialelements.basisset.aux.autoaux`）
* - {rspan}`3` `AutoAuxSize` 
  - 0 
  - 使用最小有效指数代替最小原始函数指数（适用于 ANO 基组）
* - 1 
  - （默认）增大低角动量壳层的最大指数。 
* - 2 
  - 增大所有壳层的最大指数
* - 3 
  - 直接使用原始函数，生成规模最大的拟合基组
* - `AutoAuxLmax`  
  - `false` 
  - 若为 `true`，将拟合基组的最大角动量提高至 ORCA 和轨道基组共同允许的最高值。
* - `AutoAuxLLimit`
  - -1
  - 若 >0，则角动量不超过给定值。
* - `AutoAuxF[0]`
  - 20.0
  - 增大 s 壳层最大指数所用的因子
* - `AutoAuxF[1]`
  -  7.0
  - p 壳层的相应因子
* - `AutoAuxF[2]`
  -  4.0
  - d 壳层的相应因子
* - `AutoAuxF[3]`
  -  4.0
  - f 壳层的相应因子
* - `AutoAuxF[4]`
  -  3.5
  - g 壳层的相应因子
* - `AutoAuxF[5]`
  -  2.5
  - h 壳层的相应因子
* - `AutoAuxF[6]`
  -  2.0
  - i 壳层的相应因子
* - `AutoAuxF[7]`
  -  2.0
  - j 壳层同上
* - `AutoAuxB[0]`
  -  1.8
  - s 壳层的等比展开因子
* - `AutoAuxB[1]`
  -  2.0
  - p 壳层的相应因子
* - `AutoAuxB[2]`
  -  2.2
  - d 壳层的相应因子
* - `AutoAuxB[3]`
  -  2.2
  - f 壳层的相应因子
* - `AutoAuxB[4]`
  -  2.2
  - g 壳层的相应因子
* - `AutoAuxB[5]`
  -  2.3
  - h 壳层的相应因子
* - `AutoAuxB[6]`
  -  3.0
  - i 壳层的相应因子
* - `AutoAuxB[7]`
  -  3.0
  - j 壳层同上
* - `AutoAuxTightB`
  - `true`
  - 仅对 `l` 较高的壳层使用 `AutoAuxB[l]`，其余壳层使用 `AutoAuxB[0]`
* - `OldAutoAux`
  - `false`
  - 若为 `true`，选择 ORCA 3.1 的生成算法（已弃用）
:::
:::{raw} latex
\endgroup
:::
