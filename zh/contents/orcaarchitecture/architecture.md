(sec:orcaarchitecture.architecture)=
# ORCA 的程序架构
```{index} ORCA 的程序架构
```

本章介绍 ORCA 内部结构的主要特点。使用 ORCA 进行计算并不要求了解这些细节，但熟悉其结构有助于理解程序依次调用哪些模块，以及为什么要按这样的顺序调用。

(sec:orcaarchitecture.architecture.sourcecode)=
## ORCA 源代码的结构

ORCA 源代码大体分为三部分：

1. 主程序。
2. “ORCA 工具库”的代码。
3. 各个模块的代码。

ORCA 工具库的代码编译成一个库文件，再与所有 ORCA 模块链接。各模块都可以使用库中的全部功能，但不应链接或使用主程序或其他模块中的代码。这种代码组织方式使各模块易于维护，同时避免形成复杂而不必要的相互依赖，以免日后无法用新代码替换模块。

(sec:orcaarchitecture.architecture.shellstructure)=
## ORCA 的分层结构

从代码的整体组织和信息流来看，ORCA 可视为一个分层结构。每一层都是功能明确的软件层，与上、下相邻层之间均有定义清晰的接口。

(fig:orcaarchitecture.architecture.shellstructure)=
:::{figure} ../../images/orcashells.jpg
:width: 6.3in
:height: 3.309615048118985in
ORCA 的分层结构。
:::

最底层是 SHARK 积分程序包。作为程序的计算核心，它承担大多数计算密集型任务，几乎所有涉及基函数积分的工作都由它完成。这包括计算全部单电子和双电子积分、构造 Fock 矩阵及类 Fock 矩阵，以及针对各种基组和积分核进行积分变换。SHARK 的大部分代码独立于 ORCA 源代码的其余基础设施。

SHARK 之上是 ORCA 自身的源代码层。ORCA 通过接口与用户交互，并协调计算的整个流程。目前，它也承担一些计算密集型任务，例如构造、对角化和处理 Fock 算符，求解大型线性方程组，以及在电子相关计算中构造 sigma 向量、密度等。ORCA 通过少数驱动例程与 SHARK 交互。这些驱动例程既使用 ORCA 自身的数据结构，也使用 SHARK 的基础设施。它们调用 SHARK 的原生函数（ORCA 仅在少数位置直接调用 SHARK）。驱动例程尤为重要的职责是协调各种近似处理，包括所需的基组、辅助基组、网格、积分近似、溶剂化、相对论效应和点电荷等。

将这些重要且容易出错的任务集中在一组文档完备的例程中，使开发者可以清楚地定位并妥善维护程序的核心功能。

ORCA 软件层之上是协调工作流的工具。工作流通常包含多个相互依赖的计算步骤，各步结果最终组成一个有化学意义的结果。例如，可以先用某个 DFT 泛函优化几何结构，在同一水平上计算零点能校正和热力学校正，再进行耦合簇单点计算。还可以视需要在 MP2 水平上校正内层电子相关，或外推至完备基组极限。工作流工具既可处理这类任务，也可在分子测试集上运行系列计算，或对同一测试体系更换泛函、基组等计算选项。ORCA 内置的 Compound 脚本语言为组织和执行这些任务提供了丰富的功能。在商业软件方面，FAccTs 开发了功能强大且可靠的工作流管理工具 Weasel。

在最上层，可以设想有一个图形用户界面（GUI），帮助构建分子、运行计算和分析结果。目前 ORCA 没有专用 GUI，但已有多种免费或商业软件可与 ORCA 对接。`orca_2json` 接口和 ORCA 生成的性质文件为这种对接提供了便利。我们希望开放清晰的接口能鼓励 GUI 开发者不断改进与 ORCA 对接的图形界面，也不排除 ORCA 将来配备自身 GUI 的可能。

(sec:orcaarchitecture.architecture.mainmodule)=
## 主程序与模块的分工及调用顺序

ORCA 采用“主程序／模块”结构：主程序可以掌握每个模块的全部信息，而模块不应依赖有关主程序的信息。因此，整个 ORCA 作业的运行及用户交互都由主程序协调。主程序本身不应承担计算密集型任务，也不应自行执行并行化任务。

ORCA 首先读取并分析输入文件，然后由专门的 maincheck 例程检查输入是否合理。ORCA 各项功能的可能组合远多于实际可逐一检验的组合。经过多年的发展，maincheck 已能识别最常见的无效或相互矛盾的关键词组合，并采取适当措施，例如修改某些参数或中止作业。

maincheck 结束后，计算所用的基组和坐标均已确定。此时初始化 SHARK 积分程序包，由它承担后续大部分计算量较大的任务。

首先调用的模块是 `orca_startup`。它计算 HCORE 和重叠矩阵等单电子积分、RI 计算所需的度量矩阵，以及直接 SCF 所需的预筛选矩阵。采用常规积分算法时，它还可能计算双电子积分。

接下来调用 `orca_guess`，生成初始分子轨道，并由此构造初始密度矩阵。可用方案有多种，最常用的是采用模型密度初猜（`PModel`），或从先前的计算读取轨道（`MORead`）。后一种情况下，先前计算可以采用不同的几何结构、基组或两者兼有，但原子数目、种类和排列顺序必须与目标体系一致。

第三步，程序转入 SCF 或 CASSCF 模块（`orca_leanscf` 或 `orca_casscf`）。这些模块生成收敛的轨道、自洽场能量以及单粒子密度矩阵。密度矩阵存入统一管理密度的 `DensityContainer`。计算结束后容器仍保留，用户可以访问。

随后调用各种后 SCF 程序，如 `orca_mp2`、`orca_mdci` 或 `orca_autoci`。NEVPT2 和 CASPT2 则由集成在 `orca_casscf` 中的代码计算。这些程序可计算相关能、激发态等多种结果。

接下来的计算可以沿多条路径进行，例如几何优化、嵌入计算或分子动力学。这里不逐一介绍，而以 ORCA 中的分子性质计算为例说明。

(sec:orcaarchitecture.architecture.properties)=
## 分子性质的计算

对于分子性质计算，ORCA 采用了一套独具特色且高度统一的程序架构。它利用各类性质之间的共性，而这些共性与所用的底层电子结构方法无关。

ORCA 计算的性质可分为三类，其物理定义各不相同：

1. 响应性质，即可表示为总能量导数的性质。
2. QDPT 性质，即采用准简并微扰理论（QDPT）计算的性质。具体而言，在底层电子结构方法给出的若干个根所张成的空间中，对包含外场和相对论校正的哈密顿量进行对角化。
3. 激发态性质。目前这类性质指体系不同电子态之间的跃迁矩。

(sec:orcaarchitecture.architecture.properties.response)=
### 响应性质

许多性质可以写成总能量的导数。一阶性质为：

$$
X_{M}=\frac{\partial E}{\partial M}=\sum_{\mu\nu}P_{\mu\nu}^{\pm}\left\langle\mu\middle|\widehat{h}_{M}\middle|\nu\right\rangle
$$ (eqn:orcaarchitecture.architecture.properties.response.firstorder)

其中，$P_{\mu\nu}^{\pm}$ 为一阶电子密度（“+”）或自旋密度（“−”），$\widehat{h}_{M}$ 为描述目标性质的算符（如偶极矩算符），所用基组为 $\left\{\mu\right\}$。

二阶性质为：

$$
X_{MN}=\frac{\partial^{2}E}{\partial M\partial N}=\sum_{\mu\nu}P_{\mu\nu}^{\pm}\left\langle\mu\middle|\widehat{h}_{MN}\middle|\nu\right\rangle+\sum_{\mu\nu}\frac{\partial P_{\mu\nu}^{\pm}}{\partial N}\left\langle\mu\middle|\widehat{h}_{M}\middle|\nu\right\rangle
$$ (eqn:orcaarchitecture.architecture.properties.response.secondorder)

其中的关键量是 $\frac{\partial P_{\mu\nu}^{\pm}}{\partial N}$，即电子密度或自旋密度对微扰 $N$ 的一阶导数（或称“响应”）。可以证明，微扰 $M$ 与 $N$ 的次序不影响结果，因此可选择较便于计算响应密度的微扰。

需要强调的是，无论采用 Hartree-Fock、DFT、MP2、耦合簇、CASSCF 还是全 CI 波函数，响应性质方程都*总能*写成上述形式。

鉴于性质方程具有如此广泛的通用性，自然可以建立统一的程序架构，尽可能充分地利用这些共性。在 ORCA 中，所有密度和响应密度都集中存储于 `DensityContainer`。计算过程中会频繁访问该容器；计算结束后，它以 `BaseName.densities` 文件保留在磁盘上，可用于可视化。

从计算流程看，驱动性质计算的全部逻辑都在主程序中。主程序先驱动 SCF 计算，并按需驱动后 SCF 计算。完成后，SCF 程序汇总后续所需的性质积分信息，并调用性质积分程序 `orca_propint`。后者计算所需积分，将其存入另一个集中存储容器，即性质积分容器。

接着，主程序确定哪些性质需要响应密度，汇总相应微扰并调用响应模块。对于 SCF 波函数（HF 或 DFT），调用的是 `orca_scfresp`。它将所请求的微扰按实对称、虚反对称、三重态等类型分类，再同时求解各类微扰的响应方程。无论具体微扰为何，耦合微扰 SCF（CP-SCF）方程左侧所需的积分都相同，因此合并处理同类微扰远比逐个处理高效。对于 NMR 参数等需要分别处理各原子核所对应微扰的性质，效率提升尤其明显。

对于 MP2、CASSCF 或 AutoCI 等其他电子结构方法，相应模块可以在“响应模式”下运行。此时模块读取能量计算中已确定的振幅，将其与性质积分结合以生成响应密度，无须重新求解能量方程。

响应密度也存入密度容器。至此，计算实际性质所需的信息已经齐备，由 `orca_prop` 完成性质计算。

`orca_prop` 遍历密度容器，寻找适于计算所请求性质的密度。一旦找到合适的密度，或未扰动密度与响应密度的合适组合，即计算相应性质。例如，若在同一作业中进行了 SCF、MP2 和 CCSD 计算，并要求计算三种密度，`orca_prop` 就会计算三个偶极矩，将结果并排列出。

(fig:orcaarchitecture.architecture.properties.modules)=
:::{figure} ../../images/orcamodules.jpg
:width: 6.3in
:height: 4.725in
ORCA 中的模块。
:::

这种组织方式还有一个好处，即便于今后扩展。如果 ORCA 新增的方法能够生成密度，并在需要时生成响应密度，就可以直接计算该方法支持的全部相应性质，程序员无须为此增加代码。这也保证了各种性质的计算方式和输出格式一致。

全部性质计算的结果均存入统一的性质文件，计算结束后该文件将保留。用户可从性质文件或其转换得到的 JSON 文件中读取性质数据。

(sec:orcaarchitecture.architecture.properties.qdpt)=
### QDPT 性质

有些性质不作为能量导数计算，而是通过准简并微扰理论计算。该方法需要对以下 QDPT 矩阵进行对角化：

$$
Q_{IJ}=\left\langle\Psi_{I}^{SM}\middle|E_{I}\delta_{IJ}+\widehat{H}_{SOC}+\widehat{H}_{SS}+\widehat{H}_{LB}+\ldots\middle|\Psi_{J}^{S'M'}\right\rangle
$$ (eqn:orcaarchitecture.architecture.properties.qdpt.matrix)

这里，$\left|\Psi_{I}^{SM}\right\rangle$ 表示给定电子结构方法产生的根，其能量为 $E_{I}$。只要该方法能够计算激发态，就可以使用其根，例如 TD-DFT 根、CASSCF 根、经 NEVPT2 或 CASPT2 能量校正的 CASSCF 根、MRCI 根或 EOM-CCSD 根等。$\widehat{H}_{SOC}$ 为自旋–轨道耦合（SOC）算符，$\widehat{H}_{SS}$ 为电子–电子自旋–自旋耦合算符，$\widehat{H}_{LB}$ 为分子塞曼算符，依此类推。实际计算中只求主分量 $M=S$（即 $\Psi_{I}^{SS}$），所需矩阵元通过 Wigner-Eckart 定理生成。

对角化得到复值相对论本征态，它们是非相对论或标量相对论本征态的线性组合。由这些本征态可以计算相对论密度或跃迁密度，进而计算磁性质、相对论光谱或磁光谱。

实际上只能计算有限个根，因此该方法存在截断误差。不过，已有结果表明，只要底层电子结构方法能给出合理结果，QDPT 算得的性质通常与实验数据符合得很好。

ORCA 以统一的程序架构计算所有 QDPT 性质，因此结果的输出和报告格式也保持一致。

(sec:orcaarchitecture.architecture.properties.excitedstate)=
### 激发态性质

与 QDPT 架构密切相关的是单光子光谱（[OPS](#sec:spectroscopyproperties.ops)）架构。它以一组跃迁密度为输入，协调跃迁矩的计算。这些密度既可以预先存储在磁盘上，也可以在计算过程中即时生成。与 QDPT 架构类似，ORCA 中所有能生成激发态的模块均以一致的方式生成这些跃迁矩。

精确的场–物质耦合哈密顿量为：

$$A(\mathbf{r},t)=-A_{0}\varepsilon\exp(i\mathbf{kr}-\omega t)$$ (eqn:orcaarchitecture.architecture.properties.excitedstate.fieldmatter)

其中，$\mathbf{k}$ 是频率为 $\omega$ 的辐射的波矢，$\varepsilon$ 表示其偏振，$A_{0}$ 为辐射强度，$\mathbf{r}$ 为电子坐标，$t$ 为时间。

计算矩阵元 $\left\langle\Psi_{I}^{SM}\middle|\sum_{i}{A(\mathbf{r}_{i},t)}\middle|\Psi_{J}^{S'M'}\right\rangle$ 即可得到精确的场–物质跃迁矩。要进行此计算，可在相应的 ORCA 输入块中设置 `DoFullSemiClassical = true`。

对余弦项进行级数展开，可得到熟悉的电偶极、电四极、磁偶极等贡献。值得注意的是，直接计算电偶极项得到的是规范无关的“速度”形式。它与更常见的“长度”形式的偶极矩阵元满足如下关系：

$$
\left\langle\Psi_{I}^{SM}\middle|\sum_{i}\mathbf{p}_{i}\middle|\Psi_{J}^{S'M'}\right\rangle=\frac{-i}{\hslash}(E_{J}-E_{I})\left\langle\Psi_{I}^{SM}\middle|\sum_{i}\mathbf{r}_{i}\middle|\Psi_{J}^{S'M'}\right\rangle
$$ (eqn:orcaarchitecture.architecture.properties.excitedstate.dipoleforms)

如果采用的电子结构方法满足一定条件，那么在完备基组极限下，用长度形式和速度形式计算的跃迁矩应当一致。在实际计算中，即使用很大的基组，两者往往仍有明显差异。

若要计算电跃迁矩的长度形式和速度形式以及更高阶矩，可以使用以下关键词：

```orca
DoDipoleLength   = true
DoDipoleVelocity = true
DecomposeFosc    = true
```

将这些关键词写入启动相应激发态计算的 ORCA 输入块即可。
