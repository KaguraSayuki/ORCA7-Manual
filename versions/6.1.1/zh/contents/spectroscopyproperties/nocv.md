```{index} NOCV, EDA
```

(sec:spectroscopyproperties.nocv)=
# 扩展过渡态法与化学价自然轨道法（ETS-NOCV/EDA-NOCV）

:::{Caution}
ORCA 5.0 重写了 NOCV 的实现 {cite}`cardenas2025`。因此，生成 NOCV 不再需要用户预先对分子片段进行单点计算。通过预先计算片段来生成 NOCV 的做法已弃用。 
:::

在 ORCA 中，可以利用 EDA-NOCV 框架分析化学键 {cite}`cardenas2025`。该框架将扩展过渡态（ETS）能量分解法与化学价自然轨道（NOCV）相结合，用于分析成键过程中的电子密度重排 {cite}`nocv2009`。 ETS 方法将与成键有关的能量分为四项：

$$\Delta E_\text{int}=\Delta E_\text{elstat}+ \Delta E_\text{Pauli} +\Delta E_\text{orb} + \Delta E_\text{disp}$$


这表示两个原本互不作用的分子片段之间促使化学键形成的“瞬时”相互作用。沿所研究的键将分子分成两个片段。“互不作用”指假定两个分子片段相距无穷远，且各片段的电子密度保持冻结。第一项能量对应于将这两个原本互不作用的片段置于其在分子中所占的位置时，二者之间的静电相互作用。第二项包含泡利不相容原理导致的全部“交换排斥”，以及片段靠近时交换–相关能的变化。

$$\Delta E_{Pauli}=\Delta \tilde{E}_{Pauli}+\Delta E^{0}_{XC}$$

需要注意，EDA/ETS 分解结果中以 `Pauli Energy` 报告的数值对应于 $\tilde{E}_{Pauli}$。

ETS 分解的第三项对应于一个分子片段的占据轨道与另一片段的未占据轨道之间的相互作用能。因此，该项与成键过程中电子密度的变化有关。 

最后一项表示色散对相互作用的贡献。在采用半经典校正（如 Grimme 的 D4 校正）或非局域校正（如 NL 和 SCNL）时会出现这一项。这些校正可用于局域泛函、杂化泛函和双杂化泛函，详见 {ref}`sec:modelchemistries.dispersioncorrections`。

为更细致地研究色散贡献，还可以采用 London 色散能的原子分解方法 {cite}`regni2025ADLD`（[ADLD](sec:spectroscopyproperties.led.ad.ld)）。可以对片段和加合物的 [DFT-D](sec:modelchemistries.dispersioncorrections) 校正都进行这种分解，从而逐个原子考察色散贡献的变化。 

EDA-NOCV 方法将轨道相互作用项分解为各轨道对的贡献。这些轨道通过对差密度矩阵进行对角化得到，该矩阵为分子的密度矩阵与由互不相互作用的分子片段构成的“超分子”的密度矩阵之差。 

$$\Delta E_{orb}=\sum_{k=1}^{N/2} \Delta E_{k}^{orb}$$


## 在 ORCA 中进行 EDA-NOCV 分析

:::{Note}
ORCA 6.1 中的 EDA-NOCV 实现支持对开壳层和闭壳层体系采用平均场方法进行计算。
:::

进行 EDA-NOCV 分析需要指定以下三项：

1. **计算类型**：确定整体计算框架，包括分析采用限制性还是非限制性平均场方法。
2. **各片段采用的方法**：分别为每个片段选择基组、交换相关泛函或其他理论方法。通常，各片段应与加合物采用同一理论水平。 
3. **各片段所包含的原子**：指明分子体系中每个原子的片段归属，以便 ORCA 据此划分分子。

在简单输入行中加入 `EDA` 关键词即可进行 EDA-NOCV 分析。下面的输入文件示例用于对乙烷分子中两个碳原子之间的键进行 EDA-NOCV 分析。借助新的实现，可将两个甲基作为分子片段，并令两者的未成对电子自旋相反，以此研究该体系。

```orcainput
#
# Example of an EDA-NOCV calculation for the CH3-CH3 system with triplet fragments
#

!BP86 TZVP EDA        #EDA keyword

%EDA                #EDA block                       
  FRAG1 "BP86 TZVP"  #Method for fragment 1 
  FRAG2 "BP86 TZVP"  #Method for fragment 2
  FRAG1_C 0          #Charge of fragment 1
  FRAG1_M 2          #Multiplicity of fragment 1
  FRAG1_SF TRUE      #Flip spin option for fragment 1
  FRAG2_C 0          #Charge of fragment 2
  FRAG2_M 2          #Multiplicity of fragment 2
END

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

%Frag              #Fragment assignment using %frag block
  Definition
    1 {0:3} end
    2 {4:7} end
  end
end
```


EDA-NOCV 计算的所有参数均可在 `%EDA` 块中指定。各片段的计算方法可通过关键词或文件指定。采用关键词时，分别用 `FRAG1` 和 `FRAG2` 指定片段 1 和 2 的设置。必须在引号内给出各片段所用的理论水平、基组以及其他关键词选项。通常各片段与整个分子采用相同的理论水平，也可分别指定不同的理论水平。

:::{Caution}
分子片段所用的基组必须与完整分子中相应部分的基组一致。各片段可以使用不同基组，但在完整分子计算中也必须通过 `%basis` 块为相应的原子或片段指定这些基组。例如：

```orca
!B3LYP EDA

%basis
  FragBasis 1 "TZVP"
  FragBasis 2 "def2-SVP"
end

%EDA
  FRAG1 "B3LYP TZVP"
  FRAG2 "B3LYP def2-SVP"
end
.
.
.

```

:::


若片段计算需要额外参数，可使用 `FRAG1_METHODFILE` 和 `FRAG2_METHODFILE` 关键词通过单独的文件传入这些参数。 
```orca
%EDA
  FRAG1_METHODFILE "method.txt"
  FRAG2_METHODFILE "method.txt"
END
```

当仅靠简单关键词无法完整指定方法、必须使用方法输入块时，尤其应采用这种方式。例如，在 C-PCM 等隐式溶剂化方法中指定程序未预设的溶剂时，方法文件可写为： 

```orca
BP86 TZVP

%CPCM            #CPCM block
  epsilon 80          #Dielectric constant
  refrac  1.0         #Refractive index
END
```

:::{Note}
指定各片段的计算方法时无需使用“!”符号。无论是在 `%EDA` 块中使用 `FRAG1` 和 `FRAG2` 关键词，还是通过 `FRAG1_METHODFILE` 和 `FRAG2_METHODFILE` 指定方法文件，均无需在相应的方法设置前加上该符号。 
:::



当前实现支持带电片段和开壳层片段。要指定各片段的电荷，必须分别使用 `FRAG1_C` 和 `FRAG2_C` 关键词。同样，可分别使用 `FRAG1_M` 和 `FRAG2_M` 指定各片段的自旋多重度。除非另行指定，默认各片段均为中性闭壳层体系。各片段的电荷之和必须等于分子的总电荷。


新的实现还允许指定其中一个片段中未成对电子的自旋方向。例如，在研究 CH$_3$-CH$_3$ 体系时，ORCA 先前的实现只允许使用带电的闭壳层片段 CH$_3^{+1}$ 和 CH$_3^{-1}$。现在可以将中性开壳层甲基作为分子片段。ORCA 默认开壳层体系的未成对电子自旋向上，但可用 `FRAG1_SF` 和 `FRAG2_SF` 关键词更改这一设置。如此调整可减弱两个甲基片段之间的泡利排斥。

可以使用 `%Frag` 块定义分子片段，也可以在各原子旁用括号注明所属片段的编号：1 表示第一个片段，2 表示第二个片段。

```orcainput
#
# Example of an EDA-NOCV calculation for Li-NH3 bonding
#
!BP86 TZVP EDA  

%EDA
  FRAG1 "BP86 TZVP"
  FRAG2 "BP86 TZVP"
  FRAG1_M 1
  FRAG1_C 1
END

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
%Frag            #Fragment assignment using frag block
  Definition
    1 {0} end
    2 {1:4} end
  end
end
```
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

此外，NOCV 轨道保存在名为 `base_name.NOCV.gbw` 的文件中。可用 Molden 或 Avogadro 等常用可视化程序显示这些轨道。 

## 使用 `orca_plot` 可视化形变密度的各项贡献
形变密度可表示为各对 NOCV 对应的密度贡献之和：$\Delta \rho(r)=\sum_{k=1}^{n/2} v_k \left[ -\psi_{-k}^2 +\psi_{k}^2 \right]= \sum_{k=1}^{n/2} \Delta \rho_k(r)$

ORCA 的新实现可以显示这些形变密度分量。它们保存在 EDA-NOCV 分析生成的密度容器中。使用 `orca_plot` 可将密度转换为常规可视化程序可读的格式。执行以下命令：


```orca
orca_plot gbwfilename -i
```

程序将列出用于生成相应文件的各项选项。

```orca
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
```

选项 9 会列出 EDA-NOCV 计算期间保存的所有密度。NOCV 对所对应的密度用 `base_name.NOCV0_0.tmp` 表示，其中“base_name”为输入文件名，扩展名 `.tmp` 前的数字表示形变密度贡献的编号。程序保存前五项密度贡献，因此编号为 0 至 4。对于开壳层计算，自旋向上和自旋向下的贡献各保存前五项，分别用 `.NOCV0` 和 `.NOCV1` 标记。

```orca
Index:                                                   Name of Density
------------------------------------------------------------------------
    0:                                                        base_name.scfp
    1:                                                        base_name.scfr
    2:                                                      base_name.P0.tmp
    3:                                                      base_name.P1.tmp
    4:                                                 base_name.NOCV0_0.tmp
    5:                                                 base_name.NOCV0_1.tmp
    6:                                                 base_name.NOCV0_2.tmp
    7:                                                 base_name.NOCV0_3.tmp
    8:                                                 base_name.NOCV0_4.tmp
    9:                                                 base_name.NOCV1_0.tmp
   10:                                                 base_name.NOCV1_1.tmp
   11:                                                 base_name.NOCV1_2.tmp
   12:                                                 base_name.NOCV1_3.tmp
   13:                                                 base_name.NOCV1_4.tmp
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

这里选择第二项 ` 2 -   (scf) electron density`。程序随后会询问是否使用密度 `base_name.scfp`。该文件对应总密度，因此必须回答否。接着，程序会要求输入要使用的密度名称。此处输入所关注的 NOCV 贡献的名称，可从主菜单选项 `9 - List all available densities` 列出的密度中查到。

还可使用主菜单中的 `5 - Select output file format` 选择输出文件格式，并通过选项 `4 - Enter number of grid intervals` 设置网格。最后，使用选项 `11 - Generate the plot` 生成绘图文件。{numref}`fig:nocvsdens` 展示了前四个 NOCV 对形变密度的贡献。

:::{Caution}
绘制形变密度时，请区分 `base_name.gbw` 和 `base_name.NOCV.gbw`。前者包含与 NOCV 对应的形变密度，后者包含 NOCV 轨道。  
:::


(fig:nocvsdens)=
```{figure} ../../images/NOCVs_densities_Li_NH3.png
前四对 NOCV 对以下体系形变密度的贡献：Li$^+$-NH$_3$
```


## 基态简并片段的处理
当片段的基态电子组态简并时，为得到准确的 EDA-NOCV 分解结果，可能需要采取额外措施。对于简并片段，前分子与最终分子中部分占据的分子轨道可能取向不同，表现为 NOCV 分解得到整数本征值，且轨道相互作用能偏高。其原因是片段基态电子组态的简并导致从片段轨道构造前分子轨道时采用了不合适的轨道占据方式。 

以 C–O 体系为例，设 C 和 O 片段均处于三重态基态。此时，C 原子的电子组态为 $2s^22p^2$，O 原子的电子组态为 $2s^22p^4$。两个片段各自的 2p 轨道均简并。两者成键时，片段按 {numref}`fig:co_orbitals` 所示的方式结合。因此，两个片段中容纳未成对电子的轨道应彼此匹配。为此，须确保两个片段中相应的部分占据轨道取向一致。 

(fig:co_orbitals)=
```{figure} ../../images/C-O_molecular_orbitals.png
CO 分子的分子轨道
```

对于 C–O 体系，必须确保 C 原子的两个未成对电子分别占据 $2p^1_y$ 和 $2p^1_z$ 轨道，以便与 O 原子 $2p^1_y$ 和 $2p^1_z$ 轨道中的两个未成对电子分别配对。本例中，需要将 C 原子的第一个部分占据轨道 $2p^1_x$ 与空轨道 $2p^0_z$ 互换。为此，先对需要调整的片段做单点计算，再将所得轨道用作 EDA-NOCV 分析中 C 片段计算的输入。具体做法是在该片段的方法文件中指定关键词 `MOREAD`，并用 `%moinp` 传入 `.gbw` 文件。随后，在 `%scf` 块中使用 `Rotate` 功能指定要互换的片段分子轨道。 

```orca
%scf
  Rotate
   { MO1, MO2, Angle }
   { MO1, MO2, Angle, Operator1, Operator2 }
   { MO1, MO2} # Shortcut to swap MO1 and MO2. Angle=90 degrees.
  end
end
```

其中，`MO1` 和 `MO2` 是要互换的两个分子轨道的索引。详见[调整初猜分子轨道的顺序与打破初猜对称性](#sec:essentialelements.initialguess.changes)一节。

:::{Note}
分子轨道从零开始编号。
:::

以下输入用于从三重态基态的 C 和 O 片段出发计算 C–O 体系。关键词 `FRAG1_FS` 用于翻转 C 原子未成对电子的自旋。

```orcainput
!BP86 TZVPP  EDA

%EDA
  FRAG1_METHODFILE "frag1.method"
  FRAG2_METHODFILE "BP86 TZVPP"
  FRAG1_M 3
  FRAG1_FS TRUE
  FRAG2_M 3
end

*xyz 0 1
  C(1)           0.00000000000000      0.00000000000000      0.0
  O(2)           0.00000000000000      0.00000000000000      1.136
*
```

为得到正确的轨道占据，需要互换 C 片段的分子轨道。以下是 C 片段的方法文件。在简式输入行中指定 `MOREAD`，并用 `%moinp` 传入 `.gbw` 文件，其中包含先前对 C 原子做单点计算所得的分子轨道。在 `Rotate` 子块中，互换 $2p_x^1$ 和 $2p_z^0$ 轨道，两者的索引分别为 2 和 4。这样，碳的 $p$ 轨道占据由 $2p^1_x2p^1_y2p^0_z$ 变为 $2p^0_x2p^1_y2p^1_z$，使其单占轨道与氧（$2p^2x2p^1_y2p^1_z$）的单占轨道取向一致。

```orca
BP86 TZVPP MOREAD

%moinp "carbon.gbw"

%scf
  Rotate
  {2,4}
  end
end
```

这样可使前分子与最终分子的轨道一致，并使轨道相互作用能最低。


## EDA-NOCV 与双杂化泛函
ORCA 的一项新功能是支持使用双杂化泛函进行 EDA-NOCV 分析。这类泛函在 DFT 计算所得能量中引入 MP2 相关能贡献。使用这类泛函时，能量分解分析中会增加一项，标记为 `MP2 correlation`，表示分子的 MP2 相关能与各片段 MP2 相关能之和的差值。


使用双杂化泛函时，必须指定所计算的密度类型，即 `relaxed` 或 `unrelaxed`。分子和各片段均须在 `%mp2` 块中指定密度类型，如下所示：

```
!B2PLYP def2-TZVP def2-TZVP/C EDA
%mp2 Density relaxed end
```

NOCV 分解采用 DFT 计算所得的密度。还可以求得并绘制 MP2 相关对形变密度矩阵所贡献的密度。该密度贡献定义为 $DP_{mp2\_contribution}=\Delta P_{mp2\_level}-\Delta P_{DFT\_level}$。对于限制性计算，该密度保存为 `base_name.DP0.mp2`。对于非限制性计算，自旋向上和自旋向下的贡献分别保存为 `base_name.DP0.mp2` 和 `base_name.DP1.mp2`。 



## 相关关键词列表
```{index} NOCV 关键词, EDA 关键词
```

:::{raw} latex
\begingroup
\footnotesize
:::
:::{tabularcolumns} \Y{0.3}\Y{0.2}\Y{0.5}
:::
(tab:NOCV_keywords)=
:::{flat-table} 用于 EDA/ETS-NOCV 分解分析的 `%eda` 块关键词。
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `FRAG1`
  - `"<keywords>"`
  - 片段 1 的计算方法，以简式输入关键词指定
* - `FRAG2`
  - `"<keywords>"`
  - 片段 2 的计算方法，以简式输入关键词指定
* - `FRAG1_METHODFILE`
  - `"<filename>"`
  - 包含片段 1 计算方法输入的文件（简式输入、块输入或两者兼有）
* - `FRAG2_METHODFILE`
  - `"<filename>"`
  - 包含片段 2 计算方法输入的文件（简式输入、块输入或两者兼有）
* - `FRAG1_C`
  - `0`
  - 分子片段 1 的电荷
* - `FRAG2_C`
  - `0`
  - 分子片段 2 的电荷
* - `FRAG1_M`
  - `1`
  - 分子片段 1 的自旋多重度
* - `FRAG2_M`
  - `1`
  - 分子片段 2 的自旋多重度
* - `FRAG1_SF`
  - `false`
  - 若为 true，则翻转片段 1 中未耦合电子的自旋
* - `FRAG2_SF`
  - `false`
  - 若为 true，则翻转片段 2 中未耦合电子的自旋
:::
:::{raw} latex
\endgroup
:::


<!-- //Natural Orbitals for Chemical Valence commented out for ORCA 6.0 release, should be put back once ready 
cf. Giovanni Bistoni and Ronald Cardenas Sabando
(sec:spectroscopyproperties.nocv.theory)=
## Natural Orbitals for Chemical Valence

In ORCA chemical bonds can be analyzed in terms of the electron density
rearrangement taking place upon bond formation. This quantity is defined
as the difference between the electron density of an adduct AB and that
of the so-called "supermolecule", obtained from the antisymmetrized
product of the wavefunctions of the non-interacting A and B fragments.
This electron density difference can be analyzed by exploiting the
properties of the Natural Orbitals for Chemical Valence {cite}`nocv2009`
(NOCVs), that are the eigenvectors of the corresponding one electron
density difference matrix. This analysis is available in ORCA for HF and
DFT (only for closed shell systems), as documented in
Ref. {cite}`altun2018therole`.

The generation of NOCVs is done in three steps.

In the first step, one has to perform single point energy calculations
on the isolated fragments (A and B in the present example) and save the
corresponding `.gbw` files (A.gbw and B.gbw).

In the second step, one has to generate a `.gbw` file with the orbitals
of both fragments (AB.gbw), using:

```orca
orca_mergefrag A.gbw B.gbw AB.gbw
```

In the third step, one has to run an SCF calculation using the orbitals
in the AB.gbw file as starting guess by using `MORead` and setting the
`EDA` keyword to `true` in the SCF block.

```orca
! blyp def2-tzvpp verytightscf moread 
%moinp  "AB.gbw"

%scf
EDA true
end

*xyz 0 1
---AB coordinates---
*
```

The orbitals are thus properly orthogonalized and the analysis is then
performed. If the NOCV analysis is requested but a starting guess in not
given, the analysis will be performed with the default guess used in the
SCF calculation, leading to completely different results.

A typical output of the analysis is reported the following:

```
-----------------------------------------------------------
ENERGY DECOMPOSITION ANALYSIS OF THE SCF INTERACTION ENERGY
-----------------------------------------------------------

Delta Total Energy  (Kcal/mol) :     -9.998

-----------------------------------------------------------
                     NOCV/ETS analysis                     
-----------------------------------------------------------

  negative eigen. (e)   positive eigen.(e)    DE_k (Kcal/mol) 

    -0.1739401311         0.1739401311       -5.952 
    -0.0607716293         0.0607716293       -1.180 
    -0.0420733869         0.0420733869       -1.278 
    -0.0288977718         0.0288977718       -0.490 
    -0.0207403772         0.0207403772       -0.220 
    -0.0192167553         0.0192167553       -0.219 
    -0.0126925147         0.0126925147       -0.148 
    -0.0077091386         0.0077091386       -0.043 
    -0.0064403861         0.0064403861       -0.329 
    -0.0042036490         0.0042036490       -0.139 
    -0.0000000000         0.0000000000       -0.000 

Consistency Check           Sum_k DE_k :     -9.998 

NOCV were saved in : jobname.nocv.gbw
```

The NOCV eigenvalues are printed alongside with the corresponding energy
contributions, computed using the Extended Transition State (ETS) method
of Ziegler {cite}`nocv2009`. The NOCVs, with the corresponding eigenvalues,
are stored in a `.gbw` file and can be used for subsequent analyses.
"Delta Total Energy" is the energy difference between the reference (the
supermolecule) and the converged SCF wavefunction. This quantity is also
called "Orbital Interaction" term in the NOCV/ETS energy decomposition
scheme. In order to check if results are at convergence with respect to
the integration grid, one can compare this value with the difference
between the energy of the converged SCF wavefunction and the first step
of the SCF iteration. These two numbers should be identical.
-->
