```{index} MRCI, MRPT
```

(sec:modelchemistries.mrci)=
# 多参考组态相互作用与微扰理论（非收缩形式）

多参考电子相关模块（`orca_mrci`）用于传统的非收缩方法，包括多参考组态相互作用（MR-CI）和多参考微扰理论（MR-PT），这也是本节的重点。这些方法的共同特点是从参考波函数中的每一个组态态函数（CSF）分别产生激发。因此，计算开销随参考空间（如 CAS-CI 空间）的增大而迅速增长。此外，为保证计算效率，必须将全部积分保存在内存中，这进一步限制了方法的适用范围。

内部收缩的多参考方法，如 [N 电子价态微扰理论（NEVPT2）](sec:modelchemistries.nevpt2)，没有上述瓶颈。这类方法相对于整个参考波函数定义激发。ORCA 提供多种内部收缩方法，包括 [NEVPT2](sec:modelchemistries.nevpt2)、[NEVPT4(SD)](sec:modelchemistries.autoci.ficnevpt.nevpt4)、[FIC-MRCC](sec:modelchemistries.autoci.ficmrcc2)、[RIC-MRCC](sec:modelchemistries.autoci.ricmrcc) 和 [FIC-MRCI](#sec:modelchemistries.autoci.ficmrci)，详见本手册的相应章节。

:::{Note}
NEVPT2 速度快、易于使用，通常是首选方法。初次接触这一领域的读者，建议先阅读 NEVPT2 一节。下文着重介绍 `orca_mrci` 模块中的传统多参考方法。
:::
(sec:modelchemistries.mrci.intro)=
## 引言

`orca_mrci` 中的所有方法均采用非收缩形式，并从包含多个组态（即不同轨道占据方式）的参考波函数出发。分子轨道通常来自 CASSCF 计算，但参考波函数并不限于完全活性空间（CAS）。可以在 `refs` 子块中定义限制活性空间（RAS）或任意指定一组组态。

构造总波函数时，先从参考组态产生单激发和双激发，再由所得激发组态生成具有正确自旋和空间对称性的组态态函数（CSF）。波函数参数的数目随参考函数数目的增加而迅速增长。orca_mrci 模块提供了一组截断判据（`TSel, TPre, TNat`），以减少波函数参数。此外，程序默认只考虑本身已具有目标自旋和空间对称性的参考组态。在不宜作此限制的情况下，可用关键词 `rejectinvalidrefs false` 解除限制。关于理论、程序模块及其用法，可参阅 Neese 等人的综述 {cite}`neese_advanced_2007`。本手册的 {ref}`sec:modelchemistries.mrci` 一章以教程形式介绍了这一主题，CASSCF 教程中还有更多示例。

尽管这部分程序已积累了相当多的使用经验，实际使用起来仍有一定难度，要耐心、仔细地测试后才能采信结果。我们尽量简化了操作，但要让多参考*从头算*得到有意义的结果，相比常规 SCF、DFT 或 MP2 等单参考电子相关计算，使用者需要更深入地理解体系，更周密地规划计算。请不要因此气馁！也要注意，采用多参考方法时，即使让大型计算机长时间运算，也很容易得不到有意义的结果。使用者对问题的理解是成功应用这类方法的关键。下面通过几个示例说明 `orca_mrci` 模块的基本用法。

## RI 近似

首先要了解，当前实现的 MR-CI 模块在默认模式下会对积分作完整的 AO 基到 MO 基变换。当纳入 CI 的分子轨道数超过约 200 个时，这一步的计算量和内存需求都会变得很大。另一种做法是采用恒等分辨（RI）近似构造分子轨道基下的电子排斥积分。*选择此方案时，必须提供合适的辅助基组。* 我们推荐 TurboMole 开发者为 MP2 计算设计的拟合基组。使用这些基组得到的跃迁能相当准确，但总能量的误差稍大，可能在 1 mEh 左右。更改积分变换的默认模式请参看 `IntMode`。注意，无论采用哪种变换，逐个筛选组态态函数的 MRCI 模块都要求将全部积分保存在内存中，这限制了可研究分子的大小。

## 逐个筛选

其次，MR-CI 模块采用*逐个筛选*的方式。只有与目标态的零阶近似相互作用强于给定阈值（**T** $_{\mathbf{sel} }$）的激发组态态函数（CSF）才纳入变分计算。被舍弃的 CSF 的影响用二阶微扰理论估算。将哈密顿算符在参考组态构成的空间中对角化，即可得到各目标态的零阶近似。还可通过另一轮筛选进一步缩小这一参考空间：凡对零阶态的贡献低于第二个阈值（**T** $_{\mathbf{pre} }$）的初始参考函数，均从参考空间中剔除。

### 单激发

单激发需要特别注意。若参考轨道来自 CASSCF 计算，参考态与单激发之间的哈密顿矩阵元为零，因而这些单激发不会被筛选出来。然而，它们对四阶及更高阶微扰项有贡献，对于获得平滑的势能面及准确的分子性质可能十分重要。因此，MRCI 模块默认通过 `AllSingles =true` 纳入全部单激发。参考空间较大时，这可能使计算十分耗时！

### 参考空间

第三，MR-CI 模块的参考空间可以是完全活性空间（**CAS(n-electrons,m-orbitals)**），也可以是限制活性空间（**RAS**，见后文）。程序按用户提供的轨道顺序，选取 HOMO–LUMO 能隙附近的轨道构造参考空间。因此，如果希望纳入活性空间的轨道在 SCF 计算后没有自然地排在适当位置，就必须将 `moread` 和 `rotate` 功能与 `NoIter` 指令结合使用，对轨道重新排序。选取既能描述目标问题又经济的参考空间，是多参考计算中最重要的一步。这*始终*需要使用者作出专业判断、仔细检查，有时还要经过一些试算。

### 大小一致性

第四，CI 类方法*不满足*大小一致性。具体而言，若片段 A 和 B 互不相互作用，超分子 A-B 的能量仍不等于孤立 A 和孤立 B 的能量之和。可以通过 **ACPF、AQCC** 和 **CEPA** 等方法近似校正这一效应，但能量中仍会有残余误差，而且纳入计算的电子越多，影响就越大。基于微扰理论的方法则不同：只要参考波函数满足大小一致性，方法本身也满足大小一致性。

### 计算性能

MR-CI 程序的性能受多项标志控制。可用的标志、阈值和截断值见第 0 章。最重要的阈值是 T$_{\text{sel} }$ 和 T$_{\text{pre} }$；对于 SORCI，还有 T$_{\text{nat} }$。

(fig22)=
```{figure} ../../images/serine.*
:width: 200px
:align: center
丝氨酸的两性离子形式。
```

对于 ACPF 等方法，可以直接比较 MRCI 模块与 MDCI 模块的性能。MDCI 模块的设计目标是在不引入近似时获得最佳性能，而 MRCI 模块的设计则更注重灵活性。下面以稍具复杂性的丝氨酸两性离子为例，比较采用筛选的 MRCI 方法与不作近似的 MDCI 模块。该分子的规模仍允许将所有四指标积分存入内存。

(tab:6)=
:::{table} MRCI 与 MDCI 模块在丝氨酸两性离子单参考计算中的性能比较。计算采用 bn-ANO-DZP 基组，体系含 14 个原子、133 个基函数。
| [**模块** ]{style="color: white"} | [**方法** ]{style="color: white"} | [**T** $_{\mathbf{sel} }$**(Eh)** ]{style="color: white"} | [**耗时（秒）** ]{style="color: white"} | [**能量（Eh）** ]{style="color: white"} |
|:------------------------------------|:------------------------------------|:---------------------------------------------------------:|:---------------------------------------:|:----------------------------------------:|
| **MRCI**                            | ACPF                                |                         10$^{-6}$                         |                  3277                   |               -397.943250                |
| **MDCI**                            | ACPF                                |                             0                             |                  1530                   |               -397.946429                |
| **MDCI**                            | CCSD                                |                             0                             |                  2995                   |               -397.934824                |
| **MDCI**                            | CCSD(T)                             |                             0                             |                  5146                   |               -397.974239                |

:::

带筛选的 ACPF 计算选取了所有可能双激发的约 15%，求解的久期方程涉及 $\approx$ 360,000 个 CSF。MDCI 模块的 ACPF 计算则优化了约 250 万个波函数振幅，而这里的分子和基组都不算大！尽管 MDCI 模块未作近似，其速度仍是*经过筛选*的 MRCI 模块的两倍，估计约为*未经筛选*的 MRCI 模块的 50 倍。此类计算本就应使用更大、更准确的基组，届时差别还会更加明显。筛选造成的总能量误差约为 3 mEh，即约 2 kcal/mol。取能量差时，有望至少抵消部分误差。[^1] 更严格的 CCSD 计算耗时约为 ACPF 的两倍，这是合理的。在本例中，计入三激发又使耗时约加倍。由于三激发的计算开销随体系大小增长得更快，这一倍数在更大的计算中还会增加。ACPF 能量介于 CCSD 与 CCSD(T) 之间，这是典型情形：ACPF 高估了非连通四激发的效应，部分补偿了忽略三激发的影响。

这些耗时在很大程度上取决于运行计算的系统。不过，本例说明，只要能使用 MDCI 模块，就应优先使用它。

对于更大的体系，MDCI 模块可以避免完整的积分变换，而 MRCI 模块可以采用筛选和 RI 近似。两种计算的开销都会随规模增大而迅速上升。目前正在开发近似的 MDCI 计算方法。

### 对称性

MRCI 程序可以充分利用对称性适配轨道。此时可按不可约表示将 MRCI 矩阵分块，再对各块分别作对角化。这样既有显著的计算优势，也比不考虑对称性时更容易收敛到指定的激发态。

输入语法相当简单。例如：

```orca
newblock 1 *
        nroots 8
        refs cas(4,4) end
        end
```

其中的“\*”表示对该点群的每个不可约表示重复这一设置。因此，对于 C$_{2v}$ 点群，程序会在其四个不可约表示中各计算 8 个单重态根，共得到 32 个态。

也可以只在所需的不可约表示中计算少数几个根：

```orca
newblock 1 0
        nroots 3
        refs cas(4,4) end
        end
      newblock 1 2
        nroots 5
        refs cas(4,4) end
        end
      newblock 3 1
        nroots 1
        refs cas(4,4) end
        end
```

本例在不可约表示“0”（A$_{1}$）中计算 3 个单重态根，在不可约表示“2”（B$_{1}$）中计算 5 个根，再在不可约表示 1（B$_{2}$）中计算 1 个三重态根。

使用与不使用对称性得到的结果会略有不同。不使用对称性时，参考空间会包含具有“错误”对称性的参考组态，但从它们产生的激发组态中也有具有“正确”对称性的组态。因此，不使用对称性时会选入更多 CSF，所得能量也略低。这种差别似乎难以避免。不过，对于设计合理的参考空间，影响应该不大，因为额外引入的 CSF 不属于一阶相互作用空间。

(sec:modelchemistries.mrci.example)=
## 多参考计算实例教程
```{index} MR-CI 教程
```

计算跃迁能和光谱或许是 MR-CI 模块最重要的用途。首先，我们用 MR-CI 方法计算甲醛分子的第一个激发单重态和第一个三重态，同时用 Davidson 校正近似计入非连通四重激发的影响。这里特意选择了较小的基组，因为我们只考察价激发态，目的是说明计算原理，这样的基组已属合理。

假设已从基态计算得知，H$_{2}$CO 的 HOMO 是氧的孤对轨道，LUMO 是 $\pi^{\ast }$ 分子轨道。我们只想计算通向单重态和三重态的 n$\to \pi^{\ast }$ 跃迁。因此，只需要在两个轨道中考虑两个电子的相关，参考空间可取 CAS(2,2)。

```orcainput
# A simple MRCI example
! def2-SVP def2-SVP/C UseSym

%method frozencore fc_ewin 
 		end

%mrci  ewin          -3,1000
       CIType           MRCI
       EUnselOpt     FullMP2
       DavidsonOpt Davidson1
       UseIVOs          true
       tsel             1e-6
       tpre             1e-2
       MaxMemInt         256
       MaxMemVec          32
       IntMode     FullTrafo
       AllSingles       true
       Solver           Diag
       # ground state 1A1
       NewBlock 1 0 
         NRoots 1
         Excitations cisd
         Refs CAS(2,2) end
         End
       # HOMO LUMO transition 1A2
       NewBlock 1 1 
         NRoots 1
         Excitations cisd
         Refs CAS(2,2) end
         End
       # HOMO LUMO triplet transition 3A2
       NewBlock 3 1 
         NRoots 1
         Excitations cisd
         Refs CAS(2,2) end
         end
       end

* int 0 1
 C     0   0   0   0.000000     0.000     0.000
 O     1   0   0   1.200371     0.000     0.000
 H     1   2   0   1.107372   121.941     0.000
 H     1   2   3   1.107372   121.941   180.000
*
```

这份输入列出的设置远多于实际所需，下面逐项说明。首先，使用 SVP 基组进行标准 RHF 计算，并指定 SV/C 拟合基组，尽管该拟合基组在 SCF 过程中完全用不到。MR-CI 过程的细节都在 `%mrci` 块中指定。首先，`EWin`（`%method frozencore fc_ewin`）选出指定轨道能量范围内的分子轨道，将其纳入相关处理。`CIType` 变量指定多参考处理方法。可选方法很多，本例选用 MRCI。

:::{Note}
<i>CIType 语句会为其他若干变量设定默认值，因此最好将其放在 MR-CI 块的开头，如有需要，<u>随后</u>再覆盖程序选定的默认值。</i>如果先为这些变量中的某一项赋值，再写 `CIType` 语句，先前的输入值就会被覆盖！
:::

`EUnselOpt` 和 `DavidsonOpt` 控制 MR-CI 能量校正。`EUnselOpt` 指定如何将 MR-CI 能量外推至阈值 T$_{\text{Sel} }$ 为零的极限。这里选择在变分步骤*之后*进行完整的 MR-MP2 计算以求得遗漏的贡献，即使用弛豫后的参考波函数分量作为 MR-PT 的零阶态。`DavidsonOpt` 控制高重激发效应的估算方式。这里也有多种选择（Davidson1 {cite}`davidson-1`、Davidson2 {cite}`davidson-2`、Siegbahn {cite}`siegbahn_correction` 和 Pople {cite}`pople_correction`，见下文）。尽管确有一些缺点，最常用的无疑仍是 `Davidson1`（各种选项的比较另见 {cite}`Duch_CI_extensivity_corrections`）。`UseIVOs` 标志指示程序使用“改进虚轨道”（IVO）。构造这些虚轨道时，以平均方式从价轨道中移去一个电子，再将相应的 Fock 算符对角化。因此，这些轨道如所要求的那样只感受到 $N-1$ 个电子的势，比 Hartree-Fock 计算中的标准虚轨道更不弥散。若向 MR-CI 模块输入 DFT 轨道（这完全可行，对于过渡金属配合物等体系甚至值得推荐），则建议关闭这一标志，因为 DFT 轨道在这方面已经合适。上文介绍的 `Tsel` 和 `Tpre` 分别是一阶相互作用空间和参考空间的筛选阈值。`Tsel` 以 Eh 为单位，针对给定激发 CSF 的二阶 MR-MP2 能量贡献。10$^{-6}$ Eh 是相当好的取值。阈值降到 $\approx 10^{-5}$ 时，跃迁能便开始可靠，但总能量随该阈值的降低而收敛得相当慢，这是逐个筛选 CI 方法最大的缺点之一（见下文）。`Tpre` 无量纲，针对初始参考空间对角化后给定初始参考函数的*权重*。10$^{-4\, }$ 是相当好的取值，几乎不必再大幅降低。采用 10$^{-2}$ 这样较为激进的取值时，对给定目标态只保留真正占主导的组态，可节省计算时间。不太推荐取中间值。`MaxMemInt` 和 `MaxMemVec` 分别指定程序可为积分以及试探向量和 sigma 向量分配的内存量（单位为 MB）。

此处的 `IntMode` 设置指示程序进行完整的积分变换。对于分子轨道数少于约 100--200 个的小体系，这种做法可行，而且能显著加快计算。对于较大的分子，*必须*将该标志设为 `RITrafo`，即利用 RI 近似按需重新计算积分。虽然这样开销更大，但此时也是完成计算的唯一途径。可用以下设置切换模式：

```orca
%mrci  IntMode FullTrafo # exact 4 index transformation
               RITrafo   # use auxiliary basis sets
```

对于小分子，或者对总能量精度要求很高时，最好采用精确的四指标变换。其限制在于，分子轨道数超过约 200--300 个后，磁盘空间或主内存就会耗尽。

变量 `Solver` 可设为 `diag`（采用 Davidson 型对角化）或 `DIIS`（采用多根 DIIS 处理）。

```orca
%mrci  Solver Diag   # Davidson solver
              DIIS   # Multiroot DIIS
```

对于 CI 方法，通常优先选择 diag 求解器。对于 ACPF 等包含非线性项的方法，则必须使用 DIIS。

接下来在输入中定义要构造并对角化哪些 CI 矩阵。每种自旋多重度对应一个单独指定的 CI 矩阵*块*。本例要求计算两个块，分别对应单重态和三重态。一般语法如下：

```orca
NewBlock Multiplicity Irrep
         NRoots 1           # Number of roots to determine
         Excitations cisd   # Type of excitations
         Refs CAS(NEl,NOrb) end  # Reference space def.
         end                # Finalize the block
```

了解了全部输入后，下面来看这次计算的结果。

SCF 计算结束后，首先由 `orca_ciprep` 程序构造冻结芯 Fock 矩阵和改进虚轨道。输出中列出了各 IVO 的能量。在本例中，LUMO 能量降至 −8.2 eV，比 SCF 得到的 $+$3.... eV 合理得多。与此同时，该分子轨道的形状也会更接近实际；由于它属于参考空间，这一点很重要！

```orca
------------------------------------------------------------------------------
                             ORCA CI-PREPARATION
------------------------------------------------------------------------------

Reading the GBW file               ... done
Symmetry usage                     ... ON

One-Electron Matrix                ... test1.H.tmp
GBW-File                           ... test1.gbw
Improved virtual orbitals          ... test1.ivo
First MO in the CI                 ... 2
Internal Fock matrix               ... test1.fi.tmp
LastInternal Orbital               ... 6
Integral package used              ... LIBINT
Reading the GBW file               ... done
Symmetry usage                     ... ON

Reading the one-electron matrix    ... done
Forming inactive density           ... done
Forming averaged valence density   ...
Scaling the occupied orbital occupation numbers
First MO                            ... 2
Last MO                             ... 7
Number of electrons in the range    ...    12
Scaling factor                      ... 0.917

done
Forming internal density           ... done
Forming Fock matrix/matrices       ...
Nuclear repulsion    ...    31.371502
Core repulsion       ...    31.371502
One-electron energy  ...  -114.942080
Fock-energy          ...   -94.993431
Final value          ...   -73.596254
done
Modifying virtual orbitals         ...
Last occupied MO               ...    7
Total number of MOs            ...   38
Number of virtual MOs          ...   30
Doing diagonalization with symmetry
The improved virtual eigenvalues:
    0: -0.2955 au   -8.041 eV    2- B2
    1: -0.0701 au   -1.907 eV    6- A1
    2: -0.0176 au   -0.479 eV    3- B1
    3:  0.0064 au    0.175 eV    7- A1
    4:  0.2922 au    7.951 eV    8- A1
    5:  0.2948 au    8.021 eV    3- B2
    6:  0.3836 au   10.439 eV    4- B1
    7:  0.4333 au   11.790 eV    9- A1
    8:  0.4825 au   13.128 eV    5- B1
    9:  0.5027 au   13.680 eV   10- A1
   10:  0.7218 au   19.642 eV   11- A1
   11:  0.8351 au   22.723 eV    4- B2
   12:  0.9371 au   25.501 eV    6- B1
   13:  1.0265 au   27.933 eV    1- A2
   14:  1.1141 au   30.317 eV   12- A1
   15:  1.2869 au   35.017 eV    5- B2
   16:  1.4605 au   39.743 eV    7- B1
...

done
Transforming integrals             ... done
Storing passive energy             ... done (    -73.59625384 Eh)
Transforming internal FI           ... done
             .... done with the Frozen Core Fock matrices
```

下一步将电子排斥积分变换到分子轨道基：

```orca
-------------------------
SHARK HALF TRANSFORMATION
-------------------------

Number of basis functions                ...     38
Number of operators                      ...      1
   Operator  0:    2-  37

Integral generator used                  ... SHARK
Contraction scheme used                  ... SEGMENTED CONTRACTION
MaxCore in resort                        ...    256 MB

Half transformed integrals for op=   0   ... test1.SHARK_MNPQ0.tmp
Resorted half transformed integrals      ... test1.JAO.tmp
Starting integral generation + half trafo...
Half trafo (segmented) done. Total time =0.1 sec integrals=0.0 sec trafo=0.0 sec
Starting integral resorting              ... done (  0.0 sec)

SHARK half integral transformation done. Total time =  0.1 sec.


-------------------
FULL TRANSFORMATION
-------------------

Processing MO  10
Processing MO  20
Processing MO  30
Full transformation done
Number of integrals made            ...       222111
Number of integrals stored          ...        59070
Timings:
Time for first half transformation  ...     0.068 sec
Time for second half transformation ...     0.014 sec
Total time                          ...     0.086 sec
```

这一步会生成几个供 `orca_mrci` 使用的额外磁盘文件。随后程序列出本次 MRCI 计算将处理的自旋多重度：

```orca
------------------
CI-BLOCK STRUCTURE
------------------

Number of CI-blocks                ... 3

===========
CI BLOCK 1
===========
Multiplicity             ...   1
Irrep                    ...   0
Number of reference defs ...   1
  Reference   1: CAS(2,2)

Excitation type          ... CISD
Excitation flags for singles:
    1 1 1 1
Excitation flags for doubles:
    1 1 1 / 1 1 1 / 1 1 1

===========
CI BLOCK 2
===========
Multiplicity             ...   1
Irrep                    ...   1
Number of reference defs ...   1
  Reference   1: CAS(2,2)

Excitation type          ... CISD
Excitation flags for singles:
    1 1 1 1
Excitation flags for doubles:
    1 1 1 / 1 1 1 / 1 1 1

===========
CI BLOCK 3
===========
Multiplicity             ...   3
Irrep                    ...   1
Number of reference defs ...   1
  Reference   1: CAS(2,2)

Excitation type          ... CISD
Excitation flags for singles:
    1 1 1 1
Excitation flags for doubles:
    1 1 1 / 1 1 1 / 1 1 1

        --------------------------------------------------------------------
        -------------------- ALL SETUP TASKS ACCOMPLISHED ------------------
        --------------------      (     0.139 sec)        ------------------
        --------------------------------------------------------------------
```

各项准备工作完成后，MRCI 计算正式开始。

```orca
###################################################
#                                                 #
#                       M R C I                   #
#                                                 #
# TSel    =   1.000e-06 Eh                        #
# TPre    =   1.000e-02                           #
# TIntCut =   1.000e-10 Eh                        #
# Extrapolation to unselected MR-CI by full MP2   #
# DAVIDSON-1 Correction to full CI                #
#                                                 #
###################################################


---------------------
INTEGRAL ORGANIZATION
---------------------

Reading the one-Electron matrix   ... done
E0 read was -73.596253835266
Reading the internal Fock matrix
    ... assuming it to be equal to the one-electron matrix !!! done
Preparing the integral list       ... done
Loading the full integral         ... done
Making the simple integrals       ... done

                  ***************************************
                  *              CI-BLOCK  1            *
                  ***************************************

Configurations with insufficient # of SOMOs WILL be rejected
Building a CAS(2,2) for multiplicity 1 and irrep=A1
Reference Space:
 Initial Number of Configurations :      2
 Internal Orbitals :    2 -    6
 Active Orbitals   :    7 -    8
 External Orbitals :    9 -   37
The number of CSFs in the reference is 2
Calling MRPT_Selection with N(ref)=2
```

第一步是在参考空间中进行对角化。根据这次 CI 的结果，按 `Tpre` 筛选出最重要的组态：

```orca
------------------
REFERENCE SPACE CI
------------------

 Pre-diagonalization threshold                 : 1.000e-02
Warning: Setting NGuessMat to 512
N(ref-CFG)=2 N(ref-CSF)=2

                       ****Iteration    0****
   Lowest Energy          :  -113.779221580786
   Maximum Energy change  :   113.779221580786 (vector 0)
   Maximum residual norm  :     0.000000000000

      *** CONVERGENCE OF RESIDUAL NORM REACHED ***
Reference space selection using TPre= 1.00e-02

    ... found 1 reference configurations (1 CSFs)
        ... now redoing the reference space CI ...

Warning: Setting NGuessMat to 512
N(ref-CFG)=1 N(ref-CSF)=1

                       ****Iteration    0****
   Lowest Energy          :  -113.778810013503
   Maximum Energy change  :   113.778810013503 (vector 0)
   Maximum residual norm  :     0.000000000000

      *** CONVERGENCE OF RESIDUAL NORM REACHED ***
```

本例中，CAS 空间内只有两个具有正确对称性的适配 CSF，其中一个（闭壳层行列式）被选中。一般而言，较大的 CAS 空间通常包含许多不起作用的 CSF，此时筛选对降低计算开销很重要。第二次参考空间 CI 的输出如下：

```orca
----------
CI-RESULTS
----------

The threshold for printing is  0.30 percent
The weights of configurations will be printed. The weights are summed over
all CSFs that belong to a given configuration before printing

STATE   0:  Energy=   -113.778810014 Eh RefWeight=  1.0000  0.00 eV      0.0 cm**-1
      1.0000  : h---h---[20]
```

**`Energy`** 是以 Eh 为单位的总能量。本例中，参考空间 CI 能量与 SCF 能量 `-113.778810014 Eh` 完全相同。由于最低态恰好就是该参考空间中的态，这是必然的。**`RefWeight`** 给出参考组态在 CI 态中的权重。此处只有参考组态，所以该值为 1.0。数值 `1.000` 是紧随其后的组态在 CI 向量中的权重。组态记号 **`h—h—[20]p—p— `** 的含义如下：[^2] 方括号中显式给出了各活性轨道的占据数。本例有两个活性轨道，SCF 计算中的 HOMO 编号为 7，因此这两个占据数分别对应分子轨道 7 和 8。`2` 表示双占据，`0` 表示空轨道。若 `h` 后出现数字而非 `—`，该数字表示空穴所在的内部轨道编号。同样，`p` 后的数字表示粒子所在的虚（外部）分子轨道编号。因此，`h—h—[20] ` 是闭壳层组态，与 SCF 组态相同，符合预期。相比之下，第二个根（CI 块 2 中的 `h—h—[11] `）对应于一个电子从 HOMO 跃迁至 LUMO 后形成的组态，正是我们想计算的态。至此可以确认目标态选取正确，下面继续查看输出。

下一步生成激发组态，并根据 `Tsel` 进行筛选：

```orca
------------------------------
MR-PT SELECTION TSel= 1.00e-06
------------------------------


Setting reference configurations WITH use of symmetry
Building active patterns WITH use of symmetry

Selection will be done from 1 spatial configurations
Selection will make use of spatial symmetry
 ( 0) Refs        : Sel:     1CFGs/       1CSFs Gen:           1CFGs/      1CSFs  (0.000 sec)
Building active space densities          ...        0.002 sec
Building active space Fock operators     ...        0.000 sec
 ( 1) (p,q)->(r,s): Sel:     1CFGs/       1CSFs Gen:           1CFGs/      1CSFs  (0.000 sec)
 ( 2) (i,-)->(p,-): Sel:     1CFGs/       1CSFs Gen:           1CFGs/      1CSFs  (0.000 sec)
 ( 3) (i,j)->(p,q): Sel:     8CFGs/       8CSFs Gen:           8CFGs/      8CSFs  (0.000 sec)
 ( 4) (i,p)->(q,r): Sel:     0CFGs/       0CSFs Gen:           1CFGs/      1CSFs  (0.000 sec)
 ( 5) (p,-)->(a,-): Sel:     8CFGs/       8CSFs Gen:           8CFGs/      8CSFs  (0.000 sec)
 ( 6) (i,-)->(a,-): Sel:    52CFGs/      52CSFs Gen:          52CFGs/     52CSFs  (0.000 sec)
 ( 7) (i,j)->(p,a): Sel:    95CFGs/     166CSFs Gen:          96CFGs/    167CSFs  (0.000 sec)
 ( 8) (i,p)->(q,a): Sel:    21CFGs/      42CSFs Gen:          22CFGs/     44CSFs  (0.000 sec)
 ( 9) (p,q)->(r,a): Sel:     3CFGs/       3CSFs Gen:           5CFGs/      5CSFs  (0.000 sec)
 (10) (i,p)->(a,b): Sel:   555CFGs/    1082CSFs Gen:         584CFGs/   1139CSFs  (0.001 sec)
 (11) (p,q)->(a,b): Sel:   124CFGs/     124CSFs Gen:         148CFGs/    148CSFs  (0.000 sec)
 (12) (i,j)->(a,b): Sel:  1688CFGs/    2685CSFs Gen:        1887CFGs/   2947CSFs  (0.001 sec)

Selection results:
Total number of generated configurations:       2814
Number of selected configurations       :       2557 ( 90.9%)
Total number of generated CSFs          :       4522
Number of selected CSFS                 :       4173 ( 92.3%)

The selected tree structure:
Number of selected Internal Portions       :     11
Number of selected Singly External Portions:     27
   average number of VMOs/Portion          :   6.39
   percentage of selected singly externals :  22.83
Number of selected Doubly External Portions:     21
   average number of VMOs/Portion          : 107.59
   percentage of selected doubly externals :  27.76
```

程序在这里依次遍历各激发类别。对于每种激发，先产生激发组态（CFG），再生成该组态允许的线性无关自旋函数（CSF）。接着计算它们与收缩零阶根的相互作用。若最大的二阶微扰能大于或等于 `Tsel`，则将属于该 CFG 的全部 CSF 纳入变分空间。本例共产生 $\approx$136,000 个 CSF，选入其中的 25%。对于更大的分子和基组，产生 $10^{9}$--$10^{10}$ 个组态并不少见，此时只能选取远低于 20% 的一小部分。程序还会输出筛选后各态的总能量，供参考：

```orca
Diagonal second order perturbation results:
State      E(tot)           E(0)+E(1)     E2(sel)      E2(unsel)
             Eh                Eh           Eh           Eh
----------------------------------------------------------------
 0    -114.108350270   -113.778810014    -0.329433    -0.000107
```

这部分输出可以略过。微扰计算发散时（这种情况并不罕见），总能量看起来会不合理，但后续变分计算仍可正常进行。这里将二阶微扰能分为已选部分 `E2(sel)` 和未选组态产生的部分 `E2(unsel)`。根据 `EUnselOpt` 采用的模式，后续步骤可能直接用后者估计未选 CSF 对能量的贡献。[^3]

现在，CI 块 1 的变分空间含有 $\approx$ 4,200 个 CSF，接下来用 Davidson 或 DIIS 型算法在这些 CSF 上对角化哈密顿算符：

```orca
------------------------
DAVIDSON-DIAGONALIZATION
------------------------

Dimension of the eigenvalue problem            ...   4173
Number of roots to be determined               ...      1
Maximum size of the expansion space            ...      4
Maximum number of iterations                   ...     35
Convergence tolerance for the residual         ...    1.000e-06
Convergence tolerance for the energies         ...    1.000e-06
Orthogonality tolerance                        ...    1.000e-14
Level Shift                                    ...    0.000e+00
Constructing the preconditioner                ... o.k.
Building the initial guess                     ... o.k.
Number of trial vectors determined             ...      4


                       ****Iteration    0****
   Size of expansion space: 3
   Lowest Energy          :  -113.937028067251
   Maximum Energy change  :   113.937028067251 (vector 0)
   Maximum residual norm  :     0.741727830968

                       ****Iteration    1****
   Size of expansion space: 4
   Lowest Energy          :  -114.082265676116
   Maximum Energy change  :     0.145237608865 (vector 0)
   Maximum residual norm  :     0.012707561344
   Rebuilding the expansion space

                       ****Iteration    2****
   Size of expansion space: 2
   Lowest Energy          :  -114.085350429118
   Maximum Energy change  :     0.003084753001 (vector 0)
   Maximum residual norm  :     0.002880697397

                       ****Iteration    3****
   Size of expansion space: 3
   Lowest Energy          :  -114.086043274125
   Maximum Energy change  :     0.000692845007 (vector 0)
   Maximum residual norm  :     0.000098595378

                       ****Iteration    4****
   Size of expansion space: 4
   Lowest Energy          :  -114.086074300143
   Maximum Energy change  :     0.000031026018 (vector 0)
   Maximum residual norm  :     0.000004959126
   Rebuilding the expansion space

                       ****Iteration    5****
   Size of expansion space: 2
   Lowest Energy          :  -114.086076038587
   Maximum Energy change  :     0.000001738444 (vector 0)
   Maximum residual norm  :     0.000000572348

      *** CONVERGENCE OF RESIDUAL NORM REACHED ***

Storing the converged CI vectors               ... test1.mrci.vec

                 *** DAVIDSON DONE ***
Returned from DIAG section
```

算法同时求解所有的根，本例经过六次迭代即收敛，属于合理的迭代次数。接下来，程序计算 Davidson 校正（`DavidsonOpt`），并逐根输出：

```orca
Davidson type correction:
Root= 0 W=   0.912 E0=  -113.778810014 ECI=  -114.086076039 DE=-0.026913
```

即使在这样小的例子中，校正量也相当大：基态约为 27 mEh，激发态约为 36 mEh（见后续输出）。因此，它对跃迁能的贡献为 $\approx 9$ mEh = 0.25 eV，显然不可忽略。遗憾的是，当参考空间权重下降或参与相关处理的电子数很多时，这一校正会变得不可靠。本例中 0.912 和 0.888 的权重尚可，体系也足够小，预计 Davidson 校正能给出良好的结果。

下一步估计未选组态的校正：

```orca
Unselected CSF estimate:
Full relaxed MR-MP2 calculation           ...

Selection will be done from 1 spatial configurations
Selection will make use of spatial symmetry
Selection will make use of spatial symmetry
Selection will make use of spatial symmetry
done
Selected MR-MP2 energies                  ...

 Root=  0  E(unsel)=     -0.000106931
```

本例中这一校正小于 1 mEh，且三个态的校正非常接近，因此对跃迁能影响不大。

```orca
----------
CI-RESULTS
----------

The threshold for printing is  0.30 percent
The weights of configurations will be printed. The weights are summed over
all CSFs that belong to a given configuration before printing

STATE   0:  Energy=   -114.113096211 Eh RefWeight=  0.9124  0.00 eV      0.0 cm**-1
      0.9124  : h---h---[20]
      0.0114  : h  6h  6[22]
```

最终基态能量为 `-114.113096211`，可视为对该基组下全 CI 能量的估计。占主导的仍是闭壳层组态，权重约为 91%。不过，参考空间*以外*的一个双激发也贡献了约 1%，即 MO6,MO6 $\to$LUMO,LUMO。这表明，将 MO6（即 HOMO-1）也纳入参考空间，有望得到更准确的结果。激发态如预期，以 HOMO–LUMO 跃迁为主，但最终 CI 向量中也出现了其他几个单激发和双激发。

得到全部 CI 向量后，即可将各态按能量升序排列，并输出（垂直）跃迁能：

```orca
-------------------
TRANSITION ENERGIES
-------------------

The lowest energy is   -114.113096211 Eh

State Mult Irrep Root Block    mEh          eV      1/cm
  0    1    A1    0    0      0.000      0.000       0.0
  1    3    A2    0    2    134.086      3.649   29428.4
  2    1    A2    0    1    148.499      4.041   32591.8
```

这一结果已相当好，跃迁能与气相实验值（$\approx 3.50$ 和 $\approx 4.00$ eV）的差别在 $\approx 0.1$ eV 以内。相比之下，CIS 给出的 3.8 和 4.6 eV 偏差明显较大。

接下来计算各态的密度和跃迁密度，并用偶极长度形式计算自旋允许跃迁的吸收谱和圆二色性（CD）谱，同时给出各态的偶极矩：

```orca
----------------------------------------------------------------------------------------------------
                     ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS
----------------------------------------------------------------------------------------------------
     Transition      Energy     Energy  Wavelength fosc(D2)      D2        DX        DY        DZ
                      (eV)      (cm-1)    (nm)                 (au**2)    (au)      (au)      (au)
----------------------------------------------------------------------------------------------------
  0-1A1 ->  0-1A2   4.040866   32591.8   306.8   0.000000000   0.00000  -0.00000   0.00000   0.00000

------------------------------------------------------------------------------------------
                     CD SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS
------------------------------------------------------------------------------------------
     Transition      Energy     Energy  Wavelength    R        MX        MY        MZ
                      (eV)      (cm-1)    (nm)   (1e40*cgs)   (au)      (au)      (au)
------------------------------------------------------------------------------------------
  0-1A1 ->  0-1A2   4.040866   32591.8   306.8   -0.00000  -0.00000  -0.00000   0.59348


------------------------------------------------------------------------------
                             STATE DIPOLE MOMENTS
------------------------------------------------------------------------------
  Root  Block           TX        TY        TZ           |T|
                      (Debye)   (Debye)   (Debye)      (Debye)
------------------------------------------------------------------------------
    0    0            0.00000  -0.00000   2.33244      2.33244
    0    2            0.00000  -0.00000   1.45831      1.45831
    0    1            0.00000  -0.00000   1.58658      1.58658
```

这里的跃迁为对称性禁阻跃迁，因此振子强度为零。基态偶极矩为 2.33 Debye，略低于 SCF 计算得到的 2.87 Debye。可见，电子相关使分子极性减小，这与如下解释相符：HF 理论总是高估化学键的离子性，考虑电子相关后，键的离子性随之减弱。最后，程序还对生成的每个态密度给出详细的布居分析，可与输出文件前面相应的 SCF 分析进行比较。

至此，MR-CI 模块的首个使用示例结束。该模块会在磁盘上留下几个文件，大部分暂时用不到，但今后可用于进一步分析、重启计算等。`.ivo` 文件是标准的 `.gbw` 类型文件，其中的轨道可用于可视化，这对于辨认所生成的 IVO 很重要。如果得到的不是所需轨道，则应以这些 IVO 作为输入，指定 `NoIter`，并在新的计算中关闭生成 IVO 的功能，重新运行 MR-CI。也可以将这些 IVO 用作态平均 CASSCF 计算的输入：

```orca
! moread UseSym KDIIS
%moinp "Test-SYM-MRCI-H2CO.ivo"

%casscf nel    2
        norb   2
        irrep  0,1,1
        mult   1,1,3
        nroots 1,1,1
        end
```

如果以该参考空间为基础进行 MR-ACPF 计算，就会发现其跃迁能略逊于 MRCI+Q 的结果。这是近似簇方法的典型表现，它们通常需要稍大的参考空间才能获得准确的结果。使用 SORCI 也会得到类似的结果。

```orca
%mrci  CIType          SORCI
        tsel             1e-6
        tpre             1e-4
        tnat             1e-5
        AllSingles       true
        doNatOrbs        true
        IntMode     FullTrafo
        # ground state 1A1
        NewBlock 1 0
          NRoots 1
          Excitations cisd
          Refs CAS(2,2) end
          End
        # HOMO LUMO transition 1A2
        NewBlock 1 1
          NRoots 1
          Excitations cisd
          Refs CAS(2,2) end
          End
        # HOMO LUMO triplet transition 3A2
        NewBlock 3 1
          NRoots 1
          Excitations cisd
          Refs CAS(2,2) end
          End
end
```

计算结果如下：

```orca
State Mult Irrep Root Block    mEh          eV      1/cm
  0    1    A1    0    0      0.000      0.000       0.0
  1    3    A2    0    2    144.563      3.934   31728.0
  2    1    A2    0    1    161.179      4.386   35374.7
```

所得跃迁能均偏高 0.4 eV。下面检查近似平均自然轨道（AANO）的占据数：

```orca
------------------------
AVERAGE NATURAL ORBITALS
------------------------

Trace of the density to be diagonalized = 12.000000
Sum of eigenvalues = 12.000000
Natural Orbital Occupation Numbers:
N[  2] ( A1)=   1.99831062
N[  3] ( A1)=   1.99761604
N[  4] ( A1)=   1.99479313
N[  5] ( B1)=   1.99016881
N[  6] ( B2)=   1.95818285
N[  7] ( B1)=   1.33014178
N[  8] ( B2)=   0.70688423
N[  9] ( B1)=   0.00988561
N[ 10] ( A1)=   0.00436843
```

可以看到，有一个占据数偏低的轨道（MO6）未纳入参考空间。我们再做一次相同的计算，这次增加一个活性轨道和两个活性电子：

```orca
! moread
%moinp "Test-SYM-MRCI-H2CO.gbw"

%casscf nel 4
        norb 3
        irrep  0,1,1
        mult   1,1,3
        nroots 1,1,1
        end

%mrci CIType          SORCI
      tsel             1e-6
      tpre             1e-4
      tnat             1e-5
      AllSingles       true
      doNatOrbs        true
      IntMode     FullTrafo
      # ground state 1A1
      NewBlock 1 0
        NRoots 1
        Excitations cisd
        Refs CAS(4,3) end
        End
      # HOMO LUMO transition 1A2
      NewBlock 1 1
        NRoots 1
        Excitations cisd
        Refs CAS(4,3) end
        End
      # HOMO LUMO triplet transition 3A2
      NewBlock 3 1
        NRoots 1
        Excitations cisd
        Refs CAS(4,3) end
        End
end
```

结果如下：

```orca
State Mult Irrep Root Block    mEh          eV      1/cm
  0    1    A1    0    0      0.000      0.000       0.0
  1    3    A2    0    2    145.494      3.959   31932.3
  2    1    A2    0    1    162.222      4.414   35603.6
```

现在的结果令人满意，因为参考空间已经涵盖了所有关键的物理效应。检查各轨道的占据数，也不再有可疑之处。注意，这一计算的规模仍比 MRCI+Q 小得多。

对于 MRACPF，扩大参考空间后同样可以得到准确的结果。

```orca
State Mult Irrep Root Block    mEh          eV      1/cm
  0    1    A1    0    0      0.000      0.000       0.0
  1    3    A2    0    2    134.985      3.673   29625.8
  2    1    A2    0    1    148.330      4.036   32554.6
```

不过，SORCI 计算的规模要*小得多*。对于更大的分子，这一差别会愈加明显。如果计算尚且可行，SORCI 甚至 MRDDCI2（可加或不加 +Q 校正）可能是仅有的选择。

(sec:modelchemistries.mrci.exitationenergy)=
## 不同自旋多重度之间的激发能

下面以一个精度较高的 MRCI+Q 计算为例，求 O$_{2}$ 的三重基态及最低的几个激发单重态。

```orcainput
! ano-pVQZ cc-pVQZ/C VeryTightSCF NoPop Conv UseSym RI-MP2 PModel 
%mp2 density relaxed natorbs true end 
%base "O2"
* xyz 0 3
O  0 0 0
O  0 0 1.2
*

$new_job
! ano-pVQZ RI-AO cc-pVQZ/JK VeryTightSCF NoPop Conv UseSym KDIIS
! moread
%moinp "O2.mp2nat"
%casscf nel     8
        norb    6
        irrep   1,0,1
        nroots  1,2,1
        mult    3,1,1
        trafostep    ri
        switchstep   nr 
        end

%mrci   citype mrci
        tsel 1e-7
        tpre 1e-5
        newblock 3 1 nroots 1 refs cas(8,6) end end
        newblock 1 0 nroots 2 refs cas(8,6) end end
        newblock 1 1 nroots 1 refs cas(8,6) end end
        end 

* xyz 0 3
O  0 0 0
O  0 0 1.2
*
```

注意，这里在线性分子的计算中使用了 D$_{2h}$ 点群。这带来一个小问题：CASSCF 过程必然会破坏 $^{1}\Delta$ 态的对称性。

```orca
LOWEST ROOT (ROOT 0, MULT 3, IRREP B1g) =   -149.765383866 Eh -4075.323 eV

STATE   ROOT MULT IRREP DE/a.u.    DE/eV    DE/cm**-1
   1:    0    1  B1g   0.033334     0.907   7316.0
   2:    0    1   Ag   0.033650     0.916   7385.3
   3:    1    1   Ag   0.062381     1.697  13691.1
```

MRCI+Q 的结果为：

```orca
-------------------
TRANSITION ENERGIES
-------------------

The lowest energy is   -150.176905551 Eh

State Mult Irrep Root Block    mEh          eV      1/cm
  0    3   B1g    0    0      0.000      0.000       0.0
  1    1   B1g    0    2     36.971      1.006    8114.2
  2    1    Ag    0    1     38.021      1.035    8344.7
  3    1    Ag    1    1     62.765      1.708   13775.2
```

这些激发能的误差在几百个波数以内。简并的 $^{1}\Delta$ 态出现约 200 个波数的分裂，这是 CAS 对称性破缺和逐个筛选共同造成的。改用 MP2 自然轨道重复计算，所得激发能几乎没有区别，基态能量甚至比用 CASSCF 轨道得到的还低。因此，这类自然轨道可以很好地替代 CASSCF 轨道，而且往往更容易获得。另一方面，采用点群对称性所引起的这种对称性破缺似乎难以避免。

```orca
-------------------
TRANSITION ENERGIES
-------------------

The lowest energy is   -150.177743426 Eh

State Mult Irrep Root Block    mEh          eV      1/cm
  0    3   B1g    0    0      0.000      0.000       0.0
  1    1   B1g    0    2     37.369      1.017    8201.5
  2    1    Ag    0    1     38.237      1.040    8392.1
  3    1    Ag    1    1     62.731      1.707   13767.9
```

(sec:modelchemistries.mrci.correlationenergy)=
## 相关能

我们按以下思路分析各类激发的贡献。CID 与 SCF 之差给出双激发的效应；再从 CID 过渡到 CISD，可得到单激发的效应。QCISD(=CCD) 与 CID 之差给出非连通四激发的效应。QCISD 与 QCID 之差同时包含单激发和非连通三激发的效应。这两项不容易分开，不过，将单激发单独的贡献与单激发加非连通三激发的总贡献比较，应该可以得到合理的估计。最后，QCISD(T) 与 QCISD 之差给出连通三激发的效应。当然，也可以用 CCSD 代替 QCISD，不过我认为 T$_{1}$ 的高次项会使这种分析略欠清晰，这一点当然还有讨论的余地。

首先考察 H$_{2}$O，在 MP2/TZVPP 的平衡几何结构上采用 TZVPP 基组计算（MRCI 和 MRACPF 计算取 $T_{\text{pre}} \hspace{0.5mm} = \hspace{0.5mm} 10^{-6}$ 和 $T_{\text{sel} } \hspace{0.5mm} = \hspace{0.5mm} 10^{-9}$ Eh）：

| [**激发类别** ]{style="color: white"} | [**能量（Eh）** ]{style="color: white"} | [**能量差 (mEh)** ]{style="color: white"} |
|:----------------------------------------------|:----------------------------------------:|:-----------------------------------------------:|
| 无（RHF）                                    |                 -76.0624                 |                                                 |
| 双激发（CID）                                 |                 -76.3174                 |                       255                       |
| +单激发 (CISD)                               |                 -76.3186                 |                        1                        |
| +非连通四激发 (QCID)               |                 -76.3282                 |                       11                        |
| +非连通三激发 (QCISD)                 |                 -76.3298                 |                        2                        |
| +连通三激发 (QCISD(T))                 |               **-76.3372**               |                        7                        |
| CASSCF(8,6)                                   |                 -76.1160                 |                                                 |
| CASSCF(8,6) + MRCI                            |                 -76.3264                 |                       210                       |
| CASSCF(8,6) + MRCI+Q                          |               **-76.3359**               |                       10                        |
| CASSCF(8,6) + MRACPF                          |               **-76.3341**               |                       218                       |

单参考与多参考方法的结果相当一致。特别是非连通三激发和单激发的贡献很小。采用多参考 Davidson 校正或 ACPF，均可较好地估计非连通四激发的贡献。CCSD(T) 与这些多参考方法所得总能量相差 2–3 mEh，大致处于化学精度范围内。

再以 NH 为开壳层分子的例子，取 N–H 距离为 1.0 Å，采用 TZVPP 基组。

| [**激发类别** ]{style="color: white"} | [**能量（Eh）** ]{style="color: white"} | [**能量差 (mEh)** ]{style="color: white"} |
|:----------------------------------------------|:----------------------------------------:|:-----------------------------------------------:|
| 无（UHF）                                    |                 -54.9835                 |                                                 |
| 双激发（CID）                                 |                 -55.1333                 |                       150                       |
| +单激发 (CISD)                               |                 -55.1344                 |                        1                        |
| +非连通四激发 (QCID)               |                 -55.1366                 |                        3                        |
| +非连通三激发 (QCISD)                 |                 -55.1378                 |                        1                        |
| +连通三激发 (QCISD(T))                 |               **-55.1414**               |                        4                        |
| CASSCF(6,5)                                   |                 -55.0004                 |                                                 |
| CASSCF(6,5) + MRCI                            |                 -55.1373                 |                       137                       |
| CASSCF(6,5) + MRCI+Q                          |               **-55.1429**               |                        6                        |
| CASSCF(6,5) + MRACPF                          |               **-55.1413**               |                       141                       |

两类方法的结果同样吻合得相当好，表明单参考和多参考方法收敛到相同的极限。

(sec:modelchemistries.mrci.thresholds)=
## 阈值

下面选取 CO 分子（键长 1.128 Å），采用 SVP 基组，考察结果随筛选阈值的收敛情况。在这个体系上可以与高水平单参考方法作比较（SCF 能量为 `-112.645 946 Eh`）。

(sec:modelchemistries.mrci.thresholds.reference)=
### 总能量的参考值

单参考方法的结果如下：

```orca
BD: -112.938 48002
              CCSD: -112.939 79145
             QCISD: -112.941 95700
             BD(T): -112.950 17278
           CCSD(T): -112.950 63889
          QCISD(T): -112.951 37425
         MP4(SDTQ): -112.954 80113
```

不含连通三激发的 BD、CCSD 和 QCISD，已接近不显式考虑三激发时所能达到的最佳水平。其中 CCSD 可能表现最好。一旦计入连通三激发，CCSD(T)、QCISD(T) 和 BD(T) 的值便很接近。根据经验，这些值也接近全 CI 结果，据此估计全 CI 能量在 −112.950 至 −112.952 Eh 之间。

(sec:modelchemistries.mrci.thresholds.convsingle)=
### 单参考方法随 T$_{\text{sel} }$ 的收敛情况

下面考察这些单参考方法随 T$_{\text{sel} }$ 变化的收敛情况：

```orca
Closed-Shell ACPF:
   Tsel        Energy      (NCSF)    Energy       (NCSF)
   (Eh)       AllSingles=true      AllSingles=false
  TSel=0      -112.943 387 (5671)
  TSel=1e-14  -112.943 387 (2543)  -112.943 387 (2478)
  TSel=1e-10  -112.943 387 (2543)  -112.941 023 (2453)
  TSel=1e-08  -112.943 387 (2451)  -112.937 087 (2346)
  TSel=1e-06  -112.943 350 (2283)  -112.937 046 (2178)
  TSel=1e-05  -112.943 176 (1660)  -112.936 821 (1555)
  TSel=1e-04  -112.944 039 ( 782)  -112.938 381 ( 677)
```

可以看出，若不自动纳入单激发，收敛行为就很不规则。因此，从 2.6.35 版起，程序默认纳入全部单激发。根据 Brillouin 定理，单激发与基态行列式之间的相互作用为零，因此本例中只有舍入误差才会导致某个单激发被选中。对于逐个筛选的单参考方法，要得到收敛的结果，最好自动纳入全部单激发。另一条途径是另行设计单激发筛选方案，但目前尚未开发。对于双激发，按现有方案筛选时，总能量的收敛情况相当好。阈值由 10$^{-5}$ 降至 10$^{-7}$ Eh 期间，大多数 CSF 被选入。阈值取 10$^{-6}$ Eh 时，误差已低于 0.1 mEh，对于反应能等能量差可以忽略。即使取 10$^{-5}$ Eh，误差也小于 0.1 kcal/mol。

(sec:modelchemistries.mrci.thresholds.convmulti)=
### 多参考方法随 T$_{\text{pre} }$ 的收敛情况

接下来考察多参考方法。我们希望在全部价轨道中处理所有价电子的相关效应，因此宜选用 CAS(10,8)。首先固定 T$_{\text{sel} }=$10$^{-14}$，考察 T$_{\text{pre} }$ 取何值时结果收敛，MRCI$+$Q 的结果为：

```orca
TPre = 1e-1: -112.943 964
         1e-2: -112.952 963
         1e-3: -112.953 786
         1e-4: -112.954 019
         1e-5: -112.954 336
         1e-6: -112.954 416
         1e-7: -112.954 440
```

可见，T$_{\text{pre} }=10^{-4}-10^{-6}$ 时已能很好地收敛。因此，默认值取 $10^{-4}$。

下面给出一种方便的输入写法：

```orcainput
#
# Here we calculate the CO ground state correlation energy with several methods
#
! Def2-SVP Def2-SV/C RI-MP2 CCSD(T)
%base "1"

%mp2  density relaxed
      donatorbs  true
      end

* int 0 1
 C     0   0   0   0.000000     0.000     0.000
 O     1   0   0   1.128        0.000     0.000
*

$new_job

! aug-SVP MRACPF
! moread
%moinp "1.mp2nat"
# the CASSCF is done with MP2 natural orbitals which is a good idea and
# secondly we use a large level shift in order to help convergence
%casscf nel     10
        norb     8
        mult     1
        nroots   1
        shiftup  2
        shiftdn  2
        end

%mrci   tsel 1e-8
        tpre 1e-6
        end

* int 0 1
 C     0   0   0   0.000  0.000  0.000
 O     1   0   0   1.128  0.000  0.000
*
```

这一作业一次算出下列全部结果，再次表明，按各自理论一致地处理电子相关时，单参考方法和多参考方法给出的结果相互吻合。

```orca
SCF          =  -112.6459
RI-MP2       =  -112.9330
CCSD         =  -112.9398
CCSD(T)      =  -112.9506
CASSCF(10,8) =  -112.7769
MRACPF       =  -112.9514
```

(sec:modelchemistries.mrci.bondbreaking)=
## 能量差：化学键断裂

计算能量差时，仍先以 CCSD(T) 计算作为参考。在实际应用中能达到化学精度的方法屈指可数，CCSD(T) 是其中之一：

```orca
Reference Total Energies for N2 at 1.0977 Angstr\"{o}m with
  The SVP basis
    E(CCSD)   = -109.163 497
    E(CCSD(T))= -109.175 625
  Nitrogen Atom (4S), SVP basis, unrestricted
    E(CCSD)   =  -54.421 004
    E(CCSD(T))=  -54.421 7183
  Energy Difference:
  Delta-E(CCSD)   = -0.321 489 = 8.75 eV
  Delta-E(CCSD(T))= -0.332 188 = 9.04 eV
```

这里采用的基组当然不适合与实验值作定量比较。不过，这组计算只作示范，与实验作定量比较并非目的。SVP 基组足以用来评估方法，同时又能将计算开销控制在合理范围内。

现在，将上述结果与几种单参考方法算得的相应能量差作比较。典型输入如下（这一示例的写法略旧。在当前版本中，可以先做全价空间 CASSCF(10,8) 或 CASSCF(6,6) 计算，再用一个关键词调用多参考方法）：

```orcainput
! HF def2-SVP def2-TZVPP/C VeryTightSCF NoPop

%base "1"

* xyz 0 1
N 0 0 0
N 0 0 1.0977
*
%method 
     frozencore fc_ewin
end

%mrci 
     EWin          -3,1000
     CIType       MRACPF2a
     Solver           DIIS
     IntMode      FullTrafo 
     UseIVOs          true
     AllSingles       true
     TSel            1e-14
     TPre            1e-05
     TNat              0.0  
     ETol            1e-10
     RTol            1e-10 
     NewBlock 1 *
          NRoots 1
          Excitations CISD
          refs CAS(0,0) end
     end
end

$new_job

! ROHF def2-SVP def2-TZVPP/C VeryTightSCF NoPop PModel

%base "2"

* xyz 0 4
N 0 0 0
*
%method 
       frozencore fc_ewin
end

%mrci  
      EWin          -3,1000
      CIType       MRACPF2a
      IntMode      FullTrafo 
      UseIVOs          true
      AllSingles       true
      TSel            1e-14
      TPre            1e-05
      TNat              0.0
      ETol            1e-10
      RTol            1e-10
      NewBlock 4 *
          NRoots 1
          Excitations CISD
          refs CAS(3,3) end
      end
end
```

结果如下：

```orca
Single reference approaches:
  Method   N2-Molecule         N-Atom        Delta-E
  CISD+Q : -109.167 904        -54.422 769    8.77 eV
  ACPF   : -109.166 926        -54.421 783    8.80 eV
  ACPF2  : -109.166 751        -54.421 333    8.82 eV
  ACPF2a : -109.166 730        -54.421 186    8.83 eV
  CEPA1  : -109.159 721        -54.422 564    8.56 eV
  CEPA2  : -109.172 888        -54.422 732    8.91 eV
  CEPA3  : -109.161 034        -54.422 589    8.59 eV
  AQCC   : -109.160 574        -54.420 948    8.67 eV
  CEPA-0 : -109.174 924        -54.422 951    8.95 eV
```

除 CEPA1 和 CEPA3 外，其余结果均令人满意。这两种方法表现较差，是因为这里实现的理论形式只适用于闭壳层。开壳层需要另一种形式，MRCI 模块未实现，但单参考 MDCI 模块中已有实现。由于 CEPA2 采用了较简单的近似，它应当也适用于开壳层，数值结果支持这一判断。

下面转向多参考方法，与 CO 的计算一样，选用 CAS(10,8) 参考空间，以便对全部价电子作相关处理。[^4]

```orca
Multi reference approaches:
  Method     N2-Molecule         N-Atom        Delta-E
  MRCISD+Q: -109.180 089        -54.422 667    9.11 eV
  MRACPF  : -109.178 708        -54.421 685    9.12 eV
  MRACPF2 : -109.177 140        -54.421 236    9.11 eV
  MRAQCC  : -109.175 947        -54.420 851    9.10 eV
  SORCI   : -109.179 101        -54.422 703    9.08 eV
```

这组测试令人欣慰地表明，各多参考方法高度一致，基本收敛到同一结果，因此有理由相信该结果是准确的。

(sec:modelchemistries.mrci.spinflip)=
## 能量差：自旋翻转

有些问题所关注的是两个态之间很小的能量差，这两个态具有相同的轨道占据组态，但自旋多重度不同。双自由基和过渡金属配合物中的磁耦合便是这样的例子。本节用假想的线性 H-Ne-H 分子作为这类体系的简单模型。

我们用所有价电子均为活性电子的 MR-ACPF 计算求得参考值（这个示例的写法同样略旧；在当前版本中，可先做 CASSCF 计算，再以一个关键词调用多参考方法）：

```orcainput
! ROHF def2-SVP def2-TZVPP/C VeryTightSCF NoPop
%basis
     NewAuxCGTO Ne "AutoAux" end
end
* xyz 0 3
H  0 0 0
Ne 0 0 2.0
H  0 0 4.0
*
%method frozencore fc_ewin
        end

%mrci  EWin       -3,1000
       CIType     MRACPF2a
       IntMode   FullTrafo
       Solver         DIIS
       UseIVOs        true
       TSel              0
       TPre          1e-10
       ETol          1e-09
       RTol          1e-09
       DoDDCIMP2      true
       NewBlock 1 *
          NRoots 1
          Excitations CISD
          refs CAS(10,6) end
          end
       NewBlock 3 *
          NRoots 1
          Excitations CISD
          refs CAS(10,6) end
          end
       end
```

所得参考值为 108 cm$^{-1}$。现在与其他几种方法进行比较，后者的活性空间仅包含两个“磁性”轨道，即两个氢原子上的 1s 轨道：

```orca
... same as above
%mrci  EWin       -10,1000
       CIType      MRDDCI3
       ... same as previously
       NewBlock 1 *
          NRoots 1
          refs CAS(2,2) end
          end
       NewBlock 3 *
          NRoots 1
          refs CAS(2,2) end
          end
       end
```

结果如下：

```orca
Method      S-T gap
MR-CI+Q  :  98 cm-1
MR-CI    :  93 cm-1
MR-ACPF  :  98 cm-1
MR-ACPF2 :  98 cm-1
MR-ACPF2a:  97 cm-1
MR-AQCC  :  95 cm-1
SORCI    : 131 cm-1
MR-DDCI2 :  85 cm-1
MR-DDCI3 : 130 cm-1
```

这些方法的结果都不错，SORCI 的误差略大于其他方法。专用于能量差的 CI 方法 DDCI2 略微低估耦合强度，这是该方法的典型表现。DDCI3 与 SORCI 给出相同结果也符合预期：SORCI 的设计目标正是逼近 DDCI3（更确切地说是 IDDCI3）的结果，本例显然做到了这一点。

也可按本手册其他章节所述，用破缺对称性 HF 和 DFT 方法研究这一分裂：

```orca
Method    S-T gap
 UHF     : 70 cm-1
 B3LYP/G : 240 cm-1
 BP86    : 354 cm-1
 PW91    : 234 cm-1
 PBE     : 234 cm-1
 PBE0    : 162 cm-1
 RPBE    : 242 cm-1
```

这些结果印证了通常的认识：UHF 低估耦合强度，DFT 则高估，杂化泛函高估的程度小于 GGA。BP86 的表现不如 PW91 或 PBE。PBE0 杂化泛函可能是这些 DFT 方法中最好的。不知何故，对于大多数 DFT 方法，直接用破缺对称性（BS）态近似真正的开壳层单重态，反而得到最好的结果。我们认为这种做法缺乏理论依据，但其他作者也观察到了这一现象。

下面考察结果对 T$_{\text{sel} }$ 的依赖性，因为这一阈值被认为至关重要（这里使用 DDCI3 方法）：

```orca
Tsel     S-T gap
    1e-04     121
    1e-05     128
    1e-06     132
    1e-07     131
    1e-08     131
    1e-10     131
    1e-12     131
    0         131
```

通过 `AllSingles` 纳入所有单激发后，收敛情况非常好。

(sec:modelchemistries.mrci.surface)=
## 势能面

研究化学键断裂并需要计算完整势能面时，也必须使用多参考方法。假设要计算 CH 分子的势能面，首先需要确定应包含哪些态。因此，我们先为全价空间 CASSCF 参考态求出较多的根（采用小基组以加快计算）。

```orcainput
! ANO-pVDZ VeryTightSCF NoPop Conv 

%casscf nel      5  
        norb     5
        nroots   2  
        mult     2
        end

%mrci  CIType      MRCI
       NewBlock 2 * 
         excitations none
         NRoots 15 
         refs CAS(5,5) end 
         end
       NewBlock 4 * 
         excitations none
         NRoots 15 
         refs CAS(5,5) end 
         end
       end

* xyz 0 2
C  0 0 0
H  0 0 1.15
*
```

结果如下：

```orca
-------------------
TRANSITION ENERGIES
-------------------

The lowest energy is    -38.308119994 Eh

State Mult Irrep Root Block    mEh          eV      1/cm
  0    2    -1    0    0      0.000      0.000       0.0
  1    2    -1    1    0      0.000      0.000       0.0
  2    4    -1    0    1     14.679      0.399    3221.6
  3    2    -1    2    0    126.464      3.441   27755.7
  4    2    -1    3    0    126.464      3.441   27755.7
  5    2    -1    4    0    132.689      3.611   29121.8
  6    2    -1    5    0    164.261      4.470   36051.2
  7    2    -1    6    0    305.087      8.302   66958.9
  8    2    -1    7    0    305.087      8.302   66958.9
  9    4    -1    1    1    328.911      8.950   72187.7
 10    4    -1    2    1    452.676     12.318   99350.8
 11    4    -1    3    1    452.676     12.318   99350.8
 12    2    -1    8    0    460.116     12.520  100983.9
 13    2    -1    9    0    463.438     12.611  101712.9
 14    2    -1   10    0    463.438     12.611  101712.9
 ...
```

可见，若关注低能态，应纳入五个二重态根和一个四重态根。下面用这些根进行第二次计算，扫描核间距。

```orcainput
! ano-pVDZ VeryTightSCF NoPop Conv MRCI+Q

%casscf nel     5
        norb    5
        nroots  5,1
        mult    2,4
        shiftup 2
        end

%paras R = 0.8,2.5,25
       end

* xyz 0 2
C  0 0 0
H  0 0 {R}
*
```

所得势能面见 {numref}`fig:16`。可以清楚地看到，$^{2}\Sigma$ 与 $^{2}\Delta$ 态在相当接近平衡核间距处交叉。趋近解离渐近线时，$^{4}\Sigma$ 态与 $^{2}\Pi$ 和 $^{2}\Sigma$ 态的能量趋于一致，此时 C-H 解离成处于 $^{3}$P 基态的中性碳原子和处于 $^{2}$S 基态的中性氢原子。此外可以看到，将 `AllSingles` 设为 true（默认值）后，MRCI 模块在默认设置下可给出相当平滑的势能面。

(fig:16)=
```{figure} ../../images/616.*
用 MRCI+Q 方法得到的 CH 若干低能态的势能面。
```

许多情况下，关注的是极小点附近近似呈二次函数形状的区域。此时可以用少数几个点（如 2、3 或 5 个点）进行多项式拟合，以确定重要参数。由于筛选会引入一定的数值噪声，应当考察数值精度以及结果随 $T_\text{sel}$ 的变化情况。下面以 HF 分子为例说明：

```orcainput
! ano-pVDZ VeryTightSCF NoPop Conv MRCI+Q

%paras  R = 0.85,1.1,7
        end

%casscf nel     8
        norb    5
        nroots  1  mult    1 
        shiftup 2.5 shiftdn 2.5 switchstep nr gtol    1e-5
        end

%mrci   tsel 1e-8
        tpre 1e-5
        end

* xyz 0 1
F  0 0 0
H  0 0 {R}
*
```

输出中包含 Morse 势拟合结果：

```orca
Morse-Fit Results:
 Re               =   0.93014 Angstroem
 we               =   4111.2 cm**-1
 wexe             =     79.5 cm**-1
```

可以与相同基组下的 CCSD(T) 结果比较：

```orca
Morse-Fit Results:
 Re               =   0.92246 Angstroem
 we               =   4209.8 cm**-1
 wexe             =     97.6 cm**-1
```

MRCI+Q 与 CCSD(T) 的结果相当一致。

(sec:modelchemistries.mrci.multiref)=
## 多参考体系：臭氧

臭氧分子具有双自由基特征，是经典的多参考体系。下面看能量最高的三个占据分子轨道和最低的未占据分子轨道（再低一个占据轨道的能量约低 6 eV，再高一个虚轨道的能量约高 10 eV）：

(fig:FrontierMO_Ozone)=
:::{subfigure} ABCD
:subcaptions: below
:class-grid: outline

![(a) MO-9](../../images/617.*)
![(b) MO-10](../../images/618.*)
![(c) MO 11(HOMO)](../../images/619.*)
![(d) MO 12(LUMO)](../../images/620.*)

臭氧分子的前线分子轨道。

:::

这些轨道依次为两个能量较高的 $\sigma$ 孤对轨道，以及氧原子 $\pi$ 孤对轨道的对称组合与反对称组合。尤其是 LUMO 的能量较低，因而 (HOMO)$^{2} \to $ (LUMO)$^{2}$ 激发的系数会很大，产生强相关效应。从物理上说，这体现了臭氧显著的双自由基特征，可用 $\uparrow$O-O-O$\downarrow$ 这一结构粗略表示。因此，要正确描述该分子，最小活性空间是包含 HOMO 和 LUMO 的 CAS(2,2)。下面以 RHF、MP2 和 MRACPF 计算为例，考察沿 O–O 键长和 O-O-O 键角两个坐标的二维势能面（实验值分别为 1.2717 Å 和 116.78${^\circ}$）。

```orcainput
! ano-pVDZ VeryTightSCF NoPop MRCI+Q Conv 

%paras R     = 1.20,1.40,21
       Theta = 100,150,21
       end

%casscf nel     2
        norb    2
        mult    1
        nroots  1 
        end

%mrci   tsel    1e-8 
        tpre    1e-5
        end

* int 0 1
O  0 0 0  0   0         0
O  1 0 0 {R}  0         0
O  1 2 0 {R}  {Theta}   0
*
```

由于需要求值 441 次，这项计算略耗时。在所考察的几何构型范围内，RHF 没有找到有意义的极小点。MP2 的结果好得多，已接近预期的极小点，但将 O–O 键长低估了约 0.03 Å。CCSD(T) 给出的键角很准确，但 O–O 键长偏长。实际上，这些计算中最大的双激发振幅约为 0.2（HOMO–LUMO 双激发），表明体系存在近简并问题，即使 CCSD(T) 也难以处理。仅用 CAS(2,2) 已可得到与实验定性一致的结果，进一步使用 MRCI$+$Q 则几乎与实验完全吻合。

比较 CCSD(T) 与 MRCI$+$Q 的势能面可见，前者能量略低，说明它计入了更多电子相关，但对相关效应的描述不够均衡。MRCI 还在 HOMO-LUMO 双激发的基础上产生单激发和双激发，从而形成三激发和四激发。这些激发显然对多参考计算的均衡性很重要。在 MRCI 中，这些激发被显式处理到所有阶；在上述耦合簇方法中，它们仅得到近似处理（将四激发作为同时发生的电子对激发，三激发则用微扰处理）。因此，尽管 CC 理论在电子结构复杂的情况下颇为稳健，它并不适用于真正的多参考问题。

尽管所用基组偏小，这一结果仍相当好。它说明，要得到定性和定量均正确的结果，选用物理上合理的活性空间进行多参考处理可能至关重要，即使活性空间只有 $2 \times 2$ 也是如此。

(fig:2Dpotenergysurface_ozone)=
:::{subfigure} ABCDEF
:subcaptions: below
:class-grid: outline

![(a) RHF](../../images/621.*)
![(b)  CASSCF(2,2)](../../images/622.*)
![(c) MP2](../../images/623.*)
![(d) CCSD(T)](../../images/624.*)
![(e) MRCI+Q](../../images/625.*)
![(f) CCSD(T) 与 MRCI+Q 之差](../../images/626.*)

用不同方法计算的 $ O_3 $ 分子二维势能面。

:::

(sec:modelchemistries.mrci.size)=
## 大小一致性

最后考察各方法的大小一致性误差。为此，我们在单参考水平上计算两个互不作用的 HF 分子，并与单个 HF 分子的能量比较。这应能较为公允地反映各种方法的典型表现（能量单位为 Eh）[^5]：

```orca
E(HF)         E(HF+HF)  |Difference|
  CISD+Q   -100.138 475  -200.273 599     0.00335
  ACPF     -100.137 050  -200.274 010     0.00000
  ACPF2    -100.136 913  -200.273 823     0.00000
  AQCC     -100.135 059  -200.269 792     0.00032
```

结果大致符合预期。CISD+Q 的误差相对较大，ACPF 和 ACPF/2 在这类例子中完全满足大小一致性。理论上不期待 AQCC 具有大小一致性，它在这方面的误差只比 CISD+Q 小约一个数量级。CEPA-0 也具有大小一致性。

(sec:modelchemistries.mrci.mrmp2)=
## 对较大分子高效进行 MR-MP2 计算

非收缩 MR-MP2 方法如今已较少使用。它们的开销远高于内部收缩方法，例如 {ref}`sec:modelchemistries.nevpt2` 所述的 NEVPT2。此外，MR-MP2 容易遇到入侵态，这也是实际应用中的一大障碍。出于历史原因，本节介绍 ORCA 自 2.7.0 版起提供的传统 MR-MP2 方法。该实现避免了 MR-MP2 计算中的完整积分变换，显著节省了时间和内存，因而可以较高的效率开展规模较大的 RI-MR-MP2 计算。不过，程序仍采用非收缩的一阶波函数，因此当参考空间非常大时，计算仍会变得不可行。

例如，考虑二苯乙烯分子绕中央双键的转动：

(fig:stillbene_rotation)=
:::{subfigure} AB
:subcaptions: below
:class-grid: outline

![(a) ](../../images/627.*)
![(b)  ](../../images/628.*)

二苯乙烯绕中央双键的转动。采用 CASSCF(2,2) 参考波函数，并用 MR-MP2 处理电子相关。

:::

该计算的输入如下。基函数超过 500 个，但每一步（CASSCF-MR-MP2）仍可在一小时内完成。与其所基于的 MRCI 方法相比，MR-MP2 所需的双电子积分数较少，程序利用了这一点，因而也适用于较大的分子。这里采用了“JK”拟合基组，使库仑项和动态相关项都能得到足够精确的拟合。本例表明，若参考空间不太大，ORCA 可高效进行 MR-MP2 计算。还有一个细节：计算从二面角 90 度开始，以确保活性空间中包含正确的两个轨道，即中央两个碳原子的 p 轨道；在共平面构型中，正是它们形成 π 键。

```orcainput
#
# Stilbene rotation using MRMP2
#
! def2-TZVP def2/JK RIJCOSX RI-MRMP2

%casscf nel            2
        norb           2
        end

%mrci   maxmemint 2000
        tsel 1e-8
        end


%paras  DIHED = 90,270, 19
        end

* int 0 1
 C     0   0   0   0.000000     0.000     0.000
 C     1   0   0   1.343827     0.000     0.000
 C     2   1   0   1.490606   125.126     0.000
 C     1   2   3   1.489535   125.829   \{DIHED\}
 C     4   1   2   1.400473   118.696   180.000
 C     4   1   2   1.400488   122.999     0.000
 C     6   4   1   1.395945   120.752   180.000
 C     5   4   1   1.394580   121.061   180.000
 C     8   5   4   1.392286   120.004     0.000
 C     3   2   1   1.400587   118.959   180.000
 C     3   2   1   1.401106   122.779     0.000
 C    11   3   2   1.395422   120.840   180.001
 C    12  11   3   1.392546   120.181     0.000
 C    13  12  11   1.392464   119.663     0.000
 H     1   2   3   1.099419   118.266     0.000
 H     2   1   3   1.100264   118.477   179.999
 H     5   4   1   1.102119   119.965     0.000
 H     6   4   1   1.100393   121.065     0.000
 H     7   6   4   1.102835   119.956   180.000
 H     8   5   4   1.102774   119.989   180.000
 H     9   8   5   1.102847   120.145   180.000
 H    10   3   2   1.102271   120.003     0.000
 H    11   3   2   1.100185   121.130     0.000
 H    12  11   3   1.103001   119.889   180.000
 H    13  12  11   1.102704   120.113   180.000
 H    14  13  12   1.102746   119.941   180.000
*
```

(sec:modelchemistries.mrci.soc)=
## 使用 SOC 子模块计算性质

(sec:modelchemistries.mrci.soc.zfs)=
### 零场分裂
```{index} 用 MRCI 计算零场分裂
```

采用 CASSCF、MRCI 或 MRPT 等多参考方法所得的多组态波函数，可以十分准确地计算自旋–轨道耦合（SOC）和自旋–自旋耦合（SSC）对零场分裂（ZFS）的贡献。具体说明见 QDPT 磁性质一节 {ref}`sec:spectroscopyproperties.qdpt_magnetic_properties`。

```orca
# In case that you want to run QDPT-SOC calculation with manually adjusted
# diagonal energies you can copy the following part into the %mrci soc
# block and modify it as needed (energies are given in wavenumbers relative
# to the lowest state).                                  
#                                                                                                    
# NOTE: It is YOUR responsibility to make sure that the CAS-CI state that
#       you may want to dress with these energies correlates properly with
#       the energies printed here. The order of states or even the identity
#       of states may change with and without inclusion of dynamic
#       correlation. In the case that dynamic correlation strongly mixes,
#       different CAS-CI states there may not even be a proper correlation!       
#                                                                                                    
     EDiag[  0]    -149.526236244  # root   0 of block 0                                             
     EDiag[  1]    -149.359818263  # root   1 of block 0                                             
     EDiag[  2]    -149.359818263  # root   2 of block 0                                             
     EDiag[  3]    -149.496737695  # root   0 of block 1                                             
     EDiag[  4]    -149.496737695  # root   1 of block 1                                             
     EDiag[  5]    -149.474844108  # root   2 of block 1                                             
```

若有更准确的跃迁能，可按如下方式在输入文件中给出，以替换上述跃迁能：

```orca
%soc
dosoc true
dossc true
     EDiag[  0]    -149.526236244  # root   0 of block 0
     EDiag[  1]    -149.359818263  # root   1 of block 0
     EDiag[  2]    -149.359818263  # root   2 of block 0
     EDiag[  3]    -149.496737695  # root   0 of block 1
     EDiag[  4]    -149.496737695  # root   1 of block 1
     EDiag[  5]    -149.474844108  # root   2 of block 1
end
```

更准确的对角能量通常能提高 SOC 和 SSC 分裂的计算精度。

(sec:modelchemistries.mrci.soc.lzfs)=
### 局域零场分裂

此子模块也可用于计算各原子中心的局域零场分裂参数。这一方法称为局域完全活性空间组态相互作用（L-CASCI），可将总 ZFS 张量的 SOC 部分分解为各原子的贡献。方法原理及更多细节见原始文献 {cite}`retegan_first-principles_2014`。下面仅列出复现该文二聚体配合物计算所需的步骤。

1\. 首先获取用于组态相互作用（CI）计算的分子轨道。限制性开壳层自旋平均 Hartree-Fock（SAHF）计算可以给出一组合适的轨道。相关输入如下：

```orca
! def2-TZVP

% scf
    hftyp rohf
    rohf_case sahf
    rohf_numop 2
    rohf_nel[1] 9
    rohf_norb[1] 10
    end
```

本例的 Mn(II)Mn(III) 二聚体共有 9 个电子分布在 10 个 d 轨道上。

2\. 接下来，使用程序提供的任一种局域化方案对分子轨道进行局域化。本例使用的 `orca_loc` 输入如下：

```orca
sahf.gbw
sahf.loc
0
200 # first of the 10 d-orbitals
209 # last of the 10 d-orbitals
128
0.000001
0.75
0.65
2
```

3\. 然后，使用 `orca_blockf` 工具对 Fock 矩阵进行分块对角化，将局域化轨道转化为局域正则轨道。

```orca
orca_blockf sahf.gbw sahf.loc 200 204 205 209
```

前两个数字指定局域在第一个中心上的分子轨道编号范围，后两个数字对应第二个中心。

4\. 重新正则化后的轨道存储在 `sahf.loc` 文件中。用这些轨道和以下 MRCI 输入，即可计算 SOC 对 Mn(III) 中心局域 ZFS 的贡献：

```orca
! ZORA-def2-TZVP def2-TZVP/C ZORA
! nomulliken noloewdin
! moread noiter allowrhf
! moread

% mrci
    citype mrci
    tsel 0
    tpre 0
    intmode ritrafo
    solver diis
    soc
        intmode ritrafo
        dosoc true
        end
    newblock 10 *
        nroots 5
        excitations none
        refs
            #  Mn(II)    Mn(III)
            {1 1 1 1 1  1 1 1 1 0}
            {1 1 1 1 1  1 1 1 0 1}
            {1 1 1 1 1  1 1 0 1 1}
            {1 1 1 1 1  1 0 1 1 1}
            {1 1 1 1 1  0 1 1 1 1}
            end
        end
    newblock 8 *
        nroots 45
        excitations none
        refs
            #  Mn(II)    Mn(III)
            {1 1 1 1 1  2 1 1 0 0}
            {1 1 1 1 1  2 1 0 1 0}
            {1 1 1 1 1  2 1 0 0 1}
            {1 1 1 1 1  2 0 1 1 0}
            {1 1 1 1 1  2 0 1 0 1}
            {1 1 1 1 1  2 0 0 1 1}
            {1 1 1 1 1  1 2 1 0 0}
            {1 1 1 1 1  1 2 0 1 0}
            {1 1 1 1 1  1 2 0 0 1}
            {1 1 1 1 1  1 1 2 0 0}
            {1 1 1 1 1  1 1 1 1 0}
            {1 1 1 1 1  1 1 1 0 1}
            {1 1 1 1 1  1 1 0 2 0}
            {1 1 1 1 1  1 1 0 1 1}
            {1 1 1 1 1  1 1 0 0 2}
            {1 1 1 1 1  1 0 2 1 0}
            {1 1 1 1 1  1 0 2 0 1}
            {1 1 1 1 1  1 0 1 2 0}
            {1 1 1 1 1  1 0 1 1 1}
            {1 1 1 1 1  1 0 1 0 2}
            {1 1 1 1 1  1 0 0 2 1}
            {1 1 1 1 1  1 0 0 1 2}
            {1 1 1 1 1  0 2 1 1 0}
            {1 1 1 1 1  0 2 1 0 1}
            {1 1 1 1 1  0 2 0 1 1}
            {1 1 1 1 1  0 1 2 1 0}
            {1 1 1 1 1  0 1 2 0 1}
            {1 1 1 1 1  0 1 1 2 0}
            {1 1 1 1 1  0 1 1 1 1}
            {1 1 1 1 1  0 1 1 0 2}
            {1 1 1 1 1  0 1 0 2 1}
            {1 1 1 1 1  0 1 0 1 2}
            {1 1 1 1 1  0 0 2 1 1}
            {1 1 1 1 1  0 0 1 2 1}
            {1 1 1 1 1  0 0 1 1 2}
            end
        end
    end
```

5\. 计算结束时输出的三个二阶 ZFS 分量（`Second order D-tensor: component 0` 等）均按整个配合物的 *S* 值缩放，在本例中该值为 4.5（9 个电子 $\times$ 0.5）。为得到正确的局域 ZFS，需要按 Mn(III) 的 *S* 值 2 对这三个矩阵重新缩放。注意，三个矩阵的缩放因子不同，对 *S* 的依赖关系也不同：

$\mathbf{D}^{SOC-(0) } \propto \frac{1}{S^2}$

$\mathbf{D}^{SOC-(-1) } \propto \frac{1}{S(2S-1) }$

$\mathbf{D}^{SOC-(+1) } \propto \frac{1}{(S+1)(2S+1) }$

利用这些关系可以算出所需的缩放因子。例如，对于 *SOC*-(0) 分量，缩放关系为：

$\mathbf{D}_{\mathrm{Mn(III) }}^{SOC-(0) } = \frac{4.5^2}{2^2}\cdot\mathbf{D}_{\mathrm{dimer} }^{SOC-(0) } = 5.0625 \cdot \mathbf{D}_{\mathrm{dimer} }^{SOC-(0) }$

最后，用各自的因子缩放其余两个矩阵，将三个矩阵相加，再将所得矩阵对角化。用其本征值求出的 *D* 和 *E* 即为 Mn(III) 中心的局域 ZFS 参数。

(sec:modelchemistries.mrci.soc.excited_state_zfs)=
### 激发多重态的零场分裂

如需计算某个激发多重态的 ZFS，可使用以下设置：

```orca
Lowest eigenvalue of the SOC matrix:    -149.86223277 Eh
Energy stabilization:    -2.54512 cm-1
Eigenvalues:     cm-1         eV      Boltzmann populations at T =  300.000 K
   0:            0.00        0.0000       3.36e-01
   1:            2.37        0.0003       3.32e-01
   2:            2.37        0.0003       3.32e-01
   3:         7757.65        0.9618       2.33e-17
   4:         7757.66        0.9618       2.33e-17
   5:        11913.81        1.4771       5.15e-26
```

```orca
soc
 DTensor true
 IStates 3,4,5
end
```

```orca
*****************************************
 EXCITED STATE ZERO-FIELD SPLITTING:
*****************************************

--------------------------------------------
Computing Excited State D Tensors of
Excited State Multiplet Consisting of States :  3  4  5
--------------------------------------------
          0         4     
          1         5     
          2         0     
          3         1     
          4         0     
          5         2     


--------------------------------------------
           ZERO-FIELD SPLITTING
(2ND ORDER SPIN-ORBIT COUPLING CONTRIBUTION)
--------------------------------------------

D   =   -2.668445  cm-1
E/D =    0.000103


...

--------------------------------------------------------
                  ZERO-FIELD SPLITTING
EFFECTIVE HAMILTONIAN SOC CONTRIBUTION
--------------------------------------------------------

D   =   -2.674495  cm-1
E/D =    0.009610

...
```

(sec:modelchemistries.mrci.soc.gTensor)=
### g 张量
```{index} 用 MRCI 计算g 张量
```

`orca_mrci` 程序提供了用 MRCI 波函数计算 g 张量的选项。对于电子数为奇数的体系，QDPT 过程得到的二重简并本征值对应 Kramers 对。利用这些态，可以构造 Zeeman 哈密顿算符中总自旋算符与总角动量算符的矩阵元。记一个解为 $\Psi$，其 Kramers 伙伴为 $\bar{\Psi}$，并将矩阵元记为

$$\Phi_{11}^{k} =\left\langle\Psi \right|\hat{{L} }_{k} +g_{e} \hat{{S} }_{k}
\left| \Psi \right\rangle,\, \Phi_{12}^{k} =\left\langle\Psi
\right|\hat{{L} }_{k} +g_{e} \hat{{S} }_{k} \left| \bar{\Psi} \right\rangle,\, k=x,y,z
$$ (eqn:229)

则 g 矩阵的元素为：

$$g_{kz} =2\Phi_{11}^{k} ,\, g_{ky} =-2\Im\left({ \Phi_{12}^{k} }
\right) ,\, g_{kx} =2\Re\left({ \Phi_{12}^{k} } \right)$$ (eqn:230)

随后由 g 矩阵构造真正的张量 G：

$$G=gg^{T}
$$ (eqn:231)

将 G 对角化可得正本征值，取其平方根即为 g 矩阵的主值。

$$g_{xx} =\sqrt{ G_{xx} } ,\, g_{yy} =\sqrt{ G_{yy} } ,\, g_{zz} =\sqrt{ G_{zz} }
$$ (eqn:232)

计算 g 张量时，输入文件中的 mrci 块通常可按如下方式编写（此处以 S=3/2 体系为例）：

```orca
%mrci   ewin -4,1000
        citype mrci
        cimode direct2
        intmode fulltrafo
        solver diis
        etol 1e-8
        rtol 1e-8
        tsel 1e-6
        tpre 1e-5
        soc
          PrintLevel 2
          GTensor true      # make g-tensor calculations
          NDoubGTensor 2    # number of Kramers doublets to account
                            # for every pair a separate
                            # calculation is performed
        end
        newblock 4 *
          excitations cisd
          nroots 10
          refs  cas(7,5) end
        end
end
```

第一个 Kramers 对的结果按如下形式输出：

```orca
--------------
KRAMERS PAIR 1
--------------

Matrix elements Re<1|S|1>   -0.072128   0.024511  -2.998843 
Matrix elements Re<1|S|2>   -0.001088   0.000366  -0.002010 
Matrix elements Im<1|S|2>   -0.000354  -0.001037  -0.000173 
Matrix elements Re<1|L|1>   -0.027067   0.009209  -1.123531 
Matrix elements Re<1|L|2>   -0.000031   0.000010  -0.000763 
Matrix elements Im<1|L|2>   -0.000006  -0.000011  -0.000065 

-------------------
ELECTRONIC G-MATRIX
-------------------

g-matrix:
-0.002240     0.000754    -0.005551 
0.000720     0.002100     0.000477 
-0.198556     0.067498    -8.251703 

g-factors:
0.002220     0.002222     8.254370 iso =     2.752937

g-shifts:
-2.000100    -2.000098     6.252051 iso =     0.750618

Eigenvectors:
0.057426     0.998060     0.024055 
0.998327    -0.057244    -0.008177 
0.006784    -0.024484     0.999677
```

在 $L$ 和 $S$ 的矩阵元中，指标 1 和 2 表示互为 Kramers 伙伴的两个态，第一行的三个数分别给出 $x, y, z$ 方向的贡献。

此外，程序还会在有效哈密顿算符框架下计算 g 张量。

```orca
----------------------------------------------
  ELECTRONIC G-MATRIX FROM EFFECTIVE HAMILTONIAN
  ----------------------------------------------

  g-matrix:
  1.978874    -0.000345     0.018908 
  -0.000345     1.977899    -0.006433 
  0.018879    -0.006418     2.763402 

  g-factors:
  1.977789     1.978477     2.763909 iso =     2.240058

  g-shifts:
  -0.024530    -0.023843     0.761590 iso =     0.237739

  Eigenvectors:
  0.288884     0.957062     0.024060 
  0.957364    -0.288770    -0.008181 
  0.000882    -0.025397     0.999677 

  # The g-factors are square roots of the eigenvalues of gT*g
  # Orientations are the eigenvectors of gT*g
```

最后，还可以用态求和形式计算 g 张量 {cite}`neese2003sos-gtensors`，这一选项仅在 MRCI 模块中提供：

```orca
---------------------------------------------------------------------------
  SUM OVER STATES CALCULATION OF THE SPIN HAMILTONIAN (for g and HFC tensors)
  ---------------------------------------------------------------------------


  Ground state index        =     0
  Ground state multiplicity =     4
  Ground state spin density = P[  1]
  State =   1  <0|P|I>=   2  <0|Q|I>=  19
  State =   2  <0|P|I>=   3  <0|Q|I>=  27
  State =   3  <0|P|I>=   4  <0|Q|I>=  34
  State =   4  <0|P|I>=   5  <0|Q|I>=  40
  State =   5  <0|P|I>=   6  <0|Q|I>=  45
  State =   6  <0|P|I>=   7  <0|Q|I>=  49
  State =   7  <0|P|I>=   8  <0|Q|I>=  52
  State =   8  <0|P|I>=   9  <0|Q|I>=  54
  State =   9  <0|P|I>=  10  <0|Q|I>=  55

  Origin for angular momentum        ... ( -0.0006, -0.0010,  0.0021)
  Kinetic Energy                     ... done
  Relativistic mass correction       ... done
  Gauge correction                   ... done
  Angular momentum integrals         ... done
  Reading Spin-Orbit Integrals       ... done
  -----------------------
  MATRIX ELEMENT PRINTING
  -----------------------

  Energy differences (DE=EI-E0) and spin-orbit matrix elements (SO=<I|HSO|0>) are 
  printed in cm**-1. Orbital Zeeman matrix elements (L=<I|L|0>) are printed in au.

  State   DE        LX        LY        LZ          SOX         SOY         SOZ
  1    1349.3     0.0464   -0.0158    1.9264     -23.432       7.965    -974.312
  2   13026.2    -0.6596    0.6888    0.0214     337.028    -351.116     -10.966
  3   13615.1    -0.6961   -0.6514    0.0113     354.225     332.219      -5.736
  4   56686.3    -0.0053    0.0077    0.0971       1.794      -1.696     -36.786
  5   56954.2    -0.0516   -0.0048   -0.0042      28.211       5.821       1.459
  6   56994.0    -0.0418    0.0233   -0.0025      15.185      -2.144       1.145
  7   63371.5    -0.0211    0.0226    0.0078       3.833      -2.948      -2.724
  8   64176.0    -0.0652    0.0032   -0.0002      32.779       6.146       0.063
  9   74309.9    -0.0007    0.0032    0.0380       0.183      -1.058     -13.517

  -------------------
  ELECTRONIC G-MATRIX
  -------------------

  raw-matrix : 
  2.025533    -0.000738     0.021755  
  -0.000738     2.024537    -0.007389  
  0.021755    -0.007389     2.928943  

  g-factors: 
  2.024122     2.025363     2.929527 iso =     2.326338

  g-shifts:
  0.021803     0.023044     0.927208 iso =     0.324018

  Eigenvectors: 
  0.533896    -0.845208     0.024064  
  0.845530     0.533866    -0.008182  
  -0.005932     0.024715     0.999677  


  Euler angles w.r.t. molecular frame (degrees):
  -76.5038       1.4564    -161.2223

  -----------------------------
  CONTRIBUTIONS TO THE G-MATRIX
  -----------------------------

  Term                                g1           g2           g3
  --------------------------------------------------------------------
  Relativistic mass correction:   -0.0008220   -0.0008220   -0.0008220
  Gauge correction            :    0.0000000    0.0000000    0.0000000
  g(OZ/SOC)                   :    0.0226250    0.0238662    0.9280297

  State   1                   :    0.0000000   -0.0000000    0.9279829
  State   2                   :    0.0013767    0.0223913    0.0000000
  State   3                   :    0.0212332    0.0014408    0.0000000
  State   4                   :    0.0000000    0.0000004    0.0000418
  State   5                   :    0.0000074    0.0000099    0.0000001
  State   6                   :    0.0000002    0.0000078    0.0000001
  State   7                   :    0.0000000    0.0000015    0.0000002
  State   8                   :    0.0000076    0.0000144    0.0000000
  State   9                   :    0.0000000    0.0000000    0.0000046
  -----------------------------------------
  Total g-shifts              :    0.0218030    0.0230442    0.9272077


  # The g-factors are square roots of the eigenvalues of gT*g
  # Orientations are the eigenvectors of gT*g
```

注意，在态求和（SOS）形式中，除二阶 SOC 贡献外，还计算与场有关的双线性项，即相对论质量校正和抗磁自旋–轨道项（Gauge）。由此可见，相比二阶 SOC 贡献，这些校正相当小，大多数情况下可以忽略。输出中还会逐一列出各激发态对 g 张量的贡献，便于进一步分析。在上例中，第一个激发态对 $g_z$ 分量有贡献，随后两个激发态分别对 $g_x$ 和 $g_y$ 分量有贡献。

综上，采用 MRCI 或 CASSCF 等基于波函数的方法时，可用以下途径计算 g 张量：

-   在单个 Kramers 双重态内采用 QDPT 方法。这种分析只适用于非整数自旋，尤其适用于 Kramers 双重态彼此充分分离、EPR 谱仅来自其中一个双重态的体系。该双重态在赝自旋 1/2 框架内描述。实践表明，这种分析有助于确定 ZFS 的符号及所研究体系的电子结构。{cite}`maganas2011zfs`

-   采用有效哈密顿算符方法。该分析适用于所有自旋情形，给出体系在分子轴坐标系下的 g 主值，可直接与实验测得的值比较。{cite}`maganas2015zfs`

-   采用态求和形式（SOS）。与上一种方法一样，此分析适用于所有自旋情形，但仅 MRCI 模块支持。

(sec:modelchemistries.mrci.soc.magnet)=
### 磁化强度与磁化率
```{index} 用 MRCI 计算磁性质
```

在 ORCA 的 MRCI 和 CASSCF 模块中，可通过对 QDPT 哈密顿算符关于磁场求导，计算不同场强和温度下的磁化强度及磁化率曲线。对于磁化率，如果指定了非零静磁场，程序将采用两种方式计算：（i）求能量对磁场的二阶导数；（ii）用磁化强度除以磁场强度。第一种方法对应于磁化率的定义，第二种方法则广泛用于从实验数据确定 $\chi*T$ 曲线。静磁场较弱时，两种公式给出的数值趋于一致。

完整的关键词列表如下。

```orca
%mrci
   citype mrci
   newblock 3 *
   excitations none
   refs cas(2,7) end
   end
   soc
     dosoc true
     domagnetization true      # Calculate magnetization (def: false)
     dosusceptibility true     # Calculate susceptiblity (def: false)
     LebedevPrec            5  # Precision of the grid for different field
                               # directions (meaningful values range from 1
                               # (smallest) to 10 (largest))
     nPointsFStep           5  # number of steps for numerical differentiation
                               # (def: 5, meaningful values are 3, 5 7 and 9)
     MAGFieldStep       100.0  # Size of field step for numerical 
                               # differentiation (def: 100 Gauss)
     MAGTemperatureMIN    4.0  # minimum temperature (K) for magnetization
     MAGTemperatureMAX    4.0  # maximum temperature (K) for magnetization
     MAGTemperatureNPoints  1  # number of temperature points for magnetization
     MAGFieldMIN          0.0  # minimum field (Gauss) for magnetization
     MAGFieldMAX      70000.0  # maximum field (Gauss) for magnetization
     MAGNpoints            15  # number of field points for magnetization
     SUSTempMIN           1.0  # minimum temperature (K) for susceptibility
     SUSTempMAX         300.0  # maximum temperature (K) for susceptibility
     SUSNPoints           300  # number of temperature points for susceptibility
     SUSStatFieldMIN      0.0  # minimum static field (Gauss) for susceptibility
     SUSStatFieldMAX      0.0  # maximum static field (Gauss) for susceptibility
     SUSStatFieldNPoints    1  # number of static fields for susceptibility
   end
end
```

在 CASSCF 计算中，同样的关键词应写在 rel 块中（在 MRCI 中则写在 soc 块中）。虽然可用关键词调整积分和格点精度的多个方面，但默认设置通常就能准确描述这两种性质。计算得到的磁化强度与磁化率除写入输出文件外，还分别写入 .sus 和 .mag 文件。

```orca
-------------------------------------------------------------------------------
FIELD DEPENDENT MAGNETIZATION AND MEAN SUSCEPTIBILITY (chi=M/B)
-------------------------------------------------------------------------------
TEMPERATURE (K)   M. FIELD (Gauss)   MAGNETIZATION (B.M.)   chi*T (cm3*K/mol)
-------------------------------------------------------------------------------

4.00               0.00               0.000000                  inf
4.00            5000.00               0.350759             1.567189
4.00           10000.00               0.688804             1.538788
4.00           15000.00               1.003466             1.494496
4.00           20000.00               1.287480             1.438115
4.00           25000.00               1.537346             1.373773
4.00           30000.00               1.752841             1.305282
4.00           35000.00               1.936067             1.235764
4.00           40000.00               2.090450             1.167516
4.00           45000.00               2.219920             1.102067
4.00           50000.00               2.328368             1.040315
4.00           55000.00               2.419335             0.982690
4.00           60000.00               2.495883             0.929301
4.00           65000.00               2.560582             0.880052
4.00           70000.00               2.615538             0.834730
-----------------------------------------------------------
```

```orca
-----------------------------------------------------------
  TEMPERATURE DEPENDENT MAGNETIC SUSCEPTIBILITY
  -----------------------------------------------------------
  STATIC  FIELD    TEMPERATURE       chi*T (cm3*K/mol)
  (Gauss)           (K)          M/B          d2E/dB2
  -----------------------------------------------------------

  0.00       1.00           ----       1.576836
  0.00       2.00           ----       1.576910
  0.00       3.00           ----       1.576951
  0.00       4.00           ----       1.576988
  0.00       5.00           ----       1.577023
  0.00       6.00           ----       1.577057
  0.00       7.00           ----       1.577091
  0.00       8.00           ----       1.577125
  0.00       9.00           ----       1.577159
  0.00      10.00           ----       1.577193
  0.00      11.00           ----       1.577227
  .....
  0.00     300.00           ----       1.586942
 1000.00     1.00       1.570517       1.558042
 1000.00     2.00       1.575324       1.572178
 1000.00     3.00       1.576246       1.574845
 1000.00     4.00       1.576590       1.575802
 1000.00     5.00       1.576768       1.576264
 1000.00     6.00       1.576880       1.576530
 1000.00     7.00       1.576961       1.576704
 1000.00     8.00       1.577026       1.576829
  .....
```

注意，CASSCF 模块还支持在用户指定的非零磁场下计算磁化率张量。MRCI 模块目前尚无此功能。

(sec:modelchemistries.mrci.soc.mcd)=
### 磁圆二色性与吸收光谱
```{index} 用 MRCI 计算MCD
```

ORCA 的 MRCI 模块可计算磁圆二色性（MCD）光谱，以及 SOC 对吸收光谱的影响。Ganyushin 和 Neese {cite}`ganyushin2008` 详细阐述了其理论。该方法直接计算磁能级之间的跃迁能和跃迁概率，具体考察从初态集合 $A$ 跃迁至终态集合 $J$ 时对左旋圆偏振（LCP）和右旋圆偏振（RCP）光子的吸收之差。采用 Fermi 黄金规则和 Franck-Condon 近似，假设跃迁完全由电偶极机制产生，并计入各能级的 Boltzmann 布居，则 MCD 光谱的基本方程可写为（全文均使用原子单位）：

$$\frac{\Delta \varepsilon }{E}=\gamma \sum\limits_{a,j} { \left({N_{a} -N_{j} } \right)\left({ \left|{ \left\langle { \Psi_{a} \left|{m_{\text{LCP} } } \right|\Psi_{j} } \right\rangle} \right|^{2}-\left|{\left\langle { \Psi_{a} \left|{ m_{\text{RCP} } } \right|\Psi_{j} } \right\rangle} \right|^{2} } \right)f\left( E \right)}
$$ (eqn:233)

其中，$a$ 和 $j$ 分别标记实验所探测的初态集合与终态集合中的成员。

$$N_{a} \left({ B,T} \right)=\frac{\exp \left({ -E_{a} /kT}
\right)}{\sum\limits_i { \exp \left({ -E_{i} /kT} \right)} }
$$ (eqn:234)

上式表示能量为 $E_{a}$ 的第 $a$ 个基态子能级的 Boltzmann 布居。$f\left( E \right)$ 表示线形函数，$\gamma$ 汇集了若干常数。电偶极算符为：

$$m_{\text{LCP} } \equiv m_{x} -im_{y}
$$ (eqn:235)

$$m_{\text{RCP} } \equiv m_{x} +im_{y}
$$ (eqn:236)

它们是下式偶极矩算符各分量的线性组合：

$$\vec{{m} }=\sum\limits_N { Z_{N} \vec{{R} }_{N} } -\sum\limits_i { \vec{{r} }_{i} }
$$ (eqn:237)

其中，$N$ 表示对原子核求和，核的位置为 $\vec{{R} }_{N}$，电荷为 $Z_{N}$；$i$ 表示对电子求和，其位置为 $\vec{{r} }_{i}$。对算得的跃迁偶极矩按 Euler 角进行空间取向平均，具体采用在三个角度格点上直接求和的方式：

$$\left({ \frac{\Delta \varepsilon }{E} } \right)_{ev} =\frac{1}{8\pi
^{2} }\int\limits_{\psi =0}^{2\pi } { \int\limits_{\phi =0}^{2\pi }
{\int\limits_{\theta =0}^\pi{ \left({ \frac{\Delta \varepsilon }{E} }
\right)\sin \theta d\theta d\phi d\psi } } } \approx \sum\limits_{\mu \eta
\tau } { \left({ \frac{\Delta \varepsilon }{E} } \right)_{\mu \eta \tau } }
\sin \theta_{\tau }
$$ (eqn:238)

最后以具有指定宽度参数的高斯曲线近似每个跃迁。叠加这些曲线，即得最终计算的 MCD 光谱。

以经典的 \[Fe(CN) $_{6}$\]$^{3-}$ 的 MCD 光谱计算为例，输入文件中的 mrci 块如下。

```orca
%mrci   ewin -4,10000
        citype mrddci2
        intmode ritrafo
        Tsel  1e-6
        Tpre  1e-5
        etol 1e-8
        rtol 1e-8
        cimode direct2
        maxmemint 300
        solver diis
        davidsonopt 0
        nguessmat 150
        MaxIter 50
        LevelShift 0.5
        PrintLevel 3
        soc
        printlevel 3
        Domcd true        # perform the MCD calculation
        NInitStates 24    # number of SOC and SSC state to account
                          # Starts from the lowest state
        NPointsTheta 10   # number of integration point for
        NPointsPhi 10     # Euler angles
        NPointsPsi 10     #
        B 43500           # experimental magnetic field strength
                          # in Gauss
        Temperature 299.0 # experimental temperature (in K)
        end
        newblock 2 *
         nroots 12
         excitations cisd
         refs cas(23,12) end
         end
        end
```

参数 B 与 Temperature 可以成对指定，例如 B $=$ 1000, 2000, 3000...，Temperature $=$ 4, 10, 300...。程序对每组配对参数均计算 MCD 和吸收光谱。对于积分格点上的每个点，程序都会输出 Euler 角、磁场在分子坐标系中的取向以及各能级。

```orca
Psi = 36.000 Phi = 72.000 Theta = 20.000

Bx = 8745.0 By = 12036.5 Bz = 40876.6

Energy levels (cm-1,eV):Boltzmann populations for T = 299.000   K
   0 :         0.000     0.0000         4.53e-01
   1 :         3.943     0.0005         4.45e-01
   2 :       454.228     0.0563         5.09e-02
   3 :       454.745     0.0564         5.08e-02
   4 :      1592.142     0.1974         2.13e-04
   5 :      1595.272     0.1978         2.10e-04
   6 :     25956.363     3.2182         2.59e-55
   7 :     25958.427     3.2184         2.56e-55
   8 :     25985.656     3.2218         2.25e-55
   9 :     25987.277     3.2220         2.23e-55
  10 :     26070.268     3.2323         1.49e-55
  11 :     26071.484     3.2325         1.49e-55
  12 :     31976.645     3.9646         6.78e-68
  13 :     31979.948     3.9650         6.67e-68
  14 :     32018.008     3.9697         5.56e-68
  15 :     32021.074     3.9701         5.48e-68
  16 :     32153.427     3.9865         2.90e-68
  17 :     32157.233     3.9870         2.84e-68
  18 :     42299.325     5.2444         1.81e-89
  19 :     42303.461     5.2450         1.78e-89
  20 :     42346.521     5.2503         1.45e-89
  21 :     42348.023     5.2505         1.44e-89
  22 :     42456.119     5.2639         8.53e-90
  23 :     42456.642     5.2640         8.51e-90
```

接着，ORCA 计算 LCP 和 RCP 跃迁的强度，并输出跃迁能、LCP 与 RCP 跃迁强度之差（记为 C）、两者之和（记为 D），以及 C 与 D 的比值。

```orca
                dE      Na         C          D        C/D
  0 -> 1        3.943 4.53e-01  1.14e-13  8.13e-13   0.00e+00
  0 -> 2      454.228 4.53e-01  5.01e-09  9.90e-09   5.06e-01
  0 -> 3      454.745 4.53e-01 -4.65e-09  7.00e-09  -6.65e-01
  0 -> 4     1592.142 4.53e-01 -8.80e-08  1.02e-07  -8.67e-01
  0 -> 5     1595.272 4.53e-01 -2.29e-08  2.97e-08  -7.71e-01
  0 -> 6    25956.363 4.53e-01  1.22e+01  9.60e+01   1.27e-01
  0 -> 7    25958.427 4.53e-01  3.44e+01  3.52e+01   9.77e-01
  0 -> 8    25985.656 4.53e-01  3.83e+01  1.70e+02   2.25e-01
  0 -> 9    25987.277 4.53e-01 -7.73e+00  6.03e+01  -1.28e-01
  0 ->10    26070.268 4.53e-01 -6.11e+00  2.85e+01  -2.14e-01
  0 ->11    26071.484 4.53e-01  6.17e+00  9.21e+00   6.70e-01
  0 ->12    31976.645 4.53e-01  2.45e+01  6.21e+01   3.95e-01
  0 ->13    31979.948 4.53e-01 -6.58e+01  6.93e+01  -9.50e-01
  0 ->14    32018.008 4.53e-01  3.42e-01  1.07e+02   3.21e-03
  0 ->15    32021.074 4.53e-01 -6.16e+00  3.24e+01  -1.90e-01
  0 ->16    32153.427 4.53e-01 -4.73e+01  1.37e+02  -3.46e-01
  0 ->17    32157.233 4.53e-01 -1.02e+00  5.97e+01  -1.71e-02
  0 ->18    42299.325 4.53e-01  6.47e+00  2.11e+01   3.07e-01
  0 ->19    42303.461 4.53e-01 -2.59e+00  7.61e+00  -3.40e-01
  0 ->20    42346.521 4.53e-01  1.90e+01  8.99e+01   2.11e-01
  0 ->21    42348.023 4.53e-01  3.36e+00  3.55e+00   9.48e-01
  0 ->22    42456.119 4.53e-01  2.52e-01  4.86e-01   5.20e-01
  0 ->23    42456.642 4.53e-01 -2.01e+00  2.91e+00  -6.91e-01
  1 -> 2      450.285 4.45e-01  4.59e-09  6.87e-09   6.69e-01
  1 -> 3      450.802 4.45e-01 -4.96e-09  9.73e-09  -5.09e-01
```

对于每组 Temperature 和 B 参数，所有 C、D 值还会分别写入文本文件 input.1.mcd、input.2.mcd 等。这些文件包含每个跃迁的能量及 C、D 值。`orca_mapspc` 读取这些原始跃迁数据并生成谱线。有关 `orca_mapspc` 的主要参数，见第 7.18.1 节。本例中，使用 `orca_mapspc` 计算 MCD 光谱的典型命令如下：

```orca
orca_mapspc input.1.mcd MCD -x020000 -x150000 -w2000
```

这里将光谱生成范围设为 20000 cm$^{-1}$ 至 50000 cm$^{-1}$，线形宽度参数设为 2000 cm$^{-1}$。

为了更好地拟合实验谱，常常需要为不同的谱峰指定不同的线宽。`orca_mapspc` 可以从名为 input.1.mcd.inp 的纯文本文件读取线形参数。文件应按以下格式列出各能量区间（单位为 cm$^{-1}$）及该区间对应的线形参数：

```orca
20000 35000 1000
35000 40000 2000
40000 50000 1000
```

无须在执行命令中指定此文件，`orca_mapspc` 会自动检查它是否存在：

```orca
orca_mapspc input.1.mcd MCD -x020000 -x150000
Mode is MCD
Number of peaks            ... 276001
Start wavenumber [cm-1]    ...  20000.0
Stop wavenumber [cm-1]     ...  50000.0
Line width parameters are taken from the file:input.1.mcd.inp
Number of points           ... 1024
```

最后，`orca_mapspc` 生成文本文件 input.1.mcd.dat，其中有七列数字：前四列依次为跃迁能、MCD 跃迁强度（MCD 谱）、吸收跃迁强度（吸收谱）以及 MCD 强度与吸收强度之比，最后三列为相应跃迁的棒谱数据。

```orca
Energy      C         D         C/D       C        D       E/D
24310.8   0.6673    980.2678   0.0006   0.0000   0.0000   0.0000
24340.1   0.8471   1174.3637   0.0007  -0.0001   0.0129  -0.0112
24369.5   1.0664   1408.5788   0.0007   0.0001   0.0281   0.0033
24398.8   1.3325   1690.5275   0.0007   0.0000   0.0000   0.0000
24428.1   1.6542   2029.0152   0.0008   0.0000   0.0000   0.0000
24457.4   2.0416   2434.1699   0.0008   0.0000   0.0332   0.0003
```

现在即可用合适的绘图程序（例如 Origin）绘制 MCD 谱和吸收谱。

(fig:713)=
```{figure} ../../images/713.*
[Fe(CN) $_6$]$^{3-}$ 的计算 MCD 谱和吸收谱（虚线）与实验谱（实线）的比较。
```

(sec:modelchemistries.mrci.soc.magField)=
### 加入磁场

在 QDPT 过程中计入 Zeeman 项，即可得到外磁场下磁能级的分裂。该计算的开关和磁场强度均在 mrci 块的 soc 子块中设置。将 `MagneticField_PrintLevel` 设为大于 0 的值，还可以输出波函数的分解结果，此时用阈值 `TPrint` 略去较小的贡献：

```orca
%mrci
  soc
    DoSOC true          #
    DoSSC true          #
    MagneticField true  # default false
    B 1,10,100,1000     # Strengh of the magnetic field in Gauss.
                        # 4000 is the default value
    
    # Optional printing of the wave function for each
    # magnetic field settings
    MagneticField_PrintLevel 0 # default (disabled)
    TPrint                    1e-3 
  end
end
```

输出中包含三组磁能级分裂数据，分别对应磁场平行于 x、y 和 z 轴的情形：

```orca
End B (Gauss)  Energy levels (cm-1) and populations for B || x

     1.0   -0.030   0.333   0.012   0.333   0.018   0.333
    10.0   -0.030   0.333   0.012   0.333   0.018   0.333
   100.0   -0.031   0.333   0.012   0.333   0.020   0.333
  1000.0   -0.102   0.333   0.012   0.333   0.091   0.333

B (Gauss)  Energy levels (cm-1) and populations for B || y

     1.0   -0.030   0.333   0.012   0.333   0.018   0.333
    10.0   -0.030   0.333   0.012   0.333   0.018   0.333
   100.0   -0.032   0.333   0.014   0.333   0.018   0.333
  1000.0   -0.105   0.334   0.018   0.333   0.087   0.333

B (Gauss)  Energy levels (cm-1) and populations for B || z

     1.0   -0.030   0.333   0.012   0.333   0.018   0.333
    10.0   -0.030   0.333   0.011   0.333   0.018   0.333
   100.0   -0.030   0.333   0.005   0.333   0.025   0.333
  1000.0   -0.079   0.333  -0.030   0.333   0.108   0.333
```

每行的第一个数是磁场强度（单位为高斯），随后每对数字分别给出磁能级的能量（单位为 cm$^{-1}$）及其占据数。可直接使用合适的绘图程序将此表绘成图。

(sec:modelchemistries.mrci.soc.picturechange)=
### Douglas-Kroll-Hess 自旋–轨道耦合算符和 Zeeman 算符的相对论表象变换
```{index} 用 MRCI 计算绘景变换效应
```

在 ORCA 中，对 SOC 算符的 DKH 校正是通过校正自旋–轨道平均场（SOMF）算符的单电子部分实现的。DKH 变换做到二阶，本实现不变换双电子部分。不过，求取 SOMF 矩阵元所用的电子密度来自标量相对论计算。是否计入 DKH 校正由 rel 块中的 picturechange 关键词控制：

```orca
%rel method DKH              # relativistic method
     picturechange 2         # include the DKH correction to SOC
     end
```

“picturechange”可设为 0、1 或 2，分别表示不作表象变换，或对 SOC 算符作一阶或二阶 DKH 变换。

当“picturechange”为 1 或 2 时，还会对 Zeeman 算符施加一阶 DKH 校正。对于含第三周期或更重原子的分子，这一校正对所算 g 张量有明显影响。

(sec:modelchemistries.mrci.soc.x-ray.spectroscopy)=
### X 射线光谱
```{index} 用 MRCI 计算X 射线光谱
```

与 {ref}`sec:casscf.CoreExitedStates.detailed` 中介绍的 CASCI/NEVPT2 计算流程类似，从 ORCA 4.2 起，MRCI 模块可以计算芯激发光谱，包括 X 射线吸收（XAS）谱和共振非弹性 X 射线散射（RIXS）谱。

在 MRCI 模块中计算 XAS/RIXS 谱的策略与前述 CASCI/NEVPT2 流程 {ref}`sec:casscf.CoreExitedStates.detailed` 类似。原则上，XAS/RIXS 光谱计算分两步：

-   第一步，在态平均 CASSCF（SA-CASSCF）框架内优化价活性空间的轨道，例如将 6 至 15 eV 范围内的价激发态纳入态平均。

-   第二步，将相关芯轨道旋转到活性空间中，使用前一步优化的轨道组，用芯单激发电子组态充满相应激发空间，求解 MRCI 问题。

-   还应将芯轨道列入 XASMOs 的定义中。这一关键词有两个用途。首先，它可以有效减少生成的组态态函数（CSF）数目，只保留含有所指定芯轨道贡献的 CSF。其次，在 RIXS 和 XES（见下文）计算中，指定的 XASMOs 用于定义中间态或芯电离态。

下面给出 Fe(Cl) $_4$ 的代表性输入：

-   第一步，对 5 个五重态和 15 个三重态进行 SA-CASSCF 计算（FeIICl4.casscf.inp）。

```orcainput
!cc-PWCVTZ-DK cc-pVTZ/C RIJCOSX SARC/J TightSCF DKH2

%rel
  FiniteNuc true
end

%basis
  newgto Cl "cc-pVTZ-DK" end
  newauxgto Cl "cc-pVTZ/C" end
end

%method FrozenCore FC_NONE
end

%casscf nel   6
  norb   5
  mult   5,3
  nroots 5,15
  switchstep nr
end

* xyz -2 5
Fe  -17.84299991694815     -0.53096694321123      6.09104775508499
Cl  -19.84288422845700      0.31089495619796      7.04101319789001
Cl  -17.84298666758073      0.11868125024595      3.81067954087770
Cl  -17.84301352218429     -2.87052442818457      6.45826391412877
Cl  -15.84311566482982      0.31091516495189      7.04099559201853
*
```

-   第二步，将芯轨道旋转到活性空间中，用所有涉及芯轨道单激发的五重态和三重态充满相应激发空间，求解 MRCI 问题（FeIICl4-mrci.inp）。

```orca
!MORead CC-PWCVTZ-DK cc-pVTZ/C  RIJCOSX SARC/J TightSCF DKH2 

%moinp "FeIICl4-casscf.gbw"

%rel
  FiniteNuc true
end

%method FrozenCore FC_NONE
end

%scf
  rotate { 6,42,90} { 7,43,90} { 8,44,90}  end
end

%basis
  newgto Cl "cc-pVTZ-DK" end
  newauxgto Cl "cc-pVTZ/C" end
end


%casscf
  nel    12
  norb   8
  mult   5,3
  nroots 34,195
  maxiter 1
  switchstep nr
end


%mrci
  CIType MRCI
  intmode fulltrafo
  XASMOs 42, 43, 44
  newblock 5 *
  nroots 34
  excitations cisd
  refs CAS(12,8)
  end
  end
  newblock 3 *
  nroots 195
  excitations cisd
  refs CAS(12,8)
  end
  end
  maxiter 100
  soc
  printlevel 3
  dosoc true
  end
end


* xyz -2 5
Fe  -17.84299991694815     -0.53096694321123      6.09104775508499
Cl  -19.84288422845700      0.31089495619796      7.04101319789001
Cl  -17.84298666758073      0.11868125024595      3.81067954087770
Cl  -17.84301352218429     -2.87052442818457      6.45826391412877
Cl  -15.84311566482982      0.31091516495189      7.04099559201853
*
```

同样，多参考运动方程耦合簇方法 MR-EOM-CC（见下一节）也可用于计算 X 射线光谱。更多信息见文献 {cite}`2019xasmrcimreom`。

如 ROCIS 相应章节所详述，可用以下关键词请求计算 RIXS 谱：

```orca
RIXS    true    # Request RIXS calculation (NoSOC)   
RIXSSOC true    # Request RIXS calculation (with SOC)   
Elastic true    # Request RIXS calculation (Elastic)
```

生成光谱的处理与分析方法见 {ref}`sec:spectroscopyproperties.rocis.rixs`。

与 TDDFT（{ref}`sec:spectroscopyproperties.tddft`）、ROCIS（{ref}`sec:spectroscopyproperties.excitedstates.rocis`）和 CASSCF（{ref}`sec:casscf.CoreExitedStates.detailed`）类似，可使用 [OPS 工具](#sec:spectroscopyproperties.ops)对算得的跃迁密度作超出偶极近似的处理，即使计入 SOC 也可如此。具体有两种方式：

1.  进行多极展开；
2.  计算完整的半经典跃迁矩。

可用以下命令输出整套光谱表：

```orca
%mrci
 DoDipoleLength        true
 DoDipoleVelocity      true
 DecomposeFosc         true
 DoFullSemiclassical   true
end
```

更多细节见 TDDFT（{ref}`sec:spectroscopyproperties.tddft`）、ROCIS（{ref}`sec:spectroscopyproperties.excitedstates.rocis`）和 CASSCF（{ref}`sec:casscf.CoreExitedStates.detailed`）各节。

从 ORCA 4.2 起，此前报道的 RASCI-XES 流程 {cite}`2014xesrasci` 可完全在 ORCA 的模块内执行，用于计算 K$_\beta$ 主线 X 射线发射谱（XES）。ORCA 5.0 的 CASSCF 模块中也有类似的 CASCI-XES 流程（{ref}`sec:casscf.CoreExitedStates.detailed`）。

-   第一步与上面及 CASCI/NEVPT2 的做法相同，先在 SA-CASSCF 框架内优化价活性空间轨道。例如，对于 N 电子体系，可纳入 6 至 15 eV 范围内的价激发态。

-   第二步，将金属的 1s 和 3p 轨道旋转到活性空间，并在 XASMOs 列表中指定 1s 分子轨道。

-   对 N-1 电子体系，在 RASCI 框架下计算由 3p 到 1s 的电子跃迁主导的所有态的 XES 谱。指定 XESSOC 关键词，即可在计算中计入 SOC。

以下给出 Fe(Cl) $_6$ 的一组代表性输入。

如文献 {cite}`2014xesrasci` 所述，首先在 CAS(5,5) 中，用一个六重态、24 个四重态和 75 个二重态充满相应激发空间，并以 SA-CASSCF 方式进行优化。

```orcainput
X2c x2c-TZVPall x2c/J  def2-TZVP/C


%scf
  MaxDisk 40000
end

%casscf
  nel 5
  norb 5
  mult 6,4,2
  nroots 1,24,75
  shiftup 0.5
  shiftdn 0.5
  trafostep RI
  maxiter 150
end

*xyz -3  6 
Fe      0.0000       0.0000     0.000000
Cl      2.478        0.0000     0.000
Cl     -2.478        0.0000     0.000
Cl      0.000005     2.478      0.00000
Cl      0.000005    -2.478     -0.0000
Cl     -0.000       -0.000      2.478
Cl      0.000       -0.0000    -2.478
*
```

随后，将以 Fe 为中心的 1s 和 3p 分子轨道旋转到活性空间中，对 \[Fe(Cl) $_6$\]$^+$ 体系的 4 个七重态和 81 个五重态计算 XES 谱。

```orca
! X2c x2c-TZVPall x2c/J  def2-TZVP/C MORead AllowRHF
! NormalPrint
! NoLoewdin NoMulliken


%moinp "fecl6_casscf.gbw"


%scf
  MaxDisk 40000
end


%scf
  #Rotate the 1s and 3p orbitals below the SOMOs by using the rotate option
  rotate {0,59,90} {36,60,90} {37,61,90} {38,62,90} end
end

%casscf
  nel 5
  norb 5
  mult 6,4
  nroots 1,24
  shiftup 0.5
  shiftdn 0.5
  trafostep exact
  maxiter 1
end


%mrci citype mrci
 UseIVOs false
 Etol 1e-8
 IntMode fulltrafo
 PrintLevel 3
 newblock 7 *
  excitations none
  nroots 4
  refs ras(12:4 1/5/0 0) end
 end
 newblock 5 *
  excitations none
  nroots 81
  refs ras(12:4 1/5/0 0) end
 end
 XASMOS 59
 soc
  dosoc true
  xessoc true
 end
end


*xyz -2  7 
Fe      0.0000       0.0000     0.000000
Cl      2.478        0.0000     0.000
Cl     -2.478        0.0000     0.000
Cl      0.000005     2.478      0.00000
Cl      0.000005    -2.478     -0.0000
Cl     -0.000       -0.000     2.478
Cl      0.000       -0.0000    -2.478
*
```

由此得到 X 射线发射谱，其中强度根据跃迁电偶极矩计算：

```orca
--------------------------------------------------------------------------------------------------------
      SOC CORRECTED   EMISSION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS    
--------------------------------------------------------------------------------------------------------
      Transition         Energy     Energy  Wavelength fosc(D2)      D2       |DX|      |DY|      |DZ|  
                          (eV)      (cm-1)    (nm)                 (au**2)    (au)      (au)      (au)  
--------------------------------------------------------------------------------------------------------
 426-7.0A  -> 420-5.0A   7083.210737 57129953.4     0.2   0.000000203   0.00000   0.00002   0.00002   0.00002
 427-7.0A  -> 420-5.0A   7083.210737 57129953.4     0.2   0.000003409   0.00000   0.00003   0.00014   0.00000
 426-7.0A  -> 419-5.0A   7083.210739 57129953.4     0.2   0.000000626   0.00000   0.00004   0.00004   0.00002
 427-7.0A  -> 419-5.0A   7083.210739 57129953.4     0.2   0.000000169   0.00000   0.00000   0.00001   0.00003
 426-7.0A  -> 418-5.0A   7083.210756 57129953.5     0.2   0.000000867   0.00000   0.00003   0.00006   0.00002
 427-7.0A  -> 418-5.0A   7083.210756 57129953.5     0.2   0.000000228   0.00000   0.00000   0.00000   0.00004
 426-7.0A  -> 417-5.0A   7083.210911 57129954.8     0.2   0.000000824   0.00000   0.00001   0.00003   0.00006
 427-7.0A  -> 417-5.0A   7083.210911 57129954.8     0.2   0.000001296   0.00000   0.00008   0.00004   0.00000
 426-7.0A  -> 416-5.0A   7083.211098 57129956.3     0.2   0.000000159   0.00000   0.00000   0.00002   0.00002
  ...
 428-5.0A  ->  0-5.0A   7159.092436 57741980.6     0.2   0.000000000   0.00000   0.00000   0.00000   0.00000
 430-5.0A  ->  0-5.0A   7159.092436 57741980.6     0.2   0.000000000   0.00000   0.00000   0.00000   0.00000
 429-5.0A  ->  0-5.0A   7159.092436 57741980.6     0.2   0.000000000   0.00000   0.00000   0.00000   0.00000
 431-5.0A  ->  0-5.0A   7159.092436 57741980.6     0.2   0.000000000   0.00000   0.00000   0.00000   0.00000
 432-5.0A  ->  0-5.0A   7159.092436 57741980.6     0.2   0.000000000   0.00000   0.00000   0.00000   0.00000
--------------------------------------------------------------------------------------------------------
```

使用 `orca_mapspc` 处理上述输出文件，即可将所得 XES 谱可视化：

```orca
orca_mapspc fecl6_xes.out XESSOC -x07000 -x17200 -w4.0 -eV -n10000
```
:::{note}
一般不建议使用 mrci 模块计算 RASCI XES 谱。

- 实际上，$K_{\alpha}$：$\mathrm{Fe}\ 2p \rightarrow \mathrm{Fe}\ 1s$ 和 $K_{\alpha}$：$\mathrm{Fe}\ 2p \rightarrow \mathrm{Fe}\ 1s$（主线 XES）光谱计算需要极多的态，还需生成大量相对论跃迁密度，给 mrci 模块带来很大的计算负担。

- 更直接且计算效率更高的方案是通过 %casscf 模块使用 RASCI XES 流程，详见 {ref}`sec:modelchemistries.casscf.XES`。原则上，该流程适用于计算以下各类 X 射线发射谱：
- $K_{\alpha}$：$\mathrm{Fe}\ 2p \rightarrow \mathrm{Fe}\ 1s$
- $K_{\beta_{1,3}}$：$\mathrm{Fe}\ 3p \rightarrow \mathrm{Fe}\ 1s$（主线 XES）
- $K_{\beta_{2,5}}$ / $K_{\beta'}$：$(\mathrm{Cl}\ 2p + \mathrm{Fe}\ 3d) \rightarrow \mathrm{Fe}\ 1s$（价层至芯层发射谱，VtC-XES）

也适用于相应的共振 XES（RIXS）谱。

- 此外，在各自的适用范围内，还可以采用静态基态 DFT（SGS-DFT，见 {ref}`sec:spectroscopyproperties.xes`）以及 ROCIS 系列方法（见 {ref}`sec:spectroscopyproperties.rocis.rixs`）计算 XES 和 RIXS 谱。
- 文献 {cite}`MatheNatRevChem2025` 综述了 X 射线光谱实验，以及如何以现代计算光谱学方法研究这些实验。
:::

因此，处理上述光谱后即可得到与 {numref}`fig:FeCl6_RASCI_K_beta_XES` 所示相同的谱图。

(sec:modelchemistries.mrci.keywords)=
## 关键词
```{index} MRCI 关键词
```

:::{caution}
MRCI 程序现已属于遗留程序。
:::

MRCI 模块的简式输入关键词列于 {numref}`tab:modelchemistries.mrci.keywords.simple`。使用这些关键词时，参考空间、根数等所有信息均取自先前运行的 CASSCF 模块。此类计算通常采用逐个筛选，相当耗时。这些方法有许多标志可供设置和调整，使用时通常需要具备专业经验。定义逐个筛选过程的变量为 `Tsel`、`Tpre` 和 `Tnat`。上述所有方法都可通过 `RI-<Method>` 等关键词使用 RI 积分，但由于积分是按需逐个生成的，计算反而更加耗时。不使用 RI 时，CI 中所能包含的轨道数大致限于 200–300 个。下文还给出了一份较为完整的 `%mrci` 块关键词列表及其含义。

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:modelchemistries.mrci.keywords.simple)=
:::{flat-table} MRCI 模块的简式输入关键词。
:header-rows: 1
:class: footnotesize
* - 关键词
  - 说明
* - `MRCI`
  - 启动包含单激发和双激发的多参考组态相互作用计算
* - `MRCI+Q`
  - 同上，并对非连通四激发施加多参考 Davidson 校正
* - `MRACPF`
  - 平均耦合对泛函
* - `MRAQCC`
  - 平均二次耦合簇
* - `MRDDCI1`
  - 具有一个自由度的专用于能量差的 CI
* - `MRDDCI2`
  - 同上，具有两个自由度
* - `MRDDCI3`
  - 同上，具有三个自由度
* - `MRDDCI<n>+Q`
  - 带 Davidson 校正的 MRDDCI（`n` = 1--3）
* - `SORCI`
  - 面向光谱的 CI
:::
:::{raw} latex
\endgroup
:::


```orca
%mrci
       # -----------------------------------------------------------
       # Orbital selection
       # NOTE: The orbitals are used as supplied. Thus, the ORDER of
       # orbitals is critical. Say you have
       #   nact    electrons in the active space
       #   nint    electrons in the internal space
       #   nfrozen electrons
       # * The first nfrozen/2 orbitals will not be included in the CI
       # * The next nint/2 orbitals will be doubly occupied in all
       #   references
       # * the nact electrons are distributed over the,say, mact
       #   orbitals according to the active space definitions.
       # The remaining orbitals are external.
       # IT IS YOUR RESPONSIBILITY THAT THE ORBITAL ORDERING MAKES
       # SENSE!
       # A sensible two-step procedure is:
       #  * generate some orbitals and LOOK AT THEM. Decide which ones
       #    to include in the CI.
       #  * re-read these orbitals with ! MORead NoIter. Perhaps use
       #    the "rotate" feature to reorder the MOs
       #    Then jump right into the CI which is defined in this se-
       #    cond job
       #
       # NOTE: the MRCI module respects the %method FrozenCore settings
       # -----------------------------------------------------------
       Loc  0,0,0
           # Localize orbitals in the internal (first flag), active
           # (second flag) and external space (third flag).
       UseIVOs  false
           # Use improved virtual orbitals in the CI
       # orbital energy window for the frozencore option FC_EWIN
       EWIN -40,1000 
       # alternative MO definition 
       MORanges  First_internal, Last_Internal, First_active, Last_Active, First-Virtual,Last_virtual
       XASMOs  x1,x2,x3,...   # List of XAS donor MOs (see above)
      
       # ---------------------------------
       # Method selection
       # ---------------------------------
       CIType   MRCI      # Multireference CI (default)
                MRDDCI1   # Difference dedicated CI 1-degree of freedom
                MRDDCI2   # Difference dedicated CI 2-degrees of freedom
                MRDDCI3   # Difference dedicated CI 3-degrees of freedom
                MRACPF    # Average coupled-pair functional
                MRACPF2   # Modified version of ACPF
                MRACPF2a  # A slightly modified version of ACPF-2a
                MRAQCC    # Average quadratic coupled-cluster
                MRCEPA_R  # Multireference CEPA due to Ruttink
                MRCEPA_0  # CEPA-0 approximation
                SORCI     # Spectroscopy oriented CI
                SORCP     # Spectroscopy oriented couplet pair approx.
                MRMP2     # Multireference Moeller-Plesset at second order
                MRMP3     # Multireference Moeller-Plesset at third order
                MRMP4     # Multireference Moeller-Plesset at fourth order
                          # but keeping only singles and doubles relative to
                          # the reference configurations.

       # ---------------------------------
       # Selection thresholds
       # ---------------------------------
       Tsel    1e-6   # Selection threshold for inclusion in the CI based
                      # 2nd order MP perturbation theory <0|H|I>/DE(MP)
       Tpre    1e-4   # Selection of configurations in the reference space
                      # after the initial diagonalization of the reference
                      # space only configurations with a weight large>Tpre
                      # to any root are included
       AllSingles   false
                      # include ALL SINGLES in the CI. Default is now TRUE!!!

       # perturbative estimate of the effect of the rejected configurations
       EunselOpt  0   # no correction
                  1   # based on the overlap with the 0th order wavefunction
                  2   # calculation with the relaxed reference space
                      # coefficients. This is the most accurate and only
                      # slightly more expensive

       # For CIType=MRCI,MRDDCI and SORCI the approximate correction for
       # higher excitations
       DavidsonOpt  Davidson1  # default
                    Davidson2  # modified version
                    Siegbahn   # Siegbahn's approximation
                    Pople      # Pople's approximation

       # For MRACPF,MRACPF2,MRAQCC and SORCP
       NelCorr      0
          # Number of electrons used for computing the average coupled-
          # pair correction.
          # =0 : set equal to ALL electrons in the CI
          # =-1: set equal to all ACTIVE SPACE electrons
          # =-2: set equal to ACTIVE SPACE electrons IF inactive doubles
          #      are excluded (as in MRDDCI)
          # >0 : set equal to user defined input value
       LinearResponse false
          # Use ground state correlation energy to compute the shift for
          # higher roots (not recommended)

       # ---------------------------------
       # Natural Orbital Iterations
       # ---------------------------------
       NatOrbIters    0 # default
          # number of average natural orbital iterations
       Tnat        1e-4
          # cutoff of natural orbitals. NOs with an occupation number less
          # then Tnat will not be included in the next iteration
          # Also, orbitals with occupation number closer than Tnat to 2.0
          # will be frozen in the next iteration
       Tnat2       -1
          # if chosen >0 then Tnat2 is the threshold for freezing the
          # almost doubly occupied orbitals. Otherwise it is set equal
          # to Tnat

       # ----------------------------------
       # Additional flags and algorithmic
       # details
       # ----------------------------------
       PrintLevel   2  # default. Values between 1 and 4 are possible

       DoDDCIMP2  false
          # for DDCI calculations: if set to true the program computes
          # a MP2 like correction for the effect of inactive double
          # excitations which are not explicitly included in the CI. This
          # is necessary if you compare molecules at different geometries
          # or compute potential energy surfaces.
       # ----------------------------------
       # The SORCP model
       # ----------------------------------
       CIType_in  # First step CIType
       CIType_fi  # Second step CIType
       Exc_in     # First step excitation scheme
       Exc_fi     # Second step excitation scheme
       Tsel_in    # First step Tsel
       Tsel_fi    # Second step Tsel
       Tpre_in    # First step Tsel
       Tpre_fi    # Second step Tpre

         # Thus, the SORCI model corresponds to CIType=SORCP with
         # CIType_in MRCI  CIType_fi MRCI
         # Exc_in    DDCI2 Cexc_fi   DDCI3
         # Tsel_in   1e-5  Tsel_fi   1e-5
         # Tpre_in   1e-2  Tpre_fi   1e-2

       # ----------------------------------
       # Multirerence perturbation theory
       # ----------------------------------
       MRPT_b  0.02   # Intruder state avoidance PT after Hirao (default 0.0)
                      # with this flag individual intruders are shifted away to
                      # to some extent from the reference space
       MRPT_shift 0.3 # Level shift introduced by Roos which shifts the entire
                      # excited manifold away in order to avoid intruder states.
                      # A correction is applied afterwards but results do depend
                      # on this (arbitrary) value to some extent.
       H0Opt  projected  # use an off-diagonal definition of H0
              Diagonal   # use a diagonal definition of H0 (much faster but maybe
                         # a little less reliable
       Partitioning MP   # Moeller plesset partitioning
                    EN   # Epstein-Nesbet partitioning (not recommended)
                    RE   # Fink's partitioning 
       Fopt  Standard    # Standard definition of MR Fock operators
             G3          # uses Anderson's g3 correction also used in CASPT2
       UsePartialTrafo   true/false    # speedups MRMP2

       #---------------------------------------
       # restrict reference configurations
       #---------------------------------------
       RejectInvalidRefs true # by default reference CSFs are restricted
                              # to target spin and spatial symmetry

       # ======================================
       # Definitions of blocks of the CI Matrix
       # ======================================
       NewBlock 2 *    # generate a Block with doublet(=2) multiplicity
         Nroots  1     # number of roots to be generated
         Excitations cis   # CI with single excitations
                     cid   # CI with double excitations
                     cisd  # CI with single and double excitations
                     ddci1 # DDCI list with one degree of freedom
                     ddci2 # DDCI list with two degrees of freedom
                     ddci3 # DDCI list with three degrees of freedom
         Flags[_class_] 0 or 1
                  # Turn excitation classes on or off individually
                  # ``s'' stands for any SOMO, ``i'',``j'' for internal orbitals
                  #  and ``a'',``b'' for external orbitals
                  #  Singles _class_ = ss, sa, is, ia
                  #  Doubles _class_ = ijss, ijsa, ijab,
                  #                    isss, issa, isab,
                  #                    ssss, sssa, ssab
                  # ``Flags'' takes priority over ``Excitations''. In fact 
                  # ``Excitations'' does nothing but to set ``Flags''. So, 
                  # you can use ``Excitations'' to provide initial values 
                  # for ``Flags'' and then modify them with subsequent
		  # ``Flags'' assignments
         refs
               #
               # First choice - complete active space
               #
               CAS(nel,norb)  # CAS-CI reference with nel electrons in
                              # Norb orbitals
               #
               # Second choice - restricted active space
               #
               RAS(nel: m1 h/ m2 / m3 p)
                              # RAS-reference with nel electrons
                     # m1= number orbitals in RAS-1
                     # h = max. number of holes in RAS-1
                     # m2= number of orbitals in RAS-2 (any number of
                     #     electrons or holes)
                     # m3= number of orbitals in RAS-3
                     # p = max. number of particles in RAS-3
               #
               # Third choice - individually defined configurations
               #
                \{ 2 0 1 0\}
                \{ 1 1 1 0\}
                  etc.
              # define as many configurations as you want. Doubly occupied MOs
              # singly occupied MOs and empty MOs. Important notes:
              #  a) the number of electrons must be the same in all references
              #  b) the number of orbitals is determined from the number of
              #     definitions. Thus, in the example above we have three active
              #     electrons and four active orbitals despite the fact that the
              #     highest orbital is not occupied in any reference.
              #  The program determines the internal, active and external spaces
              #  automatically from the number of active electrons and orbitals
               end
         end
         # there can be as many blocks as you want!!!

       # ----------------------------------
       # Density matrix generation flags
       #  First Key= State densities <I|D|I>
       #     =0: none
       #     =1: Ground state only (lowest root of all blocks; Electron only)
       #     =2: Ground state only (Electron and spin density)
       #     =3: Lowest root from each block (Electron density)
       #     =4: Lowest root from each block (Electron and spin density)
       #     =5: All states (Electron density)
       #     =6: All states (Electron and spin density)
       #  Second Key= Transition densities <I|D|J>
       #     needed for all transition intensities, g-tensor etc
       #     =0: none
       #     =1: from the ground state into all excited states (el)
       #     =2: from the ground state into all excited states (el+spin)
       #     =3: from all lowest states into all excited states (el)
       #     =4: from all lowest states into all excited states (el+spin)
       #     =5: all state pairs (el)
       #     =6: all state pairs (el+spin)
       # Note that for perturbation theory the density is computed as
       # an expectation value over the first (second) order wavefunction.
       # which is renormalized for this purpose
       # ----------------------------------
       Densities 1,1
       
       # ----------------------------------
       # Complete printing of the wavefunction 
       # ----------------------------------
       PrintWF    1      # CFG based printing (default)
                  det    # Determinant based wavefunction printing
       TPrintWF   3e-3   # Threshold for the printing of the CFGs/Dets

       # ----------------------------------
       # Algorithm for the solver
       # ----------------------------------
       Solver   Diag   # Davidson like solver
                DIIS   # DIIS like solver
         # both solvers have their pros and cons. The DIIS may converge
         # better or use less time since it only recomputes the vectors that
         # have not yet converged; The DIIS may be less sensitive to root
	 # flipping effects but occasionally it converges poorly and states
	 # of the same symmetry are occasionally a little problematic
         # For perturbation theory DIIS is always used.
       # For both solvers
       MaxIter   100  # the maximum number of iterations
       ETol      1e-6 # convergence tolerance for energies in Eh
       RTol      1e-6 # convergence tolerance for residual

       # For Solver=Diag (Davidson solver)
       OTol      1e-14 # Orthogonality threshold for Schmidt process
       NGuessMat 512   # Dimension of the guess matrix 512x512
                       # be used to compute the initial guess of the actual
		       # MRCI calculation
       NGuessMatRefCI 512 # Dimension of the guess matrix 
                          # for the reference CI
        
       MaxDim       3  # Davidson expansion space = MaxDim * NRoots
       # For the Solver=DIIS. Particularly recommended for anything else but
       # straightforward CI and also for calculations in direct2 mode!
       MaxDIIS       5 # Maximum number of old vectors to be used in DIIS
       RelaxRefs  true # Relax reference space coefficients in the CI or
                       # freeze them to their zeroth order values
       LevelShift  0.4 # Level Shift for stabilizing the DIIS procedure
       
       # ----------------------------------
       # RI Approximation
       # ----------------------------------
       IntMode RITrafo #Use RI integrals
               FullTrafo #No RI (default)
       
       # ----------------------------------
       # Integral storage, memory and files
       # ----------------------------------
       FourIndexInts false (default)
                     True
          # Store ALL four index integrals over Mos in main memory
          # only possible for relatively small systems, perhaps up
          # to 150-200 MOs included in the CI
       MaxMemInt     256
          # Maximum amount of core memory devoted to the storage of
          # integrals. If NOT all three index integrals fit into main
          # memory the program fails
       MaxMemVec      16
          # Maximum amount of memory used for section of the trial and
          # sigma vectors. This is not a particularly critical variable
       KeepFiles    false
          # Keep integrals and CI program input file (.mrciinp). Then
          # you can manually edit the .mrciinp file which is a standard
          # ASCII file and run the MRCI program directly. The only thing
          # you cannot change is the orbital window.
       end
```

[^1]: 依观察角度不同，可以乐观地认为，这个结果说明专为单行列式参考设计的程序能达到怎样的效率；也可以反过来感叹（或许也确实应该如此），MRCI 方法的通用性要付出多大的代价。无论如何，目标都是发展出与单参考方法同样高效的多参考方法。更多信息见 FIC-MRCI 一章。

[^2]: 输出时，对于同一空间组态的所有线性无关自旋耦合方式，程序总是将它们的权重相加，仅输出该组态的总权重，并不逐一列出组态中各 CSF 的权重。

[^3]: 在这种情况下，程序计算零阶态与最终 CI 向量的最大重叠，将微扰能加到“最相似的根”上。这显然是较粗略的近似。更好的选择是严格重新计算未选组态的二阶能量，即使用 `EUnselOpt = FullMP2`。

[^4]: 这里的大部分结果来自稍早的程序版本。其多参考能量与当前版本给出的值略有不同，但能量差不受影响。

[^5]: 这里的大部分数值由稍旧的版本算得，用当前版本计算不会有太大变化。
