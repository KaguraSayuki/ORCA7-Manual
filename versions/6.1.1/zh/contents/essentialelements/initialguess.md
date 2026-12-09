```{index} 初始猜测
```

(sec:essentialelements.initialguess)=
# SCF 计算的初猜选择与重启

初猜是每次 SCF 计算都要考虑的重要问题。合理的初猜能显著改善收敛性。ORCA 提供多种构造良好初猜的方法，也允许用户根据具体需要调整初猜。

也可在 `%scf` 块中通过 `Guess`、`MOInp` 和 `GuessMode` 变量控制初猜。

```orca
%scf
  Guess     HCore       # One electron matrix
            Hueckel     # Extended H\"uckel guess
            PAtom       # Polarized atomic densities
            PModel      # Model potential 
            MORead      # Restart from an earlier calc.
  MOInp     "Name.gbw"  # orbitals used for MORead
  GuessMode FMatrix     # FMatrix projection
            CMatrix     # Corresponding orbital projection
  AutoStart true        # try to use the orbitals from the existing
                        # GBW file of the same name (if possible)
                        # (default)
            false       # don't use orbitals from existing GBW file
end
```

(sec:essentialelements.initialguess.oneElectron)=
## 单电子矩阵初猜

最简单的初猜是将单电子矩阵对角化，得到起始轨道。这种做法虽然简单，效果却通常很差，因为所得轨道过于紧缩。

(sec:essentialelements.initialguess.projection)=
## 基组投影

其余初猜方法可能需要将初猜轨道投影到实际使用的基组上。ORCA 提供 `GuessMode FMatrix` 和 `GuessMode CMatrix` 两种方式。两者所得结果通常很相近。某些情况下 `GuessMode CMatrix` 可能更合适，而 `GuessMode FMatrix` 更简单、更快。简而言之，`FMatrix` 投影先定义一个有效单电子算符：

$$\hat{f}=\sum\limits_p { \varepsilon_{p} a_{p}^{\dagger} a_{p} } 
$$ (eqn:49)

求和遍及初猜轨道集中的全部轨道，$a_{p}^{\dagger}$ 表示在初猜 MO $p$ 上产生一个电子的算符，$a_{p}$ 为相应的湮灭算符，$\varepsilon_{i}$ 为轨道能量。在实际基组中将此有效单电子算符对角化，其本征向量即为目标基组中的初猜轨道。对大多数波函数，这种方法能给出相当合理的初猜。

`CMatrix` 较为复杂。它利用对应轨道理论分别拟合各 MO 子空间（占据、部分占据，或自旋向上和自旋向下的占据子空间）{cite}`amos1961proc,king1967chem`。拟合占据轨道后，从占据轨道空间的正交补中选取起始虚轨道。在某些情况下，尤其是重启 ROHF 计算时，这可能具有优势。除此之外，多数情况下预计 `CMatrix` 不会明显优于 `FMatrix`。

(sec:essentialelements.initialguess.PModel)=
## PModel 初猜

PModel 初猜通常效果很好，可在 `%scf` 块中指定 `Guess PModel`，也可直接在关键词行中指定 `!PModel`。该方法将球对称中性原子的电子密度叠加，再用所得密度构建 Kohn–Sham 矩阵并将其对角化。相对论和非相对论方法所用的原子密度均已预先确定。此初猜适用于 Hartree–Fock 和 DFT 方法，但不适用于半经验模型。由于构造过程较复杂，生成此初猜也需要一定的计算时间（通常少于一次 SCF 迭代）。周期表中大多数元素都有可用的模型原子密度，因此，除非已有更准确的起始轨道，通常首选 PModel 初猜，尤其是对于含重元素的分子。

(sec:essentialelements.initialguess.PAtom)=
## Hückel 与 PAtom 初猜

扩展 Hückel 初猜先在极小基组 STO-3G 下执行扩展 Hückel 计算，再使用上述两种方法之一将所得 MO 投影到实际基组。由于 STO-3G 基组的描述能力有限，Hückel 初猜的效果可能不佳。越来越多的证据表明，叠加原子密度能给出相当好的初猜。但原子密度法未考虑分子的实际形状，也较难为 ROHF 可靠地确定单占轨道，或为 UHF 构造合理的自旋密度。因此，ORCA 的默认初猜 `PAtom` 采用另一种做法：以原子 SCF 轨道构成极小基组，对*全部电子*进行 Hückel 计算。这些原子轨道已预先确定并存储在程序中。由此得到的原子周围的密度非常接近相应的原子密度，同一中心上的轨道彼此严格正交，初始电子分布已反映分子形状，ROHF 的单占轨道也有明确定义。

(sec:essentialelements.initialguess.restart)=
## 重启 SCF 计算

重启 SCF 计算时，读入先前计算的轨道信息往往很有帮助，并能节省时间。输入如下：

```orca
! moread
%moinp "name.gbw"
```

对于单点计算，如果存在同名 `.gbw` 文件，程序默认执行此操作，见 {ref}`sec:essentialelements.initialguess.autostart`。

程序在每轮 SCF 迭代中都会保存当前轨道。如果作业意外中止，只需重新运行计算，即可利用现有的 `.gbw` 文件从中止时的轨道重新开始。ORCA 也尽量保持不同版本的 `.gbw` 文件相互兼容。如果输入的 `.gbw` 文件来自较早版本，可将 `! rescue moread noiter` 与 `% moinp "name.gbw"` 配合使用，生成当前版本的 `.gbw` 文件。使用 `rescue` 关键词时，程序仅从 `.gbw` 文件读取轨道系数，其余信息均从输入文件读取。因此，请确保旧 `.gbw` 文件中的几何结构和基组与新输入文件中的一致。

使用同一 ORCA 版本时，`name.gbw` 中保存的几何结构和基组均不必与当前计算一致。程序只检查当前计算与 `name.gbw` 中的分子是否相符，然后采用一种可用的方法进行轨道投影。如果两个基组相同，程序默认只对输入轨道重新正交化和归一化。可在 `% scf` 块中将 `GuessMode` 显式设为 `CMatrix` 或 `FMatrix`，以覆盖该默认行为。

**如果已从基组中移除冗余分量（见 {ref}`sec:essentialelements.lindep`），则绝不能使用 `! moread noiter` 读取先前计算的 SCF 轨道，否则会得到错误结果。在这种情况下，如果无法一次完成整个计算，可使用 `! moread`（不加 `noiter`）。**

同时使用 `!moread` 和 `%moinp` 时，从先前计算读入的 `.gbw` 文件必须与新计算使用不同的基本名，因为程序在计算开始时就会写入新的 `.gbw` 文件。如果同名，先前计算的 `.gbw` 文件将被覆盖，其中的信息将全部丢失。因此，如果要用与先前计算同名的输入文件重启计算，必须先重命名 `.gbw` 文件。为避免意外，养成这一习惯很有必要，尤其是对于计算开销较大的作业。也可使用 [AutoStart 功能](sec:essentialelements.initialguess.autostart)，无需显式指定 `!moread` 和 `%moinp`。

重启 SCF 计算时还需注意积分的处理。如果选择 `SCFMode = Conventional`，程序会将大量可能耗时较长的积分存储在磁盘上。通常，计算结束时程序会删除这些积分。如果后续计算与前一次计算密切相关，需要相同的积分（即*几何结构*、*基组*和*阈值* `Thresh` 均相同），则复用先前生成的积分会更快。为此，在第一次计算的 `% scf` 块中设置 `KeepInts = true`，再在第二次计算的 `% scf` 块中设置 `ReadInts = true`。如果两次计算的名称不同，必须使用 `IntName = "FirstName"` 指定积分文件名。注意，积分文件没有扩展名，其名称即上一次计算的输入文件名去掉 `.inp` 后的部分。

```orca
%scf
  KeepInts true         # Keep integrals on disk
  ReadInts true         # Read integrals from disk
  IntName  "MyInts"     # Name of the integral files without extension
end
```

使用旧积分文件重启计算时，用户须自行确认这些积分适用于当前任务，并对其使用负责。正确使用此功能可显著节省计算时间。

(sec:essentialelements.initialguess.autostart)=
## AutoStart 功能

旧版 ORCA 在运行开始时总会创建新的 GBW 文件，无论是否已有同名文件，也无论其中是否存有轨道。现在，进行单点计算时，程序会自动检查是否存在同名 `.gbw` 文件。如存在，程序会检查其中是否包含轨道及重启所需的全部其他信息。若信息齐全，程序会将变量 `Guess` 设为 `MORead`，将现有 `.gbw` 文件重命名为 `BaseName.ges`，并将 `MOInp` 设为该文件名。如不需要 `AutoStart` 功能，可在 `%scf` 块中设置 `AutoStart false`，或在简单输入行中指定关键词 `!NoAutoStart`。注意，几何优化会忽略 `AutoStart`。此时可通过 `MORead` 和 `MOInp` 使用另一个不同名的 `.gbw` 文件中先前已收敛的轨道。

(sec:essentialelements.initialguess.changes)=
## 调整初猜分子轨道的顺序与打破初猜的对称性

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

(sec:essentialelements.initialguess.guessmix)=
## 自动打破初猜对称性

对于较简单的情形，还可使用 `!GUESSMIX` 关键词打破初猜对称性。它自动将 50% 的 α LUMO 混入 α HOMO，相当于仅对这两个轨道执行上述 45 度旋转。若目标是开壳层单重态，并且需要 α 和 β 轨道从不同初猜出发，此功能可能很有用。

可按如下方式控制具体的旋转角：

```orca
%scf
  guessmix 75 # angle in degrees, default is 45
end
```

(sec:essentialelements.initialguess.scfguessenergy)=
## 仅计算输入电子密度的能量

若要读入先前的 SCF 结果，保持轨道不变，并利用该电子密度重新计算能量或计算其他性质（如 MP2 能量），可使用标志 `!CALCGUESSENERGY NOITER`。 
 
SCF 程序读取轨道、计算密度并构建一次求能量所需的 Fock 矩阵，随后直接进入后续计算，无需更新轨道。例如，这可用于将 DFT 轨道与 DLPNO-CCSD(T) 结合。解释所得结果时须谨慎，因为此时轨道已不再满足变分条件！

(sec:essentialelements.initialguess.keywords)=
## 关键词

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:essentialelements.initialguess.keywords.simple)=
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
  - 常规模式计算结束后保留磁盘上的积分
* - `ReadInts`
  - 读取先前常规积分模式计算保存的积分（与 `%scf IntName "PreviousBaseName" end` 配合使用）
* - `CalcGuessEnergy`
  - 计算初猜轨道的能量（与 `NoIter` 配合使用）
:::
:::{raw} latex
\endgroup
:::
