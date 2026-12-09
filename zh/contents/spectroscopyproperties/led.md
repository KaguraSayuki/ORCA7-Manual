```{index} 局域能量分解（LED）
```

(sec:spectroscopyproperties.led)=
# 局域能量分解

DLPNO-CCSD(T) 方法可给出非常准确的相对能量，并成功预测许多化学现象。为了便于解释耦合簇计算结果，我们发展了局域能量分解（LED）分析方法 {cite}`wolfgang2016led,altun2018open,10.1002/wcms.1442`，可将 DLPNO-CCSD(T) 总能量（包括参考能量）划分为具有明确物理意义的分项。LED 的实际使用指南见 {numref}`sec:spectroscopyproperties.led.cs` 和 {numref}`sec:spectroscopyproperties.led.example`。

这一方案的应用实例见文献 {cite}`led2017, lu2018formation, lu2019london, ghafarian2019physical, doi:10.1021/jacs.9b13725, Beck2021`。

需要强调的是，只有总能量是可观测量，其分解方式在一定程度上具有任意性。尽管如此，我们认为 LED 分析具有合理的物理依据，分解思路清晰，使用方便，而且与 DLPNO-CCSD(T) 计算本身相比，额外的计算开销通常可以忽略。自 ORCA 4.1 起，LED 既可用于闭壳层计算，也可用于开壳层计算。程序还实现了并行化，并提高了效率。

LED 对分子间相互作用的强弱不作假设，因此在整个势能面上均保持有效且自洽。其他一些方案，例如常用的对称适应微扰理论，本质上属于微扰方法，因而最适合处理弱相互作用体系。

LED 分析的基本思想很简单。在局域相关方法中，占据轨道经过局域化，容易归属于分子中预先定义的片段。相关能也可作类似划分，因为每项对相关能都对应于一对占据轨道。这样，相关能和参考能都可以分解为片段内贡献和片段间贡献。片段由用户定义，数目不限。如果定义的片段多于 2 个，程序会逐对输出片段间相互作用。

LED 的一项重要功能是区分 DLPNO-CCSD(T) 相关能中的色散部分和非色散部分。其依据是，每项 CCSD 对相关能都可写为一对占据轨道向虚空间的各个双激发贡献之和。在 DLPNO-CCSD(T) 中，虚空间由基本上呈局域分布的成对自然轨道（PNO）张成，因此可以按照占据轨道和虚轨道所在的位置，对双激发分类，从而分解全部相关能。对于任意两个片段，将与不同片段上瞬时局域偶极之间相互作用相对应的所有激发贡献相加，所得结果即为 LED 框架中这两个片段间的“London 色散”吸引。

对于由两个片段组成的体系，可以构成相互作用超分子的各片段在几何结构和电子结构上均充分弛豫的状态为参考。相对于这一参考态，片段间的结合能可写为：

$$\begin{aligned}
\Delta E = &  \Delta E_{geo - prep}^{} \\
           &+ \Delta E_{el-prep}^{ref.} + E_{elstat}^{ref.} + E_{exch}^{ref.}\\
           &+ \Delta E^{C-CCSD}_{non-dispersion} + E^{C-CCSD}_{dispersion}\\
           &+ \Delta E^{C-(T) }_{int} \end{aligned}$$ (eqn:spectroscopyproperties.led.led1)

其中，$\Delta E_{geo-prep}$ 是使各片段从各自的平衡构型变形至相互作用时的几何构型所需的能量（在其他能量分解方案中也称为“应变能”）。$\Delta E_{el-prep}^{ref.}$ 为电子准备能，即使各片段达到最有利于相互作用的电子结构所需的能量。$E_{exch}^{ref.}$ 是片段间交换相互作用（在本方法中始终有利于结合）；$E_{elstat}^{ref.}$ 是各片段变形后的电子云之间的静电相互作用能。上述各项之和在闭壳层情形下给出 Hartree-Fock 能量，在开壳层情形下给出 QRO 行列式的能量。最后，相关能分为色散贡献 $E^{C-CCSD}_{dispersion}$、非色散贡献 $\Delta E^{C-CCSD}_{non-dispersion}$ 以及三激发校正对相互作用能的贡献 $\Delta E^{C-(T) }_{int}$。

$E^{C-CCSD}_{dispersion}$ 包含上述强电子对的 London 色散贡献，以及弱电子对的片段间分量，后者本质上也属于色散。非色散相关项 $\Delta E^{C-CCSD}_{non-dispersion}$ 用于修正参考能量中已近似计入的结合能贡献，例如抵消 HF 方法典型的过度极化。该项包含强电子对的电荷转移激发贡献 $E_{C-SP}^{CT(X\rightarrow Y) } + E_{C-SP}^{CT(X\leftarrow Y) }$，即所有不能保持各片段电荷不变的双激发贡献之和。此外，非色散项还包含强电子对（$\Delta E_{el-prep}^{C-SP}$）和弱电子对（$\Delta E_{el-prep}^{C-WP}$）的电子准备能。最后，$\Delta E^{C-(T) }_{int}$ 表示三激发校正对片段间相互作用能的贡献。在 LED 方案中，此项还可进一步分解为片段内和片段间分量。例如，可据此估算三激发校正对 London 色散的贡献，见文献 {cite}`lu2018formation`。

局域能量分解（LED）分析 {cite}`wolfgang2016led,altun2018open,10.1002/wcms.1442` 将 DLPNO-CCSD(T) 能量分解为具有明确物理意义的各项，从而揭示分子间相互作用的本质。例如，该方法可分解两个相互作用片段之间的 DLPNO-CCSD(T) 相互作用能，详见 {numref}`sec:spectroscopyproperties.led`。关于本方案与其他相互作用能分解方法的比较，见文献 {cite}`10.1002/qua.26339, altun2018local, altun2018therole`。

(sec:spectroscopyproperties.led.cs)=
## 闭壳层 LED

LED 分别分解 DLPNO-CCSD(T) 能量的参考（Hartree-Fock）部分和相关部分。参考能量分解默认采用 RI-JK 近似。**此外还提供 RIJCOSX 版本，其效率更高，对大体系的计算量随体系规模增长得也慢得多，详见 {numref}`sec:spectroscopyproperties.led.features` 和文献 {cite}`10.1002/qua.26339`。**

:::{note}
对于弱相互作用体系，通常建议使用 `!TightPNO` 设置。
:::

(sec:spectroscopyproperties.led.cs.basicusage)=
### 基本用法

在 ORCA 中，只需定义[片段](#sec:essentials.fragmentation)，并在简单输入行中指定 `!LED` 关键词，即可进行这一分解。

```orca
dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk LED
```

(sec:spectroscopyproperties.led.cs.example)=
### 示例

例如，要在 LED 框架下分析 H$_2$O 与卡宾 CH$_2$ 在 PBE0-D3/def2-TZVP 优化几何构型下的相互作用，可使用如下输入：

```orcainput
! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO LED

*xyz 0 1
  C(1)      0.16044643459993      0.10093183177121      0.22603351276210
  H(1)      1.04516129053973     -0.06834886965353     -0.41865951747519
  H(1)     -0.12579332868173      1.14737893892114      0.00305818518771
  O(2)     -1.48285705560792     -1.31933824653169      2.29891474420047
  H(2)     -0.91417368674145     -0.93085192992263      1.60917234463506
  H(2)     -1.15648922489703     -2.21246650333085      2.42094328175662
*
```

对应输出如下。DLPNO-CCSD(T) 能量的各项分量分布在输出的不同位置：

```orca
E(0)                                       ...   -114.913309038
E(CORR)(corrected)                         ...     -0.350582526 
Triples Correction (T)                     ...     -0.006098691
E(CCSD(T))                                 ...   -115.269990255
``` 

LED 输出的开头给出片段信息，以及局域化分子轨道与片段的归属关系。

```orca
 ===========================================================
         LOCAL ENERGY DECOMPOSITION FOR DLPNO-CC METHODS
 ===========================================================

Maximum Iterations for the Localization .. 600
Tolerance for the Localization          ..  1.00e-06
Number of fragments = 2
Fragment  1:  0 1 2
Fragment  2:  3 4 5

Populations of internal orbitals onto Fragments:
   0:      1.000    0.000  assigned to fragment   1
   1:      0.000    1.000  assigned to fragment   2
   2:      1.022    0.008  assigned to fragment   1
   3:      0.001    0.999  assigned to fragment   2
   4:      0.001    0.999  assigned to fragment   2
   5:      1.018    0.000  assigned to fragment   1
   6:      1.019    0.000  assigned to fragment   1
   7:      0.006    1.013  assigned to fragment   2
   8:      0.000    1.016  assigned to fragment   2
```

接下来根据占据轨道的局域化结果，将 Hartree-Fock 能量分解为片段内和片段间贡献。

```orca
----------------------------------------
REFERENCE ENERGY E(0) DECOMPOSITION (Eh)
----------------------------------------

Nuclear repulsion     =      28.952049689006
One electron energy   =    -214.430545074583 (T=  114.825132245389, V= -329.255677319972)
Two electron energy   =      70.565186347093 (J=   71.658914661909, K=   -1.093728314816)
                        --------------------
Total energy          =    -114.913309038483
Consistency check     =    -114.913309038483 (sum of intra- and inter-fragment energies)

Kinetic energy        =     114.825132245389
Potential energy      =    -229.738441283873
                        --------------------
Virial ratio          =       2.000767922417

-------------------------------------------
INTRA-FRAGMENT REF. ENERGY FOR FRAGMENT   1
-------------------------------------------

Nuclear repulsion     =      6.037208782874
One electron energy   =    -63.553431032444 (T=   38.870491681225, V= -102.423922713669)
Two electron energy   =     18.675214766985 (J=   18.935443192480, K=   -0.260228425495)
                        -------------------
Total energy          =    -38.841007482585

Kinetic energy        =     38.870491681225
Potential energy      =    -77.711499163811
                        -------------------
Virial ratio          =      1.999241476056


-------------------------------------------
INTRA-FRAGMENT REF. ENERGY FOR FRAGMENT   2
-------------------------------------------

Nuclear repulsion     =      9.103529882464
One electron energy   =   -123.025684625357 (T=   75.954640564164, V= -198.980325189521)
Two electron energy   =     37.916781954190 (J=   38.739989208810, K=   -0.823207254620)
                        -------------------
Total energy          =    -76.005372788703

Kinetic energy        =     75.954640564164
Potential energy      =   -151.960013352867
                        -------------------
Virial ratio          =      2.000667927913


----------------------------------------------------
INTER-FRAGMENT REF. ENERGY FOR FRAGMENTs   2 AND   1
----------------------------------------------------

Nuclear repulsion     =    13.811311023669
Nuclear attraction    =   -27.851429416782
Coulomb repulsion     =    13.983482260618
                        ------------------
Sum of electrostatics =    -0.056636132494 (  -35.540 kcal/mol)

Two electron exchange =    -0.010292634701 (   -6.459 kcal/mol)
                        ------------------
Total REF. interaction =   -0.066928767195 (  -41.998 kcal/mol)



Sum of INTRA-fragment REF. energies  =      -114.846380271288
Sum of INTER-fragment REF. energies  =        -0.066928767195
                                      ---------------------
Total REF. energy                    =      -114.913309038483
```

随后对相关能进行第一步分解。根据占据轨道的局域化结果，将相关能的各个组成部分（强电子对、弱电子对和三激发校正）分别分解为片段内和片段间贡献。

```orca
--------------------------------
CORRELATION ENERGY DECOMPOSITION
--------------------------------


--------------------------------------------------
INTER- vs INTRA-FRAGMENT CORRELATION ENERGIES (Eh)
--------------------------------------------------

                              Fragment   1         Fragment   2
                         -----------------  -------------------
Intra strong pairs         -0.136594658271     -0.209970193798  sum=   -0.346564852069
Intra triples              -0.002692277706     -0.002842791265  sum=   -0.005535068971
Intra weak pairs           -0.000001573694     -0.000002311734  sum=   -0.000003885429
Singles contribution        0.000000000611      0.000000001058  sum=    0.000000001669
                         -----------------  -------------------
                           -0.139288509061     -0.212815295738  sum=   -0.352103804799


Interaction correlation for Fragments   2 and   1:
--------------------------------------------------
Inter strong pairs               -0.003998018810 (   -2.509 kcal/mol)
Inter triples                    -0.000563621667 (   -0.354 kcal/mol)
Inter weak pairs                 -0.000015771468 (   -0.010 kcal/mol)
                          ----------------------
Total interaction                -0.004577411945 (   -2.872 kcal/mol)



Sum of INTRA-fragment correlation energies  =        -0.352103804799
Sum of INTER-fragment correlation energies  =        -0.004577411945
                                              ---------------------
Total correlation energy                    =        -0.356681216744
```

随后输出汇总结果，列出总能量（参考能量加相关能）的片段内和片段间贡献。

```orca
--------------------------------------------
INTER- vs INTRA-FRAGMENT TOTAL ENERGIES (Eh)
--------------------------------------------

                                Fragment   1         Fragment   2
                         -------------------  -------------------
Intra REF. energy           -38.841007482585    -76.005372788703  sum=  -114.846380271288
Intra Correlation energy     -0.139288509061     -0.212815295738  sum=    -0.352103804799
                         -------------------  -------------------
                            -38.980295991646    -76.218188084441  sum=  -115.198484076087


Interaction of Fragments   2 and   1:
-------------------------------------
Interfragment reference          -0.066928767195 (  -41.998 kcal/mol)
Interfragment correlation        -0.004577411945 (   -2.872 kcal/mol)
                          ----------------------
Total interaction                -0.071506179140 (  -44.871 kcal/mol)


Sum of INTRA-fragment total energies        =      -115.198484076087
Sum of INTER-fragment total energies        =        -0.071506179140
                                              ---------------------
Total energy                                =      -115.269990255228
```

综上，仅根据占据轨道的局域化结果，就能将 DLPNO-CCSD(T) 能量的所有分量分解为片段内和片段间贡献。要把片段内能量分量换算成对结合能的贡献，必须对孤立单体进行单点能计算，将其几何结构固定为在加合物中的构型，然后减去相应各项。若还需计入几何变形能（也称“应变能”），只需再计算几何结构充分弛豫后的片段能量（详见 {numref}`sec:spectroscopyproperties.led`）。

对于通常占相关能主要部分的 DLPNO-CCSD 强电子对，程序还会进行更细致的分解并输出结果。该分解同时依据占据轨道和 PNO 的局域化结果，将强电子对的相关能分为片段内、色散和电荷转移三部分。注意，由于单独划出了电荷转移激发，下文的片段内贡献与上文所得的值有所不同。

```orca
---------------------------------------------
DECOMPOSITION OF CCSD STRONG PAIRS INTO
    DOUBLE EXCITATION TYPES (Eh)
---------------------------------------------

Foster-Boys localization is used for localizing PNOs

Intra fragment contributions:
INTRA Fragment 1                       -0.132849855
INTRA Fragment 2                       -0.209493798

Charge transfer contributions:
Charge Transfer 1 to 2                 -0.005725404
Charge Transfer 2 to 1                 -0.000899609

Dispersion contributions:
Dispersion  2,1                        -0.001594204

Singles contributions:
Singles energy                          0.000000002
```

上述各项的详细说明见 {numref}`sec:spectroscopyproperties.led` 和文献 {cite}`wolfgang2016led`。若在 `%mdci` 块中指定“printlevel 3”，即可输出构成上述各项的每一个双激发贡献。最后，程序汇总列出 DLPNO-CCSD 能量中最重要的各项，这些也是常规应用中通常讨论的分量。

```orca
-------------------------------------------------
FINAL SUMMARY DLPNO-CCSD ENERGY DECOMPOSITION (Eh)
-------------------------------------------------

Intrafragment REF. energy:
Intra fragment   1 (REF.)              -38.841007483
Intra fragment   2 (REF.)              -76.005372789

Interaction of fragments  2 and  1:
Electrostatics (REF.)                  -0.056636132
Exchange (REF.)                        -0.010292635
Dispersion (strong pairs)              -0.001594204
Dispersion (weak pairs)                -0.000015771

Sum of non dispersive correlation terms:
Non dispersion (strong pairs)          -0.348968665
Non dispersion (weak pairs)            -0.000003885
```

注意，“Non dispersion”包含除 London 色散外的全部相关能分量 {cite}`led2017,altun2018local`。对于强电子对，它包括电荷转移、片段内双激发和单激发的贡献；对于弱电子对，则是片段内相关能贡献。若要将非色散相关分量换算成对结合能的贡献，必须对孤立单体进行单点能计算。

(sec:spectroscopyproperties.led.example)=
## 示例：分子间相互作用的 LED 分析

下面沿用上一节的水–卡宾示例，说明如何通过 LED 分解分析两个片段之间的分子间相互作用。除非另有说明，能量均以原子单位（a.u.）给出。如实际应用中常见的做法，先在 DFT（PBE0-D3/def2-TZVP）水平优化几何结构，再在所得构型上进行 DLPNO-CCSD(T) 单点能计算（cc-pVDZ，TightPNO）。实际应用中建议采用三 ζ 或更大基组。首先分别优化二聚体、H$_2$O 和 CH$_2$ 的几何结构，并计算 DLPNO-CCSD(T) 能量，得到 $E^{opt}_{dimer}$ 和 $E^{opt}_{monomers}$。以下列出对优化构型的单体计算 DLPNO-CCSD(T) 单点能的输入示例，以及所需的输出能量：

```orcainput
! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO

# H2O optimized at the PBE0-D3/def2-TZVP level

*xyz 0 1
  O     -1.47291471015599     -1.29006364761118      2.29452038079177
  H     -0.88264582939506     -0.99404999457575      1.59835337186103
  H     -1.22136730983407     -2.20010680974562      2.46533021449572
*
```

```orca
E(0)                                       ...    -76.026656692
E(CORR)(corrected)                         ...     -0.211428886
Triples Correction (T)                     ...     -0.002932804
E(CCSD(T))                                 ...    -76.241018382
```

```orcainput
! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO

# CH2 optimized at the PBE0-D3/def2-TZVP level 

*xyz 0 1
  C      0.16044643459993      0.10093183177121      0.22603351276210
  H      1.04516129053973     -0.06834886965353     -0.41865951747519
  H     -0.12579332868173      1.14737893892114      0.00305818518771
*
```

```orca
E(0)                                       ...    -38.881042677
E(CORR)(corrected)                         ...     -0.138447953
Triples Correction (T)                     ...     -0.002873032
E(CCSD(T))                                 ...    -39.022363662
```

还需要计算各单体在加合物构型下的 DLPNO-CCSD(T) 单点能。相应输入和所需输出如下：

```orcainput
! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO

# H2O at the CH2-H2O geometry optimized at the PBE0-D3/def2-TZVP level 

*xyz 0 1
  O     -1.48285705560792     -1.31933824653169      2.29891474420047
  H     -0.91417368674145     -0.93085192992263      1.60917234463506
  H     -1.15648922489703     -2.21246650333085      2.42094328175662
*
```

```orca
E(0)                                       ...    -76.026011663
E(CORR)(corrected)                         ...     -0.211931843
Triples Correction (T)                     ...     -0.002963338
E(CCSD(T))                                 ...    -76.240906844
```

```orcainput
! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO

# CH2 at the CH2-H2O geometry optimized at the PBE0-D3/def2-TZVP level 

*xyz 0 1
  C      0.16044643459993      0.10093183177121      0.22603351276210
  H      1.04516129053973     -0.06834886965353     -0.41865951747519
  H     -0.12579332868173      1.14737893892114      0.00305818518771
*
```

```orca
E(0)                                       ...    -38.881085139
E(CORR)(corrected)                         ...     -0.138097323
Triples Correction (T)                     ...     -0.002869022
E(CCSD(T))                                 ...    -39.022051484
```

各项能量汇总于 {numref}`tab:spectroscopyproperties.led.example.energies`。

(tab:spectroscopyproperties.led.example.energies)=
:::{table} 用于说明各项 LED 贡献计算方法的 H$_2$O–CH$_2$ 体系的能量。上标 $^{opt}$ 表示优化结构的能量，$^{fixed}$ 表示孤立片段保持二聚体中构型时的能量。最后一列为二聚体的能量。


| 能量 [a.u.] | H$_2O^{opt}$ | H$_2O^{fixed}$ | CH$_2^{opt}$ | CH$_2^{fixed}$ | H$_2$O - CH$_2$ |
|:---------------|----------------:|----------------:|---------------:|---------------:|----------------:|
| E$_{HF}$       |  -76.026656692  | -76.026011663   | -38.881042677  | -38.881085139  | -114.913309038  |
| E$_c$ CCSD     |   -0.211428886  |  -0.211931843   |  -0.138447953  |  -0.138097323  |   -0.350582526  |
| E$_c$ (T)      |   -0.002932804  |  -0.002963338   |  -0.002873032  |  -0.002869022  |   -0.006098691  |
| E$_{tot}$      |  -76.241018382  | -76.240906844   | -39.022363662  | -39.022051484  | -115.269990255  |

:::


本例未作基组重叠误差（BSSE）校正。所得结合能为：

$$E_{int} = E^{opt}_{dimer} - E^{opt}_{monomers} = -115.269990255~ -~ (-76.241018382 -39.022363662) = -0.006608211$$

即 -4.147 kcal/mol。

LED 的基本原理和细节见 {ref}`sec:spectroscopyproperties.led`。结合能的第一项是将单体变形至其在二聚体中的构型所付出的能量代价（见式 {eq}`eqn:spectroscopyproperties.led.led1`）：

$$\Delta E_{geo - prep}^{} = E^{fixed}_{monomers}-E^{opt}_{monomers}$$

此项为单体在二聚体构型下的 DLPNO-CCSD(T) 能量（$E^{fixed}_{monomers}$）与完全弛豫的单体能量（$E^{opt}_{monomers}$）之差。由上述能量可得：

$$\Delta E_{geo - prep}^{} =  (-76.240906844+76.241018382) ~ + ~ (-39.022051484+39.022363662) = 0.000423716$$

即 0.266 kcal/mol。三激发校正通常单独计算：

$$\Delta E^{C-(T) }_{int} = -0.006098691 - (-0.002963338  -0.002869022) = -0.000266331$$

该项贡献为 -0.167 kcal/mol。式 {eq}`eqn:spectroscopyproperties.led.led1` 接下来的几项属于参考能量贡献。第一项为参考态的电子准备能，等于各片段的 `Intra REF. energy`（见上一节）减去各孤立分子在二聚体构型下的参考能量：

$$\Delta E_{el-prep}^{ref.}(H_2O) =   -76.005372788703+76.026011663  = 0.020638874297$$

$$\Delta E_{el-prep}^{ref.}(CH_2) =   -38.841007482585+38.881085139  = 0.040077656415$$

两者合计为 0.060716530712 a.u.，即 38.100 kcal/mol。接下来的两项来自片段间参考能量的分解，分别为 $E_{elstat}^{ref.} = -0.056636132$（-35.540 kcal/mol）和 $E_{exch}^{ref.} = -0.010292635$（-6.459 kcal/mol），可直接在 LED 输出的 `Electrostatics (REF.)` 和 `Exchange (REF.)` 中找到。相关能也包含电子准备能贡献，但通常将其计入相关项 $\Delta E^{C-CCSD}_{non-dispersion}$。将 LED 输出中的强电子对和弱电子对的非色散贡献（`Non dispersion (strong pairs)` 和 `Non dispersion (weak pairs)`）相加，得到：
$$-0.348968665-0.000003885 = -0.34897255$$

再从中减去各单体在二聚体构型下的相关能贡献之和：

$$\Delta E^{C-CCSD}_{non-dispersion} = -0.34897255 - (-0.211931843-0.138097323) = 0.001056616$$

即 0.663 kcal/mol。色散贡献可直接从 LED 输出的 `Dispersion (strong pairs)` 和 `Dispersion (weak pairs)` 得到，总计 $E^{C-CCSD}_{dispersion} =  -0.001609975$，即 -1.010 kcal/mol。至此已求得以下所有分项：

$$\Delta E =   \Delta E_{geo - prep}^{} 
           + \Delta E_{el-prep}^{ref.} + E_{elstat}^{ref.} + E_{exch}^{ref.}
           + \Delta E^{C-CCSD}_{non-dispersion} + E^{C-CCSD}_{dispersion}
           + \Delta E^{C-(T) }_{int}$$

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.125}\Y{0.125}\Y{0.125}\Y{0.125}\Y{0.125}\Y{0.125}\Y{0.125}\Y{0.125}
:::
(tab:ledenergydecompositioncomponents)=
:::{flat-table}
:header-rows: 1
:class: footnotesize

* - $\Delta E$
  - $\Delta E_{geo-prep}$
  - $\Delta E_{el-prep}^{ref.}$
  - $E_{elstat}^{ref.}$
  - $E_{exch}^{ref.}$
  - $\Delta E^{C-CCSD}_{non-disp.}$
  - $E^{C-CCSD}_{disp.}$
  - $\Delta E^{C-(T)}_{int}$
* - a.u.
  - 0.000423716
  - 0.060716530712
  - -0.056636132
  - -0.010292635
  - 0.001056616
  - -0.001609975
  - -0.000266331
* - kcal/mol
  - 0.266
  - 38.100
  - -35.540
  - -6.459
  - 0.663
  - -1.010
  - -0.167
:::
:::{raw} latex
\endgroup
:::


各项之和等于本节开头算得的总结合能 -0.006608211 a.u.，即 -4.147 kcal/mol。关于这些分项的物理与化学意义，详见文献 {cite}`altun2018open`。

(sec:spectroscopyproperties.led.os)=
## 开壳层 LED

开壳层体系的 DLPNO-CCSD(T) 能量分解方式与闭壳层类似 {cite}`altun2018open`，但 LED 的开壳层版本采用了不同的实现。两者有以下重要区别。

-   在闭壳层 LED 中，参考能量通常是 HF 能量，总能量等于 HF 能量与相关能之和。在开壳层版本中，参考能量为 QRO 行列式的能量，总能量则等于 QRO 行列式的能量与相关能之和。

-   根据 Brillouin 定理，在闭壳层情形下单激发贡献通常可以忽略，在开壳层情形下则未必如此。在两种情形下，单激发贡献均计入强电子对的“Non dispersion”部分。

-   在 UHF DLPNO-CCSD(T) 框架下，有 $\alpha\alpha$、$\beta\beta$ 和 $\alpha\beta$ 三类电子对。因此，开壳层 LED 的每个相关项（例如 London 色散）都含有 $\alpha\alpha$、$\beta\beta$ 和 $\alpha\beta$ 三部分贡献。在 `%mdci` 块中加入“printlevel 3”可查看各自旋项的相对重要性。

-   开壳层 DLPNO-CCSD(T) 算法也可用于计算闭壳层体系的能量，只需在 DLPNO-CCSD(T) 计算的简单输入行中加入 `UHF` 关键词。

(sec:spectroscopyproperties.led.os.basicusage)=
### 基本用法
与闭壳层情形类似，先定义片段，再在简单输入行中加入 `!LED` 关键词。

```orca
! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk LED
```

(sec:spectroscopyproperties.led.os.example)=
### 示例
输入文件示例如下：

```orcainput
! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO LED

*xyz 0 3
C(1)      0.32786304018834      0.25137292674595      0.32985672433579
H(1)      0.78308855251826     -0.37244139824620     -0.42204823336026
H(1)     -0.19639272865450      1.19309490346756      0.33713773666060
O(2)     -1.47005964014997     -1.60804001777555      1.84974416203666
H(2)     -0.89305417808014     -1.00736849071095      1.35216686141176
H(2)     -1.02515061661047     -1.73931270222718      2.69260529998224
*
```

对应输出的形式与前面讨论的闭壳层示例完全相同。

(sec:spectroscopyproperties.led.multifrag_led)=
## 按片段对进行局域能量分解

LED 已被用于分子团簇 {cite}`ghosh2021led_coop`、生物分子组装体 {cite}`altun2021unveiling`、蛋白质–配体复合物 {cite}`Beck2021` 和分子晶体 {cite}`schueman_intra_disp,altun2024crys` 等大型多片段体系，显示出广泛的适用性。这些研究表明，LED 有望推动材料科学、催化和药物发现等多个化学研究领域的发展 {cite}`bistoni_disp_account,altun2025fp_led`。

为便于说明，前几节集中讨论了双片段体系 DLPNO-CCSD(T) 相互作用能的 LED 分析。多片段体系的 ORCA 输入与输出结构类似，但片段内和片段间的 LED 项通常要多得多。因此，需要借助其他工具和技术，从 ORCA 输出中收集和处理这些数据。

外部软件包 LED Analysis Wizard（[LEDAW](https://github.com/ahmetaltunfatih/LEDAW)）{cite}`altun2025ledaw` 是完成此任务的有效工具之一。它可自动从 ORCA 输出中提取 LED 相互作用能矩阵，并以热图可视化。矩阵和热图列出并展示所有相互作用项，便于直观解读。
例如，考虑每条链含三个核碱基的 DNA 双链，分析链间（K–L）相互作用，并以隐式模型描述水环境。按照文献 {cite}`altun2025fp_led` 的方法分配 CPCM 介电项后，所得 LED 相互作用能热图与该体系的 DNA 梯状结构一同示于 {numref}`fig:LED_HeatMap`a。

(fig:LED_HeatMap)=
```{figure} ../../images/LED_HeatMap.*
三个核碱基长的 DNA 双链（省略骨架）的链间（K–L）总相互作用能热图，已校正 BSSE：（a）标准 LED；（b）fp-LED。计算水平为 DLPNO-CCSD(T1)/NormalPNO*/def2-TZVP(-f)，用 CPCM 模型隐式处理水环境。每个非对角元均包含静电、交换、色散、非色散相关及 CPCM 介电项，为简洁起见未分别列出。热图中红色表示吸引，蓝色表示排斥。图片引自 [LEDAW](https://github.com/ahmetaltunfatih/LEDAW) 手册 {cite}`altun2025ledaw`。
```

非对角元表示片段间的相互作用，对角元反映双链形成时各片段能量的变化（电子准备能）。黑框中的子矩阵显示 K 链和 L 链之间的直接相互作用。绿框中的非对角元具有诱导性质，源于双链形成时同一条链上片段对的相互作用能受到扰动。

每个对角元反映一个片段的能量因所有其他片段的存在而受到的累积扰动。文献 {cite}`altun2025fp_led` 提出的片段对 LED（fp-LED）方案将这一累积贡献分解到各个片段对，从而消去对角项。分配后，每个片段对的电子准备能等于其中两个片段各自因对方存在而受到的能量扰动之和。

比较 {numref}`fig:LED_HeatMap` 的（a）和（b）可见，标准 LED 热图中既有很大的正值，也有绝对值很大的负值。把对角元重新分配到片段对之后，fp-LED 各项直接反映各片段对的相互作用强度。不过，在分析变化趋势时，标准 LED 和 fp-LED 得出的结论一致。

在 {numref}`fig:LED_HeatMap` 中，黑框子矩阵的对角元代表此 DNA 示例中最强的相互作用，表明碱基配对（核碱基间的氢键）是形成双链的主要贡献。其中 G–C 配对强于 A–T 配对。堆积相互作用（位于该对角线紧邻的上下两侧）虽然小得多，也清晰可见。

fp-LED 分项更为直观，可与孤立二聚体的分项进行比较，同时又内在地包含多体效应（也称协同效应）。为分析这些效应，可对分处不同链的所有孤立片段对分别做 LED 计算（二体分析）。由于二体项不包含多体效应，从整个体系的 LED 项（N 体分析）中减去相应二体项，即可得到协同效应对各相互作用项的贡献。

外部软件 [LEDAW](https://github.com/ahmetaltunfatih/LEDAW) {cite}`altun2025ledaw` 既支持自动准备 LED 计算的 ORCA 输入文件，也支持 ORCA/LED 输出的后处理。在标准 LED 和 fp-LED 框架中，它能自动完成 N 体、二体及协同效应分析，并可选择是否进行 CPS 和 CBS 外推。LEDAW 为每个 LED 分量计算相互作用能矩阵，并生成类似 {numref}`fig:LED_HeatMap` 的热图。此外，它可将隐式溶剂化模型的溶质–溶剂相互作用项（介电贡献的参考分量和相关分量，以及非静电的 CDS 贡献）分配到各片段对，还提供单独估算三激发色散分量的方案。LEDAW 的图形界面内置说明按钮和帮助信息，为每一步操作提供指导。

下面以 DNA 双链的形成（见 {numref}`fig:LED_HeatMap`）为例，说明如何为 DLPNO-CCSD(T) 水平的多片段 LED 计算设置输入。该示例的输出和其他多片段相互作用问题的示例均可在 [LEDAW](https://github.com/ahmetaltunfatih/LEDAW) 代码库中找到。

### 示例

以下是 {numref}`fig:LED_HeatMap` 所示六片段 DNA 体系（超体系）的 DLPNO-CCSD(T)/LED 输入示例。这里使用 `NormalPNO*` 设置，即以 `NormalPNO` 为基础，采用 `TightPNO` 的 `TCutPairs` 阈值：

```orca
! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C 
! VeryTightSCF CPCM(water) NormalPNO LED

%mdci TCutPairs 1e-5 end

*xyz 0 1
 H(1)      10.634700344584      13.691281144512     -11.875553166247
 N(1)       9.980106156592      13.839587738160     -11.071433575066
 C(1)      10.442864004832      13.875896090101      -9.798268811879
 H(1)      11.504832150180      13.715386729876      -9.677066287960
 C(1)       9.606316071622      14.082566153675      -8.757444583846
 H(1)       9.969796490105      14.122858111485      -7.746934660848
 C(1)       8.213760646535      14.241454159912      -9.044751776248
 N(1)       7.327081712146      14.401901044136      -8.074002131001
 H(1)       7.652431838508      14.636728247003      -7.150492447526
 H(1)       6.356598650077      14.618122743997      -8.319845047378
 N(1)       7.770953959427      14.126729133636     -10.296510374266
 C(1)       8.599854136225      13.955873478910     -11.327889587706
 O(1)       8.191469311313      13.869760857544     -12.487179766903
 H(2)       7.908971458264      16.330584347190     -14.914226197121
 N(2)       7.881940637725      16.532665928810     -13.880511672013
 C(2)       9.012048768510      16.770206523525     -13.152689461214
 H(2)       9.940538578336      16.685266706211     -13.698351026605
 C(2)       9.004919716563      17.074088156969     -11.839690594854
 C(2)      10.229508549268      17.422595087270     -11.055129656290
 H(2)      11.104663398618      17.455282888334     -11.696506986450
 H(2)      10.077971944522      18.396373650562     -10.593668745583
 H(2)      10.390332193916      16.701336107263     -10.255896978574
 C(2)       7.728677472520      17.111302212168     -11.152199754353
 O(2)       7.591576070140      17.345499551464      -9.956268414904
 N(2)       6.645820288608      16.805693851400     -11.932197008459
 H(2)       5.695108359505      16.933012057655     -11.497671886556
 C(2)       6.643971848457      16.537517940386     -13.265921081701
 O(2)       5.608659448998      16.284373997746     -13.862115698184
 H(3)       4.167079527237      19.199246063134     -16.022543736994
 N(3)       4.720709708947      19.310013304079     -15.150325886002
 C(3)       6.064240770076      19.215142752868     -14.931704323361
 H(3)       6.747843821168      18.967933282822     -15.718663332453
 N(3)       6.412548423676      19.456483831030     -13.703531446170
 C(3)       5.232781972225      19.735449439261     -13.049658288826
 C(3)       4.949492015809      20.145779207010     -11.720076857315
 O(3)       5.745437995832      20.316096696627     -10.796304698950
 N(3)       3.593297648465      20.377473357167     -11.520990626887
 H(3)       3.323052692831      20.746411963262     -10.587381622814
 C(3)       2.622889432685      20.208130250514     -12.467641661931
 N(3)       1.351243114016      20.384866184300     -12.095051028829
 H(3)       1.138815575017      20.797025787658     -11.187898890469
 H(3)       0.665646529482      20.443543657416     -12.828192563467
 N(3)       2.872666242150      19.837350187609     -13.703978842593
 C(3)       4.173814909084      19.635730662889     -13.950649270381
 H(4)       0.607492786974      13.693167256443     -12.498905296936
 N(4)       1.156233913621      13.976335931793     -11.654346631242
 C(4)       0.719515992071      14.493104455789     -10.463418891368
 H(4)      -0.320190226981      14.652465882135     -10.253396768309
 N(4)       1.675522233408      14.756439112108      -9.624659463980
 C(4)       2.833919441760      14.430973751698     -10.293445908760
 C(4)       4.205441626210      14.518429914241      -9.917743216750
 O(4)       4.678969477231      14.902137378802      -8.847036060363
 N(4)       5.046351902043      14.044212601799     -10.915024253057
 H(4)       6.072714102757      14.111198911849     -10.723202969726
 C(4)       4.637211663222      13.564345980913     -12.125004367406
 N(4)       5.571436643365      13.009014240888     -12.919396141151
 H(4)       6.536208806688      13.328415372914     -12.798515557053
 H(4)       5.278456082314      12.891881947995     -13.876688905133
 N(4)       3.372577813131      13.480706123713     -12.484778526663
 C(4)       2.516506103177      13.957107881401     -11.567141462038
 H(5)      -0.427318750124      17.859731737670     -10.029201555848
 N(5)       0.505872319628      18.084321359603      -9.624732567559
 C(5)       0.836583758659      18.604519628671      -8.407322768699
 H(5)       0.092411961428      18.948262192878      -7.715100794658
 N(5)       2.115426925402      18.643562050428      -8.177257646546
 C(5)       2.692395320505      18.137378704062      -9.318466049416
 C(5)       4.023866632235      17.839636438080      -9.678850958220
 N(5)       5.069903086692      17.996703370707      -8.878260648241
 H(5)       4.919055989330      18.448434690564      -7.993811348555
 H(5)       6.012493323398      17.797866055580      -9.225623461520
 N(5)       4.208096816167      17.308977601422     -10.903952927055
 C(5)       3.171511385838      17.075799836042     -11.696070915968
 H(5)       3.416948001374      16.659607513112     -12.669038097596
 N(5)       1.893387444935      17.271543482840     -11.450623229708
 C(5)       1.692338416848      17.804060912579     -10.238211580065
 H(6)       0.347959720865      22.070953898527      -7.231147376111
 N(6)       1.367130517057      22.050245111897      -7.460759445434
 C(6)       2.293054934819      22.474694200979      -6.575605167157
 H(6)       1.905330062598      22.892493241868      -5.657222755113
 C(6)       3.613987194667      22.359676299416      -6.836971827951
 H(6)       4.357477801351      22.686127035235      -6.131652395756
 C(6)       3.986574767236      21.774827021668      -8.089632503708
 N(6)       5.248199676647      21.489136249217      -8.363368075578
 H(6)       5.974584821090      21.754378375091      -7.719014977155
 H(6)       5.487376252505      21.069865859566      -9.271452130257
 N(6)       3.057799105691      21.473978059250      -8.997786542956
 C(6)       1.758387335929      21.635696482051      -8.749410306360
 O(6)       0.886565761830      21.396547045533      -9.589416228698
*
```

为计算链间相互作用能，还须分别准备各子体系的输入文件。本例中，片段 1–3 位于 K 链，构成子体系 1；片段 4–6 位于 L 链，构成子体系 2。

若要校正 BSSE，可按以下方式修改超体系输入，生成子体系的输入文件：

- 子体系 1：在片段标签 (4)、(5)、(6) 前加上“:”，将其指定为幽灵原子。
- 子体系 2：在片段标签 (1)、(2)、(3) 前加上“:”，将其指定为幽灵原子。

若不作 BSSE 校正，则须从相应子体系的输入文件中删除幽灵片段。此时子体系 1 仅包含 K 链片段，子体系 2 仅包含 L 链片段。子体系 2 的片段还可从 4–6 重新编号为 1–3，这可避免 ORCA 为片段 1–3 保留占位条目，使输出更易阅读。

注意，若子体系仅含一个片段，必须从该子体系的输入中移除 `LED` 关键词。

关于如何为 HFLD 方法的多片段 LED 分析准备输入文件，见 {numref}`sec:spectroscopyproperties.hfld.led`。

(sec:spectroscopyproperties.led.covaled)=
## CovaLED
### 闭壳层 CovaLED

{ref}`sec:spectroscopyproperties.led` 用于分析局域相关方法（通常为 DLPNO-CCSD(T)）所得的相互作用能。若两个片段由共价键相连，键本身的离域性使其难以归属到各片段。为解决这一问题，研究者开发了 CovaLED 方法 {cite}`colucci2026covaled`。该方法在 DLPNO-CCSD(T) 框架内扩展了标准 LED，使共价和非共价相互作用能均可分解。

(sec:spectroscopyproperties.led.covaled.basicusage)=
#### 基本用法

要对共价键进行局域能量分解，须在简单输入行中指定 `!LED`，并在输入文件的 `%mdci` 块中用 `Covalent` 指定共价键两端的原子。

```orca
! LED

%mdci
  Covalent {0 4} 
end
```

:::{important}
若使用[自动片段划分](#sec:essentials.fragmentation.automatic)，可通过以下设置自动指定共价键：

`%frag DoInterFragBonds true end`
:::

(sec:spectroscopyproperties.led.covaled.example)=
#### 示例

乙烷二聚体的 DLPNO-CCSD(T)/CovaLED 输入文件如下：

```orcainput
! DLPNO-CCSD(T) def2-TZVP def2/J def2-TZVP/C LED

%mdci Covalent {0 4} {8 12} end

# C4H12 optimized at RI-MP2/aug-cc-pVTZ level of theory

*XYZ 0 1
   C(1)   -7.95601053588590      3.15195494946836      0.27839423386884
   H(1)   -8.05179200418556      2.32105035333223      0.97643318840757
   H(1)   -8.76671687926839      3.06907938063429     -0.44469508271450
   H(1)   -8.10439460873783      4.07476211185951      0.83796813304307
   C(2)   -6.59679579710356      3.13992001745864     -0.41129316526153
   H(2)   -6.44433232188420      2.21634557454439     -0.96856734466103
   H(2)   -5.78737090643299      3.22474156709677      0.31305681682191
   H(2)   -6.50317719735328      3.96948543870281     -1.11109265496380
   C(3)   -7.98491788051681     -0.47692316195123     -0.27920144845602
   H(3)   -8.79547255792874     -0.40025515615629      0.44475840345098
   H(3)   -8.14024532507479     -1.38893575993245     -0.85442072275227
   H(3)   -8.07387099754762      0.36622931992467     -0.96327738147245
   C(4)   -6.62637230870360     -0.48881716933962      0.41184856873533
   H(4)   -6.54173070676907     -1.33138502402438      1.09714355762301
   H(4)   -6.46548339397797      0.42323949114744      0.98551040416686
   H(4)   -5.81650657862927     -0.56907193276525     -0.31256550583595
*
```

{numref}`fig:ethane-dimer` 展示了该体系的片段划分方案。此处在每个乙烷分子的两个碳原子之间切开共价键，手动定义四个片段。也可按 {ref}`sec:essentials.fragmentation` 所述的方式将原子分配给片段。

(fig:ethane-dimer)=
:::{figure} ../../images/ethane-dimer-frag.png

DLPNO-CCSD(T)/CovaLED 计算中乙烷二聚体的片段划分方案。
:::

输出文件中关于共享轨道布居的信息如下：

```orcainput
SUMMARY ORBITALS TREATED AS COVALENT:
ORBITAL:   7; POP ATOM   4:  0.500; POP ATOM   0:  0.500
ORBITAL:  14; POP ATOM  12:  0.500; POP ATOM   8:  0.500
```

随后，程序输出总能量的片段内和片段间分解。输出结构与标准 LED 方法相同（见 {numref}`sec:spectroscopyproperties.led.example`），主要差别在于片段内和片段间各项的数值。标准 LED 将全部共享电子密度归于一个片段，而 CovaLED 根据共享轨道的布居分析分配电子密度，从而使总能量分解具有明确的化学意义。

与标准 LED 一样，CovaLED 可将分子间相互作用能分解为各片段的贡献。对于上述乙烷二聚体，相互作用能等于二聚体能量减去两个孤立乙烷分子的能量之和，孤立分子均保持在二聚体中的几何构型。标准 LED 与 CovaLED 得到的分解结果以热图形式示于 {numref}`fig:LED-COVALED-maps`。其中对角元表示片段内能量项（电子准备能），非对角元表示各片段对之间的相互作用能。

(fig:LED-COVALED-maps)=
:::{subfigure} AB
:subcaptions: below

![a) LED 热图](../../images/led-map.svg)
![b) CovaLED 热图](../../images/covaled-map.svg)

以标准 LED（a）和 CovaLED（b）分解两个乙烷分子间相互作用能所得的热图，使用 [LEDAW](https://github.com/ahmetaltunfatih/LEDAW) 软件 {cite}`altun2025ledaw` 绘制。
:::

两种方法给出的总相互作用能相同，区别在于总能量在各片段间的分配方式。

:::{important}
为更直观地从化学角度解释各相互作用能项，还可将 [fp-LED](sec:spectroscopyproperties.led.multifrag_led) 方案应用于标准 LED 和 CovaLED 的结果。
:::

(sec:spectroscopyproperties.led.covaled.keywords)=
#### 关键词

(tab:spectroscopyproperties.led.covaled.keywords.simple)=
:::{flat-table} CovaLED 的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `LED`
  - 启用 LED 方案。
:::

(tab:spectroscopyproperties.led.covaled.keywords.block)=
:::{flat-table} CovaLED 的 `%mdci` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `Covalent`
  - `{<integer>  <integer>}`
  - 指定由共价键相连的两个原子的索引。若使用[自动片段划分](#sec:essentials.fragmentation.automatic) 并设置 `%frag DoInterFragBonds true end`，程序会自动指定这些索引。
:::

(sec:spectroscopyproperties.led.covaled.os)=
### 开壳层 CovaLED
共价键的局域能量分解（CovaLED）也适用于开壳层体系。开壳层 CovaLED 的基本思路与 {numref}`sec:spectroscopyproperties.led.covaled` 所述闭壳层版本相同。
不过，开壳层版本采用不同的程序实现，与闭壳层情形存在一些差异，详见 {numref}`sec:spectroscopyproperties.led.os`。这里简述如下。

闭壳层 LED 以 HF 能量为参考，开壳层版本则以 QRO 行列式的能量为参考。两种情形下总能量均为参考能量与相关能之和。由于 QRO 行列式不是 HF 方程的解，Brillouin 定理未必成立，因此在闭壳层体系中通常可忽略的单激发贡献在这里可能不为零。
在 `%mdci` 块中加入 `PrintLevel 3` 可查看 $\alpha\alpha$、$\alpha\beta$ 和 $\beta\beta$ 对相关能的贡献。
在简单输入行中加入 UHF 关键词，开壳层算法也可用于闭壳层体系。

(sec:spectroscopyproperties.led.covaled.os.basicusage)=
#### 基本用法

与闭壳层情形一样，要对共价键进行局域能量分解，须在简单输入行中加入 `!LED`，并在 `%mdci` 块中用 `Covalent` 指定共价键两端的原子。

```orca
! LED

%mdci
  Covalent {0 1} 
end
```

(sec:spectroscopyproperties.led.covaled.os.example)=
#### 示例

开壳层 CovaLED 计算的输入结构与闭壳层相同，如下例所示：

```orcainput
! DLPNO-CCSD(T) def2-TZVP def2/JK def2-TZVP/C RIJK VeryTightSCF TightPNO LED

%mdci Covalent {0 1} end

# geometry optimized at RI-MP2/aug-cc-pVTZ level of theory

*XYZ 0 2
  C(1)       0.00137390855264     -0.00000000018334     -0.20762447413732
  C(2)      -0.00236187403583      0.00000000100830      1.31643360145347
  H(1)       1.01773900877617     -0.00000001878218     -0.59985806539562
  H(1)      -0.50524398798123      0.87935394898680     -0.60373767127529
  H(1)      -0.50524401914411     -0.87935393249723     -0.60373766933723
  H(2)      -1.01737033051211     -0.00000001699472      1.71090950804939
  H(2)       0.50292339647869      0.87835259056632      1.71496793429387
  H(2)       0.50292342762251     -0.87835257023503      1.71496793449486
  O(3)       0.00308350955104     -0.00000000069473      4.76096818952592
  H(3)       0.00217696069222     -0.00000000117418      5.73071071232793
*
```


(sec:spectroscopyproperties.led.didp)=
## 色散相互作用密度图

色散相互作用密度（DID）图可直观地分析两个片段间 London 色散相互作用的空间分布，所用相互作用由 DLPNO-CCSD(T) 框架下的 LED 分析提取 {cite}`altun2018therole`。闭壳层局域 MP2 方法也有类似方案 {cite}`wuttke2017visualizing`。在常规 LED 计算的 `%mdci` 块中加入 `DoDIDplot true`，即可得到生成 DID 图所需的“色散能密度”。

```orca
!DLPNO-CCSD(T) ... LED
%mdci DoDIDplot true end
```

可使用 `orca_plot` 将这些数据转换为常用可视化程序能读取的格式，例如 cube 文件。首先用以下命令调用 `orca_plot`：

```orca
orca_plot gbwfilename -i
```

然后按屏幕上的提示操作：

```orca
1 - Enter type of plot
2 - Enter no of orbital to plot
3 - Enter operator of orbital (0=alpha,1=beta)
4 - Enter number of grid intervals
5 - Select output file format
6 - Plot CIS/TD-DFT difference densities
7 - Plot CIS/TD-DFT transition densities
8 - Set AO(=1) vs MO(=0) to plot
9 - List all available densities

10 - Generate the plot
11 - exit this program
```

输入“1”选择绘图类型。可选项目如下：

```orca
1 -   molecular orbitals                          
2 -   (scf) electron density      ......  (scfp  )  - available
3 -   (scf) spin density          ......  (scfr  )  - available
4 -   natural orbitals                            
5 -   corresponding orbitals                      
6 -   atomic orbitals                             
7 -   mdci electron density       ......  (mdcip )  - NOT available
8 -   mdci spin density           ......  (mdcir )  - NOT available
9 -   OO-RI-MP2 density           ......  (pmp2re)  - NOT available
10 -   OO-RI-MP2 spin density      ......  (pmp2ur)  - NOT available
11 -   MP2 relaxed density         ......  (pmp2re)  - NOT available
12 -   MP2 unrelaxed density       ......  (pmp2ur)  - NOT available
13 -   MP2 relaxed spin density    ......  (rmp2re)  - NOT available
14 -   MP2 unrelaxed spin density  ......  (rmp2ur)  - NOT available
15 -   LED dispersion interaction density  (ded21 )  - available
16 -   Atom pair density                           
17 -   Shielding Tensors                           
18 -   Polarisability Tensor
```

输入“15”，从列表中选择“LED dispersion interaction density”。然后选择所需格式并生成文件。

(sec:spectroscopyproperties.led.autofrag)=
## 自动片段划分

ORCA 可以自动为 LED 分析定义[片段](#sec:essentials.fragmentation)。默认情况下，程序尝试识别所有彼此间没有共价键连接的单体，并将每个单体划为一个片段。用户也可指定其他划分方式，详见[自动片段划分](#sec:essentials.fragmentation.automatic)。

各片段的 XYZ 坐标列于输出文件开头。例如，给定以下输入：

```orcainput
! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO LED

*xyz 0 1
C    0.18726407287156      0.08210467619149      0.19811955853244
H    1.07120465088431     -0.00229078749404     -0.46002874025040
H   -0.15524644515923      1.12171178448874      0.04316776563623
O   -1.47509614629583     -1.29358571885374      2.29818864036820
H   -0.87783948760158     -0.98540169212890      1.58987042714267
H   -1.22399221548771     -2.20523304094991      2.47014489963764
*
```

程序会自动识别 H$_2$O 和 CH$_2$ 两个片段。

```orca
----------------------------------------------
CARTESIAN COORDINATES OF FRAGMENTS (ANGSTROEM)
----------------------------------------------

 FRAGMENT 1
  C     0.187264    0.082105    0.198120
  H     1.071205   -0.002291   -0.460029
  H    -0.155246    1.121712    0.043168

 FRAGMENT 2
  O    -1.475096   -1.293586    2.298189
  H    -0.877839   -0.985402    1.589870
  H    -1.223992   -2.205233    2.470145

```

这一过程适用于任意数目的相互作用分子。也可只为部分原子指定所属片段，再由程序划分其余原子：

```orcainput
! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO LED

*xyz 0 1
C(1)    0.18726407287156      0.08210467619149      0.19811955853244
H(1)    1.07120465088431     -0.00229078749404     -0.46002874025040
H(1)   -0.15524644515923      1.12171178448874      0.04316776563623
O   -1.47509614629583     -1.29358571885374      2.29818864036820
H   -0.87783948760158     -0.98540169212890      1.58987042714267
H   -1.22399221548771     -2.20523304094991      2.47014489963764
*
```

:::{important}
若原子未分配片段（或被显式分配给片段 0），程序将通过[自动片段划分](#sec:essentials.fragmentation.automatic) 为其指定片段。此时，手动指定的最大片段编号必须小于手动和自动划分合计生成的片段总数。若不满足这一条件，ORCA 会从 1 开始按升序对所有片段重新编号。
:::

(sec:spectroscopyproperties.led.features)=
## 其他功能、默认设置与关键词列表

:::{Note} 
自 ORCA 4.2 起，PNO 的默认局域化方案由 PM（Pipek Mezey）改为 FB（Foster Boys），因此 LED 各项与早期 ORCA 版本的结果可能略有数值差异。若需得到与早期版本完全一致的结果，必须显式指定 PM（见下文）。
:::

以下选项可与 LED 配合使用。

```orca
! DLPNO-CCSD(T) cc-pVDZ cc-pVDZ/C cc-pVTZ/JK RIJK TightPNO LED TightSCF

%mdci
  LED 1               # localization method for the PNOs. Choices:
                      # 1 = PipekMezey 
                      # 2 = FosterBoys (default starting from ORCA 4.2)
  PrintLevel 3        # Selects large output for LED and prints the
                      # detailed contribution
                      # of each DLPNO-CCSD strong pair
  LocMaxIterLed 600   # Maximum number of localization iterations for PNOs
  LocTolLed     1e-6  # Absolute threshold for the localization procedure for PNOs
  Maxiter 0           # Skips the CCSD iterations and 
                      # the decomposition of the correlation energy
  DoLEDHF true        # Decomposes the reference energy in the LED part. 
                      # By default, it is set to true.
end
```

:::{Note} 
自 ORCA 4.2 起，LED 方案也提供采用 RIJCOSX 分解参考能量的实现，对大体系尤为高效。为保持一致性，仅当基础 SCF 计算采用 RIJCOSX 近似（即在简单输入行中指定 RIJCOSX）时，LED 才使用 RIJCOSX 版本。输入示例如下：

```orcainput
!  dlpno-ccsd(t) def2-TZVP def2-TZVP/C def2/j rijcosx verytightscf TightPNO LED

*xyz 0 1
C(1)    0.18726407287156      0.08210467619149      0.19811955853244
H(1)    1.07120465088431     -0.00229078749404     -0.46002874025040
H(1)   -0.15524644515923      1.12171178448874      0.04316776563623
O(2)   -1.47509614629583     -1.29358571885374      2.29818864036820
H(2)   -0.87783948760158     -0.98540169212890      1.58987042714267
H(2)   -1.22399221548771     -2.20523304094991      2.47014489963764
*
```
:::

最后，供有经验的用户参考以下用法。

-   LED 方案支持任意数目的片段。

-   LED 可分解 DLPNO-CCSD 和 DLPNO-CCSD(T) 能量。目前尚不能用它直接分解 DLPNO-MP2 能量。不过，对于闭壳层体系，可在 DLPNO-CCSD 计算的 `%mdci` 块中加入以下关键词，以获得 DLPNO-MP2 能量：（i）`TScalePairsMP2PreScr 0`；（ii）`UseFullLMP2Guess true`；（iii）`TCutPairs 10`（或任意较大值）。然后即可照常用 LED 分解所得能量。

-   对于由两个片段（如 A、B）组成的闭壳层体系，可用 LED 将 HF 参考能量的各 LED 分量（片段内、静电和交换）进一步分解为冻结态贡献与轨道弛豫校正之和。详见文献 {cite}`altun2018therole`。
    
-   为得到冻结态各项，需按以下步骤操作：（i）使用 `orca_mergefrag A.gbw B.gbw AB.gbw` 生成包含两个片段轨道的 `.gbw` 文件（`AB.gbw`），其中 `A.gbw` 和 `B.gbw` 是孤立片段保持加合物构型时的轨道文件；（ii）照常进行 LED 计算，用 `MORead` 读取 `AB.gbw` 中的轨道，并在 `%scf` 和 `%mdci` 块中均设置 `Maxiter 0`，分别跳过 SCF 迭代和此处不必要的 CCSD 迭代。

(tab:spectroscopyproperties.led.features.keywords.simple)=
:::{table} 局域能量分解的简单输入关键词
| 关键词 | 说明 |
|:--------------------------------|:-------------------------------------------------|
| `LED` | 启用局域能量分解 |
:::

(tab:spectroscopyproperties.led.features.keywords.block)=
:::{table} 局域能量分解的 `%mdci` 块输入关键词
| 关键词 | 选项 | 说明 |
|:--------------------------------|:------------------|:-----------------------------------------------------|
| `LED` | `1` | 使用 PipekMezey 方法局域化 PNO |
| | `2` | 使用 FosterBoys 方法局域化 PNO（自 ORCA 4.2 起为默认值） |
| `PrintLevel` | `3` | 采用详细的 LED 输出，并列出每个 DLPNO-CCSD 强电子对的具体贡献 |
| `LocMaxIterLed` | `<integer>` | PNO 局域化的最大迭代次数（默认为 600） |
| `LocTocLed` | `<real>` | PNO 局域化过程的绝对阈值（默认为 1e-6） |
| `MaxIter` | `0` | 跳过 CCSD 迭代和相关能分解 |
| `DoLEDHF` | `true/false` | 在 LED 步骤中分解参考能量（默认为 true） |
:::

```{index} 原子分解方法, 原子分解方法; ADLD, ADEX
```
(sec:spectroscopyproperties.led.ad)=
## 原子分解方法

自 ORCA 6.1 起，可在 LED 框架内定量分析各原子对片段间 London 色散能 {cite}`regni2025ADLD`（[ADLD](sec:spectroscopyproperties.led.ad.ld)；关于 [DFT-D](sec:modelchemistries.dispersioncorrections) 和 [DFT-NL](sec:modelchemistries.dispersioncorrections.nl.theory) 的 London 色散能分解，见 {numref}`sec:spectroscopyproperties.adlddnl`）及交换能（[ADEX](sec:spectroscopyproperties.led.ad.ex)）的贡献：

$$ E_{\text{disp}}^{\text{LED}} = \sum_A \epsilon_A^{\text{disp}} $$ (eqn:spectroscopyproperties.led.ad.disp)

$$ E_{\text{exch}}^{\text{ref.}} = \sum_{A} \epsilon_A^{\text{exch}} $$ (eqn:spectroscopyproperties.led.ad.exch)

这些原子分解方法适用于闭壳层和开壳层的 DLPNO 类方法（如 HFLD、DLPNO-CCSD、DLPNO-CCSD(T)）。
分解分析可采用 Mulliken 或 Löwdin 电荷划分方案，默认使用 Löwdin 方案。对于每种方案，程序均以原子单位列出体系内各原子和各片段的相应能量。

在 `%mdci` 块中将相应关键词设为 `true` 或 `false`，即可启用或禁用各电荷划分方案：
- `AD_Mulliken`：基于 Mulliken 划分的分解。
- `AD_Loewdin`：基于 Löwdin 划分的分解。

:::{note}
分解结果本身取决于所选的分子片段划分方式。
:::

如果所用 LED 方法的计算包含三激发贡献，ADLD 会相应输出计入这些贡献后的结果。

在 `%mdci` 块中启用 `AD_SpinResolved`，即可对开壳层体系计算自旋分辨的原子贡献。程序将分别显式计算三类自旋配对的能量贡献：α–α（↑↑）、β–β（↓↓）和 α–β（↑↓）。

:::{note}
请注意，自旋分辨分解**尚未**实现三激发贡献。
:::

```{index} 原子分解方法; ADLD
```
(sec:spectroscopyproperties.led.ad.ld)=
### London 色散能的原子分解（ADLD(LED)）

在由非共价相互作用维系的体系中，London 色散（LD）是相互作用能中最主要的相关贡献 {cite}`altun2019hfld`。
因此，使用后 HF 方法计算相互作用能时，可先将结合能的相关贡献分解为原子分量，从而初步估算各原子对相互作用能的贡献 {cite}`baldinelli2024unraveling`：

$$ E_{\text{C}} = \sum_A \epsilon_A $$ (eqn:spectroscopyproperties.adld.led.theory.corr) 

由于 $\epsilon_A$ 同时包含长程和短程动态相关能，可在 {ref}`sec:spectroscopyproperties.led` 水平进一步分离出原子层面的“纯”色散能：

$$ E_{\text{disp}}^{\text{LED}} = \sum_A \epsilon_A^{\text{disp}} $$(eqn:spectroscopyproperties.adld.led.theory.disp) 

(sec:spectroscopyproperties.led.ad.ld.basicusage)=
#### 基本用法

使用 `!ADLD` 关键词即可调用色散能的原子分解。

```orca
! DLPNO-CCSD def2-TZVP def2-TZVP/C def2/JK LED ADLD
```

:::{important}
请务必在简单输入行中同时指定 `!LED` 关键词。
:::

(sec:spectroscopyproperties.led.ad.ld.example)=
#### 示例

以下输入文件在 DLPNO-CCSD(T)/LED 水平计算两个水分子之间的色散相互作用，使用 def2-TZVP 基组以及配套的 /JK 和 /C 辅助基组。

```orcainput
! DLPNO-CCSD(T) def2-TZVP def2-TZVP/C def2/JK LED ADLD

%mdci
	AD_Mulliken  true
	AD_Loewdin   true
end

# H2O dimer geometry optimized at B3LYP-D4/def2-TZVP level.

* xyz 0 1
  O(1)       0.00736774224494      0.01160693915772      0.01654049355157
  H(1)       0.96923953706804      0.01163512314627     -0.00786387302697
  H(1)      -0.23645852051665      0.94172445362186     -0.01797690491825
  O(2)      -0.98965374142797     -1.29474095640989      2.41552530001642
  H(2)      -0.69837507632022     -0.90508483715064      1.57804074703869
  H(2)      -1.52582551183659     -2.04783550111168      2.15519678840530
*
```

对应输出如下：

```orca
-------------------------------------------------------------------------
              ADLD - Atomic Decomposition of London Dispersion           
-------------------------------------------------------------------------

MULLIKEN-BASED 
---------------------------------------

            ---------------------------       ---------------------------
                        CCSD                             CCSD(T)
            ---------------------------       ---------------------------

            Correlation      Dispersion       Correlation      Dispersion

1    O       -0.2187971      -0.0006293        -0.2245728      -0.0006459
2    H       -0.0215016      -0.0000253        -0.0220589      -0.0000260
3    H       -0.0214954      -0.0000249        -0.0220526      -0.0000256
4    O       -0.2183144      -0.0005019        -0.2240292      -0.0005151
5    H       -0.0205997      -0.0001578        -0.0211439      -0.0001619
6    H       -0.0225718      -0.0000199        -0.0231578      -0.0000204

Sum  =       -0.5232800      -0.0013591        -0.5370151      -0.0013949

FRAG 1       -0.2617941      -0.0006796        -0.2686843      -0.0006975
FRAG 2       -0.2614859      -0.0006796        -0.2683308      -0.0006974


LOEWDIN-BASED 
---------------------------------------

            ---------------------------       ---------------------------
                        CCSD                             CCSD(T)
            ---------------------------       ---------------------------

            Correlation      Dispersion       Correlation      Dispersion

1    O       -0.2145399      -0.0006243        -0.2202052      -0.0006408
2    H       -0.0236273      -0.0000279        -0.0242397      -0.0000286
3    H       -0.0236269      -0.0000274        -0.0242394      -0.0000281
4    O       -0.2146356      -0.0004835        -0.2202539      -0.0004961
5    H       -0.0228437      -0.0001750        -0.0234472      -0.0001796
6    H       -0.0240065      -0.0000211        -0.0246297      -0.0000217

Sum  =       -0.5232800      -0.0013591        -0.5370151      -0.0013949

FRAG 1       -0.2617941      -0.0006796        -0.2686843      -0.0006975
FRAG 2       -0.2614859      -0.0006796        -0.2683308      -0.0006974
```

```{index} 原子分解方法; ADEX
```
(sec:spectroscopyproperties.led.ad.ex)=
### 交换能的原子分解（ADEX(LED)）

在 LED 框架内，可通过交换能的原子分解（ADEX）研究原子间交换贡献的作用。

(sec:spectroscopyproperties.led.ad.ex.basicusage)=
#### 基本用法

在简单输入行中指定 `!ADEX` 关键词，即可调用交换能的原子分解。

```orca
! DLPNO-CCSD def2-TZVP def2-TZVP/C def2/JK LED ADEX
```

:::{note}
目前 ADEX **不能**与 RIJCOSX 近似联用。
:::

:::{important}
请务必在简单输入行中同时指定 `!LED` 关键词。
:::

(sec:spectroscopyproperties.led.ad.ex.example)=
#### 示例

以下输入文件在 DLPNO-CCSD/LED 水平计算两个水分子之间的交换能，使用 def2-TZVP 基组以及配套的 /JK 和 /C 辅助基组。

```orcainput
! DLPNO-CCSD def2-TZVP def2-TZVP/C def2/JK LED ADEX

%mdci
	AD_Mulliken  true
	AD_Loewdin   true
end

# H2O dimer geometry optimized at B3LYP-D4/def2-TZVP level.

* xyz 0 1
  O(1)       0.00736774224494      0.01160693915772      0.01654049355157
  H(1)       0.96923953706804      0.01163512314627     -0.00786387302697
  H(1)      -0.23645852051665      0.94172445362186     -0.01797690491825
  O(2)      -0.98965374142797     -1.29474095640989      2.41552530001642
  H(2)      -0.69837507632022     -0.90508483715064      1.57804074703869
  H(2)      -1.52582551183659     -2.04783550111168      2.15519678840530
*
```

对应输出如下：

```orca
-------------------------------------------------------------------------
                 ADEX - Atomic Decomposition of Exchange                 
-------------------------------------------------------------------------

MULLIKEN-BASED 
---------------------------------------

              Exchange

1    O       -0.0028909
2    H       -0.0000526
3    H       -0.0000536
4    O       -0.0022290
5    H       -0.0007038
6    H       -0.0000643

Sum  =       -0.0059942

FRAG 1       -0.0029971
FRAG 2       -0.0029971


LOEWDIN-BASED 
---------------------------------------

              Exchange

1    O       -0.0028804
2    H       -0.0000578
3    H       -0.0000589
4    O       -0.0021483
5    H       -0.0007804
6    H       -0.0000684

Sum  =       -0.0059942

FRAG 1       -0.0029971
FRAG 2       -0.0029971
```

(sec:spectroscopyproperties.led.ad.keywords)=
### 关键词

(tab:spectroscopyproperties.led.ad.keywords.simple)=
:::{table} 原子分解方法的简单输入关键词
| 关键词 | 说明 |
|:--------------------------------|:----------------------------------------------------|
| `ADEX` | 启用交换能的原子分解 |
| `ADLD` | 启用色散能的原子分解 |
:::

(tab:spectroscopyproperties.led.ad.keywords.block)=
:::{table} 原子分解方法的 `%mdci` 块输入关键词
| 关键词 | 选项 | 说明 |
|:--------------------------------|:------------------|:-------------------------------------------------------|
| `AD_Mulliken` | `true/false` | 启用基于 Mulliken 划分的分解 |
| `AD_Loewdin` | `true/false` | 启用基于 Löwdin 划分的分解（默认） |
| `AD_SpinResolved` | `true/false` | 启用自旋分辨分解（适用于开壳层体系） |
:::

