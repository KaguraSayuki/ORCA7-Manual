(sec:modelchemistries.ac0nevs)=
```{index} AC0
```
# 线性化绝热连接（AC0）与单激发空间中的 NEVPT（NEVPTS）

ORCA 提供两种多参考微扰理论（MRPT），可在 CASSCF 或 CASCI 参考波函数的基础上计算动态相关：Pernal 开发的线性化绝热连接（AC0）方法{cite}`pernal2018acprl,pernal2018ac0cas`，以及 Guo 开发的单激发空间中的 N 电子价态微扰理论（NEVPTS）{cite}`guo2025nevpts`。

在 NEVPT2 和 CASPT2 等常规二阶 MRPT 中，波函数包含双激发。在 AC0 和 NEVPTS 中，波函数则可视为由 CAS-RPA 或 CAS-CIS 的单激发构成。研究表明，AC0 和 NEVPTS 中描述 $S_{ijab}$、$S_{iab}$ 和 $S_{ija}$ 子空间的方程与 FIC-NEVPT2 中的相应方程相同。{cite}`guo2024ac0nev`

常规 NEVPT2 和 CASPT2 计算需要构造四阶约化密度矩阵（RDM）。AC0 只需二阶 RDM，NEVPTS 只需三阶 RDM。因此，计算成本的顺序为 FIC-NEVPT2 > NEVPTS > AC0。通常预期其精度也遵循相同顺序：FIC-NEVPT2 > NEVPTS > AC0。{cite}`guo2025nevpts`

可在 `%casscf` 块中按如下方式指定这些方法：

```orca
%casscf
  ...

  # mandatory
  PTMethod  AC0     # AC0
            NEVPTS  # NEVPTS

  # optional
  TrafoStep RI      # optional RI approximation for CASSCF and AC0/NEVPTS
end
```

(sec:modelchemistries.ac0nevs.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.24}\Y{0.24}\Y{0.52}
:::
(tab:modelchemistries.ac0nevs.keywords.casscf)=
:::{flat-table} 与 AC0 和 NEVPTS 计算有关的 `%casscf` 关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `PTMethod`
  - `AC0`
  - 使用线性化绝热连接方法

* -
  - `NEVPTS`
  - 使用单激发空间中的 N 电子价态微扰理论

* - `TrafoStep`
  - `RI`
  - 对 CASSCF 和 AC0/NEVPTS 使用 RI 近似

:::