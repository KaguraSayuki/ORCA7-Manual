```{index} 分数占据数加权密度（FOD）
```

(sec:spectroscopyproperties.fod)=
# 分数占据数加权密度（FOD）

对于静态电子相关（SEC）显著的体系，许多近似量子化学方法难以给出可靠结果，而且往往难以预判所研究的体系是否存在显著的 SEC。现有的标量 SEC 诊断指标（如 $T_1$ 诊断）无法指明 SEC 在分子中的位置。此外，往往需要先进行代价较高的计算（如 CCSD），才能根据一个数值判断结果的可靠性。具有强 SEC 的分子体系（如发生共价键断裂的体系、双自由基和开壳层过渡金属配合物）的前线轨道能隙通常较小，因此其电子波函数中有许多同等重要的行列式。Hansen 和 Grimme 据此提出了分数占据数加权密度（FOD）分析。{cite}`hansen2015` FOD 分析基于[有限温度 KS-DFT](sec:essentialelements.scf.finitetemp)，其中的[分数占据数](sec:essentialelements.scf.fracocc)由费米分布确定（“费米展宽”）。

$$
f_i=\frac{1}{e^{(\varepsilon_i-E_F)/kT_{el} }+1}
$$ (eqn:spectroscopyproperties.fod.fermi)

FOD 分析的核心量是分数占据数加权电子密度（$\rho^{FOD}$），它是位置矢量 $r$ 的实空间函数： 

$$
\rho^{FOD}(r)=\sum_i^N (\delta_1-\delta_2f_i) |\varphi_i(r)|^2
$$ (eqn:spectroscopyproperties.fod.fod)

（能级低于 $E_F$ 时，$\delta_1$ 和 $\delta_2$ 均为 1；能级高于 $E_F$ 时，两者分别为 0 和 $-1$。）$f_i$ 表示分数占据数（0$\leq f_i\leq$1；求和遍及通过自洽求解 KS-SCF 方程、使电子*自由能*最小化而得到的全部电子单粒子能级）。

可按预设的等值面数值绘制 $\rho^{FOD}(r)$（见 {ref}`sec:spectroscopyproperties.fod.plot` 节）。对 $\rho^{FOD}$ 作全空间积分，还可得到一个具有大小广延性的标量，记为 $N_{FOD}$。它与其他标量 SEC 诊断指标有良好的相关性，可用于量化整个分子的 SEC 效应。因此，FOD 分析及其图形提供了一种经济而稳健的方法，可用来识别分子中的“热”电子（强相关电子），并为后续计算研究选择合适的近似量子化学方法。根据我们的经验，可归纳出以下经验准则：

-   $\rho^{FOD}$ 不显著：使用（双）杂化泛函或 (DLPNO-)CCSD(T)（单参考电子结构）。

-   $\rho^{FOD}$ 显著但较为局域：使用半局域 GGA 泛函，或 Fock 交换比例较低的杂化泛函，避免使用 HF 或 MP2（轻微多参考特征）。

-   $\rho^{FOD}$ 显著*且*离域：使用多参考方法或有限温度 DFT（强多参考特征）。

:::{warning}
FOD 直观易用，但用于诊断多参考特征并非百分之百可靠，只宜作为初步指标。我们建议始终将 FOD 分析与更完善的多参考诊断方法结合使用。
:::

:::{tip}
根据 $\rho^{FOD}(r)$ 得到的 Mulliken 约化轨道电荷（见 {ref}`sec:spectroscopyproperties.pop.mulliken`）可快速提供 FOD 图所反映的信息（参见 {ref}`sec:spectroscopyproperties.fod.pbenzyne`）。
:::

(sec:spectroscopyproperties.fod.basicusage)=
## 基本用法

FOD 分析可高效、方便地确定所研究体系中 SEC 的强弱及其分布位置，可通过简单输入关键词 `!FOD` 调用。 

```orca
! FOD
```
程序默认在 TPSS/def2-TZVP（`TightSCF`）水平上进行分析，选用这一水平是因为计算快速且稳健。除标准分析输出（参见 {numref}`sec:spectroscopyproperties.fod.pbenzyne`）外，程序还将 $\rho^{FOD}$ 存入 `basename.scfp_fod` 文件，该文件收录于通用容器 `basename.densities` 中（FOD 的绘制方法见 {numref}`sec:spectroscopyproperties.fod.plot`）。

可通过简单输入和 `%scf` 块自定义 FOD 分析。

```orca
! B3LYP def2-TZVP TightSCF

%scf
 SmearTemp 9000
end
```

:::{important}
*   $\rho^{FOD}$ 和 $N_{FOD}$ 均强烈依赖于轨道能隙，而轨道能隙本身与非局域 Fock 交换的混合比例 $a_x$ 近似呈线性关系（参见[杂化密度泛函理论](sec:modelchemistries.dft.hybriddft)）。最优电子温度 $T_{el}$ 与 $a_x$ 之间采用如下经验函数关系， 

    $$
    T_{el}=20000\, { \textup K} \times a_x +5000\, { \textup K}
    $$ (eqn:spectroscopyproperties.fod.tel)

    以确保使用不同泛函所得的 FOD 分析结果相近。例如，使用 TPSS（$a_x$ = 0）时，`SmearTemp` 须设为 5000 K；使用 B3LYP（$a_x$ = 20%）、PBE0（$a_x$ = 25%）和 M06-2x（$a_x$ = 54%）时，则须分别设为 9000 K、10000 K 和 15800 K。 
:::

:::{admonition} 关于 FOD 的几点说明
:class: note
*   FOD 分析对基组的依赖较弱（见原始文献 {cite}`hansen2015` 的补充资料）。

*   只要 `SmearTemp` $>$ 0 K，程序就会输出 FOD 分析结果，包括基于 $\rho^{FOD}$ 的 Mulliken 约化轨道电荷。
    
*   分数占据数情形下，$\hat{S}^2$ 的期望值没有定义，因此不予输出。

*   FOD 分析也有助于选择合适的活性空间，例如用于 [CASSCF](sec:modelchemistries.casscf) 计算。
:::

(sec:spectroscopyproperties.fod.plot)=
## FOD 等值面图

可按预设的等值面数值绘制分数占据数加权电子密度（$\rho^{FOD}$，见 {ref}`sec:spectroscopyproperties.fod`）的三维图。经广泛测试，默认值定为 $\sigma=0.005$ e/Bohr$^{3}$。为便于比较不同体系，应保持该值不变（在难以判断的情况下，也可用较小的 $\sigma=0.002$ e/Bohr$^{3}$ 绘制 FOD 图作对照）。FOD 在整个空间中严格为正。在简单情况下，其形状类似于轨道密度（例如在大型多烯中呈 $\pi$ 型），或类似于轨道完全简并的理想“金属”的总电荷密度。 

$\rho^{FOD}$ 的绘制方法与电子密度类似，可使用 [`orca_plot`](sec:utilities.plot) 工具和生成的 `basename.scfp_fod` 密度文件进行绘图。`basename.scfp_fod` 存放在 `basename.densities` 容器中。 

首先以交互模式调用 `orca_plot`：

```orca
orca_plot basename.gbw -i
```
此时界面会显示各项绘图选项。

```orca
PlotType       ... MO-PLOT
MO/Operator    ... 0 0
Output file    ... (null)
Format         ... Grid3D/Binary
Resolution     ... 40 40 40
Boundaries     ...   -22.359392    16.311484 (x direction)
                     -12.628859    13.574504 (y direction)
                      -7.001812     7.002006 (z direction)

       1 - Enter type of plot
       2 - Enter no of orbital to plot
       3 - Enter operator of orbital (0=alpha,1=beta)
       4 - Enter number of grid intervals
       5 - Select output file format
       6 - Plot CIS/TD-DFT difference densities
       7 - Plot CIS/TD-DFT transition densities
       8 - Set AO(=1) vs MO(=0) to plot
       9 - List all available densities
      10 - Perform Density Algebraic Operations

      11 - Generate the plot
      12 - exit this program
Enter a number: 
```

使用 `9 - List all available densities` 选项可列出 `basename.densities` 容器中的所有可用密度。 

```orca
---------------------
List of density names
---------------------

Index:                               Name of Density
----------------------------------------------------
    0:                             basename.scfp_fod   <--- required for FOD plot
    1:                                 basename.scfp
    2:                                 basename.scfr
```

此时，绘制 FOD 图最通用的方法是生成 `.cube` 文件，再用 ChimeraX 或 Chemcraft 等外部程序进行可视化（参见[图形用户界面](sec:quickstartguide.gui)）。

为此，在 `orca_plot` 中依次输入以下内容：
```orca
1 (type of plot)
2 (electron density)
n (default name: no)
basename.scfp_fod (name of the FOD file)
4 (number of grid intervals)
120 (NGrid)
5 (output file format)
7 (cube)
10 (generate plot)
11 (exit)
```
:::{warning}
请注意，生成的 `.cube` 文件可能很大，对于较大的分子，使用 `orca_plot` 生成这些文件可能相当耗时。为发表而使用精细网格（即 120×120×120 的分辨率）绘制高质量图形时尤其如此。
:::

其他能读取 ORCA 的 `baseame.gbw` 文件和电子密度文件的程序，也可按绘制电子密度图的方法，由 $\rho^{FOD}$ 生成 `*.cube` 文件，只需用 `basename.scfp_fod` 文件替代 `basename.scfp` 文件。

下图（{numref}`fig:fod-nibdt`）为 Ni(bis-dithiolene) 的 FOD 图。使用 ChimeraX 读取由 `orca_plot` 生成的 `.cube` 文件绘制此图，可清楚看到金属中心及相邻配体上均有较高的 FOD。这一现象与多项关于该配合物多参考特征的研究结果一致。

(fig:fod-nibdt)=
:::{figure} ../../images/fod-nibdt.*
:width: 70%

NiBDT 配合物在 TPSS/def2-TZVP（T = 5000 K）水平下的 FOD 等值面（$\sigma=0.005$ e/Bohr$^{3}$，黄色）。
:::

更多采用相同设置生成的 FOD 图见原始文献及其补充资料。{cite}`hansen2015`

(sec:spectroscopyproperties.fod.pbenzyne)=
## 示例：对苯炔

本例对对苯炔的基态进行 FOD 分析。

```orcainput
! FOD 

* xyz 0 1
C 0.0000000  1.2077612  0.7161013
C 0.0000000  0.0000000  1.3596219
C 0.0000000 -1.2077612  0.7161013
C 0.0000000 -1.2077612 -0.7161013
C 0.0000000  0.0000000 -1.3596219
C 0.0000000  1.2077612 -0.7161013
H 0.0000000  2.1606260  1.2276695
H 0.0000000 -2.1606260  1.2276695
H 0.0000000 -2.1606260 -1.2276695
H 0.0000000  2.1606260 -1.2276695
*
```

相应输出如下：


```orca
-------------------------------------------------------------------------------------------
                                      ORCA LEAN-SCF
                              memory conserving SCF solver
-------------------------------------------------------------------------------------------

----------------------------------------D-I-I-S--------------------------------------------
Iteration    Energy (Eh)           Delta-E    RMSDP     MaxDP     DIISErr   Damp  Time(sec)
-------------------------------------------------------------------------------------------
               ***  Starting incremental Fock matrix formation  ***
    1    -230.8982516003082139     0.00e+00  5.01e-03  1.01e-01  1.12e-01  0.700   1.7
Warning: op=0 Small HOMO/LUMO gap (  -0.021) - skipping pre-diagonalization
         Will do a full diagonalization
    2    -230.9463607195993120    -4.81e-02  1.15e-03  2.59e-02  4.06e-02  0.700   1.6
                               ***Turning on AO-DIIS***
  ... etc.
   12    -231.0033984839932089    -5.02e-09  3.33e-07  7.37e-06  7.95e-06  0.000   1.1
                 **** Energy Check signals convergence ****

FOD:
 Fermi smearing:E(HOMO(Eh)) = -0.201252 MUE = -0.179318 gap=   1.119 eV

 N_FOD =  0.920364
```
较高的 $N_{FOD}$ 已表明体系具有强 SEC。查看基于 $\rho^{FOD}(r)$ 的 Mulliken 约化轨道电荷（见 {ref}`sec:spectroscopyproperties.pop.mulliken`），可初步判断热电子在分子中的位置。第一个碳原子的输出如下：

```orca
------------------------------------------
FOD BASED MULLIKEN REDUCED ORBITAL CHARGES
------------------------------------------
  0 C s       :     0.006371  s :     0.006371
      pz      :     0.016375  p :     0.030785
      px      :     0.009893
      py      :     0.004516
      dz2     :     0.004248  d :     0.010308
      dxz     :     0.000254
      dyz     :     0.004855
      dx2y2   :     0.000860
      dxy     :     0.000091
      f0      :     0.000006  f :     0.000378
      f+1     :     0.000014
      f-1     :     0.000309
      f+2     :     0.000002
      f-2     :     0.000006
      f+3     :     0.000010
      f-3     :     0.000032
```

若需要其他布居分析结果，可查看 Löwdin 分析（{ref}`sec:spectroscopyproperties.pop.loewdin`）。该分析默认启用，使用计算得到的总 SCF 密度；在有限电子温度下也是如此。

*对*苯炔的 $\rho^{FOD}$ 图清楚显示，该态（$^1A_g$）的 FOD 显著且相当离域，表明要对该分子进行可靠的计算研究，需要采用多参考方法。

(fig:pbenzyne_fod)=
:::{figure} ../../images/pbenzyne_fod.*
:width: 50%

$p$-苯炔 $^1A_g$ 基态的 FOD 图。等值面取 $\sigma=0.005$ e/Bohr$^{3}$，计算水平为 TPSS/def2-TZVP（T = 5000 K），黄色表示 FOD。
:::
