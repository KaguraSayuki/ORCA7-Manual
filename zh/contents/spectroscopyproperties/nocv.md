(sec:spectroscopyproperties.nocv)=
```{index} NOCV, EDA
```
# 扩展过渡态法与化学价自然轨道法（ETS-NOCV/EDA-NOCV）

:::{Note}
ORCA 5.0 引入的 EDA-NOCV 实现 {cite}`cardenas2025` 会自动完成所需的片段计算。早期需要分别对各片段进行单点计算的流程已弃用。
:::

在 ORCA 中，可以利用 EDA-NOCV 框架分析化学键 {cite}`cardenas2025`。该框架将扩展过渡态（ETS）能量分解法与化学价自然轨道（NOCV）相结合，用于分析成键过程中的电子密度重排 {cite}`nocv2009`。
ETS 方法将与成键有关的能量分为四项：

$$
\Delta E_\text{int}=\Delta E_\text{elstat}+ \Delta E_\text{Pauli} +\Delta E_\text{orb} + \Delta E_\text{disp}
$$ (eqn:spectroscopyproperties.nocv.ets)

相互作用能以分别计算的各分子片段为参照，各片段的几何结构取其在加合物中的构型。在能量分解分析（EDA）中，先将各片段的冻结密度组合成前分子，再使电子弛豫至加合物的最终密度。静电项描述各片段冻结电荷分布之间的经典相互作用。Pauli 项包含施加反对称性约束引起的能量变化以及随之而来的交换相关贡献。

$$
\Delta E_{Pauli}=\Delta \tilde{E}_{Pauli}+\Delta E^{0}_{XC}
$$ (eqn:spectroscopyproperties.nocv.pauli)

需要注意，EDA/ETS 分解结果中以 `Pauli Energy` 报告的数值对应于 $\tilde{E}_{Pauli}$。

ETS 分解的第三项对应于一个分子片段的占据轨道与另一片段的未占据轨道之间相互作用的能量。因此，这一项与成键时的电子密度变化有关，具体而言，对应于电子密度从前分子密度弛豫至最终分子密度的过程。

最后一项表示色散对相互作用的贡献。在采用半经典校正（如 Grimme 的 D4 校正）或非局域校正（如 NL 和 SCNL）时会出现这一项。这些校正可用于局域泛函、杂化泛函和双杂化泛函，详见 {ref}`sec:modelchemistries.dispersioncorrections`。

为更细致地研究色散贡献，还可以采用 London 色散能的原子分解方法 {cite}`regni2025ADLD`（[ADLD](sec:spectroscopyproperties.led.ad.ld)）。可以对片段和加合物的 [DFT-D](sec:modelchemistries.dispersioncorrections) 校正都进行这种分解，从而逐个原子考察色散贡献的变化。

EDA-NOCV 方法将轨道相互作用项分解为各轨道对的贡献。这些轨道通过对差密度矩阵进行对角化得到，该矩阵为分子的密度矩阵与由互不相互作用的分子片段构成的“超分子”的密度矩阵之差。

$$
\Delta E_{orb}=\sum_{k=1}^{N/2} \Delta E_{k}^{orb}
$$ (eqn:spectroscopyproperties.nocv.orbital)

(sec:spectroscopyproperties.nocv.running)=
## 运行 EDA-NOCV 分析

:::{Note}
目前的 EDA-NOCV 实现支持用平均场方法进行开壳层和闭壳层计算。
:::

进行 EDA-NOCV 分析需要指定以下三项：

1. **计算类型**：确定整体计算框架，包括分析采用限制性还是非限制性平均场方法。
2. **各片段采用的方法**：分别为每个片段选择基组、交换相关泛函或其他理论方法。通常，各片段应与加合物采用同一理论水平。
3. **各片段所包含的原子**：指明分子体系中每个原子的片段归属，以便 ORCA 据此划分分子。

用简单输入关键词 `!EDA` 启动 EDA-NOCV 分析。以下输入文件用于分析乙烷分子中两个碳原子之间的化学键。新实现允许将两个甲基作为分子片段，并使它们的未成对电子具有相反的自旋。

```orcainput
#
# Example of an EDA-NOCV calculation for the CH3-CH3 system with triplet fragments
#

!BP86 TZVP EDA        # EDA keyword

%eda                  # EDA block                       
  Frag1 "BP86 TZVP"   # Method for fragment 1 
  Frag2 "BP86 TZVP"   # Method for fragment 2
  Frag1_C 0           # Charge of fragment 1
  Frag1_M 2           # Multiplicity of fragment 1
  Frag1_FS True       # Flip spin option for fragment 1
  Frag2_C 0           # Charge of fragment 2
  Frag2_M 2           # Multiplicity of fragment 2
  Orbital_Approx 1    # Method used for calculating the Orbital Energy
end

*xyz 0 1                                            
 C  0.019664  -0.034069   0.009101
 H  0.039672  -0.069395   1.109620
 H  1.063205  -0.065727  -0.341092
 H -0.474230  -0.953693  -0.341621
 C -0.703210   1.217999  -0.497874
 H -0.723753   1.252869  -1.598316
 H -1.746567   1.250049  -0.147169
 H -0.208833   2.137544  -0.147653
*

%Frag              # Fragment assignment using %frag block
  Definition
    1 {0:3} end
    2 {4:7} end
  end
end
```


EDA-NOCV 计算的所有参数都可以在 `%eda` 块中指定。各片段的计算方法可以用关键词指定，也可以通过文件传入。采用第一种方式时，分别用 `Frag1` 和 `Frag2` 设置片段 1 和片段 2，在引号内写入各片段的理论水平、基组及其他关键词选项。通常各片段与整个分子采用相同的理论水平，也可以分别指定不同的理论水平。

:::{Caution}
分子片段所用的基组必须与完整分子中相应部分的基组一致。各片段可以使用不同基组，但在完整分子计算中也必须通过 `%basis` 块为相应的原子或片段指定这些基组。例如：

```orca
!B3LYP EDA

%basis
  FragBasis 1 "TZVP"
  FragBasis 2 "def2-SVP"
end

%eda
  Frag1 "B3LYP TZVP"
  Frag2 "B3LYP def2-SVP"
end
.
.
.

```

:::


若片段计算需要其他参数，可使用 `Frag1_MethodFile` 和 `Frag2_MethodFile` 关键词，通过单独的文件传入。

```orca
%eda
  Frag1_MethodFile "Method.txt"
  Frag2_MethodFile "Method.txt"
end
```

当仅靠简单关键词无法完整指定方法、必须使用方法输入块时，尤其应采用这种方式。例如，在 C-PCM 等隐式溶剂化方法中指定程序未预设的溶剂时，方法文件可写为：

```orca
BP86 TZVP

%cpcm                 # CPCM block
  Epsilon 80          # Dielectric constant
  refrac  1.0         # Refractive index
end
```

:::{Note}
指定片段方法时无需加“!”。无论是在 `%eda` 块中使用 `Frag1` 和 `Frag2`，还是通过 `Frag1_MethodFile` 和 `Frag2_MethodFile` 提供方法文件，都是如此。
:::


:::{Caution}
片段计算不会自动继承为加合物指定的大多数设置。使用 `Frag1_MethodFile` 和 `Frag2_MethodFile` 时，必须在相应的方法文件中明确指定片段所需的电子结构方法、基组、数值积分网格、SCF 收敛设置、色散校正、隐式溶剂化模型及其他方法专用选项。

只有并行和内存设置（`%pal` 和 `%maxcore`）会自动传递给片段计算，片段方法文件中不应再包含这些设置。

为使 EDA-NOCV 分解具有明确的物理意义，除非有意选用不同的片段参考态，否则片段的设置应与加合物一致。
:::

当前实现支持带电片段和开壳层片段。必须用 `Frag1_C` 和 `Frag2_C` 指定各片段的电荷。类似地，可以用 `Frag1_M` 和 `Frag2_M` 指定各片段的自旋多重度。若未另行指定，默认各片段均为中性闭壳层。各片段的电荷之和必须等于分子的总电荷。


新实现还允许指定其中一个片段内未成对电子的自旋方向。例如，研究 CH$_3$-CH$_3$ 体系时，早期的 ORCA 实现只能使用带电闭壳层片段 CH$_3^{+1}$ 和 CH$_3^{-1}$。现在可以将中性开壳层甲基作为片段。ORCA 默认将开壳层体系的未成对电子视为自旋向上电子，可用 `Frag1_FS` 和 `Frag2_FS` 改变这一设置，从而减小两个甲基片段之间的 Pauli 排斥。

可以使用 `%Frag` 块定义分子片段，也可以在各原子旁用括号注明所属片段的编号：1 表示第一个片段，2 表示第二个片段。

```orcainput
#
# Example of an EDA-NOCV calculation for Li-NH3 bonding
#

!BP86 TZVP EDA  

%eda
  Frag1 "BP86 TZVP"
  Frag2 "BP86 TZVP"
  Frag1_M 1
  Frag1_C 1
end

*xyz 1 1
Li(1)     -0.212072      1.951867      0.003088
N (2)     -0.424027     -0.022414     -0.010889
H (2)     -0.914047     -0.381589     -0.841562
H (2)     -0.958117     -0.388240      0.789150
H (2)      0.468043     -0.535155      0.011083
* 
```

注意，使用 `%Frag` 块时，原子编号从 0 开始。例如，前面的 Li$^+$-NH$_3$ 输入也可以按以下方式指定片段：

```orca
%frag            # Fragment assignment using frag block
  Definition
    1 {0} end
    2 {1:4} end
  end
end
```
:::{Note}
另一个关键词 `Orbital_Approx` 控制 EDA-NOCV 分析中轨道相互作用项的计算方式。

- **原始方法**
  在最初的 EDA-NOCV 论文 {cite}`nocv2009` 中，采用**中点求积公式**计算加合物与前分子的能量差，从而得到轨道相互作用项。

- **当前的 ORCA 实现**
  ORCA 还提供了更高阶的数值近似，包括 **Simpson 求积公式**和 **Boole 求积公式**。

- **默认设置**
  默认使用 **Simpson 求积公式**。对于大多数体系，该公式能较好地兼顾精度与计算效率。

- **特殊情况**
  当前分子与最终分子的电子密度相差很大时，**Boole 求积公式**可能更合适，但需要额外计算 Fock 算符，计算量更大。每多计算一个 Fock 算符，开销大致相当于一次 SCF 迭代。

- **`Orbital_Approx` 的可选值**
  - `0`：中点求积公式（很少使用）
  - `1`：Simpson 求积公式（**默认值**，适用于大多数计算）
  - `2`：Boole 求积公式（在难处理的情形下更准确，但计算开销较大）
:::

(sec:spectroscopyproperties.nocv.output)=
## EDA-NOCV 输出文件

EDA-NOCV 的输出分为两部分。第一部分为 ETS 能量分解分析，列出各个 ETS 能量分项，以 Hartree 和 kcal/mol 两种单位表示。如果计算采用了色散校正，还会输出分子的色散校正能与各片段色散校正能之和的差值。下面是上一节 Li$^+$-NH$_3$ 输入对应的 EDA-NOCV 结果：

```orca
--------------------------------------------------------------------------------
                         Energy Decomposition Analysis
--------------------------------------------------------------------------------
     Energy Term                      Hartree         Kcal/mol
--------------------------------------------------------------------------------
     Bond Energy                   -0.0606951779       -38.09
     Orbital Energy                -0.0181138301       -11.37
     Electrostatic Energy          -0.0698943902       -43.86
     Pauli Energy                   0.0311314946        19.54
     Delta E^0(XC)                 -0.0038170134        -2.40
     Delta Dispersion               0.0000000000         0.00 

```

第二部分按 NOCV 对分解轨道相互作用能。程序列出每对 NOCV 对应的正、负本征值，并以 kcal/mol 给出每对轨道的能量贡献。各项贡献还进一步分为动能和势能两部分。所有轨道贡献之和必须等于能量分解部分给出的轨道相互作用总能。

```orca
--------------------------------------------------------------------------------
                                NOCV analysis                                   
--------------------------------------------------------------------------------
  negative eigen.    positive eigen.    DE_k          DT_k        DV_k
         (e)                (e)      (Kcal/mol)   (Kcal/mol)   (Kcal/mol)
--------------------------------------------------------------------------------
    -0.1972432025      0.1972432025     -7.50      -104.45        96.96 
    -0.0804518243      0.0804518243     -1.84        37.57       -39.41 
    -0.0804301830      0.0804301830     -1.84        37.56       -39.40 
    -0.0193872139      0.0193872139     -0.16         7.73        -7.89 
    -0.0062264967      0.0062264967     -0.03       -14.21        14.19 
    -0.0006108673      0.0006108673     -0.00         1.68        -1.68 

                             Sum_k:    -11.37       -34.13        22.76 


```

若体系或所用分子片段为开壳层，NOCV 部分将分为两组，分别列出自旋向上（Alpha）和自旋向下（Beta）的 NOCV 对。能量分解部分的格式不变。下面是上一节以 CH$_3\cdot$ 和 CH$_3\cdot$ 为片段的输入所得到的 EDA-NOCV 结果：

```orca
--------------------------------------------------------------------------------
                         Energy Decomposition Analysis
--------------------------------------------------------------------------------
     Energy Term                      Hartree         Kcal/mol
--------------------------------------------------------------------------------
     Bond Energy                   -0.1776418532      -111.47
     Orbital Energy                -0.2616245160      -164.17
     Electrostatic Energy          -0.2105241711      -132.11
     Pauli Energy                   0.4120105303       258.54
     Delta E^0(XC)                 -0.1174259863       -73.69
     Delta Dispersion               0.0000000000         0.00 


--------------------------------------------------------------------------------
                             NOCV analysis  Alpha                                  
--------------------------------------------------------------------------------
  negative eigen.    positive eigen.    DE_k          DT_k        DV_k
         (e)                (e)      (Kcal/mol)   (Kcal/mol)   (Kcal/mol)
--------------------------------------------------------------------------------
    -0.4750327845      0.4750327845    -75.83      -124.63        48.80 
    -0.0599933854      0.0599933854     -1.69         8.51       -10.19 
    -0.0599917403      0.0599917403     -1.69         8.51       -10.20 
    -0.0510118074      0.0510118074     -0.85       -32.69        31.84 
    -0.0510053349      0.0510053349     -0.85       -32.68        31.83 
    -0.0412188369      0.0412188369     -0.92         9.08       -10.00 
    -0.0252608236      0.0252608236     -0.28       -19.31        19.04 
    -0.0006887548      0.0006887548     -0.00        -6.18         6.18 
    -0.0003325354      0.0003325354      0.00         4.22        -4.21 

                       Sum_k Alpha:    -82.09      -185.17       103.09 

--------------------------------------------------------------------------------
                             NOCV analysis  Beta                                  
--------------------------------------------------------------------------------
  negative eigen.    positive eigen.    DE_k          DT_k        DV_k
         (e)                (e)      (Kcal/mol)   (Kcal/mol)   (Kcal/mol)
--------------------------------------------------------------------------------
    -0.4750299362      0.4750299362    -75.83      -124.66        48.84 
    -0.0599969082      0.0599969082     -1.69         8.47       -10.16 
    -0.0599919936      0.0599919936     -1.69         8.50       -10.18 
    -0.0510107218      0.0510107218     -0.85       -32.65        31.80 
    -0.0510066746      0.0510066746     -0.85       -32.66        31.82 
    -0.0412230078      0.0412230078     -0.92         9.10       -10.01 
    -0.0252605237      0.0252605237     -0.28       -19.31        19.04 
    -0.0006887767      0.0006887767     -0.00        -6.19         6.18 
    -0.0003325489      0.0003325489      0.00         4.21        -4.21 

                       Sum_k  Beta:    -82.09      -185.20       103.11 
```

NOCV 轨道还会保存到名为 `BaseName.NOCV.gbw` 的文件中，可用 Molden 或 Avogadro 等常规可视化程序查看。

(sec:spectroscopyproperties.nocv.visualization)=
## 使用 `orca_plot` 显示形变密度的各项贡献

形变密度可写成各 NOCV 对贡献之和：

$$
\Delta \rho(r)=\sum_{k=1}^{n/2} v_k \left[ -\psi_{-k}^2 +\psi_{k}^2 \right]= \sum_{k=1}^{n/2} \Delta \rho_k(r)
$$ (eqn:spectroscopyproperties.nocv.deformationdensity)

ORCA 的新实现可以显示这些形变密度分量。它们保存在 EDA-NOCV 分析生成的密度容器中。使用 `orca_plot` 可将密度转换为常规可视化程序可读的格式。执行以下命令：


```orca
orca_plot GbwFilename -i
```

程序将列出用于生成相应文件的各项选项。

```orca
       1 - Enter type of plot
       2 - Enter no of orbital to plot
       3 - Enter operator of orbital (0=alpha,1=beta)
       4 - Enter number of grid intervals
       5 - Enter grid boundaries
       6 - Select output file format
       7 - Plot CIS/TD-DFT difference densities
       8 - Plot CIS/TD-DFT transition densities
       9 - Set AO(=1) vs MO(=0) to plot
      10 - List all available densities
      11 - Perform Density Algebraic Operations

      12 - Generate the plot
      13 - exit this program
```

选项 10 列出 EDA-NOCV 计算期间保存的所有密度。与各 NOCV 对对应的密度用 `BaseName.NOCV0_0.tmp` 表示，其中“BaseName”为输入文件的基本名，`.tmp` 扩展名前的数字表示形变密度分量的编号。程序保存前五个分量，因此编号从 0 到 4。对于开壳层计算，自旋向上和自旋向下两组各保存前五个分量，分别以 `.NOCV0` 和 `.NOCV1` 标记。可通过关键词 `NOCVPrint` 指定要保存的分量数，默认值为 `5`。

```orca
Index:                                                   Name of Density
------------------------------------------------------------------------
    0:                                                        BaseName.scfp
    1:                                                        BaseName.scfr
    2:                                                      BaseName.P0.tmp
    3:                                                      BaseName.P1.tmp
    4:                                                 BaseName.NOCV0_0.tmp
    5:                                                 BaseName.NOCV0_1.tmp
    6:                                                 BaseName.NOCV0_2.tmp
    7:                                                 BaseName.NOCV0_3.tmp
    8:                                                 BaseName.NOCV0_4.tmp
    9:                                                 BaseName.NOCV1_0.tmp
   10:                                                 BaseName.NOCV1_1.tmp
   11:                                                 BaseName.NOCV1_2.tmp
   12:                                                 BaseName.NOCV1_3.tmp
   13:                                                 BaseName.NOCV1_4.tmp
```

要生成图形，先在主菜单中选择 `1 - Enter type of plot`，随后出现以下子菜单：

```orca
     1 -   molecular orbitals
     2 -   (scf) electron density          ......  (scfp   )  => AVAILABLE
     3 -   (scf) spin density              ......  (scfr   )  => AVAILABLE
     4 -   natural orbitals
     .
     .
     .
```

在这里选择第二项 ` 2 -   (scf) electron density`。程序会询问是否使用密度 `BaseName.scfp`。由于它是总密度，此处应回答否。程序随后要求输入所选密度的名称。输入所关注的 NOCV 分量的名称即可，该名称可通过主菜单中的 `10 - List all available densities` 查到。

还可以通过主菜单中的 `6 - Select output file format` 选择输出文件格式，通过 `4 - Enter number of grid intervals` 设置网格。最后选择 `12 - Generate the plot` 生成绘图文件。{numref}`fig:spectroscopyproperties.nocv.visualization.nocvsdens` 给出了前四对 NOCV 对形变密度的贡献。

:::{Caution}
绘制形变密度时，应区分 `BaseName.gbw` 与 `BaseName.NOCV.gbw`。前者对应与 NOCV 相关的形变密度，后者包含 NOCV 轨道。
:::


(fig:spectroscopyproperties.nocv.visualization.nocvsdens)=
```{figure} ../../images/NOCVs_densities_Li_NH3.png
前四对 NOCV 对以下体系形变密度的贡献：Li$^+$-NH$_3$
```

(sec:spectroscopyproperties.nocv.degeneracy)=
## 基态简并片段的处理

当片段的基态电子组态简并时，为得到准确的 EDA-NOCV 分解结果，可能需要采取额外措施。对于简并片段，前分子与最终分子中部分占据的分子轨道可能取向不同，表现为 NOCV 分解得到整数本征值，且轨道相互作用能偏高。其原因是片段基态电子组态的简并导致从片段轨道构造前分子轨道时采用了不合适的轨道占据方式。

例如，在 C-O 体系中将 C 和 O 片段均取为三重态基态。此时 C 原子的电子组态为 $2s^22p^2$，O 原子为 $2s^22p^4$，两个片段各自的 2p 轨道均简并。成键时，两个片段按 {numref}`fig:spectroscopyproperties.nocv.degeneracy.coorbitals` 所示方式组合。因此，一个片段中容纳未成对电子的轨道应与另一个片段中的对应轨道匹配，即两个片段的部分占据轨道应有相同取向。

(fig:spectroscopyproperties.nocv.degeneracy.coorbitals)=
```{figure} ../../images/C-O_molecular_orbitals.png
CO 分子的分子轨道
```

在 C-O 体系中，必须使 C 原子的两个未成对电子分别占据 $2p^1_y$ 和 $2p^1_z$ 轨道，以便与 O 原子 $2p^1_y$ 和 $2p^1_z$ 轨道中的两个未成对电子分别配对。为此，需要交换 C 原子上第一个部分占据的 $2p^1_x$ 轨道和未占据的 $2p^0_z$ 轨道。先对需要调整的片段进行单点计算，再在该片段的方法文件中指定 `Moread` 关键词，用 `%moinp` 读入 `.gbw` 文件，将所得轨道用于 EDA-NOCV 分析中的 C 片段计算。然后用 `%scf` 块中的 `Rotate` 功能指定片段中要交换的分子轨道。

```orca
%scf
  Rotate
   { MO1, MO2, Angle }
   { MO1, MO2, Angle, Operator1, Operator2 }
   { MO1, MO2} # Shortcut to swap MO1 and MO2. Angle=90 degrees.
  end
end
```

其中 `MO1` 和 `MO2` 为待交换分子轨道的编号。详见[改变初猜分子轨道的顺序并打破初猜对称性](#sec:essentials.initialguess.changes)。

:::{Note}
分子轨道从零开始编号。
:::

以下输入从处于三重态基态的片段出发计算 C-O 体系。关键词 `Frag1_FS` 用于翻转 C 原子未成对电子的自旋。

```orca
!BP86 TZVPP EDA

%eda
  Frag1_MethodFile "Frag1.method"
  Frag2 "BP86 TZVPP"
  Frag1_M 3
  Frag1_FS True
  Frag2_M 3
end

*xyz 0 1
  C(1)           0.00000000000000      0.00000000000000      0.0
  O(2)           0.00000000000000      0.00000000000000      1.136
*
```

为获得正确的占据方式，需要交换 C 片段的分子轨道。以下是 C 片段的方法文件。在简单输入行中指定 `MoRead`，并用 `%moinp` 读入 `.gbw` 文件，其中保存了先前 C 原子单点计算的分子轨道。在 `Rotate` 子块中交换 $2p_x^1$ 和 $2p_z^0$ 轨道，对应的编号为 2 和 4（仅适用于本例）。这样，碳的 $p$ 轨道占据由 $2p^1_x2p^1_y2p^0_z$ 变为 $2p^0_x2p^1_y2p^1_z$，与氧的轨道占据 $2p^2x2p^1_y2p^1_z$ 相匹配。

```orca
BP86 TZVPP MoRead

%moinp "Carbon.gbw"

%scf
  Rotate
  {2,4}
  end
end
```

这样可使前分子与最终分子的轨道一致，并使轨道相互作用能最低。


(sec:spectroscopyproperties.nocv.doublehybrid)=
## EDA-NOCV 与双杂化泛函

EDA-NOCV 计算可以采用双杂化泛函。这类泛函在 DFT 能量中加入 MP2 相关能，因此 EDA 输出中含有 `MP2 correlation` 项，即加合物的 MP2 相关能与参考片段 MP2 相关能之和的差值。例如，能量分解结果可能包含：

```text
     MP2 correlation               ...              ...
```

对加合物及两个片段，均须在 `%mp2` 块中指定采用 `Relaxed` 还是 `Unrelaxed` MP2 密度。例如，加合物输入可以包含：

```orcainput
! B2PLYP def2-TZVP def2-TZVP/C EDA

%mp2
  Density Relaxed
end
```

片段方法中必须分别指定相应的 MP2 密度设置。这些设置不会从加合物自动继承。

NOCV 分解本身基于 DFT 水平的密度。此外，可按 $DP_{mp2\_contribution}=\Delta P_{mp2\_level}-\Delta P_{DFT\_level}$ 得到形变密度中与 MP2 相关的贡献。对于限制性计算，该贡献保存在 `BaseName.DP0.mp2` 中。对于非限制性计算，`BaseName.DP0.mp2` 和 `BaseName.DP1.mp2` 分别保存 alpha 和 beta 自旋的贡献。

使用 `BSSE False` 进行双杂化计算时，同一片段的原子必须连续排列，以保证与 MP2 相关的密度正确映射。详见 {ref}`sec:spectroscopyproperties.nocv.bsse`。

(sec:spectroscopyproperties.nocv.solvation)=
## 隐式溶剂化条件下的 EDA-NOCV

EDA-NOCV 可与 C-PCM 或 SMD 等隐式溶剂化模型结合使用（{ref}`sec:essentials.solvationmodels.cpcm.detailed`）。采用隐式溶剂化时，通常应为加合物及两个分子片段指定一致的溶剂模型。

例如，水溶液中水二聚体的 EDA-NOCV 计算可采用以下输入：

```orca
! B3LYP def2-TZVP CPCM(Water) EDA

%eda
  Frag1 "B3LYP def2-TZVP CPCM(Water)"
  Frag2 "B3LYP def2-TZVP CPCM(Water)"
end

* xyz 0 1
...
*
```

如果必须通过输入块指定额外的溶剂参数，可改用 `Frag1_MethodFile` 和 `Frag2_MethodFile` 定义相应的片段计算。

例如：

```orca
! B3LYP def2-TZVP CPCM(Water) EDA

%eda
  Frag1_MethodFile "Frag1.method"
  Frag2_MethodFile "Frag2.method"
end

* xyz 0 1
...
*
```

相应的片段方法文件可写为：

```orca
B3LYP def2-TZVP

%CPCM
  ...
end
```

:::{Caution}
片段计算不会自动继承加合物的溶剂化设置。请为两个片段和加合物指定一致的溶剂模型及相容的参数。若自定义了 CPCM 或 SMD 设置，请检查生成的片段输出文件（`BaseName_frag1.out` 和 `BaseName_frag2.out`）。不同的溶剂设置定义了不同的片段参考环境，解释结果时须加以区分。
:::

(sec:spectroscopyproperties.nocv.solvation.contributions)=
### 溶剂化对相互作用能的贡献

启用 C-PCM 时，EDA 输出包含一个额外的贡献项，标记如下：

```orca
Delta CPCM Dielectric
```

该项表示分子片段形成加合物时介电贡献的变化。

使用 SMD 时，还可能报告以下贡献：

```orca
Delta SMD CDS correction
```

这些项与常规 EDA 分项一同计入相互作用能。

典型输出如下：

```orca
--------------------------------------------------------------------------------
                         Energy Decomposition Analysis
--------------------------------------------------------------------------------
     Energy Term                      Hartree         Kcal/mol
--------------------------------------------------------------------------------
     Bond Energy                   ...
     Orbital Energy                ...
     Electrostatic Energy          ...
     Pauli Energy                  ...
     Delta E^0(XC)                 ...
     Delta Dispersion              ...
     Delta CPCM Dielectric         ...
     Delta SMD CDS correction      ...
```

程序仅输出所选模型中实际启用的溶剂相关项。

总相互作用能相对于选定的片段参考态计算，各片段的几何结构取其在加合物中的构型：

$$
\Delta E_\mathrm{int}
=
E_\mathrm{adduct}
-
E_\mathrm{frag1}
-
E_\mathrm{frag2}.
$$ (eqn:spectroscopyproperties.nocv.solvation.interaction)

因此，EDA 报告的溶剂项是所选溶剂模型下对相互作用能的贡献，不能将其解释为气相与溶剂化 EDA 计算结果之差。

:::{Note}
若要考察溶剂相对于气相的影响，应在相同分子几何结构下分别进行气相和溶剂化 EDA-NOCV 计算，再逐项比较各 EDA 分量的变化。
:::

溶剂反应场还会改变用于计算静电项、Pauli 项和轨道项的电子密度，因此，与气相分解相比，差异并不限于显式报告的溶剂项。

(sec:spectroscopyproperties.nocv.solvation.promolecule)=
### 前分子的溶剂处理

在求 EDA-NOCV 所需的 Fock 算符时会计入溶剂反应场。因此，前分子及 ETS 计算涉及的中间密度均在选定的溶剂模型下处理。

`Orbital_Approx` 选项仅控制计算轨道相互作用项所用的数值近似，不改变单独报告的溶剂项的定义。

(sec:spectroscopyproperties.nocv.adld)=
## EDA-NOCV 中 London 色散能的原子分解

将色散校正与 EDA-NOCV 结合使用时，ORCA 会对加合物及各分子片段进行 London 色散能的原子分解分析（{ref}`sec:spectroscopyproperties.adlddnl`）。

该分析适用于 EDA-NOCV 实现支持的色散模型，包括：

- D2
- D3
- D4
- NL
- SCNL

加合物及各片段必须指定一致的色散模型。

无需额外的 EDA 关键词来启用原子分解。同时指定 EDA 和受支持的色散模型后，程序会自动计算各原子的色散贡献。

例如：

```orca
! B3LYP D4 def2-TZVP EDA

%eda
  Frag1 "B3LYP D4 def2-TZVP"
  Frag2 "B3LYP D4 def2-TZVP"
end

* xyz 0 1
...
*
```

常规 EDA 中的色散贡献定义为

$$
\Delta E_\mathrm{disp}
=
E_\mathrm{disp}^\mathrm{adduct}
-
E_\mathrm{disp}^\mathrm{frag1}
-
E_\mathrm{disp}^\mathrm{frag2}.
$$ (eqn:spectroscopyproperties.nocv.adld.dispersion)

除总贡献外，ORCA 还计算每个原子的相应变化。对于原子 $A$，有

$$
\Delta E_{\mathrm{disp},A}
=
E_{\mathrm{disp},A}^{\mathrm{adduct}}
-
E_{\mathrm{disp},A}^{\mathrm{fragment}},
$$ (eqn:spectroscopyproperties.nocv.adld.atomic)

其中，片段参考值取自原子 $A$ 所属的片段。

在常规 EDA 能量分解之后，另有一节列出各原子的差值：

```text
------------------------------------------------------------
        ADLD Interaction Dispersion Decomposition
------------------------------------------------------------
Atom  Type Frag  Delta_Disp (Hartree)  Delta_Disp (Kcal/mol)
------------------------------------------------------------
...
...
...

Total interaction dispersion: ...
```

各列含义如下：

- `Atom`：原子在完整分子体系中的编号。
- `Type`：化学元素。
- `Frag`：原子所属的分子片段。
- `Delta_Disp`：从相应的孤立片段到加合物时，该原子的色散贡献变化。

各原子贡献之和即色散对相互作用能的总贡献：

$$
\sum_A \Delta E_{\mathrm{disp},A}
=
\Delta E_\mathrm{disp}.
$$ (eqn:spectroscopyproperties.nocv.adld.sum)

:::{Note}
各色散模型中原子色散能的具体定义见手册的 {ref}`sec:spectroscopyproperties.adlddnl` 和 {ref}`sec:modelchemistries.dispersioncorrections`。EDA-NOCV 利用这些原子贡献计算加合物与各片段之间的色散能差。
:::

对非局域色散校正也可作同样的解释：EDA-NOCV 逐个原子报告从片段到加合物时 NL 或 SCNL 色散贡献的变化。

两者的一个重要区别在于，NL 在 SCF 完成后作为能量校正计算，而 SCNL 自洽地纳入计算，因此也会影响收敛的电子密度。由此，除显式报告的色散贡献外，SCNL 还可能间接改变静电、Pauli 和轨道相互作用项。

:::{Caution}
ADLD 各分项是对所选色散模型的分解，不应将其解释为具有唯一定义的可观测原子能量。

采用相同的色散模型、电子结构方法和分子几何结构时，比较最有意义。
:::

(sec:spectroscopyproperties.nocv.adld.atomordering)=
### 原子排序

程序将片段计算所得的原子贡献映射回完整体系中的对应原子。因此，同一片段的原子可以不连续排列。

不过，建议在相关计算之间保持原子顺序一致，并将属于同一片段的原子连续排列，尤其是在 EDA-NOCV 与需要匹配基组或轨道的其他功能结合使用时。

启用 BSSE 校正时，片段计算包含虚原子。由于每个生成的片段输入都会单独进行色散计算，视所选色散模型而定，虚中心可能出现微小的贡献。


(sec:spectroscopyproperties.nocv.bsse)=
## 基组重叠误差校正

EDA-NOCV 默认进行基组重叠误差（BSSE）校正（`BSSE True`）。每个片段均在完整加合物的基组下计算，另一片段的原子保留为虚中心，只提供基函数，不带核电荷或电子。这是常规 EDA-NOCV 计算的推荐设置，无需添加关键词。

若要与未采用 BSSE 校正的 EDA 实现比较，可在 `%eda` 块中设置 `BSSE False` 关闭该处理：

```orca
%eda
  BSSE False
end
```

使用 `BSSE False` 时，各片段仅使用自身的原子及基函数计算。因此，校正与未校正的相互作用能采用不同的片段参考态：

$$
\begin{aligned}
\Delta E_\mathrm{int}^{\mathrm{BSSE}} &= E_{AB}^{AB}-E_A^{AB}-E_B^{AB},\\
\Delta E_\mathrm{int}^{\mathrm{no\,BSSE}} &= E_{AB}^{AB}-E_A^{A}-E_B^{B},
\end{aligned}
$$ (eqn:spectroscopyproperties.nocv.bsse.interaction)

上标表示各次计算采用的基组。程序不单独输出 BSSE 能量项。更改该选项会改变片段参考态，因而可能影响相互作用能以及静电、Pauli 和轨道相互作用项。如需比较两种处理方式，应分别进行 EDA-NOCV 计算。

:::{Caution}
使用 `BSSE False` 时，请注意以下两点：

- **原子排序**：先列出片段 1 的全部原子，再列出片段 2 的全部原子。若同一片段的原子不连续，可能需要额外匹配基组或轨道，请检查程序警告。**对于双杂化泛函，必须保证同一片段的原子连续排列，才能得到正确的 MP2 相关密度。**使用 `BSSE True` 时，虚中心保留了完整的原子顺序，因此没有这一限制。
- **基组一致性**：为片段指定的基组必须与加合物中相应原子的基组匹配。使用自定义基组或按片段指定基组时，这一点尤为重要。
:::

**CPCM 空腔的处理。** 当 CPCM 与 EDA-NOCV 结合使用时，`BSSE` 设置也决定片段溶剂空腔的构造方式。采用默认的 `BSSE True` 时，另一片段保留为虚中心，并参与空腔构造。因此，加合物和两个片段的计算采用相同的 CPCM 空腔几何结构。这为相互作用能分解提供了一致的空腔参考，避免了加合物与片段之间空腔几何结构的变化。不过，它们的电子密度及其对溶剂反应场的响应仍可能不同，因此相应的溶剂化能不一定相等。

采用 `BSSE False` 时，另一片段被省略，各片段仅使用自身的原子、基函数和 CPCM 空腔进行计算。

:::{Important}
对于 CPCM 计算，从 `BSSE True` 改为 `BSSE False` 会同时改变片段基组和溶剂空腔的几何结构。因此，相互作用能及各 EDA 分项的差异可能同时反映这两种效应，不能完全归因于基组重叠误差。
:::

对开壳层片段和简并片段仍须注意通常的处理要求，见 {ref}`sec:spectroscopyproperties.nocv.degeneracy`。比较不同程序的结果时，应采用一致的方法、基组、几何结构、片段定义和溶剂化设置。

(sec:spectroscopyproperties.nocv.keywords)=
## 关键词

(tab:spectroscopyproperties.nocv.keywords.block)=
:::{flat-table} EDA/ETS-NOCV 分解分析的 `%eda` 块关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 默认值 / 选项
  - 说明
* - `Frag1`
  - `"<keywords>"`
  - 使用简单输入关键词指定片段 1 的计算方法。
* - `Frag2`
  - `"<keywords>"`
  - 使用简单输入关键词指定片段 2 的计算方法。
* - `Frag1_MethodFile`
  - `"<filename>"`
  - 指定片段 1 计算方法的文件，可包含简单输入关键词、输入块或两者。
* - `Frag2_MethodFile`
  - `"<filename>"`
  - 指定片段 2 计算方法的文件，可包含简单输入关键词、输入块或两者。
* - `Frag1_C`
  - `0`
  - 分子片段 1 的电荷。
* - `Frag2_C`
  - `0`
  - 分子片段 2 的电荷。
* - `Frag1_M`
  - `1`
  - 分子片段 1 的自旋多重度。
* - `Frag2_M`
  - `1`
  - 分子片段 2 的自旋多重度。
* - `Frag1_FS`
  - `False`
  - 若为 `True`，则翻转片段 1 中未成对电子的自旋。
* - `Frag2_FS`
  - `False`
  - 若为 `True`，则翻转片段 2 中未成对电子的自旋。
* - `Orbital_Approx`
  - `1`
  - 计算轨道相互作用项的数值近似：`0` 为中点求积公式，`1` 为 Simpson 求积公式，`2` 为 Boole 求积公式。
* - `BSSE`
  - `True`
  - 利用虚原子在完整加合物的基组下计算片段，从而启用 BSSE 校正。
* - `NOCVPrint`
  - `5`
  - 要保存的 NOCV 形变密度分量数。
:::