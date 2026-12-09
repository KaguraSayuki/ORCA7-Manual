```{index} 密度泛函理论, 密度泛函理论; DFT
```
(sec:modelchemistries.dft)=
# 密度泛函理论（DFT）

Kohn–Sham 密度泛函理论（DFT）兼顾计算成本和精度，已成为量子化学的主力方法。过去几十年间，人们发展了众多构造方式和设计理念各异的密度泛函。Perdew {cite}`perdew2001jacobsladder` 提出的“雅各布天梯”图景（{numref}`fig:modelchemistries.dft.jacobsladder`）根据泛函所用的基本物理量，将密度泛函划分为不同阶梯。阶梯越高，泛函的计算成本越高，从设计上预期可达到的精度也越高。不过，不同密度泛函的实际精度差异很大，通常建议仔细查阅基准测试研究。

(fig:modelchemistries.dft.jacobsladder)=
```{figure} ../../images/jacobsladder.*
:width: 400px
:align: center

密度泛函的雅各布天梯示意图。
```

ORCA 在每一级阶梯上都提供多种密度泛函，有些由 ORCA 原生实现，有些通过 {ref}`sec:modelchemistries.dft.libxc` 提供。这些泛函可与多种[基组](../essentialelements/basisset.md)和[相对论方法](../essentialelements/relativistic.md)结合使用。ORCA 还提供一系列[恒等分辨（RI）](../essentialelements/RI.md)方法，可加速 DFT 计算。

适用于 DFT 的色散校正及各泛函可用的相应参数，见[色散校正](../modelchemistries/dispersioncorrections.md)一节。

另请注意，某些泛函（如 SCAN 系列和 Minnesota 系列）可能需要采用更精细的[数值积分网格设置](../essentialelements/numericalintegration.md)。


(sec:modelchemistries.dft.basicusage)=
## 基本用法

在简式输入行中指定相应关键词即可调用已实现的任一 DFT 方法，例如 `!PBE`：

```orca
! PBE
```
:::{warning}
若仅指定泛函，程序将采用多项默认设置，包括较小的 def2-SVP 基组、适当的 [RI](../essentialelements/RI.md) 处理方式以及默认的[数值积分网格](../essentialelements/numericalintegration.md)。要提高精度，尤其应调整[基组](../essentialelements/basisset.md)！
:::

许多泛函也可通过 `%method` 块调用，但由于技术原因，双杂化泛函无法通过这种方式调用：

```orca
%method
   Method DFT        # equivalent to method DFGTO
   Functional PBE
end
```

ORCA 还允许通过 `%method` 块构造和修改泛函。各阶梯泛函的小节中介绍了这些高级选项。许多其他泛函可通过 {ref}`sec:modelchemistries.dft.libxc` 调用。

:::{warning}
只有在简式输入中选择 DFT 泛函时，程序才会默认启用 [RI](sec:essentialelements.ri)/[RIJCOSX](sec:essentialelements.ri.rijcosx)。若改用 `%method` 块，应通过 `!RI` 或 `!RIJCOSX` 显式指定相应的近似。
:::

```{index} 密度泛函理论; 局域泛函
```
(sec:modelchemistries.dft.local)=
## 局域泛函 

局域交换–相关泛函是最基本的一类泛函，其构造形式见式 {eq}`eqn:modelchemistries.dft.gga.exlocal`：

$$E_{\text{XC} } = E_{\text{LSD} }^{\text{X} } + E_{\text{LSD} }^{\text{C} }
$$ (eqn:modelchemistries.dft.gga.exlocal)

这类泛函通常将原始的 Slater 交换泛函与不同的局域相关泛函组合，例如 VWN-V {cite}`vosko1980can` 或 PW-LDA {cite}`perdew1992physb`。 ORCA 提供的全部局域泛函见 {numref}`tab:modelchemistries.dft.local`。

(tab:modelchemistries.dft.local)=
:::{table} 可用的局域泛函。
:class: footnotesize
| 泛函                           | 关键词     | 说明                                                 |
|:-------------------------------------|:-------------|:------------------------------------------------------------|
| HFS                                  | `HFS`        | 仅含交换项的 Hartree–Fock–Slater 泛函              |
| LDA 或 LSD                           | `LDA`, `LSD` | 局域密度近似（默认采用 VWN5）              |
| VWN-V {cite}`vosko1980can`           | `VWN`,`VWN5` | Vosko–Wilk–Nusair 局域密度近似，参数组“V”   |
| VWN-III {cite}`vosko1980can`         | `VWN3`       | Vosko–Wilk–Nusair 局域密度近似，参数组“III” |
| PW-LDA {cite}`perdew1992physb`       | `PWLDA`      | LDA 的 Perdew–Wang 参数化形式                         |
:::

```{index} 密度泛函理论; GGA, meta-GGA
```
(sec:modelchemistries.dft.gga)=
## 梯度校正泛函：（meta-）GGA

下一阶梯包括广义梯度近似（GGA）和 meta 广义梯度近似（meta-GGA）两类梯度校正泛函。 这类泛函的交换–相关能可用式 {eq}`eqn:modelchemistries.dft.gga.excgga` 简要表示。由于计算开销相对较小，（meta-）GGA 特别适合[几何优化](../structurereactivity/optimizations.md)和筛选计算。

$$E_{\text{XC} } = E_{\text{LSD} }^{\text{X} } + E_{\text{GGA} }^{\text{X} } + E_{\text{LSD} }^{\text{C} } + E_{\text{GGA} }^{\text{C} }
$$ (eqn:modelchemistries.dft.gga.excgga)

(tab:modelchemistries.dft.gga)=
:::{table} 可用的（meta-）GGA 泛函。
:class: footnotesize
| 泛函      | 关键词 | 说明 |
|:----------------|:--------|:------------|
| **GGA 泛函** | | |
| BP86 {cite}`becke1988phys, perdew1986phys` | `BP86`       | Becke 1988 交换与 Perdew 1986 相关  |
| BLYP {cite}`BLYP` | `BLYP`       | Becke 1988 交换与 Lee–Yang–Parr 相关  |
| OLYP {cite}`handy2001molphys` | `OLYP`       | Handy 的“最优”交换与 Lee–Yang–Parr 相关  |
| GLYP {cite}`gill1996mol` | `GLYP`       | Gill 1996 交换与 Lee–Yang–Parr 相关  |
| XLYP {cite}`goddard2004pnas` | `XLYP`       | Xu 和 Goddard 的交换与 Lee–Yang–Parr 相关  |
| PW91 {cite}`perdew1991pw91` | `PW91`       | Perdew–Wang 1991 GGA 泛函  |
| mPWPW {cite}`barone1997jcp` | `MPWPW`      | 修正的 PW 交换与 PW 相关  |
| mPWLYP {cite}`barone1997jcp` | `MPWLYP`     | 修正的 PW 交换与 LYP 相关  |
| PBE {cite}`perdew1996phys` | `PBE`        | Perdew–Burke–Ernzerhof GGA 泛函  |
| RPBE {cite}`hammer1999phys` | `RPBE`      | “修正型”PBE  |
| revPBE {cite}`zhang1998phys` | `REVPBE`     | “修订型”PBE  |
| RPW86PBE {cite}`rPW86PBE` | `RPW86PBE`   | PBE 相关与重新拟合的 Perdew 1986 交换  |
| PWP {cite}`perdew1991pw91` | `PWP` | Perdew–Wang 1991 交换与 Perdew 1986 相关  |
| **复合方法** | | |
| B97-3c {cite}`grimme2018b973c` | `B97-3C` | Grimme 等人提出的复合 DFT 方法 |
| **meta-GGA 泛函** | | |
| B97M-V {cite}`headgordon2015B97MV`    | `B97M-V` | Head-Gordon 的 B97M-V 密度泛函，含 VV10 非局域相关项  |
| B97M-D3(BJ) {cite}`goerigk2018` | `B97M-D3BJ` | Najibi 和 Goerigk 提出的 B97M-V 修正版，采用 D3BJ 校正  |
| B97M-D4 {cite}`najibi2020`   | `B97M-D4` | Najibi 和 Goerigk 提出的 B97M-V 修正版，采用 DFT-D4 校正  |
| SCAN {cite}`perdew2015scan`  | `SCANFUNC` | Perdew 的 SCAN 泛函  |
| rSCAN {cite}`bartok2019rscan` | `RSCAN` | 正则化的 SCAN 泛函
| r²SCAN {cite}`furness2020r2scan`      | `R2SCAN` | Furness、Sun 等人提出的 SCAN 泛函，经正则化并恢复了约束条件  |
| M06-L {cite}`m06l`      | `M06L` | Minnesota 系列的 M06-L meta-GGA 泛函  |
| TPSS {cite}`TPSS2003`       | `TPSS` | TPSS meta-GGA 泛函  |
| revTPSS {cite}`revtpss, revtpsserratum`       | `REVTPSS` | 修订的 TPSS meta-GGA 泛函  |
| **复合方法** | | |
| r²SCAN-3c {cite}`grimme2020r2scan3c` | `R2SCAN-3C` | Grimme 等人提出的复合 DFT 方法 |
:::

```{index} 密度泛函理论; 自定义泛函
```
(sec:modelchemistries.dft.gga.customizexc)=
### 自定义基本泛函

也可在 `%method` 块中使用 `Exchange`、`Correlation` 和 `LDAOpt` 关键词，组合各分量以构建基本的交换-相关泛函。这三个关键词分别控制泛函的交换部分、相关部分以及相关泛函的局域部分。例如，BP86（`!BP86`）由 Becke 1988 交换泛函（通过 `X_BECKE` 指定）和 Perdew 1986 相关泛函（通过 `C_P86` 指定）组成。在 ORCA 中，BP86 的相关泛函局域部分采用 Perdew 和 Wang 重新参数化的 LDA{cite}`perdew1992physb`（`PWLDA`），通过 `C_PWLDA` 指定：

```orca
%method
   Method DFT
   Exchange     X_BECKE
   Correlation  C_P86
   LDAOpt       C_PWLDA
end
```

所有可用分量见 {numref}`tab:modelchemistries.dft.gga.customizexc.keywords.block`。

正确选择相关泛函的局域部分对结果的可复现性至关重要。ORCA 中几乎所有泛函都采用 `PWLDA` {cite}`perdew1992physb` 作为底层 LDA 泛函，因为它对均匀电子气的拟合略优于 VWN。VWN（Vosko、Wilk 和 Nusair {cite}`vosko1980can`）有多种参数化形式。三位作者在其经典论文中给出了两组参数：正文中的一组根据 RPA 结果参数化，称为 VWN-III；相关能表（表 5）中的另一组根据 Ceperley/Alder 的 Monte Carlo 结果参数化，称为 VWN-V。PW-LDA 与 VWN-V 的结果非常接近，而 VWN-III 给出的值与二者相差较大。 多年来，不同量子化学程序对同名泛函采用不同参数化，造成了一些混淆，也使计算结果产生偏差。一个典型例子是 ORCA 和 Gaussian 对 B3LYP [杂化泛函](sec:modelchemistries.dft.globalhybrids)的不同实现。ORCA 与 TURBOMOLE 程序 {cite}`ahlrichs2000turbo,ahlrichs2000ency,ahlrichs1989chem` 一样采用 VWN-V，而 Gaussian 程序 {cite}`frisch1998gauss` 采用 VWN-III。使用 `LDAOpt` 关键词可分别构造这两种形式：

```orca
# consistent with TURBOMOLE
%method
   Method DFT
   Functional B3LYP
   LDAOpt C_VWN5
end
```

```orca
# consistent with Gaussian
%method
   Method DFT
   Functional B3LYP
   LDAOpt C_VWN3
end
```

为方便使用，两种泛函均可通过简式输入关键词直接调用：`!B3LYP` 对应 ORCA/TURBOMOLE 版本，`!B3LYP/G` 对应 Gaussian 版本。

:::{note}
采用 LYP 相关泛函 {cite}`lee1988phys` 时情况特殊，因为 LYP 给出的是完整的相关能，*并非*对相关能的校正。因此，B3LYP 按下式引入 LYP：

$$E_{\text{B3LYP} }^{\text{C} } =E_{\text{LSD} }^{\text{C} } +c\left({ E_{\text{LYP} }^{\text{C} } -E_{\text{LSD} }^{\text{C} } } \right)$$ (eqn:modelchemistries.dft.gga.customizexc.ecb3lyp)
:::

有些泛函还含有经验参数，调整这些参数可以改善与实验结果的吻合程度。除下文将介绍的[杂化泛函](sec:modelchemistries.dft.hybriddft)参数外，目前还有以下几个参数可调。

第一个参数是 $\alpha$，来自 Slater 的 X$_{\alpha }$ 方法。其理论值为 2/3，HFS 和 LSD 泛函均采用此值。但这一近似会将交换贡献低估约 10%（偏差相当显著！），因此对于分子，建议取值约为 0.70–0.75。 

第二个参数是 Becke 梯度校正交换泛函中的 $\beta$。Becke 通过拟合稀有气体原子的交换能得到 0.0042。有迹象表明，采用较小基组时，略小的数值（如 0.0039）可改善分子的计算结果。 

下一个参数是 PBE 交换泛函中的 $\kappa$。为满足 Lieb-Oxford 界，Perdew 等人将其设为 0.804。其后有研究者提出，较大的值（约 1.2）可改善能量计算结果，revPBE 泛函便采用了这一思路。但应注意，revPBE 在能量方面略有改善的同时，所得几何结构也略差。 

最后两个参数也与 PBE 有关。PBE 相关泛函中的 $\beta_C$（注意与 Becke 交换泛函的交换参数 $\beta$ 区分）原本取 $\beta_C=0.066725$。一些修订版本采用不同的 $\beta_C$ 值，例如 PBEsol 泛函和 [PBEh-3c 复合方法](sec:modelchemistries.3cmethods.pbeh3c)。另外，PBE 交换泛函中的 $\mu$ 也可调整。在原始形式中，它与 $\beta_C$ 满足关系 $\mu = \beta_C \frac{\pi^{2} }{3}$，后来的变体也对它作了修改。

(tab:modelchemistries.dft.gga.customizexc.keywords.block)=
:::{table} 在 `%method` 块中修改基本交换–相关泛函的输入关键词。
:class: footnotesize
| 关键词                         | 选项           | 说明                                                         |
|:--------------------------------|:------------------|:--------------------------------------------------------------------|
| `Exchange`                      | `X_NOX`           | 无交换项                                                         |
|                                 | `X_SLATER`        | Slater 局域交换                                             |
|                                 | `X_BECKE`         | Becke 1988 交换                                                |
|                                 | `X_wB88`          | 用于范围分离泛函的短程 Becke 1988 交换      |
|                                 | `X_G96`           | Gill 1996 梯度交换                                          |
|                                 | `X_PW91`          | Perdew–Wang（PW）1991 梯度交换                              |
|                                 | `X_mPW`           | 经 Adamo 和 Barone 修正的 PW 交换                            |
|                                 | `X_PBE`           | Perdew–Burke–Ernzerhof（PBE）交换                               |
|                                 | `X_RPBE`          | 修订的 PBE 交换                                                |
|                                 | `X_OPTX`          | Hoe、Cohen 和 Handy 的优化交换                                |
|                                 | `X_X`             | Xu 和 Goddard 的交换                                                 |
|                                 | `X_TPSS`          | TPSS meta-GGA 交换                                              |
|                                 | `X_B97D`          | Grimme 为 B97-D GGA 泛函修正的交换项                        |
|                                 | `X_B97BECKE`      | Becke 为 B97 杂化泛函提出的原始交换项                        |
|                                 | `X_SCAN`          | Perdew 为 SCAN meta-GGA 泛函提出的受约束交换项                 |
|                                 | `X_RSCAN`         | Perdew 为 rSCAN meta-GGA 泛函提出的受约束交换项                |
|                                 | `X_R2SCAN`        | Perdew 为 r²SCAN meta-GGA 泛函提出的受约束交换项               |
| `Correlation`                   | `C_NOC`           | 无相关项                                                      |
|                                 | `C_VWN5`          | 局域 Vosko–Wilk–Nusair 相关（参数组“V”）             |
|                                 | `C_VWN3`          | 局域 Vosko–Wilk–Nusair 相关（参数组“III”）           |
|                                 | `C_PWLDA`         | 局域 PW 相关                                                |
|                                 | `C_P86`           | Perdew 1986 相关                                              |
|                                 | `C_PW91`          | PW 1991 相关                                                  |
|                                 | `C_PBE`           | PBE 相关                                                     |
|                                 | `C_LYP`           | LYP 相关                                                     |
|                                 | `C_TPSS`          | TPSS meta-GGA 相关                                           |
|                                 | `C_B97D`          | Grimme 为 B97-D GGA 泛函修正的相关项                     |
|                                 | `C_B97BECKE`      | Becke 为 B97 杂化泛函提出的原始相关项                     |
|                                 | `C_SCAN`          | Perdew 为 SCAN meta-GGA 泛函提出的受约束相关项              |
|                                 | `C_RSCAN`         | Perdew 为 rSCAN meta-GGA 泛函提出的受约束相关项             |
|                                 | `C_R2SCAN`        | Perdew 为 r²SCAN meta-GGA 泛函提出的受约束相关项            |
| `LDAOpt`                        | `C_NOC`           | 将任一相关泛函的局域部分设为零 |
|                                 | `C_PWLDA`         | 将任一相关泛函的局域部分设为 PWLDA          |
|                                 | `C_VWN5`          | 将任一相关泛函的局域部分设为 VWN5           |
|                                 | `C_VWN3`          | 将任一相关泛函的局域部分设为 VWN3           |
| **专用参数**         |                   |                                                                     |
| `XAlpha`                        | `<real>`          | 修改 Slater 的 $\alpha$ 参数（默认值为 2/3）                  |
| `XBeta`                         | `<real>`          | 修改 Becke 的 $\beta$ 参数（默认值为 0.0042）                 |
| `XKappa`                        | `<real>`          | 修改 PBE 交换项的 $\kappa$ 参数（默认值为 0.804）       |
| `XMuePBE`                       | `<real>`          | 修改 PBE 交换项的 $\kappa$ 参数（默认值为 0.21952）     |
| `CBetaPBE`                      | `<real>`          | 修改 PBE 相关项的 β 参数（默认值为 0.066725）     |
:::

```{index} 密度泛函理论; 杂化泛函
```
(sec:modelchemistries.dft.hybriddft)=
## 杂化 DFT

Becke 于 1993 年提出，用 Hartree-Fock 理论的精确交换（HFX）替换一部分 DFT 交换。{cite}`becke1993chem1,becke1993chem2` 这种方案通常称为杂化 DFT。式 {eq}`eqn:modelchemistries.dft.hybriddft.exchybrid` 给出了单参数杂化泛函的最简单形式：

$$E_{\text{hyb}}^{\text{XC}} =aE_{\text{HF}}^{\text{X}} + (1-a){ E_{\text{GGA}}^{\text{X}}} + E_{\text{GGA}}^{\text{C}}$$ (eqn:modelchemistries.dft.hybriddft.exchybrid)
:::

绝热连接模型（ACM）给出了更一般的表述。在该模型中，按式 {eq}`eqn:modelchemistries.dft.hybriddft.acm` 用三个参数构造杂化泛函：

$$E_{\text{XC} } = a E_{\text{HF} }^{\text{X} } +\left( 1 - a \right)E_{\text{LSD} }^{\text{X} } +bE_{\text{GGA} }^{\text{X} } +E_{\text{LSD} }^{\text{C} } +cE_{\text{GGA} }^{\text{C} }
$$ (eqn:modelchemistries.dft.hybriddft.acm)

其中，$E_{\text{XC} }$ 为总交换–相关能，$E_{\text{HF} }^{\text{X} }$ 为 Hartree–Fock 交换能，$E_{\text{LSD} }^{\text{X} }$ 为局域（Slater）交换能，$E_{\text{GGA} }^{\text{X} }$ 为交换能的梯度校正，$E_{\text{LSD} }^{\text{C} }$ 为基于局域自旋密度的相关能部分，$E_{\text{GGA} }^{\text{C} }$ 为相关能的梯度校正。 

多年来，人们提出了多种构造杂化泛函的策略。有些策略从物理原理出发，尽量减少参数，例如整体表现均衡的 PBE0 泛函{cite}`adamo1999chem`；另一些则更依赖经验，例如著名的三参数杂化泛函 B3LYP{cite}`b3lyp`。
HF 交换的混入方式也有多种。采用固定比例 HF 交换（HFX）的基本杂化泛函通常称为[全局杂化泛函](sec:modelchemistries.dft.globalhybrids)。HFX 比例可变的泛函包括[程分离杂化泛函](sec:modelchemistries.dft.hybriddft.rangeseparatedhybrids)和局域杂化泛函。ORCA 提供多种[全局杂化泛函](sec:modelchemistries.dft.globalhybrids)和[程分离杂化泛函](sec:modelchemistries.dft.hybriddft.rangeseparatedhybrids)。未来版本可能会实现局域杂化泛函。

ORCA 还提供了创建和自定义[全局杂化泛函](sec:modelchemistries.dft.globalhybrids.customization)与[程分离杂化泛函](sec:modelchemistries.dft.rangeseparatedhybrids.customization)的工具。

:::{note}
杂化泛函在理论上的计算成本显著高于 GGA 和 meta-GGA 泛函，因此 ORCA 默认采用 [RIJCOSX](../essentialelements/RI.md) 算法加速杂化 DFT 计算。
:::

```{index} 密度泛函理论; 全局杂化泛函
```
(sec:modelchemistries.dft.globalhybrids)=
### 全局杂化泛函

全局杂化泛函混入固定比例的 Hartree–Fock 精确交换（HFX）。ORCA 提供多种代表性泛函，其组成和 HFX 比例各异。文献对 HFX 的最佳比例仍有争议，许多经验泛函通过拟合这一比例来重现实验性质。不过，有理论研究认为 HF 交换的最佳混合比例为 25% {cite}`ernzerhof1998density`，而对于过渡金属配合物，已知过高的 HFX 比例会对计算结果产生不利影响。

ORCA 原生实现的全局杂化泛函见 {numref}`tab:modelchemistries.dft.hybriddft.globlhybrids`。

(tab:modelchemistries.dft.hybriddft.globlhybrids)=
:::{table} 可用的全局杂化泛函。
:class: footnotesize
| 泛函                                    | 关键词       | %HFX  | 说明                                                                                                  |
|:----------------------------------------------|:--------------|:-----:|:-------------------------------------------------------------------------------------------------------------|
| **杂化 GGA 泛函**                               |               |       |                                                                                                              |
| B1LYP {cite}`adamo1997b1lyp`                  | `B1LYP`       | 25    | 采用 Becke 1988 交换和 Lee–Yang–Parr 相关的单参数杂化泛函（含 25% HF 交换）  |
| B3LYP {cite}`b3lyp`                           | `B3LYP`       | 20    | 常用的 B3LYP 泛函（含 20% HF 交换），采用 TurboMole 程序系统中的定义（`LDAOPT C_VWN5`）  |
| B3LYP/G {cite}`b3lyp`                         | `B3LYP/G`     | 20    | 常用的 B3LYP 泛函（含 20% HF 交换），采用 Gaussian 程序系统中的定义（`LDAOPT C_VWN3`）   |
| O3LYP {cite}`cohen2001o3lyp`                  | `O3LYP`       | 11.61 | Handy 杂化泛函                                                                                  |
| X3LYP {cite}`goddard2004pnas`                 | `X3LYP`       | 21.8  | Xu 和 Goddard 的杂化泛函                                                                         |
| B1P86 {cite}`perdew1986phys`                  | `B1P86`       | 25    | BP86 的单参数杂化形式                                                                     |
| B3P86 {cite}`becke1993chem1`                  | `B3P86`       | 20    | BP86 的三参数杂化形式                                                                   |
| B3PW91 {cite}`becke1993chem1`                 | `B3PW91`      | 20    | PW91 的三参数杂化形式                                                                   |
| PW1PW {cite}`adamo1999chem`                   | `PW1PW`       | 25    | PW91 的单参数杂化形式                                                                         |
| mPW1PW {cite}`barone1997jcp`                  | `MPW1PW`      | 25    | mPWPW 的单参数杂化形式                                                                        |
| mPW1LYP {cite}`barone1997jcp`                 | `MPW1LYP`     | 25    | mPWLYP 的单参数杂化形式                                                                       |
| PBE0 {cite}`adamo1999chem`                    | `PBE0`        | 25    | PBE 的单参数杂化形式                                                                          |
| revPBE0 {cite}`grimme2011gmtkn30`             | `REVPBE0`     | 25    | “修订型”PBE0                                                                                               |
| revPBE38 {cite}`grimme2011gmtkn30`            | `REVPBE38`    | 37.5  | 含 37.5% HF 交换的“修订型”PBE0                                                                        |
| BHandHLYP {cite}`becke1993chem1`              | `BHANDHLYP`   | 50    | Becke 提出的半对半杂化泛函                                                                     |
| **杂化 meta-GGA 泛函**                          |               |       |                                                                                                              |
| M06 {cite}`m06`                               | `M06`         | 27    | |
| M06-2X {cite}`m06`                            | `M062X`       | 54    | |
| PW6B95 {cite}`zhao2005phys`                   | `PW6B95`      | 28    | |
| TPSSh {cite}`TPSS2003`                        | `TPSSH`       | 10    | TPSS 的杂化形式（含 10% HF 交换）                                                                 |
| TPSS0 {cite}`grimme2005tpss0`                | `TPSS0`       | 25    | 含 25% HF 交换的 TPSSh 变体，可改善能量计算结果                                              |
| r²SCANh {cite}`bursch_r2scanhybrids_2022`     | `R2SCANH`     | 10    | 含 10% HF 交换的 r²SCAN 全局杂化变体                                                         |
| r²SCAN0 {cite}`bursch_r2scanhybrids_2022`     | `R2SCAN0`     | 25    | 含 25% HF 交换的 r²SCAN 全局杂化变体                                                         |
| r²SCAN50 {cite}`bursch_r2scanhybrids_2022`    | `R2SCAN50`    | 50    | 含 50% HF 交换的 r²SCAN 全局杂化变体                                                         |
| **复合方法**                                 |               |       |                                                                                                              |
| PBEh-3c {cite}`grimme_pbeh3c`                 | `PBEH-3C`     | 42    | Grimme 等人提出的复合 DFT 方法                                                                      |
| B3LYP-3c {cite}`grimme2020b3lyp3c`            | `B3LYP-3C`    | 20    | Grimme 等人提出的复合 DFT 方法                                                                      |
:::

(sec:modelchemistries.dft.globalhybrids.customization)=
#### 自定义全局杂化泛函

全局杂化泛函的参数可通过 `%method` 块自定义。基本交换与相关分量的设置见[自定义基本泛函](sec:modelchemistries.dft.gga.customizexc)。杂化泛函的关键参数来自 ACM 模型（参见式 {eq}`eqn:modelchemistries.dft.hybriddft.acm`）。下面使用 ACM 语法构造 PBE0 泛函（含 25% HFX）：

```orca
! RIJCOSX
# PBE0
%method
   Method DFT
   Functional PBE
   ACM_A        0.25      # fraction of Hartree-Fock exchange
   ACM_B        0.75      # fraction of the GGA exchange
   ACM_C        1.00      # fraction of the GGA correlation
   ScalLDAC     1.00      # fraction of LDA correlation, must be
                          # equal to ACM_C 
end
```
为简化输入，也可将各 ACM 参数写成一个字符串。

```orca
! RIJCOSX
# PBE0
%method
   Method DFT
   Functional PBE
   ACM       0.25, 1.00, 1.00   # as ACM   ACM-A, ACM-B, ACM-C
   ScalLDAC  1.00               # fraction of LDA correlation,
                                # must be equal to ACM_C 
end
```

ACM 形式未必直观，ORCA 也提供了另一套等价的语法来控制各项参数。

```orca
! RIJCOSX
# PBE0
%method
   Method DFT
   Functional PBE
   ScalHFX        0.25      # fraction of Hartree-Fock exchange
   ScalDFX        0.75      # fraction of GGA exchange
   ScalGGAC       1.00      # fraction of GGA correlation
   ScalLDAC       1.00      # fraction of LDA correlation,
                            # must be equal to ScalGGAC 
end
```

:::{warning}
请注意，`Functional` 会为下文介绍的变量 `Exchange`、`Correlation`、`LDAOpt` 和 `ACM` 选择特定的预设值。作为简式输入关键词时，它在某些情况下还会启用色散校正。可以显式指定这些变量，以此代替或补充 `Functional`。但务必在给 `Functional` 赋值*之后*再指定这些变量，否则它们会被重置为 `Functional` 所选的值。
:::

:::{tabularcolumns} \Y{0.2}\Y{0.3}\Y{0.5}
:::

(tab:modelchemistries.dft.globalhybrids.customization.keywords.block)=
:::{flat-table} 在 `%method` 块中修改全局杂化泛函的输入关键词。
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `ACM`
  - `<real, real, real>`
  - 定义 ACM-A、ACM-B 和 ACM-C 参数  
* - `ACM_A`
  - `<real>`
  - 定义 ACM-A 参数（Hartree-Fock 交换所占比例）     
* - `ACM_B`
  - `<real>`
  - 定义 ACM-B 参数（GGA 交换所占比例） 
* - `ACM_C`
  - `<real>`
  - 定义 ACM-C 参数（GGA 相关所占比例）
* - `ScalHFX`
  - `<real>`
  - 控制 Hartree-Fock 交换的比例，等价于 `ACM_A`
* - `ScalDFX`
  - `<real>`
  - 控制 GGA 交换的比例，等价于 `ACM_B` 
* - `ScalGGAC`
  - `<real>`
  - 控制 GGA 相关的比例，等价于 `ACM_C`
:::

```{index} 密度泛函理论; 距离分离杂化泛函
```
(sec:modelchemistries.dft.hybriddft.rangeseparatedhybrids)=
### 距离分离杂化泛函

与[全局杂化泛函](sec:modelchemistries.dft.globalhybrids)不同，距离分离杂化泛函（RSH）将用于计算交换的双电子算符拆分为短程（SR）与长程（LR）两部分，通常以 DFT 交换描述短程部分，以 Hartree-Fock 交换描述长程部分。ORCA 中的所有距离分离杂化泛函都采用 Hirao 等人提出的误差函数分解来区分这两个区域（参见式 {eq}`eqn:modelchemistries.dft.hybriddft.rangeseparatedhybrids.erf`）。{cite}`hirao2001rangeseparation` 由此可以构造这样的密度泛函：短程部分以经过调整的 [LDA](sec:modelchemistries.dft.local)、[GGA 或 meta-GGA](sec:modelchemistries.dft.gga) 交换泛函为主，长程部分以 Hartree-Fock 交换为主。

$$r_{12}^{-1} = \underbrace{\text{erfc}(\mu \cdot r_{12}) \cdot r_{12}^{-1} }_{\text{SR} } + \underbrace{\text{erf}(\mu \cdot r_{12}) \cdot r_{12}^{-1} }_{\text{LR} }$$ (eqn:modelchemistries.dft.hybriddft.rangeseparatedhybrids.erf)

其中，$\text{erf}(x) = \frac{2}{\sqrt{\pi} } \int_{0}^{x} \exp(-t^{2}) dt$，$\text{erfc}(x) = 1 - \text{erf}(x)$。注意，这种分解仅作用于交换项。哈密顿算符的单电子部分、电子间库仑相互作用以及 DFT 相关项所用的近似均不受影响。随后，Handy 等人 {cite}`handy2004CAMB3LYPLC` 将这一形式推广为：

$$r_{12}^{-1} = \underbrace{\frac{1 - [ \alpha + \beta \cdot \text{erf}(\mu \cdot r_{12})]}{ r_{12} }}_{\text{SR} } + \underbrace{\frac{\alpha + \beta \cdot \text{erf}(\mu \cdot r_{12}) }{r_{12} }}_{\text{LR} }$$ (eqn:modelchemistries.dft.hybriddft.rangeseparatedhybrids.erfgeneralized)

ORCA 采用的这种分解形式如 {numref}`fig:modelchemistries.dft.hybriddft.rangeseparatedhybrids.ansatz` 所示（据 Handy 等人的工作）。

(fig:modelchemistries.dft.hybriddft.rangeseparatedhybrids.ansatz)=
```{figure} ../../images/743.*

距离分离形式示意图。灰色区域表示 Hartree-Fock 交换。$\alpha$ 和 $\beta$ 沿用 Handy 的记号 {cite}`handy2004CAMB3LYPLC`。

```

:::{important}
目前，RSH 泛函可用于积分直接法单点计算、涉及对核坐标的一阶导数的计算（即几何优化）、频率计算、TDDFT 计算、TDDFT 核梯度计算以及 EPR/NMR 计算。与[全局杂化泛函](sec:modelchemistries.dft.globalhybrids)一样，默认采用 [RIJCOSX](../essentialelements/RI.md) 以大幅加快计算。唯一可替代的方法是 RIJONX。
:::


可用的距离分离杂化泛函见 {numref}`tab:modelchemistries.dft.rangeseparatedhybrids`。


(tab:modelchemistries.dft.rangeseparatedhybrids)=
:::{table} 可用的距离分离杂化泛函。$\mu$ 为距离分离参数。
:class: footnotesize
| 泛函                                        | 关键词        | %HFX             | $\mu$ / $\text{bohr}^{-1}$ | 固定 DFX 比例（%） |
|:--------------------------------------------------|:---------------|:----------------:|:--------------------------:|:-----------:|
| **杂化 GGA 泛函**                                   |                |                  |                            |             |
| $\omega$B97 {cite}`headgordon2008wB97wB97X`       | `WB97`         | 0 -- 100         | 0.40                       | ---         |
| $\omega$B97X {cite}`headgordon2008wB97wB97X`      | `WB97X`        | 15.7706 -- 100   | 0.30                       | ---         |
| $\omega$B97X-V {cite}`headgordon2014wB97XV`       | `WB97X-V`      | 16.7 -- 100      | 0.30                       | ---         |
| $\omega$B97X-D3 {cite}`chai2013wB97XD3`           | `WB97X-D3`     | 19.5728 -- 100   | 0.25                       | ---         |
| $\omega$B97X-D3(BJ) {cite}`goerigk2018`           | `WB97X-D3BJ`   | 16.7 -- 100      | 0.30                       | ---         |
| $\omega$B97X-D4 {cite}`najibi2020`                | `WB97X-D4`     | 16.7 -- 100      | 0.30                       | ---         |
| $\omega$B97X-D4rev{cite}`grimme2022wb97x3c`       | `WB97X-D4REV`  | 16.7 -- 100      | 0.30                       | ---         |
| CAM-B3LYP {cite}`handy2004CAMB3LYPLC`             | `CAM-B3LYP`    | 19 -- 65         | 0.33                       | 35%         |
| LC-BLYP {cite}`hirao2004LC_TDDFT`                 | `LC-BLYP`      | 0 -- 100         | 0.33                       | ---         |
| LC-PBE {cite}`hirao2001rangeseparation`           | `LC-PBE`       | 0 -- 100         | 0.47                       | ---         |
| **杂化 meta-GGA 泛函**                              |                |                  |                            |             |
| $\omega$B97M-V {cite}`headgordon2016wB97MV`       | `WB97M-V`      | 15 -- 100        | 0.30                       | ---         |
| $\omega$B97M-D3(BJ) {cite}`goerigk2018`           | `WB97M-D3BJ`   | 15 -- 100        | 0.30                       | ---         |
| $\omega$B97M-D4 {cite}`najibi2020`                | `WB97M-D4`     | 15 -- 100        | 0.30                       | ---         |
| $\omega$B97M-D4rev {cite}`grimme2022wb97x3c`      | `WB97M-D4REV`  | 15 -- 100        | 0.30                       | ---         |
| $\omega$r²SCAN {cite}`Wittmann2023`               | `WR2SCAN`      | 0 -- 100         | 0.30                       | ---         |
| **复合方法**                                     |                |                  |                            |             |
| $\omega$B97X-3c {cite}`grimme2022wb97x3c`         | `WB97X-3C`     | 16.7 -- 100      | 0.30                       | ---         |
::: 

(sec:modelchemistries.dft.rangeseparatedhybrids.customization)=
#### 自定义距离分离杂化泛函

距离分离杂化泛函的参数也可通过 `%method` 块自定义。基本交换与相关分量的设置见[自定义基本泛函](sec:modelchemistries.dft.gga.customizexc)。有关杂化泛函的基本关键词及相应的 ACM 模型，见[杂化 DFT](sec:modelchemistries.dft.hybriddft) 和[自定义全局杂化泛函](sec:modelchemistries.dft.globalhybrids.customization)。

本例将重新构建 LC-PBE 泛函：

```orca
! RIJCOSX
# LC-PBE
%method
   Method DFT
   Exchange X_LRCPBE
   Correlation C_PBE
   LDAOpt C_PWLDA
   ACM_A        0.00   # fraction of static Hartree-Fock exchange
   ACM_B        0.00   # fraction of static GGA exchange
   ACM_C        1.00   # fraction of GGA correlation
   ScalLDAC     1.00   # fraction of LDA correlation, must be equal to ScalGGAC 
   RangeSepEXX  true   # activates range-separated exchange
   RangeSepMu   0.47   # range-separation parameter, should be >0
   RangeSepScal 1.00   # fraction of variable HFX, should sum to 1
                       # with ACM-A and ACM-B
end
```
用前面介绍的 `ScalX` 语法可等价地写为：

```orca
! RIJCOSX
# LC-PBE
%method
   Method DFT
   Exchange X_LRCPBE
   Correlation C_PBE
   LDAOpt C_PWLDA
   ScalHFX      0.00   # fraction of static Hartree-Fock exchange
   ScalDFX      0.00   # fraction of static GGA exchange
   ScalGGAC     1.00   # fraction of GGA correlation
   ScalLDAC     1.00   # fraction of LDA correlation, must be equal to ScalGGAC 
   RangeSepEXX  true   # activates range-separated exchange
   RangeSepMu   0.47   # range-separation parameter, should be >0
   RangeSepScal 1.00   # fraction of variable HFX, should sum to 1
                       # with ScalHFX and ScalDFX
end
```

:::{warning}
只有 CAM-B3LYP 和 LC-BLYP 允许更改固定 DFT 交换的比例（`ACM_B` 或 `ScalDFX`）。$\omega$B97 系列方法会忽略 ACM-B，因为这些方法没有定义相应的不依赖于 $\mu$ 的交换泛函。虽然技术上可以选用与 $\mu$ 无关的交换泛函，但这种做法在理论上没有意义。
:::

(tab:modelchemistries.dft.rangeseparatedhybrids.customization.keywords.block)=
:::{table} 在 `%method` 块中修改距离分离杂化泛函的输入关键词。
:class: footnotesize
| 关键词                         | 选项              | 说明                                                     |
|:--------------------------------|:---------------------|:----------------------------------------------------------------|
| `RangeSepEXX`                   | `true`               | 启用距离分离交换                              |
| `RangeSepMu`                    | `<real>`             | 控制距离分离参数，其值应 >0           |
| `RangeSepScal`                  | `<real>`             | 控制 Hartree-Fock 交换中可变部分的比例         |
:::

(sec:modelchemistries.dft.doublehybriddft)=
## 双杂化 DFT
```{index} 密度泛函理论; 双杂化泛函
```

Grimme 提出，除了在密度泛函中混入 HF 交换，还可以混入一部分用杂化 DFT 轨道计算的 [MP2 相关能](../modelchemistries/MP2.md) {cite}`Grimme2006jcp`。这类泛函称为“双”杂化泛函。Grimme 最初提出的表达式为：

$$E_{\text{XC}} = aE_{\text{X}}^{\text{HF}} +\left({1-a} \right)E_{\text{X}}^{\text{DFT}} +\left({1-c}
\right)E_{\text{C}}^{\text{DFT}} +cE_{\text{C}}^{\text{MP2}}
$$ (eqn:modelchemistries.dft.doublehybriddft.exc)

Grimme 提出的第一个双杂化泛函是 B2PLYP。{cite}`Grimme2006jcp` 它采用 B88 交换泛函和 LYP 相关泛函，引入 53% 的 Hartree-Fock 交换（$a = 0.53$），并以 MP2 相关能替换 27% 的 DFT 相关能（$c = 0.27$）。 此后又发展出许多不同于原始方案的双杂化 DFT（DH-DFT）方法。例如，Grimme 提出了 PWPB95 {cite}`goerigk2011chem` 等采用自旋分量缩放 MP2 的双杂化泛函。 另一类泛函的组分比例直接根据数据库进行经验拟合，不施加物理约束，也不受式 {eq}`eqn:modelchemistries.dft.doublehybriddft.exc` 所示原始形式的限制。Martin 的 DSD（经色散校正和自旋分量缩放的双杂化）泛函 {cite}`martin2010dsd,martin2011dsd,martin2013dsd` 便是如此。经过改进，revDSD-PBEP86-D4 {cite}`martin2021revdsd` 成为其中最知名的代表之一。XYG$n$ 系列泛函 {cite}`goddard2009xyg` 和 Head-Gordon 的 $\omega$B97M(2) {cite}`Mardirossian2018` 对 DFT 部分和微扰理论部分采用不同方式构造的密度，后者还以[距离分离杂化泛函](sec:modelchemistries.dft.hybriddft.rangeseparatedhybrids)为基础。 原则上，双杂化方案也可以采用 dRPA 或高阶 MP 微扰理论等其他电子相关方法，但最常用的仍是常规 [MP2](../modelchemistries/MP2.md) 或其自旋分量缩放变体。ORCA 还支持 [MP2 的 DLPNO 近似](sec:modelchemistries.mp2.dlpno)，可大幅加快大体系的能量和梯度计算。Bursch、Neese 等人系统研究了 DLPNO 双杂化方法的精度与效率 {cite}`bursch2023dlpnodhs`。 几乎所有双杂化泛函都含有较高比例的 Hartree-Fock 交换，通常达到或超过 50%。 大多数遵循 Grimme 方案的经典双杂化泛函均可用于单点计算、解析梯度计算（因而也适用于几何优化 {cite}`Neese2007doublehybrid`、弛豫扫描和过渡态搜索）、偶极矩及其他一阶性质计算、磁性二阶性质计算（计算化学位移和 g 张量时，MP2 部分不采用冻结芯近似），还可用于数值计算极化率和振动频率。 

一些双杂化泛函针对激发态计算作了进一步优化，采用[双激发校正](sec:spectroscopyproperties.tddft.doubles)，对[含时密度泛函理论（TD-DFT）](sec:spectroscopyproperties.excitedstates.tddft)框架下仅考虑单激发得到的激发态进行校正。其中一些泛函（如 SCS-PBE-QIDH）仅对计算中的 CIS(D) 部分采用自旋分量标度。不过，近来也有许多此类泛函用于基态性质的测试。{cite}`GS_RSDHDFs`

:::{note}
ORCA 默认采用 [RIJCOSX](../essentialelements/RI.md) 和 [RI-MP2](../essentialelements/RI.md)。如有需要，可用关键词 `!NORI` 全面禁用 RI。若只需禁用 MP2 部分的 RI 近似，可在 `%mp2` 块中设置：

```orca
%mp2
   RI false
end
```

实际上，几乎没有需要使用常规 MP2 的情形。
:::

:::{note}
默认不计算 MP2 响应密度，因为构建该密度会显著增加计算开销。此时只有双杂化能量是正确的。要计算与解析一阶导数所得一阶性质一致的 MP2 响应密度，可在 `%mp2` 块中使用 `%mp2 density relaxed end` 语句。也可用 `%mp2 density unrelaxed end` 请求计算开销小得多的非弛豫密度（类似于期望值）。不过，根据我们的经验，弛豫会使密度发生显著变化，而且非弛豫密度的理论依据远弱于弛豫密度，因此不建议这样做。
:::

```{index} 密度泛函理论; 全局双杂化泛函
```
(sec:modelchemistries.dft.doublehybriddft.globaldoublehybrids)=
### 全局双杂化泛函

全局双杂化泛函以相应的[全局杂化泛函](sec:modelchemistries.dft.globalhybrids)为基础，按固定比例混入 [Hartree–Fock](sec:essentialelements.hartreefock) 交换能和 [MP2 相关能](../modelchemistries/MP2.md)。目前已实现的全局双杂化泛函见 {numref}`tab:modelchemistries.dft.doublehybriddft.globaldoublehybrids`。Martin 等人提出的 revDSD-PBEP86-D4{cite}`martin2021revdsd` 已在大多数热化学应用中表现出良好的准确性。 

:::{warning}
对于 DSD/DOD 系列中的某些泛函，作者为同一名称的泛函给出了不同参数。泛函名称和相应关键词以 `(year-of-publication)` 后缀标明所用参数化的发表年份。还应注意，其中某些泛函的基本参数会随所用的[色散校正](../modelchemistries/dispersioncorrections.md)而改变。务必仔细核对实际采用的参数是否符合预期！
:::

:::{hint}
对于大多数原生实现的双杂化泛函，只需在相应的简式输入关键词前加上 `DLPNO-` 前缀，例如 `DLPNO-B2PLYP`。对于其余泛函，可在 `%mp2` 块中使用 `DLPNO true` 启用 DLPNO 处理。
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.25}\Y{0.2}\Y{0.15}\Y{0.08}\Y{0.08}\Y{0.08}\Y{0.08}\Y{0.08}
:::

(tab:modelchemistries.dft.doublehybriddft.globaldoublehybrids)=
:::{flat-table} 可用的全局双杂化泛函。`PS` 和 `PT` 分别是反自旋和同自旋分量的缩放参数。针对激发态优化的泛函仅对 TD-DFT 框架中的 [CIS(D) 双激发校正](sec:spectroscopyproperties.tddft.doubles)采用自旋分量缩放。脚注给出了同自旋间接项（CTss）、反自旋间接项（CTos）、同自旋直接项（CUss）和反自旋直接项（CUos）的参数。
:class: footnotesize
:header-rows: 1
* - 泛函
  - 关键词
  - `%HFX`
  - `%DFX`
  - `%GGAC`
  - `%MP2C`
  - `PS`
  - `PT`   
* - DSD-BLYP {cite}`martin2010dsd`
  - `DSD-BLYP D3BJ`
  - 69
  - 31
  - 54
  - 100
  - 0.46
  - 0.37
* - DSD-BLYP-NoDisp(2013) {cite}`martin2013dsd`
  - `DSD-BLYP/2013`
  - 75
  - 25
  - 53
  - 100
  - 0.46
  - 0.60 
* - DSD-BLYP-D3(BJ)(2013) {cite}`martin2013dsd`
  - `DSD-BLYP/2013 D3BJ`
  - 71
  - 29
  - 54
  - 100
  - 0.47
  - 0.40   
* - DSD-PBEP86 {cite}`martin2011dsd`
  - `DSD-PBEP86 D3BJ`
  - 70
  - 30
  - 43
  - 100
  - 0.53
  - 0.25
* - DSD-PBEP86-NoDisp(2013) {cite}`martin2013dsd`
  - `DSD-PBEP86/2013`
  - 72
  - 28
  - 44
  - 100
  - 0.51
  - 0.36 
* - DSD-PBEP86-D3(BJ)(2013) {cite}`martin2013dsd`
  - `DSD-PBEP86/2013 D3BJ`
  - 69
  - 31
  - 44
  - 100
  - 0.52
  - 0.22 
* - DSD-PBEB95-NoDisp {cite}`martin2013dsd`
  - `DSD-PBEB95`
  - 70
  - 30
  - 52
  - 100
  - 0.48
  - 0.22   
* - DSD-PBEB95-D3(BJ) {cite}`martin2013dsd`
  - `DSD-PBEB95 D3BJ`
  - 66
  - 34
  - 55
  - 100
  - 0.46
  - 0.09
* - B2PLYP {cite}`Grimme2006jcp`
  - `B2PLYP`
  - 53
  - 47
  - 73
  - 27
  - 
  - 	        
* - mPW2PLYP {cite}`Schwabe2006pccp`
  - `mPW2PLYP`
  - 55
  - 45
  - 75
  - 25
  -
  -      
* - B2GP-PLYP {cite}`b2gpplyp`
  - `B2GP-PLYP`
  - 65
  - 35
  - 64
  - 36
  - 
  -      
* - B2K-PLYP {cite}`b2kplyp`
  - `B2K-PLYP`
  - 72
  - 28
  - 58
  - 42
  - 
  -  
* - B2T-PLYP {cite}`b2kplyp`
  - `B2T-PLYP`
  - 60
  - 40
  - 69
  - 31
  - 
  -      
* - B2NC-PLYP {cite}`b2ncplyp`
  - `B2NC-PLYP`
  - 81
  - 19
  - 45
  - 55
  - 
  -      
* - PWPB95 {cite}`goerigk2011chem`
  - `PWPB95`
  - 50
  - 50
  - 73.1
  - 26.9
  - 1.0
  - 0.0    
* - PBE-QIDH {cite}`PBEQIDH`
  - `PBE-QIDH`
  - 69
  - 31
  - 67
  - 33
  - 
  - 
* - PBE0-DH {cite}`PBE0DH`
  - `PBE0-DH`
  - 50
  - 50
  - 87.5
  - 12.5
  - 
  - 
* - revDSD-PBEP86(2021) {cite}`martin2021revdsd`
  - `REVDSD-PBEP86/2021`
  - 69
  - 31
  - 42.24
  - 100
  - 0.5935
  - 0.0566
* - revDSD-PBEP86-D4(2021) {cite}`martin2021revdsd`
  - `REVDSD-PBEP86-D4/2021`
  - 69
  - 31
  - 42.24
  - 100
  - 0.5935
  - 0.0566
* - revDOD-PBEP86(2021) {cite}`martin2021revdsd`
  - `REVDOD-PBEP86/2021`
  - 69
  - 31
  - 43.01
  - 100
  - 0.6131
  - 0.0
* - revDOD-PBEP86-D4(2021) {cite}`martin2021revdsd`
  - `REVDOD-PBEP86-D4/2021`
  - 69
  - 31
  - 43.01
  - 100
  - 0.6131
  - 0.0
* - SOS1-r²SCAN-CIDH {cite}`Wittmann2023`
  - `R2SCAN-CIDH`
  - 55
  - 45
  - 83.33
  - 16.67
  - 1.333
  - 0.0
* - SOS1-r²SCAN-QIDH {cite}`Wittmann2023`
  - `R2SCAN-QIDH`
  - 69.34
  - 30.76
  - 66.67
  - 33.33
  - 1.333
  - 0.0
* - SOS1-r²SCAN0-2 {cite}`Wittmann2023`
  - `R2SCAN0-2`
  - 79.37
  - 20.63
  - 50
  - 50
  - 1.333
  - 0.0
* - SOS1-r²SCAN0-DH {cite}`Wittmann2023`
  - `R2SCAN0-DH`
  - 50
  - 50
  - 87.50
  - 12.50
  - 1.333
  - 0.0
* - Pr²SCAN50 {cite}`Wittmann2023`
  - `PR2SCAN50`
  - 50
  - 50
  - 75
  - 25
  - 1.333
  - 0.0
* - Pr²SCAN69 {cite}`Wittmann2023`
  - `PR2SCAN69`
  - 69.34
  - 30.76
  - 55.56
  - 44.44
  - 1.333
  - 0.0
* - $\kappa$Pr²SCAN50 {cite}`Wittmann2023`
  - `KPR2SCAN50`
  - 50
  - 50
  - 70
  - 30
  - 1.333
  - 0.0
* - **激发态几何优化**
  -
  -
  -
  -
  -
  -
  -
* - SCS/SOS-B2PLYP21 {cite}`SCSTDDHDFs`
  - `SCS/SOS-B2PLYP21`
  - 53
  - 47
  - 73
  - 27
  - [^a]
  - [^a]
* - SCS-PBE-QIDH {cite}`SCSTDDHDFs`
  - `SCS-PBE-QIDH`
  - 69
  - 31
  - 67
  - 33
  - [^b]
  - [^b]
* - SOS-PBE-QIDH {cite}`SCSTDDHDFs`
  - `SOS-PBE-QIDH`
  - 69
  - 31
  - 67
  - 33
  - [^c]
  - [^c]
* - SCS-B2GP-PLYP21 {cite}`SCSTDDHDFs`
  - `SCS-B2GP-PLYP21`
  - 65
  - 35
  - 64
  - 36
  - [^d]
  - [^d]
* - SOS-B2GP-PLYP21 {cite}`SCSTDDHDFs`
  - `SOS-B2GP-PLYP21`
  - 65
  - 35
  - 64
  - 36
  - [^e]
  - [^e]   
:::
:::{raw} latex
\endgroup
:::


[^a]: SCS/SOS-B2PLYP21：CTss = 0.000，CTos = 0.334，CUss = 0.000，CUos = 0.283。
[^b]: SCS-PBE-QIDH：CTss = 0.070，CTos = 0.515，CUss = 0.096，CUos = 0.524。
[^c]: SOS-PBE-QIDH：CTss = 0.000，CTos = 0.547，CUss = 0.000，CUos = 0.573。
[^d]: SCS-B2GP-PLYP21：CTss = 0.018，CTos = 0.475，CUss = 0.000，CUos = 0.468。
[^e]: SOS-B2GP-PLYP21：CTss = 0.000，CTos = 0.489，CUss = 0.000，CUos = 0.484。

```{index} 密度泛函理论; 距离分离双杂化泛函
```
(sec:modelchemistries.dft.doublehybriddft.rangeseparateddoublehybrids)=
### 距离分离双杂化泛函

与[距离分离杂化泛函](sec:modelchemistries.dft.hybriddft.rangeseparatedhybrids)类似，距离分离双杂化泛函混入的 Hartree-Fock 交换比例随距离变化，而 [MP2 相关能](../modelchemistries/MP2.md)所占的比例固定。可用的距离分离双杂化泛函见 {numref}`tab:modelchemistries.dft.doublehybriddft.rangeseparateddoublehybrids`。

:::{hint}
对于大多数原生实现的双杂化泛函，只需在相应的简式输入关键词前加上 `DLPNO-` 前缀，例如 `DLPNO-WPR2SCAN50`。对于其余泛函，可在 `%mp2` 块中使用 `DLPNO true` 启用 DLPNO 处理。
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.32}\Y{0.2}\Y{0.08}\Y{0.08}\Y{0.08}\Y{0.08}\Y{0.08}\Y{0.08}
:::

(tab:modelchemistries.dft.doublehybriddft.rangeseparateddoublehybrids)=
:::{flat-table} 可用的距离分离双杂化泛函。`PS` 和 `PT` 分别是反自旋和同自旋分量的缩放参数，$\mu$ 是距离分离参数。针对激发态优化（ES-Opt.）的泛函仅对 TD-DFT 框架中的 [CIS(D) 双激发校正](sec:spectroscopyproperties.tddft.doubles)采用自旋分量缩放。脚注给出了同自旋间接项（CTss）、反自旋间接项（CTos）、同自旋直接项（CUss）和反自旋直接项（CUos）的参数。
:class: footnotesize
:header-rows: 1
* - 泛函
  - 关键词
  - `%HFX`
  - $\mu$ / $\text{bohr}^{-1}$
  - `%GGAC`
  - `%MP2C`
  - `PS`
  - `PT`
* - $\omega$B97M(2)[^f] {cite}`Mardirossian2018`
  - `WB97M(2)`
  - 62.194 `-` 100
  - 0.30
  - 100
  - 34.096
  - `-`
  - `-`
* - $\omega$B97X-2(TQZ) {cite}`Chai2009`
  - `WB97X-2`
  - 63.6158 `-` 95.1661
  - 0.30
  - 100
  - 100
  - 0.447105
  - 0.529319
* - $\omega$Pr2SCAN50 {cite}`Wittmann2023`
  - `WPR2SCAN50`
  - 50 `-` 100
  - 0.214013
  - 65
  - 35
  - 1.333
  - 0.000
* - RSX-QIDH {cite}`RSXQIDH`
  - `RSX-QIDH`
  - 69 `-` 100
  - 0.27
  - 67
  - 33
  - `-`
  - `-`
* - RSX-0DH {cite}`RSX0DH`
  - `RSX-0DH`
  - 50 `-` 100
  - 0.33
  - 87.5
  - 12.5
  - `-`
  - `-`
* - $\omega$B2PLYP {cite}`goerigk2019RSDHTDDFT`
  - `WB2PLYP`
  - 53 `-` 100
  - 0.30
  - 73
  - 27
  - `-`
  - `-`
* - $\omega$B2GP-PLYP {cite}`goerigk2019RSDHTDDFT`
  - `WB2GP-PLYP`
  - 65 `-` 100
  - 0.27
  - 64
  - 36
  - `-`
  - `-`
* - $\omega$B88PP86 {cite}`goerigk2019RSDHTDDFT`
  - `WB88PP86`
  - 65 `-` 100
  - 0.20
  - 58
  - 42
  - `-`
  - `-`
* - $\omega$PBEPP86 {cite}`goerigk2019RSDHTDDFT`
  - `WPBEPP86`
  - 70 `-` 100
  - 0.18
  - 68
  - 48
  - `-`
  - `-`
* - **针对激发态优化**
  - 
  - 
  - 
  - 
  - 
  - 
  - 
* - SCS/SOS-$\omega$B2PLYP {cite}`SCSTDDHDFs`
  - `SCS/SOS-WB2PLYP`
  - 53 `-` 100
  - 0.30
  - 73
  - 27
  - [^g]
  - [^g]
* - SCS-$\omega$B2GP-PLYP {cite}`SCSTDDHDFs`
  - `SCS-WB2GP-PLYP`
  - 65 `-` 100
  - 0.27
  - 64
  - 36
  - [^h]
  - [^h]
* - SOS-$\omega$B2GP-PLYP {cite}`SCSTDDHDFs`
  - `SOS-WB2GP-PLYP`
  - 65 `-` 100
  - 0.27
  - 64
  - 36
  - [^i]
  - [^i]
* - SCS-RSX-QIDH {cite}`SCSTDDHDFs`
  - `SCS-RSX-QIDH`
  - 69 `-` 100
  - 0.27
  - 67
  - 33
  - [^j]
  - [^j]
* - SOS-RSX-QIDH {cite}`SCSTDDHDFs`
  - `SOS-RSX-QIDH`
  - 69 `-` 100
  - 0.27
  - 67
  - 33
  - [^k]
  - [^k]
* - SCS-$\omega$B88PP86 {cite}`SCSTDDHDFs`
  - `SCS-WB88PP86`
  - 65 `-` 100
  - 0.20
  - 58
  - 42
  - [^l]
  - [^l]
* - SOS-$\omega$B88PP86 {cite}`SCSTDDHDFs`
  - `SOS-WB88PP86`
  - 65 `-` 100
  - 0.20
  - 58
  - 42
  - [^m]
  - [^m]
* - SCS-$\omega$PBEPP86 {cite}`SCSTDDHDFs`
  - `SCS-WPBEPP86`
  - 70 `-` 100
  - 0.18
  - 68
  - 48
  - [^n]
  - [^n]
* - SOS-$\omega$PBEPP86 {cite}`SCSTDDHDFs`
  - `SOS-WPBEPP86`
  - 70 `-` 100
  - 0.18
  - 68
  - 48
  - [^o]
  - [^o]
:::
:::{raw} latex
\endgroup
:::


[^f]: 必须使用 ωB97M-V 轨道（参见 {numref}`sec:modelchemistries.dft.doublehybriddft.rangeseparateddoublehybrids.wb97m2`）。
[^g]: SCS/SOS-$\omega$B2PLYP：CTss = 0.000，CTos = 0.433，CUss = 0.000，CUos = 0.460。
[^h]: SCS-$\omega$B2GP-PLYP：CTss = 0.000，CTos = 0.571，CUss = 0.135，CUos = 0.558。
[^i]: SOS-$\omega$B2GP-PLYP：CTss = 0.000，CTos = 0.570，CUss = 0.000，CUos = 0.610。
[^j]: SCS-RSX-QIDH：CTss = 0.174，CTos = 0.541，CUss = 0.586，CUos = 0.424。
[^k]: SOS-RSX-QIDH：CTss = 0.000，CTos = 0.632，CUss = 0.000，CUos = 0.714。
[^l]: SCS-$\omega$B88PP86：CTss = 0.000，CTos = 0.557，CUss = 0.092，CUos = 0.545。
[^m]: SOS-$\omega$B88PP86：CTss = 0.000，CTos = 0.559，CUss = 0.000，CUos = 0.599。
[^n]: SCS-$\omega$PBEPP86：CTss = 0.000，CTos = 0.610，CUss = 0.297，CUos = 0.540。
[^o]: SOS-$\omega$PBEPP86：CTss = 0.000，CTos = 0.613，CUss = 0.000，CUos = 0.669。

(sec:modelchemistries.dft.doublehybriddft.rangeseparateddoublehybrids.wb97m2)=
#### $\omega$B97M(2)

某些双杂化泛函，如 $\omega$B97M(2){cite}`Mardirossian2018`，必须使用另一种泛函计算并收敛的轨道。可利用 `MORead` 和 `MaxIter=1` 分两步完成计算。请注意，轨道并非用该双杂化泛函自洽求得，因此这种方法只能计算单点能，不能计算密度、梯度或其他性质！使用[Compound 脚本语言](../workflowsautomatization/compound.md)可自动完成此类泛函的计算。下面给出一个计算 $\omega$B97M(2) 单点能的 Compound 脚本示例：

```orca
*xyz 0 1
  H 0.0 0.0 0.0
  F 0.0 0.0 0.9
*
# ------------------------------------------------------------------------------------
# Energy calculation with the wB97M(2) double-hybrid functional, as defined in
# N. Mardirossian, M. Head-Gordon, J. Chem. Phys. 2018, 148, 241736.
# The final energy is calculated non-variatonally using wB97M-V orbitals.
# Note that FrozenCore is on default - one can turn it off using kw2 = "NoFrozenCore".
# Author: Georgi L. Stoychev
# ------------------------------------------------------------------------------------

# Optional variables:
Variable molecule = "water.xyz";
Variable charge   = 0;
Variable mult     = 1;
Variable NLOpt = "SCNL";        # Consistent with Q-Chem. "NL" likely very similar. Only matters for Step 1.
Variable Basis = "def2-TZVP";   # Should be TZ or higher for reliable results
Variable AuxC  = "def2-TZVP/C"; # RI-MP2 is used by default. Must be compatible with the Basis
Variable AuxJ  = "def2/J";      # RIJCOSX is used by default
Variable RIMP2 = True;          # Set to false to turn off RI-MP2
Variable Grid  = "defGrid2";    # Should be OK.
Variable kw1   = "";            # Additional simple input keywords for step 1
Variable kw2   = "";            # Additional simple input keywords for step 2

# Output variables
Variable EwB97MV, EwB97M2;      # Will hold the final energies

# Step 1: wB97M-V calculation to obtain the orbitals
NewStep
  ! wB97M-V &{NLOpt} &{Grid} &{kw1}
  *xyzfile &{charge} &{mult} &{molecule}
  %basis
    Basis "&{Basis}"
    AuxJ  "&{AuxJ}"
  end
StepEnd
EwB97MV.ReadProperty(propertyName="DFT_Total_En");

# Step 2: single iteration with the wB97M(2) functional + MP2 correlation to get the final energy
ReadMOs(1);
NewStep
  ! wB97M(2) &{NLOpt} &{Grid} &{kw2} NoIter CalcGuessEnergy
  %basis
    Basis "&{Basis}"
    AuxC  "&{AuxC}"
    AuxJ  "&{AuxJ}"
  end
  %scf
    IgnoreConv 1
  end
  %mp2 RI &{RIMP2} end
Step_End

EwB97M2.ReadProperty(propertyName="MP2_Total_Energy");

Print("");
Print("================================================================================\n");
Print(" wB97M-V Energy:  %20.10lf\n",EwB97MV);
Print(" wB97M(2) Energy: %20.10lf\n",EwB97M2);

End
```

(sec:modelchemistries.dft.doublehybrids.customization)=
### 自定义双杂化泛函

双杂化泛函采用[全局杂化泛函](sec:modelchemistries.dft.rangeseparatedhybrids.customization)或[区间分离杂化泛函](sec:modelchemistries.dft.rangeseparatedhybrids.customization)中的可自定义组分，因此可用类似方式构建和定制。双杂化泛函的 MP2 相关处理可通过 `%method` 块中的关键词 `DoMP2 true` 和 `ScalMP2C` 控制，还可通过 `%mp2` 块进一步定制。例如，采用自旋复合标度的区间分离双杂化泛函 $\omega$Pr²SCAN50 可按如下方式构建：

```orca
! RIJCOSX def2-TZVP/C NOTRAH
# wPr2SCAN50
%method
   Method       DFT
   DoMP2        true       # activates MP2 correlation part
   Exchange     X_WR2SCAN
   Correlation  C_R2SCAN
   LDAOpt       C_PWLDA
   ScalHFX      0.50       # fraction of static Hartree-Fock exchange
   ScalDFX      0.00       # fraction of static GGA exchange
   ScalGGAC     0.65       # fraction of GGA correlation
   ScalLDAC     0.65       # fraction of LDA correlation, must be equal to ScalGGAC 
   ScalMP2C     0.35       # fraction of MP2 correlation
   RangeSepEXX  true       # activates range-separated exchange
   RangeSepMu   0.214013   # range-separation parameter, should be >0
   RangeSepScal 0.50       # fraction of variable HFX, should sum to 1 with ScalHFX and ScalDFX
end
%mp2
   DoSCS        true       # activates spin-component-scaling
   RI           true       # activate RI-MP2
   PS           1.333      # opposite-spin-scaling parameter
   PT           0.000      # same-spin-scaling parameter
end
```

其他许多与 MP2 有关的选项（如 DLPNO 处理和正则化）见本手册的 [MP2](../modelchemistries/MP2.md) 一节。

(tab:modelchemistries.dft.doublehybriddft.customization.keywords.block.method)=
:::{table} 在 `%method` 块中自定义双杂化泛函的主要输入关键词。
:class: footnotesize
| 关键词                         | 选项              | 说明                                                     |
|:--------------------------------|:---------------------|:----------------------------------------------------------------|
| `DoMP2`                         | `true`               | 启用 MP2 相关项                                  |
| `ScalMP2C`                      | `<real>`             | 控制 GGA 交换项的比例                           |
:::

(tab:modelchemistries.dft.doublehybriddft.customization.keywords.block.mp2)=
:::{table} 在 `%mp2` 块中自定义双杂化泛函的主要输入关键词。详见 [MP2 一节](../modelchemistries/MP2.md)。
:class: footnotesize
| 关键词                         | 选项              | 说明                                                     |
|:--------------------------------|:---------------------|:----------------------------------------------------------------|
| `DoSCS`                         | `true`               | 对 MP2 部分启用自旋分量缩放                    |
| `PS`                            | `<real>`             | 控制反自旋分量的缩放参数                    |
| `PT`                            | `<real>`             | 控制同自旋分量的缩放参数                        |
| `RI`                            | `true`               | 启用 RI-MP2                                                |
| `DLPNO`                         | `true`               | 启用 DLPNO-MP2                                             |
:::

```{index} 密度泛函理论; LibXC
```
(sec:modelchemistries.dft.libxc)=
## LibXC 泛函库

ORCA 可以调用 LibXC 提供的泛函 [^libxc]。输出开头会列出 ORCA 所用的 LibXC 版本。如果计算使用了 LibXC，应引用其参考文献 {cite}`libxc`。

在命令行中输入以下命令，即可查看通过 LibXC 接口可用的全部泛函：

```orca
orca -libxcfunctionals
```

泛函列表的格式如下：

```orca
Functionals available via LibXC:
  No.:     ID / Keyword                    - Name
    0:     18 / lda_c_1d_csc               - Casula, Sorella & Senatore
    1:     26 / lda_c_1d_loos              - P-F Loos correlation LDA
    2:     15 / lda_c_2d_amgb              - AMGB (for 2D systems)
    3:     16 / lda_c_2d_prm               - PRM (for 2D systems)
    4:    552 / lda_c_br78                 - Brual & Rothstein 78

   ...
```

列表先按泛函的理论层级（LDA、GGA、meta-GGA 等）分组，再按所描述的能量分量（相关、交换或交换–相关）细分。相关泛函的名称中含有 `’_c_’`，交换泛函含有 `’_x_’`，合并的交换–相关泛函含有 `’_xc_’`。可用以下命令查看指定泛函的详细信息：

```orca
orca -libxcinfo [functional name]
```

其中泛函名称取自上述列表的关键词列。

在 ORCA 输入文件中，以标准格式指定 LibXC 泛函：

```orca
%method 
  Method     DFT
  Functional hyb_gga_xc_b3lyp
end
```

若分别指定交换泛函和相关泛函，则写为：

```orca
%method 
  Method      DFT
  Exchange    mgga_x_m06_l
  Correlation mgga_c_m06_l
end
```

从 ORCA 5.0 起，LibXC 接口支持 CAM 型距离分离泛函，也支持含非局域（VV10）相关项的泛函（见 {ref}`sec:modelchemistries.dispersioncorrections.nl.theory`）。VV10 部分由 ORCA 在内部计算。该接口不支持 BEEF-vdW 等其他非局域泛函。对于 meta-GGA，支持依赖动能密度 $\tau$ 的泛函，但不支持依赖密度拉普拉斯量 $\nabla^2\rho$ 的泛函。

可按前面自定义泛函各节所述，使用 LibXC 分量构造双杂化泛函，但必须分别指定交换和相关分量。例如，可以使用 `exchange=gga_x_pbe` 和 `correlation=gga_c_pbe`，但构造双杂化泛函时**不能**使用 `functional=hyb_gga_xc_pbeh`。请注意，ORCA 仅分别用 `ScalDFX` 和 `ScalGGAC` 对 LibXC 算得的交换和相关贡献作整体缩放，不会单独缩放 LDA 分量或调整其他内部参数！

(sec:modelchemistries.dft.libxc.screeningthresholds)=
### 筛选阈值

当密度低于某一阈值时，为避免数值下溢或上溢，LibXC 会跳过泛函求值，将所有输出量置零。各泛函的默认阈值由 LibXC 开发者设定，有时可能偏低。我们尚未对此进行广泛测试，但允许用户自行设置阈值。类似地，为避免除零，还为 $\zeta$ 和 $\tau$ 设有下限。这两个下限的默认值与泛函无关，可通过以下关键词调整。

```orca
%method 
  LibXCDensityThreshold 1e-12    # seems to be reasonable
  LibXCZetaThreshold    2e-16    # default value in LibXC
  LibXCTauThreshold     1e-20    # default value in LibXC
end
```

(sec:modelchemistries.dft.libxc.modifyingparameters)=
### 修改 LibXC 泛函参数

从 ORCA 5.1 起，可修改 LibXC 接口提供的泛函“外部参数”。可用参数及其默认值可在输出中查看，也可通过前述 `orca -libxcinfo` 命令查询。请谨慎使用此接口。若使用文献中重新参数化的泛函，应确认能够复现原文结果。输入时，根据要修改的泛函选择 `ExtParamX`、`ExtParamC` 或 `ExtParamXC`，其后依次写上用引号括起的参数名和新值。以下为 PWPB95 双杂化泛函的输入示例：用简式输入关键词设置大部分参数（如 MP2 缩放因子），仅修改 LibXC 中 mPW91 的交换参数和 B95 的相关参数。

```orca
! Opt PWPB95 def2-SVP def2-SVP/C

%method
  Exchange    gga_x_mpw91
  Correlation mgga_c_bc95
  ExtParamX   "_bt"     0.00444
  ExtParamX   "_alpha" 19.823391
  ExtParamX   "_expo"   3.7868
  ExtParamC   "_css"    0.03241
  ExtParamC   "_copp"   0.00250
end

*xyz 0 1
  H 0 0 0
  F 0 0 0.9
*
```

由于常数因子等方面的差异，LibXC 的变量定义可能不同于 ORCA 内部或原始文献中的定义。如有疑问，请查阅 LibXC 文档或源代码库；ORCA 在此仅提供调用接口。


(sec:modelchemistries.dft.libxc.simpleinput)=
### LibXC 泛函的简式输入

部分 LibXC 泛函可通过简单输入关键词 `!LibXC(Keyword)` 调用，例如 `!LibXC(TPSS)`。这些关键词与 ORCA 原生实现中相应泛函的关键词一致。使用这种语法时，程序也会自动设置 [DFT-D 色散校正](../modelchemistries/dispersioncorrections.md)的参数（若已实现）。表 {numref}`tab:modelchemistries.dft.libxc.simpleinput` 列出了可用泛函及其在 LibXC 中的名称。

(tab:modelchemistries.dft.libxc.simpleinput)=
:::{table} 可通过简式输入 `!LibXC(Keyword)` 调用的 LibXC 泛函。
:class: footnotesize
| 关键词                     | LibXC 组分                    | 备注                          |
|:----------------------------|:------------------------------------|:-------------------------------|
| **LDA 泛函**         |                                     |                                |
| `PWLDA`                     | lda_x + gga_c\_pw                   |                                |
| `VWN5`                      | lda_x + gga_c\_vwn                  |                                |
| **GGA 泛函**                    |                                     |                                |
| `B97-D`                     | gga_xc_b97_d                        | 采用 D2                        |
| `B97-D3`                    | gga_xc_b97_d                        | 采用 D3(0)                     |
| `B97-D4`                    | gga_xc_b97_d                        | 采用 D4                        |
| `BLYP`                      | gga_x\_b88 + gga_c\_lyp             |                                |
| `BPBE`                      | gga_x\_b88 + gga_c\_pbe             |                                |
| `BPW91`                     | gga_x\_b88 + gga_c\_pw91            |                                |
| `BVWN`                      | gga_x\_b88 + lda_c\_vwn             |                                |
| `GLYP`                      | gga_x\_g96 + gga_c\_lyp             |                                |
| `KT2`                       | gga_xc_kt2                          |                                |
| `KT3`                       | gga_xc_kt3                          |                                |
| `MPWLYP`                    | gga_x\_mpw91 + gga_c\_lyp           |                                |
| `MPWPW`                     | gga_x\_mpw91 + gga_c\_pw91          |                                |
| `OPBE`                      | gga_x\_optx + gga_c\_pbe            |                                |
| `OLYP`                      | gga_x\_optx + gga_c\_lyp            |                                |
| `RPW86PBE`                  | gga_x\_rpw86 + gga_c\_pbe           |                                |
| `PW86PBE`                   | gga_x\_pw86 + gga_c\_pbe            |                                |
| `PW91`                      | gga_x\_pw91 + gga_c\_pw91           |                                |
| `PBE`                       | gga_x\_pbe + gga_c\_pbe             |                                |
| `RPBE`                      | gga_x\_rpbe + gga_c\_pbe            |                                |
| `REVPBE`                    | gga_x\_pbe + gga_c\_pbe             | $\kappa$=1.245                 |
| `XLYP`                      | gga\_xc\_xlyp                       |                                |
**meta-GGA 泛函** | | |
| `B97M-V`                    | mgga_xc_b97m_v                      | 采用 VV10                      |
| `B97M-D3BJ`                 | mgga_xc_b97m_v                      | 采用 D3(BJ)                    |
| `B97M-D4`                   | mgga_xc_b97m_v                      | 采用 D4                        |
| `M06L`                      | mgga_x\_m06_l + mgga_c\_m06_l       |                                |
| `MN15L`                     | mgga_x\_mn15_l + mgga_c\_mn15_l     |                                |
| `MTASK-LDA`                 | mgga_x\_mtask + lda_c\_pw_mod       |                                |
| `MTASK-SCAN`                | mgga_x\_mtask + mgga_c\_scan        |                                |
| `REVTM`                     | mgga_x\_revtm + mgga_c\_revtm       |                                |
| `R2SCAN`                    | mgga_x\_r2scan + mgga_c\_r2scan     |                                |
| `RSCAN`                     | mgga_x\_rscan + mgga_c\_rscan       |                                |
| `SCAN`                      | mgga_x\_scan + mgga_c\_scan         |                                |
| `TASK-CCALDA`               | mgga_x\_task + mgga_c\_ccalda       |                                |
| `TASK-CC`                   | mgga_x\_task + mgga_c\_cc           |                                |
| `TASK-LDA`                  | mgga_x\_task + lda_c\_pw_mod        |                                |
| `TASK-SCAN`                 | mgga_x\_task + mgga_c\_scan         |                                |
| `TM`                        | mgga_x\_tm + mgga_c\_tm             |                                |
| `TPSS`                      | mgga_x\_tpss + mgga_c\_tpss         |                                |
| **杂化 LDA 泛函**  |                                     |                                |
| `HFLDA`                     | lda_x + lda_c\_pw                   |                                |
| **杂化 GGA 泛函**             |                                     |                                |
| `BHANDHLYP`                 | hyb_gga_xc_bhandhlyp                |                                |
| `B1LYP`                     | hyb_gga_xc_b1lyp                    |                                |
| `B1PW91`                    | hyb_gga_xc_b1pw91                   |                                |
| `B1PW`                      | gga_x\_b88,gga_c\_pw91              | 自定义混合比例                  |
| `B1PBE`                     | gga\_x\_b88 + gga\_c\_pbe           | 自定义混合比例                  |
| `B3PW91`                    | hyb\_gga\_xc\_b3pw91                | 自定义混合比例                  |
| `B3LYP`                     | hyb_gga_xc_b3lyp5                   |                                |
| `B3LYP/G`                   | hyb_gga_xc_b3lyp                    |                                |
| `B3LYPS`                    | hyb_gga_xc_b3lyps                   | B3LYP*，含 15% HFX                |
| `BLYP35`                    | hyb_gga_xc_blyp35                   |                                |
| `B97`                       | hyb_gga_xc_b97                      |                                |
| `CAM-B3LYP`                 | hyb\_gga\_xc\_cam\_b3lyp            | 自定义混合比例                  |
| `CASE21`                    | hyb_gga_xc_case21                   |                                |
| `G1LYP`                     | gga\_x\_g96 + gga\_c\_lyp           | 自定义混合比例                  |
| `HSE03`                     | hyb_gga_xc_hse03                    |                                |
| `HSE12`                     | hyb_gga_xc_hse12                    |                                |
| `HSE12S`                    | hyb_gga_xc_hse12s                   |                                |
| `HSESOL`                    | hyb_gga_xc_hse_sol                  |                                |
| `KMLYP`                     | hyb_gga_xc_kmlyp                    |                                |
| `LB07`                      | hyb_gga_xc_lb07                     |                                |
| `LC-BLYP`                   | hyb\_gga\_xc\_lc\_blyp              | 自定义混合比例                  |
| `MPW1LYP`                   | hyb\_gga\_xc\_mpw1lyp               | 自定义混合比例                  |
| `MPW1PW`                    | hyb\_gga\_xc\_mpw1pw                | 自定义混合比例                  |
| `PBE0`                      | hyb_gga_xc_pbeh                     |                                |
| `PBE38`                     | hyb_gga_xc_pbe38                    |                                |
| `PBE50`                     | hyb_gga_xc_pbe50                    |                                |
| `PW91_0`                    | gga\_x\_pw91 + gga\_c\_pw91         | 自定义混合比例                  |
| `PW1PW`                     | gga\_x\_pw91 + gga\_c\_pw91         | 自定义混合比例                  |
| `REVPBE0`                   | gga_x\_pbe,gga_c\_pbe               | $\kappa$=1.245                 |
| `REVPBE38`                  | gga_x\_pbe,gga_c\_pbe               | 含 37.5% HFX，$\kappa$=1.245      |
| `WHPBE0`                    | hyb_gga_xc_whpbe0                   |                                |
| `WB97`                      | hyb_gga_xc_wb97                     |                                |
| `WB97X`                     | hyb_gga_xc_wb97x                    |                                |
| `WB97X-D3`                  | hyb_gga_xc_wb97x_d3                 | 采用 D3(0)                     |
| `WB97X-V`                   | hyb_gga_xc_wb97x_v                  | 采用 VV10                      |
| `WB97X-D3BJ`                | hyb_gga_xc_wb97x_v                  | 采用 D3(BJ)                    |
| `WB97X-D4`                  | hyb_gga_xc_wb97x_v                  | 采用 D4                        |
| `WB97X-D4REV`               | hyb_gga_xc_wb97x_v                  | 采用参数经修订的 D4        |
| **杂化 meta-GGA 泛函**        |                                     |                                |
| `GAS22`                     | hyb_mgga_xc_gas22                   |                                |
| `M05`                       | hyb_mgga_x\_m05 + mgga_c\_m05       |                                |
| `M052X`                     | hyb_mgga_x\_m05_2x + mgga_c\_m05_2x |                                |
| `M06`                       | hyb_mgga_x\_m06 + mgga_c\_m06       |                                |
| `M062X`                     | hyb_mgga_x\_m06_2x + mgga_c\_m06_2x |                                |
| `M06SX`                     | hyb_mgga_x\_m06_sx + mgga_c\_m06_sx |                                |
| `MN15`                      | hyb_mgga_x\_mn15 + mgga_c\_mn15     |                                |
| `LC-TMLYP`                  | hyb_mgga_xc_lc_tmlyp                |                                |
| `PW6B95`                    | hyb_mgga_xc_pw6b95                  |                                |
| `R2SCANH`                   | hyb_mgga_xc_r2scanh                 |                                |
| `R2SCAN0`                   | hyb_mgga_xc_r2scan0                 |                                |
| `R2SCAN38`                  | hyb_mgga_xc_r2scanh                 | 含 37.5% HFX                      |
| `R2SCAN50`                  | hyb_mgga_xc_r2scan50                |                                |
| `SCAN0`                     | hyb_mgga_x\_scan0 + mgga_c\_scan    |                                |
| `TPSS0`                     | hyb_mgga_xc_tpss0                   |                                |
| `TPSSH`                     | hyb_mgga_xc_tpssh                   |                                |
| `WB97M-V`                   | hyb_mgga_xc_wb97m_v                 | 采用 VV10                      |
| `WB97M-D3BJ`                | hyb_mgga_xc_wb97m_v                 | 采用 D3(BJ)                    |
| `WB97M-D4`                  | hyb_mgga_xc_wb97m_v                 | 采用 D4                        |
| `WB97M-D4REV`               | hyb_mgga_xc_wb97m_v                 | 采用参数经修订的 D4      |
| **双杂化泛函**          |                                     |                                |
| `B2PLYP`                    | gga\_x\_b88 + gga\_c\_lyp           | 自定义混合比例                  |
| `B2GP-PLYP`                 | gga\_x\_b88 + gga\_c\_lyp           | 自定义混合比例                  |
| `B2T-PLYP`                  | gga\_x\_b88 + gga\_c\_lyp           | 自定义混合比例                  |
| `B2K-PLYP`                  | gga\_x\_b88 + gga\_c\_lyp           | 自定义混合比例                  |
| `B2NC-PLYP`                 | gga\_x\_b88 + gga\_c\_lyp           | 自定义混合比例                  |
| `DSD-PBEB95-D3`             | gga_x\_pbe + mgga_c\_bc95           | 自定义混合比例，采用 D3(BJ)     |
| `DSD-PBEB95-D4`             | gga_x\_pbe + mgga_c\_bc95           | 自定义混合比例，采用 D4         |
| `MPW2-PLYP`                 | gga\_x\_mpw91 + gga\_c\_lyp         | 自定义混合比例                  |
| `PWPB95`                    | gga_x\_mpw91 + mgga_c\_bc95         | 自定义混合比例及各项 `ExtParam` 参数 |
| `PBE0-DH`                   | gga\_x\_pbe + gga\_c\_pbe           | 自定义混合比例                  |
| `PBE0-2`                    | gga\_x\_pbe + gga\_c\_pbe           | 自定义混合比例                  |
| `PBE-QIDH`                  | gga\_x\_pbe + gga\_c\_pbe           | 自定义混合比例                  |
| `PR2SCAN50`                 | mgga\_x\_r2scan + mgga\_c\_r2scan   | 自定义混合比例                  |
| `PR2SCAN69`                 | mgga\_x\_r2scan + mgga\_c\_r2scan   | 自定义混合比例                  |
| `SOS1-R2SCAN0-DH`           | mgga\_x\_r2scan + mgga\_c\_r2scan   | 自定义混合比例                  |
| `SOS1-R2SCAN-CIDH`          | mgga\_x\_r2scan + mgga\_c\_r2scan   | 自定义混合比例                  |
| `SOS1-R2SCAN-QIDH`          | mgga\_x\_r2scan + mgga\_c\_r2scan   | 自定义混合比例                  |
| `SOS1-R2SCAN0-2`            | mgga\_x\_r2scan + mgga\_c\_r2scan   | 自定义混合比例                  |
:::

[^libxc]: https://libxc.gitlab.io

