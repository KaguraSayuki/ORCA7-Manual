(sec:essentials.frozencore)=
# 冻结芯选项
```{index} 冻结芯
```

电子相关计算通常采用冻结芯（FC）近似，即忽略低能芯轨道中电子的相关效应。可在 `%method` 块中设置冻结芯近似及每种元素的芯电子数。各元素的默认芯电子数见 {numref}`tab:essentials.frozencore.defaults`。

(tab:essentials.frozencore.defaults)=
::::{list-table} 各元素默认冻结的芯电子数。
:header-rows: 0
:class: footnotesize
:widths: 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
* - H
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - He
* - 0
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 0
* - Li
  - Be
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - B
  - C
  - N
  - O
  - F
  - Ne
* - 0
  - 0
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 2
  - 2
  - 2
  - 2
  - 2
  - 2
* - Na
  - Mg
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - Al
  - Si
  - P
  - S
  - Cl
  - Ar
* - 2
  - 2
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 10
  - 10
  - 10
  - 10
  - 10
  - 10
* - K
  - Ca
  - Sc
  - Ti
  - V
  - Cr
  - Mn
  - Fe
  - Co
  - Ni
  - Cu
  - Zn
  - Ga
  - Ge
  - As
  - Se
  - Br
  - Kr
* - 10
  - 10
  - 10
  - 10
  - 10
  - 10
  - 10
  - 10
  - 10
  - 10
  - 10
  - 10
  - 18
  - 18
  - 18
  - 18
  - 18
  - 18
* - Rb
  - Sr
  - Y
  - Zr
  - Nb
  - Mo
  - Tc
  - Ru
  - Rh
  - Pd
  - Ag
  - Cd
  - In
  - Sn
  - Sb
  - Te
  - I
  - Xe
* - 18
  - 18
  - 28
  - 28
  - 28
  - 28
  - 28
  - 28
  - 28
  - 28
  - 28
  - 28
  - 36
  - 36
  - 36
  - 36
  - 36
  - 36
* - Cs
  - Ba
  - La
  - Hf
  - Ta
  - W
  - Re
  - Os
  - Ir
  - Pt
  - Au
  - Hg
  - Tl
  - Pb
  - Bi
  - Po
  - At
  - Rn
* - 36
  - 36
  - 36
  - 46
  - 46
  - 46
  - 46
  - 46
  - 46
  - 46
  - 46
  - 46
  - 68
  - 68
  - 68
  - 68
  - 68
  - 68
* - Fr
  - Ra
  - Ac
  - Rf
  - Db
  - Sg
  - Bh
  - Hs
  - Mt
  - Ds
  - Rg
  - Cn
  - Nh
  - Fl
  - Mc
  - Lv
  - Ts
  - Og
* - 68
  - 68
  - 68
  - 100
  - 100
  - 100
  - 100
  - 100
  - 100
  - 100
  - 100
  - 100
  - 100
  - 100
  - 100
  - 100
  - 100
  - 100
* - &nbsp;
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
  - 
* - Lan.
  - 
  - 
  - Ce
  - Pr
  - Nd
  - Pm
  - Sm
  - Eu
  - Gd
  - Tb
  - Dy
  - Ho
  - Er
  - Tm
  - Yb
  - Lu
  - 
* - 
  - 
  - 
  - 36
  - 36
  - 36
  - 36
  - 36
  - 36
  - 36
  - 36
  - 36
  - 36
  - 36
  - 36
  - 36
  - 46
  - 
* - Act.
  - 
  - 
  - Th
  - Pa
  - U
  - Np
  - Pu
  - Am
  - Cm
  - Bk
  - Cf
  - Es
  - Fm
  - Md
  - No
  - Lr
  - 
* - 
  - 
  - 
  - 68
  - 68
  - 68
  - 68
  - 68
  - 68
  - 68
  - 68
  - 68
  - 68
  - 68
  - 68
  - 68
  - 68
  - 
:::: 

在含重元素的体系中，芯电子的轨道能量可能高于某些较轻元素的价层分子轨道（MO）能量。此时，芯电子可能被纳入相关计算，最终导致相关能出现较大误差。为避免这一问题，程序会检查 MO 的排序，判断芯区内所有低能 MO 是否都具有芯轨道特征，即是否高度局域在各自的原子上。对于后 (CAS)SCF 计算，程序在生成初猜后和 SCF 计算结束后均执行此项检查，因为使用 `!NoIter` 时可能跳过 SCF 迭代。对于其他计算，默认关闭此项检查，可通过 `%method` 块中的 `CheckFrozenCore` 关键词启用。如果价区中出现芯轨道，而芯区中出现离域程度较高的轨道，程序将成对交换相应的 MO。可通过 `CorrectFrozenCore` 关键词关闭这一校正。

```orca
%method 
  FrozenCore FC_ELECTRONS #Freeze all core electrons
             FC_EWIN      #Freeze selected core electrons via an energy window
                          #e.g. for MP2: %mp2 EWin EMin,EMax      
             FC_NONE      #No frozencore approximation 
             -n           #Freeze a total of n electrons

  NewNCore Bi 68 end      #Set the number of core electrons for Bi to 68
  CheckFrozenCore   true  #Check whether frozen core orbitals are ordered correctly
                          #Default: true only for post-(CAS)SCF calculations
  CorrectFrozenCore true  #Whether to rotate valence orbitals out of the
                          #core region
end
```

:::{Note}

-   `FrozenCore` 选项适用于所有后 Hartree-Fock 方法。

-   若希望将全部电子纳入相关计算，只需加入 `!NoFrozenCore` 关键词。对于 MP2，梯度计算和几何优化均不允许冻结虚轨道！

-   使用有效芯势（ECP）时，`NewNCore` 的取值必须包含 ECP 所代表的电子数。例如，若某元素的 ECP 代表 60 个电子，且相关计算还需冻结 8 个电子，则应将 `NewNCore` 设为 68。

-   ORCA 的冻结芯设置较为保守，即纳入相关处理的电子较多。因此，我们建议在所有情况下都使用为描述电子相关而适当优化的基函数，例如 cc-pwCVXZ 系列基组。

-   DLPNO 计算默认会调整描述芯–芯相关和芯–价相关所用的虚轨道空间，详见 {ref}`sec:modelchemistries.mdci.dlpnocorepno`。

-   通常，`NewNCore` 仅在采用 `FC_ELECTRONS` 的计算中生效。采用 DLPNO 近似时（DLPNO-NEVPT2 除外），`NewNCore` 在其他设置下也会生效，详见 {ref}`sec:modelchemistries.mdci.dlpnocorepno`。

-   与 MP2 相同，双杂化密度泛函（见 {ref}`sec:modelchemistries.dft.doublehybriddft`）计算的微扰部分默认采用 FrozenCore 选项。
:::

(sec:essentials.frozencore.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.20}\Y{0.50}
:::
(tab:essentials.frozencore.keywords.block)=
:::{flat-table} `%method` 块中与冻结芯处理有关的输入关键词及选项。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `FrozenCore`
  - `FC_ELECTRONS`
  - 冻结所有芯电子

* -
  - `FC_EWIN`
  - 按能量窗口选择要冻结的芯电子（例如 MP2 使用 `%mp2 EWin EMin,EMax`）

* -
  - `FC_NONE`
  - 关闭冻结芯近似

* -
  - `-n`
  - 共冻结 `n` 个电子

* - `NewNCore`
  - `<element> <n>`
  - 设置特定元素的冻结芯电子数（如 `Bi 68`）

* - `CheckFrozenCore`
  - `true`/`false`
  - 检查冻结的芯轨道排序是否正确。仅后 (CAS)SCF 计算默认为 `true`

* - `CorrectFrozenCore`
  - `true`/`false`
  - 必要时通过轨道旋转将价轨道移出芯区

:::
