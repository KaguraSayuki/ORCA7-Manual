```{index} ΔSCF, DeltaSCF
```

(sec:spectroscopyproperties.deltascf)=
# DeltaSCF

在平均场 DFT 框架下描述电子激发态时，除含时 DFT 外，还可采用不显含时间的 `DeltaSCF` 方法。乙烯分子是光化学研究的典型体系；在描述其避免交叉和锥形交叉的拓扑结构时，已有研究表明，该方法优于采用常见线性响应绝热近似的 TDDFT {cite}`Schmerwitz2022`。对于电荷转移激发态，TDDFT 的绝对误差随电荷转移距离增大而迅速增加，而 `DeltaSCF` 对不同距离能给出均衡的描述 {cite}`Selenius2024`。

通常用 SCF 过程求电子基态，该态对应于能量曲面上相对于电子轨道旋转自由度的一个极小点。$\Delta$SCF 的思路是使计算收敛到电子能量曲面上能量较高的解（通常为鞍点），从而得到电子激发态的平均场描述。仅构造接近目标激发态的初猜，再采用常规 SCF 方法，通常不足以得到所需的解。因此，人们发展了多种策略，并在 ORCA 中加以实现，使 SCF 收敛至目标鞍点，避免所谓的变分坍塌，即收敛到非目标的低能解。

Peter Gill 课题组提出的最大重叠法（MOM）简单且往往有效 {cite}`gilbert_self-consistent_2008`。ORCA 还提供采用有限内存对称秩一拟牛顿法的 SOSCF 优化技术，以及广义模式跟随法，两者均可系统地收敛到鞍点解。在先冻结后释放的 SOSCF 策略中，可以通过约束优化改进激发态初猜。$\Delta$SCF 也称为“用于电子激发态的轨道优化 DFT”{cite}`Hait2021` 或“激发态平均场理论”{cite}`Hardikar2020`。

{numref}`fig:deltascf_basics` 示意了 $\Delta$SCF 中一般的 HOMO-LUMO 激发过程。首先通过常规 SCF 计算得到基态，然后改变占据数，使其偏离构造原理所规定的填充顺序，以表示所需的激发。对于 HOMO-LUMO 激发，将两个自旋通道之一的 HOMO 置空，并占据该通道的 LUMO。将这一非构造原理占据方式与基态轨道一起用作初猜，进行变分鞍点搜索，即得 $\Delta$SCF 激发态解。

(fig:deltascf_basics)=
:::{figure} ../../images/deltascf_basics.*
用 $\Delta$SCF 描述 HOMO-LUMO 激发态的示意图。
:::

利用 ORCA 的 `DeltaSCF`，可以**指定** SCF 收敛至 HOMO/LUMO 激发态。轨道充分弛豫后即得到该激发态；计算可计入各种贡献，例如 VV10 相关能或用于描述溶剂化的 CPCM。由于波函数经过变分优化，Hellmann–Feynman 定理成立，可以求得能量对核坐标的梯度，用于几何优化、分子动力学模拟、反应路径计算，以及 ORCA 提供的其他几何结构搜索。此外，凡是 ORCA 可以用基态 SCF 密度计算的性质，也都可以用激发态 $\Delta$SCF 密度计算。

:::{important}
  在 DFT 框架中，$\Delta$SCF 用单行列式波函数表示各态。与基态 DFT 一样，激发态 DFT 在需要多行列式描述的情形下也可能遇到困难，处理此类体系时须注意这一点。

  例如，在以下情形中，这种描述较为合理：
  1. 激发态可用一个粒子–空穴相互作用描述。苯分子的 HOMO-LUMO 激发以及大多数 $\pi$-$\pi^{*}$ 激发态都**不满足**这一条件。
  2. 占据轨道与虚轨道在空间上分离，使相关的交换积分为零。例如某些 $n$-$\pi^{*}$ 态及长程电荷转移态。
  3. 闭壳层双激发态可用单行列式波函数表示。

  此外，$\Delta$SCF 波函数可能破坏哈密顿量的对称性，基态和激发态均是如此。开壳层单激发态本身会破坏自旋对称性，因而需要进行自旋纯化 {cite}`Ziegler1977`。
:::

(sec:spectroscopyproperties.deltascf.theory)=
## 理论

本节介绍 $\Delta$SCF 方法的理论基础。

(sec:spectroscopyproperties.deltascf.theory.lsr1)=
### SOSCF L-SR1 方法

在 $\Delta$SCF 中，要在能量曲面上寻找相对于电子轨道旋转自由度的驻点。这些自由度组成轨道旋转矩阵

$$
\boldsymbol{\kappa} = \begin{pmatrix}\boldsymbol{\kappa}_{\mathrm{oo}} = 0 &
\boldsymbol{\kappa}_{\mathrm{ov}}\\ -\boldsymbol{\kappa}_{\mathrm{ov}}^{+} &
\boldsymbol{\kappa}_{\mathrm{vv}} = 0\end{pmatrix}\,,
$$

其中，oo、ov 和 vv 分别表示 $\boldsymbol{\kappa}$ 中混合两个占据轨道、一个占据轨道与一个虚轨道、两个虚轨道的成对旋转矩阵块。驻点处的轨道系数为

$$
\mathbf{C}_{\mathrm{stat}} = \mathbf{C}_{0}e^{\boldsymbol{\kappa}}\,,
$$

相应的能量梯度为

$$
\frac{\partial E}{\partial \kappa_{ij}} = \frac{2 - \delta_{ij}}{2}\left[\int_{0}^{1}dte^{t\boldsymbol{\kappa}}\mathbf{L}e^{-t\boldsymbol{\kappa}}\right]_{ji} = \frac{2 - \delta_{ij}}{2}\left[\mathbf{L} + \frac{1}{2!}\left[\boldsymbol{\kappa}, \mathbf{L}\right] + \frac{1}{3!}\left[\boldsymbol{\kappa}, \left[\boldsymbol{\kappa}, \mathbf{L}\right]\right] + ...\right]_{ji}\,,
$$

等式右端是 Baker-Campbell-Hausdorff 公式的一个特例。该关系成立是因为 $\boldsymbol{\kappa}$ 所在的空间构成了其矩阵指数所属李群的李代数。对于 $\boldsymbol{\kappa}_{\mathrm{oo}}$ 和 $\boldsymbol{\kappa}_{\mathrm{vv}}$ 的所有元素，梯度恒为零，因此优化时无需将 $\boldsymbol{\kappa}$ 的这两个块作为自由度。由于 $e^{\boldsymbol{\kappa}}$ 必须是酉矩阵，$\boldsymbol{\kappa}$ 必须是反厄米矩阵，这又减少了优化中独立的轨道旋转自由度。

鞍点搜索从激发态初猜出发，采用能够构造不定近似 Hessian 矩阵的 L-SR1 拟牛顿优化器。为了提高效率和稳健性，同时使用以下标准 SOSCF 预条件器，并允许它取不定形式：

$$
\frac{\partial^{2}E}{\partial \kappa_{ij}^{2}} \approx 2\left(f_{j} - f_{i}\right)\left(\epsilon_{i} - \epsilon_{j}\right)\,,
$$

其中，$f_{i}$ 是轨道 $i$ 的占据数，$\epsilon_{i}$ 是其轨道能量。

(sec:spectroscopyproperties.deltascf.theory.gmf)=
### 广义模式跟随法

广义模式跟随法（GMF）{cite}`Schmerwitz2023,Schmerwitz2024b` 是一种更稳健但计算开销略高的鞍点搜索方法，可用于求取收敛的 $\Delta$SCF 激发态解。该方法通过修改梯度，将鞍点搜索转化为极小化问题：修改后的梯度对应于一个新的目标函数，其极小点位于原能量函数的目标鞍点。这样便可通过极小化定位所需激发态的鞍点，用稳健的 L-BFGS 优化器取代 L-SR1，并可采用正定预条件器。按此构造，优化不可能发生变分坍塌而落入其他低能解，因此 GMF 无需使用 MOM。为实施该方法，必须在计算开始时估计目标解的鞍点阶数 $n$，并在电子优化的每一步用有限差分 Davidson 法求电子 Hessian 矩阵最低的 $n$ 个本征值及其本征向量。

在每一步优化中，求得电子 Hessian 矩阵最低的 $n$ 个本征值对应的本征向量 $v_{i}$ 后，按下式计算修正梯度：

$$
g^{\mathrm{\,mod}} = g - 2\sum_{i = 1}^{n}v_{i}v_{i}^{\mathrm{T}}g\,.
$$

(sec:spectroscopyproperties.deltascf.theory.fr)=
### 先冻结后释放策略

对于难以收敛的情形，特别是激发伴随大量电荷转移时，可改用先冻结后释放的 SOSCF 策略 {cite}`Schmerwitz2025`，分两步使 DeltaSCF 收敛：

1. 进行约束优化，冻结所有参与激发的轨道，即占据数与按构造原理填充时不同的轨道。此时只需对未受约束的轨道进行极小化。

2. 按常规进行无约束优化。

第一步考虑激发后电子密度的一阶变化如何使未参与激发的轨道弛豫。可以把这一步看成精心构造初猜的过程，为第二步的激发态鞍点搜索提供良好的起点。

### 跃迁性质

跃迁性质通过跃迁密度矩阵计算。在 $\Delta$SCF 中，求跃迁密度矩阵时必须考虑不同态之间的非正交性。为此采用对应轨道，使态 $i$ 与态 $j$ 之间的重叠矩阵对角化。该重叠矩阵为

$$
\mathbf{S}_{ij} = \mathbf{C}_{i}^{T}\mathbf{S}_{\mathrm{AO}}\mathbf{C}_{j}\,.
$$

为求态 $i$ 与态 $j$ 的对应轨道 $\mathbf{C}^{\mathrm{cor}}$，先作奇异值分解

$$
\Sigma_{ij} = \mathbf{U}_{ij}^{T}\mathbf{S}_{ij}\mathbf{V}_{ij}
$$

则两组对应轨道分别为

$$
\mathbf{C}_{i}^{\mathrm{cor}} = \mathbf{C}_{i}\mathbf{U}_{ij}
$$

和

$$
\mathbf{C}_{j}^{\mathrm{cor}} = \mathbf{C}_{j}\mathbf{V}_{ij}\,.
$$

两态的重叠（标量）为

$$
S_{ij} = \prod_{n = 1}^{N_{\sigma}}\sigma_{n}^{ij}\,,
$$

其中，$N_{\sigma}$ 为奇异值 $\sigma_{n}^{ij}\,$ 的个数。接下来计算 $\mathbf{S}_{ij}$ 的对角余因子矩阵 $\mathbf{F}^{ij}$，其元素为

$$
\mathbf{F}_{nn}^{ij} = \frac{S_{ij}}{\sigma_{n}^{ij}}
$$

由此得到跃迁密度矩阵

$$
\mathbf{T}_{ij} = \left(\mathbf{C}_{i}^{\mathrm{cor}}\right)^{T}\mathbf{F}_{ij}\mathbf{C}_{j}^{\mathrm{cor}}
$$

上式适用于自旋限制性（RHF）形式。在自旋非限制性形式下，先分别计算 $\alpha$ 和 $\beta$ 自旋通道的跃迁密度矩阵，再按下式求总跃迁密度矩阵：

$$
\mathbf{T}_{ij} = S_{ij}^{\beta}\mathbf{T}_{ij}^{\alpha} + S_{ij}^{\alpha}\mathbf{T}_{ij}^{\beta}\,.
$$

### 透热耦合

可以采用最小分裂法 {cite}`kubas_electronic_2014` 或广义 Mulliken-Hush（GMH）法 {cite}`Cave1996` 等透热化方法计算透热耦合。在最小分裂法中，将 $\Delta$SCF 态近似视为同一哈密顿量的准绝热态，透热耦合为跃迁能的 $\frac{1}{2}$。这种方法要求电子转移前后的两个态可通过空间对称操作相互转换。在 GMH 方法中，通过令跃迁偶极矩为零实现透热化，所得透热耦合为

$$
H_{ij}^{\mathrm{GMH}} = \frac{\mu_{ij}\Delta E_{ij}}{\sqrt{\left(\Delta \mu_{ij}\right)^{2} + 4\left(\mu_{ij}\right)^2}}\,.
$$

例如，上述任一种透热耦合都可以用于 Marcus 理论以估算转移速率。需要注意，与 Hartree–Fock 波函数不同，Kohn–Sham 波函数是纯粹的辅助量，使用由其得到的透热耦合时应谨慎。

### 用 Auto$\Delta$SCF Compound 模块计算单光子吸收谱

由于 $\Delta$SCF 是态特异性方法，原则上，单光子吸收谱的每条谱线都需要单独设置一次计算，为自旋混合激发提供 *AlphaConf* 占据数字符串，并为自旋纯化所需的三重态计算提供相应的占据数字符串。为减少这项繁重的工作，ORCA 提供了 Auto$\Delta$SCF Compound 模块和配套的 Compound 脚本，可自动计算 $\Delta$SCF 单光子吸收谱、单条谱线以及广义 Mulliken-Hush 透热耦合。若只计算一条谱线，按常规为自旋混合激发提供 *AlphaConf* 占据数字符串即可；若同时要求自旋纯化，程序会自动确定相应的三重态激发。若计算整张光谱，程序会根据基态轨道能量自动确定各个占据数字符串，用户只需给出所需的激发数或轨道能量区间。关于 Auto$\Delta$SCF Compound 模块的详细说明见 {ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf`，Compound 脚本示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf`。

(sec:spectroscopyproperties.deltascf.examples)=
## 输入与示例

本节给出若干计算示例及相应输入。默认情况下，$\Delta$SCF 采用先冻结后释放法，不使用最大重叠法，并关闭 DIIS 和 TRAH，因为这两种优化器并非专为鞍点优化设计。

(sec:spectroscopyproperties.deltascf.examples.simple)=
### 示例一：甲醛的 HOMO-LUMO 激发态

首先从常规平面结构出发，使计算收敛到甲醛的第一激发态，并在该电子态上优化几何结构：

```orcainput
!PBE def2-TZVP Opt Freq DeltaSCF UHF DIIS
%scf
AlphaConf 0,1
DoMOM true
SOSCFConstraints false
end
* XYZ 0 1
C      0.000000    0.000000   -0.602985
O      0.000000    0.000000    0.605394
H      0.000000    0.934673   -1.182175
H      0.000000   -0.934673   -1.182175
*
```

除方法、基组、`Opt` 和 `Freq` 等常规关键词外，还须在简单输入行中指定 `DeltaSCF`。本例还要指定 `UHF`，因为单激发后 alpha 和 beta 轨道不同（对于双激发态，`RHF` 可能就已足够）。

还须在 `%scf` 块中加入 `AlphaConf` 或 `BetaConf`，用最简形式指定希望收敛到的组态。本例中，`0,1` 表示 HOMO/LUMO 跃迁，即 HOMO 占据数为零，LUMO 占据数为一。对于 HOMO-1/LUMO 跃迁，应写为 `AlphaConf 0,1,1`；对于 HOMO/LUMO+1 跃迁，则写为 `AlphaConf 0,0,1`，其余依此类推。只需根据目标态写出前线轨道的占据情况。程序将第一个零以下的轨道均视为已占据，将最后一个已占据轨道以上的轨道均视为空轨道。默认情况下，$\Delta$SCF 采用先冻结后释放策略，不使用 MOM。在这个简单示例中，用 `DoMOM true` 启用 MOM，用 `SOSCFConstraints false` 关闭先冻结后释放策略，并在简单输入行中用 `DIIS` 显式启用 DIIS。DIIS 并非专门的鞍点搜索方法，因此默认关闭。


常规启动信息之后，程序输出 $\Delta$SCF 专有的信息：

```orca
-------------------------------
DELTA-SCF INITIAL CONFIGURATION
-------------------------------

Alpha: 1.00 1.00 1.00 0.00 1.00 0.00 0.00 0.00
Beta : 1.00 1.00 1.00 1.00 0.00 0.00 0.00 0.00

Hessian update                             ... L-SR1
Aufbau metric                              ... MOM
Keep initial reference                     ... true
```

这里可以查到初始组态和以下重要设置：

1. `Hessian update` 表示 SOSCF 更新 Hessian 矩阵所用的方法。ORCA 通常默认使用 `L-BFGS`，它强制电子 Hessian 矩阵保持正定，总是将体系推向极小点。由于这里的目标是鞍点，`DeltaSCF` 默认改用 `L-SR1`。关于 Hessian 更新及其影响，可参阅 Hannes Jónsson 课题组的论文 {cite}`Levi2020b`。

2. `Aufbau metric` 指度量当前波函数与参考波函数之间“重叠”的方式（详见 {cite}`corzo_using_2022`）。默认采用 `MOM`，也可设置 `%SCF PMOM TRUE END` 以使用 `PMOM`。

3. `Keep initial reference TRUE` 表示始终尝试保持在初猜阶段结束时确定的初始参考态。文献中有时称这种方法为 `IMOM` {cite}`barca_simple_2018`。若设置 `%SCF KEEPINITIALREF FALSE END`，则每次都以上一次 SCF 迭代的结果为参考。

:::{important}
由于本例很简单，这里直接使用 `PMODEL` 初猜的轨道。一般建议在启动 SCF 时读入先前已收敛的基态 SCF 轨道。详见 {ref}`sec:essentials.initialguess.restart`。
:::

本例仅用 12 步便收敛：

```orca
----------------------------------D-I-I-S--------------------------------------------
Iteration    Energy (Eh)       Delta-E    RMSDP     MaxDP     DIISErr  Damp  Time(sec)
-------------------------------------------------------------------------------------
               ***  Starting incremental Fock matrix formation  ***
MOM changed the orbital occupation numbers
  1   -114.2533654537761123     0.00e+00  2.06e-03  6.64e-02  7.14e-02  0.700   0.1
MOM changed the orbital occupation numbers
  2   -114.2675698961360382    -1.42e-02  4.71e-04  1.46e-02  3.08e-02  0.700   0.1
                               ***Turning on AO-DIIS***
MOM changed the orbital occupation numbers
  3   -114.2754325617175226    -7.86e-03  1.98e-04  3.98e-03  2.21e-02  0.700   0.1
MOM changed the orbital occupation numbers
  4   -114.2806616906060100    -5.23e-03  4.98e-04  6.40e-03  1.60e-02  0.000   0.1
MOM changed the orbital occupation numbers
                              *** Initializing SOSCF ***
---------------------------------------S-O-S-C-F-----------------------------------
Iteration   Energy (Eh)           Delta-E    RMSDP     MaxDP    MaxGrad  Time(sec)
-----------------------------------------------------------------------------------
  5    -114.2932665018211225    -1.26e-02  7.19e-05  1.55e-03  2.33e-03     0.1
             *** Restarting incremental Fock matrix formation ***
                          *** Restarting Hessian update ***
  6    -114.2932913947584979    -2.49e-05  5.82e-05  1.33e-03  1.11e-03     0.1
  7    -114.2932671856877818     2.42e-05  2.54e-05  5.00e-04  2.58e-03     0.1
  8    -114.2932914986330530    -2.43e-05  1.76e-05  3.20e-04  1.02e-03     0.1
  9    -114.2932961472105404    -4.65e-06  2.13e-06  6.94e-05  6.42e-05     0.1
 10    -114.2932961779292640    -3.07e-08  2.99e-05  1.10e-03  8.27e-06     0.1
 11    -114.2932921911087050     3.99e-06  3.05e-05  1.12e-03  5.44e-04     0.1
 12    -114.2932961794015654    -3.99e-06  2.45e-08  5.31e-07  2.39e-07     0.1
                *** Gradient check signals convergence ***
```

:::{note}
  `MOM changed the orbital occupation numbers` 是正常提示，仅用于说明 MOM 刚刚调整了轨道占据数。
:::

从自旋污染也能看出，这确实是一个开壳层单重态：

```orca
----------------------
UHF SPIN CONTAMINATION
----------------------

Warning: in a DFT calculation there is little theoretical justification to
         calculate <S**2> as in Hartree-Fock theory. We will do it anyways
         but you should keep in mind that the values have only limited relevance

Expectation value of <S**2>     :     1.006910
Ideal value S*(S+1) for S=0.0   :     0.000000
Deviation                       :     1.006910
```

随后程序计算梯度，并优化几何结构直至收敛。最后的频率计算表明，所得结构实际上是核坐标空间中的鞍点，而非极小点。

```orca
-----------------------
VIBRATIONAL FREQUENCIES
-----------------------

Scaling factor for frequencies =  1.000000000  (already applied!)
      
     0:       0.00 cm**-1
     1:       0.00 cm**-1
     2:       0.00 cm**-1
     3:       0.00 cm**-1
     4:       0.00 cm**-1
     5:       0.00 cm**-1
     6:    -591.31 cm**-1 ***imaginary mode***
     7:     799.56 cm**-1
     8:    1228.37 cm**-1
     9:    1271.29 cm**-1
    10:    2971.77 cm**-1
    11:    3067.96 cm**-1
```

原因在于，甲醛的 HOMO/LUMO 跃迁使电子占据具有 $\pi^*$ 性质的 LUMO，从而破坏双键，使碳原子周围呈锥形构型。从略微畸变的结构出发，优化便会收敛至真正的几何极小点。以如下锥形结构为起点：

```orcainput
!wB97M-D4 def2-TZVP DeltaSCF UHF Opt Freq DIIS
%scf
AlphaConf 0,1
DoMOM true
SOSCFConstraints false
end
* XYZ 0 1
C          0.00000        0.00000       -0.60298
O         -0.74131       -0.10909        0.45746
H          0.00000        0.93467       -1.18217
H          0.00000       -0.93467       -1.18217
*
```

此时计算收敛至极小点，频率中没有负值：

```orca
-----------------------
VIBRATIONAL FREQUENCIES  
-----------------------  

Scaling factor for frequencies =  1.000000000  (already applied!)
      
     0:       0.00 cm**-1
     1:       0.00 cm**-1
     2:       0.00 cm**-1    
     3:       0.00 cm**-1
     4:       0.00 cm**-1
     5:       0.00 cm**-1
     6:     713.25 cm**-1
     7:     826.75 cm**-1
     8:    1206.57 cm**-1
     9:    1292.70 cm**-1
    10:    2826.06 cm**-1
    11:    2893.16 cm**-1
```

最终几何结构与气相甲醛的实验值也相当吻合。这里还列出了采用长程校正的杂化 meta-GGA 泛函 `wB97M-D4` 和双杂化 DFT 方法 `!B2PLYP DEF2-QZVPP AUTOAUX` 得到的结果，后者说明采用 MP2 相关项也能进行这一计算。

(tab:form_geom)=
:::{table} 气相甲醛的实验几何参数与 DeltaSCF 结果。键长单位为埃，角度单位为度。

| 参数 | 实验值 | PBE | wB97M-D4 | B2PLYP |
|:------------:|:-------:|:--------:|:--------:|:--------:|
| r(C-O)       |   1.323 |  1.300   |   1.310  | 1.311    |
| r(C-H)       |   1.098 |  1.113   |   1.093  | 1.090    |
| $\angle$HCH  |   118.8 |  115.0   |   117.0  | 116.8    |
| $\angle$OOP  |   34.0  |  41.1    |   36.5   | 37.0     |
:::
* 实验值取自 {cite}`gilbert_self-consistent_2008`。

:::{important}
  由于本例相对简单，这里使用默认的基态 SCF 算法 `AO-DIIS` + `SOSCF`。一般情况下，尤其对于更复杂的体系，建议采用近似二阶方法，通过 `!NODIIS NOTRAH` 避免优化回落至基态。这也是 $\Delta$SCF 的默认设置。
:::

:::{important}
  **切勿**将 $\Delta$SCF 波函数与 CCSD 或其他此类包含单激发的方法结合使用。这样做需要专门的 CC 实现，目前尚未提供。
:::

:::{important}
  若用 `wB97M-D4` 重复上述计算，在 alpha 自旋的 HOMO-1 与 HOMO 之间将**没有**虚轨道（因而 HOMO-LUMO 能隙不会为负）。这是正常结果：在针对激发态优化轨道后，占据数恰好符合构造原理。杂化泛函往往会使占据轨道的能量相对于虚轨道降低。
  
  该解的能量仍高于未使用 $\Delta$SCF 时所得解的能量。绘制轨道可见，alpha 自旋的 HOMO 已由 $n$ 轨道变为 $\pi$ 轨道。电子 Hessian 矩阵的本征值表明，该解为一阶鞍点。
:::

(sec:spectroscopyproperties.deltascf.examples.ionized)=
### 芯层电离态

$\Delta$SCF 的另一大优点是可使计算收敛到芯激发态或芯层电离态。使用一个简单关键词即可从任意轨道移去电子，即使是深层芯轨道也可以：

```orca
%SCF IonizeAlpha 2 END
```

上述设置会移去编号为 2 的轨道中的电子。对于 beta 自旋轨道，使用 `IonizeBeta`。也可以先增加一个电子，得到阴离子的 UHF 电子结构，再按上述方式移去一个芯电子，从而获得芯激发态。这些态均可用于几何优化、EPR 计算，甚至 TDDFT 计算。

例如，以下输入使水分子的一个 1s 电子电离，对应于此例中的 MO 0：

```orcainput
!PBE0 def2-TZVP DeltaSCF UHF
%scf IonizeAlpha 0 end
* xyz 0 1
  O      2.127880   -0.361920    0.104770
  H      3.117210   -0.387460    0.070360
  H      1.838520   -0.926280   -0.655730
*
```

:::{note}
  如果该轨道未局域在单个原子上，可能需要先进行轨道局域化。
:::

从结果可以看出，计算确实收敛到了指定的芯层电离态。

```orca
----------------
ORBITAL ENERGIES
----------------
                 SPIN UP ORBITALS
  NO   OCC          E(Eh)            E(eV) 
   0   0.0000     -20.108086      -547.1688 
   1   1.0000      -1.567415       -42.6515 
   2   1.0000      -1.057257       -28.7694 
   3   1.0000      -0.939315       -25.5601 
   4   1.0000      -0.882871       -24.0241 
   5   0.0000      -0.304254        -8.2792 
   6   0.0000      -0.239285        -6.5113 
   7   0.0000       0.044344         1.2066 
        (...)
```

:::{note}
  ORCA 会在这里自动调整电荷和自旋多重度。**输入中应填写参考体系的电荷和自旋多重度！**
:::

下表给出了若干 1s 电子结合能的例子。被移去电子的原子以粗体标出：

(tab:core_ion)=
:::{table} 采用 wB97M-V/def2-TZVPP 由 DeltaSCF 求得的 1s 电子结合能，单位为 eV。

| 1s 电离 | 实验值 | wB97M-V |
|:---------------:|:---------:|:--------:|
| H2**O**         |   539.82  | 541.17   | 
| **C**O2         |   297.69  | 299.10   |
| **N**H3         |   405.56  | 406.82   |
| CH3C**N**       |   405.64  | 406.92   |
:::
* 实验值取自 {cite}`carter-fenk_state-targeted_2020`。

(sec:spectroscopyproperties.deltascf.examples.couplings)=
### 透热耦合

$\Delta$SCF 也能相当准确地求得透热耦合，进而可用 Marcus 理论计算电子转移速率。可以通过计算电子转移态之间的能量差，或采用广义 Mulliken-Hush（GMH）方法得到透热耦合。详情可参阅 Blumberger 课题组的论文 {cite}`kubas_electronic_2014`。

对于对称体系，利用最小分裂法即可直接求得：

$$ 2|H_{ab}| = \Delta E_{12} $$

其中，$a$ 和 $b$ 为透热态，$\Delta E_{12}$ 为绝热态 $1$ 与 $2$ 的能量差（这两个绝热态分别用 SCF 和 $\Delta$SCF 解近似）。下面给出苯二聚体的透热耦合示例：从基态阳离子出发，用以下设置激发 beta 电子：

```orca
%scf BetaConf 0,1 end
```

(tab:diabatic_couplings)=
:::{table} 使用 wB97M-V/def2-TZVPP 由 $\Delta$SCF 求得的透热耦合，单位为 meV。

| 距离（埃） | MRCI+Q | wB97M-V | TDDFT |
|:---------------:|:--------:|:--------:|:------:|
| 3.5             |  435.2   | 473.1    |  593   |
| 4.0             |  214.3   | 236.7    |  374   |
| 4.5             |  104.0   | 115.9    |  267.5 |
| 5.0             |  51.70   | 56.7     |  218.5 |
:::
* MRCI+Q 数据取自 {cite}`kubas_electronic_2014`。

利用 *AutoDeltaSCF* Compound 模块计算单光子吸收谱时，也可同时计算 GMH 透热耦合。详见 {ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.printspectrum` 和 {ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.printspectralline`，Compound 脚本示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf`。

(sec:spectroscopyproperties.deltascf.examples.gmf)=
### 广义模式跟随法

下面仍以甲醛为例说明 GMF 计算。这次选取 HOMO-LUMO+1 激发，并在简单输入行中加入关键词 `GMF`：

```orcainput
!WB97X-D4 def2-SVP UKS DeltaSCF GMF
%scf 
AlphaConf 0,0,1
SOSCFConstraints false
end
* XYZ 0 1
O         -3.54418        1.61112        0.04891
C         -4.12047        0.61074       -0.35955
H         -3.36418       -0.41948       -0.79627
H         -4.84699        0.73407       -1.42962
*
```

若未在输入中给出目标鞍点的阶数，程序会根据轨道能量或电子 Hessian 矩阵的负本征值数目进行估计。采用前一种方法时，在完成激发后得到的激发态初猜中，统计占据轨道能量高于虚轨道能量的所有占据–虚轨道对，以其数目估计目标鞍点的阶数。在本例中，按默认方式估计的鞍点阶数为 2。程序将该值与其他若干默认输入参数一同列在 `DeltaSCF` 块中：

```orca
-------------------------------
DELTA-SCF INITIAL CONFIGURATION
-------------------------------

Alpha: 1.00 1.00 1.00 0.00 0.00 1.00 0.00 0.00 0.00
Beta : 1.00 1.00 1.00 1.00 0.00 0.00 0.00 0.00 0.00

Hessian update                             ... L-BFGS/GMF
Generalized mode following:
 Target saddle point order                 ... 2
 Finite difference generalized Davidson method:
  Finite difference mode                   ... Forward
  Finite difference step size              ... 1.000e-03
  Max. size of Krylov subspace             ... 20
  Convergence tolerance                    ... 1.000e-02
  Max. number of iterations                ... 100
Aufbau metric                              ... Fixed occupations
```

在每个优化步开始之前，程序求电子 Hessian 矩阵最低的 2 个本征值及对应的本征向量（数目与目标鞍点的阶数相同）。满足收敛容差后即输出本征值。以第一步为例：

```orca
Solving for 2 Hessian eigenvectors
    It.    Root MAX Err.:          1          2
    1                      6.520e-02  6.276e-02
    2                      3.193e-02  2.817e-02
    3                      1.511e-02  9.423e-03
    4                      3.889e-03  9.417e-03
    Eigenvalues:          -3.316e-01 -2.404e-01
```

经过几个优化步后，已有的 Hessian 本征值和本征向量无需再调整，因而 Davidson 迭代立即收敛：

```orca
        Solving for 2 Hessian eigenvectors
            It.    Root MAX Err.:          1          2
            1                      5.165e-03  8.433e-03
            Eigenvalues:          -2.574e-01 -1.792e-01
   11    -114.1023998750192305    -1.06e-05  1.06e-03  1.96e-02  5.46e-04     1.3
        Solving for 2 Hessian eigenvectors
            It.    Root MAX Err.:          1          2
            1                      5.755e-03  8.231e-03
            Eigenvalues:          -2.575e-01 -1.791e-01
   12    -114.1024101850037624    -1.03e-05  6.43e-04  1.25e-02  3.11e-04     1.3
        Solving for 2 Hessian eigenvectors
            It.    Root MAX Err.:          1          2
            1                      6.190e-03  8.354e-03
            Eigenvalues:          -2.575e-01 -1.790e-01
   13    -114.1024129524389963    -2.77e-06  3.67e-04  7.30e-03  2.00e-04     1.3
        Solving for 2 Hessian eigenvectors
            It.    Root MAX Err.:          1          2
            1                      6.264e-03  8.286e-03
            Eigenvalues:          -2.574e-01 -1.790e-01
   14    -114.1024142211099530    -1.27e-06  8.68e-05  1.34e-03  1.46e-04     1.3
        Solving for 2 Hessian eigenvectors
            It.    Root MAX Err.:          1          2
            1                      6.396e-03  8.439e-03
            Eigenvalues:          -2.574e-01 -1.790e-01
   15    -114.1024145538739987    -3.33e-07  4.56e-05  7.31e-04  9.17e-05     1.3
                 **** Energy Check signals convergence ****
```

在这个简单示例中，原本可以预期组态在优化过程中保持不变。但由于采用了杂化泛函，占据轨道相对于虚轨道得到稳定，最终形成如下组态：

```orca
----------------
ORBITAL ENERGIES
----------------
                 SPIN UP ORBITALS
  NO   OCC          E(Eh)            E(eV)
   0   1.0000     -19.374322      -527.2021
   1   1.0000     -10.431285      -283.8497
   2   1.0000      -1.258409       -34.2430
   3   1.0000      -0.755807       -20.5666
   4   1.0000      -0.635639       -17.2966
   5   1.0000      -0.591213       -16.0877
   6   1.0000      -0.584445       -15.9036
   7   0.0000      -0.143277        -3.8988
   8   1.0000      -0.113247        -3.0816
   9   0.0000      -0.061224        -1.6660
  10   0.0000       0.146574         3.9885
  11   0.0000       0.251438         6.8420
  12   0.0000       0.490702        13.3527
  13   0.0000       0.537161        14.6169
  14   0.0000       0.565655        15.3923
  15   0.0000       0.624632        16.9971
  16   0.0000       0.649717        17.6797
  17   0.0000       0.710983        19.3468
  18   0.0000       0.928559        25.2674
```

最后一个优化步中，Hessian 矩阵最低的两个本征值均明显为负，表明所得解确实是优化所针对的二阶鞍点，与预期一致。使用杂化泛函时，不要单凭轨道占据组态判断鞍点阶数！

(sec:spectroscopyproperties.deltascf.examples.fr-soscf)=
### 先冻结后释放策略

下面考察扭转 90 度的 N-苯基吡咯分子中一个难以收敛的激发态。首先用以下输入进行基态 SCF 计算，此时不使用 `DeltaSCF`：

```orcainput
!UKS aug-cc-pVDZ PBE

*xyz 0 1
C       10.13954933      10.09711395      12.38421108
C       11.34646202      10.09711395      13.07460199
C        8.93263664      10.09711395      13.07460199
C       10.13954933      10.09711395      15.16101197
C       11.34465495      10.09711395      14.46510328
C        8.93444370      10.09711395      14.46510328
C       10.13954933      11.21630306      10.16939448
C       10.13954933       8.97792484      10.16939448
C       10.13954933      10.80761594       8.85675649
C       10.13954933       9.38661196       8.85675649
N       10.13954933      10.09711395      10.96513494
H       12.26979504      10.09711395      12.51888639
H        8.00930362      10.09711395      12.51888639
H       12.27909865      10.09711395      15.00190089
H        8.00000000      10.09711395      15.00190089
H       10.13954933      10.09711395      16.23847837
H       10.13954933      12.19422790      10.60962753
H       10.13954933       8.00000000      10.60962753
H       10.13954933      11.45309491       8.00000000
H       10.13954933       8.74113299       8.00000000
*
```

所得能量为 -440.702 E$_\mathrm{h}$，偶极矩为 2.181 D。接下来从这个已收敛的基态解出发，用以下输入进行 `DeltaSCF` 激发态计算，在 alpha 自旋通道中将一个电子从 HOMO 激发至 LUMO：

```orca
!UKS aug-cc-pVDZ PBE DeltaSCF
!MORead
!SCFCheckGrad

%moinp "gs.gbw"

%scf
AlphaConf 0,1
DoMOM false
SOSCFConstraints false
end

*xyz 0 1
C       10.13954933      10.09711395      12.38421108
C       11.34646202      10.09711395      13.07460199
C        8.93263664      10.09711395      13.07460199
C       10.13954933      10.09711395      15.16101197
C       11.34465495      10.09711395      14.46510328
C        8.93444370      10.09711395      14.46510328
C       10.13954933      11.21630306      10.16939448
C       10.13954933       8.97792484      10.16939448
C       10.13954933      10.80761594       8.85675649
C       10.13954933       9.38661196       8.85675649
N       10.13954933      10.09711395      10.96513494
H       12.26979504      10.09711395      12.51888639
H        8.00930362      10.09711395      12.51888639
H       12.27909865      10.09711395      15.00190089
H        8.00000000      10.09711395      15.00190089
H       10.13954933      10.09711395      16.23847837
H       10.13954933      12.19422790      10.60962753
H       10.13954933       8.00000000      10.60962753
H       10.13954933      11.45309491       8.00000000
H       10.13954933       8.74113299       8.00000000
*
```

这一看似简单的激发会引起大量电荷从苯基转移至吡咯基，使激发态难以收敛。为此，本例用 `!SCFCheckGrad` 强制检查 SOSCF 梯度是否收敛，但这只是作者选择的做法。

该计算所得解的激发能为 168 mE$_{\mathrm{h}}$，偶极矩为 3.604 D。对于电荷大量转移的目标态，这两个值均低于预期。这种现象称为变分坍塌，即计算收敛到了能量低于目标解的另一个解。

为避免变分坍塌，从 `%scf` 块中移除 `SOSCFConstraints false`，从而采用先冻结后释放的 SOSCF 策略，因为 `!DeltaSCF` 默认启用这一策略：

```orca
!UKS aug-cc-pVDZ PBE DeltaSCF
!MORead
!SCFCheckGrad

%moinp "gs.gbw"

%scf
AlphaConf 0,1
SOSCFConvFactor 500
end

*xyz 0 1
C       10.13954933      10.09711395      12.38421108
C       11.34646202      10.09711395      13.07460199
C        8.93263664      10.09711395      13.07460199
C       10.13954933      10.09711395      15.16101197
C       11.34465495      10.09711395      14.46510328
C        8.93444370      10.09711395      14.46510328
C       10.13954933      11.21630306      10.16939448
C       10.13954933       8.97792484      10.16939448
C       10.13954933      10.80761594       8.85675649
C       10.13954933       9.38661196       8.85675649
N       10.13954933      10.09711395      10.96513494
H       12.26979504      10.09711395      12.51888639
H        8.00930362      10.09711395      12.51888639
H       12.27909865      10.09711395      15.00190089
H        8.00000000      10.09711395      15.00190089
H       10.13954933      10.09711395      16.23847837
H       10.13954933      12.19422790      10.60962753
H       10.13954933       8.00000000      10.60962753
H       10.13954933      11.45309491       8.00000000
H       10.13954933       8.74113299       8.00000000
*
```

本例还将约束极小化阶段的收敛阈值乘以 500，因为该阶段无需达到后续无约束优化所要求的严格收敛标准。这样可以减少约束阶段的迭代次数，同时不影响最终结果。

该策略给出的激发能为 194 mE$_{\mathrm{h}}$，比先前略高；偶极矩为 9.676 D。这正是所需的结果。

先冻结后释放策略通常比常规 SOSCF 多用几次迭代，但能更可靠地避免变分坍塌。在本例中，常规 SOSCF 经过 17 次能量和梯度求值后收敛，先冻结后释放策略则需要 19 次。

:::{note}
  `Scaled step length from x to 0.200000` 表示原定步长较大，程序已将其缩短。缩短步长通常会提高收敛的稳健性，但也会降低效率。可根据具体体系的计算难度调整步长。
:::

先冻结后释放策略还可与 GMF 结合，进一步提高稳健性。此时在约束极小化所得的解处估计目标鞍点阶数，因为此时的估计更可靠。对于杂化泛函，默认根据第一次 Davidson 迭代求解的结果进行估计；其他情况下则使用轨道能量。

(sec:spectroscopyproperties.deltascf.options)=
## 完整关键词列表

{numref}`tab:spectroscopyproperties.deltascf.options.simple` 汇总了与 $\Delta$SCF 有关的简单输入关键词。

(tab:spectroscopyproperties.deltascf.options.simple)=
:::{table} $\Delta$SCF 的简单输入关键词。
| 关键词 | 说明 |
|:--------------------------------|:-----------------------------------------|
| `DeltaSCF` | 启用 $\Delta$SCF |
| `FreezeAndRelease` 或 `FRSOSCF` | 启用先冻结后释放策略 |
| `GMF` | 启用广义模式跟随法 |
| `SCFLBFGS` | 将 SOSCF 拟牛顿方法设为 L-BFGS |
| `SCFLSR1` | 将 SOSCF 拟牛顿方法设为 L-SR1 |
:::

{numref}`tab:spectroscopyproperties.deltascf.options.scfblock` 汇总了 `%SCF` 块中与 $\Delta$SCF 有关的输入关键词。


:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.2}\Y{0.5}
:::
(tab:spectroscopyproperties.deltascf.options.scfblock)=
:::{flat-table} $\Delta$SCF 的 `%scf` 块输入关键词（括号内为默认值）
:header-rows: 1
:class: footnotesize
* - 关键词
  - 选项
  - 说明
* - `SOSCFMaxStep` (0.2)
  - `<real>`
  - 最大步长
* - `DeltaSCFFromGS` (true)
  - `true/false`
  - 从读入的已收敛基态解启动 DeltaSCF，还是将读入的解视作激发态解。
* - `SOSCFBlockDiag` (false)
  - `true/false`
  - 是否在开始时分别将 Fock 矩阵的占据轨道块和虚轨道块对角化。
* - `DoMOM` (true)
  - `true/false`
  - 是否使用最大重叠法。
* - `KeepInitialRef` (true)
  - `true/false`
  - 是否始终保留初始参考态（IMOM）。
* - `PMOM` (false)
  - `true/false`
  - 是否使用 PMOM 度量代替常规的 MOM 度量。
* - `AlphaConf` 和 `BetaConf`
  - 
  - 定义 alpha 和 beta 自旋通道中前线轨道的占据数。
* - 
  - `0,1`
  - HOMO→LUMO 激发
* - 
  - `0,0,1`
  - HOMO→LUMO+1 激发
* - 
  - `0,1,1`
  - HOMO-1→LUMO 激发
* - 
  - `0,2`
  - HOMO→LUMO 双激发（仅适用于 `RHF` 和 `AlphaConf`！）
* - `IonizeAlpha` 和 `IonizeBeta`
  - `<int>`
  - 从 alpha 和 beta 自旋通道中指定的分子轨道移去电子。
* - `SOSCFHessUp` (LSR1)
  - 
  - 用于更新 Hessian 矩阵的 SOSCF 拟牛顿方法。
* - 
  - `LSR1`
  - 有限内存对称秩一更新
* - 
  - `LBFGS`
  - 有限内存 Broyden-Fletcher-Goldfarb-Shanno 更新
* - 
  - `LPOWELL`
  - 有限内存 Powell 更新
* - 
  - `LBOFILL`
  - 有限内存 Bofill 更新（结合 L-SR1 与 L-Powell）
* - `SOSCFConstraints` (false)
  - `true/false`
  - 是否启用先冻结后释放的 SOSCF 策略。
* - `AlphaConstr` 和 `BetaConstr`
  - 
  - 手动设置先冻结后释放 SOSCF 在 alpha 和 beta 自旋通道中受约束的轨道。此设置优先于根据激发组态自动识别约束的算法。
* - 
  - `0,1`
  - 约束 HOMO（0）和 LUMO（1）
* - 
  - `-i,j`
  - 约束 HOMO-i（-i）和 LUMO+j-1（j）
* - `SOSCFConstrainedMaxStep` (0.2)
  - `<real>`
  - 约束极小化的最大步长
* - `SOSCFConvFactor` (1)
  - `<real>`
  - 收敛阈值的乘数（例如，取 100 时放宽两个数量级）
* - `SOSCFConstrainedHessUp` (LBFGS)
  - 
  - 约束极小化的 Hessian 更新方法
* - 
  - `LSR1`
  - 有限内存对称秩一更新
* - 
  - `LBFGS`
  - 有限内存 Broyden-Fletcher-Goldfarb-Shanno 更新
* - 
  - `LPOWELL`
  - 有限内存 Powell 更新
* - 
  - `LBOFILL`
  - 有限内存 Bofill 更新（结合 L-SR1 与 L-Powell）
* - `SOSCFWriteConstrainedGBW` (true)
  - `true/false`
  - 将约束优化所得的解写入 GBW 文件。
* - `SOSCFGMF` (false)
  - `true/false`
  - 是否使用广义模式跟随法。
* - `SOSCFDavidsonMaxIt` (100)
  - `<int>`
  - Davidson 最大迭代次数
* - `SOSCFDavidsonTolR` (0.01)
  - `<real>`
  - 对各残差向量的最大分量采用的 Davidson 收敛容差
* - `SOSCFDavidsonMaxRed` (20)
  - `<int>`
  - Davidson 法中每个目标本征向量对应的 Krylov 子空间最大维数
* - `SOSCFDavidsonFDMode` (`Forward`)
  - 
  - Davidson 法采用的有限差分格式
* - 
  - `Forward`
  - 在一个位移点求梯度（一阶精度）
* - 
  - `Central`
  - 在两个位移点求梯度（二阶精度）
* - `SOSCFDavidsonFDStep` (0.001)
  - `<real>`
  - Davidson 法的有限差分步长
* - `SOSCFSPO`
  - `<int>`
  - 可选，由用户指定 GMF 的目标鞍点阶数。
* - `SOSCFSPOEst` (Auto)
  - 
  - GMF 目标鞍点阶数的估计方式
* - 
  - `Auto`
  - 由算法决定
* - 
  - `Excitation`
  - 根据激发组态估计
* - 
  - `HDiag`
  - 采用 Hessian 对角近似（仅在采用先冻结后释放策略时才与 `Excitation` 有别）
* - 
  - `Davidson`
  - 采用第一次 Davidson 求解得到的负本征值数目
* - `SOSCFUpdateSPOEst` (true)
  - `true/false`
  - 仅用于 GMF：用第一次 Davidson 求解得到的负本征值数目更新鞍点阶数。
* - `SOSCFSPOEstNTrial` (3)
  - `<int>`
  - 为估计鞍点阶数而额外求取的 Hessian 本征向量数目
* - `SOSCFUpdateSPOThresh` (-1 eV)
  - `<real>`
  - 估计鞍点阶数时，仅将低于该阈值的本征值计为负值。
* - `SOSCFPrecondType` (OrbitalEnergyDiff)
  - 
  - SOSCF 所用的预条件器
* - 
  - `OrbitalEnergyDiff`
  - 基于轨道能量的常规预条件器
* - 
  - `DavidsonUpdate`
  - 采用 `OrbitalEnergyDiff` 预条件器，但在开始时进行一次有限差分 Davidson 求解，用所得本征值更新最小的若干元素（数目由 `SOSCFSPOEstNTrial` 给出）。
* - 
  - `GradientExpansion`
  - 仅用于 GMF：将预条件器与梯度展开混合（比例由 `SOSCFPrecondGamma` 给出），这通常会使预条件器趋于正定。
* - `SOSCFPrecondGamma` (0.25)
  - `<real>`
  - `GradientExpansion` 的混合系数
:::
:::{raw} latex
\endgroup
:::
