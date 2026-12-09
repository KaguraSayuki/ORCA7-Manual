```{only} html
<span data-index="remove-from-meili" hidden></span>
```

(sec:appendix.changelog)=
# 详细更新日志

(sec:appendix.changelog.newfeatures)=
## 新功能

- **ADFT**
  - 实现 RI-RPA@ADFT 的能量、弛豫密度及解析梯度计算。

- **AUTOCI**
  - 重整化内收缩多参考耦合簇理论。
  - 利用各类多参考理论的能量进行磁性质和准简并微扰理论计算（g 张量、ZFS 等）。
  - NEVPTX：任意阶 NEVPT(SD) 校正。
  - 所有方法的能量计算均支持 RI：TrafoStep RITrafo、RIJK/RIJCOSX。
  - 可限定虚轨道和占据轨道窗口，支持“冻结自然轨道”类型的计算。
  - 用于 SORCI 流程的平均自然轨道（compound 脚本）。
  - RHF/UHF-CC2 和 CC3 的解析梯度。
  - RHF/UHF-CC2 和 CC3 的二阶响应（极化率、NMR 屏蔽、EPR g 张量、轨道超精细贡献等）。
  - 基于共同规范原点（CGO）和未弛豫密度计算 CC EPR g 张量。
  - 除 SOMF 和 Zeff 近似外，可计算 CC EPR g 张量 PSO 项的精确双电子贡献。
  - CC EPR A 张量（HFCC）的核–轨道（NucOrb）贡献。
  - CC EPR D 张量（ZFS）的自旋–自旋贡献。
  - CCSD NMR J 耦合（Fermi 接触项）。\
    *注：此处 CC 包括 CC2、CCSD、CCSD(T) 和 CC3。CCSD[T] 和 CCSDT 也支持 ZFS 自旋–自旋耦合。J 耦合仅适用于 CCSD。*
  - EOM-CCSD：
    - 实现 RHF 和 UHF AUTOCI-EOMCCSD 能量和梯度计算。
    - 通过 OPS 工具接口计算吸收强度。
    - 支持在激发态几何优化中跟踪指定的根。

- **基组**
  - 性质–能量一致基组 pecS-n（n = 1-2）、aug-pecS-n（n = 1-2）和 pecJ-n（n = 1-2）。
  - MP-SVP 基组。
  - DH-SVPD 基组。
  - SIGMA 基组及其增广版本（(aug-)SIGMAXZ2，X = D, T, Q）。
  - 精简的 SIGMA 基组及其增广版本（(aug-)SIGMAXZ0，X = D, T, Q）。
  - Xe 的 STO-3G 基组。
  - Grimme 的极小基组 qavg-vSZPs（非自适应变体，`!qavg-vSZPs`）。
  - Weigend 为镧系元素开发的大芯 lcecp-k-XVP（k = 1, 2, 3）基组。
  - 为 K（Z = 19）添加 cc-pVXZ（X = D, T, Q）。
  - 将 cc-pVDZ-DK3 扩展至 Cs–Lu 和 Fr–Lr。
  - 将 cc-pVXZ-DK3（X = T, Q）扩展至 In–Xe、Cs–Lu、Tl–Rn 和 Fr–Lr。
  - 为 K、Ca、Rb、Sr、Cs、Ba、Fr、Ra、La–Lu 和 Ac–Lr 添加 cc-pVXZ-X2C（X = D, T, Q）。
  - 为四种哈密顿算符（`<ham>` = NR, DKH, X2C, ZORA）提供系列基组，至少涵盖 DZ、TZ 和 QZ：
    - `GARC-ANO(n)-<ham>`：大型 ANO 基组，n = 1-5。
    - `GARC-nz-<ham>`：基于 def2 的较小型 ANO 基组（n = SZ, DZ, TZ, QZ）。
    - `PARC-nZVP-<ham>`（n = D, T, Q）：以 ANO 为基本部分，配以未收缩的扩展极化原函数集。
    - `adef2-<cp>nZVP<D>-<ham>`：重新收缩的 def2 基组，可配弥散和芯极化函数（n = D, T, Q）。
    - `<c>ep-VnZ<D>-<ham>`：以 adef2 为核心、配以 PARC 极化函数的扩展极化基组（推荐），n = D, T, Q。
  - `ccano-nZ`：基于 cc 原函数的 ANO 基组。
  - `acc-pVnZ`：ANO 基本基组配以 cc-pVnZ 极化函数。另有 aug- 和 pw 扩展。

- **CASSCF**
  - MRPT2 的实现：
    - 线性化绝热连接（AC0）。
    - 单激发空间内的 N 电子价态微扰理论（NEVPTS）。
  - QDPT 现可用 Eh、eV 或 cm^-1 为单位手动输入对角能量。
  - 实现 AC0/NEVPTS：
    - 线性化绝热连接（AC0），支持 RI 和 NoRI 两种版本。
    - 单激发空间内的 N 电子价态微扰理论（NEVPTS），支持 RI 和 NoRI 两种版本。
    - 以 ICE-SCF 为参考的满秩 AC0。
    - 以 ICE-SCF 为参考的满秩 NEVPTS。
  - 无需实际求解 CI／SCF 问题即可导出 FCIDUMP（试运行）。
  - 轨道熵分析。
  - 互相关分析。
  - 初始与最终活性轨道分析。

- **CIS**
  - 实现 Tamm-Dancoff 近似下的激发态解析 Hessian 矩阵，支持 HF、DFT 和 CPCM。

- **Compound**
  - 新增 AutoDeltaSCF 类，用于自动计算 DeltaSCF 光谱：
    - 自旋非限制性 DeltaSCF 光谱，可选择是否进行自旋纯化，涵盖单重态和三重态跃迁。
    - 自旋限制性开壳层 Hartree-Fock DeltaSCF 光谱，涵盖单重态和三重态跃迁。
    - 可结合 DeltaSCF 光谱计算广义 Mulliken-Hush 透热耦合。

- **CrystalPrep**
  - 全面重写代码，改善了输出质量、问题报告、流程报告及整体性能。
  - 实现用于电荷中和的新解析方法。
  - 重新设计晶胞和超胞生成算法。
  - 修正若干空间群的对称操作。
  - 更新内置对称性数据库。
  - 修复 XYZ 文件格式处理问题。
  - 提高 CIF 解析器的稳健性并修复相关问题。
  - 重新设计层划分方案。
  - 新增 Auto QC 和 Auto ECP 方案，根据晶胞形状自动划分区域。
  - 重构 `DoMolecularFragments`，避免截断跨晶胞边界的化学键。

- **CSF-ROPT2**
  - 实现可用于任意 CSF 波函数的二阶限制性开壳层微扰理论方法。

- **DeltaSCF**
  - 非正交 DeltaSCF 态之间的跃迁密度矩阵。
  - 偶极长度表象下的跃迁偶极矩及相应振子强度。
  - 广义 Mulliken-Hush 透热耦合。
  - 梯度展开和 Davidson 更新预条件器。
  - 可手动设置冻结与释放约束。
  - 默认采用冻结与释放方法。

- **DFT**
  - ORCA 可使用 Skala 泛函计算能量及其对核位移的解析梯度。
  - 区间分离泛函的 RIJK Hessian 矩阵。
  - LibXC：
    - 将 LibXC 更新至 7.1.2 版。
    - 为 COACH、LAK、SSB、CF22D、FX175-WPBE 等众多 LibXC 泛函添加简单输入关键词。
    - 新增简单输入关键词 `!LibXC(B97-3c)` 和 `!LibXC(wB97X-2)`。

- **DHS**
  - 基于 Dewar-Healy-Stewart 思路开发了寻找一阶鞍点几何结构的新方法。

- **DLPNO-CCSD(T)**
  - 新增用于提高精度的关键词：
    - `NormalPNO/2026`
    - `TightPNO/2026`

- **EDA-NOCV**
  - 新增可选的 `BSSE` 校正。
  - EDA 支持伦敦色散能的原子分解（EDA-ADLD）：可逐原子分解加合物与其片段之间的色散能变化，支持 `D2`、`D3`、`D4`、`NL` 和 `SCNL` 色散校正。
  - 改进轨道相互作用能积分：可通过 `ORBITAL_APPROX` 关键词选择中点、Simpson 或 Boole 积分公式，默认采用 Simpson 公式。
  - NOCV 输出可配置：新增 `NOCVPrint` 关键词，控制保存到密度文件的 NOCV 对数。

- **能量分解**
  - 将 ADLD 扩展至非局域泛函（ADLD(NL)）。
  - 为开壳层体系实现 CovaLED。

- **ESD**
  - 在右解近似下，ESD 可使用非厄米的 `orca_mdci` 方法。

- **外部方法**
  - 将 `ExtOpt` 接口扩展至解析 Hessian 矩阵。
  - 支持静电嵌入下的 External/QM2 和 External/MM 梯度，外部程序还须提供 `.pcgrad` 文件。

- **几何结构**
  - 新增对 MOL/SDF 文件格式的支持。
  - 提高 PDB 文件的存储性能。
  - **不兼容变更：** 将 `GhostFrags` 的定义移至 `%frag` 块。

- **几何优化与扫描**
  - 将 `modify_internal` 扩展至几何优化。
  - 将冗余内坐标扩展为广义冗余坐标。
  - 约束优化和扫描现支持广义冗余坐标。
  - 新增 `SCHLEGEL` 初始 Hessian 矩阵。

- **IRC**
  - 支持质量加权坐标。
  - 新增 LQA 步和 Bulirsch-Stoer 校正步。
  - 新增多种 Hessian 更新方法：
    - 解析重算。
    - 数值重算。
    - Ruedenberg 更新。
    - Murtagh-Sargent（SR1）更新。
    - Powell-Symmetric-Broyden（PSB）更新。
    - Bofill 更新。
  - 重构了输出。
  - 新增梯度步（`gstep`）收敛判据。
  - 新增预设收敛阈值：`LooseIRC`、`NormalIRC`、`TightIRC` 和 `VeryTightIRC`。
  - 新增 `ReportProfile` 输出文件。

- **MD**
  - MD 模块使用 `orca_mm` 时支持周期性边界条件。

- **MDCI**
  - UHF IP-EOM-DLPNO。
  - UHF IP-EOM：支持 DoAlpha/DoBeta 的 Dyson 轨道。
  - UHF IP-EOM-DLPNO：支持 DoAlpha/DoBeta 的 Dyson 轨道。

- **MM**
  - 实现用于周期性边界条件的平滑粒子网格 Ewald 算法。

- **MOIST**
  - 新增模块化开源隐式溶剂化工具包（MOIST），可用 `MOIST`、`FASTMOIST`、`VERYFASTMOIST`、`GSOLV`、`SOLVENT(name)` 或 `%moist` 块启用。`NOMOIST` 可在后续作业中关闭该功能。
    - 空腔：`SVDW-DROP`（默认）、`ISODENSITY`、`ISWIG`、`CFC-DROP`、`SvdW-MT` 和 `CFC-MT`。表面网格包括 `MOISTGRID0` 至 `MOISTGRID3` 以及 `MOISTGRIDREF`。
    - 溶剂化模型：`IEFPCM`、`SSVPE`、`LPB`、`SLIC`、`NONLOCAL`、`DPCM` 和 `DPCM-ORIGINAL`，均支持解析梯度。
    - 压力模型：压力–体积功（`PV(p)`）和 `GOSTSHYP(p)`，均支持解析梯度。
    - 溶剂化自由能：新增 `!GSOLV` 关键词，通过一份输入即可计算 Delta G_solv，并按 MOIST 各分量与溶质极化贡献分解。

- **MP2**
  - RIJKMP2 的高效专用实现，支持能量、梯度和轨道优化，适用于 RHF、UHF 和高自旋 ROHF。

- **性质**
  - RIJK Hessian 矩阵（RHF 和 UHF）。
  - 极性表面积（PSA）计算。
  - 拉曼光谱：
    - 计算极化率梯度时计入交换相关积分格点位置和权重的导数（新默认设置）。
    - 改进输出：列出极化率对简正模式的导数。
    - 用于极化率梯度的二阶算法（无需几何响应）。
    - 可在输入中提供 `.hess` 文件。
  - SCF 线性响应：默认以 SOC0 方法处理 A 张量的二阶贡献，也可选用常规方法。
  - CASSCF 线性响应：
    - Pople、DIIS、CG 和 Davidson 线性方程求解器（默认 Davidson）。
    - 新增对 CSF-ICE、ACCCI 和 CFGCI 这几种 CI 求解器的支持。
  - 实现 HF 和 DFT 下 Aiso 与 Adip 超精细耦合的解析梯度。
  - QDPT 与磁性质：
    - 为多参考电子结构方法提供统一的 QDPT 磁性质驱动程序。
    - 将 QDPT 驱动程序扩展至 AUTOCI 框架内的全内收缩多参考方法。
    - 支持 FIC-NEVPT2、FIC-NEVPT3、FIC-NEVPT4(SD)、FIC-MRCI 及相关多参考电子相关方法。
    - 在统一的 QDPT 框架下计算 g 张量、零场分裂、磁化强度、磁化率和磁圆二色性（MCD）。
  - 支持偶极–四极和四极–四极电微扰下的动态极化率。
  - 可选择多种范数（`Frobenius`、`Maximum`、`Manhattan`）检查收敛性。
  - 相对论 NTO 和 NDO：
    - 由复数自旋–轨道耦合跃迁密度得到自然跃迁轨道（NTO）。
    - 由相对论态密度和差分密度得到自然差分轨道（NDO）。
    - 通过解析相位优化使复数跃迁密度的实部最大化。
    - 对相对论 NTO 采用实部投影奇异值分解。
    - 对相对论差分密度作实对称对角化以求得 NDO。
    - 将相对论 NTO 和 NDO 导出至 .gbw 文件，供可视化和化学解释使用。

- **性质文件**
  - 在 `SCF_Energy` 中存储 $<S^2>$ 值。
  - 在 `SCF_Timings` 中存储 SCF 迭代次数。

- **RI-RPA**
  - 实现单位算符分解无规相近似相关能方法：
    - 以 KS 或 HF 轨道为参考的 RI-RPA：弛豫密度和解析梯度。
    - 采用 Goerling 的 sigma 泛函的 RI-RPA：能量、弛豫密度和解析梯度。
    - 结合隐式溶剂模型（CPCM 和 SMD）的 RI-RPA：能量、弛豫密度和解析梯度。

- **SCF**
  - SCF 优化（TRAH）支持冻结芯轨道和反芯轨道。
  - 实现 SCF 水平的磁化率计算，支持 DFT、meta-GGA、CPCM、ECP 和点电荷（RHF 和 UHF）。
  - 实现一系列 SCF 求解器：SmartSCF、SmartSCF(AH)、SmartSCF(BFGS)。
  - 实现 PModel+ 初始猜测。
  - 实现适用于整个周期表（f 区元素除外）的 PAtom2 初始猜测。
  - 新的 RIJK 实现提高了能量和梯度计算效率。
  - 改进 ECP 积分，并为 Hessian 矩阵及 CP-SCF 几何微扰实现解析 ECP 积分。
  - 新的 Obara-Saika 积分引擎提高了 GC 和 SEG 基组的计算效率，并为 GIAO、SOC、GAUGE 和 SS 积分及其一阶导数添加计算内核。
  - 新的 COSX26 实现可用于能量、梯度和 SOMF。
  - 新增 COS-BUPO/J：对长程相互作用采用分层多极近似（BUPO），由此以线性标度的半数值球链法处理 Hartree-Fock 和密度泛函理论中的库仑相互作用。
  - 为 RIJK 接入 NVIDIA cuEST。

- **溶剂化**
  - 在 ORCA/openCOSMO-RS 计算中生成 Sigma 分布。
  - 计算 sigma 矩（最高 6 阶）和氢键受体／供体矩（最高 4 阶）。
  - ORCA/openCOSMO-RS 计算中每个环允许的最大原子数由 12 增至 24。

- **SURFF**
  - 实现简单、通用且稳健的力场（SURFF）。
  - 与 GOAT、DOCKER、SOLVATOR、MD 和 QM/SURFF 全面集成，可计算能量和梯度。

- **其他**
  - 为 CP-SCF、TD-DFT、GIAO 右端项等提供 RITrafo 模式，加快中等大小分子的计算。

(sec:appendix.changelog.improvements)=
## 功能改进

- **AUTOCI**
  - 降低内存占用。
  - NEVPT4(SD)：新增即时计算 4-RDM 的算法“D4Step Efficient”。
  - 基于 CASSCF 的方法支持隐式溶剂化（CPCM）。
  - FIC-CEPA-0/ACPF 的未弛豫 1-RDM。
  - 提高 CC GIAO-NMR 屏蔽计算的性能。
  - 改进 (T) 能量、梯度及性质计算的并行效率。
  - 改善求解器的收敛性，并新增 GMRES 求解器。

- **AVAS**
  - 现将 `NEl` 和 `NOrb` 写入 GBW 文件，改进多参考计算的重启功能。

- **基组**
  - 将 AutoAux 允许的最大角动量提高至 10。

- **CASSCF**
  - 提高跃迁矩计算的效率，包括 QDPT 驱动程序中的跃迁矩计算。
  - 更改默认 CI 初始猜测：当解足够好时，复用上一轮 CI 矢量作为下一轮 CI 迭代的猜测（关键词：`RIter/Restart_GTol`）。
  - 当 NRoots = NCSF 时，SA-CASSCF 现通过组态平均 Hartree-Fock（CAHF）运行。
  - RIJK CONV 可使用两个不同的辅助基组，例如 `!RIJK CONV def2-TZVP/C /JK`。
  - 通过 `%casscf printGState` 扩展各态轨道梯度的输出。
  - 显式指定的 Nel 和 Norb 始终优先于 GBW 文件中的值。
  - 如果未指定 Nel 和 Norb，则从 GBW 文件读取。
  - 为 TRAH-CASSCF 新增常规积分模式 `Conv`（用于积分变换和 Fock 矩阵）。
  - 消除较大体系 DLPNO-NEVPT2 计算中的存储瓶颈。

- **DFT**
  - 对于 SCS 双杂化密度泛函（如 SCS-wB2GP-PLYP、SOS-PBE-QIDH），CIS(D) 校正的间接 SCS 参数现也用于基态 MP2 校正。
  - 允许通过输入覆盖 LibXC 泛函的 NLb/NLC 设置。

- **EDA-NOCV**
  - CPCM 空腔处理：改进 `CPCM` 溶剂化与 `BSSE` 设置的一致性。设置 `BSSE TRUE` 时，幽灵原子参与空腔构建；设置 `BSSE FALSE` 时，各片段使用各自的空腔。
  - 片段基组和轨道的对应关系：改进了片段与加合物的基函数排序不同时的处理，尤其适用于 `BSSE FALSE` 的计算。
  - 扩展输出与诊断：更详细地报告 EDA-NOCV 设置，并针对能量分解、轨道贡献、色散和片段参考态增加一致性检查。

- **F12**
  - 可通过 `%method F12CABSSingles_MaxIter` 设置 F12 的最大迭代次数。

- **Fragmentator**
  - `FragProc Aminoacids` 现可识别 SEM。

- **几何结构**
  - 扩展对 hybrid-36 和回绕编号格式 PDB 文件的支持。多尺度计算也可按这两种格式写出 PDB 文件。

- **几何优化与扫描**
  - 更新通过输入块设置的阈值，使其与简单关键词对应的设置一致。
  - ActiveAtoms 的适用范围扩展至 MM 和 QM/MM 以外的计算。

- **轨道局域化**
  - 统一内禀原子轨道（IAO）的排序。
  - 若轨道基组使用 ECP，则为 IAO 自动切换至 ECP 极小基组。

- **MD**
  - 加快 MD 过程中对原子重叠的检查，尤其适用于大体系，并考虑周期性。

- **MDCI**
  - UHF IP/EA EOM + DLPNO：改进正则和 DLPNO 计算中的 Davidson 求解器。

- **PAL**
  - 推广了 `PALn` 和 `PALn(kxj)` 关键词的用法。

- **绘图**
  - 可在交互菜单中修改绘图盒边界。

- **性质**
  - 改进 g-ROHF，涉及激发态、响应和梯度（包括 ROKS 梯度）。
  - 提高 SCF 和 CASSCF 线性响应性质计算的数值稳定性。
  - CASSCF 线性响应性质：
    - 用户可选择将性质梯度和响应解矢量存放在磁盘或内存中（默认使用内存）。
    - 输出响应参数与微扰信息。
    - 整体性能有所提高。
  - 新增检查，确认 Kramers 对的数目对所请求的性质而言是否合理。
  - 在所支持的多参考方法中，统一处理非相对论及相对论跃迁密度和态密度。
  - 改进自旋–轨道耦合电子态的分析和可视化。

- **性质文件**
  - 提高性质文件的读写效率。

- **RI-RPA**
  - 加快 RI-RPA 能量计算。

- **SCF**
  - 更新通过输入块设置的 SCF 阈值，使其与简单关键词对应的设置一致。

- **VPT2**
  - 允许用户自定义 Fermi 共振分母的去微扰阈值及最低频率截断值。

- **壁势**
  - 新增反射壁势。

- **xTB**
  - 新增简单输入关键词 `!g-xTB`，用于通过 xtb 接口调用 g-xTB 方法。

- **其他**
  - CASSCF、RASCI 和 ICE 默认使用新的基于组态的 CI 求解器。

(sec:appendix.changelog.defaultchanges)=
## 默认设置变更

- **CASSCF**
  - 当解足够好时，复用上一轮 CI 矢量作为下一轮 CI 迭代的初始猜测（关键词：`RIter/Restart_GTol`）。

- **DeltaSCF**
  - 现默认采用冻结与释放方法。

- **IRC**
  - 修改默认收敛阈值。
  - 初始步现默认使用 `LENGTH` 选项。

- **数值频率**
  - 对于带电分子，默认关闭 NumHessTransInvar，除非用户明确要求启用。

- **性质**
  - g 张量的默认规范原点改为自旋密度中心。
  - 拉曼光谱：计算极化率梯度时，默认采用交换相关积分格点位置和权重的导数。
  - SCF 线性响应：对 A 张量的二阶贡献默认采用 SOC0 方法。
  - CASSCF 线性响应：默认的线性方程求解器改为 Davidson。

- **SCF**
  - SOMF 默认采用“与 SCF 相同的近似”（例如 RIJK-SOMF、RIJCOSX-SOMF）。

- **其他**
  - CASSCF、RASCI 和 ICE 现默认使用基于组态的 CI 求解器。

(sec:appendix.changelog.bugfixes)=
## 错误修复

- **ANISO**
  - **不兼容变更：** 为与其他模块保持一致，输入关键词 `Plot` 改为 `DoPlot`。

- **AUTOCI**
  - 修复 AUTOCI 在分批处理时因除零而崩溃的问题。
  - 修复 AUTOCI 在较大活性空间下因缓冲区溢出而崩溃的问题。
  - 修复 2RDM 的重命名和 JSON 解析。

- **AVAS**
  - 修复多体系（多片段）AVAS。

- **CASSCF**
  - 修正单电子积分输出，使其遵循 `%output` 的设置。

- **CIS**
  - 修复 NRoots>NGuessMat 时的处理。
  - 修复高输出级别下 SOCME 的 X 和 Y 分量值互换的问题。

- **D4 校正**
  - 修复存在点电荷时的 D4 校正。

- **DeltaSCF**
  - 修复 GMF 中手动设置目标鞍点阶数的问题。
  - 修复芯电离态的处理。
  - 修复 RHF/RKS 框架下双激发的计算。

- **DFT**
  - 修正 P86 相关 GGA 泛函，使其采用正确的底层 LDA 相关泛函（PZ81）。
  - 修复 B97-3c GIAO 计算报出“Exchange functional cannot be used with XCFun”并崩溃的问题。
  - 修复 r2SCAN 等特殊泛函配合大型网格时多批次 Hessian 计算出错、导致频率错误的问题。
  - 修复采用 meta-GGA 泛函时 GIAO 响应中的电流密度。
  - 修复区间分离泛函的 RIJK 梯度。

- **DMRG**
  - 修复 BLOCK 代码中未定义指针的处理逻辑，消除由此引起的不规则崩溃和运行时异常。

- **EDA-NOCV**
  - 修复开壳层 EDA 双杂化计算中片段 MP2 密度文件的读取。

- **ELPROP**
  - 修复 `BaseName` 过长时的崩溃。
  - 修复使用 PGC 计算原子电性质时的崩溃。

- **ESD**
  - 如果在未使用 LIBXC 的情况下请求 B88 的三阶泛函导数，程序现会提前中止。

- **外部方法**
  - 修正 `.engrad` 文件，使其与输出中打印的最终梯度一致。

- **几何优化与扫描**
  - 修复 `!OPT` 和 `!COPT` 从 `.carthess` 文件重启的问题。
  - 新增对 `%geom constraints` 中原子索引的有效性检查。
  - 修复使用 TDDFT 的三重态–三重态锥形交叉优化。

- **LeanSCF**
  - 修复使用用户自定义 CSF（`ROHF_CASE User_CSF`）和较大（最终）网格时，COSX ROHF 最终能量的计算。

- **MD**
  - 修复良调节元动力学中沉积高斯势丘过小的问题。

- **MDCI**
  - 修复 RHF STEOM（以及 DLPNO）中单重态 NTO 被三重态 NTO 覆盖的问题（DoSTEOMNatTransOrb 和 DoTriplet 均为 true 时）。
  - 修正 UHF CVS-IP + STEOM 中的振幅排序。
  - 修复 STEOM + DoSimpleDens 中计算 NTO 时的崩溃。
  - 移除强制对称化，修复 ADC(2) 中的 NTO。

- **MM**
  - 修正 `anglesUB` 的解析梯度。

- **NEB**
  - 修复使用 XYZ 文件时 QM/Active 区域缺少 `CI_converged` 和 `TS_converged` 文件的问题。
  - 修复从 `.gbw` 文件重启的问题。
  - 修复 `.gbw` 文件并非由之前的 NEB 计算生成时 `NEB_Restart_GBW` 的行为。
  - 修正 S-IDPP 初始路径搜索中的四元数旋转。

- **数值频率**
  - 修复 SC-NEVPT2 的数值频率计算。
  - 修复 Reduced TGeneralCI 对象的数值频率计算。

- **并行计算**
  - 修正并行 FMM 解析梯度。
  - 修复读写竞争导致 `orca_eda` 随机崩溃的问题。
  - 修复迭代未收敛时 MDCI 崩溃的问题。

- **PNMR**
  - 修复性质文件中缺少某个输入张量时的段错误。

- **性质**
  - 修复仅用弛豫 CC/MP2 密度计算 Aorb 时密度容器内容的输出。
  - 启用原子电性质时同时启用整体电性质，修复 `QuadrupoleAtom` 崩溃及 `PolarAtom` 缺少输出的问题。
  - 修正未按顺序选择原子核时的 CASSCF 线性响应 A 张量。
  - 修复请求 QDPT 与实微扰线性响应联合计算时的问题。

- **性质文件**
  - 修复 TD-DFT 三重态的存储。
  - 修正 `SCF_Energy` 中存储的 IRREP。

- **QM/MM**
  - 修复 QM/MM XYZ 输出文件中缺少能量的问题。
  - 修复 QM/MM 计算中 `PCDTrim` 引起的段错误。
  - 电荷解析失败时，计算现会中止。

- **溶剂化**
  - 修正 ROHF CPCM 解析梯度。

- **VPT2**
  - 修正出现 Fermi 共振时的去微扰方案。

- **其他**
  - 修复简单输入关键词被错误部分匹配的问题。
  - 修复辅助基组中 l>7 时 RI 积分循环中的崩溃。
  - 修复 COSX 使用 cc 系列基组时因内存估算错误而崩溃的问题。
  - 修复 DLPNO_Openshell 因缺少 `StorageType Shared` 而崩溃的问题。
