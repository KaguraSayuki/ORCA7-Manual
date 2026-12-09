```{index} 振动频率
```

(sec:structurereactivity.frequencies)=
# 振动频率

对于 Hartree–Fock 和 DFT 模型，可对 SCF 能量作解析微分，也可对解析梯度作单边或双边数值微分，以计算振动频率。对于没有解析梯度的方法，可使用数值梯度（关键词 `NumGrad`）计算数值频率。此类计算非常耗时。

目前仅 SCF 方法支持解析 Hessian 矩阵计算，且还有一些限制。以下情况不支持解析 Hessian 矩阵计算：

- 双杂化泛函 
- RI-JK 近似       

本手册另设振动光谱一节（见 {ref}`sec:spectroscopyproperties.vib`），其中给出了更多示例，并介绍非谐效应、拉曼光谱和 NRVS 的计算，以及同位素位移和简正模式可视化等内容。 

振动频率计算的用法很简单：

```{literalinclude} ../../orca_working_input/C05S03_148.inp
:language: orca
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

输出包括计算得到的振动频率、振动模式和 298.15 K 下的热化学性质。上例中有六个频率严格为零，对应分子的转动和平动。在计算频率之前，这些模式已通过投影从 Hessian 矩阵中移除，因此这些零值无法反映所对角化的 Hessian 矩阵的质量。在 %FREQ 中设置 `PROJECTTR FALSE` 可关闭投影，此时平动和转动频率可能偏离零，其偏差可用于衡量 Hessian 矩阵计算的数值误差。例如，若外电场使精确的平动和/或转动模式具有非零频率，程序会自动关闭投影（见 {ref}`sec:essentialelements.finEfield` 节）。但在通常情况下，若分子应同时具有平动和转动不变性，计算热化学量（尤其是熵和吉布斯自由能）时，**强烈建议不要**关闭 `PROJECTTR`。平动和转动模式的频率一旦超过 `CutOffFreq`（默认值为 1 cm$^{-1}$），程序便会按振动公式计算这些模式对配分函数的贡献。将平动和转动当作振动处理，会使计算得到的熵不准确且对数值噪声敏感。尤其是当平动和转动模式的频率（理论上为零）跨过 `CutOffFreq` 时，熵会发生有限幅度的跃变。因此，只有当精确 Hessian 矩阵应给出零平动和转动频率，且需要检查实际算得的 Hessian 矩阵的平动和转动本征值偏离零的程度时，才需要手动关闭 `PROJECTTR`。此类计算得到的热化学量可靠性较低，不应使用。即使它们与采用 `PROJECTTR TRUE` 得到的结果相差很大，也不一定说明后者不可靠。

未设置 `PROJECTTR FALSE` 时，必须比较采用不同收敛判据、差分步长、积分网格等所得的结果，以判断计算频率的可靠性。频率的数值误差可能达到 50 cm$^{-1}$，但多数情况下应远小于此值。明显的负频率表明该结构位于能量超曲面的鞍点，说明优化未得到能量极小点。

注意：默认情况下，程序应用“声学求和规则”（{cite}`shang_moving-grid_2020`）使 Hessian 矩阵具有平动不变性，从而减小 DFT 或 COSX 数值积分噪声的影响。部分 Hessian 矩阵和混合 Hessian 矩阵不适用此规则，因此不作此处理。在 %FREQ 中设置 TRANSINVAR FALSE 可关闭此选项。

(sec:structurereactivity.frequencies.massdependencies)=
## 频率对原子质量的依赖

计算得到的频率取决于各原子所用的质量。可在几何结构输入中逐个指定原子质量，也可事后通过 `orca_vib` 程序调整（详见 {ref}`sec:spectroscopyproperties.vib.isotopeshifts` 节）。如果希望使用一组精确的原子质量来代替默认的原子量，可使用关键词 `!Mass2016`。此时 ORCA 对每种元素采用丰度最高的同位素的质量；若该元素的所有同位素均不稳定，则采用最稳定同位素的质量。例如，氯采用 $^{35}Cl$ 的质量，锝采用 $^{98}Tc$ 的质量。

:::{Note}
数值频率计算对计算时间和精度的要求都很高。为获得可靠的频率，请注意以下几点：

-   SCF 应紧密收敛。总能量的收敛精度最好至少达到 10$^{-7}$ Eh，密度至少达到 10$^{-6}$。

-   所用网格的精细程度至少为 `DEFGRID2`（默认值）。

-   双边差分（即中心差分）所需的计算时间为单边差分的两倍，但结果更准确、可靠。

-   DGauss/J 或 DeMon/J 等小型辅助基组可能无法给出充分收敛的频率（与不采用 RI 时算得的频率相比，差异可达 40 cm$^{-1}$）。Weigend 的 def2/J 通用辅助基组是 ORCA 当前的默认选择，通常认为它可给出足够可靠的结果；标量相对论计算可选用 SARC/J。

-   为获得充分收敛的结果，可能需要收紧几何优化的收敛判据。

-   若计算资源允许，可将数值差分步长减小至约 0.001 Bohr。这对 SCF 收敛提出了更高的要求，但也应能得到更准确的数值二阶导数。步长过小或过大都会降低结果的准确性。
:::

解析频率计算需要大量内存。必须设置 `%maxcore` 参数来控制内存用量。例如，`%maxcore 8192` 表示计算时每个处理器使用 8 GB 内存。应根据计算机的可用内存设置此值。程序会根据 `%maxcore` 参数自动分批计算，以应对可能的内存不足。

数值频率计算支持断点续算，解析频率计算则不支持。如果数值频率作业因故中断，可按下例从中断处继续：

```{literalinclude} ../../orca_working_input/C05S03_150.inp
:language: orca
```

:::{Note}

-   理论水平、基组和其他计算细节都必须保持一致。任何改动都会使 Hessian 矩阵前后不一致，因而基本失去意义。

-   计算 Hessian 矩阵所用的几何结构必须完全相同。如果频率计算接在几何优化之后，则必须从优化后的几何结构重新启动数值频率计算。

-   数值频率计算可在多进程模式下运行。详见 {ref}`sec:essentialelements.parallel.calling` 节（“ORCA 并行运行提示”）。

-   数值频率计算可利用上一次运行生成的结果文件续算（`BaseName.res.%5d.Type`，其中 `Type` 为 `Dipoles`、`Gradients`，若请求了相应计算，还可以是 `Ramans` 或 `Nacmes`）。请确保将所有这些本地结果文件复制到计算目录。如果已设置续算，但未找到本地文件，ORCA 将从头计算。如果 ORCA 在磁盘上找到 Hessian 文件，则只重新执行后续分析。

-   Hessian 矩阵可变换到冗余内坐标表示。详见 {ref}`sec:structurereactivity.optimization.internalcoords`。
:::

(sec:structurereactivity.frequencies.scalingfactors)=
## 计算频率的缩放因子

将计算振动频率与实验值比较时，通常通过缩放计算得到的谐振频率，校正谐振近似未考虑的效应。 

首先须执行一次标准频率计算。计算结束后，磁盘上会生成一个 .hess 文件。文件中有一行给出频率缩放因子，可手动修改：

```orca
$frequency_scale_factor
  0.90      <<<---- you change this to whatever you want
```

然后需要运行 `orca_vib`：

```orca
orca_vib  myjob_scaled_freq.hess
```

程序读入 Hessian 矩阵，将其对角化，再应用缩放因子。由于会重新对角化 Hessian 矩阵，生成该矩阵时在输入中使用的缩放因子不影响此次结果。若要尝试不同的缩放因子，建议将输入中的缩放因子保留为 1.0，以免混淆。使用其他值也不会造成问题。

(sec:structurereactivity.frequencies.restart)=
## 数值频率计算的续算

要重新启动数值频率计算，请使用以下设置：

```orca
%FREQ 
  restart true
END
```

随后，ORCA 会在当前计算目录中查找 basename.res.{} 文件，检查已完成的工作，并从需要的位置续算。


(sec:structurereactivity.frequencies.keywords)=
## 频率计算关键词列表

ORCA 使用 `orca_numfreq` 模块通过数值 Hessian 矩阵计算频率；通过解析 Hessian 矩阵计算频率时，则联合使用 `orca_propint`、`orca_scfresp` 和 `orca_prop` 模块。

可在 %freq 块中设置控制这些频率计算的参数。相关的简单输入关键词见 {numref}`tab:structurereactivity.frequencies.keywords.simple`。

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
                         # temperatures (max 16 temperatures, separated by ',')
  T    290, 292, 295     # same as Temp
  
  XTBVPT2     True       # use XTB for the VPT2 correction of the IR 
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


:::{raw} latex
\begingroup
\footnotesize
:::
(tab:structurereactivity.frequencies.keywords.simple)=
:::{flat-table} 振动频率计算的简单输入关键词
:class: footnotesize
* - 关键词
  - 说明
* - `Freq`
  - 执行解析频率计算（别名：`AnFreq`）
* - `NumFreq`
  - 计算数值频率
* - `Mass2016`
  - 采用丰度最高或最稳定同位素的最新（2016 年）原子质量代替原子量
:::
:::{raw} latex
\endgroup
:::
