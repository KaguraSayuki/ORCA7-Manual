```{index} 激发态计算
```

(sec:spectroscopyproperties.excitedstates)=
# 激发态计算

ORCA 提供多种激发态计算方法。本节概述其中的主要方法，重点介绍各方法的基本用法及目前支持的功能。各小节均给出了详细文档的出处。

NEVPT2、MRCI 等多参考方法在手册的其他章节中介绍（{ref}`sec:modelchemistries.nevpt2`、{ref}`sec:modelchemistries.mrci`）。

```{index} TD-DFT
```
(sec:spectroscopyproperties.excitedstates.tddft)=
## 用 RPA、CIS、TD-DFT 和 SF-TDA 计算激发态

ORCA 提供用于 TD-DFT、单激发组态相互作用（CIS）和 RPA 计算的模块。它既支持闭壳层（RHF 或 RKS）参考波函数，也支持非限制性（UHF 或 UKS）参考波函数。对 DFT 模型，模块自动选择 TD-DFT；对 HF 波函数，则选择 CIS 模型。如果 SCF 部分采用了 RI 近似，激发态计算也将采用该近似。详细文档见 {ref}`sec:spectroscopyproperties.tddft`。

(sec:spectroscopyproperties.excitedstates.tddft.general)=
### 基本用法

在最简单的情形下，只需指定要求解的根数：

```orca
! BP86 def2-SVP TightSCF

%tddft
  Nroots   10
  triplets true
end

*xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
end
```

得到以下输出：

```orca
------------------------------------
TD-DFT/TDA EXCITED STATES (SINGLETS)
------------------------------------

the weight of the individual excitations are printed if larger than 1.0e-02

STATE  1:  E=   0.142238 au      3.870 eV    31217.5 cm**-1 <S**2> =   0.000000 Mult 1
     7a ->   8a  :     0.999852 (c=  0.99992610)

STATE  2:  E=   0.279148 au      7.596 eV    61265.8 cm**-1 <S**2> =   0.000000 Mult 1
     7a ->   9a  :     0.991058 (c=  0.99551880)

STATE  3:  E=   0.326547 au      8.886 eV    71668.9 cm**-1 <S**2> =   0.000000 Mult 1
     5a ->   8a  :     0.992394 (c= -0.99618994)

STATE  4:  E=   0.339416 au      9.236 eV    74493.3 cm**-1 <S**2> =   0.000000 Mult 1
     6a ->   8a  :     0.214928 (c=  0.46360308)
     7a ->  10a  :     0.760130 (c= -0.87185424)

STATE  5:  E=   0.357323 au      9.723 eV    78423.4 cm**-1 <S**2> =   0.000000 Mult 1
     4a ->   8a  :     0.998607 (c=  0.99930350)

STATE  6:  E=   0.396031 au     10.777 eV    86918.7 cm**-1 <S**2> =   0.000000 Mult 1
     7a ->  11a  :     0.995757 (c= -0.99787607)

STATE  7:  E=   0.412518 au     11.225 eV    90537.2 cm**-1 <S**2> =   0.000000 Mult 1
     3a ->   8a  :     0.015703 (c=  0.12531336)
     6a ->   9a  :     0.982525 (c=  0.99122380)

STATE  8:  E=   0.420413 au     11.440 eV    92270.0 cm**-1 <S**2> =   0.000000 Mult 1
     4a ->  10a  :     0.023644 (c= -0.15376603)
     5a ->   9a  :     0.184687 (c= -0.42975192)
     5a ->  11a  :     0.029413 (c= -0.17150093)
     6a ->   8a  :     0.535798 (c= -0.73198239)
     7a ->  10a  :     0.161330 (c= -0.40165919)
     7a ->  14a  :     0.031134 (c=  0.17644805)

STATE  9:  E=   0.454354 au     12.364 eV    99719.1 cm**-1 <S**2> =   0.000000 Mult 1
     5a ->   9a  :     0.801630 (c=  0.89533782)
     5a ->  11a  :     0.012558 (c= -0.11206253)
     6a ->   8a  :     0.103311 (c= -0.32142015)
     7a ->  10a  :     0.051303 (c= -0.22650208)
     7a ->  14a  :     0.016544 (c=  0.12862428)

STATE 10:  E=   0.474384 au     12.909 eV   104115.2 cm**-1 <S**2> =   0.000000 Mult 1
     6a ->  10a  :     0.998860 (c= -0.99942977)
```

三重态的输出为：

```orca
------------------------------------
TD-DFT/TDA EXCITED STATES (TRIPLETS)
------------------------------------

the weight of the individual excitations are printed if larger than 1.0e-02

STATE 11:  E=   0.114291 au      3.110 eV    25084.1 cm**-1 <S**2> =   2.000000 Mult 3
     7a ->   8a  :     0.999453 (c=  0.99972624)

STATE 12:  E=   0.213324 au      5.805 eV    46819.1 cm**-1 <S**2> =   2.000000 Mult 3
     6a ->   8a  :     0.996522 (c=  0.99825941)

STATE 13:  E=   0.255583 au      6.955 eV    56094.1 cm**-1 <S**2> =   2.000000 Mult 3
     7a ->   9a  :     0.992767 (c=  0.99637714)

STATE 14:  E=   0.276345 au      7.520 eV    60650.8 cm**-1 <S**2> =   2.000000 Mult 3
     5a ->   8a  :     0.998251 (c= -0.99912505)

STATE 15:  E=   0.316749 au      8.619 eV    69518.3 cm**-1 <S**2> =   2.000000 Mult 3
     7a ->  10a  :     0.991502 (c= -0.99574190)

STATE 16:  E=   0.327793 au      8.920 eV    71942.2 cm**-1 <S**2> =   2.000000 Mult 3
     4a ->   8a  :     0.994029 (c=  0.99701018)

STATE 17:  E=   0.377551 au     10.274 eV    82862.9 cm**-1 <S**2> =   2.000000 Mult 3
     7a ->  11a  :     0.998586 (c= -0.99929259)

STATE 18:  E=   0.400159 au     10.889 eV    87824.7 cm**-1 <S**2> =   2.000000 Mult 3
     3a ->   8a  :     0.062364 (c=  0.24972706)
     6a ->   9a  :     0.934672 (c= -0.96678411)

STATE 19:  E=   0.433339 au     11.792 eV    95107.0 cm**-1 <S**2> =   2.000000 Mult 3
     5a ->   9a  :     0.988277 (c=  0.99412115)

STATE 20:  E=   0.445213 au     12.115 eV    97713.0 cm**-1 <S**2> =   2.000000 Mult 3
     3a ->   8a  :     0.934403 (c=  0.96664514)
     6a ->   9a  :     0.063400 (c=  0.25179341)
```

默认还会输出电偶极吸收谱和圆二色谱：

```orca
----------------------------------------------------------------------------------------------------
                     ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS
----------------------------------------------------------------------------------------------------
     Transition      Energy     Energy  Wavelength fosc(D2)      D2        DX        DY        DZ
                      (eV)      (cm-1)    (nm)                 (au**2)    (au)      (au)      (au)
----------------------------------------------------------------------------------------------------
  0-1A  ->  1-3A    3.110029   25084.1   398.7   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  ->  1-1A    3.870479   31217.5   320.3   0.000000000   0.00000  -0.00000   0.00000   0.00000
  0-1A  ->  2-3A    5.804830   46819.1   213.6   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  ->  3-3A    6.954778   56094.1   178.3   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  ->  4-3A    7.519743   60650.8   164.9   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  ->  2-1A    7.595990   61265.8   163.2   0.139374365   0.74893  -0.00000   0.86541  -0.00000
  0-1A  ->  5-3A    8.619170   69518.3   143.8   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  ->  3-1A    8.885804   71668.9   139.5   0.002010847   0.00924   0.00000  -0.00000  -0.09611
  0-1A  ->  6-3A    8.919695   71942.2   139.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  ->  4-1A    9.235990   74493.3   134.2   0.021695302   0.09588  -0.30964  -0.00000  -0.00000
  0-1A  ->  5-1A    9.723256   78423.4   127.5   0.000000000   0.00000  -0.00000   0.00000  -0.00000
  0-1A  ->  7-3A   10.273692   82862.9   120.7   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  ->  6-1A   10.776542   86918.7   115.1   0.009793664   0.03709   0.00000  -0.19260  -0.00000
  0-1A  ->  8-3A   10.888868   87824.7   113.9   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  ->  7-1A   11.225180   90537.2   110.5   0.002033718   0.00740   0.00000  -0.00000   0.08599
  0-1A  ->  8-1A   11.440020   92270.0   108.4   0.371220034   1.32448  -1.15086  -0.00000   0.00000
  0-1A  ->  9-3A   11.791761   95107.0   105.1   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  -> 10-3A   12.114872   97713.0   102.3   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  ->  9-1A   12.363588   99719.1   100.3   0.259360077   0.85625  -0.92534   0.00000   0.00000
  0-1A  -> 10-1A   12.908634  104115.2    96.0   0.000000000   0.00000  -0.00000  -0.00000  -0.00000
```

```orca
------------------------------------------------------------------------------------------
                     CD SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS
------------------------------------------------------------------------------------------
     Transition      Energy     Energy  Wavelength    R        MX        MY        MZ
                      (eV)      (cm-1)    (nm)   (1e40*cgs)   (au)      (au)      (au)
------------------------------------------------------------------------------------------
  0-1A  ->  1-3A    3.110029   25084.1   398.7   -0.00000   0.00000   0.00000   0.00000
  0-1A  ->  1-1A    3.870479   31217.5   320.3    0.00000   0.58235   0.00000   0.00000
  0-1A  ->  2-3A    5.804830   46819.1   213.6   -0.00000   0.00000   0.00000   0.00000
  0-1A  ->  3-3A    6.954778   56094.1   178.3   -0.00000   0.00000   0.00000   0.00000
  0-1A  ->  4-3A    7.519743   60650.8   164.9   -0.00000   0.00000   0.00000   0.00000
  0-1A  ->  2-1A    7.595990   61265.8   163.2   -0.00000  -0.00000   0.00000   0.32961
  0-1A  ->  5-3A    8.619170   69518.3   143.8   -0.00000   0.00000   0.00000   0.00000
  0-1A  ->  3-1A    8.885804   71668.9   139.5   -0.00000  -0.00000  -0.73058   0.00000
  0-1A  ->  6-3A    8.919695   71942.2   139.0   -0.00000   0.00000   0.00000   0.00000
  0-1A  ->  4-1A    9.235990   74493.3   134.2   -0.00000  -0.00000  -0.00000  -0.00000
  0-1A  ->  5-1A    9.723256   78423.4   127.5    0.00000   0.31342  -0.00000   0.00000
  0-1A  ->  7-3A   10.273692   82862.9   120.7   -0.00000   0.00000   0.00000   0.00000
  0-1A  ->  6-1A   10.776542   86918.7   115.1    0.00000   0.00000   0.00000   0.58743
  0-1A  ->  8-3A   10.888868   87824.7   113.9   -0.00000   0.00000   0.00000   0.00000
  0-1A  ->  7-1A   11.225180   90537.2   110.5   -0.00000   0.00000  -0.06966   0.00000
  0-1A  ->  8-1A   11.440020   92270.0   108.4   -0.00000  -0.00000  -0.00000   0.00000
  0-1A  ->  9-3A   11.791761   95107.0   105.1   -0.00000   0.00000   0.00000   0.00000
  0-1A  -> 10-3A   12.114872   97713.0   102.3   -0.00000   0.00000   0.00000   0.00000
  0-1A  ->  9-1A   12.363588   99719.1   100.3   -0.00000  -0.00000  -0.00000  -0.00000
  0-1A  -> 10-1A   12.908634  104115.2    96.0    0.00000   0.00260   0.00000   0.00000
```

可用 {ref}`sec:utilities.mapspc` 介绍的工具处理这些数据并绘图。

<!--```orcainput
! B3LYP DEF2-SVP 

%TDDFT NROOTS    10
       TRIPLETS  TRUE
END

* int 0 1
    C  0 0 0 0.00 0.0     0.00
    O  1 0 0 1.20 0.0     0.00
    H  1 2 0 1.08 120     0.00
    H  1 2 3 1.08 120   180.00
*
``` -->

triplets 参数仅适用于闭壳层参考态。设为 true 时，程序除求单重态激发能外，还将求出三重态激发能。

CIS/TDA 的共线自旋翻转形式必须从开壳层参考态出发，可用类似的方式调用：

```orca
%tddft
  Nroots 5
  sf     true
end
```

有关用法及结果解读的详细说明，见 {ref}`sec:spectroscopyproperties.sftddft.dft`。

若要计算瞬态光谱或以指定激发态为初态的跃迁偶极矩，必须将 `DOTRANS` 设为 TRUE，并用 IROOT 指定初态（默认值为 1）。若指定 `DOTRANS ALL`，则计算所有态之间的跃迁偶极矩。程序在常规谱表之后输出瞬态跃迁偶极矩。

此选项目前仅适用于 CIS/TDA。与 ORCA 中其他跃迁偶极矩的计算相同，这里采用期望值形式。

```orca
%tddft
  IROOT    2
  DOTRANS  TRUE
           #or
  DOTRANS  ALL
end
```

(sec:spectroscopyproperties.excitedstates.tddft.ccapabilities)=
### 支持的计算

目前，TD-DFT/CIS 模块可计算激发能、吸收谱和圆二色谱。在 TD-DFT 框架内，还可计算磁圆二色谱（见 {ref}`sec:spectroscopyproperties.mcd`）及瞬态光谱。

限制性与非限制性 TD-DFT 以及共线自旋翻转形式均支持解析梯度，因此可以按 {ref}`sec:spectroscopyproperties.tddft.geometry` 所述方法优化激发态的几何结构。


```{index} ROCIS
```

(sec:spectroscopyproperties.excitedstates.rocis)=
## 用限制性开壳层单激发组态相互作用（ROCIS）计算激发态

除采用 CIS/TD-DFT 描述激发态外，ORCA 还提供 ROCIS 方法 {cite}`roemelt2013`、{cite}`roemelt2013b`，以限制性开壳层 Hartree-Fock（ROHF）波函数为参考进行单激发组态相互作用计算。

自 ORCA 6.0 起，程序提供适用于一般自旋耦合的 ROCIS 实现（`GS-ROCIS`）{cite}`gouveia2025JPCA`。该实现可采用 `CSF-ROHF` 方法得到的、具有任意自旋耦合方式的组态态函数（CSF）作为参考态。

ROCIS 主要用于计算 L 边和 M 边 X 射线吸收谱（XAS）、X 射线磁圆二色谱（XMCD）及共振非弹性 X 射线散射谱（RIXS）。其计算开销通常高于 TD-DFT，但显著低于基于耦合簇的方法。结合成对自然轨道方法（`PNO-ROCIS`）后，还可计算中大型分子的光谱。

详细文档见 {ref}`sec:spectroscopyproperties.rocis`。

(sec:spectroscopyproperties.excitedstates.rocis.general)=
### 基本用法

在输入文件的 `%rocis` 块中指定要求解的根数，即可调用此方法：

<!-- >```orcainput
! SVP TightSCF 

%rocis NRoots 2
MaxDim 5 #Davidson expansion space = MaxDim * NRoots
       end

* xyz -2 2
Cu  0.00    0.00    0.00
Cl  2.25    0.00    0.00
Cl -2.25    0.00    0.00
Cl  0.00    2.25    0.00
Cl  0.00   -2.25    0.00
*
``` -->

```orca
!def2-SVP TightSCF

%scf
 HFTyp ROHF
 ROHF_CASE HIGHSPIN
 ROHF_NEL[1] 2
end

%rocis
 NRoots 10
end

* xyz 0 3 
 C 0  0       0.1058
 H 0  0.9910 -0.3174
 H 0 -0.9910 -0.3174
end
```

默认调用原始的 `ROCIS` 实现，它只能处理高自旋 `ROHF` 参考态。输出如下：

```orca
Eigenvectors of ROCIS calculation:
the threshold for printing is: 1e-02

i->a        single excitation from orbital i to a
i->t->a     single excitation from orbital i to a with a spin flip in orbital t
i->t ; w->a double excitation from orbital i to t and orbital w to a

STATE   0   Exc. Energy:   0.000mEh   0.000eV           0.0cm**-1
        0                  :   0.9880  (0.993993)

STATE   1   Exc. Energy: 291.825mEh   7.941eV       64048.2cm**-1
       2->3                 :   0.9602   (0.979900)

STATE   2   Exc. Energy: 307.258mEh   8.361eV       67435.4cm**-1
       1->4                 :   0.0244   (-0.156226)
       4->5                 :   0.9086   (-0.953183)
       4->11                :   0.0379   (-0.194741)
       1->3    ;    4->5     :   0.0126   (-0.112387)

STATE   3   Exc. Energy: 311.967mEh   8.489eV       68468.7cm**-1
       2->4                 :   0.9558   (-0.977660)
       4->6                 :   0.0181   (0.134462)

STATE   4   Exc. Energy: 349.147mEh   9.501eV       76629.0cm**-1
       3->5                 :   0.8588   (-0.926723)
       3->11                :   0.0299   (-0.173056)
       1->3   ->5           :   0.0561   (0.236925)

STATE   5   Exc. Energy: 374.241mEh  10.184eV       82136.4cm**-1
       2->4                 :   0.0187   (0.136885)
       4->6                 :   0.9224   (0.960395)
       4->12                :   0.0360   (0.189800)

STATE   6   Exc. Energy: 413.285mEh  11.246eV       90705.6cm**-1
       3->6                 :   0.8368   (0.914777)
       3->12                :   0.0307   (0.175082)
       1->6                 :   0.0148   (-0.121572)
       1->3   ->6           :   0.0376   (-0.193912)
       2->3   ->5           :   0.0456   (0.213492)

STATE   7   Exc. Energy: 474.514mEh  12.912eV      104143.8cm**-1
       1->3                 :   0.8308   (-0.911467)
       2->3   ->6           :   0.0826   (0.287351)
       2->3   ->12          :   0.0148   (0.121501)

STATE   8   Exc. Energy: 501.672mEh  13.651eV      110104.2cm**-1
       1->4                 :   0.8364   (-0.914550)
       4->5                 :   0.0249   (0.157804)
       4->7                 :   0.0561   (0.236863)
       2->4    ;    3->6     :   0.0324   (-0.180124)

STATE   9   Exc. Energy: 511.571mEh  13.921eV      112276.9cm**-1
       3->6                 :   0.0580   (0.240898)
       1->6                 :   0.0166   (-0.128707)
       2->5                 :   0.1178   (0.343223)
       2->3   ->5           :   0.3041   (-0.551423)
       2->4   ->5           :   0.2625   (-0.512374)
```

要使用适用于一般自旋耦合的 `GS-ROCIS`，可按如下方式指定：

```orca
!def2-SVP TightSCF

%scf
 HFTyp ROHF
 ROHF_CASE HIGHSPIN
 ROHF_NEL[1] 2
end

%rocis
 DoGenROCIS true
 ReferenceMult 3
 NRoots 10
end

* xyz 0 3 
 C 0  0       0.1058
 H 0  0.9910 -0.3174
 H 0 -0.9910 -0.3174
end
```

除轨道信息外，输出中还给出所得的自旋耦合方式：

```orca
Eigenvectors of ROCIS calculation:
the threshold for printing is: 1e-02

  i->a            single excitation from orbital i to a
  i->t ; w->a     double excitation from orbital i to t and orbital w to a

STATE   0   Exc. Energy:   0.000mEh   0.000eV           0.0cm**-1
        0                   :   0.9880   (-0.993993)  : spin coupling:  2+1+1 0

STATE   1   Exc. Energy: 291.825mEh   7.941eV       64048.2cm**-1
       2->3                  :   0.9602   (0.979900)  : spin coupling: +1 2+1 0

STATE   2   Exc. Energy: 307.258mEh   8.361eV       67435.4cm**-1
       1->4                  :   0.0244   (-0.156226) : spin coupling: +1+1 2 0 
       4->5                  :   0.9086   (-0.953183) : spin coupling:  2+1 0+1 
       4->11                 :   0.0379   (-0.194741) : spin coupling:  2+1 0+1 
       1->3    ;    4->5     :   0.0126   (0.112387)  : spin coupling: +1 2 0+1 

STATE   3   Exc. Energy: 311.967mEh   8.489eV       68468.7cm**-1
       2->4                  :   0.9558   (0.977660)  : spin coupling: +1+1 2 0 
       4->6                  :   0.0181   (-0.134462) : spin coupling:  2+1 0+1 

STATE   4   Exc. Energy: 349.147mEh   9.501eV       76629.0cm**-1
       3->5                  :   0.8588   (-0.926723) : spin coupling:  2 0+1+1
       3->11                 :   0.0299   (-0.173056) : spin coupling:  2 0+1+1
       1->5                  :   0.0695   (-0.263669) : spin coupling: +1-1+1+1

STATE   5   Exc. Energy: 374.241mEh  10.184eV       82136.4cm**-1
       2->4                  :   0.0187   (-0.136885) : spin coupling: +1+1 2 0 
       4->6                  :   0.9224   (-0.960395) : spin coupling:  2+1 0+1 
       4->12                 :   0.0360   (-0.189800) : spin coupling:  2+1 0+1 

STATE   6   Exc. Energy: 413.285mEh  11.246eV       90705.6cm**-1
       3->6                  :   0.8368   (-0.914777) : spin coupling:  2 0+1+1
       3->12                 :   0.0307   (-0.175082) : spin coupling:  2 0+1+1
       1->6                  :   0.0609   (-0.246700) : spin coupling: +1-1+1+1
       2->5                  :   0.0242   (-0.155666) : spin coupling: +1+1+1-1
       2->5                  :   0.0345   (0.185684)  : spin coupling: +1-1+1+1

STATE   7   Exc. Energy: 474.514mEh  12.912eV      104143.8cm**-1
       1->3                  :   0.8308   (-0.911467) : spin coupling: +1 2+1 0
       2->6                  :   0.0374   (0.193474)  : spin coupling: +1+1+1-1
       2->6                  :   0.0631   (-0.251226) : spin coupling: +1-1+1+1
       2->12                 :   0.0134   (-0.115919) : spin coupling: +1-1+1+1

STATE   8   Exc. Energy: 501.672mEh  13.651eV      110104.2cm**-1
       1->4                  :   0.8364   (0.914550)  : spin coupling: +1+1 2 0 
       4->5                  :   0.0249   (-0.157804) : spin coupling:  2+1 0+1 
       4->7                  :   0.0561   (-0.236863) : spin coupling:  2+1 0+1 
       2->4    ;    3->6     :   0.0324   (0.180124)  : spin coupling: +1 0 2+1 

STATE   9   Exc. Energy: 511.571mEh  13.921eV      112276.9cm**-1
       3->6                  :   0.0580   (0.240898)  : spin coupling:  2 0+1+1
       1->6                  :   0.0311   (0.176432)  : spin coupling: +1+1+1-1
       2->5                  :   0.6111   (-0.781719) : spin coupling: +1+1+1-1
       2->5                  :   0.0557   (0.235994)  : spin coupling: +1+1-1+1
       2->5                  :   0.2060   (0.453844)  : spin coupling: +1-1+1+1
       2->11                 :   0.0115   (0.107060)  : spin coupling: +1-1+1+1
```

`GS-ROCIS` 需要有效的 `ROHF` 解作为参考态，可以是高自旋态，也可以是指定的 CSF。为此，可先用 `CSF-ROHF` 方法获得参考波函数，再以该波函数为参考进行 `GS-ROCIS` 计算：

```orca
%scf
  HFTyp ROHF
  ROHF_CASE HIGHSPIN, USER_CSF or AF_CSF
end
```

关于 `CSF-ROHF` 方法的详细说明，见 {ref}`sec:modelchemistries.hftype.rohf`。

可按以下方式请求参数化的 `ROCIS/DFT` 方法：

```orca
%rocis
  DoGenROCIS            false   # ROCIS/DFT is available only for the high-spin implementation of ROCIS.
  DoDFTCIS               true   # Switches on the ROCIS/DFT method.
  DFTCIS_c = 0.18, 0.20, 0.40   # Array input of the three parameters.
end
```

:::{important}
-   目前，一般自旋耦合算法（`GS-ROCIS`）尚不支持 `ROCIS/DFT`。
:::


(sec:spectroscopyproperties.excitedstates.rocis.capabilities)=
### 支持的计算

目前，ROCIS 可计算激发能、吸收谱、圆二色谱和磁圆二色谱，也可计算共振非弹性 X 射线散射（RIXS）谱。可计算的磁性质及相关量还包括 g 张量、零场分裂、超精细耦合和电场梯度。


```{index} MC-RPA
```

(sec:spectroscopyproperties.excitedstates.mcrpa)=
## 用 CASSCF 线性响应（MC-RPA）计算开壳层分子的激发态

ORCA 可基于 CASSCF 波函数，在响应理论（MC-RPA）框架下计算激发能、振子强度和旋光强度。{cite}`Yeager1979,Joergensen1988,Helmich-Paris2019a` MC-RPA 主要用于模拟过渡金属配合物、有机自由基等开壳层分子的紫外–可见吸收谱和电子圆二色（ECD）谱。由于考虑了激发态的轨道弛豫，MC-RPA 吸收谱通常比态平均 CASSCF 所得的谱更准确。其计算开销通常高于 SA-CASSCF；当活性空间大小在实际可计算的范围内时，开销应与 TD-DFT 计算相当。

(sec:spectroscopyproperties.excitedstates.mcrpa.general)=
### 基本用法

MC-RPA 需要以已收敛的、针对电子基态单独优化的 CASSCF 计算为基础。用户只需指定所求激发态的数目（根数）。其余关键词用于控制 Davidson 算法或对结果进行后处理。计算乙烯最低的四个单重激发态时，最简输入可写为：

```orca
#
# CASSCF + MCRPA for C2H4
#
! DEF2-SVP DEF2-TZVP/C VeryTightSCF

%casscf 
 nel          2 
 norb         2
 mult         1
 nroots       1
 gtol 1e-6
 etol 1e-10
end

%mcrpa
 nroots       8
end

* int 0 1
C  0  0  0 0         0    0
C  1  0  0 1.3385    0    0
H  1  2  0 1.07    120    0
H  1  2  3 1.07    120  180
H  2  1  3 1.07    120    0
H  2  1  3 1.07    120  180
*
```

<!-- >```orcainput
#
# CASSCF + MCRPA for C2H4
#
! DEF2-SVP DEF2-TZVP/C VeryTightSCF

%casscf 
 nel          2 
 norb         2
 mult         1
 nroots       1
 gtol 1e-6
 etol 1e-10
end

%mcrpa
 nroots       8
end

* int 0 1
C  0  0  0 0         0    0
C  1  0  0 1.3385    0    0
H  1  2  0 1.07    120    0
H  1  2  3 1.07    120  180
H  2  1  3 1.07    120    0
H  2  1  3 1.07    120  180
*
``` -->

当残差范数低于用户指定的阈值 `TolR` 后，将得到以下信息：

```orca
 -------------------------------------------------------------

     All 8 RPA Roots CONVERGED Below 1.000e-05

 -------------------------------------------------------------
    3  (root    0)       3.352976e-01     3.489323e-07    Yes 
       (root    1)       3.485288e-01     1.656998e-08    Yes 
       (root    2)       3.514846e-01     2.178527e-08    Yes 
       (root    3)       3.741213e-01     2.577113e-07    Yes 
       (root    4)       3.743973e-01     2.416887e-08    Yes 
       (root    5)       4.040700e-01     4.609207e-08    Yes 
       (root    6)       4.479248e-01     1.240222e-08    Yes 
       (root    7)       4.609744e-01     6.311327e-09    Yes 
```

随后给出吸收谱和 ECD 谱：

```orca
----------------------------------------------------------------------------------------------------
                     ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS
----------------------------------------------------------------------------------------------------
     Transition      Energy     Energy  Wavelength fosc(D2)      D2        DX        DY        DZ
                      (eV)      (cm-1)    (nm)                 (au**2)    (au)      (au)      (au)
----------------------------------------------------------------------------------------------------
  0-1A  ->  1-1A    9.123912   73589.3   135.9   0.430768702   1.92710   1.38820  -0.00000  -0.00000
  0-1A  ->  2-1A    9.483952   76493.2   130.7   0.009915132   0.04267   0.00000  -0.00000  -0.20657
  0-1A  ->  3-1A    9.564384   77142.0   129.6   0.000000000   0.00000   0.00000   0.00000  -0.00000
  0-1A  ->  4-1A   10.180358   82110.1   121.8   0.000000000   0.00000  -0.00000  -0.00000  -0.00000
  0-1A  ->  5-1A   10.187869   82170.7   121.7   0.000000000   0.00000  -0.00000   0.00000   0.00000
  0-1A  ->  6-1A   10.995304   88683.1   112.8   0.000000000   0.00000   0.00000  -0.00000  -0.00000
  0-1A  ->  7-1A   12.188654   98308.1   101.7   0.000000000   0.00000  -0.00000  -0.00000  -0.00000
  0-1A  ->  8-1A   12.543751  101172.2    98.8   0.000000000   0.00000  -0.00000  -0.00000  -0.00000
...
------------------------------------------------------------------------------------------
                     CD SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS
------------------------------------------------------------------------------------------
     Transition      Energy     Energy  Wavelength    R        MX        MY        MZ
                      (eV)      (cm-1)    (nm)   (1e40*cgs)   (au)      (au)      (au)
------------------------------------------------------------------------------------------
  0-1A  ->  1-1A    9.123912   73589.3   135.9   -0.00000   0.00000   0.00000   0.00000
  0-1A  ->  2-1A    9.483952   76493.2   130.7   -0.00000  -0.00000   0.00000  -0.00000
  0-1A  ->  3-1A    9.564384   77142.0   129.6   -0.00000   0.69943   0.00000   0.00000
  0-1A  ->  4-1A   10.180358   82110.1   121.8   -0.00000  -0.15776   0.00000   0.00000
  0-1A  ->  5-1A   10.187869   82170.7   121.7   -0.00000   0.00000   0.73302  -0.00000
  0-1A  ->  6-1A   10.995304   88683.1   112.8    0.00000  -0.00000   0.54037   0.00000
  0-1A  ->  7-1A   12.188654   98308.1   101.7    0.00000  -0.00000   0.00000   0.00000
  0-1A  ->  8-1A   12.543751  101172.2    98.8   -0.00000  -0.00000   0.00000  -0.90854
```

(sec:spectroscopyproperties.excitedstates.mcrpa.ccapabilities)=
### 支持的计算

目前可以通过计算激发能、振子强度和旋光强度来模拟紫外–可见吸收谱和 ECD 谱（详见 {ref}`sec:spectroscopyproperties.ops`）。程序已实现并行化，计算瓶颈是采用积分直接算法构建 AO 基下的 Fock 矩阵。所有依赖于态数的中间量均存储在磁盘上，因此这一 MC-RPA 实现适合计算较大分子的多个低能电子态。计算可以利用阿贝尔点群对称性（最高至 D$_{\textrm{2h} }$）。目前尚不支持自旋翻转激发，因此所有激发态的自旋均与 `%casscf` 输入块中指定的参考态相同。

还可以用自然跃迁轨道（NTO）{cite}`Martin2003` 分析并可视化从基态到激发态的跃迁，详见 {ref}`sec:spectroscopyproperties.excitedstates.mcrpa`。

更多细节见我们近期发表的论文 {cite}`Helmich-Paris2019a,Helmich-Paris2019b`。

```{index} ADC2
```

(sec:spectroscopyproperties.excitedstates.ADC2)=
## 用 ADC2 计算激发态

在计算激发态的多种近似电子相关方法中，代数图解构造（ADC）法是最常用的方法之一。ADC 源于 Green 函数理论，将能量与波函数按微扰阶数展开。与 EOM-CCSD 类似，它可以直接计算激发能、电离势和电子亲和能。由于 ADC 所求解的是对称本征值问题，性质计算比 EOM-CCSD 更直接。ORCA 仅实现了 ADC 的二阶近似（ADC2），其计算量随基函数数目的增长按 O($N^{5}$) 标度变化。

(sec:spectroscopyproperties.excitedstates.ADC2.general)=
### 基本用法

进行 ADC2 计算的最简单方式是使用 `ADC2` 关键词，并指定所需的根数：

```orcainput
! ADC2 cc-pVDZ cc-pVDZ/C TightSCF

%mdci
  nroots 9
end

*xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
*
```

上述输入以默认设置调用 ADC2 程序。主要输出是激发能列表，另附各态的一些数据。ORCA 的 ADC2 实现采用密度拟合近似进行积分变换，因此必须指定辅助基组。上述输入的输出如下：

```orca
----------------------
ADC(2) RESULTS (RHS)
----------------------

IROOT=  1:  0.146914 au     3.998 eV   32243.8 cm**-1
  Amplitude    Excitation
  -0.116970     4 ->   8   
   0.672069     7 ->   8   
IROOT=  2:  0.286012 au     7.783 eV   62772.3 cm**-1
  Amplitude    Excitation
  -0.659777     7 ->   9   
IROOT=  3:  0.341919 au     9.304 eV   75042.5 cm**-1
  Amplitude    Excitation
  -0.676913     5 ->   8   
IROOT=  4:  0.352206 au     9.584 eV   77300.2 cm**-1
  Amplitude    Excitation
   0.126824     4 ->  10  
   0.360690     6 ->   8   
  -0.547670     7 ->  10  
IROOT=  5:  0.393965 au    10.720 eV   86465.3 cm**-1
  Amplitude    Excitation
   0.551345     6 ->   8   
   0.363450     7 ->  10  
  -0.109270     6 ->   8     6 ->   8   
IROOT=  6:  0.404946 au    11.019 eV   88875.4 cm**-1
  Amplitude    Excitation
   0.669682     4 ->   8   
   0.126557     7 ->   8   
IROOT=  7:  0.412800 au    11.233 eV   90599.2 cm**-1
  Amplitude    Excitation
  -0.100274     4 ->  11  
   0.671884     7 ->  11  
IROOT=  8:  0.439251 au    11.953 eV   96404.5 cm**-1
  Amplitude    Excitation
  -0.674114     6 ->   9   
   0.104541     6 ->   9     6 ->   8   
IROOT=  9:  0.486582 au    13.241 eV  106792.5 cm**-1
  Amplitude    Excitation
  -0.654624     5 ->   9   
```

ORCA 的 ADC2 计算使用类似于 EOM 的期望值方法求跃迁矩，而传统做法采用中间态表象。不过，两种方法所得结果几乎相同。

```orca
--------------------------------------------------------------------
                    SPECTRUM FOR LEFT-RIGHT TRANSITION MOMENTS
--------------------------------------------------------------------


----------------------------------------------------------------------------------------------------
                     ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS
----------------------------------------------------------------------------------------------------
     Transition      Energy     Energy  Wavelength fosc(D2)      D2        DX        DY        DZ
                      (eV)      (cm-1)    (nm)                 (au**2)    (au)      (au)      (au)
----------------------------------------------------------------------------------------------------
  0-1A  ->  1-1A    3.997726   32243.8   310.1   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-1A  ->  2-1A    7.782776   62772.3   159.3   0.096710371   0.50720  -0.00000  -0.70536   0.00000
  0-1A  ->  3-1A    9.304078   75042.5   133.3   0.002261744   0.00992  -0.00000   0.00000  -0.09835
  0-1A  ->  4-1A    9.584003   77300.2   129.4   0.007937829   0.03381  -0.18502  -0.00000  -0.00000
  0-1A  ->  5-1A   10.720332   86465.3   115.7   0.465055079   1.77067   1.32377   0.00000  -0.00000
  0-1A  ->  6-1A   11.019150   88875.4   112.5   0.000000000   0.00000  -0.00000   0.00000  -0.00000
  0-1A  ->  7-1A   11.232869   90599.2   110.4   0.022236623   0.08080   0.00000  -0.28105  -0.00000
  0-1A  ->  8-1A   11.952640   96404.5   103.7   0.009103120   0.03109   0.00000  -0.00000   0.17328
  0-1A  ->  9-1A   13.240575  106792.5    93.6   0.071433742   0.22021  -0.46692  -0.00000   0.00000
```

IP 和 EA 版本可分别使用关键词 IP-ADC2 和 EA-ADC2 调用。
EA-ADC2, respectively.

(sec:spectroscopyproperties.excitedstates.ADC2.capabilities)=
### 支持的计算

目前，ADC2 模块可计算闭壳层体系的激发态、电离态和电子附着态，尚无开壳层版本。影响 ADC2 模块的全部参数如下。

```orca
%mdci
#ADC2 parameters - defaults displayed
  NDav 20              # maximum size of reduced space (i.e. 20*NRoots)
  CheckEachRoot true   # check convergence for each root separately
  RootHoming true      # apply root homing
  DoLanczos false      # use the Lanczos procedure rather than Davidson
  UseCISUpdate true    # use diagonal CIS for updating
  NInitS 0             # number of roots in the initial guess, if 0,
                       # use preset value
  DoRootwise false     # solves for each root separately,
                       # more stable for large number of roots
  FOLLOWCIS false      # follows the initial singles guess                      
end
```

与 EOM 模块相比，ADC2 模块支持的功能较少，目前也不能专门指定芯轨道作为目标。需要注意，**ADC2 的“二阶魔法”在许多情况下可能失效。** 建议读者尝试基于 DLPNO 的 EOM-CCSD 方法（{ref}`sec:spectroscopyproperties.excitedstates.dlpnoeom`），其精度和计算效率均高得多。

```{index} STEOM-CCSD
```

(sec:spectroscopyproperties.excitedstates.steom)=
## 用 STEOM-CCSD 计算激发态

STEOM-CCSD 能以较低的计算开销高效求得激发能，精度与 EOM-CCSD 相当。详细说明见 {ref}`sec:spectroscopyproperties.steom`。

(sec:spectroscopyproperties.excitedstates.steom.general)=
### 基本用法

进行 STEOM 计算的最简单方式是使用 `STEOM-CCSD` 关键词，并指定所需的根数（`NRoots`）：

```orca
! STEOM-CCSD cc-pVDZ TightSCF

%mdci
  NRoots 9        # Number of excited states 
  DoDbfilter true # Remove doubly excited states
end

*xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
*
```

<!-- >```orcainput
! STEOM-CCSD cc-pVDZ TightSCF

%mdci
  NRoots 9        # Number of excited states 
  DoDbfilter true # Remove doubly excited states
end

*xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
*
``` -->

上述输入以默认设置调用 STEOM 程序，例如会滤除双激发态（`DoDbFilter true`）。主要输出是激发能列表，另附各态的一些数据。ORCA 的 STEOMCC 方法使用态平均 CIS 自然跃迁轨道（NTO）选择活性空间。上述输入的输出如下：

```orca
-------------------------------
STEOM-CCSD RESULTS (SINGLETS)
-------------------------------

IROOT=  1:  0.145378 au     3.956 eV   31906.7 cm**-1
  Amplitude    Excitation
  -0.168322     4 ->   8
  -0.984801     7 ->   8
  Ground state amplitude: -0.000000

Percentage Active Character     99.91

  Amplitude    Excitation in Canonical Basis
  -0.166144     4 ->   8
  -0.975626     7 ->   8
   0.123172     7 ->  13

IROOT=  2:  0.309944 au     8.434 eV   68024.9 cm**-1
  Amplitude    Excitation
  -0.993139     7 ->   9
  Ground state amplitude:  0.000000

Percentage Active Character     99.94

  Amplitude    Excitation in Canonical Basis
  -0.989653     7 ->   9

IROOT=  3:  0.337588 au     9.186 eV   74092.0 cm**-1
  Amplitude    Excitation
  -0.993709     5 ->   8
  Ground state amplitude: -0.000002

Percentage Active Character     99.23

  Amplitude    Excitation in Canonical Basis
  -0.984171     5 ->   8
   0.136295     5 ->  13

IROOT=  4:  0.357393 au     9.725 eV   78438.7 cm**-1
  Amplitude    Excitation
  -0.186839     4 ->  10
  -0.755864     6 ->   8
  -0.601549     7 ->  10
  -0.112921     7 ->  12
  Ground state amplitude:  0.026385

Percentage Active Character     99.71

  Amplitude    Excitation in Canonical Basis
  -0.182608     4 ->  10
  -0.752095     6 ->   8
  -0.598472     7 ->  10

IROOT=  5:  0.386751 au    10.524 eV   84882.0 cm**-1
  Amplitude    Excitation
  -0.980511     4 ->   8
   0.178900     7 ->   8
  Ground state amplitude:  0.000000

Percentage Active Character     99.90

  Amplitude    Excitation in Canonical Basis
  -0.971593     4 ->   8
   0.121664     4 ->  13
   0.179278     7 ->   8

IROOT=  6:  0.406225 au    11.054 eV   89156.2 cm**-1
  Amplitude    Excitation
   0.532674     6 ->   8
  -0.825021     7 ->  10
  Ground state amplitude: -0.065794

Percentage Active Character     99.70

  Amplitude    Excitation in Canonical Basis
   0.526200     6 ->   8
  -0.817279     7 ->  10

IROOT=  7:  0.421236 au    11.462 eV   92450.6 cm**-1
  Amplitude    Excitation
  -0.125749     4 ->  11
  -0.985406     7 ->  11
  Ground state amplitude:  0.000000

Percentage Active Character     99.85

  Amplitude    Excitation in Canonical Basis
   0.124222     4 ->  11
   0.983485     7 ->  11

IROOT=  8:  0.443588 au    12.071 eV   97356.3 cm**-1
  Amplitude    Excitation
   0.106457     3 ->   8
   0.992884     6 ->   9
  Ground state amplitude:  0.000092

Percentage Active Character     99.78

  Amplitude    Excitation in Canonical Basis
   0.106009     3 ->   8
   0.987228     6 ->   9

IROOT=  9:  0.512311 au    13.941 eV  112439.3 cm**-1
  Amplitude    Excitation
  -0.995561     6 ->  10
  Ground state amplitude: -0.000001

Percentage Active Character     99.94

  Amplitude    Excitation in Canonical Basis
  -0.985669     6 ->  10
   0.157781     6 ->  15
```

对于每个根，输出的第一组激发振幅是在 CIS 自然跃迁轨道（NTO）基中计算的，第二组则是在 RHF 正则轨道基中求得的。

(sec:spectroscopyproperties.excitedstates.steom.capabilities)=
### 支持的计算

目前，STEOM 程序可分别以 RHF 和 UHF 波函数为参考，计算闭壳层与开壳层体系的激发能，支持串行和并行运行。该方法也已在反变换 PNO 和 DLPNO 框架中实现，可用于计算大分子（见 {ref}`sec:spectroscopyproperties.excitedstates.dleom.capabilities` 和 {ref}`sec:spectroscopyproperties.excitedstates.dlpnoeom`）。对于闭壳层体系（RHF），在 %mdci 块中将 `CCSD2` 设为 true，即可对原方法采用二阶近似，从而降低计算标度。闭壳层和开壳层体系均可计算跃迁矩。详见 {ref}`sec:spectroscopyproperties.steom`。

```{index} IH-FSMR-CCSD
```
(sec:spectroscopyproperties.excitedstates.ihfsmr)=
## 用 IH-FSMR-CCSD 计算激发态

中间哈密顿量 Fock 空间耦合簇方法（IH-FSMR-CCSD）为计算激发能提供了另一种途径，其精度与 STEOM-CCSD 相当。详细说明见 {ref}`sec:spectroscopyproperties.ihfsmrcc`。

(sec:spectroscopyproperties.excitedstates.ihfsmr.general)=
### 基本用法

在简单输入行中使用关键词 `IH-FSMR-CCSD`，并在 %mdci 块中指定所求激发态数目（`NRoots`），即可调用 IH-FSMR-CCSD 计算：

```orca
! IH-FSMR-CCSD cc-pVDZ TightSCF
  
%mdci
  nroots 6
end

*xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
*
```

<!-- >```orcainput
! IH-FSMR-CCSD cc-pVDZ TightSCF
  
%mdci
  nroots 6
end

*xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
*
``` -->

上述输入以默认设置调用 IH-FSMR-CCSD 程序。主要输出是激发能列表，另附各态的一些数据。与 STEOM-CCSD 类似，ORCA 的 IH-FSMR-CCSD 方法使用态平均 CIS 自然跃迁轨道（NTO）选择活性空间。上述输入的输出如下：

```orca
-------------------------------
IH-FSMR-CCSD RESULTS (SINGLETS) 
-------------------------------

IROOT=  1:  0.144808 au     3.940 eV   31781.8 cm**-1
  Amplitude    Excitation
  -0.171178     4 ->   8   
  -0.984024     7 ->   8   
  Ground state amplitude:  0.000000

Percentage Active Character     99.96

  Amplitude    Excitation in Canonical Basis
  -0.169804     4 ->   8   
  -0.976596     7 ->   8   
   0.111105     7 ->  13  

IROOT=  2:  0.309569 au     8.424 eV   67942.6 cm**-1
  Amplitude    Excitation
  -0.994029     7 ->   9   
  Ground state amplitude:  0.000000

Percentage Active Character     99.79

  Amplitude    Excitation in Canonical Basis
  -0.991036     7 ->   9   

IROOT=  3:  0.337609 au     9.187 eV   74096.7 cm**-1
  Amplitude    Excitation
   0.992246     5 ->   8   
  Ground state amplitude:  0.000000

Percentage Active Character     99.29

  Amplitude    Excitation in Canonical Basis
   0.985970     5 ->   8   
  -0.120519     5 ->  13  

IROOT=  4:  0.354726 au     9.653 eV   77853.3 cm**-1
  Amplitude    Excitation
  -0.167422     4 ->  10  
   0.125754     5 ->  11  
  -0.748485     6 ->   8   
  -0.575997     7 ->  10  
  -0.204999     7 ->  14  
  Ground state amplitude:  0.000000

Percentage Active Character     94.11

Warning:: the state may have not converged with respect to active space 
-------------------- Handle with Care -------------------- 

  Amplitude    Excitation in Canonical Basis
  -0.175024     4 ->  10  
   0.110821     5 ->  11  
  -0.745514     6 ->   8   
  -0.609903     7 ->  10  

IROOT=  5:  0.386134 au    10.507 eV   84746.6 cm**-1
  Amplitude    Excitation
  -0.980436     4 ->   8   
   0.180972     7 ->   8   
  Ground state amplitude:  0.000000

Percentage Active Character     99.91

  Amplitude    Excitation in Canonical Basis
  -0.972869     4 ->   8
   0.111877     4 ->  13
   0.180279     7 ->   8

IROOT=  6:  0.443256 au    12.062 eV   97283.4 cm**-1
  Amplitude    Excitation
  -0.110780     3 ->   8
  -0.991903     6 ->   9
  Ground state amplitude:  0.000000

Percentage Active Character     99.71

  Amplitude    Excitation in Canonical Basis
  -0.109728     3 ->   8
  -0.988030     6 ->   9
```

对于每个根，输出的第一组激发振幅是在 CIS 自然跃迁轨道（NTO）基中计算的，第二组则是在 RHF 正则轨道基中求得的。

(sec:spectroscopyproperties.excitedstates.ihfsmr.capabilities)=
### 支持的计算

目前，IH-FSMR-CCSD 程序仅能以 RHF 为参考计算闭壳层体系的激发能，支持串行和并行运行。对于闭壳层体系（RHF），采用 bt-PNO 近似可以降低计算标度。跃迁矩和溶剂化校正可通过 CIS 近似求得。

```{index} PNO-CC
```
(sec:spectroscopyproperties.excitedstates.dleom)=
## 用基于 PNO 的耦合簇方法计算激发态

上一节所述方法以正则 CCSD 或 MP2 基态为基础。采用正则 CCSD 振幅时，EOM-CC 和 STEOM-CC 只能用于小分子。也可使用 MP2 振幅（如 EOM-CCSD(2) 或 STEOM-CCSD(2)），但会显著降低精度。

bt-PNO-EOM-CCSD 用基于 DLPNO 的 CCSD 取代开销最大的基态 CCSD 计算，兼顾精度与计算成本。其结果与正则 EOM-CCSD 结果的典型偏差约为 0.01 eV。详细说明见 {ref}`sec:spectroscopyproperties.dleom`。

(sec:spectroscopyproperties.excitedstates.dleom.general)=
### 基本用法

进行基于 PNO 的 EOM 计算，最简单的方式是使用 bt-PNO-EOM-CCSD 关键词并指定所需的根数。与基态 DLPNO-CCSD 计算一样，还必须指定辅助基组。

```orca
! bt-PNO-EOM-CCSD def2-TZVP def2-TZVP/C def2/J TightSCF

%mdci
  nroots 9
end

*xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
*
```

<!-- >```orcainput
! bt-PNO-EOM-CCSD def2-TZVP def2-TZVP/C def2/J TightSCF

%mdci
  nroots 9
end

*xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
*
``` -->

输出与正则 EOM-CCSD 计算类似：

```orca
----------------------
EOM-CCSD RESULTS (RHS)
----------------------

IROOT=  1:  0.145420 au     3.957 eV   31915.9 cm**-1
  Amplitude    Excitation
   0.650351     7 ->   8   
  -0.162540     7 ->  13  
  Ground state amplitude:  0.000000
Percentage singles character=     92.33

IROOT=  2:  0.311168 au     8.467 eV   68293.4 cm**-1
  Amplitude    Excitation
   0.650800     7 ->   9   
  -0.155532     7 ->  11  
  Ground state amplitude: -0.000000
Percentage singles character=     90.95

IROOT=  3:  0.337404 au     9.181 eV   74051.7 cm**-1
  Amplitude    Excitation
   0.652018     5 ->   8   
  -0.169980     5 ->  13  
  Ground state amplitude:  0.000000
Percentage singles character=     91.87

IROOT=  4:  0.348225 au     9.476 eV   76426.6 cm**-1
  Amplitude    Excitation
   0.152132     7 ->   9   
   0.652819     7 ->  11  
  Ground state amplitude:  0.000000
Percentage singles character=     92.35

IROOT=  5:  0.354668 au     9.651 eV   77840.6 cm**-1
  Amplitude    Excitation
   0.545649     6 ->   8   
  -0.339835     7 ->  10  
   0.170720     6 ->   8     6 ->   8   
  Ground state amplitude:  0.032711
Percentage singles character=     87.10

IROOT=  6:  0.379606 au    10.330 eV   83313.9 cm**-1
  Amplitude    Excitation
   0.636153     4 ->   8   
  -0.160301     4 ->  13  
  -0.109552     7 ->   8   
   0.143497     7 ->   8     6 ->   8   
  Ground state amplitude:  0.000000
Percentage singles character=     88.55

IROOT=  7:  0.386807 au    10.526 eV   84894.3 cm**-1
  Amplitude    Excitation
   0.257812     6 ->   8   
   0.584151     7 ->  10  
   0.181783     7 ->  14  
  Ground state amplitude:  0.038804
Percentage singles character=     90.30

IROOT=  8:  0.440552 au    11.988 eV   96690.1 cm**-1
  Amplitude    Excitation
  -0.655574     6 ->   9   
  -0.104097     6 ->  16  
  -0.112700     6 ->   9     6 ->   8   
  Ground state amplitude:  0.000000
Percentage singles character=     87.92

IROOT=  9:  0.447219 au    12.169 eV   98153.2 cm**-1
  Amplitude    Excitation
   0.162756     7 ->   8
   0.651078     7 ->  13
  Ground state amplitude:  0.000000
Percentage singles character=     90.36
```

IP 和 EA 版本可分别使用关键词 bt-PNO-IP-EOM-CCSD 和 bt-PNO-EA-EOM-CCSD 调用。使用 bt-PNO-STEOM-CCSD 则可调用 STEOM 版本。

(sec:spectroscopyproperties.excitedstates.dleom.capabilities)=
### 支持的计算

对于闭壳层和开壳层体系，基于 PNO 的方法均支持正则 EOM-CC 和 STEOM-CC 的全部功能。

```{index} DLPNO-EOM-CC
```
(sec:spectroscopyproperties.excitedstates.dlpnoeom)=
## 用基于 DLPNO 的耦合簇方法计算激发态

DLPNO-STEOM-CCSD 充分利用 DLPNO 近似，在保持 STEOM-CCSD 精度的同时降低计算标度。

:::{important}
-   DLPNO-STEOM-CCSD 目前仅适用于闭壳层体系！
:::

(sec:spectroscopyproperties.excitedstates.dlpnoeom.general)=
### 基本用法

进行基于 DLPNO 的 STEOM 计算，最简单的方式是使用 `STEOM-DLPNO-CCSD` 关键词并指定所需的根数。与基态 DLPNO-CCSD 计算一样，还必须指定辅助基组。

与其他 CCSD 方法一样，必须为 ORCA 分配充足的内存。制约这一方法向大体系扩展的是临时文件大小及相应的磁盘空间需求。对于基函数超过 1500 个的分子，临时文件大小开始呈指数增长，可达数 TB。

以下是推荐用于 STEOM-DLPNO-CCSD 计算的标准输入。各关键词及其他功能的详细说明见 {ref}`sec:spectroscopyproperties.steom` 和 {ref}`sec:spectroscopyproperties.dlpno-steom`。该方法在有机分子中的应用可参阅 {cite}`Berraud-Pache2020` 和 {cite}`Sirohiwal2020`，在半导体中的应用可参阅 {cite}`Dittmer2019`。

```orca
! STEOM-DLPNO-CCSD def2-TZVP def2-TZVP/C def2/J TightSCF

%mdci
  NRoots 6
  DoRootWise true
  OThresh 0.005
  VThresh 0.005
  TCutPNOSingles 1e-11
  NDAV 400
  DoStoreSTEOM true
  DoSimpleDens false
  AddL2Term True
  DTol 1e-5
end

* xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
*
```

<!-- >```orcainput
! STEOM-DLPNO-CCSD def2-TZVP def2-TZVP/C def2/J TightSCF

%mdci
  NRoots 6
  DoRootWise true
  OThresh 0.005
  VThresh 0.005
  TCutPNOSingles 1e-11
  NDAV 400
  DoStoreSTEOM true
  DoSimpleDens false
  AddL2Term True
  DTol 1e-5
end

* xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
*
``` -->

输出与常规 DLPNO-STEOM-CCSD 计算类似：
calculation:

```orca
-------------------------------
STEOM-CCSD RESULTS (SINGLETS) 
-------------------------------

IROOT=  1:  0.144275 au     3.926 eV   31664.7 cm**-1
  Amplitude    Excitation
  -0.142146     4 ->   8   
  -0.988793     7 ->   8   
  Ground state amplitude:  0.000000

Percentage Active Character     99.79

  Amplitude    Excitation in Canonical Basis
  -0.134936     4 ->   8   
  -0.955031     7 ->   8   
   0.236743     7 ->  13  

IROOT=  2:  0.308093 au     8.384 eV   67618.5 cm**-1
  Amplitude    Excitation
   0.971471     7 ->   9   
   0.214898     7 ->  10  
  Ground state amplitude: -0.000000

Percentage Active Character     99.67

  Amplitude    Excitation in Canonical Basis
   0.956929     7 ->   9   
  -0.236568     7 ->  11  
   0.102573     7 ->  16  

IROOT=  3:  0.331790 au     9.028 eV   72819.4 cm**-1
  Amplitude    Excitation
   0.993677     5 ->   8   
  Ground state amplitude: -0.000000

Percentage Active Character     98.87

  Amplitude    Excitation in Canonical Basis
   0.957221     5 ->   8   
  -0.250140     5 ->  13
  -0.105951     5 ->  18

IROOT=  4:  0.346876 au     9.439 eV   76130.4 cm**-1
  Amplitude    Excitation
  -0.104901     4 ->  10
   0.198176     7 ->   9
  -0.972572     7 ->  10
  Ground state amplitude: -0.000000

Percentage Active Character     99.65

  Amplitude    Excitation in Canonical Basis
   0.100880     4 ->  11
   0.218873     7 ->   9
   0.956923     7 ->  11
  -0.113897     7 ->  19

IROOT=  5:  0.347460 au     9.455 eV   76258.7 cm**-1
  Amplitude    Excitation
   0.139551     4 ->  11
   0.106649     4 ->  12
  -0.801186     6 ->   8
   0.455613     7 ->  11
   0.302458     7 ->  12
  Ground state amplitude:  0.027275

  Percentage Active Character     87.08

Warning:: the state may have not converged with respect to active space
-------------------- Handle with Care --------------------

  Amplitude    Excitation in Canonical Basis
   0.163791     4 ->  10
  -0.785701     6 ->   8
   0.159149     6 ->  13
   0.527833     7 ->  10
  -0.133085     7 ->  17

IROOT=  6:  0.379059 au    10.315 eV   83193.9 cm**-1
  Amplitude    Excitation
  -0.983700     4 ->   8
   0.155239     7 ->   8
  Ground state amplitude:  0.000000

Percentage Active Character     99.48

  Amplitude    Excitation in Canonical Basis
  -0.951092     4 ->   8
   0.235046     4 ->  13
   0.157714     7 ->   8
```

IP 和 EA 版本可分别使用关键词 IP-EOM-DLPNO-CCSD 和 EA-EOM-DLPNO-CCSD 调用。与正则 STEOM-CCSD 一样，对每个根输出的第一组激发振幅是在 CIS 自然跃迁轨道（NTO）基中计算的，第二组则是在 RHF 正则轨道基中求得的。
