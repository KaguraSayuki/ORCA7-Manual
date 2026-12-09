```{index} GOAT
```

(sec:structurereactivity.GOAT)=
# GOAT：全局几何优化与系综生成器

从给定的初猜几何结构出发，如果目标是寻找**全局**极小点或其周围的构象系综，而非仅优化一个结构，可使用 ORCA 的全局优化算法（GOAT）{cite}`desouza2025goat`。该算法借鉴了 Wales 和 Doye 的盆地跳跃法 {cite}`walesglobal1997`、Goedecker 的极小点跳跃法 {cite}`goedeckerminima2004`、模拟退火和禁忌搜索。

基本思路是从势能面（PES）上的某一点（{numref}`fig:GOAT_PES` 中的红球）出发，先到达最近的局部极小点（蓝球），再沿随机方向“上坡”，直至越过势垒。随后找到新的极小点，并重复这一过程，即再次上坡后进行优化。经过若干次这样的 GOAT 迭代（上坡 + 下坡）后，若最近两次全局迭代之间未找到新的全局极小点……

(fig:GOAT_PES)=
:::{figure} ../../images/GOAT_PES.*

常规几何优化（上）与 GOAT 全局优化（下）的示意图。后者不仅能找到一个局部极小点，还能找到全局极小点及其周围的构象系综。
:::

在寻找全局极小点的过程中，程序沿途收集结构。因此最终得到的既有全局极小点，也有该分子的构象系综，即它**可能具有**的各个构象及其相对能量。这些结果还可用于后续计算 Boltzmann 平均光谱和性质。

这一思路与 Grimme 教授课题组的 CREST {cite}`prachtautomated2020` 类似，但无需进行元动力学模拟，所需的梯度计算次数因而大幅减少。因此，GOAT 既适用于 XTB 和力场等速度很快的方法，也可直接与 DFT 或 ORCA 中的其他方法配合使用。

对任意未知函数，并没有一种能从第一性原理直接确定其全局极小点的普适方法；随机方法是搜索这类极小点最有效的办法。代价是随机选择需要大量几何优化，这里的优化次数约为原子数的 $100\times$。好在这些优化可以高效并行，甚至可跨节点运行，并可将这一数目降至原子数的 $3\times$ 以下（见下文）。

(sec:structurereactivity.GOAT.histidine)=
## GOAT 简单用例：组氨酸

以氨基酸组氨酸为例：

(fig:GOAT_his)=
:::{figure} ../../images/GOAT_his.*
:width: 50%
组氨酸分子。
:::

单看 Lewis 结构很难想到，在 XTB 势能面上，相对于全局极小点 3 kcal/mol 的能量范围内竟有至少 20 个构象。可用以下输入寻找它们：

```orcainput
!XTB GOAT #XTB version 6.4.0

* xyz 0 1
N         -0.13033       -0.28496       -0.67901
C          1.30551       -0.36383       -0.41824
C          1.51611       -1.04435        0.94169
O          0.58926       -1.43597        1.64771
C          1.97932        1.02323       -0.44331
H          2.41593        1.27074        0.53237
H          1.24598        1.81337       -0.65132
C          3.04894        1.09545       -1.48009
N          2.77779        1.01389       -2.82650
C          3.97051        1.07618       -3.48654
H          4.04071        1.01588       -4.56429
N          4.97724        1.21154       -2.65295
C          4.41545        1.24248       -1.40412
H          5.02774        1.35929       -0.51882
H          1.85722        0.88822       -3.24287
H         -0.75420       -0.54264        0.08211
H          1.72153       -1.03742       -1.17913
H         -0.47113        0.20468       -1.50142
O          2.79298       -1.20515        1.35271
H          3.59528       -0.86615        0.74156
*
```

调用全局优化器只需使用 `!GOAT`，用法与 `!OPT` 相同。各选项可照常在 `%GOAT` 块中设置。它可与 ORCA 中的任何其他方法配合使用，但由于需要执行大量几何优化，应选用速度快的方法。这里使用 `GFN2`（或 `!XTB`）。接下来的过程如下：

1.  先进行常规几何优化，找到离输入结构最近的极小点。

2.  利用所得信息计算所需的 GOAT 迭代次数，将其分配给 `NWorkers` 个工作进程（默认 8 个）。

3.  每个工作进程（`Worker`）使用各自的参数，执行一定次数的几何优化。

4.  待本轮全局循环中的所有工作进程完成后，汇总数据并开始下一轮。全局循环数至少达到输出中“Minimum global steps”指定的次数。

5.  当相邻两轮全局迭代的差异可忽略时，程序停止搜索，汇总结果，输出系综能量，并将所有结构写入文件。

(sec:structurereactivity.GOAT.output)=
## 解读输出

常规几何优化结束后，输出如下：

```orca
Global parameters
-----------------
GOAT version                               ... default
Minimum global steps                       ... 3
Number of base workers                     ... 4
Split workers by                           ... 2
Final number of workers                    ... 8
Number of available CPUs                   ... 16
Parameter list (worker : temperature)      ...  0 : 2903.97,  1 : 1451.98,
                                                2 :  725.99,  3 :  363.00,
                                                4 : 2903.97,  5 : 1451.98,
                                                6 :  725.99,  7 :  363.00
GradComp (mean : sigma)                    ... 1.00 : 0.50
Number of atoms                            ... 20
Number of fragments                        ... 1
Flexibility parameter                      ... 0.45
Optimizations per global step              ... 160
Optimizations per worker                   ... 20


Filtering criteria
------------------
RMSD                                       ... 0.125 Angs (atom. pos.)
EnDiff                                     ... 0.100 kcal/mol
RotConst                                   ... 1.00-2.50 %
Maximum Conf. Energy                       ... 6.000 kcal/mol

Thermodynamics
--------------
Ensemble temperature                       ... 298.15 K
Degeneracy of conformers                   ... 1
*No rotamers will be included in Gconf
```

输出开头列出基本信息。这里最重要的是有 8 个工作进程，但只有 1 个 CPU，因此各工作进程只能依次运行。要加快计算，可用 `!PAL8` 等方式增加 CPU 数，使工作进程并行运行，速度可提高至原来的 8 倍。GOAT 也支持跨节点运行，可通过 `%PAL` 指定任意数量的处理器。最后输出用于区分构象异构体和旋转异构体的筛选判据。

默认筛选判据与 CREST 完全相同：结合原子位置的均方根偏差（RMSD）和转动常数，并考虑转动常数的各向异性。对于 [`GOAT-EXPLORE`](sec:structurereactivity.GOAT.explore)，默认的 RMSD 度量改用距离矩阵的本征值，因为它们不受平动、转动和原子排序的影响，而这类计算中的原子排序经常变化。

随后算法开始运行：

```orca
------------------------------------------------------------------------------
Iter  MinTemp     MaxEn       GradComp    NOpt   NProcs    Output
------------------------------------------------------------------------------
0     2903.97     60.00    1.00 : 0.50      20        2    HIS.goat.0.0.out
1     1451.98     60.00    1.00 : 0.50      20        2    HIS.goat.0.1.out
2      725.99     60.00    1.00 : 0.50      20        2    HIS.goat.0.2.out
3      363.00     60.00    1.00 : 0.50      20        2    HIS.goat.0.3.out
4     2903.97     60.00    1.00 : 0.50      20        2    HIS.goat.0.4.out
5     1451.98     60.00    1.00 : 0.50      20        2    HIS.goat.0.5.out
6      725.99     60.00    1.00 : 0.50      20        2    HIS.goat.0.6.out
7      363.00     60.00    1.00 : 0.50      20        2    HIS.goat.0.7.out

                              GOAT Global Iter 1
                 Iter    Min En       Sconf       Gconf
                         Hartree      cal/(molK)  kcal/mol
                 =========================================

                    1    -34.346656   4.432       -0.551
	
0     2903.97     60.00    1.00 : 0.50      20        2    HIS.goat.0.0.out
1     1451.98     60.00    1.00 : 0.50      20        2    HIS.goat.0.1.out
2      725.99     60.00    1.00 : 0.50      20        2    HIS.goat.0.2.out
3      363.00     60.00    1.00 : 0.50      20        2    HIS.goat.0.3.out
4     2903.97     60.00    1.00 : 0.50      20        2    HIS.goat.0.4.out
5     1451.98     60.00    1.00 : 0.50      20        2    HIS.goat.0.5.out
6      725.99     60.00    1.00 : 0.50      20        2    HIS.goat.0.6.out
7      363.00     60.00    1.00 : 0.50      20        2    HIS.goat.0.7.out
                     
                             GOAT Global Iter 2
                 Iter    Min En       Sconf       Gconf
                         Hartree      cal/(molK)  kcal/mol
                 =========================================
                 
                    1    -34.346656   4.432       -0.551
                    2    -34.346656   4.528       -0.559
	
0     2903.97     60.00    1.00 : 0.50      20        2    HIS.goat.0.0.out
1     1451.98     60.00    1.00 : 0.50      20        2    HIS.goat.0.1.out
2      725.99     60.00    1.00 : 0.50      20        2    HIS.goat.0.2.out
3      363.00     60.00    1.00 : 0.50      20        2    HIS.goat.0.3.out
4     2903.97     60.00    1.00 : 0.50      20        2    HIS.goat.0.4.out
5     1451.98     60.00    1.00 : 0.50      20        2    HIS.goat.0.5.out
6      725.99     60.00    1.00 : 0.50      20        2    HIS.goat.0.6.out
7      363.00     60.00    1.00 : 0.50      20        2    HIS.goat.0.7.out
	
                             GOAT Global Iter 3
                 Iter    Min En       Sconf       Gconf
                         Hartree      cal/(molK)  kcal/mol
                 =========================================
                    
                    1    -34.346656   4.432       -0.551
                    2    -34.346656   4.528       -0.559
                    3    -34.346656   4.541       -0.560
                 
	                              Global minimum found!
	                  Writing structure to HIS.globalminimum.xyz
```

表头列出所用温度、上坡步允许的最大能量、梯度反射系数的最大值、每个工作进程执行的优化次数、各进程所用的处理器数和各自的输出文件名。

输出文件按 `BaseName.goat.globaliteration.workernumber.out` 命名。默认在运行结束后删除这些文件；若要保留，可在 `%GOAT` 中设置 `KEEPWORKERDATA TRUE`。

每轮全局迭代都会输出迄今找到的最低能量、构象熵 $S_{\rm conf}$ 和构象 Gibbs 自由能 $G_{\rm conf}$。由于**此处不计旋转异构体**，熵只根据各构象的能量计算，其收敛情况可作为判断所得系综完整程度的线索。

(sec:structurereactivity.GOAT.finalensemble)=
## 最终系综

本例在第一轮全局循环后就已找到全局极小点，E = -34.346656 Hartree。但按照默认设置，程序仍会至少运行 3 轮。这么快就找到全局极小点，是因为本例分子较小；其他体系未必如此，必要时会进行更多轮循环。

随后输出系综各构象的最终相对能量，并写出 `BaseName.finalensemble.xyz` 文件：

```orca
                # Final ensemble info #
                Conformer     Energy     Degen.   % total   % cumul.
                              (kcal/mol)
                ------------------------------------------------------
                        0     0.000          1      37.96      37.96
                        1     0.503          1      16.25      54.20
                        2     0.914          1       8.11      62.32
                        3     1.159          1       5.37      67.68
                        4     1.297          1       4.25      71.94
                        5     1.320          1       4.09      76.03
                                           (...)
                       41     5.180          1       0.01      99.98
                       42     5.199          1       0.01      99.99
                       43     5.491          1       0.00      99.99
                       44     5.547          1       0.00      99.99
                       45     5.861          1       0.00     100.00

Conformers below 3 kcal/mol: 22
Lowest energy conformer    : -34.346656 Eh
Sconf at 298.15 K          :  4.54 cal/(molK)
Gconf at 298.15 K          : -0.56 kcal/mol

Writing final ensemble to HIS.finalensemble.xyz
```

下面给出能量最低的四个构象：

(fig:GOAT_his_ensemble)=
:::{figure} ../../images/GOAT_his_ensemble.*
:width: 70%

在 XTB 势能面上找到的组氨酸能量最低的四个构象。
:::

使用 `GOAT` 时，ORCA 优化器的 `EnforceStrictConvergence` 选项总是设为 `TRUE`。建议采用此设置，以确保系综中不同分子使用相同的判据。设置 `%GEOM EnforceStrictConvergence FALSE END` 可关闭此选项。

常规优化阈值通常已足够，但也可使用 `!TIGHTOPT` 以确保系综中所有结构都充分收敛，尤其是在使用 `GOAT-EXPLORE` 时。

(sec:structurereactivity.GOAT.entropy)=
## GOAT-ENTROPY：通过熵最大化提高系综的完整性

如需尽可能完整地获得系综，可改用 `!GOAT-ENTROPY` 关键词。此时除搜索全局极小点直至能量收敛外，还要求 $\Delta S_{\rm conf}$ 收敛至低于 0.1 cal/(molK) 才会停止，相当于最大化构象熵。该阈值可以调整，见下文关键词表。

这一要求促使算法在找到全局极小点的同时，尽量找全其周围的构象。温度和 $\Delta S_{\rm conf}$ 的阈值都可通过下文列出的专用关键词修改。提高温度会使 $\Delta S_{\rm conf}$ 对高能构象区域的变化更加敏感，因而有助于进一步提高搜索的完整性。

具体来说，构象熵、焓与 Gibbs 自由能按以下关系计算：

$$S_{\rm conf} = R\left[\ln \sum g'_ie^{-E_i\beta} + \frac{\sum g'_i(E_i\beta)e^{-E_i\beta} }{\sum g'_i e^{-E_i\beta} }\right]$$

$$\bigl[H(T) - H(0)\bigr]_{\rm conf} = RT\frac{\sum g_i(E_i\beta)e^{-E_i\beta} }{\sum g_i e^{-E_i\beta} }$$

其中，$\beta = \frac{1}{k_BT}$，$g_i$ 为构象异构体 $i$ 的“简并度”，即其旋转异构体数。这是处理简并态的正确方法 {cite}`pracht_entropy_2021`。与上述文献唯一的区别是，此处 $g'_i$ 恒为 1，且不为“几何对映异构体”另设因子。

(sec:structurereactivity.GOAT.sconf)=
## 关于 $\Delta S_{\rm conf}$ 的进一步说明

需要注意，默认情况下，$\Delta S_{\rm conf}$ **不同于采用默认设置运行 CREST 得到的结果**。CREST 将旋转异构体简并度计入熵，而此处将该简并度取为 1，原因如下：

1.  在假定旋转异构体不可区分的前提下，仅取 1 有理论依据。详见 Grimme 的文献 {cite}`pracht_entropy_2021`。

2.  某些体系的旋转异构体很多。例如，对于含 3 个叔丁基的分子，每个构象至少对应（$27^3$）19683 个旋转异构体，算法实际上无法将它们全部找出。

3.  调用 `GOAT-ENTROPY` 时，最大化的是**不同构象**的熵，而非包含旋转异构体在内的整个系综的熵。这样可以使搜索尽可能广泛地覆盖不同构象。

得到最终系综后，如果已知每个构象异构体对应的旋转异构体数（假定该数目恒定，如*叔*丁基的情形），就可以重新指定这一数值：用 `READENSEMBLE "ensemble.xyz"` 读入系综，再用 `CONFDEGEN` 设置简并度。在上例中应设置 `CONFDEGEN 19683`，即可得到该系综所需的 $\Delta G_{\rm conf}$。

(sec:structurereactivity.GOAT.entropy.rot)=
### 自动寻找旋转异构体

如需自动搜索旋转异构体并确定其简并度，可设置 `CONFDEGEN AUTO`。这些旋转异构体会保留在系综中，不再被筛除；完整系综保存于以 `.confrot.xyz` 结尾的文件。

另一种做法考虑到算法可能只对部分构象找全了旋转异构体，可将所有构象的简并度统一设为目前找到的最大值（`CONFDEGEN AUTOMAX`）。例如，一个含有一个叔丁基和一个甲基的体系，每个构象有 81 个旋转异构体。GOAT 很难对每个构象都找到全部 81 个，但只要对其中一个找全，其他构象也都将采用相同的数目。

应注意，不同构象有时具有不同数目的旋转异构体（例如癸烷或长烷基链），此时应谨慎处理。

(sec:structurereactivity.GOAT.explore)=
## GOAT-EXPLORE：寻找原子团簇的全局极小点或进行无拓扑约束的势能面搜索

若要寻找团簇的最低能量构象，或希望完全解除初始拓扑约束，可改用 `!GOAT-EXPLORE`。在搜索过程中，原有的键都有可能断裂，以便寻找给定原子集合的最低能量结构；该集合既可以是纳米颗粒，也可以是有机分子。

例如，从随机聚集的一组金原子出发，在 GFN1 势能面上寻找 Au$_8$ 纳米颗粒的极小点：

```orcainput
!XTB1 GOAT-EXPLORE PAL16 #XTB version 6.4.0

%GOAT NWORKERS 16 END

* xyz 0 1
Au        -1.39858        2.62611       -0.79278
Au        -2.50552       -0.07122        0.67538
Au        -0.52174       -2.57892       -0.02415
Au         0.78881        0.39733        0.21816
Au         1.21116        1.90621       -2.64617
Au        -1.19205       -0.30099       -2.30429
Au        -0.33808       -1.07129        2.90822
Au        -0.85565        2.15342        2.41956
*
```

为使算法有效，每个工作进程必须完成一定的最少优化次数。在极端情况下，若每个工作进程只做一次优化，搜索几乎不会有任何进展。常规 GOAT 的最少优化次数为 `max(N, 15)`，[`GOAT-EXPLORE`](sec:structurereactivity.GOAT.explore) 和 [`GOAT-REACT`](sec:structurereactivity.GOAT.react)（见下文）的最少优化次数为 `max(3N, 45)`，其中 N 为原子数。无拓扑约束的搜索具有更多自由度，因此计算量更大。

当每个工作进程的优化次数取到这一下限时，输出表头末尾会显示以下信息：

```orca
GOAT version                               ... explore
Minimum global steps                       ... 3
Number of base workers                     ... 4
Split workers by                           ... 4
Final number of workers                    ... 16
Number of available CPUs                   ... 1
Parameter list (worker : temperature)      ...  0 : 2903.97,  1 : 1451.98, 
                                                2 :  725.99,  3 :  363.00, 
                                                4 : 2903.97,  5 : 1451.98, 
                                                6 :  725.99,  7 :  363.00, 
                                                8 : 2903.97,  9 : 1451.98, 
                                                10 :  725.99, 11 :  363.00, 
                                                12 : 2903.97, 13 : 1451.98, 
                                                14 :  725.99, 15 :  363.00 
GradComp (mean : sigma)                    ... 1.00 : 0.50
Number of atoms                            ... 8
Number of fragments                        ... 1
Flexibility parameter                      ... 1.00
Optimizations per global step              ... 528
Optimizations per worker                   ... 66
*Reached the minimum optimizations per worker [fmax(3 * NAtoms, 45)]!
```

找到的全局极小点是具有 $D_{4h}$ 对称性的平面结构，与文献中采用其他 DFT 方法得到的 Au$_8$ 团簇结构相同 {cite}`assadollahzadehsystematic2009`：

(fig:GOAT_au8)=
:::{figure} ../../images/GOAT_au8.*
:width: 50%

GFN1-xTB 势能面上 Au$_8$ 团簇的最低能量构象。
:::

(sec:structurereactivity.GOAT.react)=
## GOAT-REACT：自动探索反应路径的算法

GOAT 算法的另一种变体可自动探索反应，其实质是在反应物和产物共有的势能面上进行搜索。 

这一算法有许多不同的用法。先看一个简单的例子：乙烯与单重态氧的气相反应。

(fig:GOAT_react_o2)=
:::{figure} ../../images/GOAT_react_o2.png
:width: 50%
乙烯与单重态氧反应可能生成哪些产物？
:::

运行以下输入：

```orcainput
!XTB GOAT-REACT

* XYZ 0 1
C         -3.26482       -0.47497        0.33191
C         -2.16518        0.24269        0.35382
H         -4.23539       -0.01923        0.27823
H         -3.23979       -1.54754        0.37118
H         -2.19035        1.31540        0.31866
H         -1.19481       -0.21295        0.41157
O         -3.42426       -0.30941        2.30779
O         -2.17088        0.05188        2.32517
*
```

输出与常规 `GOAT-EXPLORE` 大致相同，有以下几点区别：

1. GOAT 允许跨越的势垒上限更高。
2. 默认跳过最初的几何优化。
3. `AUTOWALL` 设为 `TRUE`，即添加椭球形势壁，其三个半轴长度分别为分子在 x、y、z 方向上的最大尺寸加 5 Å。
   
另一个重要参数是最大拓扑差异（`MAXTOPODIFF`），默认值为 8，输出如下：

```orca
Global parameters
-----------------
  GOAT version                               ... react
  Max. topological diff.                     ... 8
  Minimum global steps                       ... 3
  Number of base workers                     ... 4 
```

`MAXTOPODIFF` 在这里至关重要。如果直接枚举反应物与产物之间所有可能的拓扑排列，即使像本例这样的简单体系也可能产生数量庞大的组合。

拓扑差异定义为相对于参考结构断裂的键数与新形成的键数之和。参考结构取自 GOAT 迭代中的第一次几何优化，即任何上坡步之前得到的结构。

此模式比常规搜索生成更多文件，其中最重要的是：

1. `Basename.products.xyz` 包含该反应的所有反应异构体（*reactomers*）及其全部构象。此文件通常很大。
2. `Basename.products.topodiff2.xyz` 只包含与参考结构的拓扑差异为 2 的结构，其他拓扑差异的文件依此类推。
3. `Basename.products.unique.xyz` 列出拓扑上**互不相同**的全部产物，每种产物只输出最低能量构象，不另列其余构象或旋转异构体。参考结构列在最前，其他结构的能量以相对于参考结构的能量差表示，单位为 kcal/mol。

以该反应为例，找到的部分产物如下：

(fig:GOAT_react_o2_products)=
:::{figure} ../../images/GOAT_react_o2_products.*
:width: 70%
GOAT-REACT 使用上述输入自动找到的部分产物。
:::

:::{Note}
单重态氧的反应性很高，本例甚至在第一次优化时就发生了环化，因此环化产物成为参考结构。
:::

:::{Important}
此处不推荐使用 GFN-FF 等力场，因为这类力场并非为描述断键而设计。
:::

(sec:structurereactivity.GOAT.diversity)=
## 探索几何结构的多样性：GOAT-DIVERSITY 选项

有时关注的是**结构**多样性，而非全局能量极小点附近的精确系综。例如，如果已知所用势能面对某体系的描述不够准确，可以先探索不同的几何结构，再在更高理论水平的势能面上优化这些结构。

为此可使用专用关键词 `!GOAT-DIVERSITY`，其作用如下：

1. 筛选不同构象时忽略能量差；

2. 将筛选所用的 RMSD 阈值从 0.125 Å 改为 0.5 Å；

3. 几何收敛判据采用 `SLOPPYOPT`，因为此处并不追求非常精确的能量；

4. 允许纳入相对能量高达 60 kcal/mol 的构象。

这样，最终系综根据结构之间约 0.5 Å 的 RMSD 筛选半径选取代表结构，筛选时不区分能量差。该距离可按常规方式设置：

```orca
%GOAT RMSD 1.5 END # RMSD here in angstroem
```

如果指定了 `!NORMALOPT` 或 `!TIGHTOPT` 等常规优化标志，这些设置将覆盖此处自动设置的 `SLOPPYOPT`。

(sec:structurereactivity.GOAT.coarse)=
## 使用 GOAT-COARSE 进行自动粗粒化

对于大型体系，还可将 GOAT 与 `RIGIDBODYOPT`（{numref}`sec:structurereactivity.optimization.rigidbody`）和[自动分片](#sec:essentialelements.fragmentation.inputfile)选项结合使用，以降低体系的维数。只需一个简单输入关键词 `!GOAT-COARSE` 即可控制此功能。请注意，该选项**不会**自行定义片段，片段须由用户指定。

例如，可在自己的片段库中将苯基、异丙基、环己烷、叔丁基等定义为片段。使用 `GOAT-COARSE` 后，这些片段只能作为刚体转动和平动。也可以将多肽按各个氨基酸残基分片。具体划分方式可按体系选择。

对 GOAT 这类算法而言，这相当于把苯基的 11 个原子视为 1 个原子。由于构象搜索的计算量呈指数增长，这样可大幅缩短实际耗时，实际加速可超过 10 倍。

:::{Note}
目前，对于使用快速哈密顿量（例如 xTB）或力场的大体系计算，内坐标变换所需的运算仍是限速步骤。后续 ORCA 版本将进一步处理这一问题。
:::

用户可以灵活定义片段。只要指定 `GOAT-COARSE` 标志，GOAT 就会相应调整搜索，显著提高速度。这实际上是 GOAT 的自动粗粒化版本。

(sec:structurereactivity.GOAT.generalobs)=
## 一般说明

(sec:structurereactivity.GOAT.freezes)=
### 上坡步骤中默认冻结的坐标

默认情况下，GOAT **仅在上坡阶段**冻结下列坐标：

1.  所有键长；

2.  同一环内涉及两个 sp2 原子的所有键角；

3.  围绕强键的所有二面角（d(B,C) \< [0.9 x（共价半径之和）]）。

此处仅对 C、N、O 粗略判定“sp2 原子”：三者的成键数分别小于 4、3、2。

冻结键长是为了避免因断键而改变拓扑。冻结上述键角和二面角则是为了避免跨越改变这些角度所需的极高势垒；实际情况下，除非条件十分特殊，这些角度几乎不会翻转。

使用 `GOAT-EXPLORE` 时，这些约束会自动解除。也可将各约束对应的关键词设为 `FALSE`。

### GOAT 的并行计算

与大多数 ORCA 作业不同，GOAT 将计算任务分配给多个工作进程，从而能有效利用大量核心。它也支持跨节点运行，可将工作进程分布到不同节点上。

启动 GOAT 前通常先进行一次常规优化。由于这一步**不会**因使用大量核心而受益，程序通过 `MAXCORESOPT` 将其核心数上限设为 32。随后 GOAT 会恢复使用所有分配的核心。此上限可在 `%GOAT` 块中设置，但不建议更改，因为更改后很可能只会使计算变慢。

### 使用技巧与补充说明

:::{Note}

- 只要能够提供梯度，ORCA 中的任何方法均可与 GOAT 配合使用，包括 DFT、QM/MM、ONIOM，以及破缺对称态和激发态计算等。

- DFT 的计算开销**远高于** XTB。完全可以用 R2SCAN-3C 运行 GOAT，但要准备使用较多核心，或等待数天。建议至少设置 `%PAL NPROCS 32 END`，使 8 个工作进程各获得 4 个核心。杂化 DFT 的开销更大；若使用 B3LYP，建议至少设置 `NPROCS 64`，并预留充足时间。这里进行的是全局搜索，计算代价不可忽略。

- 在许多情况下，可设置 `GFNUPHILL GFNFF`，让上坡步采用 GFN-FF 力场势能面。上坡的主要目的是使结构离开当前极小点，并不需要非常精确的势。这样只在实际优化时使用所选方法，可显著加快 GOAT。也可选择 GFN2XTB、GFN1XTB 或 GFN0XTB。
 
- 对于 `GOAT-EXPLORE` 或 `GOAT-REACT` 等需要断键的搜索，不能使用 `GFNUPHILL gfnff`，因为 GFN-FF 不允许断键。请选用 GFN2-xTB（`gfn2xtb`）、GFN1-xTB（`gfn1xtb`）或 GFN0-xTB（`gfn0xtb`）。

- 可随时查看 `Basename.goat.x.x.out` 文件以了解工作进程的运行情况。第一个数字是全局迭代编号，第二个是工作进程编号。这是标准 ORCA 输出，大部分图形界面程序都能打开；为节省空间，部分输出已被省略。

- GOAT 在流程开始时就自动启用片段检测，早于首次几何优化。它也会采用通过 `%frag` 块定义的片段。有关片段选择的详细说明，见[片段指定](#sec:essentialelements.fragmentation)一节。
        
- 默认**不冻结**酰胺键的手性，因此输入结构中酰胺键的顺式或反式构型可能改变。如需冻结该构型，请将 `FREEZEAMIDES` 设为 `TRUE`。
 
- 同样，环外双键也可能改变顺反构型。设置 `FREEZECISTRANS TRUE` 可冻结相应的二面角。
        
- 对于某些分子，可能需要限制特定原子的配位数，此时可使用 `MAXCOORDNUMBER`。

- GOAT 遵循 `%GEOM` 块中的几何设置，因此可按需使用各种约束来冻结其他类型的坐标。GOAT 也可与可用的任意偏置势和壁势结合使用（见 {numref}`sec:structurereactivity.optimization.biaspot`）。

- 如只需推动特定原子上坡，可用 `UPHILLATOMS` 指定原子列表。此时，{numref}`fig:GOAT_PES` 所示的上坡力仅作用于涉及这些原子的坐标，分子的其余部分只随之响应。这适用于较大体系的局部构象搜索。

- 默认纳入能量比全局极小值高出不超过 12.0 kcal/mol 的构象。可通过设置 `MAXEN` 更改此上限。

:::

(sec:structurereactivity.GOAT.options)=
## 关键词

GOAT 的简单输入关键词见 {numref}`tab:structurereactivity.goat.keywords.simple`；`%goat` 块的全部选项汇总于 {numref}`tab:structurereactivity.goat.keywords.block`。

:::{raw} latex
\begingroup
\footnotesize
:::

(tab:structurereactivity.goat.keywords.simple)=
:::{table} GOAT 算法的简单输入关键词
:class: footnotesize
| 关键词                         | 说明                                                             |
|:--------------------------------|:------------------------------------------------------------------------|
| `GOAT`                          | 执行默认的 [GOAT](sec:structurereactivity.GOAT) 计算              |
| `GOAT-ENTROPY`                  | 执行 [GOAT-ENTROPY](sec:structurereactivity.GOAT.entropy) 计算      |
| `GOAT-EXPLORE`                  | 执行 [GOAT-EXPLORE](sec:structurereactivity.GOAT.explore) 计算      |
| `GOAT-REACT`                    | 执行 [GOAT-REACT](sec:structurereactivity.GOAT.react) 计算          |
| `GOAT-DIVERSITY`                | 执行 [GOAT-DIVERSITY](sec:structurereactivity.GOAT.diversity) 计算  |
| `GOAT-COARSE`                   | 执行 [GOAT-COARSE](sec:structurereactivity.GOAT.coarse) 计算        |
:::

:::{raw} latex
\endgroup
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.6}
:::

(tab:structurereactivity.goat.keywords.block)=
:::{flat-table} GOAT 算法的 `%goat` 块输入关键词
:class: footnotesize
* - 关键词
  - 选项
  - 说明
* - `MAXITER`
  - `128`
  - 自行指定每个工作进程中 GOAT 几何优化的最大迭代次数。
* - `MAXOPTITER`
  - `256`
  - 每次 GOAT 迭代中的最大几何优化次数。
* - `SKIPINITIALOPT`
  - `true`
  - 是否跳过初始优化（默认为 FALSE）。
* - `RANDOMSEED`
  - `true`
  - 设为 false 可使 GOAT 按确定性方式运行。由于数值差异可能影响几何优化过程，在某些情况下结果未必完全可重复。
* - `READENSEMBLE`
  - `"name.xyz"`
  - 指定待读取的系综文件。注释行应采用 GOAT 生成的“Energy (float)”格式。程序只重新应用筛选判据，不执行其他操作。
* - `AUTOWALL`
  - `true`
  - 自动在结构周围构建椭球形壁势（向外扩展 5 Å，默认为 false）。
* - `TEMPLIST`
  - `3000, 2000, 750, 500`
  - 温度列表，单位为 K；列表长度决定基本工作进程数。除非了解其影响，否则不建议更改。
* - `MAXCORESOPT`
  - `32`
  - 首次优化所用的最大核心数。
* - `PRINTINTERNALS`
  - `true`
  - 是否在工作进程输出中打印全部内坐标。默认为 false；关闭此项可显著减小输出文件。

* - *工作进程选项：*
  - 
  - 
* - `NWORKERS`
  - `auto`
  - 指定工作进程数（默认为 auto）。auto 表示自动选择合适的分配，也可指定 4（温度数）的任意倍数。
* - `MAXITERMULT`
  - `3`
  - 指定每个工作进程几何优化次数的倍数，可迅速增大 MAXITER。
* - `MINGLOBALITER`
  - `3`
  - 作业所需的最少全局迭代次数。
* - `MAXGLOBALITER`
  - `12`
  - 全局迭代次数上限。默认为 100。
* - `KEEPWORKERDATA`
  - `false`
  - 设为 true 可保留工作进程的输出（数据量可能很大）。
* - `WORKERRANDOMSTART`
  - `true`
  - 第一轮循环结束后，各工作进程从上一轮所得、相对能量不超过 3 kcal/mol 的结构中随机选取起点，而非都从最低能量结构出发。至少有一个工作进程从最低能量结构出发（默认为 true）。

* - *上坡步骤：*
  - 
  - 
* - `UPHILLATOMS`
  - `{0:2 5 14:29} end`
  - 若指定列表，则仅推动列出的原子上坡，其余原子仅作相应调整。
* - `GFNUPHILL`
  - `gfnff`
  - 是否仅在上坡步骤中使用 GFN-FF（`gfnff`）？也可选用 GFN2-xTB（`gfn2xtb`）、GFN1-xTB（`gfn1xtb`）或 GFN0-xTB（`gfn0xtb`）。
* - `MAXENPERATOM`
  - `4`
  - 上坡步允许跨越的最大势垒高度，以每个原子的 kcal/mol 数表示。默认每个原子为 `3` kcal/mol。

* - *过滤与筛选：*
  - 
  - 
* - `ALIGN`
  - `false`
  - 将所有最终构象与最低能量构象对齐。
* - `ENDIFF`
  - `0.1`
  - 区分构象所需的最小能量差，单位为 kcal/mol。
* - `MAXEN`
  - `6.0`
  - 纳入系综的构象所允许的最大相对能量，单位为 kcal/mol。默认为 6 kcal/mol。
* - `RMSD`
  - `0.125`
  - 区分构象所需的最小 RMSD，单位为 Å。
* - `ROTCONSTDIFF`
  - `0.01`
  - 转动常数允许的最大差异，以百分比表示。
* - `RMSDMETRIC`
  - `eigenvalue`
  - 是否用距离矩阵的本征值计算 RMSD。常规搜索默认采用 RMSD，GOAT-EXPLORE 默认采用 eigenvalue。
* - `BONDFACTOR`
  - `1.2`
  - 判定化学键时对共价半径之和施加的乘数。

* - *GOAT-ENTROPY:*
  - 
  - 
* - `MAXENTROPY`
  - `false`
  - 将构象自由能 Gconf 的变化加入收敛判据（默认为 false）。
* - `CONFTEMP`
  - `298.15`
  - 计算自由能所用的温度，单位为 K。
* - `MINDELS`
  - `0.1`
  - 判断收敛时比较的相邻两轮迭代熵差阈值，单位为 cal/(molK)。
* - `CONFDEGEN`
  - `2`, `auto`, `automax`
  - 指定各构象的简并度。auto 表示根据 RMSD 自动确定；automax 同样自动确定，但对所有构象统一采用找到的最大值。

* - *自由拓扑：*
  - 
  - 
* - `FREEHETEROATOMS`
  - `false`
  - 解除 H、C 以外所有原子的拓扑约束。
* - `FREENONHATOMS`
  - `false`
  - 解除所有非氢原子的拓扑约束。
* - `FREEFRAGMENTS`
  - `false`
  - 解除片段间的拓扑约束，即在搜索过程中允许片段间成键和断键，同时保留同一片段内的键。
* - `TOPOBREAK`
  - `{1 5 6 13} end`
  - 指定拓扑连接*允许*发生变化的原子列表。

* - *冻结选项（除非确有需要，否则不建议更改！）：*
  - 
  - 
* - `FREEZEBONDS`
  - `false`
  - 在上坡步冻结键长（默认为 true）。
* - `FREEZEANGLES`
  - `false`
  - 在上坡步冻结 sp2 键角和二面角（默认为 true）。
* - `FREEZECISTRANS`
  - `false`
  - 固定环外双键的顺反构型（默认为 false）。
* - `FREEZEAMIDES`
  - `false`
  - 固定酰胺键的顺反构型（默认为 false）。
* - `MAXCOORDNUMBER`
  - `10, 4, 11, 6`
  - 用“原子编号，配位数”列表指定相应原子的最大配位数，配位关系采用距离判据确定。本例将原子 10 的最大配位数设为 4，将原子 11 的最大配位数设为 6，其余原子沿用默认值。

* - *GOAT-REACT:*
  - 
  - 
* - `MAXTOPODIFF`
  - `8`
  - 允许的最大拓扑差异。拓扑差异等于断键数与成键数之和，按 ORCA 的常规距离判据 [1.3 *（共价半径之和）] 判断成键。
:::

:::{raw} latex
\endgroup
:::
