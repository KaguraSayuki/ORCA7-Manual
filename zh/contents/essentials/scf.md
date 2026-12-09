(sec:essentials.scf)=
```{index} 自洽场（SCF）
```
# 自洽场（SCF）

在自洽场近似中，每个电子都处于其余所有电子产生的平均场中。这是许多量子化学计算的出发点。自洽场方程通过迭代求解，本章主要讨论如何使迭代收敛。关于描述 SCF 态的不同方式，见 {ref}`sec:modelchemistries.hftype`。

SCF 收敛是电子结构计算中的一个核心实际问题。Hartree–Fock 或 Kohn–Sham 计算的开销通常主要来自反复更新密度、Fock 矩阵和轨道。

SCF 方程具有高度非线性，求解过程相当复杂。对于大多数合理的化学结构和基组，使用默认算法即可顺利收敛。然而，遇到不寻常的成键情形或复杂的开壳层体系时，计算可能难以收敛。此时，用户的经验往往能大大帮助程序达到满意的收敛程度。

ORCA 配有一套完善的机制，力求让计算快速、稳妥地收敛。不过，过于激进的收敛加速方法可能使计算收敛到错误的态，或在迭代中振荡，也可能出现能量变化看似很小而轨道尚未达到驻定状态的情况。因此，我们建议留意迭代的收敛过程。单纯将 SCF 迭代次数增加到几百甚至几千次，通常解决不了问题，也很少能得到满意的结果。

ORCA 提供两类功能强大、彼此互补的 SCF 求解器：

- **LeanSCF** 是用于常规计算的稳健 SCF 驱动程序。自 ORCA 6.0 对程序进行大规模重写以来，它一直作为默认求解器，在实际使用中表现良好。它包含传统的全局收敛策略和局部加速方法：阻尼、能级移动、AO-DIIS、SOSCF 和 TRAH。其中，TRAH 的全局收敛性最好，可使波函数达到很高的收敛精度，但通常需多花一些 CPU 时间。LeanSCF 针对低内存占用和稳健收敛进行了优化。
- **SmartSCF** 是一种更为复杂的 SCF 求解器，在大多数情况下优于 LeanSCF。SmartSCF 将多种相互衔接的收敛加速算法分层组织起来，并通过监控机制在必要时启用后备策略，帮助难以收敛的 SCF 计算达到收敛。在大多数情况下，单靠其核心的自适应 DIIS 求解器即可快速、平稳地收敛。在迭代末期，可采用拟牛顿步骤，或采用基于增广 Hessian 或 Newton–Raphson 方法的步骤来加速收敛，使波函数达到很高的收敛精度。SmartSCF 的内存占用与 LeanSCF 接近，但略高一些。

两种求解器都力求减小 SCF 残差，但侧重的诊断指标有所不同。LeanSCF 历来监控密度变化、能量变化和 DIIS 误差。SmartSCF 则着重监控轨道梯度，默认仅在轨道梯度的最大分量低于指定阈值时才判定计算收敛。

两种求解器对 SCF 迭代步的限制也有所不同。LeanSCF 较为宽松，允许局部上坡或引起振荡的迭代步，但会严格限制异常或可能发散的步长。SmartSCF 则密切监控 SCF 收敛轨迹，遇到困难时会采取措施进一步降低能量或减小梯度。因此，如果初猜不佳，SmartSCF 更有可能保持初猜的电子组态，而 LeanSCF 有可能找到能量更低的解。TRAH 虽不能保证找到全局极小值（见下文），但其设计目标是实现全局收敛，将计算引向一个局部极小值。

对于正交归一的分子轨道系数矩阵 $C$，占据轨道（指标 $i$）与虚轨道（指标 $a$）之间的旋转参数 $x_{ai}$ 描述了行列式的相关变分。例如，对于闭壳层波函数，轨道梯度为：

$$
  g_{ai} =  4 F_{ai}
$$ (eqn:essentials.scf.orbitalgradient)

上式采用当前的分子轨道基，$F_{ai}$ 为 Hartree-Fock 或 Kohn-Sham 算符的矩阵元。在驻定的 SCF 解处，相应 Fock 算符的占据–虚轨道子块为零，这是得到 SCF 解的充要条件。

在使用对易子的 DIIS 方法中，AO-DIIS 误差为对易子残差：

$$
  R = F P S - S P F,
$$ (eqn:essentials.scf.commutator)


其中，$F$、$P$ 和 $S$ 分别为原子轨道（AO）基下的 Fock 矩阵、密度矩阵和重叠矩阵。对于有效的 SCF 解，该对易子必须为零。

:::{tip}
进行开壳层计算时，尤其是计算过渡金属配合物时，除了查看最终的 SCF 收敛信息，还应检查电子结构。即使 $\langle S^2\rangle$ 与 $S(S+1)$ 相差很大，也不宜据此直接判定波函数质量差或存在“严重的自旋污染”。检查非限制性对应轨道之间的重叠以及自旋布居往往很有帮助：两者可以揭示变分优化试图描述、却超出 UHF 波函数描述能力的自旋耦合情形。在这种情况下，可以考虑采用 ORCA 提供的广义 ROHF 方法。
:::

(sec:essentials.scf.leanscf)=
## LeanSCF 

(sec:essentials.scf.leanscf.dampshift)=
### 阻尼与能级移动

阻尼和能级移动用于稳定迭代初期的计算。它们的目的并非在接近收敛时加快迭代，而是在密度尚远离自洽解时抑制剧烈振荡。两者都是 LeanSCF 在迭代初期采用的传统策略，主要用于 DIIS、MO-DIIS 或 SOSCF 进入各自的有效收敛区间之前。

(sec:essentials.scf.leanscf.dampshift.damp)=
#### 阻尼

阻尼通过混合本轮生成的密度与上一轮的密度来更新密度：

$$
P_{\mathrm{new}}^{\mathrm{damped}}
= (1-\alpha)P_{\mathrm{new}} + \alpha P_{\mathrm{old}},
$$ (eqn:essentials.scf.leanscf.dampshift.damp.density)

其中 $0 \le \alpha < 1$ 为阻尼因子。$\alpha$ 越大，SCF 的更新越保守。一旦 DIIS 误差低于 `DampErr`，程序就关闭阻尼。

简单输入关键词：

```orca
! Damp      # enable damping
! NoDamp    # disable damping
```

为保持兼容性，程序仍支持 `SlowConv`、`VerySlowConv`、`NormalConv` 和 `EasyConv` 等旧版快捷关键词，但应将其视为**旧版预设**。每个关键词都会同时更改阻尼、能级移动和 DIIS 的多项默认设置，有时也会影响响应方程求解器的默认设置。编写新输入文件时，通常直接指定所需的求解器更为清楚，例如使用 `SmartSCF`、`SmartSCF(AH)`、`TRAH` 或在 `%scf` 块中明确设置。

输入块变量及其默认值：

:::{tabularcolumns} \Y{0.22}\Y{0.18}\Y{0.60}
:::
(tab:essentials.scf.leanscf.dampshift.damp.options)=
:::{flat-table} LeanSCF 的阻尼选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `CNVDamp`
  - `true`
  - 启用静态阻尼。
* - `DampFac`
  - `0.7`
  - 混合密度中旧密度所占的比例。
* - `DampErr`
  - `0.1`
  - 当 DIIS 误差低于此阈值时关闭阻尼。
* - `DampMin`
  - `0.0`
  - 对于会调整阻尼因子的算法，这是允许的最小阻尼因子。
* - `DampMax`
  - `0.98`
  - 对于会调整阻尼因子的算法，这是允许的最大阻尼因子。
:::

示例：

```orca
%scf
  Damp
    Fac     0.90
    ErrOff  0.03
    Min     0.0
    Max     0.98
  end
end
```

(sec:essentials.scf.leanscf.dampshift.shift)=
#### 能级移动

能级移动在对角化步骤中提高虚轨道的能量，从而抑制占据轨道和虚轨道之间的过度混合，并可防止迭代初期发生电子态翻转。用简单的微扰理论来描述，一阶混合的大小取决于下式的分母：

$$
  x_{ai}^{(1)} \approx -\frac{F_{ai}}{\epsilon_a-\epsilon_i+\Delta},
$$ (eqn:essentials.scf.leanscf.dampshift.shift.mixing)

其中 $\Delta$ 为能级位移量。与此相应，程序可将 Fock 矩阵变换到分子轨道基，并在对角化前将虚轨道子块的对角元提高一个能级位移量。

简单输入关键词：

```orca
! LShift
! NoLShift
```

输入块变量及其默认值：

:::{tabularcolumns} \Y{0.22}\Y{0.18}\Y{0.60}
:::
(tab:essentials.scf.leanscf.dampshift.shift.options)=
:::{flat-table} LeanSCF 的能级移动选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `CNVShift`
  - `true`
  - 启用能级移动。
* - `LevelShift` / `LShift`
  - `0.25` Eh
  - 为稳定迭代而对虚轨道子块施加的能级位移量。
* - `ShiftErr`
  - `0.001`
  - 当 DIIS 误差低于此阈值时关闭能级移动。
* - `SCFMinAllowedGap`
  - `0.1` Eh
  - 允许的最小 HOMO–LUMO 能隙。低于此值时，程序启用较保守的后备策略。
:::

示例：

```orca
%scf
  Shift
    Shift   0.5
    ErrOff  0.01
  end
end
```

(sec:essentials.scf.leanscf.diis)=
### DIIS 与 SOSCF

LeanSCF 包含两类密切相关的 DIIS 方法。在 ORCA 的术语体系中，可以按外推所用的空间来区分二者：

- **AO-DIIS** 是标准的 Pulay 对易子 DIIS 算法，也是目前的默认方法。它对 AO Fock 矩阵进行外推，使 AO 对易子残差的范数最小。
- **MO-DIIS**（在 ORCA 中原称 **KDIIS**）对轨道旋转或旋转角进行外推。因此，它直接在轨道优化变量构成的空间中实施 DIIS。

两者都是实用而有效的 SCF 收敛算法。之所以默认使用 AO-DIIS，主要是因为初始密度远离自洽解时，它在迭代初期通常对初猜的要求稍低。MO-DIIS/KDIIS 则是一种直接而有效的替代方法，一旦轨道旋转能够良好地描述迭代过程，它的表现最佳。

(sec:essentials.scf.leanscf.diis.aodiis)=
#### AO-DIIS：对易子 DIIS

迭代子空间直接反演法（DIIS）构造先前各轮 Fock 矩阵的线性组合，使残差范数最小：

$$
  F_{\mathrm{DIIS}} = \sum_i c_i F_i, \qquad \sum_i c_i = 1.
$$ (eqn:essentials.scf.leanscf.diis.aodiis.extrapolation)

AO-DIIS 采用的残差是 AO 基下的对易子

$$
  R = F P S - S P F.
$$ (eqn:essentials.scf.leanscf.diis.aodiis.commutator)

当 SCF 迭代已足够接近自洽解、残差近似呈线性变化时，DIIS 既高效又稳健。系数偏置参数 `DIISBfac` 赋予能量最低的向量较大的权重，在 DIIS 方程接近线性相关时有助于收敛。其默认值为 1.05。

`DIISMaxEq` 指定最多保留多少个先前迭代的 Fock 矩阵。取 5–7 通常效果较好。如果标准 DIIS 无法收敛，可以尝试调整此参数。`DIISStart` 控制 DIIS 的启动阈值，默认值为 0.2。还可用 `DIISMaxIt` 控制启动时机：它指定最多可等待的迭代轮数，达到该轮数后，无论误差多大都启动 DIIS。

简单输入关键词：

```orca
! DIIS      # enable AO-DIIS
! NoDIIS    # disable AO-DIIS
! ADIIS     # enable the adaptive/new DIIS policy
! NoADIIS   # keep ordinary DIIS settings
```

输入块变量及其默认值：

:::{tabularcolumns} \Y{0.22}\Y{0.18}\Y{0.60}
:::
(tab:essentials.scf.leanscf.diis.aodiis.options)=
:::{flat-table} LeanSCF 的 AO-DIIS 选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `CNVDIIS`
  - `true`
  - 启用 AO-DIIS。
* - `DIISStart`
  - `0.2`
  - 启动 DIIS 的 DIIS 误差阈值。
* - `DIISMaxIt`
  - `12`
  - 最迟在此轮迭代启动 DIIS，即使误差尚未达到 `DIISStart` 阈值。
* - `DIISMaxEq`
  - `5`
  - 常规 DIIS 最多保存的 DIIS 方程数，即所用 Fock 矩阵的最大数目。
* - `DIISBfac`
  - `1.05`
  - 使能量最低的 DIIS 向量获得较大权重的偏置因子。
* - `DIISMaxC`
  - `10.0`
  - DIIS 系数绝对值的允许上限。
* - `DIISAdaptive`
  - `false`
  - 按要求启用自适应 DIIS 选择。
:::

`! ADIIS` 将 `DIISAdaptive` 设为 `true`（即 `DIISAdaptive=true`），并将 `DIISMaxEq` 增至 15。当常规 DIIS 固定保留历史向量的做法不够灵活时，可采用这种更灵活的 AO-DIIS 策略。与默认 DIIS 相比，AO-DIIS 的收敛过程通常更规则、更平滑，收敛也更彻底。不过，如果初始轨道较差，它可能陷入停滞，连续多轮迭代都没有实质进展。

示例：

```orca
%scf
  DIIS
    Start  0.1
    MaxIt  5
    MaxEq  7
    BFac   1.2
    MaxC   15.0
  end
end
```

(sec:essentials.scf.leanscf.diis.modiis)=
#### MO-DIIS / KDIIS

MO-DIIS 在 ORCA 中原称 KDIIS，它将 DIIS 的思想直接用于轨道旋转，而 AO-DIIS 将其用于 AO Fock 矩阵。SCF 波函数通过轨道旋转更新：

$$
  C_{\mathrm{new}} = C\,U(x),
$$ (eqn:essentials.scf.leanscf.diis.modiis.orbitalupdate)

其中 $x$ 表示非冗余的旋转角参数。该方法的目标是使轨道梯度

$$
  g_p = \frac{\partial E}{\partial x_p}
$$ (eqn:essentials.scf.leanscf.diis.modiis.gradient)

通过在这些旋转变量的空间中外推而趋于零。因此，MO-DIIS 与从轨道优化角度求解 SCF 方程的思路及 SOSCF 类方法密切相关。

在许多情况下，MO-DIIS 的表现优于 AO-DIIS，尤其是在已经建立合理的轨道基之后。它没有被选作默认方法，主要是因为当初始密度和轨道排序尚不理想时，AO-DIIS 在迭代初期往往更稳健。

简单输入关键词：

```orca
! KDIIS      # enable MO-DIIS / rotation-angle DIIS
! MODIIS     # synonym
! NoKDIIS
! NoMODIIS
```

简单输入关键词 `! KDIIS` 设置的主要默认值如下：

:::{tabularcolumns} \Y{0.24}\Y{0.20}\Y{0.56}
:::
(tab:essentials.scf.leanscf.diis.modiis.options)=
:::{flat-table} 简单输入关键词所选用的主要 MO-DIIS/KDIIS 设置。
:header-rows: 1
:class: footnotesize

* - 选项
  - `! KDIIS` 设定的值
  - 含义
* - `CNVKDIIS`
  - `true`
  - 启用 MO-DIIS/KDIIS。
* - `CNVDIIS`
  - `false`
  - 关闭 AO-DIIS，改用 MO-DIIS。
* - `CNVSOSCF`
  - `false`
  - 计算始终使用 MO-DIIS，不切换至 SOSCF。
* - `CNVShift`, `CNVDamp`
  - `false`, `false`
  - 关闭常规 AO-DIIS 在迭代初期使用的稳定化措施。
* - `LevelShift`
  - `0.1`
  - MO-DIIS 采用的保守轨道能级位移量。
* - `DIISMaxEq`
  - `5`
  - DIIS 方程数。
* - `DIISStart`
  - `1.0`
  - 启动阈值。
* - `KDIISTransformation`
  - `Cayley`
  - 更新轨道所用的变换。
* - `KDIISInitialDamping`
  - `1`
  - MO-DIIS 的初始阻尼。
:::

使用 `! NoKDIIS` 或 `! NoMODIIS` 可恢复 LeanSCF 常规 AO-DIIS/SOSCF 的默认设置。MO-DIIS 可用于 RHF、UHF 和 CASSCF 波函数。

(sec:essentials.scf.leanscf.diis.soscf)=
#### SOSCF

SOSCF 是 SCF 的一种拟牛顿变体，具有近似二次收敛性。它首先计算轨道 Hessian 矩阵之逆的初始估计，随后通过拟牛顿更新逐轮改进这一估计。按 ORCA 当前的默认设置，更新通常采用 L-BFGS。

SOSCF 的基本局部迭代步为：

$$
  x_{k+1}=x_k-H_k^{-1}g_k.
$$ (eqn:essentials.scf.leanscf.diis.soscf.step)

随着逆 Hessian 矩阵的估计逐渐改善，迭代进入超线性或近二次收敛阶段。SOSCF 的局限在于它是一种局部方法。如果在轨道梯度仍很大时启动，二次模型的近似可能较差，从而导致迭代发散。因此，SOSCF 特别适合加快 DIIS 收敛缓慢的末期迭代，例如 DIIS 误差停滞在 $10^{-3}$ 或 $10^{-4}$ 附近时。尽管如此，ORCA 中的 SOSCF 仍是一种稳健的收敛算法。它偶尔会出现振荡，但几乎总能找到驻点。在默认设置下，程序先用 AO-DIIS 使迭代初步收敛，再启动 SOSCF。

简单输入关键词：

```orca
! SOSCF
! NoSOSCF
! SCFLBFGS
! SCFLSR1
! SCFLPowell
! SCFLBofill
```

输入块变量及其默认值：

:::{tabularcolumns} \Y{0.22}\Y{0.18}\Y{0.60}
:::
(tab:essentials.scf.leanscf.diis.soscf.options)=
:::{flat-table} LeanSCF 的 SOSCF 选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `CNVSOSCF`
  - `true`
  - 允许使用 SOSCF。
* - `AutoSOSCF`
  - `true`
  - 允许 LeanSCF 在适当时自动启动 SOSCF。
* - `SOSCFStart`
  - `0.0033`
  - 启动 SOSCF 的梯度或 DIIS 误差阈值。
* - `SOSCFMaxIt`
  - `150`
  - 允许启动 SOSCF 的最迟迭代轮次。
* - `SOSCFMaxStep`
  - `0.2`
  - SOSCF 轨道更新的最大步长。
* - `SOSCFHessUp`
  - `LBFGS`
  - Hessian 矩阵的更新公式。可通过简单输入关键词选择 `LBFGS`、`LSR1`、`LPowell` 或 `LBofill`。
* - `RobustSOSCF`
  - `true`
  - 启用保持矩阵正定的稳健保护措施。
* - `SOSCFBlockDiag`
  - `true`
  - 在适用时，采用分块对角近似进行预条件处理或初始化。
:::

对于难以收敛的过渡金属体系，采用较保守的 `SOSCFStart` 值（如 `1e-3` 或更小）通常比过早启动 SOSCF 更稳妥。

(sec:essentials.scf.leanscf.trah)=
```{index} TRAH
```
### TRAH

**信赖域增广 Hessian（TRAH）** SCF 方法是 LeanSCF 中最稳健的收敛方法，专为 DIIS、MO-DIIS 或 SOSCF 难以稳定推进的计算而设计。该方法利用电子 Hessian 矩阵的信息，并通过信赖半径控制轨道更新步长。TRAH 尤其适用于开壳层体系、过渡金属配合物以及电子结构复杂的体系。这种稳健性也有代价：对于大多数本来就较易收敛的 SCF 计算，TRAH 求解所需的实际运行时间稍长（通常不到原来的两倍），但它通常能比一阶方法达到更高的收敛精度。因此，当稳健性和收敛精度比求解时间更重要时，TRAH 是首选方法。

可手动启用 TRAH-SCF：

```orca
! TRAH
```

也可以通过 `%scf` 块中的 `AutoTRAH true` 让程序自动启动 TRAH，此选项默认开启。简单输入关键词 `! TRAH` 使程序从一开始就采用 TRAH，并关闭常规的 DIIS/SOSCF 收敛算法。自动模式则监控电子梯度范数的收敛情况。SCF 迭代次数达到 `AutoTRAHIter` 指定的最小值后，算法在对数尺度上分析最近 `AutoTRAHNInter` 个梯度范数值。如果根据 `AutoTRAHTol` 判定拟合得到的收敛速率过慢，程序就停止常规 SCF 迭代，以当前轨道为起点启动 TRAH。

这一机制使 ORCA 仅在必要时才切换到更稳健的 TRAH，避免给易收敛的计算带来额外开销。关键词 `! NoTRAH` 可关闭自动切换至 TRAH 的功能。

要关闭自动启动功能，可使用：

```orca
! NoTRAH
```

或

```orca
%scf
  AutoTRAH  false
end
```

例如，对于 DIIS 无法收敛的高自旋 $\mathrm{Rh}_{12}^+$ 团簇，可使用 TRAH 使梯度范数稳步降至 $10^{-6}$ 以下：

```{figure} ../../images/trah_scf_typical.*
高自旋组态
（$\mathrm{M_s} = 36$）的 $\mathrm{Rh}_{12}^+$ 团簇在 PBE/def2-TZVP 计算中的 TRAH-SCF 梯度范数。
结构取自文献 {cite}`Harding2010`。
```

:::{admonition} TRAH 使用注意事项
:class: tip
- 接近解时，TRAH 可达到二次收敛。
- 在精确算术且无数值噪声的条件下，信赖域方法的设计可保证迭代稳步推进。如果仍无法收敛，可增大 `MaxIter` 或收紧数值阈值，例如提高网格和积分精度。
- 对于某些泛函，ORCA 没有原生实现相应的核。此时可能需要使用该泛函的 LibXC 实现才能运行 TRAH。
- TRAH 是一种稳健的收敛算法，但仍需要化学上合理的初始轨道占据。对于难以处理的开壳层体系，仍应检查电子态和轨道占据情况。
:::

(sec:essentials.scf.leanscf.trah.theory)=
#### 理论

TRAH 将 SCF 能量表示为轨道旋转参数 $x$ 的函数，并建立二次模型：

$$
E(x) = E_0 + g^T x + \frac{1}{2}x^T H x, \qquad \|x\| \le h.
$$ (eqn:essentials.scf.leanscf.trah.theory.model)

在信赖域约束下最小化该模型，可得带能级移动的牛顿方程：

$$
  (H-\mu I)x = -g.
$$ (eqn:essentials.scf.leanscf.trah.theory.shiftednewton)

TRAH 通过求解以下经缩放的增广 Hessian 特征值问题来代替直接求解上述方程：

$$
\begin{pmatrix}
  0 & \alpha g^T \\
  \alpha g & H
\end{pmatrix}
\begin{pmatrix}
  1 \\
  \tilde{x}
\end{pmatrix}
= \mu
\begin{pmatrix}
  1 \\
  \tilde{x}
\end{pmatrix}.
$$ (eqn:essentials.scf.leanscf.trah.theory.augmentedhessian)

程序使用 Davidson 算法进行迭代对角化，直至试探步的残差范数低于 `TolFacMicro * ||g||`；这一收敛阈值的下限为 `MinTolMicro`。程序通过调整缩放因子 $\alpha$ 来满足信赖域约束。在能量面接近二次型的区域内，TRAH 可切换至类似牛顿法的模式：

$$
  Hx = -g.
$$ (eqn:essentials.scf.leanscf.trah.theory.newton)

(sec:essentials.scf.leanscf.trah.implementation)=
#### 性能与实现细节

- TRAH 支持 MPI 并行，通过在 AO 基下进行 Fock 矩阵和 sigma 向量运算，可处理大分子。
- TRAH 支持 `RIJ`、`RIJONX`、`RIJK` 和 `RIJCOSX`，也兼容 C-PCM 和 SMD 等溶剂化模型。
- TRAH 已针对 RHF/RKS 和 UHF/UKS 实现。LeanSCF 中的 TRAH 实现一般不支持 ROHF/ROKS。
- 与 CP-SCF 和 TD-DFT 类似，梯度和 Hessian 运算均使用 AO 基下的 sigma 向量来提高效率。

可以通过响应计算的网格变量设置网格参数，加快 TRAH 中类似响应计算的步骤。例如：

```orca
%method
  Z_GridXC    1  # Lebedev grid
  Z_IntAccXC  3.467  # radial grid epsilon parameter
  Z_GridX     1  # Lebedev grid
  Z_IntAccX   3.067  # radial grid epsilon parameter
end
```

这些网格比 SCF 计算的 COSX 和 XC 网格小得多，因此，微迭代中计算这些贡献所需的时间明显少于宏迭代。

(sec:essentials.scf.leanscf.trah.orbitalwindow)=
#### 活性轨道窗口

TRAH 允许只优化活性分子轨道窗口内的轨道。要设置该窗口，可指定第一个内部轨道和最后一个虚轨道：
```orca
%scf
  FirstInternal 3
  LastVirtual 8
end
```
其余轨道均取自[初猜](sec:essentials.initialguess)。

注意，[非限制性 SCF](sec:modelchemistries.hftype) 计算对 α 和 β 分子轨道采用同一窗口。

(sec:essentials.scf.leanscf.trah.keywords)=
#### 关键词

输入块变量及其默认值：


简单输入关键词：

```orca
! TRAH       # run TRAH from the beginning
! NoTRAH     # disable automatic TRAH fallback
! DIISTRAH   # AO-DIIS opening followed by automatic TRAH
! AODIISTRAH # synonym for DIISTRAH
! KDIISTRAH  # MO-DIIS opening followed by automatic TRAH
! MODIISTRAH # synonym for KDIISTRAH
! NoTRAHRANDOMIZE
```

:::{tabularcolumns} \Y{0.22}\Y{0.18}\Y{0.60}
:::
(tab:essentials.scf.leanscf.trah.keywords.auto)=
:::{flat-table} AutoTRAH 选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `AutoTRAH`
  - `true`
  - 允许在需要时自动切换至 TRAH。
* - `AutoTRAHTol`
  - `1.125`
  - 根据对数斜率判定梯度下降过慢的准则。
* - `AutoTRAHIter`
  - `50`
  - AutoTRAH 监控机制最早可触发切换的迭代轮次。
* - `AutoTRAHNInter`
  - `10`
  - 拟合收敛速率所用的迭代轮数。
* - `AutoTRAHForceStartIter`
  - `10000`
  - 强制启动 TRAH 的迭代轮次。
* - `TRAHStart` / `StartGrad`
  - `1e-16`
  - AutoTRAH 启动时的梯度阈值。
:::

:::{tabularcolumns} \Y{0.22}\Y{0.20}\Y{0.58}
:::
(tab:essentials.scf.leanscf.trah.keywords.options)=
:::{flat-table} `%scf trah ... end` 的主要选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `MaxRed`
  - `24`
  - Davidson 微迭代的最大次数，即约化空间的最大维数。
* - `MaxRej` / `MaxReject`
  - 由具体实现决定
  - 允许拒绝的宏迭代步数上限。
* - `NStart`
  - `2`
  - Davidson 初始向量的个数。建议至少使用两个。
* - `TolFacMicro`
  - `0.1`
  - 微迭代收敛因子，目标阈值约为 `TolFacMicro * ||G||`。
* - `MinTolMicro`
  - `1e-2`
  - 微迭代的最低精度。
* - `QuadRegionStart`
  - `1e-4`
  - 当 `||G||` 低于此值时开始采用 Newton–Raphson 步骤。
* - `TRadius`
  - `0.4`
  - 初始信赖半径。
* - `HessRoot`
  - 由具体实现决定
  - 要跟踪的增广 Hessian 特征根。
* - `AlphaMin`, `AlphaMax`
  - `0.1`, `1000.0`
  - 梯度缩放参数的下限和上限。
* - `QCAlg`
  - `AH`
  - 二次收敛算法，可选 `AH` 或 `NR`。
* - `StepLenAlg`
  - 由具体实现决定
  - 确定信赖域步长的算法，可选 `Bisection` 或 `Brent`。
* - `Randomize`
  - `true`
  - 向 Davidson 初始向量添加白噪声。
* - `PseudoRand`
  - `false`
  - 使用伪随机数，以便复现结果。
* - `MaxNoise`
  - `1e-2`
  - 随机数绝对值的上限。
* - `TRAHX`
  - 由具体实现决定
  - 在适用时，TRAH 微迭代使用类似 COSX 的计算方法。
* - `OrbUpdate`
  - `Taylor`
  - 轨道更新算法，可选 `Taylor` 或 `Cayley`。
* - `InactiveMOs`
  - `Canonical`
  - 非活性分子轨道的处理方式，可选 `Canonical` 或 `NotSet`。
* - `Precond`
  - `Diag`
  - 预条件器类型，可选 `Diag`、`Full` 或 `None`。
* - `PreconMaxRed`
  - `250`
  - 用于预条件处理的完整 Hessian 矩阵的最大维数。
* - `StartIter`
  - `AutoTRAHForceStartIter`
  - 在 `%scf trah` 块中指定强制启动的迭代轮次。
* - `StartGrad`
  - `AutoTRAHStart`
  - 在 `%scf trah` 块中指定强制启动的梯度阈值。
:::

以下是一份简明的输入示例：

```orca
%scf
  AutoTRAH  true

  trah
    MaxRed           24
    NStart           2
    TolFacMicro      0.1
    MinTolMicro      1.e-2
    QuadRegionStart  1.e-4
    TRadius          0.4
    AlphaMin         0.1
    AlphaMax         1000.0
    Randomize        true
    PseudoRand       false
    MaxNoise         1.e-2
    OrbUpdate        Taylor
    InactiveMOs      Canonical
    Precond          Diag
    PreconMaxRed     250
  end

  TolG      1.e-6
end
```

`Precond = Full` 对部分重要的分子轨道对使用精确 Hessian 矩阵，可改善小型 RHF/UHF 体系的收敛性。对于大分子或 DFT 计算，这种做法未必有利。使用完整预条件器需要具备 RI 和相应的 `/C` 辅助基组。


(sec:essentials.scf.leanscf.specialfeatures)=
### 特殊功能

以下功能依赖 LeanSCF 的实现。它们虽非通用的收敛算法，但会影响 SCF 收敛和轨道占据，因此一并在此介绍。

(sec:essentials.scf.leanscf.specialfeatures.finitetemp)=
```{index} FT-DFT, 费米展宽
```
#### 有限温度 SCF 计算

:::{warning}
此功能仅适用于 LeanSCF。
:::

引入有限的电子温度，可对体系的轨道占据数施加费米型展宽。对于能隙很小或接近金属性的体系，这有助于 SCF 收敛。展宽后，电子按照费米统计分布在可用轨道上。化学势由电子总数保持不变这一条件确定。

轨道占据数为

$$
  n_p = \frac{1}{1+\exp[(\epsilon_p-\mu)/(k_B T)]},
$$ (eqn:essentials.scf.leanscf.specialfeatures.finitetemp.occupations)

其中 $\mu$ 为化学势。采用占据数展宽时仍可计算梯度。

示例：

```orca
%scf
  SmearTemp  5000  # electronic ``temperature'' in Kelvin
end
```

输入块变量及其默认值：

:::{tabularcolumns} \Y{0.23}\Y{0.17}\Y{0.60}
:::
(tab:essentials.scf.leanscf.specialfeatures.finitetemp.options)=
:::{flat-table} 有限温度 SCF 选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `SmearTemp`
  - `0.0`
  - 电子展宽温度，单位为开尔文。设为零即关闭展宽。
* - `SmearTempMin`
  - `0.0`
  - 启用退火时所用的最低展宽温度。
* - `DoAnnealing`
  - `false`
  - 允许在 SCF 迭代过程中降低电子温度。
* - `AnnealThresh`
  - `1.0`
  - 开始降温的能量阈值。
* - `ReduceEThresh`
  - `false`
  - 在 SCF 迭代过程中降低触发降温的能量阈值。
:::

:::{note}
有限温度 SCF、分数占据数和 FOD 分析均不能与 SOSCF 方法联用。
:::

(sec:essentials.scf.leanscf.specialfeatures.fracocc)=
```{index} 分数占据
```
#### 分数占据数

:::{warning}
此功能仅适用于 LeanSCF。
:::

目前程序仅提供分数占据数的基本功能，用于处理 UHF/UKS 计算中的轨道简并态。实现这一功能的主要目的是避免对具有轨道简并的分子和原子进行 DFT 计算时出现对称性破缺。程序检查初猜轨道的能量，找出各组简并轨道，并在每一组内平均分配占据数。目前判定轨道简并的能量阈值为 $10^{-3}$ Eh。

可用以下设置启用分数占据：

```orca
%scf
  FracOcc  true
end
```

输入块变量及其默认值：

:::{tabularcolumns} \Y{0.23}\Y{0.17}\Y{0.60}
:::
(tab:essentials.scf.leanscf.specialfeatures.fracocc.options)=
:::{flat-table} 分数占据选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `FracOcc`
  - `false`
  - 对简并的 UHF/UKS 轨道自动采用分数占据。
:::

分数占据数的用途远超程序目前实现的范围，今后的版本可能会更充分地利用这一方法。每当使用分数占据数时，程序都会输出警告。应检查哪些轨道被赋予了分数占据数，确认它们确实是预期的轨道。

:::{note}
使用 `GuessMode = CMatrix` 会遇到问题：这种初猜不提供轨道能量，程序因此会对所有轨道的占据数取平均，而这样做通常没有意义。
:::

(sec:essentials.scf.leanscf.specialfeatures.localscf)=
```{index} 局域 SCF, LSCF
```
#### 局域 SCF 方法

:::{warning}
此功能仅适用于 LeanSCF。
:::

X. Assfeld 和 J.-L. Rivail 开发的局域 SCF（LSCF）方法 {cite}`LSCF` 允许在冻结选定轨道（即保持这些轨道不变）的同时优化单行列式波函数，且所有轨道始终满足正交性要求。LSCF 可用于非限制性 Hartree–Fock 或非限制性 DFT 计算。

使用 LSCF 时，需根据本次计算的初猜轨道，选定在 SCF 迭代期间冻结的轨道。在 `%scf` 块中，`LSCFalpha` 和 `LSCFbeta` 分别用于选择 α 和 β 轨道，可单独或同时使用。用轨道编号区间指定要冻结的轨道，最多可指定五个区间。

下例中，`LSCFalpha 0,1,4,4,10,12` 冻结编号为 0–1、4 和 10–12 的 α 轨道。类似地，`LSCFbeta 0,3,5,5` 冻结编号为 0–3 和 5 的 β 轨道。

```orca
%scf
  LSCFalpha  0,1,4,4,10,12
  LSCFbeta   0,3,5,5
end
```

输入块变量及其默认值：

:::{tabularcolumns} \Y{0.24}\Y{0.22}\Y{0.54}
:::
(tab:essentials.scf.leanscf.specialfeatures.localscf.options)=
:::{flat-table} 局域 SCF 选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `LSCFalpha`
  - `0`，随后为 `-1`
  - 要冻结的 α 轨道编号区间。
* - `LSCFbeta`
  - `0`，随后为 `-1`
  - 要冻结的 β 轨道编号区间。
:::

冻结轨道不是 Fock 算符的本征函数，因此其轨道能量没有物理意义。在 LSCF 迭代期间，程序人为地将冻结占据轨道的能量设为初猜中最低的占据轨道能量减去 1000 Eh，将冻结虚轨道的能量设为最高的虚轨道能量加上 1000 Eh。这样排序后，冻结占据轨道排在轨道序列的最前面，冻结虚轨道排在最后面。

(sec:essentials.scf.leanscf.specialfeatures.deltascf)=
#### Delta-SCF 及与 MOM 相关的计算

Delta-SCF 通过控制占据来进行 SCF 计算，并非通用的收敛加速算法。这里介绍它，是因为采用该方法时，推荐的收敛策略也会随之改变。简单输入关键词 `! DeltaSCF` 启用 Delta-SCF，关闭自动 TRAH，默认取消能级移动，并通过大幅放宽允许的最小能隙，容许能隙为负或非常小。该关键词还会选用适合受约束优化或激发态优化的 SOSCF Hessian 更新方法。

相关的 `%scf` 变量包括 `DeltaSCF`、`DoMOM`、`PMOM`、`AverageOcc`、`KeepInitialRef`、`SetAlpha`、`SetBeta`、`RemoveAlpha`、`RemoveBeta`、`IonizeAlpha`、`IonizeBeta` 以及相应的占据约束。有关 Delta-SCF 输入约定的详细说明，见 {numref}`sec:spectroscopyproperties.deltascf` 中关于激发态与 Delta-SCF 的内容。

实际使用时尤其要注意，Delta-SCF 改变了跟踪电子态时需要考察的条件：既要检查 SCF 方程是否收敛，也要确认轨道占据是否保持了预期的模式。

(sec:essentials.scf.smartscf)=
```{index} SmartSCF
```
## SmartSCF

SmartSCF 是一种自适应 SCF 驱动程序，包含多层求解器。每一层都有相应的监控和故障处理机制。SmartSCF 与 LeanSCF 共用能量、密度和 Fock 矩阵的计算程序，但有独立的 AO-DIIS、MO-DIIS/KDIIS、BFGS/BDIIS 和 AH/NR 优化器。因此，这些层可以组合使用，各自的迭代历史不会与 LeanSCF 中对应算法的历史混在一起。

SmartSCF 仅根据下文所述的 `Smart*` 字段选择求解器。特别要注意，SmartSCF **不会**继承 LeanSCF 的求解器选择标志 `CNVDIIS`、`CNVSOSCF`、`CNVTRAH`、`CNVNRSCF`、`AutoTRAH`、`SOSCFStart` 或 `NRSCFStart`。常规的阻尼和能级移动设置则有所不同：`CNVDamp`、`DampFac`、`CNVShift` 和 `LevelShift` 仍可为 SmartSCF 的初始迭代提供数值稳定化参数，但不会在 SmartSCF 内部选用 LeanSCF 的收敛算法。

(sec:essentials.scf.smartscf.input)=
### 简单输入预设

简单输入关键词是预设：程序在处理 `%scf` 块之前，先按关键词写入全部或部分 `Smart*` 字段。因此，使用这些关键词并不都等同于仅设置 `CNVSmartSCF=true`。如需自定义组合，较清晰的做法是先选择一个简单输入预设，再在 `%scf` 块中逐项覆盖需要调整的设置。

:::{tabularcolumns} \Y{0.25}\Y{0.30}\Y{0.45}
:::
(tab:essentials.scf.smartscf.input.presets)=
:::{flat-table} SmartSCF 的简单输入预设。
:header-rows: 1
:class: footnotesize

* - 简单输入关键词
  - 实际采用的 SmartSCF 求解流程
  - 主要预设值
* - `SmartSCF`, `SmartSCF(DIIS)`, `SmartSCF(AODIIS)`
  - 先进行完全对角化，再采用自适应 AO-DIIS。
  - 启用 `SmartDIIS` 和 `SmartAODIIS`，关闭 MO-DIIS、BFGS、
    BDIIS 和 AH/NR。
* - `SmartSCF(MODIIS)`, `SmartSCF(KDIIS)`, `SmartSCF(MO-DIIS)`
  - 组合使用 AO-DIIS 和 MO-DIIS/KDIIS。
  - 同时启用 AO-DIIS 和 MO-DIIS，由 MO-DIIS 接替 AO-DIIS。关闭 BFGS、BDIIS 和 AH/NR。
    AO-DIIS 仍可用作初始求解器和后备求解器。
* - `SmartSCF(BFGS)`
  - 先使用 AO-DIIS，再使用经 BDIIS 加速的 BFGS。
  - 关闭 MO-DIIS 和 AH/NR，设置 `SmartBFGSStart=1e-4`。
* - `SmartSCF(AODIIS-BFGS)`, `SmartSCF(AODIIS/BFGS)`,
    `SmartSCF(AO-DIIS-BFGS)`, `SmartSCF(AO-DIIS/BFGS)`
  - 先使用 AO-DIIS，再使用经 BDIIS 加速的 BFGS。
  - 在当前实现中等同于 `SmartSCF(BFGS)`。
* - `SmartSCF(MODIIS-BFGS)`, `SmartSCF(MODIIS/BFGS)`,
    `SmartSCF(KDIIS-BFGS)`, `SmartSCF(KDIIS/BFGS)`,
    `SmartSCF(MO-DIIS-BFGS)`, `SmartSCF(MO-DIIS/BFGS)`
  - 执行初始步骤后，使用显式指定的 MO-DIIS/KDIIS，
    再使用经 BDIIS 加速的 BFGS。
  - 关闭 AO-DIIS 和 AH/NR，设置 `SmartBFGSStart=1e-4`。
* - `SmartSCF(AUTO)`
  - 使用 AO-DIIS、MO-DIIS/KDIIS 和 BFGS/BDIIS，必要时自动切换至 AH。
  - 设置 `SmartSecondOrderMode=1`。此模式为实验性功能。
* - `SmartSCF(AH)`
  - 先使用 AO-DIIS，再以显式指定的增广 Hessian 方法完成末期迭代。
  - 关闭 MO-DIIS、BFGS 和 BDIIS，设置
    `SmartSecondOrderMode=2` 和 `SmartSOStart=3.33e-4`。
* - `SmartSCF(NR)`
  - 先使用 AO-DIIS 和 MO-DIIS/KDIIS，再以显式指定的
    Newton–Raphson 方法完成末期迭代。
  - 关闭 BFGS 和 BDIIS，设置 `SmartSecondOrderMode=3` 和
    `SmartSOStart=3.33e-4`。
* - `LeanSCFStart`
  - 先运行 LeanSCF，再将当前轨道传给 SmartSCF。
  - 设置 `SmartHandover=true`、`SmartHandoverThresh=3.33e-2`，
    并启用 AO-DIIS 和 MO-DIIS。此预设不会重置当前的 BFGS、
    BDIIS 或二阶求解器字段。如果输入块的其他设置均采用默认值，
    则 BFGS/BDIIS 保持启用，二阶模式保持关闭。
* - `Lean2AH`
  - 先运行 LeanSCF，然后直接转入 SmartSCF，
    仅用 AH 完成末期迭代。
  - 使用 `SmartHandoverThresh=1e-4`、`SmartSOStart=5e-4` 和
    `SmartSecondOrderMode=2`，关闭 SmartSCF 的所有 DIIS、MO-DIIS、
    BFGS 和 BDIIS 阶段。
* - `NoSmartSCF`
  - 关闭 SmartSCF。
  - 恢复由 LeanSCF 按常规方式选择求解器。
:::

:::{important}
如果直接使用以下输入块：

```orca
%scf
  CNVSmartSCF  true
end
```

程序不会应用 `! SmartSCF` 预设。所有未显式指定的 SmartSCF 字段均保留其面向用户的默认值。因此，上述输入块启用了 AO-DIIS、MO-DIIS、BFGS 和 BDIIS，但未启用 AH/NR 模式。在 `%scf` 中自行组合求解器时，应显式设置各阶段的选择标志。
:::

(sec:essentials.scf.smartscf.stageselection)=
### SmartSCF 求解阶段的选择

:::{tabularcolumns} \Y{0.24}\Y{0.18}\Y{0.58}
:::
(tab:essentials.scf.smartscf.stageselection.stages)=
:::{flat-table} 选择 SmartSCF 求解阶段的标准选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 面向用户的默认值
  - 含义
* - `CNVSmartSCF`
  - `false`
  - 启用 SmartSCF 驱动程序。
* - `SmartDIIS`
  - `true`
  - 控制 SmartSCF 一阶 DIIS 类方法的总开关。
    如设为假，则同时禁用 `SmartAODIIS` 和 `SmartMODIIS`，
    无论这两个选项各自取何值。
* - `SmartAODIIS`
  - `true`
  - 当 `SmartDIIS=true` 时，启用基于 AO Fock 矩阵和对易子残差的 DIIS。
* - `SmartMODIIS`
  - `true`
  - 当 `SmartDIIS=true` 时，启用基于轨道旋转的 MO-DIIS/KDIIS。
* - `SmartBFGS`
  - `true`
  - 启用 SmartSCF 的 BFGS/SOSCF 层。若显式选用 AH 或 NR 模式，
    则传递选项时会关闭 BFGS，即便此标志为真也是如此。
* - `SmartBDIIS`
  - `true`
  - 用 DIIS 加速 BFGS/SOSCF 步骤，
    仅在 BFGS 本身启用时生效。
* - `SmartSecondOrderMode` / `SmartSOMode`
  - `0`
  - 选择不使用二阶求解器（`0`）、自动 AH（`1`）、显式
    AH（`2`）或显式 NR（`3`）。
:::

新输入文件建议采用上表中的标准名称。为保持兼容性，程序也接受下列别名：

:::{tabularcolumns} \Y{0.38}\Y{0.62}
:::
(tab:essentials.scf.smartscf.stageselection.aliases)=
:::{flat-table} SmartSCF 求解器选择选项的别名。
:header-rows: 1
:class: footnotesize

* - 标准选项
  - 可用别名
* - `SmartAODIIS`
  - `SmartAODIISSCF`
* - `SmartMODIIS`
  - `SmartKDIIS`, `SmartMODIISSCF`, `SmartKDIISSCF`
* - `SmartBDIIS`
  - `SmartBFGSDIIS`
* - `SmartSecondOrderMode`
  - `SmartSOMode`
:::

(sec:essentials.scf.smartscf.opening)=
### SmartSCF 的初始迭代与 AO-DIIS

SmartSCF 的 AO-DIIS 使用 AO 基下的对易子残差

$$
  R=FPS-SPF,
$$ (eqn:essentials.scf.smartscf.opening.commutator)

并为常规 Pulay 外推配备了明确的启动和监控策略。在初始轨道较粗糙时，可采用带阻尼或不带阻尼的完全对角化步骤（分别为 `FDMP` 和 `FDII`）。为控制这些步骤中的轨道混合，程序对一阶系数施加如下约束：

$$
  \left|\frac{F_{ai}}{\epsilon_a-\epsilon_i+\Delta}\right|
  \le c_{\max},
$$ (eqn:essentials.scf.smartscf.opening.firstordercoefficient)

其中 $c_{\max}$ 由 `SmartMax1stOrderCoeff` 给出。必要时，SmartSCF 会调整能级位移量 $\Delta$，以避免占据轨道和虚轨道过度混合以及轨道翻转。

:::{tabularcolumns} \Y{0.24}\Y{0.18}\Y{0.58}
:::
(tab:essentials.scf.smartscf.opening.controls)=
:::{flat-table} SmartSCF 的 AO-DIIS、收敛监控和初始迭代选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `SmartDIISMaxEq` / `SmartDIISMaxDim`
  - `15`
  - 单次外推最多使用的 AO-DIIS 方程数。程序为历史数据分配的内部存储容量为该值的两倍。
* - `SmartDIISBFac`
  - `1.05`
  - 使能量最低的 Pulay 向量获得较高权重的偏置因子。该选项是共用底层字段 `DIISBfac` 的别名，SmartSCF 不单独存储此值。
* - `SmartDIISMaxC`
  - `10.0`
  - Pulay 系数绝对值的上限。该选项是共用底层字段 `DIISMaxC` 的别名，也用作 MO-DIIS 系数绝对值的上限。
* - `SmartMax1stOrderCoeff`
  - `0.1`
  - 初始迭代和 MO-DIIS 步骤中，自动能级移动保护机制允许的一阶占据–虚轨道混合系数上限。
* - `SmartMonitor`
  - `true`
  - 启用 SmartSCF 的收敛监控、策略调整和状态诊断。
* - `SmartResetFreq` / `SmartDirectResetFreq`
  - `25`
  - 在增量式直接计算中完整重建 Fock 矩阵的频率。设为 `1` 将关闭增量更新，每轮均完整构建矩阵。小于 `1` 的值会重设为 `1`。
* - `SmartConvCheckMode`
  - `Gradient`
  - 选择 SmartSCF 的收敛判据。阈值取自常规的 `%scf` 设置 `TolE`、`TolErr` 和 `TolG`。
:::

SmartSCF 各收敛模式的含义如下：

:::{tabularcolumns} \Y{0.25}\Y{0.75}
:::
(tab:essentials.scf.smartscf.opening.convergencechecks)=
:::{flat-table} SmartSCF 收敛检查模式。
:header-rows: 1
:class: footnotesize

* - 模式
  - 必须满足的判据
* - `All`
  - 能量变化、AO-DIIS 误差和轨道梯度。
* - `Energy`
  - 仅检查能量变化。
* - `Gradient`
  - 仅检查轨道梯度。这是常规计算的默认模式。
* - `Sloppy`
  - 能量变化和轨道梯度。
:::

SmartSCF 不启用部分 LeanSCF 求解流程采用的单电子能量收敛检查。建议采用以梯度为判据的默认模式，因为仅凭很小的能量变化无法证明轨道已达到驻定状态。

(sec:essentials.scf.smartscf.modiis)=
```{index} MO-DIIS, KDIIS
```
### MO-DIIS / KDIIS

MO-DIIS 在 ORCA 中原称 KDIIS，其外推对象是轨道旋转，而非 AO Fock 矩阵。波函数按下式更新：

$$
  C_{\mathrm{new}}=C\,U(x),
$$ (eqn:essentials.scf.smartscf.modiis.orbitalupdate)

Pulay 向量在相对于同一参考轨道组定义的轨道旋转坐标 $x$ 中构造。程序对预测步的增量位移

$$
  \Delta x=x_{\mathrm{DIIS}}-x_{\mathrm{current}},
$$ (eqn:essentials.scf.smartscf.modiis.increment)

进行安全检查，而不检查相对于共同参考的绝对坐标。在通常的 AO-DIIS/MO-DIIS 混合策略中，AO-DIIS 可用于初始迭代；若 MO-DIIS 提出的步被拒绝，也可回退至 AO-DIIS。

:::{tabularcolumns} \Y{0.28}\Y{0.16}\Y{0.56}
:::
(tab:essentials.scf.smartscf.modiis.controls)=
:::{flat-table} SmartSCF 的 MO-DIIS/KDIIS 控制选项。
:header-rows: 1
:class: footnotesize

* - 标准选项
  - 默认值
  - 含义及可用别名
* - `SmartMODIISMaxEq`
  - `6`
  - MO-DIIS 历史向量的最大数目。别名：`SmartKDIISMaxEq`、`SmartMODIISMaxDim`、`SmartKDIISMaxDim`。
* - `SmartMODIISMinEq`
  - `3`
  - 开始常规 MO-DIIS 外推所需的最少向量数。别名：`SmartKDIISMinEq`、`SmartMODIISMinDim`、`SmartKDIISMinDim`。
* - `SmartMODIISStartIter`
  - `3`
  - 最早允许启动 MO-DIIS 的宏迭代轮次。别名：`SmartKDIISStartIter`。
* - `SmartMODIISCollect`
  - `3.33e-2`
  - DIIS 误差或轨道梯度任一项进入此阈值范围时，开始收集 MO-DIIS 向量。别名：`SmartKDIISCollect`。
* - `SmartMODIISStart`
  - `1.0e-2`
  - DIIS 误差或轨道梯度任一项进入此阈值范围时，允许 MO-DIIS 提出试探步。别名：`SmartKDIISStart`。
* - `SmartMODIISSemiCanon`
  - `true`
  - 为相对于共同参考的旋转坐标建立半正则的初始规范。别名：`SmartKDIISSemiCanon`、`SmartMODIISSemiCanonical`、`SmartKDIISSemiCanonical`。
* - `SmartMODIISAdaptive`
  - `true`
  - 自适应地剔除无助于收敛或近线性相关的 Pulay 向量。别名：`SmartKDIISAdaptive`、`SmartMODIISAdapt`、`SmartKDIISAdapt`。
:::

收集向量和启动外推都采用**满足其一即可**的策略：DIIS 误差或梯度达到相应阈值即可，无需同时满足两个条件。常规计算使用 Kollmar 的 $\theta$ 加更新量步骤、自动能级移动和自适应向量剔除。`SmartMax1stOrderCoeff` 控制主要分量的上限，`SCFMinAllowedGap` 则为分母设定下限，以处理能隙为零或极小的异常情形。

同时指定 `SmartMODIIS=true` 和 `SmartAODIIS=false` 可显式选择以 MO-DIIS 启动。在这一特殊模式下，传递设置时程序会有意覆盖常规的 MO-DIIS 启动阈值：第一轮宏迭代仍通过 FDMP/完全对角化生成一个具有物理意义的迭代点，从下一轮起即可使用单点 Kollmar 更新。因此，在此模式下，`SmartMODIISStartIter`、`SmartMODIISMinEq`、`SmartMODIISCollect` 和 `SmartMODIISStart` 不再具有通常的含义。`SmartSCF(MODIIS-BFGS)` 系列组合关键词选用此流程；`SmartSCF(MODIIS)` 则有意保留 AO-DIIS，因而不采用该流程。

(sec:essentials.scf.smartscf.bfgs)=
### BFGS/SOSCF 与 BDIIS

SmartSCF 的 BFGS 层是局部拟牛顿加速器，与 LeanSCF 的 SOSCF 相似。在接管步长控制之前，它便开始收集步位移与梯度变化构成的向量对：

$$
  s_k=x_{k+1}-x_k, \qquad y_k=g_{k+1}-g_k,
$$ (eqn:essentials.scf.smartscf.bfgs.secant)

并使用这些割线向量对改进轨道 Hessian 逆矩阵的近似。将**收集数据**和**启动求解**分开，可使局部 Hessian 模型在 BFGS 接管迭代之前得到充分改进。

BDIIS 是专用于 BFGS/SOSCF 步骤的独立加速方法，利用 DIIS 对 BFGS 提出的步进行外推。单独设置 `SmartBDIIS` 不会启用 BFGS；只有在 `SmartBFGS=true` 且 BFGS 未因显式选用 AH/NR 模式而被禁用时，该选项才生效。它往往能显著提高 BFGS 的稳定性和收敛速率。

:::{tabularcolumns} \Y{0.25}\Y{0.17}\Y{0.58}
:::
(tab:essentials.scf.smartscf.bfgs.controls)=
:::{flat-table} SmartSCF 的 BFGS/BDIIS 控制选项。
:header-rows: 1
:class: footnotesize

* - 选项
  - 默认值
  - 含义
* - `SmartBFGSCollect`
  - `3.33e-3`
  - 开始收集 BFGS 割线信息的轨道梯度阈值。传给求解器的 DIIS 误差收集阈值为该值的三倍。
* - `SmartBFGSStart` / `SmartSOSCFStart`
  - `1.0e-4`
  - BFGS 的梯度启动阈值和 DIIS 误差启动阈值均取此值。
* - `SmartSubMatrixBFGS`
  - `true`
  - 在具备所需 RI 功能时，利用显式构建的活性占据–虚轨道 Hessian 子矩阵初始化 BFGS 的逆 Hessian 模型。
* - `SmartSubMatrixNocc`
  - `20`
  - 活性子矩阵窗口中的最大占据轨道数。
* - `SmartSubMatrixNvirt`
  - `50`
  - 活性子矩阵窗口中的最大虚轨道数。
* - `SmartMaxBFGSLineSearches`
  - `3`
  - BFGS 为摆脱停滞或排除故障可执行的最大线搜索次数。别名：`SmartMaxBFGSLineSearch`、`SmartBFGSMaxLS`、`SmartBFGSMaxLineSearch`。
* - `SmartCampKing`
  - `true`
  - 启用 Camp–King 补救步骤。
:::

传给求解器的常规设置为：BFGS 历史最多保留 15 个向量，至少需要两个向量，最早从第三轮迭代启动；BDIIS 历史保留 15 个向量。这些底层维数目前固定，没有单独的 `%scf` 关键词。使用活性子矩阵模型时，初始化可能需要进行开销较大的临时 RI 变换。若负担过重，可减小 `SmartSubMatrixNocc` 和 `SmartSubMatrixNvirt`，或关闭 `SmartSubMatrixBFGS`。

(sec:essentials.scf.smartscf.bfgs.repair)=
#### BFGS 的试用、修复与一阶求解器重启

BFGS 的稳健性明显不及 DIIS，因此程序专门为其设置了试用期。在 BFGS 的最初几步中，SmartSCF 保留足够的一阶迭代状态，以便在拟牛顿模型不可靠时返回可用的 DIIS 流程。只有在 BFGS 顺利通过试用期后，标准混合策略才会停用 AO-DIIS。

程序以步长控制和局部线搜索保护 BFGS 或 BDIIS 提出的试探步。如果试探步使梯度范数增大，SmartSCF 会恢复更新前的轨道，尝试更短的步长，只接受满足局部改进条件的点。若多次失败，程序会缩小 BFGS 的允许步长。如果达到线搜索次数上限，本次 SCF 余下的迭代将禁用 BFGS，由可用的一阶求解器重新接管。在标准 AO-DIIS/BFGS 预设中，这意味着显式重启 AO-DIIS；若显式以 MO-DIIS 启动，则可能没有可重启的 AO-DIIS 阶段。

典型的诊断信息包括：

```text
SmartSCF policy: BFGS line-search limit reached; killing BFGS and relaunching DIIS
SmartSCF BFGS model failure: resetting BFGS and reactivating AO-DIIS
```

程序有意如此处理：BFGS 是有效的局部加速方法，但如果局部 Hessian 模型有误，程序不会让计算一直困在这一阶段。

(sec:essentials.scf.smartscf.bfgs.campking)=
#### Camp–King 补救步骤

`SmartCampKing` 选项启用一种可打破收敛停滞的补救步骤。Camp–King 方法从当前轨道出发，沿受控路径向对角化当前 Fock 矩阵所得的轨道移动。SmartSCF 构造如下 Cayley 旋转路径：

$$
  C(\alpha)=C_0\,U(\alpha K), \qquad 0\leq\alpha\leq1,
$$ (eqn:essentials.scf.smartscf.bfgs.campking.path)

其中 $K$ 连接两组轨道。程序首先测试完整步长对应的端点。如果该端点未能改善结果，就扫描较短步长所对应的点，仅接受能改善结果的点。若仍无改进，则恢复原轨道。

Camp–King 用于补救，并非常规的收敛算法。它可在重启的 DIIS 迭代陷入停滞后使用，也可在重建局部 BFGS 模型之前使用。如果补救无效，SmartSCF 可以将控制权交还调用方，以免重复执行无效的修复。

(sec:essentials.scf.smartscf.ahnr)=
### 增广 Hessian 与 Newton–Raphson 末期求解器

SmartSCF 使用增广 Hessian（AH）和 Newton–Raphson（NR）步骤完成局部收敛的末期迭代。与 LeanSCF 的 TRAH 不同，这两种方法不用于在初期实现全局收敛。它们在能量面已接近二次型的末期启动，此时一次成功的 AH 或 NR 宏迭代便可能省去漫长的 DIIS 末期迭代，使波函数以很高精度达到驻定状态。通常优先采用 AH 而非纯 NR。

AH 末期求解器求解局部增广特征值问题

$$
\begin{pmatrix}
0 & g^T \\
g & H
\end{pmatrix}
\begin{pmatrix}
1 \\
x
\end{pmatrix}
=\lambda
\begin{pmatrix}
1 \\
x
\end{pmatrix},
$$ (eqn:essentials.scf.smartscf.ahnr.augmentedhessian)

而 NR 求解投影响应方程

$$
  Hx=-g.
$$ (eqn:essentials.scf.smartscf.ahnr.newton)

两者均采用 Krylov 微迭代求解器实现。SmartSCF 可以在一个较小的占据轨道和虚轨道窗口内显式构建 Hessian 子矩阵，并利用其特征值和特征向量构造初始向量与分块预条件器。如下输出

```text
AH active-submatrix spectrum: min= ... max= ... nneg=... nsmall=...
```

可用于判断局部模型是否正定、条件是否良好。

(sec:essentials.scf.smartscf.ahnr.somodeselection)=
#### 二阶模式的选择

:::{tabularcolumns} \Y{0.24}\Y{0.28}\Y{0.48}
:::
(tab:essentials.scf.smartscf.ahnr.somodeselection.modes)=
:::{flat-table} SmartSCF 二阶模式及其可用取值。
:header-rows: 1
:class: footnotesize

* - 模式
  - 可用取值
  - 含义
* - 不使用二阶方法
  - `0`, `Off`, `None`, `No`, `SmartSOOff`
  - 不启动 AH 或 NR。
* - 自动 AH
  - `1`, `Auto`, `SmartSOAuto`
  - 启用实验性的自动 AH 后备策略。BFGS 仍然可用。
* - 显式 AH
  - `2`, `AH`, `SmartSOAH`, `SmartSOTRAH`
  - 启用显式 AH 末期求解器，并禁用 BFGS。
* - 显式 NR
  - `3`, `NR`, `NRSCF`, `SmartSONR`, `SmartSONRSCF`
  - 启用显式 NR 末期求解器，并禁用 BFGS。
:::

:::{warning}
`SmartSOTRAH` 和 `SmartTRAHStart` 是 SmartSCF 中与 AH 末期求解器有关的历史别名。它们**不会**选用 LeanSCF 的 TRAH。为避免与独立的 `%scf trah... end` 输入块发生冲突，程序有意不允许直接将 `SmartSecondOrderMode` 设为 `TRAH`。新的 SmartSCF 输入文件应使用 `AH`。
:::

简单输入关键词：

```orca
! SmartSCF(AH)
! SmartSCF(NR)
! SmartSCF(AUTO)
```

:::{tabularcolumns} \Y{0.27}\Y{0.17}\Y{0.56}
:::
(tab:essentials.scf.smartscf.ahnr.somodeselection.controls)=
:::{flat-table} SmartSCF 的 AH/NR 控制选项。
:header-rows: 1
:class: footnotesize

* - 标准选项
  - 默认值
  - 含义及可用别名
* - `SmartSecondOrderMode`
  - `0`
  - 选择上表列出的模式。别名：`SmartSOMode`。
* - `SmartSOStart`
  - `5.0e-4`
  - AH/NR 的 DIIS 误差启动阈值与梯度启动阈值均取此值。别名：`SmartAHStart`、`SmartNRStart`、`SmartTRAHStart`、`SmartNRSCFStart`。
* - `SmartTrustRadius`
  - `5.0e-3`
  - AH/NR 试探步的初始信赖半径。
* - `SmartMaxSOSteps`
  - `3`
  - 放弃末期求解器之前允许的无效二阶宏迭代步数上限。别名：`SmartMaxAHSteps`。
* - `SmartSubMatrixSO`
  - `true`
  - 在 AH/NR 的初始化和预条件处理中使用活性子矩阵。
* - `SmartSubMatrixNocc`
  - `20`
  - 共用活性窗口内的最大占据轨道数。
* - `SmartSubMatrixNvirt`
  - `50`
  - 共用活性窗口内的最大虚轨道数。
:::

输入块的一般默认设置是 `SmartSOStart=5e-4`。显式指定简单输入关键词 `! SmartSCF(AH)` 或 `! SmartSCF(NR)` 会将该值改为 `3.33e-4`；`! Lean2AH` 使用 `5e-4`，以确保移交的迭代点能进入末期求解器。

(sec:essentials.scf.smartscf.ahnr.sofallback)=
#### 二阶方法失败后的回退与重试

AH 和 NR 均为局部末期求解器。若运行顺利，两者均可将原本可能十分漫长的 DIIS 或 BFGS 末期迭代缩短至一两次宏迭代，并达到严格的 SCF 收敛精度。然而，在二次区域之外，AH 或 NR 步可能使迭代严重偏离解。因此，SmartSCF 在试探前会保存轨道，以便回退。如果试探点被拒绝，程序会恢复已保存的轨道，下一次宏迭代绝不会从被拒绝的点开始。

在仍有一阶求解器可用的混合模式中，如果 AH/NR 尝试失败，程序便退回该一阶求解器。标准策略将末期求解器的启动阈值降低一个数量级，待达到新阈值时再尝试一次。如果第二次尝试也失败，本次 SCF 的余下迭代将关闭 AH/NR，继续沿一阶流程求解。

在 `! Lean2AH` 等移交后只运行末期求解器的模式下，程序有意关闭 SmartSCF 的 DIIS、MO-DIIS 和 BFGS 层。因此，如果 AH 步被拒绝，程序会将控制权交还调用方，以免因回退至完全对角化或阻尼步骤而破坏移交时的局部迭代点。

(sec:essentials.scf.lean2smart)=
## 从 LeanSCF 向 SmartSCF 移交

对于难以收敛的计算，可以先让 LeanSCF 完成较粗略的初始迭代，待波函数在局部已较为合理时，再将所得轨道移交给 SmartSCF。这两个驱动程序共用实际的轨道状态，但分别保存迭代历史和优化器的临时数据。

简单输入关键词：

```orca
! LeanSCFStart
! Lean2AH
```

:::{tabularcolumns} \Y{0.27}\Y{0.17}\Y{0.56}
:::
(tab:essentials.scf.lean2smart.options)=
:::{flat-table} 从 LeanSCF 向 SmartSCF 移交的选项。
:header-rows: 1
:class: footnotesize

* - 标准选项
  - 默认值
  - 含义及可用别名
* - `SmartHandover`
  - `false`
  - 从 LeanSCF 开始，满足移交判据后进入 SmartSCF。别名：`Lean2Smart`。
* - `SmartHandoverThresh`
  - `3.33e-2`
  - 移交阈值。LeanSCF 的 DIIS 误差或 SOSCF 的最大轨道梯度达到该阈值即可移交。别名：`Lean2SmartThresh`。
:::

`! LeanSCFStart` 设置 `CNVSmartSCF=true`、`SmartHandover=true`、`SmartHandoverThresh=3.33e-2`，同时启用 SmartSCF 的 AO-DIIS 和 MO-DIIS。它不显式覆盖 `SmartBFGS`、`SmartBDIIS` 或 `SmartSecondOrderMode`，因此这些选项在输入块中设置的值或其默认值仍然有效。

`! Lean2AH` 专用于只运行末期求解器的情形。它设置 `SmartHandoverThresh=1e-4`、`SmartSecondOrderMode=2` 和 `SmartSOStart=5e-4`，并关闭 SmartSCF 的 AO-DIIS、MO-DIIS、BFGS 和 BDIIS，由 AH 直接接收移交的迭代点。

触发移交时，ORCA 会输出如下信息：

```text
LEANSCF TO SMARTSCF HANDOVER CONDITIONS SATISFIED
HANDOVER TO SMARTSCF AFTER ITER ...
```

(sec:essentials.scf.smart2lean)=
## 从 SmartSCF 返回 LeanSCF 的故障处理

SmartSCF 包含多种内部修复机制。大多数修复都在 SmartSCF 内部完成，包括重置历史向量、恢复回退轨道、重建局部模型、执行 Camp–King 补救、多次拒步后停用 MO-DIIS 或 BFGS，以及从 AH/NR 返回可用的一阶求解器。只有当这些措施均已用尽，或单独运行的末期求解器拒绝了试探步时，SmartSCF 才会主动将控制权交还调用方。这是按预定策略继续计算，并不一定表示数值计算失败。

典型信息如下：

```text
SmartSCF monitor: Camp-King rescue not useful, giving control back
SmartSCF stopped close to convergence: ...
Continuing with LeanSCF/SOSCF machinery from SmartSCF orbitals
```

重启时采用 SmartSCF 已接受的最佳轨道状态。LeanSCF、SOSCF 或 TRAH 均可从该状态出发，使用各自的历史向量继续迭代。

(sec:essentials.scf.smart2lean.repair)=
### SmartSCF 的内部修复机制

:::{tabularcolumns} \Y{0.25}\Y{0.27}\Y{0.48}
:::
(tab:essentials.scf.smart2lean.repair.policies)=
:::{flat-table} SmartSCF 的回退和修复策略。
:header-rows: 1
:class: footnotesize

* - 情形
  - 诊断特征
  - SmartSCF 的处理方式
* - 初始迭代状态较差
  - DIIS 误差或轨道梯度较大。
  - 在可以采纳 DIIS 试探步之前，使用具有物理意义的完全对角化初始步，辅以阻尼、能级移动和 `SmartMax1stOrderCoeff` 约束。
* - 增量 Fock 构建的保护措施
  - 直接法中的增量更新已持续多轮。
  - 按照 `SmartResetFreq` 的设置定期完整构建 Fock 矩阵，在移交或大幅调整策略后也完整构建一次。
* - AO-DIIS 停滞
  - AO-DIIS 已无法有效降低残差。
  - 重置 AO-DIIS 历史，从当前已接受的轨道重新启动。
* - MO-DIIS 试探步被拒绝
  - MO-DIIS 反复提出不安全或无效的试探步。
  - 自适应地剔除历史向量。若多次拒步，则停用 MO-DIIS，由其他已启用的一阶求解阶段继续迭代。
* - 重启 DIIS 后仍然停滞
  - 重新积累一阶历史向量后仍无进展。
  - 若 `SmartCampKing=true`，尝试一次 Camp–King 补救；否则将控制权交还调用方。
* - BFGS 试用期
  - BFGS 已启动，但可靠性尚待确认。
  - 保留回退至一阶方法所需的状态。在标准混合流程中，只有局部试探步获接受后才停用 AO-DIIS。
* - BFGS 或 BDIIS 试探步不佳
  - 梯度增大，或步长需反复缩短。
  - 恢复先前保存的轨道，沿试探步方向执行线搜索，缩小 BFGS 的允许步长，并在必要时停用 BDIIS。
* - BFGS 模型失效
  - 达到线搜索次数上限，或局部模型无法带来进展。
  - 在本次 SCF 的余下迭代中禁用 BFGS，返回可用的一阶求解器；在标准 BFGS 预设中，通常返回 AO-DIIS。
* - BFGS 局部步造成严重偏离
  - 在梯度较大时执行局部步，导致能量与梯度均大幅升高。
  - 可尝试 Camp–King 补救，在修复后的点重建 BFGS/H0 模型，停用 BDIIS，并对后续的纯 BFGS 步施加保护。
* - AH/NR 试探步被拒绝
  - 局部二阶试探步未获接受。
  - 恢复先前保存的轨道。混合模式下返回一阶求解器，将启动阈值降低一个数量级后再尝试一次 AH/NR。
* - AH/NR 第二次失败
  - 第二次启动局部求解器也失败。
  - 在本次 SCF 的余下迭代中禁用 AH/NR，改由可用的一阶求解器继续迭代。
:::

实际排查时可采用以下方法：

- 如果 `SmartSCF(BFGS)` 停滞，可与 `SmartSCF(DIIS)` 或常规 LeanSCF/SOSCF 的结果比较，判断问题是否出在局部 BFGS 模型。
- 如果 `SmartSCF(AH)` 拒绝试探步，可降低 `SmartSOStart` 以推迟 AH 的启动，也可使用 `Lean2AH`，让 LeanSCF 准备更合适的移交点。
- 如果波函数远离极小值，或活性子矩阵的特征值谱中存在重要的负本征模式，应使用 LeanSCF/TRAH，避免强行使用局部 AH/NR 末期求解器。
- 如果活性子矩阵变换所需的内存过大，可减小 `SmartSubMatrixNocc` 和 `SmartSubMatrixNvirt`，或关闭相应的子矩阵初猜。
- 收敛加速算法可以找到驻定的行列式；至于该行列式是否代表化学上正确或稳定的电子态，仍需另行判断。

(sec:essentials.scf.comparison)=
## 求解器比较

以下算例比较各求解器达到 `VeryTightSCF` 收敛标准时的表现。收敛图以轨道梯度的最大范数为纵轴，以 Fock 矩阵或 sigma 向量的构建次数为横轴。计入 sigma 向量的构建次数很重要，因为 TRAH 和 AH/NR 每次宏迭代中可能执行多次内部微迭代。

第一个测试对青霉素这一常见有机分子进行闭壳层 B3LYP 计算，其收敛过程较为平稳。SmartSCF(DIIS) 和 SmartSCF(BFGS) 的表现几乎相同，均在 13 轮 SCF 迭代后达到所要求的最大轨道梯度阈值。LeanSCF(DIIS/SOSCF) 所需步数较多，出现了特有的振荡，经过 17 轮 SCF 迭代才完成。TRAH 仅用几次宏迭代便达到很高的收敛精度，但每次宏迭代中需多次构建 sigma 向量，因此实际耗时更长。SmartSCF(AH) 仅用最后一次增广 Hessian 步就达到严格收敛，但这一步含有多次 AH 微迭代，因此在本例中效率略低于 SmartSCF(DIIS) 和 SmartSCF(BFGS)。所有求解器最终能量的差异都在皮哈特里量级以内。

```{figure} ../../images/scf_solver_comparison_penicillin.png
:name: fig:scf-solver-comparison-penicillin
:width: 100%

青霉素闭壳层 B3LYP/RIJCOSX/def2-SVP 计算的 SCF 收敛过程与耗时比较。
```

第二个例子是由两个咪唑配位的低自旋三价铁血红素基团。由于低自旋 $d^5$ 组态的轨道近乎简并，本例更难收敛。尽管如此，ORCA 的各收敛算法均达到了目标。SmartSCF 的一阶算法仍然需要最少的 Fock 矩阵构建次数，实际耗时也最短。LeanSCF 达到了严格收敛，但过程略不规则；TRAH 的收敛精度很高，但需构建更多次 sigma 向量。所有算法最终得到的能量仍基本相同。

```{figure} ../../images/scf_solver_comparison_ferric_heme.png
:name: fig:scf-solver-comparison-ferric-heme
:width: 100%

具有两个咪唑配体的低自旋三价铁血红素模型的 SCF 收敛过程与耗时比较。
```

最后一个例子是二茂铁阳离子。闭壳层二茂铁失去一个电子后形成轨道简并的 $^2E$ 态，具有 Jahn–Teller 活性。对于这一简并双重态，采用 CAS(2,2) 描述或 $g$-ROHF 处理更为合适。这里有意采用困难的单行列式计算，以检验 SCF 算法遇到收敛问题后的恢复能力。

LeanSCF(DIIS/SOSCF) 和 TRAH 的收敛过程都较为困难，但最终均收敛。SmartSCF(BFGS) 检测到局部 BFGS 模型无效，尝试修复后最终将控制权交还 AO-DIIS，由后者完成收敛。因此，拟牛顿方法在轨道梯度空间中经历的变化更为剧烈；TRAH 的迭代较为规则，但需要许多微迭代。SmartSCF(AH) 首次启动过早，拒绝 AH 步后返回 AO-DIIS；随后将阈值降低一个数量级，再次启动 AH 后成功收敛。这说明了允许 AH 再次尝试的作用。

在这一异常算例中，SmartSCF 得到的 SCF 解随后被发现不稳定，而稳定性分析中的重新收敛过程又回到了同一个较高能量解。LeanSCF 和 TRAH 虽然也遇到了相当大的收敛困难，最终却找到了更好的解。这个例子也提醒我们，收敛加速与稳定性分析所回答的问题不同：求解器能够高效找到驻点，但仍须检查其对应的电子态。

```{figure} ../../images/scf_solver_comparison_ferricenium.png
:name: fig:scf-solver-comparison-ferricenium
:width: 100%

二茂铁阳离子的 SCF 收敛过程与耗时比较。本例特意选取了轨道简并、难以收敛的体系。
```


(sec:essentials.scf.convergence)=
## 收敛容差表

在讨论如何选择求解器之前，需要先明确收敛的定义。ORCA 提供了成组设置收敛参数的关键词，既可使用 `! TightSCF` 等简单输入关键词，也可在 `%scf` 块中指定：

```orca
%scf
  Convergence  Tight
end
```

主要的标量容差如下：

:::{tabularcolumns} \Y{0.22}\Y{0.58}\Y{0.20}
:::
(tab:essentials.scf.convergence.variables)=
:::{flat-table} 基本 SCF 收敛变量。
:header-rows: 1
:class: footnotesize

* - 变量
  - 含义
  - 常规默认值
* - `TolE`
  - 相邻迭代的能量变化。
  - `1e-6`
* - `TolRMSP`
  - 密度变化的均方根值。
  - `1e-6`
* - `TolMAXP`
  - 密度变化的最大值。
  - `1e-5`
* - `TolErr`
  - DIIS 误差阈值。
  - `1e-6`
* - `TolG`
  - 轨道梯度阈值。
  - `5e-5`
* - `TolX`
  - 最大轨道旋转量的阈值。
  - `5e-5`
* - `ConvCheckMode`
  - 规定必须满足哪些收敛判据。
  - `EnergyCheck`
:::

:::{tabularcolumns} \Y{0.55}\Y{0.45}
:::
(tab:essentials.scf.convergence.thresholds)=
:::{flat-table} 各收敛关键词对应的阈值。
:header-rows: 1
:class: footnotesize

* - 变量
  - 取值

* - {cspan}`1` *Sloppy* (`!SloppySCF`/`Convergence Sloppy`)

* - `TolE`
  - 3e-5
* - `TolMAXP`
  - 1e-4
* - `TolRMSP`
  - 1e-5
* - `TolErr`
  - 1e-4
* - `Thresh`
  - 1e-9
* - `TCut`
  - 1e-10
* - `BFCut`
  - 1e-10
* - `TolG`
  - 3e-4
* - `TolX`
  - 3e-4
* - `Z_Tol`
  - 5e-3

* - {cspan}`1` *Loose* (`!LooseSCF`/`Convergence Loose`)

* - `TolE`
  - 1e-5
* - `TolMAXP`
  - 1e-3
* - `TolRMSP`
  - 1e-4
* - `TolErr`
  - 5e-4
* - `Thresh`
  - 1e-9
* - `TCut`
  - 1e-10
* - `BFCut`
  - 1e-10
* - `TolG`
  - 1e-4
* - `TolX`
  - 1e-4
* - `Z_Tol`
  - 3e-3

* - {cspan}`1` *Normal* (`!NormalSCF`/`Convergence Normal`/`!MediumSCF`/`Convergence Medium`)

* - `ConvCheckMode`
  - 2
* - `TolE`
  - 1e-6
* - `TolMAXP`
  - 1e-5
* - `TolRMSP`
  - 1e-6
* - `TolErr`
  - 1e-5
* - `Thresh`
  - 1e-10
* - `TCut`
  - 1e-11
* - `BFCut`
  - 1e-10
* - `TolG`
  - 5e-5
* - `TolX`
  - 5e-5
* - `Z_Tol`
  - 1e-3

* - {cspan}`1` *Strong* (`!StrongSCF`/`Convergence Strong`)

* - `ConvCheckMode`
  - 2
* - `TolE`
  - 3e-7
* - `TolMAXP`
  - 3e-6
* - `TolRMSP`
  - 1e-7
* - `TolErr`
  - 3e-6
* - `Thresh`
  - 1e-10
* - `TCut`
  - 3e-11
* - `BFCut`
  - 3e-11
* - `TolG`
  - 2e-5
* - `TolX`
  - 2e-5
* - `Z_Tol`
  - 7e-4

* - {cspan}`1` *Tight* (`!TightSCF`/`Convergence Tight`)

* - `ConvCheckMode`
  - 2
* - `TolE`
  - 1e-8
* - `TolMAXP`
  - 1e-7
* - `TolRMSP`
  - 5e-9
* - `TolErr`
  - 5e-7
* - `Thresh`
  - 2.5e-11
* - `TCut`
  - 2.5e-12
* - `BFCut`
  - 1e-11
* - `TolG`
  - 1e-5
* - `TolX`
  - 1e-5
* - `Z_Tol`
  - 1e-4

* - {cspan}`1` *VeryTight* (`!VeryTightSCF`/`Convergence VeryTight`)

* - `ConvCheckMode`
  - 2
* - `TolE`
  - 1e-9
* - `TolMAXP`
  - 1e-8
* - `TolRMSP`
  - 1e-9
* - `TolErr`
  - 1e-8
* - `Thresh`
  - 1e-12
* - `TCut`
  - 1e-14
* - `BFCut`
  - 1e-12
* - `TolG`
  - 2e-6
* - `TolX`
  - 2e-6
* - `Z_Tol`
  - 3e-5

* - {cspan}`1` *ExtraTight* (`!ExtraTightSCF`/`Convergence ExtraTight`)

* - `ConvCheckMode`
  - 2
* - `TolE`
  - 1e-10
* - `TolMAXP`
  - 1e-9
* - `TolRMSP`
  - 1e-10
* - `TolErr`
  - 1e-9
* - `Thresh`
  - 1e-13
* - `TCut`
  - 1e-15
* - `BFCut`
  - 1e-13
* - `TolG`
  - 2e-7
* - `TolX`
  - 2e-7
* - `Z_Tol`
  - 3e-6

* - {cspan}`1` *Extreme* (`!ExtremeSCF`/`Convergence Extreme`)

* - `ConvCheckMode`
  - 0
* - `TolE`
  - 1e-14
* - `TolMAXP`
  - 1e-14
* - `TolRMSP`
  - 1e-14
* - `TolErr`
  - 1e-14
* - `Thresh`
  - 3e-16
* - `TCut`
  - 3e-16
* - `TolG`
  - 1e-09
* - `TolX`
  - 1e-09
* - `Z_Tol`
  - 3e-06
* - `BFCut`
  - 3e-16
:::

:::{tabularcolumns} \Y{0.22}\Y{0.38}\Y{0.40}
:::
(tab:essentials.scf.convergence.additional)=
:::{flat-table} 简单输入关键词（如 `!StrongSCF` 等）同时设置的其他阈值。
:header-rows: 1
:class: footnotesize

* - 输入块
  - 变量
  - 取值

* - {cspan}`2` *Sloppy* (`!SloppySCF`/`Convergence Sloppy`)
* - `casscf`
  - `GTol`
  - 5.0e-3
* - 
  - `ETol`
  - 1.0e-6
* - `mdci`
  - `STol`
  - 1.0e-4
* - `mrci`
  - `ETol`
  - 1.0e-5
* - 
  - `RTol`
  - 1.0e-5
* - `cis`
  - `ETol`
  - 1.0e-5
* - 
  - `RTol`
  - 1.0e-5

* - {cspan}`2` *Loose* (`!LooseSCF`/`Convergence Loose`)
* - `casscf`
  - `GTol`
  - 5.0e-3
* - 
  - `ETol`
  - 1.0e-6
* - `mdci`
  - `STol`
  - 1.0e-4
* - `autoci`
  - `STol`
  - 1.0e-4
* - `mrci`
  - `ETol`
  - 1.0e-5
* - 
  - `RTol`
  - 1.0e-5
* - `cis`
  - `ETol`
  - 1.0e-5
* - 
  - `RTol`
  - 1.0e-5

* - {cspan}`2` *Normal* (`!NormalSCF`/`Convergence Normal`/`!MediumSCF`/`Convergence Medium`)
* - `casscf`
  - `GTol`
  - 1.0e-3
* - 
  - `ETol`
  - 1.0e-7
* - `mdci`
  - `STol`
  - 2.5e-5
* - `autoci`
  - `STol`
  - 2.5e-5
* - `mrci`
  - `ETol`
  - 1.0e-6
* - 
  - `RTol`
  - 1.0e-6
* - `cis`
  - `ETol`
  - 1.0e-6
* - 
  - `RTol`
  - 1.0e-6

* - {cspan}`2` *Strong* (`!StrongSCF`/`Convergence Strong`)
* - `casscf`
  - `GTol`
  - 5.00e-4
* - 
  - `ETol`
  - 6.66e-8
* - `mdci`
  - `STol`
  - 7.50e-6
* - `autoci`
  - `STol`
  - 7.50e-6
* - `mrci`
  - `ETol`
  - 6.66e-7
* - 
  - `RTol`
  - 6.66e-7
* - `cis`
  - `ETol`
  - 6.66e-7
* - 
  - `RTol`
  - 6.66e-7

* - {cspan}`2` *Tight* (`!TightSCF`/`Convergence Tight`)
* - `casscf`
  - `GTol`
  - 2.5e-4
* - 
  - `ETol`
  - 2.5e-8
* - `mdci`
  - `STol`
  - 1.0e-5
* - `autoci`
  - `STol`
  - 1.0e-5
* - `mrci`
  - `ETol`
  - 2.5e-7
* - 
  - `RTol`
  - 2.5e-7
* - `cis`
  - `ETol`
  - 2.5e-7
* - 
  - `RTol`
  - 2.5e-7

* - {cspan}`2` *VeryTight* (`!VeryTightSCF`/`Convergence VeryTight`)
* - `casscf`
  - `GTol`
  - 1.0e-5
* - 
  - `ETol`
  - 1.0e-8
* - `mdci`
  - `STol`
  - 1.0e-6
* - `autoci`
  - `STol`
  - 1.0e-6
* - 
  - `D3Thresh`
  - 1.0e-14
* - 
  - `D4Thresh`
  - 1.0e-14
* - 
  - `D5Thresh`
  - 1.0e-14
* - `mrci`
  - `ETol`
  - 1.0e-7
* - 
  - `RTol`
  - 1.0e-7
* - `cis`
  - `ETol`
  - 1.0e-7
* - 
  - `RTol`
  - 1.0e-7

* - {cspan}`2` *ExtraTight* (`!ExtraTightSCF`/`Convergence ExtraTight`)
* - `casscf`
  - `GTol`
  - 2.5e-6
* - 
  - `ETol`
  - 2.5e-10
* - `mdci`
  - `STol`
  - 1.0e-7
* - `autoci`
  - `STol`
  - 1.0e-7
* - 
  - `D3Thresh`
  - 1.0e-14
* - 
  - `D4Thresh`
  - 1.0e-14
* - 
  - `D5Thresh`
  - 1.0e-14
* - `mrci`
  - `ETol`
  - 2.5e-9
* - 
  - `RTol`
  - 2.5e-9
* - `cis`
  - `ETol`
  - 2.5e-9
* - 
  - `RTol`
  - 2.5e-9

* - {cspan}`2` *Extreme* (`!ExtremeSCF`/`Convergence Extreme`)
* - `casscf`
  - `GTol`
  - 1.0e-9
* - 
  - `ETol`
  - 1.0e-12
* - `mdci`
  - `STol`
  - 1.0e-9
* - 
  - `TCutInt`
  - 0.0
* - `autoci`
  - `STol`
  - 1.0e-9
* - 
  - `D3Thresh`
  - 1.0e-14
* - 
  - `D4Thresh`
  - 1.0e-14
* - 
  - `D5Thresh`
  - 1.0e-14
* - `mrci`
  - `ETol`
  - 1.0e-12
* - 
  - `RTol`
  - 1.0e-12
* - `cis`
  - `ETol`
  - 1.0e-12
* - 
  - `RTol`
  - 1.0e-12
:::

还有一组收敛关键词，写作 `!SCFCONV<n>` 或 `%scf Convergence SCFCONV<n> end`，其中 $n$ = 6–12（例如 `!SCFCONV8`）。它们设置 `TolE` = $10^{-n}$，同时将上述*大部分*其他容差设为相应的值。然而，某些容差（如 `Z_Tol`、`TolRMSP` 和 `TolMAXP`）不会随之调整！因此建议优先使用上表列出的关键词。

若 `ConvCheckMode=0`，程序要求*所有*收敛判据均满足才接受计算结果，这是严格的判定方式。在此模式下，程序也有机制处理例外情形：若一项判据未满足，而其他各项均远优于要求，程序仍可判定计算收敛。`ConvCheckMode=1` 表示满足一项判据即可。这种设置风险较高，务必确保每一项判据都足够严格，否则结果将不可靠。默认的 `ConvCheckMode=2` 采用中等严格程度的检查：程序同时检查总能量和单电子能量的变化。如果总能量与单电子能量的比值恒定，自洽场就不再波动，此时可认为计算已经收敛。若重叠矩阵存在很小的特征值，密度的有效数字位数可能仍达不到 `TolMAXP` 和 `TolRMSP` 的要求。

`ConvForced` 是防止使用未收敛波函数执行耗时计算的标志。对于后 Hartree–Fock 方法、激发态计算和对称性破缺计算，默认设置为 `ConvForced=1`。可用 `ConvForced=0` 覆盖此默认行为。

无论 `ConvForced` 取何值，程序都不会对未收敛的波函数进行性质计算或数值计算（NumGrad、NumFreq）！

另一组收敛关键词为 `!SCFCONV<n>` 或 `%scf Convergence SCFCONV<n> end`，其中 $n=6\ldots12$。它们设置 `TolE = 10^{-n}` 和许多相关容差，但不会调整所有次要阈值，因此建议优先使用上文具名的组合关键词。

`ConvForced` 可防止程序对未收敛的波函数执行开销较大的后 SCF 计算。其默认行为取决于所用方法。对于后 Hartree–Fock、激发态、对称性破缺和性质计算，使用未收敛轨道会使结果不可靠，程序会自动设置该标志。

(sec:essentials.scf.tips)=
```{index} SCF 收敛问题
```
## 使用技巧

1. **选择适当的求解器。** 对于大多数常规体系，SmartSCF(DIIS)（等同于 SmartSCF）效率最高。配合二阶方法完成末期迭代（SmartSCF(AH)），可使波函数达到很高的收敛精度。LeanSCF DIIS/SOSCF 也是可靠的默认选择。对于特别难以收敛的开壳层体系，若其他算法进展困难，TRAH 是最稳妥的全局收敛算法。

2. **不要一味增加迭代次数。** 默认允许的 125 轮 SCF 迭代已经相当宽裕。如果计算在约 50–60 轮内仍未收敛，那么即使增加到 100、200、500 或 1000 轮，收敛的可能性也极小。更好的策略是诊断原因，提供更合适的轨道初猜。例如，自由基可从相关闭壳层体系的轨道出发，后者几乎总能平稳收敛；对于轨道近简并的体系，可从电子数相近且基态简单、非简并的离子出发。若弥散函数使计算接近数值稳定性的极限，可先在不含弥散函数的基组下使计算收敛。有经验的计算化学工作者正是这样排查此类问题的。

3. **不要过早启动局部二阶求解器。** SOSCF、SmartSCF(BFGS)、AH 和 NR 都是局部方法。若在远离局部收敛域时启动，它们可能会拒绝试探步，或将控制权交还给全局收敛性更好的求解器。

4. **不同阶段表现不同时，可移交求解器。** 如果 LeanSCF 能稳定初期迭代而末期收敛缓慢，可用 `! Lean2AH` 或 `SmartHandover` 让 LeanSCF 准备波函数，再由 SmartSCF(AH) 完成收敛。

5. **对确实难以收敛的体系使用 TRAH。** 如果 DIIS 振荡、轨道能隙异常，或 SmartSCF 活性子矩阵的特征值谱显示存在负本征模式，应使用 TRAH，避免强行启动局部末期求解器。

6. **检查轨道。** 如果计算收敛到了错误的态，可使用 `Print[P_GuessOrb]`、`Rotate`、对称性破缺工具或稳定性分析来准备更好的初态。

7. **不要仅凭能量判定收敛。** 如果轨道梯度或 DIIS 误差仍很大，能量变化很小也不足以判定收敛。对于 SmartSCF 以及响应和性质计算，这一点尤其重要。

8. **仅在适用的情形下使用有限温度。** 占据数展宽有助于近简并 UHF/UKS 体系收敛，但这是 LeanSCF 的功能，不应与 SOSCF 类局部优化器混用。

(sec:essentials.scf.keywords)=
## 关键词参考

:::{tabularcolumns} \Y{0.31}\Y{0.69}
:::
(tab:essentials.scf.keywords.simple)=
:::{flat-table} 控制 SCF 收敛和选择求解器的简单输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明
* - {cspan}`1` *LeanSCF 的全局收敛策略与局部加速方法*
* - `DIIS` / `NoDIIS`
  - 启用或关闭 LeanSCF 的 AO-DIIS。
* - `ADIIS` / `NoADIIS`
  - 启用自适应的新 DIIS 设置，或恢复常规 DIIS 设置。
* - `KDIIS` / `MODIIS` / `NoKDIIS` / `NoMODIIS`
  - 启用或关闭 MO-DIIS，即在旋转角空间中执行的 DIIS。
* - `SOSCF` / `NoSOSCF`
  - 允许或禁止使用 SOSCF。
* - `TRAH` / `NoTRAH`
  - 运行 TRAH，或禁止自动回退至 TRAH。
* - `Damp` / `NoDamp`
  - 启用或关闭阻尼。
* - `LShift` / `NoLShift`
  - 启用或关闭能级移动。
* - {cspan}`1` *SmartSCF*
* - `SmartSCF` / `SmartSCF(DIIS)` / `SmartSCF(AODIIS)`
  - 先进行完全对角化，再使用 SmartSCF 的 AO-DIIS；关闭 MO-DIIS、BFGS 和 AH/NR。
* - `SmartSCF(MODIIS)` / `SmartSCF(KDIIS)` / `SmartSCF(MO-DIIS)`
  - 启用 SmartSCF 中组合使用 AO-DIIS 与 MO-DIIS/KDIIS 的一阶流程。
* - `SmartSCF(BFGS)`
  - 先启用 SmartSCF 的 AO-DIIS，再使用由 BDIIS 加速迭代步的 BFGS。
* - `SmartSCF(AODIIS-BFGS)` / `SmartSCF(AODIIS/BFGS)` / `SmartSCF(AO-DIIS-BFGS)` / `SmartSCF(AO-DIIS/BFGS)`
  - 显式指定当前 AO-DIIS 转 BFGS/BDIIS 流程的别名。
* - `SmartSCF(MODIIS-BFGS)` / `SmartSCF(MODIIS/BFGS)` / `SmartSCF(KDIIS-BFGS)` / `SmartSCF(KDIIS/BFGS)` / `SmartSCF(MO-DIIS-BFGS)` / `SmartSCF(MO-DIIS/BFGS)`
  - 得到第一个具有物理意义的迭代点后，显式使用 MO-DIIS/KDIIS 进行初期迭代，随后使用 BFGS/BDIIS；关闭 AO-DIIS。
* - `SmartSCF(AUTO)`
  - 启用 AO-DIIS、MO-DIIS、BFGS/BDIIS，以及实验性的自动 AH 后备策略。
* - `SmartSCF(AH)`
  - 启用 SmartSCF 的 AO-DIIS，随后由显式指定的 AH 末期求解器完成收敛。
* - `SmartSCF(NR)`
  - 启用 SmartSCF 的 AO-DIIS 与 MO-DIIS，随后由显式指定的 Newton–Raphson 末期求解器完成收敛。
* - `LeanSCFStart`
  - 从 LeanSCF 开始并移交给 SmartSCF；启用 AO-DIIS 和 MO-DIIS，保留 BFGS/BDIIS 及二阶求解器字段的当前设置。
* - `Lean2AH`
  - 从 LeanSCF 开始，随后直接移交给 SmartSCF，仅用 AH 完成末期迭代。
* - `NoSmartSCF`
  - 关闭 SmartSCF。
* - {cspan}`1` *求解器参数预设*
* - `EasyConv`
  - 为方便使用而保留的旧版预设，假定计算易于收敛，并相应调整阻尼和 DIIS 设置。
* - `NormalConv`
  - 为方便使用而保留的旧版预设，采用常规收敛控制的默认设置。
* - `SlowConv`
  - 为方便使用而保留的旧版预设，采用较保守的阻尼，允许较长的收敛过程。
* - `VerySlowConv`
  - 为方便使用而保留的旧版预设，针对困难情形采用较强阻尼和保守设置。
* - `SCFCONV<n>`
  - 设置 `TolE=10^{-n}` 及许多相关容差；建议优先使用具名的收敛关键词。
* - {cspan}`1` *收敛阈值*
* - `SloppySCF`, `LooseSCF`, `NormalSCF`, `StrongSCF`, `TightSCF`, `VeryTightSCF`, `ExtraTightSCF`, `ExtremeSCF`
  - 成组设置收敛阈值。
* - {cspan}`1` *LeanSCF 的特殊功能*
* - `FracOcc`
  - 启用分数占据。
* - `Smear` / `NoSmear`
  - 启用或关闭电子温度展宽。
* - `FOD`
  - 使用默认设置执行 [FOD 分析](sec:spectroscopyproperties.fod)。
* - `DeltaSCF`
  - 启用 Delta-SCF/MOM 式占据控制。
* - `LSCFalpha`, `LSCFbeta`
  - 选择局域 SCF 方法中的 α/β 轨道编号区间。
:::
