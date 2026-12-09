```{index} 自洽场（SCF）
```

(sec:essentialelements.scfconvergence)=
# 自洽场（SCF）

SCF 收敛是所有电子结构软件都面临的重要问题，因为总运行时间随迭代次数线性增加。因此，改善收敛性仍是提高 SCF 程序效率的最佳途径。在某些情况下，尤其是对于开壳层过渡金属配合物，收敛可能非常困难。针对这些情况，ORCA 着力在保持效率的同时获得合理的 SCF 收敛性。

另一个问题是 ORCA 找到的解是否稳定，即它是否为轨道旋转参数空间中能量曲面上的极小点。尤其对于开壳层单重态，可能很难得到对称性破缺解。此时，SCF 稳定性分析（见 {ref}`sec:essentialelements.stabilityanalysis` 节）可能有所帮助。另请注意，使用 `! TRAH` 时，所得解一定是真正的局部极小点，但未必是全局极小点。

:::{tip}
期望值 $\left<S^2\right>$ 可用于估计体系的自旋污染程度。对于开壳层体系，尤其是过渡金属配合物，强烈建议检查 UCO（非限制性对应轨道，见 {ref}`sec:modelchemistries.hftype.unoucoqro`）的重叠积分，并将相应轨道可视化。此外，对单占轨道有贡献的原子上的自旋布居也可用于表征电子结构。
:::

(sec:essentialelements.scfconvergence.tol)=
## 收敛容差
```{index} SCF 收敛
```

在讨论如何使 SCF 计算收敛之前，先要明确何谓“收敛”。ORCA 提供多种选项来控制能量和波函数的目标精度。可在 `% scf` 块中选择，也可在简单输入行中使用由收敛标准名称与“SCF”组合而成的关键词，例如 `! StrongSCF` 或 `! VeryTightSCF`：

```orca
%scf
  Convergence             # The default convergence is between medium and strong
               Sloppy     # very weak convergence
               Loose      # still weak convergence
               Medium     # intermediate accuracy
               Strong     # stronger
               Tight      # still stronger
               VeryTight  # even stronger
               Extreme    # close to numerical zero of the computer
                          # in double precision arithmetic
 end
```

与其他一些关键词一样，`Convergence` 是一个复合关键词，可为下框中列出的多个变量设置默认值。{numref}`compoundConvergenceThresholds` 列出了各复合关键词所对应的取值。若使用相应的简单输入关键词（`!StrongSCF`、`!VeryTightSCF` 等），还会同时设置 {numref}`compoundAdditionalConvergenceThresholds` 中的参数，这些参数也会影响后 SCF 模块的行为。默认收敛标准合理，通常足以满足大多数需求。若只需粗略查看布居，较宽松的标准可能就已足够，而有些情况可能需要比默认设置更严格的标准。请注意，`Convergence` 既影响目标收敛容差，也影响积分精度，详见直接 SCF 等相关章节。**这一点非常重要：若积分误差大于收敛阈值，直接 SCF 计算就不可能收敛。**

输出中总会列出收敛标准。下面列出的是 `! TightSCF` 对应的收敛标准，该设置常用于过渡金属配合物的计算。

```orca
%scf
  TolE        1e-8  # energy change between two cycles
  TolRMSP     5e-9  # RMS density change
  TolMaxP     1e-7  # maximum density change
  TolErr      5e-7  # DIIS error convergence
  TolG        1e-5  # orbital gradient convergence
  TolX        1e-5  # orbital rotation angle convergence
  Thresh    2.5e-11 # integral prescreening threshold
  TCut      2.5e-12 # primitive integral prescreening cutoff
  ConvCheckMode  2  # = 0: check all convergence criteria
                    # = 1: stop if one of criterion is met, this is sloppy!
                    # = 2: check change in total energy and in one-electron energy
                    #      Converged if delta(Etot)<TolE and delta(E1)<1e3*TolE
  ConvForced        # = 0: convergence not mandatory for next calculation step
                    # = 1: break, if you did not meet the convergence criteria
end
%method
  Z_Tol       1e-4  # CP-SCF solver tolerance
  BFCut       1e-11 # basis function cutoff for numerical integration
end

# Additional tolerances modified by the simple input
%casscf
  GTol       2.5e-4
  ETol       2.5e-8
end
%mdci
  STol         1e-5
end
%autoci
  STol         1e-5
end
%mrci
  ETol       2.5e-7
  RTol       2.5e-7
end
%cis
  ETol       2.5e-7
  RTol       2.5e-7
end
```

(compoundConvergenceThresholds)=
:::{flat-table} 各收敛关键词对应的阈值。
:header-rows: 1

* - 变量
  - 取值

* - {cspan}`1` *极宽松*（`!SloppySCF`/`Convergence Sloppy`）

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

* - {cspan}`1` *宽松*（`!LooseSCF`/`Convergence Loose`）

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

* - {cspan}`1` *中等*（`!MediumSCF`/`Convergence Medium`）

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

* - {cspan}`1` *较严格*（`!StrongSCF`/`Convergence Strong`）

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

* - {cspan}`1` *严格*（`!TightSCF`/`Convergence Tight`）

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

* - {cspan}`1` *极严格*（`!ExtremeSCF`/`Convergence Extreme`）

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

(compoundAdditionalConvergenceThresholds)=
:::{flat-table} 简单输入关键词（如 `!StrongSCF` 等）同时设置的其他阈值。
:header-rows: 1

* - 输入块
  - 变量
  - 取值

* - {cspan}`2` *极宽松*（`!SloppySCF`）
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

* - {cspan}`2` *宽松*（`!LooseSCF`）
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

* - {cspan}`2` *常规*（`!NormalSCF`）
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

* - {cspan}`2` *较严格*（`!StrongSCF`）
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

* - {cspan}`2` *严格*（`!TightSCF`）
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

* - {cspan}`2` *VeryTight* (`!VeryTightSCF`)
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

* - {cspan}`2` *极严格*（`!ExtremeSCF`）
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

另有一组简单关键词 `!SCFCONV<n>`，其中 $n$ = 6–12（例如 `!SCFCONV8`）。这些关键词设置 `TolE` = $10^{-n}$，并将上述其他容差中的*大多数*设为适当值。但有些容差不会随之调整，例如 `Z_Tol`、`TolRMSP` 和 `TolMAXP`！因此，建议使用前面列出的关键词。

若设置 `ConvCheckMode=0`，程序要求满足*所有*收敛标准才判定计算收敛，这一要求相当严格。在此模式下，若有一项未达标，但其余各项均优于要求，程序也有相应机制可判定计算已经收敛。`ConvCheckMode=1` 表示只需满足一项标准。这种设置风险较大，务必确保每项标准都足够严格，否则结果将不可靠。默认设置 `ConvCheckMode=2` 的严格程度适中，程序检查总能量和单电子能量各自的变化。若总能量与单电子能量之比保持不变，自洽场就不再波动，可认为计算已经收敛。若重叠矩阵存在很小的本征值，密度可能尚未收敛到 `TolMaxP` 和 `TolRMSP` 所要求的有效位数。

`ConvForced` 是一个控制标志，用于防止基于未收敛的波函数进行耗时计算。对于后 Hartree–Fock 方法、激发态计算和对称性破缺计算，默认设置为 `ConvForced=1`。可设置 `ConvForced=0` 来覆盖这一默认行为。

无论 `ConvForced` 取何值，程序都不会对未收敛的波函数进行性质计算或数值计算（NumGrad、NumFreq）！

(sec:essentialelements.scfconvergence.damping)=
## 动态阻尼与静态阻尼
```{index} SCF 阻尼
```

阻尼是最早也是最简单的辅助收敛方法。Douglas Hartree 在进行其著名的原子计算时就已提出这一方法。阻尼按下式混合新旧密度：

$$P_{\text{new, damped} } =\left({ 1-\alpha } \right)P_{\text{new} } +\alpha P_{\text{old} }
$$ (eq:50)

其中 $\alpha$ 为阻尼因子，其值必须小于 1。因此，允许范围为 0 至 0.999999（程序不检查该范围）。若 $\alpha$ 大于 1，由于没有新密度混入，计算无法继续。在计算初期，$P_{\text{old} }$ 与 $P_{\text{new} }$ 相差很大，能量剧烈波动，此时阻尼尤为重要。已有多种方案通过动态调整阻尼因子，在 SCF 初期施加强阻尼，到末期则不再施加阻尼。ORCA 实现了 Hehenberger 和 Zerner 的方案 {cite}`zerner1979chem`，用 `CNVZerner=true` 启用。静态阻尼用 `CNVDamp=true` 启用。这两种收敛方法互斥。在计算初期，若尚未进入 DIIS 或 SOSCF 的收敛半径，可采用其中一种方法。阻尼效果尚可，但 ORCA 中的大多数其他收敛方法更有效。

将阻尼与 DIIS 或 SOSCF 联用时，`DampErr` 的取值很重要。DIIS 误差一旦低于 `DampErr`，阻尼便会关闭。若使用 SOSCF，`DampErr` 表示关闭阻尼的轨道梯度阈值。默认值为 0.1 Eh。对于难以收敛的情况，宜将 `DampErr` 设得小得多，例如 0.001。使用关键词 `! SlowConv` 时，程序会在一定程度上自动作此调整。

```orca
%scf
  # control of the Damping procedure
  CNVDamp   true    # default: true
  CNVZerner false   # default: false
  DampFac   0.98    # default: 0.7
  DampErr   0.05    # default: 0.1
  DampMin   0.1     # default: 0.0
  DampMax   0.99    # default: 0.98
  # more convenient:
  Damp fac 0.98 ErrOff 0.05 Min 0.1 Max 0.99 end
end
```

(sec:essentialelements.scfconvergence.levelshift)=
## 能级移动
```{index} SCF 能级移动
```

能级移动是一种常用技术。其基本思路是移动虚轨道能级，减弱对角化后占据轨道与虚轨道的混合，使计算更平稳地收敛到目标态。在近简并情况下，能级移动还有助于防止电子态翻转。Saunders 和 Hillier {cite}`guest1974mol,saunders1973int` 已证明，在特定条件下，能级移动与阻尼等效。

与上一节所述的 `DampErr` 类似，`ShiftErr` 表示关闭能级移动的 DIIS 误差阈值。

```orca
%scf
  # control of the level shift procedure
  CNVShift   true  # default: true
  LShift     0.1   # default: 0.25, energy unit is Eh.
  ShiftErr   0.1   # default: 0.0
  # more convenient:
  Shift Shift 0.1 ErrOff 0.1 end
end
```

(sec:essentialelements.scfconvergence.diis)=
## 迭代子空间直接反演（DIIS） 
```{index} DIIS
```

迭代子空间直接反演（DIIS）由 Pulay {cite}`pulay1980chem,pulay1982comp` 提出。DIIS 稳健、高效且易于实现，已成为大多数现代电子结构程序中*事实上的*标准方法。其基本思路是用一个判据衡量给定试探密度偏离自洽的程度。Fock 矩阵与密度矩阵的对易子 \[**F**,**P**\] 可方便地度量这一误差。利用这一信息，可由当前和先前的 Fock 矩阵外推出一个应当更接近自洽的 Fock 矩阵。实际情况通常如此，且已观察到 DIIS 的收敛速度超过线性收敛。但在少数（开壳层）情况下，DIIS 起初有所进展，随后收敛缓慢甚至无法收敛。接近自洽时，DIIS 需要求解的线性方程组趋于线性相关，此时可用因子 `DIISBfac` 使 DIIS 外推偏向能量最低的那次 SCF 迭代。具体做法是将 DIIS 矩阵的各对角元乘以该因子，但产生最低能量的 Fock 矩阵或密度所对应的对角元除外。`DIISBfac` 的默认值为 1.05。

`DIISMaxEq` 指定最多保留多少个先前的 Fock 矩阵。有人建议取 5–7，也有用户保留 10–15 个 Fock 矩阵。若标准 DIIS 无法收敛，可尝试调整此参数。若 DIIS 在 SCF 初期引发问题，可能需要推迟启用。`DIISStart` 控制 DIIS 的启动，其默认值为 0.2 Eh，通常会使 DIIS 在 0–3 次迭代后启动。也可通过调整 `DIISMaxIt` 控制启动时机。该参数指定启动前最多可进行的迭代次数，达到该次数后，无论误差大小都会启动 DIIS。

```orca
%scf
  # control of the DIIS procedure
  CNVDIIS     true  # default: true
  DIISStart   0.1   # default: 0.2
  DIISMaxIt   5     # default: 12
  DIISMaxEq   7     # default: 5
  DIISBFac    1.2   # default: 1.05
  # more convenient:
  DIIS Start 0.1  MaxIt 5  MaxEq 7  BFac 1.2  MaxC 15.0  end
end
```

若 SCF 收敛困难或无法收敛，应使用 `TRAH` 算法（见 {ref}`sec:essentialelements.scfconvergence.trahscf` 节）。除非显式关闭，否则一旦出现收敛问题，`TRAH` 就会由 `AutoTRAH` 功能自动启用（见 {ref}`sec:essentialelements.scfconvergence.trahscf` 节）。

(sec:essentialelements.scfconvergence.kdiis)=
## Kolmar 的 DIIS（KDIIS）
```{index} KDIIS
```

ORCA 中另一种利用 DIIS 思路的算法称为 KDIIS（Kolmar 的 DIIS{cite}`kollmar1996chem,kollmar1997int`）。KDIIS 将 DIIS 外推与一阶微扰理论相结合，旨在使任意能量表达式的轨道梯度趋于零。因此，该方法无需对角化。根据我们的使用经验，它在许多情况下优于标准 DIIS 算法，但也有例外。使用关键词 `! KDIIS` 可启用该算法，适用于 RHF、UHF 和 CASSCF。

(sec:essentialelements.scfconvergence.soscf)=
## 近似二阶 SCF（SOSCF） 
```{index} SOSCF
```

SOSCF 是一种具有近似二次收敛性的 SCF 方法 {cite}`fischer1992phys,neese2000chem`。其理论较为复杂，此处不作详述。简言之，SOSCF 先估算轨道 Hessian 矩阵的逆，再递归应用 BFGS 公式更新轨道旋转角。经过几次迭代，随着信息积累，对逆矩阵的估计逐步改善，计算随之进入超线性收敛区。在当前实现中，该方法的收敛表现与 DIIS 相当或略好，耗时也稍短。但其稳健性*差得多*，因此对许多问题而言，DIIS 仍是首选（另见下一节关于完整二阶信赖域增广 Hessian（`TRAH`）方法的介绍）。另一方面，若 DIIS 误差停滞在 $\sim$ 0.001 或 0.0001，SOSCF 就很有用。处理这类情况正是 ORCA 实现 SOSCF 的主要动机。

SOSCF 的局限在于，SCF 初期的轨道梯度较大，离二次收敛区还很远。轨道梯度是总能量对轨道旋转参数的导数，这些参数描述占据分子轨道与虚分子轨道的混合。此时 SOSCF 难以奏效，甚至可能剧烈发散。因此，建议仅在 SCF 接近结束、DIIS 可能出现收敛“拖尾”时启用 SOSCF。SOSCF 由变量 `SOSCFStart` 和 `SOSCFMaxIt` 控制。`SOSCFStart` 是轨道梯度阈值。当轨道梯度（或等价的 DIIS 误差）低于 `SOSCFStart` 时，程序启动 SOSCF。`SOSCFMaxIt` 指定最迟启动 SOSCF 的迭代步，即使此时轨道梯度仍高于 `SOSCFStart`，也会启动。

```orca
%scf
  # control of the SOSCF procedure
  CNVSOSCF    true  # default: false
  SOSCFStart  0.1   # default: 0.01
  SOSCFMaxIt  5     # default: 1000
  # more convenient:
  SOSCF Start 0.1  MaxIt 5  end
end
```

对于许多过渡金属配合物的计算，宜采用较保守的 SOSCF 启动标准，否则可能发散。建议将启动阈值设为 0.01 或更小。

(sec:essentialelements.scfconvergence.trahscf)=
## 信赖域增广 Hessian（TRAH）SCF
```{index} TRAH
```

**信赖域增广 Hessian（TRAH）**方法{cite}`Bacskay1981,Salek2007,Hoeyvik2012,Helmich-Paris2021b`是一种稳健的 SCF 收敛算法，它利用电子 Hessian 矩阵的信息，确保计算可靠地收敛到电子基态。对于标准 DIIS/SOSCF 方法失效的困难 SCF 问题，例如开壳层体系或电子结构复杂的分子，该方法尤其有用。

### 何时使用 TRAH

TRAH-SCF 可通过以下方式启动：
- *使用 `! TRAH` 关键词*手动启用**。
- *当标准 SCF 收敛过慢或发散时*自动触发**（`AutoTRAH`）。

```orca
%scf
  AutoTRAH true
end
```

#### AutoTRAH

自动模式（`AutoTRAH`）在对数尺度上对若干次 SCF 迭代的电子梯度范数进行线性插值，以监测收敛行为。完成最少迭代次数（`AutoTRAHIter`，默认值为 20）后，算法分析最近 `AutoTRAHNInter` 次迭代（默认 10 次）的梯度范数。在 $\log_{10}(||\mathbf{g}||)$ 空间进行线性拟合，并用所得直线的斜率 $s$ 评估收敛情况。若斜率表明收敛速度慢于 $10^{-s}$，且 $s < \texttt{AutoTRAHTol}$（默认阈值为 1.125），程序便停止标准 SCF，并使用当前轨道启动 TRAH-SCF。

借助这一机制，ORCA 仅在必要时才切换到更稳健的 TRAH-SCF 方法，从而提高困难 SCF 计算的效率，同时避免给易收敛的计算带来不必要的开销。

要关闭自动启动功能，可使用：

```orca
! NOTRAH
```
或
```orca
%scf
  AutoTRAH false
end
```

### 理论基础

TRAH 以轨道旋转参数 $\mathbf{x}$ 为变量，建立 SCF 能量的二次模型：

$$
E(\mathbf{x}) = E_0 + \mathbf{g}^T \mathbf{x} + \frac{1}{2} \mathbf{x}^T \mathbf{H} \mathbf{x}, \quad ||\mathbf{x}|| \le h
$$

在信赖域约束下最小化 $E(\mathbf{x})$，可得到带能级位移的牛顿方程：

$$
(\mathbf{H} - \mu \mathbf{I}) \mathbf{x} = -\mathbf{g}
$$

算法通过求解缩放后的增广 Hessian 矩阵的特征值问题，间接求解上述方程：

$$
\begin{pmatrix}
  0 & \alpha \mathbf{g}^T \\
  \alpha \mathbf{g} & \mathbf{H}
\end{pmatrix}
\begin{pmatrix}
  1 \\
  \tilde{\mathbf{x}}
\end{pmatrix}
= \mu
\begin{pmatrix}
  1 \\
  \tilde{\mathbf{x}}
\end{pmatrix}
$$

采用 Davidson 算法迭代对角化，直至 $\tilde{\mathbf{x}}$ 的残差范数小于 `TolFacMicro × ||g||`。在区间 $[\alpha_0,\alpha_1]$ 内用二分法调整缩放因子 $\alpha$，以满足信赖域约束。

### 性能与实现细节

- **并行化**：TRAH 支持 MPI 并行，并使用原子轨道（AO）基下的 Fock 矩阵处理大分子。
- **加速**：TRAH 支持 `RIJ`、`RIJONX`、`RIJK` 和 `RIJCOSX`，并与 `C-PCM`、`SMD` 等溶剂化模型兼容。
- **适用方法**：已为 `RHF`、`RKS`、`UHF` 和 `UKS` 实现 TRAH，尚不支持 `ROHF` 和 `ROKS`。
- **高效 Hessian 运算**：与 CP-SCF 和 TD-DFT 类似，梯度和 Hessian 运算使用 AO 基下的 σ 向量以提高效率。

可加快上述步骤的积分网格参数如下：

```orca
%method
  Z_GridXC   1      // Lebedev Grid
  Z_IntAccXC 3.467  // eps parameter of radial grid
  Z_GridX    1      // Lebedev Grid
  Z_IntAccX  3.067  // eps parameter of radial grid
end
```

(sec:essentialelements.scfconvergence.trahscf.keywords)=
### 输入参数
```{index} SCF 关键词
```

```orca
%scf

 # AutoTRAH parameter
 AutoTRAH       true      # enables by default
 AutoTRAHTol    1.125     # slop of gradient convergence
 AutoTRAHIter   20        # first iteration for which TRAH could be called
 AutoTRAHNInter 10        # number of iteration for monitoring convergence progress

 # TRAH parameter
 trah
   MaxRed          24     # maximum number of Davidson micro iterations
   NStart          2      # number of start vectors for Davidson (at least 2)
   TolFacMicro     0.1    # Scaling factor for Davidson convergence
                          #  threshold =  TolFacMicro * || G ||    
   MinTolMicro     1.e-2  # minimum accuracy of micro iterations
   QuadRegionStart 1.e-4  # start Newton-Raphson if || G || < QuadRegionStart 
   tradius         0.4    # initial trust radius
   AlphaMin        0.1    # lower bound of gradient scaling parameter
   AlphaMax        1000.  # upper bound of gradient scaling parameter
   Randomize       true   # add white noise to Davidson start vectors
   PseudoRand      false  # use pseudo random numbers for comparibility
   MaxNoise        1.e-2  # maximum random number magnitude
   OrbUpdate       Taylor # orbital update algorithm (TAYLOR or CAYLEY)
   InactiveMOs     Canonical # CANONICAL or NOTSET
   Precond         Diag   # DIAG, FULL, or NONE
   PreconMaxRed    250    # maximum dimension of FULL Hessian for preconditioning
 end

 TolG 1.e-6  # SCF convergence threshold for gradient norm

end
```

- `Precond = FULL` 对部分重要的分子轨道对使用精确 Hessian，可改善小体系 RHF/UHF 计算的收敛性，但对大分子或 DFT 计算未必有效。
- 使用 `FULL` 时，须启用 RI 并提供辅助基组（`/C`）。

### 使用说明

- **二次收敛**：在解附近，TRAH 具有二次收敛性。
- **收敛保证**：在精确算术且无数值噪声的条件下，TRAH 总会收敛。若实际计算未收敛，可增大 `MAXITER` 或收紧数值阈值（例如提高积分网格精度）。
- **LibXC 兼容性**：ORCA 尚未原生实现某些泛函（如 `PWPB95`）的核。此时可使用 `LIBXC(...)` 进行 TRAH 计算。

### 示例

对于高自旋 $\mathrm{Rh}_{12}^+$ 团簇，DIIS 未能收敛，而 TRAH 使梯度范数稳步降至 $10^{-6}$ 以下：

```{figure} ../../images/trah_scf_typical.*
高自旋构型（$\mathrm{M_s} = 36$）的 $\mathrm{Rh}_{12}^+$ 团簇在 PBE/def2-TZVP 计算中的 TRAH-SCF 梯度范数。结构取自文献 {cite}`Harding2010`。
```

(sec:essentialelements.scf.finitetemp)=
## 有限温度 SCF
```{index} FT-DFT, 费米展宽
```

引入有限温度可对体系的轨道占据数施加类费米展宽，有时能使原本几乎不可能收敛的 SCF 方程收敛。展宽后，电子按费米统计分布在可用轨道上。“化学势”由总电子数保持正确这一条件确定。采用占据数展宽时仍可计算梯度。

```orca
%scf SmearTemp 5000  # ``temperature'' in Kelvin
 end
```

:::{Note}

-   有限温度 SCF（分数占据数或 FOD 分析，分别见 {ref}`sec:essentialelements.scf.fracocc` 和 {ref}`sec:spectroscopyproperties.fod` 两节）*不能*与 `SOSCF` 方法联用。
:::

(sec:essentialelements.scf.fracocc)=
### 分数占据数
```{index} 分数占据
```

目前仅提供最基本的分数占据数处理，用于 UHF/UKS 方法中的轨道简并态。其主要目的是避免对轨道简并的分子和原子进行 DFT 计算时出现对称性破缺。程序检查初猜轨道的能量，找出各组简并轨道，并在每组内平均分配占据数。目前判定轨道简并的能量阈值为 $10^{-3}$ Eh。可按如下方式启用分数占据数：

```orca
%scf
  FracOcc true
end
```

分数占据数的用途显然远超程序目前实现的范围，后续版本可能会更广泛地加以利用。每当使用分数占据数时，程序都会输出警告。应检查分数占据的轨道是否确为预期轨道。

:::{Note}

-   使用 `GuessMode = CMatrix` 会产生问题，因为此时初猜轨道没有轨道能量。程序会在*所有*轨道之间平均分配占据数，这毫无意义。
:::

(sec:essentialelements.scfconvergence.tips)=
## 实用技巧：如何使 SCF 计算收敛
```{index} SCF 收敛问题
```

即使尝试了各种办法，某些分子的 SCF 计算仍可能难以收敛。这几乎总是与开壳层有关，而解决办法也几乎总是提供“更好”的初始轨道。以下是我通常采用的策略（以 DFT 计算为例）：

-   先用小基组（`SV`）和 `LSD` 或 `BP` 泛函进行计算，采用 RI 近似并选用计算开销较低的辅助基组。可取 `Convergence=Loose`，并将最大迭代次数设在 `MaxIter=200` 左右。关键是使用较大的阻尼因子，并保持阻尼直至 DIIS 进入收敛域。可用 `SlowConv` 甚至 `VerySlowConv` 实现这一点。若情况更为棘手，可能需要在这些预设值的基础上进一步增大 `DampFac` 并减小 `DampErr`。这一步计算较为粗略，可能需要多轮迭代才能收敛，但实际耗时仍较短。如果 DIIS 的误差停滞在 0.001 左右，可从此处改用 `SOSCF`，更好的选择是 `TRAH`。

-   使用上一步得到的轨道和 `GuessMode=CMatrix`，在目标基组下开始计算。对于 DFT，通常使用纯 GGA 泛函（如 BP86）。这一步计算通常收敛得较为顺利。

-   使用目标泛函、积分网格等设置完成最终计算。此时，许多体系应能顺利收敛。

还可以尝试以下方法：

-   尝试用相关闭壳层物种的轨道作为初猜。闭壳层分子轨道计算通常更容易收敛。这样有望使开壳层计算的起点落入另一种收敛算法的收敛半径内。

-   尝试用正电荷数更高的阳离子的轨道作为初猜。阳离子计算通常更容易收敛。

-   尝试先用较小的基组进行计算。小基组计算更容易收敛。随后可选择 `GuessMode=CMatrix` 或 `GuessMode=FMatrix`，这一选择会影响收敛行为。

-   采用较大的能级位移。这会增加迭代次数，但可提高收敛算法的稳定性。（`shift shift 0.5 erroff 0 end`）

-   进行 DFT 计算时，可尝试以该分子的 Hartree–Fock 解为起点。HF 计算的 HOMO–LUMO 能隙较大，通常稍易收敛（当然也有例外）。

-   仔细检查初始轨道（`Print[P_GuessOrb]=1`），判断它们对所研究的分子是否合理。可能需要用 `Rotate` 调整轨道顺序，才能使计算顺利收敛。

-   收敛问题多半源于“不合理”的结构。请检查坐标单位（埃或玻尔）是否正确，以及程序是否正确识别了该单位。

-   若 UHF 计算遇到困难，可先尝试 ROHF（尤其是 SAHF 或 CAHF），再转入 UHF 计算。

-   可尝试 `Guess=Hueckel`、`PAtom `，甚至 `HCore`。

-   有时可先让计算收敛到非目标态，再用 `Rotate` 调整该态的轨道顺序，并以此为起点尝试收敛到目标态。

-   同样，也可通过 SCF 稳定性分析（见 {ref}`sec:essentialelements.stabilityanalysis` 节）调整不合适的轨道，生成新的初猜。

-   尝试以较大的阻尼因子（`DampFac=0.90` 或更大）开始计算，并将关闭阻尼的 DIIS 误差阈值设得较小（如 `DampErr=0.02`）。这会增加迭代次数，但有可能使计算进入收敛域。

-   以上建议主要适用于 Hartree–Fock 和 DFT。对于 CASSCF，手册的 CASSCF 一节介绍了可用选项及其在解决收敛问题中的作用。许多情况下，修改初猜或引入能级位移都会有所帮助。可以大胆使用较大的能级位移（如 2.0，甚至 3.0）。手册附有 CASSCF 教程，详述计算过程，并给出有关收敛的实用建议。初猜的选择至关重要。有些初猜更适合有机分子，另一些则更适合过渡金属配合物，因此教程讨论了 ORCA 提供的多种初猜选项。

-   若已用其他量子化学程序使体系收敛，希望节省在 ORCA 中重新收敛的时间，可用 MOKIT 等第三方工具将该程序得到的收敛轨道转换为 ORCA 格式（见 {ref}`sec:utilities.2mkl` 节）。但在程序 A 中使波函数收敛后，再到程序 B 中重新收敛，仍有不可避免的开销。即使波函数已在程序 A 中完全收敛，程序 B 通常仍需额外进行几次 SCF 迭代，原因之一是两个程序通常使用不同的积分网格。因此，仅在预计可显著节省时间时使用此方法。

-   如果试遍了办法都无济于事，就先歇一歇，约个朋友去附近的酒馆坐坐（也可以给我发封不太客气的邮件，不过这多半不会让你的计算收敛得更快 $\ddot \smile$）。

(sec:essentialelements.localSCF)=
## 局域 SCF 方法

X. Assfeld 和 J.-L. Rivail 开发的局域 SCF（LSCF）方法（{cite}`LSCF`）可在冻结选定轨道（即保持其不变）的约束下优化单行列式波函数，同时使所有轨道满足正交性要求。LSCF 方法可用于非限制性 Hartree–Fock 或非限制性 DFT 计算。

使用 LSCF 方法时，需根据计算的初猜轨道，选定要在 SCF 过程中冻结的轨道。在 SCF 块中使用 `LSCFalpha` 和/或 `LSCFbeta` 关键词，分别指定要冻结的 α 和 β 轨道，轨道编号紧随相应关键词。用**区间**指定轨道，最多可给出五个区间（5$\times$2 个数，以逗号分隔）。在下例中，`LSCFalpha 0,1,4,4,10,12` 表示冻结编号 0 至 1（**0,1**,4,4,10,12）、4（0,1,**4,4**,10,12）和 10 至 12（0,1,4,4,**10,12**）的 α 轨道。同理，`LSCFbeta  0,3,5,5` 表示冻结编号 0 至 3 和 5 的 β 轨道。

```orca
%scf
LSCFalpha 0,1,4,4,10,12
LSCFbeta  0,3,5,5
end
```

冻结轨道并非 Fock 算符的本征函数，因此其轨道能量没有物理意义。在 LSCF 过程中，人为将冻结占据轨道的能量设为初猜轨道中最低的占据轨道能量减去 1000 Hartree，将冻结虚轨道的能量设为最高虚轨道能量加上 1000 Hartree。因此，排序后所有冻结占据轨道均位于轨道序列的开头，冻结虚轨道则位于末尾。

(sec:essentialelements.scf.keywords)=
## 关键词

SCF 过程的简单输入关键词汇总于 {numref}`sec:essentialelements.scf.keywords`。

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:essentialelements.scf.keywords.simple)=
:::{flat-table} SCF 过程的简单输入关键词
:header-rows: 1
:class: footnotesize
* - 关键词
  - 说明
* - {cspan}`1` *收敛加速*
* - `DIIS`
  - 启用 [DIIS](sec:essentialelements.scfconvergence.diis)
* - `NoDIIS`
  - 禁用 [DIIS](sec:essentialelements.scfconvergence.diis)
* - `KDIIS`
  - 启用 [Kollmar 的 DIIS 方法](sec:essentialelements.scfconvergence.kdiis)
* - `TRAH`
  - 启用 [TRAH](sec:essentialelements.scfconvergence.trahscf)
* - `NoTRAH`
  - 禁用 [TRAH](sec:essentialelements.scfconvergence.trahscf)
* - `SOSCF`
  - 启用 [SOSCF](sec:essentialelements.scfconvergence.soscf)
* - `NoSOSCF`
  - 禁用 [SOSCF](sec:essentialelements.scfconvergence.soscf)
* - `Damp`
  - 启用[阻尼](sec:essentialelements.scfconvergence.damping)
* - `NoDamp`
  - 禁用[阻尼](sec:essentialelements.scfconvergence.damping)
* - `LShift`
  - 启用[能级位移](sec:essentialelements.scfconvergence.levelshift)
* - `NoLShift`
  - 禁用[能级位移](sec:essentialelements.scfconvergence.levelshift)
* - {cspan}`1` *求解器参数选择（见 {numref}`sec:essentialelements.scfconvergence.damping`）*
* - `EasyConv` 
  - 假定不存在收敛问题。
* - `NormalConv` 
  - 默认求解器参数
* - `SlowConv` 
  - 为难以收敛的体系选择适当的 SCF 求解器参数。大多数过渡金属配合物属于此类。
* - `VerySlowConv` 
  - 为极难收敛的体系选择适当的 SCF 求解器参数。
* - `SCFCONV<n>`
  - 将 `TolE` 设为 10e-n，并根据 {numref}`compoundConvergenceThresholds` 和 {numref}`compoundAdditionalConvergenceThresholds` 调整其余大多数容差（不推荐！）
* - {cspan}`1` *[分数占据数](sec:essentialelements.scf.fracocc)*
* - `FracOcc` 
  - 启用分数占据（同时计算 [FOD](sec:spectroscopyproperties.fod)）
* - `Smear` 
  - 使用 `SmearTemp=5000` 启用占据数展宽（同时计算 [FOD](sec:spectroscopyproperties.fod)）
* - `NoSmear` 
  - 禁用占据数展宽
* - `FOD`
  - 使用默认设置（TPSS/def2-TZVP、TightSCF、SmearTemp = 5000 K）进行 [FOD 分析](sec:spectroscopyproperties.fod)
:::
:::{raw} latex
\endgroup
:::