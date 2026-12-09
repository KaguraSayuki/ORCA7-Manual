```{index} AUTOCI
```

(sec:modelchemistries.autoci)=
# 采用自动代码生成的电子相关方法（AUTOCI）

AUTOCI 模块实现了多种手工编程十分繁琐、甚至几乎无法手工实现的方法。它支持 ORCA 中的全部参考波函数类型，即 RHF、ROHF、UHF 和 [CASSCF](sec:modelchemistries.casscf)，可用于组态相互作用（CI）及相关方法的计算。

这些方法采用正则轨道，计算过程中仍需使用磁盘存储。ORCA 7 改进了并行化，并减少了能量、梯度和响应计算中的部分输入输出操作。

(sec:modelchemistries.autoci.introduction)=
## 引言

这些方法的实现由 ORCA-AGE（Automated Generator Environment for ORCA）生成。{cite}`krupicka2017ORCA_AGE,lechner2024code` ORCA-AGE 将符号形式的多体方程转换为数值计算例程，并将其编译进 ORCA。分子计算直接使用这些已编译的例程。AUTOCI 模块读入参考波函数，求解所选电子相关方法的方程。其输入和输出沿用 `orca_mdci` 的约定。

ORCA-GRAF 将这一做法扩展至解析梯度和响应性质。给定方法由其能量表达式及确定其参数的方程定义。对具有驻值的拉格朗日函数求导，即可得到振幅方程、乘子方程和响应方程，以及计算性质所需的密度系数。ORCA-AGE 生成相应的数值例程，在运行时将这些例程与微扰积分及迭代求解器结合使用。


(sec:modelchemistries.autoci.available)=
## 基本用法与功能一览
```{index} CCSDT-n, CC2, CC3, CCSDT, MP3, MP4, MP5
```

AUTOCI 目前实现了以下单参考方法。

| 参考波函数 | 电子相关方法 | 能量 | 梯度 |
| ------------- | ----------------- | ------------- | ------------- |
| RHF           | CID               | &check;       | &check;       |
| RHF           | CISD              | &check;       | &check;       |
| RHF           | CISDT             | &check;       |               |
| RHF           | CCD               | &check;       | &check;       |
| RHF           | CCSD              | &check;       | &check;       |
| RHF           | CCSD[T]           | &check;       | &check;       |
| RHF           | CCSD(T)           | &check;       | &check;       |
| RHF           | CCSDT             | &check;       | &check;       |
| RHF           | CEPA(0)           | &check;       | &check;       |
| RHF           | CC2               | &check;       | &check;       |
| RHF           | CC3               | &check;       | &check;       |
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
| UHF           | CC2               | &check;       | &check;       |
| UHF           | CC3               | &check;       | &check;       |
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

:::{warning}
某些模块（如 FIC-MRCCSD）在栈上分配较大的内存块，可能超过某些操作系统默认的栈大小限制。详见[栈大小限制](sec:essentials.stacksize)。用户可自行解除限制，例如在 Linux 上使用 `ulimit -s unlimited`。具体做法因操作系统而异。
:::

使用 CASSCF 参考波函数时，省略上述前缀。下表列出了支持的多参考方法及其未弛豫密度。

| 参考波函数 | 电子相关方法 | 能量 | 未弛豫密度 |
| ------------- | ----------------- | ------------- | ------------- | 
| CASSCF        | FIC-MRCI          | &check;       |  &check;          |
| CASSCF        | FIC-CEPA(0)     | &check;       |  &check;          |
| CASSCF        | FIC-ACPF        | &check;       |  &check;          |
| CASSCF        | FIC-AQCC        | &check;       |  &check;          |
| CASSCF        | FIC-MRCC          | &check;       |  Linearized       |
| CASSCF        | RIC-MRCCSD        | &check;       |                   |
| CASSCF        | FIC-DDCI3         | &check;       |  &check;          |
| CASSCF        | FIC-NEVPT2        | &check;       |  &check;          |
| CASSCF        | FIC-NEVPT3        | &check;       |  &check;          |
| CASSCF        | FIC-NEVPT4(SD)    | &check;       |  &check;          |
| CASSCF        | FIC-NEVPTX(SD)    | &check;       |  &check;          |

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

对于基于 RHF 或 UHF 的 CC2、CCSD、CCSD(T)、CC3 和 CCSDT，ORCA 7 可计算解析核梯度、电偶极矩和电四极矩。对于 UHF 参考，还可由自旋密度计算超精细耦合中的 Fermi 接触项和自旋偶极项。自旋–轨道超精细耦合项需要响应计算，其适用方法另列于下文。零场分裂的电子自旋–自旋贡献使用五重态密度计算，详见 {ref}`sec:spectroscopyproperties.epr.d.autoci`。
可分别用 `Density Unrelaxed` 和 `Density Relaxed` 请求计算未弛豫和弛豫单粒子密度：

```orca
%autoci
  density relaxed
end
```

在几何优化中，程序会自动计算未弛豫和弛豫密度，无需显式指定。


(sec:modelchemistries.autoci.autociresp)=
## 用解析导数计算 AUTOCI 响应性质

下表列出 ORCA 7 支持的耦合簇方法与性质的组合。表中同时列出一阶性质，以区分基于密度的计算与二阶响应计算。

| 性质 | 阶数 | 参考波函数 | CC2 | CCSD | CCSD(T) | CC3 | CCSDT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 核梯度 | 1 | RHF, UHF | &check; | &check; | &check; | &check; | &check; |
| 偶极矩和四极矩 | 1 | RHF, UHF | &check; | &check; | &check; | &check; | &check; |
| 静态偶极极化率（长度规范和速度规范） | 2 | RHF, UHF | &check; | &check; | &check; | &check; | |
| GIAO 核磁屏蔽 | 2 | RHF, UHF | &check; | &check; | &check; | &check; | |
| 核自旋–自旋耦合 $J$（仅 FC 项） | 2 | UHF | 已禁用 | &check; | 不支持 | 已禁用 | |
| 电子 g 张量 | 2 | UHF | &check; | &check; | &check; | &check; | |
| 超精细耦合（FC 和 SD 项） | 1 | UHF | &check; | &check; | &check; | &check; | &check; |
| 超精细耦合（SO 项） | 2 | UHF | &check; | &check; | &check; | &check; | |
| 电子自旋–自旋零场分裂 $D^{\mathrm{SS}}$ | 1 | UHF | &check; | &check; | &check; | &check; | &check; |

勾号表示 ORCA 7 支持该项，空白表示当前版本不支持。基于 RHF 和 UHF 的 CC2、CCSD、CCSD(T) 及 CC3 还支持静态偶极–四极和四极–四极极化率。FC、SD 和 SO 分别表示 Fermi 接触、自旋偶极及自旋–轨道贡献。仅计算 FC 项的 $J$ 耦合实现即使对闭壳层分子也使用 UHF 参考。目前，耦合簇 $J$ 耦合计算仅支持 CCSD。由于 {ref}`sec:spectroscopyproperties.nmr.j.autoci` 所述的已知程序错误，CC2/CC3 的未弛豫形式已禁用。新实现的 $D^{\mathrm{SS}}$ 不包含零场分裂的自旋–轨道贡献。

静态电极化率可采用轨道未弛豫和轨道弛豫两种处理方式，但目前 CC2/CC3 的未弛豫形式已禁用。GIAO 屏蔽计算示例使用 `Density Relaxed`。对于耦合簇 g 张量，推荐采用轨道未弛豫的 CCSD，以自旋密度中心作为公共规范原点，并使用 SOMF 算符（`SOCFlags 1,4,4,0`）。通过 `%autoci SOC2 true` 选择的显式双电子 SOC 处理仅支持公共规范原点。输入方式见 {ref}`sec:spectroscopyproperties.epr.g.autoci`。GIAO 计算需要全解析的单电子和双电子 GIAO 积分，这是 AUTOCI 计算 NMR/EPR 性质时的默认选择。

所需的方程和密度取决于待计算的性质及其理论形式。一阶性质使用未扰动的振幅、乘子和有效密度。非对称二阶导数形式还需要振幅和乘子对其中一种微扰的响应。轨道弛豫计算包含相应的轨道响应及 Z 向量贡献。若性质算符显式含有双电子项，即使不考虑轨道弛豫，也需要双粒子密度或其响应。

ORCA-GRAF 使用共轭完备的拉格朗日函数，处理磁响应对复参数的依赖，包括 CCSD(T) 等微扰校正。在求导之前，将这些校正中出现的共轭振幅作为独立参数，连同定义它们的约束一并引入。

(sec:modelchemistries.autoci.autociresp.unperturbed)=
### 未扰动参数

以下方程以常规投影 CCSD 响应理论为例，其中 $\bar{H}=e^{-T}H e^{T}$，$T=T_1+T_2$。CC2、CC3 和带微扰校正的模型各有自己的能量与约束表达式，不能由下列 CCSD 表达式定义。计入轨道约束后，常规 CCSD 拉格朗日函数可按 [`MDCI` 一节](sec:modelchemistries.mdci.densities)写为：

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

上式称为弛豫的一阶和二阶 RDM，因为含 $z_{pq}$ 的项来自[轨道弛豫](sec:modelchemistries.autoci.autociresp.relaxation)。CC 振幅的贡献（也称未弛豫的一阶和二阶 RDM）定义为：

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

对于驻值拉格朗日函数的导数，Wigner 的 $2n+1$ 规则表明，知道直至 $n$ 阶的波函数参数，即足以得到直至 $2n+1$ 阶的能量导数。拉格朗日乘子则遵循相应的 $2n+2$ 规则。当振幅方程和乘子方程得到满足时，CC 拉格朗日函数取驻值；这一驻值性质并不保证 Rayleigh–Ritz 上界。

ORCA-GRAF 同时实现了二阶导数的对称和非对称形式，其计算成本取决于各微扰的分量数。以 CCSD 为例，下面给出微扰 $x$ 和 $y$ 对应的对称表达式。所列公式描述固定轨道时的电子相关贡献；轨道响应的贡献见 {ref}`sec:modelchemistries.autoci.autociresp.relaxation`。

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

这样，只需针对一种微扰求解受扰动的 $T$ 和 $\Lambda$ 方程。以 NMR 屏蔽为例，只需求解磁场微扰对应的方程，即 $\mathrm{d} T/\mathrm{d} B_{i}$ 有 $3$ 个方程，$\mathrm{d} \Lambda/\mathrm{d} B_{i}$ 也有 $3$ 个方程。若采用前述对称表达式，虽可省去所有受扰动 $\Lambda$ 方程的求解，但仍须分别针对磁场微扰（$3$ 个方程）和核磁矩微扰（$3N_{\text{atoms}}$ 个方程）求解受扰动的 $T$。


为得到受扰动的 $T$ 和 $\Lambda$ 方程，对未扰动方程关于外部微扰 $\chi$ 求导：

$$
  \frac{\partial}{\partial\chi} \langle \Phi_{\eta}|\bar{H}|\Phi_{0}\rangle = 0 \\ 
  \frac{\partial}{\partial\chi} \langle
\Phi_{0}|(1+\Lambda)(\bar{H}-E_{\text{CC}})|\Phi_{\eta}\rangle = 0
$$

再对未扰动密度的表达式求导，构造受扰动的一阶和二阶 RDM：

$$
 \frac{\partial\gamma_{pq}}{\partial\chi}      = \frac{\partial}{\partial\chi}\langle \Phi_{0}|(1+\Lambda)e^{-T}E^{p}_{q}e^{T}|\Phi_{0} \rangle \\
 \frac{\partial\Gamma^{pr}_{qs}}{\partial\chi} = \frac{\partial}{\partial\chi}\langle \Phi_{0}|(1+\Lambda)e^{-T}\left(E^{p}_{q}E^{r}_{s}-E^{p}_{s}\delta_{rq}\right)e^{T}|\Phi_{0} \rangle
$$

这些表达式及其数值例程均由代码生成器产生。给定电子相关方法及参考波函数后，电微扰和磁微扰的振幅响应方程具有相同的 Jacobian 矩阵。方程右端由微扰积分和轨道弛豫的处理方式决定。因此，即使共用 Jacobian 矩阵，不同性质的右端项和响应解仍可能不同。

轨道弛豫以及与显式双电子导数积分的收缩均涉及双粒子密度。特别是，计算 g 张量中显式双电子 SOC 的贡献，需要相应的双粒子密度响应。即使采用轨道未弛豫方案，也会用到这一响应。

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

其中，$\mathbf{U}^{\chi}$ 是 [CPSCF](sec:essentials.cpscf) 方程的解。未弛豫计算中的分子轨道系数始终为 $\mathbf{C}(0)$。在弛豫计算中，分子轨道响应通过两种途径进入相关的 CC 方程。

第一，如[上文](sec:modelchemistries.autoci.autociresp.perturbed)所述，对于极化率、NMR 屏蔽等二阶响应性质，需要求解一阶 $T$ 和 $\Lambda$ 方程。在轨道弛豫方案中，进入 CC 方程的所有导数积分（如 Fock 矩阵元及电子排斥积分的导数）都含有 CPSCF 贡献。例如：

$$
\frac{\partial (pq|rs)}{\partial \chi} = \\
\sum_{\mu\nu\kappa\tau}C_{\mu p}C_{\nu q} \frac{\partial (\mu\nu|\kappa\tau)}{\partial \chi}C_{\kappa r}C_{\tau s} \\
+ \sum_{\mu\nu\kappa\tau}C_{\mu p}^{\chi}C_{\nu q}(\mu\nu|\kappa\tau)C_{\kappa r}C_{\tau s} \\
+ \sum_{\mu\nu\kappa\tau}C_{\mu p}C_{\nu q}^{\chi}(\mu\nu|\kappa\tau)C_{\kappa r}C_{\tau s} \\
+ \sum_{\mu\nu\kappa\tau}C_{\mu p}C_{\nu q}(\mu\nu|\kappa\tau)C_{\kappa r}^{\chi}C_{\tau s} \\
+ \sum_{\mu\nu\kappa\tau}C_{\mu p}C_{\nu q}(\mu\nu|\kappa\tau)C_{\kappa r}C_{\tau s}^{\chi}
$$

在未弛豫计算中，最后四项为零。

第二，弛豫密度包含与 HF 轨道约束有关的 $z$ 向量贡献。相关能量对 HF 占据轨道与虚轨道之间的旋转并不取驻值。通过 $z$ 向量方程，可在一阶导数中计入这种依赖关系，而无需对每个核位移分别求解轨道响应方程。该方程是一个伴随 [CPSCF](sec:essentials.cpscf) 方程：

$$
\left(\mathbf{A}^{\mathrm{SCF}}\right)^T\mathbf{z} = \mathbf{X}
$$

其中，$\mathbf{A}^{\mathrm{SCF}}$ 是 CPSCF 矩阵，$\mathbf{X}$ 是 $L_{\mathrm{CC}}$ 中振幅和乘子部分对占据–虚轨道旋转的梯度取负。在轨道弛豫的非对称二阶导数形式中，还需要求解该方程的响应。

是否计入轨道弛豫取决于具体性质。NMR 屏蔽示例采用弛豫方案。对于 CC 的 g 张量，推荐使用未弛豫 CCSD，将公共规范原点置于自旋密度中心，并采用 SOMF 算符，详见 {ref}`sec:spectroscopyproperties.epr.g.autoci`。

这里的轨道弛豫是指 HF 参考轨道对微扰的响应。轨道本身并未像轨道优化耦合簇方法那样针对相关能量进行优化（见 {ref}`sec:modelchemistries.mdci.densities`）。

(sec:modelchemistries.autoci.autociresp.inputs)=
### 输入选项
波函数的输入参数通过 [`%autoci`](sec:modelchemistries.autoci.keywords) 块设置；性质相关的参数则由相应的性质块控制，例如 [`elprop`](sec:spectroscopyproperties.elprop.keywords) 和 [`eprnmr`](sec:spectroscopyproperties.properties.eprnmr)。下面列出一些常用选项。

```orca
%autoci
    citype
        CC2
        CC3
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
    polarvelocity true    # static dipole polarizability, velocity gauge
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

CC 乘子方程和响应方程的求解器分别通过以下关键词选择：

| `%autoci` 中的关键词 | 可用求解器 | 方程 |
| --- | --- | --- |
| `LambdaSolver` | `DIIS`、`POPLE`、`BHP22` | 未扰动的 CC 乘子方程 |
| `RespSolver` | `DIIS`、`POPLE`、`BHP22`、`GMRES` | CC 响应方程 |

`BHP22` 选择 Davidson 型线性求解器。默认的响应求解器是 Pople。ORCA 7 改进了对迭代变换中与置换对称性有关的数值噪声的控制，也改善了现有 Pople 求解器的收敛表现，尤其是在难以收敛的 UHF 磁响应计算中。当非厄米响应方程难以收敛时，也可选择 GMRES：

```orca
%autoci
  RespSolver GMRES
end
```

上述选项控制 CC 方程的求解。`%elprop` 和 `%eprnmr` 块中的 `Solver` 关键词控制 CPSCF 方程。五重态密度和显式双电子 SOC 选项分别见 {ref}`sec:spectroscopyproperties.epr.d.autoci` 和 {ref}`sec:spectroscopyproperties.epr.g.autoci`。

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

推荐的未弛豫 CCSD、公共规范原点和 SOMF 组合的输入见 {ref}`sec:spectroscopyproperties.epr.g.autoci`。下面以 NH 为例，采用轨道弛豫的 GIAO-CCSD(T) 计算 g 张量，SOC 算符采用有效核电荷近似（见 {ref}`sec:spectroscopyproperties.soc`）：
```
! UHF cc-pVTZ G-Tensor ExtremeSCF AUTOCI-CCSD(T)
! NoFrozenCore Bohrs

%rel 
  SOCType 1
  Zeff[1] = 1.0   # H
  Zeff[7] = 4.55  # N
end

%eprnmr
  Ori GIAO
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

如需采用 SOMF 算符，请将 `%rel` 块替换为：
```
%rel 
  SOCType 3
  SOCFlags 1,4,4,0
end
```

(sec:modelchemistries.autoci.eomcc)=

## 用 EOM-CCSD 计算激发态

ORCA-AGE 中实现了 EOM-CCSD 方法，可计算激发态能量、吸收强度及解析核梯度，进行激发态几何优化，并通过解析梯度的数值微分计算振动频率。上述功能均支持 RHF 和 UHF 参考波函数。该实现依据文献 {cite}`stantonbartlett1993eomcc,stanton1993grad,kallaygauss2004eomprop` 中的理论。

可在简单输入行或通过 `CIType` 调用此方法：

```orca
! RHF cc-pVDZ AUTOCI-EOM-CCSD
```

```orca
%autoci
  CIType EOM-CCSD
end
```

这一模块独立于 `%mdci` 中的 EOM-CCSD 实现（见[用 EOM-CCSD 计算激发态](sec:spectroscopyproperties.eom)）。两者使用不同的关键词和输入块。

(sec:modelchemistries.autoci.eomcc.energies)=
### 激发态波函数和能量

可用 `NRoots` 指定要求解的激发态数目。AUTOCI-EOM-CCSD 在 AUTOCI 的 CCSD 基态计算之后运行。CCSD 步骤由 `STol`、`ETol`、`MaxIter`、`MaxDIIS` 和 `DIISStartIter` 控制，EOMCCSD 步骤则使用 `EOMCC_RTol`、`MaxIter` 和 `EOMCC_MaxDim`。下文的关键词一节给出了相应说明。

对于闭壳层分子，RHF 参考波函数只能给出单重激发态，而 UHF 参考可同时给出单重态和三重态。下面以水分子为例，采用 RHF 参考求五个单重激发态；若需要三重态，可改用 UHF 参考。对于开壳层分子，只能使用 UHF 参考（以二重态为基态的 NH₂ 算例见 {ref}`sec:modelchemistries.autoci.eomcc.absorption`）。基于 AUTOCI EOM-CCSD 的功能不支持冻结芯近似，所有电子均参与相关处理，因此输入中应使用 `NoFrozenCore` 关键词。


```orcainput
#
# Computes five singlet excited states of H2O molecule
#
!RHF cc-pVDZ AUTOCI-EOM-CCSD VeryTightSCF NoFrozenCore

%autoci
  NRoots = 5
end

! Bohrs
* xyz 0 1
O         0.00000009     0.14322584     0.00000000
H        -1.63803779    -1.13654842     0.00000000
H         1.63803634    -1.13654955     0.00000000
*
```

:::{raw} html
<div style="max-height: 33rem; overflow: auto;">
:::

```text
----------------------------------- State  1 -----------------------------------
  Total energy:     -75.967304230 au
  Excitation energy: 0.246401577 au        6.705 eV

  Ground state amplitude:    0.000000000
  Largest amplitudes: 
        IA      4 ->    5      0 ->    0     0.679332769
        IA      4 ->    8      0 ->    0    -0.085968280
      IJAB      4 ->    5      2 ->    6     0.070996168
      IJAB      4 ->    5      3 ->    5     0.060127495
      IJAB      4 ->    5      4 ->   10    -0.049253271
      IJAB      4 ->   10      4 ->    5    -0.049253271
      IJAB      4 ->    5      1 ->    5    -0.044520634
      IJAB      4 ->    6      2 ->    5     0.043089162
      IJAB      4 ->    5      2 ->    7     0.038477083
      IJAB      4 ->    5      3 ->    9    -0.032677462
      IJAB      4 ->    5      3 ->    8    -0.027095492
        IA      4 ->    9      0 ->    0    -0.025346223
      IJAB      4 ->    5      2 ->   11    -0.023260640
      IJAB      4 ->    6      2 ->    8    -0.023102372
        IA      4 ->   16      0 ->    0     0.021942354

  
----------------------------------- State  2 -----------------------------------
  Total energy:     -75.900073099 au
  Excitation energy: 0.313632708 au        8.534 eV

  Ground state amplitude:   -0.000000000
  Largest amplitudes: 
        IA      4 ->    6      0 ->    0     0.672649546
        IA      4 ->    7      0 ->    0     0.126098324
      IJAB      4 ->    6      2 ->    6     0.078020691
      IJAB      4 ->    6      3 ->    5     0.055811512
        IA      4 ->   11      0 ->    0    -0.051052738
      IJAB      4 ->    6      4 ->   10    -0.044080503
      IJAB      4 ->   10      4 ->    6    -0.044080503
      IJAB      4 ->    5      3 ->    6     0.035258907
      IJAB      4 ->    6      2 ->    7     0.033533824
      IJAB      4 ->    5      2 ->    5     0.031742533
      IJAB      4 ->    6      1 ->    5    -0.031704729
      IJAB      4 ->    6      3 ->    8    -0.028258068
      IJAB      4 ->    6      3 ->    9    -0.027427147
      IJAB      4 ->    5      2 ->    8    -0.024181575
      IJAB      4 ->    5      3 ->    7     0.024126465

  
----------------------------------- State  3 -----------------------------------
  Total energy:     -75.859329436 au
  Excitation energy: 0.354376371 au        9.643 eV

  Ground state amplitude:    0.026453274
  Largest amplitudes: 
        IA      3 ->    5      0 ->    0     0.671930787
      IJAB      3 ->    5      3 ->    5     0.114274309
        IA      2 ->    6      0 ->    0    -0.094898716
        IA      3 ->    8      0 ->    0    -0.063619773
      IJAB      3 ->    5      2 ->    6     0.057955465
        IA      1 ->    5      0 ->    0     0.050231919
      IJAB      3 ->    6      3 ->    6     0.041656902
      IJAB      3 ->    5      3 ->    9    -0.038670577
      IJAB      3 ->    9      3 ->    5    -0.038670577
        IA      2 ->    7      0 ->    0    -0.038074543
      IJAB      3 ->    6      2 ->    5     0.033580512
      IJAB      3 ->    5      3 ->    8    -0.030037522
      IJAB      3 ->    8      3 ->    5    -0.030037522
      IJAB      4 ->   10      3 ->    5    -0.029163416
        IA      4 ->   10      0 ->    0     0.029142556

  
----------------------------------- State  4 -----------------------------------
  Total energy:     -75.795658223 au
  Excitation energy: 0.418047584 au       11.376 eV

  Ground state amplitude:   -0.000000009
  Largest amplitudes: 
        IA      3 ->    6      0 ->    0     0.657700659
        IA      2 ->    5      0 ->    0    -0.159012673
      IJAB      3 ->    5      3 ->    6     0.088174814
      IJAB      3 ->    6      3 ->    5     0.088174814
        IA      3 ->    7      0 ->    0     0.088002021
      IJAB      3 ->    6      2 ->    6     0.052642356
        IA      3 ->   11      0 ->    0    -0.050921645
        IA      2 ->    8      0 ->    0     0.046607332
      IJAB      3 ->    6      3 ->    8    -0.038199423
      IJAB      3 ->    8      3 ->    6    -0.038199423
      IJAB      3 ->    5      3 ->    7     0.032381408
      IJAB      3 ->    7      3 ->    5     0.032381408
      IJAB      3 ->    6      3 ->    9    -0.032362245
      IJAB      3 ->    9      3 ->    6    -0.032362245
      IJAB      3 ->    5      2 ->    5     0.030923945

  
----------------------------------- State  5 -----------------------------------
  Total energy:     -75.748056181 au
  Excitation energy: 0.465649626 au       12.671 eV

  Ground state amplitude:    0.000000013
  Largest amplitudes: 
        IA      2 ->    5      0 ->    0     0.668761622
        IA      3 ->    6      0 ->    0     0.160947619
      IJAB      2 ->    5      2 ->    6     0.084322187
      IJAB      2 ->    6      2 ->    5     0.084322187
        IA      2 ->    8      0 ->    0    -0.047486291
      IJAB      3 ->    6      2 ->    6     0.043737656
        IA      2 ->    9      0 ->    0    -0.030960295
      IJAB      3 ->    5      2 ->    5     0.027869648
      IJAB      3 ->    7      1 ->    5     0.024758714
      IJAB      3 ->    5      3 ->    6     0.024713048
      IJAB      3 ->    6      3 ->    5     0.024713048
      IJAB      4 ->   10      2 ->    5    -0.020454493
        IA      3 ->    7      0 ->    0    -0.020449387
      IJAB      2 ->    5      2 ->    7     0.020101667
      IJAB      2 ->    7      2 ->    5     0.020101667
```

:::{raw} html
</div>
:::

(sec:modelchemistries.autoci.eomcc.absorption)=
### 单光子吸收光谱

AUTOCI 的 EOMCCSD 实现已与单光子光谱工具（OPS）相连（见[单光子光谱](sec:spectroscopyproperties.ops)）。计算光谱时，程序除求解右本征向量外，还求解基态的 lambda 方程以及与右本征向量对应的左本征向量；只计算能量时仅需求右本征向量。随后，程序构建从基态到每个激发态根的右、左跃迁密度，并将这些跃迁密度矩阵传给 OPS，以求得跃迁矩和吸收强度。单光子光谱所用的跃迁矩是未弛豫的，其中未计入簇振幅的响应。

如需计算紫外–可见吸收光谱，请在 `%autoci` 块的 `OPS` 子块中设置 `DoUV true`。下例给出开壳层分子 NH₂ 吸收光谱计算的输入和部分输出。

```orcainput
#
# Excited states and absorption spectrum of open-shell NH2 molecule
#
!UHF cc-pVDZ AUTOCI-EOM-CCSD ExtremeSCF NoFrozenCore 

%autoci
  STol = 1.0e-09 
  NRoots = 5 
  EOMCC_RTol = 1.0e-9 
  OPS
    DoUV true
  end
end 

* xyz 0 2
N      0.000000    0.000000    0.000000
H      1.038390    0.000000    0.000000
H     -0.220766    1.014651    0.000000
*
```

```text
--------------------------------------------------------------------
                    SPECTRUM FOR LEFT-RIGHT TRANSITION MOMENTS
--------------------------------------------------------------------


----------------------------------------------------------------------------------------------------
                     ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS
----------------------------------------------------------------------------------------------------
     Transition      Energy     Energy  Wavelength fosc(D2)      D2        DX        DY        DZ
                      (eV)      (cm-1)    (nm)                 (au**2)    (au)      (au)      (au)
----------------------------------------------------------------------------------------------------
  0-2A  ->  1-2A    2.321702   18725.8   534.0   0.002621419   0.04609  -0.00000  -0.00000   0.21253
  0-2A  ->  2-2A    6.806067   54894.6   182.2   0.000000000   0.00000  -0.00000   0.00000  -0.00000
  0-2A  ->  3-2A    8.204087   66170.4   151.1   0.005003484   0.02489   0.09874   0.12253   0.00000
  0-2A  ->  4-2A    8.365486   67472.2   148.2   0.016473815   0.08038   0.00000   0.00000   0.28178
  0-2A  ->  5-2A    9.210987   74291.6   134.6   0.096929393   0.42953   0.40731   0.50546   0.00000
*The positivity of oscillator strengths is not guaranteed in non-Hermitian theories.
```

(sec:modelchemistries.autoci.eomcc.optimization)=
### 激发态几何优化

AUTOCI 模块可计算 EOMCCSD 解析梯度。梯度计算与几何优化的设置方式与 [CIS/RPA/TDDFT 激发态几何优化](sec:spectroscopyproperties.tddft.geometry)相同。计算较高激发态的梯度时，先求 `NRoots` 个激发态，再用 `IRoot` 选择目标态。目标态必须包含在已求得的根中，因此 `NRoots` 必须大于或等于 `IRoot`。

```orca
%autoci
  NRoots 6
  IRoot  6
end
```

计算梯度时，程序求出 `NRoots` 个右本征向量（R）及相应的左本征向量（L），随后为 `IRoot` 选定的态计算弛豫的一体和二体密度。基态 CCSD 的 T 振幅和分子轨道均计入弛豫。振幅弛豫方程使用与 CCSD 相同的 DIIS 求解器，因此也使用相同的关键词（`STol`、`MaxIter`、`MaxDIIS` 和 `DIISStartIter`）。轨道弛豫部分的 CP-SCF 方程收敛容差可按如下方式设置：

```orca
%method
  Z_Tol = 1e-9
end
```

几何优化过程中，激发态的能量次序可能改变，因此同一根编号在不同迭代步未必对应同一态。轨道次序也可能改变，所以不同几何结构的 R 系数和 T 振幅也不能直接比较。为此，`FollowIRoot`（默认为 `true`）根据相邻几何结构间跃迁密度的相似程度跟踪目标态。在初始几何结构上，采用输入指定的 `IRoot`。此后每一步，将 `IRoot` 设为其右、左跃迁密度与上一步对应密度重叠最大的根。`FIRSThresh`（默认为 0.5）是可接受的最小重叠值。若所有根都达不到该阈值，则保留上一步的 `IRoot` 和已保存的密度。以下是激发态几何优化的输入示例。

```
#
# Geometry optimization of second singlet excited state of CH+
#
!RHF cc-pVDZ AUTOCI-EOM-CCSD TightSCF NoFrozenCore Opt

%autoci
  NRoots 4  
  IRoot 2   # setting excited state of interest
  FollowIRoot true
  FIRSThresh 0.6
end

! Bohrs
* xyz 1 1
C        -0.00000000     0.00000000     0.16558134
H         0.00000000     0.00000000    -1.97154866
*
```

(sec:modelchemistries.autoci.eomcc.keywords)=
### 关键词

:::{tabularcolumns} \Y{0.18}\Y{0.12}\Y{0.25}\Y{0.45}
:::
(tab:modelchemistries.autoci.keywords.eom)=
:::{flat-table} EOM 激发态计算的 `%autoci` 块输入关键词
:header-rows: 1
:class: longtable footnotesize

* - 关键词
  - 默认值
  - 选项
  - 说明
* - `NRoots`
  - 1
  -
  - 计算 `NRoots` 个激发态
* - `MaxIter`
  - 50
  -
  - Davidson 对角化算法的最大迭代次数
* - `EOMCC_Guess`
  - `CIS`
  - `CIS`, `ORBEDIFF`
  - 初猜向量
* - `EOMCC_MaxDim`
  - 10
  -
  - 设置 Davidson 展开空间的维数，即 `EOMCC_MaxDim` * `NRoots`
* - `EOMCC_RTol`
  - 1e-5
  -
  - 残差收敛容差
* - `IRoot`
  - 1
  - `1` … `NRoots`
  - 需要优化的态
* - `FollowIRoot`
  - true
  - true/false
  - 根据跃迁密度重叠更新 `IRoot`
* - `FIRSThresh`
  - 0.5
  -
  - 跟踪 IRoot 时使用的重叠阈值
:::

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

程序目前可计算总能量和垂直激发能。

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

ORCA 的实现与文献 {cite}`Evangelista2011,Hanauer2011` 中的形式相近，但借助改进的 ORCA-AGE 代码生成器 {cite}`lechner2024code`，所有表达式均严格以无自旋激发算符 $\hat E_q^p = \hat a^{p\alpha }\hat a_{q\alpha } + \hat a^{p\beta }\hat a_{q\beta }$ 写出。首先，波函数采用以下形式：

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

可在 `%autoci` 块中指定 `CIType` 关键词，或在 ORCA 输入文件的简单输入行中添加 `FIC-MRCC`，以启动 FIC-MRCC 模块。下面的示例计算四个氢原子排列成边长为 $2 a_0$ 的正方形时的单重基态能量，即通常所说的 H4 模型 {cite}`Jankowski1980`。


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

本例先运行态特定 CASSCF 计算，再以所得解为参考进行 FIC-MRCC 计算。运行 `autoci` 模块前不一定要执行 CASSCF。可通过 `%moinp` 读入任意 ORCA `gbw/mp2nat/…` 文件，但此时用户须在 `autoci` 块中指定活性空间。`autoci` 将利用输入轨道求出 CASCI 解，并以此进行电子相关计算。

FIC-MRCC 理论涉及的计算非常繁重，因此运行时间较长。计算量主要取决于轨道数、电子总数和活性空间大小。在较新的普通硬件上，采用 CAS(2,2) 时处理 $\sim 300$ 个轨道通常不成问题。对于 CAS(6,6) 等较大的活性空间，总轨道数为 $\sim 200$ 的计算也可在一天内完成。

:::{warning}
该模块在栈上分配较大的内存块，可能超过某些操作系统的默认栈大小限制，详见[栈大小限制](sec:essentials.stacksize)。用户可解除这一限制，例如在 Linux 下使用 `ulimit -s unlimited`。具体做法取决于操作系统。
:::

(sec:modelchemistries.autoci.ricmrcc)=
```{index} RIC-MRCCSD, RIC-MRCC
```
## 重整化内收缩 MRCC（RIC-MRCCSD）

Feldmann 和 Reiher 提出的含单、双激发的重整化内收缩多参考耦合簇方法（RIC-MRCCSD）{cite}`feldmann2024ricmrcc` 是多参考耦合簇理论的一种高效且**满足大小一致性**的形式。NEVPT2 和 FIC-MRCC 分别需要最高至四体和五体的约化密度矩阵（RDM），而 RIC-MRCCSD 最高仅需**三体 RDM**，尤其适于大活性空间。Szenes 等人介绍的 ORCA 无自旋实现 {cite}`szenes2026ricmrcc` 在形式上与 **RHF-CCSD 具有相同的计算量标度**，可用于含大量轨道的体系。例如，使用单颗 32 核 CPU，以 CAS(12, 12) 计算含 809 个轨道的维生素 B12 模型的基态能量，用时不到四天。{cite}`szenes2026ricmrcc`

就精度而言，RIC-MRCC 通常优于 CASPT2 和 NEVPT2 等常规二阶微扰理论，见 {numref}`fig:autoci.ricmrcc.tm`。

(fig:autoci.ricmrcc.tm)=
```{figure} ../../images/ricmrcc-tm.*
:width: 100%
:alt: 过渡金属离子的激发能误差。

14 种过渡金属离子的激发能相对实验值的误差及总体平均绝对偏差（MAD）。比较了两种活性空间大小下多种多参考方法及不同流参数 $s$ 的 RIC-MRCCSD 结果。* 对于 CAS(3d + 4d) 活性空间，在 $s = 0.5$ 时，Co(III)、Ni(III) 和 Cu(III) 的 RIC-MRCCSD 未收敛，因此该 MAD 仅按 56 个态中其余的 44 个态计算。改编自 Szenes 等人的工作。{cite}`szenes2026ricmrcc`
```
RIC-MRCC 等多体 MRCC 方法容易出现收敛问题。RIC-MRCC 通过正则化振幅缓解这一问题，同时引入一个自由参数 $s$，默认为 $s=0.5$。调节该参数可使解从初始 CASSCF（$s=0$）平滑过渡到精确 MRCC（$s\to\infty$）。较小的值有利于稳定和收敛，较大的值可提高精度，但收敛更慢，甚至可能失败。{cite}`szenes2026ricmrcc` 如 {numref}`fig:autoci.ricmrcc.tm` 所示，当较大的活性空间包含双 d 壳层时，取 $s=0.5$ 会使某些态无法收敛。此时应减小流参数并重新计算。

(sec:modelchemistries.autoci.ricmrcc.theory)=
### 理论

RIC-MRCC 将 Evangelista 的驱动相似重整化群（DSRG）{cite}`li2019multiref` 推广到非酉相似变换。它采用式 {eq}`eq:MRCC-ansatz` 的内收缩波函数形式，将簇算符限制于单激发和双激发，并相对于 CAS 参考波函数写成广义正规序形式 {cite}`kutzelnigg1997wick`：

$$
\hat{T} = \sum_{k}^{\mathbb{H}} \sum_{c}^{\mathbb{P}} t^{c}_{k}\{\hat{a}^{c}_{k}\}  + \frac{1}{4} \sum_{kl}^{\mathbb{H}}\sum_{cd}^{\mathbb{P}} t_{kl}^{cd} \{\hat{a}^{cd}_{kl}\}
$$ (eq:modelchemistries.autoci.ricmrcc.cluster-operator)

其中，$\mathbb{H}$ 表示空穴空间，包括所有至少部分占据的轨道（内部轨道和活性轨道）；$\mathbb{P}$ 表示粒子空间，包括所有至少部分未占据的轨道（活性轨道和虚轨道）。本形式忽略仅涉及活性指标的激发。

利用簇算符对哈密顿算符作相似变换，再按 Baker--Campbell--Hausdorff 公式展开并截断至二重对易子：

$$
\overline{H} = e^{-\hat{T}} \hat{H}e^{\hat{T}} \approx \hat{H} + [\hat{H}, \hat{T}] + \frac{1}{2} [[\hat{H}, \hat{T}], \hat{T}],
$$ (eq:modelchemistries.autoci.ricmrcc.bch)

这是 MRCC 中常用的近似。{cite}`hanauer2011icmrcc,evangelista2011icmrcc`

常规 CC 理论通过将 Schrödinger 方程投影到激发组态上定义残差。对于多参考体系，激发空间中的线性相关使这一处理成为不稳定性的主要来源之一。RIC-MRCC 将 $\overline{H}$ 按多体算符展开以避免这一问题：

$$
\overline{H} = H_{0} + \sum_{pq}^{\mathbb{G}} \overline{H}^{p}_{q}\{\hat{a}^{p}_{q}\} + \frac{1}{4} \sum_{pqrs}^{\mathbb{G}} \overline{H}^{pq}_{rs} \{\hat{a}^{pq}_{rs}\}
$$ (eq:modelchemistries.autoci.ricmrcc.hbar-manybody)

令各矩阵元 $\overline{H}^{p}_{q}$ 和 $\overline{H}^{pq}_{rs}$ 为零，即可定义该方法的残差。所得方程仅在多参考情形下与投影方程不同；对于单参考波函数，两者相同。此外，为降低成本，经过选择后舍去部分开销大的方程，使活性空间最高仅需提供三体约化密度矩阵。{cite}`feldmann2024ricmrcc` 因此，该方法特别适合大活性空间计算。

:::{note}
RIC-MRCC 要求占据、活性和虚轨道空间分别采用半正则轨道。ORCA 自动对每个参考态执行这一正则化。
:::

(sec:modelchemistries.autoci.ricmrcc.flow)=
### 流参数与收敛

通过流参数 $s$ 对小能量分母作正则化。若分别以 $t_\nu$ 和 $r_\nu$ 表示振幅及其多体残差，则振幅更新为

$$
t_{\nu} \leftarrow (t_{\nu}\Delta_{\nu} + r_{\nu}) \frac{1 - e^{-s\Delta_{\nu}^{2}}}{\Delta_{\nu}}
$$ (eq:modelchemistries.autoci.ricmrcc.flow-update)

其中，$\Delta_\nu = \epsilon_k + \epsilon_l + \ldots - \epsilon_c - \epsilon_d$ 为广义 Møller--Plesset 分母，$\nu$ 为复合指标。分母趋于零时，乘在分子上的因子也趋于零，从而防止更新量发散。该方程引入了源于 DSRG 理论的自由参数 $s$，称为*流参数*，它通过衰减振幅来减轻侵入态的影响。增大 $s$ 可恢复更多相关能，但也会增加迭代不稳定的可能性。这种正则化有两个重要极限：
- 当 $s = 0$ 时，所有振幅均为零，得到参考 CAS 能量。
- 当 $s \rightarrow \infty$ 时，正则化作用完全消失，恢复完整的多体 MRCC 方程。

ORCA 通过 `%autoci` 块的 `Flow` 关键词指定 $s$。没有普遍最优的流参数。经验表明，默认值 $s=0.5$ 在精度和稳定性之间取得了较好的平衡，但对于高度简并的活性空间，可能需要更小的值才能确保收敛。{cite}`szenes2026ricmrcc`

(sec:modelchemistries.autoci.ricmrcc.example)=
### 输入示例

可在 `%autoci` 块中设置 `CIType RIC-MRCCSD` 或使用简单输入关键词 `! RIC-MRCCSD` 来选择 RIC-MRCCSD。与 AUTOCI 的其他多参考方法相同，活性空间和根的设置取自 `%casscf` 块，除非在 `%autoci` 中显式指定。以下采用 CAS(6,6) 参考计算 N$_2$ 的单重基态能量：

```orcainput
! def2-SVP

%casscf
  NEl 6
  NOrb 6
  Mult 1
  NRoots 1
end

%autoci
  CIType RIC-MRCCSD
  Flow 0.5             # default flow value
end

* xyz 0 1
N 0.0 0.0 0.0
N 0.0 0.0 1.1
*
```

(sec:modelchemistries.autoci.ficnevpt)=
## 完全内收缩 NEVPT（SD）
```{index} FIC-NEVPT
```

与前述 FIC-MRCI 和 FIC-MRCC 相比，微扰理论是一种成本较低的选择。通常在二阶展开水平就能合理描述电子相关。CASSCF 模块对二阶方法的高效实现可用于大分子和大活性空间。有关二阶变体的详细讨论和参考文献见 {ref}`sec:modelchemistries.nevpt2`。\
本节讨论 AUTOCI 提供的高阶 N 电子价态微扰理论（NEVPT）。程序计算全部积分并保存在磁盘上，因此实际应用规模限制在约 700 个原子轨道（AO）。内收缩方法通常涉及高阶约化密度矩阵。与 FIC-NEVPT2 一样，仅考虑单激发和双激发（SD）的高阶理论最高需要四阶约化密度矩阵。其构造可采用 {ref}`sec:modelchemistries.nevpt2` 中介绍的预筛选方法加速。{cite}`guo_nevpt2_approx1_2021,guo_nevpt2_approx2_2021` FIC-NEVPT4(SD) 的计算耗时与 FIC-NEVPT3 或 FIC-MRCI 的单次迭代相当。

自 ORCA 7.0 起，AUTOCI 还支持不完全活性空间参考波函数，包括限制性活性空间（RAS）、占据数受限的多活性空间（ORMAS），以及由单独选取的参考组态（CFG）构成的任意集合。

AUTOCI 还接入了通用单光子光谱（OPS）和准简并微扰理论（QDPT）驱动程序，使用户可在完全内收缩多参考框架下计算光谱、经相对论校正的电子态及磁性质。

相应性质分别通过 `%autoci` 块中的 `OPS` 和 `REL` 子块指定。

关于光谱性质和相对论处理的详细说明，分别见 {ref}`sec:spectroscopyproperties.ops` 和 {ref}`sec:spectroscopyproperties.qdpt_magnetic_properties.autoci`。


(sec:modelchemistries.autoci.ficnevpt.nevpt3)=
### FIC-NEVPT3
Angeli 等人详细介绍了 FIC-NEVPT3 方法。{cite}`angeli_nevpt3` 给定一阶波函数 $\Psi^{(1)}$，三阶能量可写为

$$E^{(3)}=\langle \Psi^{(1)}|V|\Psi^{(1)} \rangle.$$

(sec:modelchemistries.autoci.ficnevpt.nevpt4)=
### FIC-NEVPT4(SD)
四阶微扰理论需要二阶波函数，原则上涉及构成二阶相互作用空间的三重和四重激发。将这些激发纳入计算代价很高。这里介绍一种称为 FIC-NEVPT4(SD) 的近似方案，它仅使用一阶相互作用空间，即相对于参考波函数的单激发和双激发。Kempfer 等人对该方法进行了详细报道和分析。{cite}`kempfer_nevpt4sd` 以 $\Psi^{(2)}$ 表示二阶波函数，四阶能量可写为

$$E^{(4)} = \langle\Psi^{(1)}|V|\Psi^{(2)}\rangle - E^{(2)}\langle\Psi^{(1)}|\Psi^{(1)}\rangle.$$

上式中的第二项 $E^{(2)}\langle\Psi^{(1)}|\Psi^{(1)}\rangle$ 是重归一化项。如文献 {cite}`kempfer_nevpt4sd` 所述，在未精确计入四重激发时，该项会破坏大小一致性，因此默认将其舍去。

默认情况下，程序构造 4-RDM 并将其保存在内存中。按照 Kollmar 等人的方案 {cite}`kollmar_d4efficient_2021`，使用 `D4Step efficient` 关键词可避免显式构造 4-RDM。这样可减少内存占用，使较大活性空间的计算成为可能，但速度会降低。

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

 # Optional for larger active spaces: D4Step efficient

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

(sec:modelchemistries.autoci.ficnevpt.nevptx)=
### FIC-NEVPTX(SD)
```{index} FIC-NEVPTX
```
FIC-NEVPTX(SD) 将 FIC-NEVPT4(SD) 推广至任意阶。波函数在 CASSCF 参考态的内收缩单激发和双激发空间中展开，与 FIC-NEVPT2 的空间相同。详细理论见 Sivalingam 和 Neese 的工作。{cite}`sivalingam2026nevptx` 利用波函数校正 $\Psi^{(n)}$，根据 Wigner 的 $2n+1$ 关系可得到偶数阶和奇数阶的能量贡献：

$$E^{(2n)} = \langle \Psi^{(n-1)}|V|\Psi^{(n)} \rangle,$$ (eqn:modelchemistries.autoci.ficnevpt.nevptx.even)

$$E^{(2n+1)} = \langle \Psi^{(n)}|V|\Psi^{(n)} \rangle.$$ (eqn:modelchemistries.autoci.ficnevpt.nevptx.odd)

递推从 FIC-NEVPT2 的一阶波函数开始，直至达到目标阶数。计算开销主要来自 sigma 向量 $\sigma_K = \langle K|V|\Psi^{(n)} \rangle$，其计算最高涉及四阶约化密度矩阵。由于该向量可在相邻各阶间复用，求 $m$ 阶能量时，除初始 FIC-NEVPT2 步骤外仅需约 $m/2$ 次 sigma 向量求值。

与 FIC-NEVPT4(SD) 一样，此处略去重归一化项，使方法在每一阶均近似满足大小一致性。在无穷阶极限，展开趋向 [FIC-CEPA(0)](sec:modelchemistries.autoci.ficmrci) 波函数。级数的第 5 至 10 阶给出的能量已介于 MRCCSD 与 FIC-CEPA(0) 之间，从第 7 阶起实际上已达到 FIC-CEPA(0) 极限。{cite}`sivalingam2026nevptx` {numref}`fig:autoci.ficnevpt.nevptx.n2` 展示了 N$_2$ 基态的收敛情况。

(fig:autoci.ficnevpt.nevptx.n2)=
```{figure} ../../images/nevptx_n2.*
:width: 100%
:alt: N2 基态的 FIC-NEVPTX(SD) 级数向 FIC-CEPA(0) 极限收敛的情况。

N$_2$ 基态（CAS(6,6)，cc-pVDZ，$r = R_\mathrm{e}$）的 FIC-NEVPTX(SD) 相关能随微扰阶数 $n$ 增大而收敛的情况。图中同时给出近似全 CI（ICE）和 MRCCSD 能量以供参考。插图放大了收敛区域。
```

与 FIC-NEVPT3 和 FIC-NEVPT4(SD) 不同，此处须指定微扰阶数。在 `%autoci` 块中设置 `CIType FIC-NEVPTX(SD)` 选择 FIC-NEVPTX(SD)，通过 `NEVPTOrder` 关键词指定最高能量阶数：

```orcainput
!cc-pvdz 

# get CASSCF orbitals and define the states
%casscf
    nel 6
    norb 6
    mult 1
    nroots 1
end


# run NEVPTX(SD)
%autoci
# CAS settings are automatically copied from the %casscf block, if 
# not defined in %autoci

 citype fic-nevptx(sd)
 NEVPTOrder 50       # compute the correlation energy up to (and including) order 50

# optional parameters
 nthresh 1e-6        # default removal of linear dependencies in the IC-CSFs
 D3TPre        1e-14 # default density truncation of the 3-RDM
 D4TPre        1e-14 # default density truncation of the 4-RDM

 Density  Unrelaxed  # compute the unrelaxed density (not default).
end

# N2 molecule
* xyz 0 1
N 0 0 0
N 0 0 1.098
*
```

输出逐阶列出能量贡献，以及累积相关能（EC）和总能量（ETOT）：

```orca
 ---------------------
 NEVPT50(SD) Results:
 ---------------------
 E(  0)  =   -109.090491750 Eh
 E(  1)  =      0.000000000 Eh
 E(  2)R =     -0.157508212 Eh  ->> NEVPT  2(SD): EC=    -0.157508212 Eh   ETOT=  -109.247999963 Eh
 E(  3)R =     -0.021606542 Eh  ->> NEVPT  3(SD): EC=    -0.179114754 Eh   ETOT=  -109.269606504 Eh
 E(  4)R =     -0.007640288 Eh  ->> NEVPT  4(SD): EC=    -0.186755042 Eh   ETOT=  -109.277246792 Eh
 E(  5)R =     -0.002567894 Eh  ->> NEVPT  5(SD): EC=    -0.189322936 Eh   ETOT=  -109.279814686 Eh
 ...
 E( 50)R =     -0.000000000 Eh  ->> NEVPT 50(SD): EC=    -0.191744498 Eh   ETOT=  -109.282236248 Eh

 --------------------------------- NEVPT Energy ---------------------------------
 WRef(C0)                                   ...   0.91368976
 E(0)                                       ... -109.09049175
 E(CORR)                                    ...  -0.19174450
 ETOT                                       ... -109.28223625
```

其中二阶能量对应 FIC-NEVPT2 相关能，四阶能量对应 FIC-NEVPT4(SD)，依此类推。

## FIC 形式的未弛豫密度与自然轨道
FIC-NEVPT4(SD)、FIC-NEVPTX(SD)、FIC-MRCC 及 FIC-MRCI 各变体的波函数具有一组共同的激发参数。这些方法均可计算（线性化的）未弛豫密度（`density unrelaxed`）。设置 `!KeepDens` 后，密度会存入密度容器（磁盘上的 **.densities** 文件），可由 [`orca_plot` 程序](sec:utilities.plot)读取。密度名称反映自旋多重度、根编号及实际使用的方法。下面节选自“orca_plot jobname.densities”的输出：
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
其中编号 8–10 的密度是用 FIC-NEVPT4(SD) 对前三个三重态根计算得到的未弛豫密度。利用未弛豫密度可生成自然轨道（`natorbs true`）。得到的轨道文件为以 .nat 结尾的 .gbw 格式文件，可用于进一步分析，例如使用 [MultiWFN 程序](https://pubs.aip.org/aip/jcp/article/161/8/082503/3309709/A-comprehensive-electron-wavefunction-analysis)。


```orca
!FIC-NEVPT4(sd)
...
%autoci
  Density  Unrelaxed  # compute the unrelaxed density
  natorbs true        # generate natural orbitals
end
```

(sec:modelchemistries.autoci.incomplete_active_spaces)=
### 不完全活性空间与光谱性质

除完全活性空间（CAS）参考波函数外，AUTOCI 也支持通过 `%casscf` 块的 `refs` 子块定义更一般的参考空间。

可采用以下方式定义参考空间：

- 完全活性空间（CAS）。
- 限制性活性空间（RAS）。
- 占据数受限的多活性空间（ORMAS）。
- 由逐一选定的参考组态（CFG）构成的任意集合。

AUTOCI 从 `%casscf` 块继承参考空间的定义，因此可将完全内收缩多参考相关方法用于选定的电子组态及受限的激发空间。

对于基于不完全活性空间参考态的微扰计算，用 `CASCI_Approx true` 启用全秩形式，以计入不完全参考空间带来的额外高阶约化密度矩阵贡献。

#### 限制性活性空间（RAS）

对于 12 个电子分布于 8 个活性轨道的参考空间，可按如下方式划分 RAS：

```orcainput
%casscf
  nel    12
  norb    8
  mult    3,1
  nroots  5,5

  refs
    RAS(12: 4 1 / 4 / 0 0)
  end

  PTSettings
    CASCI_Approx true
  end
end
```

本例中，前四个轨道组成 RAS1，至多允许一个空穴；其余四个轨道组成 RAS2。没有定义 RAS3 轨道。

#### 占据数受限的多活性空间（ORMAS）

也可采用更一般的 ORMAS 划分来定义参考空间：

```orcainput
%casscf
  nel    12
  norb    8
  mult    3,1
  nroots  5,5

  refs
    ORMAS(12: 4 7 8 / 4 4 5)
  end

  PTSettings
    CASCI_Approx true
  end
end
```

这里将活性空间分为两组，每组四个轨道。在活性电子总数为 12 的约束下，第一组含 7 至 8 个电子，第二组含 4 至 5 个电子。

对于这一组特定占据限制，RAS 与 ORMAS 定义给出的参考组态空间等价。

#### 逐一选定参考组态

如果需要更具体地限制参考波函数，可在 `refs` 子块中显式定义各个组态。

每个组态由活性轨道的占据数指定。所有与所指定组态和自旋多重度相容的自旋适配组态态函数（CSF）均纳入参考 CI 展开。

这种做法特别适合关注特定电子激发类别的光谱研究，例如配体场激发、电荷转移或芯激发组态。

#### 光谱与磁性质

AUTOCI 模块接入了通用单光子光谱（OPS）和准简并微扰理论（QDPT）驱动程序。

可通过 `OPS` 子块请求计算光吸收谱和圆二色谱：

```orcainput
%autoci
  CIType FIC-NEVPT2

  OPS
    DoUV true
    DoCD true
  end
end
```

可通过 `REL` 子块请求计算自旋–轨道耦合及磁性质：

```orcainput
%autoci
  CIType FIC-NEVPT2

  REL
    DoSOC     true
    DoSSC     true
    DoGTensor true
    DoDTensor true
  end
end
```

两个子块可在同一次 AUTOCI 计算中使用，从而联合研究光学和磁性质。

可用光谱选项的详细说明见 {ref}`sec:spectroscopyproperties.ops`。

关于经相对论校正的电子态、磁性质和磁圆二色性的计算，见 {ref}`sec:spectroscopyproperties.qdpt_magnetic_properties.autoci`。


(sec:modelchemistries.autoci.misc)=
## 其他功能

(sec:modelchemistries.autoci.misc.rohf)=
```{index} AUTOCI; ROHF
```
### ROHF
对于 [ROHF 参考波函数](sec:modelchemistries.hftype.rohf)，当前版本仅支持 CISD 计算。但可将 `RunROHFasUHF` 设为 true，以 ROHF 参考轨道运行 UHF 模块。仅当参考确实为 ROHF 时，这一做法才有意义。例如，下例用 ROHF SCF 计算的轨道运行 AutoCI UHF CCSD 模块，在 CCSD 水平计算超精细耦合的各向同性部分：

```orcainput
! ROHF def2-SVP TightSCF PModel AUTOCI-CCSD

%autoci
    RunROHFasUHF True
end

* xyz 0 2
Cu  0.0  0.0  0.0
*

%eprnmr nuclei = all Cu {aiso} end
```

如果要测试模块本身且参考波函数保持不变，可将变换后的 MO 积分保存在磁盘上（`KeepInts`），并在后续计算中复用（`UseOldInts`）。程序仅检查磁盘上积分的维数是否与当前问题匹配，用户须自行确认数据适用。

(sec:modelchemistries.autoci.misc.fcidump)=
```{index} AUTOCI; FCIDump 导入
```
### 导入 MO 积分

在 AUTOCI 能量计算中，也可从 FCIDUMP 格式文件导入分子轨道基中的积分。{cite}`Knowles1989`

```orca
%autoci
  FCIDumpFile "job.fcidump"
end
```

这样可跳过从 AO 基到 MO 基的积分变换，对于仅含少数活性轨道的 AUTOCI 计算尤为方便。可通过给出第一个活性内部轨道和最后一个活性虚轨道来指定活性轨道窗口：
```orca
%autoci
  FC_FirstInternal 3
  FC_LastVirtual 8
end
```

如果已在 [`%scf` 块](sec:essentials.scf.leanscf.trah.orbitalwindow)中指定活性轨道窗口，AUTOCI 将使用与 [SCF 程序](sec:essentials.scf)相同的窗口。

CASSCF 程序配合[试运行选项](sec:modelchemistries.casscf.basic.externalci)可写出 FCIDUMP 文件。

FCIDUMP 文件 {cite}`Knowles1989` 中提供的积分仅针对[限制性波函数](sec:modelchemistries.hftype)计算。对于**非限制性** UHF AUTOCI 能量计算，导入的积分会从初始 MO 基（例如通过 [MORead](sec:essentials.initialguess.restart) 提供）即时变换到最终的 UHF MO 基。

:::{warning}
在 UHF 计算中从 FCIDUMP 文件导入 MO 积分时，请确保 [MORead](sec:essentials.initialguess.restart) 提供的初始 MO 基与文件中积分所用的 MO 基相同！
:::

(sec:modelchemistries.autoci.keywords)=
```{index} AUTOCI; 关键词
```
## 关键词

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:modelchemistries.autoci.keywords.simple)=
:::{table} AUTOCI 方法的简单输入关键词
:class: footnotesize
| 关键词 | 说明 |
|:--------------------|:----------------------------------------------------------------------------------------------|
| `AUTOCI-<method>`   | 启用 AUTOCI 单参考电子相关模块并禁用 MDCI |
| `FIC-MRCI`          | 运行 MRCI |
| `FIC-CEPA(0)`     | 运行 MRCEPA (0) |
| `FIC-ACPF`        | 运行 MRACPF |
| `FIC-AQCC`        | 运行 MRAQCC |
| `FIC-DDCI3`         | 运行 MRCI，略去 2h2p 类 |
| `FIC-MRCC`          | 运行 MRCCSD |
| `RIC-MRCCSD`        | 运行 RIC-MRCCSD |
| `FIC-NEVPT2`        | 运行 NEVPT2 |
| `FIC-NEVPT3`        | 运行 NEVPT3 |
| `FIC-NEVPT4(SD)`    | 运行 NEVPT4(SD) |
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
* - {rspan}`31` `CIType`
  - `CID`
  - {rspan}`31` 电子相关方法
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
* - `RIC-MRCCSD`
* - `FIC-NEVPT2`
* - `FIC-NEVPT3`
* - `FIC-NEVPT4(SD)`
* - `FIC-NEVPTX(SD)`
* - `MP2`
* - `MP3`
* - `MP4(SDQ)`
* - `MP4`
* - `MP5`
* - `STol`
  - 1e-6
  - 残差收敛容差
* - `Flow`
  - 0.5
  - RIC-MRCCSD 的流参数 $s$
* - `NEVPTOrder`
  - `<integer>`
  - FIC-NEVPTX(SD) 展开的最高能量阶数
* - `LevelShift`
  - 0.2
  - DIIS 更新或能量分母使用的能级位移
* - `MaxIter`
  - 50
  - 最大迭代次数
* - `MaxDiis`
  - 5
  - DIIS 保留的历史向量数
* - `LambdaSolver`
  - `DIIS`, `POPLE`, `BHP22`
  - 未扰动 CC 乘子方程的求解器
* - `RespSolver`
  - `DIIS`, `POPLE`, `BHP22`, `GMRES`
  - CC 响应方程的求解器，默认使用 Pople
* - `SOC2`
  - `true`
  - 在 CC g 张量计算中显式计入双电子 SOC；要求使用公共规范原点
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
* - `D4Step`
  - `efficient`
  - 避免显式构建 4-RDM，以增加计算时间为代价降低内存需求。默认在内存中保存 4-RDM。仅适用于 FIC-NEVPT4(SD)。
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
  - {rspan}`3` 要生成的一体密度类型
* - `linearized`
* - `unrelaxed`
* - `relaxed`
* - {rspan}`3` `Density2`
  - `none`
  - {rspan}`3` 要生成的二体密度类型
* - `linearized`
* - `unrelaxed`
* - `relaxed`
* - `QuintetDensity`
  - `relaxed`
  - 为采用 `DSS quintet` 的 `%eprnmr DTensor ss` 计算生成轨道弛豫的五重态密度
* - `KeepDens2`
  - `false`
  - 计算结束后在磁盘上保留 2RDM 文件
* - `NatOrbs`
  - `false`
  - 生成自然轨道（部分方法不支持）
* - `FC_FirstInternal`
  - `<int>`
  - 第一个内部轨道（默认值：-1，表示不启用）。轨道编号从 0 开始。
* - `FC_LastVirtual`
  - `<int>`
  - 最后一个虚轨道（默认值：-1，表示不启用）。轨道编号从 0 开始。
* - `FCIDumpFile`
  - `<string>`
  - 含有 FCIDUMP 格式 MO 积分的文件名
:::
:::{raw} latex
\endgroup
:::
[^1]: 这与文献 {cite}`Hanauer2011` 中的方案 A 类似。
