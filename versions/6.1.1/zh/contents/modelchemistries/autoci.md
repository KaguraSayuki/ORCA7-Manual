```{index} AUTOCI
```

(sec:modelchemistries.autoci)=
# 采用自动代码生成的电子相关方法（AUTOCI）

AUTOCI 模块实现了多种手工编程十分繁琐、甚至几乎无法手工实现的方法。它支持 ORCA 中的全部参考波函数类型，即 RHF、ROHF、UHF 和 [CASSCF](sec:modelchemistries.casscf)，可用于组态相互作用（CI）及相关方法的计算。

所有方法均采用正则轨道基，并将全部积分存储在磁盘上。

(sec:modelchemistries.autoci.introduction)=
## 引言

所有理论方法均通过 ORCA-AGE（ORCA 自动代码生成环境）自动编程实现。{cite}`krupicka2017ORCA_AGE,lechner2024code` CI 模块读入 SCF 波函数并优化 CI 展开系数。该模块在概念上与 `orca_mdci` 相似，因此二者的输入和输出有许多共同之处。


(sec:modelchemistries.autoci.available)=
## 基本用法与功能一览
```{index} CCSDT-n, CC2, CC3, CCSDT, MP3, MP4, MP5
```

AUTOCI 目前实现了以下单参考方法。

| 参考波函数     | 电子相关方法       | 能量        | 梯度      | 
| ------------- | ----------------- | ------------- | ------------- |
| RHF           | CID               | &check;       | &check;       |
| RHF           | CISD              | &check;       | &check;       |
| RHF           | CISDT             | &check;       |               |
| RHF           | CCD               | &check;       | &check;       |
| RHF           | CCSD              | &check;       | &check;       |
| RHF           | CCSD[T]           | &check;       | &check;       |
| RHF           | CCSD(T)           | &check;       | &check;       |
| RHF           | CCSDT             | &check;       |               |
| RHF           | CEPA(0)           | &check;       | &check;       |
| RHF           | CC2               | &check;       |               |
| RHF           | QCISD             | &check;       |               |
| RHF           | MP2               | &check;       | &check;       |
| RHF           | MP3               | &check;       | &check;       |
| RHF           | MP4               | &check;       | &check;       |
| RHF           | MP4(SDQ)          | &check;       | &check;       |
| UHF           | CID               | &check;       | &check;       |
| UHF           | CISD              | &check;       | &check;       |
| UHF           | CISDT             | &check;       | &check;       |
| UHF           | CCD               | &check;       | &check;       |
| UHF           | CCSD              | &check;       | &check;       |
| UHF           | CCSD[T]           | &check;       | &check;       |
| UHF           | CCSD(T)           | &check;       | &check;       |
| UHF           | CCSDT             | &check;       | &check;       |
| UHF           | CCSDTQ            | &check;       |               |
| UHF           | CCSDT-1           | &check;       |               |
| UHF           | CCSDT-2           | &check;       |               |
| UHF           | CCSDT-3           | &check;       |               |
| UHF           | CCSDT-4           | &check;       |               |
| UHF           | CEPA(0)           | &check;       | &check;       |
| UHF           | CC2               | &check;       |               |
| UHF           | CC3               | &check;       |               |
| UHF           | QCISD             | &check;       |               |
| UHF           | MP2               | &check;       | &check;       |
| UHF           | MP3               | &check;       | &check;       |
| UHF           | MP4               | &check;       | &check;       |
| UHF           | MP4(SDQ)          | &check;       | &check;       |
| UHF           | MP5               | &check;       | &check;       |
| ROHF          | CISD              | &check;       |               |

要用简单关键词调用 AUTOCI 的任一单参考方法，只需在相关方法名称前加上 `AUTOCI-`，例如：

```orca
! AUTOCI-CCSD
```
添加“AUTOCI”前缀是为了与 `orca_mdci` 和 `orca_mp2` 中手工编写的实现相区分。

:::{warning}
CCSDT 和 CCSDTQ 等高阶耦合簇方法在 CC 迭代阶段需要极大的内存。特别是基于 UHF 的 CCSDTQ，计算量按 $N^{10}$ 增长！具体能处理的规模取决于硬件架构，通常只适用于电子数和基函数数目都很少的体系。
:::

使用 CASSCF 参考波函数时，省略上述前缀。下表列出了支持的多参考方法及其未弛豫密度。

| 参考波函数     | 电子相关方法       | 能量        | 未弛豫密度 |
| ------------- | ----------------- | ------------- | ------------- | 
| CASSCF        | FIC-MRCI          | &check;       |  &check;          |
| CASSCF        | FIC-CEPA(0)     | &check;       |  &check;          |
| CASSCF        | FIC-ACPF        | &check;       |  &check;          |
| CASSCF        | FIC-AQCC        | &check;       |  &check;          |
| CASSCF        | FIC-MRCC          | &check;       |  线性化       |
| CASSCF        | FIC-DDCI3         | &check;       |  &check;          |
| CASSCF        | FIC-NEVPT2        | &check;       |  &check;          |
| CASSCF        | FIC-NEVPT3        | &check;       |  &check;          |
| CASSCF        | FIC-NEVPT4(SD)    | &check;       |  &check;          |

:::{note}
如果用简单关键词指定多参考方法，参考空间、根数等信息均取自预先运行的 CASSCF 模块。更详细的设置须在输入文件的 `%autoci` 块中指定。
:::

(sec:modelchemistries.autoci.gradients)=
## 用 AUTOCI 计算解析核梯度

准确的几何结构对于准确计算分子性质至关重要。几何优化需要核梯度。虽然核梯度容易通过数值有限差分获得，但计算成本较高，而且数值导数容易不稳定。因此，能够计算解析梯度十分重要。借助 AGE，ORCA 建立了可处理任意阶 CI、CC 和 MPn 核梯度及其他导数的通用框架。{cite}`lechner2024code`

下例展示如何在 CCSD 理论水平下使用 AUTOCI 的梯度优化几何结构：

```orca
! RHF cc-pVTZ AUTOCI-CCSD VerytightSCF Opt

%maxcore 10000

*xyz 0 1
...
*
```

解析梯度还可用于半数值频率计算：

```orca
! AUTOCI-CCSD NumFreq
```

除核梯度外，相应方法还支持 ORCA 提供的所有其他一阶性质，如偶极矩、四极矩、超精细耦合和四极分裂。如前所述，可通过以下设置请求弛豫或非弛豫密度：

```orca
%autoci
  density relaxed
end
```

在几何优化中，程序会自动计算未弛豫和弛豫密度，无需显式指定。

(sec:modelchemistries.autoci.autociresp)=
## 用解析导数计算 AUTOCI 响应性质

对于单参考方法（`CCSD` 和 `CCSD(T)`），部分响应性质可通过解析导数法计算。

| 响应性质         | 参考波函数 | 电子相关方法 | 轨道响应      |
| ------------------------- | --------- | ----------- | --------------------- |
| 静态极化率*  | RHF       | CCSD        | 非弛豫 / 弛豫   |
|                           | RHF       | CCSD(T)     | 非弛豫 / 弛豫   |
|                           | UHF       | CCSD        | 非弛豫 / 弛豫   |
|                           | UHF       | CCSD(T)     | 非弛豫 / 弛豫   |
| NMR 屏蔽（GIAO）      | RHF       | CCSD        | 非弛豫 / 弛豫   |
|                           | RHF       | CCSD(T)     | 非弛豫 / 弛豫   |
|                           | UHF       | CCSD        | 非弛豫 / 弛豫   |
|                           | UHF       | CCSD(T)     | 非弛豫 / 弛豫   |
| g 张量（GIAO）           | UHF       | CCSD        | 非弛豫 / 弛豫   |
|                           | UHF       | CCSD(T)     | 非弛豫 / 弛豫   |

（* 偶极–偶极、偶极–四极、四极–四极）注意，NMR 屏蔽和 EPR g 张量的计算默认采用全解析 GIAO 方法（见 {ref}`sec:spectroscopyproperties.nmr` 和 {ref}`sec:spectroscopyproperties.epr.gaugeorigin`），不支持精度较低的公共规范原点方法。

计算这些性质需要求出以下各量：
 - 未扰动 CC 振幅
 - 未扰动 CC $\Lambda$（拉格朗日乘子）
 - 未扰动一阶约化密度矩阵（1-RDM）
 - 未扰动二阶约化密度矩阵（2-RDM）（$\dagger$）
 - 未扰动 Z 向量（$\dagger$）
 - 受扰动 CC 振幅 
 - 受扰动 CC $\Lambda$（拉格朗日乘子）
 - 受扰动一阶约化密度矩阵（1-RDM）
 - 受扰动二阶约化密度矩阵（2-RDM）（$\dagger$）
 - 受扰动 Z 向量（$\dagger$）

标有（$\dagger$）的计算项为可选项，仅在采用“弛豫”方案计算响应性质时才需要。在该方案中，轨道可随外部微扰而弛豫。（参见[轨道弛豫](sec:modelchemistries.autoci.autociresp.relaxation)

(sec:modelchemistries.autoci.autociresp.unperturbed)=
### 未扰动参数

根据 CC 梯度理论，如前文[`MDCI` 一节](sec:modelchemistries.mdci.densities)所述，CC 能量的拉格朗日函数可写为如下形式（将相似变换后的哈密顿量记为 $\bar{H}=e^{-T}H e^{T}$）：

$$
L _{\text{CC}} = \langle \Phi_{0}|\bar{H}|\Phi_{0}\rangle
                 + \sum_{\eta}\lambda_{\eta}\langle \Phi_{\eta}|\bar{H}|\Phi_{0}\rangle 
                 + \sum_{ai}f _{ai}z _{ai}
$$

也可用密度矩阵等价地表示这一拉格朗日函数：

$$
L _{\text{CC}} = \sum_{pq}h _{pq} \frac{\partial L_{\text{CC}}}{\partial h_{pq}} \\
                 + \sum_{pqrs}(pq|rs)\frac{\partial L_{\text{CC}}}{\partial (pq|rs)} \\ 
               = \sum_{pq}h _{pq}D_{pq} + \sum_{pqrs}(pq|rs)d_{pqrs}
$$

其中，一体和二体约化密度矩阵（RDM）可分解为振幅贡献和轨道贡献：

$$
D_{pq} = \gamma_{pq} + z _{pq}\delta_{pa}\delta_{qi} \\
d_{pqrs} = \Gamma^{pr}_{qs} + z_{pq}\sum_{k}\left(\delta_{pa}\delta_{qi}\delta_{rk}\delta_{sk}
                                                  -\delta_{pa}\delta_{qk}\delta_{rk}\delta_{si}\right)
$$

上述矩阵称为弛豫一阶和二阶约化密度矩阵，因为含 $z_{pq}$ 的项源于[轨道弛豫](sec:modelchemistries.autoci.autociresp.relaxation)。CC 振幅的贡献（即非弛豫一阶和二阶约化密度矩阵）定义为：

$$
\gamma_{pq} = \langle \Phi_{0}|(1+\Lambda)e^{-T}E^{p}_{q}e^{T}|\Phi_{0} \rangle \\
\Gamma^{pr}_{qs} = \langle \Phi_{0}|(1+\Lambda)e^{-T}\left(E^{p}_{q}E^{r}_{s}-E^{p}_{s}\delta_{rq}\right)e^{T}|\Phi_{0} \rangle
$$

这些量依赖于 CC 振幅 $t_{\eta}$ 和拉格朗日乘子 $\lambda_{\eta}$，需通过求解振幅方程和 $\Lambda$ 方程得到：

$$
\langle \Phi_{\eta}|\bar{H}| \Phi_{0}\rangle = 0 \\
\langle \Phi_{0}|(1+\Lambda)(\bar{H}-E_{\text{CC}})|\Phi_{\eta}\rangle = 0
$$

(sec:modelchemistries.autoci.autociresp.perturbed)=
### 受扰动参数

根据微扰理论中著名的 Wigner $2n+1$ 规则，波函数参数只需求至 $n$ 阶，即可计算 $2n+1$ 阶能量。对于 CC 等非变分方法，采用拉格朗日函数可构造变分能量泛函，从而解析计算导数。不过，该泛函不具有 Rayleigh–Ritz 形式，因此不能保证能量为上界。此类拉格朗日泛函的乘子满足 $2n+2$ 规则，即拉格朗日乘子只需求至 $n$ 阶，即可计算 $2n+2$ 阶能量。

实际计算中，包括此处的 `ORCA-AUTOCI` 实现，出于对某些分子性质计算效率的考虑，并未充分利用这两条规则，尤其是 $2n+2$ 规则。例如，CC 能量对两个外部微扰 $x$ 和 $y$ 的二阶导数可一般地写为：

$$
\frac{\mathrm{d} ^{2}E}{\mathrm{d} x \mathrm{d} y}
= \langle \Phi_{0}|(1+\Lambda)e^{-T}\frac{\partial ^{2}H}{\partial x \partial y}e^{T}|\Phi_{0}\rangle \\
+ \langle \Phi_{0}|(1+\Lambda)\left[e^{-T}\frac{\partial H}{\partial x}e^{T},\frac{\mathrm{d} T}{\mathrm{d} y}\right]|\Phi_{0}\rangle \\
+ \langle \Phi_{0}|(1+\Lambda)\left[e^{-T}\frac{\partial H}{\partial y}e^{T},\frac{\mathrm{d} T}{\mathrm{d} x}\right]|\Phi_{0}\rangle \\
+ \langle \Phi_{0}|(1+\Lambda)\left[\left[e^{-T}H e^{T}, \frac{\mathrm{d} T}{\mathrm{d} x}\right],\frac{\mathrm{d} T}{\mathrm{d} y}\right]|\Phi_{0}\rangle
$$

上式称为“对称”表达式，同时满足 $2n+1$ 和 $2n+2$ 规则。对于混合导数，下列“非对称”表达式可能更为合适：

$$
\frac{\mathrm{d} ^{2}E}{\mathrm{d} x \mathrm{d} y} \\
= \langle \Phi_{0}|(1+\Lambda)e^{-T}\frac{\partial ^{2}H}{\partial x \partial y}e^{T}|\Phi_{0}\rangle \\
+ \langle \Phi_{0}|(1+\Lambda)\left[e^{-T}\frac{\partial H}{\partial x}e^{T},\frac{\mathrm{d} T}{\mathrm{d} y}\right]|\Phi_{0}\rangle \\
+ \langle \Phi_{0}|\frac{\mathrm{d} \Lambda}{\mathrm{d}y}e ^{-T}\frac{\partial H}{\partial x}e ^{T}|\Phi_{0}\rangle
$$

这样，只需针对一种微扰求解受扰动的 $T$ 和 $\Lambda$ 方程。对于 NMR 屏蔽，只需考虑磁场微扰，其中 $3$ 个方程用于求解 $\mathrm{d} T/\mathrm{d} B_{i}$，另有 $3$ 个用于求解 $\mathrm{d} \Lambda/\mathrm{d} B_{i}$。若采用第一个“对称”表达式，虽然无需计算任何受扰动的 $\Lambda$，可节省部分计算量，但仍须分别针对磁场微扰（$3$ 个方程）和核磁矩微扰（$3N_{\text{atoms}}$ 个方程）求解受扰动的 $T$。

为得到受扰动的 $T$ 和 $\Lambda$ 方程，对未扰动方程关于外部微扰 $\chi$ 求导：

$$
  \frac{\partial}{\partial\chi} \langle \Phi_{\eta}|\bar{H}|\Phi_{0}\rangle = 0 \\ 
  \frac{\partial}{\partial\chi} \langle
\Phi_{0}|(1+\Lambda)(\bar{H}-E_{\text{CC}})|\Phi_{\eta}\rangle = 0
$$

随后，对未扰动表达式求导，构造受扰动的一阶和二阶约化密度矩阵：

$$
 \frac{\partial\gamma_{pq}}{\partial\chi}      = \frac{\partial}{\partial\chi}\langle \Phi_{0}|(1+\Lambda)e^{-T}E^{p}_{q}e^{T}|\Phi_{0} \rangle \\
 \frac{\partial\Gamma^{pr}_{qs}}{\partial\chi} = \frac{\partial}{\partial\chi}\langle \Phi_{0}|(1+\Lambda)e^{-T}\left(E^{p}_{q}E^{r}_{s}-E^{p}_{s}\delta_{rq}\right)e^{T}|\Phi_{0} \rangle
$$

这些表达式及相关模块均由代码生成器生成。目前支持的响应性质包括极化率、NMR 屏蔽和 EPR g 张量，严格来说都属于单粒子性质，其能量导数表达式中不显含二阶约化密度矩阵。因此，仅在需要计算[轨道弛豫](sec:modelchemistries.autoci.autociresp.relaxation)时，才需要未扰动和受扰动的二阶约化密度矩阵。

(sec:modelchemistries.autoci.autociresp.relaxation)=
### 轨道弛豫
在性质计算中计入轨道弛豫，相当于允许分子轨道响应外部微扰。分子轨道系数可据此参数化为：

$$
\mathbf{C}(\chi) = \mathbf{C}(0) \mathbf{U}(\chi)
$$

相应的分子轨道系数导数可写为：

$$
\mathbf{C}^{\chi}\equiv \frac{\partial \mathbf{C}(\chi)}{\partial \chi}
= \mathbf{C}(0) \frac{\partial \mathbf{U}(\chi)}{\partial \chi} \equiv \mathbf{C}
\mathbf{U}^{\chi}
$$

其中，$\mathbf{U}^{\chi}$ 为 [CPSCF](sec:essentialelements.cpscf) 方程的解。在非弛豫计算中，分子轨道系数始终为 $\mathbf{C}(0)$。在弛豫计算中，分子轨道响应以两种方式进入相关 CC 方程。

第一，如[上文](sec:modelchemistries.autoci.autociresp.perturbed)所述，对于极化率、NMR 屏蔽等二阶响应性质，需要求解一阶 $T$ 和 $\Lambda$ 方程。在轨道弛豫方案中，进入 CC 方程的所有导数积分（如 Fock 矩阵元及电子排斥积分的导数）都含有 CPSCF 贡献。例如：

$$
\frac{\partial (pq|rs)}{\partial \chi} = \\
\sum_{\mu\nu\kappa\tau}C_{\mu p}C_{\nu q} \frac{\partial (\mu\nu|\kappa\tau)}{\partial \chi}C_{\kappa r}C_{\tau s} \\
+ \sum_{\mu\nu\kappa\tau}C_{\mu p}^{\chi}C_{\nu q}(\mu\nu|\kappa\tau)C_{\kappa r}C_{\tau s} \\
+ \sum_{\mu\nu\kappa\tau}C_{\mu p}C_{\nu q}^{\chi}(\mu\nu|\kappa\tau)C_{\kappa r}C_{\tau s} \\
+ \sum_{\mu\nu\kappa\tau}C_{\mu p}C_{\nu q}(\mu\nu|\kappa\tau)C_{\kappa r}^{\chi}C_{\tau s} \\
+ \sum_{\mu\nu\kappa\tau}C_{\mu p}C_{\nu q}(\mu\nu|\kappa\tau)C_{\kappa r}C_{\tau s}^{\chi}
$$

对于非弛豫计算，最后 4 项均为零。

其次，计算弛豫一阶和二阶约化密度矩阵及其导数时，须计入 $z$ 向量的贡献。这是因为在外部微扰存在时，要求 CC 能量在轨道旋转下保持不变。Schaefer 和 Handy 提出的这一巧妙方法使得计算梯度时无需为轨道求解 $3N_{atoms}$ 个方程，只需求解所谓的“$z$ 向量”方程，从而可高效地解析计算响应性质。$z$ 向量方程与 [CPSCF](sec:essentialelements.cpscf) 方程具有相同的形式：

$$
\mathbf{A}\mathbf{z} = \mathbf{X}
$$

其中，矩阵 $\mathbf{A}$ 与 CPSCF 方程的左端矩阵完全相同，右端矩阵 $\mathbf{X}$ 为 CC 能量泛函的轨道梯度。对于二阶响应性质，还需对该方程分别就所需的每种微扰求导，并求解所得方程。

弛豫性质与非弛豫性质的比较是一个常见问题。我们认为，对于极化率等依赖电场的性质，计入轨道弛豫并不一定能使结果更接近实验值。但对于 NMR 和 EPR 参数等依赖磁场的性质，通常认为必须计入轨道弛豫。

最后还需注意，这种轨道弛豫方案无法恢复在 CC 波函数中使用 HF 轨道时的分子轨道响应。要恢复这一响应，需采用[上一节](sec:modelchemistries.mdci.densities)所述的轨道优化耦合簇（OOCC）方法。

(sec:modelchemistries.autoci.autociresp.inputs)=
### 输入选项
波函数的输入参数由 [`%autoci`](sec:modelchemistries.autoci.keywords) 块控制，性质相关参数则由相应的性质块控制，如 [`elprop`](sec:spectroscopyproperties.properties.elprop.keywords) 和 [`eprnmr`](sec:spectroscopyproperties.properties.eprnmr)。下文汇总了一些实用选项。

```orca
%autoci
    citype
        CCSD(T)
        CCSD
    STol      1e-06 # residue convergence tolerance
    MaxIter   50    # maximum number of iterations
    MaxDIIS   5     # depth of the DIIS memory
    density         # need at least unrelaxed density (see details below)
        unrelaxed
        relaxed
end

%method 
  Z_Tol       1e-8  # Convergence tolerance for the CP-SCF equations
                    # default if 3e-6 for ExtremeSCF
                    # however, we recommend at least one level tighter than %autoci STol
end

%elprop
    polar         true    # dipole-dipole polarizability
    polardipquad  true    # dipole-quadrupole polarizability
    polarquadquad true    # quadrupole-quadrupole polarizability
    Tol           1e-8    # Alia, see: %method Z_Tol
end

%eprnmr
    gtensor       true    # calculate the g-tensor
    NMRShielding  1       # for chosen nuclei - specified with the Nuclei keyword
                  2       # for all nuclei, equivalent to the 'NMR' simple input
    Tol           1e-8    # Alia, see: %method Z_Tol
end
```

输出文件：AutoCI-Response 模块的计算输出分别重定向至独立文件，文件名为 `basename.autociresp_efield`、`basename.autociresp_bfield` 等。

(sec:modelchemistries.autoci.autociresp.examples)=
### 输入示例

高精度计算氟化氢（HF）的 NMR 屏蔽：
```
! AUTOCI-CCSD(T) NMR pcsseg-4 cc-pwcv5z/c ExtremeSCF

%autoci
  STol 1e-10
  density relaxed
end

%eprnmr
  Tol 1e-12
end

%coords
  CTyp xyz
  Charge 0
  Mult 1
  Units bohrs
  coords
    H  0.00000000  0.00000000  1.64411926
    F  0.00000000  0.00000000 -0.08721704
  end
end
```

NH 自由基的 g 张量，SOC 算符采用有效核电荷近似（见 [`SOCoptions`](sec:spectroscopyproperties.soc)）：
```
! UHF cc-pVTZ G-Tensor ExtremeSCF AUTOCI-CCSD(T)
! NoFrozenCore Bohrs

%rel 
  SOCType 1
  Zeff[1] = 1.0   # H
  Zeff[7] = 4.55  # N
end

%eprnmr
  Tol 1e-10
end

%autoci
  STol 1e-9
  Density relaxed
end

# NH radical
* xyz 0 3
N 0.0  0.0  0.0
H 0.0  0.0  1.957794
*  
```

将 `%rel` 块改为如下设置，即可采用更精确的 SOC 描述（SOMF）进行相同的计算：
```
%rel 
  # these two are defaults
  SOCType 3
  SOCFlags 1,4,3,0
end
```

(sec:modelchemistries.autoci.ficmrci)=
## 完全内收缩 MRCI（FIC-MRCI）
```{index} FIC-MRCI
```

多参考方法均以由多个行列式或组态态函数（CSF）组成的参考波函数为出发点。许多情况下，这就是完全活性空间自洽场（CASSCF）波函数。在 `orca_mrci` 模块实现的非收缩 MRCI 中，波函数用激发 CSF 展开；这些 CSF 是从所有参考 CSF 出发进行激发而生成的。因此，计算量随参考 CSF 数目增长，该方法只适用于较小的参考空间。此外，`orca_mrci` 所用的组态驱动算法将所有积分都保存在内存中，进一步限制了可处理的分子规模。

Meyer 和 Siegbahn 提出的内收缩方法避免了上述瓶颈 {cite}`siegbahn_direct_1980,meyer_configuration_1977`。它将激发算符作用于整个参考波函数以生成激发 CSF。完全内收缩 MRCI（FIC-MRCI）与 FIC-NEVPT2（亦称 PC-NEVPT2）采用相同的内收缩方案。我们在文献 {cite}`sivalingam_comparison_2016` 中介绍了完整方法，并与常规非收缩 MRCI 作了比较。这一方案可直接推广到 CEPA0、ACPF 和 AQCC 变体 {cite}`saitowfic`。FIC-MRCI 的残差写为

$$
R_K=\braket{\Phi^{pr}_{qs}| \hat H - E^\text{CAS}-\lambda E_{c}|\Psi^\text{FIC} },
$$ (residualfic)

其中，因子取值随方法而异：

$$\lambda = \left\{\begin{array}{cc}
1  & \text{MRCI} \\
0  & \text{CEPA0} \\
\frac{2}{N_{e} }  & \text{ACPF}\\
\frac{1-(N_e-3)(N_e-2) }{N_e\cdot(N_e-1) } & \text{AQCC}
\end{array}
\right.$$

这里，$E_{c}$ 为相关能，$\Phi^{pr}_{qs}$ 为对自旋取迹的激发算符作用于 CAS-CI 参考波函数后产生的内收缩 CSF：

$$\Phi^{pr}_{qs}=E^p_qE^r_s \ket{\Psi^\text{CAS} }.$$

对于 ACPF 和 AQCC，因子 $\lambda$ 显式依赖于参与相关计算的电子数（$N_{e}$）。

输入的整体结构与 CASSCF 模块相似。例如，下列输入读入一组给定的轨道并启动 FIC-MRCI 计算。内收缩形式需要最高至四阶的 CAS-CI 约化密度矩阵，构造这些矩阵的开销可能很大。程序默认采用 {ref}`sec:modelchemistries.nevpt2` 中介绍的预筛选（PS）近似来加快密度矩阵的构造。{cite}`guo_nevpt2_approx1_2021`

```orca
!def2-tzvp moread allowrhf noiter nofrozencore
%moinp "start.gbw"  # could be from CASSCF

%autoci
citype   FIC-MRCI      # Fully internally contracted MRCI (singles, doubles)
         FIC-CEPA(0)   # CEPA0 version of FIC-MRCI
         FIC-ACPF      # ACPF  version of FIC-MRCI
         FIC-AQCC      # AQCC  version of FIC-MRCI
         FIC-DDCI3     # FIC-MRCI without the IJAB excitation

# CAS-CI reference wavefunction
nel 2
norb 2
mult 1,3
nroots 3,1

nthresh 1e-6  # removal of linear dependencies in the IC-CSFs
D3TPre        1e-14 # default density truncation of the 3-RDM
D4TPre        1e-14 # default density truncation of the 4-RDM

# Davidson correction for the FIC-MRCI
DavidsonOpt 0  # none (default)
            1  # Davidson correction
end
```

目前，程序可计算总能量和垂直激发能。后续版本将提供更多功能。

### 输入示例

```orca
# potentially "!FIC-CEPA(0)" omitting the %autoci block.
!def2-SVP  

# get CASSCF orbitals and define states
%casscf
  nel 8
  norb 6
  mult 3
  nroots 1
end

# run FIC-CEPA(0)
%autoci
  # CAS settings are automatically copied from the %casscf block, if 
  # not defined in %autoci
 
  citype FIC-CEPA(0)
end

# O2 molecule
*xyz 0 3
O 0 0 0 
O 0 0 1.28
*
```


(sec:modelchemistries.autoci.ficmrcc2)=
## 完全内收缩 MRCC（FIC-MRCC）
```{index} FIC-MRCC
```

已有多种方案尝试将 CC 理论推广到真正的多组态参考波函数 {cite}`Lyakh2012`，但均未得到广泛应用。自 2011 年起，内收缩 MRCC 理论重新受到关注：一项研究对若干近似作了严格的理论分析，并证明了轨道不变性 {cite}`Evangelista2011`；另一项工作首次报道了通过自动生成方程实现的多项式标度程序 {cite}`Hanauer2011`。

ORCA 的实现与文献 {cite}`Evangelista2011,Hanauer2011` 中已发表的表述相近，但我们使用改进版 ORCA-AGE 代码生成器，严格以无自旋激发算符 $\hat E_q^p = \hat a^{p\alpha }\hat a_{q\alpha } + \hat a^{p\beta }\hat a_{q\beta }$ 表述所有公式。{cite}`lechner2024code` 首先，波函数的*拟设形式*为

$$\begin{aligned}
|\Psi \rangle  = \text{e}^{\hat T}|0\rangle \;, \end{aligned}$$ (eq:MRCC-ansatz)

其中 $|0\rangle$ 表示零阶 CASSCF 参考波函数，簇算符可写为（采用 Einstein 求和约定）：

$$
  \hat T = \frac{1}{2}t_{ab}^{ij}\hat E_i^a\hat E_j^b + t_{ab}^{it}\hat E_i^a\hat E_t^b + \frac{1}{2}t_{ab}^{tu}\hat E_t^a\hat E_u^b + t_{at}^{ij}\hat E_i^a\hat E_j^t + t_{au}^{it}\hat E_i^a\hat E_t^u \\
    + t_{ua}^{it}\hat E_i^u\hat E_t^a + t_{av}^{tu}\hat E_t^a\hat E_u^v + \frac{1}{2} t_{tu}^{ij}\hat E_i^t\hat E_j^u + t_{uv}^{it}\hat E_i^u\hat E_t^v\;.
$$

簇算符未采用正规序。

将式 {eq}`eq:MRCC-ansatz` 所设的波函数代入 Schrödinger 方程，再从左侧乘以指数算符的逆，得到相似变换后的哈密顿算符以及能量表达式：

$$\begin{aligned}
    \bar H|0\rangle  = \text{e}^{ - \hat T}\hat H\text{e}^{\hat T}|0\rangle  = E|0\rangle \;.\end{aligned}$$

程序将相似变换后的哈密顿算符截断至二次项，因为已有研究发现，这一近似对方法精度的影响很小 {cite}`Evangelista2011`：

$$\begin{aligned}
    \bar H \approx \hat H + [\hat H,\hat T] + \frac{1}{2}[[\hat H,\hat T],\hat T]\;.\end{aligned}$$

随后，用逆变激发函数 $\langle \tilde \Phi _P|$ 投影 Schrödinger 方程，得到残差条件：

$$\begin{aligned}
{ r_P} = \langle \tilde \Phi _P|\bar H|0\rangle \;.\end{aligned}$$

逆变投影函数的定义见文献 {cite}`sivalingam_comparison_2016`。本 FIC-MRCC 实现采用与已发表的 FIC-MRCI 实现相同的逆变函数。即便如此，仍不能消除投影函数集合 $\{ \tilde\Phi_P \}$ 中的所有线性相关性；其度量矩阵

$$\begin{aligned}
    S_{PQ} &= \braket{\tilde\Phi_P | \tilde\Phi_Q} \ne \delta_{PQ}\end{aligned}$$

在激发类别*内部*以及具有相同数目非活性指标和虚轨道指标的不同类别（ITAU 和 ITUA）之间均有非对角元。因此，需要将投影函数组正交归一化。AUTOCI 模块采用 Löwdin 正则正交化完成这一步。[^1]

(sec:autoci.ficmrcc.example.detailed)=
### 输入示例

可在 `%autoci` 块中指定 `CIType` 关键词，或在 ORCA 输入文件的简式输入行中加入 `FIC-MRCC`，以启动 FIC-MRCC 模块。下例计算四个氢原子排列成边长为 $2 a_0$ 的正方形时的单重态基态能量，该体系通常称为 H4 模型 {cite}`Jankowski1980`。

```orcainput
! cc-pVTZ Bohrs  # it is possible to add the `FIC-MRCC' keyword here
                 # and omit the %autoci block below

%maxcore 10000

# get CASSCF orbitals and define states.
%casscf
  nel 2
  norb 2
  mult 1
  nroots 1
end

# run FIC-MRCC
%autoci  
  # CAS settings are automatically copied from the %casscf block, if 
  # not defined in %autoci
  citype fic-mrcc
  
  # optional parameters
  nthresh 1e-6        # default removal of linear dependencies in the IC-CSFs
  D3TPre        1e-14 # default density truncation of the 3-RDM
  D4TPre        1e-14 # default density truncation of the 4-RDM
  D5TPre        1e-14 # default density truncation of the 5-RDM
  Density  linearized  # compute the linearized density (not default).
end

* int 0 1
  H 0 0 0 0.0  0.0 0.0
  H 1 0 0 2.0  0.0 0.0
  H 2 1 0 2.0 90.0 0.0
  H 1 2 3 2.0 90.0 0.0
*
```

本例中，ORCA 首先进行态特定 CASSCF 计算，随后直接以所得 CASSCF 解为基础进行 fic-MRCC 计算。运行 `autoci` 模块前并非总要进行 CASSCF 计算。可通过 `%moinp` 读入任意 ORCA `gbw/mp2nat/…` 文件，但此时须在 `autoci` 块中指定活性空间。随后，`autoci` 将用给定的输入轨道求得 CASCI 解，并据此进行电子相关计算。

FIC-MRCC 理论涉及的计算非常繁重，因此运行时间较长。计算量主要取决于轨道数、电子总数和活性空间大小。在较新的普通硬件上，采用 CAS(2,2) 时处理 $\sim 300$ 个轨道通常不成问题。对于 CAS(6,6) 等较大的活性空间，总轨道数为 $\sim 200$ 的计算也可在一天内完成。

(sec:modelchemistries.autoci.ficnevpt)=
## 全内收缩 NEVPT（FIC-NEVPT4(SD)/FIC-NEVPT3/FIC-NEVPT2）
```{index} FIC-NEVPT
```

相较于前述 FIC-MRCI 和 FIC-MRCC 方法，微扰理论的计算成本较低。多数情况下，展开到二阶即可合理描述电子相关。CASSCF 模块高效实现了二阶方法，能够处理大分子和大活性空间。有关各二阶变体的详细说明和参考文献，见 {ref}`sec:modelchemistries.nevpt2`。\
下文着重介绍 AUTOCI 框架中实现的高阶 n 电子价态微扰理论（NEVPT）。该实现计算所有积分并将其保存在磁盘上，因此可处理的体系规模约为 700 个原子轨道（AO）。内部收缩方法通常涉及高阶约化密度矩阵。与 FIC-NEVPT2 一样，FIC-NEVPT3 和 FIC-NEVPT4(SD) 至多需要四阶约化密度矩阵。采用 {ref}`sec:modelchemistries.nevpt2` 中介绍的预筛选方法可加快该矩阵的计算。{cite}`guo_nevpt2_approx1_2021,guo_nevpt2_approx2_2021` FIC-NEVPT4(SD) 所需的计算时间与一次 FIC-NEVPT3 计算或 FIC-MRCI 的一次迭代相当。

(sec:modelchemistries.autoci.ficnevpt.nevpt3)=
### FIC-NEVPT3
Angeli 等人详细介绍了 FIC-NEVPT3 方法。{cite}`angeli_nevpt3` 给定一阶波函数 $\Psi^{(1)}$，三阶能量可写为

$$E^{(3)}=\langle \Psi^{(1)}|V|\Psi^{(1)} \rangle.$$

(sec:modelchemistries.autoci.ficnevpt.nevpt4)=
### FIC-NEVPT4(SD)
四阶微扰理论需要二阶波函数，原则上涉及三重和四重激发，它们界定了二阶相互作用空间。计入这一空间的计算成本很高。下面介绍一种称为 FIC-NEVPT4(SD) 的近似方案，它仅考虑一阶相互作用空间，即相对于参考波函数的单激发和双激发。Kempfer 等人对该方法作了更详细的介绍和分析。{cite}`kempfer_nevpt4sd` 将二阶波函数记为 $\Psi^{(2)}$，四阶能量即可表示为 

$$E^{(4)} = \langle\Psi^{(1)}|V|\Psi^{(2)}\rangle - E^{(2)}\langle\Psi^{(1)}|\Psi^{(1)}\rangle.$$

上式中的第二项 $E^{(2)}\langle\Psi^{(1)}|\Psi^{(1)}\rangle$ 是重归一化项。如文献 {cite}`kempfer_nevpt4sd` 所述，在未精确计入四重激发时，该项会破坏大小一致性，因此默认将其舍去。


(sec:modelchemistries.autoci.ficnevpt.input)=
### 输入示例

```orcainput
# potentially "!FIC-NEVPT4(SD)"/"!FIC-NEVPT3" instead of the %autoci block.
!def2-tzvp 

# get CASSCF orbitals and define the states
%casscf
    nel 8
    norb 6
    mult 3
    nroots 1
end


# run NEVPT4(SD)
%autoci
# CAS settings are automatically copied from the %casscf block, if 
# not defined in %autoci

 citype fic-nevpt4(sd)

# optional parameters
nthresh 1e-6        # default removal of linear dependencies in the IC-CSFs
D3TPre        1e-14 # default density truncation of the 3-RDM
D4TPre        1e-14 # default density truncation of the 4-RDM

Density  Unrelaxed  # compute the unrelaxed density (not default).
end

# O2 molecule
* xyz 0 3
O 0 0 0
O 0 0 1.28
*
```
## FIC 形式的未弛豫密度与自然轨道
FIC-NEVPT4(SD)、FIC-MRCC 和 FIC-MRCI 各变体的波函数采用同一组激发参数。这些方法均可计算（线性化的）非弛豫密度（`density unrelaxed`）。使用 `!KeepDens` 可将密度保存在密度容器（磁盘上的 **.densities** 文件）中，供 [`orca_plot` 程序](sec:utilities.plot)读取。密度名称反映相应态的多重度、根序号和所用方法。以下是运行“orca_plot jobname.densities”时的输出片段：
```
---------------------
List of density names
---------------------

Index:                                                   Name of Density
------------------------------------------------------------------------
    0:                                                      jobname.scfp
    1:                                                      jobname.scfr
    2:                                         Tdens-CAS.mult.3.root.0.p
    3:                                         Tdens-CAS.mult.3.root.1.p
    4:                                         Tdens-CAS.mult.3.root.2.p
    5:                                         Tdens-CAS.mult.3.root.0.r
    6:                                         Tdens-CAS.mult.3.root.1.r
    7:                                         Tdens-CAS.mult.3.root.2.r
    8:                     jobname.mult.3.root.0.FIC-NEVPT4(SD).autoci.p
    9:                     jobname.mult.3.root.1.FIC-NEVPT4(SD).autoci.p
   10:                     jobname.mult.3.root.2.FIC-NEVPT4(SD).autoci.p
```
其中，编号 8–10 的密度是 FIC-NEVPT4(SD) 方法所得前三个三重态根的非弛豫密度。利用非弛豫密度可生成自然轨道（`natorbs true`）。生成的 .gbw 文件以 .nat 结尾，可用于进一步分析，例如使用 [MultiWFN 程序](https://pubs.aip.org/aip/jcp/article/161/8/082503/3309709/A-comprehensive-electron-wavefunction-analysis)进行分析。


```orca
!FIC-NEVPT4(sd)
...
%autoci
  Density  Unrelaxed  # compute the unrelaxed density
  natorbs true        # generate natural orbitals
end
```
(sec:modelchemistries.autoci.keywords)=
## 关键词
```{index} AUTOCI 关键词
```

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:modelchemistries.autoci.keywords.simple)=
:::{table} AUTOCI 方法的简单输入关键词。
:class: footnotesize
| 关键词             | 说明                                                                                   |
|:--------------------|:----------------------------------------------------------------------------------------------|
| `AUTOCI-<method>`   | 启用 AUTOCI 的单参考相关模块，同时禁用 MDCI。                      |
| `FIC-MRCI`          |
| `FIC-CEPA(0)`     |
| `FIC-ACPF`        |
| `FIC-AQCC`        |
| `FIC-DDCI3`         |
| `FIC-MRCC`          |
| `FIC-NEVPT2`        |
| `FIC-NEVPT3`        |
| `FIC-NEVPT4(SD)`    |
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
(tab:modelchemistries.autoci.keywords.block)=
:::{flat-table} AUTOCI 方法的 `%autoci` 块输入关键词
:header-rows: 1
:class: longtable
:class: footnotesize
* - 关键词
  - 选项
  - 说明
* - {rspan}`29` `CIType`
  - `CID`
  - {rspan}`29` 相关方法
* - `CISD`
* - `CISDT`
* - `CCD`
* - `CCSD`
* - `CCSDT`
* - `CEPA(0)`
* - `QCISD`
* - `CC2`
* - `CC3`
* - `CCSD[T]`
* - `CCSD(T)`
* - `CCSDT-1`
* - `CCSDT-2`
* - `CCSDT-3`
* - `CCSDT-4`
* - `FIC-MRCI`
* - `FIC-CEPA(0)`
* - `FIC-ACPF`
* - `FIC-AQCC`
* - `FIC-DDCI3`
* - `FIC-MRCC`
* - `FIC-NEVPT2`
* - `FIC-NEVPT3`
* - `FIC-NEVPT4(SD)`
* - `MP2`
* - `MP3`
* - `MP4(SDQ)`
* - `MP4`
* - `MP5`
* - `STol`
  - 1e-6
  - 残差收敛容差
* - `LevelShift`
  - 0.2
  - DIIS 更新或能量分母使用的能级位移
* - `MaxIter`
  - 50
  - 最大迭代次数
* - `MaxDiis`
  - 5
  - DIIS 保留的历史向量数
* - `DIISStartIter`
  - 2
  - 从编号为 1 的迭代步开始使用 DIIS（编号从 0 开始）
* - `ExcludeHigherExcDIIS`
  - `false`
  - DIIS 过程中不计入三重及更高激发
* - `NEl`
  - 6
  - 活性电子数（仅用于 CAS）
* - `NOrb`
  - 7
  - 活性轨道数（仅用于 CAS）
* - `Mult`
  - 1
  - 所需的自旋多重度块（仅用于 CAS）
* - `NRoots`
  - 1
  - 该多重度块中的根数（仅用于 CAS）
* - `Irrep`
  - 0
  - 该多重度块所需的不可约表示（仅用于 CAS）
* - `NThresh`
  - 1e-6
  - 判定内收缩 CSF 基线性相关的阈值（仅用于 CAS）
* - `D3TPre`
  - 1e-14
  - 三阶密度矩阵 D3 的截断阈值（仅用于 CAS）
* - `D4TPre`
  - 1e-14
  - 四阶密度矩阵 D4 的截断阈值（仅用于 CAS）
* - `PrintLevel`
  - 3
  - 输出详细程度（1–7）
* - {rspan}`1` `TrafoType`
  - `NoRI`
  - {rspan}`1` 积分变换类型
* - `RITrafo`
* - `KeepInts`
  - `false`
  - 在磁盘上保留变换后的积分
* - `UseOldInts`
  - `false`
  - 使用磁盘上已有的变换后积分
* - `RunROHFasUHF`
  - `false`
  - 使用 ROHF 计算所得轨道调用 AUTOCI 的 UHF 模块
* - {rspan}`3` `Density`
  - `none`
  - {rspan}`3` 所需的单体密度类型
* - `linearized`
* - `unrelaxed`
* - `relaxed`
* - {rspan}`3` `Density2`
  - `none`
  - {rspan}`3` 所需的二体密度类型
* - `linearized`
* - `unrelaxed`
* - `relaxed`
* - `NatOrbs`
  - `false`
  - 生成自然轨道（部分方法不支持）
:::
:::{raw} latex
\endgroup
:::

注意，当前版本对 ROHF 参考态仅支持 CISD 计算。不过，将 `RunROHFasUHF` 设为 true，即可以 ROHF 为参考态运行 UHF 计算。只有在参考态确为 ROHF 时，这样做才有意义。例如，使用 ROHF SCF 计算所得轨道运行 AutoCI 的 UHF CCSD 模块，在 CCSD 水平上计算超精细耦合（HFC）的各向同性部分：

```orcainput
! ROHF def2-svp tightscf pmodel AUTOCI-CCSD

%autoci
    RunROHFasUHF true
end

* xyz 0 2
Cu  0.0  0.0  0.0
*

%eprnmr nuclei = all Cu {aiso} end
```

若要试用模块本身的不同设置，且参考波函数保持不变，可将变换后的分子轨道积分存入磁盘（`keepints`），以便重复使用（`useoldints`）。程序只检查磁盘上积分的维数是否与实际求解的问题匹配，用户须自行确保数据有效。


[^1]: 这与文献 {cite}`Hanauer2011` 中的方案 A 类似。
