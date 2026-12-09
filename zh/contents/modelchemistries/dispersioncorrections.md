(sec:modelchemistries.dispersioncorrections)=
```{index} 色散校正
```
# 色散校正

常规密度泛函理论和 Hartree-Fock 方法的一项主要不足，是缺乏对包括 London 色散在内的长程相关效应的描述。London 色散是范德华相互作用中的吸引成分。尽管这种相互作用较弱，在许多情况下，准确描述它却至关重要，尤其是在研究非共价相互作用和空间上延展的分子时。已有多种成熟的色散校正方案能在很大程度上弥补这一不足。ORCA 提供的选项包括 Grimme 的 D3 {cite}`grimme2010chem, grimme2011comp` 和 D4 {cite}`caldeweyher2017, caldeweyher2019` 校正，以及 VV10 的非局域形式（NL，{cite}`vydrov2010chem, hujo2011chem`）。

:::{admonition} 关于色散校正的几点说明
:class: note

-   色散校正既影响非共价复合物，也影响显著受分子内色散作用支配的构象能和结构。因此，几乎总是建议加入色散校正，有时甚至必须加入。少数不能、不宜或不必使用色散校正的情况见下文。

-   使用小基组（如双 $\zeta$ 基组）的 DFT 计算即使不加色散校正，也常会给出呈吸引性的势能面。但这种吸引来自基组重叠误差（BSSE）；由于物理起源完全不同，BSSE 引入的相互作用能往往与真实的色散相互作用能并不相符。因此，不加色散校正的双 ζ 基组 DFT 计算虽然可能看似定性正确，偶尔甚至优于加入色散校正的双 ζ 基组计算（后者往往高估总吸引作用），仍强烈建议在减小 BSSE 的同时启用色散校正，以正确的物理描述获得正确的结果。减小 BSSE 的方法包括：（1）采用更大的基组；（2）采用均衡校正（{ref}`sec:essentials.counterpoise`）；（3）采用几何均衡校正（见 {ref}`sec:essentials.counterpoise.gcp`）。方法（3）几乎不增加计算成本，包括其解析梯度贡献在内，特别适合大分子的几何优化。在其他情况下，方法（1）或其与方法（2）的组合精度更高，可能更为合适。

-   已包含 VV10 型非局域色散的泛函（通常名称以“-V”结尾）无须也不能再与色散校正联用。MP2、CCSD(T)、CASSCF 和 NEVPT2 等后 HF 方法及多参考方法也是如此。HF 本身则可以加入色散校正。

-   一些泛函，尤其是 Minnesota 系列泛函（如 M06-2X），能描述中程色散，但缺少长程色散。它们对中小体系通常能给出合理的色散能，对大体系则可能略微低估色散作用。由于未经校正的泛函已计入大部分色散，额外校正的重要性远低于 B3LYP 等泛函。一般而言，校正有所裨益，但并非必需。
:::

(sec:modelchemistries.dispersioncorrections.dftd.theory)=
```{index} DFT-D3, DFT-D4
```
## Grimme 的 DFT-D3 和 DFT-D4

DFT-D3 和 DFT-D4 是按原子对（以及原子三元组）计算的色散校正，可加到 KS-DFT 的能量和梯度上 {cite}`grimme2010chem`。在 ORCA 中，D3 支持直至 Pu（Z = 94）的所有元素，D4 则支持直至 Lr（Z = 103）的所有元素。

$$E_{\text{DFT-D}} = E_{\text{KS-DFT}} + E_{\text{disp}}
$$ (eqn:modelchemistries.dispersioncorrections.dftd.theory.edftd)

其中，$E_{\text{disp}}$ 是二体和三体色散能贡献之和，即 $E_{\text{disp} } =E^{(2) }+E^{(3) }$。最重要的是二体项，其长程形式为：

$$E_{\text{disp} } = - \sum_{A < B} \sum_{n=6,8} s_{n} \frac{C_{n}^{AB} }{r_{AB}^{n} }
$$ (eqn:modelchemistries.dispersioncorrections.dftd.theory.twobody)

其中，$C_{n}^{AB}$ 表示原子对 *AB* 的平均（各向同性）$n^{\text{th}}$ 阶色散系数，$r_{AB}$ 为两核之间的距离。$s_{n}$ 是依赖于泛函的缩放因子（见下文）。一般情况下须采用适当的阻尼函数。较新的 D4 模型采用类似的理论，并进一步考虑了原子参考极化率对原子部分电荷的依赖。


(sec:modelchemistries.dispersioncorrections.dftd.theory.damping)=
### 阻尼函数

为避免在 $r_{AB}$ 很小时出现近奇异行为，需要在短距离处对色散贡献施加阻尼。一种选择是采用 Becke 和 Johnson 提出的有理阻尼函数 {cite}`becke2005chem,johnson2005chem,johnson2006chem`：

$$E^{(2) }= - \sum_{A < B} \sum_{n=6,8} s_{n} \frac{C_{n}^{AB} }{r_{AB}^{n} +f(R_{0}^{AB} )^{n} }
$$ (eqn:modelchemistries.dispersioncorrections.dftd.theory.bj)

其中 {cite}`johnson2006chem`

$$R_{0}^{AB} =\sqrt{ \frac{C_{8}^{AB} }{C_{6}^{AB} } }
$$ (eqn:modelchemistries.dispersioncorrections.dftd.theory.r0ab)

且

$$f(R_{0}^{AB} )=a_{1} R_{0}^{AB} +a_{2} .
$$ (eqn:modelchemistries.dispersioncorrections.dftd.theory.fbj)

也可使色散贡献在短程趋于零，如文献 {cite}`grimme2010chem` 所述：

$$E^{(2) }= - \sum_{A < B}  \sum_{n=6,8} s_{n} \frac{C_{n}^{AB} }{r_{AB}^{n} }f_{d,n} (r_{AB} )
$$ (eqn:modelchemistries.dispersioncorrections.dftd.theory.zero)

其中

$$f_{d,n} =\frac{1}{1+6(\frac{r_{AB} }{s_{r,n} R_{0}^{AB} })^{-\alpha_{n} } }
$$ (eqn:modelchemistries.dispersioncorrections.dftd.theory.fzero)

这种阻尼形式所用的 $R_{0}^{AB}$ 取自文献 {cite}`grimme2010chem`。关于可用阻尼函数的更多说明见文献 {cite}`grimme2011comp`。

(sec:modelchemistries.dispersioncorrections.dftd.theory.atm)=
### 三体项

三体色散贡献可按下式计算：

$$E^{(3) }= - \sum_{A < B < C} \frac{C_{9}^{ABC} (3\cos{\theta_{a} } \cos{\theta_{b} } \cos{\theta_{c} } +1) }{(r_{AB} r_{BC} r_{CA} )^{3} } f_{d,(3) }(\overline{r}_{ABC})
$$ (eqn:modelchemistries.dispersioncorrections.dftd.theory.abc)

其中，$\theta_{a}$、$\theta_{b}$ 和 $\theta_{c}$ 是以 $r_{AB}$、$r_{BC}$ 和 $r_{CA}$ 为边长的三角形的内角。$C_{9}$ 系数近似为

$$C_{9}^{ABC} \approx -\sqrt{ C_{6}^{AB} C_{6}^{AC} C_{6}^{BC} }
$$ (eqn:modelchemistries.dispersioncorrections.dftd.theory.c9abc)

对中等大小的分子，三体项的影响较小，其阻尼方式见式 {eq}`eqn:modelchemistries.dispersioncorrections.dftd.theory.abc`。阻尼函数 $f_{d,(3) }(\overline{r}_{ABC})$ 与式 {eq}`eqn:modelchemistries.dispersioncorrections.dftd.theory.fzero` 的形式类似，其中 $\overline{r}_{ABC}$ 为 $r_{AB}$、$r_{BC}$ 和 $r_{CA}$ 的几何平均值。三体项可与两种形式的 $E^{(2) }$ 项配合使用，但三体项本身始终采用零阻尼方案计算。对于超分子体系的热化学性质，加入三体校正可得到相当准确的结果 {cite}`grimme2012chemeurj`。D4 默认包含三体项。

(sec:modelchemistries.dispersioncorrections.dftd.basicusage)=
### 基本用法

关键词 `!D3` 启用 D3 校正，并自动采用默认的 Becke-Johnson 阻尼，因此等价于 `!D3BJ`。零阻尼方案可用 `!D3ZERO` 启用。一般推荐 Becke-Johnson 方案。

```orca
!PBE D3
```

可通过关键词 `!ABC` 启用三体项。

```orca
!PBE D3 ABC
```

:::{note}
并非每种方法都针对所有阻尼选项进行了参数化。例如，Hartree-Fock（HF）仅针对 BJ 阻尼进行了参数化，而 M06 仅针对零阻尼进行了参数化。
:::

用关键词 `!D4` 可启用较新且通常推荐的 D4 校正。D4 默认采用 Becke-Johnson 阻尼并包含三体项。

```orca
!PBE D4
```

也可在输入的 `%method` 块中指定 D4 校正：

```orca
! PBE def2-TZVP

%method
  DFTDOpt     5     # 5 = D4; 4 = D3(BJ)
end
```

(sec:modelchemistries.dispersioncorrections.dftd.customparams)=
### 自定义参数

如果某个泛函的参数已知，但 ORCA 尚未内置，可通过 `%method` 块手动指定。

:::{warning}
一般不建议使用自定义参数；采用时须自行判断其适用性。部分可用 D3 参数列在 [Grimme 课题组网站](https://www.chemie.uni-bonn.de/grimme/de/software/dft-d3)。
:::

:::{important} GGA 和杂化泛函应仅使用 $s_{6}
=1.0$，以确保正确的渐近行为。双杂化泛函已计入部分色散相互作用，因此应采用 $s_{6} < 1.0$。
:::

对采用 Becke-Johnson 阻尼的 D3，可调整 $s_6$、$a_1$、$s_8$ 和 $a_2$ 参数：


```orca
!B2PLYP D3

%method
  D3S6 0.6400
  D3S8 0.9147
  D3A1 0.3065
  D3A2 5.0570
end
```

对 D4，还可调整三体项的 $s_9$ 参数。

```orca
!B2PLYP D4

%method
  D4S6 0.6400
  D4S8 1.1689
  D4A1 0.4415
  D4A2 4.7311
  D4S9 1.0000
end
```

对零阻尼 D3，可调整 $s_6$、$rs_6$、$s_8$ 和 $\alpha_{6}$ 参数。

```orca
!BLYP D3ZERO

%method
  D3S6     1.000
  D3RS6    1.094
  D3S8     1.682
  D3alpha6 14
end
```

对某些泛函，还提供了专为 def2-TZVPP 三重 ζ 基组优化的参数。这组选项仅适用于零阻尼，可用关键词 `!D3ZERO D3TZ` 调用。文献 {cite}`grimme2010chem` 补充材料中的初步结果表明，所得结果仅略逊于使用默认参数和四重 ζ 基组的结果。今后将其用于大规模计算前，应仔细测试。

(sec:modelchemistries.dispersioncorrections.dftd.example)=
### 示例

第一个示例采用 DFT-D4 色散校正。

```orcainput
!PBE def2-TZVP D4

*XYZ 0 1
  C     0.000000     0.000000     0.000000
  O     0.000000     0.000000     1.400000
  O     0.000000     0.000000    -1.400000
*
```

ORCA 输出中的 D4 色散校正部分如下：

```orca
-------------------------------------------------------------------------------
                          DFT DISPERSION CORRECTION                            
                                                                               
                                DFTD4 V3.4.0                                   
-------------------------------------------------------------------------------
The PBE functional is recognized
Active option DFTDOPT                   ...         5   

-------------------------   ----------------
Dispersion correction           -0.000936618
-------------------------   ----------------


-------------------------   --------------------
FINAL SINGLE POINT ENERGY      -188.360452990031
-------------------------   --------------------

```

总色散能 $E_{\text{disp} }$ 列在 `Dispersion correction` 项下，并自动计入最终单点能。如前所述，各参数均可手动调整。

```orcainput
!PBE def2-TZVP D4

%method
  D4S6 1.0
  D4A1 0.4289
  D4S8 0.7875
  D4A2 4.4407
  D4S9 0.9000
end

*XYZ 0 1
  C     0.000000     0.000000     0.000000
  O     0.000000     0.000000     1.400000
  O     0.000000     0.000000    -1.400000
*
```

这样得到的输出与上例相同，但会额外提示检测到了用户指定的参数：

```orca
A user input s6-coefficient scaling factor has been recognized
A user input a1-coefficient scaling factor has been recognized
A user input s8-coefficient scaling factor has been recognized
A user input a2-coefficient scaling factor has been recognized
A user input s9-coefficient scaling factor has been recognized
```

(sec:modelchemistries.dispersioncorrections.dftd.keywords)=
### 关键词

:::{tabularcolumns} \Y{0.32}\Y{0.68}
:::
(tab:modelchemistries.dispersioncorrections.dftd.keywords.simple)=
:::{flat-table} DFT-D 校正的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `D2`
  - 启用 D2 校正

* - `D3`
  - 启用带 BJ 阻尼的 D3 校正（D3(BJ)）

* - `D3BJ`
  - 启用带 BJ 阻尼的 D3 校正（D3(BJ)）

* - `D3ZERO`
  - 启用零阻尼 D3 校正（D3(0)）

* - `D30`
  - 启用零阻尼 D3 校正（D3(0)），等价于 `D3ZERO`

* - `D3TZ`
  - 使用针对三重 $\zeta$ 基组的专用 D3 参数（仅与 `D3ZERO` 联用）

* - `D4`
  - 启用 D4 校正（包含 BJ 阻尼和 ATM 项）

* - `ABC`
  - 启用三体项

* - `ATM`
  - 启用三体项，等价于 `ABC`

* - `NoVDW`
  - 关闭 DFT-D 色散校正

:::

:::{tabularcolumns} \Y{0.26}\Y{0.20}\Y{0.54}
:::
(tab:modelchemistries.dispersioncorrections.dftd.keywords.block)=
:::{flat-table} DFT-D 校正的 `%method` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `DFTDOpt`
  - `1`
  - 启用原始 D 校正 {cite}`GrimmeVDW04`（已弃用）

* - 
  - `2`
  - 启用 D2 校正（已弃用）

* - 
  - `3`
  - 启用 D3ZERO 校正

* - 
  - `4`
  - 启用 D3BJ 校正

* - 
  - `5`
  - 启用 D4 校正

* - `D3S6`
  - `<real>`
  - 设置D3 的 $s_6$ 参数

* - `D3S8`
  - `<real>`
  - 设置D3 的 $s_8$ 参数

* - `D3A1`
  - `<real>`
  - 设置D3 的 $a_1$ 参数

* - `D3A2`
  - `<real>`
  - 设置D3 的 $a_2$ 参数

* - `D3RS6`
  - `<real>`
  - 设置零阻尼 的 $rs_6$ 参数

* - `D3Alpha6`
  - `<real>`
  - 设置零阻尼 的 $\alpha_{6}$ 参数

* - `D4S6`
  - `<real>`
  - 设置D4 的 $s_6$ 参数

* - `D4S8`
  - `<real>`
  - 设置D4 的 $s_8$ 参数

* - `D4A1`
  - `<real>`
  - 设置D4 的 $a_1$ 参数

* - `D4A2`
  - `<real>`
  - 设置D4 的 $a_2$ 参数

* - `D4S9`
  - `<real>`
  - 设置 D4 中 ABC 项的 $s_9$ 参数

* - `DFTDScaleC6`
  - `<real>`
  - 指定 C6 缩放系数

:::

(sec:modelchemistries.dispersioncorrections.dftd.params)=
### 可用参数

:::{tabularcolumns} \Y{0.36}\Y{0.13}\Y{0.13}\Y{0.13}\Y{0.13}\Y{0.12}
:::
(tab:modelchemistries.dispersioncorrections.dftd.params.d4)=
:::{flat-table} 不同泛函使用的 DFT-D4（`!D4`）参数
:header-rows: 1
:class: footnotesize

* - 泛函
  - $s_{6}$
  - $s_{8}$
  - $a_{1}$
  - $a_{2}$
  - $s_{9}$

* - HF
  - 1.0000
  - 1.61679827
  - 0.44959224
  - 3.35743605
  - 1.0000

* - BLYP
  - 1.0000
  - 2.34076671
  - 0.44488865
  - 4.09330090
  - 1.0000

* - BPBE
  - 1.0000
  - 3.64405246
  - 0.52905620
  - 4.11311891
  - 1.0000

* - BP86
  - 1.0000
  - 3.35497927
  - 0.43645861
  - 4.92406854
  - 1.0000

* - BPW91
  - 1.0000
  - 3.24571506
  - 0.50050454
  - 4.12346483
  - 1.0000

* - GLYP
  - 1.0000
  - 4.23798924
  - 0.38426465
  - 4.38412863
  - 1.0000

* - LB94
  - 1.0000
  - 2.59538499
  - 0.42088944
  - 3.28193223
  - 1.0000

* - mPWLYP
  - 1.0000
  - 1.25842942
  - 0.25773894
  - 5.02319542
  - 1.0000

* - mPWPW
  - 1.0000
  - 1.82596836
  - 0.34526745
  - 4.84620734
  - 1.0000

* - OLYP
  - 1.0000
  - 2.74836820
  - 0.60184498
  - 2.53292167
  - 1.0000

* - OPBE
  - 1.0000
  - 3.06917417
  - 0.68267534
  - 2.22849018
  - 1.0000

* - PBE
  - 1.0000
  - 0.95948085
  - 0.38574991
  - 4.80688534
  - 1.0000

* - RPBE
  - 1.0000
  - 1.31183787
  - 0.46169493
  - 3.15711757
  - 1.0000

* - REVPBE
  - 1.0000
  - 1.74676530
  - 0.53634900
  - 3.07261485
  - 1.0000

* - PW86PBE
  - 1.0000
  - 1.21362856
  - 0.40510366
  - 4.66737724
  - 1.0000

* - RPW86PBE
  - 1.0000
  - 1.12624034
  - 0.38151218
  - 4.75480472
  - 1.0000

* - PW91
  - 1.0000
  - 0.77283111
  - 0.39581542
  - 4.93405761
  - 1.0000

* - PW91P86
  - 1.0000
  - 0.32801227
  - 0.35874687
  - 6.05861168
  - 1.0000

* - XLYP
  - 1.0000
  - 1.62972054
  - 0.11268673
  - 5.40786417
  - 1.0000

* - B97BECKE
  - 1.0000
  - 0.87854260
  - 0.29319126
  - 4.51647719
  - 1.0000

* - TPSS
  - 1.0000
  - 1.76596355
  - 0.42822303
  - 4.54257102
  - 1.0000

* - revTPSS
  - 1.0000
  - 1.53089454
  - 0.44880597
  - 4.64042317
  - 1.0000

* - SCAN
  - 1.0000
  - 1.46126056
  - 0.62930855
  - 6.31284039
  - 1.0000

* - B1LYP
  - 1.0000
  - 1.98553711
  - 0.39309040
  - 4.55465145
  - 1.0000

* - B3LYP
  - 1.0000
  - 2.02929367
  - 0.40868035
  - 4.53807137
  - 1.0000

* - BHANDHLYP
  - 1.0000
  - 1.65281646
  - 0.27263660
  - 5.48634586
  - 1.0000

* - B1P
  - 1.0000
  - 3.36115015
  - 0.48665293
  - 5.05219572
  - 1.0000

* - B3P86
  - 1.0000
  - 3.08822155
  - 0.47324238
  - 4.98682134
  - 1.0000

* - B1PW91
  - 1.0000
  - 3.02227550
  - 0.47396846
  - 4.49845309
  - 1.0000

* - B3PW91
  - 1.0000
  - 2.88364295
  - 0.46990860
  - 4.51641422
  - 1.0000

* - O3LYP
  - 1.0000
  - 1.75762508
  - 0.10348980
  - 6.16233282
  - 1.0000

* - REVPBE0
  - 1.0000
  - 1.57185414
  - 0.38705966
  - 4.11028876
  - 1.0000

* - REVPBE38
  - 1.0000
  - 1.66597472
  - 0.39476833
  - 4.39026628
  - 1.0000

* - PBE0
  - 1.0000
  - 1.20065498
  - 0.40085597
  - 5.02928789
  - 1.0000

* - PWP1
  - 1.0000
  - 0.60492565
  - 0.46855837
  - 5.76921413
  - 1.0000

* - PW1PW
  - 1.0000
  - 0.96850170
  - 0.42427511
  - 5.02060636
  - 1.0000

* - mPW1PW
  - 1.0000
  - 1.80841716
  - 0.42961819
  - 4.68892341
  - 1.0000

* - mPW1LYP
  - 1.0000
  - 1.15591153
  - 0.25603493
  - 5.32083895
  - 1.0000

* - PW6B95
  - 1.0000
  - -0.31926054
  - 0.04142919
  - 5.84655608
  - 1.0000

* - TPSSh
  - 1.0000
  - 1.85897750
  - 0.44286966
  - 4.60230534
  - 1.0000

* - TPSS0
  - 1.0000
  - 1.62438102
  - 0.40329022
  - 4.80537871
  - 1.0000

* - X3LYP
  - 1.0000
  - 1.54701429
  - 0.20318443
  - 5.61852648
  - 1.0000

* - M06L
  - 1.0000
  - 0.59493760
  - 0.71422359
  - 6.35314182
  - 1.0000

* - M06
  - 1.0000
  - 0.16366729
  - 0.53456413
  - 6.06192174
  - 1.0000

* - wB97
  - 1.0000
  - 6.55792598
  - 0.76666802
  - 8.36027334
  - 1.0000

* - wB97X
  - 1.0000
  - -0.07519516
  - 0.45094893
  - 6.78425255
  - 1.0000

* - B97M-D4
  - 1.0000
  - 0.66330000
  - 0.42880000
  - 3.99350000
  - 1.0000

* - CAM-B3LYP
  - 1.0000
  - 1.66041301
  - 0.40267156
  - 5.17432195
  - 1.0000

* - LC-BLYP
  - 1.0000
  - 1.60344180
  - 0.45769839
  - 7.86924893
  - 1.0000

* - B2PLYP
  - 0.6400
  - 1.16888646
  - 0.44154604
  - 4.73114642
  - 1.0000

* - B2GP-PLYP
  - 0.5600
  - 0.94633372
  - 0.42907301
  - 5.18802602
  - 1.0000

* - mPW2PLYP
  - 0.7500
  - 0.45788846
  - 0.42997704
  - 5.07650682
  - 1.0000

* - PWPB95
  - 0.8200
  - -0.34639127
  - 0.41080636
  - 3.83878274
  - 1.0000

* - B97-D
  - 1.0000
  - 1.69460052
  - 0.28904684
  - 4.13407323
  - 1.0000

* - RSCAN
  - 1.0000
  - 0.87728975
  - 0.49116966
  - 5.75859346
  - 1.0000

* - r2SCAN
  - 1.0000
  - 0.60187490
  - 0.51559235
  - 5.77342911
  - 1.0000

* - r2SCANh
  - 1.0000
  - 0.83240000
  - 0.49440000
  - 5.90190000
  - 1.0000

* - r2SCAN0
  - 1.0000
  - 0.89920000
  - 0.47780000
  - 5.87790000
  - 1.0000

* - r2SCAN50
  - 1.0000
  - 1.04710000
  - 0.45740000
  - 5.89690000
  - 1.0000

* - wB97X-D4rev
  - 1.0000
  - 0.44850000
  - 0.33060000
  - 4.27900000
  - 1.0000

* - wB97M-D4rev
  - 1.0000
  - 0.84200000
  - 0.35900000
  - 4.66800000
  - 1.0000

* - wR2SCAN
  - 1.0000
  - 1.00000000
  - 0.38340000
  - 5.78890000
  - 1.0000

* - r2SCAN0-DH
  - 0.9424
  - 0.38560000
  - 0.42710000
  - 5.85650000
  - 1.0000

* - r2SCAN-CIDH
  - 0.8666
  - 0.53360000
  - 0.41710000
  - 5.91250000
  - 1.0000

* - r2SCAN-QIDH
  - 0.7867
  - 0.29550000
  - 0.40010000
  - 5.83000000
  - 1.0000

* - r2SCAN0-2
  - 0.7386
  - 0.00000000
  - 0.40300000
  - 5.51420000
  - 1.0000

* - Pr2SCAN50
  - 0.7964
  - 0.34210000
  - 0.46630000
  - 5.79160000
  - 1.0000

* - kPr2SCAN50
  - 0.8402
  - 0.12120000
  - 0.43820000
  - 5.82320000
  - 1.0000

* - wPr2SCAN50
  - 0.8143
  - 0.38420000
  - 0.41350000
  - 5.87730000
  - 1.0000

* - Pr2SCAN69
  - 0.7167
  - 0.00000000
  - 0.46440000
  - 5.25630000
  - 1.0000

* - revDSD-PBEP86/2021
  - 0.5917
  - 0.00000000
  - 0.37100000
  - 4.20140000
  - 1.0000

* - revDOD-PBEP86/2021
  - 0.6158
  - 0.00000000
  - 0.34400000
  - 4.24270000
  - 1.0000

* - LRC-PBE
  - 1.0000
  - 1.17000000
  - 0.37800000
  - 4.81600000
  - 1.0000

:::

:::{tabularcolumns} \Y{0.36}\Y{0.13}\Y{0.13}\Y{0.13}\Y{0.13}\Y{0.12}
:::
(tab:modelchemistries.dispersioncorrections.dftd.params.d3bj)=
:::{flat-table} 不同泛函使用的 DFT-D3(BJ)（`!D3BJ`）参数
:header-rows: 1
:class: footnotesize

* - 泛函
  - $s_{6}$
  - $s_{8}$
  - $a_{1}$
  - $a_{2}$
  - $s_{9}$

* - HF
  - 1.0000
  - 0.91710000
  - 0.33850000
  - 2.88300000
  - 1.0000

* - BP86
  - 1.0000
  - 3.28220000
  - 0.39460000
  - 4.85160000
  - 1.0000

* - BLYP
  - 1.0000
  - 2.69960000
  - 0.42980000
  - 4.23590000
  - 1.0000

* - REVPBE
  - 1.0000
  - 2.35500000
  - 0.52380000
  - 3.50160000
  - 1.0000

* - B97-D
  - 1.0000
  - 2.26090000
  - 0.55450000
  - 3.22970000
  - 1.0000

* - PBE
  - 1.0000
  - 0.78750000
  - 0.42890000
  - 4.44070000
  - 1.0000

* - RPBE
  - 1.0000
  - 0.83180000
  - 0.18200000
  - 4.00940000
  - 1.0000

* - RPW86PBE
  - 1.0000
  - 1.38450000
  - 0.46130000
  - 4.50620000
  - 1.0000

* - B3LYP
  - 1.0000
  - 1.98890000
  - 0.39810000
  - 4.42110000
  - 1.0000

* - BHANDHLYP
  - 1.0000
  - 1.03540000
  - 0.27930000
  - 4.96150000
  - 1.0000

* - TPSS
  - 1.0000
  - 1.94350000
  - 0.45350000
  - 4.47520000
  - 1.0000

* - TPSS0
  - 1.0000
  - 1.25760000
  - 0.37680000
  - 4.58650000
  - 1.0000

* - PBE0
  - 1.0000
  - 1.21770000
  - 0.41450000
  - 4.85930000
  - 1.0000

* - REVPBE38
  - 1.0000
  - 1.47600000
  - 0.43090000
  - 3.94460000
  - 1.0000

* - PW6B95
  - 1.0000
  - 0.72570000
  - 0.20760000
  - 6.37500000
  - 1.0000

* - B2PLYP
  - 0.6400
  - 0.91470000
  - 0.30650000
  - 5.05700000
  - 1.0000

* - mPWLYP
  - 1.0000
  - 2.00770000
  - 0.48310000
  - 4.53230000
  - 1.0000

* - OLYP
  - 1.0000
  - 2.62050000
  - 0.52990000
  - 2.80650000
  - 1.0000

* - BPBE
  - 1.0000
  - 4.07280000
  - 0.45670000
  - 4.39080000
  - 1.0000

* - OPBE
  - 1.0000
  - 3.38160000
  - 0.55120000
  - 2.94440000
  - 1.0000

* - B3PW91
  - 1.0000
  - 2.85240000
  - 0.43120000
  - 4.46930000
  - 1.0000

* - REVPBE0
  - 1.0000
  - 1.75880000
  - 0.46790000
  - 3.76190000
  - 1.0000

* - TPSSh
  - 1.0000
  - 2.23820000
  - 0.45290000
  - 4.65500000
  - 1.0000

* - CAM-B3LYP
  - 1.0000
  - 2.06740000
  - 0.37080000
  - 5.47430000
  - 1.0000

* - B2GP-PLYP
  - 0.5600
  - 0.25970000
  - 0.00000000
  - 6.33320000
  - 1.0000

* - PWPB95
  - 0.8200
  - 0.29040000
  - 0.00000000
  - 7.31410000
  - 1.0000

* - SCAN
  - 1.0000
  - 0.00000000
  - 0.53800000
  - 5.42000000
  - 1.0000

* - RSCAN
  - 1.0000
  - 1.08860000
  - 0.47020000
  - 5.73410000
  - 1.0000

* - R2SCAN
  - 1.0000
  - 0.78980000
  - 0.49480000
  - 5.73080000
  - 1.0000

* - R2SCANh
  - 1.0000
  - 1.12360000
  - 0.47090000
  - 5.91570000
  - 1.0000

* - R2SCAN0
  - 1.0000
  - 1.18460000
  - 0.45340000
  - 5.89720000
  - 1.0000

* - R2SCAN50
  - 1.0000
  - 1.32940000
  - 0.43110000
  - 5.92400000
  - 1.0000

* - WR2SCAN
  - 1.0000
  - 1.00000000
  - 0.38340000
  - 5.78890000
  - 1.0000

* - r2SCAN0-DH
  - 0.9424
  - 0.38560000
  - 0.42710000
  - 5.85650000
  - 1.0000

* - r2SCAN-CIDH
  - 0.8666
  - 0.53360000
  - 0.41710000
  - 5.91250000
  - 1.0000

* - r2SCAN-QIDH
  - 0.7867
  - 0.29550000
  - 0.40010000
  - 5.83000000
  - 1.0000

* - r2SCAN0-2
  - 0.7386
  - 0.00000000
  - 0.40300000
  - 5.51420000
  - 1.0000

* - Pr2SCAN50
  - 0.7964
  - 0.34210000
  - 0.46630000
  - 5.79160000
  - 1.0000

* - kPr2SCAN50
  - 0.8402
  - 0.12120000
  - 0.43820000
  - 5.82320000
  - 1.0000

* - wPr2SCAN50
  - 0.8143
  - 0.38420000
  - 0.41350000
  - 5.87730000
  - 1.0000

* - Pr2SCAN69
  - 0.7167
  - 0.00000000
  - 0.46440000
  - 5.25630000
  - 1.0000

* - revDSD-PBEP86/2021
  - 0.5917
  - 0.00000000
  - 0.37100000
  - 4.20140000
  - 1.0000

* - revDOD-PBEP86/2021
  - 0.6158
  - 0.00000000
  - 0.34400000
  - 4.24270000
  - 1.0000

* - DSD-BLYP
  - 0.5000
  - 0.21300000
  - 0.00000000
  - 6.05200000
  - 1.0000

* - DSD-BLYP/2013
  - 0.5700
  - 0.00000000
  - 0.00000000
  - 5.40000000
  - 1.0000

* - DSD-PBEB95
  - 0.6100
  - 0.00000000
  - 0.00000000
  - 6.20000000
  - 1.0000

* - DSD-PBEP86
  - 0.4180
  - 0.00000000
  - 0.00000000
  - 5.65000000
  - 1.0000

* - DSD-PBEP86/2013
  - 0.4800
  - 0.00000000
  - 0.00000000
  - 5.60000000
  - 1.0000

* - B97M-D3BJ
  - 1.0000
  - 0.13840000
  - -0.07800000
  - 5.59460000
  - 1.0000

* - wB97X-D3BJ
  - 1.0000
  - 0.26410000
  - 0.00000000
  - 5.49590000
  - 1.0000

* - wB97M-D3BJ
  - 1.0000
  - 0.39080000
  - 0.56600000
  - 3.12800000
  - 1.0000

* - wB97X-2
  - 0.5470
  - 0.00000000
  - 3.52000000
  - 7.79500000
  - 1.0000

* - PBE0DH
  - 0.8800
  - 1.08900000
  - 0.00000000
  - 6.38500000
  - 1.0000

* - PBE02
  - 0.5400
  - 0.51500000
  - 0.00000000
  - 8.34500000
  - 1.0000

* - PBE-QIDH
  - 0.6100
  - 0.56600000
  - 0.11400000
  - 7.53800000
  - 1.0000

:::

:::{tabularcolumns} \Y{0.40}\Y{0.20}\Y{0.20}\Y{0.20}\Y{0.12}
:::
(tab:modelchemistries.dispersioncorrections.dftd.params.d3zero)=
:::{flat-table} 不同泛函使用的 DFT-D3(0)（`!D3ZERO`）参数
:header-rows: 1
:class: footnotesize

* - 泛函
  - $s_{6}$
  - $rs_{6}$
  - $s_{8}$
  - $\alpha_{6}$

* - HF
  - 1.0000
  - 1.1580
  - 1.7460
  - 14

* - BLYP
  - 1.0000
  - 1.0940
  - 1.6820
  - 14

* - BP86
  - 1.0000
  - 1.1390
  - 1.6830
  - 14

* - B97-D
  - 1.0000
  - 0.8920
  - 0.9090
  - 14

* - REVPBE
  - 1.0000
  - 0.9230
  - 1.0100
  - 14

* - PBE
  - 1.0000
  - 1.2170
  - 0.7220
  - 14

* - RPBE
  - 1.0000
  - 0.8720
  - 0.5140
  - 14

* - TPSS
  - 1.0000
  - 1.1660
  - 1.1050
  - 14

* - B3LYP
  - 1.0000
  - 1.2610
  - 1.7030
  - 14

* - PBE0
  - 1.0000
  - 1.2870
  - 0.9280
  - 14

* - PW6B95
  - 1.0000
  - 1.5230
  - 0.8620
  - 14

* - TPSS0
  - 1.0000
  - 1.2520
  - 1.2420
  - 14

* - B2PLYP
  - 0.6400
  - 1.4270
  - 1.0220
  - 14

* - B2GP-PLYP
  - 0.5600
  - 1.5860
  - 0.7600
  - 14

* - PWPB95
  - 0.8200
  - 1.5570
  - 0.7050
  - 14

* - mPWLYP
  - 1.0000
  - 1.2390
  - 1.0980
  - 14

* - BPBE
  - 1.0000
  - 1.0870
  - 2.0330
  - 14

* - BHANDHLYP
  - 1.0000
  - 1.3700
  - 1.4420
  - 14

* - TPSSh
  - 1.0000
  - 1.2230
  - 1.2190
  - 14

* - REVPBE0
  - 1.0000
  - 0.9490
  - 0.7920
  - 14

* - REVPBE38
  - 1.0000
  - 1.0210
  - 0.8620
  - 14

* - RPW86PBE
  - 1.0000
  - 1.2240
  - 0.9010
  - 14

* - B3PW91
  - 1.0000
  - 1.1760
  - 1.7750
  - 14

* - M06L
  - 1.0000
  - 1.5810
  - 0.0000
  - 14

* - M06
  - 1.0000
  - 1.3250
  - 0.0000
  - 14

* - M062X
  - 1.0000
  - 1.6190
  - 0.0000
  - 14

* - wB97X-D3
  - 1.0000
  - 1.2810
  - 1.0000
  - 14

* - CAM-B3LYP
  - 1.0000
  - 1.3780
  - 1.2170
  - 14

* - SCAN
  - 1.0000
  - 1.3240
  - 0.0000
  - 14

* - wB97X-2
  - 0.5470
  - 4.7330
  - -0.1090
  - 14

* - PBE0DH
  - 0.8800
  - 1.1280
  - 0.0000
  - 14

* - PBE02
  - 0.5400
  - 1.2430
  - -0.2280
  - 14

* - PBE-QIDH
  - 0.4000
  - 1.1140
  - 0.0540
  - 14

:::

(sec:modelchemistries.dispersioncorrections.nl.theory)=
```{index} DFT-NL, NL
```
## 非局域色散校正（VV10）：DFT-NL

Langreth 和 Lundquist 开创的范德华密度泛函（vdW-DF）为校正 London 色散提供了另一条途径 {cite}`lee2010phys`。这类方法仅利用电子密度就能计入色散相关效应，也可自洽使用，使能量和分子轨道同时得到校正。就建立通用且准确的电子结构方法而言，Vydrov 和 Van Voorhis 的范德华相关泛函 VV10 {cite}`vydrov2010chem` 目前看来最具潜力。

本文将任意密度泛函与 VV10 泛函的非局域部分组合、并采用优化参数 $b$（定义见下文）的方法称为 DFT-NL。文献 {cite}`hujo2011chem` 采用 GMTKN30 数据库 {cite}`goerigk2010chem,goerigk2011chem,goerigk2011phys` 和 S66 测试集 {cite}`resac2011chem` 评估了这些方法的表现。弱氢键的测试见文献 {cite}`hujo2011phys`。

DFT-NL 与 DFT-D3/D4 的表现非常相似，但对于金属体系或电子结构显著改变的过程（如氧化或电离），宜优先选择 NL。近期 Janes 和 Iron 的研究表明，对于 wB97X-V 等泛函，在涉及金属的反应中计入 VV10 相关可得到十分准确的反应势垒 {cite}`iron_evaluating_2019`。

VV10 型泛函的总交换相关（XC）能定义见式 {eq}`eqn:modelchemistries.dispersioncorrections.dftnl.theory.exc-dftnl`。它由常规交换（X）、相关（C）和非局域（NL）三部分组成，其中非局域项主要描述长程色散能：

$$E_{\text{XC} }^{\text{DFT-NL} } = E_{\text{X} }^{\text{(hybrid)GGA} } +E_{\text{C} }^{\text{GGA} }
+E_{\text{C-NL} }^{\text{VV10} }
$$ (eqn:modelchemistries.dispersioncorrections.dftnl.theory.exc-dftnl)

NL 项由以下二重积分给出：

$$E_{\text{C-NL} }^{\text{VV10} }  = \int dr\rho (r)\left[{ \beta
+\frac{1}{2}\mathop \int\nolimits dr'\rho ( { r'}
) \varphi (r,r') } \right]$$ (eqn:modelchemistries.dispersioncorrections.dftnl.theory.ec-vv10)

其中，$\rho$ 为总电子密度，核函数 $\varphi (r,r')$ 和 $\beta$ 定义如下（原子单位）：

$$\varphi \left({ r,r'} \right) = -\frac{3}{2gg'\left({ g+g'} \right)}
$$ (eqn:modelchemistries.dispersioncorrections.dftnl.theory.vv10-phi)
  
$$\beta = \frac{1}{32}\left[{ \frac{3}{b^{2} }} \right]^{3/4}
$$ (eqn:modelchemistries.dispersioncorrections.dftnl.theory.vv10-beta)

其中

$$\begin{aligned}
  g\left( r \right) &= \omega_{0} \left( r \right)R^{2}+\kappa (r) \\ 
  R &= \left|{ r-r'} \right| \\ 
  \omega_{0} \left( r \right) &= \sqrt{ C\left|{ \frac{\nabla \rho (r) }{\rho (r) }} \right|^{4}+\frac{4\pi }{3}\rho (r) } \\ 
  \kappa \left( r \right) &= b\frac{3\pi }{2}\left[{ \frac{\rho (r) }{9\pi } } \right]^{1/6}
\end{aligned}
$$ (eqc:modelchemistries.dispersioncorrections.dftnl.theory.grw0k)

在原始定义中，$\kappa$ 和 $\beta$ 中的短程衰减参数 $b$ 通过非共价相互作用 S22 集 {cite}`jurecka2006phys` 拟合得到（对于 rPW86PBE GGA，$b = 5.9$）。另一参数 $C = 0.0093$ 出现在 $\omega_{0}$ 中，决定长程行为，取原始值。其他 DFT-NL 泛函采用类似方式构建。有关公式推导、物理意义和依据的详细讨论见上述文献。

上述非局域 DFT-NL 交换相关泛函的能量可用两种方式计算：在收敛的 SCF 密度上追加非局域能量，或采用自洽处理。在我们的非自洽 DFT-NL 实现中，第一步先进行自洽 DFT 计算，第二步用所得优化电子密度计算非局域部分的能量。自洽方案则在完整的 DFT + VV10 交换相关势下优化轨道和密度。
大量测试计算表明，常规能量计算很少需要自洽处理。与常规交换相关泛函一样，式 {eq}`eqn:modelchemistries.dispersioncorrections.dftnl.theory.ec-vv10` 中的二重积分需要用积分网格求值。该网格的构建方式与 ORCA 的常规网格相似，见 {ref}`sec:essentials.numericalintegration`。

(sec:modelchemistries.dispersioncorrections.nl.basicusage)=
### 基本用法

可用 `!NL` 关键词启用非自洽 NL 校正。

```orca
!B3LYP NL
```
自洽形式可用 `!SCNL` 启用。

```orca
!B3LYP SCNL
```

当前版本的 ORCA 为多种泛函及 HF 提供了 NL 参数：


:::{tabularcolumns} \Y{0.48}\Y{0.16}\Y{0.16}\Y{0.20}
:::
(tab:modelchemistries.dispersioncorrections.nl.params)=
:::{flat-table} 提供 NL 参数的方法。未列出数值时采用默认参数。
:header-rows: 1
:class: footnotesize

* - 方法
  - $b$
  - $C$
  - $NLScal$

* - **Hartree-Fock**
  - 
  - 
  - 

* - `HF`
  - 3.9
  - 
  - 

* - **(meta-)GGA**
  - 
  - 
  - 

* - `BLYP`
  - 4.0
  - 
  - 

* - `BP86`
  - 4.4
  - 
  - 

* - `PBE`
  - 6.4
  - 
  - 

* - `REVPBE`
  - 3.7
  - 
  - 

* - `RPBE`
  - 4.0
  - 
  - 

* - `RPW86PBE`
  - 5.9
  - 
  - 

* - `SCANfunc`
  - 6.4
  - 
  - 

* - `RSCAN`
  - 10.8
  - 
  - 

* - `R2SCAN`
  - 12.3
  - 
  - 

* - `TPSS`
  - 5.0
  - 
  - 

* - `B97M-V`
  - 6.0
  - 0.01
  - 

* - **杂化泛函**
  - 
  - 
  - 

* - `B3LYP`
  - 4.8
  - 
  - 

* - `B3LYP/G`
  - 4.8
  - 
  - 

* - `B3P86`
  - 5.3
  - 
  - 

* - `B3PW91`
  - 4.5
  - 
  - 

* - `mPW1PW`
  - 5.3
  - 
  - 

* - `PBE0`
  - 6.9
  - 
  - 

* - `PW1PW`
  - 7.7
  - 
  - 

* - `PW6B95`
  - 9.0
  - 
  - 

* - `REVPBE0`
  - 4.3
  - 
  - 

* - `REVPBE38`
  - 4.7
  - 
  - 

* - `TPSSh`
  - 5.2
  - 
  - 

* - `TPSS0`
  - 5.5
  - 
  - 

* - `R2SCANh` (see {cite}`bursch_r2scanhybrids_2022`)
  - 11.9
  - 
  - 

* - `R2SCAN0` (see {cite}`bursch_r2scanhybrids_2022`)
  - 11.4
  - 
  - 

* - `R2SCAN50` (see {cite}`bursch_r2scanhybrids_2022`)
  - 10.8
  - 
  - 

* - **长程分离杂化泛函**
  - 
  - 
  - 

* - `LRC-PBE`
  - 6.4
  - 
  - 

* - `WR2SCAN` (see {cite}`Wittmann2023`)
  - 9.2612
  - 
  - 

* - `WB97X-V`
  - 6.0
  - 0.01
  - 

* - `WB97M-V`
  - 6.0
  - 0.01
  - 

* - **双杂化泛函**
  - 
  - 
  - 

* - `B2PLYP` (see {cite}`arago_nonlocal_2013`)
  - 7.8
  - 
  - 

* - `DSD-BLYP` (see {cite}`yu_spin-component-scaled_2014`)
  - 12.0
  - 
  - 

* - `DSD-PBEP86` (see {cite}`yu_spin-component-scaled_2014`)
  - 14.2
  - 
  - 

* - `DSD-BLYP/2013`
  - 12.0
  - 
  - 

* - `DSD-PBEP86/2013`
  - 14.2
  - 
  - 

* - `PWPB95` (see {cite}`yu_spin-component-scaled_2014`)
  - 11.1
  - 
  - 

* - `PR2SCAN50` (see {cite}`Wittmann2023`)
  - 10.9207
  - 
  - 0.75

* - `KPR2SCAN50` (see {cite}`Wittmann2023`)
  - 10.6723
  - 
  - 0.70

* - `PR2SCAN69` (see {cite}`Wittmann2023`)
  - 9.0691
  - 
  - 0.5556

* - **长程分离双杂化泛函**
  - 
  - 
  - 

* - `WPR2SCAN50` (see {cite}`Wittmann2023`)
  - 9.4149
  - 
  - 0.65

* - `WB97M(2)`
  - 10.0
  - 0.01
  - 0.65904

:::

:::{important}
Head-Gordon 的 $\omega$B97X-V{cite}`headgordon2014wB97XV`、B97M-V {cite}`headgordon2015B97MV` 和 $\omega$B97M-V{cite}`headgordon2016wB97MV` 是经过专门拟合的泛函，采用非局域 VV10 核描述 London 色散效应。它们默认使用非自洽 NL 校正，无须额外指定 NL 关键词。若要自洽处理，可用 `!SCNL` 关键词。
:::

:::{admonition} 关于 ORCA 中 NL 校正的几点说明

* Hartree-Fock 方法不支持自洽 NL 计算。

* 支持解析梯度，因此可进行几何优化并计算数值振动频率。

* 尚不支持 TD-DFT 计算。

* 尚不支持需要 NL 泛函二阶导数的计算。在 CP-SCF 方程中处理实微扰时需要这些导数，例如计算解析 Hessian 矩阵、偶极极化率及双杂化泛函梯度时。

* 支持纯虚微扰，例如 NMR 屏蔽和 EPR g 张量（两者也均支持 GIAO），以及超精细耦合。
:::

(sec:modelchemistries.dispersioncorrections.nl.customparams)=
### 自定义参数

对于 NL，可通过 `%method` 块调整 $b$、$C$ 及 NL 相关能项的全局缩放参数。对于双杂化泛函等已部分计入长程相关的方法，应使用全局缩放参数 `NLScal` 缩放 NL 校正。

```orca
!B3LYP NL

%method
  NLb    5.0
  NLC    0.0083
  NLScal 1.0
end
```

:::{Note}
为改善较大体系的计算量标度，程序引入了距离截断，由 `%method` 块中的 `VdWDistTCut` 标志控制。默认值为 10 Å：距离超过 10 Å 的两个网格点之间不通过 VV10 势产生相关作用。此取值已很保守，对最终能量几乎没有影响，有需要时可修改。
:::

(sec:modelchemistries.dispersioncorrections.nl.example)=
### 示例

以下以氩二聚体为例，采用 def2-TZVP 基组及 B3LYP 杂化泛函，计算核间距为 3.76 Å 时的能量。此处选用非自洽的 DFT-NL 色散校正。

```orcainput
!B3LYP NL def2-TZVP

*XYZ 0 1
  Ar  0.0 0.0 0.0
  Ar  0.0 0.0 3.76
*
```

本例的 DFT-NL 输出如下：

```orca
-------------------------------------------------------------------------------
                    post-SCF DFT-NL dispersion correction                      
-------------------------------------------------------------------------------

SCF Energy:    -1054.960511496 
NL    Energy:      0.209449910 
SC+NL Energy:  -1054.751061586 
NL done in  :              0.7 sec
-------------------------------------------------------------------------------

[...]

----------------
TOTAL SCF ENERGY
----------------

[...]

DFT components:
N(Alpha)           :       17.999996328440 electrons
N(Beta)            :       17.999996328440 electrons
N(Total)           :       35.999992656880 electrons
E(X)               :      -47.880920358714 Eh       
E(C)               :       -1.761923687962 Eh       
NL Energy, E(C,NL) :        0.209449910227 Eh       
E(XC)              :      -49.433394136450 Eh
```

输出列出 B3LYP 总能量（`SCF Energy`）、非局域贡献（`NL Energy`）及两者之和（`SC+NL Energy`），最后一项即最终总能量。在 `DFT components` 部分，非局域贡献单独列出（`NL Energy, E(C,NL)`），以便与 `!SCNL` 的输出保持一致。

(sec:modelchemistries.dispersioncorrections.nl.keywords)=
### 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:modelchemistries.dispersioncorrections.nl.keywords.simple)=
:::{flat-table} NL 校正的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `NL`
  - 启用非自洽 NL 校正

* - `SCNL`
  - 启用自洽 NL 校正

:::

:::{tabularcolumns} \Y{0.28}\Y{0.22}\Y{0.50}
:::
(tab:modelchemistries.dispersioncorrections.nl.keywords.block)=
:::{flat-table} NL 校正的 `%method` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `NLB`
  - `<real>`
  - 设置NL 的 $b$ 参数

* - `NLC`
  - `<real>`
  - 设置NL 的 $C$ 参数

* - `NLScal`
  - `<real>`
  - 设置 NL 的全局缩放参数

* - `VdWDistTCut`
  - `<real>`
  - 设置 NL 相关作用的截断距离

:::
