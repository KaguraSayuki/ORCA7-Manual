(sec:spectroscopyproperties.fod)=
```{index} 分数占据数加权密度（FOD）
```
# 分数占据数加权密度（FOD）

对于具有显著静态电子相关（SEC）的体系，许多近似量子化学方法无法给出可靠结果，而事先判断体系是否具有显著 SEC 往往也很困难。已有的标量 SEC 诊断指标（如 $T_1$ 诊断）无法指出 SEC 位于分子的何处。此外，为了依据单一数值判断结果是否可靠，往往需要先进行成本很高的计算（如 CCSD）。对于具有强 SEC 的分子体系（如正在发生共价键断裂的体系、双自由基、开壳层过渡金属配合物），前线轨道间的能隙通常很小，因此电子波函数中有多个同等重要的行列式。Hansen 和 Grimme 提出的分数占据数加权密度（FOD）分析正是利用了这一特征。{cite}`hansen2015` FOD 分析基于 {ref}`有限温度 KS-DFT <sec:essentials.scf.leanscf.specialfeatures.finitetemp>`，其中 {ref}`分数占据数 <sec:essentials.scf.leanscf.specialfeatures.fracocc>` 由费米分布（“费米展宽”）确定。

$$
f_i=\frac{1}{e^{(\varepsilon_i-E_F)/kT_{el} }+1}
$$ (eqn:spectroscopyproperties.fod.fermi)

FOD 分析的核心量是分数占据数加权电子密度（$\rho^{FOD}$），它是位置矢量 $r$ 的实空间函数：

$$
\rho^{FOD}(r)=\sum_i^N (\delta_1-\delta_2f_i) |\varphi_i(r)|^2
$$ (eqn:spectroscopyproperties.fod.fod)

当能级低于 $E_F$ 时，$\delta_1$ 和 $\delta_2$ 均等于 1；高于 $E_F$ 时，二者分别为 0 和 $-1$。$f_i$ 表示分数占据数（$0 \leq f_i \leq 1$）。求和遍及通过自洽求解 KS-SCF 方程、使电子*自由能*最小化而得到的全部单粒子电子能级。

给定等值面值后即可绘制 $\rho^{FOD}(r)$（见 {ref}`sec:spectroscopyproperties.fod.plot`）。将 $\rho^{FOD}$ 对全空间积分，还可得到具有大小广延性的标量 $N_{FOD}$。它与其他标量 SEC 诊断指标相关性良好，可用于从整体上量化分子的 SEC 效应。因此，利用 FOD 分析和等值面图，可以经济而稳健地识别分子中的“热”电子（强相关电子），并为后续研究选择适当的近似量子化学方法。根据我们的经验，有以下几条判断准则：

- $\rho^{FOD}$ 不显著：使用（双）杂化泛函或 (DLPNO-)CCSD(T)（单参考电子结构）。
- $\rho^{FOD}$ 显著但较为局域：使用半局域 GGA 泛函，或 Fock 交换比例较低的杂化泛函，避免使用 HF 或 MP2（轻微多参考特征）。
- $\rho^{FOD}$ 显著*且*离域：使用多参考方法或有限温度 DFT（强多参考特征）。

:::{warning}
FOD 直观易用，但对多参考特征的判断并非 100% 可靠，仅宜用作初步指标。建议始终将 FOD 分析与更完善的多参考诊断方法结合使用。
:::

:::{tip}
由 $\rho^{FOD}(r)$ 得到的 Mulliken 约化轨道电荷（见 {ref}`sec:spectroscopyproperties.pop.mulliken`）可用于快速获取 FOD 图所提供的信息（参见 {ref}`sec:spectroscopyproperties.fod.example`）。
:::

(sec:spectroscopyproperties.fod.basicusage)=
## 基本用法

FOD 分析可高效而方便地判断体系中 SEC 的强弱及其空间分布，可通过简单输入关键词 `! FOD` 调用。

```orca
! FOD
```
程序将在默认的 TPSS/def2-TZVP（`TightSCF`）水平上进行分析，选择这一水平是因为其计算快速且稳健。除标准分析输出（参见 {ref}`sec:spectroscopyproperties.fod.example`）外，程序还将 $\rho^{FOD}$ 存入 `basename.scfp_fod` 文件，该文件收录于通用的 `basename.densities` 容器中（FOD 绘图见 {ref}`sec:spectroscopyproperties.fod.plot`）。

可通过简单输入和 `%scf` 块自定义 FOD 分析。

```orca
! B3LYP def2-TZVP TightSCF

%scf
 SmearTemp 9000
end
```

:::{important}
* $\rho^{FOD}$（以及 $N_{FOD}$）强烈依赖于轨道能隙，而能隙与非局域 Fock 交换的混入比例 $a_x$ 呈近似线性关系（参见 {ref}`杂化 DFT <sec:modelchemistries.dft.hybriddft>`）。为使不同泛函得到相近的 FOD 分析结果，最优电子温度 $T_{el}$ 与 $a_x$ 的关系采用如下经验函数：

    $$
    T_{el}=20000\, { \textup K} \times a_x +5000\, { \textup K}
    $$ (eqn:spectroscopyproperties.fod.basicusage.tel)

例如，TPSS（$a_x$ = 0）的 `SmearTemp` 应为 5000 K，B3LYP（$a_x$ = 20%）为 9000 K，PBE0（$a_x$ = 25%）为 10000 K，M06-2x（$a_x$ = 54%）为 15800 K。
:::

:::{admonition} 关于 FOD 的几点说明
:class: note
* FOD 分析对基组的依赖较弱（见原始文献 {cite}`hansen2015` 的补充资料）。
* 只要 `SmearTemp` $>$ 0 K，程序就会输出 FOD 分析结果，包括基于 $\rho^{FOD}$ 的 Mulliken 约化轨道电荷。
* 分数占据数情形下，$\hat{S}^2$ 的期望值没有定义，因此不予输出。
* FOD 分析还可帮助选择合适的活性空间，例如在 {ref}`CASSCF <sec:modelchemistries.casscf>` 计算中。
:::

(sec:spectroscopyproperties.fod.plot)=
## FOD 等值面图

分数占据数加权电子密度（$\rho^{FOD}$，见 {ref}`sec:spectroscopyproperties.fod`）可绘制为指定等值的三维等值面。经过广泛测试，默认等值定为 $\sigma=0.005$ e/Bohr$^{3}$。为便于比较不同体系，应保持该值不变（在难以判断时，也可用较小的等值 $\sigma=0.002$ e/Bohr$^{3}$ 作图比较）。FOD 在整个空间中严格为正。在简单情形下，其形状类似于轨道密度（如大多烯分子中的 $\pi$ 形状），或类似于轨道完全简并的理想“金属”的总电荷密度。

使用 [`orca_plot`](sec:utilities.plot) 工具程序，读取 `basename.densities` 容器中生成的 `basename.scfp_fod` 密度，即可像绘制电子密度一样绘制 $\rho^{FOD}$。

首先以交互模式调用 `orca_plot`：

```orca
orca_plot basename.gbw -i
```
界面随后列出各项绘图选项。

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

要查看 `basename.densities` 容器中所有可用的密度，可选择 `9 - List all available densities`。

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

绘制 FOD 图最通用的做法是创建 `.cube` 文件，然后使用 ChimeraX 或 Chemcraft 等外部程序可视化（参见 {ref}`图形用户界面 <sec:quickstartguide.gui>`）。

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
请注意，生成的 `.cube` 文件可能非常大。对于较大的分子，使用 `orca_plot` 生成文件可能相当耗时，特别是在绘制出版用高质量图像而采用细密网格（如 120 × 120 × 120）时。
:::

其他能够读取 ORCA 的 `basename.gbw` 文件和电子密度文件的程序，也可像绘制电子密度图一样，从 $\rho^{FOD}$ 生成 `*.cube` 文件。只需用 `basename.scfp_fod` 文件代替 `basename.scfp` 文件即可。

下图（{numref}`fig:spectroscopyproperties.fod.plot.nibdt`）给出了镍双（二硫烯）配合物的 FOD 图。该图由 ChimeraX 读取 `orca_plot` 生成的 `.cube` 文件绘制，清楚地显示出金属中心及其相邻配体上显著的 FOD。这与多项关于该配合物多参考特征的研究一致。

(fig:spectroscopyproperties.fod.plot.nibdt)=
:::{figure} ../../images/fod-nibdt.*
:width: 70%

NiBDT 配合物在 TPSS/def2-TZVP（T = 5000 K）水平下的 FOD 等值面（$\sigma=0.005$ e/Bohr$^{3}$，黄色）。
:::

更多采用相同设置生成的 FOD 图见原始文献及其补充资料。{cite}`hansen2015`

(sec:spectroscopyproperties.fod.example)=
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
较大的 $N_{FOD}$ 已提示存在强 SEC。查看基于 $\rho^{FOD}(r)$ 的 Mulliken 约化轨道电荷（见 {ref}`sec:spectroscopyproperties.pop.mulliken`），即可初步判断分子中热电子所在的位置。第一个碳原子的输出如下：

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

对苯炔的 $\rho^{FOD}$ 图清楚地显示其 FOD 显著且较为离域（$^1A_g$），表明要可靠地研究该分子，需要采用多参考方法。

(fig:spectroscopyproperties.fod.example.pbenzyne)=
:::{figure} ../../images/pbenzyne_fod.*
:width: 50%

$p$-苯炔（对苯炔）$^1A_g$ 基态在 TPSS/def2-TZVP（T = 5000 K）水平下的 FOD 等值面（$\sigma=0.005$ e/Bohr$^{3}$，黄色）。
:::


(sec:spectroscopyproperties.fod.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.24}\Y{0.76}
:::
(tab:spectroscopyproperties.fod.keywords.simple)=
:::{flat-table} FOD 分析的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明
* - `FOD`
  - 在默认的 TPSS/def2-TZVP（`TightSCF`）水平上进行 FOD 分析。
:::

:::{tabularcolumns} \Y{0.24}\Y{0.20}\Y{0.56}
:::
(tab:spectroscopyproperties.fod.keywords.scfblock)=
:::{flat-table} FOD 分析在 `%scf` 块中的输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `SmearTemp`
  - `9000`
  - 设置电子温度，单位为 K。适宜值取决于非局域 Fock 交换所占比例。只要 `SmearTemp` 大于 0 K，程序就会输出 FOD 分析结果。
:::