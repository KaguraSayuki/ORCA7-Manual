```{index} 压力模型, PV, GOSTSHYP, 静水压力
```

(sec:essentials.pressuremodels)=
# 压力模型

ORCA 提供两种模型，用于模拟施加在分子空腔上的静水压力：

- 空腔的**{ref}`压力–体积功 <sec:essentials.pressuremodels.pv>`**（pV）；
- **{ref}`GOSTSHYP <sec:essentials.pressuremodels.gostshyp>`**，通过分布在空腔表面上的高斯势压缩电子密度。

二者均为 MOIST 的组成部分 {cite}`wittmann2026moist`（见 {ref}`sec:essentials.solvationmodels.moist`）。
这两项能量与其他 MOIST 组分（例如连续介质溶剂化模型）的能量一并加到分子的气相能量 $E_0$ 上：

$$
E_\mathrm{tot} = E_0 + E_{pV} + E_\mathrm{GOSTSHYP} \; (+\, E_\mathrm{solv}) .
$$ (eq:essentials.pressuremodels.energy)

高压会改变分子的能量和几何结构等性质（例如 {numref}`fig:essentials.pressuremodels.helicene` 中的 [14]螺烯），从而影响反应性和光谱。

(fig:essentials.pressuremodels.helicene)=
:::{subfigure} ABC
:subcaptions: below
:gap: 8px

![1 GPa](../../images/moist/pressure/helicene_1GPa_molecule.svg)
![10 GPa](../../images/moist/pressure/helicene_10GPa_molecule.svg)
![25 GPa](../../images/moist/pressure/helicene_25GPa_molecule.svg)

使用 NATIVE-GFN2-xTB 与 pV 模型计算得到的 [14]螺烯在 1、10 和 25 GPa 下的结构。
:::

高压模拟也可用于研究压力下的反应，例如 {numref}`fig:essentials.pressuremodels.reaction` 所示的压力诱导 Diels–Alder 反应。
使用 Isodensity-DROP 空腔（见 {ref}`sec:essentials.pressuremodels.cavity`）时，此类模拟还可给出随压力变化的分子体积。

(fig:essentials.pressuremodels.reaction)=
::::{subfigure} ABC
:subcaptions: below
:gap: 8px

:::{image} ../../images/moist/pressure/da_1.*
:alt: (a) p = 0.4 GPa, V = 42.5 Å³
:::
:::{image} ../../images/moist/pressure/da_2.*
:alt: (b) p = 25.6 GPa, V = 34.3 Å³
:::
:::{image} ../../images/moist/pressure/da_3.*
:alt: (c) p = 51.2 GPa, V = 28.3 Å³
:::

使用 GOSTSHYP 与 Isodensity-DROP 空腔模拟的压力诱导 Diels–Alder 反应。
图中给出反应路径上三个外加压力 $p$ 下的几何结构及其外围的 Isodensity-DROP 空腔，并标示相应的空腔体积 $V$。
::::

(sec:essentials.pressuremodels.quickstart)=
## 快速入门

压力随关键词一同给出，必须注明单位 GPa 或 bar：

```orca
! wr2SCAN D4 def2-TZVP GOSTSHYP(10GPa) Opt  # gas phase under 10 GPa
! Native-GFN2-xTB PV(1000bar) Opt           # pressure-volume work at 0.1 GPa
! wr2SCAN D4 def2-TZVP IEFPCM(water) PV(1GPa) GOSTSHYP(1GPa) Opt
```

单独使用其中任一关键词即可描述气相中受压的分子，无需连续介质模型。
pV 和 GOSTSHYP 可以彼此联用，也可与任意 MOIST 连续介质模型联用，从而在同一空腔上描述溶剂化与压力（见 {ref}`sec:essentials.pressuremodels.combining`）。
两种模型均可使用所有 MOIST 空腔，但并非所有空腔都推荐用于 GOSTSHYP（见 {ref}`sec:essentials.pressuremodels.cavity`）。
所有空腔均提供压力下几何优化所需的解析梯度；MT 参考表面仅限单点计算。

在 `%moist` 块中，压力以 GPa 为单位。可用 `Pressure` 同时指定两个模型的压力，也可通过 `PV_Pressure` 和 `GOSTSHYP_Pressure` 分别指定。
这些设置会覆盖关键词行中的数值：

```orca
! wr2SCAN D4 def2-TZVP Opt
%moist
  Do_PV               true
  Do_GOSTSHYP         true
  Pressure            2.0  # GPa, for pV and GOSTSHYP
  # PV_Pressure       2.0  # GPa, pV only
  # GOSTSHYP_Pressure 2.0  # GPa, GOSTSHYP only
end
```

与所有 MOIST 计算一样，若未指定其他空腔，程序使用默认的 SvdW-DROP 空腔（见 {ref}`sec:essentials.solvationmodels.moist.cavities`）。
对于压力模型，空腔的选择至关重要，尤其是在使用 GOSTSHYP 时，详见 {ref}`sec:essentials.pressuremodels.cavity`。

:::{admonition} 如何选择 pV 或 GOSTSHYP？
:class: tip

若主要关注压力对结构的影响，例如几何结构、构象能、反应能或分子体积，可选用 pV。
pV 模型较简单，计算也更快；在静态空腔上几乎不增加开销，因此很适合超大体系以及 GFN2-xTB 等半经验方法。使用 Isodensity-DROP 空腔时，pV 还会压缩电子密度，而计算开销仅略有增加。

若关注电子结构本身，例如压力下的轨道能量、能隙或光谱，可选用直接作用于电子密度的 GOSTSHYP。
该模型对空腔更敏感，宜配合 SvdW-DROP 或 Isodensity-DROP 空腔使用。
两种模型联用也可能有益（见 {ref}`sec:essentials.pressuremodels.combining`）。
:::

(sec:essentials.pressuremodels.pv)=
## 压力–体积功（pV）

```{raw} html
<div style="float: right; width: 280px; max-width: 100%; margin: 0 0 1rem 1.5rem;">
<video src="../../_static/drop_cavity_pv.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="对 Isodensity-DROP 空腔施加 pV 压力"></video>
```

(fig:essentials.pressuremodels.pv.animation)=
:::{figure} ../../images/moist/pressure/drop_cavity_pv.*
:width: 45%
:class: d-none

对 Isodensity-DROP 空腔施加 pV 压力。
:::

```{raw} html
</div>
```

pV 模型 {cite}`spooner2014compressed,zeller2025pressure` 计入外加压力 $p$ 对体积为 $V$ 的空腔所做的功：

$$
E_{pV} = p\,V ,
$$ (eq:essentials.pressuremodels.pv.energy)

加入该项后，总能量成为类似焓的量。
根据散度定理，可由空腔表面求得体积 $V = \tfrac13 \sum_i a_i\,(\mathbf{r}_i - \mathbf{c})\cdot\mathbf{n}_i$。其中，$a_i$、$\mathbf{r}_i$ 和 $\mathbf{n}_i$ 分别为各表面点对应的面积、位置和法向量，位置以核坐标的几何中心 $\mathbf{c}$ 为参照。

对于由原子半径构建的空腔（如 SvdW-DROP、iSwiG），体积仅取决于核的位置。
此时 pV 作用于几何结构，通常有利于紧凑构型，但在固定几何结构下*不会*改变电子结构。
由于只需空腔表面而无需对密度求积分，其开销相对于 SCF 可忽略不计，因此 pV 是大型体系和 GFN2-xTB 等低成本方法的首选。
使用 Isodensity-DROP 空腔时，体积依赖于电子密度，pV 因而也会压缩密度；能量满足完整的变分条件，其贡献计入 Fock 矩阵。
这是该空腔的一项重要优势，还可据此得到随压力变化的分子体积。
所有空腔均支持解析梯度；MT 参考表面仅限于单点计算。

```orca
! wr2SCAN D4 def2-TZVP PV(1GPa) ISODENSITY Opt
```

对于由原子半径构建的空腔，其体积随空腔信息一同在 MOIST 初始化阶段输出。
对于 Isodensity-DROP 空腔，最终体积在 SCF 收敛后输出：

```orca
-------------
MOIST SUMMARY
-------------

Isodensity cavity results (at converged density)::
  Grid points               ...     851
  Surface area              ...     413.8310 Bohr^2
  Volume                    ...     645.6424 Bohr^3

```

(sec:essentials.pressuremodels.gostshyp)=
## GOSTSHYP

```{raw} html
<div style="float: right; width: 280px; max-width: 100%; margin: 0 0 1rem 1.5rem;">
<video src="../../_static/drop_cavity_gostshyp.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="对 Isodensity-DROP 空腔施加 GOSTSHYP 压力"></video>
```

(fig:essentials.pressuremodels.gostshyp.animation)=
:::{figure} ../../images/moist/pressure/drop_cavity_gostshyp.*
:width: 45%
:class: d-none

对 Isodensity-DROP 空腔施加 GOSTSHYP 压力。
:::

```{raw} html
</div>
```

GOSTSHYP（Gaussians On Surface Tesserae Simulate HYdrostatic Pressure，即用表面面元上的高斯势模拟静水压力）{cite}`scheurer2021gostshyp,pausch2025gostshyp` 是一种更精细的压力模型，它将压力直接施加于电子密度。
空腔上的每个表面点 $i$ 具有位置 $\mathbf{c}_i$、面积 $a_i$ 和外法向量 $\mathbf{n}_i$，并携带一个归一化高斯势：

$$
G_i(\mathbf{r}) = \left(\frac{\omega_i}{\pi}\right)^{3/2} e^{-\omega_i |\mathbf{r} - \mathbf{c}_i|^2},
\quad
\omega_i = \frac{\pi \ln 2}{a_i} .
$$ (eq:essentials.pressuremodels.gostshyp.gaussian)

选择振幅 $p_i$，使作用于电子密度的法向力等于外加压力 $p$ 与面元面积 $a_i$ 的乘积。
记法向梯度的迹为 $f_i = \int \rho\,\mathbf{n}_i\cdot\nabla G_i\,\mathrm d\mathbf{r}$，则振幅定义为

$$
p_i = \frac{p\,a_i}{f_i} .
$$ (eq:essentials.pressuremodels.gostshyp.amplitude)

能量由各振幅和重叠积分 $g_i = \int \rho\,G_i\,\mathrm d\mathbf{r}$ 给出：

$$
E_\mathrm{GOSTSHYP} = \sum_i p_i\,g_i .
$$ (eq:essentials.pressuremodels.gostshyp.energy)

由于振幅依赖于密度，GOSTSHYP 通过两个矩（$g$ 和 $f$）对 Fock 矩阵和解析梯度作出贡献。
GOSTSHYP 压缩电子密度，进而压缩分子几何结构，因此还能描述压力引起的电子效应，如轨道能量、能隙和光谱的变化。

```orca
! wr2SCAN D4 def2-TZVP GOSTSHYP(50GPa) Opt
```

使用 Isodensity-DROP 空腔时，GOSTSHYP 压缩电子密度，空腔也随之收缩。
由此可直接得到随压力变化的分子体积（{numref}`fig:essentials.pressuremodels.gostshyp.h2plus`）。
对于 H$_2^+$，虽然所得体积依赖于所选的等密度值 $\rho_\mathrm{iso}$，但与球形势箱模型在相同压力下的结果吻合良好 {cite}`gorecki1988h2plus,wittmann2026isodensitydrop`。

```orca
! HF cc-pV5Z GOSTSHYP(100GPa) ISODENSITY Opt
```

```{raw} html
<div style="display: flex; gap: 16px; align-items: flex-start;">
  <div style="flex: 1 1 0; min-width: 0; text-align: center;">
    <video src="../../_static/h2plus_gostshyp.mp4" style="width: 100%;" autoplay loop muted playsinline aria-label="100 GPa 下的 SCF 计算"></video>
    <p style="margin: 0.25rem 0 0;">(a) 100 GPa 下的 SCF 计算：压力压缩电子密度，空腔随之收缩；表面点按其对 GOSTSHYP 能量的贡献着色</p>
  </div>
  <div style="flex: 1 1 0; min-width: 0; text-align: center;">
    <img src="../../_images/h2plus_pressure.png" style="width: 100%;" alt="能量和体积">
    <p style="margin: 0.25rem 0 0;">(b) 总能量及空腔体积随外加压力的变化。每一压力下均优化几何结构。图中比较了三个等密度值 <span class="math notranslate nohighlight">\(\rho_\mathrm{iso}\)</span> (Isodensity-DROP, <span class="math notranslate nohighlight">\(\rho\)</span>-DROP) 与三个参考模型</p>
  </div>
</div>
```

(fig:essentials.pressuremodels.gostshyp.h2plus)=
::::{subfigure} AB
:subcaptions: below
:gap: 16px
:class-grid: d-none

:::{image} ../../images/moist/pressure/h2plus_gostshyp.*
:alt: (a) 100 GPa 下的 SCF 计算：压力压缩电子密度，空腔随之收缩；表面点按其对 GOSTSHYP 能量的贡献着色
:width: 100%
:::
:::{image} ../../images/moist/pressure/h2plus_pressure.*
:alt: (b) 总能量及空腔体积随外加压力的变化。每一压力下均优化几何结构。图中比较了三个等密度值 ρ_iso（Isodensity-DROP，ρ-DROP）与三个参考模型
:width: 100%
:::

采用 Isodensity-DROP 空腔和 GOSTSHYP 计算压力下的 H$_2^+$（HF/cc-pV5Z）。
图 (b) 中的参考模型分别为使用范德华空腔的 GOSTSHYP {cite}`zeller2022gostshyp`、HCFF {cite}`stauch2019hcff` 和球形势箱模型 {cite}`gorecki1988h2plus`。
::::

空腔的选择对 GOSTSHYP 至关重要（见 {ref}`sec:essentials.pressuremodels.cavity`）。
如果相当一部分电子密度位于空腔外，或空腔的凹隙切入分子内部，就可能出现负压力振幅（$p_i<0$）。
程序会保留这些点，ORCA 在每轮 SCF 迭代中都会打印警告并报告其数目：

```orca
------------------------------------------D-I-I-S------------------------------------------
Iteration    Energy (Eh)           Delta-E    RMSDP     MaxDP     DIISErr   Damp  Time(sec)
-------------------------------------------------------------------------------------------
[Warning] GOSTSHYP: 9 negative pressure amplitudes; 0 suppressed
    1    -20.9077781746763272     0.00e+00  1.16e-02  1.48e-01  5.25e-01  0.700   0.3
[Warning] GOSTSHYP: 8 negative pressure amplitudes; 0 suppressed
    2    -20.8715180740982582     3.63e-02  3.97e-03  5.19e-02  8.90e-02  0.700   0.3
```

负振幅会降低 SCF 的稳定性，可能导致程序崩溃或计算不收敛。
使用平滑空腔（默认的 SvdW-DROP）可减少负振幅点；Isodensity-DROP 空腔则从构造上消除了这类点。
若静态空腔中持续出现负振幅，移除权重较小的表面点有时会有帮助。这些点携带较窄的高斯势，且常位于凹隙中，因此可提高剪枝级别将其平滑移除，例如在 `%drop` 中设置 `WLeb_Prune 4`（见 {ref}`sec:essentials.solvationmodels.moist.cavities.drop`）。
在 iSwiG 空腔中，可通过 `%iswig` 的切换截断参数 `Cut_A` 和 `Cut_F` 去除这类点，代价是势能面不再连续（见 {ref}`sec:essentials.solvationmodels.moist.cavities.iswig`）。

```orca
! wr2SCAN D4 def2-TZVP GOSTSHYP(50GPa) Opt

%moist
  %drop
    WLeb_Prune 4      # remove small-weight surface points (default: 2)
  end
end
```

:::{tip}
**若使用 GOSTSHYP 时 SCF 振荡或不收敛**，以下 SCF 设置可能有帮助：
使用 `SlowConv` 或 `VerySlowConv` 增强阻尼（见 {ref}`sec:essentials.scf.convergence`）；调低 `DirectResetFreq`，使程序每隔 $n$ 次迭代完整构建一次 Fock 矩阵，其余迭代作增量更新，设为 `1` 时则每轮均完整构建（见 {ref}`sec:essentials.integralhandling`）。
在许多情况下，使用 `NoSOSCF` 关闭 SOSCF 也有帮助（见 {ref}`sec:essentials.scf.leanscf.diis.soscf`）。
使用这些设置后，SCF 可能需要更多轮迭代，因此也可提高 SCF 最大迭代次数：

```orca
! wr2SCAN D4 def2-TZVP GOSTSHYP(50GPa) VerySlowConv NoSOSCF

%scf
  DirectResetFreq 1
  MaxIter 250
end
```
:::

在 ORCA 的实现中，程序会对较小的迹作平滑正则化，并平滑移除过窄的高斯势。
`basename.gostshyp` 的文件头也给出负振幅点的数目以及因高斯势过窄而被关闭的点数。该文件逐点列出高斯势、密度矩 $g_i$ 和 $f_i$、振幅，以及该点对能量和体积的贡献（见 {ref}`sec:essentials.solvationmodels.moist.start.output`）。

**示例：在 Isodensity-DROP 空腔上运行 GOSTSHYP 所得的 `basename.gostshyp` 输出**。此处仅保留到第一个表面点。

```orca
13         # Number of atoms
1223         # Number of surface points
13         # MOIST cavity (Isodensity-DROP)
26         # MOIST radii (GAUSS)
3         # Print level

    10.000000000     # GOSTSHYP pressure (GPa)
  3.398930921743e-04     # GOSTSHYP pressure (Eh/bohr**3)
0         # Points with a negative pressure amplitude
237         # Points switched off (Gaussian too narrow)

   641.291607848     # Volume
   413.634525477     # Area

    -0.062138257     # MOIST energy
     0.053529936     # GOSTSHYP energy
    -0.249832296     # One-electron operator energy

#------------------------------------------------------------
# CARTESIAN COORDINATES (A.U.) + RADII (A.U.) + ATOMIC NUMBER
#------------------------------------------------------------
    -3.484787272       3.888546158       0.305001798      3.855041294  6
    -0.914514065       2.709810584      -0.338884588      3.855041294  6
    -3.745437197       3.994503102       2.386270573      2.494438484  1
    -5.033871373       2.731296770      -0.511265406      2.494438484  1
    -3.625496280       5.824476095      -0.495127144      2.494438484  1
     1.202432739       4.323428833       0.708250458      3.855041294  6
     1.420790594       6.516493806       0.025870351      3.446860451  8
     2.876654505       3.367643149       2.373628305      3.446860451  8
    -0.781704113       0.115141013       0.637631392      3.514890592  7
    -1.005069742       0.093446957       2.602644215      2.494438484  1
     0.959168294      -0.695173553       0.166900612      2.494438484  1
    -0.713636177       2.649414937      -2.432039740      2.494438484  1
    -2.206746590      -0.981750521      -0.183379024      2.494438484  1

#------------------------------------------------------------
# SURFACE POINTS (A.U.)    GOSTSHYP: n outward unit normal; a unit Gaussian
#   G_i = (omega/pi)^1.5 exp(-omega |r - r_i|^2) per point, omega = pi ln2/area
#   (0: switched off); gt = <G_i> (density), ftilde = -2 omega n.<(r - r_i) G_i>
#   (normal density gradient), amplitude = dE/dgt, dE = amplitude*gt, dV = dE/p;
#   dE adds up to the GOSTSHYP share
#------------------------------------------------------------
               X                 Y                 Z              area            nx            ny            nz                 omega                    gt                ftilde             amplitude                    dE                    dV   atom
    -7.240898409       3.854924240       0.281592760       0.835924530  -0.923911664   0.313996079   0.218617700    2.605003217093e+00    1.606477365736e-03    3.965694022829e-03    7.164571238818e-02    1.150972153037e-04    3.386276978076e-01      0
```

(sec:essentials.pressuremodels.cavity)=
## 压力模型的空腔选择

与常规连续介质模型相比，压力模型通常对空腔选择更为敏感，GOSTSHYP 尤其如此。
原因既在于 GOSTSHYP 的构造及可能出现的负压力振幅，也在于 {numref}`fig:essentials.pressuremodels.cavity.choice` 所示的效应。
对于 iSwiG 等由多个球体取并集构成的空腔，凹隙会切入分子内部，使压力将电子和原子推开。
因此，这类空腔作为压力模型计算的物理基础较不理想。

(fig:essentials.pressuremodels.cavity.choice)=
:::{subfigure} AB
:subcaptions: below
:gap: 8px

![(a) iSwiG 范德华空腔](../../images/moist/pressure/drop_cavity_vdw_static.svg)
![(b) Isodensity-DROP 空腔](../../images/moist/pressure/drop_cavity_isodensity_static.svg)

压力模型在两种空腔上施加的压力（箭头）。
:::

:::{tip}
**GOSTSHYP 宜使用 SvdW-DROP 空腔（默认）或 Isodensity-DROP 空腔。**

```orca
! wr2SCAN D4 def2-TZVP GOSTSHYP(1GPa) Opt                 # SvdW-DROP
! wr2SCAN D4 def2-TZVP GOSTSHYP(1GPa) ISODENSITY Opt      # Isodensity-DROP
```

:::

- **不推荐 iSwiG 等球体并集空腔。**
    重叠球体间部分被覆盖的点面积较小，对应的高斯势较窄。凹隙还使表面点接近相邻原子的电子密度，此处的迹 $f_i$ 可能很小或为负值。
- **SvdW-DROP** 只需原子半径即可生成平滑、离散均匀且无凹隙的表面（见 {ref}`sec:essentials.solvationmodels.moist.cavities.drop`）。因此它明显优于范德华型空腔，但仍可能出现负压力振幅。
  其体积仅随几何结构变化。
- **Isodensity-DROP** 随电子密度变化（见 {ref}`sec:essentials.solvationmodels.moist.cavities.isodensity.applications`）。
    在等密度面上，每一点的密度沿外法线方向均递减，因此迹 $f_i$ 为正，不会出现负振幅。
    空腔随密度一起受压收缩（{numref}`fig:essentials.solvationmodels.moist.isodensity.applications`b）。

(sec:essentials.pressuremodels.combining)=
## 联用 pV、GOSTSHYP 与连续介质模型

pV 和 GOSTSHYP 描述同一压力产生的不同效应，两者可以联用：

- **pV** 作用于空腔体积，因此主要影响几何结构。
- **GOSTSHYP** 作用于表面处的电子密度，因此影响电子结构。

两者还均可与任意 MOIST 连续介质模型（如 CPCM、IEF-PCM 或 LPB）联用，以描述受压溶剂中的溶质。
所有项共用同一空腔，各项能量相加（见 {ref}`sec:essentials.solvationmodels.moist`）。
MOIST 的输出会分别列出各组分的能量。

```orca
# solute in water at 10 GPa, on the Isodensity-DROP cavity
! wr2SCAN D4 def2-TZVP ISODENSITY SSVPE(water) PV(10GPa) GOSTSHYP(10GPa) Opt
```

模型未考虑压力对溶剂介电常数的影响：所用溶剂描述符对应常压条件，可在 `%moist` 的 `%solvent` 子块中修改（见 {ref}`sec:essentials.solvationmodels.moist.solvents`）。

(sec:essentials.pressuremodels.keywords)=
## 关键词汇总

:::{flat-table} 压力模型的简单输入关键词及 `%moist` 设置。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明
* - `PV(p)`
  - 在压力 `p` 下计算压力–体积功，如 `PV(1GPa)` 或 `PV(1000bar)`
* - `GOSTSHYP(p)`
  - 在压力 `p` 下使用 GOSTSHYP，如 `GOSTSHYP(1GPa)` 或 `GOSTSHYP(1000bar)`
* - `Do_PV`, `Do_GOSTSHYP` (`%moist`)
  - 启用或关闭 pV 或 GOSTSHYP（`true`、`false`）
* - `Pressure` (`%moist`)
  - 同时设置两种模型的压力，单位为 GPa
* - `PV_Pressure`, `GOSTSHYP_Pressure` (`%moist`)
  - 设置其中一种模型的压力，单位为 GPa
:::
