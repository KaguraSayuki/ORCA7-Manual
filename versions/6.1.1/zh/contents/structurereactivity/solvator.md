```{index} SOLVATOR
```

(sec:structurereactivity.solvator)=
# SOLVATOR：自动显式溶剂化

SOLVATOR 算法可自动向给定体系添加显式溶剂分子。SOLVATOR 默认使用 [DOCKER](sec:structurereactivity.docker) 算法。若需添加大量溶剂分子，可使用速度很快但精度较低的[随机方法](sec:structurereactivity.solvator.stochastic)。[ALPB 溶剂化模型](sec:modelchemistries.semiempirical.xtb.solvation) 用于在生成的团簇周围构建隐式连续介质溶剂环境。目前，SOLVATOR **仅**适用于 [GFN-xTB 和 GFN-FF 方法](sec:modelchemistries.semiempirical.xtb)。所有可用关键词和选项见 {numref}`sec:structurereactivity.solvator.keywords`。

:::{note}
  与 ORCA 6.0 相比，ORCA 6.1 中 DOCKER 的速度和精度均有显著提升。这些改进也可能使 SOLVATOR 的结果发生变化，原因在于计算精度进一步提高。
:::

(sec:structurereactivity.solvator.basicusage)=
## 基本用法

在 `%SOLVATOR` 块中用 `NSOLV <integer>` 指定溶剂分子数，即可调用默认的 SOLVATOR 算法。可用简单输入关键词 `!ALPB(<solvent>)` 从 ORCA 内置溶剂库中选择要添加的溶剂（参见 {numref}`tab:modelchemistries.semiempirical.xtb.solvation.solvents`），也可提供[自定义溶剂](sec:structurereactivity.solvator.customsolvents)。

:::{important}
* SOLVATOR 默认使用 `CLUSTERMODE DOCKING`，其设置等同于 `!QUICKDOCK`（参见 [DOCKER](sec:structurereactivity.docker)）。若需更准确的结果，可使用 `!NORMALDOCK` 甚至 `!COMPLETEDOCK`，但计算会慢得多。 
* 对接过程的所有选项均可通过 `%DOCKER` 块控制，详见 {numref}`sec:structurereactivity.docker`。
* 溶剂对接时，`%GEOM` 块中指定的所有选项（如[约束](sec:structurereactivity.geomopt.constrained)）均会生效，但这些选项只能针对溶质设置。
:::

```orca
!GFN2-XTB ALPB(<solvent>)

%SOLVATOR
   NSOLV <integer>
END
```

以下简单示例使用默认设置和 GFN2-xTB 方法，向一个组氨酸分子添加三个水分子。

```orcainput
!GFN2-XTB ALPB(WATER) PAL16

%SOLVATOR 
   NSOLV 3 
END

* XYZ 0 1
  N     0.885996   -0.961304   -0.120339
  C     1.798313    0.104987    0.275069
  C     1.249714    0.744242    1.567548
  O     1.573032    1.831447    1.951866
  C     2.049102    1.187937   -0.781297
  C     2.714441    0.645674   -1.999072
  N     2.728606    1.335092   -3.185194
  C     3.401683    0.571600   -4.081842
  N     3.805612   -0.545068   -3.552995
  C     3.389082   -0.516790   -2.258890
  O     0.397674   -0.041862    2.212628
  H     0.272440   -0.853698    1.671197
  H     1.339440   -1.612664   -0.750009
  H     0.086389   -0.572348   -0.612909
  H     2.756495   -0.353470    0.548654
  H     2.661849    1.969568   -0.321790
  H     1.092545    1.646672   -1.057454
  H     2.328734    2.246496   -3.338113
  H     3.566873    0.866218   -5.098496
  H     3.616501   -1.333139   -1.602802
*
```

输出给出所选溶剂及其尺寸信息、待添加的分子数和计算方法。程序还会打印内置数据库中的溶剂结构。

```orca
                       *****************
                       * ORCA Solvator *
                       *****************

Solvent chosen:                                WATER
Solvent radius:                                .... 1.69 Angs
Solvent max dimensions (x,y,z):                .... 2.73, 2.32, 1.52 Angs
Number of solvent molecules to be added:       .... 3 molecules
Method used to add the solvent:                .... docking
Number of atoms of solvent molecule:           .... 3 atoms
Coordinates of solvent in Angstroem:

   O    0.000014   0.401429   0.000000
   H    0.765192  -0.200729   0.000000
   H   -0.765206  -0.200700   0.000000

Solute radius:                                 .... 5.27 Angs
Ellipsoid potential radii:                     .... 8.37, 6.28, 5.76 Angs
```

程序逐个报告添加溶剂分子的过程，并将最终结构写入 `basename.solvator.xyz`。中间文件 `basename.solvator.solventbuild.xyz` 则依次记录每添加一个溶剂分子后的结构。输出中的 `Einter` 是 SOLVATOR 调用 DOCKER 得到的相互作用能，`dE` 是当前与上一步 `Einter` 的差值。

```orca
Adding solvent molecules to the solute         ....


      Iter       Energy      Einter          dE          Time
                  (Eh)     (kcal/mol)    (kcal/mol)     (min)
      -------------------------------------------------------
         1    -39.452446    -4.331670     -4.331670      0.26
         2    -44.544347    -4.316639      0.015031      0.34
         3    -49.636018    -4.171990      0.144649      0.40

Final radius after microsolvation:             .... 4.88 Angs
Time needed for microsolvation   :             .... 60.54 s
Final structured saved to        :             HIS.solvator.xyz

                ****ORCA-SOLVATOR TERMINATED NORMALLY****
```

:::{note}
与 [DOCKER](sec:structurereactivity.docker) 不同，SOLVATOR 算法默认冻结溶质。在 `%SOLVATOR` 块中设置 `FIXSOLUTE FALSE` 可解除冻结。
:::

按此方法生成的溶剂化组氨酸分子见 {numref}`fig:solvator_HIS_water`。

(fig:solvator_HIS_water)=
:::{figure} ../../images/solvator_HIS_water.*
:width: 70%
SOLVATOR 在组氨酸周围添加的三个水分子。
:::

(sec:structurereactivity.solvator.customsolvents)=
## 自定义溶剂

SOLVATOR 方法本身不依赖于溶剂种类，原则上也可使用任何其他溶剂。若 ORCA 的[内置溶剂数据库](tab:modelchemistries.semiempirical.xtb.solvation.solvents) 中没有所需溶剂，可在 `%SOLVATOR` 块中通过 `SOLVENTFILE` 关键词指定 `.xyz` 格式的自定义溶剂分子文件。

```orca
%SOLVATOR 
   SOLVENTFILE "solvent_file_name.xyz" 
END
```

与 [DOCKER](sec:structurereactivity.docker) 相同，可在 `solvent_file_name.xyz` 的注释行用两个整数分别指定溶剂的 `charge` 和 `multiplicty`（默认为中性闭壳层）。由于 `ALPB` 方法的[可用溶剂](tab:modelchemistries.semiempirical.xtb.solvation.solvents) 有限，应选用介电常数最接近的可用溶剂，以其介电常数近似目标溶剂的 $\epsilon$。目前 ALPB 不支持自定义介电常数。

例如，提供 `isopropanol.xyz` 文件即可使用异丙醇作为溶剂。此时用乙醇的介电常数近似异丙醇的介电常数。由于 ALPB 本身是较粗略的隐式溶剂化模型，两者所得结果足够接近。生成的团簇见 {numref}`fig:solvator_HIS_isoprop`。

```orca
12
0 1
C         -3.79410        2.24670       -0.09622
C         -3.45574        0.76660       -0.18820
H         -2.94382        2.85306       -0.42645
H         -4.00575        2.53923        0.93817
H         -4.66172        2.49512       -0.71492
C         -4.60559       -0.10847        0.28691
H         -4.84802        0.09429        1.33594
H         -4.32886       -1.16657        0.22730
H         -5.50341        0.05251       -0.31744
O         -2.30376        0.49878        0.60542
H         -3.20686        0.51239       -1.22373
H         -2.51694        0.72259        1.52758
```

```orca
!GFN2-XTB ALPB(ETHANOL) PAL16

%SOLVATOR 
   SOLVENTFILE "isopropanol.xyz" 
   NSOLV 3 
END

* XYZFILE 0 1 HIS.xyz
```

(fig:solvator_HIS_isoprop)=
:::{figure} ../../images/solvator_HIS_isoprop.*
:width: 70%
SOLVATOR 添加的三个异丙醇分子。
:::


(sec:structurereactivity.solvator.stochastic)=
## 随机方法

若需添加大量显式溶剂分子，`STOCHASTIC` 模式会快得多。在 `%SOLVATOR` 块中使用 `CLUSTERMODE STOCHASTIC` 关键词即可启用该模式。

:::{warning}
 `CLUSTERMODE STOCHASTIC` 是一种概率方法，精度远低于 `CLUSTERMODE DOCKING`，但在许多应用中仍很有用。
:::

```orca
!GFN2-XTB ALPB(WATER) PAL16

%SOLVATOR 
    NSOLV       100 
    CLUSTERMODE STOCHASTIC
END

* XYZFILE 0 1 HIS.xyz
```

输出与默认方法的输出略有不同。本例仅用数秒便在组氨酸分子周围添加了 100 个水分子（{numref}`fig:solvator_HIS_100water`）。

```orca
Solvent chosen:                                WATER
Solvent radius:                                .... 1.69 Angs
Solvent max dimensions (x,y,z):                .... 2.73, 2.32, 1.52 Angs
Number of solvent molecules to be added:       .... 100 molecules
Method used to add the solvent:                .... stochastic
Number of atoms of solvent molecule:           .... 3 atoms
Coordinates of solvent in Angstroem:

   O    0.000014   0.401429   0.000000
   H    0.765192  -0.200729   0.000000
   H   -0.765206  -0.200700   0.000000

Solute radius:                                 .... 5.27 Angs
Adding solvent molecules to the solute         ....

      Iter     Target function   Time
                  (Coulomb)     (min)
      -------------------------------
         1     -4.659435e-07     0.00
         2     -4.604606e-07     0.00
         3     -2.519684e-07     0.00
      (...)
      
Final radius after microsolvation:             .... 9.79 Angs
Time needed for microsolvation   :             .... 5.11 s
Final structured saved to        :             HIS_STOCHASTIC.solvator.xyz

                ****ORCA-SOLVATOR TERMINATED NORMALLY****
```

(fig:solvator_HIS_100water)=
:::{figure} ../../images/solvator_HIS_100water.*
:width: 70%
使用 `CLUSTERMODE STOCHASTIC` 在组氨酸周围添加的 100 个水分子。
:::

(sec:structurereactivity.solvator.stochastic.details)=
### 随机方法的细节

`CLUSTERMODE STOCHASTIC` 主要通过随机试探确定溶剂分子的位置。算法在一个简单的势函数中利用自洽 EEQ 电荷信息{cite}`caldeweyher2019`，引导极性分子采取更合理的位置。

在尝试放置溶剂分子并检查有无原子碰撞之后，首先计算溶剂与溶质之间的静电能：

$$
E_{elec} = \sum_{A}^{solute} \sum_{B}^{solvent} \frac {Q_A Q_B} { R_{AB} 4 \pi \epsilon_{solv}} ,
$$ (eq:solvator_pot)

再利用溶质原子与溶剂原子之间的最短距离 $R_{min}$ 对上式进行阻尼，得到待最小化的目标函数（$V$）：

$$\begin{aligned}
V    &= E_{elec}e^{-R_{min}^2}  && \text{ if } E_{elec} < 0 \\
     &= R_{min} &&  \text{otherwise},
\end{aligned}
$$ (eq:solvator_errorfnct)

对于给定溶质，`STOCHASTIC` 模式随后寻找使 $V$ 最小的溶剂分子位置。引入阻尼函数是为了确保以下条件成立：

1. 使静电相互作用随距离迅速衰减；
2. 使排斥能足够不利，从而在排斥区只需考虑距离。

这样，溶剂分子会尽可能靠近溶质，同时使静电相互作用尽可能强。由此形成的溶剂壳层在形态上接近更精细计算的预期结果，而计算成本几乎为零。

每添加一个溶剂分子后，程序将所找到的最佳 $V$ 值输出为 `Target function`：

```orca
      Iter     Target function   Time
                                (min)
      -------------------------------
         1     -4.342597e-07     0.00
         2     -3.166857e-07     0.00
         3     -4.814590e-08     0.00
```

使用 [`DROPLET` 模式](sec:structurereactivity.solvator.droplets) 时，$R_{min}$ 的定义由最近原子对间的距离改为到溶质几何中心的距离。

若因某种原因希望略去静电项，只需设置 `%SOLVATOR USEEEQCHARGES FALSE END`。今后还将支持其他电荷模型。

(sec:structurereactivity.solvator.droplets)=
## 构建液滴

:::{warning}
液滴模式及其变体仅适用于 [`CLUSTERMODE STOCHASTIC`](sec:structurereactivity.solvator.stochastic)。
:::

常规随机方法会依照溶质的形状和拓扑结构，在其周围生成溶剂化层。如有需要，可启用 `DROPLET` 模式生成球形液滴。液滴大小可由 `NSOLV` 指定的溶剂分子数控制，也可由 `RADIUS` 关键词指定的半径控制。若预设半径，SOLVATOR 将持续添加溶剂分子，直至达到目标半径。

使用 `DROPLET TRUE` 关键词即可生成球形液滴。若通过 `NSOLV` 指定液滴大小，所得团簇如 {numref}`fig:solvator_HIS_100water_droplet` 所示。

```orca
!XTB ALPB(WATER) PAL16

%SOLVATOR 
    NSOLV       100 
    CLUSTERMODE STOCHASTIC
    DROPLET     TRUE
END

* XYZFILE 0 1 HIS.xyz
```

(fig:solvator_HIS_100water_droplet)=
:::{figure} ../../images/solvator_HIS_100water_droplet.*
:width: 70%
SOLVATOR 在球对称约束下向组氨酸周围添加的一百个水分子。
:::

若通过 `RADIUS` 指定最大半径，SOLVATOR 将按需添加溶剂分子，直至达到该半径。半径始终从溶质的几何中心量起。

```orca
!GFN2-XTB ALPB(WATER) PAL16

%SOLVATOR 
    RADIUS      15 # in angstroem
    CLUSTERMODE STOCHASTIC
END

* XYZFILE 0 1 HIS.xyz
```

本例的输出给出了液滴实际达到的半径，以及达到该半径所需的溶剂分子数（本例为 668）。所得团簇见 {numref}`fig:solvator_HIS_rad15`。

```orca
Desired sovent radius:                         .... 15.00 Angs
Actual sovent radius:                          .... 15.18 Angs
Final number of solvent molecules:             .... 668 molecules
```

(fig:solvator_HIS_rad15)=
:::{figure} ../../images/solvator_HIS_rad15.*
:width: 70%
由 668 个水分子构建的液滴，半径约为 15 Å。
:::

(sec:structurereactivity.solvator.wallpotential)=
## 壁势

采用默认的 `CLUSTERMODE DOCKING` 方法时，程序会加入一个虚拟壁势，确保溶剂分子先填满溶质周围第一溶剂化层的大部分空间，再向更远处添加。

:::{note}
这一做法与 Stefan Grimme 教授课题组近期发表的“量子团簇生长”方法有一定相似之处，但此处仅使用一个外壁势{cite}`spicher_automated_2022`。除此之外，本算法独立于该方法，与之无关。
:::

从前几节组氨酸示例的输出可见，程序默认构建椭球形壁势，其大小足以包住溶质，并在各个方向上至少容纳一个溶剂分子（{numref}`fig:solvator_HIS_wall`）。

```orca
Ellipsoid potential radii:                     .... 8.37, 6.28, 5.76 Angs
```

(fig:solvator_HIS_wall)=
:::{figure} ../../images/solvator_HIS_wall.*
:width: 50%
壁势构造示意图。壁势将溶剂分子限制在溶质附近。
:::

壁面向溶质外延伸的距离由单个参数决定，可通过 `%SOLVATOR` 块中的 `SOLVWALLFAC` 设置。其默认值为 1.0。在此基础上每增加一个单位，初始壁面的尺寸就增大约相当于溶质与溶剂分子各自最大尺寸之和的一半。

默认保持初始壁势不变。只有在算法无法放入溶剂分子，或放入溶剂分子后的能量高于前一步时，程序才更新壁面，以便放入下一个溶剂分子，并输出当前的缩放因子。

(sec:structurereactivity.solvator.randomness)=
## 控制随机性

`DOCKER` 和 `STOCHASTIC` 两种团簇生成模式都依赖随机数。不过，ORCA 使用固定的随机数种子，因此在同一台机器上重复计算总会得到相同结果。

若要使这两种模式均完全随机，可在 `%SOLVATOR` 块中使用 `RANDOMSOLVATION TRUE` 关键词。

(sec:structurereactivity.solvator.vacuumsearch)=
## 真空搜索

在某些情况下，可以让 SOLVATOR 根据隐式溶剂化设置提供的信息来添加显式溶剂，但在实际搜索分子放置位置时**不使用**隐式溶剂化模型。

例如，若要生成仅在气相中形成、周围没有其他溶剂分子的溶质－溶剂聚集体，这一设置就很有用。在 `%SOLVATOR` 块中使用 `VACUUMSEARCH TRUE` 关键词即可启用此设置，计算能量和梯度时将忽略隐式溶剂化。在 `STOCHASTIC` 方法中，$\epsilon_{solv}$ 将设为 1.0。

:::{important}
 截至本版本发布时，该算法尚未发表，相关论文正在准备中。
:::

(sec:structurereactivity.solvator.keywords)=
## 关键词

SOLVATOR 相关关键词汇总见 {numref}`tab:structurereactivity.solvator.keywords.block`。

:::{raw} latex
\begingroup
\footnotesize
:::
:::{tabularcolumns} \Y{0.2}\Y{0.3}\Y{0.5}
:::
(tab:structurereactivity.solvator.keywords.block)=
:::{flat-table} SOLVATOR 算法的 `%SOLVATOR` 块输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明
* - `NSOLV`
  - `10`
  - 要添加的显式溶剂分子数。

* - `SOLVENTFILE`
  - `"solvent_file_name.xyz"`
  - 自定义溶剂文件。通过 ALPB(solvent) 选择常规溶剂时无需此文件。可在注释行指定电荷和自旋多重度。

* - `CLUSTERMODE`
  - `docking`
  - 使用对接方法添加新的溶剂分子（默认）。

* - 
  - `stochastic`
  - 使用随机方法添加新的溶剂分子。默认值为 `docking`。

* - `PRINTLEVEL`
  - `low`
  - 输出简略信息。默认值为 `normal`。

* - 
  - `normal`
  - 输出常规详细程度的信息（默认）。

* - 
  - `high`
  - 输出详细信息。默认值为 `normal`。

* - `RANDOMSOLV`
  - `false`
  - 启用完全随机模式（默认值 = `false`）。

* - `FIXSOLUTE`
  - `true`
  - 是否保持对溶质的约束（默认值 = `true`）？

* - `VACUUMSEARCH`
  - `false`
  - 启用真空搜索（默认值 = `false`）。

* - {cspan}`2` *随机方法：*

* - `USEEEQCHARGES`
  - `true`
  - 随机模式下是否使用 EEQ 电荷？默认启用（默认值 = `true`）。

* - `DROPLET`
  - `false`
  - 生成球形液滴（默认值 = `false`）。

* - `RADIUS`
  - `10`
  - 液滴半径，单位为 Å。程序将持续添加溶剂分子，直至达到目标半径。

* - {cspan}`2` *对接方法：*

* - `WALLFAC`
  - `1.0`
  - 用于确定壁势初始尺寸的因子。

:::


:::{note}
其他所有对接选项照常通过 `%docker` 块控制。`!NORMALDOCK` 和 `!COMPLETEDOCK` 等标志在此同样适用。
:::

:::{raw} latex
\endgroup
:::
