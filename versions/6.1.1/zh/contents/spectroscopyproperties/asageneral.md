(sec:spectroscopyproperties.asa)=
# 使用 orca_asa 模拟和拟合电子光谱的振电子结构、共振拉曼激发轮廓及共振拉曼谱 

:::{admonition} 自 ORCA 6.0.0 起弃用
:class: warning
- `orca_asa` 已停止维护。6.0.0 发行版中仍包含该程序，相关文档保留如下。但程序可能无法正常运行，未来版本的 ORCA 将移除它！
- `!NMScan` 和 `!NMGrad` 关键词仍可使用，但相关计算可能失败，也可能无法为 `orca_asa` 生成有效输入。适用时请改用 [ESD 模块](#sec:spectroscopyproperties.esd)。
:::


本节介绍吸收、荧光和共振拉曼等光谱的模拟与拟合。ORCA 的这一部分相对独立，除量子化学计算外，也可单独用于数据分析。程序名为 `orca_asa`，其中 ASA 是“[A]{.underline}dvanced [S]{.underline}pectral [A]{.underline}nalysis”（高级光谱分析）的缩写。整个程序由 Taras Petrenko 博士设计。

基本用法如下：先运行 ORCA，生成 `orca_asa` 所需的数据，并写出初始输入文件。可直接用此文件运行 `orca_asa`，预测吸收、荧光或共振拉曼谱，也可先编辑输入文件，调整模拟参数。另一项重要用途是利用 `orca_asa` 根据实验数据拟合模型参数。

(fig:714)=
```{figure} ../../images/714.*
:height: 400px
```

下文所有示例都取自文献 {cite}`petrenko2007analysis`。凡使用 `orca_asa` 开展研究，均须引用该文献！

(sec:spectroscopyproperties.asa.general)=
## 程序概述

程序输入包括：（1）所选模型、表征分子电子结构的模型参数以及线形因子；（2）模拟光谱的范围和分辨率；（3）生成共振拉曼（rR）激发轮廓及光谱时所考虑的振动跃迁；（4）依模型而定的算法选项；（5）拟合选项。

第（1）至（3）项中的所有可选参数均在 `%sim` 块中给出，拟合选项在 `%fit` 块中给出。模型参数则分别在下文介绍的各个块中指定。`orca_asa` 与 ORCA 有接口，并沿用了 ORCA 的输入风格。运行 ORCA 时也可生成 `orca_asa` 的输入。

当前实现提供三种模型：简单模型（Simple）、独立模式位移谐振子模型（IMDHO）和允许频率变化的独立模式位移谐振子模型（IMDHOFA）。

(sec:spectroscopyproperties.asa.input)=
## 光谱模拟：输入结构与模型参数

(sec:spectroscopyproperties.asa.input.simple)=
### 示例：简单模型

这是吸收谱分析中常用的最简单模型。它忽略电子跃迁的振动结构，以标准线形函数近似各条电子谱带，通常采用高斯函数、洛伦兹函数或二者混合的 Voigt 函数。只有当电子光谱中的振动级进未被分辨时，该模型才有意义。在此近似下，吸收强度取决于入射光子能量（$E_{L} )$、电子跃迁能量（$E_{T} )$ 以及跃迁电偶极矩（$\mathrm{\mathbf{M} }$，在基态平衡几何处计算）。线形由均匀线宽 $\Gamma$ 以及跃迁能量高斯分布的标准差 $\sigma$ 描述。下例给出了一个简单输入，展示如何使用不同的强度和线形参数模拟吸收带的带形。

```orca
# example001.inp
#
# Input file to generate absorption spectrum consisting
# of 3 bands   with different lineshape factors:
#
# 1. Lorentzian centered at 18000cm**-1 (damping factor Gamma= 100 cm**-1)
# 2. Gaussian   centered at 20000cm**-1
#    (standard deviation Sigma= 100 cm**-1)
# 3. Mixed Gaussian-Lorentzian band representing Voigt profile
#    centered at 21000 cm**-1

%sim
         Model Simple

         # Spectral range for absorption simulation:
         AbsRange     17000.0,   23000.0

         # Number of points to simulate absorption spectrum:
         NAbsPoints  2000

end


#---------------------------------------------------------------------------
#  Transition        Gamma    Sigma  Transition Dipole Moment (atomic unit)
#  Energy (cm**-1)  (cm**-1) (cm**-1)      Mx          My        Mz
#---------------------------------------------------------------------------

$el_states
3     # number of electronic states
   1  18000.0        100.00      0.0        1.0         0.0       0.0
   2  20000.0          0.00    100.0        1.0         0.0       0.0
   3  22000.0         50.00     50.0        1.0         0.0       0.0
```

各跃迁所达电子终态的参数在 `$el_states` 块中指定。计算所用的光谱范围和分辨率由 `%sim` 块中的 `AbsRange` 和 `NAbsPoints` 关键词定义。若 `NAbsPoints>1`，程序会自动计算吸收光谱。运行 `orca_asa` 后，当前目录下的 `example001.abs.dat` 文件以简单的两列 ASCII 格式保存吸收光谱，可用任意电子表格程序绘图。各电子跃迁对应的吸收光谱保存在 `example001.abs.as.dat` 文件中（后缀“`as`”表示“所有态”）。

(fig:715)=
```{figure} ../../images/715.*

 用 orca_asa 处理文件 `example001.inp.` 得到的吸收光谱。三个谱带的线形参数各不相同。尽管所有跃迁的跃迁电偶极矩相同，其强度仍按各自的跃迁能成比例缩放。
```

程序输出还列出各条电子谱带的振子强度和半高全宽（FWHM）：

```orca
----------------------------------------------
   State       EV        fosc    Stokes shift
            (cm**-1)               (cm**-1)
----------------------------------------------
    1:      18000.00   0.054676      0.00
    2:      20000.00   0.060751      0.00
    3:      22000.00   0.066826      0.00


----------------------------------------
   BROADENING PARAMETETRS (cm**-1)
----------------------------------------
   State     Gamma     Sigma      FWHM
----------------------------------------
    1:        100.00      0.00    200.00
    2:          0.00    100.00    235.48
    3:         50.00     50.00    180.07
```

尽管这三种线形函数本身均对称，各条吸收带的整体带形却并不对称，因为消光系数（吸收截面）还正比于入射光子能量。当线宽超过峰位能量的 10% 时，电子谱带的不对称性就可能相当明显。

(sec:spectroscopyproperties.asa.input.imdho)=
### 示例：用 IMDHO 模型模拟吸收谱与荧光谱

在能够成功预测多种实际体系电子光谱振动结构及 rR 强度的方法中，IMDHO 模型最为简单。它作如下假设：

1.  基态和激发态势能面均为谐势能面；

2.  激发态势能面的原点相对于基态发生位移；

3.  激发态中振动频率不变，简正模式不发生旋转；

4.  电子跃迁偶极矩与核坐标无关。

除上述简单模型的参数外，IMDHO 还需要振动自由度的信息，即基态振动频率 $\left\{{ \omega_{gm} } \right\}$ 和（无量纲）原点位移 $\left\{{ \Delta_{mi} } \right\}$。其中 $i$ 和 $m$ 分别标记电子态与简正模式。$\Delta$ 以无量纲简正坐标表示。因此，使用 IMDHO 模型时须指定以下输入块：

-   `$el_states` 块包含各电子态的参数 $E_{T}, \Gamma, \sigma, \mathrm{\mathbf{M} }$。默认情况下，$E_{T}$ 表示两个电子态势能面极小点之间的绝热能差。也可在 `%sim` 块中指定关键词 `EnInput=EV`，将其重新定义为垂直跃迁能。

-   `$vib_freq_gs` 块给出基态振动频率。

-   `$sdnc` 块以矩阵形式给出参数 $\left\{{ \Delta_{mi} } \right\}$，第 $i$ 列表示第 $i$ 个激发态势能面沿各简正模式的无量纲位移。

文件 `example002.inp` 给出了模拟某体系吸收谱和荧光谱的输入。该体系的激发态原点沿 5 个简正坐标均有显著位移。

```orca
# example002.inp
#
# Input file for simulation  of vibrational structure
# in absorption and fluorescence spectra assuming
# origin shift of excited PES along 5 normal coordinates.
# The simulated spectra closely reproduce the experimental
# optical bandshapes for the tetracene molecule.
#
%sim
     Model IMDHO

     # spectral range for absorption simulation (cm**-1)
     AbsRange    20000.0, 27000.0
     NAbsPoints  2000             # number of points in absorption spectrum

     # spectral range for simulation of fluorescence (cm**-1)
     FlRange     22000.0, 16000.0
     NFlPoints   2000      # number of points in fluorescence spectrum

     # the following options require the spectra to be normalized
     # so that their maxima are equal to 1.0
     AbsScaleMode Rel
     FlScaleMode  Rel   # default  for fluorescence

     # for absorption spectrum the default option is AbsScaleMode= Ext
     # which stands for extinction coefficient

end

#---------------------------------------------------------------------------
#   Transition        Gamma    Sigma  Transition Dipole Moment (atomic unit)
#   Energy (cm**-1)  (cm**-1) (cm**-1)      Mx          My          Mz
#---------------------------------------------------------------------------

$el_states
1
   1  21140.0         50.00    100.0        1.0         0.0         0.0


# Block specifying Stokes Shift parameter for each electronic state
# This information is optional
$ss
1   # number of excited states
  1   300.0      # the Stokes shift for the 1st electronic transition

# Block providing the values of VIBrational FREQuencies
# for 5 Ground-State normal modes.
# Obligatory for IMDHO and IMDHOFA models.
$vib_freq_gs
5
    1      310.0
    2     1193.0
    3     1386.0
    4     1500.0
    5     1530.0


# Block specifying origin Shift of the excite-state PES
# along each normal mode in terms of the ground-state
# Dimensionless Normal Coordinates
# Obligatory for IMDHO and IMDHOFA models.
$sdnc
5 1
               1
     1       0.698
     2      -0.574
     3       0.932
     4      -0.692
     5       0.561
```

若同时满足 `NAbsPoints>1` 和 `NFlPoints> 1`，程序会自动计算吸收光谱和荧光光谱。输入文件还包含可选的 `$ss ` 块，用于指定各电子跃迁的斯托克斯位移 $\lambda$。如 {numref}`fig:716` 所示，该参数等于吸收光谱与荧光光谱中两个 0-0 振动峰之间的能量差。一般而言，$\lambda$ 既反映溶剂效应，也反映输入中未指定的低频模式所产生的未分辨振动结构。为使模拟光谱归一化至 1，本例在 `%sim` 块中指定了参数 `AbsScaleMode=Rel` 和 `FlScaleMode=Rel`。计算得到的吸收光谱和荧光光谱分别保存在文件 `example002.abs.dat` 和 `example002.fl.dat` 中。

(fig:716)=
```{figure} ../../images/716.*

用 `orca_asa` 处理文件 `example002.inp.` 得到的吸收光谱和荧光光谱。将均匀展宽设为 $\Gamma = 10 \, \text{cm}^{-1}$ 时，可以分辨谱带中的振动结构，并识别各种基频跃迁与组合跃迁。
```

(sec:spectroscopyproperties.asa.input.imdhofa)=
### 示例：用 IMDHOFA 模型模拟吸收谱与荧光谱

IMDHOFA（允许频率变化的独立模式位移谐振子模型）允许激发态的振动频率发生变化，其余假设与 IMDHO 模型相同。文件 `example003.inp` 的输入参数与 `example002.inp` 几乎相同。在 `%sim` 块中指定关键词 `Model=IMDHOFA` 即可调用 IMDHOFA 模型。此外，还必须提供 `$vib_freq_es` 块，其中以矩阵形式给出激发态振动频率 $\left\{{ \omega_{emi} } \right\}$，第 $i$ 列列出第 $i$ 个激发态势能面上所有简正模式的振动频率。

```orca
# Block providing the values of VIBrational FREQuencies
# for 5 Excited-State normal modes.
# Obligatory for IMDHOFA model.

$vib_freq_es
5  1         # number of modes and number of excited states
             1
    1      410.0
    2     1293.0
    3     1400.0
    4     1600.0
    5     1730.0
```

(fig:717)=
```{figure} ../../images/717.*

使用 `orca_asa` 运行 `example003.inp` 得到的吸收谱和荧光谱。图中还给出了均匀展宽为 $\Gamma = 10 \, \text{cm}^{-1}$ 时的高分辨率光谱。
```

(sec:spectroscopyproperties.asa.input.paraimdho)=
### 示例：用 IMDHO 模型模拟吸收谱与荧光谱中的有效展宽、有效 Stokes 位移和温度效应

对于 IMDHO 模型，`orca_asa` 可在有限温度近似下模拟吸收光谱和发射光谱。关键词 `Model=IMDHO ` 采用零温近似，设为 `Model=IMDHOT` 则计算有限温度下的光谱，温度由 `%sim` 块中的参数 `TK` 指定：

```orca
# example004.inp
#
#
%sim
     Model IMDHOT
     TK 300 # temperature (in Kelvin)

     # spectral range for absorption simulation (cm**-1)
     AbsRange    18000.0, 35000.0
     NAbsPoints  5000             # number of points in absorption spectrum

     # spectral range for simulation of fluorescence (cm**-1)
     FlRange     22000.0, 10000.0
     NFlPoints   5000      # number of points in fluorescence spectrum

     # the following options require the spectra to be normalized
     # so that their maxima are equal to 1.0
     AbsScaleMode Rel
     FlScaleMode  Rel   # default  for fluorescence
end

#---------------------------------------------------------------------------
#   Transition        Gamma    Sigma  Transition Dipole Moment (atomic unit)
#   Energy (cm**-1)  (cm**-1) (cm**-1)      Mx          My          Mz
#---------------------------------------------------------------------------

$el_states
1
   1  21140.0         50.00    100.0        1.0         0.0         0.0


# Block specifying Stokes Shift parameter for each electronic state
$ss
1   # number of excited states
  1   300.0      # the Stokes shift for the 1st electronic transition

# Block providing the values of VIBrational FREQuencies
# for 10 Ground-State normal modes.
$vib_freq_gs
10
    1       30.0
    2       80.0
    3       100.0
    4       120.0
    5       130.0
    6      140.0
    7      160.0
    8      200.0
    9      310.0
   10     1300.0

# Block specifying origin Shift of the excite-state PES
# along each normal mode in terms of the ground-state
# Dimensionless Normal Coordinates
$sdnc
 10  1
              1
     1       2.5
     2       2.0
     3       1.8
     4       1.9
     5       1.5
     6       1.9
     7       2.4
     8       1.9
     9       2.5
    10       0.9
```

此例说明了大分子中的一种典型情况：对于给定的激发态势能面，有多个低频模式具有显著的无量纲位移。当振动态密度很高，且其频率低于或接近固有半高全宽（由 $\Gamma$ 和 $\sigma$ 决定）时，振动级进无法分辨，光谱变得十分弥散，吸收峰与发射峰之间的间距也很大（{numref}`fig:717`）。此外，当 $h\nu_{i} \leqslant kT$ 时，有效带宽与峰位都会明显受温度影响。

(fig:718)=
```{figure} ../../images/718.*

用 `orca_asa` 处理文件 `example004.inp` 得到的 T$=$0 K（蓝色）和 T$=$300 K（红色）下的吸收光谱和荧光光谱。黑线表示计算中排除所有低频模式后得到的光谱。
```

程序通过简单的自洽过程估算有效 Stokes 位移和线宽参数，结果列在 `orca_asa` 的输出中：

```orca
------------------------------------------------------------------------------
State      E0           EV       fosc    Stokes shift  Effective Stokes shift
          (cm**-1)     (cm**-1)              (cm**-1)           (cm**-1)
------------------------------------------------------------------------------
    1:     21140.00   24535.85   0.074529    300.00             7091.70


-------------------------------------------------------------------------------------------
                                BROADENING PARAMETETRS (cm**-1)
-------------------------------------------------------------------------------------------
               Intrinsic                                    Effective
State  --------------------------  --------------------------------------------------------
                                                  Sigma                         FWHM
      Gamma    Sigma    FWHM      ---------------------------   ---------------------------
                                    0K     298.15K   300.00K      0K     298.15K   300.00K
-------------------------------------------------------------------------------------------
 1:  50.00   100.00   293.50     1125.34   1411.13   1413.57   2703.84   3376.75   3382.48
```

有效参数的估算较为粗略，可能与从计算光谱直接读出的值有明显偏差，但通常能正确反映有效振电子展宽和 Stokes 位移的数量级。由上述程序输出可见，有效带形以高斯特征为主，并随温度变化：$\sigma = 1125 \, \text{cm}^{-1}$（$T = 0$ K），$\sigma =1414 \, \text{cm}^{-1}$（$T=300$ K）。事实上，如 {numref}`fig:719` 所示，$T=300$ K 的吸收谱可用 $\sigma = 1388 \, \text{cm}^{-1}$（FWHM$= 3270 \, \text{cm}^{-1}$）的高斯线形很好地拟合。温度升高时，光谱与高斯拟合曲线之间的偏差进一步减小。

在分子系综中，电子跃迁能量若服从正态分布，将产生高斯形的吸收带。然而，相应标准差预计仅为 100 cm$^{-1}$ 量级，因此，常见的 1000 cm$^{-1}$ 量级的高斯带宽很可能来自未分辨的振电子级进。对模型参数的量子化学计算总体上支持这一判断。原则上，有效带宽参数也可用于表征和归属各条电子谱带。

(fig:719)=
```{figure} ../../images/719.*

用 `orca_asa` 处理文件 `example004.inp` 得到的 $T=300$ K 下的吸收光谱（蓝色）。红线表示计算光谱的高斯拟合结果。
```

(sec:spectroscopyproperties.asa.input.raman1)=
### 示例：模拟*反式*-1,3,5-己三烯 1-$^1$A$_g$ $\rightarrow$ 1-$^1$B$_u$ 跃迁的吸收谱和共振拉曼谱

己三烯分子有 9 个全对称简正模式，它们主导吸收谱中的振动结构，并在强电偶极允许的 $1-^{1}A_{g} \rightarrow 1-^{1}B_{u}$ 跃迁（约 40000 cm$^{-1}$）的 rR 谱中具有活性。除忽略激发态简正模式旋转所造成的少数细节差异外，IMDHO 模型对这些光谱的描述相当令人满意。

下例说明如何模拟吸收谱，以及任意多个预先指定的激发能量下的 rR 谱。

```orca
#
# example005.inp
#
# input for simulation of absorption and resonance Raman spectra
# using experimental values of transition energy and displacement
# parameters corresponding to the strongly allowed 1-1Ag 1-1Bu transition
# in trans-1,3,5-hexatriene
#
%sim
   Model IMDHO

   AbsRange     38000.0,   48000.0
   NAbsPoints   2000
   AbsScaleMode Rel

   # resonance Raman intensities will be calculated
   # for all vibrational states with excitation number
   # up to RamanOrder:
   RamanOrder  4

   # excitation energies (cm**-1) for which rR spectra will be calculated:
   RRSE 39500, 39800, 41400

   # full width half maximum of Raman bands in rR spectra (cm**-1):
   RRS_FWHM  10

   RSRange   0, 5000  # spectral range for simulation of rR spectra (cm**-1)
   NRRSPoints  5000   # number of points to simulate rR spectra (cm**-1)

end


$el_states
1
   1  39800.0      150.00    0.0     1.0   0.0   0.0


$vib_freq_gs
9
    1      354.0
    2      444.0
    3      934.0
    4     1192.0
    5     1290.0
    6     1305.0
    7     1403.0
    8     1581.0
    9     1635.0

$sdnc
9 1
               1
      1       0.55
      2       0.23
      3       0.23
      4       0.82
      5       0.485
      6       0.00
      7       0.085
      8       0.38
      9       1.32
```

运行 `orca_asa` 后将生成以下文件：

-   `example005abs.dat` 包含模拟的吸收谱，见 {numref}`fig:720`。

-   `example005.o4.rrs.39500.dat`、`example005.o4.rrs.39800.dat` 和 `example005.o4.rrs.41400.dat` 分别包含激发能量为 39500、39800 和 41400 cm$^{-1}$ 时的模拟 rR 谱。后缀“`o4`”表示输入中通过 `RamanOrder=4` 指定的拉曼散射阶数。rR 谱见 {numref}`fig:721`。

-   `example005.o4.rrs.39500.stk`、`example005.o4.rrs.39800.stk` 和 `example005.o4.rrs.41400.stk` 给出每个振动跃迁的拉曼位移及强度。相应振动态以被激发模式的量子数标记。

(fig:720)=
```{figure} ../../images/720.*

用 `orca_asa` 处理文件 `example005.inp` 得到的*反式*-1,3,5-己三烯 $1-^{1}A_{g} \rightarrow 1-^{1}B_{u}$ 跃迁的吸收光谱。
```

(fig:721)=
```{figure} ../../images/721.*

在三种不同激发能下得到的共振拉曼光谱，这三种激发能均与*反式*-1,3,5-己三烯的 $1-^{1}A_{g} \rightarrow 1-^{1}B_{u}$ 跃迁共振。
```

:::{note}

-   多数实际应用主要关注同一共振拉曼（rR）光谱内的相对强度，因此程序默认采用任意强度标度输出 rR 光谱。在 `%sim` 块中指定关键词 `RSISM=ASR`，即可对不同激发能下的 rR 光谱采用同一强度标度（RSISM 表示拉曼光谱强度缩放模式，ASR 表示所有光谱采用统一的相对标度）。默认设置为 `RSISM=SSR`（SSR 表示单张光谱采用相对标度），此时每张 rR 光谱分别归一化，使其最强谱带的强度为 1.0。以参考信号（如溶剂的拉曼谱带）的强度为基准适当归一化后，即可比较不同激发能下测得的 rR 光谱中各谱带的相对强度。我们也在考虑扩展这一方法，以总散射截面或微分散射截面给出 rR 绝对强度。

-   在谐振模型中，对于单个电子态，只要电子跃迁偶极矩不严格为零，其数值既不影响 rR 相对强度，也不影响设置 `AbsScaleMode=Rel` 时的吸收带形。
:::

上例生成的共振拉曼谱包含总激发量子数不超过 `RamanOrder` 指定值的所有振动跃迁。也可以通过 `$rr_vib_states` 块显式指定与各基频带、泛频带及组合频带对应的振动态。此时程序将另外生成仅包含这些振动跃迁的 rR 谱。

```orca
$rr_vib_states 5 # total number of vibrational transitions
 1
   modes 1
   quanta 1; # final vibrational state for the fundamental
             # band corresponding to mode 1
 2
   modes 9
   quanta 1; # final vibrational state for the fundamental
             # band corresponding to mode 9
 3
   modes 3, 4
   quanta 1, 1; # final vibrational state for the combination band involving 
                # single excitations in modes 3 and 4
 4
   modes 5
   quanta 3; # final vibrational state for the second overtone band 
             # corresponding to mode 5
 5
   modes 1, 5,9
   quanta 1,2, 1; # final vibrational state for the combination band
                  # involving single excitations in modes 1 and 2, and
		  # double excitation in mode 5
```

每个振动跃迁通过如下结构的子块指定：

```orca
k
          modes m1,m2,...mn
          quanta q1,q2,...qn;
```

即第 $k$ 个跃迁由激发量子数 $q_{i}$ 及其所属模式 $m_{i}$ 描述，相应的拉曼位移为 $\nu =\sum\nolimits{ q_{i} \nu_{i} }$，其中 $\nu_{i}$ 为模式 $m_{i}$ 的振动频率。

运行 `orca_asa` 后还将生成以下文件：

-   `example005.us.rrs.39500.dat`、`example005.us.rrs.39800.dat` 和 `example005.us.rrs.41400.dat` 分别保存激发能为 39500、39800 和 41400 cm$^{-1}$ 时的模拟 rR 光谱，仅包含 `$rr_vib_states` 块中指定的振动跃迁。后缀“us”表示“用户指定的振动态”。

-   `example005.us.rrs.39500.stk`、`example005.us.rrs.39800.stk` 和 `example005.us.rrs.41400.stk` 给出 `$rr_vib_states` 块中各个振动跃迁的拉曼位移与强度。

(sec:spectroscopyproperties.asa.input.raman2)=
### 示例：模拟*反式*-1,3,5-己三烯 1-$^1$A$_g$ $\rightarrow$ 1-$^1$B$_u$ 跃迁的吸收谱和共振拉曼激发轮廓

下例给出模拟吸收带形和共振拉曼激发轮廓（RRP）的输入：

```orca
#
# example006.inp
#
# input for simulation of absorption and resonance Raman profiles
# using experimental values of transition energy and displacement
# parameters corresponding to the strongly allowed 1-1Ag 1-1Bu transition
# in trans-1,3,5-hexatriene
#

%sim
     Model IMDHO

     AbsRange     38000.0,   48000.0
     NAbsPoints   2000
     AbsScaleMode Rel

     RRPRange   38000.0, 48000.0 # spectral range for simulation of
                                 # rR profiles (cm**-1)

     NRRPPoints   2000 # number of points for simulation of rR profiles
     CAR 0.8

     RamanOrder 2
end

$el_states
1
   1  39800.0      150.00    0.0     1.0   0.0   0.0

$vib_freq_gs
9
    1      354.000000
    2      444.000000
    3      934.000000
    4     1192.000000
    5     1290.000000
    6     1305.000000
    7     1403.000000
    8     1581.000000
    9     1635.000000

$sdnc
9 1
               1
      1       0.55
      2       0.23
      3       0.23
      4       0.82
      5       0.485
      6       0.00
      7       0.085
      8       0.38
      9       1.32

$rr_vib_states 5 # total number of vibrational transitions
 1
    modes 1
    quanta 1;
 2
    modes 9
    quanta 1;
 3
    modes 3, 4
    quanta 1, 1;
 4
    modes 5
    quanta 3;
5
     modes 1, 5,9
     quanta 1,2, 1;
```

关键词 `RamanOrder=2` 使程序对总激发量子数不超过 2 的全部振动跃迁生成 rR 激发轮廓，激发能量范围及采样点数由 `RRPRange` 和 `NRRPPoints` 指定。程序还会单独生成 `$rr_vib_states` 块中指定的振动态所对应的 rR 激发轮廓。多数情况下只关心 rR 相对强度，并希望比较吸收带与各 rR 激发轮廓的形状，因此此处用 `CAR = 0.8` 将所有振动跃迁的 rR 激发轮廓乘以同一因子，使所有 rR 强度中的最大值与吸收带最大值之比为 0.8。

运行 `orca_asa` 后将生成以下文件：

-   `example006.abs.dat` 包含模拟的吸收谱（{numref}`fig:722`）。

-   `example006.o1.rrp.dat` 和 `example006.o2.rrp.dat` 分别包含总激发量子数为 1 和 2 的振动跃迁的 rR 激发轮廓。所有基频带的 rR 激发轮廓（取自 `example006.o1.rrp.dat`）见 {numref}`fig:722`。

-   `example006.o1.info` 和 `example006.o1.info ` 分别列出总激发量子数为 1 和 2 的振动跃迁及相应的拉曼位移。

-   `example006.us.rrp.1.dat–example006.us.rrp.5.da`t 包含 `$rr_vib_states` 块中指定的第 1 至第 5 个振动跃迁的 rR 激发曲线。

(fig:722)=
```{figure} ../../images/722.*

*反式*-1,3,5-己三烯 $1-^1A_g \rightarrow 1-^1B_u$ 跃迁的吸收谱和各基频带的共振拉曼激发轮廓。
```

(sec:spectroscopyproperties.asa.fit)=
## 实验光谱的拟合

(sec:spectroscopyproperties.asa.fit.gauss)=
### 示例：吸收谱的高斯拟合

吸收谱通常由多条吸收带组成，每条吸收带对应从电子基态到一个电子激发态的跃迁。在分子中，这些跃迁通常有相当明显的展宽。谱带往往彼此重叠，需要将宽阔的吸收包络分解为各个跃迁的贡献。在简单模型下，`orca_asa` 可用标准线形函数（高斯或洛伦兹函数）或更一般的 Voigt 函数之和拟合吸收谱。最常用的是“高斯拟合”，即假设每条谱带均呈高斯线形，选取恰好足以准确描述吸收包络的高斯函数数目。下面以 {numref}`fig:723` 中的实验吸收谱为例，说明简单模型的拟合步骤：

(fig:723)=
```{figure} ../../images/723.*

实验吸收谱。竖线标出光谱拟合输入中用作初猜的跃迁能量。
```

如 {numref}`fig:723` 所示，大致可辨认出 7 个电子谱带。在光谱拟合输入文件的 `$el_states` 块中，给出了吸收光谱各峰顶和肩峰对应的跃迁能初始估计值（在 {numref}`fig:723` 中用短线标出），以及非均匀展宽和跃迁偶极矩各分量的粗略估计值：

```orca
# example007.inp 
#
# Input file for fitting of experimental absorption spectrum
#

%sim
        model Simple
end

%fit
       Fit true               # Global flag to turn on the fit
       AbsFit true            # Flag to include absorption into the fit
       method Simplex
       WeightsAdjust true

       AbsRange 0.0, 100000.0 # absorption spectral range to be included in the fit;
                              # in the present case all experimental points 
                              # will be included


       AbsName "absexp.dat"   # name of the file containing experimental
                              # absorption spectrum in a simple two-column 
                              # ASCII format

       ExpAbsScaleMode Ext    # This keyword indicates that the experimental 
                              # absorption intensity is given in terms of
                              # the extinction coefficient. This is important
                              # for the proper fitting of transition dipole  
                              # moments and oscillator strengths

       NMaxFunc 10000   # maximum number of function evaluations in simplex
                        # algorithm 

       MWADRelTol 1e-5  # Relative Tolerance of the Mean Weighted Absolute 
                        # Difference  (MWAD) function which specifies the        
                        # convergence criterion


       E0Step 500.00    # initial step for the transition energies
                        # in the simplex fitting

       TMStep 0.5       # initial step for the transition dipole moments
                        # in the simplex fitting

       E0SDStep 500.0   # initial step for the inhomogeneous linewidth (Sigma)
                        # in the simplex fitting


end

# ! Parameters specified in the $el_states block 
#   are used as initial guess in the fit

#---------------------------------------------------------------------------
#  Transition        Gamma    Sigma  Transition Dipole Moment (atomic unit)
#  Energy (cm**-1)  (cm**-1) (cm**-1)      Mx          My        Mz
#---------------------------------------------------------------------------

$el_states
7
    1 11270           0.0     1000.00    1.0000     0.0000     0.0000
    2 15100           0.0     1000.00    1.0000     0.0000     0.0000
    3 20230           0.0     1000.00    1.0000     0.0000     0.0000
    4 27500           0.0     1000.00    1.0000     0.0000     0.0000
    5 31550           0.0     1000.00    1.0000     0.0000     0.0000
    6 37070           0.0     1000.00    1.0000     0.0000     0.0000
    7 39800           0.0     1000.00    1.0000     0.0000     0.0000


# the integer values specified in $el_states_c block indicate parameters
# in the $el_states block to be varied
$el_states_c
7
    1    1             0          1          1         0         0
    2    2             0          2          2         0         0
    3    3             0          3          3         0         0
    4    4             0          4          4         0         0
    5    5             0          5          5         0         0
    6    6             0          6          6         0         0
    7    7             0          7          7         0         0
```

约束块 `$el_states_c` 的含义如下：（1）标志 0 表示拟合时固定 `$el_state` 块中的相应参数；（2）若某参数的标志数值等于对应电子态的编号，则独立优化该参数。因此，此例的 `$el_states_c` 要求独立调整所有跃迁能量、非均匀线宽以及跃迁电偶极矩的 x 分量，同时将均匀线宽以及跃迁偶极矩的 y、z 分量固定在初始值。

拟合时需要注意以下几点：

-   常规吸收光谱测量的是取向平均的吸收截面，因此信号强度正比于跃迁电偶极矩的模平方 $\left|{ \mathrm{\mathbf{M} }} \right|^{2}$。只要 $\mathrm{\mathbf{M} }$ 满足 $\left|{ \mathrm{\mathbf{M} }} \right|^{2}= \text{const}$，其各分量的具体取值就不会影响强度。因此，此处只允许 $M_{x}$ 分量变化，否则拟合算法可能难以收敛。

-   在用于最小化的平均绝对差函数中，各实验点的权重之和始终等于实验点数。若实验光子能量等间隔，则各点权重相等。然而，实验吸收光谱最初是按波长采集的，因此在实验电子光谱中，从高能区到低能区，谱点密度可能显著增大。这会使拟合明显偏重低能区。因此，宜根据实验点密度调整各点的相对权重，此项调整由 `%fit` 块中的关键词 `WeightsAdjust` 控制。该参数在本例中影响不大，但通常有助于使各谱区的拟合更均衡。

-   `%fit` 块中的参数 `E0Step`、`TMStep` 和 `E0SDStep` 指定单纯形在 $E_{T} ,\mathrm{\mathbf{M} }, \sigma$ 参数空间各方向上的初始尺度，其大小应大致反映 `$el_states` 块中各参数初始估计值相对于真实值的预期偏差。初始步长设得过小或过大，都可能使拟合质量明显下降。

用 `orca_asa` 对 `example007.inp` 进行拟合时，在 `MWADRelTol=1e-5` 下约经 3600 次函数求值后收敛。拟合结果写入 `example007.001.inp`，文件结构与输入 `example007.inp` 相同。若拟合不够理想或尚未完全收敛，可再次运行 `orca_asa` 进一步优化，生成 `example007.002.inp`，依此类推。必要时可在中间文件中调整某些模型参数，或解除、施加部分约束。输出文件 `example007.001.inp` 的 `$el_states` 块含有拟合所得的模型参数：

```orca
$el_states
7
   1 11368.24     0.00  732.50     1.6290   0.0000   0.0000
   2 15262.33     0.00  495.17    -0.2815   0.0000   0.0000
   3 19500.08     0.00  1023.39     0.2300   0.0000   0.0000
   4 26969.01     0.00  1832.30     1.4089   0.0000   0.0000
   5 31580.41     0.00  1440.87     1.8610   0.0000   0.0000
   6 35769.07     0.00  1804.02     1.5525   0.0000   0.0000
   7 39975.11     0.00  1909.38     2.4745   0.0000   0.0000
```

拟合的整体质量由 MWAD（平均加权绝对差）衡量，收敛时为 $\approx$0.009。

运行 `orca_asa` 后将生成文件 `absexp.fit.dat` 和 `absexp.fit.as.dat`。两个文件均包含 {numref}`fig:724` 所示的实验光谱和拟合光谱。此外，文件 `absexp.fit.as.dat` 还包含各激发态对吸收光谱的贡献。

(fig:724)=
```{figure} ../../images/724.*

实验吸收光谱（黑线）与用 `orca_asa` 处理文件 `example007.inp` 得到的拟合吸收光谱（红线）的比较。蓝线表示各态对吸收光谱的贡献。
```

在 13000 cm$^{-1}$ 附近，拟合谱与实验谱有明显偏差（{numref}`fig:724`），因此值得在 `example007.001.inp` 中加入一个新态的参数，再作拟合：

```orca
$el_states
8
   1 11368.24     0.00  732.50     1.6290   0.0000   0.0000
... ... ...
   8 13280.00     0.00  1000.00     1.000   0.0000   0.0000


$el_states_c
8
   1     1         0        1          1        0        0
... ... ...
   8     8         0        8          8        0        0
```

实际上，本例偏差的形态与 {numref}`fig:721`（见 {ref}`sec:spectroscopyproperties.asa.input.paraimdho`）非常相似，后一个例子是用高斯线形拟合具有振电子展宽的吸收谱。因此，1300 cm$^{-1}$ 附近拟合较差，更可能是由于振电子展宽本身不对称，而非存在另一条电子谱带。

如 {numref}`fig:725` 所示，进一步拟合后，实验吸收谱与拟合谱符合得更好（MWAD$=$0.0045）。

(fig:725)=
```{figure} ../../images/725.*

实验吸收光谱（黑色）与用 `orca_asa` 处理文件 `example007.001.inp` 得到的拟合吸收光谱（红色）的比较。蓝线表示各态对吸收光谱的贡献。
```

由于单纯形最小化算法自身的特点，即使上一次运行已报告收敛，仍可对文件 `example007.002.inp` 再次运行 `orca_asa`，进一步改进拟合。这样可使参数进一步降至 MWAD$=$ 0.0038，从而使拟合光谱与实验光谱更为吻合。

拟合时也可对所有电子态采用相同的非均匀线宽。为此，需在 `$el_states ` 块中将各态的线宽参数初值设为相同值：

```orca
$el_states
8
   1 11118.58     0.00  1000.0      1.0687   0.0000   0.0000
   2 13673.38     0.00  1000.0     -0.5530   0.0000   0.0000
   3 21267.40     0.00  1000.0      0.3675   0.0000   0.0000
   4 27024.71     0.00  1000.0      1.4041   0.0000   0.0000
   5 31414.74     0.00  1000.0      1.7279   0.0000   0.0000
   6 35180.77     0.00  1000.0      1.6246   0.0000   0.0000
   7 39985.52     0.00  1000.0      2.5708   0.0000   0.0000
   8 11665.01     0.00  1000.0      1.2332   0.0000   0.0000
```

此外，约束块应修改如下：

```orca
$el_states_c
8
   1     1         0        1          1        0        0
   2     2         0        1          2        0        0
   3     3         0        1          3        0        0
   4     4         0        1          4        0        0
   5     5         0        1          5        0        0
   6     6         0        1          6        0        0
   7     7         0        1          7        0        0
   8     8         0        1          8        0        0
```

非均匀展宽的约束参数均设为 1。这意味着形式上只有第一个态的 $\sigma_{1}$ 独立变化，其余谱带的线宽 $\left\{{ \sigma_{i} } 
\right\}$ 随之变化，使比值 $\sigma 
_{i} /\sigma_{1}$ 保持初始值，从而让所有态始终使用相同的线宽。

(fig:726)=
```{figure} ../../images/726.*

 实验吸收光谱（黑色）与用 `orca_asa` 处理文件 `example007.002.inp` 得到的拟合吸收光谱（红色）的比较。拟合假定所有电子谱带具有相同的展宽。蓝线表示各态对吸收光谱的贡献。
```

可以看到（{numref}`fig:726`），假设所有电子谱带具有相同线宽，使低能区的拟合质量明显变差（MWAD$=$0.017）。若假设高能区还存在更多电子态，看来可以弥补这一偏差。

注意

-   均匀线宽也可用类似方式纳入拟合。不过，在大多数情况下，它们似乎远小于相应的高斯线宽参数。

-   吸收谱的高斯拟合通常假设各带的线宽参数相同。然而，高斯展宽很大程度上来自未分辨的振电子结构，而振电子结构可随跃迁性质显著变化。因此，允许各带具有不同的高斯带宽在物理上是合理的。

(sec:spectroscopyproperties.asa.fit.raman)=
### 示例：拟合*反式*-1,3,5-己三烯 1-$^1$A$_g$ $\rightarrow$ 1-$^1$B$_u$ 跃迁的吸收谱和共振拉曼谱

下面以己三烯的强电偶极允许跃迁 1-$^{1}$A$_{g}$ $\rightarrow$1-$^{1}$B$_{u}$ 为例，说明如何拟合线形参数和 $\left\{{\Delta_{m} } \right\}$。已知 rR 光谱中最强的谱带对应于吸收光谱中振电活性最高的模式。在 IMDHO 模型中，这种相关性由 $\left\{{ \Delta_{m} } 
\right\}$ 的取值决定。对于给定模式，$\Delta$ 越大，rR 强度越高，吸收光谱中相应的振动级进也越明显。原则上，若能清楚分辨吸收光谱中的所有振动跃迁，仅拟合吸收光谱即可确定 $\left\{{ \Delta 
_{m} } \right\}$。实际上，实验吸收光谱的分辨率有限，难以唯一确定这些参数。观测 rR 光谱既能识别产生吸收光谱中振动级进的模式，也能通过 $\left\{{ \Delta_{m} } \right\}$ 进行定量分析。文件 `example006.inp ` 举例说明如何仅用最少的实验信息进行直接试算拟合，所需信息为（1）一张吸收光谱；（2）给定激发能下各基频谱带的相对 rR 强度。激发能与 39809 cm$^{-1}$ 处的 0-0 振电谱带共振时得到的 rR 光谱见 {numref}`fig:715`。

(fig:727)=
```{figure} ../../images/727.*

*反式*-1,3,5-己三烯 1-$^1$A$_g$ $\rightarrow$ 1-$^1$B$_u$ 跃迁的实验共振拉曼谱。
```

根据实验 rR 谱，可以辨认出产生最强共振拉曼带的七个振动模式。因此，预计这些模式的激发态位移最大，对吸收谱振动结构的影响也最明显。将其振动频率用于拟合输入，如下所示：

```orca
#
# example008.inp
#
# Input for fit of absorption and resonance Raman spectra
# corresponding to the strongly allowed 1-1Ag 1-1Bu transition
# in 1,3,5 trans-hexatriene.
# 
# Parameters to be varied:
# 1) adiabatic minima transiton energy
# 2) homogeneous linewidth (Gamma)
# 3) dimensionless normal coordinate displacements of the 
#    excited-state origin 
#

%sim
      Model IMDHO
end


%fit 
    
    Fit true     # boolean parameter to switch on the fit

    # boolean parameter to include experimental absorption 
    # spectrum in the fit:
    AbsFit true  

    # boolean parameter to include experimental rR spectra
    # specified in $rrs_exp block in the fit:
    RRSFit true

    AbsExpName "hex-abs.dat" # name of the file with experimental absorption
                             # spectrum

    # the following value of keyword ExpAbsScaleMode
    # indicates that only the shape of absorption band 
    # but not its total intensity will be accounted in the fit:
    ExpAbsScaleMode Rel

    # the weight of absorption relative to the total weight of
    #  rR intensities in the difference function to be minimized:
    CWAR  5.0

    NMaxFunc  1000   # maximum number of function evaluations in simplex
                     # algorithm 

    MWADRelTol 1e-4  # Relative Tolerance of the Mean Weighted Absolute 
                     # Difference  (MWAD) function which specifies the        
                     # convergence criterion
    SDNCStep  1.0
                    
end  


# The values specified in $el_states block serve as initial guess in the fit
$el_states
1
   1  40000.0      200.00    0.0     1.0   0.0   0.0

# the integer values specified in $el_states_c block indicate parameters
# in $el_states block to be varied
$el_states_c
1
   1     1            1       0       0     0     0 

# 7 totally symmetric vibrations which give rise to the most
# intense bands in the rR spectra are included into analysis.
# Experimental values of vibration frequencies are given: 
$vib_freq_gs
7
    1      354.0
    2      444.0 
    3      934.0
    4     1192.0
    5     1290.0
    6     1403.0
    7     1635.0

# Initial guess for the values of dimensionless normal
# coordinate displacements of the excited-state origin 
$sdnc
7 1
               1
      1       0.0    
      2       0.0     
      3       0.0      
      4       0.0      
      5       0.0   
      6       0.0    
      7       0.0     

# the integer values specified in $sdnc_c block indicate parameters
# in $sdnc block to be varied
$sdnc_c
7 1
             1
      1        1
      2        2
      3        3
      4        4
      5        5
      6        6
      7        7


# specification  of vibrational transitions and their intensities 
# in experimental rR spectra:
$rrs_exp 
1         # number of rR spectra
1 1       # start of the block specifying the 1st rR spectrum
    Ex 39809.0 # excitation energy for the first rR spectrum
    NTr  7     # number of vibrational transitions for which intensities are 
               # provided 
    1     
       int   10.0  1.0
       modes  1
       quanta 1;
    2     
       int   5.0  1.0
       modes  2
       quanta 1;
    3     
       int   1.5  1.0
       modes  3
       quanta 1;
    4     
       int   21.0  1.0
       modes  4
       quanta 1;
    5     
       int   7.5  1.0
       modes  5
       quanta 1;
    6     
       int   2.0  1.0
       modes  6
       quanta 1;
    7     
       int   46.0  1.0
       modes  7
       quanta 1;
```

任意多个激发能量下的 rR 强度均可在 `$rrs_exp` 块中按以下格式输入：

```orca
$rrs_exp 
1         # number of rR spectra
1 1
```

最后一行的第一个“1”是下文开始描述的 rR 谱的编号。如果第二个数与谱编号相同，则对第一张 rR 谱而言，拟合仅使用该谱内部的相对强度。若输入中给出多张谱，第二个数可取不同值，例如：

```orca
$rrs_exp 
3         # number of rR spectra
1 2 
...
```

此输入表示提供了 3 张 rR 谱，第一张谱的相对强度与第二张谱采用同一标度，拟合时将考虑这一关系。每张 rR 谱的强度输入块中都必须给出激发能量和指定的振动跃迁数。

用 `NTr` 给出振动跃迁数后，须逐一指定各跃迁及其强度。本例有七个子块，结构如下：

```orca
k    int   I  W
          modes m1,m2,...mn  
          quanta q1,q2,...qn;
```

这表示第 $k$ 个跃迁的强度为 $I$，在待最小化的平均绝对差函数中的权重为 $W$（$W$ 为可选参数）。接下来的两行通过给出各模式 $m_{i}$ 的激发量子数 $q_{i}$ 来指定振动跃迁。相应的拉曼位移为 $\nu =\sum\limits_ { q_{i} \nu 
_{i} }$，其中 $\nu_{i}$ 为模式 $m_{i}$ 的振动频率。

要调整的参数在约束块 `$el_states_c` 和 `$sdnc_c` 中指定。这两个块的结构和参数数目分别与 `$el_states` 和 `$sdnc` 相同。对于 `$el_states` 中的参数，若 `$el_states_c` 中的对应值等于电子态编号，则该参数独立变化。同理，对于 `$sdnc` 中的参数，若 `$sdnc_c` 中的对应值等于简正模式编号，则该参数独立变化。约束块中标记为 0 的模型参数在拟合中固定不变。下列参数可能对拟合质量有重要影响：

-   `%fit` 块中的 `CWAR` 指定待最小化的差值函数中吸收强度相对于 rR 强度的权重。若不指定该参数，拟合对输入的 rR 强度几乎不敏感，因为实验吸收谱点数通常远多于输入的 rR 跃迁数。多数情况下，`CWAR` 取 1.0 至 5.0 较为合适，因为吸收强度的实验测量误差预计远小于共振拉曼强度的测量误差。

-   `%fit` 块中的 `SDNCStep` 指定单纯形在 $\left\{{ \Delta_{m} } \right\}$ 参数空间中的初始尺度，其大小应大致反映 `$sdnc ` 块中 $\left\{{ \Delta_{m} } \right\}$ 的初始估计值相对于真实值的预期偏差。本例中可以看到，该参数过大（\>2.0）或过小（\<0.4）都可能使拟合质量显著下降。

-   对于不同类型的参数，单纯形初始尺度的默认值通常合理，但有时调整这些值也会有所帮助：

```orca
  FREQGStep 10.0  # ground-state vibrational frequencies
  FREQEStep 10.0  # excited-state vibrational frequencies
  E0Step    300.0 # transition energies
  SSStep     20.0 # Stokes shift
  TMStep      0.5 # electronic transition dipole moment
  GammaStep  50.0 # homogeneous linewidth
  E0SDStep   50.0 # inhomogeneous linewidth
  SDNCStep    1.0 # origin shift along dimensionless normal coordinate
```

用 `orca_asa` 对文件 `example008.inp` 进行拟合时，约经 700 次函数求值即可收敛（设置为 `MWADRelTol=1e-4` 时）。拟合结果保存在文件 `example008.001.inp` 中，其结构与输入文件 `example008.inp` 相同。因此，若拟合效果不理想或尚未完全收敛，可再次运行 `orca_asa` 继续拟合，生成文件 `example008.002.inp`，依此类推。如有需要，还可修改中间文件中的部分模型参数、解除部分约束，或同时进行这两项调整。输出文件 `example008.001.inp` 中拟合得到的位移参数 $\left\{{ \Delta_{m} } \right\}$ 保存在 `$sdnc` 块中：

```orca
$sdnc                  
7 1                    
                   1   
      1       0.675000 
      2      -0.194484 
      3      -0.217527 
      4       0.811573 
      5       0.529420 
      6      -0.149991 
      7       1.314915
```

本例得到的这些参数实际上与文献报道的己三烯分子参数非常接近！

拟合的整体质量由 MWAD 衡量，在收敛时为 $\approx$0.027。拟合所得的 rR 强度列在 `example008.001.inp` 的注释行中，紧邻实验 rR 强度：

```orca
$rrs_exp
1
   1   1 3.495285e+001
   Ex    39809.00
   NT   7
      1
        Int 10.0 1.0  # simulated intensity: 1.000982e+001
        modes  1
        quanta 1;
      2
        Int 5.0 1.0   # simulated intensity: 8.976285e-001
        modes  2
        quanta 1;
      3
        Int 1.5 1.0   # simulated intensity: 1.255880e+000
        modes  3
        quanta 1;
      4
        Int 21.0 1.0  # simulated intensity: 1.761809e+001
        modes  4
        quanta 1;
      5
        Int 7.5 1.0   # simulated intensity: 7.499749e+000
        modes  5
        quanta 1;
      6
        Int 2.0 1.0   # simulated intensity: 6.014466e-001
        modes  6
        quanta 1;
      7
        Int 46.0 1.0  # simulated intensity: 4.600071e+001
        modes  7
        quanta 1;
```

文件 hex-abs.fit.dat 以 ASCII 格式保存实验和拟合吸收谱，可据此作图，直观评价吸收谱的拟合质量（{numref}`fig:728`）。

(fig:728)=
```{figure} ../../images/728.*

*反式*-1,3,5-己三烯 1-$^1$A$_g$ $\rightarrow$ 1-$^1$B$_u$ 跃迁的实验（黑线）和拟合（红线）吸收谱。
```

:::{note}

-   分析中纳入的实验 rR 强度数据越多，拟合越可靠。原则上，即使只提供有限数目的振动跃迁，也可能得到完全自洽的结果。不过此时对于每个待确定 $\Delta$ 的模式，最好至少纳入一个涉及该模式的拉曼跃迁。

-   若采用 IMDHOFA 模型，并允许激发态振动频率变化，可以改善拟合质量。

-   受初始估计值、单纯形尺度以及单纯形最小化算法自身特点的影响，即使上一次运行已报告收敛，仍可用 `orca_asa` 对文件 `example008.001.inp` 再次拟合。这样有可能使参数进一步降至 `MWAD = 0.021`，从而使拟合光谱与实验光谱更为吻合。

-   因此，宜分 3 步进行拟合：

    1.  用单个洛伦兹谱带拟合 0-0 振电谱带低能侧的预共振区，由此得到绝热跃迁能 $E_{0}$ 和均匀线宽 $\Gamma$。吸收光谱的拟合范围可通过 `%fit` 块中的关键词 `AbsRange` 指定。

    2.  固定 $E_{0}$ 和 $\Gamma$，通过拟合整个光谱范围和 rR 强度优化 $\left\{{ \Delta_{m} } \right\}$。

    3.  解除对 $E_{0}$ 和 $\Gamma$ 的约束，同时重新优化全部参数。
:::

(sec:spectroscopyproperties.asa.fit.singleMode)=
### 示例：并四苯 1-$^1$A$_g$ $\rightarrow$ 1-$^1$B$_{2u}$ 跃迁吸收谱与荧光谱的单模式拟合

本节以一个示例说明联合拟合荧光谱和吸收谱时最重要的几个问题。{numref}`fig:729` 给出了并四苯 1-$^1$A$_g$ $\rightarrow$ 1-$^1$B$_{2u}$ 跃迁的实验发射谱和吸收谱。

(fig:729)=
```{figure} ../../images/729.*

假设只有一个振电子活性模式，对环己烷中并四苯的吸收谱（红）和荧光谱（蓝）进行分峰所得的结果。黑色实线为实验谱。
```

两张谱均呈现出明显的有效振动级进，分别以 3 个和 5 个峰为主。量子化学计算可表明，这一级进实质上涉及多个模式。不过，假设只有一个振电子活性模式也可以很好地拟合实验谱。输入结构如下：

```orca
#
# example009.inp
# 
# Parameters to be varied:
# 1) adiabatic minima transition energy
# 2) homogeneous and inhomogeneous linewidths
# 3) normal mode frequency and corresponding dimensionless displacement of the 
#    excited-state origin 
#

%sim
      Model IMDHO
      EnInput E0 # we assume adiabatic minima separation energies 
end

%fit
    Fit true       # global flag to turn on the fit
    AbsFit true    # flag to include absorption spectrum into the fit
    FlFit true     # flag to include fluorescence spectrum into the fit

    WeightsAdjust true

    AbsRange 19000.0, 28000.0 # spectral range for absorption
                              # which will be included into the fit

    FlRange  17800.0, 22300.0 # spectral range for absorption
                              # which will be considered in the fit

    AbsName "absexp.dat" # name of the file containing experimental
                         # absorption spectrum in a simple two-column 
                         # ASCII format
    FlName  "flexp.dat"  # name of the file with experimental fluorescence spectrum 

    ExpAbsScaleMode Rel  # flags indicating that only relative shapes of the 
    ExpFlScaleMode Rel   # absorption and fluorescence bands will be fitted.
    

    CWAF   1.000 # important parameter to have a balanced relative quality of fit
                 # of fluorescence and absorption

    NMaxFunc 10000  # maximum number of function evaluations in simplex
                    # algorithm 

    MWADRelTol= 0.0001  # Relative Tolerance of the Mean Weighted Absolute 
                        # Difference  (MWAD) function which specifies the        
                        # convergence criterion

    TMStep 0.5       # initial step for the transition dipole moments
                     # in the simplex fitting

    E0SDStep 500.0   # initial step for the inhomogeneous linewidth (Sigma)

    FREQGStep 100.00 # initial step for the vibrational frequencies

    E0Step 1000.0    # initial step for the transition energies

    SSStep 10.0      # initial step for the Stokes shift

    GammaStep 100    # initial step for the homogeneous linewidth

    SDNCStep 0.5    # initial step for the displacement parameter

end

$el_states
2
   1 21100.00    100.00   100.00     1.0000   0.0000   0.0000
   2 24000.00    100.00   1000.00    1.0000   0.0000   0.0000

$el_states_c
2
   1     1         1        1          0        0        0
   2     2         2        2          2        0        0

$abs_bool
2
  1  1
  2  1

$fl_bool
2
  1  1
  2  0

$ss
2
    1      100.000000
    2        0.000000

$ss_c
2
    1            1
    2            0


$vib_freq_gs
1
    1      1500.0


$vib_freq_gs_c
1
    1            1

$sdnc
1 2
                   1          2    
      1       2.0000000   0.000000
 
$sdnc_c
1 2
                   1          2    
      1         1          0
```

`%fit` 块中的参数 `CWAF=1.0` 指定待最小化的差值函数中吸收光谱相对于荧光光谱的权重。若不指定该参数，拟合会偏重实验点较多的光谱。在某些典型情况下，吸收强度的实验测量误差预计小于发射强度的测量误差，此时宜将 `CWAF` 设为大于 1.0 的值。

为描述吸收光谱中 24000 cm$^{-1}$ 以上宽而无明显结构的背景信号，分析中引入了第二个谱带，并用 Voigt 线形近似描述。这也意味着拟合时将 `$vib_freq_gs` 块中相应的频率和 `$sdnc ` 块中相应的位移参数均固定为零。因此，`$el_states ` 块给出了两个态的跃迁能、跃迁电偶极矩和线宽参数的初始估计值：

```orca
$el_states
2
   1 21100.00    100.00   100.00     1.0000   0.0000   0.0000
   2 24000.00    100.00   1000.00    1.0000   0.0000   0.0000
```

第一个态的绝热势能面极小点间能量差的初值，取为吸收谱第一个振电子峰对应的能量（21100 cm$^{-1})$。`$el_states_c` 块指定各跃迁能量与线宽参数独立变化。由于我们只拟合带形，不拟合光谱的整体强度，起作用的只是两条带的跃迁电偶极矩模的相对大小。因此，宜固定第一个态的跃迁矩全部分量，只调整第二个态的 $M_{x}$ 分量：

```orca
$el_states_c
2
   1     1         1        1          0        0        0
   2     2         2        2          2        0        0
```

这里假设两个态都对吸收有贡献，而只有第一个态发射荧光，因此必须加入布尔数组 \$abs_bool 和 \$fl_bool，分别指定计算吸收光谱和荧光光谱时要计入的态：

```orca
$abs_bool
2
  1  1 # 1 indicates that the corresponding state will be included 
  2  1 # in the calculation of absorption
  

$fl_bool
2
  1  1
  2  0 # 0 indicates that the corresponding state will be excluded 
       # from the calculation of emission spectrum
```

决定谱中振动峰间距的模式频率也需要调整，可通过约束块 `$vib_freq_gs_c` 实现：

```orca
$vib_freq_gs_c
1
    1            1
```

第二个态产生吸收光谱的背景信号，但没有相应的发射，因此计入该态的斯托克斯位移没有意义。故将第二个态的 $\lambda$ 固定为零，具体设置见 `$ss ` 块及相应的约束块 `$ss_c`：

```orca
$ss
2
    1    100.000000 # initialization of the Stokes shift for 
    2      0.000000 # the 1st electronic state

$ss_c
2
    1    1 # the Stokes shift for the 1st electronic state will be varied in the fit
    2    0 # the Stokes shift for the 2nd electronic state will be fixed in the fit
```

用 `orca_asa` 对 `example009.inp` 进行拟合，在 `MWADRelTol=1e-4` 下经约 700 次函数求值后收敛。文件 `example009.001.inp` 中给出拟合得到的有效振动频率和无量纲位移：$\omega = 1404 \, \text{cm}^{-1}$、$\Delta = 1.35$。可以看出，吸收谱低能端和荧光谱高能端的拟合较差（{numref}`fig:729`）。这源于此处采用的单模式近似。若假设有多个模式具有非零位移参数，可显著提高拟合质量。此时，可借助量子化学计算为活性模式数目及相应的无量纲位移给出合理初猜。

(sec:spectroscopyproperties.asa.fitvalues)=
## 借助量子化学计算模拟和拟合光学谱带带形与共振拉曼强度

本节将光谱模拟算法与实际量子化学计算相结合，详细说明在 IMDHO 模型下分析吸收谱、荧光谱和共振拉曼谱的步骤。如果能够计算激发态能量对核位移的解析导数，这一流程会非常高效，而且几乎可以自动完成。但解析导数并非必要条件：对于尚未实现解析梯度的高水平电子结构方法，也可以通过简正模式扫描计算预测光谱。

(sec:spectroscopyproperties.asa.fitvalues.raman)=
### 示例：借助量子化学计算分析和拟合*反式*-1,3,5-己三烯 1-$^1$A$_g$ $\rightarrow$ 1-$^1$B$_u$ 跃迁的吸收谱和共振拉曼谱

下面的 ORCA 输入通过在基态平衡几何处计算能量及激发态梯度，求得激发态势能面原点沿所有简正模式的位移。此法适用于 IMDHO 模型，因为在这一模型下，沿给定简正模式的激发态能量梯度与相应的原点位移之间存在简单的关系。

```orca
#
# example010.inp
#
# TDDFT BHLYP Normal Mode Gradient Calculation
#
#   The keyword NMGrad invokes the normal mode gradient calculation
#
! RKS BHandHLYP TightSCF SV(P) NMGrad

%cis    NRoots 1
        triplets false
end

%rr
    # the nuclear Hessian must have been calculated before - for example by a 
    # DFT calculation.
    HessName= "hexatriene.hess"

    states 1    # Perform energy-gradient calculations for the 1st 
                # excited state.
    Tdnc 0.005  # Threshold for dimensionless displacements to be 
                # included in the input file for spectral simulations 
                # generated at the end of the program run.
                # By default Tdnc= 0.005

    ASAInput true # Generate the input file for spectra simulations   
 end    

* xyz   0 1
  C    -0.003374    0.678229   0.00000
  H    -0.969173    1.203538   0.00000
  C     1.190547    1.505313   0.00000
  H     2.151896    0.972469   0.00000
  C     1.189404    2.852603   0.00000
  H     0.251463    3.423183   0.00000
  H     2.122793    3.426578   0.00000
  C     0.003374   -0.678229   0.00000
  H     0.969172   -1.203538   0.00000
  C    -1.190547   -1.505313   0.00000
  H    -2.151897   -0.972469   0.00000
  C    -1.189404   -2.852603   0.00000
  H    -0.251463   -3.423183    0.00000
  H    -2.122793   -3.426578    0.00000
*
```

ORCA 在 TDDFT 计算的基础上计算 TDDFT 激发态梯度。必须在 `%rr` 块的 `States` 关键词后指定要纳入分析并写入光谱模拟输入文件的激发态编号。这些编号应与 `%tddft` 块中要求计算的根数相符。TDDFT 计算得到的第一个根对应于 1-$^{1}$B$_{u}$ 激发态，因此在 `%tddft` 块中设置 `NRoots=1`，在 `%rr` 块中设置 `States=1`。还应通过 `%rr` 块中的 `HessName` 关键词指定含有核坐标 Hessian 矩阵的文件名。这里使用的是在 BHLYP/SV(P) 理论水平下进行频率计算得到的 `.hess` 文件。

ORCA 计算结束后，计算目录中会生成名为 `example010.asa.inp` 的文件，可按前几节所述与 `orca_asa program` 配合使用。

```orca
#
# example010.asa.inp
#
# ASA input
#
%sim
         model IMDHO
         method Heller
         AbsRange     5000.0,  100000.0
         NAbsPoints    0

         FlRange      5000.0,  100000.0
         NFlPoints     0

         RRPRange     5000.0,  100000.0
         NRRPPoints    0

         RRSRange        0.0,    4000.0
         NRRSPoints 4000

         RRS_FWHM 10.0


         AbsScaleMode Ext
         FlScaleMode Rel
         RamanOrder  0

         EnInput E0

         CAR   0.800

end

%fit
         Fit false
         AbsFit false
         FlFit false
         RRPFit fsalse
         RRSFit false
         method Simplex
         WeightsAdjust true

         AbsRange        0.0,  10000000.0
         FlRange         0.0,  10000000.0
         RRPRange        0.0,  10000000.0
         RRSRange        0.0,  10000000.0
         AbsName ""
         FlName  ""

         ExpFlScaleMode  Rel
         ExpAbsScaleMode Rel

         CWAR  -1.000
         CWAF  -1.000

         NMaxFunc 100
         MWADRelTol= 1.000000e-004

         SFRRPSimStep= 1.000000e+002
         SFRRSSimStep 1.000000e+002
         FREQGStep 1.000000e+001
         FREQEStep 1.000000e+001
         E0Step 3.000000e+002
         SSStep 2.000000e+001
         TMStep 5.000000e-001
         GammaStep 5.000000e+001
         E0SDStep 5.000000e+001
         SDNCStep 4.000000e-001
end

$el_states
1
   1 42671.71   100.00    0.00     1.0725   3.3770  -0.0000

$vib_freq_gs
12
    1      359.709864
    2      456.925612
    3      974.521651
    4     1259.779018
    5     1356.134238
    6     1370.721341
    7     1476.878592
    8     1724.259894
    9     1804.572974
   10     3236.588264
   11     3244.034359
   12     3323.831066


$sdnc
12 1
                   1    
      1      -0.594359
      2       0.369227
      3      -0.132430
      4      -0.727616
      5       0.406841
      6      -0.105324
      7       0.177617
      8      -0.090105
      9      -1.412258
     10       0.048788
     11       0.021438
     12       0.008887
```

该输入文件可用于生成理论吸收光谱和共振拉曼（rR）光谱。**为了比较实验与理论 rR 光谱，两者所用的激发能都必须与吸收光谱中的同一振动跃迁近似共振。因此，如果吸收光谱的振动结构已分辨或部分分辨，就必须调整 `%el_states ` 中的跃迁能，使其与实验观测到的 0-0 振动峰重合。**此外，宜对均匀线宽参数作粗略调整，必要时也调整非均匀线宽参数，使实验与计算吸收光谱在预共振区（低于 0-0 跃迁能）的斜率相近。随后即可按相应的实验激发能计算理论 rR 光谱，通过比较对实验 rR 光谱进行归属。为保持一致并简化处理，最好选用位于预共振区和/或与 0-0 跃迁共振的激发能。**对于弥散吸收光谱（即未呈现可分辨振动结构的光谱），也必须调整理论跃迁能和线宽参数，使实验与计算的吸收峰位置大致重合，且峰值低能侧相应的斜率变化相近。**据此，需修改文件 `example010.asa.inp` 中的 `%el_states` 块：

```orca
$el_states
1
   1 39808.0   150.00    0.00  1.0725   3.3770  -0.0000
```

设置 `AbsScaleMode= Rel`、`AbsRange= 39000`、`49000` 和 `NAbsPoints= 2000` 得到的吸收谱见 {numref}`fig:730`。与实验相比，BHLYP 泛函给出的偏差较小：低频端的强度略低，而高能侧略高。各振电子峰之间的间距也有明显偏差，这是因为 BHLYP 泛函高估了振动频率（通常高估 $\approx$ 10%）。

可在 `%sdnc` 块中任选简正坐标位移，将其调整原值的 10%–30%，观察计算谱如何变化。这样可以了解各参数对光谱的影响，也可能得到更好的拟合初猜。在本例中，将第九个模式位移参数的绝对值减小 $\approx$ 10%，同时将振动频率降低 $\approx$ 10%，即可明显改善谱带包络。这样的快速分析表明，实验吸收峰很可能来自同一电子激发态的不同振动跃迁，而非多个不同的电子激发。若只假设一个电子跃迁就能成功拟合吸收谱和 rR 谱，这一结论便得到验证。

(fig:730)=
```{figure} ../../images/730.*

*反式*-1,3,5-己三烯 1-$^1$A$_g$ $\rightarrow$ 1-$^1$B$_u$ 跃迁的吸收谱（左）和 rR 谱（右）：实验结果与 BHLYP/SV(P)、B3LYP/SV(P) 水平的计算结果。
```

要按实验激发能计算 rR 光谱，需在 `%sim` 块中用 `RRSE` 关键词指定该能量。为便于与实验 rR 光谱比较，可能还需调整光谱范围和 rR 谱带线宽的相关参数：

```orca
# excitation energies (cm**-1) for which rR spectra will be calculated:
   RRSE 39808

   # full width half maximum of Raman bands in rR spectra (cm**-1):
   RRS_FWHM  20  

   RSRange   0, 4000  # spectral range for simulation of rR spectra (cm**-1)
   NRRSPoints  4000   # number of points to simulate rR spectra (cm**-1)

   # resonance Raman intensities will be calculated
   # for all vibrational states with excitation number
   # up to RamanOrder:
   RamanOrder 3
```

计算所得 rR 谱见 {numref}`fig:730`。输入中指定计算振动终态最多含 3 个振动量子的跃迁强度（`RamanOrder = 3`）。应确认继续增大该参数时，所考察谱区内的 rR 强度分布不再发生明显变化。通常简正坐标位移越大，计算中需要考虑的拉曼散射阶数越高，才能涵盖 rR 谱中所有强度最大的跃迁。能够纳入基频以外的振动跃迁是 `orca_asa` 的一项特色。

比较计算与实验 rR 谱（{numref}`fig:730`），主要差异在于拉曼位移，这主要源于 BHLYP 水平的振动频率精度不足（通常高估 $\approx$ 10%）。不过，计算与实验的 rR 强度分布十分吻合，已足以将实验峰归属到各个振动跃迁。为此可查阅 `example010.asa.o3.rrs.39808.stk`，其中列出了每个跃迁的强度、拉曼位移及跃迁标记。这是系统辨认实验 rR 谱中基频带、泛频带与组合频带的可靠方法之一，也是开展拟合的必要前提。本例相对简单，因为 1–1700 cm$^{-1}$ 谱区以基频带为主，最强的泛频与组合跃迁出现在更高频率处。但在许多体系中，即使是低频区，泛频带和组合频带也有显著贡献，有时甚至强于基频跃迁！因此，量子化学计算可显著简化实验 rR 谱带的归属。

完成归属后，若某个模式不参与实验中任何具有明显强度的基频、泛频或组合 rR 带，宜将其从分析中剔除。在本例的上述输入中，这些模式为 6、8、10–12。剔除它们相当于将相应拟合位移参数设为零；其计算位移值确实很小。此外，宜将 `$vib_freq_gs` 中的基态振动频率改为实验值。

修改后的拟合输入文件如下：

```orca
#
# example010-01.asa.inp
#
# ASA input
#
%sim
         model IMDHO
         method Heller
end


%fit 
    
    Fit true  
    AbsFit true  
    RRSFit true
    AbsExpName "hex-abs.dat"  
    ExpAbsScaleMode Rel
    CWAR  5.0

    NMaxFunc  1000 

    SDNCStep  0.5
                    
end  

$el_states
1
   1 39808.0   150.00    0.00    -0.8533  -3.3690  -0.0000

$el_states_c
1
   1     1        1       0           0        0       0 


$vib_freq_gs
7
    1      354.0
    2      444.0 
    3      934.0
    4     1192.0
    5     1290.0
    6     1403.0
    7     1635.0



$sdnc
7 1
                   1    
      1      -0.594359
      2       0.369227
      3      -0.132430
      4      -0.727616
      5       0.406841
      6       0.177617
      7      -1.412258

$sdnc_c
7 1
             1
      1        1
      2        2
      3        3
      4        4
      5        5
      6        6
      7        7

$rrs_exp 
1         
1 1 
    Ex 39809.0 
    NTr  11
    1     
       int   10.0  1.0
       modes  1
       quanta 1;
    2     
       int   5.0  1.0
       modes  2
       quanta 1;
    3     
       int   1.5  1.0
       modes  3
       quanta 1;
    4     
       int   21.0  1.0
       modes  4
       quanta 1;
    5     
       int   7.5  1.0
       modes  5
       quanta 1;
    6     
       int   2.0  1.0
       modes  6
       quanta 1;
    7     
       int   46.0  1.0
       modes  7
       quanta 1;

    8  
       int  6.8 1.0
       modes  1, 7
       quanta 1, 1;

    9  
       int  4.0 1.0
       modes  2, 7
       quanta 1, 1;

   10  
       int  2.0 1.0
       modes  3, 7
       quanta 1, 1;
   
   11  
       int 17.0 1.0
       modes  7   
       quanta 2;
```

除基频带的实验强度外，输入文件中还列出了一些泛频和组合跃迁的信息。拟合时不一定要将它们全部纳入，尤其是某些 rR 带彼此严重重叠时。

拟合所得的激发态原点沿简正坐标的位移与文献值吻合良好：

```orca
$sdnc
7 1
                   1    
      1      -0.638244
      2       0.455355
      3      -0.229126
      4      -0.854357
      5       0.501219
      6       0.197679
      7      -1.292997
```

:::{note}

-   为获得 `.hess` 文件，频率计算不一定要使用 BHLYP/SV(P) 方法。本例选用它只是为了与计算激发态模型参数所用的 TDDFT/BHLYP/SV(P) 水平一致。频率计算也可在 BP86/TZVP 或 RI-SCS-MP2/TZVP 水平进行。这样得到的位移分布与 BHLYP/SV(P) 的结果非常相似，而振动频率要准确得多，可进一步简化 rR 谱的归属（{numref}`fig:730`）。不过，若两种方法给出的简正模式组成或振动频率差异明显，这种组合就可能不一致。根据我们的经验，它可能导致某些低频模式的激发态位移被显著高估。

-   已知预测的无量纲简正坐标位移对杂化泛函中“精确”Hartree-Fock 交换（EEX）所占比例非常敏感。一般不存在对所有体系和电子态都能给出同样良好描述的通用 EEX 比例。通常，对于给定分子，只要适当缩放振动频率，BHLYP/TZVP（50% EEX）或 B3LYP/TZVP（20% EEX）二者之一就能给出与实验十分吻合的模拟光谱。
:::

(sec:spectroscopyproperties.asa.notes)=
### 比较实验与量子化学计算共振拉曼谱时的注意事项

比较实验与理论 rR 谱时，**二者所用的激发能量必须与吸收谱中同一振动跃迁近似共振**。对于弥散吸收谱（即未显示可分辨振动结构的光谱），须调整 `%el_states` 块中的跃迁能量和线宽参数，使实验与理论谱的包络大致重合，然后采用实验激发能量构造理论 rR 谱。对于弥散吸收谱，rR 激发轮廓通常相当平滑。因此，即使激发能量未能与吸收谱中完全相同的振动跃迁共振，预计这种失配也不会使 rR 谱发生显著变化。

对于振动结构可分辨或部分可分辨的吸收谱，须修改 `%el_states` 中的跃迁能量，使计算和实验的 0–0 振动峰重合，并调整线宽参数，使计算谱与实验谱在低能侧的斜率变化相近。

以单模式模型体系为例，其“实验”吸收谱与计算吸收谱见 {numref}`fig:731`。

(fig:731)=
```{figure} ../../images/731.*

单模式模型体系的实验与理论吸收谱。计算谱已经调整，使 0–0 峰的位置与实验一致。
```

对比计算谱与实验谱可见，构造理论 rR 谱前还需适当调整线宽参数。在 16200 cm$^{-1}$ 激发时，入射光与 0–0 振电子带共振，可直接比较计算与实验 rR 谱。但若实验激发能量与其他某条振电子带共振，直接用该能量计算 rR 谱就不一致了：实验与计算吸收谱的振动峰间距不同，相应峰位并不重合。此时，**应在计算吸收谱中找到与实验对应的同一个振电子峰，采用该峰对应的激发能量**。另一种做法是先调整理论振动频率，使两张谱中对应的振电子峰位置重合，再用实验激发能量计算 rR 谱。

(sec:spectroscopyproperties.asa.fitvalues.scan)=
### 示例：通过简正模式扫描计算*反式*-1,3,5-己三烯 1-$^1$A$_g$ $\rightarrow$ 1-$^1$B$_u$ 跃迁的模型参数

若不能计算激发态梯度（ORCA 支持的许多电子结构方法均属此类），就必须采用较费时的办法：沿体系的各个简正模式对几何结构施加位移，再对所得构型逐一计算单点能。这大致相当于求数值导数。不过，付出额外计算成本后，还能获得仅计算解析导数无法提供的信息。

本例说明如何通过简正模式扫描估算激发态谐振参数，这些参数是用 IMDHO 模型模拟光谱所必需的。该流程可与 CIS、CASSCF、MRCI 或 TD-DFT 等方法配合使用。

下述多参考计算使用态平均 CASSCF（SA-CASSCF）参考波函数。完全活性空间 CAS(6,6) 包含全部 6 个价层 $\pi$ 轨道。为同时纳入基态和强允许的 1-$^{1}$B$_{u}$ 态，有必要对最低四个态取平均。

```orca
#
# example011.inp
#
# CASSCF normal mode scan calculations
#

# first do single point RHF calculation
! RHF TZVP TightSCF  

* xyz 0 1
 C       -0.002759    0.680006    0.000000
 H       -0.966741    1.204366    0.000000
 C        1.187413    1.500920    0.000000
 H        2.146702    0.969304    0.000000
 C        1.187413    2.850514    0.000000
 H        0.254386    3.420500    0.000000
 H        2.116263    3.422544    0.000000
 C        0.002759   -0.680006    0.000000
 H        0.966741   -1.204366    0.000000
 C       -1.187413   -1.500920    0.000000
 H       -2.146702   -0.969304    0.000000
 C       -1.187413   -2.850514    0.000000
 H       -0.254386   -3.420500    0.000000
 H       -2.116263   -3.422544    0.000000
*


# perform SA-CASSCF calculation upon appropriate rotation of MOs
$new_job
! TZVP TightSCF  

%scf
    rotate {23,27} end
end 

%casscf
        nel 6
        norb  6
        mult  1
        nroots  4
end

* xyz 0 1
 C       -0.002759    0.680006    0.000000
 H       -0.966741    1.204366    0.000000
 C        1.187413    1.500920    0.000000
 H        2.146702    0.969304    0.000000
 C        1.187413    2.850514    0.000000
 H        0.254386    3.420500    0.000000
 H        2.116263    3.422544    0.000000
 C        0.002759   -0.680006    0.000000
 H        0.966741   -1.204366    0.000000
 C       -1.187413   -1.500920    0.000000
 H       -2.146702   -0.969304    0.000000
 C       -1.187413   -2.850514    0.000000
 H       -0.254386   -3.420500    0.000000
 H       -2.116263   -3.422544    0.000000
*


# do normal mode scan calculations
# to map CASSCF ground and excited-state PESs
$new_job
! TZVP TightSCF  NMScan 

%casscf
        nel 6
        norb  6
        mult  1
        nroots  4
end

%rr
    HessName "hexatriene_bp86.hess"
    NMList 10,11,18,24,26,28,29,31,32
    NSteps 6
    FreqAlter true
    EnStep 0.0001
    State 3
end

* xyz 0 1
 C       -0.002759    0.680006    0.000000
 H       -0.966741    1.204366    0.000000
 C        1.187413    1.500920    0.000000
 H        2.146702    0.969304    0.000000
 C        1.187413    2.850514    0.000000
 H        0.254386    3.420500    0.000000
 H        2.116263    3.422544    0.000000
 C        0.002759   -0.680006    0.000000
 H        0.966741   -1.204366    0.000000
 C       -1.187413   -1.500920    0.000000
 H       -2.146702   -0.969304    0.000000
 C       -1.187413   -2.850514    0.000000
 H       -0.254386   -3.420500    0.000000
 H       -2.116263   -3.422544    0.000000
*
```

含 Hessian 矩阵的文件（`"hexatriene_bp86.hess"`）来自 BP86/TZVP 频率计算。关键词 `NMList` 列出待扫描的简正模式。此处应仅选全对称振动，因为在 IMDHO 模型的假设下，只有这些振动可能对吸收谱和共振拉曼谱有显著贡献。`FreqAlter` 标志指定在扫描后的势能面拟合中是否允许频率变化。`EnStep` 用于在扫描计算中选择合适的步长，使正、负两个方向上的平均能量变化（单位 Eh）不小于该参数值。
