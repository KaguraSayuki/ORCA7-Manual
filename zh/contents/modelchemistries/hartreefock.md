(sec:essentials.hartreefock)=
```{index} Hartree-Fock 理论（HF）
```
# Hartree-Fock 理论

Hartree-Fock（HF）方法{cite}`hartree1928hf, slater1929spectra, fock1930hf` 是一种基本的*从头算*量子力学方法，用于在平均场理论框架内近似描述多电子波函数。耦合簇等许多后 Hartree-Fock 方法通常采用 HF 参考波函数。

(sec:essentials.hartreefock.basicusage)=
## 基本用法

可用简单输入关键词 `!HF` 启动基本的 Hartree-Fock 计算：

```orca
!HF
```

也可通过 `%method` 块指定：

```orca
%method
  Method HF    # equivalent to Method HFGTO
end
```

若未另行指定，ORCA 默认采用 `def2-SVP` [基组](sec:essentials.basisset)。采用不同的 [RI 近似](sec:essentials.ri)可显著加快 Hartree-Fock 计算。

:::{seealso}
ORCA 提供多种 HF 波函数类型，包括限制性（RHF）、非限制性（UHF）和限制性开壳层（ROHF）。详见 {numref}`sec:modelchemistries.hftype`。HF 也是[杂化](sec:modelchemistries.dft.hybriddft)和[双杂化](sec:modelchemistries.dft.doublehybriddft) DFT 的组成部分。
:::

:::{tip}
Grimme 及其合作者基于 HF 开发了低成本的 [HF-3c](sec:modelchemistries.3cmethods.hf3c) 方法，可用于非常大的体系。ORCA 还提供一些基于 HF 的[半经验方法](sec:modelchemistries.semiempirical)，如 AM1 和 PM3。
:::

(sec:essentials.hartreefock.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.28}\Y{0.72}
:::
(tab:essentials.hartreefock.keywords.simple)=
:::{flat-table} Hartree-Fock 计算的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `HF`
  - 启用 Hartree-Fock 理论
:::

:::{tabularcolumns} \Y{0.26}\Y{0.22}\Y{0.52}
:::
(tab:essentials.hartreefock.keywords.block)=
:::{flat-table} 与 Hartree-Fock 计算有关的 `%method` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `Method`
  - `HF`
  - 启用 Hartree-Fock 理论

* -
  - `HFGTO`
  - 等同于 `Method HF`

:::