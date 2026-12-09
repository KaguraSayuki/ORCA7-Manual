(sec:utilities.plots)=
# 轨道图与密度图

ORCA 支持两种图形输出：二维等值线图和三维等值面图。可绘制的量包括原子轨道、分子轨道、自然轨道、总电子密度和总自旋密度。绘图由 `%plots` 块控制。

(sec:utilities.plots.contour)=
## 等值线图

下列变量控制等值线图的绘制：

```orca
%plots
  #*** the vectors defining the cut plane
  v1 0, 0, 0  # pointer to the origin
  v2 1, 0, 0  # first direction
  v3 0, 1, 0  # second direction
  #*** alternative to defining vectors. Use atom coordinates
  at1 0 # first atom defining v1
  at2 2 # second atom defining v2
  at3 4 # third atom defining v3
  #*** resolution of the contour
  dim1  45   # resolution in v2-direction
  dim2  45   # resolution in v3-direction
  #*** minimum and maximum values along v2 and v3
  min1  -7.0 # min value along v2 in bohr
  max1   7.0 # min value along v2 in bohr
  min2  -7.0 # min value along v3 in bohr
  max2   7.0 # max value along v3 in bohr
  #***
  UseCol   true   # Use color in the plot (blue=positive,
                  # red=negative)
  Skeleton true   # Draw Skeleton of the molecule of those
                  # atoms that are in or close to the cut
                  # plane
  Atoms    true   # Draw the atoms that are in the plane as
                  # circles
  NCont    200    # Number of contour levels.
  ICont    0      # Draw NCont equally space contours
           1      # Start with 1/NCont and the double the 
                  # value for each additional contour
  #*** the format of the output file
  Format   Origin   # straight ascii files
           HPGL     # plotter language files 
  #*** the quantities to plot
  MO("MyOrbital-15xy.plt",15,0);  # orbital to plot
  v3= 0, 0, 1                     # change cut plane
  MO("MyOrbital-16xz.plt",16,0);  # orbital to plot
  ElDens("MyElDens.plt");         # Electron density
  SpinDens("MySpinDens");         # Spin density
end
```

(fig:738)=
```{figure} ../../images/738.*
```

所用输入如下：\
`v1 = 0, 0, 0; v2 = 1, 0, 0; v3 = 0, 1, 0; min1= -8; max1= 8; min2= -8; max2= 8; dim1= 50; dim2=50; Format = HPGL; NCont = 200; Icont = 1; Skeleton= true; Atoms = true; MO("Test-DFT-H2CO+-MO7xy.plt",7,1);`

说明：

-   命令 `MO("MyOrbital-15xy.plt",15,0);` 中，`MO` 表示绘制分子轨道，"`MyOrbital-15xy.plt`" 是待生成的文件名，`15` 是待绘轨道的编号（注意，轨道从 0 开始编号！），`0` 是该轨道所属算符的编号。RHF（或 RKS）计算只有一个算符，编号为 0。UHF（或 UKS）计算有两个算符，自旋向上轨道属于算符 0，自旋向下轨道属于算符 1。ROHF 计算可能有多个算符，但最终所有轨道都归入同一组向量，因此在 ROHF 中算符编号始终 $=$0。

-   `ELDENS`（绘制总电子密度）和 `SPINDENS`（绘制总自旋密度）的用法与 `MO` 类似，但无需指定分子轨道或算符。

-   要选择后 HF 方法的密度，可在 `ELDENS` 和 `SPINDENS` 关键词后加上相应方法的后缀。若已有 MDCI 密度，便可用 `ELDENSMDCI` / `SPINDENSMDCI` 绘制。`ELDENSMP2RE` 和 `SPINDENSMP2RE` 使用 MP2 弛豫密度，`ELDENSMP2UR` 和 `SPINDENSMP2UR` 使用 MP2 非弛豫密度。可用 `ELDENSOO` 或 `SPINDENSOO` 指定 OO-RI-MP2 密度。同样，可用 `ELDENSAUTOCIRE` 和 `SPINDENSAUTOCIRE` 绘制 AutoCI 弛豫密度，用 `ELDENSAUTOCIUR` 和 `SPINDENSAUTOCIUR` 绘制其非弛豫密度。

-   若已有 UHF 波函数的自然轨道，可用 `UNO` 绘制。由于 UHF 自然轨道只有一组，此命令不能指定算符。类似地，可用 `UCO` 绘制 UHF 对应轨道。

-   若程序找不到绘图模块（提示“Bad command or filename”），请尝试在 `%method` 块中设置 `ProgPlot="orca_plot.exe"`，或显式指定其路径。

-   定义截面的向量 `v2` 和 `v3` 必须正交归一。程序会相对于 `v2` 对 `v3` 作 Schmidt 正交归一化。若希望避免程序调整向量，请确保输入向量已相互正交。

-   可以用 `at1`、`at2` 和 `at3` 代替 `v1`、`v2` 和 `v3`。例如，此时 `v1` 取原子 `at1` 的坐标。也可以混合定义，例如显式给出 `v2`，同时通过 `at3` 定义 `v3`。`at1`、`at2` 和 `at3` 取值为 -1 表示不使用相应原子。有时用原子定义截面更方便。

-   变量可多次赋值。每条绘图命令（`MO`、`ELDENS` 或 `SPINDENS`）都会保存执行到该处时变量的当前值。因此，每条绘图命令之后都可更改格式或取向，供下一幅图使用。

-   `Origin` 格式生成简单的 ASCII 文件，包含 x、y 和 z 值，可直接读入惯用的等值线绘图程序，也可自行编写小程序读取文件并转换为更合适的格式。

-   我通常用 Windows 版 Word 打开 `HPGL` 文件，效果不错。双击图形即可修改线宽等属性。有些图形程序无法处理 ORCA 生成的 HPGL 代码，原因我也不清楚。如果您熟悉 HPGL 并有建议，欢迎告诉我。

(sec:utilities.plots.surface)=
## 等值面图

(sec:utilities.plots.surface.general)=
### 一般说明

例如，可通过 Leif Laaksonen 的 ***gOpenMol*** 程序接口生成等值面图。该程序可从网上免费获取，支持多种平台，操作简便，绘图质量高，也易于与其他程序对接[^winprob]。感谢 Leif 提供这个程序！

相应的 `[PLOTS]` 部分如下：

```orca
%output
  XYZFile  true
end

%plots
  dim1  45   # resolution in x-direction
  dim2  45   # resolution in y-direction
  dim3  45   # resolution in z-direction
  min1  -7.0 # x-min value in bohr
  max1   7.0 # x-min value in bohr
  min2  -7.0 # y-min value in bohr
  max2   7.0 # y-max value in bohr
  min3  -7.0 # z-min value in bohr
  max3   7.0 # z-max value in bohr
  Format  gOpenMol_bin        # binary *.plt file
          gOpenMol_ascii      # ascii *.plt file
          Gaussian_Cube       # Gaussian-cube format 
                              # (an ASCII file)
  MO("MyOrbital-15.plt",15,0);  # orbital to plot
  MO("MyOrbital-16.plt",16,0);  # orbital to plot
  UNO("MyUNO-48.plt",48);       # UHF-NO to plot
  ElDens("MyElDens.plt");       # Electron density
  SpinDens("MySpinDens.plt");   # Spin density
end
```

:::{note}
-   手动输入绘图立方体的尺寸确实不太方便。若保持默认设置，即 `min1 = max1 = min2 = max2 = min3 = max3=0`，程序会尝试自行确定合适的尺寸。它会找出各坐标的最小值和最大值，再将每一维的范围扩大 7 bohr，以尽可能涵盖波函数的全部尾部。
:::

有时需要先查看输出文件，再决定绘制哪些轨道。这时也可用如下命令启动 `orca_plot` 的简易交互模式：

```orca
orca_plot  MyGBWFile.gbw  -i
```

交互模式提供该程序的部分功能，可能已经足以绘制所需的图。除 GBW 文件外，还可在 GBW 文件名的位置输入自然轨道文件（通常为 `*.uno`）、对应轨道文件（通常为 `*.uco`）或定域轨道文件（通常为 `*.loc`）。进入交互程序后，在“Enter type of plot”处输入“1”，即可查看针对当前计算文件（MyGBWFile.gbw）的绘图功能列表：

```orca
-----------------------------------------------------------------------
Plot-Type is presently: 1
-----------------------------------------------------------------------
Searching for Ground State Electron or Spin Densities:              ...
-----------------------------------------------------------------------
     1 -   molecular orbitals                          
     2 -   (scf) electron density                              ......  (scfp                     )  => AVAILABLE
     3 -   (scf) spin density                                  ......  (scfr                     )  => AVAILABLE
     4 -   natural orbitals                               
     5 -   corresponding orbitals                         
     6 -   atomic orbitals                                
     7 -   mdci electron density                               ......  (mdcip                    )  - NOT AVAILABLE
     8 -   mdci spin density                                   ......  (mdcir                    )  - NOT AVAILABLE
     9 -   OO-RI-MP2 density                                   ......  (pmp2re                   )  - NOT AVAILABLE
    10 -   OO-RI-MP2 spin density                              ......  (pmp2ur                   )  - NOT AVAILABLE
    11 -   MP2 relaxed density                                 ......  (pmp2re                   )  - NOT AVAILABLE
    12 -   MP2 unrelaxed density                               ......  (pmp2ur                   )  - NOT AVAILABLE
    13 -   MP2 relaxed spin density                            ......  (rmp2re                   )  - NOT AVAILABLE
    14 -   MP2 unrelaxed spin density                          ......  (rmp2ur                   )  - NOT AVAILABLE
    15 -   LED dispersion interaction density                  ......  (ded21                    )  - NOT AVAILABLE
    16 -   Atom pair density                           
    17 -   Shielding Tensors                           
    18 -   Polarisability Tensor                       
    19 -   AutoCI relaxed density                              ......  (autocipre                )  - NOT AVAILABLE
    20 -   AutoCI unrelaxed density                            ......  (autocipur                )  - NOT AVAILABLE
    21 -   AutoCI relaxed spin density                         ......  (autocirre                )  - NOT AVAILABLE
    22 -   AutoCI unrelaxed spin density                       ......  (autocirur                )  - NOT AVAILABLE
-----------------------------------------------------------------------
Searching for State or Transition State AO Electron Densities:      ...
-----------------------------------------------------------------------
    23 -   CIS unrelaxed transition AO density                 ......  (Tdens-CIS                )  - NOT AVAILABLE
    24 -   ROCIS unrelaxed transition AO density               ......  (Tdens-ROCIS              )  - NOT AVAILABLE
    25 -   CAS unrelaxed transition AO density                 ......  (Tdens-CAS                )  - NOT AVAILABLE
    26 -   ICE unrelaxed transition AO density                 ......  (Tdens-ICE                )  - NOT AVAILABLE
    27 -   MRCI unrelaxed transition AO density                ......  (Tdens-MRCI               )  - NOT AVAILABLE
    28 -   LFT unrelaxed transition AO density                 ......  (Tdens-LFT                )  - NOT AVAILABLE
-----------------------------------------------------------------------
Searching for State or Transition State MO Electron Densities:      ...
-----------------------------------------------------------------------
    29 -   CIS unrelaxed transition MO density                 ......  (Tdens-CISMO              )  - NOT AVAILABLE
    30 -   ROCIS unrelaxed transition MO density               ......  (Tdens-ROCISMO            )  - NOT AVAILABLE
    31 -   CAS unrelaxed transition MO density                 ......  (Tdens-CASMO              )  - NOT AVAILABLE
    32 -   ICE unrelaxed transition MO density                 ......  (Tdens-ICEMO              )  - NOT AVAILABLE
    33 -   MRCI unrelaxed transition MO density                ......  (Tdens-MRCIMO             )  - NOT AVAILABLE
    34 -   LFT unrelaxed transition MO density                 ......  (Tdens-LFTMO              )  - NOT AVAILABLE
-----------------------------------------------------------------------
Searching for State or Transition State QDPT AO Electron Densities: ...
-----------------------------------------------------------------------
    35 -   CAS QDPT unrelaxed transition AO density            ......  (Tdens-CASQDSOC           )  - NOT AVAILABLE
    36 -   DCDCAS QDPT unrelaxed transition AO density         ......  (Tdens-CASDCDQDSOC        )  - NOT AVAILABLE
    37 -   CAS CUSTOM E QDPT unrelaxed transition AO density   ......  (Tdens-CASCUSTOMEQDSOC    )  - NOT AVAILABLE
    38 -   NEVPT2 QDPT unrelaxed transition AO density         ......  (Tdens-CASPTQDSOC         )  - NOT AVAILABLE
    39 -   QDNEVPT2 QDPT unrelaxed transition AO density       ......  (Tdens-CASQDPTQDSOC       )  - NOT AVAILABLE
    40 -   MRCI QDPT unrelaxed transition AO density           ......  (Tdens-MRCIQDSOC          )  - NOT AVAILABLE
    41 -   ROCIS QDPT unrelaxed transition AO density          ......  (Tdens-ROCISQDSOC         )  - NOT AVAILABLE
    42 -   LFT QDPT unrelaxed transition AO density            ......  (Tdens-LFTQDSOC           )  - NOT AVAILABLE
```

(fig:741)=
```{figure} ../../images/741.*

用 RI-BP/VDZP 方法计算得到的 H$_{2}$CO 的 $\pi^{\ast}$ 轨道。
```

:::{seealso}
分数占据数加权密度（FOD）的可视化见 {numref}`sec:spectroscopyproperties.fod.plot`。
:::

(sec:utilities.plots.surface.gopenmol)=
### gOpenMol 接口

使用 gOpenMol 绘制这些图的简要步骤如下：

-   首先保存分子几何结构。在 `[OUTPUT]` 块中设置 `XYZFile=true`（也可直接使用 `! XYZFile`），即可生成包含分子几何结构的纯 ASCII 文件。

-   生成绘图文件后，启动 ***gOpenMol*** 并选择 ***File-Import-Coords***。在对话框中选择 *XYZ* 格式和相应文件，然后依次点击 ***apply*** 和 ***dismiss***。此时图形窗口中应显示分子。

-   选择 ***View-Atom type*** 可更改分子的显示外观。

-   选择 ***Colour-Background*** 可更改背景颜色。

-   完成以上步骤后，选择 ***Plot-Contour***，点击 ***Browse*** 按钮选取相应文件，再点击 ***Import File*** 读入文件。注意，只有 `gOpenMol_bin` 格式的文件可直接读入。若选用 `gOpenMol_ascii`，须先在 ***Run-Pltfile (conversion)*** 下使用 ***gOpenMol*** 的文件转换工具生成二进制 plt 文件。

-   读入 plt 文件后，选择适当的等值面数值（轨道的正、负瓣各用一个值），并通过数值右侧的 ***Colour(n)*** 为其选择颜色。点击 ***Details*** 可选择实体或网格等显示方式。

-   图形调整满意后，可通过 ***File-Hardcopy*** 生成适合发表的 PostScript 图或位图，导入文字处理或图形软件。

(sec:utilities.plots.surface.molekel)=
### Molekel 接口

Molekel（<http://ugovaretto.github.io/molekel/>）也是一款美观易用的图形工具，推荐与 ORCA 配合使用。您甚至可能觉得它比 gOpenMol 更易于使用，不过这取决于个人喜好。使用 Molekel 绘图的步骤如下：

-   按照上文的方法，用 ORCA 生成 Gaussian-Cube 文件，也可同时生成 XYZ 文件。

-   启动 Molekel，点击鼠标右键打开 **Load** 菜单。

-   选择 **xyz** 格式以载入坐标。

-   再次点击鼠标右键，选择 **Surface** 菜单。

-   选择“Gaussian Cube”格式，点击 **Load Surface**。

-   若要显示轨道或自旋密度，点击 **Both Signs**。

-   在 **Cutoff** 框中选择适当的等值面数值。

-   点击 **Create Surface** 即可！

-   可在 **Color** 菜单（也可通过右键打开）中调整颜色，在主菜单中调整分子的显示选项。默认设置保存在启动文件中，可按个人喜好修改。详情见 Molekel 手册，其中还介绍了许多其他实用功能。

[^winprob]: 有用户报告该程序在 Windows 平台上存在一些问题。显示设置似乎以“true color 32 bit”优于“high 16 bit”。感谢 Thomas Brunold！


与查看分子轨道系数相比，通过三维图形观察分子轨道、自然轨道、电子密度和自旋密度通常更为直观，详见 {ref}`sec:utilities.plots`。ORCA 可通过多种方式生成所需文件，再用 `gOpenMol`、`Molekel` 等可视化软件打开。[^molekel] 下面以分子轨道为例简要介绍。

要用 `gOpenMol` 显示分子轨道，可用 `orca_plot` 工具从 `gbw` 文件生成 `gOpenMol_bin` 格式的轨道 `plt` 文件，也可在输入文件中设置 `%plots` 块，让 ORCA 在计算时直接生成：

```orcainput
! HF def2-SVP XYZFile

%plots Format gOpenMol_bin
       MO("CO-4.plt",4,0);
       MO("CO-8.plt",8,0);
       end
	   
*xyz 0 1
 C  0  0  0
 O  0  0  1.13
*
```

此输入文件中的命令 `MO("CO-4.plt",4,0);` 对算符 0 的 4 号分子轨道求值，并将结果存入“CO-4.plt”文件。对于 RHF 和 ROHF，应始终使用算符 0。对于 UHF，算符 0 和 1 分别对应自旋向上和自旋向下轨道。

用 `gOpenMol` 打开生成的 `plt` 文件（详见 {ref}`sec:utilities.plots.surface`），即可看到教科书中常见的 CO 分子的 $\pi$ 和 $\pi^{\ast}$ 分子轨道，如图 {numref}`fig:629` 所示。

(fig:629)=
:::{subfigure} AB
:subcaptions: below
:class-grid: outline

![(a) ](../../images/629.*)
![(b) ](../../images/630.*)

通过 `ORCA` 与 `gOpenMol` 的接口得到的 CO 分子轨道：(a) $\pi$，(b) $\pi^\ast$。
:::

若指定 `gOpenMol_ascii` 文件格式，可能需要使用 gOpenMol 的转换工具或其他工具，将这种人可读的文件转换为机器可读的 `gOpenMol_bin` 格式。

要使用 `Molekel` 接口，需要生成 `Cube` 或 `Gaussian_Cube` 格式的 ASCII 文件。这类 ASCII 文件可跨平台传输。可在 `%plots` 块中如下指定 `Cube` 格式：

```orcainput
! HF def2-SVP XYZFile
 
%plots Format Cube
       MO("CO-4.cube",4,0);
       MO("CO-8.cube",8,0);
       end

*xyz 0 1
 C  0  0  0
 O  0  0  1.13
*
```

要显示 `*.cube` 文件中的分子轨道，启动 `Molekel`，点击鼠标右键载入 `*.xyz` 文件、`*.cube` 文件或两者。也可进入等值面菜单，选择“gaussian-cube”格式并载入等值面。绘制轨道时，点击“both signs”按钮，在“cutoff”栏选择等值面数值，再点击“create surface”。可按需调整配色和其他绘图细节。最后，使用 `Molekel` 的“snapshot”功能生成图像文件。图 {numref}`fig:631` 展示了用 `Molekel` 绘制的图 {numref}`fig:629`。

(fig:631)=
:::{subfigure} AB
:subcaptions: below
:class-grid: outline

![(a) ](../../images/631.*)
![(b) ](../../images/632.*)

通过 `ORCA` 与 `Molekel` 的接口得到的 CO 分子轨道：(a) $\pi$，(b) $\pi^\ast$。
:::

其他一些免费软件，如 `UCSF CHIMERA`，同样可以读取 `Gaussian_Cube` 文件并生成高质量图形。

在某些情况下，用定域分子轨道显示电子结构很有帮助。由于占据轨道之间的幺正变换不改变总波函数，对正则 SCF 轨道施加此类变换也不会改变 SCF 波函数的物理内涵。定域轨道更接近化学家惯用的轨道图像。采用 Pipek-Mezey 布居定域化方案很容易计算定域轨道。例如，下面的作业复现了 Pipek 和 Mezey 在原论文中对 N$_{2}$O$_{4}$ 分子所做的计算。

```orcainput
! HF STO-3G Bohrs

%loc 
     LocMet  PipekMezey # localization method. Choices:
                            # PipekMezey (=PM)
                            # FosterBoys (=FB)
     T_Core  -1000      # cutoff for core orbitals
     Tol     1e-8       # conv. Tolerance (default=1e-6)
     MaxIter 20         # max. no of iterations (def. 128)
     end

*xyz 0 1
 N    0.000000   -1.653532   0.000000
 N    0.000000    1.653532   0.000000
 O   -2.050381   -2.530377   0.000000
 O    2.050381   -2.530377   0.000000
 O   -2.050381    2.530377   0.000000
 O    2.050381    2.530377   0.000000
*
```
从该作业的输出文件可见，定域分子轨道包括六个类内层轨道（每个 N 和每个 O 各一个）、每个氧原子上两个不同的孤对电子轨道、每条 N-O 键各一个 $\sigma$ 成键轨道和一个 $\pi$ 成键轨道，以及一个 N-N $\sigma$ 成键轨道。这与该分子的主要共振式一致。计算目录中还会生成一个扩展名为 `.loc` 的文件。与标准 `gbw` 文件一样，可用它提取绘图所需的数据文件，也可将它用作其他计算的输入。注意，定域轨道没有明确定义的轨道能量。如将其用作其他计算的输入，请在 `%scf` 块中使用 `GuessMode=CMatrix`。

[^molekel]: `Molekel` 开发者请用户按以下格式引用该程序，敬请遵循：

    MOLEKEL 4.2, P. Flukiger, H.P. Lüthi, S. Portmann, J. Weber, Swiss
    Center for Scientific Computing, Manno (Switzerland), 2000-2006.

    S. Portmann, H.P.Łüthi. MOLEKEL: An Interactive Molecular Graphics
    Tool. CHIMIA (2000), [54]{.underline}, 766-770. 本手册撰写时，该程序似乎由 Ugo Varetto 维护。
