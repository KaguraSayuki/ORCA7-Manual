```{index} 激发态动力学（ESD）
```

(sec:spectroscopyproperties.esd)=
# 激发态动力学

ORCA 现可通过新的 `ORCA_ESD` 模块计算涉及激发态的动力学性质，包括吸收光谱、荧光与磷光的速率及光谱，以及共振拉曼光谱。我们采用路径积分方法处理动力学，解析求解来自量子电动力学、形式类似于费米黄金规则的方程（见 {ref}`sec:spectroscopyproperties.esd`），具体方法见我们近期发表的论文 {cite}`de_souza_fluor_2018,de_souza_phosp_2019`。这些速率的计算对原子核的简正振动模式采用谐振近似。只要该近似成立，结果就与实验数据十分接近。

这一理论可实现 `ORCA_ASA` 的大部分功能，还可处理更多情形，例如在禁阻跃迁中计入振电耦合（即 Herzberg–Teller 效应，简称 HT）、考虑不同电子态的振动模式之间的 Duschinsky 旋转，以及在不同坐标系中求解方程。此外，还提供七种新方法来获得激发态的几何结构和 Hessian 矩阵，不一定需要优化激发态几何结构。可用的关键词和选项很多，但大多数默认设置已能给出良好的结果。下面从吸收光谱开始，通过具体算例说明用法。完整的关键词列表和详细说明见 {ref}`sec:spectroscopyproperties.esd`。

(sec:spectroscopyproperties.esd.absorption)=
## 吸收光谱
```{index} 使用 ESD 计算吸收光谱
```


(sec:spectroscopyproperties.absorption.model)=
### 理想模型：绝热 Hessian（AH）

要预测包含全部振电跃迁的吸收或发射速率，理想情况下需要同时获得基态（GS）和激发态（ES）的几何结构及 Hessian 矩阵。以苯的吸收光谱为例：在波长大于 220 nm 的区域，苯有一条吸收带，对应于激发至 S1 态的对称性禁阻跃迁。预测过程很直接。基态信息可由以下计算获得（见 {ref}`sec:structurereactivity.optimization`）：

```orcainput
!B3LYP DEF2-SVP OPT FREQ
* XYZFILE 0 1 BEN.xyz
```

S1 激发态的信息则由以下计算获得（见 {ref}`sec:spectroscopyproperties.tddft.geometry`）：

```orcainput
!B3LYP DEF2-SVP OPT FREQ
%TDDFT
  NROOTS   5
  IROOT    1
END
* XYZFILE 0 1 BEN_S1.xyz
```

这里假定采用 DFT/TD-DFT，也可以使用其他方法（见 {ref}`sec:spectroscopyproperties.esd.tips`）。得到两个态的 Hessian 矩阵后，可按如下方式调用 ESD 模块：

```orcainput
!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)
%TDDFT
  NROOTS     5
  IROOT      1
END
%ESD
  GSHESSIAN  "BEN.hess"
  ESHESSIAN  "BEN_S1.hess"
  DOHT       TRUE
END
* XYZFILE 0 1 BEN.xyz
```

:::{Important}
调用 ESD 模块时，输入的几何结构必须与基态 Hessian 文件中的几何结构一致。可从几何优化后的 .xyz 文件读取，也可直接从 .hess 文件复制（若取自 .hess 文件，请在输入中指定 BOHRS，以正确处理坐标单位）。
:::

此处必须给出两个 Hessian 文件的名称，并将 DOHT 设为 TRUE，因为苯的第一个跃迁受对称性禁阻，振子强度仅为 2e-6。因此，跃迁强度全部来自振电耦合（HT 效应）{cite}`de_souza_fluor_2018`。对于具有强允许跃迁的分子，此参数通常可保留默认值 FALSE。程序会输出部分计算细节，包括为求取 HT 分量而计算跃迁偶极矩导数的过程，并将光谱保存为 BASENAME.spectrum。

```orca
Energy                 TotalSpectrum          IntensityFC            IntensityHT
10807.078728           2.545915e-02           2.067393e-07           2.545894e-02
10828.022679           2.550974e-02           2.071508e-07           2.550954e-02
10848.966630           2.556034e-02           2.075624e-07           2.556013e-02
...
```

强度数据的第一列给出总光谱，另两列分别列出 Franck–Condon（FC）和 Herzberg–Teller（HT）部分的贡献。可以看到，本例的 FC 强度不到 HT 强度的 1%，可见计入 HT 效应十分重要。需要注意的是，从理论上讲，这些吸收强度对应于实验测得的 $\varepsilon$（单位为 L mol cm$^{-1}$），其数值取决于谱线线型。使用任意绘图软件绘制 TotalSpectrum 列，即可得到下方 {numref}`fig:esd_ben_abs` 中标为 Full AH spectrum 的蓝色光谱。

(fig:esd_ben_abs)=
```{figure} ../../images/esd_ben_abs.*
苯的实验吸收光谱（左侧黑线）与使用 ORCA_ESD 在不同势能面近似下预测的光谱。
```

即使全部采用默认设置，所得光谱也与 298 K 下的实验结果非常接近。通过调整线型等参数，还可进一步改善结果，详见 {ref}`sec:spectroscopyproperties.esd.fluorescence` 和 {ref}`sec:spectroscopyproperties.esd`。

::: {note}

-   ORCA_ESD 的路径积分方法比逐一计算所有强度不可忽略的振电跃迁这一传统方法快得多 {cite}`santoro2007jcp`。对于大体系，这一优势尤为明显：具有可观强度的振电跃迁数目可能呈指数增长，而本方法的计算量仍只按多项式增长（在有利情况下甚至接近线性增长 {cite}`de_souza_fluor_2018`）。代价是无法再从光谱中直接读出振电态的组成，也就是说，要对谱峰进行归属，还需要额外计算。不过，要判断某个振动模式对某一谱峰是否有贡献，可以去掉若干模式后重新进行 ESD 计算，观察该峰是否仍然存在。使用 MODELIST 或 SINGLEMODE 关键词可方便地完成这一操作。更多信息见 {ref}`sec:spectroscopyproperties.esd`。

-   Huang–Rhys 因子可用于定性和定量分析各振动模式对振动分辨光谱的贡献，也是分析各模式对跃迁速率常数贡献的重要工具（下文将讨论）。在 %ESD 模块中将 PRINTLEVEL 设为 3 或更高即可输出这些因子。
:::

当然，如果发生根翻转，并不总能获得激发态（ES）几何结构；对于大体系，求取该结构也可能代价过高。为此，人们发展了若干激发态势能面（PES）的近似方法。

(sec:spectroscopyproperties.esd.absorption.vg)=
### 最简单的模型：垂直梯度（VG）

最简单的近似称为垂直梯度（VG）。它假定激发态（ES）的 Hessian 矩阵与基态（GS）相同，并根据激发态梯度和该 Hessian 矩阵，通过一次拟牛顿步或增广 Hessian 步（此处的默认选择）外推激发态几何结构。此外，在这种情况下还采用最简单的位移振子（DO）模型，从而可快速完成计算 {cite}`de_souza_fluor_2018`。要使用这一级近似，只需提供如下输入：

```orcainput
!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)
%TDDFT
  NROOTS     5
  IROOT      1
END
%ESD
  GSHESSIAN  "BEN.hess"
  DOHT       TRUE
  HESSFLAG   VG    #DEFAULT
END
* XYZFILE 0 1 BEN.xyz
```

注意：如果未指定 GSHESSIAN，程序会自动查找 BASENAME.hess 文件。

必须选择 ORCA 中的一种方法来计算激发态信息。此处使用 TD(A)-DFT 并指定 IROOT 1，以计算第一激发态的性质。目前，只有 TD(A)-DFT 能提供激发态的解析梯度；若选择其他方法，程序将自动强制使用 NUMGRAD。

:::{Important} 
请注意，对于 STEOM-DLPNO-CCSD 等方法，计算数值梯度十分耗时。在这种情况下，我们建议使用 DFT/TD-DFT 的 Hessian 矩阵，仅使用较高层次的方法进行单点计算。
:::

如果设置正确，常规单点计算结束后，ORCA 会启动 ESD 模块，依次求取激发态（ES）几何结构、计算导数并预测光谱。所得归一化光谱为 {numref}`fig:esd_ben_abs` 中的红线。由于模型十分简单，预测的光谱也相应简化。对于较大的分子，这一局限影响较小，但本例表明，采用复杂程度介于两者之间的模型可能更有益。

(sec:spectroscopyproperties.esd.absorption.ahas)=
### 改进的模型：单步后的绝热 Hessian（AHAS）

在完整优化几何结构与使用同一 Hessian 矩阵只走一步之间，有一种合理的折中做法：先走一步，再在所得几何结构处重新计算激发态 Hessian 矩阵。这里将该方法称为单步后的绝热 Hessian（AHAS）。在本测试中，可使用以下输入调用它：

```orcainput
!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)
%TDDFT
  NROOTS     5
  IROOT      1
END
%ESD
  GSHESSIAN  "BEN.hess"
  DOHT       TRUE
  HESSFLAG   AHAS
END
* XYZFILE 0 1 BEN.xyz
```

所得光谱对应于 {numref}`fig:esd_ben_abs` 中的绿线。可以看出，它与完整优化几何结构后用 AH 方法得到的光谱十分相似。尽管 AHAS 不是默认方法，但根据我们的经验，非常值得推荐 {cite}`de_souza_fluor_2018`。该方法还有一个优点：在激发态结构处通过笛卡尔位移计算数值 Hessian 矩阵时，可同时求得跃迁偶极矩对这些位移的导数，随后即可方便地将其变换到相应的振动模式。

注意：本方法始终使用在**末态**几何结构处求得的跃迁偶极矩。对于吸收过程，末态为激发态，因此 AHAS 在激发态几何结构处计算导数。对于荧光，默认在基态几何结构处重新计算导数。为节省时间，也可设置 CONVDER TRUE，将导数直接从激发态变换至基态，但这是一种近似。详见 {ref}`sec:spectroscopyproperties.esd`。

(sec:spectroscopyproperties.esd.absorption.other)=
### 其他势能面选项

HESSFLAG 还可指定其他几种方法。例如，可在基态几何结构处计算激发态的垂直 Hessian 矩阵，然后走一步，这就是**垂直 Hessian 方法（HESSFLAG VH）**。该方法不假设激发态初始 Hessian 矩阵等于基态 Hessian 矩阵，因此预计能给出更好的几何更新步。不过，此处并非激发态势能面的极小点，因此用这个垂直 Hessian 矩阵很可能得到负频率。默认情况下，ORCA 会将负频率转为正值，并在有频率低于 -300 cm$^{-1}$ 时发出警告。也可在 %ESD 中将 IFREQFLAG 设为 REMOVE，以完全移除这些频率及其在基态中对应的频率；设为 LEAVE 则保留负值。请务必检查负频率的数目，因为奇数个负频率可能导致关联函数计算出现问题。

如果激发态是局域的，又希望避免重新计算整个 Hessian 矩阵，可采用**混合 Hessian（HH）**方法。此时只对 %FREQ 块中 HYBRID_HESS 指定的原子重新计算激发态 Hessian 矩阵（见 {ref}`sec:structurereactivity.frequencies`）。HH 方法以基态 Hessian 矩阵为基础，更新指定原子所对应的部分。可在几何更新步之前或之后执行这项计算，分别称为**单步前混合 Hessian（HESSFLAG HHBS）**和**单步后混合 Hessian（HESSFLAG HHAS）**。采用这两种选项时，程序均会按需沿振动模式重新计算导数。

另一种方法是比较激发态与基态的 Hessian 矩阵，选择性地重新计算有差异的频率。程序根据基态 Hessian 矩阵施加位移，并计算相应的能量变化。如果预测的振动模式与实际模式吻合，预测的能量变化就应当准确。如果两者的差异超过指定阈值，程序就计算梯度，并据此重新计算该模式的频率。最后，由**更新后的频率（UF）**和原始基态 Hessian 矩阵构造激发态 Hessian 矩阵。

与数值计算激发态 Hessian 矩阵的常规做法相比，这种方法可尽量减少激发态梯度的计算次数，从而加快计算。默认的频率误差检查阈值约为 20%。可通过 UPDATEFREQERR 调整阈值；例如，在 %ESD 中将 UPDATEFREQERR 设为 0.5，允许的误差就放宽至 50%。可选择**单步前更新频率（HESSFLAG UFBS）**或**单步后更新频率（UFAS）**。跃迁偶极矩导数与频率更新同步计算。

注意：以上所有选项同样适用于荧光和共振拉曼光谱。

(sec:spectroscopyproperties.esd.absorption.rotat)=
### Duschinsky 旋转

激发态的振动模式有时可表示为基态振动模式的线性组合（见 {ref}`sec:spectroscopyproperties.sec:esd.absorption.theory`）。文献中将这一现象称为 Duschinsky 旋转 {cite}`duschisnky_notitle_1937`。ORCA_ESD 的理论框架可以计入这一效应，使模型更接近实际情况，但计算开销也随之增大。

设置 USEJ TRUE 即可启用此功能；否则旋转矩阵 J 默认为单位矩阵。以苯为例，尽管这一效应不算显著，但计入旋转后，各峰强度之比与实验数据的吻合程度有明显改善。对于其他体系，尝试这一选项可能会发现更显著的影响。

(fig:esd_ben_abs_J)=
```{figure} ../../images/esd_ben_abs_J.*

苯的实验吸收光谱（左侧黑线）以及 Duschinsky 旋转对光谱的影响。
```

(sec:spectroscopyproperties.esd.absorption.temp)=
### 温度效应

本模型精确计入了温度所决定的 Boltzmann 布居分布的影响 {cite}`de_souza_fluor_2018`。默认温度为 298.15 K，也可通过 %ESD 中的 TEMP 参数指定其他温度。需要注意，在接近 0 K 时可能遇到数值问题。例如，若在模拟 5 K 光谱时遇到困难，或希望预测喷射冷却光谱，可将 TEMP 设为 0，以启用专用于 T=0 K 的方程。

如 {numref}`fig:esd_ben_abs_temp` 所示，0 K 时没有热带，谱峰较少；在 600 K 时，由于基态各振动能级的布居分布发生变化，可发生的跃迁多得多。

(fig:esd_ben_abs_temp)=
```{figure} ../../images/esd_ben_abs_temp.*

苯在不同温度下的预测吸收光谱。
```

(sec:spectroscopyproperties.esd.absorption.multistate)=
### 多态光谱

若要预测包含多个电子态贡献的光谱，应略去各模块中的 IROOT，改用 %ESD 中的 STATES。例如，要预测气相芘的吸收光谱并计入前二十个态，可作如下设置：

```orcainput
!B3LYP DEF2-TZVP(-F) TIGHTSCF ESD(ABS)
%TDDFT
  NROOTS     20
END
%ESD
  GSHESSIAN  "PYR.hess"
  ESHESSIAN  "PYR_S1.hess"
  DOHT       TRUE
  STATES     1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20
  UNIT       NM
END
* XYZFILE 0 1 PYR.xyz
```

这一输入得到的光谱见 {numref}`fig:esd_pyr`。程序将各态的光谱分别保存为 BASENAME.spectrum.root1、BASENAME.spectrum.root2 等，并将各态光谱相加得到的总光谱保存为 BASENAME.spectrum。

(fig:esd_pyr)=
```{figure} ../../images/esd_pyr.*

298 K 下气相芘的预测吸收光谱（蓝色实线）与实验光谱（灰色虚线）的比较。
```

注意：UNIT 控制输出光谱横轴的单位，可取 CM-1、NM 或 EV。该设置仅影响输出，输入始终应以 cm$^{-1}$ 为单位。

(sec:spectroscopyproperties.esd.fluorescence)=
## 荧光速率与光谱
```{index} 使用 ESD 计算荧光速率, 使用 ESD 计算荧光光谱
```

(sec:spectroscopyproperties.esd.fluorescence.general)=
### 概述

与上述吸收光谱的计算类似，在主输入行中指定 ESD(FLUOR) 即可预测荧光速率和光谱。通过设置相应的 HESSFLAG，可选用前述任一种方法获得势能面（PES）。主要区别在于，计算荧光所用的跃迁偶极矩必须对应于基态（GS）的几何结构，其余设置基本相同。

(fig:esd_ben_full)=
```{figure} ../../images/esd_ben_full.*

298.15 K 下苯在己烷中的预测吸收光谱（右）和发射光谱（左）。
```
如 {numref}`fig:esd_ben_full` 所示，荧光光谱也与实验数据十分吻合 {cite}`de_souza_fluor_2018`。与前面给出的光谱相比，{numref}`fig:esd_ben_full` 中的吸收光谱有所不同。这是因为此处的实验是在溶剂中进行的，因此我们调整了线宽，以便与实验数据相符。

注意：实验线型常随实验装置而异，可通过 LINEW 调整线宽（单位为 cm$^{-1}$）。LINES 控制线型函数，有四种选择：DELTA（Dirac δ 函数）、LORENTZ（默认值）、GAUSS（高斯函数）以及 VOIGT（Voigt 线型，由高斯函数和洛伦兹函数的乘积得到）。

注意 2：可用 DELE 和 TDIP 输入更高理论水平下计算的绝热激发能（切勿使用垂直激发能！）和跃迁偶极矩。这样，对于开销较大的 Hessian 矩阵计算，尤其是激发态 Hessian 矩阵，可采用较低的理论水平，同时兼顾精度。详见 {ref}`sec:spectroscopyproperties.esd.absorption.custom`。

如需分别控制高斯（GAUSS）和洛伦兹（LORENTZ）分量的线型，可用 LINEW 设置洛伦兹线宽，用 INLINEW 设置高斯线宽（“I”代表非均匀线宽，即 Inhomogeneous Line Width）。

```orcainput
!B3LYP DEF2-SVP TIGHTSCF ESD(FLUOR)
%TDDFT
  NROOTS     5
  IROOT      1
END
%ESD
  GSHESSIAN  "BEN.hess"
  ESHESSIAN  "BEN_S1.hess"
  DOHT       TRUE
  LINES      VOIGT
  LINEW      75
  INLINEW    200
END
* XYZFILE 0 1 BEN.xyz
```

注意：LINEW 和 INLINEW 本身并非相应曲线的半高全宽（$FWHM$）。它们与半高全宽的关系如下：
$FWHM_{lorentz} = 2 \times LINEW$;
$FWHM_{gauss} = 2.355 \times INLINEW$.

VOIGT 曲线的半高全宽关系稍复杂，可由另外两种线型的半高全宽近似表示为：
$FWHM_{voigt} = 0.5346 \times FWHM_{lorentz} + \sqrt{(0.2166 \times FWHM_{lorentz}^2 + FWHM_{gauss}^2) }$.

(sec:spectroscopyproperties.esd.fluorescence.rates)=
### 速率与算例

在主输入行选择 ESD(FLUOR) 后，程序会在输出末尾给出荧光速率，并分别列出 Franck–Condon（FC）和 Herzberg–Teller（HT）机制的贡献。如果使用 CPCM，程序会按照 Strickler 和 Berg 的处理方法，将速率乘以折射率的平方 {cite}`strickler_relationship_1962`。

若计算速率时未使用 CPCM，但仍希望考虑溶剂效应，请将最终速率乘以上述因子。下面摘录了采用 CPCM（溶剂为己烷）时的部分计算输出：

:::{Warning} 
当 ESD 同时使用 CIS/TD-DFT 和溶剂化模型时，CPCMEQ 默认设为 TRUE，因为激发态应处于平衡条件下！详见 {ref}`sec:spectroscopyproperties.tddft.lrcpcm`。
:::

```orcainput
...
          ***Everything is set, now computing the correlation function***

Homogeneous linewidht is:			50.00 cm-1
Number of points:				131072
Maximum time:					1592.65 fs
Spectral resolution:				3.33 cm-1
Temperature used:				298.15 K
Z value:					5.099843e-42
Energy difference:				41049.37 cm-1
Reference transition dipole (x,y,z):		(0.00004 0.00000),
                                    		(0.00002 0.00000),
                                    		(-0.00058 0.00000) 
Calculating correlation function:		...done
Last element of the correlation function:	0.000000,-0.000000
Computing the Fourier Transform:		...done

The calculated fluorescence rate constant is	1.688355e+06 s-1*
with 0.00% from FC and 100.00% from HT

*The rate is multiplied by the square of the refractive index

The fluorescence spectrum was saved in		BASENAME.spectrum
```

在我们的一篇理论研究论文中，我们对 {numref}`fig:esd_molecules_fluor` 所示的一组分子进行了荧光速率计算。{numref}`fig:esd_kF_fluor` 汇总了使用前述几种势能面（PES）方法所得的结果。

(fig:esd_molecules_fluor)=
```{figure} ../../images/esd_molecules_fluor.*

所研究的一组分子，其荧光速率见 {numref}`fig:esd_kF_fluor`。
```

(fig:esd_kF_fluor)=
```{figure} ../../images/esd_kF_fluor.*

298.15 K 下各分子在己烷中的预测发射速率。标签下方的数字表示 HT 对速率的贡献。
```

(sec:spectroscopyproperties.esd.phosphorescence)=
## 磷光速率与光谱
```{index} 使用 ESD 计算磷光速率, 使用 ESD 计算磷光光谱
```

(sec:spectroscopyproperties.esd.phosphorescence.general)=
### 概述

与荧光类似，只要在激发态模块中计入自旋–轨道耦合，就可计算磷光速率和光谱（见相关论文 {cite}`de_souza_phosp_2019`）。为此，必须在主输入行选择 ESD(PHOSP)，并同时提供 GSHESSIAN 和 TSHESSIAN。三重态 Hessian 矩阵可基于自旋适配的三重态解析计算。

```orcainput
!B3LYP DEF2-TZVP(-F) CPCM(ETHANOL) OPT FREQ
%TDDFT
  NROOTS 5
  IROOTMULT TRIPLET
END
* XYZ 0 1 
C         -0.82240       -0.05739        0.00515
C          0.42295        0.77803        0.02146
H         -0.85252       -0.69527        0.89195
H         -0.85090       -0.66429       -0.90325
H         -1.69889        0.59680        0.01431
C          1.74379        0.02561       -0.01818
C          2.98907        0.86121       -0.00686
H          3.01366        1.50199       -0.89176
H          3.86561        0.20724       -0.02398
H          3.02300        1.46514        0.90332
O          0.42398        2.00161        0.06749
O          1.74282       -1.19814       -0.05965
*
```

在本例中，也可直接将自旋多重度设为三，计算最低三重态：

```orcainput
!B3LYP DEF2-TZVP(-F) CPCM(ETHANOL) OPT FREQ
* XYZFILE 0 3 BIA.xyz
```

另一种做法是采用 VG、AHAS 等方法近似求取三重态的几何结构和 Hessian 矩阵。不过，此时需单独运行一次 ESD 计算来准备 Hessian 矩阵（见 {ref}`sec:spectroscopyproperties.esd.absorption.espes`）。

此外，还必须用 %ESD 中的 DELE 输入最低单重态与最低三重态分别在各自几何结构处的绝热能量差（不加零点能校正）。本例以上述自旋适配计算所得的三重态作为参考三重态。以下是用 TDDFT 计算速率的输入示例：

```orcainput
!B3LYP DEF2-TZVP(-F) TIGHTSCF CPCM(ETHANOL) ESD(PHOSP) RI-SOMF(1X)
%TDDFT
  NROOTS  20
  DOSOC   TRUE
  TDA     FALSE
  IROOT   1
END
%ESD    GSHESSIAN       "BIA.hess"
        TSHESSIAN       "BIA_T1.hess"
        DOHT            TRUE
        DELE            17260
END
* XYZFILE 0 1 BIA.xyz

$NEW_JOB

!B3LYP DEF2-TZVP(-F) TIGHTSCF CPCM(ETHANOL) ESD(PHOSP) RI-SOMF(1X)
%TDDFT
  NROOTS  20
  DOSOC   TRUE
  TDA     FALSE
  IROOT   2
END
%ESD    GSHESSIAN       "BIA.hess"
        TSHESSIAN       "BIA_T1.hess"
        DOHT            TRUE
        DELE            17260
END
* XYZFILE 0 1 BIA.xyz

$NEW_JOB

!B3LYP DEF2-TZVP(-F) TIGHTSCF CPCM(ETHANOL) ESD(PHOSP) RI-SOMF(1X)
%TDDFT
  NROOTS  20
  DOSOC   TRUE
  TDA     FALSE
  IROOT   3
END
%ESD    GSHESSIAN       "BIA.hess"
        TSHESSIAN       "BIA_T1.hess"
        DOHT            TRUE
        DELE            17260
END
* XYZFILE 0 1 BIA.xyz
```

计算磷光速率时，程序总会同时生成振动分辨的磷光光谱，其绘图方式与荧光光谱相同。

注意：计算磷光速率时，必须分别请求各自旋子能级的速率。可利用 \$NEW_JOB 将所有计算写入同一个输入文件，各段只需更改 `IROOT`。计入自旋–轨道耦合（SOC）后，三重态的三个分量（$T_1$，$M_S$ = -1、0 和 +1）分裂为 IROOT 编号 1、2 和 3 对应的态。计算最终磷光速率时，必须计入所有三个态。本例可合理地假定这三个自旋子能级的几何结构和 Hessian 矩阵相同，因此三者共用同一个 .hess 文件。

注意 2：与上文的荧光计算一样，输入文件中应使用基态几何结构。

注意 3：与荧光计算类似，除 DELE 外，还可通过 TDIP 输入较高理论水平下得到的跃迁偶极矩。例如，可将 NEVPT2 或 DLPNO-STEOM-CCSD 的跃迁偶极矩与 (TD)DFT 的几何结构和 Hessian 矩阵结合，用于计算磷光速率和光谱。不过，磷光跃迁偶极矩为复矢量，因此需要输入 6 个分量，而非常规的 3 个分量。

这里计算的是 298 K 下丁二酮在乙醇中的磷光速率和光谱。几何结构与 Hessian 矩阵按前述方法获得，其中最低三重态通过简单的开壳层计算得到。计算速率时，必须在 %TDDFT（见 {ref}`sec:spectroscopyproperties.tddft.spinorbitcoupling`）或所用方法的相应模块中将 DOSOC 设为 TRUE。建议取较多的根，以充分描述态之间的混合。

此处选用 RI-SOMF(1X) 计算自旋–轨道耦合积分，也可使用其他可用方法（见 {ref}`sec:spectroscopyproperties.soc`）。

(sec:spectroscopyproperties.esd.phosphorescence.rates)=
### 速率计算

如 {numref}`fig:esd_biacetyl` 所示，丁二酮的预测光谱与实验结果十分接近 {cite}`de_souza_phosp_2019,serpa_calculation_2003`。由于三重态的三个子能级均有贡献，磷光速率的计算更为复杂。观测速率应取这三个子能级速率的平均值：

$$k^{phosp}_{av} = \frac{ k_1 + k_2 + k_3}{ 3}$$

更严格地说，若要计入零场分裂（ZFS）引起的、给定温度 $T$ 下各子能级的 Boltzmann 布居分布，应使用下式 {cite}`mori_predicting_2014`：

$$
 k^{phosp}_{av} = \frac{ k_1 + k_2e^{-(\Delta E_{1,2}/k_B T) } + k_3e^{-(\Delta E_{1,3}/k_B T) }}{1 + e^{-(\Delta E_{1,2}/k_B T) } +e^{-(\Delta E_{1,3}/k_B T) } }
$$ (eq:k_p)

其中 $\Delta E_{1,2}$ 是第一态与第二态之间的能量差，其余能量差依此类推。

各项计算完成后，所得三个三重态子能级的速率分别为 8.91 s$^{-1}$、0.55 s$^{-1}$ 和 284 s$^{-1}$。由 {eq}`eq:k_p` 算出的最终速率约为 98 s$^{-1}$，其中约 40% 来自 HT 效应；最佳实验值为 102 s$^{-1}$（77 K）{cite}`montalti_handbook_2006`。

(fig:esd_biacetyl)=
```{figure} ../../images/esd_biacetyl.*

298 K 下丁二酮在乙醇中的实验磷光光谱（红色虚线）与理论磷光光谱（黑色实线，平移约 2800 cm$^{-1}$）。

```

注意：若末态并非单重态，例如自由基的磷光（二重态基态）或单重态氧的磷光（三重态基态），处理方式略有不同。此时最严格的做法是对末态求和、对初态取平均。例如，对四重态到二重态的磷光跃迁，有

$$
 k^{phosp}_{av} = \frac{ k_{1\to 1} + k_{2\to 1}e^{-(\Delta E_{1,2}/k_B T) } + k_{3\to 1}e^{-(\Delta E_{1,3}/k_B T) } + k_{4\to 1}e^{-(\Delta E_{1,4}/k_B T) }}{1 + e^{-(\Delta E_{1,2}/k_B T) } +e^{-(\Delta E_{1,3}/k_B T) } + e^{-(\Delta E_{1,4}/k_B T) } } \nonumber\\
 + \frac{ k_{1\to 2} + k_{2\to 2}e^{-(\Delta E_{1,2}/k_B T) } + k_{3\to 2}e^{-(\Delta E_{1,3}/k_B T) } + k_{4\to 2}e^{-(\Delta E_{1,4}/k_B T) }}{1 + e^{-(\Delta E_{1,2}/k_B T) } +e^{-(\Delta E_{1,3}/k_B T) } + e^{-(\Delta E_{1,4}/k_B T) } }
$$ (eq:k_p_qd)

其中 $k_{2\to 1}$ 是从初始四重态的第二个子能级跃迁到末态二重态的第一个子能级的磷光速率常数，其余项依此类推。注意，表达式中不含末态的 Boltzmann 因子。遗憾的是，U-TDDFT 存在自旋污染，不适于计算经 SOC 校正的跃迁偶极矩，因此这种情况下必须采用 DFT/ROCIS 或多参考方法等更高阶的方法计算跃迁偶极矩，再通过 TDIP 关键词将其写入输入文件。

(sec:spectroscopyproperties.esd.isc)=
## 系间窜越速率（尚未发表）
```{index} 使用 ESD 计算系间窜越速率
```

(sec:spectroscopyproperties.esd.isc.general)=
### 概述

路径积分方法的另一项应用是计算系间窜越速率，即不同自旋多重度的电子态之间的无辐射跃迁速率。只要具备两个态各自的几何结构和 Hessian 矩阵，以及相应的自旋–轨道耦合矩阵元，即可计算这一速率。

输入方式与前述计算类似。在主输入行中指定 ESD(ISC)，表示计算系间窜越；分别通过 ISCISHESSIAN 和 ISCFSHESSIAN 指定初态和末态的 Hessian 矩阵。请注意，输入文件中的几何结构应与 ISCFSHESSIAN 指定的**末态**几何结构一致。可用 ORCA 中任何能够计算相应矩阵元的方法求得其数值，再在 %ESD 块中以 SOCME Re,Im 的形式输入，其中 Re 和 Im 分别为实部和虚部（**必须使用原子单位！**）。

以蒽为例，可先用 TD-DFT 计算激发单重态和最低三重态的几何结构与 Hessian 矩阵，再用同一方法计算某个三重态自旋子能级所对应的自旋–轨道耦合（SOC）矩阵元（详见下文）。这一步也可采用 CASSCF、MRCI、STEOM-CCSD 或其他理论水平。最后，可使用如下输入求得系间窜越（ISC）速率：

```orcainput
!ESD(ISC) NOITER
%ESD
  ISCISHESSIAN  "ANT_S1.hess"
  ISCFSHESSIAN  "ANT_T1.hess"
  DELE          11548
  SOCME         0.0, 2.33e-5
END
* XYZFILE 0 1 ANT_T1.xyz
```

单重态与三重态之间的自旋–轨道耦合矩阵元（SOCME）由三个复数组成，因为三重态有三个子能级。若将其中一个子能级的 SOCME 用于 ISC 速率计算，所得速率仅对应于该子能级。然而，实验上通常不区分这三个子能级，报告 ISC 速率时将它们视作同一物种。因此，单重态到三重态的 ISC 速率是从该单重态到三个三重态子能级的 ISC 速率*之和*。如果可以忽略 Herzberg–Teller 效应（见下文），由于速率正比于 SOCME 的模平方，就不必分别计算三个速率后再相加。只需运行*一次* ESD 计算，输入的 SOCME 取三个 SOCME 分量模平方之和的平方根即可。

以苯乙酮从 $S_1$ 到 $T_1$ 的 ISC 速率为例。首先优化 $S_0$ 几何结构，手动微调以打破镜面对称性，再以所得结构为初猜，分别对 $S_1$ 和 $T_1$ 态进行几何优化和频率计算。随后，在 $T_1$ 几何结构处计算 $S_1$ 与 $T_1$ 之间的 SOCME（同前，ESD 计算应使用末态几何结构；其他程序的约定可能与 ORCA 不同）。使用一个 compound 脚本即可方便地完成这些计算，也可为各步分别编写输入文件。

```orcainput

%pal nprocs 16 end

* xyz 0 1
  C      1.512698    7.783764   -0.013405
  C      2.900029    7.735359   -0.016012
  C      3.664170    8.950745    0.000408
  C      2.952045   10.199539    0.007630
  C      1.564497   10.214795    0.009890
  C      0.827311    9.015246    0.000726
  H      0.946857    6.847253   -0.027731
  H      3.394565    6.763402   -0.041976
  H      3.505090   11.140193    0.017889
  H      1.039592   11.175094    0.019479
  H     -0.265468    9.038211    0.000969
  C      5.059695    8.958412    0.000442
  O      5.733735   10.161120   -0.048672
  C      5.927824    7.713913    0.020029
  H      5.442615    6.938582    0.639989
  H      6.073177    7.326421   -1.014490
  H      6.923426    7.950459    0.447785
 *

%compound

new_step # Compound 1: S1 opt
! B3LYP def2-SV(P) opt tightopt freq

%tddft
tda false
nroots 2
iroot 1
end

step_end

new_step # Compound 2: T1 opt
! B3LYP def2-SV(P) opt tightopt freq

* xyz 0 3
  C      1.512698    7.783764   -0.013405
  C      2.900029    7.735359   -0.016012
  C      3.664170    8.950745    0.000408
  C      2.952045   10.199539    0.007630
  C      1.564497   10.214795    0.009890
  C      0.827311    9.015246    0.000726
  H      0.946857    6.847253   -0.027731
  H      3.394565    6.763402   -0.041976
  H      3.505090   11.140193    0.017889
  H      1.039592   11.175094    0.019479
  H     -0.265468    9.038211    0.000969
  C      5.059695    8.958412    0.000442
  O      5.733735   10.161120   -0.048672
  C      5.927824    7.713913    0.020029
  H      5.442615    6.938582    0.639989
  H      6.073177    7.326421   -1.014490
  H      6.923426    7.950459    0.447785
 *

step_end

new_step # Compound 3: SOC at T1 geometry
! B3LYP def2-SV(P)

%tddft
tda false
nroots 3
triplets true
dosoc true
end

# Here it is assumed that the input file is named "a.inp"
* xyzfile 0 1 a_Compound_2.xyz

step_end
end
```

务必先确认两个 Hessian 矩阵均未给出虚频，然后从输出中读取计算所得的 SOCME：

```orca
--------------------------------------------------------------------------------
                CALCULATED SOCME BETWEEN TRIPLETS AND SINGLETS
--------------------------------------------------------------------------------
     Root                          <T|HSO|S>  (Re, Im) cm-1
   T      S             Z                     X                     Y
--------------------------------------------------------------------------------
   1      0    (   0.00 ,   -2.00 )    (   0.00 ,   29.24 )    (  -0.00 ,  -41.11 )
   1      1    (   0.00 ,   -0.59 )    (   0.00 ,    1.79 )    (  -0.00 ,   -2.57 )
   1      2    (   0.00 ,    0.52 )    (   0.00 ,   -3.19 )    (  -0.00 ,    3.21 )
   1      3    (   0.00 ,   -2.39 )    (   0.00 ,   14.57 )    (  -0.00 ,  -19.53 )
   2      0    (   0.00 ,   -0.11 )    (   0.00 ,    2.78 )    (  -0.00 ,   -2.72 )
   2      1    (   0.00 ,    2.25 )    (   0.00 ,  -20.07 )    (  -0.00 ,   28.07 )
   2      2    (   0.00 ,    0.02 )    (   0.00 ,   -0.13 )    (  -0.00 ,    0.29 )
   2      3    (   0.00 ,   -0.17 )    (   0.00 ,    0.59 )    (  -0.00 ,   -1.27 )
   3      0    (   0.00 ,   -0.01 )    (   0.00 ,    0.05 )    (  -0.00 ,   -0.06 )
   3      1    (   0.00 ,   -0.01 )    (   0.00 ,    0.19 )    (  -0.00 ,   -1.36 )
   3      2    (   0.00 ,   -0.01 )    (   0.00 ,   -0.05 )    (  -0.00 ,   -0.14 )
   3      3    (   0.00 ,   -0.00 )    (   0.00 ,    0.14 )    (  -0.00 ,   -0.16 )
```

取以“1      1”开头的那一行，可算出 $S_1$ 与 $T_1$ 之间的“总”SOCME：

$$
\sqrt{0.00^2 + (-0.59)^2 + 0.00^2 + 1.79^2 + 0.00^2 + 2.57^2} cm^{-1} = 3.19 cm^{-1} = 1.45\times 10^{-5} au
$$

因此，在后续 ISC 速率计算的 `%esd` 块中，应写入 `socme 1.45e-5`。

务必注意，上述方法仅适用于单重态到三重态的 ISC，不适用于三重态到单重态的 ISC（后者包括但不限于 $T_1\to S_0$ 和 $T_1\to S_1$）。对于后者，若假定三个三重态子能级简并且能迅速达到平衡，则每个子能级的 Boltzmann 权重均为 1/3，因此观测速率常数是三个子能级速率常数的*平均值*，而非其总和。要用 ESD 模块得到观测速率常数，应输入下式给出的“有效”SOCME（其中模平方 $|SOCME_x|^2$ 按 $Re(SOCME_x)^2 + Im(SOCME_x)^2$ 计算，其余分量同理）：

$$
SOCME_{av} = \sqrt{\frac{|SOCME_x|^2 + |SOCME_y|^2 + |SOCME_z|^2}{3}}
$$ (eq: T-S-SOC)

即单重态到三重态情形所用数值的 $\sqrt{3}$ 分之一。然而，在某些情况下，上述两个假设（三重态子能级简并，以及子能级之间快速达到平衡）均可能不成立，从而给预测速率带来误差。尽管如此，在许多情况下，这种简单方法仍能给出至少在数量级上正确的速率。

注意：ESD(ISC) **不会**自动计算绝热能量差，必须在输入中提供。其值为初态能量减去末态能量，两者均在各自的几何结构处求得。

注意 2：有关坐标系变换、Duschinsky 旋转等的其他选项在这里也同样适用。

注意 3：对许多分子而言，$S_1 \to T_1$ 并非主要的 ISC 途径。这是因为 $S_1$ 和 $T_1$ 的激发态组成往往相似，两者之间的 ISC 跃迁常常不满足 El-Sayed 规则。即使实验上只观测到 $S_1$ 和 $T_1$ 两个激发态，初始 ISC 仍有可能以 $S_1 \to T_n (n>1)$ 为主，随后再发生超快的 $T_n \to T_1$ 内转换。

注意 4：类似地，如果分子最初处于较高的单重态 $S_n (n>1)$，主要的 ISC 途径也不一定是从 $S_n$ 直接窜越至某个三重态。另一种可能是 $S_n$ 先衰减到较低的激发单重态，然后才发生 ISC，具体情况需视体系而定。

注意 5：如果采用较高理论水平计算 DELE 或 SOCME 并将其输入 ESD，请确认 Hessian 计算与 DELE/SOCME 计算所选的是同一激发态。判断依据是态的组成，而非能量排序。例如，假设已求得 $T_2$ 态的几何结构和 Hessian 矩阵，但在较高理论水平下，$T_2$ 的组成与 Hessian 计算所得 $T_2$ 的组成大不相同，反而是较高理论水平的 $T_3$ 与较低理论水平的 $T_2$ 具有相同的组成。这时应从 SOCME 输出文件中选取与 $T_3$ 对应的矩阵元。

注意 6：ESD 模块并不要求 ISC 末态的能量低于初态。因此，反向系间窜越（RISC）速率的计算方式与 ISC 完全相同。不过应注意两点：（1）若通过 DELE 关键词提供上坡跃迁的绝热能量差，其值应为负；（2）三个 SOCME 分量的模平方应求和还是取平均，取决于**末态**是否为三重态，而与能量较低的态是否为三重态无关。

注意 7：也可计算单重态与三重态以外的 ISC 跃迁，例如二重态与四重态之间的跃迁。前提是使用适当的自旋适配方法或多参考方法（如 DFT/ROCIS 或 NEVPT2）计算 SOCME。对于各子能级间 SOCME 的模平方，应对所有末态自旋子能级求和，对所有初态自旋子能级取平均，这与磷光计算类似（见 {ref}`sec:spectroscopyproperties.esd.phosphorescence.rates`）。


(sec:spectroscopyproperties.esd.isc.TDDFT)=
### ISC、TD-DFT 与 HT 效应

在上述蒽的算例中，所得 ISC 速率（$k_{ISC}$）小于 $1 s^{-1}$，与 $77 K$ 下的实验值 $10^{8} s^{-1}$ 相差甚远 {cite}`montalti_handbook_2006`。在这个特定算例中，偏差的原因是 ISC 主要由 Herzberg–Teller 效应引起，因此必须将其计入。为此，需要计算 SOCME 对各简正坐标的导数；目前仅 CIS/TD-DFT 支持这一计算。

使用 %CIS/TDDFT 时，可通过 SROOT 和 TROOT 选择计算 SOCME 所涉及的单重态和三重态，并用 TROOTSSL 指定三重态的自旋子能级（1、0 或 -1）。

实际上，要得到足够接近实验值的 ISC 速率（$k_{ISC}$），必须考虑初始单重态到所有可达末态的一切可能跃迁。对于蒽，预测可达的末态是最低三重态（$T_1$）和第一激发三重态（$T_2$），与实验观察一致 {cite}`Wyatt_ant_isc`。再往上的三重态（$T_3$）能量太高，贡献可以忽略（见下方 {numref}`fig:esd_ant_isc`）。以下是计算 $77K$ 下 $S_1$ 到 $T_1$ 的 $k_{ISC}$ 所用的输入示例：

```orcainput
!B3LYP DEF2-TZVP(-F) TIGHTSCF ESD(ISC)
%TDDFT  NROOTS  5
        SROOT   1
        TROOT   1
        TROOTSSL 0
        DOSOC   TRUE
END
%ESD    ISCISHESS       "ANT_S1.hess"
        ISCFSHESS       "ANT_T1.hess"
        USEJ            TRUE
        DOHT            TRUE
        TEMP            77
        DELE            11548
END
* XYZFILE 0 1 ANT_T1.xyz

$NEW_JOB

!B3LYP DEF2-TZVP(-F) TIGHTSCF ESD(ISC)
%TDDFT  NROOTS  5
        SROOT   1
        TROOT   1
        TROOTSSL -1
        DOSOC   TRUE
END
%ESD    ISCISHESS       "ANT_S1.hess"
        ISCFSHESS       "ANT_T1.hess"
        USEJ            TRUE
        DOHT            TRUE
        TEMP            77
        DELE            11548
END
* XYZFILE 0 1 ANT_T1.xyz

...
```

(fig:esd_ant_isc)=
```{figure} ../../images/esd_ant_isc.*

蒽的系间窜越速率计算示意图。从 $S_1$ 到每个三重态的 $k_{ISC}(i)$ 等于跃迁至该三重态各自旋子能级的速率之和；再汇总各三重态的贡献，即得实际观测的 $k_{ISC}^{obs}$。右侧给出激发态能级分布，旁边标出了 $E(S_1) - E(T_n)$。由于 $T_3$ 的能量过高，可以忽略涉及 $T_3$ 的系间窜越。
```

随后，程序计算 SOCME 的导数，并在输出末尾给出速率。对 $T_2$ 的各子能级进行同样的计算并将所有速率相加，可得预测值 $k_{ISC}^{obs} = 1.17 \times 10^8 s^{-1}$，与实验值接近得多；实验值本身也有较大的误差。

注意：如果 SOCME 较大，例如 SOCME $>5 cm^{-1}$，Herzberg–Teller 效应可能可以忽略，仅进行 Franck–Condon 计算通常就能得到良好的结果。这一情形常见于含重原子的分子，其振电耦合的相对贡献较小。

注意 2：请始终牢记，三重态实际有**三个**自旋子能级，应计入从单重态到全部三个子能级的跃迁。

注意 3：ISC 速率对能量差极为敏感，计算时应格外留意。如有更精确的激发态方法，应考虑用它来预测能量差。

注意 4：对于单重态与三重态以外的 ISC 跃迁，目前尚未实现 Herzberg–Teller 效应。

(sec:spectroscopyproperties.esd.ic)=
## 内转换速率（尚未发表）
```{index} 使用 ESD 计算内转换速率
```

ESD 模块还可以在 TDDFT 和 TDA 水平下计算激发态到基态的内转换（IC）速率。除了基态和激发态的 Hessian 矩阵外，唯一需要额外计算的量是非绝热耦合矩阵元（NACME）。

输入文件如下：
```orcainput
# S1-S0 IC rate of azulene
! B3LYP D3 def2-SVP ESD(IC) CPCM(methanol)

%tddft
tda false # Full TDDFT is recommended over TDA
nroots 3
iroot 1 # Change to 2 for S2-S0 IC rate, etc.
nacme true # Calculate the NACME between the iroot-th root with the ground state
etf true # Use electron translation factor (recommended)
end

%esd
gshessian "azulene_S0.hess" # Ground state Hessian (B3LYP-D3/def2-SVP)
eshessian "azulene_S1.hess" # Excited state Hessian (TD-B3LYP-D3/def2-SVP)
usej true # Use Duschinsky rotation (recommended)
end

# Ground state geometry (B3LYP-D3/def2-SVP)
* xyzfile 0 1 azulene_S0.xyz
```

本例中的 $S_0$ 几何结构以及 $S_0$ 和 $S_1$ 的 Hessian 文件均在 B3LYP-D3/def2-SVP 理论水平下获得。计算 NACME 时使用完整 TDDFT，并计入电子平移因子（ETF）；通常建议采用这两项设置。“iroot 1”指定初态为 $S_1$；末态始终为 $S_0$，不可更改。

计算所得的内转换速率常数列在输出文件末尾附近：

```orca
          ***Everything is set, now computing the correlation function***

Homogeneous linewidth is:     50.00 cm-1
Inhomogeneous linewidth is:     250.00 cm-1
Number of points:       32768
Maximum time:         157.86 fs
Temperature used:       298.15 K
Z value:          4.924300e-66
Cutoff for the correlation function:    1.00e-12
Adiabatic energy difference:      16699.89 cm-1
0-0 energy difference:        16382.09 cm-1
Calculating correlation function:   ...done
Last element of the correlation function: -0.000000,-0.000000

The calculated internal conversion rate constant is 3.823146e+08 s-1

Total run time: 0 hours 2 minutes 50 seconds

                      ****ORCA ESD FINISHED WITHOUT ERROR****
```

为提高计算精度，可显式加入溶剂化层。隐式溶剂模型只能描述溶剂对溶质的静电和色散作用，无法提供有助于耗散激发能的额外振动自由度。另一方面，隐式溶剂模型也未计入溶剂黏度对内转换的抑制作用；与低温实验比较时，这一点尤其重要。

(sec:spectroscopyproperties.esd.resonanceraman)=
## 共振拉曼光谱
```{index} 使用 ESD 计算共振拉曼光谱
```

(sec:spectroscopyproperties.esd.resonanceraman.general)=
### 概述

我们采用与先前发表的吸收和荧光理论相似的框架，发展了计算分子共振拉曼光谱的方法 {cite}`de_souza_RRaman_2019`。此实现支持通过 HESSFLAG 选择上述任一种激发态势能面（PES）方法，并可计入 Duschinsky 旋转，在此基础上还可考虑 Herzberg–Teller 效应。在输入文件的首行指定 ESD(RR) 或 ESD(RRAMAN) 即可启动计算。请注意，程序默认计算的是 D. A. Long 所述的“散射因子”，亦称“拉曼活性”{cite}`long_raman_2001`（详见 {ref}`sec:spectroscopyproperties.esd.raman`）。

使用此模块时，可用 LASERE 指定激光能量。若未指定，默认采用 0-0 能量差。可以用 LASERE 10000, 15000, 20000 等写法指定多个能量，此时程序会生成一系列名为 BASENAME.spectrum.LASERE 的文件。也可通过 STATES 指定多个待研究的态，但不能同时指定多个态和多个激光能量。

以预测苯氧自由基的共振拉曼光谱为例，至少需要基态几何结构和 Hessian 矩阵。有了这两项数据，即可用以下输入启动 ESD 计算：

```orcainput
!PBE0 DEF2-SVP TIGHTSCF ESD(RR)
%TDDFT
  NROOTS     5
  IROOT      3
END
%ESD
  GSHESSIAN  "PHE.hess"
  LASERE     28468
END
* XYZFILE 0 2 PHE.xyz
```

:::{Important}
输入的 LASERE 不一定与实验使用的激光能量相同，应根据理论跃迁能量作相应调整。例如，若实验测得的 0-0 能量差 $\Delta$E 为 30000 cm$^{-1}$，实验激光能量为 28000 cm$^{-1}$，而理论 $\Delta$E 为 33000 cm$^{-1}$，则应使用 31000 cm$^{-1}$ 的激光能量来获得相应的理论结果。ESD 在输出末尾列出理论 0-0 能量差 $\Delta$E，供设置时参考。
:::

(fig:esd_phe_rr)=
```{figure} ../../images/esd_phe_rr.*

苯氧自由基的理论共振拉曼光谱（黑色实线为真空，蓝色实线为水溶液）与实验光谱（红色虚线为水溶液）。
```

注意：在 %ESD 中将 RRINTES 设为 TRUE，即可得到在 90 度方向收集两种偏振分量时的实际拉曼强度 I($\pi/2; \parallel^{s}+\perp^{s},\perp^{i}$) {cite}`long_raman_2001`。

结果见 {numref}`fig:esd_phe_rr`。本例使用默认的 VG 方法。若需计入溶剂效应，应添加 CPCM(WATER)。可以看到，在水中计算时，主峰出现了明显变化。

这里需要说明与 `ORCA_ASA` 用法的几点区别。使用 ESD 模块时无需选择要纳入光谱的振动模式，因为程序会计入全部模式。此外，此处只能在 0 K 下计算，“拉曼阶数”最高为 2。这意味着计算包括所有基频跃迁、第一泛频和组合带，不含热带。对大多数应用，这一级近似通常已经足够。

对于很大的体系，若要缩短计算时间，可在 %ESD 中设置 RORDER 1。此时只计入基频跃迁，略去高阶谱带。尤其在同时考虑 Duschinsky 旋转和 Herzberg–Teller 效应时，这种做法值得考虑，因为同时计入这两种效应会显著增加计算耗时。

共振拉曼光谱的输出分别列出一阶和二阶拉曼散射的贡献，如下所示：

```orca
Energy              TotalSpectrum         IntensityO1           IntensityO2
0.000000            2.722264e-08          2.722264e-08          8.436299e-30
0.305176            2.824807e-08          2.824807e-08          9.043525e-30
0.610352            2.931074e-08          2.931074e-08          9.693968e-30
...
```

(sec:spectroscopyproperties.esd.resonanceraman.isotopic)=
### 同位素标记

要模拟同位素标记对共振拉曼光谱的影响，无需重新计算 Hessian 矩阵，只需更改 Hessian 文件中相应原子的质量。可编辑输入文件的 $$atoms$ 段，也可直接修改 Hessian 文件（另见 {ref}`sec:spectroscopyproperties.vib.isotopeshifts`）。修改后，用新的 Hessian 文件重新运行 ESD，例如：

```orcainput
!PBE0 DEF2-SVP TIGHTSCF ESD(RR) CPCM(WATER)
%TDDFT
  NROOTS     5
  IROOT      3
END
%ESD
  GSHESSIAN  "PHE_WATER_ISO.hess"
  ESHESSIAN  "PHE_WATER_ISO.ES.hess"
END
* XYZFILE 0 2 PHE_WATER.xyz
```

如 {numref}`fig:esd_phe_rr_ISO` 所示，苯氧自由基及其氘代物的光谱有明显差异。约 1000 cm$^{-1}$ 处的谱峰对应于 C–H 键的振动，氘代后移向较低能量。约 150 cm$^{-1}$ 的位移与实验结果十分吻合 {cite}`tripathi_resonance_1984`。

(fig:esd_phe_rr_ISO)=
```{figure} ../../images/esd_phe_rr_ISO.*

苯氧自由基的理论共振拉曼光谱（黑色实线为 C$_6$H$_5$O，蓝色实线为 C$_6$D$_5$O）与实验光谱（红色虚线）。
```

注意：每当使用 HESSFLAG 指定的方法计算激发态 Hessian 矩阵时，程序都会将结果保存为 BASENAME.ES.hess。若需重复计算，可直接使用该文件作为输入，无需从头计算。

(sec:spectroscopyproperties.esd.resonanceraman.linewidth)=
### 共振拉曼光谱的线宽

LINEW 和 INLINEW 控制关联函数计算中使用的 LINES 函数，与中间态寿命和能量无序有关。它们影响光谱的线型，而光谱本身的线宽由 RRSLINEW 单独设置，默认值为 10 $cm^{-1}$。

LINEW 和 INLINEW 会显著影响最终的谱形，应根据具体问题选择合适的值。默认值通常适用，但有时仍需按实际需要调整。

(sec:spectroscopyproperties.esd.higherlevel)=
## ESD 与 STEOM-CCSD 等较高水平方法的联用：APPROXADEN 选项
```{index} STEOM-CCSD 与 ESD, ESD 与 STEOM-CCSD
```

如果准备将 ESD 模块与 STEOM-CCSD 或其他较高水平的方法（如 EOM-CCSD、CASSCF/NEVPT2）联用，需要特别注意以下几点。

由于这些方法目前没有解析梯度，在求取激发态几何结构时，程序默认请求数值梯度。这大约需要 $3 \times N_{\text{atoms}}$ 次单点计算，可能相当耗时。因此，我们强烈建议在这种情况下使用 DFT/TD-DFT 获得基态、激发态或三重态的几何结构与 Hessian 矩阵，仅在最后的 ESD 步骤使用较高水平的方法。

此外，建议在 %ESD 中启用 APPROXADEN：

```orca
%ESD	
    APPROXADEN TRUE 
END
```

这样只需在基态几何结构处做一次单点计算，绝热能量差将根据激发态 Hessian 矩阵的信息自动求得，从而省去在外推得到的激发态几何结构处进行第二次单点计算；后一次计算可能不稳定。

(sec:spectroscopyproperties.esd.cp)=
## 圆偏振光谱
```{index} 使用 ESD 计算圆偏振光谱
```
(sec:spectroscopyproperties.esd.cp.general)=
### 理论概述

当圆偏振（CP）光与具有旋光活性的手性化学结构相互作用时，体系对左、右圆偏振光的吸收不同（$I_{LCP} \neq I_{RCP}$），由此产生电子圆二色性（ECD）。类似地，体系发射的左、右圆偏振光强度也可不同，从而产生圆偏振发光（CPL），包括圆偏振荧光（CPF）和圆偏振磷光（CPP）。


从 ORCA 6 开始，ESD 模块增加了计算化学体系圆偏振跃迁速率和光谱的功能，可用于求取振电效应对 ECD、CPF 和 CPP 光谱的影响。其理论处理总体上与非偏振光和物质的相互作用（包括吸收与光致发光）类似。不过，当圆偏振光子与旋光活性体系相互作用时，光子的电场引起电荷的线性位移（跃迁电偶极矩），磁场则引起电荷的环流（跃迁磁偶极矩）。两种作用相结合，使电子以螺旋运动的方式受到激发，其中同时涉及平移、转动及其相应算符。

通常在实验室坐标系中将 z 轴取为光的传播方向，此时可用复矢量 $\mathcal{E} \pm= \frac{1}{\sqrt{2} } (\hat{x} \pm i \hat{y})$ 描述圆偏振光的相互作用。

在这一框架下，FFMIO 算符变换为：

$$
{\mathrm{T}}_{\mathrm{IF}}^\mathrm{\pm}
=1/2\sum_{j=1}^{N}
\left\langle\mathrm{I}\middle|\mathrm{e}^{{\mathrm{-ikr}}_\mathrm{j}}
\left(\mathrm{\varepsilon\cdot}{\hat{\mathrm{p}}}_\mathrm{x}\right)\middle|
\mathrm{F}\right\rangle\mathrm{\pm}\left\langle\mathrm{I} 
\middle|\mathrm{e}^{{\mathrm{-ikr}}_\mathrm{j}}\left(\mathrm{\varepsilon\cdot}{\hat{\mathrm{p}}}_\mathrm{y}\right)\middle|\mathrm{F}\right\rangle
$$ (eq:t_ffmio)

在 ECD 和 CPL（CPF 或 CPP）光谱中，测得的强度均与左、右圆偏振跃迁矩所对应的吸收或发光之差有关，其关系为：

$$\Delta_{IF}^{L\pm R}(k,\epsilon)={{|T}_{IF}^-|}^2\pm{{|T}_{IF}^+|}^2
$$ (eq:delta_LR)

因此，模平方 $|{T_{IF}^\pm|}^2$ 的和与差可分别表示为：

$$\Delta_{IF}^{L+R}(k,\epsilon)=1/2\left\langle I\middle|\sum_{j=1}^{N}{e^{{-ikr}_j}\left(\varepsilon\cdot{\hat{p}}_x\right)}\middle| F\right\rangle\left\langle I\middle|\sum_{j=1}^{N}{e^{{-ikr}_j}\left(\varepsilon\cdot{\hat{p}}_y\right)}\middle| F\right\rangle
$$ (eq:delta_l_plus_r)

$$\Delta_{IF}^{L-R}(k,\epsilon)=-\bm{Im}\left(\left\langle I\middle|\sum_{j=1}^{N}{e^{{-ikr}_j}\left(\varepsilon\cdot{\hat{p}}_x\right)}\middle| F\right\rangle\left\langle I\middle|\sum_{j=1}^{N}{e^{{-ikr}_j}\left(\varepsilon\cdot{\hat{p}}_y\right)}\middle| F\right\rangle\right)
$$ (eq:delta_l_minus_r)

因此，在电偶极（ED）近似下，可对式 {eq}`eq:delta_LR` 作取向平均，并应用费米黄金规则计算 ECD 和 CPL 的辐射跃迁速率：

$$
k_{ECD}\left(\omega\right)=\frac{{16\pi}^2\omega_{ECD}}{3}\ \sum_{F}\bm{Im}\left(\left|\left\langle\Psi_I\left|\hat{\mu}\right|\left.\Psi_F\right\rangle\right.\left\langle\Psi_F\left|\hat{m}\right|\left.\Psi_I\right\rangle\right.\right|\right)\delta\left({E_{FI}\pm\omega}_{ECD}\right)
$$ (eq:k_ecd)

$$
k_{CPL}\left(\omega\right)=\frac{{16\omega_{CPL}}^3n^2}{3\hbar c^3}\ \sum_{F}\bm{Im}\left(\left|\left\langle\Psi_I\left|\hat{\mu}\right|\left.\Psi_F\right\rangle\right.\left\langle\Psi_F\left|\hat{m}\right|\left.\Psi_I\right\rangle\right.\right|\right)\delta\left({E_{FI}\pm\omega}_{CPL}\right)
$$ (eq:k_epl)

其中 $\omega_{ECD/CPL}$ 分别为激发和发射的圆偏振光子能量，而 $\omega_{FI}$ 表示吸收或光致发光过程中初态与所达末态之间的能量差。类似地，$E_{FI}$ 为跃迁能量，$\delta$ 表示由相应末态寿命引起的谱线展宽机制，c 为光速。上式中，$\hat{\mu}$ 表示电偶极算符，$\hat{m}$ 为相应的磁偶极算符 $\hat{m}=\frac{1}{2m_ec}\sum_{i}{r_i\times\widehat{p_i}}$，$m_e$ 为电子质量。式中的 $\bm{Im}\left(\left|\left\langle\Psi_I|\hat{\mu}|\left.\Psi_F\right\rangle\right.\left\langle\Psi_F|\hat{m}|\left.\Psi_I\right\rangle\right.\right|\right)$ 表示旋光强度（$R_{IF}$）。如前所述，在 Franck–Condon（FC）和 Herzberg–Teller（HT）极限下，可通过路径积分方法高效计算包含振电耦合的跃迁速率 {cite}`de_souza_fluor_2018`。具体而言，先对多维谐振子作路径积分求得相应的关联函数 $\chi_{(t)}$，再通过傅里叶变换（FT）得到 $k_{ECD/CPL}^{obs}$，如下式所示 {cite}`shafei_2024_cpl`：

$$
k_{ECD/CPL}^{obs}(\omega)=2\alpha\mathcal{R}e\int_{0}^{\infty}\chi_{\left(t\right)}e^{\pm i\omega t}dt

$$ (eq:k_ecd_cpl)

其中 $\alpha$ 汇集了若干常数。对于圆偏振单光子跃迁（ECD、CPL），在旋光强度表达式中计入电偶极和磁偶极相互作用后，关联函数具有如下形式 {cite}`shafei_2024_cpl`：

$$
\chi_{\left(t\right)}=e^{\pm i\omega t}[  
\bm{Im}\left[\mu_em_e^\ast\right]\rho^{FC}\left(t\right)
+\sum_{k}\bm{Im}\left[\mu_e\frac{\partial m_e^\ast}{\partial{\bar{Q}}_k}\right]\rho_k^{\frac{HT}{FC}}\left(t\right)
+\sum_{k}\bm{Im}\left[\frac{\partial\mu_e}{\partial{\bar{Q}}_k}m_e^\ast\right]\rho_k^{\frac{HT}{FC}}\left(t\right)
+\sum_{kl}\bm{Im}\left[\frac{\partial\mu_e}{\partial{\bar{Q}}_k}\frac{\partial m_e^\ast}{\partial{\bar{Q}}_l}\right]\rho_k^{HT}\left(t\right)]
$$ (eq:chi_cp)

其中 $\mu_e$ 和 $m_e$ 分别为初态和末态 $I, F$ 之间的跃迁电偶极矩积分 ${\langle\Psi}_I|\hat{\mu}|\left.\Psi_F\right\rangle$ 和跃迁磁偶极矩积分 $\left\langle\Psi_F|\hat{m}|\left.\Psi_I\right\rangle\right.$；各振动项为：

$$
\rho^{FC}=Tr(e^{-i\hat{H}\tau}e^{-i\hat{H}\tau})
$$ (eq:esd_p_fc)

$$
\rho_k^{HT/FC}=Tr({{\bar{Q}}_ke}^{-i\hat{H}\tau}e^{-i\hat{H}\tau})
$$ (eq:esd_p_ht_fx)

$$
\rho_{kl}^{HT}=Tr({{\bar{Q}}_ke}^{-i\hat{H}\tau}{\bar{Q}}_le^{-i\hat{H}\tau})
$$ (eq:esd_p_ht)

这些迹可按文献 {cite}`de_souza_fluor_2018` 所述的方法计算。

最后，通常以归一化的吸收和光致发光强度为参照来表示 ECD 和 CPL 光谱强度，由此可分别定义形式相似的吸收不对称因子 $g_{abs}$ 和发光不对称因子 $g_{lum}$：

$$
g_{abs/lum}\ =2\frac{I_{LCP}\ -\ I_{RCP}}{I_{LCP}\ +\ I_{RCP}}\ \ ~\ \left.\frac{4R}{D}\right|_{GS/ES\ Structure};\ \ \ -2<g_{abs/lum}<2
$$ (eq:g_abs_lum)

因此，也可以计算相应的不对称因子光谱。其中 D 为跃迁偶极矩的模平方，R 为旋光强度。

(sec:spectroscopyproperties.esd.cp.ecd)=
### 振动对 ECD 光谱的影响

仅按垂直激发（VE）计算的 ECD 光谱往往不能描述实验结果，(R)-环氧丙烷就是一例。无论是否平移谱线，以 BP86 计算得到的 VE ECD 光谱在谱形和强度上均与实验不符。已有研究表明，计算这类光谱需要考虑振电相互作用 {cite}`barone_2016_ecd`。

因此，先用以下输入进行结构优化和频率计算：

```orcainput
!BP86 DEF2-SVP TIGHTSCF OPT FREQ
  
* xyz 0 1
C   0.02461655377138      0.08670067686058     -5.20436273663217
C   -0.23485307714882     -0.31738971302751     -3.80610272711970
O   -0.15359212444282      1.06795113221760     -4.17749263689755
H   1.05055243293426     -0.00333310016875     -5.61325012342071
H   -0.78323750369168      0.02252140387747     -5.95969728166753
H   -1.26417590138099     -0.65347889194363     -3.56065466091728
C   0.84884023150886     -0.84537627906508     -2.89604274193698
H   0.68194744925825     -0.50794125098111     -1.85197471265376
H   0.85716491819315     -1.95559179229870     -2.89420656551675
H   1.84600617099845     -0.48435690147087     -3.21751813823758
*
```

随后可按下列输入计算垂直激发近似下的光谱，并用 ESD 模块计算计入振电效应的光谱：


```orcainput
!BP86 DEF2-SVP TIGHTSCF PAL4
  
%TDDFT 
NROOTS 10
END

%ESD
ESDFlag ECD
GSHESSIAN "c3h6o_opt_freq.hess "
PRINTLEVEL 2
DOHT TRUE
LINEW 500
SPECRANGE 40000, 70000
STATES 1,2,3,4,5,6,7,8,9,10
END

* xyzfile 0 1 c3h6o_opt_freq.xyz
```

结果见 {numref}`fig:C3H6O_ecd_ve_esd`。与预期一致，只有同时考虑 FC 和 HT 振电耦合，计算光谱才与实验吻合。

(fig:C3H6O_ecd_ve_esd)=
```{figure} ../../images/ecd_ve_esd.*

C3H6O 分子的实验 ECD 光谱（黑色）与 BP86/TDDFT 计算光谱（蓝色为 VE，红色为 FC+HT）。
```

(sec:spectroscopyproperties.esd.cp.cml)=
### 圆偏振荧光与圆偏振磷光光谱的计算：以 $C_{3}H_{6}O$ 为例

对于 $C_{3}H_{6}O$，沿用前述光致发光（PL）光谱的计算策略，即荧光（PF）或磷光（PP）的计算策略，还可得到相应的圆偏振发光（CPL）和圆偏振磷光（CPP）光谱。

为此，需要分别计算第一激发单重态（ES1）和三重态（ET0）的 Hessian 矩阵，输入如下：

```orcainput
!BP86 DEF2-SVP TIGHTSCF OPT FREQ
  
%TDDFT 
NROOTS 10
IROOT 1
IMULT 1
END

* xyzfile 0 1 c3h6o_opt_freq.xyz
```
以及

```orcainput
!BP86 DEF2-SVP TIGHTSCF OPT FREQ
  
%TDDFT 
NROOTS 10
IROOT 1
IMULT 3
SOCGRAD TRUE
TRIPLETS TRUE
END

* xyzfile 0 3 c3h6o_opt_freq.xyz
```

随后可分别编写 PL 和 CPL 计算的输入文件：

荧光（PF）：
```orcainput
!BP86 DEF2-SVP TIGHTSCF 
  
%TDDFT 
NROOTS 10
IROOT 1
IMULT 1
END

%ESD
ESDFlag FLUOR
GSHESSIAN "C3H6O_opt.hess"
PRINTLEVEL 2
DOHT TRUE 
LINEW 500
SPECRANGE 40000, 70000
END

* xyzfile 0 1 c3h6o_opt_freq.xyz
```
圆偏振荧光（CPF）：
```orcainput
!BP86 DEF2-SVP TIGHTSCF 
  
%TDDFT 
NROOTS 10
IROOT 1
IMULT 1
END

%ESD
ESDFlag CPF
GSHESSIAN "C3H6O_opt.hess"
PRINTLEVEL 2
DOHT TRUE 
LINEW 500
SPECRANGE 40000, 70000
END

* xyzfile 0 1 c3h6o_opt_freq.xyz
```
磷光（PP）：
```orcainput
!BP86 DEF2-SVP TIGHTSCF 
  
%TDDFT 
NROOTS 10
IROOT 1
IMULT 3
DoSOC true
TRIPLETS TRUE
SOCGRAD TRUE
END

%ESD
ESDFlag PHOSP
GSHESSIAN "C3H6O_opt_freq.hess"
TSHESSIAN "C3H6O_et0.hess"
PRINTLEVEL 2
DELE 62313
DOHT TRUE
LINEW 500
TEMP  295
SPECRANGE 40000, 70000
END

* xyzfile 0 1 C3H6O_opt.xyz
```
圆偏振磷光（CPP）：
```orcainput
!BP86 DEF2-SVP TIGHTSCF 
  
%TDDFT 
NROOTS 10
IROOT 1
IMULT 3
DoSOC true
TRIPLETS TRUE
SOCGRAD TRUE
END

%ESD
ESDFlag CPP
GSHESSIAN "C3H6O_opt_freq.hess"
TSHESSIAN "C3H6O_et0.hess"
PRINTLEVEL 2
DELE 62313
DOHT TRUE
LINEW 500
TEMP  295
SPECRANGE 40000, 70000
END

* xyzfile 0 1 C3H6O_opt.xyz
```

计算结果汇总于 {numref}`fig:C3H6O_cpf_cpp`。

(fig:C3H6O_cpf_cpp)=
```{figure} ../../images/cpf_cpp.*

a）在 FC+HT 振电耦合框架下计算的吸收与 ECD 光谱（蓝色）以及荧光与 CPF 光谱（红色）。
b）分别在 FC（蓝色）和 FC+HT（红色）振电耦合框架下计算的磷光与 CPP 光谱。
```

(sec:spectroscopyproperties.esd.cp.real)=
### 将 ABS、ECD、PL 和 CPL 用于常规光谱分析

通过计算上述四种光谱性质，即吸收、电子圆二色性、发光（发射）和圆偏振发光，可以从多个角度分析同一体系。以下以氮桥联三芳胺类手性杂螺烯分子为例。这类分子在 CPL 研究中以优良的圆偏振发光性能著称 {cite}`Crassous_2020_cpl`。具体考察的是氧桥联二苯基萘胺的 R 型和 L 型异构体，两者均有 ABS、ECD、PL 和 CPL 实验光谱可供比较 {cite}`Nishimura_2017_cpl`。

计算 ECD 和 CPL 光谱的第一步是分别优化两种异构体的基态（GS）几何结构，并至少计算各自的基态 Hessian 矩阵（示例见 {ref}`sec:spectroscopyproperties.esd.fluorescence` 和 {ref}`sec:spectroscopyproperties.esd.cp.ecd`）。假设已为 R 型异构体生成基态 Hessian 文件 R_OptFreq.hess，接下来即可用 ESD 按如下方式计算吸收、ECD、荧光和 CPL（此处为圆偏振荧光）光谱。
 
吸收或 ECD 光谱的典型输入如下：

```orcainput
! PBE0 def2-TZVP def2/J def2-TZVP VeryTightSCF PAL8
%MaxCore 5120

%TDDFT NROOTS 5
       End

%ESD   ESDFlag     ABS or ECD
       GSHessian  "R_diphenylnaphthylamine_OptFreq.hess"
       DoHT        True
       Lines       Gauss
       InLineW     500
       STATES      1,2,3,4,5
       End

*xyz 0 1 
C           0.51103659781880     -1.54799809918165     -0.46957711710367
C          -0.67682083480241     -2.19898547218227     -0.76456508506476
C           1.59698089595014     -2.23913762447750      0.04536520831045
C           1.49004594789848     -3.60107534512753      0.24696861333386
C          -0.75027591609003     -3.56343872947031     -0.57021086417552
C           0.33765559244610     -4.27346122451739     -0.10341675327345
N           0.21984508391204     -5.66346290617628      0.07289766826829
O           2.52716581975956     -4.28847037580032      0.82258958688483
C           2.54101738078760     -5.65282427633174      0.65190453446035
C           1.43184892145219     -6.36105379222857      0.25831057061542
C           3.77147940706722     -6.27965254373750      0.89001683729049
C           3.89719111077242     -7.62085864051752      0.70851807608572
C           1.58029288205151     -7.74060974139699     -0.06585842329724
C           2.81811727341129     -8.37881977445777      0.20527726022176
O          -1.91500963727701     -4.25152600059560     -0.80702339426568
C          -2.13250715287481     -5.31470429649343      0.04909464399864
C          -1.05242665026610     -6.06056594251354      0.52598562255970
C          -3.42444532048472     -5.61905191519688      0.41037068048411
C          -3.66399173496155     -6.68754268865431      1.26210310826770
C          -1.29901325564529     -7.09753540866930      1.41085143603056
C          -2.60176522746573     -7.41491597190339      1.76502960065907
H          -4.22973438581776     -5.01558835826860      0.01489276124005
H          -4.67873778203345     -6.93777656190575      1.53843511994436
H          -0.47290745868829     -7.66765085401275      1.80929822862278
H          -2.77926863803574     -8.23774715258380      2.44386581691750
H           0.58624233693590     -0.48095844424254     -0.62562692246504
H           2.51652973024519     -1.73662559987765      0.30924801794967
H          -1.54272285055189     -1.66670869597130     -1.13102495882678
H           4.59563142014220     -5.66684912938550      1.22771972849030
H           4.83828110533620     -8.11484947410606      0.91089239524435
C           0.56233992156145     -8.49575213625774     -0.69451663429121
C           2.96252715039542     -9.75415434575818     -0.08347675768224
C           0.74593486971180     -9.81550692161063     -0.98488391710801
C           1.95147468552282    -10.46257812809982     -0.65848843248314
H          -0.36538542100730     -8.01665224889233     -0.96504181763392
H          -0.04242675451776    -10.36879326589460     -1.47770458618347
H           2.07785937833070    -11.51320955617077     -0.88255640316097
H           3.90687057621082    -10.23141194413179      0.14665882143507
*
```

荧光或圆偏振荧光光谱的典型输入如下：

```orcainput
! PBE0 def2-TZVP def2/J def2-TZVP VeryTightSCF PAL8
%MaxCore 5120

%TDDFT NROOTS 5
       End

%ESD   ESDFlag     FLUOR or CPF
       GSHessian  "R_diphenylnaphthylamine_OptFreq.hess"
       DoHT        True
       Lines       Gauss
       InLineW     500
       STATES      1,2,3,4,5
       End

*xyz 0 1 
C           0.51103659781880     -1.54799809918165     -0.46957711710367
C          -0.67682083480241     -2.19898547218227     -0.76456508506476
C           1.59698089595014     -2.23913762447750      0.04536520831045
C           1.49004594789848     -3.60107534512753      0.24696861333386
C          -0.75027591609003     -3.56343872947031     -0.57021086417552
C           0.33765559244610     -4.27346122451739     -0.10341675327345
N           0.21984508391204     -5.66346290617628      0.07289766826829
O           2.52716581975956     -4.28847037580032      0.82258958688483
C           2.54101738078760     -5.65282427633174      0.65190453446035
C           1.43184892145219     -6.36105379222857      0.25831057061542
C           3.77147940706722     -6.27965254373750      0.89001683729049
C           3.89719111077242     -7.62085864051752      0.70851807608572
C           1.58029288205151     -7.74060974139699     -0.06585842329724
C           2.81811727341129     -8.37881977445777      0.20527726022176
O          -1.91500963727701     -4.25152600059560     -0.80702339426568
C          -2.13250715287481     -5.31470429649343      0.04909464399864
C          -1.05242665026610     -6.06056594251354      0.52598562255970
C          -3.42444532048472     -5.61905191519688      0.41037068048411
C          -3.66399173496155     -6.68754268865431      1.26210310826770
C          -1.29901325564529     -7.09753540866930      1.41085143603056
C          -2.60176522746573     -7.41491597190339      1.76502960065907
H          -4.22973438581776     -5.01558835826860      0.01489276124005
H          -4.67873778203345     -6.93777656190575      1.53843511994436
H          -0.47290745868829     -7.66765085401275      1.80929822862278
H          -2.77926863803574     -8.23774715258380      2.44386581691750
H           0.58624233693590     -0.48095844424254     -0.62562692246504
H           2.51652973024519     -1.73662559987765      0.30924801794967
H          -1.54272285055189     -1.66670869597130     -1.13102495882678
H           4.59563142014220     -5.66684912938550      1.22771972849030
H           4.83828110533620     -8.11484947410606      0.91089239524435
C           0.56233992156145     -8.49575213625774     -0.69451663429121
C           2.96252715039542     -9.75415434575818     -0.08347675768224
C           0.74593486971180     -9.81550692161063     -0.98488391710801
C           1.95147468552282    -10.46257812809982     -0.65848843248314
H          -0.36538542100730     -8.01665224889233     -0.96504181763392
H          -0.04242675451776    -10.36879326589460     -1.47770458618347
H           2.07785937833070    -11.51320955617077     -0.88255640316097
H           3.90687057621082    -10.23141194413179      0.14665882143507
*
```

结果汇总于 {numref}`fig:R_helicene_abs_ecd_fluor_cpfluor`。

(fig:R_helicene_abs_ecd_fluor_cpfluor)=
```{figure} ../../images/abs_ecd_fluor_cpfluor.*

二苯基萘胺 R 型（蓝色）和 L 型（红色）异构体的 ABS、ECD、荧光和 CPF 计算光谱与实验光谱（黑色）的比较。计算采用 FC+HT 振电耦合模型，所考察的 $\pi\rightarrow\pi^*$ 跃迁位于 25000 $cm^{-1}$。

```


(sec:spectroscopyproperties.esd.mcd)=
## 磁圆二色性
```{index} 使用 ESD 计算磁圆二色性
```

(sec:spectroscopyproperties.esd.mcd.general)=
### 理论概述

前述吸收光谱的计算方法可以推广到外磁场中体系对圆偏振光（CPL）的吸收，从而计算磁圆二色性（MCD）光谱 {cite}`foglia_esdmcd_2023`。在长度表象下对光与物质的相互作用采用电偶极近似，对于取向固定的单个分子，从初态 i 到末态 f 的跃迁对摩尔吸光系数的贡献可表示为：

$$
\epsilon(\omega)_{if} = \alpha \omega |\mathcal{E} \cdot \langle \Psi_i| \hat{\mu} | \Psi_f \rangle|^2 \delta(E_i - E_f \pm \hslash \omega)
$$ (eq:genabsorp)

其中 $\mathcal{E}$ 是入射光的偏振矢量，$\alpha$ 是由若干常数组成的正系数。

设光沿实验室固定坐标系的 $\hat{z}''$ 方向传播，则圆偏振光的偏振矢量为 $\mathcal{E} = \frac{1}{\sqrt{2} } (\hat{x}'' \pm i \hat{y}'')$，其中“$-$”号对应左圆偏振光，“$+$”号对应右圆偏振光。

与 {ref}`sec:spectroscopyproperties.mcd` 中的 MCD 计算类似，对所有可能的跃迁求和，并用三个旋转角 $\theta$、$\phi$ 和 $\chi$ 对分子取向求平均，即可得到总摩尔吸光系数。

$$
\epsilon(\omega) = \alpha \omega \int_0^{2\pi}\int_0^{2\pi}\int_0^{\pi} \sum_{if} \frac{e^{- \frac{\epsilon_i}{k_B T} }}{Z} |\mathcal{E} \cdot \langle \Psi_i| \hat{\mu} | \Psi_f \rangle|^2 sin(\theta) \delta(E_i - E_f \pm \hslash \omega) d\theta d\phi d\chi
$$ (eq:intabsorp)

令 $\chi$ 为分子在垂直于外加扰动磁场的平面内转过的角度，磁场方向与入射光传播方向共线。引入中间坐标系 $r'$ 后，可方便地用半数值方法计算式 {eq}`eq:intabsorp` 中的积分。

$$
\epsilon(\omega) = \alpha \omega \sum_p w_p \sum_{if}  \frac{e^{- \frac{\epsilon_i}{k_B T} }}{Z} \sum_{\beta \gamma = x',y'} \overline{\overline{\mathcal{E} }}_{\beta \gamma}
\langle \Psi_i| \hat{\mu}_\beta | \Psi_f \rangle
\langle \Psi_f| \hat{\mu}_\gamma | \Psi_i \rangle
\delta(E_i - E_f \pm \hslash \omega)
$$ (eq:intabsorpnum)

其中，$\theta$ 和 $\phi$ 的取值由数值积分网格上的点 p 指定，$x'$ 和 $y'$ 根据这两个角按式 {eq}`eq:muxy` 确定；对 $\chi$ 的积分已解析完成，其结果包含在 $\overline{\overline{\mathcal{E} }}_{\beta \gamma}$ 中。

$$
\begin{split}
    \hat{\mu}_{x'} &= cos(\theta) cos(\phi) \mu_{x''} + cos(\theta) sin(\phi) \mu_{y''} - sin(\theta) \mu_{z''} \\
    \hat{\mu}_{y'} &= -sin(\phi) \mu_{x''} + cos(\phi) \mu_{y''} 
\end{split}
$$ (eq:muxy)

$$
\overline{\overline{\mathcal{E} }}_{\beta \gamma}^\pm = \int_0^{2\pi} \mathcal{E}_\beta^\pm \mathcal{E}_\gamma^{\pm*} d\chi
$$ (eq:chiaver)

最后，采用 Born–Oppenheimer 近似并将 Dirac δ 函数写成时域形式，得到：

$$
\epsilon(\omega) = \alpha \omega  \sum_p w_p \sum_{if} \frac{e^{- \frac{\epsilon_i}{k_B T} }}{Z}  \sum_{\beta \gamma = x',y'} \overline{\overline{\mathcal{E} }}_{\beta \gamma} 
\langle \Theta_i| \hat{\mu}_\beta^e | \Theta_f \rangle
\langle \Theta_f| \hat{\mu}_\gamma^e | \Theta_i \rangle
\int e^{i (E_i-E_f-\omega)t} dt
$$ (eq:intabsorpnumvib)

再取体系对左、右圆偏振光的吸收之差，即得到 MCD 强度的表达式：

$$
\Delta \epsilon(\omega) = \epsilon^-(\omega) - \epsilon^+(\omega) = -2 \frac{\alpha}{Z}  
\omega \sum_{if} \sum_p w_p Im \Big[\int_{-\infty}^\infty \tilde{\chi} (t,x',y') e^{-i \hslash \omega t} dt \Big]
$$ (eq:mcdvib)

将跃迁矩对核位移的展开保留至一阶，所得 $\tilde{\chi}$ 为：

$$
\tilde{\chi} (t,\beta,\gamma)= e^{i \Delta E t} \Big[\hat{\mu}_{0\beta}\hat{\mu}_{0\gamma}^* \rho^{FC}(t)
+ \sum_k \frac{\partial \hat{\mu}_{\beta} }{\partial Q_k}\hat{\mu}_{0\gamma}^* \rho^{FC/HT}(t)
+ \sum_k \hat{\mu}_{0\beta} \frac{\partial \hat{\mu}_{\gamma}^*}{\partial Q_k} \rho^{FC/HT}(t)
+ \sum_{kl} \frac{\partial\hat{\mu}_{\beta} }{\partial Q_k} \frac{\partial\hat{\mu}_{\gamma}^*}{\partial Q_l} \rho^{HT}(t)
\Big]
$$ (eq:corrfuncaniso)

与 {ref}`sec:spectroscopyproperties.mcd` 中的处理类似，可用准简并微扰理论（QDPT，式 {eq}`eqn:mcdqdpt`）估算外磁场扰动下的跃迁矩；其导数则采用与 ESD 吸收光谱计算类似的方法进行数值近似。

与磷光计算中引入自旋–轨道耦合的做法类似，采用准简并微扰理论可在量子态的表示中计入外磁场的影响 {cite}`foglia_esdmcd_2023`。由此可计算体系对左、右圆偏振光的吸收差，得到经振动校正的磁圆二色谱。输入与前述吸收光谱计算类似，但应指定 ESD(MCD)。此外，还应给出外磁场强度 B（以高斯为单位），并选择用于半数值分子取向平均的 Lebedev 网格。

此方法仅适用于 TDDFT 给出的电子结构。设置 DOHT TRUE 可计入 Herzberg–Teller 效应。与吸收光谱计算一样，必须提供基态 Hessian 矩阵；激发态 Hessian 矩阵可直接提供，也可在忽略外磁场的近似下计算。输入示例如下：

```orcainput
!B3LYP DEF2-TZVP TIGHTSCF ESD(MCD) 

%TDDFT NROOTS 40
       TDA FALSE
END

%ESD    GSHESSIAN "pbq.hess"
        Hessflag AHAS
        DOHT    TRUE
        STATES 1
        B 50000.0
END

* xyzfile 0 1 pbq.xyz
```

与 ESB(ABS) 计算类似，MCD 光谱保存于 BASENAME.MCD 文件中，格式如下：

```orcainput
Energy          TotalSpectrum           IntensityFC             IntensityHT
4817.11         -6.324671e-05           -4.528264e-06           -5.871844e-05
5026.55         -6.717718e-05           -4.809014e-06           -6.236816e-05
5235.99         -7.126386e-05           -5.100843e-06           -6.616302e-05
5445.43         -7.551756e-05           -5.404513e-06           -7.011304e-05
5654.87         -7.994996e-05           -5.720850e-06           -7.422911e-05
5864.31         -8.457379e-05           -6.050750e-06           -7.852304e-05
...
```

(sec:spectroscopyproperties.esd.mcd.recom)=
### 专用关键词与使用建议

选择 ESD(MCD) 计算后，需在 `%esd` 块中定义两个变量：

-   B：磁场强度，单位为高斯。

-   LEBEDEVINTEGRATIONPOINTS：用于分子取向平均的积分网格。

MCD 信号通常比相应的吸收强度敏感得多，因此电子结构中的误差对 MCD 计算的影响也更大。强烈建议先充分了解所研究体系的电子结构，确认其中没有重大问题。具体建议如下：

-   为所得电子态指认点群对称性标记，并与更高水平的电子结构方法比较，以确认各态的能量排序正确。MCD 强度源于磁场扰动引起的态间相互作用，因此即使某个态不在所计算的能量范围内，只要它的能量位置有误，也可能影响 MCD 强度。我们不建议将这一方法当作黑箱使用。

-   建议先在完全相同的理论水平下进行 ESD 吸收光谱计算，核实吸收强度，并解决势能面表示中存在的问题。

-   使计算 MCD 强度与实验最为吻合的线型，可能不同于最适合吸收强度的线型。


(sec:spectroscopyproperties.esd.tips)=
## 使用技巧与故障排查

-   目前，ESD 模块与 TD-DFT 配合使用时效果最佳（见 {ref}`sec:spectroscopyproperties.excitedstates`），也可与 ROCIS（见 {ref}`sec:spectroscopyproperties.excitedstates.rocis`）、EOM/STEOM（见 {ref}`sec:spectroscopyproperties.eom` 和 {ref}`sec:spectroscopyproperties.steom`）及 CASSCF/NEVPT2（见 {ref}`sec:modelchemistries.casscf` 和 {ref}`sec:modelchemistries.nevpt2`）联用。如果只关心 FC 部分，也可提供所需的两个 Hessian 文件，并自行输入用任意方法算出的 DELE 和 TDIP（见 {ref}`sec:spectroscopyproperties.esd`）。

-   若在吸收或发射计算中启用 HT 效应，计算跃迁偶极矩数值导数时，不同位移点之间可能发生相位变化。程序对 TD-DFT 和 CASSCF 提供相位校正，其他方法则没有。请留意相位变化可能引入的误差。

-   遇到问题时，请检查 K\*K 的值。如果过大（通常指大于 7），程序会输出警告。这意味着两种几何结构之间的位移可能过大，谐振近似可能失效。可尝试用 TCUTFREQ 移除部分模式，或改用其他方法构建激发态势能面。

-   使用 DFT 时，即使泛函的选择对基态几何结构影响很小，也可能对激发态几何结构产生很大影响。杂化泛函通常比纯泛函更适合此类计算。

-   在 CASSCF/NEVPT2 中，IROOT 的含义与其他模块均不同。这里 IROOT 1 表示基态，IROOT 2 表示第一激发态，依此类推。如果态平均计算涉及多个自旋多重度，还需用 IMULT 指定相应的态块：IMULT 1 为第一块，IMULT 2 为第二块，依此类推。

-   使用 NEVPT2 时，IROOT 应对应于相应的 CASSCF 根，不要按微扰校正后的能量排序指定。

-   选择任一 HESSFLAG 选项后，程序会将激发态几何结构和 Hessian 矩阵保存到 BASENAME.ES.hess。如果还计算了相对于基态坐标的导数，程序也会保存 BASENAME.GS.hess。可复用这些文件，避免重复计算。如果只需获得激发态势能面，可在 %ESD 中设置 WRITEHESS TRUE，程序将在 Hessian 矩阵准备好后停止。

-   AH 在原理上较为完备，但不一定更好，因为这里依赖谐振近似，两种几何结构之间的位移过大可能导致误差。在某些情况下，VG、AHAS 等方法反而更合适。

-   如果 .hess 文件中的导数是对某一坐标系中的简正模式计算的，后续切勿将该文件与另一套坐标混用！程序不会自动变换这些导数。

-   有时低频模式的位移过大，或实验中相应振动的非谐性过强，需要将其移除。可用 TCUTFREQ 设置频率阈值（单位为 cm$^{-1}$），程序会移除低于该阈值的所有频率。

-   频率计算的参数可在 %FREQ 中调整（见 {ref}`sec:structurereactivity.frequencies`）。数值梯度的设置位于 %NUMGRAD 中（见 {ref}`sec:essentials.numericalgradients.numgrads`）。

-   计算速率时，LINES 只要不是 DELTA，就引入了近似。即使模拟光谱时需要较大线宽，也建议另用小得多的线宽（例如 10 cm$^{-1}$）计算速率，以获得更准确的数值。

-   如有疑问，可尝试提高 PRINTLEVEL。额外的输出信息可能有助于诊断具体问题。


## 激发态动力学模块详解

ORCA 提供了专门计算激发态相关性质的 `ORCA_ESD` 模块。它采用路径积分方法描述动力学过程 {cite}`de_souza_fluor_2018`，可预测吸收和发射光谱、跃迁速率、共振拉曼光谱以及 MCD 光谱。该模块具备 `ORCA_ASA` 的部分功能，还提供了下文将介绍的其他功能。这里不进行沿时间轨迹传播的常规动力学模拟，而是根据所研究的过程，求解相应的跃迁速率或强度方程。

这一理论之所以可行，是因为多维谐振子的路径积分有解析解，因此将核运动视为谐振动是关键假设。在许多情况下，这一近似确实成立，所得结果与实验十分吻合。{ref}`sec:spectroscopyproperties.esd` 已介绍 `ORCA_ESD` 模块的基本用法并给出若干算例，建议先阅读这些内容，再了解下文的细节。下面分别讨论模块各部分的具体实现和相关关键词。本节末尾列有完整的关键词表。

### 吸收和发射的速率与光谱

(sec:spectroscopyproperties.sec:esd.absorption.theory)=
#### 理论概述

计算吸收或发射速率的出发点，是对电磁场量子化后得到的初态和末态之间的跃迁速率方程：

$$
k(\omega)_{if} = \frac{4\omega^3 n^2}{3\hbar c^3} | \langle \Psi_i | \widehat{\mu} | \Psi_f \rangle |^2 \delta(E_i - E_f \pm \hbar\omega)
$$ (eq:fermi-photon)

其中 $\hbar\omega$ 为光子能量，$\widehat\mu$ 为偶极算符；按 Strickler 和 Berg 的建议，$n$ 取溶剂的折射率 {cite}`strickler_relationship_1962`。

求取 $k(\omega)$ 的一种方法是在频域中计算：对满足式 [\[eq:fermi-photon\]](#eq:fermi-photon){reference-type="eqref" reference="eq:fermi-photon"} 中 Dirac δ 函数条件的所有初、末态组合计算 Franck–Condon 因子，并按相应的权重计入热布居可及的各初态，即

$$
k_{}^{obs} = \int k(\omega) d\omega, \qquad  k(\omega) = \sum_{if}P_i(T)k_{if}(\omega),
$$ (eq:fermi-photon-T2)

其中 $P_i(T) = e^{-\frac{\epsilon_i}{k_BT} }/Z$ 为温度 $T$ 下某个初态的 Boltzmann 布居，$\epsilon_i$ 为态 $i$ 的总振动能，$Z$ 为振动配分函数。然而，这种方法可能需要计入数目极大的态，尤其是在存在低频模式时。这里采用另一种做法，利用 Dirac δ 函数的傅里叶变换表示转到时域：

$$
\delta(\omega) = \frac{1}{2\pi} \int_{-\infty}^{+\infty} e^{i\omega t} dt,
$$ (eq:FTdelta)

由此得到需用原子单位求解的方程：

$$
k(\omega) = \frac{2\omega^3}{3\pi c^3Z} 
\sum_{if}e^{-\frac{\epsilon_i}{k_BT} } \langle\Theta_i|\vec\mu^e |\bar{\Theta}_f \rangle \langle\bar{\Theta}_f|\vec\mu^e |\Theta_i \rangle \nonumber \int e^{i(E_i-E_f - \omega)t} dt,
$$ (eq:kF1)

其中 $\vec\mu^e$ 为“电子跃迁偶极矩”，$|\Theta \rangle$ 为初态或末态的振动波函数。

再经过若干推导，重新定义时间变量并插入单位算符的完备性展开，可以证明，上式最终可简化为对时间步长为 $\Delta t$ 的关联函数 $\chi(t)$ 作离散傅里叶变换（DFT），再乘以预因子 $\alpha$ {cite}`de_souza_fluor_2018`：

$$\begin{aligned}
k(\omega) &= \alpha \int Tr(\vec\mu^e e^{-i\widehat{H}\tau}\vec{\mu^e} e^{-i\widehat{\overline{H} }\bar{\tau} })e^{i \Delta E t}e^{-i\omega t} dt\nonumber \\
&= \alpha \int \chi(t)e^{-i \omega t} dt\nonumber\\
&= 2\alpha \hspace{5pt} \mathfrak{Re} \int_0^{\infty} \chi(t)e^{-i\omega t} dt\nonumber\\ 
&\simeq 2\alpha \Delta t \hspace{5pt} \mathfrak{Re} \hspace{5pt} DFT\{\chi(t)\},\end{aligned}
$$ (eq:kF4)

随后用路径积分在每个时间点 $t$ 解析计算这一关联函数。

如果考虑跃迁偶极矩的电子部分随核位移而变化，并允许它依赖于简正坐标（$\bm{Q}$），例如作如下展开：

$$
\vec\mu^e(\bm{{Q} }) =  \vec\mu_0^e +\sum_{i} \left.\frac{\partial{\vec\mu^e} }{\partial{Q_i} }\right|_{\bm{Q}=0}  Q_i + \ldots,
$$ (eq:Taylor-dipole)

就可以计入振电耦合，即所谓的 Herzberg–Teller（HT）效应。Franck–Condon（FC）近似只保留与坐标无关的项。计入 HT 效应时的关联函数可由 FC 关联函数递推得到，因此计算效率很高。需要强调的是，展开跃迁偶极矩必须选定**一套**坐标。我们的处理始终使用**末态**坐标，这一选择的影响将在下文讨论。

这一理论的另一个要点是，求解路径积分必须始终使用同一套坐标，可选初态坐标（$\bm{Q}$）或末态坐标（$\bm{\bar{Q} }$，上划线表示末态坐标）。由于计算的是跃迁矩阵元，必须将一套坐标变换到另一套坐标。容易证明，两者之间的关系为

$$
\bm{Q} = \bm{J\overline{Q} } + \bm{K}.
$$ (eq:duschinsky)

这一关系由 Duschinsky 在 20 世纪 30 年代末首次提出 {cite}`duschisnky_notitle_1937`。其中 Duschinsky 旋转矩阵 $\mathbf{J}$ 和位移向量 $\mathbf{K}$ 定义为

$$\mathbf{J} = \mathbf{L}_x^{\text{T} }\mathbf{\overline{L} }_x, \qquad
\mathbf{K}=\mathbf{L}_x^{\text{T} }(\bm{\overline{q}_0}-\mathbf{q_0}),$$

其中 $\mathbf{L}_x$ 是由简正模式构成的矩阵，此处用笛卡尔坐标（$x$）表示；$\mathbf{q_0}$ 为质量加权坐标（$q_i = \sqrt{m_i}x_i$）。

程序首先读取并获得初态和末态的几何结构与 Hessian 矩阵，然后计算 Duschinsky 旋转矩阵和位移向量，求取跃迁偶极矩的导数，并计算关联函数。最后进行离散傅里叶变换，求得速率，并在需要时输出。
由于实验观测的强度与速率成正比，程序也会计算光谱，并将其写入 BASENAME.spectrum 文件。若在 %ESD 中指定 PRINTLEVEL HIGH，关联函数还会写入 BASENAME.corrfunc 文件。

注意：发射光谱的强度采用任意单位，而吸收光谱的强度对应于实验中的摩尔吸光系数（$\varepsilon$），单位为 L mol$^{-1}$cm$^{-1}$ {cite}`de_souza_fluor_2018`。应注意，这些强度取决于所采用的谱线宽度。

(sec:spectroscopyproperties.esd.absorption.espes)=
#### 激发态势能面的近似方法

如 {ref}`sec:spectroscopyproperties.esd` 所述，预测速率至少需要基态（GS）和激发态（ES）各自的几何结构与 Hessian 矩阵。ORCA 提供七种激发态势能面近似方法：AHAS、VH、VG、HHBS、HHAS、UFBS 和 UFAS，可通过 %ESD 块中的 HESSFLAG 选择。如果实际优化了激发态几何结构并输入相应的 Hessian 矩阵，则称为绝热 Hessian（AH）方法，输入中无需另行指定选择该方法的关键词。

注意：当前版本中，这些近似仅可直接用于吸收、荧光和共振拉曼光谱，不能直接用于磷光或 ISC 速率计算。不过，可以先借用荧光或吸收计算来生成近似的激发态 Hessian 矩阵，再将其用于 AH 计算，从而求出磷光或 ISC 速率（见下文）。

这些近似的基本思路是执行一次几何更新（拟牛顿步为 $\bm{\Delta S = -gH^{-1} }$，增广 Hessian 步为 $\bm{\Delta S = -g(H+S)^{-1} }$），由此求得激发态结构，并采用相应的近似获得激发态 Hessian 矩阵。下表 {numref}`table:esd_methods` 的“几何更新步”一列列出更新时所用的梯度（$\mathbf{g}$）与 Hessian 矩阵（$\mathbf{H}$），最后一列说明如何得到最终的激发态 Hessian 矩阵。

(table:esd_methods)=
:::{list-table} 估算激发态势能面的方法
:header-rows: 1
:stub-columns: 1

* - 方法
  - 几何更新步
  - 激发态 Hessian 矩阵

* - AHAS
  - 激发态梯度 + 基态 Hessian
  - 在激发态几何结构处计算
* - VH
  - 激发态梯度 + 在基态几何结构处计算的激发态 Hessian
  - 在基态几何结构处计算
* - VG（默认）
  - 激发态梯度 + 基态 Hessian
  - 与基态 Hessian 相同
* - VGFC
  - 激发态梯度 + 基态 Hessian
  - 与基态 Hessian 相同（另设 APPROXADEN TRUE）
* - HHBS
  - 激发态梯度 + 在基态几何结构处计算的混合激发态 Hessian
  - 基态几何结构处的混合 Hessian
* - HHAS
  - 激发态梯度 + 基态 Hessian
  - 激发态几何结构处的混合 Hessian
* - UFBS
  - 激发态梯度 + 在基态几何结构处用更新频率构造的激发态 Hessian
  - 在基态几何结构处用更新频率构造的激发态 Hessian
* - UFAS
  - 激发态梯度 + 基态 Hessian
  - 在激发态几何结构处用更新频率构造的激发态 Hessian
:::

注意：输入文件必须使用基态几何结构，且与 GSHESSIAN 中的结构完全一致！若在输入中指定 OPT FREQ，生成的 .xyz 文件与 .hess 文件含有相同的几何结构。若直接从 .hess 文件取坐标，请注意其采用原子单位，必须在主输入行指定 BOHRS。

完成激发态势能面计算后，程序会写出 BASENAME.ES.hess 文件，供后续计算使用。例如，可在单独的 AH 计算中使用该文件，将其中的几何结构和 Hessian 矩阵分别当作优化后的激发态几何结构和精确的激发态 Hessian（实际上两者均为近似）。这样，即使 ESD 不直接支持用近似激发态势能面计算磷光和 ISC 速率，仍可分步完成。例如，若采用 VG 近似描述三重态势能面，并在 TDDFT 水平下计算激发态梯度，则从三重态到 $S_0$ 态的磷光速率可按如下步骤计算：

-   用 VG 近似运行一次 ESD 荧光计算，在 %TDDFT 块中加入“IROOTMULT TRIPLET”。所得速率和光谱没有物理意义，但生成的 BASENAME.ES.hess 文件给出的正是三重态势能面的 VG 近似。

-   采用 AH 方法运行 ESD 磷光计算，将上述 BASENAME.ES.hess 文件指定为 TSHESSIAN。

这样，第一次 ESD 计算仅用标量三重态的信息计算 VG 步，第二次 ESD 计算则仅使用经 SOC 校正的态。因此，三重态的三个自旋子能级均可使用同一份激发态 Hessian 文件。

除 BASENAME.ES.hess 外，如果基态 Hessian 文件的内容也有更新，例如添加了跃迁偶极矩导数，程序还会写出 BASENAME.GS.hess。

-   几何更新步由 GEOMSTEP 控制，可选 QN 或 AUGHESS。

-   目前并非所有激发态 Hessian 矩阵都能解析计算（详见 {ref}`sec:spectroscopyproperties.tddft.Hessian`）。频率计算的参数可在 %FREQ 中调整（见 {ref}`sec:structurereactivity.frequencies`），数值梯度的参数在 %NUMGRAD 中设置（见 {ref}`sec:essentials.numericalgradients.numgrads`）。

-   激发态混合 Hessian 的计算方法与 {ref}`sec:structurereactivity.geomopt.hybridhess` 所述相同，只是这里的“模型”Hessian 取基态 Hessian。

-   更新频率后，沿用基态简正模式，按 $\mathbf{H}_{up} = \bm{L\omega}^2_{up}\mathbf{L}^T$ 重新构造激发态 Hessian 矩阵。其中 $\mathbf{L}$ 是简正模式矩阵，$\omega_{up}$ 为更新后的频率；负频率在平方后仍保留负号。

-   是否更新频率，取决于给定位移步后的能量计算结果。若激发态模式与基态模式相同，则使能量改变 $\delta E$ 所需的坐标位移 $\delta q_i$ 为 $\delta q_i = (-\frac{g_i}{\sqrt{\omega_i} } + \frac{\sqrt{g_i^2} }{\omega_i} + 2\delta E \omega_i)/\omega_i$。默认的 $\delta E$ 为 $10^{-4}$ Eh，通常高于所用方法的误差。若沿该步移动后的能量误差超过 UPDATEFREQERR 的阈值（默认为 0.20，即 20%），则计算梯度并重新求取频率；否则，假定该模式及其频率均与基态相同。

-   更新频率法不校正简正模式，但所需的梯度计算少得多，因此可显著加快 Hessian 矩阵的计算。同时也能得到对各模式的导数。

-   预期能量误差 $\delta E$ 可用 UF_DELE 更改。

-   默认方法是 VG；对于不熟悉的体系，AHAS 更可靠，但计算开销大得多（见 {ref}`sec:spectroscopyproperties.esd.absorption.ahas` 和文献 {cite}`de_souza_fluor_2018`）。

-   务必检查输出中的 $K_i^2$ 之和。如果数值过大（约高于 8），说明两种几何结构之间的位移过大，理论可能不再适用；此时可尝试其他坐标系（见 {ref}`sec:spectroscopyproperties.esd.absorption.coordsys`）。

-   还应检查更新一步前后两种几何结构的均方根偏差（RMSD）。如果差异过大，几何更新步可能存在问题。

(sec:spectroscopyproperties.esd.absorption.custom)=
#### 组合使用不同方法

原则上，`ORCA_ESD` 模块所需的不同物理量可用不同的方法计算。例如，可以利用 (TD)DFT 解析梯度获得基态和激发态的几何结构及 Hessian 矩阵，再用 STEOM-CCSD 等更精细的方法计算能量和跃迁偶极矩。为此，只需输入 Hessian 矩阵，通过 DELE 指定两个态之间的能量差（各态能量必须在各自的几何结构处计算！），并通过 TDIP x,y,z 输入跃迁偶极矩。如果涉及 SOC，跃迁偶极矩为复数，则使用 TDIP x.real, x.imag, y.real, y.imag, z.real, z.imag。程序会自动识别这两种情况。若不提供这些值，模块会在运行中求取；因此也可只指定所需的激发态方法，让程序计算 DELE 和 TDIP。

注意：不建议在同一个几何更新步中混用不同理论水平。例如，用 DFT 得到基态 Hessian 矩阵，再结合 CASSCF 激发态数值梯度走一步，结果可能不合理。即使只是在两者中采用不同的 DFT 泛函，也可能出现同样的问题。

(sec:spectroscopyproperties.esd.absorption.freq)=
#### 移除频率

若计算激发态 Hessian 矩阵后得到负频率，关联函数的计算可能遇到困难。模块默认将所有负频率转为正值；若有频率低于 -300 cm$^{-1}$，程序会输出警告。这时所得结构很可能处于鞍点，甚至不是极小点，因而应谨慎看待结果。

也可在 %ESD 中设置 IFREQFLAG REMOVE，将负频率及基态中与之对应的频率完全移除；设置 IFREQFLAG LEAVE 则保留负值。

有时低频模式的位移过大（可检查 $\mathbf{K}$ 向量），或实验中的低频振动非谐性太强，可能希望将其移除。可设置 TCUTFREQ（单位为 cm$^{-1}$），程序会移除低于所给阈值的所有频率。

(sec:spectroscopyproperties.esd.absorption.coordsys)=
### 简正模式的坐标系

对于存在氢键、$\pi$ 堆积等弱相互作用的体系，以及联苯和类似的平面分子，常会出现与键角弯曲有关的低频大振幅模式。研究表明，在某些情况下，从笛卡尔坐标变换得到的简正模式不足以描述具有这类大振幅运动的体系 {cite}`cerezo_harmonic_2013`。此时，更适合用内坐标等曲线坐标定义简正模式。

从笛卡尔坐标（$\mathbf{x}$）到内坐标（$\mathbf{s}$）的一阶变换由 Wilson 的 $\mathbf{B}$ 矩阵 {cite}`jr_molecular_1980` 给出：

$$
\mathbf{s} = \bm{B(x-x_0) },
$$ (eq:Wilsons_B)

此处默认采用 Baker 的离域内坐标 {cite}`baker_constrained_1997`。首先构建一组冗余内坐标，然后对 $\mathbf{G} = \mathbf{BB}^T$ 矩阵进行奇异值分解，得到非冗余坐标集。后者可由 $\mathbf{B' = U}^T\mathbf{B}$ 构造，其中 $\mathbf{U}$ 由 $\mathbf{G}$ 的非零特征值所对应的特征向量组成。随后，通过 $\mathbf{B'' = G'}^{-1/2}\mathbf{U}^T\mathbf{B}$ 构造正交坐标集。由于特征向量不是坐标的连续函数，为避免任意选取特征向量，我们遵循 Reimers 的处理 {cite}`reimers_practical_2001`，令 $\mathbf{G}^{-1/2}\mathbf{U}^T = \mathbf{\overline{G} }^{-1/2}\mathbf{\overline{U} }^T$，即对初态和末态坐标使用同一变换。请注意，由于采用了近似，Duschinsky 旋转矩阵中可能出现大于 1 的元素，算出的速率也可能略有变化。内坐标下的简正模式（$\mathbf{L}_s$）由笛卡尔坐标下的简正模式（$\mathbf{L}_x$）按下式得到：

$$
\mathbf{L}_s = \mathbf{B''M}^{1/2}\mathbf{L}_x,
$$ (eq:L_cart_to_int)

Duschinsky 关系（式 {eq}`eq:duschinsky`）依然成立 {cite}`cerezo_harmonic_2013`，位移向量可直接写为

$$
\mathbf{K}_s = \mathbf{L}_s^T(\mathbf{\overline{s} } - \mathbf{s}).
$$ (eq:K_cart_to_int)

可通过 COORDSYS 选择坐标系：CARTESIAN 为笛卡尔坐标；INTERNAL 为 Baker 离域内坐标（默认）；WINT 为按 Swart 和 Bickelhaupt 的方法加权的内坐标 {cite}`swart_optimization_2006`；FCWL 采用 Lindh 的力常数加权方法 {cite}`lindh_force-constant_1999`；FCWS 与 FCWL 类似，但改用 Swart 的模型 Hessian 矩阵。

注意：使用内坐标计算通常效果更好，但也有例外。如果遇到问题，也可尝试笛卡尔坐标。

(sec:spectroscopyproperties.esd.absorption.bandj)=
#### 几何结构的旋转与 Duschinsky 矩阵

电子跃迁不应伴随分子整体的平移和转动 {cite}`sando_ab_2001`。在后续计算之前，程序先叠合初态与末态结构，使其满足 Eckart 条件。具体做法是求取旋转矩阵 $\mathbb{B}$，使 $\sum m_i(\mathbb{B}\bm{R_i} \times \bm{\overline{R}_i})=0$ {cite}`dymarsky_computation_2005`，其中 $\bm{R}$ 为笛卡尔坐标。旋转初态几何结构时，相应的简正模式 $\bm{L}_x$ 也必须一同旋转。设置 USEB FALSE 可关闭此步骤。

默认将 Duschinsky 旋转矩阵设为单位矩阵，以使用快得多的算法。设置 USEJ TRUE 即可显式计入 Duschinsky 旋转。可用对角性指数（DI）衡量该矩阵接近对角矩阵的程度，这里定义为 $\sqrt{\sum_i \mathbf{J}_{ii}^2 / \sum_{ij}\mathbf{J}_{ij}^2}$。DI=1 对应完全对角的矩阵。模式之间的混合程度用混合指数表征，这里定义为 $\langle |J_{max}| \rangle$，即逐行取最大的 $J_i$ 的绝对值，再对各行求平均。若 DI=1，初态的每个简正坐标都对应于末态的一个相同模式。设置 USEJ=TRUE 时，程序会输出 $\mathbf{J}$ 矩阵中最大的分量及 $\mathbf{K}$ 向量，便于判断具体哪些模式发生了混合。

(sec:spectroscopyproperties.esd.absorption.der)=
#### 跃迁偶极矩的导数

跃迁偶极矩对末态简正坐标的导数可直接由其对笛卡尔坐标的导数按下式求得：

$$
\mathbf{U}(\mathbf{\overline{Q} }) = \mathbf{\overline{L} }_x^T \mathbf{M}^{-1/2} \mathbf{U(\overline{R} }),
$$ (eq:TDIPder)

其中 $\mathbf{U}$ 为由导数的 x、y 和 z 分量构成的矩阵，$\mathbf{M}$ 为以原子质量为对角元的 $3N\times 3N$ 矩阵。如果已有对初态坐标的导数，还可利用 Duschinsky 关系将其变换为对末态坐标的导数。假定 $\vec\mu^e_0(\mathbf{\overline{Q} }) + \sum_i \frac{\partial \vec\mu^e}{\partial \overline{Q}_i}\overline{Q}_i = \vec\mu^e_0(\mathbf{Q}) + \sum_i \frac{\partial \vec\mu^e}{\partial Q_i}Q_i$，则有

$$
\frac{\partial \vec\mu^e}{ \partial \overline{Q}_k} = \sum_j \mathbf J_{jk}\frac{\partial \vec\mu^e}{\partial Q_j}.
$$ (eq:DIPConv2)

由于式 {eq}`eq:DIPConv2` 是近似关系，程序默认不进行这一变换。若要启用，可在 %ESD 中设置 CONVDER TRUE。

注意：如果已有对末态笛卡尔坐标的导数（例如使用 AHAS 计算吸收光谱时），则转换到末态简正坐标原则上是精确的。不过，仍可能出现数值问题；计算频率时请使用较大的 GRAD！

另一种做法是沿各简正模式施加位移，数值计算这些导数。此时使用无量纲简正坐标 $q_i = \omega_i^{1/2}Q_i$ 较为方便，它们表示势能面上按比例缩放的位移 {cite}`petrenko_efficient_2011`。默认使用 $\Delta q = 0.01$，可通过 DER_DELQ 修改。

-   再次提醒，切勿混用不同的坐标系。如果已对某一套坐标计算了导数，随后改用其他坐标，就必须重新计算。可以手动从 BASENAME.ES.hess 文件中删除已有导数。

-   对于杂化泛函，可在 %ESD 中设置 STDA TRUE，以 DFT 计算梯度、能量和跃迁偶极矩，只在计算跃迁偶极矩导数时使用快速的简化 TDA（见 {ref}`sec:spectroscopyproperties.tddft.stda`）。

-   以下简便方法可加快导数计算。如果第一个位移点的跃迁偶极矩非常接近参考值，可认为导数较小，只用正向位移计算导数（通常误差很小）。如果变化足够大，则也计算负向位移点，并采用中心差分。这是默认方法，设置 FASTDER FALSE 可将其关闭。

-   在 %ESD 中设置 CENTRALDIFF FALSE 可完全禁用中心差分。

-   遇到问题时，可提高 PRINTLEVEL，逐项检查导数计算。位移过程中可能发生了根翻转，也可能存在其他问题。

(sec:spectroscopyproperties.esd.absorption.ft)=
#### 傅里叶变换步骤

算出关联函数后，需要进行傅里叶变换（FT）。数值变换要求恰当地选择计算时间点的网格，因为它会影响频域结果。我们发展了一种根据所需最终光谱分辨率生成最优参数的方法 {cite}`de_souza_fluor_2018`，程序默认采用该方法。也可在 %ESD 中通过 NPOINTS 和 MAXTIME（时间必须使用原子单位！）自行指定网格。需要注意以下几点：

-   程序使用高效的 Cooley–Tukey 算法进行傅里叶变换，因此 NPOINTS 应为 2 的倍数。输入可填写任意数值，程序会在需要时向上调整为下一个 2 的倍数。

-   MAXTIME 应足够长，使关联函数衰减到零。若出现问题，请查看 BASENAME.corrfunc 文件，检查函数是否已衰减。

-   通过 SPECRES 指定的光谱分辨率越精细，所需的 MAXTIME 就越大。

-   增大 MAXTIME 时，还必须相应增加 NPOINTS，否则时间网格过于稀疏，会跳过许多振荡。

(sec:spectroscopyproperties.esd.absorption.options)=
#### 光谱选项

最终光谱保存于 BASENAME.spectrum 文件。如 {ref}`sec:spectroscopyproperties.esd` 所述，文件中分别列出总光谱、FC 分量和 HT 分量。具体说明如下：

-   程序会自动给出保存光谱的范围，也可在 %ESD 中用 SPECRANGE 指定，例如 SPECRANGE 10000,70000。

-   所有相关输入量都应使用 CM-1 作为单位；输出单位可通过 UNIT 设为 CM-1、NM 或 EV。

-   为使关联函数更好地收敛，并使光谱更接近实验，可用线型函数代替 δ 函数。默认使用洛伦兹线型；LINES 可设为 DELTA、LORENTZ、GAUSS 或 VOIGT。

-   DELTA 线型可能使关联函数一直振荡而不衰减，请慎用这一选项。

-   默认线宽为 LINEW 50 和 INLINEW 250。

-   采用 VOIGT 线型时，可用 INLINEW 单独控制高斯宽度。默认情况下，它按洛伦兹宽度成比例设置，使二者具有相同的半高全宽。

-   LINEW 和 INLINEW 本身并非相应曲线的半高全宽（$FWHM$）。两者的关系为 $FWHM_{lorentz} = 2\times LINEW$ 和 $FWHM_{gauss} = 2.355 \times INLINEW$。VOIGT 曲线的关系稍复杂，可用另外两种线型的半高全宽近似表示为 $FWHM_{voigt} = 0.5346\times FHWM_{lorentz} + \sqrt{(0.2166\times FWHM_{lorentz}^2 + FWHM_{gauss}^2) }$。

-   可通过 SPECRES 调整光谱分辨率，其默认值为 LINEW 的一定比例。分辨率越高（SPECRES 越小），关联函数所需的网格就越大，要计算的时间点也越多。

(sec:spectroscopyproperties.esd.absorption.general)=
#### 通用设置

-   吸收和发射计算均精确计入温度效应 {cite}`de_souza_fluor_2018`，温度可通过 TEMP 指定。

-   将 PRINTLEVEL 设为 HIGH 可输出更多细节，包括 Huang–Rhys 因子，可据此分析不同振动模式对速率或光谱的贡献。

-   可在 %ESD 中设置 SCALING，将从 Hessian 文件读取的频率乘以指定的缩放因子。默认值为 1.0。

-   如有需要，也可设置 TDIPSCALING，对跃迁偶极矩进行缩放。

-   若只需计算激发态势能面，设置 WRITEHESS TRUE 即可；程序会跳过关联函数计算。

-   要使用最快的算法，可将 SAMEFREQ 设为 TRUE。程序会采用位移振子（DO）模型，假定初态与末态的 Hessian 矩阵相同，以最高效率计算关联函数。

-   计算磷光速率时，必须手动输入绝热能量差 DELE（两个态各自在其几何结构处的能量之差）。此外，务必启用 SOC 模块。

### 系间窜越速率

(sec:spectroscopyproperties.esd.isc.theory)=
#### 理论概述

给定初态 $i$ 和末态 $f$ 之间的系间窜越（ISC）速率可由费米黄金规则计算：

$$
k(\omega)_{if} = \frac{2 \pi}{\hbar} | \langle \Psi_f | \widehat{H}_{SO} | \Psi_i \rangle |^2 \delta(E_i - E_f),
$$ (eq:isc_rates)

除频率项外，这与荧光的式 {eq}`eq:fermi-photon` 十分相似。这里也可用同样的方法转到时域，余下的只是一个简单的时间积分，其求解难度不高于前述方程。

计算 ISC 速率时，可以使用前文介绍的所有功能，包括 Duschinsky 旋转、振电耦合效应以及不同的坐标系等。如 {ref}`sec:spectroscopyproperties.esd.isc` 所述，目前该功能针对 CIS/TDDFT 作了优化，但也可用于更一般的情形：用较简单的方法获得几何结构和 Hessian 矩阵，必要时再用更高水平的方法计算 SOC 矩阵元。

(sec:spectroscopyproperties.esd.isc.tips)=
#### 使用技巧

-   使用 ESD(ISC) 时必须提供 DELE，程序不会自动计算该值。它等于初态能量减去末态能量，两者均在各自的几何结构处求得。

-   用任意方法求得的 SOC 矩阵元均可通过 SOCME Re, Im 输入，其中 Re 和 Im 分别为矩阵元的实部和虚部。

-   TD-DFT 给出的 SOCME 通常尚可，但最低单重态与三重态之间的矩阵元可能例外。在这种情况下，多参考计算可能更合适。

-   如果末态能量高于初态，DELE 为负值。这时 ISC 需要克服能垒，速率对温度更为敏感。

-   与荧光不同，ISC 速率对是否计入 Duschinsky 旋转非常敏感，使用 USEJ FALSE 时请格外留意。

-   LINES 默认为 GAUSS，INLINEW 的默认值 250 $cm^{-1}$ 可能过大。应小幅改变线宽，检查其影响。选择其他 LINES 可能增大误差，更改时应谨慎。

(sec:spectroscopyproperties.esd.raman)=
### 共振拉曼光谱

(sec:spectroscopyproperties.esd.raman.general)=
#### 理论概述

根据实验装置的不同，测量拉曼强度的方式有多种。D. A. Long 对此作过详细讨论 {cite}`long_raman_2001,de_souza_RRaman_2019`。其中与装置无关的量是散射因子（又称拉曼活性），定义为：

$$
S = 45a^2 + 7\gamma \hspace{10 pt} \left( \frac{C^2 m^2}{amu V^2} \right),
$$ (eq:scateringfactor)

其中 $a$ 与初、末态之间“跃迁极化率” $\langle \Psi_f| \hat{\alpha} | \Psi_i \rangle =  \alpha_{if}$ 的各向同性部分有关，初、末态的振动量子数不同：

$$a = \frac{1}{3}|(\alpha_{xx}+\alpha_{yy}+\alpha_{zz})|$$

$\gamma$ 还与该张量的非对角元有关：

$$\gamma = \frac{1}{2} [|(\alpha_{xx}-\alpha_{yy})|^2 + |(\alpha_{yy}-\alpha_{zz})|^2 + |(\alpha_{zz}-\alpha_{xx})|^2 +6(|\alpha_{xy}|^2 + |\alpha_{yz}|^2 + |\alpha_{xz}|^2)].$$

跃迁极化率本身可用 Kramers、Heisenberg 和 Dirac（KHD）理论计算。可以证明，它的每个笛卡尔分量均可写成对态求和的形式：

$$
 \alpha_{\rho\sigma}^{if} = \frac{1}{\hbar} \sum_{n \neq i,f} \left( \frac{\langle \Psi_f | \mu_\rho | \Psi_n \rangle \langle \Psi_n | \mu_\sigma | \Psi_i \rangle }{\Delta E_{ni} - \omega_{laser} + i\gamma_{lt} } + \frac{\langle \Psi_f | \mu_\rho | \Psi_n \rangle \langle \Psi_n | \mu_\sigma | \Psi_i \rangle }{\Delta E_{ni} + \omega_{laser} + i\gamma_{lt} } \right)
$$ (eq:KHD_alpha)

在式 {eq}`eq:KHD_alpha` 中，对任意数目的电子激发态 $n$ 求和。$\Delta E_{in}$ 为初态与激发态的能量差，$\omega_{laser}$ 为激光能量，$\gamma_{lt}$ 为寿命展宽，用来避免分母为零。当激光频率接近相应的激发跃迁频率时，第一项远大于第二项，因此极化率可近似为

$$
\alpha_{\rho\sigma}^{if} \simeq \frac{1}{\hbar} \sum_{n \neq i,f} \left( \frac{\langle \Psi_f | \mu_\rho | \Psi_n \rangle \langle \Psi_n | \mu_\sigma | \Psi_i \rangle }{\Delta E_{ni} - \omega_{laser} + i\gamma_{lt} } \right).
$$ (eq:KHD_alpha_2)

将 $1/x$ 写成如下积分形式后，可用路径积分方法求解这一方程：

$$
\frac{1}{x} = \frac{i}{\hbar} \int_0^{\infty}e^{-ixt/\hbar}dt
$$ (eq:1/x)

于是 $\alpha_{if}$ 的各分量可表示为：

$$
\alpha_{\rho\sigma}^{if} \simeq  \sum_{n \neq i,f} \frac{i}{\hbar^2}\int_{0}^{\infty}\langle \Psi_f | \mu_\rho | \Psi_n \rangle \langle \Psi_n | \mu_\sigma | \Psi_i \rangle e^{-it(\Delta E_{in} - \omega_{laser} - i\gamma_{lt}) }dt
$$ (eq:alpha_3)

从上式出发，可以证明 $\alpha_{\rho\sigma}^{if}$ 可由某个关联函数的积分求得 {cite}`de_souza_RRaman_2019`，该函数与前文所述类似。这里同样采用路径积分方法计算，因此需要激发态的几何结构和 Hessian 矩阵。如果没有输入激发态势能面，`ORCA_ESD` 模块会先预测该势能面，再计算 $\alpha_{if}$，最后将散射因子写入名为 BASENAME.spectrum.LASERE 的光谱文件。

注意：在 %ESD 中将 RRINTENS 设为 TRUE，即可得到在 90 度方向收集两种偏振分量时的实际拉曼强度 I($\pi/2; \parallel^{s}+\perp^{s},\perp^{i}$) {cite}`long_raman_2001`。

注意 2：在当前实现中，如果指定多态计算，程序将分别对每个态求解式 {eq}`eq:KHD_alpha_2`，最后再将所有光谱相加。

(sec:spectroscopyproperties.esd.raman.keywords)=
#### 专用关键词与计算细节

求解式 {eq}`eq:alpha_3` 所需的信息与吸收和发射计算相同，前述各种激发态势能面近似也均适用。主要区别是这里应通过 LASERE 指定激光能量。若未指定，默认取基态与激发态之间的 0-0 能量差。更多说明见 {ref}`sec:spectroscopyproperties.esd.resonanceraman`。

-   可以通过 LASERE 1,2,3,4 等写法指定多个激光能量。每个能量对应的光谱会分别保存到不同的 BASENAME.spectrum.LASERE 文件。

-   也可以用 STATES 1,2,3 等写法指定多个激发态，最终光谱为各 $\alpha_{if}$ 对应散射因子的总和。目前不能同时指定多个态和多个激光能量。

-   积分网格也按前文所述的原则自动选择。

-   共振拉曼计算的默认线型为 VOIGT。

-   RR 光谱的谱线展宽由 RRSLINEW 指定。在这种情况下，LINEW 和 INLINEW 仅用于计算关联函数。

-   本模型目前仅适用于 0 K。

-   在所计入的振动激发态方面，目前最高支持二阶拉曼跃迁，包括基频、第一泛频和组合带（总振动量子数最高为 2）。可通过 RORDER 降低阶数。

-   对于较弱的跃迁，也可计入 HT 效应，但计算开销会显著增大。由于实现上的限制，数据只保存在内存中；如果模式数超过 300 且要考虑 HT 效应，就需要很大的可用内存，约为 $8 \times NMODES^4$。计算关联函数也会非常耗时。我们正在研究如何加速这种计算。

-   如参考文献 {cite}`de_souza_RRaman_2019` 所述，同时计入 Duschinsky 旋转和 HT 效应时，可通过为导数和 J 矩阵元设置截断阈值来显著加快计算。RRTCUTDER 是相对于跃迁偶极矩的比值阈值；导数的相对值低于该阈值时即予忽略。RRTCUTJ 则是 J 矩阵元的截断阈值。文献指出，RRTCUTDER = 0.001 和 RRTCUTJ = 0.01 通常是合适的取值。我们建议采用这些值，同时也应考虑具体体系的需要。

(sec:spectroscopyproperties.esd.keywordlist)=
## ESD 模块完整关键词表

``` orca
%ESD                             #The booleans are the defaults
  ESDFLAG    ABS   (default)     #Which calculation to make?
             ECD
             FLUOR (default)
             CPF/CPFLUOR
             PHOSP
             CPP/CPPHOSP
             MCD                 #Only available with TDDFT
             RR 
             ISC
             IC

  GSHESSIAN  "BASENAME.hess"     #The ground state Hessian
  ESHESSIAN  "BASENAME_S1.hess"  #The excited state Hessian
  TSHESSIAN  "BASENAME_T.hess"   #The triplet state Hessian

  HESSFLAG   AHAS                #How to obtained the ES PES?
             VH
             VG (default)
             VGFC                # VG + APPROXADEN TRUE
             HHBS
             HHAS
             UFBS
             UFAS

  STATES     1,2,3,4          #IROOTS to compute

  MODELIST   4,5,6           # only include the 4th, 5th and 6th vibrational modes
                             # in the ESD calculation
  SINGLEMODE 1,5,10          # run three ESD calculations, each considering only
                             # one of the 1st, 5th and 10th vibrational modes

  DOHT       FALSE            #Do HT effect?
  FASTDER    TRUE             #Use the fast derivatives algorithm?
  DELQ       0.01 (default)   #Dimensionless displacemente for derivatives
  STDA       FALSE            #Use sTDA during derivatives?

  APPROXADEN FALSE            #Compute the DELE by extrapolating info from
                              #the Hessians, avoiding second single-point 
                              #at the ES geometry                

  USEJ       FALSE            #Consider Duschinsky rotations?
  USEB       TRUE             #Rotate the initial state?
  SAMEFREQ   TRUE             #Use DO method and J=1.

  DELE       12000             #Custom energy difference
  TDIP       x,y,z             #Custom transition electric dipole
             x.re,x.im,y.re,y.im,z.re,z.im
  TMDIP      x,y,z             #Custom transition magnetic dipole
             x.re,x.im,y.re,y.im,z.re,z.im
  SOCME      x.re,x.im         #Custom spin-orbit coupling matrix elements, in a.u.
  LASERE     34000             #The laser energy for RR

  B          3000.0             #Magnetic field in Gauss for MCD
  LEBEDEVINTEGRATIONPOINTS 14   #Lebedev Grid for MCD molecular
                                #orientational average

  GEOMSTEP   AUGHESS (default)   #Geometry step?
             QN
  STEPSCALING  1.0               #A number for scaling the steps
  STEPCONSTR   0,2,5             #A list of atoms that will not be moved
  COORDSYS   CART                #Coordinate system for the normal modes?
             INT (default)
             WINT
             FCWL
             FCWS

  TCUTFREQ   100                 #Cutoff for frequencies
  IFREQFLAG  POSITIVE (default)  #What to do with negative frequencies?
             LEAVE
             REMOVE

  UF_DELE    1E-4                #Energy difference for updated freq.
  UFFREQERR  0.2                 #Tolerated percentual error

  TEMP       298.15 (default)  #Temperature to consider
  UNIT       WN                #wavenumbers  (Output units - input still in cm-1!)
             NM                #nanometers
             EV                #electron volts
  CENTRALDIFF  TRUE            #Central differences?
  CONVDER    FALSE             #Convert derivatives between state
  SCALING    1.0 (default)     #Scaling for frequencies
  TDIPSCALING  1.0 (default)   #Scaling for the transition dipole

  LINES      DELTA               #The lineshape function
             LORENTZ (default)
             GAUSS
             VOIGT (default for RR)
  LINEW      50 (default)
  INLINEW    250 (default)
  RRSLINEW   10 (default)
  
  RORDER     2 (default)         #The Raman Order for RR
  RRINTENS   false               #Calculate the intensities instead
  RRTCUTDER  0 (default)         #A cutoff for derivatives
  RRTCUTJ    0 (default)         #A cutoff for J matrix elements

  WRITEHESS  FALSE               #Make ES PES and leave

  MAXTIME    12000               #Max time (atomic units!) for the FT
  NPOINTS    131072              #Total number of points

  SPECRANGE  10000,50000         #Spectral range
  SPECRES    1.0                 #Spectral resolution
    
  PRINTVIB   FALSE               #Save a .xyz file per each vibational mode.
                                 #(Requires DOHT true)
  PRINTLEVEL 0                   #If set to 1 (or 2, 3, ...), prints additional
                                 #details of the calculation
END
```
