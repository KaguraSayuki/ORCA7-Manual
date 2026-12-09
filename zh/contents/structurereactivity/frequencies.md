(sec:structurereactivity.frequencies)=
# 振动频率

```{index} 振动频率
```

ORCA 使用 `orca_numfreq` 模块通过数值 Hessian 矩阵计算频率；通过解析 Hessian 矩阵计算频率时，则联合使用 `orca_propint`、`orca_scfresp` 和 `orca_prop` 模块。

对于 Hartree-Fock 和 DFT 模型，既可对能量作解析微分来计算振动频率，也可对解析梯度作单边或双边数值微分。对于没有解析梯度的方法，可以用数值梯度（关键词 `NumGrad`）计算数值频率。请注意，这样的计算非常耗时。

对于受支持的 HF 和 DFT 自洽场方法，可以计算解析 Hessian 矩阵，包括对库仑项和交换项采用 RI-JK 近似的计算。某些激发态方法也支持解析 Hessian 矩阵，但各有其适用限制。双杂化泛函不支持解析 Hessian 矩阵。即使某方法支持解析 SCF Hessian 矩阵，也不能据此推断其相应的电子相关方法或激发态方法已实现解析 Hessian 矩阵。

本手册另设振动光谱一节（见 {ref}`sec:spectroscopyproperties.vib`），其中给出了更多示例，并介绍非谐效应、拉曼光谱和 NRVS 的计算，以及同位素位移和简正模式可视化等内容。

(sec:structurereactivity.frequencies.basicusage)=
## 基本用法

只需使用简单输入关键词即可计算振动频率：`!Freq` 用于解析频率，`!NumFreq` 用于数值频率。

```orcainput
! PBE def2-SVP Freq
```

还可通过 `%freq` 块进一步控制频率计算。

```orcainput
! PBE def2-SVP

%freq
  AnFreq     true   # analytical frequencies (available for HF, DFT)
end
```

:::{Warning}
如果在 `%geom` 块中定义了 `ActiveAtoms`，并在同一作业中请求计算频率（例如使用 `!Opt Freq` 或 `!Freq`），程序将执行部分 Hessian 振动分析（PHVA）。详见 {ref}`sec:structurereactivity.geomopt.partialhess` {cite}`li2002theor`。这一行为同时适用于纯 QM 计算和多尺度计算。若需计算整个体系的频率，请从 `%geom` 中移除 `ActiveAtoms`。
:::

所有相关的简单输入关键词和块选项见[关键词一节](sec:structurereactivity.frequencies.keywords)。

(sec:structurereactivity.frequencies.example)=
## 示例与输出

以下输入示例先进行[几何优化](sec:structurereactivity.optimization)，随后进行解析频率计算。

```orcainput
# Any Hartree-Fock or DFT model can be used here
! BP86 def2-TZVP

# Tight SCF convergence is advisable to minimize the numerical
# noise in the frequencies.
! TightSCF

# perform a geometry optimization first
! Opt

# Run an analytical or numerical frequency calculation afterwards
! AnFreq   # or just ``! Freq''

# details of the numerical frequency calculation
%freq  CentralDiff true   # use central-differences (this is the default)
       Increment   0.005  # increment in bohr for the
                          # differentiation (default 0.005)
       end

! Bohrs
* xyz 0 1
 O          -1.396288    -0.075107     0.052125
 O           1.396289    -0.016261    -0.089970
 H          -1.775703     1.309756    -1.111179
 H           1.775687     0.140443     1.711854
*
```

频率计算结束时，可得到如下输出：

```orca
-----------------------
VIBRATIONAL FREQUENCIES
-----------------------

   0:         0.00 cm**-1
   1:         0.00 cm**-1
   2:         0.00 cm**-1
   3:         0.00 cm**-1
   4:         0.00 cm**-1
   5:         0.00 cm**-1
   6:       311.78 cm**-1
   7:       887.65 cm**-1
   8:      1225.38 cm**-1
   9:      1394.81 cm**-1
  10:      3624.88 cm**-1
  11:      3635.73 cm**-1
```

输出包括计算所得的振动频率、振动模式以及 298.15 K 下的热化学性质。上例中有六个频率严格为零，对应于分子的转动和平动。计算频率前，这些模式已通过投影从 Hessian 矩阵中消去，因此这些零值无法反映参与对角化的 Hessian 矩阵的质量。在 `%freq` 中设置 `ProjectTR False` 可关闭投影，此时平动和转动频率可能偏离零，偏差大小可衡量 Hessian 矩阵计算的数值误差。例如，当外加电场使严格的平动或转动模式具有非零频率时，程序会自动关闭投影（见 {ref}`sec:essentials.finEfield`）。但通常情况下，若分子应具有平动和转动不变性，在计算热化学量（尤其是熵和 Gibbs 自由能）时，**强烈建议保持 `ProjectTR` 开启**。因为当平动和转动模式的频率超过 `CutOffFreq`（默认为 1 cm$^{-1}$）时，程序会按振动公式计算这些模式对配分函数的贡献。将平动和转动当作振动会导致熵值不准确，并对数值噪声敏感。尤其是当这些理论上为零的频率越过 `CutOffFreq` 时，熵值会出现有限大小的跃变。因此，只有在精确 Hessian 矩阵应给出为零的平动及转动频率，而用户希望检验实际算得的相应本征值偏离零的程度时，才需要手动关闭 `ProjectTR`。这种计算所得的热化学量可靠性较低，不应使用。即使它们与采用 `ProjectTR True` 所得的结果明显不同，也不能据此判定后者不可靠。

未设置 `ProjectTR False` 时，应通过比较不同收敛判据、差分步长、积分网格等条件下的计算结果来判断频率的可靠性。频率的数值误差可能达到 50 cm$^{-1}$，但在多数情况下应远小于此值。明显的负频率表明该结构位于势能超曲面的鞍点，说明优化未得到能量极小点。

:::{note}
默认情况下，程序应用“声学求和规则”{cite}`shang_moving-grid_2020` 使 Hessian 矩阵满足平动不变性，从而减小 DFT 或 COSX 数值积分噪声的影响。部分 Hessian 和混合 Hessian 矩阵除外，因为对它们应用这一规则没有意义。在 `%freq` 中设置 `TransInvar False` 可关闭该功能。
:::

(sec:structurereactivity.frequencies.massdependencies)=
## 原子质量的影响

计算频率取决于各原子采用的质量。可以在几何结构输入中逐个指定原子质量，也可在计算后用 `orca_vib` 程序调整（详见 {ref}`sec:spectroscopyproperties.vib.isotopeshifts`）。若希望统一使用精确的原子质量来代替默认的原子量，可使用 `!Mass2016` 关键词。ORCA 将选用各元素天然丰度最高的同位素的原子质量；若该元素的所有同位素均不稳定，则选用最稳定的同位素。例如，氯采用 $^{35}Cl$ 的质量，锝采用 $^{98}Tc$ 的质量。

:::{note}
数值频率计算对计算时间和精度的要求都很高。为获得可靠的频率，请注意以下几点：

- SCF 应紧密收敛。总能量的收敛精度最好至少达到 10$^{-7}$ Eh，密度至少达到 10$^{-6}$。
- 积分网格应至少采用 `DefGrid2`（默认值）。
- 双边差分（即中心差分）所需的计算时间为单边差分的两倍，但结果更准确、可靠。
- DGauss/J 或 DeMon/J 等小型辅助基组可能无法给出充分收敛的频率（与不采用 RI 时算得的频率相比，差异可达 40 cm$^{-1}$）。Weigend 的 def2/J 通用辅助基组是 ORCA 当前的默认选择，通常认为它可给出足够可靠的结果；标量相对论计算可选用 SARC/J。
- 为获得充分收敛的结果，可能需要收紧几何优化的收敛判据。
- 若计算资源允许，可将数值差分步长减小至约 0.001 Bohr。这对 SCF 收敛提出了更高的要求，但也应能得到更准确的数值二阶导数。步长过小或过大都会降低结果的准确性。
:::

解析频率计算需要较多内存。必须设置 `%maxcore` 参数以控制内存用量。例如，`%maxcore 8192` 表示计算时每个处理器可用 8 GB 内存。请根据计算机可用内存设置此值。程序会依据 `%maxcore` 自动分批处理，以应对可能的内存不足。

数值频率计算支持断点续算，解析频率计算则不支持。如果数值频率作业因故中断，可按下例从中断处继续：

```orcainput
! STO-3G NumFreq
%freq  Restart true  # restart an old calculation
                     # this requires .res.* files to be present
       end
* int 0 1
    C  0 0 0 0.0000   0 0
    C  1 0 0 1.2160   0 0
    H  1 2 0 1.083  180 0
    H  2 1 3 1.083  180 0
*
```

:::{note}
- 理论水平、基组和其他计算细节都必须保持一致。任何改动都会使 Hessian 矩阵前后不一致，因而基本失去意义。
- 计算 Hessian 矩阵所用的几何结构必须完全相同。如果频率计算接在几何优化之后，则必须从优化后的几何结构重新启动数值频率计算。
- 数值频率可采用多进程模式计算。详见 {ref}`sec:essentials.parallel.calling`（“并行使用 ORCA 的提示”）。
- 续算将读取上次运行生成的结果文件（`BaseName.res.%5d.Type`，其中 `Type` 为 `Dipoles`、`Gradients`，按请求也可以是 `Ramans` 或 `NACMEs`）。请将所有这些本地结果文件复制到计算目录。如果启用续算却未找到本地文件，ORCA 将从头计算。如果在磁盘上找到 Hessian 文件，ORCA 只会重新执行后续分析。
- Hessian 矩阵可变换到冗余内坐标表示。详见 {ref}`sec:structurereactivity.optimization.internalcoords`。
:::

(sec:structurereactivity.frequencies.scalingfactors)=
## 频率缩放因子
```{index} 频率缩放
```

将振动频率计算结果与实验比较时，通常通过缩放计算所得的谐振频率，对谐振近似中未考虑的效应作出校正。

首先完成一次标准频率计算。随后可在磁盘上找到一个 `.hess` 文件，其中有一行给出频率缩放因子，可手动修改：

```orca
$frequency_scale_factor
  0.90      <<<---- you change this to whatever you want
```

随后运行 `orca_vib`：

```orca
orca_vib  myjob_scaled_freq.hess
```

程序读取 Hessian 矩阵，将其对角化，并应用缩放因子。由于这里会重新对角化，最初生成 Hessian 矩阵的输入中采用何种缩放因子均无影响。若希望试用不同的缩放因子，建议在最初的输入中保留缩放因子 1.0，以免混淆；采用其他值也无妨。

(sec:structurereactivity.frequencies.restart)=
## 重启数值频率计算

要重新启动数值频率计算，请使用以下设置：

```orca
%freq
  Restart True
end
```

ORCA 将在运行计算的目录中查找 `basename.res.{}` 文件，检查已完成的部分，并从需要续算之处继续。

(sec:structurereactivity.frequencies.keywords)=
## 关键词

```orca
%freq

  # Flags to switch frequencies calculation on/off

  NumFreq    false   # numerical frequencies (available for all methods)
  AnFreq     false   # analytical frequencies (available for HF, DFT)
                     # (One of these options has to be set to true,
                     #  to request a freq calculation)

  ScalFreq   1.0     # Scaling factor for frequencies (default = 1.0)
                     # NOTE: Scaling is applied to the frequencies after they are
                     #       calculated. SCALED frequencies will be stored in the
                     #       .hess file and printed in the output file.
                     #       In the .hess file you have accesss to the frequency
                     #       scaling factor (see below).

  # Flags to control NumFreq calculation:

  CentralDiff  true    # use central differences [f(x+h)-f(x-h)]/2h - or -
                       # use one-sided differences [f(x+h)-f(x)]/h
  Restart      false   # restart a (numerical) frequency calculation
  DX           0.005   # increment h
  Increment    0.005   # increment h

  Hybrid_Hess  {...} end # calculate (numerical) Hybrid Hessian
  Partial_Hess [...] end # calculate (numerical) Partial Hessian

  # Flags to control subsequent vibrational analysis:

  QuasiRRHO       true   # Evaluate Vibrational Entropy with
                         # Quasi-Rigid Rotor Harmonic Oscillator
  QRRHORefFreq    25     # reference frequency used in the QuasiRRHO in cm-1
                         # default value is 100 from original paper
  CutOffFreq      1.0    # Threshold for frequencies to be considered
                         # in spectra, thermochemistry and printout (cm-1)
  Temp        298.15     # run the thermochemistry calculations at user-defined
                         # temperatures (separated by ',')
  T    290, 292, 295     # same as Temp

  XTBVPT2     True       # use XTB for the VPT2 correction of the NEARIR
  Delq           0.5     # the displacement in dimensionless coordinates used
                         # during the VPT2

  TransInvar  True       # enforce translation invariance after
                         # calculating the Hessian?
  NumHessTransInvar True # enforce translation invariance while
                         # calculating the Hessian?
                  # NOTE: TransInvar does not reduce the computational cost of the
                  # Hessian, and can be applied to analytic as well as numeric
                  # Hessians. NumHessTransInvar reduces the number of gradients
                  # that need to be calculated by 6 (for two-sided differentiation)
                  # or 3 (for one-sided differentiation) for numeric Hessians, but
                  # has no effect for analytic Hessians.
  ProjectTR   True       # project out translation and rotation degrees of freedom
                         # in frequency calculation and thermochemistry analysis?

end
```

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:structurereactivity.frequencies.keywords.simple)=
:::{flat-table} 振动频率计算的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `Freq`
  - 计算解析频率（别名：`AnFreq`）

* - `NumFreq`
  - 计算数值频率

* - `Mass2016`
  - 采用丰度最高或最稳定同位素的最新（2016 年）原子质量代替原子量

:::

:::{tabularcolumns} \Y{0.31}\Y{0.22}\Y{0.47}
:::
(tab:structurereactivity.frequencies.keywords.block)=
:::{flat-table} 振动频率计算的 `%freq` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `NumFreq`
  - `true`/`false`
  - 请求计算数值频率

* - `AnFreq`
  - `true`/`false`
  - 请求计算解析频率

* - `ScalFreq`
  - `<real>`
  - 频率算出后应用的缩放因子（默认值：`1`）

* - `CentralDiff`
  - `true`/`false`
  - 使用中心差分代替单边差分

* - `Restart`
  - `true`/`false`
  - 重启数值频率计算

* - `DX`
  - `<real>`
  - 数值差分步长 $h$

* - `Increment`
  - `<real>`
  - `DX` 的别名

* - `Hybrid_Hess`
  - `{...} end`
  - 计算数值混合 Hessian 矩阵

* - `Partial_Hess`
  - `[...] end`
  - 计算数值部分 Hessian 矩阵

* - `QuasiRRHO`
  - `true`/`false`
  - 采用准刚性转子–谐振子（Quasi-RRHO）模型计算振动熵

* - `QRRHORefFreq`
  - `<real>`
  - QuasiRRHO 使用的参考频率，单位为 cm$^{-1}$（默认值：`100`）

* - `CutOffFreq`
  - `<real>`
  - 光谱、热化学和输出所用的频率阈值，单位为 cm$^{-1}$

* - `Temp`
  - `<T1, T2, ...>`
  - 用户为热化学计算指定的温度

* - `T`
  - `<T1, T2, ...>`
  - `Temp` 的别名

* - `XTBVPT2`
  - `true`/`false`
  - 使用 XTB 对近红外光谱进行 VPT2 校正

* - `Delq`
  - `<real>`
  - VPT2 计算采用的无量纲坐标位移

* - `TransInvar`
  - `true`/`false`
  - 计算 Hessian 矩阵后施加平动不变性条件

* - `NumHessTransInvar`
  - `true`/`false`
  - 在计算 Hessian 矩阵的过程中施加平动不变性条件

* - `ProjectTR`
  - `true`/`false`
  - 在频率计算和热化学分析中通过投影消去平动和转动自由度

:::
