(sec:spectroscopyproperties.vib)=
# 振动光谱

ORCA 计算振动频率的基本用法和算例见 {ref}`sec:structurereactivity.frequencies`。本节着重介绍光谱的计算与解释。


```{index} IR, 振动光谱, 红外光谱
```

(sec:spectroscopyproperties.vib.ir)=
## 红外光谱

**ORCA 4.2.1 之后的版本对红外光谱的输出作了重大更改！**

频率计算会自动计算红外光谱强度，无需用户另作设置。以下列作业为例：

```orcainput
! OPT FREQ BP86 def2-SVP

*xyz 0 1
 O    0.000000    0.000000    0.611880
 C    0.000000    0.000000   -0.596849
 H    0.952616    0.000000   -1.209311
 H   -0.952616    0.000000   -1.209311
*
```

得到如下输出：

```orca
-----------
IR SPECTRUM
-----------

 Mode   freq       eps      Int      T**2         TX        TY        TZ
       cm**-1   L/(mol*cm) km/mol    a.u.
----------------------------------------------------------------------------
  6:   1146.68   0.000341    1.73  0.000093  (-0.000000 -0.009640  0.000000)
  7:   1224.67   0.002004   10.13  0.000511  ( 0.022596  0.000000  0.000000)
  8:   1485.77   0.001002    5.07  0.000211  ( 0.000000 -0.000000  0.014510)
  9:   1806.49   0.020286  102.51  0.003504  ( 0.000000 -0.000000  0.059197)
 10:   2769.13   0.014010   70.80  0.001579  ( 0.000000  0.000000  0.039734)
 11:   2812.52   0.039321  198.71  0.004363  ( 0.066052 -0.000000 -0.000000)
```

第一列（'Mode'）给出振动模式编号，频率自上而下递增。下一列列出振动频率。"eps" 列给出各模式的摩尔吸收系数 $\varepsilon$，该量与相应基频带的红外强度成正比，因此 `orca_mapspc` 工具将其用作红外强度。

"Int" 列给出积分吸收系数[^1]，"T\*\*2" 列给出跃迁偶极矩导数的范数，其中已包含振动部分。

要绘制光谱，可用 `orca_mapspc` 读取输出文件：

```orca
orca_mapspc Test-Freq-H2CO.out ir -w25
```

也可以读取 Hessian 文件：

```orca
orca_mapspc Test-Freq-H2CO.hess ir -w25
```

`orca_mapspc` 的基本选项如下：

```orca
-w  : a value for the linewidth (gaussian shape, fwhm)
-x0 : start value of the spectrum in cm**-1
-x1 : end value of the spectrum in cm**-1
-n  : number of points to use
```

不带任何输入调用 `orca_mapspc` 即可查看各选项的详细说明。上述针对 H$_2$CO 分子的 `orca_mapspc` 计算生成 `Test-NumFreq-H2CO.out.ir.dat` 文件，其中包含强度和波数两列数据，可供任意绘图程序读取。上述 ORCA 计算得到的 H$_2$CO 分子红外光谱如图 {numref}`fig:637` 所示。

(fig:637)=
:::{figure} ../../images/637.*

利用 `orca_mapspc` 工具生成的文件绘制的 H$_2$CO 分子预测红外光谱。
:::

(sec:spectroscopyproperties.vib.nearir)=
## 使用 NEARIR 计算泛频、组合频带和近红外光谱
```{index} 泛频, 组合频带, NEARIR
```

为使计算的红外或近红外光谱更完整，还可计入泛频和组合频带。这些谱带的强度对非谐效应高度敏感。ORCA 可通过 VPT2 方法计入这些效应 {cite}`Bloino2014`。`orca_vpt2` 模块支持完整的三次力场、泛频和组合频带的非谐校正，以及多种计算方法（见 {ref}`sec:spectroscopyproperties.vpt2`）。 

具体而言，`NEARIR` 关键词调用一种较简单的半对角方法，仅涉及两个模式（$i$ 和 $j$，文献 {cite}`yagi_ab_2004,barnes_fast_2016` 中也称为 2MR-QFF），力常数最高取至三次项（$k_{iij}$、$k_{iji}$ 和 $k_{iii}$）。目前仅对强度进行非谐校正，**不校正频率**。 

### 泛频和组合频带

这些项的计算量随 $N_{modes}^2$ 增长，成本很容易变得过高，因此默认采用半经验 GFN2-xTB 方法 {cite}`grimme2017xtb` 计算高阶导数所需的能量和偶极矩（也可更换方法）。只需在主输入中添加 `!NEARIR` 即可启用。下例用 B2PLYP 双杂化泛函计算甲苯的基频，用 XTB 计算非谐项：

```orcainput
! TightOPT NumFREQ RI-B2PLYP def2-TZVP def2-TZVP/C RIJCOSX NEARIR
 
*xyzfile 0 1 toluene.xyz
```

:::{Note}

这些非谐校正对几何结构非常敏感。因此，条件允许时应采用严格的几何优化设置（至少使用 `TightOPT`）。

:::

输出中先列出常规红外光谱的各项数据，然后以与基频类似的格式给出泛频和组合频带的数据：

```orca
-------------------------------
OVERTONES AND COMBINATION BANDS
-------------------------------

Mode      freq       eps       Int      T**2        TX        TY        TZ
         cm**-1   L/(mol*cm)  km/mol    a.u.
------------------------------------------------------------------------------
6+6:      64.71    0.000994    5.02   0.004792  (-0.009428 -0.066232  0.017796)
6+7:      241.83   0.000022    0.11   0.000028  (-0.005268  0.000255  0.000638)
6+8:      375.36   0.000048    0.24   0.000040  (-0.000740  0.001917  0.006007)
6+9:      442.49   0.000000    0.00   0.000000  ( 0.000010  0.000001  0.000001)
6+10:     506.37   0.000003    0.01   0.000002  ( 0.001078 -0.000061  0.000799)
(...)
```

"Mode" 列中，6+6 等表示泛频，6+7 和 6+8 等表示组合频带。按如下方式用 `orca_mapspc` 读取输出文件时，程序会自动识别这些新增谱带并将其计入红外光谱：

```orca
orca_mapspc toluene-nearir.out ir -w25
```

使用 `orca_mapspc` 生成的文件即可绘制红外光谱，见 {numref}`fig:nearir_toluene`。

(fig:nearir_toluene)=
:::{figure} ../../images/nearir_toluene.*

甲苯的气相红外计算谱与实验谱。红线只包含基频，蓝线还包含泛频和组合频带。灰色虚线为取自 NIST 数据库的气相实验谱。理论频率按文献值进行了缩放 {cite}`keshfreq2015`。 
:::

计算谱中再现了“苯指纹峰群”（benzene fingers），即苯环的泛频和组合频带。注意，频率采用文献值缩放 {cite}`keshfreq2015`，尚未用 VPT2 校正。

```{index} 近红外（NIR）
```

### 近红外光谱

下面模拟 Bec 和 Huck 报道的甲醇在 CCl$_4$ 中的近红外光谱 {cite}`bec_breakthrough_2019`，采用 B3LYP 计算基频、XTB 计算泛频，以 CPCM 描述溶剂化。输入如下：

```orcainput
! TightOPT FREQ B3LYP def2-TZVP RIJCOSX NEARIR CPCM(CCl4)

*xyz 0 1
 O      0.39517      4.38840     -0.00683
 C     -0.50818      3.29837      0.00221
 H     -0.11943      5.18771      0.19752
 H      0.03977      2.38083     -0.22470
 H     -1.27919      3.45664     -0.75583
 H     -0.96616      3.21170      0.99058
*
```

用 `orca_mapspc` 读取输出，并将终点设为约 8000 cm$^{-1}$，以使光谱延伸至近红外区：

```orca
orca_mapspc toluene-nearir.out ir -w25 -x18000
```

即可用生成的 "toluene-nearir.dat" 文件模拟光谱。如 {numref}`fig:nearir_methanol` 所示，按文献 {cite}`keshfreq2015` 缩放计算频率后（尚未进行 VPT2 校正），所得光谱与实验谱相当吻合。


(fig:nearir_methanol)=
```{figure} ../../images/nearir_methanol.*

甲醇在 CCl$_4$ 中的近红外计算谱与实验谱。蓝线为泛频，红线为组合频带，灰色虚线为实验谱。理论频率按文献值进行了缩放 {cite}`keshfreq2015`。
```

### 使用其他方法进行 VPT2 校正

要用计算基频时所选的方法计算泛频，只需将 `%freq` 块中的 `XTBVPT2` 选项设为 false，即 

```orca
%freq XTBVPT2 False end
```

若要采用不同于基频计算的方法计算泛频和组合频带，应先进行频率计算，然后在 `%geom` 块中读取所得 Hessian 文件，并启用 `PRINTTHERMOCHEM` 标志（详见 {ref}`sec:structurereactivity.thermochemistry`），即：

```orca
! BP86 def2-TZVP NEARIR CPCM(CCl4) PRINTTHERMOCHEM

%geom INHESSNAME "methanol.hess" end
%freq XTBVPT2 False end

*xyzfile 0 1 methanol_opt.xyz
```

本例从 "methanol.hess" 文件读取基频模式，但采用 BP86 计算非谐项及泛频和组合频带的强度。可以任意组合方法，例如 B3LYP/BP86 或 B2PLYP/AM1。注意，这种处理是对完整 VPT2 或 GVPT2 的近似。更完整的处理见 {ref}`sec:spectroscopyproperties.vpt2` 中介绍的 VPT2 模块。 

数值计算默认以无量纲简正坐标为单位，步长为 0.5。可在 `%freq` 块中设置 `DELQ` 来更改步长：

```orca
%freq
    XTBVPT2 False
    DELQ    0.1
end
```

VPT2 及一般频率计算的完整选项列表见 {ref}`sec:structurereactivity.frequencies`。

(sec:spectroscopyproperties.vcd.typical)=
## 振动圆二色谱（VCD）
```{index} 振动圆二色性
```

按照 Weigend 及其合作者的推导 {cite}`Reiter2017`，ORCA 已在 SCF（HF 或 DFT）水平实现振动圆二色谱的解析计算。基本用法见下例：

```{literalinclude} ../../orca_working_input/VCD.inp
:language: orca
```

除 Hessian 外，VCD 计算还需要采用 GIAO 求取磁场响应，并将电场原点置于 (0,0,0) 求取电场响应。该原点与 GIAO 计算中程序固定的磁场规范原点一致，是保证结果规范不变性所必需的。ORCA 会自动完成这些设置。因此，如果同一作业同时请求 VCD 及电学或磁学性质，则不能更改场原点。

影响 VCD 计算的其他关键词包括 `%eprnmr` 块中的 `GIAO_1el` 和 `GIAO_2el`，以及 `%freq` 块中的 `CutOffFreq`。另请注意，使用 `NumFreq` 时无法计算 VCD。

(sec:spectroscopyproperties.vib.raman)=
## 拉曼光谱
```{index} 拉曼光谱
```

从 ORCA 6.1 起，可利用极化率张量对几何坐标的解析导数计算拉曼强度，并可与 SCF 方法（HF、DFT）的解析频率计算结合使用。同时进行频率计算（`!Freq`）和极化率计算时，程序会自动计算拉曼光谱。

以下例子说明其用法：

```orcainput
! OPT RHF STO-3G TightSCF SmallPrint Freq

%elprop Polar 1 end

*xyz 0 1
 C    0.000000    0.000000   -0.533905
 O    0.000000    0.000000    0.682807
 H    0.000000    0.926563   -1.129511
 H    0.000000   -0.926563   -1.129511
*
```

输出给出各振动模式的拉曼散射活性（单位为 ${\text{Å}}^4$/AMU）{cite}`Neugebauer2002` 和拉曼退偏比：

```orca
--------------
RAMAN SPECTRUM
--------------

 Mode    freq (cm**-1)   Activity   Depolarization
-------------------------------------------------------------------
   6:      1278.43      0.007371      0.750000
   7:      1397.30      3.043852      0.750000
   8:      1767.07     16.391442      0.707250
   9:      2099.28      6.704492      0.075590
  10:      3498.60     38.681286      0.186510
  11:      3645.53     24.527417      0.750000
```

ORCA 还会生成一个 `.hess` 文件，其中包含极化率导数和拉曼活性。利用 `.hess` 文件可计算同位素取代对拉曼活性的影响。 

与红外光谱类似，`orca_mapspc` 可生成 `.dat` 文件，用于绘制计算得到的拉曼光谱：

```orca
orca_mapspc Test-NumFreq-H2CO.out raman -w50
```
利用相应的 `.dat` 文件绘制的 H$_2$CO 拉曼光谱如图 {numref}`fig:638` 所示。
 
(fig:638)=
:::{figure} ../../images/638.*

STO-3G 水平计算的 H$_2$CO 拉曼光谱。绘图使用的 `.dat` 文件由 `orca_mapspc` 工具根据数值频率和拉曼活性生成。
:::

各振动模式 $i$ 的拉曼散射活性 $S_i$ 与该模式的拉曼强度 $I_i$ 有关，但两者并不相等。拉曼强度取决于测量所用激光的激发线 $\nu_0$（对于 Nd:YAG 激光，$\nu_0$ = 1064 nm = 9398.5 cm$^{-1}$）。要使模拟拉曼光谱与实验光谱更好地吻合，需要用下式计算各模式的 $I_i$：

$$
I_i = \frac{f(\nu_0 - \nu_i)^4 S_i}{\nu_i [1 - \exp(-h c \nu_i / k T)]}
$$

其中，$f$ 为各模式共用的归一化常数，$h$、$c$、$k$ 和 $T$ 分别为普朗克常数、光速、玻尔兹曼常数和温度。

:::{Note}

-   同时指定 `!NumFreq` 和 `%elprop polar 1 end` 时，仍可对解析极化率求数值导数来计算拉曼强度。这是目前计算动态极化率导数的唯一方式。对于静态极化率，这种方式的效率明显低于解析求导，且需要更严格的精度设置。

-   隐式溶剂化模型也支持拉曼强度的解析计算，例如可在简单输入行中使用 `!CPCM(solvent)` 指定模型。

-   若 SCF 计算使用 RI-J 和/或 COSX 近似，解析拉曼强度计算也会采用相应近似。我们发现，使用含弥散函数的基组（如 `def2-SVPD`）时，若采用默认辅助基组，RI-J 近似的误差可能增大。
:::

(sec:spectroscopyproperties.vib.resonanceraman)=
## 共振拉曼光谱
```{index} 共振拉曼光谱	
```

可按 {ref}`sec:spectroscopyproperties.asa` 所述流程预测或拟合共振拉曼光谱（原文记为 NRVS）及激发轮廓。生成所需 orca_asa 输入的示例见 {ref}`sec:spectroscopyproperties.asa.bandshapes`。

(sec:spectroscopyproperties.vib.nrvs)=
## 核共振振动谱（NRVS）
```{index} NRVS 光谱	
```

NRVS 光谱的理论和实现细节见文献 {cite}`petrenko2007hyperfine,debeer2007vibrational`。用 `orca_vib` 工具读取先前频率计算生成的 `.hess` 文件，即可计算*含铁分子*的 NRVS 光谱。再用 `orca_mapspc` 工具读取其输出文件，即可生成用于绘制光谱的 `.dat` 文件：

```orca
orca_vib MyJob.hess > MyJob.vib.out
orca_mapspc MyJob.vib.out NRVS
```

三价铁–叠氮配合物 {cite}`petrenko2007hyperfine` 的计算与实验 NRVS 光谱见 {numref}`fig:639`。

(fig:639)=
:::{figure} ../../images/639.*

Fe(III)–叠氮配合物的实验 NRVS 谱（a，黑线）、拟合谱（a，红线）以及在 BP86/TZVP 水平获得的模拟谱（b）（T $=$ 20 K）。棒图表示各振动跃迁的相应强度。蓝线为扣除背景后的拟合谱。
:::

与 {ref}`sec:spectroscopyproperties.asa` 所述的共振拉曼光谱计算类似，DFT 估算结果通常是最小二乘精修的良好起点。 

下面以 ${\text{Fe(SH)}}_{4}^{1-}$ 配合物为例，说明用 BP86 泛函计算 NRVS 光谱的流程。该泛函通常能给出良好的 NRVS 光谱。首先优化配合物的几何结构，再计算其振动结构：

```orcainput
! OPT FREQ BP86 def2-TZVP TightSCF SmallPrint
 
*xyz -1 6
 Fe     -0.115452      0.019090     -0.059506
 S      -0.115452      1.781846      1.465006
 S      -0.115452     -1.743665      1.462801
 S      -1.908178     -0.072782     -1.518702
 S       1.560523      0.154286     -1.656664
 H       0.410700      2.760449      0.687716
 H      -0.674147     -2.708278      0.690223
 H      -2.905212      0.345589     -0.699907
 H       2.647892     -0.211681     -0.932926
*
```

接下来，用 `orca_vib` 工具读取该作业生成的 `.hess` 文件，得到可供 `orca_mapspc` 工具使用的输出文件：

```orca
orca_vib Test-FeIIISH4-NumFreq.hess > Test-FeIIISH4-NumFreq.out
orca_mapspc Test-FeIIISH4-NumFreq.out NRVS
```

此次 `orca_mapspc` 运行将生成 xy 格式的 `Test-FeIIISH4-NumFreq.nrvs.dat` 文件，其中包含声子能量（$x$，单位 cm$^{-1}$）和 NRVS 强度（$y$，原子单位），可直接用于光谱可视化。 

{numref}`fig:639_1` 给出了相应的 NRVS 光谱以及在同一频率标尺下绘制的计算红外光谱。NRVS 反映穆斯堡尔信号因声子（振动）的共振散射而产生的多普勒展宽，这些振动主要由 Fe 核运动主导。对于红外强度很低的振动模式，NRVS 可提供有价值的补充信息。

(fig:639_1)=
:::{figure} ../../images/639_1.*
(a) ${\text{Fe(SH)}}_{4}^{1-}$ 的理论红外光谱，以及峰值附近强度最高的模式的位移箭头图。(b) 相应的 NRVS 散射谱。
:::

(sec:spectroscopyproperties.vib.animation)=
## 振动模式的动画显示

下面对 H$_2$CO 进行频率计算，以说明如何制作振动模式动画及位移箭头图：

```{literalinclude} ../../orca_working_input/C05S13_213.inp
:language: orca
```

作业输出给出以下振动数据：

```orca
Mode      freq       eps       Int    T**2         TX        TY        TZ
         cm**-1   L/(mol*cm) km/mol    a.u.
----------------------------------------------------------------------------
6:       1278.37   0.001222    6.18  0.000298  (-0.017272  0.000000  0.000000)
7:       1397.26   0.005844   29.53  0.001305  ( 0.000000  0.036128  0.000000)
8:       1767.02   0.000828    4.18  0.000146  (-0.000000  0.000000 -0.012089)
9:       2099.24   0.001668    8.43  0.000248  ( 0.000000 -0.000000  0.015749)
10:      3498.54   0.000356    1.80  0.000032  ( 0.000000 -0.000000 -0.005636)
11:      3645.47   0.003922   19.82  0.000336  (-0.000000  0.018322  0.000000)
```

可直接用 `ChemCraft` 打开此输出，查看 H$_2$CO 的简正模式，并导出表示原子核运动方向的箭头图，见 {numref}`fig:VibModes`。例如，从图中可判断 1397 cm$^{-1}$ 的模式为面内摇摆振动。

(fig:VibModes)=
:::{figure} ../../images/VibModes.*

H$_2$CO 的简正模式及相应的振动频率（单位为 cm$^{-1}$），由 `ChemCraft` 读取 `ORCA` 输出文件得到。箭头表示原子核位移的大小和方向。
:::

若要使用 `gOpenMol` 等免费程序制作振动模式动画和箭头图，可借助小工具 `orca_pltvib`。它读取 ORCA 频率计算的输出文件，生成一系列可在分子可视化程序中打开的文件。`orca_pltvib` 的用法如下：

```orca
orca_pltvib Test-FREQ-H2CO.out [list of vibrations or all]
```

例如，以下命令为编号 7 的 1397 cm$^{-1}$ 模式生成动画：

```orca
orca_pltvib Test-FREQ-H2CO.out 7
```

此命令将生成 `Test-FREQ-H2CO.out.v007.xyz` 文件。打开 `gOpenMol`，通过 `Import->coords` 以 `Xmol` 格式读取该文件。然后进入 `Trajectory->Main` 菜单，以 `Xmol` 格式再次导入该文件，即可播放该模式的振动动画。要生成可打印的图像，按 `Dismiss`，然后在 gOpenMol 命令行窗口中输入 `lulVectorDemo {4 0.1 black}`。生成的图像（见图 {numref}`fig:640`）表明，该模式对应于面内摇摆振动。

(fig:640)=
:::{figure} ../../images/640.*

H$_2$CO 分子的 1397 cm$^{-1}$ 振动模式。利用 `ORCA` 与 `gOpenMol` 的接口显示该模式，动画文件由 `orca_pltvib` 工具生成。
:::

也可按 `gOpenMol` 在线教程所述方法修改箭头外观。

(sec:spectroscopyproperties.vib.isotopeshifts)=
## 同位素位移
```{index} 振动光谱中的同位素位移 
```

计算同位素位移有助于归属振动模式、解释实验结果，并评估所算简正模式的可靠性。研究同位素位移时不宜重新计算 Hessian：这项计算通常很昂贵，而 Hessian 本身与质量无关。下面说明如何在不重算 Hessian 的情况下求取同位素效应。

假设已经按上例计算了 Hessian，现在要预测 $^{18}$O 取代的影响。这时可使用 `orca_vib` 小工具。首先手动修改 `.hess` 文件中的质量。上例的 `.hess` 文件如下：

```orca
$orca_hessian_file
......................
$hessian
12
... the cartesian Hessian in Eh/bohr**"

$vibrational_frequencies
12

...the vibrational frequencies (in cm-1) as in the output

$normal_modes
12 12
... the vibrational normal modes in Cartesian displacements
#
# The atoms: label  mass x  y  z
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#   Here we have changed 15.999 for oxygen into
#   18.0  in order to see the oxygen 18 effects
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
$atoms
4
 C     12.0110      0.000000     0.000000    -1.149571
 O     18.0000     -0.000000    -0.000000     1.149695
 H      1.0080     -0.000000     1.750696    -2.275041
 H      1.0080     -0.000000    -1.750696    -2.275041

$actual_temperature
  0.000000

$dipole_derivatives
12

... the dipole derivatives (Cartesian displacements)
#
# The IR spectrum
#  wavenumber T**2 TX TY  TY
#
$ir_spectrum
12
... the IR intensities
```

按上例将 O 的质量从 15.999 改为 18.0 后，执行：

```orca
orca_vib Test-FREQ-H2CO.hess
```

程序将重新计算 $^{18}$O 取代后的振动频率。以下比较此次运行输出的频率与原始频率，单位均为 cm$^{-1}$：

```orca
  Mode       H2C16O    H2CO18O    Shift
----------------------------------------- 
   6:        1284.36   1282.82    -1.54
   7:        1397.40   1391.74    -5.66
   8:        1766.60   1751.62   -14.98
   9:        2099.20   2061.49   -37.71
  10:        3499.11   3499.02    -0.09
  11:        3645.24   3645.24     0.00
```

分析同位素位移的另一种做法是绘制两条预测光谱，再用一条减去另一条。所得差谱中的峰呈导数线形，过零点对应于对同位素敏感的模式位置。


:::{Note}

存在点电荷和/或外电场时，体系的平移和转动对称性可能被破坏。此时可选择在处理 Hessian 时保留平移和转动自由度，设置如下：

```orca
orca_vib Test-FREQ-H2CO.hess -noproj
```

:::

[^1]: 更详细的说明见 Neugbauer {cite}`Neugebauer2002`。
