(sec:essentialelements.coordinates)=
# 坐标输入

坐标可以直接写在输入文件中，也可以从外部文件读取。两种方式均可采用笛卡尔坐标（xyz）或内坐标（Z 矩阵）格式。

## 从输入文件读取坐标

在输入文件中指定坐标最简便的方法是使用以下形式的块，以星号标记起止：

```orca
* CType Charge Multiplicity
...
coordinate specifications
...
*
```

`CType` 可取 `xyz`、`int`（或 `internal`）和 `gzmt`，分别表示笛卡尔坐标、内坐标和 Gaussian Z 矩阵格式的内坐标。

使用“`xyz`”选项时，笛卡尔坐标的输入很简单。每行给出一个原子类型标签和三个表示该原子坐标的数值。单位可以是埃（默认）或玻尔，可分别用简单输入关键词 `!Angs` 或 `!Bohrs` 指定，也可用下文所述 `%coords` 块中的变量 `Units` 指定。

```orca
* xyz Charge Multiplicity
Atom1   x1  y1  z1
Atom2   x2  y2  z2
 ...
*
```

例如，对于处于 $S=1/2$ 态的 CO$^+$（多重度 = $2\times1/2+1=2$）

```orca
* xyz 1 2
C  0.0  0.0  0.0
O  0.0  0.0  1.1105
*
```

内坐标采用常见的 Z 矩阵形式。Z 矩阵主要描述分子的连接关系、键长、键角和二面角，程序据此构建笛卡尔坐标。输出中会打印这两套坐标，以便在两种格式间转换。内坐标输入如下：

```orca
* int Charge Multiplicity
Atom1  0  0  0    0.0   0.0   0.0
Atom2  1  0  0    R1    0.0   0.0
Atom3  1  2  0    R2    A1    0.0
Atom4  1  2  3    R3    A2    D1
. . .
AtomN  NA NB NC   RN    AN    DN
*
```

`internal` 模式下连接关系的定义如下：

-   `NA`：与当前原子相距 `RN` 的原子。

-   `NB`：当前原子与原子 `NA`、`NB` 依次构成键角（`AN`）。

-   `NC`：当前原子与原子 `NA`、`NB`、`NC` 依次构成二面角（`DN`）。沿 `NA-NB` 轴观察时，该角即当前原子与原子 `NC` 之间的夹角。

-   注意，这里的原子编号从 1 开始，与 ORCA 其他部分的惯例不同。

角度一律以度为单位！上述规则与常用的 MOPAC 和 ADF 程序兼容。

最后，`gzmt` 表示采用 Gaussian 程序格式的内坐标，形式如下：

```orca
* gzmt 0 1
    C
    O   1   4.454280
    Si  2   1.612138    1   56.446186
    O   3   1.652560    2   114.631525  1   -73.696925
    C   4   1.367361    3   123.895399  2   -110.635060
    ...
*
```

也可使用 `%coords` 块在输入文件中指定坐标。其组织方式如下：

```orca
%coords
 CTyp   xyz     # the type of coordinates = xyz or internal
 Charge 0       # the total charge of the molecule
 Mult   2       # the multiplicity = 2S+1
 Units  Angs    # the unit of length = angs or bohrs

 # the subblock coords is for the actual coordinates
 # for CTyp=xyz
  coords
     Atom1   x1  y1  z1
     Atom2   x2  y2  z2
  end
 # for CTyp=internal
  coords
     Atom1  0  0  0    0.0   0.0   0.0
     Atom2  1  0  0    R1    0.0   0.0
     Atom3  1  2  0    R2    A1    0.0
     Atom4  1  2  3    R3    A2    D1
      . . .
     AtomN  NA NB NC   RN    AN    DN
  end
end
```

:::{important}
ORCA 使用 C++ 编写，内部编号从零开始。因此，电子、原子、频率、轨道、激发能等的内部编号均从零开始。用户指定的编号（如片段编号）则从一开始。
:::

## 从外部文件读取坐标

坐标也可以从外部文件读取。最常用的格式是 `.xyz` 文件，一个文件中可以包含多个结构（有关多结构 XYZ 功能，见 {ref}`sec:structurereactivity.optimization.multiplexyz`）：

```orca
* xyzfile Charge Multiplicity Filename
```

例如：

```orca
* xyzfile 1 2 mycoords.xyz
```

Gabedit、molden、Jmol 等许多图形工具都能写出 Gaussian Z 矩阵（`.gzmt`）。ORCA 可按以下方式从外部文件读取该格式：

```orca
* gzmtfile 1 2 mycoords.gzmt
```

若在同一输入文件中指定多个作业，后续作业可以读取先前作业的坐标。若未以第四个参数给出文件名，程序会自动采用当前作业名。

```orca
... specification for the first job

$new_job
! keywords
* xyzfile 1 2
```

这样即可在一个简单的输入文件中方便地组合优化与单点计算。后续各节将给出示例。

:::{note}
本节各关键词行必须在文件名后以适用于操作系统的换行序列结尾（Linux/macOS 使用 `\n`，Windows 使用 `\r\n`），以免产生解析错误。
:::

(sec:essentialelements.coordinates.special)=
## 特殊定义

-   **虚拟原子**的定义方式与普通原子完全相同，元素符号使用 "DA"、"X" 或 "Xx"。

-   **幽灵原子**的指定方法是在元素符号后紧接一个“:”（见 {ref}`sec:essentialelements.counterpoise`）。

-   **点电荷**用符号“Q”指定，其后给出电荷量（见 {ref}`sec:essentialelements.coordinates.pointcharges`）。

-   **嵌入势**的指定方法是在元素符号后紧接一个“\>”（见 {ref}`sec:essentialelements.basisset.embeddingpotentials`）。

-   **非标准**同位素或核电荷分别通过在原子坐标定义后添加“`M = `…”或“`Z = `…”指定。

    :::{NOTE}
    1. 核电荷可以取非整数值。
    2. 使用“`Z = `…”语句修改核电荷时，输入的体系总电荷仍须按修改前的核电荷计算。例如，计算单个氢原子并将其 `Z` 设为 1.5 时，尽管实际总电荷为 0.5，仍应在输入文件的电荷和多重度位置分别填写 0 和 2。
    :::

-   **片段**可通过在元素符号后用圆括号“`(n)`”标明该原子所属片段的编号来定义（见 {ref}`sec:essentialelements.fragmentation`）。

(sec:essentialelements.coordinates.parascan)=
## 定义几何参数与扫描势能面

ORCA 允许将所有原子的坐标定义为用户指定的几何参数的函数。为参数指定一段取值范围或一列数值，而非仅指定一个值，即可扫描势能面。此时程序会自动将变量 `RunTyp` 改为 `Scan`。参数的指定格式如下：

```orca
%coords
 CTyp   internal
 Charge 0
 Mult   1
 pardef
  rCH  = 1.09;    # a C-H distance
  ACOH = 120.0;   # a C-O-H angle
  rCO  = 1.35, 1.10, 26; # a C-O distance that will be scanned
 end
 coords
    C  0  0  0   0     0         0
    O  1  0  0  {rCO}  0         0
    H  1  2  0  {rCH}  {ACOH}    0
    H  1  2  3  {rCH}  {ACOH}  180
 end
end
```

上例用内坐标定义甲醛的几何结构（几何函数也可同样用于笛卡尔坐标）。将表达式放入函数花括号 `{} ` 中，即可用函数为几何参数赋值。例如，函数可写成 `*cos(Theta)*rML+R`。所有三角函数的自变量均以度为单位，而非弧度。几何参数应定义为使所得长度以 Ångström 表示、角度以度表示。程序在函数求值*之后*才将坐标转换为原子单位。上例将 `rCO` 定义为扫描参数，其值从 1.3 Å 降至 1.1 Å，共取 26 步，每一点都执行单点计算。运行结束后，程序汇总各点的总能量。可将这些数据复制到绘图程序的工作表中绘制势能面。最多可同时指定三个扫描参数，由此构建能量（或性质）随几何结构变化的二维网格或三维数据阵列。

若要为参数指定一系列离散值，而非等距取点，可使用以下语法：

```orca
%coords
 CTyp   internal
 Charge 0
 Mult   1
 pardef
  rCH = 1.09;   # a C-H distance
  ACOH= 120.0;  # a C-O-H angle
  rCO [1.3 1.25 1.22 1.20 1.18 1.15 1.10];  # a C-O distance that will be scanned
 end
 coords
    C  0  0  0   0     0         0
    O  1  0  0  {rCO}  0         0
    H  1  2  0  {rCH}  {ACOH}    0
    H  1  2  3  {rCH}  {ACOH}  180
 end
end
```

在此例中，C–O 距离按七个非等距的步点变化。这样可以在极小值或极大值附近增加采样点，在势能面上关注较少的区域减少采样点。

ORCA 还允许将参数本身定义为其他参数的函数，如下例所示（此例仅用于演示语法，并无实际物理意义）：

```orca
%coords
 CTyp   internal
 Charge 0
 Mult   1
 pardef
  rCOHalf= 0.6;
  rCO    = { 2.0*rCOHalf };
 end
 coords
    C  0  0  0   0     0         0
    O  1  0  0  {rCO}  0         0
    O  1  0  0  {rCO}  180       0
 end
end
```

在此例中，`rCO` 由参数 `rCOHalf` 计算得出。通常，对于 `Scan` 计算，程序按以下顺序构建几何结构：(a) 将待扫描参数推进至下一个值，(b) 对为各参数赋值的函数求值，(c) 对为几何变量赋值的函数求值。

建议*先*定义静态参数或扫描参数，再定义以这些参数为自变量的参数，但此顺序并非强制要求。

最后，ORCA 提供了一些有助于减少势能面扫描计算量的特殊功能：

```orca
%method
 SwitchToSOSCF true      # switches the converger to SOSCF
                         # after the first point. SOSCF may
                         # converge better than DIIS if the
                         # starting orbitals are good.
                         # default = false
 ReducePrint true        # reduce printout after the first point
                         # default=true

 # The initial guess can be changed after the first point.
 # The default is MORead. The MOs of the previous point will,
 # in many cases, be a very good guess for the next point.
 # However, in some cases you may want to be more conservative
 # and use a general guess.

 ScanGuess   OneElec    # the one-electron matrix
             Hueckel    # the extended Hueckel guess
             PAtom      # the PAtom guess
             PModel     # the PModel guess
             MORead     # MOs of the previous point
 end
```

:::{Note}

-   可使用 `NMScan` 功能沿 Hessian 矩阵的简正模式扫描，见 {ref}`sec:spectroscopyproperties.tddft.scan.normalModeScan`。

-   势能面扫描选项也支持与 TD-DFT/CIS 或 MR-CI 计算联用（见 {ref}`sec:spectroscopyproperties.tddft.scan`）。
:::

(sec:essentialelements.coordinates.mixed)=
## 混用内坐标与笛卡尔坐标

在某些情况下，用笛卡尔坐标指定一部分原子的位置，用内坐标指定其余原子的位置会更方便。可将所有坐标写在 `*int` 块中：以 "0 0 0" 作为参考原子编号即表示采用笛卡尔坐标。第一个原子例外，须使用标志 "1 1 1"，因为对第一个原子而言，"0 0 0" 正是内坐标的常规取值。例如，在 {ref}`sec:structurereactivity.optimization.relaxedsurface` 所述的弛豫势能面扫描中，先在任意选定的笛卡尔参考系中给出甲基，再用内坐标指定水分子：

```{literalinclude} ../../orca_working_input/mixed_coords.inp
:language: orca
```

因此，两种坐标可以任意顺序混用，但建议用笛卡尔坐标指定前 3 个原子，以确定唯一的参考系。

(sec:essentialelements.coordinates.pointcharges)=
## 加入点电荷

有时需要在体系中加入点电荷。ORCA 提供两种方式。若只需加入少数点电荷，可以将它们作为特殊原子写入坐标，如下例所示（仅用于说明输入方式）：

```{literalinclude} ../../orca_working_input/C06S01_248.inp
:language: orca
```

此处的 "Q" 将相应原子定义为点电荷。随后的四个数依次给出电荷量及其三个位置坐标。程序将其视为不带基函数的原子，其核电荷等于相应的 "Q" 电荷值。

若有数千个点电荷需要处理，例如在 QM/MM 计算中，就需要从外部文件读取点电荷，这也更为方便。示例如下：

```{literalinclude} ../../orca_working_input/C06S01_249.inp
:language: orca
```

程序将读取包含点电荷信息的 `pointcharges.pc` 文件，随后调用 `orca_pc` 模块，将点电荷的贡献加入单电子矩阵及核排斥能。`pointcharges.pc` 是一个简单的 ASCII 文件，格式如下：

```orca
3
 -0.834  -1.3130    0.0000   -0.0310
  0.417  -1.8700    0.7570    0.1651
  0.417  -1.8700   -0.7570    0.1651
```

第一行给出点电荷数目。随后每行给出一个点电荷的电荷量（原子单位）和位置（单位为埃！）。注意，ORCA 对外部文件中的点电荷与“Q”原子的处理方式不同。使用外部点电荷文件时，点电荷之间的相互作用能不计入核能。这一做法源于 QM/MM 计算，其中点电荷之间的相互作用由 MM 程序计算。这些程序在生成 ORCA 输入时通常使用外部点电荷文件。若要将点电荷之间的相互作用能计入核能，可在简单输入或 `%method` 块中使用 `DoEQ` 关键词，如下所示。

```orca
# A non QM/MM pointcharge calculation
! DoEQ

%pointcharges "pointcharges.pc"

%method
   DoEQ true
end
```

:::{warning}
`DoEQ` 关键词对半经验计算（例如 AM1）无效！
:::
