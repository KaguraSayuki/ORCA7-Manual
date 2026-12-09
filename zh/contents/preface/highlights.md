(sec:preface.highlights)=
# ORCA 7.0 主要新功能

```{only} html
<span data-index="remove-from-meili" hidden></span>
```

- **[SURFF](sec:modelchemistries.surff)**
  - 简单、通用且稳健的力场，已与 GOAT、DOCKER、SOLVATOR、MD 和 QM/SURFF 全面集成。

- **[SCF](sec:essentials.scf)**
  - 新增 [SCF 求解器](sec:essentials.scf.smartscf)：SmartSCF、SmartSCF(AH) 和 SmartSCF(BFGS)。
  - 新的 [RIJK](sec:essentials.ri.rijk) 实现提高了能量、梯度和响应性质的计算效率，也适用于一般收缩基组。
  - 对 RHF/UHF 参考态，可使用 RIJK 计算解析 SCF Hessian 矩阵，并支持区间分离泛函。
  - [经 RI 变换的分子轨道积分（RITrafo）](sec:essentials.ri.ritrafo)提供可选的四指标和三指标表示，用于高效执行 CIS/TD-DFT、CP-SCF 和稳定性计算。
  - 扩展了 [ROHF 稳定性分析](sec:essentials.stabilityanalysis)，包括采用 RIJK 和变换积分的变体。
  - 新增 [COS-BUPO/J](sec:essentials.integralhandling.bubblepole)，这是一种具有线性标度的半数值球链法，用于计算 Hartree–Fock 和 DFT 中的库仑相互作用。

- **[GPU 加速](sec:essentials.gpu)**
  - 利用 NVIDIA cuEST 加速 RIJK。

- **[DeltaSCF](sec:spectroscopyproperties.deltascf)**
  - 计算非正交 DeltaSCF 态之间的跃迁密度矩阵。
  - 在偶极长度表象下计算跃迁偶极矩及相应的振子强度。
  - 广义 Mulliken–Hush 非绝热表象耦合。
  - 梯度展开和 Davidson 更新预条件器。
  - [AutoDeltaSCF](sec:workflowsautomation.compound_examples.autodeltascf) 可基于限制性开壳层或非限制性参考态自动计算激发态光谱，可选择进行自旋纯化。

- **[CIS/TD-DFT](sec:spectroscopyproperties.tddft)**
  - 在 Tamm–Dancoff 近似下计算 HF 和 DFT 的[解析激发态 Hessian 矩阵](sec:spectroscopyproperties.tddft.Hessian)，支持 CPCM。
  - 实现了[一般 ROHF 参考态下的 CIS/TDA 和 RPA](sec:spectroscopyproperties.tddft.rohf)。

- **[RI-RPA](sec:modelchemistries.rpa)**
  - 采用 KS 或 HF 参考轨道的 RI-RPA 可计算弛豫密度和解析梯度。
  - 采用 Görling 的 sigma 泛函的 RI-RPA 可计算能量、弛豫密度和解析梯度。
  - 结合隐式溶剂化模型（CPCM 和 SMD）的 RI-RPA 可计算能量、弛豫密度和解析梯度。
  - 采用 [ADFT](sec:modelchemistries.analyticdft) 参考轨道的 RI-RPA 可计算能量、弛豫密度和解析梯度。

- **[RIJKMP2](sec:modelchemistries.mp2.rijkmp2)**
  - 针对 RI-JK 参考态专门实现了 RIJK-MP2 和自旋分量缩放 MP2，计算显著提速。
  - 对 RHF、UHF 和高自旋 ROHF 参考态，可计算能量和解析梯度，可选择是否冻结芯轨道，并支持 CPCM。
  - 轨道优化 RIJK-MP2 支持多种优化策略，并可用于双杂化 DFT。

- **[CSF-ROPT2](sec:modelchemistries.ropt2)**
  - 适用于任意 CSF-ROHF 参考波函数的二阶限制性开壳层微扰理论。

- **[AUTOCI](sec:modelchemistries.autoci)**
  - 重整化内收缩多参考耦合簇理论（RIC-MRCC）。
  - 利用多参考方法的能量进行磁性质计算和准简并微扰理论计算（g 张量、零场分裂及相关性质）。
  - NEVPTX：任意阶 NEVPT(SD) 校正。
  - RHF/UHF-CC2 和 CC3 的解析梯度。
  - RHF/UHF-CC2 和 CC3 的二阶响应（极化率、NMR 屏蔽常数、EPR g 张量、轨道超精细贡献及相关性质）。
  - 采用共同规范原点和未弛豫密度计算 CC EPR g 张量。
  - 除 SOMF 和有效核电荷近似外，还可计算 CC EPR g 张量 PSO 项的精确双电子贡献。
  - CC EPR A 张量（超精细耦合）的核–轨道贡献。
  - CC EPR D 张量（零场分裂）的自旋–自旋贡献。
  - CCSD NMR J 耦合（Fermi 接触贡献）。
  - EOM-CCSD：
    - 计算 RHF 和 UHF AUTOCI-EOMCCSD 能量和梯度。
    - 通过 OPS 接口计算吸收强度。
    - 在激发态几何优化中跟踪指定的根。

- **[SHARK 积分引擎](sec:essentials.shark)**
  - 新的 [Obara–Saika／原生混合积分引擎](sec:essentials.shark.intengine)可为每批四中心积分自动选择效率较高的算法。
  - [COSX26](sec:essentials.ri.rijcosx.cosx26)：集成在 SHARK 中的另一种交换项实现，可加速适用的计算。
  - 大幅改进了[解析 ECP 积分](sec:essentials.basisset.ecps.integrals)，涵盖能量、梯度、显式 Hessian 贡献、几何微扰 CP-SCF 方程的右端项以及对磁场的导数。

- **性质**
  - HF 和 DFT 的[电子磁化率](sec:spectroscopyproperties.nmr.magnetizability)计算支持 GGA、杂化和规范不变的 meta-GGA 泛函，以及 CPCM、ECP 和点电荷。
  - 统一了 [SOMF 自旋–轨道算符](sec:spectroscopyproperties.soc.intapproxsomf)，包括 RIJK 和 RIJCOSX 实现，默认选取与 SCF 处理一致的积分近似。
  - EPR g 张量的默认共同规范原点现为自旋密度中心。
  - [极性表面积（PSA）](sec:spectroscopyproperties.psa)。
  - SCF 线性响应：默认采用 SOC0 处理二阶超精细 A 张量贡献，也可采用常规处理。
  - HF 和 DFT 各向同性 Fermi 接触及自旋偶极超精细耦合的解析梯度。
  - QDPT 与磁性质：
    - 支持 FIC-NEVPT2、FIC-NEVPT3、FIC-NEVPT4(SD)、FIC-MRCI 及相关多参考电子相关方法。
    - 在统一的 QDPT 框架内计算 [g 张量、零场分裂、磁化强度、磁化率和磁圆二色性](sec:spectroscopyproperties.qdpt_magnetic_properties)。
  - 计算偶极–四极和四极–四极电微扰下的[动态极化率](sec:spectroscopyproperties.elprop.dynamic)。
  - 改进了拉曼极化率梯度，纳入交换相关积分格点位置和权重的导数。

- **[基组](sec:essentials.basisset)**
  - SIGMA 基组。
  - Grimme 的非自适应 qavg-vSZPs 极小基组。
  - 新增[为 ORCA 开发的基组系列](sec:essentials.basisset.builtin.garc)，可用于非相对论和标量相对论哈密顿算符：
    - `GARC-ANO(n)`：大型 ANO 基组，`n = 1–5`。
    - `GARC-nZ`：基于 def2 的较小型 ANO 基组（`n = SZ, DZ, TZ, QZ`）。
    - `PARC-nZVP`（`n = D, T, Q`）：以 ANO 为基本部分，配以未收缩的扩展极化原函数集。
    - `adef2-nZVP`（`n = D, T, Q`）：重新收缩的 def2 基组，部分提供弥散函数和芯极化函数扩展。
    - `EP-VnZ`（`n = D, T, Q`）：以 adef2 为基本空间、以 PARC 提供扩展极化函数，是推荐的均衡选择。
    - `ccano-nZ`：基于相关一致原函数的 ANO 基组。
    - `acc-pVnZ`：ANO 基本空间配以 cc-pVnZ 极化函数，部分提供增广和芯–价扩展。

- **[DFT](sec:modelchemistries.dft)**
  - Microsoft 的 [Skala](sec:modelchemistries.dft.skala) 泛函。
  - [LibXC](sec:modelchemistries.dft.libxc) 7.1.2 提供 COACH、LAK、SSB、CF22D、FX175-WPBE 等多种泛函。

- **[溶剂化](sec:essentials.solvationmodels)**
  - openCOSMO-RS 的 [sigma 分布](sec:essentials.solvationmodels.opencosmors.sigmaprofiles)。
  - [MOIST](sec:essentials.solvationmodels.moist)：模块化开源隐式溶剂化工具包。

- **[CASSCF](sec:modelchemistries.casscf)**
  - MRPT2：支持线性化绝热连接（AC0）和 NEVPTS，包括采用 ICE-SCF 参考态的情形，并支持 FCIDUMP 导出。
  - 扩展了 [CASSCF 和 ICE-SCF 的线性响应](sec:spectroscopyproperties.casscfresp)，新增 CI 求解器以及 Pople、DIIS、共轭梯度和 Davidson 响应求解器。

- **[CrystalPrep](sec:utilities.crystalprep)**
  - 全面重写，提升了稳健性和性能，改进了自动区域分配，并加入其他新功能。

- **[DHS](sec:structurereactivity.dhs)**
  - 基于 Dewar–Healy–Stewart 思路提出的定位一阶鞍点的新方法。

- **[DLPNO-CCSD(T)](sec:modelchemistries.mdci.localcorrelation.selectpnos)**
  - 新增精度更高的预设：`NormalPNO/2026` 和 `TightPNO/2026`。

- **能量分解**
  - [EDA-NOCV](sec:spectroscopyproperties.nocv.bsse) 的 `BSSE` 校正。
  - 伦敦色散能的原子分解（EDA-ADLD）。
  - 非局域泛函的 ADLD（[ADLD(NL)](sec:spectroscopyproperties.adldnl.dftnl)）。
  - [开壳层 CovaLED](sec:spectroscopyproperties.led.covaled.os)。

- **[外部方法](sec:structurereactivity.optimization.externalmethods)**
  - 用于解析 Hessian 矩阵的 `ExtOpt` 接口。
  - 静电嵌入下的 External/QM2 和 External/MM 梯度。

- **几何结构输入**
  - 支持 [MOL/SDF](sec:essentials.coordinates.readfromexternal) 文件格式，并提升了 PDB 文件的存储性能。

- **几何优化与扫描**
  - [广义内坐标／冗余坐标](sec:structurereactivity.geomopt.incgic)。

- **[IRC](sec:structurereactivity.irc)**
  - 改进的 IRC 支持质量加权坐标、LQA 和 Bulirsch–Stoer 校正步，以及新的 Hessian 更新方法。

- **[MDCI](sec:modelchemistries.mdci)**
  - UHF IP-EOM-DLPNO。

- **分子力学的周期性边界条件**
  - 用于[周期性边界条件](sec:modelchemistries.nonbondint.pbc)的平滑粒子网格 Ewald 算法。

ORCA 7.0 的详细变更内容请参见[详细更新日志](sec:appendix.changelog)。
