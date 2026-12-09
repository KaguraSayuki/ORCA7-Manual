(sec:essentials.initialguess)=
# 初猜与 SCF 重启
```{index} 初始猜测
```

初猜是每次 SCF 计算都要考虑的重要问题。合理的初猜能显著改善收敛性。ORCA 提供多种构造良好初猜的方法，也允许用户根据具体需要调整初猜。

(sec:essentials.initialguess.basicusage)=
## 基本用法

指定初猜最简单的方法是使用简单输入关键词。例如，可用 `!PAtom` 请求极化原子密度初猜。

```orca
! PAtom
```

也可在 `%scf` 块中通过 `Guess`、`MOInp` 和 `GuessMode` 变量控制初猜。

```orca
%scf
   Guess PAtom
end
```

下面分别介绍可用的初猜方法。相关关键词见 {numref}`tab:essentials.initialguess.keywords.simple` 和 {numref}`tab:essentials.initialguess.keywords.block`。

(sec:essentials.initialguess.hcore)=
## 单电子矩阵初猜（HCore）
```{index} HCore 初猜
```

最简单的初猜是将单电子矩阵对角化，得到起始轨道。这种做法虽然简单，效果却通常很差，因为所得轨道过于紧缩。

(sec:essentials.initialguess.projection)=
## 基组投影
```{index} 基组投影
```

其余初猜方法可能需要将初猜轨道投影到实际使用的基组上。ORCA 提供 `GuessMode FMatrix` 和 `GuessMode CMatrix` 两种方式。两者所得结果通常很相近。某些情况下 `GuessMode CMatrix` 可能更合适，而 `GuessMode FMatrix` 更简单、更快。简而言之，`FMatrix` 投影先定义一个有效单电子算符：

$$
\hat{f}=\sum\limits_p { \varepsilon_{p} a_{p}^{\dagger} a_{p} } 
$$ (eqn:essentials.initialguess.projection.projection)

求和遍及初猜轨道集中的全部轨道，$a_{p}^{\dagger}$ 表示在初猜 MO $p$ 上产生一个电子的算符，$a_{p}$ 为相应的湮灭算符，$\varepsilon_{i}$ 为轨道能量。在实际基组中将此有效单电子算符对角化，其本征向量即为目标基组中的初猜轨道。对大多数波函数，这种方法能给出相当合理的初猜。

`CMatrix` 较为复杂。它利用对应轨道理论分别拟合各 MO 子空间（占据、部分占据，或自旋向上和自旋向下的占据子空间）{cite}`amos1961proc,king1967chem`。拟合占据轨道后，从占据轨道空间的正交补中选取起始虚轨道。在某些情况下，尤其是重启 ROHF 计算时，这可能具有优势。除此之外，多数情况下预计 `CMatrix` 不会明显优于 `FMatrix`。

(sec:essentials.initialguess.pmodel)=
## PModel 初猜
```{index} PModel 初猜
```

PModel 初猜（在 `%scf` 块中设置 `Guess PModel`，或在关键词行写入 `!PModel`）通常效果很好。这种方法将球对称中性原子的密度叠加，以所得电子密度构建 Kohn--Sham 矩阵并将其对角化。原子密度已分别针对相对论和非相对论方法预先确定。此初猜适用于 Hartree--Fock 和 DFT 方法，不适用于半经验模型。由于构造过程较复杂，它需要一定的计算时间（通常少于一次 SCF 迭代）。模型密度覆盖周期表中的大多数元素，因此除非已有更准确的起始轨道，PModel 初猜通常是首选，尤其适合含重元素的分子。

(sec:essentials.initialguess.PAtom)=
## Hückel 与 PAtom 初猜
```{index} Hückel, PAtom
```

扩展 Hückel 初猜先在极小基组 STO-3G 下执行扩展 Hückel 计算，再使用上述两种方法之一将所得 MO 投影到实际基组。由于 STO-3G 基组的描述能力有限，Hückel 初猜的效果可能不佳。越来越多的证据表明，叠加原子密度能给出相当好的初猜。但原子密度法未考虑分子的实际形状，也较难为 ROHF 可靠地确定单占轨道，或为 UHF 构造合理的自旋密度。因此，ORCA 的默认初猜 `PAtom` 采用另一种做法：以原子 SCF 轨道构成极小基组，对*全部电子*进行 Hückel 计算。这些原子轨道已预先确定并存储在程序中。由此得到的原子周围的密度非常接近相应的原子密度，同一中心上的轨道彼此严格正交，初始电子分布已反映分子形状，ROHF 的单占轨道也有明确定义。

(sec:essentials.initialguess.restart)=
## 重启 SCF 计算
```{index} 重启 SCF
```

重启 SCF 计算时，读入先前计算的轨道信息往往很有帮助，并能节省时间。输入如下：

```orca
! MORead
%moinp "name.gbw"
```

对于单点计算，若存在同名 `.gbw` 文件，程序默认采用上述做法，见 {ref}`sec:essentials.initialguess.autostart`。

程序在每轮 SCF 迭代中都保存当前轨道。若作业异常中止，只需重新运行计算，便可利用现有 `.gbw` 文件从中止时的轨道重启。程序也尽可能保持不同版本的 `.gbw` 文件相互兼容。如果输入的 `.gbw` 文件来自较旧版本，可使用 `!Rescue MORead NoIter` 配合 `%moinp "name.gbw"` 生成当前版本的 `.gbw` 文件。启用 `!Rescue` 时，程序只从 `.gbw` 文件读取轨道系数，其余信息均从输入文件读取。因此务必确保旧 `.gbw` 文件与新输入使用相同的几何结构和基组。

在同一 ORCA 版本内，`name.gbw` 中保存的几何结构和基组都不必与当前计算完全相同。程序仅检查当前计算与 `name.gbw` 中的分子是否相符，随后执行相应的轨道投影。若两个基组相同，默认只对输入轨道重新正交化和归一化。可在 `% scf` 块中显式将 `GuessMode` 设为 `CMatrix` 或 `FMatrix` 来覆盖此默认行为。

:::{warning}
若已从基组中移除冗余分量（见 {ref}`sec:essentials.lindep`），切勿用 `!MORead NoIter` 读取先前计算的 SCF 轨道，否则将得到错误结果。此时若无法一次完成整个计算，可使用 `!MoRead`，但不要加 `!NoIter`。
:::

同时使用 `!MORead` 和 `%moinp` 时，先前计算的输入 `.gbw` 文件必须与新计算异名，因为程序在计算开始时就会写入新的 `.gbw` 文件。若两者同名，先前的 `.gbw` 文件将被覆盖，其中的信息会全部丢失。因此，若要以与先前计算同名的输入文件重启计算，须先重命名 `.gbw` 文件。先改名也是避免意外的好习惯，对耗时较长的计算尤为重要。也可以使用 [AutoStart 功能](sec:essentials.initialguess.autostart)，无需显式指定 `!MORead` 和 `%moinp`。

重启 SCF 计算还涉及积分的复用。若选择 `SCFMode = Conventional`，程序会将大量积分存入磁盘，计算这些积分可能相当耗时。通常程序在计算结束时删除这些积分。若下一项相关计算需要相同的积分，即*几何结构*、*基组*和*阈值* `Thresh` 均相同，复用已生成的积分会更快。在第一次计算的 `%scf` 块中设置 `KeepInts = true`，再在第二次计算的 `%scf` 块中设置 `ReadInts = true` 即可。若两次计算异名，还须用 `IntName = "FirstName"` 告知程序积分文件的名称。积分文件没有扩展名，其名称即先前输入文件名去掉 `.inp` 后的部分。

```orca
%scf
  KeepInts true         # Keep integrals on disk
  ReadInts true         # Read integrals from disk
  IntName  "MyInts"     # Name of the integral files without extension
end
```
:::{note}
使用旧积分文件重启计算时，用户须自行确认这些积分适用于当前任务，并对其使用负责。正确使用此功能可显著节省计算时间。
:::

(sec:essentials.initialguess.autostart)=
## AutoStart 功能
```{index} Autostart
```

旧版 ORCA 在运行开始时总会创建新的 GBW 文件，即使已有同名文件，或其中已保存了轨道。现在进行单点计算时，程序会自动检查是否存在同名 `.gbw` 文件；若存在，再检查其中是否含有轨道及重启所需的全部其他信息。若条件满足，就将 `Guess` 设为 `MORead`，把现有 `.gbw` 文件改名为 `BaseName.ges`，并将 `MOInp` 设为该文件名。若不希望使用 `AutoStart`，可在 `%scf` 块中设置 `AutoStart false`，也可在简单输入行中写入 `!NoAutoStart`。几何优化会忽略 `AutoStart`；此时可通过 `!MORead` 和 `%moinp` 读入先前保存在另一名称的 `.gbw` 文件中的已收敛轨道。

(sec:essentials.initialguess.changes)=
## 调整初猜 MO 顺序与打破初猜对称性

有时需要改变初猜 MO 的顺序，例如初猜给出了错误的占据方式，或希望利用先前计算的轨道收敛到另一个电子态。ORCA 的 `Rotate` 功能便于调整 MO 顺序，也可用于打破电子波函数的对称性等任务。`Rotate` 是 SCF 块中的子块，可对成对的 MO 进行线性变换。

```orca
%scf
  Rotate
   { MO1, MO2, Angle }
   { MO1, MO2, Angle, Operator1, Operator2 }
   { MO1, MO2} # Shortcut to swap MO1 and MO2. Angle=90 degrees.
  end
end
```

`MO1` 和 `MO2` 是两个待处理 MO 的编号。ORCA 从 0 开始为 MO 编号，因此编号为 1 的 MO 是*第二个* MO。`Angle` 是以度为单位的旋转角。旋转 90$^{\circ}$ 相当于交换两个 MO，旋转 45$^{\circ}$ 得到两个 MO 的 50:50 混合，旋转 180$^{\circ}$ 则改变相位。`Operator1` 和 `Operator2` 指定参与旋转的轨道集。在 UHF 计算中，自旋向上轨道对应算符 0，自旋向下轨道对应算符 1。RHF 和 ROHF 计算均只有一个轨道集。

`Rotate` 的用途之一是生成对称性破缺解，例如过渡金属二聚体的对称性破缺解。首先进行高自旋计算，然后找出成对的 MO，每对分别对应对称组合和反对称组合。以这些 MO 为初猜，对每一对旋转 45$^{\circ}$，使起始 MO 局域化。若体系存在对称性破缺解，顺利时用这一办法很有希望找到它。有关对称性破缺方法的详细说明见 {ref}`sec:spectroscopyproperties.magnx`。

(sec:essentials.initialguess.guessmix)=
## 自动打破初猜对称性

对于较简单的情形，还可使用 `!GUESSMIX` 关键词打破初猜对称性。它自动将 50% 的 α LUMO 混入 α HOMO，相当于仅对这两个轨道执行上述 45 度旋转。若目标是开壳层单重态，并且需要 α 和 β 轨道从不同初猜出发，此功能可能很有用。

可按如下方式控制具体的旋转角：

```orca
%scf
  GuessMix 75 # angle in degrees, default is 45
end
```

(sec:essentials.initialguess.scfguessenergy)=
## 仅计算输入密度的能量

若要读入先前的 SCF 结果，在保持轨道不变的情况下利用该密度重新计算能量或其他性质（例如 MP2 能量），可使用 `!CalcGuessEnergy NoIter`。
 
SCF 程序读取轨道、计算密度并构建一次求能量所需的 Fock 矩阵，随后直接进入后续计算，无需更新轨道。例如，这可用于将 DFT 轨道与 DLPNO-CCSD(T) 结合。解释所得结果时须谨慎，因为此时轨道已不再满足变分条件！

(sec:essentials.initialguess.keywords)=
## 关键词

(tab:essentials.initialguess.keywords.simple)=
:::{flat-table} 与初猜有关的简单输入关键词。
:header-rows: 1
:class: footnotesize
* - 关键词
  - 说明
* - `PAtom` 
  - 选择极化原子初猜
* - `PModel` 
  - 选择模型势初猜
* - `Hueckel` 
  - 选择扩展 Hückel 初猜
* - `HCore` 
  - 选择单电子矩阵初猜
* - `MORead` 
  - 读取先前计算的 MO（与 `%moinp "myorbitals.gbw"` 配合使用）
* - `AutoStart` 
  - 尝试从与当前作业同名的已有 GBW 文件启动（默认，仅适用于单点计算）
* - `NoAutoStart`
  - 禁用上述自动启动行为
* - `NoIter`
  - 将 SCF 迭代次数设为 0。与 MOREAD 配合使用时，程序将直接采用所提供的起始轨道。
* - `KeepInts`
  - 在常规积分模式下，计算完成后保留磁盘上的积分
* - `ReadInts`
  - 读取先前常规积分模式计算保存的积分（与 `%scf IntName "PreviousBaseName" end` 配合使用）
* - `CalcGuessEnergy`
  - 计算初猜轨道的能量（与 `NoIter` 配合使用）
:::

:::{tabularcolumns} \Y{0.30}\Y{0.22}\Y{0.48}
:::
(tab:essentials.initialguess.keywords.block)=
:::{flat-table} `%scf` 块中生成 SCF 初猜的输入关键词及选项。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `Guess`
  - `HCore`
  - 单电子矩阵初猜
* - 
  - `Hueckel`
  - 扩展 Hückel 初猜
* - 
  - `PAtom`
  - 极化原子密度初猜
* - 
  - `PModel`
  - 模型势初猜
* - 
  - `MORead`
  - 使用先前计算的轨道重启
* - `MOInp`
  - `"Name.gbw"`
  - 选择 `MORead` 时用于读取轨道的文件
* - `GuessMode`
  - `FMatrix`
  - Fock 矩阵投影
* - 
  - `CMatrix`
  - 对应轨道投影
* - `AutoStart`
  - `true`
  - 尝试使用同名已有 GBW 文件中的轨道（默认）
* - 
  - `false`
  - 不使用已有 GBW 文件中的轨道
:::
