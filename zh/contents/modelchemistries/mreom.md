```{index} MR-EOM-CC
```

(sec:modelchemistries.mreom)=
# 多参考运动方程耦合簇方法（MR-EOM-CC）

ORCA 实现了多参考运动方程耦合簇方法（MR-EOM-CC）{cite}`datta2011pICMRCC,datta2012mreom,demel2013mreom,nooijen2014mreom,huntington2015mreom_orb_select,huntington2015mreom_bench`。该方法的优势在于，从一个态平均 CASSCF 解出发即可计算许多激发态。只需求解一组振幅，并通过非收缩 MRCI 问题，在较小的激发态空间内对最终变换后的哈密顿算符进行对角化。一次 MR-EOM-CC 计算分为三步，分别由 ORCA 的三个模块完成：

1.  进行态平均 CASSCF 计算（CASSCF 模块）；

2.  求解振幅方程，并计算各相似变换哈密顿算符的矩阵元（MDCI 模块）；

3.  在非收缩 MRCI 空间中对最终的相似变换哈密顿算符进行对角化（MRCI 模块）。

当前实现支持 MR-EOM-T|T$^{\dagger}$-h-v、MR-EOM-T|T$^{\dagger}$|SXD-h-v 和 MR-EOM-T|T$^{\dagger}$|SXD|U-h-v 计算。这些方法和可用输入参数详见 {numref}`sec:modelchemistries.mreom.details`，理论基础见文献 {cite}`huntington2015mreom_bench`。{numref}`sec:modelchemistries.mreom.calc.sacas` 将详细讨论如何选择态平均 CAS，并介绍设置 MR-EOM-CC 计算的其他步骤。后文还将说明如何在 MR-EOM-CC 计算中计入自旋–轨道耦合，如何用投影方案缓解 $T$ 振幅方程迭代中的收敛困难，如何通过轨道筛选缩小激发能计算中非活性芯轨道与虚轨道子空间的规模，以及如何获得近似满足大小一致性的结果。本节先用一个简单算例说明 ORCA 中 MR-EOM-CC 的基本用法。

(sec:modelchemistries.mreom.calc)=
## 简单的 MR-EOM-CC 计算

以甲醛的 MR-EOM-T|T$^{\dagger}$|SXD|U-h-v 计算为例。要进行 MR-EOM-T|T$^{\dagger}$|SXD|U-h-v 计算，须使用 `MR-EOM` 关键词，并指定态平均 CASSCF 计算，即给出 CASSCF(nel, norb) 以及每种自旋多重度中参与参考态平均的根数。还须指定在最终 MRCI 对角化时，各多重度块中要求解的根数。CASSCF 模块见 {numref}`sec:modelchemistries.casscf`，MRCI 模块见 {numref}`sec:modelchemistries.mrci`。本例进行态平均 CAS(6,4) 计算，包含 3 个单重态和 3 个三重态；在最终 MRCI 对角化中请求 6 个单重态根和 6 个三重态根，即本次 MR-EOM-T|T$^{\dagger}$|SXD|U-h-v 计算要求解的各态：

```orcainput
!MR-EOM def2-TZVP VeryTightSCF

%casscf  # reference state
 nel 6
 norb 4
 mult 1,3
 nroots 3,3
end

%mdci
  STol 1e-7
end

%mrci  # final roots
  newblock 1 *
    nroots 6
    refs cas(6,4) end
  end
  newblock 3 *
    nroots 6
    refs cas(6,4) end
  end
end


* xyz 0 1
 H        0.000000        0.934473       -0.588078
 H        0.000000       -0.934473       -0.588078
 C        0.000000        0.000000        0.000000
 O        0.000000        0.000000        1.221104
*
```

若要改用 MR-EOM-T|T$^{\dagger}$-h-v 或 MR-EOM-T|T$^{\dagger}$|SXD-h-v，只需将上述输入第一行的 `MR-EOM` 分别替换为 `MR-EOM-T|Td` 或 `MR-EOM-T|Td|SXD`。具体而言，将第一行改为

```orca
!MR-EOM-T|Td def2-TZVP VeryTightSCF
```

即运行 MR-EOM-T|T$^{\dagger}$-h-v 计算；而

```orca
!MR-EOM-T|Td|SXD def2-TZVP VeryTightSCF
```

则运行 MR-EOM-T|T$^{\dagger}$|SXD-h-v 计算。

最终 MRCI 对角化空间所含的激发因方法而异：MR-EOM-T|T$^{\dagger}$-h-v 包含 2h1p、1h1p、2h、1h 和 1p 激发，MR-EOM-T|T$^{\dagger}$|SXD-h-v 包含 2h、1p 和 1h 激发，MR-EOM-T|T$^{\dagger}$|SXD|U-h-v 包含 1h 和 1p 激发。请注意，我们在 `%mdci` 块中将振幅残差方程的收敛容差（`STol`）设为 $10^{-7}$，因为使用 `TightSCF`、`VeryTightSCF` 等关键词会覆盖这一默认值。每次计算都应检查最大的 $T$、$S$（此处用 $S$ 统称 $S$、$X$ 和 $D$ 振幅）和 $U$ 振幅。若有振幅过大（绝对值 $> 0.15$），计算结果的可靠性便值得怀疑。上述计算得到的 $T$ 振幅如下：

```orca
--------------------
LARGEST T AMPLITUDES
--------------------
   8-> 13   8-> 13       0.060331
   4-> 17   4-> 17       0.029905
   8->  9   8->  9       0.028160
   8-> 16   8-> 16       0.027266
   6-> 20   6-> 20       0.025885
   8-> 21   8-> 21       0.025308
   4-> 16   4-> 16       0.024803
   8-> 12   8-> 12       0.023915
   5-> 18   5-> 18       0.023553
   8-> 23   8-> 23       0.023384
   3-> 16   3-> 16       0.023182
   7-> 19   7-> 19       0.023043
   8-> 13   4-> 11       0.022010
   3-> 19   3-> 19       0.021987
   8-> 16   8->  9       0.021230
   8->  9   8-> 16       0.021230
```

相应的 $S$ 振幅为：

```orca
--------------------
LARGEST S AMPLITUDES
--------------------
   4->  8   8-> 11       0.074048
   3->  8   8->  9       0.064886
   4->  5   5-> 11       0.045479
   3->  8   8-> 16       0.042657
   4->  7   7-> 11       0.042598
   4->  5   5-> 17       0.042076
   4->  5   8-> 11       0.039958
   4->  8   8-> 17       0.037532
   3->  5   8->  9       0.035907
   4->  7   7-> 17       0.035767
   2->  6   6-> 19       0.034148
   3->  5   5-> 10       0.033339
   2->  6   6-> 10       0.032691
   4->  6   6-> 11       0.032181
   8->  8   3-> 16       0.031775
   2->  7   7-> 22       0.031238
```

相应的 $U$ 振幅为：

```orca
--------------------
LARGEST U AMPLITUDES
--------------------
   3->  8   3->  8       0.026128
   3->  8   3->  5       0.007683
   2->  8   2->  8       0.006182
   3->  8   2->  5       0.006154
   2->  8   3->  5       0.004954
   3->  5   3->  5       0.004677
   4->  8   4->  8       0.003989
   3->  8   2->  8       0.002040
   2->  8   3->  8       0.002040
   2->  8   2->  5       0.001818
   4->  8   4->  5       0.001173
   2->  5   2->  5       0.001107
   4->  5   4->  5       0.000714
   3->  7   3->  7       0.000607
   3->  6   3->  6       0.000521
   2->  5   3->  5       0.000365
```

可见，本次计算中各振幅的大小均无异常。**请注意，$\boldsymbol{T}$ 振幅的迭代可能遇到收敛问题。此时应将以下标志**

```orca
DoSingularPT true
```

**加入 `%mdci` 块。** 收敛问题源于近奇异的 $T_2$ 振幅。将 `DoSingularPT` 设为 `true` 后，程序会在每次迭代中投影掉引起问题的振幅，并用适当的微扰振幅替换。详见 {numref}`sec:modelchemistries.mreom.singularpt` 中的示例。

MDCI 模块算出振幅和相似变换后各哈密顿算符的矩阵元后，计算进入 MRCI 模块。有关 MRCI 计算输出的完整逐步说明，请参阅 {numref}`sec:modelchemistries.mrci.example` 中的示例。先看单重态（`CI-BLOCK 1`）。Davidson 对角化（默认）或 DIIS 过程收敛后，程序输出如下单重态 MRCI 计算结果：

```orca
----------
CI-RESULTS
----------

The threshold for printing is  0.30 percent
The weights of configurations will be printed. The weights are summed over
all CSFs that belong to a given configuration before printing

STATE   0:  Energy=   -114.321368425 Eh RefWeight=  0.9781  0.00 eV      0.0 cm**-1
      0.0137  : h---h---[0222]
      0.0756  : h---h---[1221]
      0.8879  : h---h---[2220]
STATE   1:  Energy=   -114.176866027 Eh RefWeight=  0.9765  3.93 eV  31714.6 cm**-1
      0.0039  : h---h---[1122]
      0.9726  : h---h---[2121]
      0.0071  : h---h  4[1222]
      0.0085  : h---h  4[2221]
STATE   2:  Energy=   -113.988050555 Eh RefWeight=  0.9774  9.07 eV  73154.8 cm**-1
      0.0044  : h---h---[1212]
      0.9730  : h---h---[2211]
      0.0063  : h---h  3[1222]
      0.0041  : h---h  3[2221]
STATE   3:  Energy=   -113.963862283 Eh RefWeight=  0.8810  9.73 eV  78463.5 cm**-1
      0.7459  : h---h---[1221]
      0.0807  : h---h---[2022]
      0.0533  : h---h---[2220]
      0.0228  : h---h  4[2122]
      0.0034  : h---h---[1220]p13
      0.0072  : h---h---[1220]p18
      0.0236  : h---h---[2120]p11
      0.0148  : h---h---[2120]p14
      0.0069  : h---h---[2120]p17
      0.0056  : h---h---[2120]p20
      0.0098  : h---h---[2210]p19
STATE   4:  Energy=   -113.931144468 Eh RefWeight=  0.0003 10.62 eV  85644.3 cm**-1
      0.0045  : h---h---[0122]p9
      0.0089  : h---h---[1121]p9
      0.9333  : h---h---[2120]p9
      0.0243  : h---h---[2120]p10
      0.0080  : h---h---[2120]p12
      0.0113  : h---h---[2120]p16
STATE   5:  Energy=   -113.929056780 Eh RefWeight=  0.6857 10.68 eV  86102.5 cm**-1
      0.0061  : h---h---[0222]
      0.0918  : h---h---[1221]
      0.5784  : h---h---[2022]
      0.0048  : h---h---[2202]
      0.0047  : h---h---[2220]
      0.2905  : h---h  4[2122]
      0.0045  : h---h---[2021]p13
```


输出列出了各态的总能量（单位为 $E_\text{h}$）、参考组态在该态中的权重（`RefWeight`），以及该态相对于最低态的能量差（分别以 eV 和 cm$^{-1}$ 表示）。对于每个态，输出还给出了贡献最大的组态及其权重。描述各组态所用的记号见 {numref}`sec:modelchemistries.mrci.example`。为避免混淆，这里说明一下：MR-EOM 方法的文献 {cite}`datta2012mreom,demel2013mreom,nooijen2014mreom,huntington2015mreom_orb_select,huntington2015mreom_bench,liu2015mreom_bench,liu2015mreom_bench_SOC` 用“%active”表示参考权重乘以 100%。一般而言，`RefWeight ` 应满足 $> 0.9$，即参考空间内的组态在该态中占主导。前三个态满足这一判据，第四个态的参考权重也足够接近 $0.9$。**但能量最高的两个态（尤其是编号为 4 的态）的参考权重过小，应舍弃这两个态，因为算得的能量不准确（参考空间以外的组态贡献显著时，该方法无法准确描述相应的态）。**

对于三重态（`CI-BLOCK 2`），所得结果如下：

```orca
----------
CI-RESULTS
----------

The threshold for printing is  0.30 percent
The weights of configurations will be printed. The weights are summed over
all CSFs that belong to a given configuration before printing

STATE   0:  Energy=   -114.190840989 Eh RefWeight=  0.9693  0.00 eV      0.0 cm**-1
      0.9691  : h---h---[2121]
      0.0079  : h---h  4[1222]
      0.0115  : h---h  4[2221]
STATE   1:  Energy=   -114.106733017 Eh RefWeight=  0.9941  2.29 eV  18459.6 cm**-1
      0.9941  : h---h---[1221]
STATE   2:  Energy=   -114.015150051 Eh RefWeight=  0.9787  4.78 eV  38559.7 cm**-1
      0.9786  : h---h---[2211]
      0.0050  : h---h  3[1222]
STATE   3:  Energy=   -113.939299674 Eh RefWeight=  0.0006  6.84 eV  55206.9 cm**-1
      0.0044  : h---h---[0122]p9
      0.0084  : h---h---[1121]p9
      0.9419  : h---h---[2120]p9
      0.0131  : h---h---[2120]p10
      0.0043  : h---h---[2120]p12
      0.0173  : h---h---[2120]p16
STATE   4:  Energy=   -113.925571130 Eh RefWeight=  0.4017  7.22 eV  58220.0 cm**-1
      0.3863  : h---h---[1122]
      0.0154  : h---h---[2121]
      0.1722  : h---h  4[1222]
      0.4098  : h---h  4[2221]
      0.0045  : h---h---[2120]p13
STATE   5:  Energy=   -113.910479339 Eh RefWeight=  0.0009  7.63 eV  61532.3 cm**-1
      0.0088  : h---h---[0122]p10
      0.0030  : h---h---[1121]p10
      0.0120  : h---h---[2120]p9
      0.9408  : h---h---[2120]p10
      0.0106  : h---h---[2120]p16
      0.0112  : h---h---[2120]p19
```

前三个态的参考权重均 $> 0.9$，后三个态的参考权重则远低于这一阈值。因此，在分析结果时应剔除后三个态。

输出最后一个 CI 块的 CI 结果后，程序将各态按能量升序排列，并输出垂直跃迁能：

```orca
-------------------
TRANSITION ENERGIES
-------------------

The lowest energy is   -114.321368425 Eh

State Mult Irrep Root Block    mEh          eV      1/cm
  0    1    -1    0    0      0.000      0.000       0.0
  1    3    -1    0    1    130.527      3.552   28647.5
  2    1    -1    1    0    144.502      3.932   31714.6
  3    3    -1    1    1    214.635      5.841   47107.0
  4    3    -1    2    1    306.218      8.333   67207.2
  5    1    -1    2    0    333.318      9.070   73154.8
  6    1    -1    3    0    357.506      9.728   78463.5
  7    3    -1    3    1    382.069     10.397   83854.4
  8    1    -1    4    0    390.224     10.619   85644.3
  9    1    -1    5    0    392.312     10.675   86102.5
 10    3    -1    4    1    395.797     10.770   86867.5
 11    3    -1    5    1    410.889     11.181   90179.7
```

此外，生成（近似）密度后，程序还会输出吸收光谱和圆二色性（CD）光谱：

```orca
==========================================
MR-EOM-CC  Non Relativistic Properties
==========================================

----------------------------------------------------------------------------------------------------
                     ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS    
----------------------------------------------------------------------------------------------------
     Transition      Energy     Energy  Wavelength fosc(D2)      D2        DX        DY        DZ   
                      (eV)      (cm-1)    (nm)                 (au**2)    (au)      (au)      (au)  
----------------------------------------------------------------------------------------------------
  0-1A  ->  1-1A    3.932110   31714.6   315.3   0.000000000   0.00000  -0.00000  -0.00000   0.00000
  0-1A  ->  2-1A    9.070040   73154.8   136.7   0.002137450   0.00962   0.09808  -0.00000  -0.00000
  0-1A  ->  3-1A    9.728237   78463.5   127.4   0.157495738   0.66081  -0.00000   0.00000  -0.81290
  0-1A  ->  4-1A   10.618534   85644.3   116.8   0.025353906   0.09746  -0.00000  -0.31218  -0.00000
  0-1A  ->  5-1A   10.675343   86102.5   116.1   0.024673667   0.09434  -0.00000  -0.00000   0.30715

------------------------------------------------------------------------------------------
                     CD SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS    
------------------------------------------------------------------------------------------
     Transition      Energy     Energy  Wavelength    R        MX        MY        MZ   
                      (eV)      (cm-1)    (nm)   (1e40*cgs)   (au)      (au)      (au)  
------------------------------------------------------------------------------------------
  0-1A  ->  1-1A    3.932110   31714.6   315.3   -0.00000   0.00000   0.00000   0.56273
  0-1A  ->  2-1A    9.070040   73154.8   136.7   -0.00000   0.00000  -0.74486   0.00000
  0-1A  ->  3-1A    9.728237   78463.5   127.4   -0.00000  -0.00000  -0.00000  -0.00000
  0-1A  ->  4-1A   10.618534   85644.3   116.8    0.00000   0.35898   0.00000  -0.00000
  0-1A  ->  5-1A   10.675343   86102.5   116.1    0.00000   0.00000  -0.00000  -0.00000
```

:::{Warning}

-   请注意，MRCI 模块直接计算跃迁矩、振子强度及各态的偶极矩，目前在求取这些量时尚未计入各次相似变换的影响。因此，这些量仅为近似值，只宜用于定性判断哪些态对应于偶极允许或偶极禁阻跃迁。此外，由于计算得到的密度是近似的，在吸收光谱和 CD 光谱之前输出的布居分析结果也同样是近似的。

-   CASSCF 和 MRCI 模块均能在一定程度上利用空间点群对称性，但目前 MR-EOM-CC 的实现仅支持在 $C_1$ 对称性下计算。
:::

(sec:modelchemistries.mreom.capability)=
## 功能

对于闭壳层和开壳层体系，MR-EOM-CC 方法均可从一个态平均 CASSCF 解出发，计算所需数目的电子态。目前，该方法仅支持串行计算，适用于具有较小活性空间的小体系。需要注意，即使采用计算效率最高的 MR-EOM-T|T$^{\dagger}$|SXD|U-h-v 方法（即对角化空间最小的方法），MRCI 对角化仍须涵盖从 CAS 出发产生的全部 1h 和 1p 激发组态，这必然会限制初始 CAS 的大小。我们还实现了一种轨道选择方案，可在计算激发能时缩小非活性芯轨道子空间和虚轨道子空间，使该方法适用于更大的体系。目前的实现还可以与 MRCI 模块的自旋–轨道耦合子模块（{ref}`sec:modelchemistries.mrci.soc`）结合，在 MR-EOM-CC 计算中计入一阶自旋–轨道耦合效应。有关这些功能及其他功能，见 {ref}`sec:modelchemistries.mreom.details`。

(sec:modelchemistries.mreom.perturbative)=
## 微扰 MR-EOM-CCPT

MR-EOM-CC 系列方法如今也包含一种几乎完全基于微扰的方案，称为 MR-EOM-T {cite}`Lechner2021`。该方法保留了母方法 MR-EOM-CC 的特点，并以非迭代微扰估计求取 $\hat T$ 和 $\hat S,\hat X,\hat D$ 振幅。与迭代 MR-EOM-CC 相比，这会略微降低精度，但可缩短运行时间。此外，也避免了近奇异的 $\hat T$ 和 $\hat S,\hat X,\hat D$ 振幅引起的收敛问题。

在 `%mdci` 块中加入关键词 `DoMREOM_MRPT True` 即可调用该方法。

(sec:modelchemistries.mreom.details)=
## 多参考运动方程耦合簇（MR-EOM-CC）理论详解

与单参考 EOM-CC 和 STEOM-CC（见 {numref}`sec:spectroscopyproperties.eom` 和 {numref}`sec:spectroscopyproperties.steom`）类似，多参考运动方程耦合簇（MR-EOM-CC）理论 {cite}`datta2011pICMRCC,datta2012mreom,demel2013mreom,nooijen2014mreom,huntington2015mreom_orb_select,huntington2015mreom_bench` 可视为分子电子结构理论中一种先变换再对角化的方法。一次 MR-EOM-CC 计算只需进行一次包含少数低能态的态平均 CASSCF 计算，并求解一组簇振幅。由这组振幅可定义一系列经相似变换的哈密顿算符。这些多体变换的最终目的是使 CAS 组态与构成一阶相互作用空间的重要激发组态（例如 2p2h、2p1h、1p1h 等）有效解耦。通过在每次变换中定义合适的簇算符，可以按内部收缩方式计入其中大部分激发。因此，只需在原一阶相互作用空间的一个较小子空间中对最终变换得到的哈密顿算符进行对角化，即可求得许多电子态。如 {numref}`sec:modelchemistries.mreom` 所述，ORCA 的 MR-EOM-CC 实现因此调用 CASSCF 模块求得态平均 CASSCF 参考波函数，调用 MDCI 模块求解振幅方程并计算各相似变换哈密顿算符的矩阵元，再调用 MRCI 模块对最终变换得到的哈密顿算符进行对角化。该方法具有以下优点：

-   在紧凑的空间内对相似变换后的哈密顿算符进行对角化，即可求得许多电子态。例如，MR-EOM-T|T$^\dagger$|SXD|U 的最终对角化空间仅包含 CAS 组态以及 1h、1p 组态。

-   只需进行一次态平均 CASSCF 计算并求解一组振幅，就能确定最终的相似变换哈密顿算符。结果通常对 CAS 的具体选取相当不敏感，态平均只需包含少数低能多重态。

-   MR-EOM-CC 方法对于非活性、活性和虚轨道子空间各自内部的轨道旋转严格不变，同时保持自旋和空间对称性。

(table:mreom.trans)=
:::{flat-table} ORCA 的 MR-EOM-CC 实现所采用的各项变换。表中还列出了算符各分量的表达式及确定相应振幅的残差方程。这里采用通常的 Einstein 求和约定，即对重复出现的指标求和。
:header-rows: 1
:class: footnotesize

* - 名称
  - 变换
  - 算符
  - 算符分量
  - 残差方程

* - {rspan}`1` T
  - $\widehat{\xbar{H}}=e^{-\widehat{T} }\widehat{H}e^{\widehat{T} }$
  - $\widehat{T}=\widehat{T}_1+\widehat{T}_2$
  - $\widehat{T}_1=t_i^a\widehat{E}_i^a$
  - $R^{a}_i=\sum_{\mathfrak{m} }w_{\mathfrak{m} }\left\langle\Phi_{\mathfrak{m} }\right\vert \widehat{E}^{i}_{a}\widehat{\xbar{H}}\left\vert\Phi_{\mathfrak{m} }\right\rangle$
* - $=\xbar{h}_0+\xbar{h}^p_q\big\{\widehat{E}^{p}_{q}\big\}+\xbar{h}^{pq}_{rs}\big\{\widehat{E}^{pq}_{rs}\big\}+\ldots$
  - 
  - $\widehat{T}_2=\frac{1}{2}t_{ij}^{ab}\widehat{E}_{ij}^{ab}$
  - $R_{ij}^{ab}=\xbar{h}^{ab}_{ij}$
* - {rspan}`1` T$^{\dagger}$
  - $\widehat{\xbar{H}}_2e^{-\widehat{T}^{\dagger} }$
  - $\widehat{T}^{\dagger}=\widehat{T}^{\dagger}_1+\widehat{T}^{\dagger}_2$
  - $\widehat{T}^{\dagger}_1=t_a^i\widehat{E}_a^i$
  - 无（*即*取 $t^{i}_{a}\approx t^a_i$）
* - $=\widetilde{h}_0+\widetilde{h}\,^{p}_{q}\big\{\widehat{E}^{p}_{q}\big\}+\widetilde{h}\,^{pq}_{rs}\big\{\widehat{E}^{pq}_{rs}\big\}+\ldots$
  -
  - $\widehat{T}^{\dagger}_2=\frac{1}{2}t_{ab}^{ij}\widehat{E}_{ab}^{ij}$
  - 无（*即*取 $t^{ij}_{ab}\approx t^{ab}_{ij}$）
* - SXD
  - $\widehat{\xbar{F}}=\big\{e^{\widehat{S}+\widehat{X}+\widehat{D} }\big\}^{-1}\widehat{\mathcal{H} }_2\big\{e^{\widehat{S}+\widehat{X}+\widehat{D} }\big\}$
  - $\widehat{S}=\widehat{S}_2$
  - $\widehat{S}_2=s_{i'j'}^{aw}\widehat{E}_{i'j'}^{aw}$
  - $R^{aw}_{i'j'}=\xbar{f}\,^{aw}_{i'j'}$
* - 
  - $=\xbar{f}_0+\xbar{f}\,^{p}_{q}\big\{\widehat{E}^{p}_{q}\big\}+\xbar{f}\,^{pq}_{rs}\big\{\widehat{E}^{pq}_{rs}\big\}+\ldots$
  - $\widehat{X}=\widehat{X}_2$
  - $\widehat{X}_2=x_{i'x}^{aw}\widehat{E}_{i'x}^{aw}$
  - $R^{aw}_{i'x}=\xbar{f},^{aw}_{i'x}$
* - 
  - 
  - $\widehat{D}=\widehat{D}_2$
  - $\widehat{D}_2=d_{xi'}^{aw}\widehat{E}_{xi'}^{aw}$
  - $R^{aw}_{xi'}=\xbar{f}\,^{aw}_{xi'}$
* - U
  - $\widehat{G}=e^{-\widehat{U} }\widehat{\xbar{F}}_2e^{\widehat{U} }$
  - $\widehat{U}=\widehat{U}_2$
  - $\widehat{U}_2=u_{i'j'}^{wx}\widehat{E}_{i'j'}^{wx}$
  - $R^{wx}_{i'j'}=g^{wx}_{i'j'}$
* - 
  - $=g_0+g^{p}_{q}\big\{\widehat{E}^{p}_{q}\big\}+g^{pq}_{rs}\big\{\widehat{E}^{pq}_{rs}\big\}+\ldots$
  -
  -
  -
:::

MR-EOM-CC 方法的细节较为复杂，有兴趣的读者可参阅文献 {cite}`datta2011pICMRCC,datta2012mreom,demel2013mreom,nooijen2014mreom,huntington2015mreom_orb_select,huntington2015mreom_bench` 中更详细的讨论。有关 ORCA 中 MR-EOM-CC 的实现细节，见文献 {cite}`huntington2015mreom_orb_select` 和 {cite}`huntington2015mreom_bench`。在以下讨论中，以 $p,q,r,s$ 泛指构成分子轨道基的空间轨道。各轨道子空间的指标如下：$i',j',k',l'$ 表示（双占据的）非活性芯轨道，$i,j,k,l$ 表示占据轨道（即非活性芯轨道子空间与活性轨道子空间的并集），$w,x,y,z$ 表示活性轨道，$a,b,c,d$ 表示虚轨道。多体相似变换的一般形式为

$$\begin{aligned}
\widehat{G}=\big\{e^{\widehat{Y} }\big\}^{-1}\widehat{\xbar{H}}_{2}\big\{e^{\widehat{Y} }\big\}=g_0+\sum_{p,q}g^{p}_{q}\big\{\widehat{E}^{p}_{q}\big\}+\sum_{p,q,r,s}g^{pq}_{rs}\big\{\widehat{E}^{pq}_{rs}\big\}+\ldots,\end{aligned}$$

其中，$\widehat{Y}$ 为簇算符，$\widehat{\xbar{H}}_2$ 为裸哈密顿算符或截断至二体算符的相似变换哈密顿算符。花括号表示 Kutzelnigg-Mukherjee 正规排序 {cite}`mukherjee1997normalorder,kutzelnigg1997normalorder`，这种排序广泛用于构建 MR-EOM-CC 理论。{numref}`table:mreom.trans` 汇总了 ORCA 的 MR-EOM-CC 实现中需要考虑的各项变换，还列出了各内部收缩簇算符的分量表达式，以及求取相应振幅所需解的残差方程。这些残差方程通常为多体方程，即令相似变换后的哈密顿算符的相应矩阵元等于零而得。唯一的例外是确定 $t_i^a$ 振幅的残差方程，它是如下形式的投影方程：

$$R_i^a=\sum_{\mathfrak{m} }w_{\mathfrak{m} }\big\langle\Phi_{\mathfrak{m} }\vert \widehat{E}^{i}_a\widehat{H}\vert\Phi_{\mathfrak{m} }\big\rangle.$$

这里，$\vert \Phi_{\mathfrak{m} }\big\rangle$ 是参与 CAS 态平均的第 $\mathfrak{m}$ 个态，其权重为 $w_{\mathfrak{m} }$。单激发方程采用投影形式，是因为这种形式满足 Brillouin 定理（即对于所有 $i$ 和 $a$，一阶单激发振幅均为零），而相应的多体方程（$\bar{h}_i^a=0$）不满足这一定理。

(table:mreom.details)=
:::{table} ORCA 中实现的三种 MR-EOM-CC 方法
| 方法 | 输入关键词 | 算符 | 对角化空间 |
|:-------------------------:|:---------------:|:---------------------------------------------------------------------------------------:|:---------------------------:|
|   MR-EOM-T\|T$^\dagger$-h-v   |  `MR-EOM-T\|Td`   |                            $\widehat{T}$; $\widehat{T}^\dagger$                            | CAS, 2h1p, 1h1p, 2h, 1h, 1p |
| MR-EOM-T\|T$^\dagger$\|SXD-h-v  | `MR-EOM-T\|Td\|SXD` |        $\widehat{T}$; $\widehat{T}^\dagger$; $\widehat{S}+\widehat{X}+\widehat{D}$         |       CAS, 2h, 1h, 1p       |
| MR-EOM-T\|T$^\dagger$\|SXD\|U-h-v |    `MR-EOM`     | $\widehat{T}$; $\widehat{T}^\dagger$; $\widehat{S}+\widehat{X}+\widehat{D}$; $\widehat{U}$ |         CAS, 1h, 1p         |

:::

ORCA 已实现三种 MR-EOM-CC 方法，可进行 MR-EOM-T|T$^\dagger$-h-v、MR-EOM-T|T$^\dagger$|SXD-h-v 和 MR-EOM-T|T$^\dagger$|SXD|U-h-v 计算。下面说明这些方法的命名约定。每种 MR-EOM-CC 方法由一系列变换定义，名称中用竖线分隔各次变换。例如，T|T$^\dagger$|SXD 表示先作 T 变换，再作 T$^\dagger$ 变换，最后作 SXD 变换。h-v 表示在进行 MRCI 对角化之前，对变换后的哈密顿算符矩阵元进行了厄米化（h）和顶点对称化（v），详见文献 {cite}`huntington2015mreom_bench`。实质上，这要求变换后的哈密顿算符矩阵元满足双电子积分的完整八重对称性，并要求其中的一体矩阵元满足厄米性。{numref}`table:mreom.details` 汇总了这三种 MR-EOM-CC 方法，列出了在 ORCA 输入首行启动计算所用的关键词、涉及的各个算符以及最终对角化空间包含的组态。由此可见，MR-EOM-T|T$^\dagger$|SXD|U-h-v 的计算效率最高，因为其最终对角化空间除 CAS 组态外仅包含 1h 和 1p 组态。

以下是 `%mdci` 块中控制 MR-EOM-CC 计算的几个重要关键词，所列数值均为默认值：

```orca
%mdci
  STol              1e-7        #Convergence Tolerance on Residual Equations
  MaxIter           100         #Maximum Number of Iterations
  DoSingularPT      false       #Activate the Singular PT/Projection Procedure
  SingularPTThresh  0.01        #Threshold for the Singular PT/Projection
                                #Procedure
  PrintOrbSelect    false       #Print the Eigenvalues of the Orbital Selection
                                #Densities (and R_core and R_virt values)
                                #and Terminate the Calculation
  CoreThresh        0.0         #Core Orbital Selection Threshold
  VirtualThresh     1.0         #Virtual Orbital Selection Threshold
end
```

如下文所述，在简式输入行中加入 `!OrbitalSelection` 可启用轨道选择。CASSCF 和 MRCI 模块的专用关键词分别见 {numref}`sec:modelchemistries.casscf` 和 {numref}`sec:modelchemistries.mrci`。在 MR-EOM-T|T$^\dagger$-h-v 和 MR-EOM-T|T$^\dagger$|SXD-h-v 计算中，可更改最终 MRCI 对角化采用的默认激发类别。为此，在指定多重度的块中设置 `excitations none`，再显式设置各激发标志。例如，若要在最终对角化空间中包含 1h、1p、1h1p、2h 和 2h1p 激发，可采用如下输入（此处以 CAS(6,4) 为参考，求取 6 个单重态）：

```orca
%mrci
    newblock 1 *
        excitations none
        Flags[is]   1
        Flags[sa]   1
        Flags[ia]   1
        Flags[ijss] 1
        Flags[ijsa] 1
        nroots      6
        refs
            cas(6,4)
        end
    end
end
```

(sec:modelchemistries.mreom.details.calc)=
### MR-EOM-CC 计算步骤

下面以 MR-EOM-T|T$^{\dagger}$|SXD|U-h-v 理论水平下中性 Fe 原子的激发能计算为例，说明典型 MR-EOM-CC 计算的各个步骤。

(sec:modelchemistries.mreom.calc.sacas)=
#### 态平均 CASSCF 计算

首先应为后续 MR-EOM-CC 计算确定合适的态平均 CASSCF 参考波函数。选择参与态平均的 CAS 态时，通常只需纳入少数低能多重态，其组态特征应能代表最终 MR-EOM 计算所要求取的更多电子态。中性 Fe 原子的电子态通常具有 4s$^2$3d$^6$ 或 4s$^1$3d$^7$ 特征。根据 NIST 原子光谱数据库 {cite}`nist_atomic_spectra,nave1994Fe`，最低的 $^5$D 多重态具有 4s$^2$3d$^6$ 特征，较高的 $^5$F 多重态具有 4s$^1$3d$^7$ 特征。因此，可以进行包含 $^5$D 和 $^5$F 态的态平均 CASSCF(8,6) 计算（8 个电子分布在 4s 和 3d 共 6 个轨道中），并选取适当的权重，使 4s 轨道的平均占据数为 1.5。如文献 {cite}`liu2015mreom_bench` 所述，这样可避免态平均偏向两种 4s 占据组态中的任何一种。这里采用二阶 DKH 方法（见 {ref}`sec:essentials.relativistic.dkh`）计入相对论效应，并使用 Def2-TZVPP 基组（具体为经相对论重新收缩的 DKH-Def2-TZVPP 基组，见 {numref}`sec:essentials.basisset`）进行态平均 CASSCF 计算。态平均 CASSCF(8,6) 计算的输入文件如下：

```orcainput
!CASSCF DKH-Def2-TZVPP VeryTightSCF DKH

%casscf
  nel 8
  norb 6
  mult 5
  nroots 12
  weights[0] = 0.7, 0.7, 0.7, 0.7, 0.7, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5
end

* xyz 0 5
  Fe 0.000000 0.000000 0.000000
end
```

这里求取了 12 个五重态（即能量最低的 $^5$D 和 $^5$F 多重态的分量），其中 5 个 $^5$D 态各取权重 0.7，7 个 $^5$F 态各取权重 0.5，使 4s 轨道的平均占据数为 1.5。计算收敛后，应检查 CASSCF 最后一次宏迭代的输出（本例为第 8 次）。结果如下：

```orca
MACRO-ITERATION   8:
   --- Inactive Energy E0 = -1249.82392764 Eh
   --- All densities will be recomputed
CI-ITERATION   0:
 -1271.258899450   0.000000000001 (    0.00)
 -1271.258899450   0.000000000001
 -1271.258899450   0.000000000001
 -1271.258899450   0.000000000001
 -1271.258899450   0.000000000001
 -1271.186288591   0.000000000001
 -1271.186288591   0.000000000001
 -1271.186288591   0.000000000002
 -1271.186288591   0.000000000001
 -1271.186288591   0.000000000001
 -1271.186288591   0.000000000001
 -1271.186288591   0.000000000001
   CI-PROBLEM SOLVED
   DENSITIES MADE
   E(CAS)= -1271.222594021 Eh DE=   -1.591616e-12
   --- Energy gap subspaces: Ext-Act = 0.276   Act-Int = 2.469
   N(occ)=  1.50000 1.30000 1.30000 1.30000 1.30000 1.30000
   ||g|| =     4.669702e-05 Max(G)=    1.104493e-05 Rot=68,1
```

`CI-ITERATION 0` 下方列出了最终的 CAS-CI 能量，其简并情况符合预期：5 个态的能量为 `-1271.258899450`，7 个态的能量为 `-1271.186288591`。输出还列出了最终的态平均 CASSCF 能量（`E(CAS)= -1271.222594021`）和占据数（`N(occ)= 1.50000 1.30000 1.30000 1.30000 1.30000 1.30000`）。正如预期，4s 轨道的占据数为 1.5，每个 3d 轨道的占据数均为 1.3。

#### 选择 MR-EOM-CC 计算所包含的态

得到满意的 CASSCF 参考波函数后，下一步是确定 MR-EOM-CC 计算应包含多少个态。据 NIST 原子光谱数据库，具有 4s$^2$3d$^6$ 或 4s$^1$3d$^7$ 特征的较高能态为单重态、三重态或五重态。为确定每个多重度块应包含的态数，可以进行一次开销较小的 CAS-CI 计算。为此，读入前一步 CASSCF 计算所得的轨道（此处保存在 `CAS.gbw` 文件中），并使用 `NoIter` 关键词，使态平均 CASSCF 计算仅进行一次迭代：

```orcainput
!CASSCF DKH-Def2-TZVPP ExtremeSCF DKH NoIter

!MOREAD
%moinp "CAS.gbw"

%casscf
  nel 8
  norb 6
  mult 5,3,1
  nroots 15,90,55
end

* xyz 0 5
  Fe 0.000000 0.000000 0.000000
end
```

经过试算，这里选取了 15 个五重态、90 个三重态和 55 个单重态。计算必须达到足够高的能量，以涵盖所有感兴趣的态，同时必须纳入各多重态的全部分量。因此，可能需要重复上述过程几次，才能为各多重态选定适当的态数。应分析输出文件中的 `SA-CASSCF TRANSITION ENERGIES` 部分。上述计算的结果如下（此处仅列出前 33 个根的 CAS-CI 能量）：

```orca
-----------------------------
SA-CASSCF TRANSITION ENERGIES
------------------------------

LOWEST ROOT (ROOT 0 ,MULT 5) =  -1271.258899450 Eh -34592.713 eV

STATE   ROOT MULT  DE/a.u.    DE/eV    DE/cm**-1
   1:    1    5   0.000000     0.000      0.0
   2:    2    5   0.000000     0.000      0.0
   3:    3    5   0.000000     0.000      0.0
   4:    4    5   0.000000     0.000      0.0
   5:    5    5   0.072611     1.976  15936.2
   6:    6    5   0.072611     1.976  15936.2
   7:    7    5   0.072611     1.976  15936.2
   8:    8    5   0.072611     1.976  15936.2
   9:    9    5   0.072611     1.976  15936.2
  10:   10    5   0.072611     1.976  15936.2
  11:   11    5   0.072611     1.976  15936.2
  12:    0    3   0.092859     2.527  20380.2
  13:    1    3   0.092859     2.527  20380.2
  14:    2    3   0.092859     2.527  20380.2
  15:    3    3   0.092859     2.527  20380.2
  16:    4    3   0.092859     2.527  20380.2
  17:    5    3   0.092859     2.527  20380.2
  18:    6    3   0.092859     2.527  20380.2
  19:    7    3   0.092859     2.527  20380.2
  20:    8    3   0.092859     2.527  20380.2
  21:    9    3   0.092859     2.527  20380.2
  22:   10    3   0.092859     2.527  20380.2
  23:   11    3   0.101848     2.771  22353.1
  24:   12    3   0.101848     2.771  22353.1
  25:   13    3   0.101848     2.771  22353.1
  26:   14    3   0.101848     2.771  22353.1
  27:   15    3   0.101848     2.771  22353.1
  28:   16    3   0.101848     2.771  22353.1
  29:   17    3   0.101848     2.771  22353.1
  30:   18    3   0.102559     2.791  22509.1
  31:   19    3   0.102559     2.791  22509.1
  32:   20    3   0.102559     2.791  22509.1
```

#### 运行 MR-EOM-CC 计算

选定合适的 CASSCF 参考波函数和待求的态之后，即可进行 MR-EOM 计算。以下输入文件对中性 Fe 原子的 15 个五重态、90 个三重态和 55 个单重态进行 MR-EOM-T|T$^\dagger$|SXD|U-h-v 计算，其中 CASSCF 轨道从 `CAS.gbw` 读入：

```orcainput
!MR-EOM  DKH-Def2-TZVPP VeryTightSCF DKH

!MOREAD
%moinp "CAS.gbw"

%method frozencore fc_ewin end

%casscf
  nel 8
  norb 6
  mult 5
  nroots 12
  weights[0] = 0.7, 0.7, 0.7, 0.7, 0.7, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5
end

%mdci
  ewin -6, 10000
  STol 1e-7
end

%mrci
  ewin -6, 10000
  MaxIter 200
  newblock 5 *
    nroots 15
    refs cas(8,6) end
  end
  newblock 3 *
    nroots 90
    refs cas(8,6) end
  end
  newblock 1 *
    nroots 55
    refs cas(8,6) end
  end
end

* xyz 0 5
  Fe 0.000000 0.000000 0.000000
end
```

默认的冻结芯设置会将 3p 轨道排除在相关处理之外，因此这里指定了能量窗口（即在 `%mdci` 和 `%mrci` 块中都加入 `ewin -6, 10000`），以便在本次计算中计入这些轨道。{numref}`sec:modelchemistries.mreom` 已详细讨论 MR-EOM-CC 的输入和输出，此处不再赘述。需要再次强调，每次计算都应检查 T、S 和 U 振幅的最大绝对值。理想情况下，这些值应小于 0.1，且不应超过 0.15。若某些振幅的绝对值超过 0.15，可能需要重新考虑 CAS 的选取和所用权重。对于 T 振幅，还可采用下文 {numref}`sec:modelchemistries.mreom.singularpt` 所述的投影／奇异振幅微扰处理方案。

如 {numref}`sec:modelchemistries.mreom` 所述，激发能列在 `TRANSITION ENERGIES` 标题下。本例的计算结果如下（此处仅列出 33 个态的结果）：

```orca
-------------------
TRANSITION ENERGIES
-------------------

The lowest energy is  -1271.833871822 Eh

State Mult Irrep Root Block    mEh          eV      1/cm
  0    5    -1    0    0      0.000      0.000       0.0
  1    5    -1    1    0      0.000      0.000       0.0
  2    5    -1    2    0      0.000      0.000       0.0
  3    5    -1    3    0      0.000      0.000       0.0
  4    5    -1    4    0      0.000      0.000       0.0
  5    5    -1    5    0     33.901      0.922    7440.4
  6    5    -1    6    0     33.901      0.922    7440.4
  7    5    -1    7    0     33.901      0.922    7440.4
  8    5    -1    8    0     33.901      0.922    7440.4
  9    5    -1    9    0     33.901      0.922    7440.4
 10    5    -1   10    0     33.901      0.922    7440.4
 11    5    -1   11    0     33.901      0.922    7440.4
 12    3    -1    0    1     54.743      1.490   12014.8
 13    3    -1    1    1     54.743      1.490   12014.8
 14    3    -1    2    1     54.743      1.490   12014.8
 15    3    -1    3    1     54.743      1.490   12014.8
 16    3    -1    4    1     54.743      1.490   12014.8
 17    3    -1    5    1     54.743      1.490   12014.8
 18    3    -1    6    1     54.743      1.490   12014.8
 19    5    -1   12    0     78.790      2.144   17292.5
 20    5    -1   13    0     78.790      2.144   17292.5
 21    5    -1   14    0     78.790      2.144   17292.5
 22    3    -1    7    1     95.413      2.596   20940.8
 23    3    -1    8    1     95.413      2.596   20940.8
 24    3    -1    9    1     95.413      2.596   20940.8
 25    3    -1   10    1     95.413      2.596   20940.8
 26    3    -1   11    1     95.413      2.596   20940.8
 27    3    -1   12    1     95.413      2.596   20940.8
 28    3    -1   13    1     95.413      2.596   20940.8
 29    3    -1   14    1     95.413      2.596   20940.8
 30    3    -1   15    1     95.413      2.596   20940.8
 31    3    -1   16    1     95.413      2.596   20940.8
 32    3    -1   17    1     95.413      2.596   20940.8
```

还应逐态检查参考权重，因为 MR-EOM 理论只能准确描述由参考空间组态主导的态。参考权重通常应大于或接近 0.9。MRCI 过程收敛后，各多重度块的 `CI-RESULTS` 标题下列出了各态的能量和参考权重（详见 {numref}`sec:modelchemistries.mreom`）。

### 在 MR-EOM-CC 计算中近似计入自旋–轨道耦合效应

利用 MRCI 模块的 SOC 子模块，可以在 MR-EOM-CC 计算中近似计入自旋–轨道耦合效应。这可以视为 MR-EOM-CC 对自旋–轨道耦合效应的一阶近似。更严格的处理需要考虑自旋–轨道耦合算符的各次相似变换。MRCI 模块的 SOC 子模块已在 {numref}`sec:modelchemistries.mrci.soc` 中详细介绍，在 MR-EOM 框架内的用法完全相同。下面仍以上一节的中性 Fe 原子为例，计算自旋–轨道耦合对其激发光谱的影响。输入文件如下：

```orcainput
!MR-EOM DKH-Def2-TZVPP ExtremeSCF DKH

%method frozencore fc_ewin end

%casscf
  nel 8
  norb 6
  mult 5
  nroots 12
  weights[0] = 0.7, 0.7, 0.7, 0.7, 0.7, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5
  etol 1e-12
  gtol 1e-12
end

%mdci
  ewin -6, 10000
  MaxIter 300
  STol 1e-12
end

%mrci
  ewin -6, 10000
  MaxIter 200
  newblock 5 *
    nroots 15
    refs cas(8,6) end
  end
  newblock 3 *
    nroots 90
    refs cas(8,6) end
  end
  newblock 1 *
    nroots 55
    refs cas(8,6) end
  end
  soc
    dosoc true  #include spin-orbit coupling effects
  end
end

* xyz 0 5
  Fe 0.000000 0.000000 0.000000
end
```

与 {numref}`sec:modelchemistries.mreom.calc` 中的计算相比，这里收紧了各个环节的收敛阈值：使用 `ExtremeSCF` 关键词，将 `etol` 和 `gtol`（CASSCF 能量和轨道梯度的收敛容差）均设为 $1 \times 10^{-12}$，并将 MR-EOM-CC 振幅迭代的残差收敛容差设为 $1 \times 10^{-12}$。使用 `ExtremeSCF` 后，MRCI 计算中能量（`Etol`）与残差（`Rtol`）的收敛容差也均设为 $1 \times 10^{-12}$。如此严格的收敛阈值并非必需，这里采用它们是为了尽可能保持各多重态的简并性。经自旋–轨道耦合校正的 MR-EOM-CC 光谱输出在 `SOC CORRECTED ABSORPTION SPECTRUM VIA TRANSITION DIPOLE MOMENTS` 标题下：

```orca
--------------------------------------------------------------------------------------------------------
      SOC CORRECTED ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS    
--------------------------------------------------------------------------------------------------------
      Transition         Energy     Energy  Wavelength fosc(D2)      D2       |DX|      |DY|      |DZ|  
                          (eV)      (cm-1)    (nm)  (*population)  (au**2)    (au)      (au)      (au)  
--------------------------------------------------------------------------------------------------------
```

采用 MR-EOM-T|T$^\dagger$|SXD-h-v 方法并计入 1h1p 激发，可得到更准确的结果，但计算开销也显著增加。如前所述，要进行 MR-EOM-T|T$^\dagger$|SXD-h-v 计算，必须在输入首行指定关键词 `MR-EOM-T|Td|SXD`。为在 MRCI 计算的每个多重度块中启用 1h1p 激发，`%mrci` 块应写为：

```orca
%mrci
  ewin -6, 10000
  MaxIter 200
  newblock 5 *
    nroots 15
    excitations none
    Flags[is] 1
    Flags[sa] 1
    Flags[ia] 1
    Flags[ijss] 1
    refs cas(8,6) end
  end
  newblock 3 *
    nroots 90
    excitations none
    Flags[is] 1
    Flags[sa] 1
    Flags[ia] 1
    Flags[ijss] 1
    refs cas(8,6) end
  end
  newblock 1 *
    nroots 55
    excitations none
    Flags[is] 1
    Flags[sa] 1
    Flags[ia] 1
    Flags[ijss] 1
    refs cas(8,6) end
  end
  soc
    dosoc true
  end
end
```

这里用 `excitations none` 将默认激发标志全部设为 false，再手动将 1h（`Flags[is]`）、1p（`Flags[sa]`）、1h1p（`Flags[ia]`）和 2h（`Flags[ijss]`）激发标志设为 true。

:::{warning}
-   目前，MR-EOM-T|T$^\dagger$|SXD|U-h-v 计算的最终 MRCI 步骤仅支持默认激发类别（1h 和 1p）。其他激发标志设置都会被自动覆盖，恢复为默认值。

-   对于 MR-EOM-CC 计算，目前仅测试过自旋–轨道耦合效应。MRCI 模块的其他功能（例如自旋–自旋耦合、磁性质计算等）在 MR-EOM 计算中的应用尚未经测试。
:::

(sec:modelchemistries.mreom.singularpt)=
### 用投影与微扰方法处理近奇异振幅，解决 T 振幅迭代的收敛问题

在某些情况下，可能出现近奇异的 T$_2$ 振幅（其绝对值往往很大，但也有例外），使 T 振幅方程难以收敛。为解决此类问题，有时需要舍弃部分振幅。近奇异的 T$_2$ 振幅具有 $t^{ab}_{wx}$ 的形式，其中活性轨道对（$w,x$）对应于二体约化密度矩阵（RDM）的一个较小本征值（即轨道对占据数 $n_{wx}$）。若存在近奇异振幅，可采用奇异振幅微扰／投影方案（即文献 {cite}`datta2011pICMRCC` 中的方案 I），以二体 RDM 为度量矩阵，将这些近奇异振幅投影出去并以适当的微扰估计值替代。第一个例子是以下环戊二烯分子的计算：

```orcainput
!MR-EOM def2-SVP VeryTightSCF

%casscf
  nel 4
  norb 4
  nroots 2
  mult 3
end

%mdci
  STol 1e-7
  MaxIter 60
end

%mrci
  newblock 1 *
    nroots 3
    refs cas(4,4) end
  end
  newblock 3 *
    nroots 3
    refs cas(4,4) end
  end
end

* xyz 0 3
  H       -0.879859        0.000000        1.874608
  H        0.879859        0.000000        1.874608
  H        0.000000        2.211693        0.612518
  H        0.000000       -2.211693        0.612518
  H        0.000000        1.349811       -1.886050
  H        0.000000       -1.349811       -1.886050
  C        0.000000        0.000000        1.215652
  C        0.000000       -1.177731        0.285415
  C        0.000000        1.177731        0.285415
  C        0.000000       -0.732372       -0.993420
  C        0.000000        0.732372       -0.993420
*
```

T 振幅经过 60 次迭代仍未收敛，也没有趋于收敛的迹象：最终最大残差为 0.000458135，且迭代过程有相当长一段呈振荡行为。检查绝对值最大的 T 振幅：

```orca
--------------------
LARGEST T AMPLITUDES
--------------------
  19-> 24  19-> 24       0.043103
  19-> 23  19-> 23       0.031162
  11-> 25  11-> 25       0.028458
  19-> 41  19-> 41       0.027950
  11-> 47  11-> 47       0.027026
  19-> 22  19-> 22       0.025163
  19-> 21  19-> 21       0.022167
  15-> 26  15-> 26       0.022084
  11-> 47  11-> 25       0.022033
  11-> 25  11-> 47       0.022033
  19-> 24  19-> 29       0.021769
  19-> 29  19-> 24       0.021769
  19-> 36  19-> 36       0.020986
  17-> 38  17-> 38       0.019743
  19-> 41  16-> 36       0.019107
  18-> 40  18-> 40       0.017949
```

可以看到，振幅并无异常大的值。在 `%mdci` 块中加入 `DoSingularPT true` 即可启用奇异振幅微扰／投影方案：

```orca
%mdci
  STol 1e-7
  MaxIter 60
  DoSingularPT true
end
```

重新计算后，T 振幅经过 22 次迭代即成功收敛。再看绝对值最大的 T 振幅：

```orca
--------------------
LARGEST T AMPLITUDES
--------------------
  11-> 25  11-> 25       0.028440
  11-> 47  11-> 47       0.027027
  15-> 26  15-> 26       0.022069
  11-> 47  11-> 25       0.022031
  11-> 25  11-> 47       0.022031
  19-> 41  19-> 41       0.020463
  17-> 38  17-> 38       0.018288
  11-> 43  11-> 43       0.017250
  11-> 39  11-> 39       0.016838
  15-> 27  15-> 27       0.016001
  13-> 26  13-> 26       0.015985
  16-> 36  16-> 36       0.015759
  19-> 41  16-> 36       0.015697
  18-> 40  18-> 40       0.015376
  17-> 31  17-> 31       0.015074
  18-> 40  17-> 38       0.014470
```

与活性轨道对 $(w,x)=(19,19)$ 对应的振幅大多已从列表中消失，因为这些近奇异振幅已被投影出去。列表中仅余的一项是投影后的微扰估计值（即 `19-> 41 19-> 41 0.020463`）。

默认情况下，启用奇异振幅微扰／投影方案后，凡轨道对占据数满足 $n_{wx}<0.01$（即 `SingularPTThresh = 0.01`）的振幅 $t^{ab}_{wx}$，均以微扰振幅替代。然而在某些情况下，为使计算收敛，可能需要将 `SingularPTThresh` 调高至默认值以上。二茂铁分子便是一例。考虑以下计算：

```orcainput
!MR-EOM def2-SVP

%casscf
  nel 6
  norb 5
  mult  1,3
  nroots 5,6
end

%mdci
  DoSingularPT true
  MaxIter 50
end

%mrci
  newblock 1 *
    nroots 18
    refs cas(6,5) end
  end
  newblock 3 *
    nroots 10
    refs cas(6,5) end
  end
end

* xyz 0 1
  Fe 0.000000  0.000000  0.000000
  C  0.000000  1.220080  1.650626
  C -1.160365  0.377025  1.650626
  C -0.717145 -0.987065  1.650626
  C  0.717145 -0.987065  1.650626
  C  1.160365  0.377025  1.650626
  C  0.000000  1.220080 -1.650626
  C  1.160365  0.377025 -1.650626
  C  0.717145 -0.987065 -1.650626
  C -0.717145 -0.987065 -1.650626
  C -1.160365  0.377025 -1.650626
  H  0.000000  2.306051  1.635648
  H -2.193184  0.712609  1.635648
  H -1.355463 -1.865634  1.635648
  H  1.355463 -1.865634  1.635648
  H  2.193184  0.712609  1.635648
  H  0.000000  2.306051 -1.635648
  H  2.193184  0.712609 -1.635648
  H  1.355463 -1.865634 -1.635648
  H -1.355463 -1.865634 -1.635648
  H -2.193184  0.712609 -1.635648
end
```

尽管启用了奇异振幅微扰／投影方案，T 振幅经过 50 次迭代仍未收敛。如果在 `%mdci` 块中加入 `SingularPTThresh 0.05`，将 `SingularPTThresh` 增至 0.05：

```orca
%mdci
  DoSingularPT true
  SingularPTThresh 0.05
  MaxIter 50
end
```

T 振幅便可在 25 次迭代内收敛。

总之，T 振幅迭代偶尔会出现不收敛的情况。此时可启用奇异振幅微扰／投影方案（`DoSingularPT true`）来解决收敛困难。有时还需调整该方案的阈值（`SingularPTThresh`）才能收敛，二茂铁便是一例。如果增大阈值后仍不收敛，可能需要重新选取用于态平均的 CAS。

(sec:modelchemistries.mreom.orbitalselect)=
## 通过轨道选择提高 MR-EOM 激发光谱计算的效率

如文献 {cite}`huntington2015mreom_orb_select` 所述，ORCA 的 MR-EOM 实现提供了一种轨道筛选方案，可以舍弃对于描述目标激发态不重要的非活性轨道和虚轨道。非活性芯轨道的选择依据是下列芯轨道选择密度矩阵的本征值：

$$D_{i'j'}=D^{t}_{i'j'}+\frac{\text{Tr}\left( D^t \right)}{\text{Tr}\left( D^s \right)+\text{Tr}\left( D^u \right)}\left( D^s_{i'j'}+D^u_{i'j'} \right),$$ (os_eq1)

其中，

$$\begin{aligned}
D^t_{i'j'}&=\sum_{w,a,b}t_{i'w}^{ab^{(1) }}\left( 2t_{j'w}^{ab^{(1) }}-t_{j'w}^{ba^{(1) }} \right), \\
D^s_{i'j'}&=\sum_{k,w,a}\Big[s_{i'k}^{aw^{(1) }}\left(2_{j'k}^{aw^{(1) }}-s_{kj'}^{aw^{(1) }}\right)+s_{ki'}^{aw^{(1) }}\left(2s_{kj'}^{aw^{(1) }}-s_{j'k}^{aw^{(1) }}\right) \Big], \\
D^u_{i'j'}&=\sum_{k',w,x}u_{i'k'}^{wx^{(1) }}\left( 2u_{j'k'}^{wx^{(1) }}-u_{k'j'}^{wx^{(1) }} \right),\end{aligned}$$

以上三项分别是一阶振幅 $t_{i'w}^{ab^{(1) }}$、$s_{i'k}^{aw^{(1) }}$ 和 $u_{i'k'}^{wx^{(1) }}$ 的贡献（注意，每个振幅都至少有一个活性轨道指标）。类似地，虚轨道的选择依据是以下虚轨道选择密度矩阵的本征值：

$$\rho_{ab}=\rho^t_{ab}+\frac{\text{Tr}\left( \rho^t \right)}{\text{Tr}\left( \rho^s \right)} \rho^s_{ab},$$ (os_eq5)

其中，一阶 $T_2$ 振幅的贡献 $\rho^t$ 为

$$\rho^t_{ab}=\sum_{k,w,c}t_{wk}^{ac^{(1) }}\left( 2t_{wk}^{bc^{(1) }}-t_{wk}^{cb^{(1) }}\right) +\sum_{i',w,c}t_{i'w}^{ac^{(1) }}\left( 2t_{i'w}^{bc^{(1) }}-t_{i'w}^{cb^{(1) }} \right),$$ (os_eq6)

一阶 $S_2$ 振幅的贡献 $\rho^s$ 为

$$\rho^s_{ab}=\sum_{i',k,w}s_{i'k}^{aw^{(1) }}\left( 2s_{i'k}^{bw^{(1) }}-s_{ki'}^{bw^{(1) }} \right)+\sum_{i',w,x}s_{xi'}^{aw^{(1) }}\left( 2s_{xi'}^{bw^{(1) }}-s_{i'x}^{bw^{(1) }} \right).$$ (os_eq7)

将芯轨道选择密度矩阵 $D_{i'j'}$ 和虚轨道选择密度矩阵 $\rho_{ab}$ 分别对角化，可得到两组本征值 $\{\lambda_{i'}\}$ 和 $\{\lambda_a\}$。实际应用中，可计算以下两个比值：

$$\mathcal{R}_{\text{core} }=\frac{\sum_{i'=0}^{n_{\text{core} }^{\text{excluded} }} \lambda_{i'} }{\sum_{i'=0}^{n_{\text{core} }}
\lambda_{i'} } \times 100\%, $$ (os_eq8)

$$\mathcal{R}_{\text{virt} }=\frac{\sum_{a=0}^{n_{\text{virt} }^{\text{excluded} }}
\lambda_{a} }{\sum_{a=0}^{n_{\text{virt} }}
\lambda_{a} } \times 100\%, $$ (os_eq9)

二者分别表示被剔除的本征值之和占相应子空间全部本征值之和的百分比。如下文所述，芯轨道子空间和虚轨道子空间中的轨道均按相应比值选取。

在输入首行加入关键词 `OrbitalSelection` 即可启用轨道选择，例如：

```orca
! MR-EOM-CC  def2-TZVPP VeryTightSCF OrbitalSelection
```

`CoreThresh` 和 `VirtualThresh` 两个阈值参数分别决定舍弃哪些非活性芯轨道和虚轨道。具体而言，舍弃所有满足 $\mathcal{R_{\text{core} }}<$ `CoreThresh` 的非活性芯轨道（$\mathcal{R_{\text{core} }}$ 定义见式 {eq}`os_eq8`），以及所有满足 $\mathcal{R_{\text{virt} }}<$ `VirtualThresh` 的虚轨道（$\mathcal{R_{\text{virt} }}$ 定义见式 {eq}`os_eq9`）。默认阈值为 `CoreThresh = 0.0`（不筛除芯轨道）和 `VirtualThresh = 1.0`。可在 `%mdci` 块中重新指定参数值：

```orca
%mdci
  CoreThresh 1.0
  VirtualThresh 1.0
end
```

仍以前一节（{ref}`sec:modelchemistries.mreom.singularpt`）的二茂铁计算为例，这里按默认阈值启用轨道选择：

```orcainput
!MR-EOM def2-SVP OrbitalSelection

%casscf
  nel 6
  norb 5
  mult   1,3
  nroots 5,6
end

%mdci
  DoSingularPT true
  SingularPTThresh 0.05
  MaxIter 50
end

%mrci
  newblock 1 *
    nroots 18
    refs cas(6,5) end
  end
  newblock 3 *
    nroots 10
    refs cas(6,5) end
  end
end

* xyz 0 1
  Fe 0.000000  0.000000  0.000000
  C  0.000000  1.220080  1.650626
  C -1.160365  0.377025  1.650626
  C -0.717145 -0.987065  1.650626
  C  0.717145 -0.987065  1.650626
  C  1.160365  0.377025  1.650626
  C  0.000000  1.220080 -1.650626
  C  1.160365  0.377025 -1.650626
  C  0.717145 -0.987065 -1.650626
  C -0.717145 -0.987065 -1.650626
  C -1.160365  0.377025 -1.650626
  H  0.000000  2.306051  1.635648
  H -2.193184  0.712609  1.635648
  H -1.355463 -1.865634  1.635648
  H  1.355463 -1.865634  1.635648
  H  2.193184  0.712609  1.635648
  H  0.000000  2.306051 -1.635648
  H  2.193184  0.712609 -1.635648
  H  1.355463 -1.865634 -1.635648
  H -1.355463 -1.865634 -1.635648
  H -2.193184  0.712609 -1.635648
end
```

轨道选择的详细信息列在 `ORBITAL SELECTION` 标题下：

```orca
------------------------------------------------
ORBITAL SELECTION
------------------------------------------------

T1 is NOT used in the construction of the orbital selection densities
Factor (in percent) for inactive (core) orbital selection       ...      0.000000000
Factor (in percent) for virtual orbital selection               ...      1.000000000
Inactive orbitals before selection:    15 ...   44 ( 30 MO's/ 60 electrons)
Virtual orbitals before selection:     50 ...  220 (171 MO's              )
Inactive orbitals after selection:     15 ...   44 ( 30 MO's/ 60 electrons)
Virtual orbitals after selection:      50 ...  126 ( 77 MO's              )

-------------------------------------------
TIMINGS FOR THE ORBITAL SELECTION PROCEDURE
-------------------------------------------

Total Time for Orbital Selection            ...       61.470 sec

First Half Transformation                   ...       58.041 sec ( 94.4%)
Second Half Transformation                  ...        1.789 sec (  2.9%)
Formation of Orbital Selection Densities    ...        1.629 sec (  2.7%)
Core Orbital Selection                      ...        0.000 sec (  0.0%)
Virtual Orbital Selection                   ...        0.003 sec (  0.0%)
Finalization of Orbitals                    ...        0.006 sec (  0.0%)
```

轨道选择前有 171 个虚轨道，选择后保留 77 个，共舍弃 94 个，超过半数。常规计算（不进行轨道选择）耗时 149373 秒，所得激发能如下：

```orca
-------------------
TRANSITION ENERGIES
-------------------

The lowest energy is  -1648.190045042 Eh

State Mult Irrep Root Block    mEh          eV      1/cm
  0    1    -1    0    0      0.000      0.000       0.0
  1    3    -1    0    1     65.110      1.772   14289.9
  2    3    -1    1    1     65.110      1.772   14289.9
  3    3    -1    2    1     70.413      1.916   15454.0
  4    3    -1    3    1     70.413      1.916   15454.0
  5    3    -1    4    1     95.979      2.612   21065.0
  6    3    -1    5    1     95.979      2.612   21065.0
  7    1    -1    1    0    105.302      2.865   23111.1
  8    1    -1    2    0    105.302      2.865   23111.1
  9    1    -1    3    0    107.034      2.913   23491.4
 10    1    -1    4    0    107.034      2.913   23491.4
 11    1    -1    5    0    160.595      4.370   35246.6
 12    1    -1    6    0    160.596      4.370   35246.6
 13    3    -1    6    1    164.694      4.482   36146.1
 14    3    -1    7    1    165.379      4.500   36296.6
 15    3    -1    8    1    165.379      4.500   36296.6
 16    3    -1    9    1    171.464      4.666   37632.1
 17    1    -1    7    0    208.587      5.676   45779.6
 18    1    -1    8    0    208.587      5.676   45779.6
 19    1    -1    9    0    213.093      5.799   46768.6
 20    1    -1   10    0    213.093      5.799   46768.6
 21    1    -1   11    0    216.225      5.884   47456.0
 22    1    -1   12    0    220.230      5.993   48334.9
 23    1    -1   13    0    220.230      5.993   48334.9
 24    1    -1   14    0    224.583      6.111   49290.3
 25    1    -1   15    0    224.583      6.111   49290.3
 26    1    -1   16    0    237.914      6.474   52216.0
 27    1    -1   17    0    237.914      6.474   52216.0
```

启用轨道选择后，计算耗时 28977 秒（约加速 5 倍），所得激发能如下：

```orca
-------------------
TRANSITION ENERGIES
-------------------

The lowest energy is  -1647.788478559 Eh

State Mult Irrep Root Block    mEh          eV      1/cm
  0    1    -1    0    0      0.000      0.000       0.0
  1    3    -1    0    1     65.112      1.772   14290.4
  2    3    -1    1    1     65.134      1.772   14295.3
  3    3    -1    2    1     70.520      1.919   15477.3
  4    3    -1    3    1     70.520      1.919   15477.3
  5    3    -1    4    1     96.105      2.615   21092.7
  6    3    -1    5    1     96.134      2.616   21099.0
  7    1    -1    1    0    105.415      2.868   23136.0
  8    1    -1    2    0    105.450      2.869   23143.5
  9    1    -1    3    0    107.294      2.920   23548.3
 10    1    -1    4    0    107.294      2.920   23548.3
 11    1    -1    5    0    161.082      4.383   35353.4
 12    1    -1    6    0    161.094      4.384   35356.0
 13    3    -1    6    1    164.786      4.484   36166.4
 14    3    -1    7    1    165.465      4.503   36315.4
 15    3    -1    8    1    165.465      4.503   36315.5
 16    3    -1    9    1    171.542      4.668   37649.1
 17    1    -1    7    0    208.853      5.683   45838.0
 18    1    -1    8    0    208.853      5.683   45838.0
 19    1    -1    9    0    213.419      5.807   46840.1
 20    1    -1   10    0    213.419      5.807   46840.1
 21    1    -1   11    0    216.526      5.892   47521.9
 22    1    -1   12    0    220.611      6.003   48418.4
 23    1    -1   13    0    220.611      6.003   48418.5
 24    1    -1   14    0    225.135      6.126   49411.5
 25    1    -1   15    0    225.136      6.126   49411.5
 26    1    -1   16    0    238.388      6.487   52320.1
 27    1    -1   17    0    238.388      6.487   52320.1
```

经过轨道选择所得的激发能与常规计算结果非常一致。然而，由于目前尚未实现对总能量的校正，两者的总能量相差很大。因此，应特别注意以下限制。

警告

-   轨道选择仅应用于计算激发能。采用轨道选择计算的总能量未经校正，可能与常规计算结果相差很大。

此外，还可在 `%mdci` 块中加入关键词 `PrintOrbSelect`，输出非活性芯轨道和虚轨道选择密度矩阵的本征值，以及式 {eq}`os_eq8` 和式 {eq}`os_eq9` 分别定义的 $\mathcal{R}_{\text{core} }$ 和 $\mathcal{R}_{\text{virt} }$ 的相应值。若要调整 `CoreThresh` 和 `VirtualThresh` 以手动选择舍弃哪些轨道，可参考这些输出。请注意，程序输出这些信息后即终止。在二茂铁的例子中，若将 `%mdci` 块改为

```orca
%mdci
  DoSingularPT true
  SingularPTThresh 0.05
  MaxIter 50
  PrintOrbSelect True
end
```

则输出文件的 `ORBITAL SELECTION` 部分将列出以下信息（此处仅列出虚轨道选择密度矩阵的前 50 个本征值）：

```orca
Eigenvalues and corresponding R_core values for the core orbital selection density

Orbital        Eigenvalue        R_core
   0           0.00026936        0.419318
   1           0.00027080        0.840883
   2           0.00038739        1.443947
   3           0.00038739        2.047011
   4           0.00040299        2.674355
   5           0.00040299        3.301700
   6           0.00077636        4.510285
   7           0.00086085        5.850394
   8           0.00086085        7.190503
   9           0.00091850        8.620358
  10           0.00091850       10.050213
  11           0.00112826       11.806598
  12           0.00115561       13.605563
  13           0.00137961       15.753236
  14           0.00137961       17.900908
  15           0.00139093       20.066210
  16           0.00139093       22.231512
  17           0.00143349       24.463072
  18           0.00143350       26.694633
  19           0.00148539       29.006985
  20           0.00148539       31.319338
  21           0.00173415       34.018940
  22           0.00224131       37.508054
  23           0.00224132       40.997171
  24           0.00533017       49.294785
  25           0.00533019       57.592429
  26           0.00658679       67.846267
  27           0.00662033       78.152314
  28           0.00701718       89.076149
  29           0.00701719      100.000000

 Eigenvalues and corresponding R_virt values for the virtual orbital selection density

Orbital        Eigenvalue        R_virt
   0           0.00000119        0.000450
   1           0.00000119        0.000899
   2           0.00000134        0.001404
   3           0.00000134        0.001909
   4           0.00000136        0.002423
   5           0.00000177        0.003091
   6           0.00000178        0.003764
   7           0.00000178        0.004437
   8           0.00000215        0.005248
   9           0.00000224        0.006096
  10           0.00000224        0.006944
  11           0.00000238        0.007844
  12           0.00000347        0.009154
  13           0.00000347        0.010465
  14           0.00000364        0.011841
  15           0.00000386        0.013299
  16           0.00000396        0.014793
  17           0.00000396        0.016287
  18           0.00000437        0.017937
  19           0.00000437        0.019587
  20           0.00000499        0.021472
  21           0.00000499        0.023357
  22           0.00000794        0.026354
  23           0.00000794        0.029352
  24           0.00000819        0.032447
  25           0.00000819        0.035543
  26           0.00000927        0.039044
  27           0.00000927        0.042546
  28           0.00001002        0.046332
  29           0.00001002        0.050119
  30           0.00001137        0.054415
  31           0.00001137        0.058711
  32           0.00001158        0.063086
  33           0.00001158        0.067461
  34           0.00001381        0.072678
  35           0.00001381        0.077894
  36           0.00001417        0.083249
  37           0.00001417        0.088604
  38           0.00001465        0.094137
  39           0.00001495        0.099785
  40           0.00001495        0.105432
  41           0.00001554        0.111302
  42           0.00001554        0.117172
  43           0.00001623        0.123303
  44           0.00001689        0.129685
  45           0.00001754        0.136310
  46           0.00001754        0.142934
  47           0.00001805        0.149752
  48           0.00001805        0.156570
  49           0.00002111        0.164546

.
.
.
```

总之，轨道选择使 MR-EOM-CC 能以更高的效率准确计算激发光谱，从而将这一方法推广到更大的体系。对于发色团局限在分子一小部分的大体系，预计提效尤为显著。再次强调，该方案目前仅适用于激发能计算。若关注总能量，应关闭轨道选择。

## 在最终对角化中采用 MR-CEPA(0) 位移，使 MR-EOM-CC 结果近似满足大小一致性

MR-EOM-CC 方法的一个缺点是缺乏大小广延性（或大小一致性）。大小广延性误差源于最后的非收缩 MR-CI 对角化步骤，具体来自变换后哈密顿算符的本征向量落在 CASSCF 参考空间之外的分量（如 1h、1p 等组态）。随着哈密顿算符的逐次相似变换计入更多激发类别，最终对角化空间显著缩小，因此从 MR-EOM-T|T$^\dagger$-h-v 到 MR-EOM-T|T$^\dagger$|SXD|U-h-v，大小广延性误差也显著减小。下面以两个 O$_2$ 分子相距很远的 O$_2$---O$_2$ 二聚体为例加以说明。对于 O$_2$ 单体，采用由两个 $\pi^*$ 轨道和其中的 2 个电子构成的最小活性空间，仅考虑基态 $^3\Sigma^{-}_g$（不进行态平均）。在 MR-EOM-CC 计算中，还计算能量较高的两个单重态 $^1\Delta_g$ 和 $^1\Sigma_g^{+}$。例如，MR-EOM-T|T$^\dagger$|SXD|U-h-v 计算的输入文件如下：

```orcainput
!MR-EOM AUG-CC-PVTZ EXTREMESCF

%casscf
  nel 2
  norb 2
  nroots 1
  mult 3
end

%mdci
  MaxIter 300
  STol 1e-12
end

%mrci
  newblock 1 *
    nroots 3
    refs cas(2,2) end
  end
  newblock 3 *
    nroots 1
    refs cas(2,2) end
  end
end

* xyz 0 3
  O  0.00000000    -0.00000000    -0.60500000
  O -0.00000000     0.00000000     0.60500000
*
```

对于二聚体，参考态取单体态直积 $^3\Sigma_g^+\otimes\,^3\Sigma_g^+$ 耦合形成的五重态。在两个单体相距很远、相互作用消失的极限下，二聚体各态的能量可以表示为相应单体态能量之和。考虑各态的简并度，可得以下组合：

1.  一个单重态、一个三重态和一个五重态，能量均为 $E(^3\Sigma_g^{-}+\,^3\Sigma_g^{-})$；
2.  四个三重态，能量为 $E(^3\Sigma_g^{-}+\,^1\Delta_g)$；
3.  两个三重态，能量为 $E(^3\Sigma_g^{-}+\,^1\Sigma_g^{+})$；
4.  四个单重态，能量为 $E(^1\Delta_g+\,^1\Delta_g)$；
5.  四个单重态，能量为 $E(^1\Delta_g+\,^1\Sigma_g^+)$；
6.  一个单重态，能量为 $E(^1\Sigma_g^{+}+\,^1\Sigma_g^{+})$。

因此，在 MR-EOM-CC 计算的最终对角化步骤中，必须求取 10 个单重态、7 个三重态和 1 个五重态。二聚体的 MR-EOM-T|T$^\dagger|$SXD|U-h-v 计算输入文件如下：

```orcainput
!MR-EOM AUG-CC-PVTZ EXTREMESCF

%casscf
  nel 4
  norb 4
  nroots 1
  mult 5
  etol 1e-13
  gtol 1e-13
end

%mdci
  MaxIter 300
  STol 1e-12
end

%mrci
  newblock 1 *
    nroots 10
    refs cas(4,4) end
  end
  newblock 3 *
    nroots 7
    refs cas(4,4) end
  end
  newblock 5 *
    nroots 1
    refs cas(4,4) end
  end
end

* xyz 0 5
  O                  0.00000000     0.00000000  -500.60500000
  O                  0.00000000    -0.00000000  -499.39500000
  O                 -0.60500000     0.00000000   500.00000000
  O                  0.60500000    -0.00000000   500.00000000
*
```

{numref}`sc_energies1` 汇总了大小一致性检验的结果，列出远距离下二聚体各态能量与相应单体态能量之和的差值（单位为 $\text{m}E_\text{h}$）。可以看到，相似变换后的哈密顿算符计入的激发类别越多，最终对角化空间越小，大小一致性误差也越小。特别是 MR-EOM-T|T$^\dagger$|SXD|U-h-v 方法（最终对角化空间中的激发组态仅含 1h 和 1p），最大偏差仅为 $1.25 \times 10^{-2}~\text{m}E_\text{h}$。MR-EOM-T|T$^\dagger|$SXD-h-v 方法的偏差要大得多，清楚地表明 2h 激发对大小一致性误差有显著影响。

(sc_energies1)=
:::{table} MR-EOM-CC 的大小一致性检验。对于基态和若干激发态，列出相距很远时 O$_2$---O$_2$ 二聚体的能量与相应单体能量之和的差值（单位为 mE$_\text{h}$）。计算采用 aug-cc-pVTZ 基组和最小活性空间。

|                                             | T\|T$^{\dagger}$-h-v | T\|T$^{\dagger}$\|SXD-h-v （含 1h1p） | T\|T$^{\dagger}$\|SXD-h-v |   T\|T$^{\dagger}$\|SXD\|U-h-v   |
|:--------------------------------------------|:---------------:|:------------------------------:|:------------------:|:-----------------------:|
| $\Delta E(^3\Sigma_g^{-}+\,^3\Sigma_g^{-})$ |      12.74      |              2.77              |        1.11        | 1.00 $\times$ $10^{-5}$ |
| $\Delta E(^3\Sigma_g^{-}+\,^1\Delta_g)$     |      14.20      |              3.84              |        1.85        | 1.54 $\times$ $10^{-4}$ |
| $\Delta E(^3\Sigma_g^{-}+\,^1\Sigma_g^{+})$ |      17.21      |              5.52              |        2.83        | 4.13 $\times$ $10^{-4}$ |
| $\Delta E(^1\Delta_g+\,^1\Delta_g)$         |      15.69      |              3.10              |        2.31        | 5.26 $\times$ $10^{-3}$ |
| $\Delta E(^1\Delta_g+\,^1\Sigma_g^{+})$     |      18.83      |              7.52              |        4.76        | 5.89 $\times$ $10^{-3}$ |
| $\Delta E(^1\Sigma_g^{+}+\,^1\Sigma_g^{+})$ |      22.34      |             10.75              |        7.31        | 1.25 $\times$ $10^{-2}$ |

:::

为减小大小一致性误差，可以在最终对角化步骤中采用 MR-CEPA(0) 位移。只需将下列一行

```orca
citype mrcepa_0
```

加入 `%mrci` 块的开头，即可启用该位移。采用 MR-CEPA(0) 位移后的大小一致性检验结果见 {numref}`sc_energies2`。与 {ref}`sc_energies1` 中未采用 MR-CEPA(0) 位移的结果相比，各种方法均有明显改善，其中 MR-EOM-T|T$^\dagger$|SXD-h-v 和 MR-EOM-T|T$^\dagger$|SXD|U-h-v 改善最大。前者的误差为纳哈特里量级，而 MR-EOM-T|T$^\dagger$|SXD|U-h-v 的误差低于一纳哈特里，由于能量仅输出至小数点后九位，已无法从输出中辨别。值得注意的是，若在 MR-EOM-T|T$^\dagger$|SXD-h-v 计算的对角化空间中加入 1h1p 组态（表中标为“含 1h1p”），大小一致性误差就会显著增大。因此，MR-CEPA(0) 位移似乎最能有效减小最终对角化空间中 1h、1p 和 2h 组态所引起的大小一致性误差。总之，对 MR-EOM-T|T$^\dagger$|SXD-h-v 和 MR-EOM-T|T$^\dagger$|SXD|U-h-v 两种方法，均可方便地采用这一处理来获得近似满足大小一致性的结果。

(sc_energies2)=
:::{table} 采用 MR-CEPA(0) 位移时 MR-EOM-CC 的大小一致性检验。对于基态和若干激发态，列出相距很远时 O$_2$---O$_2$ 二聚体的能量与相应单体能量之和的差值（单位为 mE$_\text{h}$）。计算采用 aug-cc-pVTZ 基组和最小活性空间，并在各次计算的最终对角化中施加 MR-CEPA(0) 位移。

|                                             | T\|T$^{\dagger}$-h-v    | T\|T$^{\dagger}$\|SXD-h-v （含 1h1p） | T\|T$^{\dagger}$\|SXD-h-v | T\|T$^{\dagger}$\|SXD\|U-h-v |
|:--------------------------------------------|:-----------------------:|:------------------------------:|:-----------------------:|:--------------------:|
| $\Delta E(^3\Sigma_g^{-}+\,^3\Sigma_g^{-})$ | 2.75 $\times$ $10^{-3}$ |              0.01              | 2.00 $\times$ $10^{-6}$ |         0.00         |
| $\Delta E(^3\Sigma_g^{-}+\,^1\Delta_g)$     |          0.06           |              0.07              |          0.00           |         0.00         |
| $\Delta E(^3\Sigma_g^{-}+\,^1\Sigma_g^{+})$ |          0.14           |              0.15              | 4.00 $\times$ $10^{-6}$ |         0.00         |
| $\Delta E(^1\Delta_g+\,^1\Delta_g)$         |          0.21           |              0.22              | 1.00 $\times$ $10^{-6}$ |         0.00         |
| $\Delta E(^1\Delta_g+\,^1\Sigma_g^{+})$     |          0.42           |              0.44              | 5.00 $\times$ $10^{-6}$ |         0.00         |
| $\Delta E(^1\Sigma_g^{+}+\,^1\Sigma_g^{+})$ |          0.82           |              0.87              | 9.00 $\times$ $10^{-6}$ |         0.00         |

:::

## 微扰 MR-EOM-CCPT

MR-EOM-T 方法适用于不需要达到迭代 MR-EOM-CC 全部精度的情形。其表现与 fic-NEVPT2 等其他多参考微扰理论相当。由于 $\hat T$ 和 $\hat S,\hat X,\hat D$ 振幅采用非迭代方式求得，因此不会遇到母方法中这些振幅的收敛困难。MR-EOM-T 中唯一仍须迭代的是 $\hat U$ 振幅，因为这些振幅本就很快收敛 {cite}`Lechner2021`。

MR-EOM-T 与 MR-EOM-CC 的计算设置步骤相同，前面的说明也适用于这一微扰变体。请注意，轨道选择方案尚未与此变体联合测试。由于这种计算比迭代 MR-EOM-CC 快得多，通常也无须进行轨道选择。

要启用该变体，按 MR-EOM-CC 的常规方式设置计算，然后在 `%mdci` 块中加入关键词 `DoMREOM_MRPT True`。

结果的解读方式与迭代 MR-EOM-CC 方法相同。程序用微扰估计的振幅对哈密顿算符进行变换，完成最后的 MRCIS 对角化后，输出各态的最终能量及其参考权重。为获得可靠的结果，我们同样建议参考权重应 \>90%。
