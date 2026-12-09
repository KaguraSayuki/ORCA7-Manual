```{index} ICE-CI
```

(sec:modelchemistries.iceci)=
# 在子空间中进行近似全 CI 计算：ICE-CI

(sec:modelchemistries.iceci.introduction)=
## 引言

在许多情况下，我们希望获得尽可能接近全 CI 结果的波函数，但计算成本又使全 CI 无法实施。例如，可能需要为小分子求高精度能量，厘清多个低能态，或进行 [CASSCF 计算](sec:modelchemistries.casscf.iceci)，使活性空间突破长期以来约十四个轨道的实际规模。

ORCA 提供迭代组态扩展组态相互作用方法（ICE-CI）。{cite}`chilkuri_ice1,chilkuri_ice2` 该方法的思想可追溯到 20 世纪 70 年代初 Jean-Paul Malrieu 及其合作者提出的 CIPSI 框架。CIPSI 是一个较长方法名称的缩写，即*采用迭代筛选的多组态零阶波函数、通过微扰处理组态相互作用的方法*。

ICE-CI 旨在以全 CI 的一小部分计算成本，为一个或多个态构造接近全 CI 极限的紧凑波函数。不过，ICE-CI 本身并非为数百个原子或数千个基函数的体系设计。DLPNO-CCSD(T) 可用于大体系的高精度计算，而 ICE-CI 更适合作为很小体系的稳健高精度方法，或作为大体系计算中的一个组成部分。单独使用时，它能处理数十个电子和轨道，*远多于*全 CI，但处理能力仍有限。其适用范围与密度矩阵重整化群（DMRG）或量子蒙特卡罗全 CI（QMCFCI）相近。

ICE-CI 应视为多参考方法。它具有自适应性，即使存在近简并或完全简并也能保持稳健。所得波函数是自旋本征函数，多态计算所得各态彼此正交。该方法还可给出电子密度和自旋密度。

(sec:modelchemistries.iceci.algrorithms)=
## ICE-CI 与 CIPSI 算法 

ICE-CI 的基本思路如下。考虑一个多粒子态，其中给定组态 $\mathrm{\mathbf{n} }^{0}$ 至少占有相当大的权重。该组态用活性轨道的一组占据数表示，$n_{p}^{0} =0,1\,\,or\,\,2$（$p \quad =$ 任一活性轨道）。由非相对论哈密顿算符的性质可知，只有与 $\mathrm{\mathbf{n} }^{0}$ 相差至多双激发的组态才能与之直接相互作用。可用微扰理论从单激发和双激发中筛出与 $\mathrm{\mathbf{n} }^{0}$ 相互作用最强的子集，然后求解变分问题。接着分析 CI 向量，选出对基态贡献占主导的组态。例如，将满足 $C_{I}^{2} >T_{\text{gen} }$ 的组态选作“生成组态”集合。其余组态称为“变分组态”：变分原理已将它们的作用计入至无穷阶，但它们的权重还不足以要求进一步纳入由其产生的单激发和双激发。下一轮迭代从生成组态出发构造单激发和双激发，根据它们与上一轮 CI 向量主要部分（截断到生成组态）的相互作用进行筛选。重复该过程，直至找不到新的重要组态且总能量收敛（见 {numref}`icecifig:flowchart`）。

(icecifig:flowchart)=
```{figure} ../../images/ICE1-alter.*

ICE-CI 计算流程图。
```

上述流程与 Malrieu 的三级 CIPSI 流程十分相似。一个重要的技术区别在于，ICE 以*组态*和*组态态函数*为核心，而传统 CIPSI 以*行列式*为核心。组态是一组取值为 0、1 或 2 的占据数，描述电子如何分布在可用的空间轨道上。将给定组态中未配对电子的自旋耦合至指定的总自旋 $S$，即得到*组态态函数*（CSF）。通常可以用多种方式构造一组线性无关的 CSF。CSF 本身又可以用 Slater 行列式展开，但同一组态对应的 Slater 行列式比 CSF 多。例如，CAS(14,18) 计算约有 10$^{\mathrm{9} }$ 个行列式，却只有约 3×10$^{\mathrm{8} }$ 个 CSF 和 3×10$^{\mathrm{7} }$ 个组态。在基于组态的 ICE（CFG-ICE）中，所有判断都在组态层面进行。两个组态之间的关系决定了它们各自的 CSF 或行列式能否相互作用，以及相互作用涉及哪些积分。组态空间远比行列式空间紧凑，因此按组态组织计算可显著降低开销。在 CFG-ICE 中，通常将给定组态的所有 CSF 一并纳入；用于筛选的各项指标均先对该组态的全部 CSF 求和，再决定是否纳入。基于组态态函数的 ICE（CSF-ICE）则逐个生成和筛选 CSF，无需保留每个组态对应的全部 CSF。对于含有多个过渡金属原子、且每个原子都是高自旋中心的分子，这一做法尤其有利：主导组态中只有少数 CSF 对波函数起主要作用，其余贡献微不足道。最后，有些情形更适合原始的基于行列式的 CIPSI 流程，此时可选用基于行列式的 ICE，即 DET-ICE。因此，这三种 ICE 变体覆盖了量子化学中可能遇到的各类多参考体系。

虽然流程中包含微扰步骤，最终能量仍主要由变分能量决定，因此在实际应用中可将 ICE-CI 视为变分方法。不过，它不严格满足大小一致性；大小一致性误差与绝对能量误差的量级相同。

(sec:modelchemistries.iceci.example)=
## 简单算例

以水分子的一个简单计算为例：

```orcainput
#
# Check the ICECI implementation
#

! SV 

%ice  nel 10           # number of active electrons
      norb 13          # number of active orbitals
      nroots 1         # number of requested roots 
      integrals exact  # exact 4-index transformation 
                       # can be set to RI to avoid bottlenecks

      icetype   CFGs   # The configuration based ICE-CI
                CSFs   # The CSF based ICE-CI         
                DETs   # The determinnat based ICE-CI 
                       # please choose one of these three

      Tgen 1e-04       # value for Tgen. Default is 1e-4
      Tvar 1e-11       # value for Tvar. Default is 1e-11 (1e-7*Tgen)

      etol 1e-06       # energy convergence tolerance 
end

* int 0 1
O 0 0 0 0.0   0.000 0.000
H 1 0 0 1.0   0.000 0.000
H 1 2 0 1.0 104.060 0.000
*
```

程序输出如下：

```orca
------------------------------------------------------------------------------
                ORCA Iterative Configuration Expansion
             - a configuration driven CIPSI type approach -
------------------------------------------------------------------------------

(some startup information)

Making an initial 'Aufbau' configuration      ... done
Performing S+D excitations from     1   configs ... done (  0.0 sec) NCFG=581
Performing perturbative selection             ... done (  0.0 sec)
   # of configurations before selection       ... 581
   # of configurations after selection        ... 191
   'rest' energy (probably not very physical) ... -3.736391e-10

                    ******************************
                    *  ICECI MACROITERATION   1  *
                    ******************************

   # of active configurations =    191
   Now calling CI solver (269 CSFs)
(...)
CI SOLUTION :
STATE   0 MULT= 1: E=    -76.0463127108 Eh W=  1.0000 DE= 0.000 eV      0.0 cm**-1
      0.95752  : 2222200000000
   Selecting new configurations         ... done (  0.0 sec)
   # of selected configurations          ...    191
   # of generator configurations         ...     69
  Performing single and double excitations relative to generators .. done (0.0 sec)
   # of configurations after S+D         ...  13174
   Selecting from the generated configurations  ... done (  0.1 sec)
   # of configurations after Selection  ...   3827
    Root   0:    -76.046312711       -0.000000063     -76.046312773
(...)
                    ******************************
                    *  ICECI MACROITERATION   3  *
                    ******************************

   # of active configurations =   3866
   Now calling CI solver (9606 CSFs)

CI SOLUTION :
STATE   0 MULT= 1: E=    -76.0539542296 Eh W=  1.0000 DE= 0.000 eV      0.0 cm**-1
      0.95097  : 2222200000000
(...)

             ********* ICECI IS CONVERGED *********
(one final CI)

           ********************************************
           **   ICECI Problem solved in    2.6 sec   **
           ********************************************


FINAL CIPSI ENERGIES
  Final CIPSI Energy Root   0:    -76.053954291 EH
```

从输出中可清楚看到各个计算步骤。程序循环执行 CI 问题的变分求解、新组态的生成和微扰筛选，直至能量收敛。通常收敛很快，很少需要超过五轮迭代，所得结果接近全 CI。

下面更仔细地考察 H$_{\mathrm{2} }$O/cc-pVDZ 计算（见 {numref}`icecifig:example-water`）。计算从单个 Hartree-Fock 组态出发。ICE-CI 的第一轮迭代生成单激发和双激发，共选出 544 个组态，得到约一半的相关能。第二轮迭代选出 73000 个 CSF，此时结果已接近全 CI，并已包含相对于 Hartree-Fock 参考组态最高达四重的激发。众所周知，四重激发对于 CI 方法的正确表现十分重要；其中可写成两个双激发乘积的部分使结果接近大小一致。不过，要达到目标精度，只需纳入极少一部分四重激发。原文所述的第一轮迭代即已收敛，仅用全 CI 空间中 0.5% 的 CSF 和不足全 CI 求解时间的 0.2%，就获得了 99.8% 的相关能。由此可见，大幅节省计算成本的同时，仍能得到接近精确解的结果。

(icecifig:example-water)=
```{figure} ../../images/ICE2.*

水分子在 cc-pVDZ 基组下的 ICE-CI 计算（冻结 1s 轨道）。 
```

(sec:modelchemistries.iceci.accuracy)=
## 精度

计算精度由 T$_{\mathrm{gen} }$ 和 T$_{\mathrm{var} }$ 两个参数控制。由于我们发现 T$_{\mathrm{var} } \quad =$ 10$^{\mathrm{-7} }$ T$_{\mathrm{gen} }$ 总能给出已收敛的结果，程序默认采用这一关系。也可手动设置 T$_{\mathrm{var} }$，将其大幅减小可牺牲一定精度来加速计算。默认值为 T$_{\mathrm{gen} } \quad =$ 10$^{\mathrm{-4} }$ 和 T$_{\mathrm{var} } \quad =$ 10$^{\mathrm{-11} }$。所得能量与全 CI 的偏差约在 1 mEh 以内（粗略而言，对于真正的闭壳层体系，精度略优于 CCSDT）。

在开发 ICE-CI 的过程中，我们以小分子的 21 个全 CI 能量为参考进行了系统测试。平均绝对误差的收敛趋势见 {numref}`icecifig:convergence`。图中可见，ICE-CI 非常平稳地趋近 FCI 结果，并能达到很高的精度。事实上，在默认设置下，与全 CI 结果的偏差即已小于 1 mEh。进一步收紧阈值可达到 $\mu$Eh 级精度。与高精度耦合簇结果的比较表明，ICE-CI 的精度甚至可超过 CCSDTQ。可达到的精度主要受 T$_{\mathrm{gen} }$ 限制，T$_{\mathrm{var} }$ 的影响小得多。因此，建议将 T$_{\mathrm{var} }$ 设为基本达到收敛的值，再用 T$_{\mathrm{gen} }$ 控制精度。

(icecifig:convergence)=
```{figure} ../../images/ICE3_new.*

对含 21 个全 CI 能量的测试集，ICE-CI 向全 CI 结果收敛的情况。图中给出相对于全 CI 的均方根误差；水平虚线表示各种耦合簇方法的相应误差。
```

(sec:modelchemistries.iceci.scaling)=
## 计算量标度

ICE-CI 打破了全 CI 问题的阶乘标度，其计算量按多项式增长，具体阶数取决于体系和精度要求。下面以线性多烯链的一系列计算说明这一点。

(icecifig:polyene-chain)=
```{figure} ../../images/ICE4.*

用于计算量标度测试的多烯链。
```

结果见 {numref}`icecifig:polyene-scaling`。从 {numref}`icecifig:polyene-scaling` 可见，ICE-CI 打破了全 CI 问题的阶乘标度。当阈值分别为 T$_{\mathrm{gen} }=$ 10$^{\mathrm{-4} }$、10$^{\mathrm{-3} }$ 和 10$^{\mathrm{-2} }$ 时，观测到的标度依次约为 $O$(N$^{\mathrm{8} })$、$O$(N$^{\mathrm{7} })$ 和 $O$(N$^{\mathrm{6} })$。这些数值显然很依赖体系，但可作为粗略参考。收紧 T$_{\mathrm{gen} }$ 会使计算成本迅速增加。经验上，T$_{\mathrm{gen} }$ 每收紧一个数量级，计算时间约增至 10 倍。上述计算是在一台普通台式计算机上完成的；使用默认阈值，CAS(30,30) 问题的实际用时不到一天。处理更大的活性空间时，需要放宽阈值或使用更大、性能更强的计算机。

(icecifig:polyene-scaling)=
```{figure} ../../images/ICE5.*

不同生成组态阈值下，线性多烯链 ICE-CI 计算（完整 $\pi$ 电子活性空间）的计算量随体系大小的变化。
```

(sec:modelchemistries.iceci.accuracywavefunction)=
## 波函数的精度

要直接检验多粒子波函数的精度并不容易。一种合理的衡量方式是考察单电子算符的期望值在多大程度上收敛到精确结果。利用单粒子密度的自然轨道，任一这样的期望值都可以写成：

$$ \left\langle { \hat{{O} }} \right\rangle=\left\langle { \Psi \left|{\sum\nolimits_o { \hat{{o} }(\mathrm{\mathbf{x} }_{i} ) } } \right|\Psi } \right\rangle = \sum\limits_{pq} { D_{pq} \left\langle { \psi_{p} \vert \hat{{o} }\vert \psi_{q} } \right\rangle} =\sum\limits_p { n_{p} \left\langle { \tilde{{\psi } }_{p} \vert \hat{{o} }\vert \tilde{{\psi 
} }_{p} } \right\rangle} $$

其中，$\hat{o}(\mathrm{\mathbf{x}}_{i})$ 是任意单粒子算符，$D_{pq}$ 是 ICE-CI 波函数的密度矩阵，$\tilde{{\psi}}_{p}$ 是该波函数的自然轨道，$n_{p}$ 是相应的占据数。因此，可用自然轨道占据数的偏差衡量波函数的收敛程度。

再以 H$_{\mathrm{2} }$O/cc-pVDZ 为例。{numref}`icecifig:occ-convergence` 的结果表明，ICE-CI 波函数相当准确。在默认阈值下，占据数与全 CI 参考值的偏差在 10$^{\mathrm{-3} }$ 以内，这意味着期望值也具有相近的精度。值得注意的是，最大误差出现在 HOMO-LUMO 能隙附近；各种近似波函数方法似乎都倾向于使高能占据轨道的占据数过低，并将过多的电子密度移入低能空轨道。作为比较，CCSD 对该问题给出的自然轨道占据数明显不够准确。这进一步说明 ICE-CI 波函数确实在向正确的结果收敛。

(icecifig:occ-convergence)=
```{figure} ../../images/ICE6.*

ICE-CI 自然轨道占据数的收敛。上图给出全 CI 占据数，下图给出 ICE-CI 值相对于这些精确值的偏差。另列出 CCSD 自然轨道占据数以供比较。 
```

(sec:modelchemistries.iceci.pes)=
## 势能面

ICE-CI 可用于扫描整个势能面。沿势能面的非平行性误差通常很小，因此在势能面各处均能保持一致的精度。

以 N$_{\mathrm{2} }$ 分子的势能面（{numref}`icecifig:n2-surface`）为例，这是量子化学方法的常用测试体系。能正确描述 N$_{\mathrm{2} }$ 三键解离的方法并不多，ICE-CI 是其中之一。所得势能面处处平滑，在解离极限也具有正确的行为。在极小值附近，结果与高阶耦合簇方法非常接近；然而，随着键被拉长，这些耦合簇方法均出现严重偏差。

(icecifig:n2-surface)=
```{figure} ../../images/ICE7.*

SV 基组下 N$_2$ 分子的势能面。图中还给出了高阶耦合簇结果以供比较。
```

可以沿解离势能面考察 ICE-CI 波函数的变化。以同时拉伸两个 O-H 键时 H$_{\mathrm{2} }$O 的解离曲线为例（{numref}`icecifig:h2o-error`）。在所有键长下，ICE-CI 曲线与全 CI 曲线几乎平行。因此，即使 Hartree-Fock 已不再是良好的近似，ICE-CI 对化学键的描述仍保持一致。采用 MP2 自然轨道时，吻合尤其好：以默认的 T$_{\mathrm{gen\thinspace } }=$ 10$^{\mathrm{-4} }$ 和 MP2 自然轨道计算，误差始终低于 0.2 mEh。进一步收紧阈值，误差可低于 0.05 mEh。相比之下，CCSD(T) 相对于全 CI 的偏差较大，而且随 O-H 距离变化呈现明显的非平行性。

(icecifig:h2o-error)=
```{figure} ../../images/ICE8.*

SV 基组下 H$_2$O 分子的 ICE-CI 非平行性误差。图中给出同时拉伸两根 O-H 键时，相对全 CI 的能量偏差随 O-H 距离的变化，并列出 CCSD(T) 曲线作为比较。
```

沿解离路径分析 ICE-CI 波函数（{numref}`icecifig:h2o-bond`）可见，波函数在整个势能面上都很紧凑。即使达到解离极限，Hartree-Fock 波函数的权重已降至 25% 以下，ICE-CI 波函数仍仅含约 60000 个 CSF，与平衡几何结构处的规模十分接近。随着波函数的多组态特征增强，生成组态数由平衡结构处的 77 个略增至最多 118 个，最终在解离时为 112 个。值得注意的是，整个解离路径上均未生成超过 8 个开壳层的组态，这意味着 ICE-CI 波函数中最高只包含四重激发。整个势能面上 ICE-CI 所需的迭代次数也始终为 4 次，表明即使没有单一主导组态，ICE-CI 也能成功收敛。

(icecifig:h2o-bond)=
```{figure} ../../images/ICE9.*

沿 O-H 解离路径对 ICE-CI 波函数的分析。
```

## 激发态

即使事先完全不了解激发态，也可用 ICE-CI 对其进行初步研究。当然，开始激发态计算前，最好对体系低能态的重要组态有所了解。若缺少这些信息，程序会自动处理：先按输入轨道依据构造原理（Aufbau）生成一个组态，再以此为起点，在组态层面进行单激发，将哈密顿算符对角化以求得指定数目的根。随后分析各根的主导组态，并从这些组态开始常规 ICE-CI 计算。以 CN 自由基为例，已知最低四个根（二重 $\Sigma$ 基态、二重 $\Pi$ 激发态和二重 $\Sigma$ 激发态）所涉及的轨道及主导组态，因此可在输入文件中直接给出，如下所示。

```orcainput
#
! cc-pVDZ VeryTightSCF 

%maxcore 4096

%casscf nel 7
        norb 4
        nroots 4
        mult 2
        end

%ice   nel 9
        norb 26
        nroots 4
        cimode 3
        tvar 1e-11
        tgen 1e-4
        refs { 2 2 2 2 1 }
             { 2 2 2 1 2 }
             { 2 2 1 2 2 }
             { 2 1 2 2 2 }
             end
        end

* xyz 0 2
C 0 0 0
N 0 0 1.07
*
```

结果如下。所得激发能较为合理，但受基组限制，精度并不高（实验测得二重 $\Pi$ 态和二重 $\Sigma$ 态的激发能分别为 1.32 eV 和 3.22 eV）。组态筛选使二重 $\Pi$ 态的对称性发生了极轻微的破缺。作为比较，态平均 CASSCF 给出的激发能分别为 0.25 eV 和 3.18 eV。

```orca
STATE   0 MULT= 2: E=    -92.4542949092 Eh W=  0.2500 DE= 0.000 eV      0.0 cm**-1
      0.67408  : 22221000000000000000000000
STATE   1 MULT= 2: E=    -92.3777338429 Eh W=  0.2500 DE= 2.083 eV  16803.2 cm**-1
      0.65997  : 22212000000000000000000000
      0.12092  : 22122000000000000000000000
      0.11545  : 22221000000000000000000000
STATE   2 MULT= 2: E=    -92.3776916150 Eh W=  0.2500 DE= 2.084 eV  16812.5 cm**-1
      0.69860  : 21222000000000000000000000
      0.16565  : 22122000000000000000000000
STATE   3 MULT= 2: E=    -92.3412510872 Eh W=  0.2500 DE= 3.076 eV  24810.3 cm**-1
      0.51251  : 22122000000000000000000000
      0.16825  : 22212000000000000000000000
      0.11151  : 21222000000000000000000000
```

下文介绍在主导组态未知时如何进行激发态 ICE-CI 计算。

(sec:modelchemistries.iceci.tips)=
## 使用技巧

(sec:modelchemistries.iceci.tips.csf)=
### 使用基于 CSF 的算法

对于含有多个过渡金属原子、且各原子均为高自旋中心的分子，CSF-ICE-CI 可显著提高效率。在这类体系中，主导组态内只有少数 CSF 对波函数贡献显著，其余 CSF 的贡献可忽略。不过，CSF-ICE-CI 需要分配内存缓冲区，存储从每个 CSF 产生的所有重要单激发和双激发。

```orca
%ice 
 # Scratch space dimension (number of singles/double excitations per CSF) 
 # If scratch is too small, the program may crash.
 CIBufferLength 10240 # ~82kB (factor 8/10³ to get the memory in kB): 
end
```

默认缓冲区大小 `CIBufferLength` 通常足以满足常见计算。若给定计算所设的 `CIBufferLength` 太小，ICE-CI 程序会崩溃。显著增大缓冲区后重新运行（例如设置 `%ice CIBufferLength 1000000 end`），通常可解决问题。计算大型多中心过渡金属团簇及配合物时，应留意这一处理办法。


(sec:modelchemistries.iceci.tips.orbitals)=
### 轨道的选择

ICE-CI 与 MP2 自然轨道等结合使用效果很好，通常既能得到更接近全 CI 的结果，又能获得更紧凑的波函数（这一做法可称为 nICE）。在 %ice 块中设置 `UseMP2nat true` 可选用 MP2 自然轨道；也可用 `UseIVOs true` 选用改进虚轨道（IVO）。比较结果见 {ref}`icecifig:startorbitals`。与正则轨道相比，采用 MP2 自然轨道时，相对全 CI 的误差几乎减半，波函数规模同时缩小了 30% 以上。因此，MP2 自然轨道很适于 ICE-CI；即使 MP2 本身是较差的近似，例如前述 H2O 的解离极限，此结论依然成立。另一方面，IVO 的表现与正则轨道很接近，优势较少。

(icecifig:startorbitals)=
```{figure} ../../images/ICE10.*

MP2 自然轨道与改进虚轨道用于 ICE-CI 的比较（H2O 分子，cc-pVDZ 基组，平衡几何结构）。

```

将 ICE-CI 与 MP2 自然轨道结合使用时，还可让程序自动选择活性空间（称为 auto-ICE）。基本思路是根据 MP2 自然轨道及其占据数确定活性空间。例如，将占据数介于 1.98 和 0.02 之间的全部轨道纳入活性空间。输入示例如下。

```orcainput
! cc-pVDZ aug-cc-pV6Z/C Auto-ICE
%ice nmin 1.99 nmax 0.01 end

%paras R= 1.0 end

* int 0 1
O 0 0 0 0 0 0
H 1 0 0 { R} 0 0
H 1 2 0 { R} 104 0
*
```

沿 H$_{\mathrm{2} }$O 解离势能面扫描时，尽管活性空间发生变化，解离曲线仍然平滑，并与全 CI 曲线大致平行。视阈值的松紧而定，解离过程中活性空间可从 5 个轨道中的 6 个电子增至 7 或 8 个轨道中的 8 个电子。由于 $\sigma$ 反键轨道沿键伸缩坐标逐渐稳定，这种变化符合预期。结果表明，在许多情况下，无需用户提供繁复的输入，程序即可选出合理的活性空间。

(icecifig:auto-space)=
```{figure} ../../images/ICE11.*

沿 H$_2$O 解离势能面自动选择活性空间。参考曲线（蓝色三角形）为采用默认参数、在完整轨道空间中计算的 ICE-CI 结果。

```

自动选择也便于计算激发态。如果用户未提供组态，程序首先按构造原理选取一个“参考”组态，并由此生成所有单激发。随后在这些组态构成的空间内将哈密顿算符对角化，得到指定数目目标根的零阶（0$^{\mathrm{th} }$）近似，再从这些态的主导组态开始 ICE-CI 过程。下面以苯分子为例：

```orcainput
! RHF def2-SVPD def2-SVP/C Auto-ICE
%cclib "/user/me/orca/cclib/orcacc"
%ice nroots 5
     nmin 1.98
     nmax 0.02
     integrals ri
     end

* int 0 1
C 0 0 0 0.000000 0.000 0.000
C 1 0 0 1.389437 0.000 0.000
C 2 1 0 1.389437 120.000 0.000
C 3 2 1 1.389437 120.000 0.000
C 4 3 2 1.389437 120.000 0.000
C 5 4 3 1.389437 120.000 0.000
H 1 2 3 1.082921 120.000 180.000
H 2 1 3 1.082921 120.000 180.000
H 3 2 1 1.082921 120.000 180.000
H 4 3 2 1.082921 120.000 180.000
H 5 4 3 1.082921 120.000 180.000
H 6 5 4 1.082921 120.000 180.000
*
```

%cclib 语句的含义见下文，本例中并非必需。Auto-ICE 选出的活性空间多达 19 个轨道、24 个电子，这已经是一项计算量相当大的任务。经过五轮迭代后计算收敛，确实得到了正确的态：基态、6.4 eV 处的 $^{\mathrm{1} }$B$_{\mathrm{2u} }$ 态、8.9 eV 处的 $^{\mathrm{1} }$B$_{\mathrm{1u} }$ 态，以及 10.0 eV 处的简并 $^{\mathrm{1} }$E$_{\mathrm{1u} }$ 态。与实验相比，激发能仍有约 2 eV 的误差，主要源于缺失的动态相关。不过，计算正确识别了这些态及其顺序。

(sec:modelchemistries.iceci.tips.states)=
### 寻找目标态

在实际基态未知时，可用 ICE-CI 寻找基态。为此只需关闭筛选步骤。这样计算成本较高，但会收敛到最低态。下例仍取 H$_{\mathrm{2} }$O 分子，从随机选取的一个五重激发组态出发，ICE-CI 经过四轮迭代仍找到了基态：

```orca
%ice
  nel     8
  norb    23
  nroots   1
  tvar 1e-11
  tgen 1e-04
  etol 1e-06

  # selection
  SelStart false 
  SelIter  false 
  
  # algorithm details
  useivos   false
  integrals exact
  cimaxdim     5 #Davidson expansion space = MaxDim * NRoots
  cimode       3

  # spatial sym (only supported for ICEType = CFGs)
  irrep 0
  # startup (optional)
  refs { 2 1 0 1 0 2 1 0 1 } 
       end
end
```

如果希望收敛到某个激发态，则应启用筛选。在下面的水分子示例中，适当选择初始组态即可收敛到第二个激发单重态：

```orca
%ice 
  nel 8
  norb 23
  nroots 1
  tvar 1e-11
  tgen 1e-04
  etol 1e-06
  
  # selection
  SelStart true 
  SelIter true 
  
  # algorithm details
  useivos false
  integrals exact
  cimaxdim 5 
  cimode 3
  
  # spatial sym (only supported for ICEType = CFGs)
  irrep 0
  { #} startup (optional)
  refs 
    { 2 2 1 2 0 1 } 
  end
end
```

(sec:modelchemistries.iceci.cistep)=
## 大规模近似 CASSCF：ICE-SCF 

在 [CASSCF](sec:modelchemistries.casscf) 框架中，可用 ICE-CI 代替默认的 `CIStep`，从而有望开展[规模远超以往的 CASSCF 计算](sec:modelchemistries.casscf.iceci)。这样使用 ICE-CI 时，应选用自然轨道作为活性轨道，以确保轨道正确正则化。一般而言，ICE-CI 结果会随轨道选择而变，但我们在实践中尚未发现这会造成问题。我们将这种方法称为 ICE-SCF。

在 `%casscf` 块中选择 `CIStep ICE` 即可。还可在 `refs` 子块中指定初始组态（CFG）或组态态函数（CSF）。其他所有参数均可在 `%casscf` 的 ‘CI’ 子块中设置。程序还支持[以 ICE 波函数为参考的 FIC-NEVPT2 计算](sec:modelchemistries.nevpt2.ice)。{cite}`guo_icenevpt2_2025`

```orca
%casscf 
...
  # mandatory
  CIStep ICE
  
  # optional starting references for ICE 
  # using the refs sub-block
  # refs {2 2 ...} end
  
  # optional refined settings
  # with keywords as in the %ice block
  ci
     ICEType CFGs   # select ICE expansion type: 
                    # 'CFGs' (default), 'DETS' or 'CSFs'
     TGen 1e-4      # controls accuracy (default = 1e-4)
     TVar 1e-11     # default = 1e-7 * TGen
     MaxIter 100    # number of allowed cycles (default = 64)
     
     # Scratch space dimension (number of singles/double excitations per CSF) 
     # If scratch is too small, the program may crash.
     CIBufferLength 10240 # ~82kB (factor 8/10³ to get the memory in kB): 
  end
end
```

其余输入均与标准 CASSCF 计算相同。这样，即使活性空间很大，也能在合理时间内完成 CASSCF 计算。我们尚未观察到比标准 CASSCF 更严重的收敛问题。{numref}`icecifig:casdevs-energies` 的结果表明，所得能量与常规 CASSCF 能量的偏差很小。对于 C$_{\mathrm{2} }$H$_{\mathrm{4} }$，观测到的最大偏差约为 0.2 mEh，看来可以接受。[CASSCF 教程](https://orcaforum.kofo.mpg.de/app.php/dlext/?cat=4&sid=9d58efcf2208abe23b1af87a601b42f6) 还介绍了更大规模的算例，以及使用 ICE-CI 作为 CI 求解器计算的激发能。

(icecifig:casdevs-energies)=
```{figure} ../../images/ICE12.*

一组分子的 ICE-SCF 能量相对于 CASSCF 能量的偏差（采用标准截断参数 $T_{\text{gen} } = 10^{-4}$ 和 $T_{\text{var} } = 10^{-11}$）。

```

CASSCF 具有完全变分性，因此可用于几何优化。根据我们迄今的经验，ICE-SCF 与 CASSCF 优化得到的结构几乎无法区分（示例见 {numref}`icecifig:casdevs-geometries`）。

(icecifig:casdevs-geometries)=
```{figure} ../../images/ICE13.*

亚甲基和臭氧的 CASSCF 与 ICE-SCF 优化结构（cc-pVDZ 基组，默认参数）。

```

(sec:modelchemistries.iceci.keywords)=
## 关键词

为便于查阅，输入块中可指定的参数汇总如下：

```orca
%ice 
        nel           8 # number of active electrons
        norb         23 # number of active orbitals
        nroots        1 # number of roots
        mult          1 # requested multiplicity
        irrep         0 # requested irrep (only supported for ICEType=CFGs)only s
        tgen      1e-04 # generator threshold
        tvar      -1e-7 # negative -> 1e-7*tgen
        etol      1e-06 # convergence tolerance 

        icetype     CFGs # The configuration based ICE-CI                     
                    CSFs # The CSF based ICE-CI                               
                    DETs # The determinant based ICE-CI 

        # algorithm details
   
        
        useMP2nat  false  # use MP2 natural orbitals
        useIVOs    false  # use improved virtual orbitals
        useQROs    false  # For UHF: use quasi-restricted MOs?
        integrals  exact  # exact or ri transformation
        CIMaxIter     64  # max. number of CI iterations in the Davidson procedure
        CINGuessMat   512 # size of the CI guess matrix in the Davidson procedure
        CIMaxDim      10  # max. size of expansion space in the Davidson procedure
        CIMode         3  # default=accelerated CI, other settings not recommended
        CSFCIwithRI    1  # 1=with RI, 0=without RI, use withour RI
	                  # when norb >> nel (e.g. (30e, 120o))
        CIPSIOrbSweepWindow 1 # Use in case of large size of the S+D list and
	                      # small available memory. MOs can be divided into
			      # chunks (e.g. MOblock = MO/CIPSIOrbSweepWindow)                                                     
                              
        # scratch space dimension (number of singles/double excitations per CSF) 
        # If scratch is too small, the program may crash.
        CIBufferLength 10240 # ~82kB (factor 8/10³ to get the memory in kB):

        # startup configurations(optional)
        refs { 2 2 2 2 0 }
             { 2 2 2 0 2 }
             end
        end
        
        # natural orbitals with the ICE ansatz
        NatOrbs 1          # generates the .cipsi.nat GWB file containing
	                   # the natural orbitals
```

(sec:modelchemistries.iceci.cclib)=
## 技术说明：`orcacclib` 

最后说明一个实现细节。ICE-CI 的 CI 计算以所谓的单粒子耦合系数为基础：

$$A_{pq}^{IJ} = \left< I | E_p^q | J \right>$$

其中，$A_{pq}^{IJ}$ 为耦合系数，$I$ 和 $J$ 是组态态函数（CSF），$E_p^q$ 是将一个电子从轨道 $p$ 激发到轨道 $q$ 的无自旋激发算符。这些耦合系数的值只取决于 CSF $I$ 和 $J$ 之间的组合关系，与 $I$、$J$、$p$、$q$ 指标的具体取值无关。实际上，它们仅取决于 $I$ 的未配对电子数和两个 CSF 共有的总自旋 $S$。因此，可预先将原型系数制成表格。常规 CI 计算通常在运行开始时完成这一步；在 ICE-CI 中可能需要重复数十次。当开壳层数较多时（例如 14 个），这一过程会耗费大量时间和内存。

为减轻计算负担，我们提供了一个小工具，可根据给定的总自旋 $S$（确切地说，输入的是自旋多重度 $M = 2S + 1$）和最大开壳层数，生成耦合系数表。程序名为 `orcacclib`，调用方式如下：

```orca
orca_cclib Mult MaxNOpen
```

如需加快 cclib 的生成，可使用：

```orca
mpirun -np 4 /full_path/orca_cclib_mpi Mult MaxNOpen cclib  # using 4 processes
```

程序在当前目录生成一系列 orcacc.el.mult.nopen（电子密度耦合系数）和 orcacc.sp.mult.nopen（自旋密度耦合系数）文件。这些都是二进制文件，可复制到任意目录。指定该目录的路径后，程序即可读取已有系数，无需每次重新计算：

```orca
# My Job
! def2-SVP Auto-ICE
%cclib "/user/me/orca/cclib/orcacc"
```

程序会自动补全文件名的其余部分。这一选项可大幅节省时间；对于所需的各个多重度，耦合系数库只需生成一次。实际可处理的上限约为 14–16 个开壳层。若通过提交脚本在集群上运行计算，请确保计算节点能够访问指定的 `cclib` 路径。
