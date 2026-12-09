```{index} IRC
```

(sec:structurereactivity.irc)=
# 内禀反应坐标

内禀反应坐标（IRC）是一种特定的最小能量路径（MEP），它将过渡态（TS）与沿下坡方向最近的中间体相连。因此，确定 IRC 可以检验给定过渡态是否与特定反应物或产物直接相连，从而确认所提出的过渡态是否对应于预期的化学转化。

从数学上看，反应路径是一组一阶常微分方程的解。这些方程描述体系从过渡态出发沿能量负梯度方向的演化：

$$-\frac{d \overline{x}}{d s} = \frac{g}{c}
$$ (eqn:IRCdeff)

其中，$\overline{x}$ 表示描述体系的原子坐标集合，$s$ 为弧长，$g$ 为能量梯度（$\nabla_x E$），$c$ 为该梯度的范数。

## 基本用法：计算最小能量路径

在 ORCA 中计算 MEP，最简输入包括关键词 `!IRC` 和起始几何结构。起始结构必须是优化后的过渡态结构，可用前文[过渡态搜索](#sec:structurereactivity.optimization.transitionstate)、[NEB](#sec:structurereactivity.neb) 或 [DHS](#sec:structurereactivity.dhs) 各节所述方法获得。

```orca
! LIBXC(B3LYP) IRC

* xyz 0 2
  C           0.01736289893406      0.00791693702573     -0.00817401717219
  H           1.25151793988625      0.05383618926782     -0.08163779336425
  H          -0.35412434554834      1.03939665056800     -0.05641939769132
  H          -0.27345648554559     -0.58471425182240     -0.88565362557099
  H          -0.22515418741629     -0.49038337416589      0.93906513372257
  O           2.51620806331158      0.28090530152854     -0.01320924164059
  H           2.49764611637833      0.97704254759821      0.67002894171676
*
```

程序首先计算所给过渡态结构的能量、梯度和 Hessian 矩阵，随后输出 IRC 计算的标题和设置。

```orca
--------------------------------------------------------------------------------
                   Intrinsic Reaction Coordinate Calculation
--------------------------------------------------------------------------------

IRC Settings:
  Nr. of atoms                        .... 7
  Algorithm                           .... LQA
  Coordinate system following type    .... Cartesian
  Max. no of cycles (MaxIter)         .... 20
  Direction                           .... Forward and backward
  Steep Lenght                        .... 0.150 bohr

Initial displacement:
  Hessian type                        .... Read
  Hessian Filename                    .... CH4OH.hess
  Following Hessian mode              .... 0
  Initial displacement type           .... Length
    Scaling normalized TS mode by     .... 0.100

Convergence Tolerances:
  Energy Change                       ....  5.0000e-06 Eh
  Max. Gradient                       ....  3.0000e-04 Eh/bohr
  RMS Gradient                        ....  1.0000e-04 Eh/bohr
  Max. Displacement                   ....  4.0000e-03 bohr
  RMS Displacement                    ....  2.0000e-03 bohr

LQA Settings:
  Hessian update type                 .... Bofill
  Update steep lenght                 .... YES
  t Stepsize                          .... Gradient-based adjusted
  t MAX int. Steps                    .... 1000000
  LQA radius outside                  ....  6.0000e-01
  LQA radius within                   ....  8.0000e-01
  LQA radius outside                  ....  1.3000e+00
  LQA radius within                   ....  1.5000e+00
  Stepsize Max                        ....  3.0000e-01 Bohr
  Bulirsch-Stoer Correction           .... YES
    Euler Initial Steps               .... 100
    Richardson Max extrapolations     .... 20
    Richardson error threshould       ....  1.0000e-06
    Apply BS correction on TS disp.   .... YES
    Keep LQA direction                .... NO
    LQA direction Theshould           ....  1.0000e-01
    Update Hessian and Gradient       .... YES
```

接下来，程序分别报告从过渡态沿两个反应方向前进时每一步的结果。这两个方向标记为 `FORWARD` 和 `BACKWARD`，均沿最低频率的简正模式定义。此时式 {eq}`eqn:IRCdeff` 中的 $\overline{x}$ 表示原子的笛卡尔坐标。
将位移向量归一化后，根据其绝对值最大分量的符号区分方向：正值对应 `FORWARD`，负值对应 `BACKWARD`。

```orca
         *************************************************************
         *                          FORWARD IRC                      *
         *************************************************************

Iteration    E(Eh)      dE(kcal/mol)  max(|G|)   RMS(G)   max(|S|)   RMS(S)    Displ.
Convergence thresholds    0.003138    0.000300  0.000100  0.004000  0.002000
    0      -116.083760   -0.322844    0.008663  0.002427  0.075910  0.021742  0.099633
    1      -116.089707   -4.054789    0.020147  0.006323  0.203705  0.054923  0.253501
    2      -116.093141   -6.209557    0.018028  0.004999  0.092785  0.028728  0.133342
    3      -116.097869   -9.176543    0.009863  0.002839  0.205100  0.062893  0.292944
    4      -116.099343   -10.101456    0.026136  0.007746  0.153897  0.062315  0.300001
...    
```

```orca
         *************************************************************
         *                          BACKWARD IRC                     *
         *************************************************************

Iteration    E(Eh)      dE(kcal/mol)  max(|G|)   RMS(G)   max(|S|)   RMS(S)    Displ.
Convergence thresholds    0.003138    0.000300  0.000100  0.004000  0.002000
    0      -116.083576   -0.207397    0.004093  0.001206  0.070073  0.021696  0.099423
    1      -116.084183   -0.588592    0.005129  0.001451  0.074513  0.021683  0.100003
    2      -116.085230   -1.245418    0.003904  0.001348  0.126880  0.036575  0.169002
    3      -116.086422   -1.993077    0.008670  0.002605  0.179965  0.060959  0.285613
    4      -116.086599   -2.104180    0.002414  0.000929  0.017235  0.005186  0.025074
...
```
每一步均输出能量（`E`）、相对于过渡态的能量变化（`dE`），以及当前梯度和步长各自的最大分量与均方根值（`max(|G|)`、`RMS(G)`、`max(|S|)`、`RMS(S)`）。`Displ.` 表示实际采用的步长。

最后的表格汇总整条路径，其中 `SDispl.` 是从初始过渡态结构起算的累积位移。

```orca
---------------------------------------------------------------
                       IRC PATH SUMMARY
---------------------------------------------------------------
All gradients are in Eh/Bohr.

Step        E(Eh)      dE(kcal/mol)  max(|G|)   RMS(G)   SDispl.
...
  16      -116.086599   -2.104180    0.002414  0.000929  -0.679116
  17      -116.086422   -1.993077    0.008670  0.002605  -0.654042
  18      -116.085230   -1.245418    0.003904  0.001348  -0.368429
  19      -116.084183   -0.588592    0.005129  0.001451  -0.199426
  20      -116.083576   -0.207397    0.004093  0.001206  -0.099423
  21      -116.083245    0.000000    0.000013  0.000007  0.000000 <= TS
  22      -116.083760   -0.322844    0.008663  0.002427  0.099633
  23      -116.089707   -4.054789    0.020147  0.006323  0.353134
  24      -116.093141   -6.209557    0.018028  0.004999  0.486476
  25      -116.097869   -9.176543    0.009863  0.002839  0.779419
  26      -116.099343   -10.101456    0.026136  0.007746  1.079420
...
```

完整轨迹还会写入 `_IRC_Full_trj.xyz` 文件，供后续可视化使用。

## IRC 与同位素效应

ORCA 可以在原子核的笛卡尔坐标下求解式 {eq}`eqn:IRCdeff` 得到 MEP，而计算严格意义上的 IRC 需使用质量加权笛卡尔坐标。在 `%irc` 块中设置 `Follow_CoordType MassWeighted` 即可启用。

采用质量加权坐标时，可直接在输入文件中指定原子质量，以显式模拟同位素效应。具体做法是在相应原子的坐标旁写入 `M=value`，例如：

 ```orca
! LIBXC(B3LYP) IRC

%IRC
  Follow_CoordType MassWeighted
END

* xyz 0 2
  C           0.01736289893406      0.00791693702573     -0.00817401717219 M=12.0
  H           1.25151793988625      0.05383618926782     -0.08163779336425
  H          -0.35412434554834      1.03939665056800     -0.05641939769132
  H          -0.27345648554559     -0.58471425182240     -0.88565362557099
  H          -0.22515418741629     -0.49038337416589      0.93906513372257
  O           2.51620806331158      0.28090530152854     -0.01320924164059 M=16.0
  H           2.49764611637833      0.97704254759821      0.67002894171676
*
```

输出格式与标准 MEP 计算相同，但步长以质量加权单位（$Bohr * Dalton^{0.5}$）表示，如 IRC 设置中所示。

```orca
--------------------------------------------------------------------------------
                   Intrinsic Reaction Coordinate Calculation
--------------------------------------------------------------------------------

IRC Settings:
  Nr. of atoms                        .... 7
  Algorithm                           .... LQA
  Coordinate system following type    .... Mass-Weighted
  Max. no of cycles (MaxIter)         .... 20
  Direction                           .... Forward and backward
  Steep Lenght                        .... 0.150 bohr Dalton^(1/2)
```  

如下所示，`FORWARD`、`BACKWARD` 及路径汇总表列出了质量加权位移；累积位移从初始过渡态结构起算。

```orca
         *************************************************************
         *                          FORWARD IRC                      *
         *************************************************************

Iteration    E(Eh)      dE(kcal/mol)  max(|G|)   RMS(G)   max(|S|)   RMS(S)   MW-Displ.
Convergence thresholds    0.003138    0.000300  0.000100  0.004000  0.002000
    0      -116.083525   -0.175446    0.006247  0.001954  0.089444  0.020670  0.099703
    1      -116.087663   -2.771785    0.022156  0.006977  0.234938  0.053268  0.253502
    2      -116.090574   -4.598533    0.025599  0.006670  0.119600  0.027358  0.133342
...

         *************************************************************
         *                          BACKWARD IRC                     *
         *************************************************************

Iteration    E(Eh)      dE(kcal/mol)  max(|G|)   RMS(G)   max(|S|)   RMS(S)   MW-Displ.
Convergence thresholds    0.003138    0.000300  0.000100  0.004000  0.002000
    0      -116.083380   -0.084590    0.004340  0.001090  0.073970  0.018644  0.097734
    1      -116.083547   -0.189436    0.006090  0.001548  0.039931  0.011217  0.066669
    2      -116.084024   -0.488633    0.006202  0.001629  0.073088  0.024789  0.190407
...

---------------------------------------------------------------
                       IRC PATH SUMMARY
---------------------------------------------------------------
All gradients are in Eh/Bohr.

Step        E(Eh)      dE(kcal/mol)  max(|G|)   RMS(G)   SMW-Displ.
...
  18      -116.084024   -0.488633    0.006202  0.001629  -0.354809
  19      -116.083547   -0.189436    0.006090  0.001548  -0.164402
  20      -116.083380   -0.084590    0.004340  0.001090  -0.097734
  21      -116.083245    0.000000    0.000013  0.000007  0.000000 <= TS
  22      -116.083525   -0.175446    0.006247  0.001954  0.099703
  23      -116.087663   -2.771785    0.022156  0.006977  0.353205
  24      -116.090574   -4.598533    0.025599  0.006670  0.486546
...
```

## 路径方向

上例沿所给结构的最低频率模式计算了 `forward` 和 `backward` 两个方向。ORCA 也允许在输入文件中指定其他选项。可用 `HessMode` 关键词更改用于选取位移方向的 Hessian 本征向量。如前所述，默认采用最低频率模式（`HessMode 0`）。
还可以通过 `%irc` 块的 `Direction` 关键词控制位移方向。若只需计算一个方向，可在该块中设置 `Direction forward` 或 `Direction backward`。

对于尚未收敛的 IRC 计算，可以选用 `Direction down`，从梯度不可忽略的几何结构出发继续沿下坡方向计算。

## 方法

ORCA 的 IRC 实现提供两种对式 {eq}`eqn:IRCdeff` 进行数值积分的方法：一是采用最速下降（SD）算法沿核坐标的负梯度（可作质量加权）前进；二是采用局部二次近似（LQA）方法 {cite}`Page:JCP1988` 引入 Hessian 信息。后者是默认方法。两者通过 `%irc` 块中的 `Method` 关键词选择（`Morokuma` 或 `LQA`）。

### 初始步

在 `forward` 和 `backward` 两个方向上，由选定的归一化本征向量得到的位移都要乘以常数因子。默认由关键词 `Scale_Init_Displ` 控制该因子。也可假定梯度为零，根据选定振动模式对应的预期能量变化估算位移。要采用后一种方式，请设置 `Init_Displ DE`，并用 `DE_Init_Displ` 指定预期的能量变化。

:::{Important}
-   过渡态几何结构的质量直接影响 IRC 计算的准确性。如果过渡态优化收敛得不够充分，残余梯度不可忽略，则两个方向的初始步都可能不准确，甚至可能沿两个方向收敛到同一个最终结构。
:::

### IRC 迭代步

采用 `Direction forward`、`Direction backward` 或 `Direction both` 时，从初始位移之后开始，IRC 按选定的 SD 或 LQA 方法迭代；采用 `Direction down` 时，则从第一步开始迭代。两种方法各有相应的可选校正步骤。对于 SD，可采用 Morokuma 等人提出的校正步 {cite}`Morokuma:JCP1977`；对于 LQA，可用 Bulirsch-Stoer（BS）校正细化步长 {cite}`SchlegelJCTC2005`。启用这些校正的关键词见 {numref}`tab:structurereactivity.irc.keywordlist`。下面分别介绍 SD 和 LQA 的具体步骤。

#### LQA/LQA-BS

在 LQA 方案（`Method LQA`）中，每次迭代按以下步骤进行。

首先确定 LQA 步的最佳步长。对于给定的步长 $\Delta s$，通过数值积分下式得到辅助步长 $\Delta t$：

  $$\frac{d s}{d t} = \Big(\sum_i |g_{0i}'|^2 e^{-2\lambda_{ii}t}\Big)^{\frac{1}{2}}
  $$ (eqn:tintegration)

这一积分过程可能使选定的步长 $\Delta s$ 缩小，尤其是在几何结构接近收敛时。
 
随后按下式执行 LQA 步：

  $$ x(t) = x_0 + A(t)g_0
  $$ (eqn:tintelqastepgration)

矩阵 $A(t)$ 由 Hessian 矩阵的本征值与本征向量构造：

  $$ A(t) = U\alpha(t)U^\dagger     
  $$ (eqn:ircA) 

  $$ \alpha_{ii}(t) = \frac{e^{-\lambda_{ii} t}-1}{\lambda_{ii}}
  $$ (eqn:ircalpha)

如果在 `%irc` 块中设置 `Adapt_Scale_Displ true` 启用自适应缩放，程序会比较 LQA 步产生的实际能量变化与预测的能量变化。如果两者之比超出预设信赖区间，则重新调整 $\Delta s$，返回确定 $\Delta t$ 的步骤。按以下判据最多可调整十次：

  1. 若 $\frac{\Delta E}{\Delta E_{LQA}}$ 小于 `Rout` 或大于 2 − `Rout`，则将 $\Delta s$ 除以 `AlphaDec`。
  2. 若 $\frac{\Delta E}{\Delta E_{LQA}}$ 大于 `Rwith` 且小于 2 − `Rwith`，则将 $\Delta s$ 乘以 `AlphaInc`。
  3. 其余情况下，接受该 LQA 步。

:::{Note}
  $\Delta s$ 的取值限制在其初始值的 $1/64$ 至 $16$ 倍之间。
  $\Delta s$ 还受另一上限约束，不得超过 `SZMax` 指定的值。
::: 

接受 LQA 步之后，程序按输入文件中 `LQAHess` 指定的方法计算或更新 Hessian 矩阵。可用 `LQAHess LQACalc_NumFreq` 在每一步重新数值计算 Hessian 矩阵；若 ORCA 支持相应的解析方法，也可用 `LQAHess LQACalc_AnFreq` 重新解析计算。还可以根据前一步位移引起的梯度变化更新矩阵，可选方案有 `LQACalc_RuedenbergUpdate`、`LQACalc_MSUpdate`、`LQACalc_PSBUpdate` 和 `LQACalc_BofillUpdate`（默认）。这些选项可用于权衡 IRC 迭代的计算开销与精度。

最后，可在 LQA 步后应用 Bulirsch-Stoer（BS）校正。该校正利用起始和终止结构处的能量、梯度及 Hessian 矩阵，拟合得到势能面的距离加权插值函数。随后，按 `BSNEuler` 指定的步数对式 {eq}`eqn:IRCdeff` 作 Euler 积分，再作 Richardson 外推，直到达到阈值 `BSRichThresh` 或超出最大迭代次数 `BSRichMaxIter`。

:::{Note}
-    启用 Bulirsch-Stoer 校正时，可在输入文件中设置 `InitBSCorrector true`，以进一步调整初始位移的一部分。
:::

#### SD/Morokuma

在 SD/Morokuma 方案（`Method Morokuma`）中，每次迭代包含两个主要步骤，每个步骤都涉及多次单点能（SP）和梯度计算：

1.  初始最速下降（SD）步：

    1.  将起始结构（G0）的梯度（grad0）归一化，按 `Scale_Displ_SD` 缩放，将所得位移向量（SD1）施加于 G0。

    2.  可选（`SD_ParabolicFit` 为 `true` 时）：如果 SD1 导致能量升高，则沿位移向量方向进行线搜索：

        1.  将 SD1 缩放至原来的 0.5 倍（SD2 = 0.5 x SD1），再加到 G0 上。

        2.  利用三个单点能（G0、施加 SD1 后的结构以及施加 SD2 后的结构）作抛物线拟合，求使能量最低的位移向量 SD3。SD3 与 SD1、SD2 同向，但长度可不同。

        3.  关键词 Interpolate_only 控制 SD3 的长度是否必须介于 0 与 SD1 的长度之间。启用此限制时，最大长度由 SD1 决定，最小长度为零。

    3.  在所得结构 G1（G0+SD1 或 G0+SD3）处计算梯度（grad1）。

2.  可选（`Do_SD_Corr` 为 `true` 时）：校正最速下降步。

    1.  根据 grad0 和 grad1 计算校正向量，对第一步 SD 位移（SD1 或 SD3）进行修正，使所得结构更接近 IRC。

    2.  将该向量归一化，再乘以 `Scale_Displ_SD_Corr` 与 SD1 或 SD3 长度的乘积，并将所得位移向量（SDC1）施加于 G1。

    3.  可选（`SD_Corr_ParabolicFit` 为 `true` 时）：

        1.  若施加 SDC1 后能量升高，则将 SDC1 缩放至 0.5 倍（SDC2 = 0.5 x SD1）；若能量降低，则将 SDC1 缩放至 2 倍（SDC2 = 2 x SD1）。随后将 SDC2 加到 G1 上。

        2.  利用三个单点能（G1、施加 SDC1 后的结构以及施加 SDC2 后的结构）作抛物线拟合，求使能量最低的位移向量 SDC3。SDC3 与 SDC1、SDC2 同向，但长度可不同。

        3.  关键词 Interpolate_only 控制 SDC3 的长度是否必须介于 0 与 SDC1 的长度之间。启用此限制时，最大长度由 SDC1 决定，最小长度为零。

    4.  在所得结构 G2（G1+SDC1 或 G1+SDC3）处计算梯度（grad2）。

3.  检查新结构处的梯度是否收敛。

4.  可选（`Adapt_Scale_Displ` 为 true 时）：

    1.  如果所得总步长小于 `Scale_Displ_SD` 的 0.5 倍，则将 `Scale_Displ_SD` 乘以 0.5。

    2.  如果所得总步长大于 `Scale_Displ_SD` 的 2 倍，则将 `Scale_Displ_SD` 乘以 2。

    3.  `Scale_Displ_SD` 不得小于其初始值的 $1/16$，也不得大于其初始值的 $4$ 倍。

## 收敛判据

IRC 计算沿每个方向最多进行 `MaxIter` 步，直至得到满足所选收敛阈值 `TOLMAXG`、`TOLRMSG`、`TOLMAXD`、`TOLRMSD` 和 `TOLE` 的几何结构。这些阈值的定义与[几何优化](#tab:structurereactivity.optimization.thresholds)中的对应阈值相同，但 IRC 阈值与几何优化阈值彼此独立，应在 `%irc` 块中指定。

:::{important}
-    即使指定了质量加权坐标，收敛判据也始终采用原子核的笛卡尔坐标计算。
:::

与几何优化一样，IRC 计算提供了多组预设收敛阈值，汇总见 {numref}`tab:structurereactivity.irc.keywords.simple`，所用判据与 {numref}`tab:structurereactivity.optimization.thresholds` 相同。

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:structurereactivity.irc.keywords.simple)=
:::{flat-table} IRC 计算的简单输入关键词
:class: footnotesize
* - 关键词
  - 说明
* - `IRC`
  - 采用默认收敛容差进行优化（别名：`NormalIRC`）
* - `LooseIRC`
  - 采用较宽松的收敛容差进行优化
* - `NormalIRC`
  - 采用常规收敛容差进行优化
* - `TightIRC` 
  - 采用严格的收敛容差进行优化
* - `VeryTightIRC` 
  - 采用非常严格的收敛容差进行优化
:::
:::{raw} latex
\endgroup
:::

(sec:structurereactivity.irc.keywordlist)=
## `%irc` 输入块中的可用选项

{numref}`tab:structurereactivity.irc.keywordlist` 列出了 `%irc` 输入块中的全部选项，可用于调整算法、Hessian 矩阵的处理方式、步长和收敛阈值。

:::{tabularcolumns} \Y{0.25}\Y{0.25}\Y{0.5}
:::
(tab:structurereactivity.irc.keywordlist)=
:::{flat-table} `%irc` 块输入关键词
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词
  - 选项 / 取值
  - 说明

* - `Printlevel`
  - 整数
  - 控制 IRC 输出的详细程度。

* - `Direction`
  - `both`
  - 计算 `forward` 和 `backward` 两个方向（默认）。
* - 
  - `forward`
  - 沿初始 Hessian 本征模式计算“正”方向。
* - 
  - `backward`
  - 沿初始 Hessian 本征模式的反方向计算“负”方向。
* - 
  - `down`
  - 沿下坡方向前进。

* - `MaxIter`
  - 整数
  - 每个方向的最大 IRC 步数（默认：`20`）。

* - `Method`
  - `Morokuma`
  - 采用最速下降算法对式 {eq}`eqn:IRCdeff` 积分。
* - 
  - `LQA`
  - 采用局部二次近似算法对式 {eq}`eqn:IRCdeff` 积分（默认）。

* - `Follow_CoordType`
  - `Cartesian`
  - 在式 {eq}`eqn:IRCdeff` 中使用笛卡尔坐标（默认）。
* - 
  - `MassWeighted`
  - 在式 {eq}`eqn:IRCdeff` 中使用质量加权坐标。

* - `InitHess`
  - `read`
  - 从文件读取初始 Hessian 矩阵。
* - 
  - `Calc_anfreq`
  - 解析计算初始 Hessian 矩阵（可能与其他输入选项冲突）。
* - 
  - `Calc_numfreq`
  - 数值计算初始 Hessian 矩阵。

* - `HessMode`
  - 整数
  - 用于初始位移的 Hessian 本征模式（默认：0）。

* - `Hess_Filename`
  - 字符串
  - 包含输入 Hessian 矩阵的文件（必须与 `InitHess read` 配合使用）。
    
* - `Init_Displ`
  - `length`
  - 初始位移采用固定步长。
* - 
  - `DE`
  - 根据预测的能量变化估算步长。

* - `Scale_Init_Displ`
  - 浮点数
  - 从过渡态出发的初始位移步长（默认：0.1 $Bohr$ 或 $Bohr * Dalton^{0.5}$）。

* - `DE_Init_Displ`
  - 浮点数
  - 基于所给 Hessian 矩阵确定初始位移时使用的目标能量差（默认：2 mEh）。

* - `LQAHess`
  - `LQACalc_AnFreq`
  - 每个 LQA 步后重新解析计算 Hessian 矩阵。
* - 
  - `LQACalc_NumFreq`
  - 每个 LQA 步后重新数值计算 Hessian 矩阵。
* -
  - `LQACalc_RuedenbergUpdate`
  - 每个 LQA 步后按 Ruedenberg 方案更新 Hessian 矩阵。
* - 
  - `LQACalc_MSUpdate`
  - 每个 LQA 步后按 Murtagh-Sargent（SR1）方案更新 Hessian 矩阵。
* - 
  - `LQACalc_PSBUpdate`
  - 每个 LQA 步后按 Powell-Symmetric-Broyden（PSB）方案更新 Hessian 矩阵。
* -
  - `LQACalc_BofillUpdate`
  - 每个 LQA 步后按 Bofill 方案更新 Hessian 矩阵（默认）。

* - `Scale_Displ_SD`
  - 浮点数
  - 常规 IRC 步的初始步长（默认：0.15 $Bohr$ 或 $Bohr * Dalton^{0.5}$）。

* - `Adapt_Scale_Displ`
  - 布尔值
  - 允许自动调整 Scale_Displ_SD（默认：true）。

* - `Scale_Displ_SD_Corr`
  - 浮点数
  - 相对于 SD 步缩放校正步的因子。该因子乘以第一步 SD 位移的最终长度（默认：0.333）。

* - `Do_SD_Corr`
  - 布尔值
  - 使用 `Method Morokuma` 时对第一个 SD 步进行校正（默认：true）。

* - `SD_ParabolicFit`
  - 布尔值
  - 使用 `Method Morokuma` 时作抛物线拟合以确定最优 SD 步长（默认：true）。

* - `SD_Corr_ParabolicFit`
  - 布尔值
  - 使用 `Method Morokuma` 时作抛物线拟合以确定最优校正步长（默认：true）。

* - `Interpolate_only`
  - 布尔值
  - 使用 `Method Morokuma` 时限制抛物线拟合只作内插，禁止外推。

* - `TStepSize`
  - 浮点数
  - 对式 {eq}`eqn:tintegration` 积分时的步长（默认根据梯度自适应调整）。

* - `NTSteps`
  - 整数
  - 式 {eq}`eqn:tintegration` 的最大积分步数（默认：$10^6$）。

* - `Rout`
  - 浮点数
  - 在 `LQA` 中，超出此信赖半径时视 LQA 预测为不可靠（默认：0.6）。

* - `Rwith`
  - 浮点数
  - 在 `LQA` 中，处于此信赖半径以内时视 LQA 预测为十分准确（默认：0.8）。

* - `AlphaInc`
  - 浮点数
  - 在 `LQA` 中增大信赖半径的因子（默认：1.30）。

* - `AlphaDec`
  - 浮点数
  - 在 `LQA` 中减小信赖半径的因子（默认：1.50）。
       
* - `SZMax`
  - 浮点数
  - `LQA` 允许的最大步长（默认：0.3 $Bohr$ 或 $Bohr * Dalton^{0.5}$）。

* - `BSCorrector`
  - 布尔值
  - 每次接受 `LQA` 步后执行 Bulirsch-Stoer（BS）校正步（默认：`false`）。

* - `InitBSCorrector`
  - 布尔值
  - 对从过渡态出发的首次位移施加 BS 校正步。需要 `Method LQA` 和 `BSCorrector true`（默认：`false`）。

* - `BSLQADirThresh`
  - 浮点数
  - 设置 `InitBSCorrector true` 时触发 BS 校正的阈值。

* - `BSNEuler`
  - 整数
  - BS 校正步中 Euler 积分的步数（默认：100）。

* - `BSRichMaxIter`
  - 整数
  - Richardson 外推允许的最大迭代次数（默认：20）。
  
* - `BSRichThresh`
  - 浮点数
  - Richardson 外推的收敛阈值（默认：$10^{-6}$）。

* - `BSUpdateHG`
  - 布尔值
  - 若为 `true`，则在完成 BS 校正步后更新 Hessian 矩阵。

* - `TolE`
  - 浮点数
  - 能量变化的收敛阈值（a.u.）。

* - `TolRMSG`
  - 浮点数
  - 均方根梯度的收敛阈值（a.u.）。

* - `TolMaxG`
  - 浮点数
  - 最大梯度分量的收敛阈值（a.u.）。

* - `TolRMSD`
  - 浮点数
  - 均方根位移的收敛阈值（a.u.）。

* - `TolMaxD`
  - 浮点数
  - 最大位移的收敛阈值（a.u.）。

* - `ReportProfile`
  - 布尔值
  - 将能量（及其导数）随 s 的变化写入 .IRC.out 文件。

* - `Monitor_Internals`
  - 
  - 打印最多三个用户自定义内坐标。
* -
  - `{B 0 1}`
  - 定义键长（B）。
* -
  - `{A 0 1 2}`
  - 定义键角（A）。
* -
  - `{D 0 1 2 3}`
  - 定义二面角（D）。
* -
  - `{I 0 1 2 3}`
  - 定义非正常二面角（I）。
* - `end`
  - 
  - `Monitor_Internals` 必须以 `end` 结束。

:::

:::{Note}
-   若提供初始 Hessian 矩阵，IRC 计算应与优化和频率计算采用相同的方法和基组。

-   IRC 关键词既可以单独使用，也可以与 `OptTS`、`ScanTS`、`NEB-TS`、`AnFreq` 和 `NumFreq` 关键词配合使用。

-   默认情况下，ORCA 在启动 IRC 前会检查是否已有 Hessian 矩阵。如果 `%irc` 块未指定 Hessian 矩阵，先前也未计算，程序会在 IRC 计算开始时重新计算。默认请求解析频率，但它可能与输入文件中的其他关键词不兼容。此时 ORCA 可能会自动改用数值频率，也可能中止计算。若计算中止，应在输入中显式请求数值频率。

-   最终轨迹（\_IRC_Full_trj.xyz）合并了正向和反向路径，从一个端点延伸至另一个端点，可用于显示完整的 IRC。正向（\_IRC_F\_trj.xyz 和 \_IRC_F.xyz）及反向（\_IRC_B\_trj.xyz 和 \_IRC_B.xyz）的轨迹与 xyz 文件分别保存对应方向的 IRC 路径和最终几何结构。
:::
