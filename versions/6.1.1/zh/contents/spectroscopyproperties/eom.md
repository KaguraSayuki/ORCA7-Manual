```{index} EOM-CCSD, 用 EOM-CCSD 计算激发态
```

(sec:spectroscopyproperties.eom)=
# 用 EOM-CCSD 计算激发态

前述许多方法基于单激发框架。为提高精度，还应考虑双激发。运动方程（EOM）CCSD 方法及与其密切相关的线性响应 CC 系列方法，在耦合簇框架内同时考虑单激发和双激发，可准确描述激发态、电离态和电子附着态。

(sec:spectroscopyproperties.eom.theory)=
## 理论
```{index} EOM-CCSD 理论
```

EOM 波函数采用如下参数化形式：

$$\mathcal{R}|\Psi_{CC}\rangle,$$

即将线性激发算符 $\mathcal{R}$ 作用于耦合簇基态波函数 $\Psi_{CC}$。对于激发能问题，$\mathcal{R}$ 是粒子数守恒算符。对于电离和电子附着问题，粒子数不守恒，$\mathcal{R}$ 分别为净湮灭算符和净产生算符。基态耦合簇 T 振幅由 CCSD 计算得到，接下来需求出 $\mathcal{R}$。由于 CC 哈密顿量非对称，计算性质时还需要左本征解（$\mathcal{L}$）。计算激发能、电离能或电子附着能时，只需求得右本征解（$\mathcal{R}$）。原则上，可通过构建哈密顿矩阵并将其对角化来获得能量期望值。

实际上，CCSD 哈密顿矩阵非常庞大，难以直接处理，因此已有多种方法用于求取最低的若干本征值及相应本征态。最常用的方法之一是 Davidson 法，其步骤如下：

-   构造一组互相正交的初始试探向量 $C$。

-   计算 sigma 向量 $\sigma=HC$。

-   构建模型哈密顿矩阵 $\mathcal{H}=C^T\sigma$。

-   将 $\mathcal{H}$ 对角化：$\mathcal{E=U}^T\mathcal{HU}$。

-   计算 Ritz 向量 $X=C\mathcal{U}$。

-   计算残差 $R=X\mathcal{E}-\sigma\mathcal{U}$，检查是否收敛。若已收敛，则返回 $X,\mathcal{E}$ 作为解。

-   进行预条件处理：$T=MR$（预条件器 $M$ 有多种选择）。

-   检查加入新的试探向量后是否会超过试探向量数上限：

    -   若未超过，将 $T$ 加入 $C$，并对合并后的向量组作正交归一化。

    -   若超过，则以 $X$ 作为新的 $C$（若 $H$ 非对称，先作正交归一化），再加入 $T$ 并作正交归一化。

该方法只需显式计算并存储 sigma 向量，省去了构造和存储完整哈密顿矩阵的开销。

EOM-CCSD 还有一种计算标度较低的形式，其依据是对耦合簇相似变换后的哈密顿量作微扰截断。目前仅支持闭壳层分子（RHF）的二阶截断形式（CCSD(2) 近似）。不过，更宜采用基于 PNO 的实现，其计算成本与 EOM-CCSD(2) 相当，精度则与正则 EOM-CCSD 相当。

(sec:spectroscopyproperties.eom.theory.initguess)=
### 初始猜测

当前的 RHF EOM 实现通过构建一定维数的 CIS 哈密顿矩阵并将其对角化来获得初猜。根据哈密顿矩阵对角元的能量顺序预选所求的根。对于 UHF，初猜由 UHF CIS 计算的解构建。若 `NDav` 不超过 20，初猜根数取 EOM 所需根数（`NRoots`）的 20 倍，否则取 EOM 所需根数的 `NDav` 倍。若参数 `NInits` 大于零，则初猜根数取该参数与 `NRoots` 的乘积。根数上限为完整 CIS 空间的维数，即 $N_ON_V$（RHF）或 $N_{O_{\alpha} }N_{V_{\alpha} } + N_{O_{\beta} }N_{V_{\beta} }$（UHF）。增加初猜向量数时需注意，待对角化矩阵的维数也会随之增大。例如，若 `NRoots` 为 10，初猜默认考虑 200 个根（以 CIS 空间维数为限）。若将 `NInits` 设为 100，则初猜包含 1000 个根。有时 EOM 求得的根并非全部为能量最低的根，其中少数可能被较易求得的高能根取代。此时增大 `NRoots` 或 `NInits` 可能有助于收敛到正确的根。将 `FollowCIS` 设为 true 可使程序跟踪初始 CIS 猜测解。计算从内价层或芯轨道出发的电离或激发时，必须采用此设置。在 RHF 实现中，可用关键词 `CoreHole` 指定电离或激发的起始芯轨道，同时需将 `DoCore` 和 `FollowCIS` 均设为 true。`CoreHole` 关键词的适用范围很广，原则上可用它指定从任意占据轨道出发的电离或激发过程。

(sec:spectroscopyproperties.eom.theory.hamiltonian)=
### 哈密顿矩阵的构造

构建哈密顿矩阵首先要调用 sigma 例程。在闭壳层代码中，逻辑变量 `UseEOMOptS` 和 `UseEOMOptD` 分别用于选择计算单激发和双激发 sigma 向量的例程。设为 true 时，将使用基于缀饰积分的优化 sigma 例程。不应更改此设置，该选项主要用于调试。设为 false 时，将改用自动生成的串行代码，速度慢得多。在开壳层 UHF 实现中，优化的 sigma 例程由 ORCA 自动生成环境（AGE）{cite}`krupicka2017ORCA_AGE` 生成。在迭代初期，每次迭代计算 $N_R$ 个 sigma 向量，重启时则计算 $2N_R$ 个。有关收敛的更多细节，见下文 {ref}`sec:spectroscopyproperties.eom.theory.conv`。

构建 sigma 向量时，最耗时的是计算外部交换贡献，其处理方式可由 CC 关键词 `KCOpt` 控制。目前 RHF EOM 实现支持三个选项：`KC_MO`、`KC_AOX` 和 `KC_AOBLAS`，而 UHF EOM 代码仅支持 `KC_AOX`。使用 COSX 处理外部交换项效率最高。对于闭壳层体系，外部交换项的计算平均可加速至原来的 10 倍，整个 EOM 计算可加速至原来的 3 倍，同时大幅降低存储需求{cite}`Dutta2016COSX`。由此引入的误差小于 1 meV，仅为该方法本身误差范围{cite}`Dutta2016COSX` 的 1/200。当 `KCOpt` 取 `KC_AOX` 或 `KC_AOBLAS` 时，默认使用 COSX，可通过关键词 `DOCOSXEOM` 控制。EOM 的默认格点设置为 `GridX 1` 和 `IntAccX 2.68`。

得到 sigma 向量后，将其与试探向量相乘，构造约化空间的哈密顿矩阵。每次迭代只把新的向量乘积追加到原矩阵的行列边缘，无需重新构造整个矩阵。参数 `NDav` 既决定哈密顿矩阵的最大维数（$N_DN_R$），也控制试探向量和 sigma 向量所需的内存。该参数还会影响收敛，详见 {ref}`sec:spectroscopyproperties.eom.theory.conv`。

(sec:spectroscopyproperties.eom.theory.nonsymmetric)=
### 非对称本征值问题的求解

构造哈密顿矩阵后，程序调用非对称矩阵本征值求解器，因此得到的本征值可能为复数。实际计算中很少出现这种情况，一旦出现，通常表明计算存在某种问题。程序会发出警告，但如果仅在个别迭代步出现，计算仍有可能正常完成。

若已启用根跟踪（即将 `RootHoming` 设为 true），程序会将本次迭代所得本征向量与上次的比较，计算新旧向量的重叠，以便在发生根翻转时跟踪各本征向量。如果后续迭代不再更新已收敛的根（见下一节），就必须跟踪根的次序变化，尤其是已收敛根与未收敛根互换的情形。对角化后即可计算 Ritz 向量和残差。

(sec:spectroscopyproperties.eom.theory.conv)=
### 收敛、重启、预条件处理与子空间扩展

满足基于残差范数平方的判据时，程序即判定收敛。关键词 `CheckEachRoot` 决定如何应用这一判据。取 true（默认值）时，程序分别检查各根的残差范数平方是否收敛，因为各根的收敛速度不同。某个根一旦收敛，程序便不再为其生成新的试探向量。因此，EOM 迭代会逐步加快，直至重启。可以关闭逐根收敛检查，但不建议这样做。关闭后，程序以所有根的残差范数平方的最大值判断收敛。由于每次迭代都保留所有向量，各次迭代的耗时大致相同。不过，这种做法可能导致数值不稳定，因为某些根的残差可能非常接近零，此时尝试生成与这些残差正交的新向量可能引发严重的数值问题。建议采用默认设置，将 `CheckEachRoot` 和 `RootHoming` 均设为 true。若 `CheckEachRoot` 为 false，也应将 `RootHoming` 设为 false，否则当 `NDav` 过小时可能出现问题。为获得收敛结果，Davidson 法的残差收敛阈值可以比基态 CC 的残差收敛阈值更宽松。将 `DTol` 设为 1e-5，几乎总能得到充分收敛的能量。

关键词 `NDav` 决定何时重启 Davidson 算法。值太小可能导致收敛缓慢，太大则可能耗用过多内存或磁盘空间。默认值为 20，目的是尽量无需重启，或至多重启一次。通常只有计算资源有要求时才应更改。不过，芯层电离或芯层激发计算往往需要较大的 `NDav`。重启时，所有根的 Ritz 向量均被复制为新的试探向量并正交归一化，但只为尚未收敛的根生成新方向。因此，重建展开空间后的第一步约耗费初始一步的 1–2 倍计算量。

新方向（试探向量）由预条件处理后的残差向量生成。若不施加预条件处理（即取单位矩阵为预条件器），算法就退化为性能较差的 Lanczos 算法。将 `DoLanczos` 设为 true 即采用此方式。Lanczos 算法收敛比 Davidson 慢数倍，主要用于调试，不建议常规使用。原始 Davidson 预条件器是一个对角矩阵的逆，其对角元为哈密顿矩阵相应对角元与当前根的近似本征值之差。为简明起见，以闭壳层 RHF 实现为例。若 $R_{ia}$ 和 $R_{ijab}$ 分别为单激发和双激发振幅的元素，则更新向量（$T_{ia}$、$T_{ijab}$）中单激发部分为

$$T_{ia}=\frac{R_{ia} }{D_{ia}+\mathcal{E}_R}$$

双激发部分为

$$T_{ijab}=\frac{R_{ia} }{D_{ijab}+\mathcal{E}_R}$$

其中，$D_{ia}$ 和 $D_{ijab}$ 与相应的哈密顿矩阵对角元有关，可以是它们的近似值。最简单的做法是用 Fock 矩阵对角元（即轨道能）构造 $D_{ia}=\varepsilon_a-\varepsilon_i$ 和 $D_{ijab}=\varepsilon_a+\varepsilon_b-\varepsilon_i-\varepsilon_j$。以下做法可得到略好的预条件器：对单激发采用精确的 CIS 对角元 $D_{ia}=\varepsilon_a-\varepsilon_i+\overline{g}_{iiaa}$，其中最后一项为相应的反对称化积分；双激发则取 $D_{ijab}=D_{ia}+D_{jb}$。这是默认设置。将 `UseCISUpdate` 设为 false 即可恢复仅用 Fock 矩阵的简单初猜。

预条件处理后，先使所得向量与已有试探向量正交，再对这些新向量作相互正交归一化。除非重启，试探向量一经生成便保持不变，因此正交归一化时只需计算重叠矩阵的新增元素。求逆及其他除法步骤的数值阈值由参数 `OTol` 控制。输出信息的详略由关键词 `PrintLevel` 控制。省略该关键词或将其设为 2 时，仅输出基本迭代信息。设为 3 时输出详细迭代信息，如需各步骤的耗时，建议使用此值。设为 4 或更大值时，其他子程序也会输出大量附加信息。

默认求解器采用多根 Davidson 算法。将 `DoRootwise` 和 `FollowCIS` 均设为 true 可启动单根求解器；请求大量根时，单根求解器更稳定。

(sec:spectroscopyproperties.eom.theory.properties)=
### RHF EOM 实现中的性质计算

当前的 RHF EOM 实现仅支持计算跃迁矩。按照 Stanton 和 Bartlett 提出的方法，跃迁矩按类似于 CI 的期望值形式计算。右跃迁密度和左跃迁密度定义为

$$\rho_{pq}^{Gr\rightarrow Ex} =\langle\phi_{0}|(1+\Lambda)[e^{-T}\{p^{+}q^{-}\}e^{T},R]|\phi_{0}\rangle$$

$$\rho_{pq}^{Ex\rightarrow Gr} =\langle\phi_{0}|Le^{-T}\{p^{+}q^{-}\}e^{T}|\phi_{0}\rangle$$

上式中，$\Lambda$ 为基态左向量，只需求解一次。$L$ 为各根的左向量，须逐根求解。得到左右向量后，即可构造左右跃迁密度，并按下式计算振子强度

$$f=\frac{2}{3}\varepsilon|\mu_{pq}\rho_{pq}^{Ex\rightarrow Gr}||\mu_{pq}\rho_{pq}^{Gr\rightarrow Ex}|$$

默认的振子强度计算对 $\Lambda$ 采用线性近似，而 $L$ 向量由对应 $R$ 向量的广义逆求得。相对于能量计算，这一近似不需额外计算量，精度与精确振子强度计算相近；后者的成本至少为能量计算的两倍。如需精确的 EOM-CC 跃迁矩，可将 `DoLeft` 和 `DoTDM` 设为 true。注意，UHF EOM-CCSD 方法尚未实现跃迁矩计算。

(sec:spectroscopyproperties.eom.use)=
## 基本用法

EOM-CCSD 例程属于 ORCA 程序包的 `orca_mdci` 模块。若已设置相应标志和根数，程序会在耦合簇计算成功完成后调用该例程。下章将介绍 EOM 例程的总体流程和输入参数。对于 RHF 或 UHF 参考波函数，可分别用 EE-EOM-CCSD、IP-EOM-CCSD 和 EA-EOM-CCSD 计算激发能、电离势和电子亲和能。目前可用的简单输入关键词如下：

```orca
!EOM-CCSD      # same as !EE-EOM-CCSD
!EE-EOM-CCSD   # EOM for electronically excited states
!IP-EOM-CCSD   # IP version
!EA-EOM-CCSD   # EA version
```

执行 EOM 计算最简单的方法是使用关键词 `EOM-CCSD` 并指定所需的根数：

```{literalinclude} ../../orca_working_input/C05S07_162.inp
:language: orca
```

上述输入按默认设置调用 EOM 例程。主要输出是激发能列表，并附有各态的其他数据。该输入得到如下输出：

```orca
----------------------
EOM-CCSD RESULTS (RHS)
----------------------

IROOT=  1:  0.147823 au     4.022 eV   32443.5 cm**-1
  Amplitude    Excitation
   0.107945     4 ->   8
   0.665496     7 ->   8
   0.104633     7 ->   8     6 ->   8
  Ground state amplitude:  0.000000
Percentage singles character=     92.32

IROOT=  2:  0.314133 au     8.548 eV   68944.3 cm**-1
  Amplitude    Excitation
   0.671246     7 ->   9
  Ground state amplitude: -0.000000
Percentage singles character=     90.42

IROOT=  3:  0.343833 au     9.356 eV   75462.6 cm**-1
  Amplitude    Excitation
  -0.670633     5 ->   8
  -0.112538     6 ->   8     5 ->   8
  Ground state amplitude:  0.000000
Percentage singles character=     92.00

IROOT=  4:  0.364199 au     9.910 eV   79932.5 cm**-1
  Amplitude    Excitation
   0.102777     4 ->  10
  -0.484661     6 ->   8
   0.438311     7 ->  10
  -0.167512     6 ->   8     6 ->   8
  Ground state amplitude: -0.021060
Percentage singles character=     87.22

IROOT=  5:  0.389398 au    10.596 eV   85463.0 cm**-1
  Amplitude    Excitation
   0.646812     4 ->   8
  -0.122387     7 ->   8
   0.171366     7 ->   8     6 ->   8
  Ground state amplitude:  0.000000
Percentage singles character=     87.47

IROOT=  6:  0.414587 au    11.281 eV   90991.4 cm**-1
  Amplitude    Excitation
  -0.378418     6 ->   8
  -0.537292     7 ->  10
  -0.124246     6 ->   8     6 ->   8
  Ground state amplitude: -0.061047
Percentage singles character=     89.13

IROOT=  7:  0.423861 au    11.534 eV   93026.7 cm**-1
  Amplitude    Excitation
   0.673806     7 ->  11
  Ground state amplitude:  0.000000
Percentage singles character=     93.14

IROOT=  8:  0.444201 au    12.087 eV   97490.8 cm**-1
  Amplitude    Excitation
   0.664877     6 ->   9
   0.130475     6 ->   9     6 ->   8
  Ground state amplitude: -0.000000
Percentage singles character=     87.17

IROOT=  9:  0.510514 au    13.892 eV  112044.8 cm**-1
  Amplitude    Excitation
  -0.665791     6 ->  10
   0.114259     6 ->  15
  -0.124374     6 ->  10     6 ->   8
  Ground state amplitude: -0.000000
```

可分别用关键词 `IP-EOM-CCSD` 和 `EA-EOM-CCSD` 调用 IP 和 EA 版本。对于开壳层体系（UHF 参考波函数），IP/EA-EOM-CCSD 计算还需一个关键词。在 %mdci 块中将 `DoAlpha` 设为 true，即可进行移去（IP）或附加（EA）一个 $\alpha$ 电子的计算。将 `DoBeta` 设为 true，则选择移去或附加一个 $\beta$ 电子的 IP/EA 计算。注意，`DoAlpha` 和 `DoBeta` 不能同时为 true。若输入中未指定这两个关键词，则默认按 `DoAlpha` 为 true 进行计算。下面给出一个简单的 UHF IP-EOM-CCSD 输入示例，用于计算移去一个 $\alpha$ 电子的情形。

```orcainput
! IP-EOM-CCSD cc-pVDZ 
%mdci
  DoAlpha true
  NRoots 7
end

*xyz 0 3
  O      0.0 0.0 0.0
  O      0.0 0.0 1.207
*
```

(sec:spectroscopyproperties.excitedstates.eom.capabilities)=
### 功能

目前，EOM 例程可计算闭壳层和开壳层体系的激发态、电离态和电子附着态，两类体系分别采用 RHF 和 UHF 参考波函数。该例程支持串行和并行计算。该方法也可在反变换 PNO 和 DLPNO 框架下使用，因而可用于大分子计算，见 {ref}`sec:spectroscopyproperties.dleom` 节和 {ref}`sec:spectroscopyproperties.excitedstates.dlpnoeom` 节。对于闭壳层体系（RHF），在 %mdci 块中将关键词 `CCSD2` 设为 true，可调用计算量随体系规模增长较慢的版本。该版本是常规 EOM-CCSD 的二阶近似。目前，计算提供的最有用信息是激发能、电离势或电子亲和能列表。闭壳层 EE-EOM-CCSD 实现还可计算从基态到激发态的跃迁矩。

(sec:spectroscopyproperties.eom.memory)=
## 内存管理

耦合簇例程提供的最重要数据是基态能量、基态波函数和分子积分。随后用这些积分构造“缀饰”积分容器。由于缀饰量在计算过程中保持不变，EOM 方程可高效地进行因式分解。大多数容器写入磁盘，具有三个外部指标的积分容器可能例外。如果内存充足，该容器和求解器文件均可保留在内存中。程序按重要性依次尝试为各文件分配内存，内存放不下的文件写入磁盘。分配顺序如下：1. 残差向量，2. Ritz 向量，
3. 具有三个外部指标的积分，4. sigma 向量，5. 态向量（试探向量），如下例所示：

```orca
--------------------------------
AUTOMATIC CHOICE OF INCORE LEVEL
--------------------------------

Memory available                           ...   6512.00 MB
Memory needed for Residual-vectors         ...     71.27 MB
Memory needed for Ritz-vectors             ...     71.27 MB
Memory needed for 3-ext integrals          ...     92.05 MB
Memory needed for Sigma-vectors            ...   1425.31 MB
Memory needed for State-vectors            ...   1425.31 MB
 -> Final InCoreLevel    ... 5
```

关键词 `MaxCore` 指定的内存有一半分配给这五类数据。在上例中，全部数据均可放入内存。注意，这些只是内存占用最大的数据，分配内存时最好留有余量。

估算所需内存时应注意，对于闭壳层体系，残差向量和 Ritz 向量所需的内存与 $N_RN_PN_V^2$ 成正比，具有三个外部指标的积分所需的内存与 $N_RN_ON_V^3$ 成正比，sigma 向量和试探向量所需的内存与 $N_DN_RN_PN_V^2$ 成正比。其中，$N_O$ 和 $N_V$ 分别为占据轨道数和虚轨道数，$N_P=\frac{N_O(N_O+1) }{2}$ 为占据轨道对数，$N_R$ 为根数，$N_D$ 为约化空间的最大维数。关键词 `NRoots` 设置 $N_R$，`NDav` 决定 $N_D$。根据我们的经验，最应优先保留在内存中的数据恰好占用内存最少。建议使用 `KCOpt AOBLAS`，因为该选项的内存需求最低。

注意，在 UHF EE-EOM-CCSD 实现中，残差向量和 Ritz 向量所需的内存与 $N_R(N_{P_{\alpha} }N_{V_{\alpha} }^2 + N_{P_{\beta} }N_{V_{\beta} }^2 + N_{O_{\alpha} }N_{O_{\beta} }N_{V_{\alpha} }N_{V_{\beta} })$ 成正比，具有三个外部指标的积分所需的内存与 $N_R(N_{O_{\alpha} }N_{V_{\alpha} }^2 + N_{O_{\beta} }N_{V_{\beta} }^2 + N_{O_{\alpha} }N_{V_{\alpha} }N_{V_{\beta} }^2 + N_{O_{\beta} }N_{V_{\beta} }N_{V_{\alpha} }^2)$ 成正比，sigma 向量和试探向量所需的内存与 $N_DN_R(N_{P_{\alpha} }N_{V_{\alpha} }^2 + N_{P_{\beta} }N_{V_{\beta} }^2 + N_{O_{\alpha} }N_{O_{\beta} }N_{V_{\alpha} }N_{V_{\beta} })$ 成正比。其中，$N_{O_{\alpha} }$、$N_{O_{\beta} }$、$N_{V_{\alpha} }$ 和 $N_{V_{\beta} }$ 分别为 α 占据轨道数、β 占据轨道数、α 虫轨道数和 β 虚轨道数，$N_{P_{\alpha} }=\frac{N_{O_{\alpha} }(N_{O_{\alpha} }-1) }{2}$ 和 $N_{P_{\beta} }=\frac{N_{O_{\beta} }(N_{O_{\beta} }-1) }{2}$ 分别为 α 和 β 占据轨道对数。

(sec:spectroscopyproperties.eom.tips)=
## EOM-CC 计算技巧

-   COSX 近似可显著减少内存占用、磁盘占用和计算时间，精度几乎没有损失{cite}`Dutta2016COSX`。因此，大规模计算的首选设置应包括 `DoCOSXEOM true`、`DoAOX3e true` 和 `KCOpt KC_AOBLAS`（注意，在 UHF 实现中，`KC_AOX` 是 `KCOpt` 唯一可用的选项）。

-   ORCA 的 EOM-CC 程序提供三种 Davidson 求解器。默认的多根求解器同时优化所有根，收敛最快，尤其适合只需求解大分子少数几个根的情况。但所需根数超过 10 时，多根求解器可能遇到数值问题。此时可设置 `DoRootwise true`，调用逐根求解器。单根求解器非常稳定，所需根数较多时应采用这一求解器，但它比多根求解器收敛慢。RHF 实现还提供分批求解器，每批同时优化一部分根。设置 `NRootsPerBatch true` 即可调用，其稳定性和收敛速度介于多根与单根求解器之间。

-   若 EOM 迭代在 50 轮内未收敛，可尝试调大 `%mdci` 块中的 `MaxIter`，提高迭代次数上限。也可尝试增大 `NDav`，以扩大 Davidson 求解器的 Krylov 空间维数，这通常有助于加快收敛。但若将 `NDav` 设为大于 200 的值，计算开销可能高到难以承受，尤其是内存需求。

-   采用收敛阈值 `DTol 1e-5`（Davidson 迭代收敛）和 `STol` `1e-7`（基态 CCSD 收敛）通常可得到充分收敛的能量，适用于大多数情况。

-   常规 Davidson 求解器通常给出能量最低的解。对于 EOM-CC 的 IP 和 EA 版本，若指定较多的根，该方法还可能给出以双激发为主的根（即所谓的卫星态）。若关注低能 Koopmans 型 IP 态和 EA 态，可将 `FollowCIS` 设为 true，使程序跟踪由 Fock 算符给出的初始猜测。

(sec:spectroscopyproperties.eom.options)=
## 完整关键词列表
```{index} EOM-CCSD 关键词
```

EOM-CC 的简单输入关键词汇总于 {numref}`tab:spectroscopyproperties.eom.options.simple`。UHF EOM-CC 的 `%mdci` 块输入关键词汇总于 {numref}`tab:spectroscopyproperties.eom.options.uhfmdciblock`。RHF EOM-CC 的 `%mdci` 块输入关键词汇总于 {numref}`tab:spectroscopyproperties.eom.options.rhfmdciblock`。

(tab:spectroscopyproperties.eom.options.simple)=
:::{table} EOM-CC 的简单输入关键词
:class: footnotesize
| 关键词       | 说明                              |
|:--------------|:-----------------------------------------|
| `EOM-CCSD`    | 同 `EE-EOM-CCSD`                    |
| `EE-EOM-CCSD` | 用于计算电子激发态的 EOM-CC |
| `IP-EOM-CCSD` | IP 版本                               |
| `EA-EOM-CCSD` | EA 版本                               |
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.6}
:::

(tab:spectroscopyproperties.eom.options.rhfmdciblock)=
:::{flat-table} RHF EOM-CC 的 `%mdci` 块输入关键词（括号内为默认值）。
:class: footnotesize
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `DoEOM` (false)
  - `true/false`
  - 是否执行 EOM 计算
* - `UseEOMOptS` (true)
  - `true/false`
  - 单激发是否使用优化的 sigma 例程
* - `UseEOMOptD` (true)
  - `true/false`
  - 双激发是否使用优化的 sigma 例程
* - `NDav` (20)
  - `<int>`
  - 约化空间的最大维数（即 20×NRoots）
* - `CCSD2` (false)
  - `true/false`
  - 是否使用计算标度较低的 CCSD(2) 近似
* - `CheckEachRoot` (true)
  - `true/false`
  - 是否分别检查每个根的收敛性
* - `RootHoming` (true)
  - `true/false`
  - 是否启用根跟踪
* - `DoLanczos` (false)
  - `true/false`
  - 是否以 Lanczos 法代替 Davidson 法
* - `UseCISUpdate` (true)
  - `true/false`
  - 是否使用 CIS 对角元更新向量
* - `NInits` (0)
  - `<int>`
  - 初猜的根数；若为 0，则使用预设值
* - `DRESS3ES` (true)
  - `true/false`
  - 预先构造单激发的外部缀饰项，还是在需要时计算
* - `DRESS3ED` (false)
  - `true/false`
  - 预先构造双激发的外部缀饰项，还是在需要时计算
* - `DOCOSXEOM` (false)
  - `true/false`
  - EOM 的外部交换项是否使用 COSX 近似
* - `DOAOX3E` (false)
  - `true/false`
  - 是否采用 COSX 近似计算含 4 个外部指标的项对含 3 个外部指标的中间量的贡献？
* - `DoRootwise` (false)
  - `true/false`
  - 是否逐根求解；根数较多时更稳定
* - `DoTDM` (false)
  - `true/false`
  - 是否计算默认的跃迁矩
* - `Doleft` (false)
  - `true/false`
  - 是否计算精确左向量
* - `NRootsPerBatch` (1)
  - `<int>`
  - 同时计算的根数
* - `FOLLOWCIS` (false)
  - `true/false`
  - 是否跟踪初始单激发猜测
* - `DoCore` (true)
  - `true/false`
  - 是否从芯层轨道出发计算电离或激发
* - `CoreHole` (0)
  - `<int>`
  - 指定发生电离或激发的芯层轨道
* - `CVSEP` (false)
  - `true/false`
  - 是否将芯层轨道与价层轨道分离
* - `DTol` (1e-5)
  - `<real>`
  - EOM 残差阈值的默认值
* - `NRoots` (9)
  - `<int>`
  - 根数
* - `OTol` (1e-14)
  - `<real>`
  - 正交化阈值
* - `KCOpt`
  - 
  - 构造外部交换项的方法
* -
  - `KC_MO`
  - 
* -
  - `KC_AOX`
  - 请求精确计算跃迁密度矩阵（TDM）时使用
* -
  - `KC_AOBLAS`
  - 效率最高
* - `PrintLevel` (3)
  - `<int>`
  - 输出信息的详细程度
* - `MaxCore` (500)
  - `<int>`
  - 内存总量
:::

:::{raw} latex
\endgroup
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.6}
:::

(tab:spectroscopyproperties.eom.options.uhfmdciblock)=
:::{flat-table} UHF EOM-CC 的 `%mdci` 块输入关键词（括号内为默认值）。
:class: footnotesize
:header-rows: 1

* - 关键词
  - 选项
  - 说明
* - `DoEOM` (false)
  - `true/false`
  - 是否执行 EOM 计算
* - `DoAlpha` (false)
  - `true/false`
  - 是否移去或附着一个 α 电子（IP/EA 计算）
* - `DoBeta` (false)
  - `true/false`
  - 是否移去或附着一个 β 电子（IP/EA 计算）
* - `NDav` (20)
  - `<int>`
  - 约化空间的最大维数（即 20×NRoots）
* - `UseQROs` (false)
  - `true/false`
  - 是否使用准限制性轨道（QRO）
* - `CheckEachRoot` (true)
  - `true/false`
  - 是否分别检查每个根的收敛性
* - `RootHoming` (true)
  - `true/false`
  - 是否启用根跟踪
* - `DoLanczos` (false)
  - `true/false`
  - 是否以 Lanczos 法代替 Davidson 法
* - `DoOlsen` (false)
  - `true/false`
  - 是否以 Olsen 法代替 Davidson 法
* - `UseCISUpdate` (true)
  - `true/false`
  - 是否使用 CIS 对角元更新向量
* - `NInits` (0)
  - `<int>`
  - 初猜的根数；若为 0，则使用预设值
* - `DOCOSXEOM` (false)
  - `true/false`
  - EOM 的外部交换项是否使用 COSX 近似
* - `DOAOX3E` (false)
  - `true/false`
  - 是否采用 COSX 近似计算含 4 个外部指标的项对含 3 个外部指标的中间量的贡献？
* - `DoRootwise` (false)
  - `true/false`
  - 是否逐根求解；根数较多时更稳定
* - `NRootsPerBatch` (1)
  - `<int>`
  - 同时计算的根数
* - `FOLLOWCIS` (true)
  - `true/false`
  - 是否跟踪初始单激发猜测
* - `DTol` (1e-5)
  - `<real>`
  - EOM 残差阈值的默认值
* - `NRoots` (9)
  - `<int>`
  - 根数
* - `OTol` (1e-14)
  - `<real>`
  - 正交化阈值
* - `KCOpt`
  - `KC_AOX`
  - 用 AO 交换处理四外部指标贡献
* - `PrintLevel` (3)
  - `<int>`
  - 输出信息的详细程度
* - `MaxCore` (500)
  - `<int>`
  - 内存总量
:::
:::{raw} latex
\endgroup
:::
