```{index} Hartree-Fock 理论（HF）
```

(sec:essentialelements.hartreefock)=
# Hartree–Fock 理论

Hartree–Fock（HF）方法{cite}`hartree1928hf, slater1929spectra, fock1930hf`是一种基本的*从头算*量子力学方法，在平均场理论框架下近似描述多电子波函数。许多后 Hartree–Fock 方法（如耦合簇方法）通常采用 HF 参考波函数。 

可通过简单输入关键词 `!HF` 启动基本的 Hartree–Fock 计算，

```orca
! HF
```

也可通过 `%method` 块启动。

```orca
%method
   method HF    # equivalent to method HFGTO
end
```

除非另有指定，ORCA 默认使用 `def2-SVP` [基组](sec:essentialelements.basisset)。采用不同的 [RI 近似](sec:essentialelements.ri)可大幅加快 Hartree–Fock 计算。

:::{seealso}
ORCA 提供多种波函数类型，包括限制性 HF（RHF）、非限制性 HF（UHF）和非限制性开壳层 HF（ROKS）。这些选项见 {numref}`sec:modelchemistries.hftype`。HF 也是[杂化](sec:modelchemistries.dft.hybriddft)和[双杂化](sec:modelchemistries.dft.doublehybriddft)密度泛函理论的重要组成部分。
:::

:::{tip}
Grimme 及其合作者开发了一种基于 HF 的低成本方法 [HF-3c](sec:modelchemistries.3cmethods.hf3c)，可用于非常大的体系。ORCA 还提供一些基于 HF 的[半经验方法](sec:modelchemistries.semiempirical)，如 AM1 和 PM3。 
:::