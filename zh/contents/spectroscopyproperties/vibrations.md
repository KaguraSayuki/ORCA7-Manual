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

不带任何输入运行 `orca_mapspc` 即可查看选项详情。对 H$_2$CO 分子执行上述 `orca_mapspc` 命令会生成 `Test-NumFreq-H2CO.out.ir.dat` 文件，其中包含强度和波数两列，可直接交给绘图程序。由上述 ORCA 作业获得的 H$_2$CO 红外光谱见 {numref}`fig:637`。

(fig:637)=
:::{figure} ../../images/637.*

使用 `orca_mapspc` 工具生成的文件绘制的 H$_2$CO 分子预测红外光谱。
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

要以计算基频的同一方法计算泛频，只需将 `%freq` 块中的 `XTBVPT2` 设为 false：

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

数值计算默认采用 0.5 个无量纲简正坐标单位的步长。可在 `%freq` 块中设置 `DELQ` 更改步长：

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

```orcainput
# AnFreq + doVCD triggers the VCD calculation
! AnFreq B3LYP def2-SVP

%freq 
  doVCD true 
end

*xyz 0 1
  C      1.231429   -0.226472   -0.084960
  C     -0.061893    0.507641    0.134338
  C     -1.358912   -0.147897    0.084831
  O     -0.902881    0.641038   -0.969176
  H      1.070541   -1.118875   -0.689778
  H      1.672013   -0.522768    0.869009
  H      1.946503    0.413187   -0.605194
  H      0.017832    1.411161    0.734623
  H     -1.417896   -1.212878   -0.118068
  H     -2.196737    0.255864    0.644375
*
```

除 Hessian 外，VCD 计算还需要采用 GIAO 求取磁场响应，并将电场原点置于 (0,0,0) 求取电场响应。该原点与 GIAO 计算中程序固定的磁场规范原点一致，是保证结果规范不变性所必需的。ORCA 会自动完成这些设置。因此，如果同一作业同时请求 VCD 及电学或磁学性质，则不能更改场原点。

影响 VCD 计算的其他关键词包括 `%eprnmr` 中的 `GIAO_1el` 和 `GIAO_2el`，以及 `%freq` 中的 `CutOffFreq`。注意，`NumFreq` 不支持计算 VCD。

(sec:spectroscopyproperties.vib.raman)=
## 拉曼光谱
```{index} 拉曼光谱
```

为预测拉曼光谱强度，需要计算极化率张量对各简正坐标的导数。这些导数可表示为如下能量三阶导数：

$$ \frac{\partial \mathbf{\alpha}}{\partial Q_K} = \frac{\partial^3 E}{\partial\mathbf{\mathcal{E}}\partial\mathbf{\mathcal{E}}\partial Q_K} $$ (eqn:polar_grad)

从 ORCA 6.1 起，SCF 方法（Hartree-Fock、密度泛函理论）支持解析计算极化率梯度 {cite}`pikulova2026AnalyticalRaman`。

(sec:spectroscopyproperties.vib.raman.basic)=
### 基本用法

以如下简单算例为例：

```orcainput
! RHF sto-3g
! TightSCF
! Opt Freq
! Raman

*xyz 0 1
 C    0.000000    0.000000   -0.533905
 O    0.000000    0.000000    0.682807
 H    0.000000    0.926563   -1.129511
 H    0.000000   -0.926563   -1.129511
*
```

按上述输入，ORCA 先优化几何结构，再计算振动频率。简单输入关键词 `!Raman` 启动极化率导数计算，输出中将出现以下拉曼光谱部分：

```orca
--------------
RAMAN SPECTRUM
--------------

 Mode    freq (cm**-1)   Activity   Depolarization  axx           ayy           azz           axy           axz           ayz
----------------------------------------------------------------------------------------------------------------------------------
   6:      1278.48      0.007372      0.750000      0.000000     -0.000000      0.000000     -0.000000      0.018736      0.000000
   7:      1397.34      3.043255      0.750000     -0.000000      0.000000     -0.000000     -0.000000     -0.000000     -0.380680
   8:      1767.09     16.391016      0.707257      0.050463     -0.726887      1.007227      0.000000     -0.000000     -0.000000
   9:      2099.22      6.705945      0.075596     -0.096712     -0.425229     -0.536946     -0.000000     -0.000000     -0.000000
  10:      3498.63     38.680606      0.186523      0.045374      1.646155      0.521725      0.000000     -0.000000      0.000000
  11:      3645.52     24.528982      0.750000      0.000000      0.000000      0.000000      0.000000     -0.000000     -1.080762
```

第三、四列分别为各模式的拉曼散射活性（单位为 ${\text{Å}}^4/\mathrm{AMU}$）{cite}`Neugebauer2002, pikulova2026AnalyticalRaman` 和退偏比。其余各列给出极化率（更确切地说是极化率体积）各分量对相应简正模式的梯度，单位为 ${\text{Å}}^2/\mathrm{AMU}^{-1/2}$。

ORCA 还会生成包含极化率导数和拉曼活性的 `.hess` 文件。可用这个 `.hess` 文件计算同位素取代对拉曼活性的影响。将输出文件或 `.hess` 文件交给 `orca_mapspc` 工具，即可生成用于绘制计算谱的 `.dat` 文件。例如：
```orca
orca_mapspc test-h2co.out raman -w50.0
```
可用选项的详细说明见 {ref}`sec:utilities.mapspc`。

用相应 `.dat` 文件绘制的 H$_2$CO 拉曼光谱见 {numref}`fig:638`。
 
(fig:638)=
:::{figure} ../../images/638.*

STO-3G 水平计算的 H$_2$CO 拉曼光谱。绘图使用的 `.dat` 文件由 `orca_mapspc` 工具根据数值频率和拉曼活性生成。
:::

各模式 $i$ 的拉曼散射活性 $S_i$ 与相应模式的拉曼强度 $I_i$ 有关，但二者不相等。拉曼强度还取决于测量时所用激光的激发线 $\nu_0$（对 Nd:YAG 激光器，$\nu_0$ = 1064 nm = 9398.5 cm$^{-1}$）。为改善模拟谱与实验谱的一致性，须按下式计算各模式的 $I_i$：

$$
I_i = \frac{f(\nu_0 - \nu_i)^4 S_i}{\nu_i [1 - \exp(-h c \nu_i / k T)]}
$$

其中，$f$ 为各模式共用的归一化常数，$h$、$c$、$k$ 和 $T$ 分别为普朗克常数、光速、玻尔兹曼常数和温度。

(sec:spectroscopyproperties.vib.raman.analyticoptions)=
### 解析梯度选项

ORCA 提供两种计算解析极化率梯度的算法 {cite}`pikulova2026AnalyticalRaman`。第一种利用 $2n+1$ 规则，通过波函数对各微扰的一阶响应计算能量的三阶导数；此处的微扰为两个电场分量及一个几何微扰。第二种采用非对称表达式，消去几何响应 $U^R$，代价是引入波函数对外电场的二阶响应。

两种表达式可示意为

$$\left.\frac{\partial \mathbf{\alpha}}{\partial R_q}\right\rvert_{2n+1} = E^3[U^\mathcal{E}, U^\mathcal{E}, U^R] $$ (eqn:spectroscopyproperties.vib.raman.analyticoptions.polar_grad_2n+1)

$$\left.\frac{\partial \mathbf{\alpha}}{\partial R_q}\right\rvert_{\mathrm{asym.}} = E^3[U^\mathcal{E}, U^\mathcal{E},  U^{\mathcal{E}\mathcal{E}}] $$(eqn:spectroscopyproperties.vib.raman.analyticoptions.polar_grad_secondorder)

若希望在一次计算中同时获得 Hessian 和极化率梯度，第一种算法（式 {eq}`eqn:spectroscopyproperties.vib.raman.analyticoptions.polar_grad_2n+1`）较为有利，因为 Hessian 也需要几何响应 $U^R$。若只需要极化率梯度，则第二种算法（式 {eq}`eqn:spectroscopyproperties.vib.raman.analyticoptions.polar_grad_secondorder`）效率高得多：无论分子体系大小如何，都只需求解 9 组响应方程 {cite}`rappoport2007LagrangianApproach, pikulova2026AnalyticalRaman`。相比之下，求 $U^R$ 需要解 $3N$ 组响应方程，其中 $N$ 是原子数。

为利用高效的二阶算法计算拉曼光谱，ORCA 支持读取已包含 Hessian 的 `.hess` 文件，随后只计算极化率梯度。输入示例如下：
```orcainput
! RHF sto-3g
! TightSCF
! Raman

%propderi
  RamanHess "formaldehyde.hess"
end

*xyzfile 0 1 formaldehyde.xyz

```
其中，`formaldehyde.xyz` 为此前优化好的几何结构，`formaldehyde.hess` 为相应的 Hessian 文件。简单输入关键词 `!Raman` 会根据是否同时通过 `!Freq` 启用 Hessian 计算，以及输入中是否提供 `RamanHess`，自动选择极化率梯度算法。这样，只有在必要时才会求解几何响应方程。

这种灵活性允许使用混合方案，以不同理论水平分别计算振动模式与频率和拉曼活性。其优点尤其体现在基组选择上，因为极化率及其导数对基组的要求与 Hessian 不同 {cite}`cheeseman2001BasisSetDependence, pikulova2026AnalyticalRaman`。添加弥散函数通常有利于计算极化率及由此得到的拉曼活性，但对 Hessian 通常没有帮助。

也可单独请求极化率梯度而不计算拉曼光谱。这时仍应使用 `%propderi` 块（名称代表“性质导数”）。例如：
```orcainput
! RHF sto-3g
! TightSCF

%propderi
  Polar 1 # 1=2n+1 algorithm, 2=second-order algorithm (faster!)
end

*xyzfile 0 1 formaldehyde.xyz
```
程序将以笛卡尔坐标表示的极化率梯度写入输出文件及 `.hess` 文件。列 `0-5` 对应极化率分量 $xx, yy, zz, xy, xz, yz$ 的导数；各行依次对应第一个原子的 $x, y, z$ 坐标、第二个原子的 $x, y, z$ 坐标，依此类推。
```orca
Polarizability derivative:
                  0          1          2          3          4          5
      0      -0.000000  -0.000000  -0.000000   0.000000  -2.502228  -0.000000
      1      -0.000000   0.000001   0.000001  -0.000000   0.000000   1.006151
      2      -0.799535   1.898392  -4.501315  -0.000000  -0.000000   0.000002
      3       0.000000   0.000000  -0.000000  -0.000000   3.213526   0.000000
      4       0.000000  -0.000000  -0.000000   0.000000   0.000000   3.118815
      5       1.046650  -0.802541   9.525036   0.000000   0.000000  -0.000001
      6       0.000000  -0.000000   0.000000   0.977302  -0.355649   0.000000
      7       0.114524   4.637144   0.324529   0.000000  -0.000000  -2.062483
      8      -0.123557  -0.547925  -2.511860  -0.000000   0.000000   2.012373
      9       0.000000   0.000000  -0.000000  -0.977302  -0.355649   0.000000
     10      -0.114524  -4.637145  -0.324529  -0.000000  -0.000000  -2.062483
     11      -0.123557  -0.547925  -2.511861  -0.000000  -0.000000  -2.012374
```
(sec:spectroscopyproperties.vib.raman.details)=
### 其他计算细节

以下设置可与解析极化率梯度配合使用：
* 精确积分、RI-J 和 COSX
* CPCM 溶剂化
* 有效芯势以及 X2C
* 外部点电荷

由于计算的是能量的三阶导数，宜采用严格的收敛设置，建议至少使用 `!TightSCF`。如需进一步收紧收敛条件，请注意极化率梯度不仅对 SCF 收敛敏感，也对 CP-SCF 收敛敏感；后者由 `%method` 块中的 `Z_Tol` 关键词控制。

积分网格也须足够精细，至少应使用 `DefGrid2`。对于交换–相关积分和 COSX，较大的 `DefGrid3` 都更稳妥 {cite}`pikulova2026AnalyticalRaman`。

我们发现，含弥散函数的轨道基组与 RI-J 联用时，默认辅助基组可能增大拉曼活性的误差。这时宜采用 `!AutoAux` 生成的辅助基组。若不希望这样做（例如辅助基组会出现线性相关），也可使用我们开发的自动扩充辅助基组方法：在用户提供的辅助基组上仅添加必要的弥散函数。用简单输入 `!CheckAuxDiffuse(L)` 即可启用，其中 `L` 为所加函数的最大角动量，默认 `L=2`。我们发现，即使对较大体系，该方法得到的辅助基组也未出现线性相关，并能有效减小拉曼活性的计算误差。

对于 DFT，解析梯度实现要求所选泛函提供直至三阶的泛函导数。有些 ORCA 内置泛函未实现高阶导数。这时可尝试改用该泛函的 Libxc 实现，仍有可能完成解析计算（详见 {ref}`sec:modelchemistries.dft.libxc`）。

目前解析梯度仅适用于 SCF 方法（HF、DFT）及静态极化率。其他情况下，可用数值方法计算拉曼光谱。与以往一样，组合使用 `!NumFreq` 和 `%elprop Polar 1 end` 即可启动数值计算。要获得与解析导数相同的精度，数值求导需要更严格的精度设置。

(sec:spectroscopyproperties.vib.raman.keywords)=
### 关键词
下表列出计算极化率梯度和拉曼光谱的相关关键词。

(tab:spectroscopyproperties.vib.raman.keywords.simple)=
:::{table} 拉曼计算的简单输入关键词
| 关键词 | 说明 |
|:--------------------------------|:-------------------------------------------------|
| `!Raman` | 计算拉曼光谱（根据上下文选择默认算法） |
| `!Raman(1)` | 计算拉曼光谱（强制使用 $2n+1$ 规则） |
| `!Raman(2)` | 计算拉曼光谱（强制使用非对称二阶表达式） |
:::

(tab:spectroscopyproperties.vib.raman.keywords.block)=
:::{table} 拉曼计算的 `%propderi` 块输入关键词
| 关键词 | 选项 | 说明 |
|:--------------------------------|:------------------|:-------------------------------------------------|
| `Polar` | `1` | 计算极化率梯度（$2n+1$ 规则） |
| | `2` | 计算极化率梯度（二阶算法） |
| | `true` | 计算极化率梯度（默认使用 $2n+1$ 规则） |
| `RamanHess` | `"ramanhess.hess"` | 使用 `ramanhess.hess` 中的 Hessian 计算拉曼光谱 |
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

NRVS 光谱的理论与实现详见文献 {cite}`petrenko2007hyperfine,debeer2007vibrational`。对于*含铁分子*，只需用 `orca_vib` 工具读取此前频率计算生成的 `.hess` 文件，即可计算 NRVS 光谱。随后用 `orca_mapspc` 工具读取其输出，生成绘图所需的 `.dat` 文件：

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

```orcainput
! OPT FREQ RHF STO-3G

*xyz 0 1
 C    0.000000    0.000000   -0.533905
 O    0.000000    0.000000    0.682807
 H    0.000000    0.926563   -1.129511
 H    0.000000   -0.926563   -1.129511
*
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

H$_2$CO 的简正模式。箭头表示原子核运动的幅度和方向，频率以 cm$^{-1}$ 为单位。图由 `ChemCraft` 读取 `ORCA` 输出文件生成。
:::

若要使用 `gOpenMol` 等免费程序制作振动模式动画和箭头图，可借助小工具 `orca_pltvib`。它读取 ORCA 频率计算的输出文件，生成一系列可在分子可视化程序中打开的文件。`orca_pltvib` 的用法如下：

```orca
orca_pltvib Test-FREQ-H2CO.out [list of vibrations or all]
```

例如，以下命令为编号 7 的 1397 cm$^{-1}$ 模式生成动画：

```orca
orca_pltvib Test-FREQ-H2CO.out 7
```

此命令将生成 `Test-FREQ-H2CO.out.v007.xyz` 文件。打开 `gOpenMol`，按 `Xmol` 格式读入该文件（`Import->coords`）。随后进入 `Trajectory->Main` 菜单，再次以 `Xmol` 格式导入同一文件，即可播放振动模式动画。要生成可打印的图像，请按 `Dismiss`，再在 gOpenMol 命令行窗口中输入 `lulVectorDemo {4 0.1 black}`。所得图像（见 {numref}`fig:640`）表明该模式为面内摇摆振动。

(fig:640)=
:::{figure} ../../images/640.*

H$_2$CO 分子的 1397 cm$^{-1}$ 模式。使用 `orca_pltvib` 工具生成动画文件，并通过 `ORCA` 与 `gOpenMol` 的接口显示。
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
