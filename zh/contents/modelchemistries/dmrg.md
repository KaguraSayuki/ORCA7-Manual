(sec:modelchemistries.dmrg)=
```{index} DMRG, BLOCK 接口
```
# 密度矩阵重整化群（DMRG）

:::{important}
*ORCA 中的 `BLOCK` 程序仅可在 Linux 平台上使用！*
:::

`BLOCK` 是 Chan 课题组开发的密度矩阵重整化群（DMRG）算法实现。{cite}`chan2002jcp,chan2004jcp,gosh2008jcp,sharma2012jcp,sharma2011AnnRev` 使用程序的这一部分时，应引用上述文献。`BLOCK` 的运行依赖平台，以往曾有程序崩溃的报告。如遇此类问题，请联系 [`BLOCK` 开发者](https://github.com/sanshar/Block)。

DMRG 是一种变分波函数方法。它有三方面的用途：（i）高效处理大完全活性空间中的强相关；（ii）对于电子和轨道数都很多的问题，通过直接增加计算量系统地逼近 FCI 解；（iii）对于链、环等准一维分子，以多项式计算成本获得精确的电子相关描述。

与许多量子化学方法相比，DMRG 算法较为复杂，但 `BLOCK` 在实现上为简化操作投入了大量工作，使用户能够以黑箱方式运行。在多数情况下，只需指定一个关键词。

以下示例说明 DMRG 适合处理的问题。实际耗时取决于计算环境；在单个 12 核 Xeon Westmere 集群节点上，下列计算可在数小时至一天内完成：

- 完全活性空间（CAS）CI 计算：活性空间可达 30 个电子、30 个活性轨道，可同时求解 1--10 个目标态。例如，对 Jacobsen 催化剂可采用 32 个电子、25 个轨道的活性空间。

- 一维链状分子：“宽度”可达 4 个轨道，轨道总数约为 100。例如，4$\times$25 石墨烯纳米带的 $\pi$ 活性空间。

- 对电子数少于 20、轨道数至多为 100 的分子求 FCI 基准解，例如在 D$_{\text{2h}}$ 对称性下，以 cc-pVTZ 基组计算 C$_2$（60 个轨道中有 12 个电子）。

- 能量差或总能量的精度约为 1 kcal/mol。

以下计算也可用 `BLOCK` 完成，但难度较高，需要较大内存（例如每核最多 8 GB）和较长时间（例如使用最多 6 个 12 核 Xeon Westmere 节点，耗时从一天到一周以上）：

- 对约含 40 个电子和 40 个活性轨道的活性空间进行完全活性空间（CAS）CI 计算，求少数几个目标态。例如，计算 Fe(II)-卟吩时，将 Fe 3d、4d 轨道以及卟吩的全部 $\pi$ 和 $\sigma$ 给体轨道纳入活性空间（38 个轨道中有 40 个电子）；又如，对 \[Fe$_4$S$_4$(SCH$_3$)$_4$\]$^{2-}$ 选取 Fe 3d 和 S 3p 轨道作为活性空间。

- 一维链状分子，“宽度”可达 6 个轨道，总轨道数约为 100。

- 为小分子求高精度 FCI 基准解，例如用 cc-pVDZ 基组计算丁二烯（82 个轨道中有 22 个电子）。

- 能量差或总能量的精度约为 1 kcal/mol。

若上述计算符合你的研究需要，可以尝试使用 `BLOCK` 进行 DMRG 计算。

(sec:modelchemistries.dmrg.capabilities)=
## 技术能力

目前 `BLOCK` 实现了以下功能：

- 适用于量子化学哈密顿算符的高效 DMRG 算法

- 完全自旋适配（SU(2) 对称性）和阿贝尔点群对称性

- 通过态平均处理激发态

独立版 `BLOCK` 的功能可能比外部接口提供的更多。详情见 `BLOCK` 网站 {cite}`chan`。

(sec:modelchemistries.dmrg.howtocite)=
## 文献引用

如果使用 `BLOCK` 取得了研究成果，请在发表时引用以下论文：

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

chan2002jcp
chan2004jcp
gosh2008jcp
sharma2012jcp
```

关于 DMRG 在量子化学中的应用，还可参阅下列 Chan 和 Sharma 的综述及其中的参考文献。

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

sharma2011AnnRev
```

(sec:modelchemistries.dmrg.commands)=
## 基本用法

在 ORCA 中，通过 CASSCF 模块调用 `BLOCK` 程序。`BLOCK` 可按两种模式运行：CASCI 模式（不优化轨道）和 CASSCF 模式。设置 `MaxIter 1` 即可启用 CASCI 模式。

```orca
%casscf
  MaxIter 1 # remove if doing CASSCF
  CIStep DMRGCI
  ...
end
```

对于小分子的 CASCI 计算，有时可以将所有轨道纳入相关处理。一般而言，与标准 CASSCF 计算相同，用户需要自行选取合理的活性空间来处理电子相关（参见有关 CASSCF 的 {ref}`sec:modelchemistries.dmrg.commands.casscf`）。

选定参与相关计算的轨道并指定波函数的对称性和量子数后，DMRG 的精度主要取决于两个因素：保留的重整化态数上限 $M$，以及轨道的排列顺序和局域化方式。

DMRG 计算中最重要的参数是重整化态数 $M$。它决定了波函数展开的最大规模，在重整化基中的展开长度为 $O(M^2)$。随着 $M$ 增大，DMRG 能量收敛至精确极限（FCI 或 CASCI）。

DMRG 将轨道映射到一维格点上，因此将相互作用强的轨道相邻放置效果最好。一般而言，DMRG 能量对活性空间内的轨道旋转不具不变性；在给定 $M$ 下，调整轨道的旋转和排序可改善所得能量。随着 $M$ 增大，DMRG 能量对轨道排序和局域化的敏感性逐渐降低。

为减少波函数优化的步数，通常宜先用较小的 $M$ 进行计算，再逐步将 $M$ 增至最终上限。这一优化过程由*扫描计划*控制，它指定在 $M$ 的各个中间值上进行多少个优化步（扫描）。

以上设置可能使 DMRG 看起来比常规量子化学计算复杂。不过，`BLOCK` 提供了一套默认设置，无需手动指定上述参数。我们强烈建议先*采用默认设置*熟悉 `BLOCK`。默认模式下，程序使用 Fiedler 向量法 {cite}`Fiedler1973,Fiedler1975,Atkins1998,Barcza2011` 自动排列轨道，并自动设置扫描计划。

以下是 C$_2$ 分子的默认 CASCI 计算示例，在 VTZ 基组下对全部电子进行相关处理：

```orcainput
! cc-pVTZ Pal4

%maxcore 16000

%casscf
  NEl 8
  NOrb 58
  NRoots 1
  Mult 1
  MaxIter 1
  CIStep DMRGCI
  DMRG
    MaxM 5000
  end
end

*XYZ 0 1
C 0 0 -0.621265
C 0 0  0.621265
*
```

熟悉默认模式后，建议尝试局域化轨道。DMRG 通常受益于局域化轨道，除非利用分子的高对称性（如 D$_{2h}$ 对称性）可获得足以抵消这一优势的计算收益。推荐采用“分别局域化”的轨道，即分别对占据轨道和虚轨道作局域化。{ref}`sec:modelchemistries.dmrg.example.porphine` 给出了卟吩分子的示例：采用 cc-pVDZ 基组和默认 DMRG 设置，对完整 $\pi$ 空间（24 个轨道中有 26 个电子）进行相关处理。

给定 `MaxM` 时，将 DMRG 严格收敛（例如达到默认容差 `1e-9`）可能相当耗时。要缩短计算时间，可用 `SweepTol` 放宽默认的扫描容差，或用 `MaxIter` 限制扫描迭代次数。

(sec:modelchemistries.dmrg.commands.casscf)=
### 轨道优化

如上所述，在 CASSCF 计算中将 `BLOCK` 程序用作 `CIStep`，即可在 DMRG 中优化轨道。这里指外部或内部空间与活性空间之间的轨道混合，应与活性空间内部的轨道旋转及排序区分开来。目前这种 `CIStep` 尚不支持自旋密度及相关性质。

优化时，活性轨道应与前一次迭代的对应轨道保持重叠，并维持其顺序。该约束由 `ActConstrains` 控制，默认启用。

```orca
%casscf
  ActConstrains 1 # maintain shape and ordering of active orbitals
  ...
end
```

带轨道优化的 DMRG 计算通常成本较高。因此，往往最好先用较小的 `MaxM` 优化轨道（可采用默认的 `MaxM = 25` 及相应扫描计划），再用较大的 `MaxM` 进行最终的单点计算。

(sec:modelchemistries.dmrg.commands.advancedoptions)=
### 高级选项

有时需要更细致地控制 DMRG 计算。全部关键词见下文的*`BLOCK` 完整选项表* {ref}`sec:modelchemistries.dmrg.commands.block`。使用 `StartM` 可更改 DMRG 的初始态数，也可手动指定整个扫描计划。例如：

```orca
%casscf
  ...
  DMRG
    MaxIter          14
    Switch_Rst       1e-3
    TwoDot_to_OneDot 12
    NSchedule        3
    Sche_Iteration   0,     4,    8
    Sche_M          50,   100,  500
    Sche_SweepTol 1e-4,  1e-6, 1e-9
    Sche_Noise    1e-8, 1e-11,  0.0
  end
end
```

上述命令的含义如下：

- `MaxIter` 指定 DMRG 扫描次数的上限。

- `NSchedule` 指定扫描计划中将要给出的参数组数。

- `Sche_Iteration` 指定在哪一轮扫描时更改计算参数，扫描编号从 0 开始。

- `Sche_M` 指定各轮扫描保留的重整化态数。

- `Sche_SweepTol` 指定 Davidson 算法的容差。

- `Sche_Noise` 指定每轮扫描中加入的微扰噪声量。

- `TwoDot_to_OneDot` 指定从双格点算法切换至单格点算法的扫描轮次。建议先使用双格点算法，达到最大的 $M$ 后再扫描几轮，然后切换至单格点算法。若希望全程只用其中一种算法，将 `TwoDot_to_OneDot` 行替换为 `TwoDot 1` 或 `OneDot 1`。

- `Switch_Rst` 定义轨道梯度的切换阈值。低于此阈值时，DMRG 转用单格点算法，并从上一次的算符和波函数重新启动。这对于避免轨道优化中的能量振荡十分重要。

默认的 DMRG 扫描计划根据计算模式自动选择。CASCI 和 CASSCF 分别采用各自预定义的扫描计划。

CASCI 模式从指定的 `StartM` 开始（默认取 250，扫描 8 轮），随后增至 1000（扫描 8 轮），之后每 4 轮迭代增加 1000，直至达到 `MaxM`。达到 `MaxM` 后再扫描两轮，算法便从双格点切换到单格点。

CASSCF 模式下，在轨道优化中使波函数对轨道旋转收敛所需的重整化态数要少得多。因此默认计划从 `StartM` 开始（默认取 25，扫描 2 轮），每 2 轮扫描将态数加倍，直至达到 `MaxM`。算法随后在 `MaxM` 下继续扫描，每 2 轮将 Davidson 容差 `Sche_SweepTol` 和噪声水平 `Sche_Noise` 同时减至原来的十分之一，直至 `Sche_SweepTol` 小于 `SweepTol`。

为更好地控制轨道顺序，程序还提供了针对加权交换矩阵进行最小化的遗传算法。该算法所得排序通常优于默认排序，但轨道数很多时，排序本身也可能相当耗时。可用以下设置启用遗传算法：

```orca
%casscf
  ...
  DMRG
    Auto_Ordering GAOpt
  end
end
```

将上述设置放在 `%casscf` 输入块中。

(sec:modelchemistries.dmrg.commands.troubleshooting)=
### 故障排查

DMRG 最常见的两个问题是：（i）随 `MaxM` 增大，收敛速度低于预期；（ii）扫描陷入局部极小值。问题（i）取决于轨道的选择和排序。可启用遗传算法进行轨道排序，以改善收敛。

如果怀疑出现问题（ii），最简单的做法是用 `StartM` 增加初始态数（例如由 500 增至 1000）。有时也可通过提高扫描计划中的噪声（例如增至 10 倍）避免局部极小值。要判断是否陷入局部极小值，可进行 DMRG 外推（见 `BLOCK` 网站上的详细手册）。

当前的 DMRG-SCF 根据 Hartree--Fock 占据情况确定活性轨道的输入顺序，即使最终采用正则轨道或分别局域化的正则轨道也是如此。该设置由 `HF_Occ` 指定，默认根据单电子积分确定 Hartree--Fock 占据情况。其他确定占据情况的方法见 {ref}`sec:modelchemistries.dmrg.commands.block`。

有时相邻 SCF 迭代之间的能量会振荡。这一非线性数值行为通常出现在最后几轮迭代中，最可能的原因是多体基不完备，使分块与截断过程丢失了某种量子数分布（如粒子数、不可约表示和自旋）。另一方面，使用少量重整化态时，这种量子数丢失也是 DMRG-SCF 势能曲线上能量不连续的主要来源。

为避免这些问题，当前版本的 DMRG-SCF 会锁定量子态的数目。当轨道梯度低于 `Switch_Rst` 定义的阈值（默认为 0.001）时，锁定机制启动。随后 DMRG 以先前的算符和波函数为起点，不再加入微扰噪声。锁定量子态并重启 DMRG 波函数既能使能量平稳收敛，也能减少迭代次数。当 $M$ 很小时，最终能量的末几位取决于从何处开始锁定，因此具有一定的任意性。不建议在迭代中过早锁定，否则轨道解可能陷入局部极小值。最后，可用足够多的重整化态进行 DMRG 计算以检查所得轨道的质量。采用默认 `Switch_Rst` 时，DMRG-SCF 所得轨道通常足以重现 CASSCF 能量。


(sec:modelchemistries.dmrg.example.porphine)=
## 卟吩 $\pi$ 活性空间计算示例

本例逐步说明如何将卟吩分子的 $\pi$ 轨道局域化，并进行 CASSCF-DMRG 计算。应先取得初始轨道，旋转待局域化的轨道，然后将其局域化，最后进行 CASSCF 计算。第一个输入文件列出完整坐标，其余示例用 $\left[\dots\right]$ 省略坐标；实际输入时每次均须包含坐标。

1. 首先获得 RHF 轨道：

   ```orcainput
   # To obtain RHF orbitals
   ! cc-pVDZ

   *XYZ 0 1
   N      2.10524     -0.00000     0.00000
   N     -0.00114      1.95475    -0.00000
   N     -2.14882      0.00000    -0.00000
   N     -0.00114     -1.95475     0.00000
   C      2.85587     -1.13749    -0.00000
   C      2.85587      1.13749     0.00000
   C      1.02499      2.75869    -0.00000
   C     -1.10180      2.78036     0.00000
   C     -2.93934      1.13019    -0.00000
   C     -2.93934     -1.13019     0.00000
   C     -1.10180     -2.78036    -0.00000
   C      1.02499     -2.75869     0.00000
   C      4.23561     -0.67410    -0.00000
   C      4.23561      0.67410     0.00000
   C      0.69482      4.18829    -0.00000
   C     -0.63686      4.14584    -0.00000
   C     -4.25427      0.70589    -0.00000
   C     -4.25427     -0.70589     0.00000
   C     -0.63686     -4.14584     0.00000
   C      0.69482     -4.18829     0.00000
   H      5.10469     -1.31153     0.00000
   H      5.10469      1.31153    -0.00000
   H      1.36066      5.02946     0.00000
   H     -1.28917      5.00543     0.00000
   H     -5.12454      1.34852     0.00000
   H     -5.12454     -1.34852    -0.00000
   H     -1.28917     -5.00543    -0.00000
   H      1.36066     -5.02946    -0.00000
   C      2.46219      2.41307     0.00000
   C     -2.39783      2.44193     0.00000
   C     -2.39783     -2.44193    -0.00000
   C      2.46219     -2.41307    -0.00000
   H      3.18114      3.22163    -0.00000
   H     -3.13041      3.24594    -0.00000
   H     -3.13041     -3.24594     0.00000
   H      3.18114     -3.22163     0.00000
   H      1.08819      0.00000    -0.00000
   H     -1.13385     -0.00000     0.00000
   *
   ```

2. 接着交换具有 $\pi$ 特征的轨道，使它们在活性空间中相邻（可查看 MO 系数来识别 $\pi$ 轨道）。相邻排列后，下一步即可方便地对它们作局域化。

   ```orca
   # To rotate the orbitals (so that we can localize them in the next step)
   ! cc-pVDZ MORead NoIter

   %moinp "porphine.gbw"

   %scf
     Rotate
       # Swap orbitals
       {70, 72}
       {65, 71}
       {61, 70}
       {59, 69}
       {56, 68}
       {88, 84}
       {92, 85}
       {93, 86}
       {96, 87}
       {99, 88}
       {102, 89}
       {103, 90}
       {104, 91}
     end
   end

   *XYZ 0 1
   [...]
   *
   ```

3. 旋转轨道后，使用 `orca_loc` 程序将 13 个占据 $\pi$ 轨道局域化。输入文件如下。

   ```orca
   porphine_rot.gbw
   porphine_loc.gbw
   0
   68
   80
   120
   1e-3
   0.9
   0.9
   1
   ```

4. 占据轨道局域化后，再次使用 `orca_loc` 将 11 个虚 $\pi$ 轨道局域化。输入文件如下。

   ```orca
   porphine_loc.gbw
   porphine_loc2.gbw
   0
   81
   91
   120
   1e-3
   0.9
   0.9
   1
   ```

5. 完成上述步骤后即可进行 CASSCF-DMRG 计算。标准输入文件如下。

   ```orca
   ! cc-pVDZ MORead Pal4

   %moinp "porphine_loc2.gbw"

   %maxcore 16000

   %casscf
     NEl 26
     NOrb 24
     NRoots 1
     CIStep DMRGCI
   end

   *XYZ 0 1
   [...]
   *
   ```


(sec:modelchemistries.dmrg.commands.block)=
## 关键词

下面列出 ORCA 接口中所有与 `BLOCK` 有关的选项。


:::{tabularcolumns} \Y{0.18}\Y{0.22}\Y{0.16}\Y{0.44}
:::
(tab:modelchemistries.dmrg.keywords.combined)=
:::{flat-table} `%casscf` 块及其 `DMRG` 子块中与 DMRG 计算有关的关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 子选项
  - 说明

* - {cspan}`3` **CASSCF 设置**

* - `CIStep`
  - `DMRGCI`
  -
  - 使用 `BLOCK` 作为 CI 求解器

* - `MaxIter`
  - `1`
  -
  - 在 CASCI 模式下设置 `MaxIter 1`，以禁用轨道优化

* - `ActConstrains`
  - `1`
  -
  - 在轨道优化过程中保持活性轨道的形状和顺序

* - {cspan}`3` **可选 DMRG 设置（DMRG 子块）**

* - `DMRG` ... `end`
  -
  -
  - 开始和结束 DMRG 设置子块

* - 
  - `StartM`
  - `25`
  - CASSCF 模式下，扫描计划开始时为单个根保留的重整化态数。CASCI 模式下为 `250`。

* -
  - `MaxM`
  - `25`
  - CASSCF 模式下为单个根保留的重整化态数上限。CASCI 模式下为 `250`。

* -
  - `DryRun`
  - `false`
  - 仅生成 `BLOCK` 的输入文件

* -
  - `SweepTol`
  - `1e-9`
  - 扫描的能量容差

* -
  - `Auto_Ordering`
  - `Fiedler`
  - 默认让 `BLOCK` 使用 Fiedler 向量法优化活性轨道的排序

* -
  -
  - `NoReorder`
  - 跳过轨道重排

* -
  -
  - `GAOpt`
  - 让 `BLOCK` 使用遗传算法优化活性轨道的排序

* -
  - `HF_Occ`
  - `0`
  - 由用户手动定义初始 Hartree--Fock 占据情况

* -
  -
  - `1`
  - 默认根据单电子积分的值确定初始 Hartree--Fock 占据情况

* -
  -
  - `2`
  - 根据正则轨道的能量顺序确定初始 Hartree--Fock 占据情况

* -
  - `TwoDot_to_OneDot`
  - `1`
  - 从双格点形式切换到单格点形式

* -
  - `OneDot`
  - `0`
  - 仅使用单格点形式；仅适用于 CASCI 模式

* -
  - `TwoDot`
  - `0`
  - 仅使用双格点形式；仅适用于 CASCI 模式

* -
  - `Switch_Rst`
  - `1e-3`
  - 轨道梯度阈值；低于此值时，DMRG 读取先前的波函数并切换至单格点形式

* -
  - `WarmUp`
  - `1`
  - Wilson 预热方式。预热时，使用系统相邻 `n` 个格点的完整组态空间作为环境态。

* -
  -
  - `2`
  -

* -
  -
  - `3`
  - 默认值

* -
  -
  - `4`
  -

* -
  - `NonSpinAdapted`
  - `0`
  - 默认使用自旋适配的 DMRG

* -
  -
  - `1`
  - 使用非自旋适配的 DMRG，可计算自旋密度

* - {cspan}`3` *定义 DMRG 扫描计划*

* -
  - `MaxIter`
  - `14`
  - DMRG 迭代或扫描次数上限的示例值

* -
  - `NSchedule`
  - `-1`
  - 在 CASSCF 模式下使用默认扫描计划（CASCI 模式下取 `0`）。取值 > 0 时，表示手动指定的参数组数，此时所有扫描参数均须手动设置。

* -
  - `Sche_Iteration`
  - `0, 4, 8`
  - 向量，列出更改扫描参数的各轮扫描编号

* -
  - `Sche_M`
  - `50, 100, 500`
  - 向量，列出手动扫描计划中对应的 `M` 值

* -
  - `Sche_SweepTol`
  - `1e-4, 1e-6, 1e-9`
  - 向量，列出手动扫描计划中的扫描容差

* -
  - `Sche_Noise`
  - `1e-8, 1e-11, 0.0`
  - 向量，列出手动扫描计划中的噪声水平

* - {cspan}`3` *为 DMRG-NEVPT2 单独定义 MaxM*

* -
  - `NEVPT2_MaxM`
  - `25`
  - DMRG-NEVPT2 的重整化态数上限；默认为 `MaxM`

:::
