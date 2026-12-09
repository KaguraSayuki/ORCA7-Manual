(sec:modelchemistries.casscf)=
# 完全与不完全活性空间自洽场（CASSCF 与 RAS/ORMAS）
```{index} CASSCF
```

(sec:modelchemistries.casscf.intro)=
## 引言

完全活性空间自洽场（CASSCF）是多组态自洽场方法的一种特殊形式，可视为 Hartree-Fock 方法的推广。它是研究静态相关效应的有力工具，也为 MR-CI 和 MR-PT 计算提供了坚实基础。CASSCF 既可用于基态或激发态，也可用于这些态的平均。ORCA 的实现较为通用，还可处理不完全活性空间，此时略去活性轨道之间的旋转。这类[不完全模型空间](sec:modelchemistries.casscf.basic.modelspace)包括任意选定的参考组态、受限活性空间（RAS）和占据受限多活性空间（ORMAS）。以下主要讨论完全活性空间。

这一主题颇为复杂，要成功开展计算，需要使用者对所研究的问题有深入理解。为此，除手册外，我们还编写了 [CASSCF 教程](https://orcaforum.kofo.mpg.de/filebase/index.php?file/55-casscf-tutorial/)（须登录论坛），介绍计算方案设计和程序使用方面的实用技巧。

以下几种情况适合采用 CASSCF：

-   多个近简并组态使波函数具有显著的多参考特征（静态相关）。

-   波函数需要用多个行列式描述，例如原子、离子和过渡金属配合物的多重态。

-   化学键断裂或部分断裂。

-   需要生成一组兼顾多个电子态的轨道。

-   为处理动态相关的多参考方法（NEVPT2、MRCI、MREOM 等）提供起点。

-   为多行列式或多参考波函数构造严格的自旋本征函数。
    
在上述情况下，单行列式 Hartree-Fock/DFT 方法的表现都很差，而 CASSCF 仍是合适的选择。CASSCF 将轨道分为三个子空间：（a）内部（非活性）轨道，在所有组态态函数（CSF）中均为双占据；（b）部分占据的活性轨道；（c）虚（外部）轨道，在所有 CSF 中均为空轨道。

内部子空间和活性子空间各分配固定数目的电子。若有 $N$ 个*活性*电子分布在 $M$ 个轨道中，则称其为 CASSCF($N$,$M$) 波函数。组态相互作用步骤（CAS-CI）纳入 $N$ 个电子在 $M$ 个轨道中可形成的全部自旋本征函数，并通过改变分子轨道（MO）系数和 CI 系数使能量达到驻值。可对任意多种自旋多重度分别求取任意数目的根，并以用户指定的方式对这些态的能量取平均，以此优化 CASSCF 能量。

CASSCF 的一个优点是具有完全变分性，因而解析梯度的计算相对容易。由此，CASSCF 可用于几何优化和数值频率计算。需要指出，态平均 CASSCF 对单个态一般不具有完全变分性；要满足这一条件，必须针对所关心的态优化轨道。

ORCA 可计算多种性质，包括 g 张量、零场分裂（ZFS）、圆二色性（CD）、磁圆二色性（MCD）、磁化率和偶极矩等。多数 CASSCF 性质（如 EPR 参数）在[准简并微扰理论](sec:spectroscopyproperties.qdpt_magnetic_properties)框架下计算。某些性质（如零场分裂）还可通过微扰理论计算，或从有效哈密顿量中严格提取。可计算的性质及相应选项详见 {numref}`sec:modelchemistries.casscf.properties`。上述性质均在 CASSCF 模块内计算。[穆斯堡尔参数](sec:spectroscopyproperties.moessbauer)是一个例外：当密度容器中已有所需密度时，可在 `%EPRNMR` 块中用常规关键词计算。一般来说，`%EPRNMR` 块中的性质通过线性响应理论求得。针对若干特定性质，{numref}`sec:spectroscopyproperties.casscfresp` 介绍了如何将该理论推广至 CASSCF 波函数。

:::{note}
CASSCF 模块提供 [CASPT2](sec:modelchemistries.caspt2)、[NEVPT2](sec:modelchemistries.nevpt2) 及其变体。更高阶的多参考理论（如 [FIC-NEVPT4(sd)](sec:modelchemistries.autoci.ficnevpt.nevpt4)）见 [AutoCI 模块](sec:modelchemistries.autoci)和 [MRCI 模块](sec:modelchemistries.mrci)。
:::

(sec:modelchemistries.casscf.theory)=
## 理论
```{index} CASSCF; 理论
```

以 $I$ 表示电子态、$S$ 表示该态的自旋，则 CASSCF 波函数可写为

$$\left| \Psi_I^S \right\rangle= \sum_{k} { C_{kI} \left| \Phi_k^S \right\rangle}.
$$ 

这里将波函数展开为一组组态态函数（CSF）的线性组合，每个 CSF 又由行列式按总自旋 $S$ 适配后线性组合而成。

为确定具体的 CSF 集合（$\Phi_{I}^{S}$），用户须将分子轨道空间划分为三个子空间：

 * “非活性轨道”在所有 CSF 中均为双占据。
 * “活性轨道”的占据数可随 CSF 改变。
 * “外部轨道”在所有 CSF 中均为空轨道。
 
完全模型空间 CAS($N$,$M$) 包含在活性空间内进行全组态相互作用（FCI）时产生的全部 CSF：将 $N$ 个活性电子分配到 $M$ 个活性轨道中，体系的其余电子则占据双占据的非活性轨道。**活性轨道是此波函数形式的核心，必须审慎选择。** 随着活性电子数和轨道数增加，CSF 数目增长极快，基本呈阶乘增长。实际可处理的上限因体系而异，大致为 $\sim$14 个活性轨道，或活性空间内约一百万个 CSF。更大的活性空间可使用近似 FCI 求解器处理，例如[迭代组态展开 CI（ICE-CI）](sec:modelchemistries.iceci) 或[密度矩阵重整化群（DMRG）方法](sec:modelchemistries.dmrg)。[^approxfci] 在某些情况下，[RAS 或 ORMAS 等不完全模型空间](sec:modelchemistries.casscf.basic.modelspace)也是可行选择。

展开系数 $C_{kI}$ 构成第一组变分参数。每个 CSF 都用同一组正交归一的分子轨道 $\psi_{i} \left({ \mathrm{\mathbf{r} }} \right)$ 构造，这些分子轨道又用基函数展开为 $\psi_{i} \left({ \mathrm{\mathbf{r} }} \right)=\sum\nolimits_\mu{c_{\mu i} \phi_{\mu } \left({ \mathrm{\mathbf{r} }} \right)}$。分子轨道系数 $c_{\mu i}$ 构成第二组变分参数。

CASSCF 波函数的能量由 Rayleigh 商给出：

$$E\left({ \mathrm{\mathbf{c} },\mathrm{\mathbf{C} }} \right)=\frac{\left\langle { \Psi
_{I}^{S} \left|{ \hat{{H} }_{\text{BO} } } \right|\Psi_{I}^{S} } \right\rangle}{\left\langle { \Psi_{I}^{S} \left|{ \Psi_{I}^{S} } \right.} \right\rangle},
$$ 

该能量是真实总能量的上界。不过，CASSCF 计算的目标**并非**给出接近精确值的总能量，而是得到定性正确的波函数，为进一步处理动态电子相关提供良好的起点。

CASSCF 的完全变分性体现在：对于 MO 系数和 CI 系数这两组参数的变化，能量均达到驻值。收敛时，能量对两组系数的梯度均为零：

$$\frac{\partial E\left({ \mathrm{\mathbf{c} },\mathrm{\mathbf{C} }} \right)}{\partial
c_{\mu i} }=0,
$$

$$\frac{\partial E\left({ \mathrm{\mathbf{c} },\mathrm{\mathbf{C} }} \right)}{\partial
C_{kI} }=0.
$$ 

对于完全模型空间，分别在三个子空间内部作酉变换不会改变波函数和能量。因此，每个子空间内的轨道只确定到相差一个酉变换，程序需要选定一种正则化方式。ORCA 默认使用以下[最终轨道](sec:modelchemistries.casscf.basic.actorbs)：

 *  活性空间采用自然轨道；

 *  内部空间采用使该子空间内 CASSCF Fock 矩阵对角化的轨道；

 *  外部空间采用使该子空间内 CASSCF Fock 矩阵对角化的轨道。

(sec:modelchemistries.casscf.theory.optimization)=
### CASSCF 波函数的优化

除简单情形外，CASSCF 波函数的优化通常比 RHF（或 UHF）波函数困难得多。根本原因在于 **c** 和 **C** 的变化可能强烈耦合，而能量泛函在（**c**，**C**）空间中可能存在许多局部极小点。因此，初始轨道的选择极为重要；将哪些轨道和电子纳入活性空间，对 CASSCF 研究能否成功具有决定性影响。

变换到自然轨道后，通常可以按占据数对活性轨道分类，占据数的范围为 0.0 至 2.0。如果活性空间中包含占据数接近零或接近 2.0 的轨道，几乎必然会遇到收敛问题。占据数在 0.02 至 1.98 之间通常很合理，一般不会造成严重的收敛困难。这是因为，当活性轨道接近双占据时，能量对该轨道与内部轨道之间的旋转极不敏感；外部轨道与占据数很小的活性轨道之间的旋转也是如此。不过，在某些情况下（如研究势能面），可能无法避免在活性空间中纳入弱占据或几乎非活性的轨道，这时就需要采用最有效的收敛辅助手段（见下文）。

除 [TRAH-CASSCF](sec:modelchemistries.casscf.basic.trah) 求解器{cite}`Helmich-Paris2022` 外，ORCA 采用[两步法](sec:modelchemistries.casscf.basic.2step)：在每一轮循环（宏迭代）中，先在当前分子轨道基下求解 CAS-CI 问题，再用酉矩阵 U 更新轨道系数：

$$\mathrm{\mathbf{c} }^{\text{new} }=\mathrm{\mathbf{c} }^{\text{old} }\mathrm{\mathbf{U} }$$

随后开始下一轮循环，直至收敛，即能量不再变化（默认 `ETol 1e-8`）或轨道梯度接近零（默认 `GTol 1e-3`）。相比之下，[一步法](sec:modelchemistries.casscf.basic.trah)同时更新轨道系数和 CI 系数。

两种方法都通过反对称矩阵（$X_{pq} =-X_{qp}$）将酉变换参数化：

$$\mathrm{\mathbf{U} }=\exp \left({\mathrm{\mathbf{X} }} \right),$$ 

其中 $X_{pq}$ 表示非冗余轨道旋转，即不同子空间之间的旋转。

与单行列式波函数（RHF、UHF、RKS、UKS）类似，CASSCF 也有一阶收敛方法。例如，当前默认的微扰 SuperCI（`SuperCI_PT`）{cite}`kollmarSXPT2019` 只需要轨道梯度：

$$\frac{\partial E\left({ \mathrm{\mathbf{X} },\mathrm{\mathbf{C} }} \right)}{\partial
X_{pq} }.$$ 

所需的变换积分 $(tu|vx)$（$tuv$ 为活性轨道，$x$ 可属于任一子空间）数目很少，即使计算规模较大，也易于全部存放在主存中。

二阶 CASSCF 方法则需计算 Hessian 矩阵，并用到 $(pq|xy)$ 和 $(px|qy)$ 两类积分（$p,q=$ 内部或活性轨道；$x,y=$ 任意轨道）。这组积分规模相当大，生成它们需要大量 CPU 时间和磁盘空间。增广 Hessian 法（`NR`）等常规二阶方法能有效处理的分子规模较为有限。`NR` 在极小点附近效率很高，但初始轨道离解较远时稳健性较差。[限制步长增广 Hessian 法（`TRAH`）](sec:modelchemistries.casscf.basic.trah)缓解了许多这类问题，是一种更稳健的二阶方法，也可处理较大的体系。{cite}`Helmich-Paris2022` 该方法采用原子轨道直接算法，通过 [RI 近似](sec:modelchemistries.casscf.basic.ri)处理大部分积分。细节见原始文献。

(sec:modelchemistries.casscf.theory.stateaveraging)=
### 态平均
在许多情况下，希望针对多个态的平均能量优化轨道。为说明具体做法，将态 $I$ 的能量改写为

$$E_{I} \left({ \mathrm{\mathbf{c} },\mathrm{\mathbf{C} }} \right)=\sum\limits_{pq} { \Gamma
_{q}^{p\left( I \right)} h_{pq} } +\sum\limits_{pqrs} { \Gamma
_{qs}^{pr\left( I \right)} \left({ pq\left|{ rs} \right.} \right)}
$$ 

其中，$\Gamma_{q}^{p\left( I \right)}$ 和 $\Gamma_{qs}^{pr\left( I \right)}$ 分别为该态的单粒子和双粒子约化电子密度矩阵（指标 $p, q, r, s$ 遍及非活性和活性子空间）：

$$\Gamma_{q}^{p\left( I \right)} =\left\langle { \Psi_{I}^{S} \left|{E_{q}^{p} } \right|\Psi_{I}^{S} } \right\rangle$$

$$\Gamma_{qs}^{pr\left( I \right)} =\frac{1}{2}\left\langle { \Psi_{I}^{S}
\left|{ E_{q}^{p} E_{s}^{r} -\delta_{qr} E_{s}^{p} } \right|\Psi_{I}^{S} }
\right\rangle$$

对密度矩阵作加权平均，即可求得平均能量。各态的权重 $w_{I}$ 可由用户自由指定，但其和必须为 1。

$$\Gamma_{q}^{p\left({ av} \right)} =\sum\limits_I { w_{I} \Gamma _{q}^{p\left( I \right)} }
$$ 

$$\Gamma_{qs}^{pr\left({ av} \right)} =\sum\limits_I { w_{I} \Gamma_{qs}^{pr\left( I \right)} }
$$ 

$$\sum\limits_I { w_{I} } =1
$$ 


(sec:modelchemistries.casscf.basic)=
## 基本用法

任何 CASSCF 计算都必须提供两项最基本的输入信息：活性电子数和活性轨道数。

```orca
%casscf 
        NEl  4  # number of active space electrons
        NOrb 6  # number of active orbitals
end
```

ORCA 的 CASSCF 程序可对不同自旋多重度的态取平均。以列表给出各个多重度，并分别指定每种多重度要计算的根数：

```orca
%casscf Mult   1,3 # here: multiplicities singlet and triplet

        NRoots 4,2 # four singlets, two triplets
        end
```

如果启用了 ORCA 的对称性处理（`! UseSym`），必须为每个多重度块指定一个不可约表示。ORCA 会在输出中列出给定对称性下各*不可约表示*所对应的编号。

```orca
%casscf Mult   1,3 # here: multiplicities singlet and triplet
        irrep  0,1 # here: irrep for each mult. block (mandatory!)
        NRoots 4,2 # four singlets, two triplets
```

同时指定多个根和多重度时，通常进行的是态平均 CASSCF（SA-CASSCF）计算。程序默认赋予各多重度块相同的权重，同一块内各根的权重也相等。用户可以分别为多重度块和各根指定自定义权重：

```orca
%casscf Mult 1,3   # here: multiplicities singlet and triplet
        NRoots 4,2  # four singlets, two triplets
        BWeight 2,1 # singlets and triplets weighted 2:1
        Weights[0] = 0.5,0.2,0.2,0.2 # singlet weights
        Weights[1] = 0.7,0.3         # triplet weights
        end
```

程序会自动归一化这些权重，使全部权重之和等于 1。若希望针对某一激发态收敛，可将 `Weights[0]` 数组设为 `0.0,0.0,1.0 `（此设置针对第三个激发态优化轨道）。如果轨道优化过程中有多个态发生交叉，最终会导致收敛困难。

顺带指出，态平均计算收敛后的轨道兼顾了所选各态。ORCA 默认只输出 SA-CASSCF 梯度范数。使用关键词 `PrintGState`，可在计算结束时汇总各个态的轨道梯度。

```orca
%casscf
  ...
  PrintGState true # optional printing of the state-specific orbital gradients
end
```
(sec:modelchemistries.casscf.basic.2step)=
### 轨道优化（两步法）

下面讨论两步法的可用选项。在该方法中，轨道更新与 CI 问题的求解依次进行。CI 求解通常从子矩阵给出的初始猜测出发，子矩阵大小由 CI 子块中的关键词 `NGuessMat` 决定。一次轨道更新与一次 CI 求解构成一轮 CASSCF 宏迭代。当轨道梯度足够小（||g|| < `Restart_GTol`）时，CI 迭代使用上一轮宏迭代的 CI 矢量作为初始猜测。宏迭代反复进行，直至梯度范数满足收敛标准（||g|| < `GTol`）或能量变化足够小（$\Delta E$ < `ETol`）。

功能更强、计算成本略高的一步法见 {numref}`sec:modelchemistries.casscf.basic.trah`。值得指出的是，只需更换初始猜测轨道，就能解决不少收敛问题。

:::{warning}
以下关键词均为可选项，仅在遇到严重收敛困难时才应使用。理想情况下，默认设置或 `!TRAH` 即已足够。
:::

除默认的微扰 SuperCI（`SuperCI_PT`）{cite}`kollmarSXPT2019` 外，程序还实现了以下几种轨道优化方法。

```orca
# Keywords to be used as Orbstep/Switchstep
SuperCI_PT  # perturbative SuperCI (first-order) - default
TRAH        # restricted-step augmented Hessian (second-order 1-step)
#
SuperCI     # SuperCI (first-order)
DIIS        # DIIS (first-order)
KDIIS       # KDIIS (first-order)
SOSCF       # approx. Newton-Raphson (first-order)
NR          # augmented Hessian Newton-Raphson
            # unfolded two-step procedure
            # - still not true second-order
```

各种收敛算法各有所长。一阶方法每次迭代的成本低，但通常比二阶方法需要更多迭代。梯度离收敛尚远时，程序使用 `OrbStep` 指定的算法；接近收敛时，改用 `SwitchStep`。具体切换判据由 `SwitchConv` 和 `SwitchIter` 控制。

```orca
%casscf 
  OrbStep    SuperCI # or any other from the list above
  SwitchStep DIIS    # or any other from the list above

  SwitchConv 0.03 # gradient at which to switch
  SwitchIter 15   # iteration at which the switch takes place
                  # irrespective of the gradient

  MaxIter     75  # Maximum number of macro-iterations
end
```

程序选择收敛策略时需兼顾速度与稳健性。默认策略在 `OrbStep` 和 `SwitchStep` 中均使用 `SuperCI_PT`。{cite}`kollmarSXPT2019` 即使轨道恰好双占据或完全为空，该算法也很稳健。对于占据数接近这些临界值的轨道，还可通过 `DThresh`（默认 1e-6）排除涉及这些轨道的旋转。不过，该方法在轨道优化中采取的步长较为激进。在基组投影或采用 `PAtom` 初始猜测（内禀基组投影）等情况下，程序选取的步长可能过大。此时可用 `MaxRot`（默认 0.2）限制步长。下文的 `DThresh` 和 `MaxRot` 是 `SuperCI_PT` 专用关键词。许多用户觉得能级平移比 `MaxRot` 更直观，因此当前版本也允许设置能级平移。**与其他收敛算法不同，SuperCI_PT 无需能级平移，强烈不建议使用。** 除 `GradScaling`（见下文）外，后面介绍的其他阻尼技术均不适用于 `SuperCI_PT`。

```orca
# SuperCI_PT specific settings
MaxRot 0.05  # cap stepsize 
DThresh 1e-6 # thresh for critical occupation
```

**若默认设置遇到收敛问题，建议尝试 `!TRAH`。** 另一种做法是组合使用 `OrbStep SuperCI`、`SwitchStep DIIS` 和较大的能级平移量（2 Eh），往往很快就能奏效，不过这一方案通常需要更多次迭代。此外，与 SuperCI(PT) 不同，如果活性轨道的占据数恰为 2.0 或 0.0，`SuperCI`、`DIIS` 和 `KDIIS` 都可能遇到困难。`KDIIS` {cite}`kollmar1996chem,kollmar1997int` 基于微扰理论，是常规 `DIIS` 的一种近似，可以避开冗余旋转。这两种 DIIS 方案都能避免展开空间中的线性相关。

```orca
MaxDIIS    15    # max. no of DIIS vectors to keep
DIISThresh 1e-7  # overlap criteria for linear dependency
```

将 `SuperCI` 与 `DIIS`（切换后的算法）结合使用，特别适合保持活性空间的组成。为此只需调整能级平移。**在这一方案中，能级平移是控制收敛最重要的参数。**

```orca
# default = dynamic level-shifting based on Ext-Act, Int-Act
ShiftUp      2.0   # static up-shift the virtual orbitals
ShiftDn      2.0   # static down-shift the internal orbitals
MinShift     0.6   # minimum separation subspaces 
```

当活性、非活性和虚轨道的能量范围发生重叠时，能级平移尤为重要。程序会输出各子空间之间的能量间隔。理想情况下，`Ext-Act` 和 `Act-Int` 都应为正，且大于 0.2 Eh，这有助于程序在整个迭代过程中保持活性空间的组成。如果输入中未指定平移量，ORCA 会自行选择，以确保子空间之间至少保持 `MinShift` 指定的能量间隔。

```orca
E(CAS)=  -230.590325053 Eh DE=    -0.000798832
  --- Energy gap subspaces: Ext-Act = -0.244   Act-Int = -0.002
  --- current l-shift: Up(Ext-Act) = 0.54   Dn(Act-Int) = 0.30
```

在所有已实现的轨道优化方案中，步长都与梯度范数相关。可以用关键词 `GradScaling` 设置恒定的阻尼因子。请注意，对默认收敛算法（`SuperCI_PT`）不建议使用阻尼和能级平移。

```orca
GradScaling  0.5   # constant damping in all steps
```

有时即使已仔细选择活性空间，初始梯度仍离收敛很远。为保留*合适的*活性空间，可暂时只允许非活性轨道与外部轨道之间的旋转，待梯度范数足够小后再恢复其他旋转。阈值可用 `FreezeIE` 设置。一旦梯度在非活性–外部旋转方向上的分量所占权重低于 `FreezeIE`，全部约束即解除。默认情况下，如果总梯度范数大于 1.0，且涉及活性轨道的旋转权重小于 5%，ORCA 就会冻结这些旋转。将阈值设为零可关闭该功能。

同样，可用阈值 `FreezeActive` 对近双占据轨道与非活性轨道之间的旋转施加阻尼。只要这类旋转的总权重小于 `FreezeActive`，便对其施加阻尼。与 `ShiftDn` 不同，它只抑制内部–活性轨道旋转中*引起困难的*部分。除 `SuperCI_PT` 外，所有轨道优化方案均可使用此选项。

```orca
FreezeIE 0.4       # keep active space until int-ext rotation have
# a contribution of less than 40% to the ||g||
FreezeActive 0.03  # keep almost doubly occupied orbitals as long as
# their contribution is less than 3%  to the ||g||
```

如果从已收敛的 Hartree-Fock 轨道出发，芯轨道在 CASSCF 优化过程中通常不会发生很大变化。收敛末期进展缓慢往往与涉及低能轨道的旋转有关，而这些旋转对总能量的贡献相当小。使用 `FreezeGrad` 关键词可在轨道优化中略去这些旋转。

```orca
FreezeGrad   0.2  # omit  hitting a gradient norm ||g|| <0.2
```

CASSCF 启动时会列出受此设置影响的轨道。

```orca
FreezeGrad                         ... enabled if ||g|| is below 0.02
  Note Convergence can be signaled if the reduced gradient reaches GTol

  Last  frozen  orbital             ... 9
  First deleted orbital             ... 320
  Once rotations with core and deleted orbitals are stabilized they will be damped.
```

默认情况下，涉及冻结芯轨道（或已删除虚轨道）的旋转仍然保留。启用 FreezeGrad 时，程序会输出相应梯度相对于总梯度的比例。

```orca
||g|| =      0.001240414 Max(G)=    -0.000431747 Rot=319,1
  --- Option=FreezeGrad: ||g|| =      0.001081707
  = 87.21%
  Omitting frozencore elements
```

基于 DIIS 的算法有时收敛较慢，尤其可能在最后阶段迟迟达不到收敛标准。在这一区域，增广 Hessian 方法（`NR`）以及成本较低的拟 Newton 法（`SOSCF`）通常表现更好。应注意，Newton-Raphson 法是为**凸曲面**上的优化设计的（此时 Hessian 矩阵为半正定）。过早启用 NR 时，这一条件很可能尚未满足。此时程序会警告 Hessian 矩阵存在负本征值或负对角元，如下面的输出片段所示。接下来的优化步很大，其效果难以预测：既可能使计算更接近收敛，也可能导致 CASSCF 立即发散。

```orca
||g|| =      0.771376945 Max(G)=     0.216712933 Rot=140,53
  --- Orbital Update [        NR]
  Warning:  NEGATIVE diagonal element D(81,53)=    -4.733590
  Warning:  NEGATIVE diagonal element D(82,53)=    -4.737955
  ...
```

对较大的体系，程序以迭代方式求解增广 Hessian 方程（NR 迭代）。当残差范数 $<r|r>$ 足够小时，即视为已求解。负本征值不仅影响 CASSCF 的整体收敛，也会影响这些 NR 迭代。

```orca
--- Orbital Update [        NR]
  AugHess Tolerance (auto): Tol= 1.00e-07
  AUGHESS-ITER   0: E=    -0.174480747 <r|r>=      0.558679452
  AUGHESS-ITER   1: E=    -0.308672359 <r|r>=      0.468254671
  AUGHESS-ITER   2: E=    -0.434272813 <r|r>=      0.286305469
  AUGHESS-ITER   3: E=    -0.439149451 <r|r>=      0.286514628
  AUGHESS-ITER   4: E=    -0.605787445 <r|r>=      0.191691955
  AUGHESS-ITER   5: E=    -0.607766529 <r|r>=      0.310450670
  AUGHESS-ITER   6: E=    -0.611674930 <r|r>=      0.141402593
  AUGHESS-ITER   7: E=    -0.623145299 <r|r>=      0.394505306
  AUGHESS-ITER   8: E=    -0.658410333 <r|r>=      0.166915094
  AUGHESS-ITER   9: E=    -0.790571374 <r|r>=      4.722929453
  AUGHESS-ITER  10: E=    -0.790590554 <r|r>=      4.716012014
  AugHess: No convergence in the Davidson procedure	
  ...
```

在非凸能量曲面上，一些较细致的 NR 设置也会影响收敛行为。为求完整，下面列出有关关键词，但不建议更改默认值。如果负本征值使整体收敛无法改善，建议推迟切换到 NR 的时机（`switchconv, switchiter`）。由于无法预先知道曲面的曲率，通常需要做一些尝试。

```orca
%casscf 
  ...
  # NR specific settings:
  aughess
    Solver   0             # Davidson (default)
             1             # Pople (pure NR steps)
             2             # DIIS
             
    MaxIter 35             # max. no. of CI iters.
    MaxDim  35             # Davidson expansion space
    MaxDIIS  12            # max. number of DIIS vectors
    
    UseSubMatrixGuess true # diag a submatrix of the Hessian
                           # as an initial guess
                           
    NGuessMat 512          # size of initial guess matrix (part of
                           # the Hessian exactly diagonalized)
                           
    ExactDiagSwitch 512    # up to this dimension the Hessian
                           # is exactly diagonalized (small problems)
                           
    PrintLevel 1           # amount of output during AH iterations
    Tol    1e-6            # convergence tolerance
    Compress true          # use compressed storage
    DiagShift 0.0          # shift of the diagonal elements of the
                           # Hessian
                           
    UseDiagPrec true       # use the diagonal in updating
    SecShift 1e-4          # shift the higher roots in the Davidson
                           # secular equations
                           
    UpdateShift 0.5        # shift of the denominator in the
                           # update of the AH coefficients
  end
end
```

:::{Note}

-   再次强调：强烈建议先查看轨道，确认将要进入活性空间的确实是所需轨道！在开始 CASSCF 计算之前，先想清楚参考空间应包含哪些物理成分，往往能解决许多问题。轨道选得不合适，会导致收敛不佳或结果精度差。选择活性轨道始终需要对所研究分子的化学和物理性质有切实理解。

-   请先尝试用默认设置运行程序，再考虑高级选项。如果收敛困难，请查看输出，阅读警告，并检查梯度和能量的变化趋势。可以尝试 `!TRAH`。许多情况下，单纯增大 `MaxIter` 并无帮助。

-   谨慎使用 `!tightscf`、`!verytightscf` 等关键词。它们提高了积分精度要求，这通常是有益的，但也会收紧 CASSCF 的收敛阈值。如果不需要更严格的能量收敛标准，可在 casscf 块中用 `ETol` 重新设定。对于许多应用，能量收敛精度无须高于 $10^{-8}$。
:::

(sec:modelchemistries.casscf.basic.2step.incremental)=
#### 增量构建 Fock 矩阵

数值噪声往往显著影响收敛，尤其是在最后几轮迭代中。增量构建 Fock 矩阵是数值噪声的一个来源。因此，提高完整重建 Fock 矩阵的频率有时会有所帮助。

```orca
ResetFreq 1 # reset frequency for direct SCF
```

如果活性空间内的轨道变化很小，ORCA 会利用上一轮的密度矩阵近似计算活性 Fock 矩阵，以省去第二次 Fock 矩阵构建。不过，这一近似也可能引起数值不稳定。将阈值 `SwitchDens` 设为零可启用精确构建。默认情况下，程序从较大的初值（1e-2）开始，必要时自动减小该参数。

```orca
SwitchDens  0.0001 # ~GTol * 0.1
```

(sec:modelchemistries.casscf.basic.2step.actconstraints)=
#### 监测活性空间

迭代时，**选择活性轨道的准则是使其与前几轮迭代的活性轨道重叠最大**。这一准则不限制轨道的性质，因此初始局域化轨道可以保持局域性及原有顺序。有些方法需要这一特点，例如密度矩阵重整化群（DMRG）。此功能由关键词 `ActConstraints` 控制，默认在前 3 轮宏迭代之后启用。对于 SuperCI 等轨道优化方法，使用自然轨道更有利，因此可以关闭这种重叠约束，改为构造自然轨道（见下文）。用户未指定 `ActConstraints` 时，ORCA 会根据当前轨道优化步骤选择合适的设置。

```orca
ActConstraints  0 # no checks and no changes
                1 # maximize overlap of active orbitals and check sanity (default for DIIS)
                2 # make natural orbitals in every iteration (default SuperCI)
                3 # make canonical orbitals in every iteration
                4 # localize orbitals
```

除了使重叠最大化，**`ActConstraints 1` 还会检查活性空间的组成是否改变**，即是否有轨道被旋转出活性空间。如果发现此类变化，ORCA 会中止计算，并保存最后一组有效轨道。下面是一个报错示例。

```orca
--- Orbital Update [      DIIS]
  --- Failed to constrain active orbitals due to rotations:
  Rot( 37, 35) with OVL=0.960986
  Rot( 38, 34) with OVL=0.842114
  Rot( 43,104) with OVL=0.031938
```

在这段输出中，活性空间包含编号为 37 至 43 的轨道。程序报告轨道 37、38 和 43 的性质已发生变化。活性轨道 43 与前一组活性轨道的重叠仅为 3%，程序因而中止。产生这种现象的原因有多种。如果总是在相同的轨道上出现这一错误，值得将与它们发生旋转的另一方轨道可视化并加以检查。这可能意味着活性空间不均衡，需要扩大。在许多情况下，调整能级平移或减小 switchconv 就足以维持活性空间的组成。有时关闭合理性检查（`ActConstraints 0`）并重新旋转轨道，也能使 CASSCF 更接近收敛。改进计算方案可以避免其中一些问题。[CASSCF 教程](https://orcaforum.kofo.mpg.de/filebase/index.php?file/55-casscf-tutorial/)对此有更详细的讨论。

在参数扫描等情况下，`ActConstraints` 可能适得其反，应予关闭，因为此时需要允许活性空间的组成发生变化。以 CAS(2,2) 描述乙烯绕双键的旋转为例：虽然活性空间始终由成键和反键 $\pi$ 轨道组成，但从重叠构象变为交错构象时，构成这两个轨道的原子轨道成分会发生变化。视输入设置（orbstep 和扫描点数）而定，这种变化可能使程序中止。


(sec:modelchemistries.casscf.basic.trah)=
### 轨道优化（一步法）：使用 TRAH-CASSCF 实现稳健收敛

限制步长二阶收敛算法 TRAH 现已同时支持态特定和态平均 CASSCF 计算。{cite}`Helmich-Paris2022` 要在 CASSCF 计算中启用 TRAH，只需在任一简单输入行中加入 `!TRAH`，并提供辅助基组。

```orca
# Auxiliary basis of type /C needed for !TRAH
! TRAH Def2-SVP Def2-SVP/C TightSCF

%casscf
  # define CAS(6,6) 
  NEl 6
  NOrb 6
  
  # two lowest singlets states
  Mult 1
  NRoots 2
end

*xyz 0 1
  N   0.0   0.0   0.0
  N   0.0   0.0   1.1
end
```

在大多数情况下，无需调整输入参数。需要特别考虑的是活性分子轨道表象的选择，它会显著影响自旋耦合体系的收敛速率。如图 {numref}`fig:trah-cas-spin` 所示，这类计算以局域化活性轨道表现最佳。其他情况下应采用默认的自然轨道。

(fig:trah-cas-spin)=
```{figure} ../../images/trah_cas_fe_s_cluster.*

采用不同活性轨道基时，SXPT 与 TRAH 的误差收敛情况。
```

[活性轨道基](sec:modelchemistries.casscf.basic.2step.actconstraints)的输入选项如下：
```orca
%casscf
 ActConstraints Natural   # default
end
```

| 活性轨道选项 | 含义 |
|:----------------|:-------------------|
| NatOrbs | 保持单电子约化密度矩阵（1-RDM）为对角矩阵。**默认选项**。 |
| LocOrbs | 每轮宏迭代均对活性分子轨道进行 Foster-Boys 局域化。 |
|         | 推荐用于**自旋耦合体系**。 |
| Unchanged | 保持活性分子轨道基不变，主要用于调试。 |
| CanonOrbs | 保持活性分子轨道空间的总 Fock 矩阵为对角矩阵。实验性选项。 |


请注意，与 SCF 程序不同，CASSCF 目前**没有** `AutoTRAH` 功能。必须在输入中显式请求 TRAH。


(sec:modelchemistries.casscf.basic.ri)=
### 使用 RI 近似

对较大分子进行 CASSCF 计算时，RI、RI-JK 和 RIJCOSX 近似可显著加快计算。{cite}`kollmarSXPT2019` CASSCF 过程中有两个彼此独立的积分生成与变换步骤。除了构建 Fock 矩阵所需的常规积分（也是 HF 和 DFT 方法的核心）外，构建轨道梯度和 Hessian 矩阵还需要其他积分。后者可通过 `TrafoStep RI` 近似处理，需要指定辅助基组（/C，或更准确的 /JK）。注意，/J 型辅助基组不足以拟合这些积分。如果没有合适的辅助基组，可尝试 `AutoAux` 功能。{cite}`autoaux` 原则上，程序提供三个不同的辅助基组位置，可在 `%basis` 块中分别指定（见 {numref}`sec:essentials.basisset`）。下面以 CAS(6,6) 重新计算 {numref}`sec:modelchemistries.casscf.orbitals` 一节中的苯基态。

```orca
! SV(P) def2-svp/C
! moread
%moinp "Test-CASSCF-Benzene-2.mrci.nat"

# Commented out: Detailed settings of the auxiliary basis in the %basis block,
#                where the AuxC slot is relevant for the option TrafoStep RI.
# %basis 
# auxC "def2-svp/C"
# end

%casscf  
  # define CAS(6,6)
  NEl    6
  NOrb   6
  
  # singlet ground state
  Mult   1         
  NRoots 1
  
  trafostep ri # enables the RI approximation
end
```

此次计算得到的能量为 `-230.590328 Eh`，此前的结果为 `-230.590271 Eh`。RI 误差仅为 0.06 mEh，在实际应用中完全可以忽略。使用较大的 `/JK` 辅助基组，误差通常更小（本例为 0.02 mEh）。即使最终需要更高精度，先用 RI 使 CASSCF 预收敛也值得考虑。所得轨道通常能为后续不使用 RI 的计算提供好得多的初始猜测，从而节省计算时间。

`TrafoStep RI` 只影响 CASSCF 中的积分变换，Fock 算符仍按常规方式使用四指标积分计算。若希望完全避免计算四指标积分，可指定 `!RIJCOSX`，从而显著缩短每轮迭代耗时。该关键词隐含 `TrafoStep RI`，并采用 COSX 近似构建 Fock 矩阵。此时必须额外提供一组 **/J** 辅助基组。

```orca
! SV(P) def2-SVP/C RIJCOSX def2/J
! MORead
%moinp "Test-CASSCF-Benzene-2.mrci.nat"

# Commented out: Detailed settings of the auxiliary basis in the %basis block,
#                where the AuxJ and AuxC slot are mandatory.
# %basis 
# AuxJ "def2/J"     
# AuxC "def2-svp/C" 
# end

%casscf  
  # define CAS(6,6)
  NEl    6
  NOrb   6
  
  # singlet ground state
  Mult   1
  NRoots 1
end
```

加速效果和精度与 RHF、UHF 计算中的情况相似。本例中，`RIJCOSX` 带来的误差为 1 mEh。计算能量差时，由于误差抵消，此方法的表现更好。RIJCOSX 尤其适用于使大体系的计算达到收敛。请注意，大规模计算应收紧积分截断阈值并加密数值积分网格，详见 {numref}`sec:essentials.ri.rijcosx`。网格过于稀疏时，CASSCF 的精度和收敛性都会变差。另一种方案是使用 RIJK 近似，以 `!RIJK` 启用，也可在常规模式（`Conv`）下运行以进一步加速。在 `Conv` 模式下，**必须提供一组共用的辅助基组**，且该基组应足够大，既能近似构建 Fock 矩阵，也能拟合梯度和 Hessian 矩阵所需的积分。在直接模式下，可在 `AuxC` 位置另行指定辅助基组。

```orca
! SV(P) RIJK  def2/JK

# Commented out: Detailed settings of the auxiliary basis in the %basis block,
#                where only the auxJK slot must be set.
# %basis 
# AuxJK "def2/JK" # or "AutoAux"
# end
```

对于 CASSCF，RIJK 方法的精度和稳健性更好，例如本例的误差仅为 0.5 mEh。


(sec:modelchemistries.casscf.basic.actorbs)=
### 最终轨道：正则化方式的选择
计算收敛后，ORCA 还要执行最后一轮宏迭代，以确定轨道的*最终形式*。对于完全活性空间（CAS），这些变换不会改变最终能量和波函数。但如果使用 ICE 或 DMRG 等近似 CAS-CI 求解器，最终的轨道变换会影响所得的解。影响大小取决于近似波函数的截断水平（如 `TGen`、`TVar` 和 `MaxM`）。默认情况下，内部空间和外部空间的最终轨道是相对于态平均 Fock 算符的正则轨道，活性轨道则取自然轨道。其他轨道表象也同样有效，并可针对各个子空间分别选择。

```orca
#internal space
IntOrbs CanonOrbs # canonical
        LocOrbs   # localized
        Unchanged # no changes
        
        # partner orbitals for the active space based 
        # on various concepts
        PMOS      # based on orthogonalization tails.
        OSZ       # based on oscillator orbital      
        DOI       # based on differential overlap

#external space
ExtOrbs CanonOrbs # canonical
        LocOrbs   # localized
        Unchanged # no changes
                   
        # partner orbitals for the active space based 
        # on various concepts
        PMOS      # based on orthogonalization tails.
        OSZ       # based on oscillator orbital
        DOI       # based on differential overlap
        DoubleShell # based on the shell and angular momentum 
                    # of the highest active orbitals, the first few
                    # virtual orbitals correspond to the doubled-shell.
                    # All other virt. orbitals are canonicalized.
                    # For 3d-metal complexes, these are the 4d orbitals! 
                    # For 4d-metal complexes, these are the 5d orbitals! 
                    # And so on...              
#active space
ActOrbs NatOrbs   # natural
        CanonOrbs # canonical
        LocOrbs   # localized
        Unchanged # no changes
        dOrbs     # purify metal d-orbital and call the AILFT
        fOrbs     # purify metal f-orbital and call the AILFT
        SDO       # Single Determinant Orbitals: this is only possible if the
                  # active space has a single hole or a single electron.
                  # SDOs are then the unique choice of orbitals that simultaneously
                  # turns each CASSCF root into a single determinant.
```

SDO 仅用于活性轨道空间。{cite}`Lang2019` 另一组选项（`PMOS, OSZ, DOI, DoubleShell`）用于非活性和外部空间，目的是辅助扩展当前的活性空间。这四种选项均重新构造紧邻活性空间的前 `NOrb` 个轨道（NOrb 为活性轨道数），同一子空间中的其余轨道仍为正则轨道。各选项构造轨道的依据不同。

-   `PMOS` 根据活性轨道的正交化尾部，为所选活性空间生成对应的成键或反键轨道。

-   `OSZ` 为每个活性轨道生成一个使偶极–偶极相互作用最大的配对轨道。

-   `DOI` 的原理与 OSZ 相同，但最大化的是微分重叠。

-   `DoubleShell` 仅用于外部空间。程序分析最高的活性分子轨道或由 `DoubleShellMO` 指定的轨道，生成一组角动量相同、径向分布更为弥散的轨道。

上述四种选项还可通过关键词 `RefMO/DoubleShellMO` 指定参考分子轨道。指定 `RefMO/DoubleShellMO` 后，默认行为会改变。对于 `PMOs`、`OSZ` 和 `DOI`，指定子空间内的全部轨道都以同一个参考分子轨道（必须是活性轨道）为基准，按同一个目标函数的最大化准则选取。默认设置则分别对每个活性分子轨道最大化一个目标函数，为其选出一个*最佳*轨道。也就是说，默认情况下，每个活性轨道在指定的相邻子空间中都有各自对应的*最佳*轨道。

```orca
RefMO 17         # MO with number 17 (default =-1)
DoubleShellMO 17 # MO with number 17 (default =-1)
```

这些选项都是辅助工具。在扩展活性空间前，仍应检查所得轨道。对于过渡金属配合物，`PMOS` 尤其有助于找到合适的以配体为主的轨道。另有一些专为配位化学设计的选项（`dOrbs, fOrbs, DoubleShell`）。作为本手册补充的 [CASSCF 教程](https://orcaforum.kofo.mpg.de/filebase/index.php?file/55-casscf-tutorial/)中有更详细的说明。
(PrintWFDets)=
如果活性空间仅由一组金属 d 轨道组成，自然轨道可能是这些 d 轨道的混合。将 `ActOrbs` 设为 `dOrbs` 后，程序会重新组合活性轨道，以得到*纯* d 轨道（配体场轨道）。对 f 轨道使用 `fOrbs` 也有同样作用。此外，关键词 `dOrbs` 会自动启动*从头算*配体场分析（AILFT）。{cite}`atanasov_modern_2011,lang_ailft_2020` 已有多项研究报道了这种方法的应用。{cite}`atanasov_detailed_2011,suturina_ailft_2015,aravena_periodic_2016,jung_ailft_2017,singh_covalency_2017,chakraborty_electronic_2017,chilkuri_revisiting_2017,chilkuri_aom_2020` 请注意，轨道的具体表象取决于所选坐标系，因此建议先将分子适当定向。AILFT 的更多细节见 {numref}`sec:modelchemistries.casscf.AbInitioLFT`、原始论文及附有示例的 [CASSCF 教程](https://orcaforum.kofo.mpg.de/filebase/index.php?file/55-casscf-tutorial/)。


(sec:modelchemistries.casscf.basic.cascistep)=
```{index} CI 求解器
```
### CI 求解器（CFGCI、CSFCI、ACCCI、……、ICE）

默认的 CI 求解器以组态态函数（CSF）为基，并按轨道组态（CFG）组织波函数。程序在内存中以 CFG 树存储波函数。随着活性空间扩大，树的规模也随之增大，最终限制了 CASSCF 模块可处理的体系规模。

更大的活性空间可采用 [DMRG](sec:modelchemistries.dmrg) 方法或本研究组开发的[迭代组态展开（ICE）](sec:modelchemistries.iceci)处理。{cite}`chilkuri_ice1,chilkuri_ice2` DMRG 和 ICE 都给出全 CI 的近似解。活性空间的大小上限取决于体系及所需精度，两种方法一般都能处理含 10 至 40 个轨道的活性空间。[CASSCF 教程](https://orcaforum.kofo.mpg.de/filebase/index.php?file/55-casscf-tutorial/)给出了分别使用 ACCCI 和 ICE 作为 CI 求解器的示例。

```orca
%casscf
  CIStep CFGCI # CSF based CI (default)
         CSFCI # CSF based CI  
         ACCCI  # CSF based CI solver with faster algorithm for
	        # multi-root calculations
         ICE    # CSF based approximate CI -> ICE/CIPSI algorithm
         DMRGCI # density matrix renormalization group approach instead of the CI
end
```

在 ICE 方法中，计算耦合系数相当耗时，而且默认每轮宏迭代都要重新计算。为避免重复构建，建议一次生成耦合系数库（`cclib`），然后在所有 ICE 计算中复用。ICE 方法及 `cclib` 的详细说明见 {numref}`sec:modelchemistries.iceci`。

常规 CI 求解器（CFGCI、CSFCI、ACCCI、ICE）的具体参数可在子块中设置。

```orca
%casscf 
...
  # CI specific settings
  ci
    MaxIter 64     # max. no. of CI iters.
    MaxDim  10     # Davidson expansion space = MaxDim * NRoots
    NGuessMat 2048 # Initial guess matrix: 2048x2048
    PrintLevel 3   # amount of output during CI iterations
    ETol   1e-10   # default 0.1*ETol in CASSCF
    RTol   1e-10   # default 0.1*ETol in CASSCF
    GuessType  -1  # option for the CI guess. 
				   # default=-1: automatic  
				   # GuessMat: submatrix guess.
				   # Restart: restart using old CI solution
    
    TPrint  1e-3  # Thresh to print the CI Coefficients / CI weights
    PrintWF 0     # (default) prints only the CFGs
            csf   # Printing of the wave function in the basis of CSFs
            det   # Printing of the wave function in the basis of Determinants
    
    # ICE/CIPSI specific settings
    # See ICE section of the manual:
    CIPSIType  0   # 0: CFG based (default)
                   # 1: CSF based 
    TGen   1e-4    # ICE generator thresh
    TVar   1e-11   # ICE selection thresh, default = TGen*1e-7
    RIter      1   # Iteration number to start ICE CI iteration from
                   # the previous CI solution. default=-1 (automatic)
    
  end
end
```

将 `CIStep` 设为 DMRGCI 会调用 G. K.-L. Chan 研究组开发的 **BLOCK** 程序。{cite}`chan2002jcp,chan2004jcp,gosh2008jcp,sharma2012jcp` 关于 **BLOCK** 程序及其输入参数的详细说明，以及密度矩阵重整化群（DMRG）方法的概述和示例，见本手册的 {ref}`sec:modelchemistries.dmrg`。

**BLOCK** 中实现的 DMRG 完全适配自旋对称性。不过，当前版本的 **BLOCK** 尚不能提供自旋密度及其相关性质。要启动 DMRG 计算，请在常规 CASSCF 输入中加入 `CIStep DMRGCI`。ORCA 会设置默认参数并生成 **BLOCK** 所需的输入。一般而言，DMRG 对活性空间内的轨道旋转并不具有不变性。程序**默认**自动排列轨道顺序（`Fiedler`）。更细致的设置可在 CASSCF 的 `dmrg` 子块中指定；关键词完整列表见 {numref}`sec:modelchemistries.dmrg`。

```orca
%casscf
  NEl  8
  NOrb 6
  Mult 3
  CIStep DMRGCI

  # Detailed settings
  dmrg
    # more/refined options
    ...
  end
end
```

强烈建议使用分别局域化的轨道开始计算。任何一组初始轨道（gbw 文件）都可以使用 `orca_loc` 程序局域化。在 shell 中输入 `orca_loc` 即可查看简要帮助，了解如何编写局域化输入。包含局域化步骤的 DMRG 示例见 {ref}`sec:modelchemistries.dmrg`，实用程序 `orca_loc` 的说明见 {numref}`sec:utilities.loc`。这里的“分别局域化”是指对拟纳入活性空间的轨道，将其中的内部轨道和虚轨道分开进行局域化。

(sec:modelchemistries.casscf.basic.externalci)=
```{index} FCIDump, CASSCF; FCIDump 导出
```
### 外部 CI 求解器接口（FCIDUMP）

CASSCF 模块还可生成哈密顿量参数，供求解 CI 久期方程的外部程序使用。在这种**试运行**模式下，只计算以下各量：
- 芯能量；
- 活性分子轨道基下的非活性 Fock 矩阵；
- 活性分子轨道基下的双电子积分。

程序将这些积分按 FCIDUMP 格式{cite}`Knowles1989`存入文本文件 `BaseName.fcidump`，同时写入下列信息：
- 活性电子数（`NEl`）；
- 活性轨道数（`NOrb`）；
- 自旋（2 S）；
- 各活性轨道所属的不可约表示（_irrep_）。

在 `%casscf ... end` 输入块内使用 `DryRun` 关键词即可启用**试运行模式**：
```orca
! SVP

%casscf  
  # define active space
  NEl    6
  NOrb   6
  
  # define singlet ground state
  Mult 1

  # only dry run / FCIDUMP 
  DryRun true
end
```

:::{warning}
在试运行模式下，输出的 CASSCF 能量等于**芯能量**，不可将其作为 CASSCF 能量结果使用。
:::


常规 CASSCF 能量计算也可导出哈密顿量参数，只需在 `%output ... end` 输入块中启用 `DumpActInts`：
```orca
%output
 DumpActInts true
 TCutActInts -1.0
end
```
两种运行方式（常规 CASSCF 和试运行）均可用 `TCutActInts` 设定阈值，舍弃小于该阈值的哈密顿量矩阵元。默认将所有积分写入 FCIDUMP 格式的文件。

(sec:modelchemistries.casscf.basic.modelspace)=
### 模型空间：CAS、RAS 和 ORMAS

MCSCF 同时优化 CI 系数和轨道系数。完全活性空间（CAS）是一种特定的模型空间，其中的 CI 展开包含 $N$ 个活性电子分布在 $M$ 个活性轨道中所能形成的全部 CSF，即 CAS($N$,$M$)。这是 `%casscf` 模块的默认模型空间。不过，该模块也允许通过轨道组态（CFG）指定任意 CSF。CFG 描述相应 CSF 的轨道占据情况。

:::{warning}
轨道优化时略去了活性轨道之间的旋转，而这些旋转的影响可能不可忽略。因此，能量对轨道正则化方式的选择敏感（见 `ActOrbs`、`ActConstraints`）。
:::

(sec:modelchemistries.casscf.basic.modelspace.arbitrary)=
#### 任意参考组态
在 `refs` 子块中，可以任意选取 CFG 来构建 CI 空间，每个选定 CFG 所对应的全部 CSF 都将纳入计算。例如，这一功能可用于 [X 射线光谱计算](sec:modelchemistries.casscf.XES)。

以 {numref}`sec:modelchemistries.casscf.orbitals` 一节的苯分子为例，下面将 CI 空间限制为一个 RHF 行列式：

```orca
! SV(P)
! MORead
%moinp "Test-CASSCF-Benzene-2.mrci.nat"

%casscf  
  # define arbitrary CI space using the CFG input mask
  refs
    {2 2 2 0 0 0} # CFG with the lowest orbitals being doubly occupied. 
                  # Arbitrary CFGs can be added in this block.
                  # The number of electrons and orbitals 
                  # must match the active space defined below.
    
  end

  # define active space
  NEl    6
  NOrb   6
  
  # define singlet ground state
  Mult 1
  NRoots 1
end
```

(sec:modelchemistries.casscf.basic.modelspace.ras)=
#### 受限活性空间（RAS）
在 RAS 模型中，活性空间进一步划分为 RAS1、RAS2 和 RAS3。输入形式 `RAS(NEl: R1 H/R2/ R3 P)` 包含 6 个参数：'Nel' 表示该体系的总电子数；'R1/R2/R3' 分别指定 RAS1、RAS2、RAS3 的轨道数；'H' 限制 RAS1 组态中的空穴数，'P' 限制 RAS3 中的粒子数。程序构造满足这些限制的所有 CFG。RAS 尤其适合定义[芯激发态](sec:casscf.CoreExitedStates.detailed)。

```orca
%casscf
 # define the active space (mandatory)
 NEl 11
 NOrb 8
 # define the actual RAS partitioning
 refs
   RAS(11:3 1/5/0 0) # (NEl: NRAS1 MaxHoles / NRAS2 / NRAS3 MaxParticles)
 end
 ...
end
```

(sec:modelchemistries.casscf.basic.modelspace.ormas)=
#### 占据受限多活性空间（ORMAS）
ORMAS 模型允许更一般的划分，最多可包含 25 个活性子空间。每个子空间由轨道数 'm' 和允许的电子数范围（'min' 至 'max'）定义。输入格式为 `ORMAS(NEl: m1 min1 max1, m2 min2 max2,...)`，共有 'NEl' 个电子分配在所有子空间中。第一个子空间（m1, min1, max1）含有 'm1' 个轨道，允许的电子数为 'min1' 至 'max1'；接下来的一组参数（m2,min2,max2）定义第二个子空间，依此类推。注意，ORMAS 输入中的参数会覆盖常规 CASSCF 参数 `NEl` 和 `NOrb`。

```orca
%casscf
 # define the active space (redundant)
 NEl 10
 NOrb 15
 # define the ORMAS partitioning (overwriting NEl/NOrb)
 refs
  ORMAS(10: 3 4 6 / 2 0 4/ 10 0 2) # 10 electron distributed to:
                                 # first space  = 3 orbitals with 4-6 electrons 
                                 # second space = 2 orbitals with 0-4 electrons
                                 # third space  = 10 orbitals with 0-2 electrons
 end
 ...
end
```

(sec:modelchemistries.casscf.basic.modelspace.rasci)=
#### RASCI 与 ORMAS 模块

ORCA 提供了一个可灵活构建一般 CI 展开的模块。它的定位有别于逐项选择、非收缩的 MRCI 程序、内收缩的 AUTOCI 程序及逐次细化展开的 ICE 程序。这个模块旨在为有经验的用户提供一种简单而灵活的工具，以便在中等规模的轨道空间中尝试各种一般形式的 CI 展开。它无法直接处理大分子或含数百乃至数千个轨道的体系；要将其用于较大分子，须将计算限制在有限的轨道窗口中。

如下文所述，该模块既可接受单个组态或 CSF 作为参考，也可使用 RAS 或 ORMAS 参考空间。在这些灵活定义的参考空间之上，还可生成不同激发阶数的组态。模块与用于计算磁性质的 QDPT 驱动程序以及用于计算光谱的 OPA 驱动程序相连。

```orca
! RHF cc-PVDZ VeryTightSCF PModel

# AVAS guess for sigma/sigma* active space
%scf
 avas
  system
   Shell  2, 2
   L      1, 1
   M_L    0, 0
   Center 0, 1
  end
 end
end

# casscf single bond correlation
%casscf NEl    2
        NOrb   2
        Irrep  0
        Mult   1
        NRoots 1
        CIStep 0
        TrafoStep exact
        end

%rasci refs RAS (14: 6 2 / 2 / 18 2)
    # this is MRCISD
    # MRCISDT would be RAS(14: 6 3 / 2 / 18 3)
    # no of corr. el.: RAS1 NOrb nholes/ RAS2 NEl/RAS3 NOrb NEl)
    #ORMAS(14: 6 10 12/ 2 0 2/ 18 0 2)
    #would be identical. ORMAS can be used with up to 25
    # subspaces all given as NOrb NElmin NElmax
    # Individual CFGS { 2 2 2 2 2 2 1 1 0 } would be possible
      end

  # irrep lists can be used as in CASSCF
  # irrep   0
   Mult   1,3    # multiplicity lists as in CASSCF
   NRoots 5,5    # number of root lists as in CASSCF
   CIStep CFGCI   # CSF based CI (default)
          ACCCI   # accelerated CI as in CASSCF
          CSFCI   # CI in CSFs as in CASSCF
          TreeCSF # CI in CSFs as in ICE
	  
   ExcLevel 0              # excitation level on top of refs
   RejectInvalidRefs false # reject references of invalid spin and
                           # space symmetry before excitations
                           # as in MRCI
   DoUV true               # optical spectra (UV,CD,MCD)
   rel DoSOC true end      # Magnetic properties
  end

* xyz 0 1
F 0 0 0
F 0 0 1.457513043738
*
```

**相关文献**

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

ivanicJCP2003
```

(sec:modelchemistries.casscf.example)=
## 简单示例：Be 原子的基态

Be 原子是多参考体系的典型例子。下面进行两次计算：一次是标准闭壳层计算（1s$^{2}$2s$^{2}$）；另一次是 CASSCF(2,4) 计算，另外纳入（1s$^{2}$2s$^{1}$2p$^{1}$）和（1s$^{2}$2s$^{0}$2p$^{2}$）组态。

```orcainput
! TZVPP TightSCF

* xyz 0 1
Be 0 0 0
*
```

标准闭壳层计算给出的能量为 `-14.56213241 Eh`。下面进行 CASSCF 计算：

```orcainput
! TZVPP TightSCF

%casscf 
        # defining CAS(2,4)
        NEl  2 
        NOrb 4

        # ground state singlet:
        Mult 1   # define the multiplicity.
        NRoots 1 # define the number of roots for the Mult=1
end

* xyz 0 1
Be 0 0 0
*
```

所得能量为 `-14.605381525 Eh`。可见，纳入 2p 壳层使能量降低了 43 mEh，幅度相当可观。CASSCF 程序还会输出波函数的组成：

```orca
---------------------------------------------
CAS-SCF STATES FOR BLOCK  1 MULT= 1 NROOTS= 1
---------------------------------------------

ROOT   0:  E=     -14.6053815294 Eh
      0.90060 [     0]: 2000
      0.03313 [     4]: 0200
      0.03313 [     9]: 0002
      0.03313 [     7]: 0020
```

这段输出应作如下解读：在最低能态中，占据模式为 2000 的组态占 90%。在这个组态中，第一个活性轨道为双占据，其余三个为空轨道。查看分子轨道系数矢量的组成即可辨认这些轨道（ORCA 使用自然轨道将活性空间正则化）。

```orca
                      0         1         2         3         4         5
                  -4.70502  -0.27270   0.11579   0.11579   0.11579   0.16796
                   2.00000   1.80121   0.06626   0.06626   0.06626   0.00000
                  --------  --------  --------  --------  --------  --------
 0 Be s             100.0     100.0       0.0       0.0       0.0     100.0
 0 Be pz              0.0       0.0      13.6       6.1      80.4       0.0
 0 Be px              0.0       0.0       1.5      93.8       4.6       0.0
 0 Be py              0.0       0.0      84.9       0.1      15.0       0.0
```

第一个活性轨道的占据数为 1.80121，是 Be 的 2s 轨道。另外三个轨道具有 2p 特征，占据数均为 0.06626。由于占据数简并，这三个自然轨道可以是三个 2p 轨道的任意正交组合。由此可见，波函数中的其余三个组态（各占 3.31%）分别对应于其中一个 2p 轨道双占据的情况。

我们怎么知道这样就能把 2s 和 2p 轨道放进活性空间？其实事先并不知道！在这个例子里，只是*恰好*由初始猜测得到了合适的轨道顺序，使 2s 和 2p 轨道都进入了活性空间。**一般情况下，用户须自行确保轨道排序正确，使所需轨道按预期顺序进入活性空间。** 许多情况下，这需要重新排列初始轨道并**仔细检查**。

```{attention}
如果活性空间包含几乎为空或接近双占据的轨道，计算很可能遇到收敛困难。SuperCI(PT) {cite}`kollmarSXPT2019` 和 Newton-Raphson 方法较少受到这类问题的影响。
```

(sec:modelchemistries.casscf.orbitals)=
## 初始猜测：自然轨道示例
```{index} CASSCF; 自然轨道初猜
```

初始猜测和活性轨道的选择对任何 CASSCF 计算都至关重要。默认的 `!PModel` 猜测往往无法给出良好的初始轨道或正确的活性空间。哪些轨道应当作为活性轨道，取决于研究体系，也需要用户作出判断。最佳选择会随分子和计算方案而异。例如，对镧系或锕系体系，片段猜测尤其有效，通常能使计算迅速收敛。[CASSCF 教程](https://orcaforum.kofo.mpg.de/filebase/index.php?file/55-casscf-tutorial/)给出了包括片段猜测在内的多个典型示例。如果预先知道活性空间应具有何种性质，[原子价活性空间选择（AVAS）](sec:modelchemistries.casscf.avas)是另一种便于使用的初始猜测方案。

**无论初始轨道来自何处，都建议先检查轨道，再开始轨道优化。**

```{tip}
在很多情况下，一次简单的电子相关计算所给出的自然轨道就能为选择 CASSCF 活性轨道提供线索。
```

下面以苯分子的计算说明这一原则。我们希望把全部六个 $\pi$ 轨道纳入活性空间。先进行 RHF 计算：

```orcainput
! RHF SV(P) 

%output
        Print[P_ReducedOrbPopMO_L]      1
end

* int 0 1
C 0 0 0 0.000000 0.000 0.000
C 1 0 0 1.389437 0.000 0.000
C 2 1 0 1.389437 120.000 0.000
C 3 2 1 1.389437 120.000 0.000
C 4 3 2 1.389437 120.000 0.000
C 5 4 3 1.389437 120.000 0.000
H 1 2 3 1.082921 120.000 180.000
H 2 1 3 1.082921 120.000 180.000
H 3 2 1 1.082921 120.000 180.000
H 4 3 2 1.082921 120.000 180.000
H 5 4 3 1.082921 120.000 180.000
H 6 5 4 1.082921 120.000 180.000
*
```

接下来检查 HOMO–LUMO 能隙附近的轨道：

```orca
                      12        13        14        15        16        17
                  -0.63810  -0.62613  -0.59153  -0.59153  -0.50570  -0.49833
                   2.00000   2.00000   2.00000   2.00000   2.00000   2.00000
                  --------  --------  --------  --------  --------  --------
 0 C  s               2.9       0.0       0.3       0.1       0.0       0.0
 0 C  pz              0.0       0.0       0.0       0.0      16.5       0.0
 0 C  px              1.4      12.4       5.9       0.3       0.0      11.2
 0 C  py              4.2       4.1      10.1       5.9       0.0       0.1
 0 C  dyz             0.0       0.0       0.0       0.0       0.1       0.0
 0 C  dx2y2           0.1       0.1       0.2       0.2       0.0       0.5
 0 C  dxy             0.4       0.0       0.0       0.2       0.0       0.0
 1 C  s               2.9       0.0       0.3       0.1       0.0       0.0
 1 C  pz              0.0       0.0       0.0       0.0      16.5       0.0
 1 C  px              1.4      12.4       5.9       0.3       0.0      11.2
 1 C  py              4.2       4.1      10.1       5.9       0.0       0.1
 1 C  dyz             0.0       0.0       0.0       0.0       0.1       0.0
 1 C  dx2y2           0.1       0.1       0.2       0.2       0.0       0.5
 1 C  dxy             0.4       0.0       0.0       0.2       0.0       0.0
 2 C  s               2.9       0.0       0.0       0.4       0.0       0.1
 2 C  pz              0.0       0.0       0.0       0.0      16.5       0.0
 2 C  px              5.7       0.0       0.0      20.9       0.0      10.1
 2 C  py              0.0      16.5       1.3       0.0       0.0       0.0
 2 C  dxz             0.0       0.0       0.0       0.0       0.1       0.0
 2 C  dx2y2           0.6       0.0       0.0       0.2       0.0       1.2
 2 C  dxy             0.0       0.1       0.5       0.0       0.0       0.0
 3 C  s               2.9       0.0       0.3       0.1       0.0       0.0
 3 C  pz              0.0       0.0       0.0       0.0      16.5       0.0
 3 C  px              1.4      12.4       5.9       0.3       0.0      11.2
 3 C  py              4.2       4.1      10.1       5.9       0.0       0.1
 3 C  dyz             0.0       0.0       0.0       0.0       0.1       0.0
 3 C  dx2y2           0.1       0.1       0.2       0.2       0.0       0.5
 3 C  dxy             0.4       0.0       0.0       0.2       0.0       0.0
 4 C  s               2.9       0.0       0.3       0.1       0.0       0.0
 4 C  pz              0.0       0.0       0.0       0.0      16.5       0.0
 4 C  px              1.4      12.4       5.9       0.3       0.0      11.2
 4 C  py              4.2       4.1      10.1       5.9       0.0       0.1
 4 C  dyz             0.0       0.0       0.0       0.0       0.1       0.0
 4 C  dx2y2           0.1       0.1       0.2       0.2       0.0       0.5
 4 C  dxy             0.4       0.0       0.0       0.2       0.0       0.0
 5 C  s               2.9       0.0       0.0       0.4       0.0       0.1
 5 C  pz              0.0       0.0       0.0       0.0      16.5       0.0
 5 C  px              5.7       0.0       0.0      20.9       0.0      10.1
 5 C  py              0.0      16.5       1.3       0.0       0.0       0.0
 5 C  dxz             0.0       0.0       0.0       0.0       0.1       0.0
 5 C  dx2y2           0.6       0.0       0.0       0.2       0.0       1.2
 5 C  dxy             0.0       0.1       0.5       0.0       0.0       0.0
 6 H  s               7.5       0.0       7.5       2.5       0.0       2.5
 7 H  s               7.5       0.0       7.5       2.5       0.0       2.5
 8 H  s               7.5       0.0       0.0      10.0       0.0       9.9
 9 H  s               7.5       0.0       7.5       2.5       0.0       2.5
10 H  s               7.5       0.0       7.5       2.5       0.0       2.5
11 H  s               7.5       0.0       0.0      10.0       0.0       9.9

                     18        19        20        21        22        23
                  -0.49833  -0.33937  -0.33937   0.13472   0.13472   0.18198
                   2.00000   2.00000   2.00000   0.00000   0.00000   0.00000
                  --------  --------  --------  --------  --------  --------
 0 C  s               0.1       0.0       0.0       0.0       0.0       2.2
 0 C  pz              0.0       8.1      24.4       7.8      23.4       0.0
 0 C  px              0.1       0.0       0.0       0.0       0.0       0.6
 0 C  py             10.4       0.0       0.0       0.0       0.0       1.7
 0 C  dxz             0.0       0.4       0.2       0.7       0.7       0.0
 0 C  dyz             0.0       0.2       0.0       0.7       0.0       0.0
 0 C  dx2y2           0.0       0.0       0.0       0.0       0.0       0.2
 0 C  dxy             1.0       0.0       0.0       0.0       0.0       0.5
 1 C  s               0.1       0.0       0.0       0.0       0.0       2.2
 1 C  pz              0.0       8.1      24.4       7.8      23.4       0.0
 1 C  px              0.1       0.0       0.0       0.0       0.0       0.6
 1 C  py             10.4       0.0       0.0       0.0       0.0       1.7
 1 C  dxz             0.0       0.4       0.2       0.7       0.7       0.0
 1 C  dyz             0.0       0.2       0.0       0.7       0.0       0.0
 1 C  dx2y2           0.0       0.0       0.0       0.0       0.0       0.2
 1 C  dxy             1.0       0.0       0.0       0.0       0.0       0.5
 2 C  s               0.0       0.0       0.0       0.0       0.0       2.2
 2 C  pz              0.0      32.5       0.0      31.2       0.0       0.0
 2 C  px              0.0       0.0       0.0       0.0       0.0       2.2
 2 C  py             11.6       0.0       0.0       0.0       0.0       0.0
 2 C  dxz             0.0       0.1       0.0       0.3       0.0       0.0
 2 C  dyz             0.0       0.0       0.8       0.0       1.8       0.0
 2 C  dx2y2           0.0       0.0       0.0       0.0       0.0       0.7
 2 C  dxy             0.4       0.0       0.0       0.0       0.0       0.0
 3 C  s               0.1       0.0       0.0       0.0       0.0       2.2
 3 C  pz              0.0       8.1      24.4       7.8      23.4       0.0
 3 C  px              0.1       0.0       0.0       0.0       0.0       0.6
 3 C  py             10.4       0.0       0.0       0.0       0.0       1.7
 3 C  dxz             0.0       0.4       0.2       0.7       0.7       0.0
 3 C  dyz             0.0       0.2       0.0       0.7       0.0       0.0
 3 C  dx2y2           0.0       0.0       0.0       0.0       0.0       0.2
 3 C  dxy             1.0       0.0       0.0       0.0       0.0       0.5
 4 C  s               0.1       0.0       0.0       0.0       0.0       2.2
 4 C  pz              0.0       8.1      24.4       7.8      23.4       0.0
 4 C  px              0.1       0.0       0.0       0.0       0.0       0.6
 4 C  py             10.4       0.0       0.0       0.0       0.0       1.7
 4 C  dxz             0.0       0.4       0.2       0.7       0.7       0.0
 4 C  dyz             0.0       0.2       0.0       0.7       0.0       0.0
 4 C  dx2y2           0.0       0.0       0.0       0.0       0.0       0.2
 4 C  dxy             1.0       0.0       0.0       0.0       0.0       0.5
 5 C  s               0.0       0.0       0.0       0.0       0.0       2.2
 5 C  pz              0.0      32.5       0.0      31.2       0.0       0.0
 5 C  px              0.0       0.0       0.0       0.0       0.0       2.2
 5 C  py             11.6       0.0       0.0       0.0       0.0       0.0
 5 C  dxz             0.0       0.1       0.0       0.3       0.0       0.0
 5 C  dyz             0.0       0.0       0.8       0.0       1.8       0.0
 5 C  dx2y2           0.0       0.0       0.0       0.0       0.0       0.7
 5 C  dxy             0.4       0.0       0.0       0.0       0.0       0.0
 6 H  s               7.4       0.0       0.0       0.0       0.0      11.5
 7 H  s               7.4       0.0       0.0       0.0       0.0      11.5
 8 H  s               0.0       0.0       0.0       0.0       0.0      11.5
 9 H  s               7.4       0.0       0.0       0.0       0.0      11.5
10 H  s               7.4       0.0       0.0       0.0       0.0      11.5
11 H  s               0.0       0.0       0.0       0.0       0.0      11.5
```

由于分子位于 x-y 平面，所需轨道应具有 'pz' 特征。可以看到，占据的 $\pi$ 轨道编号为 16、19 和 20，未占据的对应轨道从 21、22 开始。不过，第六个轨道是能量较高的 $\pi^{\ast}$ 轨道，并不容易辨认。从电子相关计算得到的自然轨道则容易辨认得多。下面运行一个简单的选择性 RI-MP2 计算，并检查所得自然轨道。

```orca
! RHF SV(P) RI-MP2 def2-SVP/C 
! MORead
%moinp "Test-CASSCF-Benzene-1.gbw"

%mp2
 # TNat is an alias: 
 #  - selected MP2 wave function (1e-5) 
 #  - compute natural orbitals with the unrelaxed density.
 # alternative: NatOrbs true with Density unrelaxed.
 # ==> produces a gbw file with the suffix ".mp2nat"
 TNat 1e-5
end

# ...etc, input of coordinates
```

程序输出如下占据数：

```orca
N[ 16] =   1.95798013 
N[ 17] =   1.95798013 
N[ 18] =   1.95330649 
N[ 19] =   1.91852498 
N[ 20] =   1.91852498 
N[ 21] =   0.06544306 
N[ 22] =   0.06544306 
N[ 23] =   0.02820679 
N[ 24] =   0.02405988 
```

从占据数可见，有几个自然分子轨道的占据数略低于双占据。最值得关注的是紧邻 HOMO–LUMO 能隙的轨道，它们通常就是 $\pi$ 和 $\pi^*$ 轨道。在 CASSCF(6,6) 计算中，编号 18 至 23 的轨道将被选为活性轨道。

:::{tip}
第一个活性轨道的编号始终为“（总电子数 − 活性电子数）/2”。
:::

在进行完整的 CASSCF 优化之前，先看这些轨道究竟是什么：

```orca
! SV(P)
! moread noiter
%moinp "Test-CASSCF-Benzene-2.mp2nat"

# Enable reduced orbital population per MO
%Output
Print[P_ReducedOrbPopMO_L] 1
End
...
```

得到如下输出：

```orca
                     *******************************                                
                     * LOEWDIN POPULATION ANALYSIS *                                
                     *******************************                                
                                                                                    
      **** WARNING: LOEWDIN FINDS   41.4430078 ELECTRONS INSTEAD OF 42 ****         
                     **** SKIPPING LOEWDIN ANALYSIS ****                            
------------------------------------------                                          
LOEWDIN REDUCED ORBITAL POPULATIONS PER MO                                          
-------------------------------------------                                         
THRESHOLD FOR PRINTING IS 0.1%%                                                     
...
                     18        19        20        21        22        23   
                  -0.49831  -0.33935  -0.33935   0.13474   0.13474   0.18198
                   1.95331   1.91853   1.91853   0.06544   0.06544   0.02821
                  --------  --------  --------  --------  --------  --------
 0 C  pz             16.5       8.1      24.4       7.6      22.9      16.2 
 0 C  dxz             0.0       0.4       0.2       1.4       0.7       0.1 
 0 C  dyz             0.1       0.2       0.0       0.7       0.0       0.3 
 1 C  pz             16.5       8.1      24.4       7.6      22.9      16.2 
 1 C  dxz             0.0       0.4       0.2       1.4       0.7       0.1 
 1 C  dyz             0.1       0.2       0.0       0.7       0.0       0.3 
 2 C  pz             16.5      32.5       0.0      30.5       0.0      16.2 
 2 C  dxz             0.1       0.1       0.0       0.1       0.0       0.4 
 2 C  dyz             0.0       0.0       0.8       0.0       2.8       0.0 
 3 C  pz             16.5       8.1      24.4       7.6      22.9      16.2 
 3 C  dxz             0.0       0.4       0.2       1.4       0.7       0.1 
 3 C  dyz             0.1       0.2       0.0       0.7       0.0       0.3 
 4 C  pz             16.5       8.1      24.4       7.6      22.9      16.2 
 4 C  dxz             0.0       0.4       0.2       1.4       0.7       0.1 
 4 C  dyz             0.1       0.2       0.0       0.7       0.0       0.3 
 5 C  pz             16.5      32.5       0.0      30.5       0.0      16.2 
 5 C  dxz             0.1       0.1       0.0       0.1       0.0       0.4 
 5 C  dyz             0.0       0.0       0.8       0.0       2.8       0.0 

```

可见，这六个轨道正是我们希望纳入活性空间的 $\pi$/$\pi^{\ast}$ 轨道（还可以绘图进一步检查）。如果所需轨道不在活性空间对应的位置（18 至 23），可用 `Rotate` 关键词交换轨道，详见[轨道调整的说明](sec:essentials.initialguess.changes)。

既已确认所需轨道的顺序正确，现在可以用 CASSCF 优化轨道：

```orca
! SV(P)
! MORead
%moinp "Test-CASSCF-Benzene-2.mrci.nat"

%casscf  
  # define CAS(6,6)
  NEl    6
  NOrb   6
  
  # ground state singlet
  Mult   1
  NRoots 1
  
  SwitchStep NR # for illustration purpose
end
```

为演示 CASSCF 程序的 `SwitchStep` 功能，本例在达到一定收敛程度后切换到 Newton-Raphson 方法（NR），通过 `SwitchStep NR` 设置。一般情况下，建议使用默认的收敛设置！CASSCF 程序的输出如下：

```orca
------------------
CAS-SCF ITERATIONS
------------------


MACRO-ITERATION   1: 
--- Inactive Energy E0 = -224.09725414 Eh
CI-ITERATION   0: 
-230.588253032   0.000000000000 (    0.00)
CI-PROBLEM SOLVED
DENSITIES MADE

<<<<<<<<<<<<<<<<<<INITIAL CI STATE CHECK>>>>>>>>>>>>>>>>>>

BLOCK  1 MULT= 1 NROOTS= 1 
ROOT   0:  E=    -230.5882530315 Eh
0.89482 [     0]: 222000
0.02897 [    14]: 211110
0.01982 [    29]: 202020
0.01977 [     4]: 220200
0.01177 [    65]: 112011
0.01169 [    50]: 121101

<<<<<<<<<<<<<<<<<<INITIAL CI STATE CHECK>>>>>>>>>>>>>>>>>>

E(CAS)=  -230.588253032 Eh DE=    0.000000e+00
--- Energy gap subspaces: Ext-Act = 0.195   Act-Int = 0.127
--- current l-shift: Up(Ext-Act) = 1.40   Dn(Act-Int) = 1.47
N(occ)=  1.96393 1.90933 1.90956 0.09190 0.09208 0.03319
||g|| =     1.046979e-01 Max(G)=   -4.638985e-02 Rot=53,19
--- Orbital Update [SuperCI(PT)]
--- Canonicalize Internal Space
--- Canonicalize External Space
--- SX_PT (Skipped TA=0 IT=0):||X||= 0.063973050 Max(X)(83,23) = -0.035491133 
--- SFit(Active Orbitals)

MACRO-ITERATION   2: 
--- Inactive Energy E0 = -224.09299157 Eh
CI-ITERATION   0: 
-230.590141151   0.000000000000 (    0.00)
CI-PROBLEM SOLVED
DENSITIES MADE
E(CAS)=  -230.590141151 Eh DE=   -1.888119e-03
--- Energy gap subspaces: Ext-Act = 0.202   Act-Int = 0.126
--- current l-shift: Up(Ext-Act) = 0.90   Dn(Act-Int) = 0.97
N(occ)=  1.96182 1.90357 1.90364 0.09771 0.09777 0.03549
||g|| =     2.971340e-02 Max(G)=   -8.643429e-03 Rot=52,20
--- Orbital Update [SuperCI(PT)]
--- Canonicalize Internal Space
--- Canonicalize External Space
--- SX_PT (Skipped TA=0 IT=0):||X||= 0.009811159 Max(X)(67,21) = -0.003665750 
--- SFit(Active Orbitals)

MACRO-ITERATION   3: 
===>>> Convergence to 3.0e-02 achieved - switching to Step=NR
--- Inactive Energy E0 = -224.07872151 Eh
CI-ITERATION   0: 
-230.590260496   0.000000000000 (    0.00)
CI-PROBLEM SOLVED
DENSITIES MADE
E(CAS)=  -230.590260496 Eh DE=   -1.193453e-04
--- Energy gap subspaces: Ext-Act = 0.203   Act-Int = 0.125
--- current l-shift: Up(Ext-Act) = 0.73   Dn(Act-Int) = 0.81
N(occ)=  1.96145 1.90275 1.90278 0.09856 0.09857 0.03589
||g|| =     8.761362e-03 Max(G)=    4.388664e-03 Rot=43,19
--- Orbital Update [        NR]
AUGHESS-ITER   0: E=    -0.000016434 <r|r>= 2.70127912e-05
AUGHESS-ITER   1: E=    -0.000021148 <r|r>= 2.91399830e-06
AUGHESS-ITER   2: E=    -0.000021780 <r|r>= 4.01336069e-07 => CONVERGED
DE(predicted)=   -0.000010890 First Element= 0.999987718
<X(rot)|X(rot)>=      0.000024564
--- SFit(Active Orbitals)

MACRO-ITERATION   4: 
--- Inactive Energy E0 = -224.07787812 Eh
CI-ITERATION   0: 
-230.590271490   0.000000000000 (    0.00)
CI-PROBLEM SOLVED
DENSITIES MADE
E(CAS)=  -230.590271490 Eh DE=   -1.099363e-05
--- Energy gap subspaces: Ext-Act = 0.202   Act-Int = 0.125
--- current l-shift: Up(Ext-Act) = 0.40   Dn(Act-Int) = 0.47
N(occ)=  1.96135 1.90267 1.90267 0.09866 0.09866 0.03599
||g|| =     6.216730e-04 Max(G)=    1.417079e-04 Rot=66,13
---- THE CAS-SCF GRADIENT HAS CONVERGED ----
--- FINALIZING ORBITALS ---
---- DOING ONE FINAL ITERATION FOR PRINTING ----
--- Forming Natural Orbitals
--- Canonicalize Internal Space
--- Canonicalize External Space

MACRO-ITERATION   5: 
--- Inactive Energy E0 = -224.07787811 Eh
--- All densities will be recomputed
CI-ITERATION   0: 
-230.590271485   0.000000000000 (    0.00)
CI-PROBLEM SOLVED
DENSITIES MADE
E(CAS)=  -230.590271485 Eh DE=    5.179942e-09
--- Energy gap subspaces: Ext-Act = -0.242   Act-Int = -0.002
--- current l-shift: Up(Ext-Act) = 0.84   Dn(Act-Int) = 0.60
N(occ)=  1.96135 1.90267 1.90267 0.09866 0.09866 0.03599
||g|| =     6.216710e-04 Max(G)=    1.544017e-04 Rot=29,12
--------------
CASSCF RESULTS
--------------

Final CASSCF energy       : -230.590271485 Eh   -6274.6803 eV
```

首先可以看到，程序交替执行 CI 矢量优化和轨道优化，即所谓的展开式两步法。经过 3 轮迭代后，程序切换到 Newton-Raphson 求解器，随即迅速收敛。由于会产生很大的积分文件和 Hessian 矩阵文件，用 Newton-Raphson 求解器优化轨道仅适合较小的分子。多数情况下应优先使用默认收敛算法 SuperCI(PT)。{cite}`kollmarSXPT2019` 若收敛困难，可考虑使用 [TRAH 优化器](sec:modelchemistries.casscf.basic.trah)。

(sec:modelchemistries.casscf.avas)=
## 初始猜测：原子价活性空间（AVAS）
```{index} CASSCF; AVAS 初猜
```

原子价活性空间（AVAS）方法可针对用户指定的活性空间生成优良的初始轨道。{cite}`Sayfutyarova2017,Sayfutyarova2019` 基本思路是由用户在极小基组中选出一组原子轨道（AO），使其足以定性表征最终的 CASSCF 活性轨道。典型例子包括：

-   分子中 $\pi$ 体系发色团的 p$_{\text{z} }$ 轨道。

-   分子中过渡金属（TM）原子的五个价层 d 轨道（双壳层时为 10 个）。

-   分子中镧系或锕系原子的七个价层 f 轨道（双壳层时为 14 个）。

随后，AVAS 利用奇异值分解旋转初始分子轨道（MO），使其与目标 AO 的重叠最大。旋转后，奇异值足够大（默认 \> 0.4）的 MO 被选为活性轨道。这样，只需指定目标 AO，AVAS 就能自动确定活性空间，包括活性轨道数和活性电子数。

:::{warning}
AVAS 会覆盖 `%casscf` 块中的活性轨道数和活性电子数！
:::


第一个示例是在极小活性空间内计算 $\text{CuCl}_4^-$：

```orcainput
! cc-pVTZ TightSCF def2/JK PModel NoIter
! AVAS(Valence-D)

%maxcore 3000

%paras 
 cucl = 2.291
end

* int -1 1
Cu   0  0  0   0.0     0.0      0.0
Cl   1  0  0   {cucl}  0.0      0.0
Cl   1  2  0   {cucl}  90.0     0.0
Cl   1  3  2   {cucl}  90.0   180.0
Cl   1  4  3   {cucl}  90.0   180.0
*
```

关键词 `! AVAS(Valence-D) ` 会查找分子中的所有过渡金属原子，为每个金属原子加入一个极小 d 型基函数，并计入该函数的全部五个 $M_L$ 分量。AVAS 输出占据轨道空间和虚轨道空间的奇异值或本征值，顺利识别出所需的极小活性空间 CAS(9,5)。

```orca
-------------------------------------------------
INITIAL GUESS: Atomic Valence Active space (AVAS)
-------------------------------------------------

AVAS threshold         : 0.400000
AVAS minimal basis set : MINAO
AVAS list              : Shell | 3 2  0> at atom 0 (system 0)
 \\\\\: Shell | 3 2  1> at atom 0 (system 0)
 \\\\\: Shell | 3 2 -1> at atom 0 (system 0)
 \\\\\: Shell | 3 2  2> at atom 0 (system 0)
 \\\\\: Shell | 3 2 -2> at atom 0 (system 0)

AVAS P matrix eig. val (  Occupied) : 0.966698
AVAS P matrix eig. val (  Occupied) : 0.974913
AVAS P matrix eig. val (  Occupied) : 0.977443
AVAS P matrix eig. val (  Occupied) : 0.977443
AVAS P matrix eig. val (  Occupied) : 0.985233
AVAS P matrix eig. val (   Virtual) : (0.032829)
AVAS P matrix eig. val (   Virtual) : (0.024687)
AVAS P matrix eig. val (   Virtual) : (0.022047)
AVAS P matrix eig. val (   Virtual) : (0.022047)
AVAS P matrix eig. val (   Virtual) : (0.014546)

AVAS electrons         : 9
AVAS orbitals          : 5
```

经 AVAS 处理后，五个初始活性轨道的形状确实具有预期的 Cu d 轨道特征。


:::{subfigure} AABBCC|.DDEE.
:subcaptions: below
:class-grid: outline

![σᵒ₁ = 0.977](../../images/avas-val-d-cucl4-2--004.*)
![σᵒ₃ = 0.975](../../images/avas-val-d-cucl4-2--000.*)
![σᵒ₀ = 0.985](../../images/avas-val-d-cucl4-2--001.*)

![σᵒ₄ = 0.967](../../images/avas-val-d-cucl4-2--002.*)
![σᵒ₂ = 0.977](../../images/avas-val-d-cucl4-2--003.*)

AVAS 为 CuCl$_{4}^{-}$ 生成的极小活性空间初始轨道。
:::

同样的计算也可以通过 `%scf avas ... end end ` 块启动。

```orca
%scf
 avas
  system
   Shell   3,  3,  3,  3,  3
   L       2,  2,  2,  2,  2
   M_L     0,  1, -1,  2, -2
   Center  0,  0, 0,  0, 0
  end
 end
end
```

在该块中还可指定不同原子上的目标基函数（`Center`），或仅选取某一壳层中的部分函数（$m_\text{l}$）。如果未选取该壳层的所有函数（p、d、f 壳层分别有 3、5、7 个），应手动调整分子取向，以获得所需的基函数重叠。

同样可以用 AVAS 方便地对过渡金属配合物进行双 d 壳层计算（`! AVAS(Double-D)`）。对于分子中的每个 3d 过渡金属中心，程序会考虑其全部 3d 和 4d 目标函数。对 4d 和 5d 过渡金属配合物也可按同样方式建立双壳层活性空间。

镧系和锕系元素也有类似的关键词。`! AVAS( Valence-F )` 尝试建立一个活性空间，其中分子内每个镧系或锕系原子各贡献 7 个 f 函数。使用 `! AVAS( Double-F )` 还可进行双 f 壳层计算。

为了在 $\pi$ 活性空间计算中避免上述取向问题，程序先考虑全部三个 2p 目标 AO，再按最大主惯性矩对应的惯性主轴的三个分量分别加权。{cite}`Sayfutyarova2019` 这里计算惯性矩时忽略质量，只考虑所选目标 p 型 AO 的中心位置。

下面以色氨酸的 CAS(10,9) $\pi$ 活性空间计算为例。AVAS 输入如下：

```orcainput
! cc-pVTZ PModel NoIter

%scf
 avas
  Tol 0.4
  system
   Center 0, 1, 2, 3, 4, 5, 10, 11, 12
   Type  pz, pz, pz, pz, pz, pz, pz, pz, pz
  end
 end
end

* xyz 0 1
 C          0.4512549872        2.3796411953        0.0577773122
 C          0.1094760583        1.0035547288       -0.1566676092
 C          1.7801675822        2.8072137170        0.2571892289
 C          2.7806901872        1.8262977582        0.2356692574
 C          2.4656511421        0.4546661378        0.0230301052
 C          1.1452272475        0.0339609344       -0.1736410480
 H          2.0259509453        3.8615102004        0.4187388370
 H          3.8237760997        2.1214062744        0.3833595222
 H          3.2752609035       -0.2812140701        0.0109117373
 H          0.9203743659       -1.0244858148       -0.3388820373
 C         -1.3215206968        0.9316755285       -0.3177965838
 C         -1.7965156128        2.2386249398       -0.2022300378
 N         -0.7296902726        3.0958334808        0.0227806512
 H         -0.8107596679        4.0971334562        0.1485860796
 H         -2.8167763088        2.6080109542       -0.2688439980
 C         -2.1029028025       -0.3291635000       -0.5688909937
 C         -3.4238543678       -0.4065989881        0.2267575199
 H         -1.4745479852       -1.1909157350       -0.2884954137
 H         -2.3461010681       -0.4478113906       -1.6421457333
 C         -3.9423325138       -1.8379287141        0.1258142785
 N         -4.3742952299        0.5836598444       -0.2812451173
 H         -3.2051519657       -0.1892488262        1.2846794690
 O         -3.2924970778       -2.6708957465        0.9924074621
 O         -4.8043368378       -2.2232843366       -0.6488988164
 H         -3.6480373076       -3.5631013900        0.8277551234
 H         -5.2270970579        0.5578136152        0.2816027849
 H         -4.6658127461        0.2911757460       -1.2180819802
*
```

得到以下输出：

```orca
-------------------------------------------------
INITIAL GUESS: Atomic Valence Active space (AVAS)
-------------------------------------------------

   AVAS threshold         : 0.400000
   AVAS minimal basis set : AUTO
   AVAS list              : Shell | 2 1  0> at atom 0 (system 0, type pz)
                          : Shell | 2 1  1> at atom 0 (system 0, type pz)
                          : Shell | 2 1 -1> at atom 0 (system 0, type pz)
                          : Shell | 2 1  0> at atom 1 (system 0, type pz)
                          : Shell | 2 1  1> at atom 1 (system 0, type pz)
                          : Shell | 2 1 -1> at atom 1 (system 0, type pz)
                          : Shell | 2 1  0> at atom 2 (system 0, type pz)
                          : Shell | 2 1  1> at atom 2 (system 0, type pz)
                          : Shell | 2 1 -1> at atom 2 (system 0, type pz)
                          : Shell | 2 1  0> at atom 3 (system 0, type pz)
                          : Shell | 2 1  1> at atom 3 (system 0, type pz)
                          : Shell | 2 1 -1> at atom 3 (system 0, type pz)
                          : Shell | 2 1  0> at atom 4 (system 0, type pz)
                          : Shell | 2 1  1> at atom 4 (system 0, type pz)
                          : Shell | 2 1 -1> at atom 4 (system 0, type pz)
                          : Shell | 2 1  0> at atom 5 (system 0, type pz)
                          : Shell | 2 1  1> at atom 5 (system 0, type pz)
                          : Shell | 2 1 -1> at atom 5 (system 0, type pz)
                          : Shell | 2 1  0> at atom 10 (system 0, type pz)
                          : Shell | 2 1  1> at atom 10 (system 0, type pz)
                          : Shell | 2 1 -1> at atom 10 (system 0, type pz)
                          : Shell | 2 1  0> at atom 11 (system 0, type pz)
                          : Shell | 2 1  1> at atom 11 (system 0, type pz)
                          : Shell | 2 1 -1> at atom 11 (system 0, type pz)
                          : Shell | 2 1  0> at atom 12 (system 0, type pz)
                          : Shell | 2 1  1> at atom 12 (system 0, type pz)
                          : Shell | 2 1 -1> at atom 12 (system 0, type pz)

   AVAS P matrix eig. val (  Occupied) : (0.000004)
   AVAS P matrix eig. val (  Occupied) : (0.000014)
   AVAS P matrix eig. val (  Occupied) : (0.000292)
   AVAS P matrix eig. val (  Occupied) : (0.040014)
   AVAS P matrix eig. val (  Occupied) : 0.978162
   AVAS P matrix eig. val (  Occupied) : 0.986637
   AVAS P matrix eig. val (  Occupied) : 0.993225
   AVAS P matrix eig. val (  Occupied) : 0.994300
   AVAS P matrix eig. val (  Occupied) : 0.996447
   AVAS P matrix eig. val (   Virtual) : 0.999996
   AVAS P matrix eig. val (   Virtual) : 0.999986
   AVAS P matrix eig. val (   Virtual) : 0.999708
   AVAS P matrix eig. val (   Virtual) : 0.959986
   AVAS P matrix eig. val (   Virtual) : (0.021838)
   AVAS P matrix eig. val (   Virtual) : (0.013363)
   AVAS P matrix eig. val (   Virtual) : (0.006775)
   AVAS P matrix eig. val (   Virtual) : (0.005700)
   AVAS P matrix eig. val (   Virtual) : (0.003553)

   AVAS electrons         : 10
   AVAS orbitals          : 9

                      ------------------
                      INITIAL GUESS DONE (   0.3 sec)
                      ------------------
```

相应的初始活性轨道如下图所示。


(fig:avas-tryp)=
:::{subfigure} ABC|DEF|GHI
:subcaptions: below
:class-grid: outline

![σᵒ₄ = 0.978](../../images/avas-pz-mos-tryptophan-000.jpg)
![σᵒ₃ = 0.987](../../images/avas-pz-mos-tryptophan-008.jpg)
![σᵒ₂ = 0.993](../../images/avas-pz-mos-tryptophan-001.jpg)

![σᵒ₁ = 0.994](../../images/avas-pz-mos-tryptophan-005.jpg)
![σᵒ₀ = 0.996](../../images/avas-pz-mos-tryptophan-006.jpg)
![σᵛ₀ = 1.000](../../images/avas-pz-mos-tryptophan-007.jpg)

![σᵛ₁ = 1.000](../../images/avas-pz-mos-tryptophan-002.jpg)
![σᵛ₂ = 1.000](../../images/avas-pz-mos-tryptophan-003.jpg)
![σᵛ₃ = 0.960](../../images/avas-pz-mos-tryptophan-004.jpg)

AVAS 为色氨酸生成的 $\pi$ 活性空间初始轨道。
:::

也可以直接指定活性电子数 `NEl` 和活性轨道数 `NOrb`。此时，程序会忽略 AVAS 奇异值分解阈值 `Tol`。下例从前述 CAS(10,9) 计算中排除了一个高占据轨道，即 {numref}`fig:avas-tryp` 中的 $\sigma^{\text{o} }_4$。

```orca
%scf
 avas
  system
   NOrb 8
   NEl 8
   Center 0, 1, 2, 3, 4, 5, 10, 11, 12
   Type  pz, pz, pz, pz, pz, pz, pz, pz, pz
  end
 end
end
```

还可以对多个 `system` 分别用 AVAS 生成初始 MO，最后再将全部 MO 重新正交归一化，类似文献 {cite}`Sayfutyarova2019` 的做法。当需要为多个 $\pi$ 发色团生成初始轨道时，此法尤为有用，例如下面的桥联联噻吩双自由基：

```orca
%scf
 avas
  system
   NOrb 4
   NEl  3
   Center   0, 1, 2, 3, 4 # C / S atoms system 1
   Type    pz, pz, pz, pz, pz
  end
  system
   NOrb 4
   NEl  5
   Center  38, 39, 40, 41, 43 # C / S atoms system 2
   Type    pz, pz, pz, pz, pz
  end
 end
end
```

另一个例子是 FeTPP 分子：

```orca
! SVP NoIter
! PModel

%scf
 avas
  system
   Center 0
   Type d
  end
  system
   Center  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 29, 30, 31, 32
   Type    pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz, pz
  end
 end
end

*xyz 0 1
Fe 0.0000 0.0000  0.0000
N  1.9764 0.0000  0.0000
N  0.0000 0.0000  1.9884
N -1.9764 0.0000  0.0000
N  0.0000 0.0000 -1.9884
C  2.8182 0.0000 -1.0903
C  2.8182 0.0000  1.0903
C  1.0918 0.0000  2.8249
C -1.0918 0.0000  2.8249
C -2.8182 0.0000  1.0903
C -2.8182 0.0000 -1.0903
C -1.0918 0.0000 -2.8249
C  1.0918 0.0000 -2.8249
C  4.1961 0.0000 -0.6773
C  4.1961 0.0000  0.6773
C  0.6825 0.0000  4.1912
C -0.6825 0.0000  4.1912
C -4.1961 0.0000  0.6773
C -4.1961 0.0000 -0.6773
C -0.6825 0.0000 -4.1912
C  0.6825 0.0000 -4.1912
H  5.0441 0.0000 -1.3538
H  5.0441 0.0000  1.3538
H  1.3558 0.0000  5.0416
H -1.3558 0.0000  5.0416
H -5.0441 0.0000  1.3538
H -5.0441 0.0000 -1.3538
H -1.3558 0.0000 -5.0416
H  1.3558 0.0000 -5.0416
C  2.4150 0.0000  2.4083
C -2.4150 0.0000  2.4083
C -2.4150 0.0000 -2.4083
C  2.4150 0.0000 -2.4083
H  3.1855 0.0000  3.1752
H -3.1855 0.0000  3.1752
H -3.1855 0.0000 -3.1752
H  3.1855 0.0000 -3.1752
*
```

对于这些体系，AVAS 生成的初始 MO 均具有预期的 $\pi$ 或 $d$ 特征。{numref}`fig:avas-multi-sys` 以*活性空间中的前线轨道*为例加以展示。

(fig:avas-multi-sys)=
:::{subfigure} AA|BB|CD
:subcaptions: below
:class-grid: outline

![AVAS HOMO](../../images/avas-system-1-2-collage-002.jpg)
![AVAS LUMO](../../images/avas-system-1-2-collage-001.jpg)
![AVAS HOMO](../../images/avas-system-1-2-collage-003.jpg)
![AVAS LUMO](../../images/avas-system-1-2-collage-000.jpg)

桥联联噻吩双自由基与 FeTPP 的 AVAS 初始 HOMO 和 LUMO。
:::


(sec:modelchemistries.casscf.symmetry)=
## 示例：对称性
```{index} CASSCF; 对称性
```

CASSCF 程序可利用部分对称性信息。例如，可以按不可约表示分别进行 CI 计算，从而更有针对性地求取电子态。

以 C$_{2}$H$_{4}$ 为例。首先生成对称性适配的 MP2 自然轨道。由于这些轨道只用作初始猜测，采用计算成本较低的未弛豫密度即可：

```orca
! def2-TZVP def2-TZVP/C UseSym RI-MP2 Conv # conventional is faster
                                           # for small molecules

%mp2 
  Density unrelaxed  # unrelaxed is sufficient for guess orbitals.
  NatOrbs true       
end 

* int 0 1
C 0 0 0  0 0 0
C 1 0 0  1.35 0 0
H 1 2 0  1.1 120 0
H 1 2 3  1.1 120 180
H 2 1 3  1.1 120 0
H 2 1 3  1.1 120 180
*
```

程序首先正确识别出 D$_{2h}$ 点群，并建立其不可约表示。它按 `SymThresh`（$10^{-4}$）阈值检测对称性，随后将几何结构严格对称化：

```orca
------------------
SYMMETRY DETECTION
------------------
The point group will now be determined using a tolerance of 1.0000e-04.
Splitting atom subsets according to nuclear charge, mass and basis set.
Splitting atom subsets according to distance from the molecule's center.
Identifying relative distance patterns of the atoms.
Splitting atom subsets according to atoms' relative distance patterns.
Bring atoms of each subset into input order.
The molecule is planar.
The molecule has a center of inversion.
Analyzing the first atom subset for its symmetry.
The atoms in the selected subset form a 4-gon with alternating side lengths.
Testing point group D2h.
Success!
This point group has been found:    D2h
Largest non-degenerate subgroup:    D2h


Symmetry-perfected Cartesians (point group D2h):

Atom          Symmetry-perfected Cartesians (x, y, z; au)
  0      -1.275565140397    0.000000000000    0.000000000000
  1       1.275565140397    0.000000000000    0.000000000000
  2      -2.314914514054    1.800205921988    0.000000000000
  3      -2.314914514054   -1.800205921988    0.000000000000
  4       2.314914514054    1.800205921988    0.000000000000
  5       2.314914514054   -1.800205921988    0.000000000000


-----------------------------------------------
SYMMETRY-PERFECTED CARTESIAN COORDINATES (A.U.)
-----------------------------------------------
Warning (ORCA_SYM): Coordinates were not cleaned so far!

------------------
SYMMETRY REDUCTION
------------------
ORCA supports only abelian point groups.
It is now checked, if the determined point group is supported:
Point Group ( D2h   ) is          ... supported

(Re)building abelian point group:
Creating Character Table          ... done
Making direct product table       ... done
Constructing symmetry operations  ... done
Creating atom transfer table      ... done
Creating asymmetric unit          ... done

----------------------
ASYMMETRIC UNIT IN D2h
----------------------
  #  AT     MASS              COORDS (A.U.)             BAS
   0 C   12.0110  -1.27556514   0.00000000   0.00000000   0
   2 H    1.0080  -2.31491451   1.80020592   0.00000000   0

----------------------
SYMMETRY ADAPTED BASIS
----------------------
The coefficients for the symmetry adapted linear combinations (SALCS)
of basis functions will now be computed:
Number of basis functions         ...    86
Preparing memory                  ... done
Constructing Gamma(red)           ... done
Reducing Gamma(red)               ... done
Constructing SALCs                ... done
Checking SALC integrity           ... nothing suspicious
Normalizing SALCs                 ... done

Storing the symmetry object:
Symmetry file                     ... Test-SYM-CAS-C2H4-1.sym.tmp
Writing symmetry information      ... done
```

随后程序进行 SCF 计算，并在分子轨道中保持该对称性。

```orca
NO   OCC          E(Eh)            E(eV)    Irrep
   0   2.0000     -11.236728      -305.7669    1-Ag
   1   2.0000     -11.235157      -305.7242    1-B3u
   2   2.0000      -1.027144       -27.9500    2-Ag
   3   2.0000      -0.784021       -21.3343    2-B3u
   4   2.0000      -0.641566       -17.4579    1-B2u
   5   2.0000      -0.575842       -15.6694    3-Ag
   6   2.0000      -0.508313       -13.8319    1-B1g
   7   2.0000      -0.373406       -10.1609    1-B1u
   8   0.0000       0.139580         3.7982    1-B2g
   9   0.0000       0.171982         4.6799    4-Ag
  10   0.0000       0.195186         5.3113    3-B3u
  11   0.0000       0.196786         5.3548    2-B2u
  12   0.0000       0.242832         6.6078    2-B1g
  13   0.0000       0.300191         8.1686    5-Ag
  14   0.0000       0.326339         8.8801    4-B3u
... etc
```

MP2 模块并不利用这些对称性信息来简化计算，但它给出的自然轨道仍是对称性适配的：

```orca
N[  0](B3u) =   2.00000360
N[  1]( Ag) =   2.00000219
N[  2]( Ag) =   1.98056435
N[  3](B3u) =   1.97195041
N[  4](B2u) =   1.96746753
N[  5](B1g) =   1.96578954
N[  6]( Ag) =   1.95864726
N[  7](B1u) =   1.93107098
N[  8](B2g) =   0.04702701
N[  9](B3u) =   0.02071784
N[ 10](B2u) =   0.01727252
N[ 11]( Ag) =   0.01651489
N[ 12](B1g) =   0.01602695
N[ 13](B3u) =   0.01443373
N[ 14](B1u) =   0.01164204
N[ 15]( Ag) =   0.01008617
N[ 16](B2u) =   0.00999302
N[ 17]( Ag) =   0.00840326
N[ 18](B3g) =   0.00795053
N[ 19](B3u) =   0.00532044
N[ 20]( Au) =   0.00450556
etc.
```

结合这些信息和轨道的可视化检查，就可以确定哪些轨道应进入活性空间：

接下来可将这些自然轨道用于 CASSCF 计算。在这个简单的例子中，只保留单重基态（A$_{1g}$ 对称性，irrep$=$0）和第一个三重激发态（B$_{3u}$ 对称性，irrep$=$7）。不可约表示一般按标准惯例排序；如有疑问，可在输出中查找各不可约表示对应的编号。

例如，使用 `!LargePrint` 时可看到：

```orca
----------------------------
CHARACTER TABLE OF GROUP D2h
----------------------------
GAMMA  O1   O2   O3   O4   O5   O6   O7   O8
 Ag :  1.0  1.0  1.0  1.0  1.0  1.0  1.0  1.0
 B1g:  1.0  1.0 -1.0 -1.0  1.0  1.0 -1.0 -1.0
 B2g:  1.0 -1.0  1.0 -1.0  1.0 -1.0  1.0 -1.0
 B3g:  1.0 -1.0 -1.0  1.0  1.0 -1.0 -1.0  1.0
 Au :  1.0  1.0  1.0  1.0 -1.0 -1.0 -1.0 -1.0
 B1u:  1.0  1.0 -1.0 -1.0 -1.0 -1.0  1.0  1.0
 B2u:  1.0 -1.0  1.0 -1.0 -1.0  1.0 -1.0  1.0
 B3u:  1.0 -1.0 -1.0  1.0 -1.0  1.0  1.0 -1.0

---------------------------------
DIRECT PRODUCT TABLE OF GROUP D2h
---------------------------------
   **   Ag  B1g B2g B3g Au  B1u B2u B3u

 Ag     Ag  B1g B2g B3g Au  B1u B2u B3u
 B1g    B1g Ag  B3g B2g B1u Au  B3u B2u
 B2g    B2g B3g Ag  B1g B2u B3u Au  B1u
 B3g    B3g B2g B1g Ag  B3u B2u B1u Au
 Au     Au  B1u B2u B3u Ag  B1g B2g B3g
 B1u    B1u Au  B3u B2u B1g Ag  B3g B2g
 B2u    B2u B3u Au  B1u B2g B3g Ag  B1g
 B3u    B3u B2u B1u Au  B3g B2g B1g Ag
```

CASSCF 计算采用下列输入，其中通过 `!VeryTightSCF` 收紧了积分截断阈值和收敛标准：

```orcainput
! def2-TZVP Conv NormalPrint UseSym
! MORead

%moinp "Test-SYM-CAS-C2H4-1.mp2nat"

%casscf 
  NEl            4 
  NOrb           4
  # This is only here to show that NR can also be used from 
  # the start with orbstep 
  OrbStep    NR
  SwitchStep NR
  # the lowest singlet and triplet states. The new feature 
  # is the array irrep that lets you give the irrep for 
  # a given block. Thus, now you can have several blocks of
  # the same multiplicity but different spatial symmetry
  Irrep       0,7
  Mult        1,3
  NRoots      1,1
end

* int 0 1
C 0 0 0  0 0 0
C 1 0 0  1.35 0 0
H 1 2 0  1.1 120 0
H 1 2 3  1.1 120 180
H 2 1 3  1.1 120 0
H 2 1 3  1.1 120 180
*
```

得到：

```orca
------------
SCF SETTINGS
------------
Hamiltonian:
 Ab initio Hamiltonian  Method          .... Hartree-Fock(GTOs)


General Settings:
 Integral files         IntName         .... Test-SYM-CAS-C2H4-1
 Hartree-Fock type      HFTyp           .... CASSCF
 Total Charge           Charge          ....    0
 Multiplicity           Mult            ....    1
 Number of Electrons    NEL             ....   16
 Basis Dimension        Dim             ....   86
 Nuclear Repulsion      ENuc            ....     32.9609050695 Eh

 Symmetry handling      UseSym         .... ON
 Point group                           .... D2h
 Used point group                      .... D2h
 Number of irreps                      .... 8
   Irrep   Ag has   19 symmetry adapted basis functions (ofs=   0)
   Irrep  B1g has   12 symmetry adapted basis functions (ofs=  19)
   Irrep  B2g has    8 symmetry adapted basis functions (ofs=  31)
   Irrep  B3g has    4 symmetry adapted basis functions (ofs=  39)
   Irrep   Au has    4 symmetry adapted basis functions (ofs=  43)
   Irrep  B1u has    8 symmetry adapted basis functions (ofs=  47)
   Irrep  B2u has   12 symmetry adapted basis functions (ofs=  55)
   Irrep  B3u has   19 symmetry adapted basis functions (ofs=  67)
```

在随后的 CASSCF 程序输出中还可看到：

```orca
Symmetry handling      UseSym     ... ON
Point group                       ... D2h
Used point group                  ... D2h
Number of irreps                  ... 8
   Irrep   Ag has   19 SALCs (ofs=   0) #(closed)=   2 #(active)=   1
   Irrep  B1g has   12 SALCs (ofs=  19) #(closed)=   1 #(active)=   0
   Irrep  B2g has    8 SALCs (ofs=  31) #(closed)=   0 #(active)=   1
   Irrep  B3g has    4 SALCs (ofs=  39) #(closed)=   0 #(active)=   0
   Irrep   Au has    4 SALCs (ofs=  43) #(closed)=   0 #(active)=   0
   Irrep  B1u has    8 SALCs (ofs=  47) #(closed)=   0 #(active)=   1
   Irrep  B2u has   12 SALCs (ofs=  55) #(closed)=   1 #(active)=   0
   Irrep  B3u has   19 SALCs (ofs=  67) #(closed)=   2 #(active)=   1
 Symmetries of active orbitals:
   MO =    6  IRREP= 0 (Ag)
   MO =    7  IRREP= 5 (B1u)
   MO =    8  IRREP= 2 (B2g)
   MO =    9  IRREP= 7 (B3u)

Setting up the integral package       ... done
Building the CAS space                ... done (7 configurations for Mult=1 Irrep=0)
Building the CAS space                ... done (4 configurations for Mult=3 Irrep=7)
```

请注意，各不可约表示的占据数和活性空间内的不可约表示都将固定为进入 CASSCF 程序时的取值。这有助于构建 CI 问题。

此后计算顺利收敛，得到：

```orca
    6:  1.986258       -0.753012    -20.4905   3-Ag
    7:  1.457849       -0.291201     -7.9240   1-B1u
    8:  0.541977        0.100890      2.7454   1-B2g
    9:  0.013915        0.964186     26.2368   3-B3u
```

同时得到：

```orca
-----------------------------
SA-CASSCF TRANSITION ENERGIES
------------------------------

LOWEST ROOT =    -78.110314788 Eh -2125.490 eV

STATE   ROOT MULT IRREP DE/a.u.    DE/eV    DE/cm**-1
   1:    0    3  B3u   0.163741     4.456  35937.1
```

(sec:modelchemistries.casscf.breakingbonds)=
## 示例：化学键断裂
```{index} CASSCF; 化学键断裂
```

下面讨论化学键断裂。第一个例子是 H$_{2}$ 分子的解离。扫描键长有两个方向：（a）由短到长，或（b）由长到短。两者应给出相同结果，但收敛性等实际表现有所不同。通常**建议从长键长向短键长扫描**。采用默认猜测（PModel）时，长键长处的初始轨道容易辨认得多；在短键长处，反键轨道可能“不纯”，因而需要额外的准备工作。为获得平滑的势能面，在后续每个几何步中，ORCA 都会读取前一几何步已经收敛的 CASSCF 轨道。以下使用 `TightSCF` 收紧 CASSCF 收敛标准。

```orca
!HF def2-SVP TightSCF 

%casscf
  # define CAS(2,2)
  NEl         2   
  NOrb        2   
  # singlet ground state
  Mult        1   
  NRoots      1   
end

# Scanning from the outside to the inside
%paras 
 R [4.1 3.8 3.5 3.2 2.9 2.6 2.4 2.2 
    2 1.7 1.5 1.3 1.1 1 0.9 0.8 
    0.75 0.7 0.65 0.6]
end

* xyz 0 1 
 H   0.0   0.0   0.0 
 H   0.0   0.0   {R} 
end
```

图 {numref}`fig:7` 给出了所得势能面（PES），并与 RHF 和对称性破缺 UHF 计算的势能面作比较。后两者的输入分别如下：

```orca
! RHF Def2-SVP TightSCF

# etc...
```

以及

```orca
! UHF Def2-SVP TightSCF

%scf
  FlipSpin 1
  FinalMs 0.0
end

# etc...
```

:::{note}
`FlipSpin` 选项不能与参数扫描直接配合使用：只有第一个结构会发生自旋翻转。因此，在当前版本中，沿势能面扫描的每个结构都必须单独提供输入文件，其中直接给出坐标或指定相应的坐标文件。
:::

(fig:7)=
```{figure} ../../images/67.*

使用 Def2-SVP 基组，以 RHF、UHF 和 CASSCF(2,2) 计算的 H$_2$ 分子势能面。
```

可以看出，CASSCF 势能面清楚地描述了正确的解离行为。RHF 势能面在极小点附近与 CASSCF 势能面大致平行，但当 H–H 键开始断裂时便出现严重偏差。对称性破缺 UHF 解在极小点附近与 RHF 相同，并能给出正确的解离极限；不过，在中间区域它仍沿着 RHF 曲线变化，表现一般。

正确描述 N$_{2}$ 分子中 N–N 键的解离更具挑战性。以六个 p 轨道作活性空间的 CASSCF 给出了形状良好的势能曲线。不过，与实验相比，势阱仍浅了约 1 eV。要获得准确的解离能，需要在 CASSCF 基础上进一步处理动态相关，并使用更大的基组。

(fig:8)=
```{figure} ../../images/68.*

使用 Def2-SVP 基组，以 CASSCF(6,6) 计算的 N$_2$ 分子势能面。
```

H$_{2}$ 的例子还可用来说明态平均功能。本例有两个活性电子，考虑两个单重态和一个三重态。下面通过这三个态的平均来优化轨道，各多重度块的权重相等：

```orca
!Def2-SVP TightSCF 

%casscf
  # define CAS(2,2)
  NEl         2   
  NOrb        2
  
  # state-averaged triplet and singlet states
  Mult        3,1 
  NRoots      1,2 
end

# Scanning from the outside to the inside
%paras 
R [4.1 3.8 3.5 3.2 2.9 2.6 2.4 2.2 
   2 1.7 1.5 1.3 1.1 1 0.9 0.8 
   0.75 0.7 0.65 0.6]
end

* xyz 0 1 
 H 0 0 0 
 H 0 0 {R} 
end
```

结果如下：

(fig:9)=
```{figure} ../../images/69.*

H$_2$ 的态平均 CASSCF(2,2) 计算（两个单重态、一个三重态；Def2-SVP 基组）。灰色曲线为基态专属的 CASSCF(2,2) 势能曲线。
```

如预期所示，在核间距很大时，最低单重态和最低三重态趋于简并，而第二个单重态则趋于能量较高的离子型单重态。比较态平均计算的最低根（绿色）与单独优化基态的结果（灰色），即可看出，与基态专属轨道相比，采用平均轨道所付出的能量代价。

稍复杂的例子是 C$_{2}$H$_{4}$ 绕双键的旋转。扭转分子时，$\pi$ 键断裂，因此适当的活性空间由两个轨道中的两个活性电子构成。

输入如下（为展示态平均，这里对最低的两个单重态和一个三重态取平均）：
triplet):

```orcainput
!def2-SVP TightSCF

%casscf 
  # define CAS(2,2)
  NEl        2   
  NOrb       2   
  # state-average triplet and singlet states
  Mult       3,1 
  NRoots     1,2 
end

%paras
  Alpha = 0,180,37
end

* int 0 1 
 C  0  0  0  0      0   0   
 C  1  0  0 1.34    0   0   
 H  1  2  0 1.07  120   0   
 H  1  2  3 1.07  120 180 
 H  2  1  3 1.07  120 {Alpha}
 H  2  1  3 1.07  120 {Alpha+180}
end
```

(fig:10)=
```{figure} ../../images/610.*

C$_2$H$_4$ 的态平均 CASSCF(2,2) 计算（两个单重态、一个三重态；SV(P) 基组）。灰色曲线为态平均能量。
```

从图中可见，CASSCF 给出的基态势能面具有正确的周期性，两个对应平面乙烯的端点等能。在 90$^{\circ}$ 时，体系为弱耦合双自由基，单重态和三重态如预期般接近简并。采用更大的基组并纳入动态相关，可进一步得到良好的定量结果。

(sec:modelchemistries.casscf.excitedstates)=
## 示例：激发态
```{index} CASSCF; 激发态
```

最后，以 H$_{2}$CO 的态平均计算说明如何处理激发态。我们希望从基本上为闭壳层的基态出发，描述 n $\to \pi^{\ast }$ 和 $\pi \to
\pi^{\ast }$ 两类激发态。对于 n$\to
\pi^{\ast }$ 激发，我们还要计算三重态，因为该态已有充分的实验表征。首先取 DFT 轨道作为初始猜测。

```orcainput
! BP86 def2-SVP TightSCF

*int 0 1
 C  0 0 0 0.00   0.0    0.00
 O  1 0 0 1.20   0.0    0.00
 H  1 2 0 1.10 120.0    0.00
 H  1 2 3 1.10 120.0  180.00
end
```

在这个例子中，DFT 计算直接给出了所需的活性空间（n、$\pi$ 和 $\pi^\ast$ 轨道），无须进一步调整，如交换轨道顺序。一般仍应核实最终收敛的轨道。

```orcainput
! def2-SVP TightSCF MORead

%moinp "orbs.gbw"

%casscf 
  NEl         4 
  NOrb        3 
  Mult        1,3
  NRoots      3,1
end

*int 0 1
C  0 0 0 0.00   0.0    0.00
O  1 0 0 1.20   0.0    0.00
H  1 2 0 1.10 120.0    0.00
H  1 2 3 1.10 120.0  180.00
end
```

得到：

```orca
-----------------------------
SA-CASSCF TRANSITION ENERGIES
------------------------------

LOWEST ROOT (ROOT 0 ,MULT 1) =   -113.805194041 Eh -3096.797 eV

STATE   ROOT MULT  DE/a.u.    DE/eV    DE/cm**-1
1:    0    3   0.129029     3.511  28318.5
2:    1    1   0.141507     3.851  31057.3
3:    2    1   0.453905    12.351  99620.7
```

三重态 n $\to \pi^{\ast }$ 的激发能与实验值 3.5 eV 高度吻合。{cite}`Robin1974` 单重态 n $\to \pi^{\ast }$ 的激发能与文献报道的 3.79 eV 和 4.07 eV 也符合得很好。{cite}`Robin1974,Kuppermann1987` 只有单重态 $\pi \to \pi^{\ast }$ 激发能与 MR-AQCC 给出的理论估计值 9.84 eV 有明显偏差。{cite}`muller_2001` 考虑到这里基组很小，只用了极小活性空间，并且完全忽略了动态相关，以上结果能如此接近实验，很大程度上是偶然的。

态平均过程可能无法充分反映各态不同的性质（n $\to \pi^{\ast }$ 与 $\pi \to \pi^{\ast }$）。若分别针对每个态优化轨道，预计能获得更好的一致性。在 ORCA 中，可以通过调整权重实现态特定优化，例如针对第二个单重激发根设置如下：

```orca
Second-Singlet:
%casscf 
  # define CAS(5,4)
  NEl         4
  NOrb        3
  # define singlet with and compute the 3 lowest 
  # states 
  Mult        1
  NRoots      3
  Weights[0] = 0,0,1 # weights for the roots
end
```

请注意，态特定轨道优化往往难以收敛，而且容易发生根翻转。{cite}`rootflip`

为分析电子跃迁，态平均 CASSCF 计算和 CASCI 计算均可生成自然跃迁轨道（NTO）。只需在 `%casscf ... end` 输入块中加入 `DoNTO true`，即可对从基态到每个激发态的跃迁生成 NTO：
```orca
%casscf
  # define CAS(4,3)
  NEl    4
  NOrb   3
  
  # state-average
  Mult   1,3
  NRoots 3,1
  
  DoNTO  true
end
```

对于每个激发，程序会输出该跃迁中占主导地位的自然占据数（奇异值 >1.e-4）。程序分别生成一组给体轨道和一组受体轨道，二者的维数均为 N<sub>bf</sub> × (N<sub>occ</sub> + N<sub>act</sub>)，并以不同的文件名保存。对前述甲酰胺示例，可得到以下 CASSCF NTO 输出：

```orca
==========================================
CASSCF Natural Transition Orbitals
==========================================

------------------------------------------------
NATURAL TRANSITION ORBITALS FOR STATE     1 1A  
------------------------------------------------

STATE    1 1A  :  E=   0.141508 au      3.851 eV    31057.3 cm**-1

Threshold for printing occupation numbers 1.0000e-04

     0  : n=  1.30882812
     1  : n=  0.02641080

=> Natural Transition Orbitals (donor   ) were saved in casscf.1-1A_nto-donor.gbw
=> Natural Transition Orbitals (acceptor) were saved in casscf.1-1A_nto-acceptor.gbw

------------------------------------------------
NATURAL TRANSITION ORBITALS FOR STATE     2 1A  
------------------------------------------------

STATE    2 1A  :  E=   0.453905 au     12.351 eV    99620.7 cm**-1

Threshold for printing occupation numbers 1.0000e-04

     0  : n=  1.30519478
     1  : n=  0.24869813
     2  : n=  0.00471742

=> Natural Transition Orbitals (donor   ) were saved in casscf.2-1A_nto-donor.gbw
=> Natural Transition Orbitals (acceptor) were saved in casscf.2-1A_nto-acceptor.gbw
```

对每个跃迁都可使用 `orca_plot` 绘制 NTO 对（详见 {ref}`sec:utilities.plots`）。例如，以下命令以交互模式绘制 2 <sup>1</sup>A<sub>1</sub> 态的受体轨道：

```orca
orca_plot Test-CASSCF.H2CO-1.casscf.2-1A_nto-acceptor.gbw -i
```

(fig:cas-ntos)=
```{figure} ../../images/CAS-NTOs-H2CO.*


甲醛 2 <sup>1</sup>A<sub>1</sub>（S<sub>2</sub>）跃迁中贡献最大的自然跃迁轨道（NTO）对。
```

也可直接在 `orca_plot` 中根据 CASSCF 跃迁密度矩阵计算 NTO。为此须使用以下关键词，将这些矩阵保存在密度容器中供后续使用：
```orca
! KeepTransDensity
```

(sec:modelchemistries.casscf.iceci)=
## 示例：用 ICE-CI 处理大活性空间
```{index} CASSCF; 大活性空间
```

态平均 CASSCF 可用于计算具有多参考特征的分子中不同自旋态的相对能量。对于含多个过渡金属中心的分子，要在定性上正确描述自旋态能量，主要困难是恰当处理大量开壳层电子之间的静态相关。本节介绍如何有效地对这类含有多个高自旋开壳层过渡金属原子的体系进行 CASSCF 计算。

以铁硫二聚体 $[\text{Fe(III)}_2\text{SR}_2]^2-$ 为例。其中的 Fe(III) 中心主要处于局域 S=5/2 自旋态；根据 Hund 规则，3/2 和 1/2 等较低自旋态的贡献很小。用 CASSCF 处理这类体系时，主要障碍是 Hilbert 空间随金属原子数的增加而呈指数增长，尽管其主要物理行为实际上只涉及很少几个组态态函数（CSF）。因此，要定性正确地描述自旋态相对能量，不必对这些分子做全 CI；用 ICE-CI 求解器实施类似 CIPSI 的方法，应能达到化学精度。对于 Fe(III) 二聚体，可以预期其单重基态几乎完全由两个 Fe(III) 中心反铁磁耦合的一个 CSF 构成。该 CSF 可表示为：

$$\left| \Psi_0^{S=0} \right\rangle= \left[ 1, 1, 1, 1, 1, -1, -1, -1, -1, -1 \right]$$

要理解这种 CSF 表示，须先明确以下几点：

-   首先，在高自旋 UHF/UKS 计算之后将 10 个轨道局域化，使每个 Fe 中心各有 5 个局域轨道。

-   其次，对轨道排序（ORCA_LOC 会自动完成），使前五个轨道位于一个 Fe(III) 中心，后五个位于另一个 Fe(III) 中心。

按这一顺序，上述 CSF 可作如下解读：前五个 *1* 表示第一个 Fe(III) 中心的五个电子平行耦合，得到 S=5/2 的自旋。接下来的五个 *-1* 则有两层含义：

-   连续五个 *-1* 表示第二个 Fe(III) 中心的五个电子铁磁耦合，形成局域 S=5/2 自旋态。

-   后五个 *-1* 的负号表示这第二组自旋与前一组 *1* 所代表的自旋反平行耦合。

可见，采用 CSF 表示，含开壳层过渡金属原子的分子波函数可以写得极为紧凑。对局域轨道按指定顺序排列，以构造过渡金属体系的紧凑 CSF 表示，这一做法可系统地推广到更大的分子。

下面仍以铁硫二聚体 $[\text{Fe(III)}_2\text{SR}_2]^2-$ 为例，说明如何准备参考 CSF，并用态平均 CASSCF 求取自旋态相对能量。对于这类体系，通常可以根据实验估计单重态与高自旋态之间的能隙。采用以下输入可用态平均 CASSCF 从头计算该能隙。

```orcainput
! def2-SVP MORead
 
%moinp "locorbs.gbw"

%casscf 
 NEl     10
 NOrb    10
 Mult    11,1
 NRoots  1,1
 refs                              # reference for multiplicity 11
  { 1 1 1 1 1  1  1  1  1  1}
 end
 refs                              # reference for multiplicity 1
  { 1 1 1 1 1 -1 -1 -1 -1 -1}
 end
  CIStep ICE
 ci
  ICEType 1
 end
 ActOrbs unchanged
end

* xyz -2 11
Fe          0.000000000      0.000000000     -1.343567812
Fe          0.000000000      0.000000000      1.343567812
S           1.071733501      1.373366082      0.000000000
S           1.346714284     -1.345901486     -2.651621449
S          -1.346714284      1.345901486     -2.651621449
S          -1.071733501     -1.373366082      0.000000000
S          -1.346714284      1.345901486      2.651621449
S           1.346714284     -1.345901486      2.651621449
C          -2.485663304      0.362543393     -3.600795276
H          -3.319937516      0.596731755     -3.505882795
H          -2.347446507      0.388292903     -4.463380590
H          -2.472404709     -0.485711203     -3.404167343
C           2.485663304     -0.362543393     -3.600795276
H           3.319937516     -0.596731755     -3.505882795
H           2.347446507     -0.388292903     -4.463380590
H           2.472404709      0.485711203     -3.404167343
C           2.485663304     -0.362543393      3.600795276
H           2.347446507     -0.388292903      4.463380590
H           3.319937516     -0.596731755      3.505882795
H           2.472404709      0.485711203      3.404167343
C          -2.485663304      0.362543393      3.600795276
H          -3.319937516      0.596731755      3.505882795
H          -2.472404709     -0.485711203      3.404167343
H          -2.347446507      0.388292903      4.463380590
*
```

与其他 CAS-SCF 计算不同，这里尤其需要注意 *actorbs* 关键词。我们使用按特定顺序排列的局域轨道基来表示波函数，因此必须同时保持轨道的局域性和排列顺序。为此，在 CASSCF 计算结束时，我们不按惯例生成自然轨道，而要求最终轨道尽可能接近输入轨道。这一处理在中间的 CASSCF 宏迭代中自动启用。所得波函数简单而具有直观的化学意义，波函数和跃迁能如下：

```orca
---------------------------------------------
CAS-SCF STATES FOR BLOCK  1 MULT=11 NROOTS= 1
---------------------------------------------

STATE   0 MULT=11: E=  -5066.8462457411 Eh W=  0.5000 DE= 0.000 eV      0.0 cm**-1
      1.00000 ( 1.000000000) CSF = 1+1+1+1+1+1+1+1+1+1+



---------------------------------------------
CAS-SCF STATES FOR BLOCK  2 MULT= 1 NROOTS= 1
---------------------------------------------

STATE   0 MULT= 1: E=  -5066.8548894831 Eh W=  0.5000 DE= 0.000 eV      0.0 cm**-1
      0.98159 (-0.990753235) CSF = 1+1+1+1+1+1-1-1-1-1-



-----------------------------
SA-CASSCF TRANSITION ENERGIES
------------------------------

LOWEST ROOT (ROOT 0 ,MULT 1) =  -5066.854889483 Eh -137876.131 eV

STATE   ROOT MULT  DE/a.u.    DE/eV    DE/cm**-1
   1:    0   11   0.008644     0.235   1897.1
```

输出显示，我们提供的一个参考 CSF 在单重态波函数中就占了 98%。它具有简单的化学解释，即两个高自旋 Fe(III) 中心之间的反平行耦合。由于铁硫分子具有强烈的反铁磁耦合，预期单重态的能量低于高自旋态（S=5）。CASSCF 跃迁能印证了这一点。所得跃迁能约为 $\text{2000cm}^{-1}$，符合对这类硫桥联过渡金属分子进行 CASSCF 计算时的预期。


(sec:modelchemistries.casscf.geoopt)=
```{index} CASSCF; 几何优化
```
## 示例：几何优化
本节使用 CASSCF 优化甲醛的几何结构。当前实现仅在解具有完全变分性时支持解析梯度，即必须针对单一电子态优化轨道。

为定义活性空间，先检查简单电子相关计算给出的自然轨道，例如使用 MP2 或 MRCI 模块计算。两种方法通常都合适，生成轨道也很方便。例如：

```orcainput
# 
# First job provides reasonable natural orbitals
#
! RI-MP2 SVP def2-SVP/C

%mp2 
  NatOrbs true
  Density unrelaxed # or relaxed (more expensive)
end

* int 0 1
    C  0 0 0 0.00   0.0    0.00
    O  1 0 0 1.20   0.0    0.00
    H  1 2 0 1.10 120.0    0.00
    H  1 2 3 1.10 120.0  180.00
*
```

然后检查自然轨道占据数，可在 MP2 部分的计算输出中找到：

```orca
Natural Orbital Occupation Numbers:
N[  0] =   2.00000000
N[  1] =   2.00000000
N[  2] =   1.98676733
N[  3] =   1.97726840
N[  4] =   1.97500109
N[  5] =   1.96759239
N[  6] =   1.96423113
N[  7] =   1.93719340
N[  8] =   0.05427454
N[  9] =   0.02555886
N[ 10] =   0.02530580
N[ 11] =   0.01358500
N[ 12] =   0.01096092
N[ 13] =   0.01028129
N[ 14] =   0.00702048
N[ 15] =   0.00627820
```

一条经验准则是，将占据数介于 1.98 和 0.02 之间的轨道纳入活性空间。因此，本例可先尝试用 8 个轨道、10 个电子构成的活性空间计算基态：

```orcainput
#
# Run a CASSCF calculation for the ground state of H2CO
#
! SVP def2-SVP/C SmallPrint
! MORead
# reading mp2 natural orbitals
%moinp "Test-CASSCF-MP2-H2CO.mp2nat" 

%casscf 
  # define CAS(10,8)
  NEl        10
  NOrb        8
  # singlet ground state
  Mult        1
  NRoots      1
end

* int 0 1
    C  0 0 0 0.00   0.0    0.00
    O  1 0 0 1.20   0.0    0.00
    H  1 2 0 1.10 120.0    0.00
    H  1 2 3 1.10 120.0  180.00
*
```

计算收敛后得到：

```orca
  MACRO-ITERATION  10:
  --- Inactive Energy E0 = -82.97337099 Eh
  E(CAS)=  -113.889438276 Eh DE=    -0.000000807
  --- Energy gap subspaces: Ext-Act = -0.431   Act-Int = -0.240
  N(occ)=  1.99763 1.99696 1.98360 1.97923 1.94253 0.05958 0.02153 0.01894
  ||g|| =      0.000361782 Max(G)=     0.000189613 Rot=9,2
  ---- THE CAS-SCF GRADIENT HAS CONVERGED ----
            --- FINALIZING ORBITALS ---
  ---- DOING ONE FINAL ITERATION FOR PRINTING ----
  --- Forming Natural Orbitals
  --- Canonicalize Internal Space
  --- Canonicalize External Space
```

从中可以看出，*活性空间中多选了两个轨道*，其占据数非常接近 2。相关性很弱的轨道（占据数接近 0.0 或 2.0）可能引起收敛困难。将其纳入活性空间对能量影响不大，因此从一开始就将其排除可能更好。

在本例中，改用六个轨道、六个活性电子重新进行 CASSCF 计算。结果如下：

```orca
  ...
  MACRO-ITERATION   8: 
  --- Inactive Energy E0 = -100.52457962 Eh
  E(CAS)=  -113.885584276 Eh DE=    -0.000001152
  --- Energy gap subspaces: Ext-Act = -0.438   Act-Int = -0.283
  N(occ)=  1.98134 1.97931 1.94184 0.05868 0.02101 0.01781
  ||g|| =      0.000752012 Max(G)=    -0.000357510 Rot=13,4
  ---- THE CAS-SCF GRADIENT HAS CONVERGED ----
  --- FINALIZING ORBITALS ---
  ---- DOING ONE FINAL ITERATION FOR PRINTING ----
  --- Forming Natural Orbitals
  --- Canonicalize Internal Space
  --- Canonicalize External Space
  
  MACRO-ITERATION   9: 
  --- Inactive Energy E0 = -100.52457962 Eh
  --- All densities will be recomputed
  E(CAS)=  -113.885584276 Eh DE=    -0.000000000
  --- Energy gap subspaces: Ext-Act = -0.858   Act-Int = -0.283
  N(occ)=  1.98172 1.97932 1.94207 0.05845 0.02100 0.01743
  ||g|| =      0.000752012 Max(G)=    -0.000327367 Rot=12,4
  --------------
  CASSCF RESULTS
  --------------
  
  Final CASSCF energy       : -113.885584276 Eh   -3098.9843 eV
```

计算很快收敛，占据数表明这些轨道确实都应包含在活性空间中。去掉两个轨道使能量升高 $\sim$4 mEh，这看来是可以接受的。图 {numref}`fig:CAS-H2CO` 展示了所得活性空间的轨道。

(fig:CAS-H2CO)=
:::{subfigure} ABC|DEF
:subcaptions: below
:class-grid: outline

![MO5](../../images/71.*)
![MO6](../../images/72.*)
![MO7](../../images/73.*)
![MO10](../../images/74.*)
![MO9](../../images/75.*)
![MO8](../../images/76.*)

H$_2$CO 的 CASSCF(6,6) 计算所用的活性空间轨道。
:::

结果相当理想：计算描述了面内氧孤对电子、C–O $\sigma$ 键和 C–O $\pi$ 键的电子相关。活性空间中每个高占据成键轨道都有一个低占据反键轨道与之配对，后者比前者多一个节点。尤其是与孤对电子配对的相关轨道及 C–O $\sigma^{\ast }$ 轨道，如果不用上述基于自然轨道的方法，会很难找到。本例事先未检查轨道，直到 CASSCF 计算之后才查看。通常更好的做法是，在开始可能相当昂贵的 CASSCF 计算*之前*就检查初始轨道。若活性空间中包含成键／反键轨道对，以及体系中可能存在的单占据分子轨道，所选活性空间一般是合理的。

确定了合适的活性空间后，用适当的基组优化分子几何结构：

```orcainput
! def2-TZVP def2-TZVP/C SmallPrint Opt
! MORead

%moinp "Test-CASSCF-MP2-H2CO.mp2nat"

%casscf 
  NEl         6
  NOrb        6
end

* int 0 1
    C  0 0 0 0.00   0.0    0.00
    O  1 0 0 1.20   0.0    0.00
    H  1 2 0 1.10 120.0    0.00
    H  1 2 3 1.10 120.0  180.00
*
```

得到：

```orca
---------------------------------------------------------------------------
    Redundant Internal Coordinates
    
    --- Optimized Parameters ---
    (Angstroem and degrees)
    
    Definition                    OldVal   dE/dq     Step     FinalVal
    ----------------------------------------------------------------------------
    1. B(O   1,C   0)                1.2101  0.000259 -0.0002    1.2100
    2. B(H   2,C   0)                1.0942 -0.000029  0.0001    1.0943
    3. B(H   3,C   0)                1.0942 -0.000029  0.0001    1.0943
    4. A(O   1,C   0,H   3)          122.07  0.000023   -0.00    122.07
    5. A(H   2,C   0,H   3)          115.85 -0.000046    0.01    115.86
    6. A(O   1,C   0,H   2)          122.07  0.000023   -0.00    122.07
    7. I(O   1,H   3,H   2,C   0)     -0.00 -0.000000    0.00     -0.00
    ----------------------------------------------------------------------------
```

下面与 MP2 几何结构比较（该作业实际上最先运行）：

```orcainput
! RI-MP2 def2-TZVP def2-TZVP/C Opt

%mp2 
  NatOrbs true
end

* int 0 1
    C  0 0 0 0.00   0.0    0.00
    O  1 0 0 1.20   0.0    0.00
    H  1 2 0 1.10 120.0    0.00
    H  1 2 3 1.10 120.0  180.00
*
```

```orca
-------------------------------------------------------------------------
                         Redundant Internal Coordinates

                          --- Optimized Parameters ---
                            (Angstroem and degrees)

        Definition                    OldVal   dE/dq     Step     FinalVal
    ----------------------------------------------------------------------------
     1. B(O   1,C   0)                1.2127  0.000374 -0.0002    1.2125
     2. B(H   2,C   0)                1.0991 -0.000031  0.0001    1.0992
     3. B(H   3,C   0)                1.0991 -0.000031  0.0001    1.0992
     4. A(O   1,C   0,H   3)          121.77  0.000023   -0.00    121.77
     5. A(H   2,C   0,H   3)          116.45 -0.000046    0.01    116.46
     6. A(O   1,C   0,H   2)          121.77  0.000023   -0.00    121.77
     7. I(O   1,H   3,H   2,C   0)     -0.00 -0.000000    0.00     -0.00
    ----------------------------------------------------------------------------
```

两者所得结构十分接近（偏差小于 1 pm）。再与 RHF 比较：
Compare to RHF:

```orca
---------------------------------------------------------------------------
                         Redundant Internal Coordinates

                          --- Optimized Parameters ---
                            (Angstroem and degrees)

        Definition                    OldVal   dE/dq     Step     FinalVal
    ----------------------------------------------------------------------------
     1. B(O   1,C   0)                1.1784 -0.000164  0.0001    1.1785
     2. B(H   2,C   0)                1.0921  0.000010 -0.0000    1.0921
     3. B(H   3,C   0)                1.0921  0.000010 -0.0000    1.0921
     4. A(O   1,C   0,H   3)          121.93 -0.000003   -0.00    121.93
     5. A(H   2,C   0,H   3)          116.13  0.000005    0.00    116.13
     6. A(O   1,C   0,H   2)          121.93 -0.000003   -0.00    121.93
     7. I(O   1,H   3,H   2,C   0)      0.00  0.000000   -0.00     -0.00
    ----------------------------------------------------------------------------
```

可见，CASSCF 或 MP2 引入的电子相关显著影响 C$=$O 键长（变化约 $\sim$4 pm），而几何结构的其余部分变化不大。


(sec:modelchemistries.casscf.natorbitals)=
```{index} CASSCF; 耦合簇输入
```
## 示例：以自然轨道作为耦合簇计算的输入

假设尚不确定体系的轨道占据情况，于是针对不同电子态进行 CASSCF 计算，希望据此判断基态。当然，可以在 CASSCF 之后进行 MR-MP2、MR-ACPF 或 SORCI 计算，以真正的多参考方法确定态的能量次序。有时也希望用耦合簇方法估算态间能量差。要使耦合簇计算可控地收敛到各个备选态并不容易，此时可借助 ORCA 的一项功能：用给定 CASSCF 态的自然轨道构造最接近该态的单一组态。这些轨道的排列顺序也适合直接输入 MDCI 程序。当然，向激发态收敛仍有困难和局限，下面两个例子将说明这一点。

例如，考虑水分子电离后阳离子的几个电子态：

首先利用 MRCI 模块生成每个态的自然轨道。为此，先对最低的三个双重态进行态平均 CASSCF，再将结果传给 MRCI 模块进行 CASCI 计算并生成自然轨道：

```orcainput
! ano-pVDZ TightSCF

%casscf  
  NEl     7   
  NOrb    6   
  NRoots  3
  Mult    2   
end

%mrci    
  TSel       0   
  TPre       0   
  DoNatOrbs  2
  Densities  5,1 
  newblock 2 * 
    NRoots 3 
    Excitations none 
    refs 
      CAS(7,6)
    end 
  end 
end

* int 1 2 
 O     0   0   0   0.000000     0.000     0.000
 H     1   0   0   1.012277     0.000     0.000
 H     1   2   0   1.012177   109.288     0.000
end
```

这将生成文件 `Basename.bm_sn.nat`，其中 `m` 为块编号（本例中 m = 0 对应双重态块），`n` 表示相应的态（n = 0,1,2）。

随后，将这些自然轨道用于非限制性 QCISD(T) 计算：

```orcainput
! ano-pVDZ TightSCF QCISD(T) MORead NoIter

%moinp "H2O+.b0_s0.nat"

* int 1 2
 O     0   0   0   0.000000     0.000     0.000
 H     1   0   0   1.012277     0.000     0.000
 H     1   2   0   1.012177   109.288     0.000
*
```

作为参照，我们还对同一体系进行 SORCI 计算：

```orcainput
! ano-pVDZ TightSCF SORCI

%casscf
  NEl     7
  NOrb    6
  NRoots  3
  Mult    2
end

* int 1 2
 O     0   0   0   0.000000     0.000     0.000
 H     1   0   0   1.012277     0.000     0.000
 H     1   2   0   1.012177   109.288     0.000
*
```

所得跃迁能如下：

```orca
      SORCI   QCISD(T) (in cm-1)
  D0      0     0.0
  D1  16269   16293
  D2  50403   50509
```

在这个例子中，单参考与多参考方法符合得很好，非限制性 QCISD(T) 能够描述这些激发双重态。采用自然轨道是引导耦合簇方程收敛到目标解的可靠途径，在许多情况下都能奏效。

(sec:modelchemistries.casscf.orbanalysis)=
```{index} CASSCF; 轨道相关分析
```

## CASSCF 轨道相关分析

完成最后一次 CASSCF 能量计算后，程序总会针对所有活性轨道输出活性空间 CI 波函数的以下两个量：
- 单轨道熵{cite}`rissler2006entropy`；
- 轨道间的相互相关{cite}`evangelista2025mutcorr`。

单轨道熵大的活性轨道与活性空间的其余部分强烈纠缠，其占据数显著偏离 0 或 2，因此对于描述静态相关十分重要。

两个活性轨道之间的相互相关若很大，说明它们强烈相关，两者均应纳入活性空间。

可以利用这两个量为活性空间计算筛选重要轨道：
- 首先在较大的活性空间中进行近似 CI 计算，例如采用 [ICE-CI](sec:modelchemistries.iceci) 或 [DMRG](sec:modelchemistries.dmrg) 方法。
- 根据所得的轨道熵和轨道间相互相关，选出较小的活性空间。

### 示例

对键被拉伸至平衡键长两倍的 N$_2$ 进行全价层 CASSCF(10,8) 计算：
```orca
! cc-pVTZ

%casscf
 NEl 10 NOrb 8
end

*xyz 0 1
 N 0. 0. 0.
 N 0. 0. 2.196
*
```
由轨道熵（图 {numref}`fig:modelchemistries.casscf.orbanalysis.entropy`）和轨道间相互相关（图 {numref}`fig:modelchemistries.casscf.orbanalysis.mutcorr`）可见，一对 $\sigma/\sigma^*$ 轨道和两对 $\pi/\pi^*$ 轨道对于描述拉伸三键的静态相关非常重要。

(fig:modelchemistries.casscf.orbanalysis.entropy)=
```{figure} ../../images/cas_orbanalyze_entropy_re2.*

在平衡键长两倍处，对 N$_2$ 进行全价层 CASSCF(10,8)/cc-pVTZ 计算所得的轨道熵。
```

(fig:modelchemistries.casscf.orbanalysis.mutcorr)=
```{figure} ../../images/cas_orbanalyze_mutcorr_re2.*

在平衡键长两倍处，对 N$_2$ 进行全价层 CASSCF(10,8)/cc-pVTZ 计算所得的轨道间相互相关。图中还列出了各轨道的自然占据数。
```

因此，CAS(6,6) 适用于 N$_2$ 势能曲线的多参考（MR）计算。

(sec:modelchemistries.casscf.densities)=
```{index} CASSCF; 密度
```
## CASSCF 密度
密度通常存储在密度容器（`.densities` 文件）中。可以用 [`orca_plot` 程序](sec:utilities.plot)列出可用密度：
```orca
orca_plot jobname.densities
```
默认保存态平均密度（'.scfp'）和态平均自旋密度（'.scfr'）。使用关键词 `!KeepDens` 可让 ORCA 保存全部已计算的密度。下面截取了包含自旋–轨道耦合的 [QD-NEVPT2 计算](sec:modelchemistries.nevpt2.qdnev)的部分输出。
```orca
---------------------
List of density names
---------------------

Index:                                                   Name of Density
------------------------------------------------------------------------
    0:                                                          cas.scfp
    1:                                                          cas.scfr
    2:                                         Tdens-CAS.mult.3.root.0.p
    3:                                         Tdens-CAS.mult.3.root.1.p
    4:                                         Tdens-CAS.mult.3.root.2.p
    5:                                         Tdens-CAS.mult.1.root.0.p
    6:                                         Tdens-CAS.mult.1.root.1.p
    7:                                         Tdens-CAS.mult.1.root.2.p
    8:                                         Tdens-CAS.mult.3.root.0.r
    9:                                         Tdens-CAS.mult.3.root.1.r
   10:                                         Tdens-CAS.mult.3.root.2.r
   11:                                         Tdens-CAS.mult.1.root.0.r
   12:                                         Tdens-CAS.mult.1.root.1.r
   13:                                         Tdens-CAS.mult.1.root.2.r
   14:                                Tdens-CAS-DPDICPT2.mult.3.root.0.r
   15:                                Tdens-CAS-DPDICPT2.mult.3.root.1.r
   16:                                Tdens-CAS-DPDICPT2.mult.3.root.2.r
   17:                                Tdens-CAS-DPDICPT2.mult.1.root.0.r
   18:                                Tdens-CAS-DPDICPT2.mult.1.root.1.r
   19:                                Tdens-CAS-DPDICPT2.mult.1.root.2.r
   20:                                         Tdens-CASQDSOCMO.root.0.p
   21:                                           Tdens-CASQDSOC.root.0.p
   22:                                       Tdens-CASPTQDSOCMO.root.0.p
   23:                                         Tdens-CASPTQDSOC.root.0.p
   24:                                Tdens-CAS-DPDICPT2QDSOCMO.root.0.p
   25:                                  Tdens-CAS-DPDICPT2QDSOC.root.0.p

```

在这里，编号 2 至 12 的密度是 CASSCF 的态特定密度，名称以 `Tdens-CAS` 标识，并以字符串给出自旋多重度、根编号及可能的不可约表示。同样，编号 13 至 19 的密度来自 QD-NEVPT2 计算，前缀为 `Tdens-CAS-DPDICPT2`；其他采用“对角化–微扰–对角化”（DPD）流程的理论也使用这一前缀。其余名称中含有 `SOC` 的密度均在[准简并微扰理论](sec:spectroscopyproperties.qdpt_magnetic_properties)框架下计算，区别在于参考波函数的处理和对角能量的选取。前缀 `Tdens-CASQDSOC` 表示常规 CASSCF 结果。采用 NEVPT2 对角能量的密度标为 `TDens-CASPTQDSOC`。最后，采用 QD-NEVPT2 修正后的参考波函数所得的密度，其名称含有 `Tdens-CAS-DPDICPT2QDSOC`。

:::{warning}
前缀中含有 `MO` 的密度是中间量，应予忽略。
:::

(sec:modelchemistries.casscf.properties)=
```{index} CASSCF; 性质
```
## CASSCF 性质

CASSCF 程序可计算紫外跃迁、圆二色（CD）光谱、自旋–轨道耦合（SOC）、自旋–自旋耦合（SSC）、Zeeman 分裂、EPR g 矩阵和 A 矩阵（后者的实现与 DCD-CAS(2) 方法{cite}`Lang2019`相同），以及磁化强度、磁化率和磁圆二色（MCD）光谱。需要注意，如果自旋密度主要源于自旋极化，则所得 A 矩阵的 Fermi 接触贡献不可靠，因为自旋极化属于动态相关效应。[CASSCF 教程](https://orcaforum.kofo.mpg.de/filebase/index.php?file/55-casscf-tutorial/)通过实例更详细地介绍了这些性质。

ORCA 通过[单光子光谱工具](sec:spectroscopyproperties.ops)计算 UV/CD 光谱。Zeeman 分裂等少数性质可用 {ref}`sec:spectroscopyproperties.casscfresp` 所述的线性响应方法获得。大多数磁性质在[准简并微扰理论](sec:spectroscopyproperties.qdpt_magnetic_properties)框架下计算，`orca_mrci` 程序也采用该框架。输入形式与关键词沿用 {numref}`sec:modelchemistries.mrci.soc` 一节中 MRCI 模块的设置。下面以 CO$^{+}$ 为例，列出计算 g 值和超精细耦合常数 A 的输入文件：

```orcainput
!TZVPP Bohrs TightSCF #TightSCF for more accurate integrals

%casscf 
  NEl  9
  NOrb 8
  NRoots 9
  Mult   2
  SwitchStep NR
  ETol 1e-7 #reset energy convergence
  rel
    DoSOC true   #spin-orbit coupling (and ZFS)
    GTensor true
    AMatrix true
    AMatrixNuc 0,1
  end
end

* xyz 1 2
 C 0 0  0.0
 O 0 0  2.3504
*
```

除了计算各 Kramers 双重态的赝自旋 1/2 A 张量外，CASSCF 模块还可以用有效哈密顿量方法计算整个最低非相对论自旋多重态的*内禀*超精细耦合 A 张量。{cite}`LangThesis`

与 MRCI 模块不同，CASSCF 模块还支持计算非零磁场下的磁化率张量。相应的关键词如下：

```orca
...
%casscf
  ...
  rel
    DoSOC true
    DoSusceptibility true
    SuscTensor_NFields 2                    # number of user-defined magnetic fields
    SuscTensor_MagFields[0] = 35000,0,0     # 1st user-defined magnetic field
    SuscTensor_MagFields[1] = 70000,0,0     # 2nd user-defined magnetic field
  end
end
```

上述输入计算两个磁场下的磁化率张量。磁场是矢量，分别为 (35000,0,0) 和 (70000,0,0)，单位为高斯。实际使用时，须用关键词 `SuscTensor_NFields` 指定自定义磁场的个数。

在 ORCA 4.0 及以前版本中，只能通过在 MRCI 模块中执行 CAS-CI 型计算获得自旋–自旋耦合。要读取已收敛的 CASSCF 轨道，可作如下设置：

```orca
!MORead NoIter AllowRHF TZVPP  TightSCF Bohrs
%moinp "convergedCASSCF.gbw"

%mrci
  ...
  TPre 0.0
  CIType mrci

  newblock 2 *
    Excitations none
    Refs CAS(9,8) end
  end

  soc
    DoSSC true # spin-spin coupling
    DoSOC true # spin-orbit coupling
    ...
  end
end
* xyz 1 2
 C 0 0  0.0
 O 0 0  2.3504
*
```

从 ORCA 4.1 起，在 CASSCF 模块的 `rel` 子块中设置 `DoSSC true` 即可直接计算自旋–自旋耦合。由于 SSC 计算仅实现了使用 RI 积分的形式，必须在 `AuxC` 位置指定辅助基组。计算性质时，引入动态相关的一种常见做法是替换准简并微扰理论所使用的能量。如果在 CASSCF 中计算了 NEVPT2 能量校正，程序会额外输出以更准确的 NEVPT2 值替换 CASSCF 能量后的结果。也可以像 MRCI 模块中所述那样，从输入文件读取这些对角能量。更详细的说明见 MRCI 性质一节。

:::{note}
-   程序默认**不输出 SOC 矩阵**！若要获得 CASSCF、NEVPT2 等理论水平下的自旋–轨道耦合矩阵元（SOCME），请将 `rel` 块中的 `PrintLevel` 至少设为 2。
:::


(sec:modelchemistries.casscf.AbInitioLFT)=
```{index} CASSCF; AILFT
```
## 单壳层和双壳层从头算配体场理论（AILFT）

从 ORCA 5.0 开始，ORCA 提供单壳层和双壳层 AILFT 模块。AILFT 最初是为单个 d 壳层或 f 壳层的配体场理论（LFT）问题开发的。{cite}`atanasov_modern_2011,lang_ailft_2020` 在 ORCA 5.0 中，通过扩大 LFT 哈密顿量的参数空间，将 AILFT 推广到了双壳层。由此可以处理所有常见的单壳层和双壳层 AILFT 问题，包括：

1.  涉及 d、f、sp、ds 和 df 壳层的价层配体场问题；

2.  涉及 sd、pd、sf 和 pf 壳层的芯层配体场问题。

（注：从 ORCA 6.1 开始，还可以把扩展活性空间计算的从头算哈密顿量投影到单壳层 AILFT 模型上。这样，无须引入新参数即可得到改进的单壳层参数。下一节将详细介绍。）

在 CASSCF 模块内，有两种方式可以请求 CAS-AILFT 计算：

1.  使用 ActOrbs xOrbs 关键词。例如，xOrbs 可取 dOrbs、fOrbs、spOrbs、psOrbs、sdOrbs、dsOrbs、sfOrbs、fsOrbs、pdOrbs、dpOrbs、pfOrbs、fpOrbs、dfOrbs、fdOrbs。

2.  使用 LFTCase 关键词，按上述单壳层或双壳层组合指定具体的配体场问题，例如 LFTCase 3d、LFTCase 4f、LFTCase 1s3d、LFTCase 2p3d 等。

注意，LFTCase 优先于 ActOrbs。如后文所述，LFTCase 还有助于简化双壳层 AILFT 的输入。

下面给出 Ni$^{2+}$ $d^8$ 离子的简单输入：

```orcainput
!NEVPT2 def2-SVP def2-SVP/C
%casscf
 NEl 8
 NOrb 5
 ActOrbs dOrbs
 Mult 3,1
 NRoots 10,15
 rel
  DoSOC true
 end
end

*xyz 2 3
Ni      0.0000000000      0.0000000000      0.0000000000
*
```

CASSCF 收敛后，程序将执行几个重要步骤并进行合理性检查，包括：

1.  纯化轨道；

2.  校正单电子积分和双电子积分的相位。

用户应检查这些步骤是否成功完成。相关输出如下：

```orca
---- THE CAS-SCF GRADIENT HAS CONVERGED ----
--- FINALIZING ORBITALS ---
---- DOING ONE FINAL ITERATION FOR PRINTING ----
--- d-orbitals (depends on the molecular axis frame)
L-Center:  0 Ni [0.000, 0.000, 0.000] 
--- The active space contains 5 d Orbitals : OK
Setting 9 active MO to AO dz2     (11)
Setting 10 active MO to AO dxz     (12)
Setting 11 active MO to AO dyz     (13)
Setting 12 active MO to AO dx2y2   (14)
Setting 13 active MO to AO dxy     (15)
--- Canonicalize Internal Space
--- Canonicalize External Space

...


=============================
AB INITIO LIGAND FIELD THEORY
d8 configuration
2 CI blocks
MOs 9 to 13
=============================

Metal/Atom center is atom 0
orbital phases =   1.0   1.0   1.0   1.0   1.0 
Metal/Atom d-orbital parts of active orbitals
Shell 7
9        10        11        12        13
dz2     :  0.848522 -0.000000  0.000000 -0.000000 -0.000000
dxz     : -0.000000  0.848522  0.000000 -0.000000  0.000000
dyz     :  0.000000  0.000000  0.848522 -0.000000 -0.000000
dx2y2   : -0.000000 -0.000000 -0.000000  0.848522  0.000000
dxy     : -0.000000  0.000000 -0.000000  0.000000  0.848522
Shell 8
9        10        11        12        13
dz2     :  0.300072  0.000000 -0.000000  0.000000  0.000000
dxz     :  0.000000  0.300072 -0.000000  0.000000 -0.000000
dyz     : -0.000000 -0.000000  0.300072  0.000000  0.000000
dx2y2   :  0.000000  0.000000  0.000000  0.300072 -0.000000
dxy     :  0.000000 -0.000000  0.000000 -0.000000  0.300072

Adjusting phases of one-electron integrals               ... done
Adjusting phases of two-electron integrals               ... done
```

随后程序将：

1.  计算从头算（AI）哈密顿量；

2.  构造参数化的 LFT 哈密顿量；

3.  执行拟合。

相关输出如下：

```orca
Calculating ab initio Hamiltonian matrices               ... 
------------------------------------------------------------
NRoots (NEVPT2) for this block = 10
NEVPT2 correction for this block is calculated
Full NEVPT2 Hamiltonian constructed
Full NEVPT2 Hamiltonian diagonalized
------------------------------------------------------------
------------------------------------------------------------
NRoots (NEVPT2) for this block = 15
NEVPT2 correction for this block is calculated
Full NEVPT2 Hamiltonian constructed
Full NEVPT2 Hamiltonian diagonalized
------------------------------------------------------------
Calculating fit matrices                                 ... done
Fitting                                                  ... done
```

接下来，程序会输出在 CASSCF 和 NEVPT2 水平拟合所得的单电子能量、Slater–Condon 参数（SCP），以及单壳层的 Racah 参数。

```orca
------------------------------
AILFT MATRIX ELEMENTS (CASSCF)
--------------------------------

Ligand field one-electron matrix VLFT (a.u.) : 
Orbital          dz2        dxz        dyz        dx2-y2     dxy
dz2         -8.111733  -0.000000  -0.000000   0.000000  -0.000000 
dxz         -0.000000  -8.111733  -0.000000  -0.000000   0.000000 
dyz         -0.000000  -0.000000  -8.111733  -0.000000   0.000000 
dx2-y2       0.000000  -0.000000  -0.000000  -8.111733  -0.000000 
dxy         -0.000000   0.000000   0.000000  -0.000000  -8.111733 

-------------------------------------------------
Slater-Condon Parameters (electronic repulsion) : 
-------------------------------------------------
F0dd(from 2el Ints)     =  0.980960738 a.u. = 26.693 eV =  215296.0 cm**-1 (fixed)
F2dd                    =  0.451725025 a.u. = 12.292 eV =   99142.2 cm**-1
F4dd                    =  0.280604669 a.u. =  7.636 eV =   61585.6 cm**-1
-------------------
Racah Parameters : 
-------------------
A(F0dd from 2el Ints)   =  0.949782441 a.u. = 25.845 eV =  208453.2 cm**-1
B                       =  0.006037419 a.u. =  0.164 eV =    1325.1 cm**-1
C                       =  0.022270212 a.u. =  0.606 eV =    4887.7 cm**-1
C/B                     =  3.689
-------------------------------------------------------------------------------

-----------------------------------------
The ligand field one electron eigenfunctions:
-----------------------------------------
Orbital Energy (eV) Energy(cm-1)  dz2       dxz       dyz     dx2-y2     dxy
1       0.000        0.0      -0.999978 -0.000164 -0.001934  0.005783 -0.002568 
2       0.000        0.0      -0.005768 -0.000269 -0.000262 -0.999967 -0.005788 
3       0.000        0.0       0.002600  0.000424  0.001046  0.005773 -0.999979 
4       0.000        0.0       0.000241 -0.999246 -0.038831  0.000280 -0.000462 
5       0.000        0.0       0.001930  0.038832 -0.999243  0.000246 -0.001022 
Ligand field orbitals were stored in ni.3d.casscf.lft.gbw

...

------------------------------
AILFT MATRIX ELEMENTS (NEVPT2)
--------------------------------

Ligand field one-electron matrix VLFT (a.u.) : 
Orbital          dz2        dxz        dyz        dx2-y2     dxy
dz2         -8.118685   0.000000   0.000000   0.000005  -0.000000 
dxz          0.000000  -8.118666  -0.000000  -0.000000   0.000000 
dyz          0.000000  -0.000000  -8.118674  -0.000000   0.000000 
dx2-y2       0.000005  -0.000000  -0.000000  -8.118676   0.000000 
dxy         -0.000000   0.000000   0.000000   0.000000  -8.118667 

-------------------------------------------------
Slater-Condon Parameters (electronic repulsion) : 
-------------------------------------------------
F2dd                    =  0.415943380 a.u. =    11.318 eV =   91289.0 cm**-1
F4dd                    =  0.259145554 a.u. =     7.052 eV =   56875.9 cm**-1
-------------------
Racah Parameters : 
-------------------
B                       =  0.005550482 a.u. =     0.151 eV =    1218.2 cm**-1
C                       =  0.020567107 a.u. =     0.560 eV =    4514.0 cm**-1
C/B                     =  3.705
-------------------------------------------------------------------------------

-----------------------------------------
The ligand field one electron eigenfunctions:
-----------------------------------------
Orbital Energy (eV) Energy(cm-1)   dz2       dxz       dyz      dx2-y2     dxy
1       0.000        0.0       -0.927589  0.002893  0.009447  0.373452 -0.003963 
2       0.000        3.0        0.337599  0.005897  0.449370  0.827017 -0.010128 
3       0.000        3.0        0.160011 -0.005672 -0.893243  0.420094  0.001383 
4       0.001        4.4        0.000644  0.105816 -0.006612 -0.009602 -0.994317 
5       0.001        4.6        0.001541  0.994348 -0.007084 -0.002573  0.105893 
Ligand field orbitals were stored in ni.3d.nevpt2.lft.gbw
```

注意：

-   在 CASSCF 水平，F0（进而包括 Racah A）由 CASSCF 双电子库仑积分计算得到。

-   在 NEVPT2 水平，F0 没有定义，因此程序不输出 F0 和 Racah A。后文将介绍利用有效 Slater 指数估算它们的方法。

-   LFT 轨道保存在 \*.lft.gbw 文件中，可用 orca_plot 处理这些文件，生成用于轨道可视化的文件。

AILFT 还提供拟合质量分析（见原始论文 {cite}`atanasov_modern_2011,lang_ailft_2020`）。

对于自由原子和离子，在 CASSCF 水平，所选 LFT 参数化方案能够精确表示从头算矩阵。因此，预期 AI–LFT 拟合的均方根（RMS）误差实际上为零。采用 NEVPT2 等方法处理电子相关时则不再如此，预期误差会稍大。

上述情况可从以下输出看出：

```orca
Calculating statistical parameters                     ... done

Reference energy AI-LFT =    -38.134150221 au
Reference energy AI     =    -38.134150221 au

------------------------------------------------
COMPARISON OF AB INITIO AND LIGAND FIELD RESULTS
------------------------------------------------

Block   1
---------
AI-Root   0: E(AI)=  0.000 eV -> LF-Root   0:   0.000 eV  S= 0.998 Delta=  -0.000 eV
AI-Root   1: E(AI)=  0.000 eV -> LF-Root   1:   0.000 eV  S= 0.981 Delta=  -0.000 eV
AI-Root   2: E(AI)=  0.000 eV -> LF-Root   2:   0.000 eV  S= 0.980 Delta=  -0.000 eV
AI-Root   3: E(AI)=  0.000 eV -> LF-Root   3:   0.000 eV  S= 0.773 Delta=   0.000 eV
AI-Root   4: E(AI)=  0.000 eV -> LF-Root   4:   0.000 eV  S= 0.774 Delta=  -0.000 eV
AI-Root   5: E(AI)=  0.000 eV -> LF-Root   5:   0.000 eV  S= 0.985 Delta=  -0.000 eV
AI-Root   6: E(AI)=  0.000 eV -> LF-Root   6:   0.000 eV  S= 0.986 Delta=  -0.000 eV
AI-Root   7: E(AI)=  2.464 eV -> LF-Root   7:   2.464 eV  S= 0.998 Delta=  -0.000 eV
AI-Root   8: E(AI)=  2.464 eV -> LF-Root   8:   2.464 eV  S= 0.998 Delta=  -0.000 eV
AI-Root   9: E(AI)=  2.464 eV -> LF-Root   9:   2.464 eV  S= 1.000 Delta=  -0.000 eV
RMS error for this block =     0.000 eV =       0.0 cm**-1 

Block   2
---------
AI-Root   0: E(AI)=  2.033 eV -> LF-Root   0:   2.033 eV  S= 1.000 Delta=  -0.000 eV
AI-Root   1: E(AI)=  2.033 eV -> LF-Root   1:   2.033 eV  S= 1.000 Delta=  -0.000 eV
AI-Root   2: E(AI)=  2.033 eV -> LF-Root   2:   2.033 eV  S= 0.903 Delta=  -0.000 eV
AI-Root   3: E(AI)=  2.033 eV -> LF-Root   3:   2.033 eV  S= 0.967 Delta=  -0.000 eV
AI-Root   4: E(AI)=  2.033 eV -> LF-Root   4:   2.033 eV  S= 0.935 Delta=  -0.000 eV
AI-Root   5: E(AI)=  3.183 eV -> LF-Root   5:   3.183 eV  S= 0.996 Delta=  -0.000 eV
AI-Root   6: E(AI)=  3.183 eV -> LF-Root   6:   3.183 eV  S= 0.999 Delta=  -0.000 eV
AI-Root   7: E(AI)=  3.183 eV -> LF-Root   7:   3.183 eV  S= 0.996 Delta=  -0.000 eV
AI-Root   8: E(AI)=  3.183 eV -> LF-Root   8:   3.183 eV  S= 0.999 Delta=  -0.000 eV
AI-Root   9: E(AI)=  3.183 eV -> LF-Root   9:   3.183 eV  S= 0.999 Delta=  -0.000 eV
AI-Root  10: E(AI)=  3.183 eV -> LF-Root  10:   3.183 eV  S= 0.995 Delta=  -0.000 eV
AI-Root  11: E(AI)=  3.183 eV -> LF-Root  11:   3.183 eV  S= 0.992 Delta=  -0.000 eV
AI-Root  12: E(AI)=  3.183 eV -> LF-Root  12:   3.183 eV  S= 0.999 Delta=  -0.000 eV
AI-Root  13: E(AI)=  3.183 eV -> LF-Root  13:   3.183 eV  S= 0.996 Delta=  -0.000 eV
AI-Root  14: E(AI)=  7.856 eV -> LF-Root  14:   7.856 eV  S= 1.000 Delta=  -0.000 eV
RMS error for this block =     0.000 eV =       0.0 cm**-1 

Total RMS error g=     0.000 eV =       0.0 cm**-1
Note: Dropped RMS error for the reference energy.

Confidence intervals (95) computed from the square root of the
diagonal elements of the covariance matrix:
H(dz2   ,dz2   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dxz   ,dz2   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dxz   ,dxz   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dyz   ,dz2   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dyz   ,dxz   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dyz   ,dyz   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dx2-y2,dz2   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dx2-y2,dxz   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dx2-y2,dyz   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dx2-y2,dx2-y2)=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dxy   ,dz2   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dxy   ,dxz   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dxy   ,dyz   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dxy   ,dx2-y2)=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
H(dxy   ,dxy   )=  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
F2dd            =  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
F4dd            =  0.000000000 a.u. =     0.000 eV =       0.0 cm**-1
Pearson's correlation coefficient =    1.000 (should be close to 1)
```

```orca
Calculating statistical parameters                     ... done

Reference energy AI-LFT =    -38.134345028 au
Reference energy AI     =    -38.134150221 au

------------------------------------------------
COMPARISON OF AB INITIO AND LIGAND FIELD RESULTS
------------------------------------------------

Block   1
---------
AI-Root   0: E(AI)= -0.000 eV -> LF-Root   0:   0.000 eV  S= 0.933 Delta=  -0.000 eV
AI-Root   1: E(AI)=  0.000 eV -> LF-Root   1:   0.000 eV  S= 0.769 Delta=  -0.000 eV
AI-Root   2: E(AI)=  0.001 eV -> LF-Root   2:   0.000 eV  S= 0.773 Delta=   0.000 eV
AI-Root   3: E(AI)=  0.001 eV -> LF-Root   3:   0.000 eV  S= 0.742 Delta=   0.001 eV
AI-Root   4: E(AI)=  0.002 eV -> LF-Root   4:   0.000 eV  S= 0.750 Delta=   0.001 eV
AI-Root   5: E(AI)=  0.003 eV -> LF-Root   5:   0.001 eV  S= 0.931 Delta=   0.002 eV
AI-Root   6: E(AI)=  0.003 eV -> LF-Root   6:   0.001 eV  S= 0.998 Delta=   0.003 eV
AI-Root   7: E(AI)=  2.195 eV -> LF-Root   7:   2.266 eV  S= 1.000 Delta=  -0.070 eV
AI-Root   8: E(AI)=  2.195 eV -> LF-Root   8:   2.266 eV  S= 0.998 Delta=  -0.070 eV
AI-Root   9: E(AI)=  2.195 eV -> LF-Root   9:   2.266 eV  S= 0.998 Delta=  -0.070 eV
RMS error for this block =     0.039 eV =     311.1 cm**-1 

Block   2
---------
AI-Root   0: E(AI)=  1.812 eV -> LF-Root   0:  1.875 eV  S= 0.825 Delta=  -0.063 eV
AI-Root   1: E(AI)=  1.812 eV -> LF-Root   1:  1.875 eV  S= 0.938 Delta=  -0.063 eV
AI-Root   2: E(AI)=  1.812 eV -> LF-Root   2:  1.875 eV  S= 1.000 Delta=  -0.063 eV
AI-Root   3: E(AI)=  1.812 eV -> LF-Root   3:  1.875 eV  S= 1.000 Delta=  -0.063 eV
AI-Root   4: E(AI)=  1.812 eV -> LF-Root   4:  1.875 eV  S= 0.773 Delta=  -0.063 eV
AI-Root   5: E(AI)=  2.987 eV -> LF-Root   5:  2.932 eV  S= 0.955 Delta=   0.056 eV
AI-Root   6: E(AI)=  2.987 eV -> LF-Root   6:  2.932 eV  S= 0.910 Delta=   0.055 eV
AI-Root   7: E(AI)=  2.988 eV -> LF-Root   7:  2.932 eV  S= 0.874 Delta=   0.056 eV
AI-Root   8: E(AI)=  2.988 eV -> LF-Root   8:  2.932 eV  S= 0.792 Delta=   0.056 eV
AI-Root   9: E(AI)=  2.988 eV -> LF-Root   9:  2.932 eV  S= 0.796 Delta=   0.056 eV
AI-Root  10: E(AI)=  2.988 eV -> LF-Root  10:  2.932 eV  S= 0.808 Delta=   0.056 eV
AI-Root  11: E(AI)=  2.988 eV -> LF-Root  11:  2.932 eV  S= 0.971 Delta=   0.056 eV
AI-Root  12: E(AI)=  2.988 eV -> LF-Root  12:  2.932 eV  S= 0.994 Delta=   0.056 eV
AI-Root  13: E(AI)=  2.989 eV -> LF-Root  13:  2.932 eV  S= 0.994 Delta=   0.057 eV
AI-Root  14: E(AI)=  7.122 eV -> LF-Root  14:  7.241 eV  S= 1.000 Delta=  -0.119 eV
RMS error for this block =     0.064 eV =     519.6 cm**-1 

Total RMS error g=     0.057 eV =     457.2 cm**-1
Note: Dropped RMS error for the reference energy.

Confidence intervals (95) computed from the square root of the
diagonal elements of the covariance matrix:
H(dz2   ,dz2   )=  0.000523387 a.u. =     0.014 eV =     114.9 cm**-1
H(dxz   ,dz2   )=  0.000393965 a.u. =     0.011 eV =      86.5 cm**-1
H(dxz   ,dxz   )=  0.000523387 a.u. =     0.014 eV =     114.9 cm**-1
H(dyz   ,dz2   )=  0.000393965 a.u. =     0.011 eV =      86.5 cm**-1
H(dyz   ,dxz   )=  0.000393965 a.u. =     0.011 eV =      86.5 cm**-1
H(dyz   ,dyz   )=  0.000523387 a.u. =     0.014 eV =     114.9 cm**-1
H(dx2-y2,dz2   )=  0.000393965 a.u. =     0.011 eV =      86.5 cm**-1
H(dx2-y2,dxz   )=  0.000393965 a.u. =     0.011 eV =      86.5 cm**-1
H(dx2-y2,dyz   )=  0.000393965 a.u. =     0.011 eV =      86.5 cm**-1
H(dx2-y2,dx2-y2)=  0.000523387 a.u. =     0.014 eV =     114.9 cm**-1
H(dxy   ,dz2   )=  0.000393965 a.u. =     0.011 eV =      86.5 cm**-1
H(dxy   ,dxz   )=  0.000393965 a.u. =     0.011 eV =      86.5 cm**-1
H(dxy   ,dyz   )=  0.000393965 a.u. =     0.011 eV =      86.5 cm**-1
H(dxy   ,dx2-y2)=  0.000393965 a.u. =     0.011 eV =      86.5 cm**-1
H(dxy   ,dxy   )=  0.000523387 a.u. =     0.014 eV =     114.9 cm**-1
F2dd            =  0.002351095 a.u. =     0.064 eV =     516.0 cm**-1
F4dd            =  0.003038264 a.u. =     0.083 eV =     666.8 cm**-1
Pearson's correlation coefficient =    1.000 (should be close to 1)
```

对于更专门的任务，程序提供了若干功能，以便更细致地控制 AILFT 的输入和输出：

-   若希望跳过轨道优化或读入之前计算的轨道，可采用以下两种方式：

    1.  在简单输入行中使用 !NoIter 关键词；

    2.  在 ailft 块中使用 AILFT_SkipOrbOpt（见下例）。

-   在 ailft 块中设置 AILFT_EffectiveSlaterExponents true，可根据单 ζ Slater 指数估算 Slater–Condon 参数 F0 或 Racah A。

-   以上估算需要主量子数，可用下列两种方式指定：

    1.  在 ailft 块中使用 AILFT_PQN x（3d 壳层取 x=3）；

    2.  使用 LFTCase x（例如 LFTCase 3d，此时可省略 ActOrbs dOrbs）。

下面仍以 Ni$^{2+}$ $d^8$ 离子为例，说明如何使用这些设置：

```orcainput
!NoIter NEVPT2 def2-SVP def2-SVP/C

%casscf
 NEl 8
 NOrb 5
 LFTCase 3d
 Mult 3,1
 NRoots 10,15
 ailft
  #AILFT_SkipOrbOpt true (An alternative to NoIter)
  #AILFT_PQNs 3 (Works together with ActOrbs dOrbs as an alternative to LFTCase 3d)
  AILFT_SlaterExponents true
 end
 rel
  DoSOC true
 end
end

*xyz 2 3
Ni      0.0000000000      0.0000000000      0.0000000000
*
```

运行上述输入后，程序将输出在 CASSCF 和 NEVPT2 水平拟合的单电子能量、Slater–Condon 参数，以及单壳层的 Racah 参数。其中还包括 F0 和 Racah A 的估计值：先用拟合所得的 Slater–Condon 参数 F2dd 求出单 ζ 有效 Slater 指数，再进行估算。

```orca
------------------------------
AILFT MATRIX ELEMENTS (CASSCF)
--------------------------------

Ligand field one-electron matrix VLFT (a.u.) : 
Orbital          dz2        dxz        dyz        dx2-y2     dxy
dz2         -7.974440   0.000000  -0.000000   0.000000  -0.000000 
dxz          0.000000  -7.974440  -0.000000  -0.000000   0.000000 
dyz         -0.000000  -0.000000  -7.974440  -0.000000   0.000000 
dx2-y2       0.000000  -0.000000  -0.000000  -7.974440   0.000000 
dxy         -0.000000   0.000000   0.000000   0.000000  -7.974440 

-------------------------------------------------
Slater-Condon Parameters (electronic repulsion) : 
-------------------------------------------------
-------------------------------------------------------------------------------
Computed Single Zeta Slater Effective Exponents                         ...
-------------------------------------------------------------------------------
kd(SZ)(from F2dd)       =  3.134434893 a.u.
-------------------------------------------------------------------------------
Computed F0s from Single Zeta Slater Effective Exponents                ...
-------------------------------------------------------------------------------
F0dd(from F2dd kd(SZ))  =  0.809116820 a.u. =    22.017 eV =  177580.6 cm**-1
F2dd                    =  0.427107567 a.u. =    11.622 eV =   93739.3 cm**-1
F4dd                    =  0.264174069 a.u. =     7.189 eV =   57979.5 cm**-1
-------------------------------------------------------------------------------
-------------------
Racah Parameters : 
-------------------
A(from F2dd kd(SZ))     =  0.779764145 a.u. =    21.218 eV =  171138.4 cm**-1
B                       =  0.005721310 a.u. =     0.156 eV =    1255.7 cm**-1
C                       =  0.020966196 a.u. =     0.571 eV =    4601.5 cm**-1
C/B                     =  3.665
-------------------------------------------------------------------------------

-----------------------------------------
The ligand field one electron eigenfunctions:
-----------------------------------------
Orbital Energy (eV) Energy(cm-1)   dz2      dxz       dyz      dx2-y2     dxy
1       0.000        0.0       -0.999981  0.000787 -0.001735  0.004390 -0.003810 
2       0.000        0.0        0.003811  0.000493  0.000955  0.000497 -0.999992 
3       0.000        0.0        0.004388  0.000169  0.000080  0.999990  0.000514 
4       0.000        0.0       -0.000750 -0.999810 -0.019460  0.000174 -0.000514 
5       0.000        0.0       -0.001754 -0.019459  0.999809 -0.000069  0.000939 
Ligand field orbitals were stored in ni.3d.casscf.lft.gbw

...

------------------------------
AILFT MATRIX ELEMENTS (NEVPT2)
--------------------------------

Ligand field one-electron matrix VLFT (a.u.) : 
Orbital          dz2        dxz        dyz        dx2-y2     dxy
dz2         -7.974812  -0.000000  -0.000000   0.000002  -0.000000 
dxz         -0.000000  -7.974860   0.000000   0.000000   0.000000 
dyz         -0.000000   0.000000  -7.974856  -0.000000   0.000000 
dx2-y2       0.000002   0.000000  -0.000000  -7.974837   0.000000 
dxy         -0.000000   0.000000   0.000000   0.000000  -7.974837 

-------------------------------------------------
Slater-Condon Parameters (electronic repulsion) : 
-------------------------------------------------
-------------------------------------------------------------------------------
Computed Single Zeta Slater Effective Exponents                         ...
-------------------------------------------------------------------------------
kd(SZ)(from F2dd)       =  3.126330433 a.u.
-------------------------------------------------------------------------------
Computed F0s from Single Zeta Slater Effective Exponents                ...
-------------------------------------------------------------------------------
F0dd(from F2dd kd(SZ))  =  0.807024751 a.u. =    21.960 eV =  177121.5 cm**-1
F2dd                    =  0.426003229 a.u. =    11.592 eV =   93496.9 cm**-1
F4dd                    =  0.262001371 a.u. =     7.129 eV =   57502.7 cm**-1
-------------------------------------------------------------------------------
-------------------
Racah Parameters : 
-------------------
A(from F2dd kd(SZ))     =  0.777913487 a.u. =    21.168 eV =  170732.3 cm**-1
B                       =  0.005723406 a.u. =     0.156 eV =    1256.1 cm**-1
C                       =  0.020793760 a.u. =     0.566 eV =    4563.7 cm**-1
C/B                     =  3.633
-------------------------------------------------------------------------------

-----------------------------------------
The ligand field one electron eigenfunctions:
-----------------------------------------
Orbital  Energy (eV)  Energy(cm-1)   dz2       dxz       dyz     dx2-y2     dxy
1        0.000        0.0        -0.000608 -0.999795  0.017518  0.010019  0.001244 
2        0.000        0.9         0.000003 -0.017532 -0.999696 -0.003661  0.016920 
3        0.001        4.9         0.065092 -0.009854  0.004898 -0.995782  0.063719 
4        0.001        5.0        -0.004126  0.002173  0.016617  0.063640  0.997824 
5        0.001       10.5         0.997871  0.000042 -0.000237  0.065225 -0.000030 
Ligand field orbitals were stored in ni.3d.nevpt2.lft.gbw
```

在单 d 壳层或单 f 壳层 AILFT 中，也可只处理高自旋态。不过，这并非对所有情形都可行，因为只取高自旋态可能使若干 Slater–Condon 参数无法确定。AILFT 会在开始时检查是否出现这种情况，并输出警告。

例如，对于 Fe$^{2+}$ $d^6$ 离子，若采用以下输入：

```orcainput
!NoIter def2-SVP def2-SVP/C


%casscf
 NEl 6
 NOrb 5
 Mult 5
 NRoots 5
 LFTCase 3d
end

*xyz 2 3
Fe      0.0000000000      0.0000000000      0.0000000000
*
```

计算开始时会输出以下警告：

```orca
WARNING: In AILFT F2dd remains undefined when considering only the HS Multiplicity block
Be Careful with the results!
TIP:     If possible use in addition a LS Multiplicity Block
```

通过对有效自旋–轨道耦合常数 $\zeta$ 进行参数化，可以引入自旋–轨道耦合（SOC）效应。只要在 CASSCF 的 rel 块中请求了 SOC，每次 AILFT 计算结束时，程序就会计算所指定壳层的有效 SOC 常数 $\zeta$。

因此，上述示例会给出：

```orca
----------------------------------------------
SPIN ORBIT COUPLING (based on CASSCF orbitals)
----------------------------------------------

AI-SOC-X integrals (cm-1)
0          1          2          3          4    
0       0.000000   0.000000 1078.568273  -0.000000  -0.000000
1      -0.000000   0.000000  -0.000000  -0.000000 622.711683
2     -1078.568273   0.000000   0.000000 -622.711683   0.000000
3       0.000000   0.000000 622.711683   0.000000  -0.000000
4       0.000000 -622.711683  -0.000000   0.000000   0.000000
AI-SOC-Y integrals (cm-1)
0          1          2          3          4    
0      -0.000000 -1078.568273  -0.000000   0.000000   0.000000
1     1078.568273   0.000000  -0.000000 -622.711683  -0.000000
2       0.000000   0.000000   0.000000  -0.000000 -622.711683
3      -0.000000 622.711683   0.000000   0.000000  -0.000000
4      -0.000000   0.000000 622.711683   0.000000   0.000000
AI-SOC-Z integrals (cm-1)
0          1          2          3          4    
0       0.000000  -0.000000   0.000000  -0.000000   0.000000
1       0.000000  -0.000000 -622.711683  -0.000000   0.000000
2      -0.000000 622.711683   0.000000  -0.000000  -0.000000
3       0.000000   0.000000   0.000000  -0.000000 -1245.423365
4      -0.000000  -0.000000   0.000000 1245.423365   0.000000

Fit to the SOC matrix elements
a = 15.000000
b =     1.158 eV =    9340.7 cm**-1
SOC constant zeta =     0.077 eV =     622.7 cm**-1


LF-SOC-X integrals (cm-1)
0          1          2          3          4    
0       0.000000  -0.000000 1078.568273  -0.000000  -0.000000
1       0.000000   0.000000  -0.000000  -0.000000 622.711683
2     -1078.568273   0.000000   0.000000 -622.711683  -0.000000
3       0.000000   0.000000 622.711683   0.000000  -0.000000
4       0.000000 -622.711683   0.000000   0.000000   0.000000
LF-SOC-Y integrals (cm-1)
0          1          2          3          4    
0       0.000000 -1078.568273  -0.000000  -0.000000  -0.000000
1     1078.568273   0.000000  -0.000000 -622.711683  -0.000000
2       0.000000   0.000000   0.000000  -0.000000 -622.711683
3       0.000000 622.711683   0.000000   0.000000  -0.000000
4       0.000000   0.000000 622.711683   0.000000   0.000000
LF-SOC-Z integrals (cm-1)
0          1          2          3          4    
0       0.000000  -0.000000  -0.000000  -0.000000  -0.000000
1       0.000000   0.000000 -622.711683  -0.000000  -0.000000
2       0.000000 622.711683   0.000000  -0.000000  -0.000000
3       0.000000   0.000000   0.000000   0.000000 -1245.423365
4       0.000000   0.000000   0.000000 1245.423365   0.000000

RMS error of nonzero matrix elements =    0.0 cm**-1


-----SOC-CONSTANTS-----
---All Values in cm-1---
ZETA_D = 622.71 
------------------------
```

从 ORCA 5.0 开始，除了 CASSCF 和 NEVPT2，AILFT 还支持 DCDCAS(2) 和厄米型 QD-NEVPT2 从头算哈密顿量。DCDCAS(2) 的输入示例如下：

```orcainput
!def2-SVP def2-SVP/C

%casscf
 NEl 8
 NOrb 5
 ActOrbs dorbs
 Mult 3,1
 NRoots 10,15
 DCDCAS true
 CorrOrder 2
 rel
  DoSOC true
 end
end

*xyz 2 3
Ni      0.0000000000      0.0000000000      0.0000000000
*
```

厄米型 QD-NEVPT2 的输入如下：

```orcainput
!def2-SVP def2-SVP/C

%casscf
 NEl 8
 NOrb 5
 ActOrbs dOrbs
 Mult 3,1
 NRoots 10,15
 PTMethod  SC_NEVPT2
 PTSettings
   QDType QD_VanVleck
 end
 rel
  DoSOC true
 end
end

*xyz 2 3
Ni      0.0000000000      0.0000000000      0.0000000000
*
```

运行上述输入后，程序会分别处理 DCDCAS(2) 和厄米型 QD-NEVPT2 哈密顿量：

```orca
Calculating ab initio Hamiltonian matrices               ... 
------------------------------------------------------------
DCDCAS correction for this block/order is calculated
DCDCAS Hamiltonian of block = 0 and order =  0 is passed
DCDCAS Hamiltonian diagonalized 
------------------------------------------------------------  
------------------------------------------------------------
DCDCAS correction for this block/order is calculated
DCDCAS Hamiltonian of block = 0 and order =  1 is passed
DCDCAS Hamiltonian diagonalized 
------------------------------------------------------------  
------------------------------------------------------------
DCDCAS correction for this block/order is calculated
DCDCAS Hamiltonian of block = 0 and order =  2 is passed
DCDCAS Hamiltonian diagonalized 
------------------------------------------------------------  
------------------------------------------------------------
DCDCAS correction for this block/order is calculated
DCDCAS Hamiltonian of block = 1 and order =  0 is passed
DCDCAS Hamiltonian diagonalized 
------------------------------------------------------------  
------------------------------------------------------------
DCDCAS correction for this block/order is calculated
DCDCAS Hamiltonian of block = 1 and order =  1 is passed
DCDCAS Hamiltonian diagonalized 
------------------------------------------------------------  
------------------------------------------------------------
DCDCAS correction for this block/order is calculated
DCDCAS Hamiltonian of block = 1 and order =  2 is passed
DCDCAS Hamiltonian diagonalized 
------------------------------------------------------------  

...

Calculating ab initio Hamiltonian matrices               ... 
------------------------------------------------------------
Hermitian QD-NEVPT2 correction for this block is calculated
Hermitian QD-NEVPT2 Hamiltonian of block = 0 is passed
Hermitian QD-NEVPT2 Hamiltonian diagonalized 
------------------------------------------------------------  
------------------------------------------------------------
Hermitian QD-NEVPT2 correction for this block is calculated
Hermitian QD-NEVPT2 Hamiltonian of block = 1 is passed
Hermitian QD-NEVPT2 Hamiltonian diagonalized 
------------------------------------------------------------
```

请注意，对于 NEVPT2 和厄米型 QD-NEVPT2，AILFT 要求激发空间完全饱和。如果请求的根数少于所需数目，程序将跳过 AILFT 分析。CASSCF 和 DCDCAS(2) 没有这一限制，激发空间未完全饱和时仍可执行 AILFT。

```orca
Calculating ab initio Hamiltonian matrices               ... 
WARNING: Number of NEVPT2 roots for block 0 (5) is not equal to the number of CASCI CSFs (10)!
Skipping AILFT analysis with NEVPT2 energies!

WARNING: Number of NEVPT2 roots for block 1 (2) is not equal to the number of CASCI CSFs (15)!
Skipping AILFT analysis with NEVPT2 energies!
```

也可以用类似方式请求双壳层 AILFT 计算。

建议按以下步骤进行：

-   第一步，用 SA-CASSCF 优化价层活性轨道。例如，对于涉及芯层的 1s3d 或 2p3d AILFT 计算，优化 3d 分子轨道；对于 4f5d AILFT 计算，优化 f 分子轨道。

-   第二步，将相关芯轨道或虚轨道旋转到活性空间内，纳入所涉及的全部激发和自旋多重度，使激发空间饱和，再求解选定的 CASCI/AILFT 问题。

-   在多数情况下，纳入两个多重度（高自旋多重度及其相邻的较低多重度）的激发空间，就足以成功拟合参数。

请注意，双壳层 AILFT 采用按壳层角动量自下而上进行的两步拟合流程：

1.  首先在条件允许时进行壳层内拟合；

2.  随后导出相应的有效 Slater 指数；

3.  最后进行壳层间拟合，并输出全部计算或拟合得到的参数。

因此：

-   双壳层 AILFT 默认始终启用有效 Slater 指数的计算；

-   最好用 LFTCase 关键词指定所需的 LFT 问题（例如 LFTCase 1s3d）。

以 Ni$^{2+}$ $d^8$ 离子的 1s3d 配体场问题为例，输入如下：

```orca
!NoIter NEVPT2 def2-SVP def2-SVP/C
 
%method
 FrozenCore FC_None
end
 
%scf
 rotate
  {0,8,90}
 end
end
 
%casscf
 NEl 10
 NOrb 6
 Mult 3,1
 NRoots 100,100 
 LFTCase 1s3d
 rel
  DoSOC true
 end
end
 
 
*xyz 2 3
Ni      0.0000000000      0.0000000000      0.0000000000
*
```

与单壳层 AILFT 一样，双壳层 AILFT 首先进行合理性检查：

```orca
---- THE CAS-SCF GRADIENT HAS CONVERGED ----
--- FINALIZING ORBITALS ---
---- DOING ONE FINAL ITERATION FOR PRINTING ----
--- sd-orbitals (depends on the molecular axis frame)
L-Center:  0 Ni [0.000, 0.000, 0.000] 
L-Center:  0 Ni Active Orbital 0 is the s orbital ; l = 0 ; active shell = 0 
L-Center:  0 Ni Active Orbital 1 is one d orbital ; l = 2 ; active shell = 7 
L-Center:  0 Ni Active Orbital 2 is one d orbital ; l = 2 ; active shell = 7 
L-Center:  0 Ni Active Orbital 3 is one d orbital ; l = 2 ; active shell = 7 
L-Center:  0 Ni Active Orbital 4 is one d orbital ; l = 2 ; active shell = 7 
L-Center:  0 Ni Active Orbital 5 is one d orbital ; l = 2 ; active shell = 7 
--- The active space contains 1 s orbitals and 5 d orbitals : OK
Setting 8 active MO to AO s       (0)
Setting 9 active MO to AO dz2     (11)
Setting 10 active MO to AO dxz     (12)
Setting 11 active MO to AO dyz     (13)
Setting 12 active MO to AO dx2y2   (14)
Setting 13 active MO to AO dxy     (15)
--- Canonicalize Internal Space
--- Canonicalize External Space
```

随后构造 AI 和 LFT 哈密顿量，并分别在 CASSCF 和 NEVPT2 水平拟合 LFT 参数：

```orca
------------------------------
AILFT MATRIX ELEMENTS (CASSCF)
--------------------------------

Ligand field one-electron matrix VLFT (a.u.) with V(0,0) fixed : 
0          1          2          3          4          5    
0     -334.652557  -0.000000   0.000000  -0.000000  -0.000000  -0.000000
1      -0.000000 -10.085777   0.000000   0.000000  -0.000000  -0.000000
2       0.000000   0.000000 -10.085777  -0.000000  -0.000000  -0.000000
3      -0.000000   0.000000  -0.000000 -10.085777   0.000000   0.000000
4      -0.000000  -0.000000  -0.000000   0.000000 -10.085777  -0.000000
5      -0.000000  -0.000000  -0.000000   0.000000  -0.000000 -10.085777

-------------------------------------------------
Slater-Condon Parameters (electronic repulsion) : 
-------------------------------------------------
F0ss            = 17.137989284 a.u. =   466.348 eV = 3761353.9 cm**-1
F0dd            =  0.809116820 a.u. =    22.017 eV =  177580.6 cm**-1
F2dd            =  0.427107567 a.u. =    11.622 eV =   93739.3 cm**-1
F4dd            =  0.278548413 a.u. =     7.580 eV =   61134.3 cm**-1
F0sd            =  1.285327742 a.u. =    34.976 eV =  282096.8 cm**-1
G2sd            =  0.001928559 a.u. =     0.052 eV =     423.3 cm**-1
R2sddd          =  0.003748289 a.u. =     0.102 eV =     822.7 cm**-1

-----------------------------------------
The ligand field one electron eigenfunctions:
-----------------------------------------
Orbital Energy (eV) Energy(cm-1)    s        dz2        dxz       dyz     dx2-y2      dxz
1          0.000        0.0     -1.000000 -0.000000  0.000000 -0.000000 -0.000000  0.000000
2       8831.911  71234174.2     0.000000 -0.006282  0.006583 -0.271975  0.962261  0.000000
3       8831.911  71234174.2     0.000000  0.000000  0.000000  0.000000  0.000000  1.000000
4       8831.911  71234174.2     0.000000 -0.075508 -0.016185 -0.959327 -0.271528  0.000000
5       8831.911  71234174.2    -0.000000  0.071391 -0.997365  0.008467  0.009682  0.000000
6       8831.911  71234174.2    -0.000000  0.994566  0.070404 -0.075159 -0.015232 -0.000000
Ligand field orbitals were stored ni.1s3d.casscf.lft.gbw

...

------------------------------
AILFT MATRIX ELEMENTS (NEVPT2)
--------------------------------

Ligand field one-electron matrix VLFT (a.u.) with V(0,0) fixed : 
0          1          2          3          4          5    
0     -334.652557  -0.000000   0.000000   0.000000   0.000000   0.000000
1      -0.000000 -10.298799   0.000008   0.000006  -0.000002  -0.000002
2       0.000000   0.000008 -10.293700  -0.000042  -0.000008  -0.000006
3       0.000000   0.000006  -0.000042 -10.293839  -0.000001   0.000008
4       0.000000  -0.000002  -0.000008  -0.000001 -10.293927  -0.000033
5       0.000000  -0.000002  -0.000006   0.000008  -0.000033 -10.293511

-------------------------------------------------
Slater-Condon Parameters (electronic repulsion) : 
-------------------------------------------------
F0ss            = 16.677683435 a.u. =   453.823 eV = 3660328.4 cm**-1
F0dd            =  0.806859685 a.u. =    21.956 eV =  177085.2 cm**-1
F2dd            =  0.425916096 a.u. =    11.590 eV =   93477.8 cm**-1
F4dd            =  0.277771367 a.u. =     7.559 eV =   60963.8 cm**-1
F0sd            =  1.424742585 a.u. =    38.769 eV =  312694.9 cm**-1
G2sd            =  0.025339297 a.u. =     0.690 eV =    5561.3 cm**-1
R2sddd          =  0.003739506 a.u. =     0.102 eV =     820.7 cm**-1

-----------------------------------------
The ligand field one electron eigenfunctions:
-----------------------------------------
Orbital Energy (eV) Energy(cm-1)    s          dz2      dxz      dyz     dx2-y2      dxz
1         0.000        0.0       1.000000  0.000000 -0.000000 -0.000000 -0.000000 -0.000000
2      8826.114  71187421.2     -0.000000  0.999998 -0.001607 -0.001229  0.000405  0.000329
3      8826.247  71188489.9     -0.000000  0.000330 -0.040203 -0.027545 -0.995773 -0.077852
4      8826.249  71188507.4     -0.000000  0.001631  0.264542  0.963492 -0.035726 -0.020544
5      8826.254  71188542.9      0.000000 -0.001223 -0.962932  0.264866  0.034492 -0.037635
6      8826.258  71188582.5      0.000000 -0.000317 -0.034070  0.027728 -0.077265  0.996042
Ligand field orbitals were stored in ni.1s3d.nevpt2.lft.gbw
```

如前所述，双壳层 AILFT 也要求激发空间饱和。通常只需对两个多重度各指定一个足够大的根数（例如上例中分别请求 100 个单重态和 100 个三重态），程序会自动确定确切的根数。

```orca
Multiplicity                      ...    3
#(Configurations)                 ...   15
#(CSFs)                           ...   15
#(Roots)                          ...  100
WARNING (ORCA_CASSCF): NRoots > NCSFs. Adjusting to maximum number of roots. Please check the output carefully!
#(Roots)                          ...   15
ROOT=0 WEIGHT=    0.033333
ROOT=1 WEIGHT=    0.033333
ROOT=2 WEIGHT=    0.033333
ROOT=3 WEIGHT=    0.033333
ROOT=4 WEIGHT=    0.033333
ROOT=5 WEIGHT=    0.033333
ROOT=6 WEIGHT=    0.033333
ROOT=7 WEIGHT=    0.033333
ROOT=8 WEIGHT=    0.033333
ROOT=9 WEIGHT=    0.033333
ROOT=10 WEIGHT=    0.033333
ROOT=11 WEIGHT=    0.033333
ROOT=12 WEIGHT=    0.033333
ROOT=13 WEIGHT=    0.033333
ROOT=14 WEIGHT=    0.033333

BLOCK  2 WEIGHT=   0.5000
Multiplicity                      ...    1
#(Configurations)                 ...   21
#(CSFs)                           ...   21
#(Roots)                          ...  100
WARNING (ORCA_CASSCF): NRoots > NCSFs. Adjusting to maximum number of roots. Please check the output carefully!
#(Roots)                          ...   21
ROOT=0 WEIGHT=    0.023810
ROOT=1 WEIGHT=    0.023810
ROOT=2 WEIGHT=    0.023810
ROOT=3 WEIGHT=    0.023810
ROOT=4 WEIGHT=    0.023810
ROOT=5 WEIGHT=    0.023810
ROOT=6 WEIGHT=    0.023810
ROOT=7 WEIGHT=    0.023810
ROOT=8 WEIGHT=    0.023810
ROOT=9 WEIGHT=    0.023810
ROOT=10 WEIGHT=    0.023810
ROOT=11 WEIGHT=    0.023810
ROOT=12 WEIGHT=    0.023810
ROOT=13 WEIGHT=    0.023810
ROOT=14 WEIGHT=    0.023810
ROOT=15 WEIGHT=    0.023810
ROOT=16 WEIGHT=    0.023810
ROOT=17 WEIGHT=    0.023810
ROOT=18 WEIGHT=    0.023810
ROOT=19 WEIGHT=    0.023810
ROOT=20 WEIGHT=    0.023810
```

然而，NEVPT2 型计算需要处理的态数往往相当大。这时需要基于受限活性空间（RAS）缩减哈密顿量。实际上，从给体壳层出发，最多考虑到双激发，就足以确定所有 LFT 参数。

以 Fe$^{2+}$ $d^6$ 离子的 2p3d 情形为例。要使活性空间饱和，需考虑 70 个三重态和 378 个单重态。若将活性空间限制为从 2p 壳层出发的至多双激发，则得到 65 个五重态和 330 个三重态。可在 ailft 块中请求缩减哈密顿量：

```orca
ailft
 AILFT_Dimension 2 # Up to double excitations from the donor shell
                 Other options:
                 1   Up to single excitations from the donor shell
                 0   No excitations from the donor shell
end
```

相应输入可写为：

```orca
!NoIter MOREAD DKH2 DKH-def2-TZVP def2-TZVP/C NEVPT2

%moinp "fe.3d.gbw"

%pal
 NProcs 16
end

%method
 FrozenCore FC_None
end

%scf
 rotate
  {2,6,90}
  {3,7,90}
  {4,8,90}
 end
end

%casscf
 NEl 12
 NOrb 8
 Mult 5,3
 NRoots 65,330
 LFTCase 2p3d
 ailft
  AILFT_Dimension 2
 end
 rel
  DoSOC true
  GTensor false
  DoDTensor false
 end
end

*xyz 2 5
Fe      0.0000000000      0.0000000000      0.0000000000
*
```

在运行上述计算之前，请注意：

-   已在 3d 活性空间中对 Fe 的价态进行初步 SA-CASSCF 计算，此处读入所得轨道（fe.3d.gbw）。

-   已关闭 g 张量和 D 张量计算。如果不需要磁性分析，建议如此设置。

-   目标是芯层光谱，因此已关闭冻结芯近似。

在 NEVPT2 部分，程序将构造缩减后的 AI 和 LFT 哈密顿量：

```orca
Calculating  ab initio Hamiltonian matrices              ... 
------------------------------------------------------------
NRoots (NEVPT2) for this block = 65
NEVPT2 correction for this block is calculated
Full NEVPT2 Hamiltonian constructed
Full NEVPT2 Hamiltonian diagonalized
------------------------------------------------------------
------------------------------------------------------------
NRoots (NEVPT2) for this block = 330
NEVPT2 correction for this block is calculated
Full NEVPT2 Hamiltonian constructed
Full NEVPT2 Hamiltonian diagonalized
------------------------------------------------------------
```

因此，CASSCF 和 NEVPT2 的 LFT 参数均在所指定的缩减基中确定：

```orca
------------------------------
AILFT MATRIX ELEMENTS (CASSCF)
--------------------------------

-------------------------------------------------
Slater-Condon Parameters (electronic repulsion) : 
-------------------------------------------------
F0pp            =  3.889665545 a.u. =   105.843 eV =  853682.9 cm**-1
F2pp            =  1.832901835 a.u. =    49.876 eV =  402275.5 cm**-1
F0dd            =  0.767706319 a.u. =    20.890 eV =  168492.1 cm**-1
F2dd            =  0.405248254 a.u. =    11.027 eV =   88941.7 cm**-1
F4dd            =  0.264292339 a.u. =     7.192 eV =   58005.5 cm**-1
F0pd            =  1.174187892 a.u. =    31.951 eV =  257704.5 cm**-1
F2pd            =  0.220959621 a.u. =     6.013 eV =   48495.0 cm**-1
G1pd            =  0.157243007 a.u. =     4.279 eV =   34510.9 cm**-1
G3pd            =  0.089473762 a.u. =     2.435 eV =   19637.2 cm**-1

...

------------------------------
AILFT MATRIX ELEMENTS (NEVPT2)
--------------------------------

-------------------------------------------------
Slater-Condon Parameters (electronic repulsion) : 
-------------------------------------------------
F0pp            =  3.527444471 a.u. =    95.987 eV =  774184.6 cm**-1
F2pp            =  1.906123325 a.u. =    51.868 eV =  418345.7 cm**-1
F0dd            =  0.808248242 a.u. =    21.994 eV =  177390.0 cm**-1
F2dd            =  0.426649072 a.u. =    11.610 eV =   93638.6 cm**-1
F4dd            =  0.278249395 a.u. =     7.572 eV =   61068.7 cm**-1
F0pd            =  1.657417509 a.u. =    45.101 eV =  363761.1 cm**-1
F2pd            =  0.198646995 a.u. =     5.405 eV =   43598.0 cm**-1
G1pd            =  0.206111579 a.u. =     5.609 eV =   45236.3 cm**-1
G3pd            =  0.128174221 a.u. =     3.488 eV =   28131.0 cm**-1

...
```

在上述示例中纳入 SOC 后，程序将分别计算 p 壳层和 d 壳层的有效 SOC 常数 $\zeta$：

```orca
-----SOC-CONSTANTS-----
---All Values in cm-1---
ZETA_P = 65018.19 
ZETA_D = 453.53 
------------------------
```

单壳层 AILFT，尤其是双壳层 AILFT 的一项重要功能，是与独立的多重态程序 orca_lft 相连。每次成功完成 AILFT 计算后，都会自动生成相应的 orca_lft 输入。

例如，上述 Fe$^{2+}$ $d^6$ 离子的 2p3d 计算会生成以下输入：

```orca
fe.2p3d.casscf.lft.inp
fe.2p3d.nevpt2.lft.inp
```

其中，NEVPT2 输入如下：

```orca
%lft

#-----Parameters------
NEl= 12
Shell_PQN= 0, 2, 3, 0
Mult= 5, 3
NRoots= 65, 330
#--------------------


#---Slater-Condon Parameters---
#---All Values in eV---
PARAMETERS
F0pp =  95.9866
F2pp =  51.8683
F0dd =  21.9936
F2dd =  11.6097
F4dd =  7.5716
F0pd =  45.1006
F2pd =  5.4055
G1pd =  5.6086
G3pd =  3.4878
end
#--------------------


#---LFT-Matrix Elements---
#---All Values in eV---
FUNCTIONS
0   0   "  0.0000"
1   0   " -0.0146"
1   1   "  0.0947"
2   0   "  0.0210"
2   1   "  0.0061"
2   2   "  0.1155"
3   0   "  0.0000"
3   1   " -0.0000"
3   2   " -0.0000"
3   3   "1086.2398"
4   0   "  0.0000"
4   1   " -0.0000"
4   2   " -0.0000"
4   3   "  0.0323"
4   4   "1086.2181"
5   0   " -0.0000"
5   1   "  0.0000"
5   2   "  0.0000"
5   3   " -0.0356"
5   4   " -0.0154"
5   5   "1086.1183"
6   0   "  0.0000"
6   1   " -0.0000"
6   2   " -0.0000"
6   3   " -0.0767"
6   4   " -0.0080"
6   5   "  0.0341"
6   6   "1086.1219"
7   0   " -0.0000"
7   1   "  0.0000"
7   2   "  0.0000"
7   3   "  0.0050"
7   4   " -0.0023"
7   5   "  0.0026"
7   6   " -0.0038"
7   7   "1086.0688"
end
#--------------------


#---SOC-CONSTANTS---
#---All Values in eV---
PARAMETERS
ZETA_P = 8.06
ZETA_D = 0.06
end
#--------------------


#---SPECTRA/PROPERTIES---
DoABS true
#------------------------
end


*xyz Charge Multiplicity
Atom 0.00 0.00 0.00
*
```

关于 orca_lft 的更多细节，见 {numref}`sec:utilities.lft` 和 orca_lft 教程。
(sec:modelchemistries.casscf.ESAILFT)=
```{index} CASSCF; ESAILFT
```
## 扩展空间从头算配体场理论（ESAILFT）

单壳层和双壳层 AILFT 虽然在提取具有明确物理意义的参数方面成效显著，但仍有局限。AILFT 参数提取要求 CASCI 矩阵或有效哈密顿矩阵与 LFT 哈密顿矩阵的维数相同。因此，按原有方法，无法在保持 AILFT 参数数目不变的同时，将 CASSCF 活性空间扩展到 d 空间以外以纳入静态相关。

为解决这一问题，我们将 CASSCF 计算的扩展活性空间分区，由此引入另一个有效哈密顿量。这一方法（esAILFT）{cite}`rao_extended_2024` 允许基于扩展的 CASSCF 活性空间进行 AILFT 计算，原则上轨道数不限。借助 esAILFT，可以纳入 d 轨道的径向相关等效应，并减轻 CASSCF 计算对离子性的高估。

Löwdin 分区法是构造有效哈密顿量的一种方法。将 Hilbert 空间划分为模型空间（A）与外部空间（B），定态 Schrödinger 方程可改写为：

$$
\begin{split}
\mathbf{H}^{AI}\begin{pmatrix}
\mathbf{C}_{A}\\
\mathbf{C}_{B}
\end{pmatrix}=\begin{pmatrix}
\mathbf{H}_{AA} & \mathbf{H}_{AB}\\
\mathbf{H}_{BA} & \mathbf{H}_{BB}
\end{pmatrix}
\begin{pmatrix}
\mathbf{C}_{A}\\
\mathbf{C}_{B}
\end{pmatrix}
=E^{(0)} \cdot
\begin{pmatrix}
\mathbf{C}_{A}\\
\mathbf{C}_{B}
\end{pmatrix}
\end{split}
$$

$$
\begin{split}
\mathbf{H}_{part}^{AI}={\mathbf{H}_{AA}-\mathbf{H}_{AB}(\mathbf{H}_{BB}-1 \cdot E_{0})^{-1}\mathbf{H}_{BA}}
\end{split}
$$
此处可将 $E_{0}$ 固定为 CASCI 矩阵的最低本征能量，但此时必须引入偏差校正项，以校正 $\mathbf{H}_{part}^{AI}$ 的能量：

$$
\begin{split}
E^{BC}_{I}=[E_{I}-E_{0}]\times\sum_{k\in B}\frac{H^{AI}_{IK}H^{AI}_{KI}}{(E_{K}-E_{0})^{2}}
\end{split}
$$

计算步骤如下：

1. 轨道准备
求解 CASSCF 方程得到优化的 CASSCF 分子轨道。随后利用活性轨道空间的酉不变性，分三步处理轨道，使其适用于扩展 AILFT：

   1. 将活性轨道局域化，从而将以金属为中心的 d 或 f 轨道与以配体为中心的轨道分开。
 
   2. 将角动量算符 $\hat{L}_z$ 的矩阵表示对角化，得到正则化的金属 d 轨道，再调整相位，使之与配体场轨道一致。原有 AILFT 流程已包含步骤 1.1 和 1.2。
 
   3. 变换其余外部空间轨道，使 Fock 算符的相应子块对角化。此步可选，但根据我们的经验，它有助于分区和解释结果。
 
2. 在配体场态空间上生成有效哈密顿量，具体分两步：

   1. 计算有效哈密顿量。
 
   2. 计算偏差校正。
 
3. 对所得有效哈密顿量采用原有 AILFT 流程。

以 $V^{2+}$ 为例，首先在最小活性空间进行 CASSCF 计算，使其收敛。

```orcainput
!X2C x2c-TZVPall AutoAux

%MaxCore 4000

%casscf
  # run the AILFT with the minimal active space
  ActOrbs dOrbs
  # definition of the active space, multiplicity and number of roots
  NEl 3
  NOrb 5
  Mult 4,2
  NRoots 10,40
  TrafoStep RI
  # optional properties such as SOC splitting and g-matrix
  rel
    DoSOC false
    GTensor false
  end
end

# geometry block
*xyz 2 4
  V 0.0 0.0 0.0
*

# enable picture change
%rel
  PictureChange true
end
```

随后进行扩展空间 CASSCF 计算：

```orcainput
!X2C x2c-TZVPall AutoAux MORead

%moinp "V2p_min.gbw" # contains the converged orbitals with the minimal active space

%maxcore 4000

%casscf
  # definition of the extended active space
  NOrb 9
  NEl 11
  Mult 4,2
  NRoots 10,40
  TrafoStep RI
end

*xyz 2 4
  V 0.0 0.0 0.0
*

# enable picture change
%rel
  PictureChange true
end
```

然后即可用所得结果计算 LFT 参数：

```orcainput
!X2C x2c-TZVPall AutoAux MORead

%moinp "V2p_3s3p.gbw" # converged casscf orbitals with the extended active space

%maxcore 4000

%casscf
  # run the esAILFT
  Actorbs LMOrbs
  ailft
    AILFT_SkipOrbOpt true
    NOrbInternal 4 # no of orbitals in the extended space to be labelled as internal
    NOrbExternal 0 # no of orbitals in the extended space to be labelled as external  
    MinElectrons 3 # no of electrons in the active space after external + internal are cut
  end  
  # definition of the active space, multiplicity and number of roots
  NOrb 9
  NEl 11
  Mult 4,2
  NRoots 10,40
  TrafoStep RI
  rel
    DoSOC false
    GTensor false
  end
end

*xyz 2 4
  V 0.0 0.0 0.0
*

%rel
  PictureChange true
end
```

输出中包含专门的 ESAILFT 数据块。显示格式与单壳层情形相同，此处的数据取自分区所得的哈密顿量。

```orca
------------------------------
AILFT MATRIX ELEMENTS (Hermitian HEffective)
--------------------------------
```

(sec:casscf.CoreExitedStates.detailed)=
```{index} CASSCF; XAS
```
## 芯激发光谱：CAS-CI/RAS-CI XAS/RIXS

自 ORCA 4.1 起，可用 CASCI/NEVPT2 方法计算芯激发光谱，即 X 射线吸收（XAS）谱和共振非弹性 X 射线散射（RIXS）谱。也可以方便地指定 RASCI 计算。

XAS/RIXS 光谱计算分两步：

-   首先在 SA-CASSCF 框架下优化价层活性空间轨道，例如可纳入 6 至 15 eV 范围内的价激发态。

-   然后将相关芯轨道旋转到活性空间内，使用先前优化的轨道组，以芯层单激发电子组态填满激发空间，求解 (C/R)ASCI/NEVPT2 问题。

更多信息见文献 {cite}`2018xascascinevpt2`。

以下给出用 CASCI/NEVPT2 计算 $\textrm{Fe(acac)}_3$ 等 Fe(III) 配合物的 Fe L 边 XAS 谱的输入示例：

```orca
%moinp "Fe_acac3_casscf.gbw"

%scf
rotate
{4,89,90,0,0}
{3,88,90,0,0}
{2,87,90,0,0}
end
end

%rel
PictureChange true
FiniteNuc true
end

%method FrozenCore FC_None 
end

# CASSCF/NEVPT2 on the valence and L-edge excited states
%casscf
NEl 11
NOrb 8
Mult 6,4
NRoots 16,173
MaxIter 1
# account for spin-orbit coupling
rel
  DoSOC true
end
# adding the dynamical correlation with NEVPT2
PTMethod SC_NEVPT2
end

* xyz 0 6
...
*
```

对于 RASCI/NEVPT2 计算，将价层 d 活性空间设为 RAS2。RAS3 空间通常留空。RAS1 空间含有先前旋转进来的芯轨道。要生成单个芯空穴，必须将 RAS1 空间的最大空穴数设为 1，并相应地将 RAS3 空间的最大粒子数设为 0。因此 RASCI 输入如下：

```orca
%casscf
 NEl 11
 NOrb 8
 ...
 refs
  ras(11:3 1/5/0 0) # (Nel: NRAS1 MaxHoles / NRAS2 / NRAS3 MaxParticles)
 end
 ...
end
```

如 ROCIS 相应章节所详述，可用以下关键词请求计算 RIXS 谱：

```orca
RIXS    true   # Request RIXS calculation (NoSOC)
RIXSSOC true   # Request RIXS calculation (with SOC)
Elastic true   # Request RIXS calculation (Elastic)
```

关于所得光谱的处理与分析，请参阅 {numref}`sec:spectroscopyproperties.rocis.rixs`。


(sec:modelchemistries.casscf.XES)=
```{index} CASSCF; XES
```
## 芯激发光谱：CAS-CI/RAS-CI XES

自 ORCA 5.0 起，除 RASCI-XES（见 {numref}`sec:modelchemistries.mrci.soc.x-ray.spectroscopy`）外，ORCA 还提供类似的 CASCI-XES 计算流程。

与 RASCI-XES 类似，CASCI-XES 计算也分两步：

-   首先在 SA-CASSCF 框架下优化价层活性空间轨道，例如可纳入 6 至 15 eV 范围内的价激发态。

-   然后将相关芯轨道（如金属的 1s 和 3p 轨道）旋转到活性空间内，使用先前优化的轨道组，以芯层单激发电子组态填满激发空间，求解电离体系的 CASCI 问题。在 CASCI-XES 中，可通过定义参考组态或使用 RAS 功能实现这一步。

在 rel 块中指定以下关键词即可调用 XESSOC 计算：

```orca
rel
XESSOC true
XASMOs Number of the rotated 1s MO
end
```

先进行 SA-CASSCF 计算：

```orcainput
! X2C x2c-TZVPall X2C/J  def2-TZVP/C
! NormalPrint
! NoLoewdin NoMulliken

%casscf
NEl 5
NOrb 5
NRoots 1, 24
Mult 6, 4
end


* xyz -3 6
Fe      0       0       0
Cl      2.40    0       0
Cl      -2.40   0       0
Cl      0       2.40    0
Cl      0       -2.40   0
Cl      0       0       2.40
Cl      0       0       -2.40
*
```

以下给出计算 FeCl$_6$ 等 Fe(III) 配合物的 Fe XES 谱的输入示例：

```orca
! def2-SVP def2-SVP/C ZORA CPCM PAL8
! NormalPrint
! MORead
! NoLoewdin NoMulliken


%moinp "FeCl6_casscf.gbw"

%scf
#Rotate the 1s and 3p orbitals below the SOMOs by using the rotate option
rotate {0,59,90} {36,60,90} {37,61,90} {38,62,90} end
end

%casscf
NEl 12
NOrb 9
NRoots 1000, 1000
Mult 7, 5
MaxIter 1
refs
  1 2 2 2 0 0 1 2 2 
  1 2 2 2 0 0 2 1 2 
  1 2 2 2 0 0 2 2 1 
  1 2 2 2 0 1 0 2 2 
  1 2 2 2 0 1 1 1 2
  1 2 2 2 0 1 1 2 1 
  1 2 2 2 0 1 2 0 2 
...
  2 2 2 2 2 0 0 2 0 
  2 2 2 2 2 0 1 0 1 
  2 2 2 2 2 0 1 1 0 
  2 2 2 2 2 0 2 0 0 
  2 2 2 2 2 1 0 0 1 
  2 2 2 2 2 1 0 1 0 
  2 2 2 2 2 1 1 0 0 
  2 2 2 2 2 2 0 0 0 
end
DoDipoleVelocity true
DecomposeFOsc true
rel
DoSOC true
XESSOC true
XASMOs 59
DoDTensor false
DoVelocity true
end
end


%method
SpecialGridAtoms 26 #Increase the radial integration accuracy on Fe
SpecialGridIntAcc 7 #Requested radial integration accuracy values
end

* xyz -2 5
Fe      0       0       0
Cl      2.40    0       0
Cl      -2.40   0       0
Cl      0       2.40    0
Cl      0       -2.40   0
Cl      0       0       2.40
Cl      0       0       -2.40
*
```

在 ORCA 6 中，各种基于波函数的模型（如 CASSCF、MRCI、RASCI、ROCIS 和 LFT）已统一采用这些输入格式。因此，与 {ref}`sec:modelchemistries.mrci.soc.x-ray.spectroscopy` 类似，也可按如下方式指定相应的 RAS 激发空间：

```orca

%casscf
NEl 12
NOrb 9
NRoots 1000, 1000
Mult 7, 5
MaxIter 1
refs RAS(12:4 1/5/ 0 0) end
DoDipoleVelocity true
DecomposeFosc true
rel
  DoSOC true
  XESSOC true
  XASMOs 59
  DoDTensor false
  DoVelocity true
 end
end

```

从上述输入可见，无须预先知道填满激发空间所需的确切态数。只需指定一个较大的数（如 1000），程序就会自动确定所需的 4 个七重态和 105 个五重态：

```orca
BLOCK  1 WEIGHT=   0.5000
Multiplicity                      ...    7
#(Configurations)                 ...    4
#(CSFs)                           ...    4
#(Roots)                          ... 1000
WARNING (ORCA_CASSCF): NRoots > NCSFs. Adjusting to maximum number of roots. Please check the output carefully!
#(Roots)                          ...    4

...

BLOCK  2 WEIGHT=   0.5000
Multiplicity                      ...    5
#(Configurations)                 ...   89
#(CSFs)                           ...  105
#(Roots)                          ... 1000
WARNING (ORCA_CASSCF): NRoots > NCSFs. Adjusting to maximum number of roots. Please check the output carefully!
#(Roots)                          ...  105
```

使用上述输入对这 4 个七重态和 105 个五重态进行计算，将得到以下输出：

```orca
--------------------------------------------------------------------------------------------------------
      SOC CORRECTED   EMISSION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS    
--------------------------------------------------------------------------------------------------------
      Transition         Energy     Energy  Wavelength fosc(D2)      D2       |DX|      |DY|      |DZ|  
                          (eV)      (cm-1)    (nm)                 (au**2)    (au)      (au)      (au)  
--------------------------------------------------------------------------------------------------------
 421-7.0A->420-5.0A   7084.189573 57137848.2  0.2   0.000000870   0.00000   0.00000   0.00000   0.00007
 423-7.0A->420-5.0A   7084.189573 57137848.2  0.2   0.000001088   0.00000   0.00006   0.00006   0.00000
 424-7.0A->420-5.0A   7084.189573 57137848.2  0.2   0.000000898   0.00000   0.00002   0.00003   0.00006
 422-7.0A->420-5.0A   7084.189573 57137848.2  0.2   0.000000000   0.00000   0.00000   0.00000   0.00000
 426-7.0A->420-5.0A   7084.189573 57137848.2  0.2   0.000001048   0.00000   0.00005   0.00005   0.00003
 425-7.0A->420-5.0A   7084.189573 57137848.2  0.2   0.000000664   0.00000   0.00005   0.00004   0.00001
 427-7.0A->420-5.0A   7084.189573 57137848.2  0.2   0.000000653   0.00000   0.00004   0.00004   0.00000
 421-7.0A->419-5.0A   7084.189691 57137849.2  0.2   0.000001233   0.00000   0.00007   0.00005   0.00003
 423-7.0A->419-5.0A   7084.189691 57137849.2  0.2   0.000000354   0.00000   0.00002   0.00002   0.00004
 422-7.0A->419-5.0A   7084.189691 57137849.2  0.2   0.000001427   0.00000   0.00004   0.00008   0.00000
 424-7.0A->419-5.0A   7084.189691 57137849.2  0.2   0.000000467   0.00000   0.00005   0.00002   0.00001
 426-7.0A->419-5.0A   7084.189691 57137849.2  0.2   0.000000216   0.00000   0.00003   0.00002   0.00001
 425-7.0A->419-5.0A   7084.189691 57137849.2  0.2   0.000001334   0.00000   0.00001   0.00002   0.00009
 421-7.0A->418-5.0A   7084.189691 57137849.2  0.2   0.000000757   0.00000   0.00000   0.00005   0.00004
...
```

最后，用 orca_mapspc 处理 .out 文件：

```orca
orca_mapspc fecl6_xes.out XESSOC -x07000 -x17200 -w4.0 -eV -n10000
```

将所得 XES 谱绘出，即得到 {numref}`fig:FeCl6_RASCI_K_beta_XES` 中的 RASCI-XES 谱。

(fig:FeCl6_RASCI_K_beta_XES)=
```{figure} ../../images/FeCl6_RASCI_K_beta_XES.*

用 RASCI 计算的 K$_\beta$ 主线 XES 谱，体系为 $[Fe(Cl)_6]^{3+}$。
```

自 ORCA 6.0 起，使用 OPS 工具可在考虑 SOC 的情况下计算超越偶极近似的跃迁矩，详见 {numref}`sec:spectroscopyproperties.ops`。

可用以下命令指定各种可用的近似：

```orca
#Non-Relativistic/Relativistic treatment

%casscf
 DoDipoleLength        true
 DoDipoleVelocity      true
 DecomposeFOsc         true 
 DoFullSemiclassical   true
end
```
:::{note}
生成 XES 谱时，推荐采用以下方法：
- 在电偶极近似（EDA）下，使用 `DoDipoleLength` 或 `DoDipoleVelocity`。
- 超越 EDA 时，使用 `DoFullSemiclassical` 调用完整的场–物质相互作用算符（FFMIO）。
:::

orca_mapspc 可以处理所有这些文件。RASCI-XES 流程的相关关键词如下：

```orca
XESSOC           # This will process the SOC corrected beyond the
                 # electric dipole approximation (EDA)
XESSOCFFMIO      # This will process the SOC corrected FFMIO X-ray
                 # Emission spectra
```

更完整的列表见 {ref}`sec:utilities.mapspc`。

[^approxfci]: 采用近似全 CI 方法时，CASSCF 对活性轨道之间的旋转不具不变性，也不满足严格的大小一致性。

:::{note}
原则上，推荐采用此流程计算 XAS、XES、RXES 和 RIXS 等 X 射线光谱：

- 此流程能更直接、更高效地计算以下光谱：
- 金属 K、L 和 M 边 XAS 谱
- $K_{\alpha}$: $\mathrm{Fe}\ 2p \rightarrow \mathrm{Fe}\ 1s$
- $K_{\beta_{1,3}}$：$\mathrm{Fe}\ 3p \rightarrow \mathrm{Fe}\ 1s$（主线 XES）
- $K_{\beta_{2,5}}$ / $K_{\beta'}$: $(\mathrm{Cl}\ 2p + \mathrm{Fe}\ 3d) \rightarrow \mathrm{Fe}\ 1s$ (VtC-XES)
- 以及相应的共振 XES（RIXS）谱。
- 与 NEVPT2 结合后，此流程还能处理电子相关效应颇为复杂的体系。
- 应当指出，在各自的适用范围内，静态基态 DFT（SGS-DFT，见 {ref}`sec:spectroscopyproperties.xes`）和 ROCIS 系列方法（见 {ref}`sec:spectroscopyproperties.rocis.rixs`）也可用于计算 XES 和 RIXS 谱。
关于 X 射线光谱实验以及如何采用现代计算光谱学方法研究这些实验，可参阅文献 {cite}`MatheNatRevChem2025` 中的综述。
:::

(sec:modelchemistries.casscf.keywords)=
## 关键词
```{index} CASSCF; 关键词
```

CASSCF 的简单输入关键词见 {numref}`tab:modelchemistries.casscf.keywords.simple`。
使用这些关键词时，至少还须提供 CASSCF 块，其选项见 {numref}`tab:modelchemistries.casscf.keywords.combined`。

(tab:modelchemistries.casscf.keywords.simple)=
:::{list-table} CASSCF 的简单输入关键词
:header-rows: 1
* - 关键词
  - 说明
* - `DMRG` 
  - 将 CASSCF 中的 `CIStep` 设为 DMRG
* - `NEVPT2` 
  - SC NEVPT2
* - `SC-NEVPT2` 
  - SC-NEVPT2，与 NEVPT2 相同
* - `RI-NEVPT2` 
  - 采用 RI 近似的 SC-NEVPT2
* - `FIC-NEVPT2` 
  - FIC-NEVPT2，又称 PC-NEVPT2
* - `DLPNO-NEVPT2` 
  - DLPNO 框架下的 FIC-NEVPT2
* - `CASPT2` 
  - FIC-CASPT2
* - `RI-CASPT2` 
  - 采用 RI 近似的 FIC-CASPT2
* - `DCD-CAS(2)` 
  - 二阶动态相关修饰的 CAS
* - `RI-DCD-CAS(2)` 
  - 采用 RI 近似的二阶动态相关修饰 CAS
:::

:::{tabularcolumns} \Y{0.18}\Y{0.22}\Y{0.16}\Y{0.44}
:::
(tab:modelchemistries.casscf.keywords.combined)=
:::{flat-table} `%casscf` 块关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 子选项
  - 说明

* - {cspan}`3` *定义活性空间*

* - `NEl` 
  - `6`
  - 
  - 活性电子数。

* - `NOrb`
  - `6`
  - 
  - 活性轨道数。

* - {cspan}`3` **不完全活性空间：refs 子块（refs ... end）**

* - 
  - {cspan}`1` `{2 2 2 0 0 0}`
  - 任意组态（CFG）。

* - 
  - {cspan}`1` `RAS(6: 2 1 / 2 / 2 1)`  
  - RAS(NEl: NOrbRAS1 MaxNHoles / NOrbRAS2 / NOrbRAS3 MaxNParticles)

* - 
  - {cspan}`1` `ORMAS(10: 3 4 6 / 2 0 4/ 10 0 2)`
  - 10 个电子分布在三组轨道中：1）3 个轨道容纳 4–6 个电子；2）2 个轨道容纳 0–4 个电子；3）10 个轨道容纳 0–2 个电子。此设置覆盖 NEl/NOrb 关键词！

* - {cspan}`3` *定义电子态*

* - `Irrep`
  - `0, 1`
  - 
  - 每个自旋多重度对应的不可约表示。

* - `Mult`
  - `1, 3`
  - 
  - 指定单重态和三重态。

* - `NRoots`  
  - `4, 2`
  - 
  - 各指定多重度下的根数。

* - {cspan}`3` *态平均*

* - `BWeight`
  - `2, 1`
  - 
  - 单重态与三重态的权重比为 2:1。

* - `Weights[0]`
  - `0.5, 0.2, 0.2, 0.2`
  - 
  - 各单重态的权重。

* - `Weights[1]`
  - `0.7, 0.3`
  - 
  - 各三重态的权重。

* - `PrintGState`
  - `true`
  - 
  - 可选择输出态特异性轨道梯度。

* - {cspan}`3` *最终轨道选项*

* - `IntOrbs`
  - `CanonOrbs`
  - 
  - 正则内轨道（默认）。

* - 
  - `LocOrbs`
  - 
  - 局域化内轨道。

* - 
  - `Unchanged`
  - 
  - 保持内轨道不变。

* - 
  - `PMOs`
  - 
  - 基于正交化尾部构造配对内轨道。

* - 
  - `OSZ`
  - 
  - 基于振子轨道构造配对内轨道。

* - 
  - `DOI`
  - 
  - 基于微分重叠构造配对内轨道。

* - `ExtOrbs`  
  - `CanonOrbs`
  - 
  - 正则外轨道（默认）。

* - 
  - `LocOrbs`
  - 
  - 局域化外轨道。

* - 
  - `Unchanged`
  - 
  - 保持外轨道不变。

* - 
  - `PMOs`
  - 
  - 基于正交化尾部构造配对外轨道。

* - 
  - `OSZ`
  - 
  - 基于振子轨道构造配对外轨道。

* - 
  - `DOI`
  - 
  - 基于微分重叠构造配对外轨道。

* - 
  - `DoubleShell`
  - 
  - 根据最高活性轨道的壳层和角动量确定双壳层轨道。前几个虚轨道对应第二壳层，其余虚轨道作正则化处理。例如，对于 3d 金属配合物，第二壳层为 4d 轨道；对于 4d 金属配合物，则为 5d 轨道，依此类推。

* - `ActOrbs`
  - `NatOrbs`
  - 
  - 自然活性轨道（默认）。

* - 
  - `CanonOrbs`
  - 
  - 正则活性轨道。

* - 
  - `LocOrbs`
  - 
  - 局域化活性轨道。

* - 
  - `Unchanged`
  - 
  - 保持活性轨道不变。

* - 
  - `dOrbs`
  - 
  - 纯化金属 d 轨道并调用 AILFT。

* - 
  - `fOrbs`
  - 
  - 纯化金属 f 轨道并调用 AILFT。

* - 
  - `LMBORBS`
  - 
  - 调用扩展 AILFT。

* - 
  - `SDO`
  - 
  - 单行列式轨道。仅适用于活性空间中仅有一个空穴或一个电子的情形。此时，单行列式轨道（SDO）是能使每个 CASSCF 根同时化为单个行列式的唯一轨道选择。

* - {cspan}`3` *PMO 参考轨道*

* - `RefMO`  
  - `17`
  - 
  - 编号为 17 的分子轨道（默认值为 -1）。

* - {cspan}`3` *双壳层参考轨道*

* - `DoubleShellMO`
  - `17`
  - 
  - 编号为 17 的分子轨道（默认值为 -1）。

* - {cspan}`3` *输出 NTO/NDO*

* - `DoNTO`
  - `false`
  - 
  - 生成自然跃迁轨道。

* - `NTOStates`
  - `1,2,3`
  - 
  - 指定参与 NTO 分析的态。留空时分析所有态。

* - `NTOThresh`
  - `1e-4`
  - 
  - 输出占据数的阈值。

* - `DoNDO`
  - `false`
  - 
  - 一般自然差分密度轨道。

* - `NDOStates`
  - `1, 2, 3`
  - 
  - 指定参与 NDO 分析的态。留空时分析所有态。

* - {cspan}`3` *Fock 选项*

* - `ResetFreq`
  - `15`
  - 
  - 直接 SCF 的重置频率。

* - `SwitchDens`
  - `0.0001`
  - 
  - 判定密度未变、可对活性空间 Fock 算符采用近似处理的阈值。

* - {cspan}`3` *CI 设置*

* - `CIStep`
  - `CFGCI`
  - 
  - 基于 CSF 的 CI（默认）。

* - 
  - `CSFCI`
  - 
  - 基于 CSF 的 CI。

* - 
  - `ACCCI`
  - 
  - 基于 CSF 的 CI 求解器，采用适合多根计算的快速算法。

* - 
  - `ICE`
  - 
  - 基于 CSF 的近似 CI 算法（ICE/CIPSI）。

* - 
  - `DMRGCI`
  - 
  - 基于密度矩阵重整化群的近似 CI 求解器。

* - {cspan}`3` **CI 求解器专用设置：CI 子块（ci ... end）**

* - 
  - `MaxIter`
  - `64`
  - CI 最大迭代次数。

* - 
  - `MaxDim`
  - `10`
  - Davidson 扩展空间的最大维数为 MaxDim * NRoots。

* - 
  - `GuessType`  
  - -1（自动，默认）/ GuessMat/ Restart
  - CI 初猜选项。

* - 
  - `NGuessMat`
  - `2048`
  - 初猜矩阵的行数或列数。

* - 
  - `PrintLevel`
  - `3`
  - CI 迭代的输出详略程度。

* - 
  - `ETol`
  - `1e-10`
  - 能量差收敛阈值。默认值为 CASSCF 中 ETol 的 0.1 倍。

* - 
  - `RTol`
  - `1e-10`
  - 残差收敛阈值。默认值为 CASSCF 中 ETol 的 0.1 倍。

* - 
  - `TPrint`
  - `1e-3`
  - 输出 CI 系数或 CI 权重的阈值。

* - 
  - `PrintWF`
  - `0`
  - 仅输出 CFG（默认）。

* - 
  - 
  - `CSF`
  - 输出波函数中的 CSF。

* - 
  - 
  - `DET`
  - 输出波函数中的行列式。

* - 
  - `ICEType`
  - `CFGs`
  - 基于 CFG 的 ICE 求解器（默认）。

* - 
  - 
  - `CSFs`
  - 基于 CSF 的 ICE 求解器。

* - 
  - 
  - `DETs`
  - 基于行列式的 ICE 求解器。

* - 
  - `TVar`
  - `-1e-7`
  - 变分阈值。取负值表示使用 1e-7 * TGen。

* - 
  - `TGen`
  - `1e-4`
  - 生成组态的筛选阈值。

* - 
  - `RIter`
  - `1`
  - 指定从第几次迭代开始用上一次 CI 解启动 ICE CI 迭代。默认值为 -1（自动）。

* - {cspan}`3` *数值梯度的态选择*

* - `IMult`
  - `0`
  - 
  - 为数值梯度选择目标态时使用的多重度索引。

* - `IRoot`
  - `0`
  - 
  - 为数值梯度选择目标态时使用的根索引。

* - {cspan}`3` *轨道优化*

* - `ETol`
  - `1e-3`
  - 
  - 能量差收敛判据。

* - `GTol`
  - `1e-8`
  - 
  - 能量差收敛判据。

* - `MaxIter`
  - `75`
  - 
  - 最大宏迭代次数。

* - `OrbStep/SwitchStep`  
  - `SuperCI_PT`
  - 
  - 微扰 super-CI（一阶，两步法，默认）。

* - 
  - `TRAH`
  - 
  - 采用信赖半径的增广 Hessian 法（二阶，单步法）。

* - 
  - `SuperCI`
  - 
  - Super-CI（一阶）。

* - 
  - `DIIS`
  - 
  - DIIS（一阶）。

* - 
  - `KDIIS`
  - 
  - Kollmar 的 DIIS（一阶）。

* - 
  - `SOSCF`
  - 
  - 近似 Newton-Raphson 法（一阶）。

* - 
  - `NR`
  - 
  - 增广 Hessian Newton-Raphson 法，采用展开的两步流程（非严格二阶）。

* - `SwitchConv`
  - `0.03`
  - 
  - 切换轨道优化步骤的梯度范数阈值 ||g||。

* - `SwitchIter`
  - `15`
  - 
  - 无论梯度大小，均在指定的迭代次数切换轨道优化步骤。

* - {cspan}`3` *能级移位与阻尼*

* - `MinShift`
  - `0.6`
  - 
  - 子空间之间的最小能级间隔。

* - `FreezeActive`
  - `0.03`
  - 
  - 只要近双占据轨道的贡献小于轨道梯度范数 ||g|| 的 3%，就保留这些轨道。

* - `FreezeGrad`
  - `0.2`
  - 
  - 避免梯度范数达到 ||g|| < 0.2。

* - `FreezeIE`
  - `0.4`
  - 
  - 保持活性空间，直至内外轨道间旋转的贡献低于梯度范数 ||g|| 的 40%。

* - `GradScaling`
  - `0.5`
  - 
  - 所有 SCF 步骤均采用恒定阻尼。

* - `ShiftDn`
  - `2.0`
  - 
  - 对内轨道施加静态向下能级移位。

* - `ShiftUp`
  - `2.0`
  - 
  - 对外轨道施加静态向上能级移位。

* - {cspan}`3` *SuperCI_PT 专用设置*

* - `DThresh`
  - `1e-6`
  - 
  - SuperCI_PT 中的临界占据数阈值。

* - `MaxRot`
  - `0.05`
  - 
  - 限制 SuperCI_PT 的步长。

* - {cspan}`3` *DIIS/KDIIS/SuperCI_PT 专用设置*

* - `MaxDIIS`
  - `15`
  - 
  - 保留的 DIIS 向量数上限。

* - `DIISThresh`
  - `1e-7`
  - 
  - 判定线性相关性的重叠判据。

* - {cspan}`3` **NR 专用设置：aughess 子块（aughess ... end）**

* - 
  - `Solver`
  - `0`
  - Davidson（默认）

* - 
  - 
  - `1`
  - Pople（纯 NR 步）

* - 
  - 
  - `2`
  - DIIS

* - 
  - `MaxIter`
  - `35`
  - 最大迭代次数。

* - 
  - `MaxDim`
  - `35`
  - Davidson 扩展空间的最大维数。

* - 
  - `MaxDIIS`
  - `12`
  - DIIS 扩展向量的最大数目。

* - 
  - `UseSubMatrixGuess`
  - `true`
  - 将 Hessian 矩阵的一个子矩阵对角化，作为初猜。

* - 
  - `NGuessMat`
  - `512`
  - 初猜矩阵的维数，即 Hessian 矩阵中作完全对角化的部分的维数。

* - 
  - `ExactDiagSwitch`
  - `512`
  - 在此维数以内，对 Hessian 矩阵作完全对角化。

* - 
  - `PrintLevel`
  - `1`
  - AH 迭代的输出详略程度。

* - 
  - `Tol`
  - `1e-6`
  - 收敛容差。

* - 
  - `DiagShift`
  - `0.0`
  - Hessian 矩阵对角元的移位量。

* - 
  - `UseDiagPrec`
  - `true`
  - 是否使用对角预条件器。

* - 
  - `SecShift`
  - `1e-4`
  - 对 Davidson 久期方程中的高能根进行移位。

* - 
  - `UpdateShift`
  - `0.5`
  - 更新 AH 系数时分母的移位量。

* - {cspan}`3` *其他选项*

* - `ActConstraints`
  - `0`
  - 
  - 跳过检查并保持轨道不变。

* - 
  - `1`
  - 
  - 使活性轨道重叠最大并检查结果是否合理（DIIS 的默认选项）。

* - 
  - `2`
  - 
  - 每次迭代均生成自然轨道（SuperCI 的默认选项）。

* - 
  - `3`
  - 
  - 每次迭代均生成正则轨道。

* - 
  - `4`
  - 
  - 对轨道进行局域化。

* - `DryRun`
  - `false`
  - 
  - 仅为生成 FCIDUMP 进行试运行。

* - `Printlevel`
  - `3`
  - 
  - 输出详略程度。

* - `Restart_GTol`
  - `0.03`
  - 
  - 使用上一次宏迭代的解启动 CI。默认值为 0.03。

* - `TrafoStep`
  - `RI`
  - 
  - 使用 /C 辅助基组启用 RI 近似。

:::
