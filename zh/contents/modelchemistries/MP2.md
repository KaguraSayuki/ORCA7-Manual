```{index} Møller-Plesset 微扰理论（MP2）
```

(sec:modelchemistries.mp2)=
# 微扰理论——MP2
本节讨论二阶 Møller-Plesset 微扰理论（MP2）及其在 `orca_mp2` 和 `orca_rijkmp2` 模块中的实现。这两种实现**互斥**：每次 MP2 计算均由其中一个模块完成。选用 RIJKMP2 实现时，程序调用 `orca_rijkmp2`，该次计算不使用 `orca_mp2`。MP3 和 MP4 等高阶电子相关方法可通过 [AUTOCI 模块](sec:modelchemistries.autoci)中由计算机生成的代码调用。

MP2 计算可结合类导体可极化连续介质模型（CPCM）描述溶剂效应。常规 `orca_mp2` 实现（含 RI-MP2）和专用的 `orca_rijkmp2` 实现均支持 CPCM，因此无论选择哪个 MP2 模块，都可以使用隐式溶剂模型。

(sec:modelchemistries.mp2.standard)=
## 标准（非 RI）MP2

标准（即全精度）MP2 模块包含两条计算分支，一条用于能量计算，另一条用于梯度计算。

计算标准 MP2 能量时，程序执行两次半变换，并将半变换积分以压缩形式存储在磁盘上。对于也能处理中等大小分子的方法，这似乎是效率最高的方案。只要输入／输出（I/O）不构成瓶颈，该模块应能获得较好的并行效率。

计算标准 MP2 梯度时，程序按占据轨道排序，依次对四个积分指标进行变换。较大的可用内存（`%maxcore`）可以尽量减少计算批次，从而显著提高效率。该方案的 I/O 需求很低。

在“内存模式”（Q1Opt\>0）下，程序按批处理占据轨道。因此，每一遍计算至少要有足够的内存处理一个占据分子轨道，否则 MP2 模块将运行失败。大分子的 MP2 计算可能需要相当多的内存，此时使用 RI 近似可能效率最高。

另一种选择是“磁盘模式”（Q1Opt$=$-1）。程序对交换积分进行半变换，并将变换后的积分写入磁盘。随后经分箱排序，得到以 (11|22) 积分记号表示的 AO 算符 $K^{ij} \left(\mu ,\nu\right)=\left(i\mu|j\nu \right)$。再利用这些积分构造最终的 K$^{ij}$(a,b)（a,b$=$虚分子轨道），并求得各轨道对对 MP2 能量的贡献。在许多情况下，尤其是对于较大的分子，该算法比内存算法高效得多，但它也更加依赖计算机的 I/O 性能。需要注意，程序使用 `CFLOAT, UCFLOAT, CDOUBLE` 或 `UCDOUBLE` 标志来存储排序前后的 AO 交换积分。所用标志会影响程序性能，也会在一定程度上影响结果精度（采用 float 的单精度结果通常仅略逊于双精度结果，偏差在 $\mu$Eh 量级[^1]）。最后，由于计算梯度需要的积分集合大得多，目前仅内存算法支持梯度计算。

`! MP2` 命令执行两项设置：（a）将 `Method` 改为 `HFGTO`；（b）将 `DoMP2` 标志设为 `true`。程序先进行 Hartree-Fock SCF 计算，再用 MP2 理论估算相关能。参考波函数可以是 RHF、UHF 或高自旋 ROHF，程序根据 `HFTyp` 的值自动选择 MP2 计算类型。专用的 [RIJK-MP2](sec:modelchemistries.mp2.rijkmp2) 模块支持高自旋 ROHF 的解析梯度。若 SCF 采用常规方式计算，MP2 也采用常规方式，除非用户强制使用直接法。

当 `SCFMode` $=$`Direct` 时，MP2 能量计算完全采用积分直接法。

常规 MP2 计算可在输入块中调整以下变量：

```orca
%mp2
  EMin       -1.5       # orbital energy cutoff that defines the 
                        # frozen core in Eh
  EMax        1.0e3     # orbital energy cutoff that defines the
                        # neglected virtual orbitals in Eh
  EWin        EMin,EMax # the same, but accessed as array 
                        # (respects settings in %method block!)
  MaxCore     256       # maximum amount of memory (in MB) to be 
                        # used for integral buffering
  ForceDirect false     # Force the calculation to be integral 
                        # direct
  RI          false     # use the RI approximation
  F12         false     # apply F12 correction
  Q1Opt                 # For non-RI calculations a flag how to perform
                        # the first quarter transformation
                        #  1 - use double precision buffers
                        #      (default for gradient runs)
                        #  2 - use single precision buffers. This reduces
                        #      the memory usage in the bottleneck step by
                        #      a factor of two. If several passes are re-
                        #      quired, the number of passes is reduced by
                        #      a factor of two.
                        # -1 - Use a disk based algorithm. This respects
                        #      the flags UCFLOAT,CFLOAT,UCDOUBLE and 
                        #      CDOUBLE. (but BE CAREFUL with FLOAT)
                        #      (default for energy runs)
  PrintLevel  2         # How much output to produce. PrintLevel 3 produces
                        # also pair correlation energies and other info.
  DoSCS       false     # use spin-component scaling
  Ps          1.2       # scaling factor for ab pairs
  Pt          0.333     # scaling factor for aa and bb pairs
  Density     none      # no density construction
              unrelaxed # only "unrelaxed densities"
              relaxed   # full relaxed densities
  NatOrbs     false     # calculate natural orbitals
  
  # Generate guess natural orbitals for CASSCF:
  # "TNat" is an alias for natural orbitals with unrelaxed density 
  # omitting amplitudes < TNat. (Default = no truncation).
  TNat        0.0       # good results are obtained with 1e-6 
```

```{note}
本节中，指标 $i,j,k,\dots$ 表示参考行列式中的占据轨道，$a,b,c, \dots$ 表示虚轨道，$p,q,r,\dots$ 泛指这两类轨道中的任一轨道，而 $\mu ,\nu ,\kappa ,\tau , \dots$ 表示基函数。
```

(sec:modelchemistries.mp2.ri)=
## RI-MP2
```{index} RI-MP2
```

`orca_mp2` 中常规 RI-MP2 的实现较为直接。程序首先变换三指标积分 $(ia| \tilde{P})$，其中 $i$ 为占据分子轨道，$a$ 为虚分子轨道，$\tilde{P}$ 为按库仑度量正交化的辅助基函数。这些积分存储在磁盘上，即使基组包含数千个函数，磁盘存储通常也不构成瓶颈。积分变换已并行化，并不需要特别大的内存。

下一步，程序按占据轨道指标的顺序读取积分，在决定整体计算速率的 O(N$^{5})$ 步骤中构建交换算符 $K^{ij}(a,b) = (ia| jb) = \sum_{\tilde{P} }^{\text{NAux} } (ia | \tilde{P})(\tilde{P} | jb)$。该步骤通过大型矩阵乘法高效完成，并行效率良好。随后由交换算符构建 MP2 振幅并计算 MP2 能量。增大内存（%maxcore）可以减少分批次数，进而减少遍历积分列表的次数，因此对性能略有改善。

程序也支持 RI-MP2 梯度计算，所需的全部中间量均在使用时生成。

在 RI 近似中，引入辅助拟合基组 $\eta_{P} \left({ \mathrm{\mathbf{r} }} \right)$，然后在库仑度量下将双电子积分近似为：

$$\left({ pq\vert rs} \right)\approx \sum\limits_{PQ} { \left({ pq\vert P} 
\right)V_{PQ}^{-1} \left({ Q\vert rs} \right)} 
$$ (eqn:55)

其中 $V_{PQ} =\left({ P\vert Q} \right)$ 为二指标电子排斥积分。正如 Weigend 和 Häser 最早论述的那样，闭壳层 RI-MP2 梯度具有以下形式：

$$E_{\text{RI-MP2} }^{x} =2\sum\limits_{\mu \nu P} { \left({ \mu \nu \vert P} 
\right)^{\left( x \right)}\sum\limits_i { c_{\mu i} \Gamma_{i\nu }^{P} } } 
+\sum\limits_{RS} { V_{RS}^{x} \left({ \mathrm{\mathbf{V} }^{-1/2}\gamma \mathrm{\mathbf{V} }^{-1/2} } \right)_{RS} } +
\left\langle { \mathrm{\mathbf{DF} }^{x} } \right\rangle
$$ (eqn:56)

**F** 矩阵的导数项与非 RI 情形的处理完全相同，这里不再展开。$\Gamma_{ia}^{P}$ 为三指标双粒子“密度”：

$$\Gamma_{ia}^{P} =\sum\limits_{jbQ} { \left({ 1+\delta_{ij} } 
\right)\tilde{{t} }_{ab}^{ij} V_{PQ}^{-1/2} \left({ Q\vert jb} \right)} 
$$ (eqn:57)

通过下式将其中一个指标变换到 AO 基：

$$\Gamma_{i\nu }^{P} =\sum\limits_a { c_{\nu a} \Gamma_{ia}^{P} } 
$$ (eqn:58)

相应的二指标量为：

$$\gamma_{PQ} =\sum\limits_{iaR} { \Gamma_{ia}^{Q} \left({ ia\vert R} 
\right)V_{RP}^{-1/2} } 
$$ (eqn:59)

RI 对拉格朗日量的贡献计算起来尤其简便：
calculate:

$$L_{ai}^{RI} =\sum\limits_\mu{ c_{\mu a} } \left[{ 2\sum\limits_{PQ\nu } 
{\Gamma_{i\nu }^{P} \left({ \mu \nu \vert Q} \right)V_{PQ}^{-1/2} } } 
\right]$$ (eqn:60)

类似地，也可高效求出能量加权密度矩阵的其余贡献。但要注意，由于 SCF 算符是用传统的四指标积分构建的，响应算符的构建与 CP-SCF 方程的求解仍使用四指标积分。因此，尽管三指标积分的导数很容易高效计算，梯度中的可分离贡献仍需要四指标积分的导数。

采用 RIJCOSX 或 RIJONX 近似可以显著加快常规 RI-MP2 能量和梯度计算。当 SCF 参考态使用 RI-JK 时，对于 MP2 和双杂化 DFT 计算，专用的 [RIJK-MP2 实现](sec:modelchemistries.mp2.rijkmp2)通常效率更高。

```{index} RIJK-MP2, RIJKMP2, RIJK-OO-MP2
```

(sec:modelchemistries.mp2.rijkmp2)=
## RIJK-MP2

`orca_rijkmp2` 模块提供了一种 RI-MP2 实现，尤其适合与 SCF 参考波函数配合使用，其中库仑项和 Hartree--Fock 交换项均采用 [RI-JK 近似](sec:essentials.ri.rijk)。除常规相关能计算外，该模块还支持自旋分量缩放、解析一阶导数以及轨道优化 MP2。可选用 RHF、UHF 或高自旋 ROHF 参考态，也可使用分段收缩或一般收缩基组。

专用模块的主要优势在于，SCF 参考态和后续相关计算可以使用一致的 RI 积分表示。在条件合适时，积分数据及变换结果均可复用，从而减少重复计算。模块自动检查相关拟合基组（`AuxC`）与库仑／交换拟合基组（`AuxJK`）是否相同。当 `AuxC = AuxJK` 时，程序会利用这一条件复用相应的 RI 中间量，进一步提高效率，对**解析梯度计算和几何优化**尤其有利。此项优化自动启用。

因此，在 RIJK-MP2 梯度计算和几何优化中，只要某一合适的 **`/JK` 辅助基组对相关拟合也足够精确，就建议将其同时用于 `AuxJK` 和 `AuxC`**，使 `AuxC = AuxJK`。这一做法特别适合需要反复计算梯度的 RIJK-OO-MP2 优化。程序也支持分别使用 `/JK` 和 `/C` 辅助基组；当轨道基组或精度要求需要时，分开指定可能更为合适，只是无法利用共享基组带来的加速。

对于以 RI-JK 为参考的 MP2 和双杂化 DFT 计算，**采用专用 RIJKMP2 实现通常更为有利**。相对于较早的 RI-MP2 实现，实际提速幅度取决于体系、基组、硬件与并行设置。仅凭 SCF 中使用了 `RIJK` 无法判定调用了哪个 MP2 模块，应在输出中核对实际采用的相关计算实现。

`orca_mp2` 与 `orca_rijkmp2` **互斥**。选用 `RIJK-MP2`、`RIJKMP2`、`RIJK-SCS-MP2` 或某个 `RIJK-OO-MP2` 变体时，计算由 `orca_rijkmp2` 执行；该作业既不会另外调用常规 `orca_mp2` 模块，也不会将其用作备用后端。常规的 `MP2`、`RI-MP2` 和 `OO-RI-MP2` 关键词则使用常规 MP2 实现。

### 基本用法

简单输入关键词 `RIJK-MP2` 和 `RIJKMP2` 调用专用的 `orca_rijkmp2` 模块。此时 SCF 的库仑项和交换项均采用 RI，MP2 相关能也用 RI 处理，同时关闭本次计算的 COSX。例如：

```orcainput
! RIJK-MP2 def2-TZVP def2/JK def2-TZVP/C TightSCF

* xyz 0 1
  O  0.0000  0.0000  0.0000
  H  0.0000  0.7570  0.5860
  H  0.0000 -0.7570  0.5860
*
```

使用 `RIJK-SCS-MP2` 可选用相应的自旋分量缩放版本。它使用 `%mp2` 块中常规的同自旋和异自旋缩放参数（见 [SCS-MP2 的说明](sec:modelchemistries.mp2.energies)）。

```orcainput
! RIJK-SCS-MP2 def2-TZVP def2/JK def2-TZVP/C TightSCF

* xyz 0 1
  O  0.0000  0.0000  0.0000
  H  0.0000  0.7570  0.5860
  H  0.0000 -0.7570  0.5860
*
```

组合写法 `RIJK RI-MP2` 与 `RIJK-MP2` **含义不同**：前者指定 RI-JK SCF 参考态，通过常规 RI-MP2 路径（`orca_mp2`）进行计算；后者显式选择 `orca_rijkmp2`。两个模块不会同时运行，RIJKMP2 也不会自动回退到 `orca_mp2`。

### 能量、梯度与参考态类型

程序既支持冻结芯计算，也支持全电子计算。可使用常规的 `FrozenCore` 和 `NoFrozenCore` 选项，默认采用冻结芯近似。对于 RHF、UHF 和高自旋 ROHF 参考态，均可计算解析梯度，从而进行几何优化和基于解析梯度的数值频率计算。这些功能适用于冻结芯和全电子版本，也适用于程序支持的双杂化 DFT 计算。

例如，以下输入执行高自旋 ROHF RIJK-MP2 梯度计算：

```orcainput
! ROHF RIJK-MP2 def2-SVP def2/JK def2-SVP/C TightSCF EnGrad

* xyz 0 2
  O  0.0000  0.0000  0.0000
  H  0.0000  0.0000  0.9700
*
```

对所支持的计算，专用模块还可构建弛豫密度。支持解析一阶导数并不意味着也支持高阶响应性质和解析 MP2 Hessian 矩阵；各性质的相关章节分别说明了可用的实现。

### CPCM 溶剂化

RIJK-MP2 可与 CPCM 配合使用，包括几何优化所需的解析一阶导数计算。`orca_mp2` 中的常规 MP2 和 RI-MP2 实现也支持 CPCM，因此两种 MP2 后端均可使用此模型。溶剂模型的指定方式与其他电子结构方法相同，无需 RIJKMP2 专用开关。例如：

```orcainput
! RIJK-MP2 def2-TZVP def2/JK def2-TZVP/C TightSCF CPCM(Water) Opt

* xyz 0 1
  O  0.0000  0.0000  0.0000
  H  0.0000  0.7570  0.5860
  H  0.0000 -0.7570  0.5860
*
```

使用常规 MP2 模块时，相应的 `MP2` 或 `RI-MP2` 关键词同样可与 `CPCM(Water)` 组合使用。


### 轨道优化的 RIJK-MP2

专用 RIJKMP2 实现支持对 RHF、UHF 和高自旋 ROHF 参考态进行轨道优化。优化轨道时将 MP2 相关贡献计入能量，因此轨道不再局限于原来的 SCF 驻点。RIJK-OO-MP2 将一阶与二阶轨道优化策略结合使用。可通过以下简单输入关键词选择求解策略：

| 关键词 | 启用的轨道优化方法 |
|:--|:--|
| `RIJK-OO-MP2`、`RIJK-OO-MP2(AUTO)` | DIIS、BFGS 和 BDIIS |
| `RIJK-OO-MP2(DIIS)` | 仅 DIIS |
| `RIJK-OO-MP2(BFGS)` | DIIS、BFGS 和 BDIIS |
| `RIJK-OO-MP2(AH)` | DIIS、BFGS、BDIIS 和增广 Hessian（AH） |

不加限定的关键词和 `(AUTO)` 采用相同策略。`(BFGS)` **不会**关闭 DIIS 或 BDIIS；类似地，`(AH)` 是在 DIIS、BFGS 和 BDIIS *之外*启用 AH。这些设置决定了优化过程中可以调用哪些轨道求解器，并不要求每次迭代都使用全部已启用的求解器。

采用 RIJK-OO-MP2 进行几何优化时，**只有在初始几何结构上**才进行 SCF 计算以获得起始轨道。在随后的每个几何结构上，直接用上一步优化好的轨道启动下一次轨道优化 MP2 计算。因此，几何优化**无需**在每一步都独立地将 SCF 迭代至收敛。这样既避免了多余的 SCF 迭代，又能保持轨道优化波函数沿优化路径的连续性。由于需反复计算梯度，若为 `AuxJK` 和 `AuxC` 选用同一套精度足够的 `/JK` 辅助基组，还可利用前述共享基组的 RI 加速方案。

```orcainput
! RIJK-OO-MP2 def2-TZVP def2/JK def2-TZVP/C TightSCF

* xyz 0 1
  O  0.0000  0.0000  0.0000
  H  0.0000  0.7570  0.5860
  H  0.0000 -0.7570  0.5860
*
```

#### `%mp2` 块中的轨道优化设置

也可以通过 `%mp2` 块配置 RIJKMP2 轨道优化器。**下列关键词仅在 `orca_rijkmp2` 中实现，常规的 `orca_mp2` 程序不支持。** 尽管这些设置写在 `%mp2` 块中，实际接收并解析它们的是 `orca_rijkmp2` 的专用轨道优化程序。因此，它们必须与 `RIJK-OO-MP2` 计算配合使用，不能用来扩展 `orca_mp2` 中较早的 `OO-RI-MP2` 优化器。

上述简单输入关键词提供了实用的预设组合。有经验的用户可通过以下关键词调整各个组成部分，或控制轨道优化步长及其接受条件。

| `%mp2` 关键词 | 说明 |
|:--|:--|
| `OOUseDIIS` | 启用轨道 DIIS 优化器。 |
| `OOUseBFGS` | 启用拟牛顿 BFGS 阶段。 |
| `OOUseBDIIS` | 启用 BDIIS 阶段。 |
| `OOUseAH` | 启用增广 Hessian 轨道优化步。 |
| `OODIISMinHist` | 轨道外推所用的最小 DIIS 历史长度。 |
| `OODIISMaxHist` | DIIS 历史矢量的最大数目。 |
| `OOBFGSMaxHist` | BFGS 的最大历史长度。 |
| `OOBDIISMaxHist` | BDIIS 的最大历史长度。 |
| `OOMaxStep` | 允许的最大轨道步长。 |
| `OOMaxStepRMS` | 轨道优化步的均方根上限。 |
| `OODIISMaxCoeff` | DIIS 外推系数的上限。 |
| `OOMaxFirstOrderCoeff` | 一阶轨道优化步的系数上限。 |
| `OOBFGSStartGrad` | 决定何时进入 BFGS 阶段的轨道梯度判据。 |
| `OOBFGSCollectGrad` | 决定何时开始收集 BFGS 历史信息的轨道梯度判据。 |
| `OOSemicanonicalStart` | 选用半正则起始轨道。 |
| `OONatOrbStart` | 选用基于自然轨道的起始轨道。 |

四个 `OOUse...` 开关和两个起始轨道开关均为布尔选项；历史长度参数为整数，步长和梯度判据为实数。具体默认值由程序实现决定，常规计算通常无需调整。

例如，在普通 RIJK-OO-MP2 计算中，无需切换简单输入关键词的变体，也可以按如下方式启用增广 Hessian 求解器：

```orca
%mp2
  OOUseDIIS  true
  OOUseBFGS  true
  OOUseBDIIS true
  OOUseAH    true
end
```

输入解析器还接受下列其他写法。它们是**同一设置的别名**，并不代表独立的优化算法：

| 首选关键词 | 可接受的别名 |
|:--|:--|
| `OOUseDIIS` | `OOUseMOMO`, `OOUseKDIIS`, `OOUseMODIIS` |
| `OODIISMaxHist` | `OODIISMaxEq` |
| `OOBDIISMaxHist` | `OOBDISMaxHist` |
| `OODIISMaxCoeff` | `OODIISMaxC` |
| `OOMaxFirstOrderCoeff` | `OOMax1stOrderCoeff` |
| `OOBFGSStartGrad` | `OOStartGrad` |
| `OOBFGSCollectGrad` | `OOCollectGrad` |
| `OOSemicanonicalStart` | `OOSemicanonStart` |
| `OONatOrbStart` | `OONatOrbsStart`, `OONaturalOrbStart`, `OONaturalOrbitalStart` |

这些设置**专用于 `orca_rijkmp2` 中的轨道优化器**。`orca_mp2` 不支持这些设置。应将其与 SCF 的 DIIS/BFGS 设置以及常规 OO-RI-MP2 优化器的设置区分开来。一般应用推荐使用简单输入预设；调整阈值和历史长度主要用于处理收敛困难的情况。

专用的 OO-MP2 变体不同于 `OO-RI-MP2`；后者调用[轨道优化 MP2 方法](sec:modelchemistries.mp2.optmethod)一节所述的常规轨道优化 RI-MP2 实现。这两个模块互斥，上述 RIJKMP2 专用的 `%mp2` 设置不能用来配置 `orca_mp2`。与普通 OO-MP2 一样，轨道优化的代价高于单次 MP2 能量计算，但如果 SCF 轨道不能为微扰理论提供良好的起点，进行轨道优化可能更有利。

(sec:modelchemistries.mp2.energies)=
## MP2 和 RI-MP2 能量计算

对于 RHF、UHF 或高自旋 ROHF 参考波函数，可进行常规或积分直接 MP2 计算。MP2 模块本身未实现 MP3，但可通过 MDCI 模块进行 MP3 计算。常规 MP2 实现支持 RHF 和 UHF 的解析梯度；专用的 [RIJKMP2 模块](sec:modelchemistries.mp2.rijkmp2)还支持高自旋 ROHF 的解析梯度。程序尚不支持解析 MP2 Hessian 矩阵。默认采用冻结芯近似。对于非限制性 RI-MP2，程序按照文献 {cite}`Lochan2007` 计算 $\langle\hat{S}^2\rangle$ 期望值。关于 MP2 的详细论述可参见文献。{cite}`szabo1989modern,mcweeny1992methods,cremer1998ency,saebo1989chem,head1988chem,lauderdale1991chem,knowles1991chem,pople1976int,krishnan1980chem,handy1985theor,weigend1998chem,weigend1997theor,feyereisen1993chem,bernholdt1996chem`

```orcainput
! MP2 def2-TZVP TightSCF
%paras  rCO = 1.20
        ACOH = 120
        rCH  = 1.08
        end
* int 0 1
C 0 0 0 0.00 0.0 0.00
O 1 0 0 {rCO} 0.0 0.00
H 1 2 0 {rCH} {ACOH} 0.00
H 1 2 3 {rCH} {ACOH} 180.00
*
```

```{note}
不采用 RI 近似的 MP2 计算有两种算法。第一种尽可能使用主存，第二种使用较多的磁盘空间，通常更快（特别是在通过 `! FLOAT, UCFLOAT or CFLOAT` 采用单精度计算时）。在 `%mp2` 块中指定 `Q1Opt >0` 可启用内存算法。基于磁盘的算法为默认选项，也可用 `Q1Opt = -1` 指定。目前只有内存算法支持梯度计算。
```

在 MP2 中使用 RI 近似{cite}`weigend1998chem,weigend1997theor,feyereisen1993chem,bernholdt1996chem`也很简便。该近似可大幅加快计算，而能量差的误差很小。以刚才的计算为例：

```orcainput
# only the auxiliary basis set def2-TZVP/C is added to
# the keyword line
#
! RI-MP2 def2-TZVP def2-TZVP/C TightSCF 
%mp2     MaxCore 100
         end
%paras   rCO  =  1.20   
         ACOH =  120   
         rCH  =  1.08  
         end
* int 0 1
 C  0 0 0 0.00   0.0     0.00
 O  1 0 0 {rCO}  0.0     0.00
 H  1 2 0 {rCH} {ACOH}   0.00
 H  1 2 3 {rCH} {ACOH}   180.00
*
```

一般可以在 `%mp2` 块中设置 `RI true` 启用 RI 近似。必须为相关计算指定合适的辅助基组（“/C”）。若使用 RIJCOSX（见 {ref}`sec:essentials.ri.rijcosx`）或 RI-JK（见 {ref}`sec:essentials.ri.rijk`）加速 SCF 计算，则应指定两套辅助基组：第一套是合适的库仑拟合基组（“/J”）或交换拟合基组（“/JK”），第二套是相关拟合基组（“/C”），如下例所示。

```orca
# Simple input line for RIJCOSX:
! RHF RI-MP2 RIJCOSX def2-TZVP def2/J def2-TZVP/C TightSCF

# Simple input line for RI-JK with the conventional RI-MP2 backend:
! RHF RI-MP2 RI-JK def2-TZVP def2/JK def2-TZVP/C TightSCF

# Explicitly select the dedicated RIJKMP2 backend instead:
! RHF RIJK-MP2 def2-TZVP def2/JK def2-TZVP/C TightSCF
```


MP2 模块也可执行 Grimme 的自旋分量缩放 MP2 {cite}`Grimme2003jcp`。这是对 MP2 的半经验修正，分别对 MP2 能量中的同自旋和异自旋分量施加不同的缩放因子，通常能使结果比原始 MP2 有较明显的改善。

```orcainput
# 
# Spin-component scaled MP2 example
#
! SCS-MP2 def2-TZVPP TightSCF 
%paras   rCO  =  1.20   
         ACOH =  120   
         rCH  =  1.08  
         end
* int 0 1
 C  0 0 0 0.00   0.0     0.00
 O  1 0 0 {rCO}  0.0     0.00
 H  1 2 0 {rCH}  {ACOH}  0.00
 H  1 2 3 {rCH}  {ACOH}  180.00
*
```

根据 Grimme 的详细评估，SCS-MP2 得到的能量差明显优于 MP2。为提高效率，可使用 `RI-SCS-MP2` 关键词启用 RI 近似。可在 `%mp2` 块中分别通过 `PS` 和 `PT` 修改异自旋和同自旋缩放因子。默认值为 $\texttt{PS}=6/5$ 和 $\texttt{PT}=1/3$。

:::{note}
在超大规模 RI-MP2 计算中，使用 `! FLOAT` 关键词可将主存用量减半。这对梯度计算比对单点计算更为重要。能量和梯度相对双精度结果的偏差预计在 $\mu$Eh 和低于 $\mu$Eh 的量级。不过，我们也曾遇到这一选项引入不可接受的大误差的情况，特别是在过渡金属计算中。因此建议谨慎使用，并事先检验精度。
:::

在 MP2 计算中使用线性相关的基组时需要格外注意。例如，弥散程度很高的基组可能出现这种情况（详见 {ref}`sec:essentials.lindep`）。若在 SCF 过程中从基组中删除了某些矢量，这些冗余矢量在 MP2 计算中仍会作为轨道能量为零的“虚”函数出现。冗余矢量很少时，这通常不会造成严重问题；若数量很多，则可能需要更换基组。尽可能避免在 MP2 计算中使用线性相关的基组。此外，在这种情况下，不应将 `MORead` 和 `NoIter` 结合使用来读取轨道，否则会得到错误结果！

(sec:modelchemistries.mp2.frozencore)=
## 冻结芯选项

MP2 能量和梯度计算默认采用冻结芯（FC）近似，即不将芯电子纳入微扰处理，因为芯电子的动态相关通常对相对能量或几何参数影响很小。

在简单输入行中，可以分别通过 `FrozenCore` 和 `NoFrozenCore` 开启或关闭冻结芯选项。也可以用能量窗口选择冻结轨道：

```orca
%method FrozenCore FC_EWIN end
%mp2 ewin -1.5, 1.0e3 end
```

更多说明和选项见 {ref}`sec:essentials.frozencore`。


(sec:modelchemistries.mp2.gradients)=
## MP2 和 RI-MP2 梯度

使用 MP2、RI-MP2、SCS-MP2 和 RI-SCS-MP2 进行几何优化的方式与 SCF 方法相同。MP2 和 RI-MP2 均不支持对核坐标的解析 Hessian 矩阵；振动频率可通过对解析梯度作数值微分求得。这一限制与下文所述的电场和磁场响应性质是两个不同的问题。RI-MP2 支持 RIJCOSX 近似（见 {ref}`sec:essentials.ri.rijcosx`），因此双杂化 DFT 梯度计算也支持这一近似（事实上，自 ORCA 5.0 起，RIJCOSX 已成为双杂化 DFT 的默认设置）。这可显著加快较大规模的计算，特别是在采用高精度基组时。

```orcainput
# 
# MP2 optimization example
#
! SCS-MP2 def2-TZVP OPT NoFrozenCore
* int 0 1
 C  0 0 0 0.00   0.0     0.00
 O  1 0 0 1.20   0.0     0.00
 H  1 2 0 1.09 120.0     0.00
 H  1 2 3 1.09 120.0   180.00
*
```

此作业得到以下结果：

```orca
---------------------------------------------------------------------------
Redundant Internal Coordinates

--- Optimized Parameters ---  
(Angstroem and degrees)

Definition                    OldVal   dE/dq     Step     FinalVal
----------------------------------------------------------------------------
1. B(O   1,C   0)                1.2081  0.000488 -0.0003    1.2078   
2. B(H   2,C   0)                1.1027  0.000009 -0.0000    1.1027   
3. B(H   3,C   0)                1.1027  0.000009 -0.0000    1.1027   
4. A(O   1,C   0,H   3)          121.85  0.000026   -0.00    121.85   
5. A(H   2,C   0,H   3)          116.29 -0.000053    0.01    116.30   
6. A(O   1,C   0,H   2)          121.85  0.000026   -0.00    121.85   
7. I(O   1,H   3,H   2,C   0)     -0.00 -0.000000    0.00      0.00   
----------------------------------------------------------------------------
```

为说明 RI-MP2 的精度，下面给出将 SCS-MP2 换为 RI-SCS-MP2 并添加 def2-TZVP/C 辅助基组后的结果：
RI-SCS-MP2 instead of SCS-MP2, with the addition of def2-TZVP/C:

```orca
---------------------------------------------------------------------------
Redundant Internal Coordinates

--- Optimized Parameters ---  
(Angstroem and degrees)

Definition                    OldVal   dE/dq     Step     FinalVal
----------------------------------------------------------------------------
1. B(O   1,C   0)                1.2081  0.000487 -0.0003    1.2078   
2. B(H   2,C   0)                1.1027  0.000009 -0.0000    1.1027   
3. B(H   3,C   0)                1.1027  0.000009 -0.0000    1.1027   
4. A(O   1,C   0,H   3)          121.85  0.000026   -0.00    121.85   
5. A(H   2,C   0,H   3)          116.29 -0.000053    0.01    116.30   
6. A(O   1,C   0,H   2)          121.85  0.000026   -0.00    121.85   
7. I(O   1,H   3,H   2,C   0)     -0.00  0.000000   -0.00     -0.00   
----------------------------------------------------------------------------
```

可见，由于 Karlsruhe 团队开发的 RI 辅助基组兼具效率和精度，采用 RI 近似后，优化几何结构的精度*丝毫未损*（一般而言，标准 MP2 与 RI-MP2 得到的几何结构差别很小）。因此，RI-MP2 相对于标准 MP2 确实显著提高了计算效率。

可将 RI-MP2 与 RIJCOSX 结合计算几何梯度，调用方式与常规 SCF 波函数相同。下例使用严格的收敛参数进行几何优化。若要求 MP2 或 RI-MP2 水平的振动频率，请使用 `NumFreq`，因为这两种方法均不支持对核坐标的解析 Hessian 矩阵。

```orca
! RI-MP2 def2-TZVPP def2/J def2-TZVPP/C TightSCF RIJCOSX 
! TightOpt
...
```

(sec:modelchemistries.mp2.rijcosxrigrad)=
## RIJCOSX-RI-MP2 梯度

计算 RIJCOSX-MP2 梯度需要额外的积分网格。默认设置通常合理，无需用户干预。下文介绍可供有经验的用户调整的选项。

Z 矢量方程中的 COSX 项通过网格积分计算，网格由 `Z_GridX` 和 `Z_IntAccX` 控制，见 {ref}`sec:essentials.numericalintegration.gridothers` 和 {ref}`sec:essentials.cpscf`。例如，若要使用 `DefGrid3` 的 CP-SCF COSX 网格，可指定：

```orca
%method
  Z_GridX   2     # Lebedev 110-point grid
  Z_IntAccX 3.067 # radial integration accuracy
end
```

Z 矢量方程右端响应算符求值所用的网格（例如见式 {eq}`eqn:82` 和 {eq}`eqn:RD-DHDFT`）可通过 `Z_GridX_RHS` 单独选择。请注意，自 ORCA 5 起，其用法与 `Z_GridX` 不同：需从 RIJCOSX SCF 过程中使用的三种网格中选择一种，即初始迭代用的小网格、末期迭代用的中等网格（ORCA 5 的默认选择），以及迭代收敛后用于更精确地计算能量的大网格。

```orca
%method
  Z_GridX_RHS 1  # small SCF grid
              2  # medium SCF grid (default)
              3  # large SCF grid
end
```

计算基函数导数还使用另一套网格。`! DefGridn` 会在设置三个 SCF 网格的同时为此网格选取适当参数；如需覆盖默认值，可显式设置角向网格（`GridX`）和径向网格（`IntAccX`），写法如下：


```orca
%mp2 GridX    4       # default 4: angular Lebedev grid 302
     IntAccX  4.871   # radial grid 
end
```


(sec:modelchemistries.mp2.properties)=
## MP2 性质、密度与自然轨道

常规 MP2 和 RI-MP2 实现可用于计算电学和磁学性质，如偶极矩、极化率、超精细耦合、g 张量或 NMR 化学屏蔽张量。为此必须显式请求相应的 MP2 密度，否则程序将使用 SCF 密度计算这些性质！

可以构建两种密度：“未弛豫”密度，基本上相当于 MP2 期望值密度；以及计入轨道弛豫的“弛豫”密度。对于这两种密度，如果 SCF 计算请求了某种布居分析，则程序也会输出相应的 MP2 布居分析。两种密度分别存储在 `JobName.pmp2ur.tmp` 和 `JobName.pmp2re.tmp` 中。对于开壳层体系，还会构建相应的自旋密度，并分别存储在 `JobName.rmp2ur.tmp` 和 `JobName.rmp2re.tmp` 中。

除选择密度类型外，还可以构建 MP2 自然轨道。若已有弛豫密度，程序会使用弛豫密度；否则使用未弛豫密度。自然轨道保存在 GBW 类型文件 `JobName.mp2nat` 中，可供其他作业读入，例如用作 CASSCF 计算的起始轨道。即使不计算梯度或执行几何优化，也可以在输入文件中单独控制密度的构建：

```orca
#
# MP2 densities and natural orbitals
#
%mp2  Density none         # no density
              unrelaxed    # unrelaxed density
              relaxed      # relaxed density
      NatOrbs true         # Natural orbital construction on or off
      end
```

以下示例计算水分子的偶极矩和四极矩：

```orcainput
! RI-MP2 def2-SVP def2-SVP/C
%mp2 density relaxed end
%elprop dipole     true
        quadrupole true
        end
* int 0 1
O 0 0 0 0      0      0
H 1 0 0 0.9584 0      0
H 1 2 0 0.9584 104.45 0
*
```

下面是用 MP2 计算 g 张量的简单示例：

```orcainput
! RI-MP2 def2-SVP def2-SVP/C TightSCF SOMF(1X) NoFrozenCore
%eprnmr gtensor  1
        ori     CenterOfElCharge
end
%mp2 density relaxed end
* int 1 2
O 0 0 0 0      0      0
H 1 0 0 1.1056 0      0
H 1 2 0 1.1056 109.62 0
*
```

使用 GIAO 的 NMR 化学屏蔽和 g 张量计算仅适用于 RI-MP2。NMR 化学屏蔽计算的输入如下：

```orcainput
! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore
%mp2 
  density relaxed # required
end
* int 0 1
O 0 0 0 0      0      0
H 1 0 0 1.1056 0      0
H 1 2 0 1.1056 109.62 0
*
```

默认情况下，芯电子不参与相关计算，除非指定 `NoFrozenCore` 关键词。

详见 {ref}`sec:modelchemistries.mp2` 和 {ref}`sec:spectroscopyproperties.properties.eprnmr.MP2magnetic`。



(sec:modelchemistries.mp2.2ndder)=
(sec:modelchemistries.mp2.rimp2.response)=
## RI-MP2 和双杂化 DFT 的响应性质

对于 RI-MP2（以及双杂化泛函），专用响应模块可计算电场响应（用于偶极极化率）、磁场响应（用于 NMR 屏蔽常数和 EPR $g$ 张量），以及核–轨道响应（用于超精细耦合的轨道贡献 $A_\text{orb}$）。这些是电子响应性质，应与对核坐标的解析 Hessian 矩阵区别开来；目前 MP2 和 RI-MP2 均不支持后者。响应计算全程采用 RI 近似，包括含四个外部轨道指标的贡献，并支持冻结芯轨道。实现细节见文献 {cite}`Stoychev2018RIMP2NMR,Tran2020RIMP2GIAO`。以下是 GIAO-RI-MP2 NMR 屏蔽计算的输入示例：

```orcainput
! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore
%mp2 
  Density         relaxed # required
  UsePertCanOrbs  true    # Whether to use perturbed canonical orbitals for
                          # the internal block of the perturbed Fock matrix
  PertCan_EThresh 1e-6    # Energy threshold for special treatment of 
                          # degenerate orbital pairs
  PertCan_UThresh 10      # Coefficient threshold for special treatment of
                          # strongly interacting orbital pairs
  FCut            1e-5    # Threshold for internal perturbed Fock elements
  RespStoreT      true    # Whether to precalculate and store all necessary
                          # unperturbed amplitudes on disk
  RespDijConv     false   # Whether to store intermediates required for the
                          # internal block of the response density on disk
end
* int 0 1
O 0 0 0 0      0      0
H 1 0 0 1.1056 0      0
H 1 2 0 1.1056 109.62 0
*
```

默认情况下，占据轨道块采用微扰正则轨道，即内部轨道旋转系数取为

$$U^{\mathbf B}_{ij} = \frac{F^{(\mathbf B) }_{ij} - S^{(\mathbf B) }_{ij}\varepsilon_{j} }{\varepsilon_{j}-\varepsilon_{i} }$$

由此得到 $F^{\mathbf B}_{ij}=0$，从而消去它对微扰振幅的如下贡献：

$$
T^{ij,\mathbf B}_{ab} \gets
- \sum_k \left[ T^{ik}_{ab} F_{kj}^\mathbf B + T^{kj}_{ab} F_{ki}^\mathbf B \right]
$$ (eq:MP2-TijB)

若 $| \epsilon_j - \epsilon_i |<$ `PertCan_EThresh` 或 $|U_{ij}^B| > $ `PertCan_UThresh`，则按标准公式选取 $U^{\mathbf B}_{ij}$：

$$U^{\mathbf B}_{ij} = - \frac{1}{2} S^{(\mathbf B) }_{ij}$$

此时将相应贡献计入式 {eq}`eq:MP2-TijB`，但 $\left|F^{\mathbf B}_{ij}\right|< $ `FCut` 时除外。若设置 `RespStoreT = true`，所需的振幅 $\mathbf T^{ik}$ 和 $\mathbf T^{kj}$（当 `UsePertCanOrbs = false` 时为全部振幅）将存储在磁盘上；否则按需重新计算。重新计算明显更慢，除非磁盘空间不足，否则不推荐使用。类似地，如果内存不足，可设置 `RespDijConv = true`，让 ORCA 将当前批次的全部振幅（计算 $D_{ij}^\mathbf B$ 所需）存储在磁盘上，而不保留在内存中。Z 矢量方程右端项所需的三指标双粒子密度始终存储在磁盘上。

另请注意，此实现使用 SCF 网格之一计算 RIJCOSX 的 Fock 响应项，具体网格通过 `Z_GridX_RHS` 选择（见 {ref}`sec:essentials.cpscf`）。

```{index} DLPNO-MP2
```
(sec:modelchemistries.mp2.dlpno)=
## 局域 MP2 计算（DLPNO-MP2）

完全基于轨道域的局域 MP2 方法可追溯至 Pulay，后来由 Werner、Schütz 及其合作者进一步发展。ORCA 提供的局域 MP2 方法（DLPNO-MP2）将轨道域与局域电子对自然轨道相结合，能够高效地在化学精度内再现 RI-MP2 能量。其默认阈值使计算能够恢复约 99.9% 的 RI-MP2 总相关能，能量差的误差仅为 $1\,\text{kcal/mol}$ 的一小部分。由于该方法与其他 DLPNO 方法密切相关，建议阅读 {ref}`sec:modelchemistries.mdci.localcorrelation`。基于 RHF 参考波函数的方法已有完整的文献描述。{cite}`pinski2015lmp2`

局域 MP2 对非常大的分子才真正体现出优势，可用于计算含数百个原子的体系能量。{numref}`fig:DLPNO-MP2-scaling` 展示了其计算耗时随直链烷烃链长的变化。请注意，这是理想情形；对于三维分子，要到更大的体系规模，局域方法才会比正则 RI-MP2 更快。

(fig:DLPNO-MP2-scaling)=
```{figure} ../../images/DLPNO_MP2_Scaling.*
采用 def2-TZVP 基组和默认阈值时，DLPNO-MP2 耗时随直链烷烃链长的变化。图中还给出了相应的 RIJCOSX Hartree-Fock 计算和 RI-MP2 计算的耗时。
```

由于 DLPNO-MP2 使用辅助基组计算积分，随着阈值收紧，其能量将系统地收敛至 RI-MP2 结果。在默认设置下，DLPNO-MP2 的计算量通常与 Hartree-Fock 计算相当或更低。不过，对于中小分子，RI-MP2 比 DLPNO-MP2 更快。

开壳层体系通过 UHF 形式处理。RHF 和 UHF 版本的大多数近似一致，但所用的 PNO 空间不同。**对于同一闭壳层分子，RHF 和 UHF 形式的 DLPNO-MP2 给出的能量不同。计算涉及开壳层物种的反应能或其他能量差时，闭壳层物种的能量也必须用 UHF-DLPNO-MP2 计算，不能使用 RHF-DLPNO-MP2。** 与正则 MP2 一样，对 ROHF 参考波函数采用 ROMP2 处理，通过 UHF 程序实现。与 RHF-/ROHF-DLPNO-CCSD 的情况不同，这种处理与 RHF 版本的 DLPNO-MP2 不一致。

以下说明 RHF-DLPNO-MP2 最重要的设计原则。

DLPNO-CCSD(T) 和 DLPNO-MP2 的计算量均随体系规模线性增长，前者的比例系数较大。因此，若能够进行 DLPNO-MP2 计算，DLPNO-CCSD(T) 往往也在可承受范围内。CCSD(T) 的精度通常明显高于 MP2，因此应优先考虑。

由于采用 RI 近似，必须提供相关拟合基组。

与正则 RI-MP2 相比，能量差的偏差通常仅为 $1\,\text{kcal/mol}$ 的一小部分。默认阈值的选取以恢复约 $99.9\,\%$ 的 RI-MP2 总相关能为目标。

推荐通过“LoosePNO”、“NormalPNO”和“TightPNO”关键词控制方法的精度。“NormalPNO”对应默认设置，无需显式指定。更多细节及完整的输入参数列表见 {ref}`sec:modelchemistries.mp2.dlpno`。请注意，这些阈值与 DLPNO 耦合簇方法的阈值不同。

在计算能量差等问题时，切勿混用 RI-MP2 和 DLPNO-MP2 的结果，也不要混用不同精度设置的 DLPNO-MP2 结果。若计算涉及开壳层物种，即使是闭壳层分子也需采用 UHF 处理。

要进行自旋分量缩放的 DLPNO-MP2 计算，请在简单输入行中用 `! DLPNO-SCS-MP2` 代替 `! DLPNO-MP2`。同自旋和异自旋贡献的权重可按正则 SCS-MP2 方法所述的方式调整。类似地，可以用 `DLPNO-SOS-MP2` 关键词设置 SOS-MP2 方法规定的参数（此处并不涉及 Laplace 变换）。

默认采用冻结芯近似。若将芯轨道纳入计算，则按 {ref}`sec:modelchemistries.mp2.dlpno` 中所述的方法处理。

支持并行计算。

可考虑用 RIJCOSX 方法加速 Hartree-Fock 计算，此时需要再指定一套辅助基组。

与 2013 年版本的 DLPNO 方法不同，现行方法依据局域化分子轨道 $i$ 与归一化的投影原子轨道（PAO）$\tilde\mu'$ 之间的微分重叠 $\sqrt{\int i^2(\mathbf{r}) \tilde\mu'^2 (\mathbf{r}) d\mathbf{r} }$ 选择轨道域。相应截断阈值的默认值为 $T_\text{CutDO}=10^{-2}$。


对每个局域轨道对 $ij$，其 MP2 振幅在电子对自然轨道（PNO）$\tilde a_{ij}$ 基中表示。PNO 通过对近似的“半正则”MP2 电子对密度 $\mathbf{D}^{ij}$ 对角化得到。仅保留占据数 $>T_\text{CutPNO}$ 的 PNO；对于 DLPNO-MP2，默认值为 $T_\text{CutPNO} = 10^{-8}$。电子对密度为：

$$\mathbf{D}^{ij} = \mathbf{T}^{ij\dagger} \tilde{\mathbf{T} }^{ij} + \mathbf{T}^{ij} \tilde{\mathbf{T} }^{ij\dagger}
\quad\text{where}\quad
\begin{matrix}T^{ij}_{\tilde\mu\tilde\nu} = -\dfrac{\left(i\tilde\mu \middle| j \tilde\nu\right)}{\varepsilon_{\tilde\mu} + \varepsilon_{\tilde\nu} - F_{ii} - F_{jj} } \\
\tilde{\mathbf{T} }^{ij} = \left(1+\delta_{ij}\right)^{-1} \left( 4\mathbf{T}^{ij} - 2\mathbf{T}^{ij\dagger}\right)\end{matrix}$$

由于 Fock 矩阵的占据轨道块在局域轨道基中不是对角矩阵，需迭代求解下列残差方程组来得到 MP2 振幅 $\mathbf{T}^{ij}$（式中省略了 PNO 的下标）：

$$R^{ij}_{\tilde a\tilde b} = \left(i \tilde a \middle| j \tilde b\right) + \left( \varepsilon_{\tilde a} + 
\varepsilon_{\tilde b} - F_{ii} - F_{jj} \right) T^{ij}_{\tilde a\tilde b} - \sum_{k\neq i} \sum_{\tilde c\tilde d} 
F_{ik} S^{ij, kj}_{\tilde a\tilde c} T^{kj}_{\tilde c \tilde d}  S^{kj, ij}_{\tilde d\tilde b} - \sum_{k\neq j} 
\sum_{\tilde c\tilde d} F_{kj} S^{ij, ik}_{\tilde a\tilde c} T^{ik}_{\tilde c \tilde d}  S^{ik, ij}_{\tilde d\tilde 
b} = 0$$

相对于正则 RI-MP2 的误差主要由轨道域阈值（`TCutDO`）和 PNO 阈值（`TCutPNO`）控制，其默认设置应适合大多数应用。若需要更高精度（例如研究弱相互作用时），可通过 `! TightPNO` 启用更严格的截断判据。反之，使用 `! LoosePNO` 可提高计算速度，但精度较低。详见 {numref}`tab:Settings-LMP2`。

拟合域根据轨道的 Mulliken 布居确定，阈值为 $T_\text{CutMKN} =10^{-3}$。由该阈值引入的误差通常比总能量相对于 RI-MP2 的整体偏差低约一个数量级。

在局域 MP2 计算之前，先根据偶极近似估算的 MP2 能量以及轨道 $i$ 与 $j$ 之间的微分重叠积分，对局域分子轨道对 $ij$ 进行预筛选。此处采用保守的筛选方案，所引入的误差很小。

忽略与小于 $F_\text{Cut}=10^{-5}$ 的 Fock 矩阵元 $F_{ik}$ 和 $F_{kj}$ 有关的项，可显著加快残差计算。该近似引入的误差通常小于 $1\,\mu\text{E}_\text{h}$，可以忽略。

对于大体系，可以利用 MO 和 PAO 系数矩阵在原子轨道基中的稀疏性加快积分变换。系数截断由参数 $T_\text{CutC}$ 控制。舍弃系数时必须十分谨慎，以免产生不可控误差。选取的阈值使这部分误差实际上可以忽略。

MP2 模块默认冻结芯轨道。如果对芯轨道也进行 MP2 处理，则必须对至少含一个芯轨道的轨道对采用更严格的 PNO 截断阈值。为此，芯轨道和价轨道分别进行局域化。含芯轨道的轨道对采用的截断阈值为 $T_\text{CutPNO} \times T_\text{ScalePNO\_Core}$，其中默认 $T_\text{ScalePNO\_Core}=10^{-2}$。详见 {ref}`sec:modelchemistries.mdci.dlpnocorepno`。

UHF-DLPNO-MP2 的实现与 RHF 情形有所不同，差异主要在于以下 PNO 的构建方式。

两种自旋分别构建各自的一组 PAO，即 $\tilde\mu'_\alpha$ 和 $\tilde\mu'_\beta$。

对于 $\alpha\beta$ 轨道对，两种自旋各需确定一个由 PAO 构成的轨道对域。例如，$\alpha$ 自旋的轨道对域 $\left[i_\alpha j_\beta\right]_\alpha$ 是 $\left[i_\alpha\right]_\alpha$ 与 $\left[j_\beta\right]_\alpha$ 的并集。其中后一个域 $\left[j_\beta\right]_\alpha$ 由 $j_\beta$ 与 $\alpha$ 自旋 PAO $\tilde\mu'_\alpha$ 之间的空间微分重叠确定。

每个同自旋轨道对需要一组 PNO。每个异自旋轨道对则分别需要一组 $\alpha$-PNO 和一组 $\beta$-PNO。因此总共有四类 PNO 集合。

半正则振幅按下式计算，其中 $i,j$ 为自旋轨道，$\tilde\mu\tilde\nu$ 表示非冗余的自旋 PAO。

$$T^{ij}_{\tilde\mu\tilde\nu} = -\frac{\left\langle ij \middle|\middle| \tilde\mu\tilde\nu \right\rangle}{\varepsilon_{\tilde\mu} + \varepsilon_{\tilde\nu} - F_{ii} - F_{jj} }$$

同自旋情形满足
$\left\langle i_\alpha j_\alpha \middle|\middle| \tilde\mu_\alpha\tilde\nu_\alpha 
\right\rangle= \left\langle i j \middle| \tilde\mu \tilde\nu \right\rangle- \left\langle i j \middle| \tilde\nu 
\tilde\mu \right\rangle$，而异自旋情形满足
$\left\langle i_\alpha j_\beta \middle|\middle| 
\tilde\mu_\alpha\tilde\nu_\beta \right\rangle= \left\langle i j \middle| \tilde\mu \tilde\nu \right\rangle$.

对于异自旋轨道对，分别对 $\mathbf{T}^{ij} \mathbf{T}^{ij\dagger}$ 和 $\mathbf{T}^{ij\dagger} \mathbf{T}^{ij}$ 对角化，得到 $\alpha$-PNO 和 $\beta$-PNO。对于同自旋轨道对，电子对密度是对称的，因此只需一组 PNO。凡自然占据数的绝对值低于阈值 $T_\text{CutPNO}$ 的 PNO 均被舍弃。

对以下三种情况，均需解下列残差方程：
$R^{i_\alpha j_\alpha}_{\tilde a_\alpha 
\tilde b_\alpha}$,
$R^{i_\beta j_\beta}_{\tilde a_\beta \tilde b_\beta}$ 和
$R^{i_\alpha j_\beta}_{\tilde a_\alpha 
\tilde b_\beta}$:

$$\begin{split}
R^{i_\sigma j_\tau}_{\tilde a_\sigma\tilde b_\tau} =& \left\langle i j \middle|\middle| \tilde a \tilde b 
\right\rangle+ \left( \varepsilon_{\tilde a} + \varepsilon_{\tilde b} - F_{ii} - F_{jj} \right) T^{ij}_{\tilde 
a\tilde b} \\
&- \sum_{k_\sigma \neq i_\sigma} \sum_{\tilde c_\sigma \tilde d_\tau} F_{ik} S^{ij, kj}_{\tilde a\tilde c} T^{kj}
_{\tilde c \tilde d}  S^{kj, ij}_{\tilde d\tilde b} - \sum_{k_\tau \neq j_\tau} \sum_{\tilde c_\sigma \tilde d_\tau} 
F_{kj} S^{ij, ik}_{\tilde a\tilde c} T^{ik}_{\tilde c \tilde d}  S^{ik, ij}_{\tilde d\tilde b} = 0
\end{split}$$

RHF 和 UHF 方案的大多数近似一致，但 PNO 截断除外。因此，当 $T_\text{CutPNO}=0$ 时，两者对闭壳层分子会给出相同结果（前提是两个 Hartree-Fock 解相同）。一旦截断 PNO 空间，这一结论就不再成立。因此，即使是闭壳层物种，UHF-DLPNO-MP2 能量也只能与其他 UHF-DLPNO-MP2 能量比较。

我们发现，UHF-DLPNO-MP2 需要更严格的 PNO 阈值。在 NormalPNO 设置下，默认 $T_\text{CutPNO} = 10^{-9}$。各精度设置概览见 {numref}`tab:Settings-LMP2`。与 RHF 实现一样，涉及芯轨道的轨道对，其 PNO 截断阈值按 $T_\text{ScalePNO\_Core}$ 缩放。


DLPNO-MP2 输入中需要用户指定的设置很少：

```orca
# DLPNO-MP2 calculation with standard settings
# sufficient for most purposes
! def2-TZVP def2-TZVP/C DLPNO-MP2 TightSCF

# OR: DLPNO-MP2 with tighter thresholds
# May be interesting for weak interactions, calculations with diffuse basis sets etc.
! def2-TZVP def2-TZVP/C DLPNO-MP2 TightPNO TightSCF

%maxcore 2000

*xyz 0 1
... (coordinates)
*
```

对于 RHF 参考波函数，DLPNO-MP2-F12 方法已实现显式相关处理。{cite}`pavosevic2016lmp2f12` 可选择方案 C（关键词 `! DLPNO-MP2-F12`）或近似程度略高的方案 D（关键词 `! DLPNO-MP2-F12/D`）。一般推荐方案 D，因为它能显著加速计算，而相对于方案 C 引入的误差很小。如下所示，除了 MO 基组和相关拟合基组，两种 F12 方案都需要 CABS 基组。

```orca
# DLPNO-MP2-F12 calculation using approach C
! cc-pVDZ-F12 aug-cc-pVDZ/C cc-pVDZ-F12-CABS DLPNO-MP2-F12 TightSCF

# OR: DLPNO-MP2-F12 calculation using approach D (recommended)
! cc-pVDZ-F12 aug-cc-pVDZ/C cc-pVDZ-F12-CABS DLPNO-MP2-F12/D TightSCF
```

:::{tabularcolumns} \Y{0.16}\Y{0.18}\Y{0.23}\Y{0.23}\Y{0.20}
:::
(tab:Settings-LMP2)=
:::{flat-table} DLPNO-MP2 的精度设置。
:header-rows: 1

* - 设置
  - $T_\text{CutDO}$
  - $T_\text{CutPNO}$ (RHF)
  - $T_\text{CutPNO}$ (UHF)
  - 局域化方法
* - LoosePNO
  - $2 \times 10^{-2}$
  - $10^{-7}$
  - $10^{-8}$
  - AHFB
* - NormalPNO
  - $1 \times 10^{-2}$
  - $10^{-8}$
  - $10^{-9}$
  - AHFB
* - TightPNO
  - $5 \times 10^{-3}$
  - $10^{-9}$
  - $10^{-10}$
  - AHFB
* - VeryTightPNO
  - $2.5 \times 10^{-3}$
  - $10^{-10}$
  - $10^{-11}$
  - AHFB
:::

DLPNO-MP2 专用选项如下。

```orca
%mp2 DLPNO            false  # Do DLPNO-MP2 (also requires RI true)
     TolE             1e-6   # Energy convergence threshold. Default: TolE of SCF
     TolR             5e-6   # Residual convergence threshold. Default: 5 * TolE
     MaxPNOIter       100    # Maximum number of residual iterations
     MaxLocIter       128    # Maximum number of iterations for orbital
                             # localization
     LocMet           AHFB   # Localization method
                             # options: FB, PM, IAOIBO, IAOBOYS, NEWBOYS, AHFB
     LocTol           1e-6   # Localization convergence tolerance
                             # Default: 0.1 * TolG from SCF
     DIISStart_PNO    0      # First iteration to invoke DIIS extrapolation
     MaxDIIS_PNO      7      # length of DIIS vector
     Damp1_PNO        0.5    # Damping before DIIS is started
     Damp2_PNO        0.0    # Damping with DIIS
     MP2Shift_PNO     0.2    # level shift in amplitude update (Eh)
# Truncation parameters:
     TCutPNO          1e-8   # PNO occupation number cutoff (RHF)
                      1e-9   # PNO occupation number cutoff (UHF)
     TScalePNO_Core   1e-2   # Core PNO scaling factor
     TCutDO           1e-2   # Differential overlap cutoff for domain selection
     TCutMKN          1e-3   # Mulliken population cutoff for fitting
                             # domain selection
     FCut             1e-5   # Occupied Fock matrix element cutoff
     TCutPre          1e-6   # Energy threshold for dipole prescreening
     TCutDOij         1e-5   # Maximum differential overlap between screened MOs
     TCutDOPre        3e-2   # Cutoff to select PAOs for domains in prescreening
     TCutC            1e-3   # Cutoff for PAO coefficient truncation
     ScaleTCutC_MO    1.0    # Cutoff for MO truncation: TCutC * ScaleTCutC_MO
     PAOOverlapThresh 1e-8   # Threshold for constructing non-redundant PAOs
end
```

(sec:modelchemistries.mp2.dlpnograd)=
## 局域 MP2 梯度

RHF 版本的 DLPNO-MP2 方法已实现解析梯度。{cite}`Pinski2018GradientCommunication,Pinski2019` 该梯度包含 DLPNO-MP2 能量所有组成部分的完整导数，因此结果应与 DLPNO-MP2 的数值导数一致，数值噪声除外。

使用说明如下。

目前尚未实现 UHF-DLPNO-MP2 版本的梯度。

梯度计算支持自旋分量缩放 MP2。

梯度计算支持双杂化密度泛函。

目前仅支持 Foster-Boys 局域化。默认收敛算法为 `AHFB`，其收敛容差自动设为 SCF 轨道梯度容差的固定倍数。也可选用其他收敛算法，但由于轨道局域化需要足够严格地收敛，不建议这样做。

若只计算性质而不计算完整的核梯度，应显式请求弛豫 MP2 密度。


进行几何优化时，以下几点值得注意，其中有些也适用于 DLPNO-MP2 以外的方法。

根据截至 2018 年的经验，我们预计 DLPNO-MP2 梯度最适合用于约含 70–150 个原子的体系的几何优化。即使对仅含 50–60 个原子或更小的体系，它也可能比 RI-MP2 快，但耗时差别可能不大。含 200 个或更多原子的结构当然也能优化，而且已有成功实例；不过，若需要很多个几何优化步，耗时可能很长。另一方面，对含数百个原子的体系仍可进行单点梯度或密度计算。

使用 DLPNO-MP2 进行几何优化的成本明显高于使用 GGA 或杂化 DFT 泛函。因此，通常宜先用经过色散校正的 DFT 优化结构，再以所得结构作为几何优化的起点。

RIJCOSX 可以显著加快交换项的计算，但必须仔细选择积分网格。例如，网格不够大可能使平面分子发生面外畸变。ORCA 5 更新后的默认网格（`DefGrid2-3`）应足以准确优化中性主族化合物。因此，我们推荐在一般情况下使用这些网格，对于较复杂的问题则应仔细核验。即使用这样的网格，当基组达到三重 ζ 或更高水平时，计算仍远快于“常规”Hartree-Fock。

也可以使用 RIJONX。

双杂化泛函的交换–相关部分应使用足够大的网格。SCF 计算耗时仅为 DLPNO-MP2 计算的一小部分，因网格精度不足而牺牲结果质量，反而浪费机时。

大型结构常给几何优化器带来困难。调整信赖半径、修改 `AddExtraBonds` 功能的设置或更改几何优化器的其他设置，都可能有所帮助。有时先用计算开销较低的电子结构方法测试几何优化器的设置会更方便。

最后，某些几何优化问题确实可能源于 DLPNO 近似。高精度计算本就不宜使用 `LoosePNO`；若在 `NormalPNO` 设置下遇到困难，改用 `TightPNO` 可能解决问题。

在开发过程中，我们遇到了若干与轨道局域化 Z 矢量方程有关的问题。为克服这些问题并使程序尽可能稳健，我们作了细致处理，同时也允许用户调整若干设置。这方面的详细说明请参阅关于 DLPNO-MP2 梯度的完整论文 {cite}`Pinski2019`。

程序为轨道局域化 Z 矢量方程实现了多种求解器。默认采用迭代共轭梯度法。也可采用 DIIS 加速的 Jacobi 求解器，但其表现往往不及共轭梯度法。此外，对于较小体系，还可用直接求解器作为其他方法失效时的备选。对于 $n$ 个占据轨道，线性方程组的维数为 $n(n-1)/2$，所需内存和浮点运算次数分别按 $O(n^4)$ 和 $O(n^6)$ 增长，因此大体系难以采用直接求解器。

CPSCF 求解器的设置方式与正则 MP2 相同。

在某些情况下，轨道局域化函数的轨道 Hessian 矩阵可能具有零或近零特征值，使局域化 Z 矢量方程奇异。典型原因是局域轨道存在连续简并；某些分子对称性下可能出现这种情况，但并非必然。{cite}`Scheurer2000` 典型征兆是：不采用 DLPNO 近似时，预计体系的 MP2 密度特征值应介于 2 与 0 之间，而实际却出现大于 2 或小于 0 的自然占据数。

为处理上述问题，程序可以消去局域化函数轨道 Hessian 矩阵中对应于奇异或近奇异方向的特征矢量。若特征值低于 `ZLoc_EThresh`（芯轨道则为 `ZLoc_EThresh_core`），相应矢量会按这一修正方案处理。如果程序消去了特征矢量，有时应检查计算的性质是否合理，至少应核对自然占据数。默认采用 Davidson 对角化计算 Hessian 矩阵的特征矢量；对于较小的体系，也可以选择直接对角化。

将 `ZLoc_EThresh` 设为 0 即可完全关闭局域化轨道 Hessian 矩阵的对角化。

如果输出中的“Asymmetric localization equation residual norm”超过局域化 Z 矢量方程的容差（`ZLoc_Tol`），通常有两种可能的原因：(1) 局域轨道收敛得不够严格（`LocTol` 过大）或尚未收敛；(2) 轨道局域化 Hessian 矩阵存在未被消去的小特征值。

使用方法与 RI-MP2 一样简便。例如，下列输入计算梯度和自然轨道：

```orcainput
! DLPNO-MP2 def2-SVP def2-SVP/C TightSCF EnGrad
%MaxCore 512
# With 'EnGrad', specifying 'density relaxed' is unnecessary.
# However, it is needed when calculating properties without the gradient.
%MP2 Density Relaxed
     NatOrbs True
     End
*xyz 0 1
C   0.000   0.000   0.000
O   0.000   0.000   1.162
O   0.000   0.000  -1.162
*
```

此实现支持自旋分量缩放，也可与双杂化密度泛函配合使用。要调用后者，请在泛函名称前加上“`DLPNO-`”前缀。下例展示了使用双杂化密度泛函进行简单几何优化的输入：

```orcainput
! DLPNO-B2PLYP D3 NormalPNO def2-TZVP def2-TZVP/C Opt
%MaxCore 1000
*xyz 0 1
O   0.000   0.000   0.000
H   0.000   0.000   1.000
H   0.000   1.000   0.000
*
```

对于较小的体系，DLPNO-MP2 和 RI-MP2 的性能差别并不特别大；当体系超过约 70–80 个原子时，与 RI-MP2 相比，DLPNO-MP2 可大幅节省机时。

由于 MP2 几何优化的成本较高，通常宜采用已充分优化的初始结构（例如，以经过色散校正的 DFT 泛函优化得到的结构）。此外，强烈建议为 RIJCOSX 或交换–相关泛函（如适用）采用高精度网格，因为 SCF 迭代只占总计算成本的一小部分。若计算性质而不请求梯度，则需在 `%MP2-block` 中指定 `Density Relaxed`。

导数计算目前仅支持 Foster-Boys 局域化方案。DLPNO-MP2 默认采用 `AHFB` 进行局域化。由于梯度计算要求局域轨道严格收敛，强烈建议保留这一设置。

与梯度相关的选项汇总如下：

```orca
# Settings specific to the localization equation z-solver
%mp2 ZLoc_Solver        CG      # Use conjugate gradient solver (default)
                        DIR     # Use direct solver
                        JAC     # Use DIIS-accelerated Jacobi solver
     ZLoc_Tol           1.0e-3  # Residual convergence tolerance for the
                                # localization Z-solver
                                # Default: same value as Z_Tol for CPSCF
     ZLoc_MaxIter       1024    # Maximum localization Z-solver iterations
     ZLoc_MaxDIIS       10      # Number of DIIS vectors for the Jacobi solver
     ZLoc_Shift         0.2     # Shift for the Jacobi solver
# Options for eliminating (near-)singular eigenvectors of the
# orbital Hessian of the localization function.
     ZLoc_EThresh       3.0e-4  # Eigenvectors with an eigenvalue below
                                # this threshold are eliminated.
     ZLoc_EThresh_core  3.0e-4  # Same as ZLoc_EThresh, but for the core orbitals.
                                # Default: identical value as ZLoc_EThresh.
# Options for determining eigenvectors of the localization orbital Hessian.
     ZLoc_UseDavidson   True    # Use Davidson diagonalization.
                                # If false, use direct diagonalization.
     ZLoc_DVDRoots      32      # Number of Davidson roots to be determined.
     ZLoc_DVDNIter      256     # Number of Davidson iterations.
     ZLoc_DVDTolE       3.0e-10 # Eigenvalue tolerance for the Davidson solver.
                                # Default: 1e-6 * ZLoc_EThresh
     ZLoc_DVDTolR       1.0e-7  # Residual tolerance for the Davidson solver.
                                # Default: 0.1 * (ZLoc_Tol)^2
     ZLoc_DVDMaxDim     10      # During Davidson diagonalization, the space of
                                # trial vectors is expanded up to
				# MaxDim * DVDRoots.
# Choice of the PNO processing algorithm.
     DLPNOGrad_Opt      AUTO      # Chooses automatically between RAM and DISK
                                  # (default and recommended)
                        RAM       # Enforce memory-based one-pass algorithm
                        DISK      # Enforce disk-based two-pass algorithm
                        BUFFERED  # Buffered algorithm. Usage is discouraged.
                                  # Experimental, unpredictable I/O performance.
end
```


(sec:modelchemistries.mp2.dlpnoresp)=
## 局域 MP2 的二阶导数与响应性质

对于闭壳层 DLPNO-MP2（以及双杂化 DFT），程序已实现对电场和磁场的解析二阶导数。{cite}`StoychevDLPNO-MP2Response` 因此，可解析计算偶极极化率张量和 NMR 屏蔽张量，后者可选择是否采用 GIAO。该实现支持自旋分量缩放和双杂化泛函。使用 `NormalPNO` 阈值时，所得性质的误差远低于 0.5%。关于 DLPNO-MP2 二阶导数实现的更多信息，请参阅 {ref}`sec:modelchemistries.mp2.dlpnoresp`、电学性质（{ref}`sec:spectroscopyproperties.elprop`）、磁学性质（{ref}`sec:spectroscopyproperties.properties.eprnmr`）和 CP-SCF 设置（{ref}`sec:essentials.cpscf`）。{ref}`sec:modelchemistries.mp2.dlpno` 和 {ref}`sec:modelchemistries.mp2.dlpnograd` 中讨论的注意事项和选项在此同样适用，以下补充说明二阶导数特有的问题。

对于超过约 70 个原子或 300 个相关电子的体系，预计 DLPNO-MP2 响应性质计算比相应的 RI-MP2 计算更快。

使用默认的 `NormalPNO` 阈值时，局域近似给所计算性质引入的相对误差小于 0.5%，比 MP2 相对于 CCSD(T) 等更精确方法的固有误差小 5–10 倍。

与能量或一阶性质相比，DLPNO-MP2 二阶导数对近似线性相关和其他数值问题敏感得多。我们已尽力选取合理且稳健的默认值，但仍建议审慎评估结果，尤其是在使用弥散基组或数值积分（DFT、COSX）时。涉及数值积分时推荐使用 `DefGrid3`。

尤其要注意，PAO 域中的近似冗余会使算法出现数值不稳定。因此应以 `PAOOverlapThresh=1e-5` 截断 PAO 域，这一阈值高于能量和梯度计算的默认值。因此，包含响应性质计算的作业与不包含此类计算的作业可能给出略有不同的能量和梯度。这一差异远小于该方法相对 RI-MP2 的误差，但在计算相对能量等量时，仍宜在所有计算中使用相同的 `PAOOverlapThresh`。

出于同样的原因，采用弥散基组时建议在 `%scf` 块中设置 `SThresh=1e-6`。

另一种不稳定性源于保留和舍弃的 PNO 之间占据数相差太小，可能导致很大的误差。程序在 DLPNO-MP2 弛豫密度计算期间输出最小差值：

::: ORCAoutput 0
Smallest occupation number difference between PNOs and complementary
PNOs. Absolute: 3.10e-10 Relative: 3.28e-02
:::

我们发现，相对差值小于 $10^{-3}$ 时值得留意，而这种情况并不少见。为了对不稳定方程进行正则化，程序施加大小为 $T_\text{CutPNO}$ 乘以 $T_\text{ScalePNO\_LShift}$ 的能级位移。响应性质计算默认采用合理的 `TScalePNO_LShift=0.1`，梯度或能量计算则不采用这一默认值，因为在后两类计算中未观察到此问题。因此，上文关于不同计算之间保持设置一致的说明同样适用。

响应性质计算尚未实现 `DLPNOGrad_Opt=BUFFERED` 选项。

下面给出一个简单的 DLPNO-MP2 NMR 屏蔽计算示例：

```orcainput
! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR
# MP2 relaxed density is requested automatically
*xyz 0 1
  H 0 0 0
  F 0 0 0.9
*
```

DLPNO-MP2 响应性质计算所用的附加选项汇总如下：

```orca
%mp2
     PAOOverlapThresh 1e-5   # Threshold for constructing non-redundant PAOs
                             # Default is 1e-8 for energy/gradient calculations!
     TScalePNO_LShift 0.1    # Level shift for PNO constraint equations:
                             # TScalePNO_LShift * TCutPNO
                             # Default is 0 for energy/gradient calculations!
end
```

下例使用 DLPNO-MP2，在 DSD-PBEP86 水平计算 NMR 屏蔽张量和偶极极化率张量。请注意，无论对屏蔽还是极化率，def2-TZVP 都未必是理想的基组。

```orcainput
! DLPNO-DSD-PBEP86/2013 D3BJ def2-TZVP def2-TZVP/C TightSCF NoFrozenCore
! RIJCOSX def2/J DefGrid3      # Use RIJCOSX with tighter grid settings
! NMR                          # Request NMR shielding
%elprop Polar 1 end            # Request polarizability
%mp2                           # These settings are default for response properties
   Density Relaxed
   PAOOverlapThresh 1e-5
   TScalePNO_LShift 0.1
end
%eprnmr 
  GIAO_2el GIAO_2el_RIJCOSX    # Also use RIJCOSX for GIAO integrals
end                            # (This is the default for !RIJCOSX)
*xyzfile 0 1 geometry.xyz
```

(sec:modelchemistries.mp2.dlpno-numeric)=
## DLPNO-MP2 数值导数

局域相关方法中的各类截断会在势能面上引入微小的不连续性。例如，微小位移可能改变相关域的大小，使轨道域近似的误差稍有增减。DLPNO-MP2 的默认截断阈值足够保守，这些不连续性在使用解析梯度的几何优化中通常不会造成问题。{cite}`Pinski2019` 然而，若通过有限差分求取 DLPNO-MP2 能量、梯度或性质的（半）数值导数，则可能出现很大误差。此时宜在施加位移后保持轨道对列表和相关域固定。目前可按以下步骤实现。首先，在参考几何结构上进行计算，并额外设置 `StoreDLPNOData=true`：

```orcainput
! DLPNO-MP2 def2-SVP def2-SVP/C VeryTightSCF
%base "calc0"
%mp2
  StoreDLPNOData true
end
*xyzfile 0 1 geom0.xyz
```

程序将额外生成 *calc0.MapDLPNO00.tmp*、*calc0.MapDLPNOPre0.tmp*、*calc0.IJLIST.0.tmp*、*calc0.IJLISTSCR.0.tmp* 和 *calc0.IJNPNO.0.tmp*。下一步计算需要将这些文件与保存局域轨道的 *calc0.loc* 一同放在工作目录中。在位移后的几何结构上按如下方式计算：

```orcainput
! DLPNO-MP2 def2-SVP def2-SVP/C VeryTightSCF
%mp2
  RefBaseName "calc0"
end
*xyzfile 0 1 geom1.xyz
```

程序使用 *calc0.loc* 中的轨道作为局域化的初始猜测，并按最大重叠将参考轨道与新轨道逐一匹配。从 *calc0.IJLIST.0.tmp* 和 *calc0.IJLISTSCR.0.tmp* 分别读取纳入相关计算和被筛除的轨道对列表，从 *calc0.MapDLPNO00.tmp* 和 *calc0.MapDLPNOPre0.tmp* 读取域信息（MO-PAO、MO-Aux 等）。每个轨道对的 PNO 数目（存储于 *calc0.IJNPNO.0.tmp*）也与参考计算保持一致：保留占据数最高的一组，不再按 $T_\text{CutPNO}$ 进行筛选。

按上述流程手动计算各类 DLPNO-MP2 性质对几何坐标的导数，应该能够提高精度和数值稳定性；这也适用于需要在位移结构上求解析一阶或二阶导数的性质。对于半数值 Hessian 矩阵计算（`NumFreq`），只需如下例添加 `StoreDLPNOData=true`，其余步骤由 ORCA 自动处理。出于 {ref}`sec:modelchemistries.mp2.dlpnoresp` 所述的原因，为保证数值稳定性，还建议增大 `PAOOverlapThresh` 并对 PNO 施加能级位移。

```orca
! DLPNO-MP2 def2-SVP def2-SVP/C VeryTightSCF NumFreq
%mp2
  StoreDLPNOData true
  PAOOverlapThresh 1e-5
  TScalePNO_LShift 0.1
end
# geometry definition
```

请注意，如果轨道局域化 Hessian 矩阵奇异或接近奇异，参考结构与位移结构之间的轨道匹配很可能失败。目前尚未针对该问题实现解决方案。


(sec:modelchemistries.mp2.multilevel)=
## 多层级 DLPNO-MP2 计算

使用 DLPNO-MP2 方法，可以用不同精度处理体系中不同片段之间的相互作用，也可以将某些相互作用完全排除在电子相关处理之外。DLPNO-CCSD(T) 框架下的详细讨论见 {ref}`sec:modelchemistries.mdci.multilevel` 和文献 {cite}`Sparta2017`。此处仅介绍 MP2 模块提供的功能及所需输入。目前只有闭壳层 DLPNO-MP2 支持多层计算，也可计算多层梯度和响应性质。必须先定义片段，参见 {ref}`sec:essentials.fragmentation`。

```orca
! DLPNO-MP2 NoFrozenCore TightPNO
%mp2
  LoosePNOFragInter  {1 *} # * can be used as a wildcard for either or both indices
  NormalPNOFragInter {1 1} {1 2} # multiple fragment pairs can be listed like this
  TightPNOFragInter  {2 3}
  HFFragInter        {3 1} {4 2}
  CustomFragInter
    FragPairs        {4 4} {3 4} # pair definition is required
    HFOnly           false # flag to skip MP2 for these pairs - same as HFFragInter
    FrozenCore       false # flag to skip core correlation - requires !NoFrozenCore
    TCutPNO          1e-8  # custom value for these pairs
    TCutDO           1e-2  # custom value for these pairs
    TCutDOij         1e-5  # custom value for these pairs
    TCutPre          1e-6  # custom value for these pairs
  end
end
# geometry and fragment definition
```

请注意，一对给定的片段只能归入一个层级，输入中较后的定义会覆盖较早的定义。因此，若上述输入用于含 4 个片段的计算，片段 1–4 之间的相互作用采用 `LoosePNO` 阈值；片段 1 内部以及片段 1 与 2 之间的相互作用采用 `NormalPNO` 阈值；2–3 对采用 `TightPNO`；1–3 和 2–4 对仅在 HF 水平处理；3–4 和 4–4 对采用 $T_\text{CutPNO}=10^{-8}$ 和 $T_\text{CutDO}=10^{-2}$（即 `NormalPNO` 默认值）；2–2 和 3–3 对则沿用全局设置（`TightPNO`）。

[^1]: 不过，我们有时也遇到过大得难以接受的误差，尤其是在涉及过渡金属和芯轨道时。因此，使用单精度浮点数时务必谨慎，并复核结果！


(sec:modelchemistries.mp2.expcorrelation)=
## 显式相关 MP2 计算

ORCA 提供高效的显式相关模块，可用于 MP2 和耦合簇计算（见 {ref}`sec:modelchemistries.mdci.expcorrelation`）。该模块将在后文结合耦合簇计算介绍。


(sec:modelchemistries.mp2.dft)=
## “双杂化”密度泛函理论中的 MP2
```{index} 双杂化 DFT 与 MP2
```

双杂化 DFT 梯度具有稍为一般的形式，下面简要介绍其理论。

Grimme 提出的含微扰校正和梯度校正的杂化泛函，其能量表达式为：

$$\begin{gathered}
E=V_{NN} +\left\langle { \mathrm{\mathbf{Ph} }^{+} } \right\rangle+ \frac{1}{2}\int{\int{ \frac{\rho \left({ \mathrm{\mathbf{r} }_{1} } \right)\rho \left({ \mathrm{\mathbf{r} }_{2} } \right)}{\left|{\mathrm{\mathbf{r} }_{1} -\mathrm{\mathbf{r} }_{2} } 
\right|}d\mathrm{\mathbf{r} }_{1} d\mathrm{\mathbf{r} }_{2} } } -\frac{1}{2}a_{x} 
\sum\limits_{\mu \nu \kappa \tau \sigma } { P_{\mu \kappa }^{\sigma } P_{\nu 
\tau }^{\sigma } \left({ \mu \nu \vert \kappa \tau } \right)} +c_{\text{DF} } E_{\text{XC} } 
\left[{ \rho_{\alpha } ,\rho_{\beta } } \right]+c_{\text{PT} } E_{\text{PT} } \end{gathered}$$

$$\begin{gathered}
E = E_{\text{SCF}} + c_{\text{PT}}E_{\text{PT}}
\end{gathered}$$ (eqn:61)

<!--$$\hspace{-12.75cm}= E_{\text{SC}F} +c_{\text{PT} } E_{\text{PT} } 
$$ (eqn:61)-->

这里 $V_{NN}$ 为核排斥能，$h_{\mu \nu }$ 为常规单电子算符的矩阵元，包含动能和电子–核吸引项（$\left\langle {\mathrm{\mathbf{ab} }} \right\rangle$ 表示下列矩阵乘积的迹：$\mathrm{\mathbf{ab} })$。分子自旋轨道照例用以原子为中心的基函数展开（$\sigma =\alpha ,\beta )$：

$$\psi_{p}^{\sigma } \left({ \mathrm{\mathbf{r} }} \right)=\sum_\mu{ c_{\mu 
p}^{\sigma } \varphi_{\mu } \left({ \mathrm{\mathbf{r} }} \right)} 
$$ (eqn:62)

其中 $c_{\mu p}^{\sigma }$ 为 MO 系数。总密度如下（全文假设采用实轨道）：

$$\rho \left({ \mathrm{\mathbf{r} }} \right)=\sum_{i\sigma } { \left|{ \psi 
_{i}^{\sigma } \left({ \mathrm{\mathbf{r} }} \right)} \right|^{2} } 
=\sum_{\mu \nu \sigma } { P_{\mu \nu }^{\sigma } \varphi_{\mu } 
\left({ \mathrm{\mathbf{r} }} \right)\varphi_{\nu } \left({ \mathrm{\mathbf{r} }} 
\right)} =\rho^{\alpha }\left({ \mathrm{\mathbf{r} }} \right)+\rho^{\beta }\left({\mathrm{\mathbf{r} }} \right)$$ (eqn:63)

其中
$\mathrm{\mathbf{P} }=\mathrm{\mathbf{P} }^{\alpha }+\mathrm{\mathbf{P} }^{\beta }$
且 $P_{\mu \nu }^{\sigma } =\sum_{i_{\sigma } } { c_{\mu i}^{\sigma } c_{\nu i}^{\sigma } }$。

式 {eq}`eqn:61` 的第二项表示库仑自排斥，第三项表示 Hartree-Fock 交换的贡献，其中双电子积分定义为：

$$\left({ \mu \nu \vert \kappa \tau } \right)=\int{ \int{ \phi_{\mu } \left({\mathrm{\mathbf{r} }_{1} } \right)\phi_{\nu } \left({ \mathrm{\mathbf{r} }_{1} } 
\right)r_{12}^{-1} \phi_{\kappa } \left({ \mathrm{\mathbf{r} }_{2} } \right)\phi 
_{\tau } \left({ \mathrm{\mathbf{r} }_{2} } \right)d\mathrm{\mathbf{r} }_{1} d\mathrm{\mathbf{r} }_{2} } } 
$$ (eqn:64)

混合参数 $a_{x}$ 控制 Hartree-Fock 交换所占的比例，是一个半经验参数。交换–相关贡献可写为：

$$E_{\text{XC} } \left[{ \rho_{\alpha } ,\rho_{\beta } } \right] = 
\left({ 1-a_{x} } \right) E_{\text{X} }^{\text{GGA} } \left[{ \rho_{\alpha } ,\rho_{\beta } } \right] 
+ b E_{\text{C} }^{\text{GGA} } \left[{ \rho_{\alpha } ,\rho_{\beta } } \right]$$ (eqn:65)

其中，
$E_{\text{X} }^{\text{GGA} } \left[{ \rho_{\alpha } ,\rho_{\beta } } \right]$
是该交换–相关泛函的交换部分，
$E_{\text{C} }^{\text{GGA} } \left[{ \rho_{\alpha } ,\rho_{\beta } } \right]$
是其相关部分。参数 $b$ 控制 DFT 相关能在总能量中所占的比例，$c_{\text{DF} }$ 是整体缩放因子。改变参数即可从 Hartree-Fock 理论（$a_{\text{X} } =1$，$c_{\text{DF} } =0$，$c_{\text{PT} } =0)$过渡到 MP2 理论（$a_{\text{X} } =1$，$c_{\text{DF} } =0$，$c_{\text{PT} } =1$）、纯 DFT（$a_{\text{X} } =1$，$c_{\text{DF} } =0$，$c_{\text{PT} } =1$）、杂化 DFT（$0 < a_{\text{X} } <1$，$c_{\text{DF} } =1$，$c_{\text{PT} } =0)$，直至本文讨论的一般微扰校正方法（$0<a_{\text{X} } <1$，$c_{\text{DF} } =1$，$0<c_{\text{PT} } <1$）。如 Grimme 的详细论述所示，B2-PLYP 泛函采用 Lee-Yang-Parr（LYP）泛函作为相关部分，Becke 1988（B88）泛函作为 GGA 交换部分。确定的最优半经验参数为 $a_{\text{X} } =0.53$、$c_{\text{PT} } =0.27$、$c_{\text{DF} } =1$ 和 $b=1-c_{\text{PT} }$。为方便起见，下文不再在交换–相关部分显式标出参数 $a_{\text{X} }$ 和 $b$，并将梯度校正的交换–相关能改写为：

$$E_{\text{XC} } \left[{ \rho^{\alpha },\rho^{\beta } } \right]=\int{ f\left({ \rho 
^{\alpha },\rho^{\beta },\gamma^{\alpha \alpha },\gamma^{\beta \beta 
},\gamma^{\alpha \beta } } \right)d\mathrm{\mathbf{r} }}
$$ (eqn:66)

其中梯度不变量为
$\gamma^{\sigma{ \sigma }'}=\vec{{\nabla } }\rho^{\sigma }\vec{{\nabla } }
\rho^{{\sigma }'}$。式 (48) 的最后一项表示经缩放的二阶微扰能：

$$E^{\text{PT2} }=\frac{1}{2}\sum_{i_{\alpha } <j_{\alpha } } { \left\langle {\mathrm{\mathbf{t} }^{i_{\alpha } j_{\alpha } } { \mathrm{\mathbf{\overline{K} }} }^{i_{\alpha } j_{\alpha } +} } 
\right\rangle} 
+\frac{1}{2}\sum_{i_{\beta } <j_{\beta } } { \left\langle { \mathrm{\mathbf{t} }^{i_{\beta } j_{\beta } } 
\mathrm{\mathbf{\overline{{K} }} }^{i_{\beta } 
j_{\beta } +} } \right\rangle} +\sum_{i_{\alpha } ,j_{\beta } } 
{\left\langle { \mathrm{\mathbf{t} }^{i_{\alpha } j_{\beta } } { \mathrm{\mathbf{\overline{K} }} }^{i_{\alpha } j_{\beta } 
+} } \right\rangle}
$$ (eqn:67)

将 PT2 振幅写成矩阵 $\mathrm{\mathbf{t} }^{i_{\sigma } j_{{\sigma }'} }$，其矩阵元为：

$$t_{a_{\sigma } b_{{\sigma }'} }^{i_{\sigma } j_{{\sigma }'} } 
=\bar{{K} }_{a_{\sigma } b_{{\sigma }'} }^{i_{\sigma } j_{{\sigma }'} } 
\left({ \varepsilon_{i}^{\sigma } +\varepsilon_{j}^{{\sigma }'} 
-\varepsilon_{a}^{\sigma } -\varepsilon_{b}^{{\sigma }'} } \right)^{-1}
$$ (eqn:68)

这里假定轨道为正则轨道，轨道能量为 $\varepsilon_{p}^{\sigma }$。交换算符矩阵为
$K_{a_{\sigma } b_{{\sigma }'} }^{i_{\sigma } j_{{\sigma }'} } =\left({ i_{\sigma } 
a_{\sigma } \vert j_{{\sigma }'} b_{{\sigma }'} } \right)$，反对称化交换积分定义为
$\bar{{K} }_{a_{\sigma } b_{{\sigma }'} }^{i_{\sigma } j_{{\sigma }'} } =\left({ i_{\sigma } a_{\sigma } \vert 
j_{{\sigma }'} b_{{\sigma }'} } \right)-\delta_{\sigma{ \sigma }'} \left({ i_{\sigma } b_{\sigma } \vert _{\sigma } 
a_{\sigma } } \right)$.

轨道满足 SCF 方程，SCF 算符的矩阵元为：

$$F_{\mu \nu }^{\sigma } =h_{\mu \nu } +\sum_{\kappa \tau } { P_{\kappa 
\tau } \left({ \mu \nu \vert \kappa \tau } \right)-a_{\text{X} } P_{\kappa \tau 
}^{\sigma } \left({ \mu \kappa \vert \nu \tau } \right)} +c_{\text{DF} } \left({ \mu 
\vert V_{\text{XC} }^{\sigma } \vert \nu } \right)$$ (eqn:69)

对于梯度校正泛函，交换–相关势的矩阵元为：{cite}`szabo1989modern`

$$\left({ \mu \vert V_{\text{XC} }^{\alpha } \vert \nu } \right)=\int{ \left\{{\frac{\delta f}{\delta \rho_{\alpha } \left({ \mathrm{\mathbf{r} }} 
\right)}\left({ \varphi_{\mu } \varphi_{\nu } } \right)+2\frac{\delta 
f}{\delta \gamma_{\alpha \alpha } }\vec{{\nabla } }\rho_{\alpha } 
\vec{{\nabla } }\left({ \varphi_{\mu } \varphi_{\nu } } 
\right)+\frac{\delta f}{\delta \gamma_{\alpha \beta } }\vec{{\nabla } }\rho 
_{\beta } \vec{{\nabla } }\left({ \varphi_{\mu } \varphi_{\nu } } \right)} 
\right\}d\mathrm{\mathbf{r} }} 
$$ (eqn:70)

式 {eq}`eqn:61` 的能量取决于 MO 系数和 PT2 振幅，也通过 $V_{NN}$、$V_{eN}$（包含它的算符为 $h)$和基函数显式依赖于分子几何结构。遗憾的是，该能量仅对 PT2 振幅具有变分平稳性，因为这些振幅可视为通过极小化 Hylleraas 泛函而优化得到：

$$E_{\text{PT2} } =\min_{\mathrm{\mathbf{t}}} \left\{{\frac{1}{2}\sum_{i_{\alpha} <j_{\alpha}} { \left\langle { \mathrm{\mathbf{t} }^{i_{\alpha } j_{\alpha } }
{\mathbf{\overline{{K}}}}^{i_{\alpha } 
j_{\alpha } +} } \right\rangle} +\frac{1}{2}\sum_{i_{\beta } 
<j_{\beta } } { \left\langle {{\mathbf{t} }^{i_{\beta } j_{\beta } } {{\mathbf{\overline{K} }} }^{i_{\beta } 
j_{\beta } +} } \right\rangle} 
+\sum_{i_{\alpha } j_{\beta } } { \left\langle {{\mathbf{t} }^{i_{\alpha } j_{\beta } } 
{\mathbf{\overline{{K} }} }^{i_{\alpha } 
j_{\beta } +} } \right\rangle+\left\langle {{\mathbf{D}'}^{\alpha }{\mathbf{F} }^{\alpha +} } 
\right\rangle+\left\langle {{\mathbf{D}'}^{\beta }{\mathbf{F} }^{\beta +} } \right\rangle} } 
\right\}
$$(eqn;71)

未弛豫 PT2 差分密度定义为：

$${D}_{ij}^{'\alpha } =-\frac{1}{2}\sum_{k_{\alpha } } { \left\langle { \mathrm{\mathbf{t} }^{i_{\alpha } k_{\alpha } } 
\mathrm{\mathbf{t} }^{k_{\alpha } j_{\alpha } 
} } \right\rangle} -\sum_{k_{\beta } } { \left\langle { \mathrm{\mathbf{t} }^{i_{\alpha } k_{\beta } } 
\mathrm{\mathbf{t} }^{k_{\beta } j_{\alpha } } 
} \right\rangle}
$$ (eqn:72)

$${D}_{ab}^{'\alpha } =\sum_{i_{\alpha } <j_{\alpha } } { \mathrm{\mathbf{t} }^{i_{\alpha } j_{\alpha } } 
\mathrm{\mathbf{t} }^{i_{\alpha } j_{\alpha } 
+} } +\sum_{i_{\beta } j_{\alpha } } { \mathrm{\mathbf{t} }^{i_{\beta } 
j_{\alpha } +} \mathrm{\mathbf{t} }^{i_{\beta } j_{\alpha } } }
$$ (eqn:73)

自旋向下的未弛豫差分密度有类似的表达式。对振幅极小化此泛函即得二阶微扰能。式 {eq}`eqn:61` 的 SCF 部分对参数“$x$”的导数可以直接求出，其熟知的表达式为：

$$\begin{array}{l}
 E_{\text{SCF} }^{x} =V_{NN}^{x} +\left\langle { \mathrm{\mathbf{Ph} }^{x} } \right\rangle
+\left\langle { \mathrm{\mathbf{W} }^{SCF}\mathrm{\mathbf{S} }^{\left( x \right)} } 
\right\rangle+\sum_{\mu \nu \kappa \tau } { \Gamma_{\mu \nu \kappa 
\tau } \left({ \mu \nu \vert \kappa \tau } \right)^{\left( x \right)} } \\ 
\hspace{1cm}
+\underbrace{\sum_\sigma}_{\left({ {\sigma }'\ne \sigma } \right)}
{\int{ \left\{{ \frac{\delta f}{\delta \rho_{\sigma } \left({\mathrm{\mathbf{r} }} \right)}\rho_{\sigma }^{\left( x \right)} +2\frac{\delta 
f}{\delta \gamma_{\sigma \sigma } }\vec{{\nabla } }\rho_{\sigma } 
\vec{{\nabla } }\rho_{\sigma }^{\left( x \right)} +\frac{\delta f}{\delta 
\gamma_{\sigma{ \sigma }'} }\vec{{\nabla } }\rho_{{\sigma }'} \vec{{\nabla 
} }\rho_{\sigma }^{\left( x \right)} } \right\}d\mathrm{\mathbf{r} }} } \\ 
 \end{array}
$$ (eqn:74)

上标“$x$”表示对微扰“$x$”的导数，带圆括号的上标表示只对基函数求关于“$x$”的导数。例如：

$$\begin{array}{l}
 \rho_{\sigma }^{\left( x \right)} =\sum_{\mu \nu } P_{\mu \nu 
}^{\sigma } \left\{\frac{\partial \varphi_{\mu } }{\partial x}\varphi 
_{\nu } +\varphi_{\mu } \frac{\partial \varphi_{\nu } }{\partial x} 
\right\}\\ 
 h_{\mu \nu }^{x} =\left( \frac{\partial \varphi_{\mu } }{\partial x}\vert 
\hat{{h} }\vert \varphi_\nu  \right)+\left( \varphi_{\mu } \vert 
\hat{{h} }\vert \frac{\partial \varphi_{\nu } }{\partial x} \right)+\left( 
\varphi_{\mu } \vert \frac{\partial \hat{{h} }}{\partial x}\vert \varphi 
_{\nu }  \right) \\ 
 \end{array}
$$ (eqn:75)

在式 {eq}`eqn:74` 中，**S** 为重叠矩阵，**W**$^{\text{SCF} }$ 为能量加权密度：

$$W_{\mu \nu }^{\text{SCF} } =W_{\mu \nu }^{\alpha ;\text{SCF} } +W_{\mu \nu }^{\beta ;\text{SCF} } 
=-\sum_{i\sigma } { c_{\mu i}^{\sigma } c_{\nu i}^{\sigma } 
\varepsilon_{i}^{\sigma } } 
$$ (eqn:76)

此时，有效双粒子密度矩阵完全可分离，可写为：

$$\Gamma_{\mu \nu \kappa \tau } =\frac{1}{2}P_{\mu \nu } P_{\kappa \tau 
} -\frac{1}{2}a_{x} P_{\mu \kappa }^{\alpha } P_{\nu \tau }^{\alpha } 
-\frac{1}{2}a_{x} P_{\mu \kappa }^{\beta } P_{\nu \tau }^{\beta }
$$ (eqn:77)

PT2 部分的导数要复杂得多，因为 $E_{\text{PT2} }$ 对分子轨道变化不具有变分平稳性，因此需要求解耦合微扰 SCF（CP-SCF）方程。按惯例，将微扰轨道用未扰动轨道展开：

$$\psi_{p}^{\sigma ;x} \left({ \mathrm{\mathbf{r} }} \right)=\sum_q 
{U_{qp}^{\sigma ;x} \psi_{q}^{\sigma } \left({ \mathrm{\mathbf{r} }} \right)} 
$$ (eqn:78)

**U** 的占据–占据块和虚–虚块照例通过对正交归一约束求导确定：

$$U_{ij}^{\sigma ;x} =-\frac{1}{2}S_{ij}^{\sigma \left( x \right)}
$$ (eqn:79)

$$U_{ab}^{\sigma ;x} =-\frac{1}{2}S_{ab}^{\sigma \left( x \right)} 
$$ (eqn:80)

$$U_{ia}^{\sigma ;x} =-S_{ia}^{\sigma \left( x \right)} -U_{ai}^{\sigma ;x} 
$$ (eqn:81)

其中
$S_{pq}^{\sigma \left( x \right)} =\sum\nolimits_{\mu \nu } { c_{\mu p}^{\sigma } c_{\nu q}^{\sigma } S_{\mu 
\nu }^{\left( x \right)} }$。**U**$^{x}$ 中剩余的虚–占据块必须通过求解 CP-SCF 方程确定。不过，如 Handy 和 Schaefer 所示，无需针对各个微扰分别执行这一步，只需求解一组 CP-SCF 方程（Z 矢量方程）。为此，定义拉格朗日量：

$$\begin{array}{l}
 L_{ai}^{\alpha } =R^{\sigma }\left( \mathrm{\mathbf{D}'} \right)_{ai} 
+2\sum_{j_{\alpha } b_{\alpha } c_{\alpha } } { \left({ a_{\alpha } 
c_{\alpha } \vert j_{\alpha } b_{\alpha } } \right)t_{c_{\alpha } b_{\alpha 
} }^{i_{\alpha } j_{\alpha } } } -2\sum_{j_{\alpha } k_{\alpha } 
b_{\alpha } } { \left({ k_{\alpha } i_{\alpha } \vert j_{\alpha } b_{\alpha } 
} \right)t_{a_{\alpha } b_{\alpha } }^{k_{\alpha } j_{\alpha } } } \\ 
\hspace{2.6cm}
+2\sum_{j_{\beta 
} b_{\beta } c_{\alpha } } { \left({ a_{\alpha } c_{\alpha } \vert j_{\beta } 
b_{\beta } } \right)t_{b_{\beta } c_{\alpha } }^{j_{\beta } i_{\alpha } } } 
-2\sum_{j_{\beta } k_{\alpha } b_{\beta } } { \left({ k_{\alpha } 
i_{\alpha } \vert j_{\beta } b_{\beta } } \right)t_{b_{\beta } a_{\alpha } 
}^{j_{\beta } k_{\alpha } } } \\ 
 \end{array}
$$ (eqn:82)

$L_{ai}^{\beta }$ 满足类似的方程。响应算符 $R^{\alpha } \left({ \mathrm{\mathbf{D}'} } \right)$ 的矩阵元最好先在 AO 基中计算，再变换到 MO 基。AO 基中的矩阵元为：


$$%\begin{array}{l}
\begin{aligned}
 R^{\alpha }\left({ \mathrm{\mathbf{D}'} } \right)_{\mu \nu } 
=&\sum_{\kappa \tau } { 2{D}'_{\kappa \tau } \left({ \mu \nu \vert 
\kappa \tau } \right)-{D}_{\kappa \tau }^{'\alpha } \left[{ \left({ \mu 
\kappa \vert \nu \tau } \right)+\left({ \nu k\vert \mu \tau } \right)} 
\right]} \\ 
&+\sum_\zeta{ \int{ \left[{\frac{\delta^{2}f}{\delta \rho_{\alpha } \delta \zeta } } \right.\zeta 
\left({ \mathrm{\mathbf{D}'} } \right)\left({ \phi_{\mu } \phi_{\nu } } 
\right)+\left({ 2\frac{\delta^{2}f}{\delta \gamma_{\alpha \alpha } \delta 
\zeta }\vec{{\nabla } }\rho_{\mathrm{\mathbf{P} }}^{\alpha } +\frac{\delta 
^{2}f}{\delta \gamma_{\alpha \beta } \delta \zeta }\vec{{\nabla } }\rho 
_{\mathrm{\mathbf{P} }}^{\beta } } \right)\zeta \left({ \mathrm{\mathbf{D}'} } 
\right)\vec{{\nabla } }\left({ \phi_{\mu } \phi_{\nu } } \right)} } \\ 
&\left.{+\left({ 2\frac{\delta f}{\delta \gamma_{\alpha \alpha } }\vec{{\nabla 
} }\rho_{\mathrm{\mathbf{D}'} }^{\alpha } +\frac{\delta f}{\delta \gamma_{\alpha 
\beta } }\vec{{\nabla } }\rho_{\mathrm{\mathbf{D}'} }^{\beta } } 
\right)\vec{{\nabla } }\left({ \phi_{\mu } \phi_{\nu } } \right)} 
\right]d\mathrm{\mathbf{r} } \\ 
% \end{array}
\end{aligned}$$ (eqn:RD-DHDFT)

其中

$$\zeta \left({ \mathrm{\mathbf{D}'} } \right)=\rho_{\mathrm{\mathbf{D}'} }^{\alpha } 
,\rho_{\mathrm{\mathbf{D}'} }^{\beta } ,\gamma_{\alpha \alpha } \left({ \mathrm{\mathbf{D}'} } \right),\gamma_{\beta 
\beta } \left({ \mathrm{\mathbf{D}'} } 
\right),\gamma_{\alpha \beta } \left({ \mathrm{\mathbf{D}'} } \right)$$ (eqn:83)

$\zeta$ 梯度参数由 PT2 差分密度和 SCF 密度组合求得。例如：

$$\gamma_{\alpha \alpha } (\mbox{D}')=2\vec{{\nabla } }\rho 
_{\mbox{D}'}^{\alpha } \vec{{\nabla } }\rho_{\mbox{P}'}^{\alpha } 
$$ (eqn:84)

其中

$$\rho_{\mathrm{\mathbf{D}'} }^{\alpha } \left({ \mathrm{\mathbf{r} }} 
\right)=\sum_{\mu \nu } { {D}_{\mu \nu }^{'\alpha } \phi_{\mu } 
\left({ \mathrm{\mathbf{r} }} \right)\phi_{\nu } \left({ \mathrm{\mathbf{r} }} \right)}
$$ (eqn:85)

$$\rho_{\mathrm{\mathbf{P} }}^{\alpha } \left({ \mathrm{\mathbf{r} }} 
\right)=\sum_{\mu \nu } { P_{\mu \nu }^{\alpha } \phi_{\mu } \left({\mathrm{\mathbf{r} }} \right)\phi_{\nu } \left({ \mathrm{\mathbf{r} }} \right)} 
$$ (eqn:86)

定义拉格朗日量后，需求解以下 CP-SCF 方程以确定“Z 矢量”的各分量：

$$\left({ \varepsilon_{a}^{\sigma } -\varepsilon_{i}^{\sigma } } 
\right)Z_{ai}^{\sigma } +R^{\sigma }\left({ \mathrm{\mathbf{Z} }} \right)_{ai} 
=-L_{ai}^{\sigma } 
$$ (eqn:87)

所得解确定了弛豫差分密度的占据–虚轨道块，具体为：

$$\mathrm{\mathbf{D} }^{\sigma }=\mathrm{\mathbf{D}'}^{\sigma }+\mathrm{\mathbf{Z} }^{\sigma }
$$ (eqn:88)

由于后续只需与对称矩阵缩并，为方便起见，将 $\mathrm{\mathbf{D} }^{\sigma }$ 对称化。解出 Z 矢量方程后，即可直接计算能量加权差分密度矩阵的所有部分：

$$W_{ij}^{\alpha ;\text{PT2} } =-\frac{1}{2}D_{ij}^{\alpha } \left({ \varepsilon 
_{i}^{\alpha } +\varepsilon_{j}^{\alpha } } \right)-\frac{1}{2}R\left({\mathrm{\mathbf{D} }} \right)_{ij} -\sum_{k_{\alpha } a_{\alpha } b_{\alpha 
} } { \left({ i_{\alpha } a_{\alpha } \vert k_{\alpha } b_{\alpha } } 
\right)t_{a_{\alpha } b_{\alpha } }^{j_{\alpha } k_{\alpha } } } 
-\sum_{k_{\beta } a_{\alpha } b_{\beta } } { \left({ i_{\alpha } 
a_{\alpha } \vert k_{\beta } b_{\beta } } \right)t_{b_{\beta } a_{\alpha } 
}^{k_{\beta } j_{\alpha } } } 
$$ (eqn:89)

$$W_{ab}^{\alpha ;\text{PT2} } =-\frac{1}{2}D_{ab}^{\alpha } \left({ \varepsilon 
_{a}^{\alpha } +\varepsilon_{b}^{\alpha } } \right)-\sum_{i_{\alpha 
} j_{\alpha } c_{\alpha } } { \left({ i_{\alpha } a_{\alpha } \vert j_{\alpha 
} c_{\alpha } } \right)t_{b_{\alpha } c_{\alpha } }^{i_{\alpha } j_{\alpha } 
} } -\sum_{i_{\alpha } j_{\beta } c_{\beta } } { \left({ i_{\alpha } 
a_{\alpha } \vert j_{\beta } c_{\beta } } \right)t_{c_{\beta } b_{\alpha } 
}^{j_{\beta } i_{\alpha } } } 
$$ (eqn:90)

$$W_{ai}^{\alpha ;\text{PT2} } =-2\sum_{j_{\alpha } k_{\alpha } b_{\alpha } } 
{\left({ k_{\alpha } i_{\alpha } \vert j_{\alpha } b_{\alpha } } 
\right)t_{a_{\alpha } b_{\alpha } }^{k_{\alpha } j_{\alpha } } } 
-2\sum_{j_{\beta } k_{\alpha } b_{\beta } } { \left({ k_{\alpha } 
i_{\alpha } \vert j_{\beta } b_{\beta } } \right)t_{b_{\beta } a_{\alpha } 
}^{j_{\beta } k_{\alpha } } } 
$$ (eqn:91)

$$W_{ia}^{\alpha ;\text{PT2} } =-\varepsilon_{i}^{\alpha } Z_{ai}^{\alpha } 
$$ (eqn:92)

自旋向下的情形同样有类似的方程。得到弛豫差分密度矩阵和能量加权密度矩阵后，最终便可按下式计算 PT2 部分的梯度，其中
$(\mathrm{\mathbf{W} }
^{\text{PT2} }=\mathrm{\mathbf{W} }^{\alpha ;\text{PT2} }+\mathrm{\mathbf{W} }^{\beta ;\text{PT2} })$:

$$\begin{array}{l}
E_{\text{PT2} }^{x} =\left\langle { \mathrm{\mathbf{Dh} }^{x} } \right\rangle+\left\langle {\mathrm{\mathbf{W} }^{\text{PT2} } \mathrm{\mathbf{S} }^{\left( x \right)} } \right\rangle
+\sum_{\mu \nu \kappa \tau } { \Gamma_{\mu \nu \kappa \tau }^{\text{PT2} } 
\left({ \mu \nu \vert \kappa \tau } \right)^{(x) }} \\
+ \sum_{\underset{(\sigma \ne{ \sigma }') }{\sigma} }
{\displaystyle\int} \left\{\frac{\delta f}{\delta \rho_\sigma (\mathbf{r}) } \rho_{\sigma }^{(x) } 
+2\frac{\delta f}{\delta \gamma_{\sigma \sigma } }
\overset{r}{\nabla}\rho_{\sigma } \overset{r}{\nabla}\rho^{(x) }_{\sigma } 
+{\frac{\delta f}{\delta \gamma _{\sigma \sigma } }
\overset{r}{\nabla}\rho_{{\sigma }'} \overset{r}{\nabla}\rho_{\sigma }^{(x) }} \right\}\,d\mathbf{r}
\end{array}
$$ (eqn:93)

式 {eq}`eqn:61` 的最终导数自然是两项之和 $E_{SCF}^{x} +c_{PT} E_{\text{PT2} }^{x}$。为提高计算效率，这两个导数应同时求值。

请注意，交换–相关项对梯度的贡献比直观预期更复杂。根据 SCF 的交换–相关梯度（式 {eq}`eqn:74`），或许会猜测 PT2 梯度具有相同形式，只需将 $\rho_{\mathrm{\mathbf{P} }}^{\sigma \left( x \right)}$ 换成弛豫 PT2 差分密度 $\hat{{H} }$。实际情况并非如此。式 {eq}`eqn:93` 之所以更复杂，是因为 PT2 梯度中的交换–相关贡献来自弛豫 PT2 差分密度与 SCF 算符导数的缩并。SCF 算符本身已包含交换–相关势的一阶导数，而 PT2 能量对 SCF 密度的变化不具有变分平稳性，因此会出现响应项，需要计算交换–相关泛函的二阶泛函导数。最后，如 MP2 梯度理论所示，有效双粒子密度矩阵包含可分离和不可分离两部分：

$$\Gamma_{\mu \nu \kappa \tau }^{\text{PT2} } =D_{\mu \nu } P_{\kappa \tau } -D_{\mu 
\kappa }^{\alpha } P_{\nu \tau }^{\alpha } -D_{\mu \kappa }^{\beta } P_{\nu 
\tau }^{\beta } +\Gamma_{\mu \nu \kappa \tau }^{\text{NS} } 
$$ (eqn:94)

$$\Gamma_{\mu \nu \kappa \tau }^{\text{NS} } =\sum_{i_{\alpha } j_{\alpha } 
a_{\alpha } b_{\alpha } } { c_{\mu i}^{\alpha } c_{\nu a}^{\alpha } c_{\kappa 
j}^{\alpha } c_{\tau b}^{\alpha } t_{a_{\alpha } b_{\alpha } }^{i_{\alpha } 
j_{\alpha } } } +\sum_{i_{\beta } j_{\beta } a_{\beta } b_{\beta } } 
{c_{\mu i}^{\beta } c_{\nu a}^{\beta } c_{\kappa j}^{\beta } c_{\tau 
b}^{\beta } t_{a_{\beta } b_{\beta } }^{i_{\beta } j_{\beta } } } 
+2\sum_{i_{\alpha } j_{\beta } a_{\alpha } b_{\beta } } { c_{\mu 
i}^{\alpha } c_{\nu a}^{\alpha } c_{\kappa j}^{\beta } c_{\tau b}^{\beta } 
t_{a_{\alpha } b_{\beta } }^{i_{\alpha } j_{\beta } } } 
$$ (eqn:95)

因此，不可分离部分就是将振幅从 MO 基反变换到 AO 基所得的结果。不过，为了充分利用 AO 导数积分的置换对称性，必须将双粒子密度矩阵对称化。



(sec:modelchemistries.mp2.optmethod)=
## 轨道优化 MP2 方法


### OO-MP2 理论
```{index} OO-MP2
```

MP2 能量可视为对 MP2 振幅具有变分平稳性，因为这些振幅可视为通过极小化 Hylleraas 泛函而优化得到：

$$E_{\text{MP2} } =\min\limits_{\mathrm{\mathbf{t} }} \left\{{ 2\left\langle { \Psi 
_{1} \vert \hat{{H} }\vert \Psi_{0} } \right\rangle+\left\langle {\Psi_{1} \vert \hat{{H} }_{0} -E_{0} \vert \Psi_{1} } 
\right\rangle} \right\}$$ (eqn:96)

$\hat{{H} }$ 是 Møller 和 Plesset 提出的 0$^{th}$ 阶哈密顿量，$\Psi_{0}$ 是参考行列式，$\Psi_{1}$ 是一阶波函数，$E_{0} =E_{\text{HF} } =\left\langle\Psi_{\text{HF} } \right|\hat{{H} }\left| \Psi_{\text{HF} }\right\rangle$ 是参考能量。$\mathbf{t}$ 统指所有 MP2 振幅。

OO-MP2 的基本思想是，除了对 MP2 振幅极小化 MP2 能量，还要对轨道变化极小化总能量。常规 MP2 能量对 MO 系数不满足变分条件，因此未计入相关场引起的轨道弛豫。如果参考行列式质量较差，低阶微扰校正就会变得不可靠。为参考行列式选择更好的轨道，可在很大程度上缓解这一问题。下文将给出支持这一判断的数值证据。

为允许轨道弛豫，可将 Hylleraas 泛函视为波函数振幅 $\mathbf{t}$ 和下文定义的轨道旋转参数 $\mathbf{R}$ 的泛函。采用适当的参数化后，无需通过拉格朗日乘子保证轨道的正交归一性。所要极小化的泛函为：

$$L\left\{\mathbf{t,\, R}\right\}= E_{0} \left[{ \mathbf{R} } 
\right]+2\left\langle\Psi_{1} \right|\hat{{H} }\left| \Psi_{0} \right\rangle
+\left\langle\Psi_{1} \right|\hat{H}_0 - E_0 \left| \Psi_{1} \right\rangle
$$ (eqn:97)

$\Psi_{0}$ 仍是参考行列式，但不再对应于 Hartree-Fock（HF）行列式。因此，参考能量
$E_{0} \left[{ \mathbf{R} } \right]=\left\langle { \Psi_{0} \left[{ \mathbf{R} } 
\right]} \right|\hat{{H} }\left|\Psi_{0} \left[{ \mathbf{R} } 
\right] \right\rangle$ 在变分过程中也随之变化，对 HF 分子轨道系数不再具有变分平稳性。显然，$E_{0} \left[{ \mathbf{R} } \right]\geqslant E_{\text{HF} }$，因为按 HF 行列式的构建方式，它是使完整哈密顿量的期望值最低的单行列式。

参考能量为：

$$E_{0} \left[{ \mathbf{R} } \right]=\sum_i { \left\langle i \right|h\left|i
\right\rangle+\frac{1}{2}\sum_{ij} { \left\langle { ij} || ij
\right\rangle} } 
$$ (eqn:98)

不含单激发的一阶波函数为：

$$\left| \Psi_1 \right\rangle= \frac{1}{4} \sum_{ijab} t_{ab}^{ij} | \left. \Psi_{ij}^{ab} \right\rangle
$$ (eqn:99)

从概念上看，重要的一点是 Brillouin 定理 {cite}`jensen1999intro` 不再成立，因为 Fock 矩阵含有非对角块。在这种情况下，一阶波函数本应含有单激发贡献。由于轨道优化已引入单激发的所有重要效应，我们选择在此处理中略去单激发。试图显式纳入这些项会破坏收敛性。不过，我们也曾考虑以微扰方式计入单激发：

$$E_{\text{Singles} }^{(2) } =-\sum_{ia} { \frac{\left|{ F_{ia} } 
\right|^{2} }{\varepsilon_{a} -\varepsilon_{i} } } 
$$ (eqn:100)

该校正的微扰性质会破坏总能量的变分平稳性，因此并不理想。此外，加入单激发贡献也未能改善下文所报告的结果。所以下文不再列出这些结果，OO-MP2 方法也默认略去该项。

采用 RI 近似时，轨道优化 MP2 的 Hylleraas 泛函（OO-RI-MP2）可显式写为：
employing the RI approximation (OO-RI-MP2) becomes:

$$L_{\infty} \left[{ \mathbf{t,\, R} } \right]=\sum_i { \left\langle i \right|} 
\hat{{h} }\left|i \right\rangle+\frac{1}{2}\sum_{ij} { \left\langle {ij} || ij \right\rangle+\sum_{iaP} { (ia\vert P)\Gamma 
_{ia}^{'P} } } +\sum_{ij} { D_{ij} F_{ij} } +\sum_{ab} { D_{ab} 
F_{ab} } 
$$ (eqn:101)

其中：

$$\Gamma_{ia}^{'P} =\sum_Q { V_{PQ}^{-1} \sum_{jb} { (Q\vert 
jb)t_{ab}^{ij} } } 
$$ (eqn:102)

$$(ia\vert P)=\int{ \int{ \psi_{i} (\mathbf{r}_{1} ) } } \psi_{a} (\mathbf{r}_{1} 
)\frac{1}{\left|{ \mathbf{r}_{1} \mathbf{\, }-\mathbf{\, r}_{2} } \right|}\eta 
_{P} (\mathbf{r}_{2} )d\mathbf{r}_{1} d\mathbf{r}_{2} 
$$ (eqn:103)

$$(P\vert Q)=\int{ \int{ \eta_{p} } } (\mathbf{r}_{1} )\frac{1}{\left|{\mathbf{r}_{1} \mathbf{\, }-\mathbf{\, r}_{2} } \right|}\eta_{Q} (\mathbf{r}_{2} 
)d\mathbf{r}_{1} d\mathbf{r}_{2} 
$$ (eqn:104)

这里，$\left\{\psi \right\}$ 是正交归一分子轨道集，$\left\{\eta \right\}$ 表示辅助基组。$F_{pq}$ 为 Fock 矩阵元：

$$F_{pq} =\left\langle p \right|\hat{{h} }\left| q \right\rangle+\sum_k 
{\left\langle { pk} || qk \right\rangle} 
$$ (eqn:105)

并要求轨道分别使占据子空间和虚子空间中的 Fock 矩阵块对角化：

$$\begin{array}{l}
 F_{ij} =\delta_{ij} F_{ii} =\delta_{ij} \varepsilon_{i} \\ 
 F_{ab} =\delta_{ab} F_{aa} =\delta_{ab} \varepsilon_{a} \\ 
 \end{array}
$$ (eqn:106)

类 MP2 密度矩阵的各块为：

$$\begin{array}{l}
 D_{ij} =-\frac{1}{2}\sum_{kab} { t_{ab}^{ik} t_{ab}^{jk} } \\ 
 D_{ab} =\frac{1}{2}\sum_{ijc} { t_{ac}^{ij} t_{bc}^{ij} } \\ 
 \end{array}
$$ (eqn:107)

当 Fock 矩阵呈分块对角形式时，其中的 MP2 振幅由条件 $\frac{\partial L_{\infty} }{\partial t_{ab}^{ij} }=0$ 求得：

$$t_{ab}^{ij} =-\frac{\left\langle { ij} || ab \right\rangle
}{\varepsilon_{a} +\varepsilon_{b} -\varepsilon_{i} -\varepsilon_{j} }
$$ (eqn:108)

采用反厄米矩阵 $\mathbf{R}$ 和下述指数形式对轨道变化进行参数化：

$$\begin{array}{c}
 \mathbf{c}^{\text{new} }=\mathbf{c}^{\text{old} }\exp (\mathbf{R}) \\ 
 \mathbf{R}=\left({ {\begin{array}{*{20}c}
 0 \hfill & { \mathbf{R}_{ia} } \hfill \\
 { -\mathbf{R}_{ia} } \hfill & 0 \hfill \\
\end{array} } } \right) \\ 
 \end{array}
$$ (eqn:109)

将轨道变化展开至二阶，得到：

$$\begin{array}{l}
 \exp (\mathbf{R})\left|i \right\rangle=\left|i \right\rangle+\sum_a 
{\mathbf{R}_{ai} \left| a \right\rangle} -\frac{1}{2}\sum_{jb} { \mathbf{R}_{bi} \mathbf{R}_{bj} 
\left| j \right\rangle+ \dots} \\ 
 \exp (\mathbf{R})\left| a \right\rangle=\left| a \right\rangle-\sum_i 
{\mathbf{R}_{ai} \left| i \right\rangle} -\frac{1}{2}\sum_{jb} { \mathbf{R}_{aj} \mathbf{R}_{bj} 
\left| b \right\rangle+ \dots} \\ 
 \end{array}
$$ (eqn:110)

采用这一形式可以保证轨道始终正交归一，无需引入拉格朗日乘子。轨道旋转引起的 Fock 算符变化的一阶展开为：

$$F_{pq} \left[ R \right]=F_{pq} \left[ 0 \right]+R_{pq}^{(1) } +\sum_r 
{R_{rp} F_{rq} \left[ 0 \right]+R_{rq} F_{pr} \left[ 0 \right]} 
$$ (eqn:111)

$$R_{pq}^{(1) } =\sum_{kc} { R_{ck} \left\{{ \left\langle { pc}|| qk \right\rangle+ \left\langle { pk} || qc 
\right\rangle} \right\}}
$$ (eqn:112)

一阶能量变化如下，其中
$\left({ h_{pq} \equiv \left\langle p 
\right|\hat{{h} }\left| q \right\rangle,g_{pqrs} \equiv \left\langle { pq} 
|| rs \right\rangle} \right)$:

$$\begin{array}{c}
 L_{\infty} \left[{ \mathbf{t,R} } \right]=\sum_{ic} { R_{ci} \left({ h_{ci} 
+h_{ic} } \right)+\frac{1}{2}\sum_{ijc} { R_{ci} \left({ g_{cjij} 
+g_{ijcj} } \right)} } +R_{cj} \left({ g_{icij} +g_{ijic} } \right) \\ 
 +2\sum_{iacP} { R_{ci} (ac\vert P)\Gamma_{ia}^{'P} } 
-2\sum_{ikaP} { R_{ak} (ik\vert P) } \Gamma_{ia}^{'P} \\ 
 -\sum_{ij} { D_{ij} \left({ R_{ij}^{(1) } +\sum_c { \left({R_{ci} F_{cj} +R_{cj} F_{ic} } \right)} } \right)} \\ 
 +\sum_{ab} { D_{ab} \left({ R_{ab}^{(1) } -\sum_k { \left({R_{ak} F_{kb} +R_{bk} F_{ak} } \right)} } \right)} \\ 
 \end{array}
$$ (eqn:113)

能量泛函对轨道旋转取驻值的条件为
$\left({ \frac{\partial L_{\infty} \left[{ \mathbf{t,R} } 
\right]}{\partial R_{ai} }=0} \right)$，由此得到轨道梯度的表达式，进而得到 OO-RI-MP2 拉格朗日量的表达式。

$$\frac{\partial L_{\infty} [ \mathbf{t},\mathbf{ R}]}{\partial R_{ai} }\equiv 
g_{ai} = 2F_{ai} +2\sum_j { D_{ij} F_{aj} -2\sum_b { D_{ab} 
F_{ib} +R^{(1) }(\mathrm{\mathbf{D} })_{ai} } } 
$$ (eqn:114)

$$+2\sum_{cP} { (ac\vert P)\Gamma_{ia}^{\prime P} -2\sum_{kP} 
{(ik\vert P)\Gamma_{ia}^{\prime P} } }$$

轨道优化的目的是使该梯度降为零。实现这一点的方法很多。根据我们的经验，以下简单流程通常已能满足要求。首先，在当前 MO 基中构建具有下述结构的矩阵 $\mathbf{B}$：

$$\begin{array}{c}
 \mathbf{B}_{ij} =\delta_{ij} \mathbf{F}_{ii} \\ 
 \mathbf{B}_{ab} =\delta_{ab} (\mathbf{F}_{aa} + \bm{\Delta} ) \\ 
 \mathbf{B}_{ai} =\mathbf{B}_{ia} = \mathbf{g}_{ai} \\ 
 \end{array}
$$ (eqn:115)

其中 $\Delta$ 为能级位移参数。该矩阵的占据–占据块和虚–虚块可任意选取，但具体定义会影响方法的收敛行为。使用分块对角化后的 Fock 矩阵轨道能量是一个自然的选择。当梯度为零时，**B** 矩阵为对角矩阵。因此，通过对角化 **B** 即可得到一组改进的轨道。

为加速收敛，采用标准的 DIIS 方案。{cite}`koch2000achemist,mcweeny1992methods` 不过，在对 **B** 矩阵进行 DIIS 外推时，必须使用一组不随迭代变化的公共基。由于 **B** 矩阵本身以当前迭代的分子轨道为基，我们选用 HF 计算得到的 MO 作为公共的正交归一轨道组。在这组基中进行外推，然后将外推所得的 **B** 矩阵变换回当前 MO 基，再进行对角化。显然，对于任何可计算轨道梯度的方法，都可采用同一策略进行轨道优化。

在收敛行为良好的情况下，该简单方案经过 5–10 次迭代即可收敛。对于过渡金属和更复杂的分子，可能需要多达 20 次迭代，并配合能级位移才能收敛。

收敛后，矩阵 $\mathbf{D}$ 与参考行列式密度 $P_{\mu \nu } =\sum_i { c_{\mu i} c_{\nu i} }$ 之和构成 OO-MP2 方法真正的单粒子密度矩阵，可用于性质或梯度计算。


(sec:modelchemistries.mp2.optmethod.usage)=
### OO-MP2 的使用建议与示例

令 Hylleraas 泛函对轨道旋转取驻值，即可得到轨道优化 MP2 方法。ORCA 将该方法与 RI 近似结合，得到 OO-RI-MP2。由此算出的轨道已适应二阶多体微扰理论水平上的动态相关场。OO-RI-MP2 的总能量也低于 RI-MP2 的总能量。可以把它看作多组态 SCF 理论的一种特殊形式，只是在这里，哈密顿量被分为0$^{\text{th} }$ 阶项和微扰项。

OO-RI-MP2 的主要优点是能在一定程度上修正质量欠佳的 Hartree–Fock 轨道。当 Hartree–Fock 对库仑穴和交换穴的处理失衡时，这种修正应当尤其有益。已有经验表明，在有机分子的热化学计算中，OO-RI-MP2 与 RI-MP2 的表现相当。但对于反应势垒和自由基，OO-MP2 较 MP2 有显著优势，尤其是其自旋分量缩放形式 OO-RI-SCS-MP2。此外，OO-RI-MP2 还能显著减轻自由基 UHF 计算中的自旋污染。

OO-MP2 每次迭代的开销相当于一次 RI-MP2 弛豫密度计算，因此总开销远高于 RI-MP2。估算时可按常规 RI-MP2 计算耗时的约 10 倍计。对于 1000 至 2000 个基函数的体系，这类计算仍可能可行，但接近上限时计算代价已相当高。有关轨道优化 MP2 方法的全面评估已见文献。{cite}`Neese2009ooscsmp2`

在简单输入行中指定 `! OO-RI-MP2` 或 `! OO-RI-SCS-MP2 `（采用自旋分量缩放），或在 `%mp2` 块中设置 `OrbOpt true`，即可启用 OO-RI-MP2。该方法引入了以下变量：

```orca
%mp2 OrbOpt  true   # turns on the orbital optimization
     CalcS2  false  # calculate the S**2 expectation value
                    # in spin-unrestricted calculations
     MaxOrbIter 64  # Max. number of iterations
     MP2Shift  0.1  # Level shift for the procedure
     end
```

求解器采用简单的 DIIS 型算法，并辅以能级移位。我们发现，预先使 Hartree–Fock 方程收敛并无明显益处。因此，宜额外指定关键词 `! noiter`，跳过轨道优化前的标准 Hartree–Fock SCF 过程。

常规 OO-RI-MP2 实现支持 RHF 和 UHF 参考波函数，并提供解析梯度。独立的 [RIJK-OO-MP2 实现](sec:modelchemistries.mp2.rijkmp2)还支持高自旋 ROHF，并提供 DIIS、BFGS/BDIIS 和 AH 求解器。`%mp2` 中附加的 `OOUse...` 和 `OO...` 轨道优化选项仅适用于 `orca_rijkmp2`，**`orca_mp2` 中未实现这些选项**。在 RIJK-OO-MP2 几何优化中，仅在初始几何构型上进行 SCF 计算，随后每个几何优化步都以上一步优化所得的轨道为初猜。

OO-RI-MP2 自动计算密度，无需另行指定。由于 OO-RI-MP2 能量对所有波函数参数均取驻值，弛豫密度与非弛豫密度相同，因此无需区分二者。

(sec:modelchemistries.mp2.regularized)=
## 正则化 MP2 与 RI-MP2

正则化 MP2 是 J. Shee、M. Loipersberger、A. Rettig、J. Lee 和 M. Head-Gordon 提出的二阶 Møller–Plesset 微扰理论（MP2）变体{cite}`Shee2021`，旨在提高 MP2 对具有 $\pi$ 电子主导的色散相互作用的体系以及过渡金属配合物中配位键的描述精度。该方法引入依赖于能隙的单参数正则化，衰减被高估的成对可加贡献，从而对一阶振幅进行重整化，以经验方式模拟高阶相关效应。

为此，需要修改标准 MP2 能量表达式及相应的算法。对于 $\sigma$ $\text{(}p=1\text{)}$ 和 $\sigma^2$ $\text{(}p=2\text{)}$ 正则化，修改后的能量为

$$
E_{\sigma^p\text{-MP2}} = -\dfrac{1}{4} \sum_{ijab} \dfrac{|\left\langle ij||ab \right\rangle |^2}{\Delta_{ij}^{ab}} (1-e^{-\sigma(\Delta_{ij}^{ab})^p})
$$

这相当于对一阶振幅进行正则化。
对于 $\kappa$ 正则化，修改后的 MP2 能量为

$$
E_{\kappa\text{-MP2}} = -\dfrac{1}{4} \sum_{ijab} \dfrac{|\left\langle ij||ab \right\rangle |^2}{\Delta_{ij}^{ab}} \left(1-e^{-\kappa(\Delta_{ij}^{ab})}\right)^2
$$

这相当于同时对一阶振幅和交换积分进行正则化。

标准 MP2 的“内存模式”（Q1Opt$>$0）及 RI-MP2（RIJDX、RIJCOSX、RIJK）均支持正则化 MP2。

关键词 `DoRegMP2` 控制是否启用正则化 MP2。通过 `RegMP2Type` 选择正则化类型：0 对应 $\kappa$，1 对应 $\sigma$，2 对应 $\sigma^2$。正则化参数的值可分别通过 `RegMP2Kappa` 和 `RegMP2Sigma` 设置。

```orca
%mp2
    DoRegMP2     true   # required
    RegMP2Type   0      # kappa regularizer
                 1      # sigma regularizer
                 2      # sigma-squared regularizer
    RegMP2Kappa  1.1    # kappa value
    RegMP2Sigma  0.5    # sigma value
end
```

目前，正则化 MP2 仅提供经过测试的单点能计算，尚不支持密度、梯度或 Hessian 矩阵计算。

(sec:modelchemistries.mp2.keywords)=
## 关键词

以下简单输入关键词用于选择常规 `orca_mp2` 模块或专用 `orca_rijkmp2` 模块。**一次 MP2 计算只能使用其中一个模块。** `RIJK-MP2`、`RIJK-SCS-MP2` 和各 `RIJK-OO-MP2` 变体均调用 `orca_rijkmp2`。`%mp2` 中 RIJKMP2 专用的轨道优化选项在 `orca_mp2` 中不可用。

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:modelchemistries.mp2.keywords.simple)=
:::{flat-table} 选择 MP2 变体的简单输入关键词
:header-rows: 1
:class: footnotesize
* - 关键词
  - 说明
* - `MP2`
  - 正则 MP2
* - `RI-MP2`
  - RI-MP2 (别名： `RIMP2`, `MP2RI`)
* - `RIJK-MP2`, `RIJKMP2`
  - 专用的 [RIJKMP2 实现](sec:modelchemistries.mp2.rijkmp2)，用于基于 RI-JK 的 MP2
* - `RIJK-SCS-MP2`
  - 自旋分量缩放 MP2，使用专用 RIJKMP2 模块
* - `DLPNO-MP2`
  - DLPNO-MP2
* - `SCS-MP2`
  - 自旋分量缩放 正则 MP2
* - `SOS-MP2`
  - 异自旋缩放 正则 MP2
* - `RI-SCS-MP2`
  - 自旋分量缩放 RI-MP2 (别名： `SCS-RI-MP2`, `SCS-RIMP2`)
* - `RI-SOS-MP2`
  - 异自旋缩放 RI-MP2 (别名： `SOS-RI-MP2`, `SOS-RIMP2`)
* - `DLPNO-SCS-MP2`
  - 自旋分量缩放 DLPNO-MP2 (别名： `SCS-DLPNO-MP2`)
* - `DLPNO-SOS-MP2`
  - 异自旋缩放 DLPNO-MP2 (别名： `SOS-DLPNO-MP2`)
* - `RI-SOS-MP2`
  - 异自旋缩放 RI-MP2 (别名： `SOS-RI-MP2`, `SOS-RIMP2`)
* - `OO-RI-MP2`
  - 轨道优化 RI-MP2 (别名： `OO-RIMP2`, `OO-MP2RI`)
* - `OO-RI-SCS-MP2`
  - 轨道优化 自旋分量缩放 RI-MP2 (别名： `OO-SCS-RI-MP2`, `OO-SCS-RIMP2`)
* - `OO-RI-SOS-MP2`
  - 轨道优化 异自旋缩放 RI-MP2 (别名： `OO-SOS-RI-MP2`, `OO-SOS-RIMP2`)
* - `RIJK-OO-MP2`, `RIJK-OO-MP2(AUTO)`
  - 轨道优化 RIJKMP2，自动选择 DIIS/BFGS/BDIIS 策略
* - `RIJK-OO-MP2(DIIS)`
  - 轨道优化 RIJKMP2，仅使用 DIIS
* - `RIJK-OO-MP2(BFGS)`
  - 轨道优化 RIJKMP2，启用 DIIS、BFGS 和 BDIIS
* - `RIJK-OO-MP2(AH)`
  - 轨道优化 RIJKMP2，额外启用增广 Hessian 优化
* - `F12-MP2`
  - MP2，采用 F12 校正 (别名： `MP2-F12`)
* - `F12-RI-MP2`
  - RI-MP2，采用 F12 校正 (别名： `MP2-F12-RI`, `RI-MP2-F12`)
* - `F12/D-RI-MP2`
  - RI-MP2，采用 F12 校正，使用计算成本较低的 D 近似 
    (别名： `MP2-F12/D-RI`, `RI-MP2-F12/D`, `F12D-RI-MP2`, `MP2-F12D-RI`, `RI-MP2-F12D` )
* - `F12-DLPNO-MP2`
  - DLPNO-MP2，采用 F12 校正 (别名： `DLPNO-MP2-F12`)
* - `F12/D-DLPNO-MP2`
  - DLPNO-MP2，采用 F12 校正，使用计算成本较低的 D 近似 
    (别名： `DLPNO-MP2-F12/D`, `F12D-DLPNO-MP2`, `DLPNO-MP2-F12D` )
* - `LoosePNO`
  - 为 DLPNO-MP2 选择宽松阈值
* - `NormalPNO`
  - （默认）为 DLPNO-MP2 选择默认阈值
* - `TightPNO`
  - 为 DLPNO-MP2 选择严格阈值
:::
:::{raw} latex
\endgroup
:::
