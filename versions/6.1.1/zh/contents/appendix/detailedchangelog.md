```{only} html
<span data-index="remove-from-meili" hidden></span>
```

(sec:appendix.changelog)=
# 详细变更日志

## ORCA 6.1.1 的变更

### 新增功能

#### TD-DFT / CIS
- 通过 `%cis` 块调用自旋翻转计算时，支持计算自然跃迁轨道（NTO）。

#### STEOM-CC
- RHF STEOM/IP/EA 计算现可输出对称性标记和 $S^2$ 值（此前仅 UHF 支持）。
- 可使用 `orca_2json` 将 STEOM 单激发振幅导出为 JSON 格式
  （需设置 `%mdci DoStoreSTEOM true end`）。
- 可将所有根的激发能、活性成分百分比和 $S^2$ 导出到性质文件，
  还可选择导出各根所属的不可约表示。

#### SOC-CI
- 支持在 HEAT 热化学计算中使用 SOC-CI。

### 问题修复

#### DFT
- 修复了近似自旋投影方法（APM）在以下两种情况下发生的崩溃：将解析梯度与 CPCM 联用，或将 `optTS` 与 `NumHess` 联用。
- 支持在含点电荷的计算中使用 D4 色散校正。

#### MP2
- 修复了轨道优化双杂化泛函计算中的崩溃问题。

#### DeltaSCF
- 当手动设置的鞍点阶数与估算值不同时，GMF 现可正确使用手动设置的阶数。

#### TD-DFT
- 修复了线性相关性导致 LUMO 系数向量为零的问题。
- 修复了重启计算的问题。
- sTDA/sTD-DFT 吸收光谱和圆二色性（CD）光谱现已恢复与 `orca_mapspc` 的兼容性。

#### ROCIS
- 修复了包含自旋–轨道耦合的 RIXS 计算中的崩溃问题。

#### (ST)EOM-CC
- 修复了 UHF DressJK 中的并行同步问题。
- 修复了设置 `DoCOSXEOM = true` 时，UHF 三内部指标修饰（3-internals dressing）中 AO-K(C) 的并行实现问题。
- 修复了 UHF EOM 中 T1K/T1J 和 AO-K(C) 的矩阵容器问题。
- 作业完成后现会移除矩阵容器。
- STEOM 的 CIS 步骤现使用 `orca_cis`，以提高稳定性并找到低能态。
- 修复了 DressJK 在仅有一个 β 电子时出现的问题。
- RHF STEOM 现会将对称性信息传递给 OPA。

#### AUTOCI
- 修复了 NEVPT4/FIC-MRCI/FIC-MRCC 中整数溢出导致的崩溃问题。
- 修复了分批处理错误导致内存用量超过 `%maxcore` 的问题。
- 修复了输出振幅时内存用量过高的问题。
- 响应方程未收敛时，计算现会中止。
- 降低了 lambda 方程和响应方程中的数值噪声，减少了因迭代停滞而导致的失败。
- 修复了同时请求计算梯度和响应时发生的崩溃问题。

#### CASSCF
- 修复了基组存在线性相关性时，`!MORead`/`!PAtom` 与 `!CMatrix` 的相关设置导致分子轨道系数不满足正交条件、进而引发崩溃的问题。
- 修复了 CAS(0,0) 的 `PModel` 初始猜测问题。
- 修复了 CPCM 与 NEVPT2-F12/DLPNO-F12 联用时的崩溃问题。
- 修复了 DMRG 报错“number of Sweep_iteration less than Num_schedule”并崩溃的问题。
- 修复了通过 ref 子块 `%casscf refs ...` 指定参考态时的崩溃问题。

#### MCRPA
- 修复了轨道试探向量的范数为零时出现的问题。

#### 分子力学
- 修复了 `SwitchForceLJ` 和 `ShiftForceCoulomb` 导致 LJ 和库仑相互作用的能量及梯度出现随机偏差的问题。

#### QM/MM
- 修复了 FMM-QM/MM 中的崩溃问题。
- 修复了 GOAT 与 QM/MM 联用时，读取完整结构系综偶尔发生的崩溃问题。

#### 基组
- 修正了 pcH-n 和 aug-pcH-n 基组。

#### 溶剂化
- 修复了 DLPNO-CCSD/PTES 使用 ANO 基组时的崩溃问题。
- 修复了 SMD 与虚原子或点电荷联用时的崩溃问题。
- 修复了设置 `LRCPCM = false` 时的崩溃问题。
- ORCA/openCOSMO-RS 计算现会遵循 `MaxCore` 设置。
- 修正了内置 ALPB 模型对氯仿的处理。

#### 片段
- 修复了 GOAT 输出中遗漏片段 0 的问题。
- 修复了 Fragmentator 在处理 `Extend` 和 `NotAssigned` 时的片段编号问题。

#### 几何优化

- 修复了 `%geom MAXITER 50` 设置未生效的问题。
- 修复了 `OptimizeHydrogens` 未涵盖所有不含氢原子的二面角的问题。

#### IRC

- 更正了 `Monitor_internals` 中各项的顺序。
- 修复了在 TDDFT 激发态上进行 IRC 计算时的问题。

#### GOAT

- 修复了 GOAT-COARSE 对手动定义的片段计数有误的问题。

#### DOCKER/SOLVATOR

- Solvator 为溶质片段分配的索引现在正确地从 1 开始。
- DOCKER 在群体搜索步骤中应仅进行单点能计算，不进行几何优化。
- 修复了 DOCKER 在最后一步处理优化失败结果时的问题。
  现在，优化失败的结构不再写入最终文件。

#### Hessian 矩阵

- 修复了 OOMP2 和 OOCCD 在启用 `FrozenCore` 时计算数值 Hessian 矩阵会崩溃的问题。
- 修复了 MDCI 在使用 `MDCI_DEN_NONE` 时计算数值 Hessian 矩阵会崩溃的问题。
- 修复了使用 PGC 计算解析 Hessian 矩阵时程序崩溃的问题。
- 现在会将正确的自旋多重度写入 Hessian 文件。

#### EPR

- 修复了采用 DKH 计算超精细耦合的轨道贡献（`Aorb`）时程序崩溃的问题。

#### EDA-NOCV

- 隐式溶剂化方法的 EDA 分解现已包含先前缺失的 SMD–CDS 项。
- 对于自洽和非自洽两种形式，EDA 分解现均已包含非局域色散校正。
- 已从 Fock 算符中移除 CPCM 贡献。
  Delta CPCM 介电项现在表示整个分子的介电贡献与各片段介电贡献之和的差值。
- 对于杂化泛函，已从静电项中移除 Hartree–Fock 交换能贡献，并将其计入总交换项。

#### 对称性

- 已更改 `%Symmetry` 输入块中 `SymRelaxOpt` 和 `CleanUpGradient` 两个选项的默认值。
  几何优化期间默认不再重新确定分子点群（`SymRelaxOpt false`），因为要使发生变化的对称元素与坐标轴对齐，需要旋转分子，而 ORCA 的设计无法处理这种情况下的分子旋转。
  现在通过从梯度中移除所有非全对称分量来保持分子点群（`CleanUpGradient true`）。
- 使用 MOREAD 生成初猜时，程序会确定各初猜轨道所属的不可约表示，并通过投影到对称性匹配轨道上来纯化分子轨道。
- 启用对称性时，用户现在可以选择 CMATRIX 和 CACTIVE 初猜模式。
- 修复了在 LeanSCF 中引入对称性时出现的若干问题。

#### 并行化

- 修复了 MCRPA 和 EDA 在多节点运行时的问题。
- 修复了 IAJB 积分变换中因各进程重复写入而导致磁盘用量随 `NProcs` 增加的问题。
- 修复了并行运行时 RPA 相关能输出有误的问题。
- 修复了 USTEOM 中会导致程序崩溃且难以复现的 I/O 竞态条件。
- 修复了 UHF STEOM 在多个节点上运行时崩溃的问题。
- 修复了 GS-ROCIS 预条件器在并行运行时的问题。
- 已禁用 GOAT 的分组并行，因为 GOAT 会自动分配计算核心。

#### JSON 导出

- 修正了 TDDFT/RPA 的 X-Y 振幅。

#### 性质文件

- 现在会保存通过数值方法计算的 Hessian 矩阵。
- 修复了 `orca_pnmr` 无法在性质文件中找到 D 张量的问题。
- 修复了某些计算类型在设置 `JSONPropFile True` 时保存的 JSON 数据不完整的问题。

#### 其他修复

- 修复了某些情况下 MBIS 电荷输出为 `NaN` 的问题。
- 修复了 SOC-CI 中的符号错误。
- 避免了对含哑原子或幽灵原子的体系进行 ADLD(D3/D4) 计算时程序崩溃的问题。
- 混合使用笛卡尔坐标和内坐标时，保留给定的内坐标连接关系。
- 修复了 UHF 单重态缺少响应自旋密度的相关问题。
- 移除了 SHARK 中对原子数和基函数数目的固定上限。
- ESD：修复了设置 `USEJ FALSE` 时 J 矩阵未按单位矩阵输出的问题（此时计算本身会忽略 J 矩阵）。
- 更正了 ORCA 6.0 引用文献的 DOI。

### 改进

#### DFT

- 缩短了使用 LibXC 的 LDA 泛函时的计算时间。

#### DeltaSCF

- 现在可以利用电子 Hessian 矩阵最低的几个本征值更新 LSR1 预条件器，以降低发生变分坍缩的可能性。
- 现在可以将 GMF 预条件器与动态梯度展开预条件器混合使用，以提高其稳健性。

#### F12

- 新增了用于指定 CABS 单激发方程最大迭代次数的关键词：`%method F12CABSSingles_MaxIter 100`。

#### 其他改进

- 优化了并行计算 SOS EPR 性质时的 I/O。
- 优化了 QDPT 跃迁密度的构建过程。
- 现在可以检测出不受支持的选项组合：AutoCI + Conventional、SDiagnostic + DLPNO。
- sTDA/sTD-DFT 现在会同时输出长度规范和速度规范下的圆二色性（CD）光谱。

## ORCA 6.1 的变更

### 新功能

#### 启动、初猜与 LeanSCF

- 新增 BUPO 算法。
- 显著降低了启动、初猜和 LeanSCF 阶段的内存用量。

#### DFT

- 新增 B3LYP-3c 方法。
- 使用原有的 D3 参数，将 HF-3c、PBEh-3c、B97-3c 和 B3LYP-3c 的适用范围扩展至 Fr–Pu，并将 r2SCAN-3c 的适用范围扩展至 Lr（Z=103）。
- 新增 ADFT，支持能量、梯度、响应和 TD-DFT 计算，不支持 GIAO 或解析 Hessian 矩阵。
- 新增 Andreas Görling 方案的 RPA 相关能计算，尚不支持梯度、密度或响应计算，可使用 NumGrad 和 NumFreq。
- 为双杂化泛函 B2NC-PLYP 新增简单输入关键词。
- 为多种 DFT 泛函新增 `LibXC(method)` 形式的简单输入关键词，例如 TASK-LDA、revTM、HSE06 和 GAS22。

#### 原生 xTB 方法

- 原生实现 GFN1-xTB，支持能量和梯度计算。
- 原生实现 GFN2-xTB，支持能量和梯度计算。
- 原生 xTB 方法可使用 ORCA 的 SCF 和绘图功能。可使用 `orca_plot` 绘制分子轨道、密度和分数占据密度（FOD）。
- 新增自旋极化方法 spGFN1-xTB 和 spGFN2-xTB。
- 可通过 JSON 参数文件自定义 GFN1-xTB 和 GFN2-xTB 的参数。
- 为 xTB 方法原生实现了 ALPB 溶剂化模型。

#### 溶剂化

- 支持 DRACO 解析梯度。

#### SCF 线性响应

- 支持解析计算拉曼强度，适用于 HF 和最高至 meta-GGA 层级的 DFT，支持 RIJ、COSX、隐式溶剂化及外部点电荷。计算速度显著快于 NumFreq。
- 支持计算静态偶极–偶极–偶极超极化率，适用范围与拉曼强度计算相同。

#### 轨道定域化

- 新增基于 IAO 的价层虚轨道定域化方法（`PMVVO`、`LIVVO`）。
- 为 IAO 最小基组提供多种选项。
- 可通过 `%loc` 为虚分子轨道单独指定定域化方法。
- 可在输入文件中启用定域分子轨道（LMO）绘图。

#### 几何优化

- 重新设计了 L-OPT。这一用于大体系几何优化的 L-BFGS 优化器比以往更高效。
- 可使用 `!RIGIDBODYOPT` 将结构或片段作为刚体进行优化。
- 用 X/Y/Z 笛卡尔坐标约束取代了原先冻结坐标的 `$` 语法。

#### NEB

- 使用 S-IDPP 生成初始路径，提高了路径生成的稳健性。

#### 激发态

- 可使用 UHF IP-EOM-CCSD 和 STEOM-CCSD 分别计算芯层电离能和激发能。
- 基于 RHF/UHF 的正则及 BT-PNO 版本的 IP-EOM 和 STEOM-CCSD 支持在一次计算中处理多个芯轨道（DLPNO 目前每次只能处理一个芯轨道）。

#### GS-ROCIS

- 已实现自旋–轨道耦合。

#### DeltaSCF

- 新增广义模式跟随法。
- 新增冻结–释放法。

#### MDCI

- 为 RHF 参考态新增 `DT_in_Triples` 校正，并加入检查，在 $F_{ia}$ 较小时跳过该校正。

#### AutoCI

- 新增三阶 NEVPT（NEVPT3）。
- 新增仅考虑单激发和双激发的四阶 NEVPT（NEVPT4(SD)）。
- 可将单参考 CI/CC 的二阶约化密度矩阵（2RDM）导出为 JSON 格式。
- 支持 UHF CCSDTQ。

#### AutoCI 响应

- 支持计算 RHF CCSD 偶极–偶极极化率，可选择是否考虑轨道弛豫。
- 支持计算 RHF 和 UHF CCSD(T) 偶极–偶极极化率，可选择是否考虑轨道弛豫。
- 支持计算 RHF 和 UHF CCSD 四极–四极极化率，可选择是否考虑轨道弛豫。
- 支持计算 RHF 和 UHF CCSD(T) 四极–四极极化率，可选择是否考虑轨道弛豫。
- 支持计算 RHF 和 UHF GIAO-CCSD 的 NMR 屏蔽，可选择是否考虑轨道弛豫。
- 支持计算 RHF 和 UHF GIAO-CCSD(T) 的 NMR 屏蔽，可选择是否考虑轨道弛豫。
- 支持计算 UHF GIAO-CCSD 的 EPR g 张量，可选择是否考虑轨道弛豫。
- 支持计算 UHF GIAO-CCSD(T) 的 EPR g 张量，可选择是否考虑轨道弛豫。

#### CASSCF 模块

- 支持采用全秩形式的 ICE NEVPT2（ICE-FR-NEVPT2）。
- 多组态对密度泛函理论（MCPDFT）
  - 支持转换泛函 tLDA、tPBE 和 tPBE0。
  - 支持复数转换泛函 ctLDA、ctPBE 和 ctPBE0。
- 长程 CASSCF 与短程 DFT（srDFT）相结合
  - 支持短程泛函 sr-LDA、sr-PBE 和 sr-PBE0。
  - 支持短程对密度泛函 sr-ctLDA、sr-ctPBE 和 sr-ctPBE0。
  - 在 RI-J 和 RI 积分变换中，对范围分离积分采用稳健的 RI 近似。
- 支持结合 MCPDFT 和 srDFT 方法，采用有效哈密顿量 CI-DFT 方案计算激发态。

#### CASSCF 线性响应

- 在 `%casresp` 块中新增选项，可分别启用或关闭轨道响应、解锁定和 Olsen 预条件器。
- 已实现核–轨道微扰，可计算 EPR A 张量中的 `Aorb` 贡献。
- 新增分块预条件器，可减少迭代次数并缩短计算时间。

#### 多参考（MR）方法

- RASCI / ORMAS 模块。

#### MCRPA 模块

- 采用分块预条件器，减少迭代次数并缩短计算时间。
- 可关闭轨道响应，此时相当于进行 CAS-CI 计算。

#### 多尺度计算

- 可自动生成 QM 区域和活性区域。
- 纯 MM 计算现可使用活性原子关键字。
- 新增快速选项 Simple_Eq，用于为 QM/QM2 计算准备拓扑。

#### 分子动力学（MD）模块

- 现支持 Langevin 恒温器（随机力项和阻尼项可分别启用）。
- 约束：现可自动约束所有涉及指定元素（如 H）的键长或键角。
- 限制势：现可使用任意数学表达式自定义限制势函数。
- 新增“回转半径”集体变量（Colvar），可通过施加限制势使体系保持球形，例如使液滴保持球形。
- 元动力学：现可使用任意数学表达式自定义集体变量。
- 现可在 MD 模拟过程中修改原子质量。
- 新增多种速度初始化选项，例如让指定分子转动或平移。
- 新增“参考轨迹”功能，可对已有轨迹中的快照重新进行计算。
  还可计算沿路径所做的功。
- 采用波函数外推（ASPC），减少所需的 SCF 迭代次数。
- 可对原子施加任意附加力，例如用于测试自定义偏置势。

#### 热化学

- 对角 Born-Oppenheimer 修正。
- 可采用近似二分量方法计算总能量的自旋–轨道耦合修正。

#### 核磁共振（NMR）

- 现可结合 X2C 和有限核模型计算核磁屏蔽常数。

#### 能量分解与波函数分析

- London 色散能的原子分解（ADLD）。
- 交换能的原子分解（ADEX）。
- 用于共价键的局域能量分解（COVALED）。
- 采用新的 ETS-NOCV 实现。
- 现可使用 X2C 哈密顿量进行局域能量分解（LED）。
- 当参考波函数来自非杂化 DFT 计算时，现可在 DLPNO-CCSD(T)-LED 计算中使用 RIJCOSX。

#### AILFT

- 扩展空间 AILFT（ESAILFT）。

#### 磁弛豫速率

- Orbach 和 Raman II 弛豫途径（`orca_magrelax`）。

#### RESP/CHELPG 电荷

- 可使用抛物型和双曲型约束拟合 RESP 电荷。
- 现可定义等价原子组，使同组原子具有相同的电荷。

#### ANISO

- 更新了 ORCA 中的 ANISO 接口，使其支持 MRCI。

#### 基组

- 为 Ga–Kr 提供 6-31G* 基组。
- 新增 CRENBL 基组和 CRENBL-ECP 有效芯势。
- 新增 Jensen 基组：pcX-n、aug-pcX-n、pcH-n、aug-pcH-n（n = 1,2,3,4）。
- 重新实现了 def-SVP、def-SV(P)、def-TZVP 和 def-TZVPP 基组（H–Lr）。
- 将 def2-mSVP、def2-mTZVP 和 MINIX 基组的元素覆盖范围扩展至 Lr。
- 将 def2/J 选项扩展至 Fr–Lr 元素。
- 将 def2/JK 选项扩展至 La–Lu 和 Fr–Lr 元素。

#### 属性文件

- 新增 SCF 耗时和作业耗时。
- 新增 DBOC、gCP 和 SOC 对能量的贡献。
- 新增 ESD 荧光速率。
- 通过 `%output JSONPropFile=true` 即可更方便地转换为 JSON 格式。

#### `orca_2json`

- 可计算并导出原子轨道（AO）基下的 Fock 矩阵，也可分别计算并导出 J、K、XC 和 CPCM 各项。
- 可将 JSON 属性文件转换回 ORCA 原生格式
  （对 6.0 版本文件的支持有限）。
- 新增自旋–轨道耦合（SOC）积分。

#### 其他

- 可从 GBW 文件读取几何结构。
- 数值 Hessian 矩阵计算支持 TransInvar。
- 新增热化学 Compound 脚本，用于执行 Stanton 等人提出的 HEAT 方案。

### 改进

#### TDDFT

- 提高了 `FollowIRoot` 的稳定性。
- TD-DFT 振幅现保存于 GBW 文件中。
- 现可从 GBW 文件重启 TD-DFT 计算。

#### GOAT

- 新增 GOAT-COARSE 选项，用于自动进行粗粒度构象搜索。
- 新增 GOAT-DIVERSITY 选项，用于搜索结构多样性尽可能高的一组构象。

#### DOCKER/SOLVATOR

- 速度提高了约 100 倍，并有多项改进和更新。
- 现可指定搜索中心和范围，将 DOCKER 搜索限定在主体的局部区域内。

#### AutoCI

- 显著改善了 AUTOCI-MP5 能量计算的规模扩展性和运行性能（计算速度、内存和磁盘空间需求）。
- 提升了 RHF CCSD(T) 二阶约化密度矩阵（2RDM）的计算性能。
- 提高了 UHF CCSD(T) 梯度的精度（此前遗漏的三阶和四阶非连通贡献现已补入）。
- 响应计算：显著提升了 UHF CCSD 极化率计算中求解器的性能。
- 响应计算：改为依次求解各扰动对应的响应方程（对于大型计算，所需磁盘空间少于同时求解所有扰动的方式）。
- 改进了打印输出。

#### CASSCF

- 若同时请求 CASSCF 计算和色散校正，程序会在计算开始时终止。
- 为 CASSCF 线性响应（LR）计算添加了有关求解根数的一般性警告。
- TRAH 子模块：最终得到的活性轨道及其排序现与其他 CAS 收敛算法一致。

#### CASSCF 线性响应

- 默认会为 LR 方程的求解确定更合理的收敛阈值。
- 默认锁定已收敛的解。
- 在计算开始时检查是否有可用于 LR 计算的响应参数。

#### OpenCOSMO-RS

- 可使用气相轨道进行溶液相计算。

#### MD 模块

- 新增了多种警告，例如在模拟过程中两个原子靠得过近时发出警告。
- 新增了多种选项，用于处理 SCF 未收敛的情况。
- 随机初始化速度时，默认使体系的总角动量为零（即体系不会整体转动）。

#### 热化学

- 将允许指定的温度数和压力数上限均提高至 100。

#### DKH

- 每对基函数壳层的数据只计算一次。

#### X2C

- 无需网格时跳过网格设置。

#### OPS 重构

- 重要：用于请求多极光谱计算的关键词已简化。Orca 6.0 中的部分关键词已不再可用。

#### QDPT 模块

- g 张量的 `g(OZ/SOC)` 项现已包含 QED 校正因子。
- 现在可以在分子坐标系中打印 g 张量的 `ggauge` 和 `g(OZ/SOC)` 项（需提高 QDPT 的打印级别）。
- CAS 和 MRCI 现支持对态求和。
- 减少了计算自旋–自旋耦合（SSC）对零场分裂（ZFS）的贡献时所需的内存。

#### 属性文件

- 手册现已收录所有属性及其分量的说明。
- 部分分量现可选择性存储，或仅在满足特定条件时存储。
- 除 `!GOAT` 和 `!MD-L-Opt` 外，`!MM` 和 `!GFN-FF` 现在也默认禁用属性文件存储。
- 以下能量属性采用统一的分量结构：
  `SCF_Energy`、`AutoCI_Energies`、
  `CAS_SCF_Energies`、`CAS_DCD_Energies`、`CAS_PT2_Energies`、
  `CIS_Energies`、`MDCI_Energies`、`MP2_Energies`。
- `Calculation_info`：移除了未赋值的 `NumOfFCElectrons` 和 `NumOfCorrElectrons`，并将“最终单点能”移至与几何构型相关的 `Single_Point_Data` 属性。
- 现在会存储 MR-AUTOCI 能量。
- 按计算方法分别记录布居分析结果。
- 按计算方法和电子态分别记录核梯度，并移除了 `ATNO` 分量。
- `G_Tensor`：现在还会存储 `g_PSO`、`g_DSO` 和 `Delta_g` 分量。
- `A_Tensor`、`EFG_Tensor`：移除了 `activeNucs`。

#### 其他改进

- 将 MaxCore 的默认值提高至 4 GB。
- 提升了生成 UCO/UNO 的性能。
- 可通过简单输入行指定 DSD-PBEP86、DSD-BLYP 或 DSD-PBEB95 与 D4 色散校正联用。
- DeltaSCF：改进了与 SOSCF 联用时的预条件器。
- NEB：支持片段准备。
- 对 `orca_mapspc` 进行了多项改进。
- 对 Compound 进行了多项修复、增补和改进。

### 已修复的问题

#### TDDFT

- DCORR 现在应能遵守 MaxCore 指定的内存上限，并在可用内存不足时正常终止计算。
- 修复了 JSON 中 TDDFT/TDA 振幅和 TDA 激发能输出错误的问题。
- 修复了使用半经验方法进行 TDDFT 计算时的错误。
- 修复了启用自旋–轨道耦合（SOC）时基态（GS）能量的存储问题。

#### MDCI

- 为 PTE(S) 和 PTES 构建 CPCM 容器时遵守 MaxCore 指定的内存上限。
- 修复了基于 UHF 的 CCSD 计算在使用 `!CONV` 时产生错误结果的问题。
- 修复了导致 PTE(S) 和 PTES 并行计算结果错误的竞态条件。
- 修复了正则 RHF 和 UHF 的 S 诊断问题。
- 修复了积分变换中的问题。
- 修复了 Brückner UHF CCD 和轨道优化 UHF CCD 中的问题。
- 在 RI/DLPNO 类交换积分的半变换过程中估算所需内存，以防止进程因内存耗尽（OOM）而被终止。
- 若 MDCI 方程未收敛，则停止计算，与 SCF 的处理方式相同。
- 修复了计算对–对积分时偶发的崩溃问题。

#### MP2

- 现在可以使用 ANO 基组进行 MP2 计算。

#### CASSCF/NEVPT2
- 修复：单位换算错误曾导致自定义 `EDIAG` 失败。现在应以 Eh 为单位输入能量。
- 修复：提高了自定义 EDIAG 支持的态数上限（该上限在程序中写死）。
- 修复：使用 TRAH 时，若指定了不受支持的 CI 求解器，程序将中止计算。
- DLPNO-F12-NEVPT2 计算现在默认启用 CABSSinglesCorrection（DoCABSSingles=1）。
- 修复：DLPNO-NEVPT2 计算未正确传递 MaxIter。
- 修复：性质计算未正确使用 QD-NEVPT2 密度。
- 修复：NEVPT2 性质计算现在会跟踪基态的变化。

#### MCRPA 模块
- 消除了输出最终 CI 波函数时的性能瓶颈。此前，当求解的根较多且 CI 展开较长时，该输出步骤会耗费大量时间。

#### QDPT 模块
- `ggauge` 此前仍使用 `CenterOfNucCharge` 作为磁规范原点，现在改用全局设定的磁原点。
- 修复了 g 张量一阶贡献的其他问题，结果现已与 `orca_prop` 一致。
- 修复了 QDPT 使用来自 ROCIS 的跃迁密度时出现的问题。

#### CASSCF QDPT 性质
- 更正了跃迁密度和基态自旋密度的索引。
   - 受影响的性质包括 EFG 张量、RHO、g 张量的一阶贡献以及 SOS 性质。
- 修复了 SSC 计算中的内存问题。

#### QDPT 模块的态求和
- 现在，使用 `DoSOS true` 请求计算 g 张量即可运行态求和计算（此前还必须同时请求计算 A 张量）。
- 在 CAS/MRCI QDPT 计算中纳入所有根时，SOS 得到的 g 张量现在与 CAS 线性响应（LR）计算的结果完全一致（不含轨道响应）。
- 更正了读取跃迁自旋密度的通用流程。
   - 注意：因此，SOS 仅适用于能提供跃迁自旋密度的方法（目前包括 MRCI、CASSCF、CASSCF+NEVPT2 和使用自定义对角能量的 CASSCF）。

#### MD 模块
- 现在可以正确计算作用于集体变量（Colvars）的外力（例如，热力学积分会用到这些外力）。
- 修复了多项错误，包括“too many arguments”（参数过多）错误。
- 修复了 CIS 计算和对称性破缺计算中未计算梯度的问题。

#### 溶剂化
- CPCM 提供多种选项，包括解析法、数值 RI 法和多极展开法。
- QM/MM 计算现在会正确识别 DRACO 关键字。
- 修复了溶质中含有原子序数 >= 106 的元素时，请求使用 CPCM（单独使用 CPCM、使用 SMD 或使用 openCOSMO-RS）会导致程序崩溃的问题。

#### 色散
- 为通过 `!ABC` 启用的 Axilrod-Teller-Muto 型三体色散处理新增了别名 `!ATM`。

#### EPR
- 修复了 EFG 核数与 HFC 核数不同时 `orca_euler` 崩溃的问题。

#### NMR
- 与 ORCA 5 一样，ZORA NMR 计算现在会自动启用 GIAO 单电子积分的数值计算。
- 修复了 DLU-X2C NMR 并行计算中会导致结果错误的竞态条件。
- 默认设置 `Tau=Dobson` 现在可正确应用于 GIAO 计算。
- 使用 ZORA 计算 NMR 耦合常数时，程序将中止计算（该功能尚未实现）。
- 修复了使用 X2C 计算 DSO 耦合项并同时请求计算屏蔽常数时程序挂起的问题。
- 修复了 B97-3c 配合 XCFun 使用时的 GIAO 交换-相关（XC）积分问题。

#### 几何优化
- 仅使用笛卡尔坐标约束时，“大步长”（big step）回退策略现在也应能正常工作。
- 需要执行 `(Re)CalcHess` 时，关闭分组并行。

#### 弛豫势能面扫描
- 现在允许输入负二面角，并改进了错误报告。

#### DOCKER/SOLVATOR
- 修复了对最优结构进行群集采样时出现的问题。
- 修正了惯性主轴坐标系的手性，以避免生成其他立体异构体。
- 修复了部分原子距离几何中心很远时出现的壁势问题。
- 对溶剂尺寸的处理做了小幅修正。

#### Hessian 矩阵
- 修复了 `InHessName` 不同于 `BaseName.hess` 时 `PrintThermoChem` 中的近红外（NearIR）问题。
- 修复了多次写出红外光谱时出现的问题。

#### X2C
- 对已解除收缩的 ANO 基组禁用一般收缩，以解决此前由此导致的运算变慢问题。
- 修复了使用 X2C 时未对 CIS/TDDFT 梯度进行表象变换校正的问题。

#### 热化学
- 修复了计算转动熵贡献时未正确解析 D(inf)h 点群的问题。

#### 惯性张量
- 修复了 VPT2 和 PAF 中的惯性张量计算。

#### 转动常数
- 对单位换算常数做了小幅修正。

#### 基组
- SHARK 和 ORCA 的各项功能现在均支持最高 L=10 的角动量（Hessian 矩阵计算除外）。

#### SCF 线性响应
- 修复了 BHP22 求解器的初始化问题。

#### Windows
- 修复了 `orca_mapspc` 在 Windows 上特有的崩溃问题。
- 现在也可以在 Windows 上并行运行 NumCalc 的子计算（NEB、NumGrad、VPT2 等）。

#### 性质文件
- 使用 N. Lohmann 的库（版本 3.11.3）重新实现了 JSON 输出，以确保输出符合 JSON 语法。
- 降低了内存和时间开销。
- 现在会遵循 `%output PropFile=false`/`!NoPropFile` 关键字的设置。
- `Quadrupole_Moment` 中的 `EXZ` 和 `NUCXZ` 分量原先误存了各自对应的 YZ 分量值。
- 修复了 XTB 作业中 Hessian 矩阵存储错误的问题。
- 修复了 CIS/TDDFT 梯度所对应的根存储错误的问题。
- 修复了 `Chemical_Shift` 中 `SPSO`、`SDSO` 和 `saniso` 分量未存储的问题。
- 修复了部分计算未存储 `Calculation_Info` 的问题。
- MM、XTB 和 ExtOpt 作业现在会存储几何结构和最终能量。
- 补全了 JSON 输出的几何结构中缺失的幽灵原子、片段和 ECP 数据。

#### 其他
- 修复了 SOSCF 中的崩溃问题。
- 现在会清理 DFT 稳定性分析遗留的文件。
- 修复了使用部分广义收缩时原子拟合密度无法正常工作的问题。
- 修复了积分循环中偶发的崩溃问题。
- 修复了 QM/MM NEB 计算未输出 PDB 文件的问题。
- 修复了 GOAT、NumFreq 等读取节点文件时的崩溃问题。
- 修复了设置 `TransInvar=true` 时单边数值梯度计算中的错误。
- 恢复了 `!AIM` 的功能。
- 清除了 AUTOCI 遗留的临时文件。
- 如果在 SCF 中跳过预对角化，现在会恢复原始不可约表示。
- 修复了计算无 β 电子体系的 Hessian 矩阵时的崩溃问题。
- 恢复了 `!DoEQ` 关键字的功能。
- 修复了使用 `!ExtOpt` 的 Opt+NumFreq 或 Opt+IRC 作业在几何优化后提前终止的问题。
- 现在会在 IRC 输出中为所有受监测的内坐标打印表头。
- 修复了 HFLD 在未识别出任何电子对时的问题。
- 取消了 wB97X-3c 只能使用 RIJCOSX 的限制。
- CP-SCF 未收敛时，计算现在会中止。
- CIPSI 中的 RI 积分变换现已可以正常运行。
- 修复了 AO-MP2、QDPT、`orca_2json`、ECP、ROCIS、LFT 等处的内存泄漏。
- 修复了 `orca_mapspc` 在超出偶极近似的情况下输出和分解光谱强度时的问题。
- `orca_vpot`：修复了基组收缩方式改变时的静电势（ESP）计算问题。


### 已移除

#### CASSCF/NEVPT2
- 使用 Cloiszeaux 哈密顿量的 QD-NEVPT2（QDType=QD_Cloiszeaux）。
- NEVPT2 中用于处理约化密度矩阵的部分选项（D4Step=core、D4Step=D4PT）。

#### MCRPA 模块
- 当本征值方程未能收敛时，程序不再提示这可能与 CASSCF 波函数不稳定有关。手册中的相应章节也已移除。


## ORCA 6.0.1 的变更

### 已修复

#### DFT
  - 修复了用 LibXC 泛函覆盖 XCFun 泛函时的崩溃问题。
  - 修复了在 RKS 计算中同时使用 GGA 泛函和 NoRI 时的 Hessian 矩阵问题。
  - 即使通过 `CALC_HESS=TRUE` 或类似设置请求计算 VV10 Hessian 矩阵，程序也会阻止该计算。
  - 修复了非自洽 DFT-NL 计算（wB97M-V、wB97X-V、B97M-V）使用错误轨道的问题。
  - `X_WR2SCAN`：
    - 现在可以在 `%method` 块中单独指定交换项。
    - 修复了请求二阶导数时的崩溃问题。
    - 使用 `X_WR2SCAN` 时，默认禁用 TRAH。
    - 请求二阶导数时，现在会自动切换到数值二阶导数。
    - 为上述变更添加了相应的警告信息。
  - 修正了 PBEh-3c 中氪和锂的 gCP 参数，使其与 Grimme 的独立程序一致。
  - 修正了 r2SCAN-3c 的 gCP 参数，并将其适用范围扩展至 Z=103。
  - 取消了 wB97X-3c 只能使用 COSX 的限制。

#### TD-DFT
  - 修正了使用 `sgradlist` 的 TDDFT 计算中的基态梯度。
  - 修复了在并行计算中将 `DCORR` 设为 2 或 3 并启用 `DoSCS` 时结果错误的问题。
  - 修复了完整 TDDFT 计算无法使用 (D) 校正的问题。
  - 修正了未使用 COSX 时 Hessian/TDDFT 计算的内存估算。
  - 修复了重叠过小时 `FollowIRoot` 仍会更新目标根的问题。
  - 修复了 CIS 中与 `BHP22` 求解器的接口。

#### MP2
  - 修复了常规 U-MP2 计算中的崩溃问题。
  - 修复了并行计算 RI-MP2 密度时的崩溃问题。
  - 修复了使用 SMD 计算 (RI-)MP2 梯度时的崩溃问题。
  - 修复了同时使用 PGC 和 RIJK 计算 (RI-)MP2 密度时的崩溃问题。
  - 修正了 MP2+CPCM 梯度。
  - 修复了 NearIR 与 B2PLYP 联用时的崩溃问题。
  - 修复了性质文件中 MP2 梯度的错误。

#### MDCI
  - 修复了存在 ECP 时未正确应用 SemiCore 的问题。
  - 修复了与 ECP 相关的崩溃问题。
  - 修复了在某些问题中重复生成积分的问题。
  - 恢复了旧版 CITrafos，以解决已报告的性能问题。
  - 补全了使用 RKS 参考态时 (T) 校正中缺失的四阶双激发项（UKS-(T)、RKS-DLPNO-(T) 和 UKS-DLPNO-(T) 已包含该项，对于 RHF/UHF 参考态，该项为零）。
  - 修复了 `UseCISUpdate` 设为 `false` 时 UHF CIS/STEOM 计算中的问题。
  - 修复了 RHF STEOM 中与 TD-DFT 初始猜测有关的问题。

#### AutoCI
  - 修复了在栈上分配大块内存的问题，例如 MRCC 中的此类问题。
  - 修复了 `!Moread Noiter` 在运行时误报“未收敛”的问题。
  - 修复了使用 `!UseSym` 时计算误中止的问题。
  - 计算 AutoCI 梯度时，若请求使用 RI，程序现在会在计算开始时中止，无需等到耦合簇迭代结束。
#### CASSCF/NEVPT2/QD-NEVPT2
  - 修复了基于 SA-CASSCF 解进行线性响应（LR）计算时的问题。
  - 修复了 CASSCF QDPT 中规范原点设置错误的问题。该错误会导致输出具有误导性，有时还会误报找不到确定原点所需的密度。
  - 对 AVAS 初猜中的非活性轨道空间和虚轨道空间进行正则化，以免后续 CASSCF 计算对芯轨道发出不实警告。
  - 修复了 AVAS 在不应选取任何占据轨道时给出错误占据轨道数的问题。
  - TRAH-CASSCF 现在会计算 CASSCF 核梯度所需的广义 Fock 矩阵。
  - 修复了生成 CI 初猜时重复生成耦合系数的问题。
  - 修复了同时使用 !UseSym 和 QD-NEVPT2 时 ABS/CD 光谱出错的问题。此前，计算 CASSCF 跃迁矩时选用了错误的密度。
  - 修复了 NEVPT/QD-NEVPT2 基态与 CASSCF 基态不同时 ABS/CD 光谱缺少相应跃迁的问题。
  - 修复了设置 `DoFullSemiclassical=true` 时 MCD 光谱计算未使用 QD-NEVPT2 跃迁密度的问题。
  - 更新了手册，将其中列出的 `D4TPre` 值更新为新的默认值 1e-12。ORCA 5 使用的是 `D4TPre=1e-10`。
  - 修复了对闭壳层体系（例如 CAS(6,3)）进行 NEVPT2 计算时程序崩溃的问题。
  - 修复了 NEVPT2/FIC-NEVPT2 在处理 Vija 类时因寻址错误而给出错误能量或崩溃的问题。
  - 修复了 ICE 密度未存入密度容器的问题。
#### ANISO
  - 修正了传递给 single-aniso 的 T 矩阵和 L 矩阵。
  - 修复了传递给 single-aniso 的非相对论态数目有误的问题。
#### QDPT
  - 修正了激发选项设为“none”以外的值时的 QDPT 跃迁密度。
  - 在 QDPT AMatrix 中补充了信息。
  - 修复了 `orca_lft` 中 QDPT 性质计算的问题。
#### QM/MM
  - 修复了 QMMM 优化速度慢的问题。
  - 修复了 Crystal-QMMM 与 Compound 联用时程序崩溃的问题。
  - 清除了 QMMM-IRC 和 QMMM-NEB 计算遗留的文件。
#### 相对论
  - 修复了 F12 与 X2C/ZORA/DKH 联用时程序崩溃的问题。
  - 修复了使用 X2C/DKH/ZORA 计算 AutoCI 梯度时程序无故中止的问题。
  - 禁用了尚未实现的 X2C+GIAO+FiniteNuc 组合。
  - 由于数值不稳定，当 `fpFWtrafo==false` 时，现在会跳过 DKH gDSO 的二阶绘景变换（PC）校正。
#### 溶剂化
  - 对于请求 CPCMX 的 XTB 计算，禁用了尚未实现的解析梯度和解析 Hessian 矩阵计算。
  - 修正了请求 CPCMX 的计算中 `FINAL SINGLE POINT ENERGY` 的数值。
  - 修复了同时使用 Freq、CPCM 和虚拟原子时程序崩溃的问题。
  - 修复了在使用 CPCM 的 QM/QM2 计算中请求激发态时程序崩溃的问题。
  - 修复了使用 DRACO 执行多个 XYZ 文件扫描时程序崩溃的问题。
  - 修复了在开壳层计算中同时使用 CPCM、NoIter 和 Pal 时程序崩溃的问题。
  - 修复了 GC 与 CPCM 的相关问题。
#### 优化
  - 修复了多 XYZ 优化时程序崩溃的问题。
  - 修复了使用 GFN-xTB Hessian 矩阵时计算偶尔中断的问题。
  - 修复了设置 `RECALC_HESS=TRUE` 时程序偶尔崩溃的问题。
  - 修复了 COPT 在某些条件下保存错误的笛卡尔 Hessian 矩阵并导致计算中断的问题。
  - 修正了可纳入的角度数上限，并改进了相应的错误提示。
  - 修复了在 IRC 计算中选用解析 Hessian 矩阵作为初始 Hessian 矩阵时程序崩溃的问题。
  - 修复了 NEB-TS 后接 Hessian 矩阵计算时程序崩溃的问题。该问题由 NEB 并行进程数发生变化引起（最多 32 个进程）。
  - 恢复了 NEB 的自动并行启动功能。可用进程数充足时，NEB 会自动以并行模式启动。
#### GOAT
  - GOAT/DOCKER/SOLVATOR 现已可在 Windows 上运行。
  - 修复了 WorkerRandomStart，使其按预期工作。
  - 修复了 `-REACT` 和 `-EXPLORE` 在确定优化次数时遗漏 sqrt(NFrag) 因子的问题。
  - 补充了 GOAT 缺失的计时信息。
#### DOCKER
  - 若所有最终优化均失败，程序现在会中止。此前程序会正常结束。
  - 指定约束条件时，程序不再切换到 COPT。
#### 稳定性分析
  - 修复了对闭壳层体系进行稳定性分析并执行后处理（Hirshfeld、NBO 等）时的问题。
  - 此前，启用 `SkipSecondSTAB` 后程序仍会检查各步之间的能量差。现在无论能量差如何，程序都会继续执行。
#### `orca_2json`
  - 修正了导出的相对论积分，并补上了缺失的 HMO 和角动量。
  - 修正了原点的选取。
  - 传入 `[]` 或 `[""]` 时，现在会禁用相应选项，此前会导致程序崩溃。
  - 修复了以下情况下导出的性质 JSON 存在语法错误的问题：
    - 包含多个几何结构的计算（例如几何优化）；
    - 包含多个同类性质的某些作业；
    - CIPSI 能量；
    - MDCI EOM 能量；
    - XTB 作业；
    - 能量外推。
#### `orca_mapspc`
  - XAS/XES 展宽函数现在满足指定的半高全宽（FWHM）。
  - 调整了 .stk 文件的归一化方式，以给出谱带积分。
#### Compound
  - 修复了原子类型和数目相同但排列不同时使用 MORead 的问题。
  - 修复了统计函数中的错误。
#### 其他
  - 修复了 SOMF(1X) 半数值库仑计算中的并行错误。
  - 部分修复了虚拟原子或幽灵原子导致 Hessian 矩阵计算崩溃的问题。
  - 修复了对双电子体系进行 Fermi 展宽计算时的错误。
  - 修复了同时使用 F12 和有效芯势（ECP）时程序在 `leanscf_aftermath` 中挂起的问题。
  - 修复了 ROCIS 中 RIXSSOC 和 XESSOC 光谱计算的问题。
  - 修复了 RI-SSC 积分计算中的问题。CASSCF、LFT 和 MRCI 模块现已启用该性质的计算。
  - 修复了输入文件名为“orca”时 MD 和 L-OPT 计算崩溃的问题。
  - 按照最初的设计，所有位置的默认 COSX 算法均设为 AUTO。
  - 当体系中没有冻结芯电子时，禁用冻结芯近似。
  - 修复了 `orca_vib` 无法读取 AnFreq 计算生成的 hess 文件的问题。
  - 修复了对极小体系重启 Hessian 矩阵计算时程序可能崩溃的问题。
  - 修正了 GS-ROCIS 中 CI 初猜矩阵与 Sigma 向量之间的微小偏差。
  - 清除了 DCD-CAS 计算遗留的文件。
  - 对于非收缩 MRCI，修复了 MRCI 积分变换中对部分通用收缩例程的调用。此前这些调用会导致程序崩溃。
  - 修复了在固定点群 Ci 下先优化几何结构、再计算振动频率时程序崩溃的问题。
  - 由于 glibc/内核存在缺陷，移除了对 `posix_memalign` 的调用。
  - 修复了与 NBO 的通信问题。
  - 修复了积分变换过程中程序崩溃的问题。
  - 修复了 `orca_vpot` 因缺少预筛选矩阵而崩溃的问题。

### 改进

#### 输出

  - 使用 `!PrintMOs` 或 `!LargePrint` 时，打印所有轨道能量。
  - 移除了对 Z > 36（Kr）的元素使用 gCP 时出现的多余警告。
  - 添加了 wr2SCAN 和 DFT-D4 扩展的参考文献。
  - 改进了 GS-ROCIS 计算所得各态的自旋耦合信息的输出格式。
  - 打印振动频率时，在不可约表示标签前加上序号。

#### `orca_2json`

  - 在 JSON 输出文件中添加了参考文献。
  - 基本文件名可以包含绝对路径。

#### `orca_mapspc`

  - 新增对 VCD、XASSOCV 和 XESSOCV 光谱处理的支持。

#### 对称性

  - 确保了梯度对称化处理、固定点群的几何优化以及振动频率计算的正确性（适用于采用纯 Hartree-Fock 方法且不可约表示为实表示的点群）。
  - 确保了用于计算 SCF 能量和梯度的 petite-list 算法的正确性。

#### Compound

  - 实现了基本文件名的自动识别。
  - 添加了 GOAT 接口。

#### 其他

  - 新增了对输入文件的 ASCII 字符检查。
  - 支持读取不含 `>` 的多结构 XYZ 文件。
  - CASSCF 中的 QDPT 现在使用 `%eprnmr` 中指定的磁原点（如未设置，则默认为 `CenterOfNucCharge`，以保持向后兼容性）。
  - 减少了密度容器中 CASSCF 密度（包括跃迁密度）的磁盘占用，并优化了相关处理性能。
  - 生成初始 IDPP 路径时保留拓扑结构。
  - 在性质文件中添加了 CIS 梯度。

## ORCA 6.0.0 的变更

### SCF 与基础架构

- 显著改进了 SOSCF 求解器，使其更加稳健，避免因步长过大而导致 SCF 迭代失败。全面改进了 DIIS 求解器。
- SCF 更新后，需要启用 AutoTRAH 的情况减少了。现在仅在 SCF 迭代超过 50 轮后才会启动 AutoTRAH（`AutoTRAHIter`）。
- 改进了 TD-DFT、CP-SCF 和 Hessian 矩阵计算的内存管理。

### 基组

- 新增了用于锕系元素（从 Z = 89 的 Ac 到 Z = 103 的 Lr）的 def-TZVP 和 ma-def-TZVP 赝势基组。
- 新增了 Lehtola 的类氢高斯基组系列（HGBS），包括极化变体（HGBSP）和弥散增广变体（AHGBS、AHGBSP），覆盖直至 Oganesson（Z = 118）的所有元素。
- 新增了用于镧系元素的 def2-SVPD、def2-TZVPD、def2-TZVPPD、def2-QZVPD 和 def2-QZVPPD 基组。
- 新增了 Grimme 的双 ζ 价层基组 vDZP。
- `!MINIX` 现在能正确启用相应的 ECP。
- 在 AutoAux 中添加了 `AutoAuxLLimit`，允许用户指定角动量 L 的上限。
- 修复了 dhf-ECP 中的段错误。
- 修复了 `%coords` 中 `DelECP` 的问题。
- 添加了 `ReadFragBasis` 关键词，用于从文件中读取各片段专用的基组。

### 溶剂化

- 新增了电荷校正与补偿算法，校正后的电荷另行输出到一个文件中。
- 新增了用于 QM/MM 计算的 C-PCM/B 方案。
- XTB 计算和 QM/MM 计算现在均可使用 DDCOSMO 和 CPCM/X。
- 统一了各溶剂化模型（C-PCM/SMD/ALPB/DDCOSMO/CPCM-X）中的命名。
- 新增了 C-PCM 空腔离散化方案，使单位表面积上的电荷点数保持恒定。

### DFT

- 允许通过外部参数自定义 LibXC 泛函。
- 为部分 LibXC 泛函添加了简单输入关键词。
- 添加了 wB97M(2) 泛函参数。必须在两步作业中配合 wB97M-V 轨道使用（提供了 Compound 脚本）。
- D4 现在支持从 87（Fr）到 103（Lr）号的元素。
- 将 r2SCAN-3c 扩展至 87（Fr）到 103（Lr）号元素。
- 为采用 Grimme 修订的 D4 参数的泛函（wB97X-D4rev、wB97M-D4rev）添加了简单输入关键词。
- 新增了杂化泛函 r2SCANh、r2SCAN0、r2SCAN50、wr2SCAN 和 wB97X-3c。
- 新增了双杂化泛函 Pr2SCAN50、Pr2SCAN69、wPr2SCAN50 和 kPr2SCAN50。
- 为 revDSD-PBEP86-D4 和 revDOD-PBEP86-D4 的 2021 年变体添加了简单输入关键词。
- 修复了 LibXC 组合型交换-相关泛函（`*_xc_*`）的相关问题。
- 修复了同时使用 D4 和幽灵原子时程序崩溃的问题。

### 激发态

- 新增了 meta-GGA 泛函的解析梯度。
- 修复了自旋适配三重态和非绝热耦合矩阵元（NACME）中的小问题。
- 用于激发态优化的 `FolllowIRoot` 现在采用了稳健性显著提高的算法。
- 重新实现了基于 UHF 的 EOM-CCSD 和 STEOM-CCSD。
- 支持使用基于 UHF 的 IP-EOM-CCSD 和 STEOM-CCSD 计算芯层电离能和激发能。

### 相对论效应

- 相对论方法现在支持 `NumGrad`。
- 新增了接触密度的二阶 DKH 绘景变换校正。
- 修复了磁性质的 DKH 绘景变换校正中的小问题。
- 现在会自动启用绘景变换校正。

### 多尺度计算

- 现在可以读取含 HETATM 记录且原子数超过 1 万的 PDB 文件。
- `FlipSpin` 现在能在 QMMM 计算中正确工作。
- 提高了 MM 模块的效率。
- 实现了势壁。

### 耦合簇 / DLPNO

- 实现了在生成 PNO 时按能量排序的功能
- 为 DLPNO 增加了对半芯层电子的处理
- 支持在 DLPNO-CCSD(T) 计算中求取 DLPNO-CCSD 非弛豫密度

### MP2

- 修正了响应和梯度计算中的内存估算与分批处理
- 移除了速度慢且适用范围有限的 (RI-)MP2 解析 Hessian 矩阵计算代码
- 移除了 RI-MP2 响应计算中的非默认选项 Gamma-in-core
- 禁用了单精度计算
- 禁用了 AO-MP2 中的 SemiDirect 选项
- 支持使用 RIJDX 计算长短程分离双杂化密度泛函（DHDFT）的梯度

### NEB

- 改进了 IDPP 初始路径的生成
- 提高了 NEB 中 GFN-xTB 计算的效率

### COSX

- 改进了 DFT 和 COSX 的数值积分网格
- 加快了网格计算步骤
- 提高了 COSX 的计算效率和精度，梯度和 Hessian 矩阵计算也得到改进

### 性质

- NMR 自旋–自旋耦合：
  - 新增 `SpinSpinElemPairs` 和 `SpinSpinAtomPairs` 关键词，可限定要计算耦合的元素对和原子对
  - 通过随机选取减少了所需的 CP-SCF 微扰数目
  - 对 DSO 项进行了转置。
  - 修正了 PSO 非对角元的符号错误
  - 提高了 RHF 计算的效率：求解 SD/FC 的 CP-SCF 方程时采用限制性形式，此前一律采用 UHF 形式
- 优化了 HFC 规范校正的数值积分
- 移除了 CP-SCF 的 `RITRAFO` 选项
- 在使用 GIAO 计算 meta-GGA 磁性质时，默认采用 `tau=Dobson` 处理动能密度

### Hessian 矩阵

- 改进了 Hessian 矩阵的计算，以避免数值噪声累积，并减少伪虚频的数目。

### 几何优化

- 对几何优化进行了多项改进，显著提高了稳定性。重新设计了笛卡尔坐标优化器（!COPT），使其速度足以与计算较快的方法配合使用。
- 为几何优化增加了故障回退机制，例如在内坐标不满足要求时可采用备用方案。
- 可添加任意球形、椭球形或盒形壁势。壁势的贡献会计入能量和梯度，可用于几何优化。

### 对称性

- 待补充

### 杂项

- 支持计算可同时再现静电势（ESP）和分子偶极矩的 CHELPG 电荷
- 修复了多步作业中与约束有关的问题
- 改进了 Molden 输出：将 ECP 信息存储在 `[Pseudo]` 块中，将点电荷的原子序数设为 0，并改进了对幽灵原子的处理
- 改进了 `ExtOpt` 接口，使其更易使用
- 将 NEB 和 IRC 计算的能量写入 XYZ 文件
- 本手册在 {numref}`sec:orca_2json.real_solid_harmonics` 中列出了 ORCA 所用的实立体谐函数轨道的定义，涵盖角动量量子数 $\ell\le 8$ 的情形
