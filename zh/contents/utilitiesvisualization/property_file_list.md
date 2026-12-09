% 注意：此文件由程序自动生成！
% 如需更改，请修改源代码，
% 再用 `orca -proplist filename.md` 重新生成文件。
% 生成版本：ORCA 7.0.0（GIT: a31a3a38 from 2026-11-30 13:56:33 +0100）

[^name]: 方括号内的名称（如有）为基本性质名，用于 JSON 导出。
[^multiple]: 是否允许多项性质具有相同的基本性质名。
             若允许，相应的 JSON 值为性质列表。
[^type]: 数据类型的缩写如下：
         D: `Double`,
         C: `Complex`,
         I: `Integer`,
         B: `Boolean`,
         S: `String`,
         AD: `ArrayOfDoubles`,
         AC: `ArrayOfComplex`,
         AI: `ArrayOfIntegers`,
         AB: `ArrayOfBooleans`,
         CC: `Coordinates`,
[^optional]: 该分量是否可选（仅在适用时存储）。
[^list]: 该分量是否包含多个条目。在 JSON 中，这些条目以列表形式存储。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.36}\Y{0.04}\Y{0.22}\Y{0.04}\Y{0.04}\Y{0.04}\Y{0.20}\Y{0.06}
:::

:::{flat-table} 可用性质列表
:class: longtable
:class: footnotesize
  * - 性质[^name]
    - M[^multiple]
    - 分量
    - T[^type]
    - O[^optional]
    - L[^list]
    - 说明
    - 单位
  * - {rspan}`18` `AutoCI_Energies` <br> [`Energy`]
    - {rspan}`18` Y
    - `numOfEl`
    - I
    - N
    - N
    - 
    - 
  * - `numOfCorrEl`
    - I
    - N
    - N
    - 
    - 
  * - `numOfAlphaCorrEl`
    - I
    - Y
    - N
    - 
    - 
  * - `numOfBetaCorrEl`
    - I
    - Y
    - N
    - 
    - 
  * - `refEnergy`
    - AD
    - N
    - N
    - 各态的参考能量
    - 
  * - `corrEnergy`
    - AD
    - N
    - N
    - 各态的总相关能
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`10` `AutoCI_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `EFG_Tensor`
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `AutoCI_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `AutoCI_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `AutoCI_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`14` `AUTOCI_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `AutoCI_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `AutoCI_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `AutoCI_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `AutoCI_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `AutoCI_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `AutoCI_MRCI_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `AutoCI_MRCI_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`17` `CAS_DCD_Energies` <br> [`Energy`]
    - {rspan}`17` Y
    - `finalEnergy`
    - D
    - N
    - N
    - 最终的基态或态平均能量
    - 
  * - `numOfElectrons`
    - I
    - N
    - N
    - 
    - 
  * - `numOfActiveEl`
    - I
    - N
    - N
    - 活性电子数
    - 
  * - `numOfActiveOrbs`
    - I
    - N
    - N
    - 活性轨道数
    - 
  * - `numOfFCElectrons`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`17` `CAS_MSPT2_Energies` <br> [`Energy`]
    - {rspan}`17` Y
    - `finalEnergy`
    - D
    - N
    - N
    - 最终的基态或态平均能量
    - 
  * - `numOfElectrons`
    - I
    - N
    - N
    - 
    - 
  * - `numOfActiveEl`
    - I
    - N
    - N
    - 活性电子数
    - 
  * - `numOfActiveOrbs`
    - I
    - N
    - N
    - 活性轨道数
    - 
  * - `numOfFCElectrons`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`17` `CAS_PT2_Energies` <br> [`Energy`]
    - {rspan}`17` Y
    - `finalEnergy`
    - D
    - N
    - N
    - 最终的基态或态平均能量
    - 
  * - `numOfElectrons`
    - I
    - N
    - N
    - 
    - 
  * - `numOfActiveEl`
    - I
    - N
    - N
    - 活性电子数
    - 
  * - `numOfActiveOrbs`
    - I
    - N
    - N
    - 活性轨道数
    - 
  * - `numOfFCElectrons`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`17` `CAS_SCF_Energies` <br> [`Energy`]
    - {rspan}`17` Y
    - `finalEnergy`
    - D
    - N
    - N
    - 最终的基态或态平均能量
    - 
  * - `numOfElectrons`
    - I
    - N
    - N
    - 
    - 
  * - `numOfActiveEl`
    - I
    - N
    - N
    - 活性电子数
    - 
  * - `numOfActiveOrbs`
    - I
    - N
    - N
    - 活性轨道数
    - 
  * - `numOfFCElectrons`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`10` `CASSCF_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `CASSCF_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `CASSCF_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `CASSCF_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `CASSCF_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`14` `CASSCF_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `CASSCF_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `CASSCF_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_CASSCF_2ndOrder` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_CASSCF_2ndOrder_ES` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_CASSCF_Heff` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_CASSCF_Heff_ES` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_NEVPT2_2ndOrder` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_NEVPT2_2ndOrder_ES` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_NEVPT2_Heff` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_NEVPT2_Heff_ES` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_CUSTOM_2ndOrder` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_CUSTOM_2ndOrder_ES` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_CUSTOM_Heff` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_CUSTOM_Heff_ES` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `G_Tensor_CASSCF_2ndOrder` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `G_Tensor_CASSCF_Heff` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `G_Tensor_NEVPT2_2ndOrder` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `G_Tensor_NEVPT2_Heff` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `G_Tensor_CUSTOM_2ndOrder` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `G_Tensor_CUSTOM_Heff` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_PT_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_QDPT_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_DCD_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_PT_Energies_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_Custom_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_PT_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_QDPT_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_DCD_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_PT_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CASSCF_Custom_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`3` `CIPSI_Energies`
    - {rspan}`3` N
    - `finalEnergy`
    - D
    - N
    - N
    - 
    - 
  * - `numOfRoots`
    - I
    - N
    - N
    - 
    - 
  * - `multiplicity`
    - I
    - N
    - N
    - 
    - 
  * - `energies`
    - AD
    - N
    - N
    - 
    - 
  * - {rspan}`16` `CIS_Energies` <br> [`Energy`]
    - {rspan}`16` Y
    - `e0`
    - D
    - N
    - N
    - 基态能量
    - 
  * - `multP1`
    - B
    - N
    - N
    - 是否也计算较高多重度的态
    - 
  * - `mode`
    - S
    - N
    - N
    - CIS 模式：CIS、RPA、TDA、TD-DFT、sTDA、sTD-DFT
    - 
  * - `dCorr`
    - I
    - N
    - N
    - (D) 校正算法
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`7` `CIS_Nuc_Gradient` <br> [`Nuclear_Gradient`]
    - {rspan}`7` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `gradNorm`
    - D
    - N
    - N
    - 
    - 
  * - `grad`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `CIS_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `CIS_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `CIS_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `CIS_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `CIS_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`14` `CIS_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `CIS_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `CIS_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CIS_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CIS_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `CIS_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`24` `COSMORS`
    - {rspan}`24` N
    - `DoOrbs`
    - B
    - N
    - N
    - 
    - 
  * - `aeff`
    - D
    - N
    - N
    - 
    - 
  * - `lnalpha`
    - D
    - N
    - N
    - 
    - 
  * - `lnCHB`
    - D
    - N
    - N
    - 
    - 
  * - `chbt`
    - D
    - N
    - N
    - 
    - 
  * - `sigmaHB`
    - D
    - N
    - N
    - 
    - 
  * - `rav`
    - D
    - N
    - N
    - 
    - 
  * - `fcorr`
    - D
    - N
    - N
    - 
    - 
  * - `ravcorr`
    - D
    - N
    - N
    - 
    - 
  * - `astd`
    - D
    - N
    - N
    - 
    - 
  * - `zcoord`
    - D
    - N
    - N
    - 
    - 
  * - `dgeta`
    - D
    - N
    - N
    - 
    - 
  * - `dgring`
    - D
    - N
    - N
    - 
    - 
  * - `temp`
    - D
    - N
    - N
    - 
    - 
  * - `Energy_vac`
    - D
    - N
    - N
    - 
    - 
  * - `Energy_CPCMsolute`
    - D
    - N
    - N
    - 
    - 
  * - `Energy_CPCMsolvent`
    - D
    - N
    - N
    - 
    - 
  * - `Sigma_Profile_Printing`
    - B
    - N
    - N
    - 
    - 
  * - `sigmapbinsize`
    - D
    - Y
    - N
    - 
    - 
  * - `sigmaplim`
    - D
    - Y
    - N
    - 
    - 
  * - `sigmapmin`
    - D
    - Y
    - N
    - 
    - 
  * - `sigmapmax`
    - D
    - Y
    - N
    - 
    - 
  * - `HBthresh`
    - D
    - Y
    - N
    - 
    - 
  * - `Sigma_Profile_Solute`
    - AD
    - Y
    - N
    - 
    - 
  * - `Sigma_Profile_Solvent`
    - AD
    - Y
    - N
    - 
    - 
  * - `DBOC_Energy`
    - N
    - `DBOC_Energy`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`8` `DFT_Energy`
    - {rspan}`8` N
    - `nAlphaEl`
    - I
    - N
    - N
    - 
    - 
  * - `nBetaEl`
    - I
    - N
    - N
    - 
    - 
  * - `nTotalEl`
    - I
    - N
    - N
    - 
    - 
  * - `finalEn`
    - D
    - N
    - N
    - 无范德华校正
    - 
  * - `eExchange`
    - D
    - N
    - N
    - 
    - 
  * - `eCorr`
    - D
    - N
    - N
    - 
    - 
  * - `eXC`
    - D
    - N
    - N
    - 
    - 
  * - `eCNL`
    - D
    - N
    - N
    - 
    - 
  * - `eEmbed`
    - D
    - Y
    - N
    - 
    - 
  * - {rspan}`4` `BROKEN_SYMMETRY`
    - {rspan}`4` N
    - `enHighSpin`
    - D
    - N
    - N
    - 高自旋态能量
    - 
  * - `enBrokenSym`
    - D
    - N
    - N
    - 破缺对称性态能量
    - 
  * - `SHighSpin`
    - D
    - N
    - N
    - 高自旋态的自旋量子数
    - 
  * - `S2HighSpin`
    - D
    - N
    - N
    - 高自旋态的 S**2 期望值
    - 
  * - `S2BrokenSym`
    - D
    - N
    - N
    - 破缺对称性态的 S**2 期望值
    - 
  * - {rspan}`10` `Dipole_Moment`
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `EFG_Tensor`
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`11` `Quadrupole_Moment`
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `Polarizability`
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`5` `Hyperpolarizability`
    - {rspan}`5` Y
    - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `Excited_States_Dynamics`
    - N
    - `fluorRateConstant`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`15` `Energy_Extrapolation`
    - {rspan}`15` N
    - `doEp1`
    - B
    - N
    - N
    - 仅用一种方法外推
    - 
  * - `doEp2`
    - B
    - N
    - N
    - 用两种不同方法外推（使用相同的小基组）
    - 
  * - `doEp3`
    - B
    - N
    - N
    - 用两种不同方法外推（计算成本较低的方法使用三套基组）
    - 
  * - `doGradients`
    - B
    - N
    - N
    - 外推能量梯度
    - 
  * - `scfEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `scfCBS`
    - D
    - N
    - N
    - 
    - 
  * - `scfGradients`
    - AD
    - Y
    - N
    - SCF 能量梯度
    - 
  * - `corrEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `corrCBS`
    - D
    - N
    - N
    - 
    - 
  * - `ccsdtEnergyX`
    - D
    - Y
    - N
    - 
    - 
  * - `totalCBS`
    - D
    - N
    - N
    - 
    - 
  * - `cardinalNumbers`
    - AI
    - N
    - N
    - 
    - 
  * - `alphas`
    - AD
    - N
    - N
    - 
    - 
  * - `betas`
    - AD
    - N
    - N
    - 
    - 
  * - `numOfEnergies`
    - I
    - N
    - N
    - 参与外推的能量数目（例如两点方案）
    - 
  * - `basisName`
    - S
    - N
    - Y
    - 
    - 
  * - `gCP_Energy`
    - N
    - `gCP_Energy`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`1` `Hessian`
    - {rspan}`1` N
    - `HESSIAN`
    - AD
    - N
    - N
    - Hessian 矩阵
    - 
  * - `MODES`
    - AD
    - N
    - N
    - 振动模式
    - 
  * - {rspan}`10` `ICE_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `ICE_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `ICE_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `ICE_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `ICE_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`14` `ICE_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `ICE_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `ICE_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `ICE_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `ICE_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `ICE_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`8` `Calculation_Info`
    - {rspan}`8` N
    - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `Charge`
    - I
    - N
    - N
    - 
    - 
  * - `NumOfAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `NumOfElectrons`
    - I
    - N
    - N
    - 
    - 
  * - `NumOfBasisFuncts`
    - I
    - N
    - N
    - 
    - 
  * - `NumOfAuxCBasisFuncts`
    - I
    - N
    - N
    - 
    - 
  * - `NumOfAuxJBasisFuncts`
    - I
    - N
    - N
    - 
    - 
  * - `NumOfAuxJKBasisFuncts`
    - I
    - N
    - N
    - 
    - 
  * - `NumOfCABSBasisFuncts`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`1` `Single_Point_Data`
    - {rspan}`1` N
    - `FinalEnergy`
    - D
    - N
    - N
    - 最终单点能
    - 
  * - `Converged`
    - B
    - N
    - N
    - 
    - 
  * - {rspan}`13` `LFT_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `LFT_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`14` `A_Tensor`
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`13` `A_Tensor_Deri1`
    - {rspan}`13` Y
    - `NAtoms`
    - I
    - N
    - N
    - 原子数
    - 
  * - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `AisoDeri1Raw`
    - AD
    - N
    - Y
    - Aiso 的导数：d1x d1y d1z... d3Nx d3Ny d3Nz
    - MHz Bohr-1
  * - `AdipDeri1Raw`
    - AD
    - N
    - Y
    - Adip 的导数：行对应 d1x d1y d1z... d3Nx d3Ny d3Nz（几何微扰），列对应 xx、yy、zz、xy、xz、yz（自旋偶极微扰）
    - MHz Bohr-1
  * - {rspan}`14` `Chemical_Shift`
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `D_Tensor`
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `G_Tensor`
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` ``
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `Spin_Spin_Coupling`
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `MCRPA_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MCRPA_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `MCRPA_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `MCRPA_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MCRPA_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`14` `MCRPA_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `MCRPA_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MCRPA_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MCRPA_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MCRPA_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MCRPA_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`26` `MDCI_Energies` <br> [`Energy`]
    - {rspan}`26` Y
    - `numOfEl`
    - I
    - N
    - N
    - 
    - 
  * - `numOfCorrEl`
    - I
    - N
    - N
    - 
    - 
  * - `numOfAlphaCorrEl`
    - I
    - N
    - N
    - 
    - 
  * - `numOfBetaCorrEl`
    - I
    - N
    - N
    - 
    - 
  * - `refEnergy`
    - AD
    - N
    - N
    - 参考能量
    - 
  * - `corrEnergy`
    - AD
    - N
    - N
    - 总相关能
    - 
  * - `aaCorrEn`
    - AD
    - N
    - N
    - α–α 电子对相关能（不含 (T)）
    - 
  * - `bbCorrEn`
    - AD
    - N
    - N
    - β–β 电子对相关能（不含 (T)）
    - 
  * - `abCorrEn`
    - AD
    - N
    - N
    - α–β 电子对相关能（不含 (T)）
    - 
  * - `CorrDS`
    - AD
    - Y
    - N
    - 双激发振幅的单重态电子对能量（不含 (T)）
    - 
  * - `CorrDT`
    - AD
    - Y
    - N
    - 双激发振幅的三重态电子对能量（不含 (T)）
    - 
  * - `CorrSS`
    - AD
    - Y
    - N
    - 单激发振幅二次项的单重态电子对能量（不含 (T)）
    - 
  * - `CorrST`
    - AD
    - Y
    - N
    - 单激发振幅二次项的三重态电子对能量（不含 (T)）
    - 
  * - `triplesEnergy`
    - AD
    - N
    - N
    - 三激发校正能量
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`7` `MDCI_Nuc_Gradient` <br> [`Nuclear_Gradient`]
    - {rspan}`7` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `gradNorm`
    - D
    - N
    - N
    - 
    - 
  * - `grad`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `MDCI_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MDCI_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `MDCI_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `MDCI_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MDCI_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`14` `MDCI_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `MDCI_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MDCI_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MDCI_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MDCI_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MDCI_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MP2_Energies` <br> [`Energy`]
    - {rspan}`14` Y
    - `refEnergy`
    - AD
    - N
    - N
    - 各态的参考能量
    - 
  * - `corrEnergy`
    - AD
    - N
    - N
    - 各态的 MP2 相关能
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`7` `MP2_Nuc_Gradient` <br> [`Nuclear_Gradient`]
    - {rspan}`7` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `gradNorm`
    - D
    - N
    - N
    - 
    - 
  * - `grad`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `MP2_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MP2_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `MP2_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `MP2_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MP2_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`14` `MP2_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `MP2_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MP2_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MP2_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MP2_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MP2_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`10` `MRCI_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MRCI_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `MRCI_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `MRCI_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MRCI_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`14` `MRCI_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `MRCI_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `MRCI_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MRCI_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_MRCI_2ndOrder` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_MRCI_2ndOrder_ES` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_MRCI_Heff` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `D_Tensor_MRCI_Heff_ES` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MRCI_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `MRCI_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`7` `Nuclear_Gradient`
    - {rspan}`7` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `gradNorm`
    - D
    - N
    - N
    - 
    - 
  * - `grad`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`7` `CHELPG_Population_Analysis`
    - {rspan}`7` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `ATNO`
    - AI
    - N
    - N
    - 
    - 
  * - `AtomicCharges`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `Hirshfeld_Population_Analysis`
    - {rspan}`10` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `ATNO`
    - AI
    - N
    - N
    - 
    - 
  * - `DENSA`
    - D
    - N
    - N
    - α 电子密度的总积分
    - 
  * - `DENSB`
    - D
    - N
    - N
    - β 电子密度的总积分
    - 
  * - `AtomicCharges`
    - AD
    - N
    - N
    - 
    - 
  * - `AtomicSpin`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`8` `Loewdin_Population_Analysis`
    - {rspan}`8` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `ATNO`
    - AI
    - N
    - N
    - 
    - 
  * - `AtomicCharges`
    - AD
    - N
    - N
    - 
    - 
  * - `AtomicSpin`
    - AD
    - Y
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`16` `Mayer_Population_Analysis`
    - {rspan}`16` Y
    - `NAtoms`
    - I
    - N
    - N
    - 原子总数
    - 
  * - `NBondOrdersPrint`
    - I
    - N
    - N
    - 超过阈值的键级数目
    - 
  * - `bondThresh`
    - D
    - N
    - N
    - 输出阈值
    - 
  * - `components`
    - AI
    - Y
    - N
    - 成键原子的索引和原子序数
    - 
  * - `BondOrders`
    - AD
    - Y
    - N
    - 键级
    - 
  * - `ATNO`
    - AI
    - N
    - N
    - 元素的原子序数
    - 
  * - `NA`
    - AD
    - N
    - N
    - Mulliken 原子总布居
    - 
  * - `ZA`
    - AD
    - N
    - N
    - 总核电荷
    - 
  * - `QA`
    - AD
    - N
    - N
    - Mulliken 原子净电荷
    - 
  * - `VA`
    - AD
    - N
    - N
    - Mayer 总价
    - 
  * - `BVA`
    - AD
    - N
    - N
    - Mayer 成键价
    - 
  * - `FA`
    - AD
    - N
    - N
    - Mayer 自由价
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`19` `MBIS_Population_Analysis`
    - {rspan}`19` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `ATNO`
    - AI
    - N
    - N
    - 
    - 
  * - `Thresh`
    - D
    - N
    - N
    - 
    - 
  * - `Niter`
    - I
    - N
    - N
    - 
    - 
  * - `LargePrint`
    - B
    - N
    - N
    - 
    - 
  * - `DENSA`
    - D
    - N
    - N
    - α 电子密度的总积分
    - 
  * - `DENSB`
    - D
    - N
    - N
    - β 电子密度的总积分
    - 
  * - `AtomicCharges`
    - AD
    - N
    - N
    - 
    - 
  * - `AtomicSpin`
    - AD
    - N
    - N
    - 
    - 
  * - `NPOPVAL`
    - AD
    - N
    - N
    - 
    - 
  * - `SIGMAVAL`
    - AD
    - N
    - N
    - 
    - 
  * - `AtomicDipole`
    - AD
    - Y
    - N
    - 
    - 
  * - `AtomicQuadrupole`
    - AD
    - Y
    - N
    - 
    - 
  * - `AtomicOctupole`
    - AD
    - Y
    - N
    - 
    - 
  * - `ThirdRadialMoment`
    - AD
    - Y
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`8` `Mulliken_Population_Analysis`
    - {rspan}`8` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `ATNO`
    - AI
    - N
    - N
    - 
    - 
  * - `AtomicCharges`
    - AD
    - N
    - N
    - 
    - 
  * - `AtomicSpin`
    - AD
    - Y
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`7` `RASCI_Nuc_Gradient` <br> [`Nuclear_Gradient`]
    - {rspan}`7` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `gradNorm`
    - D
    - N
    - N
    - 
    - 
  * - `grad`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `RASCI_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `RASCI_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `RASCI_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `RASCI_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `RASCI_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `RASCI_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`9` `RASCI_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `RASCI_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `RASCI_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `RASCI_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `RASCI_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`5` `ROCIS_Energies`
    - {rspan}`5` N
    - `refEnergy`
    - D
    - N
    - N
    - 
    - 
  * - `corrEnergy`
    - D
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - D
    - N
    - N
    - 
    - 
  * - `numOfRoots`
    - I
    - N
    - N
    - 
    - 
  * - `Energies`
    - AD
    - N
    - N
    - 各态的能量，单位为 Hartree
    - 
  * - `Multiplicities`
    - AI
    - N
    - N
    - 
    - 
  * - {rspan}`10` `ROCIS_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `ROCIS_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `ROCIS_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `ROCIS_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `ROCIS_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`14` `ROCIS_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `ROCIS_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `ROCIS_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `ROCIS_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `ROCIS_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `ROCIS_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`10` `RPA_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `RPA_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `RPA_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `RPA_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `RPA_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`14` `RPA_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `RPA_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `RPA_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `RPA_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `RPA_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `RPA_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`12` `Energy`
    - {rspan}`12` Y
    - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`12` `SCF_Energy` <br> [`Energy`]
    - {rspan}`12` Y
    - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `totalEnergy`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`7` `SCF_Nuc_Gradient` <br> [`Nuclear_Gradient`]
    - {rspan}`7` Y
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `gradNorm`
    - D
    - N
    - N
    - 
    - 
  * - `grad`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `SCF_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `SCF_EFG_Tensor` <br> [`EFG_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `QFAC`
    - D
    - N
    - Y
    - 前因子
    - 
  * - `V`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `VEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `VIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`10` `SCF_Polarizability` <br> [`Polarizability`]
    - {rspan}`10` Y
    - `isotropicPolar`
    - D
    - N
    - N
    - 
    - 
  * - `rawCartesian`
    - AD
    - N
    - N
    - 
    - a.u
  * - `diagonalizedTensor`
    - AD
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `doAtomicPolar`
    - B
    - N
    - N
    - 
    - 
  * - `atomicPolarIso`
    - AD
    - Y
    - N
    - 各原子的各向同性极化率
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`11` `SCF_Quadrupole_Moment` <br> [`Quadrupole_Moment`]
    - {rspan}`11` Y
    - `isotropicQuadMoment`
    - D
    - N
    - N
    - 
    - a.u.
  * - `quadElecContrib`
    - AD
    - N
    - N
    - 电子贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadNucContrib`
    - AD
    - N
    - N
    - 核贡献，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadTotal`
    - AD
    - N
    - N
    - 总量，分量顺序为 XX、YY、ZZ、XY、XZ、YZ
    - 
  * - `quadDiagonalized`
    - AD
    - N
    - N
    - 对角化后的张量
    - a.u.
  * - `doAtomicQuad`
    - B
    - N
    - N
    - 
    - 
  * - `atomicQuad`
    - AD
    - Y
    - N
    - 原子四极矩（NAtoms * XX, YY, ZZ, XY, XZ, YZ）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `SCF_A_Tensor` <br> [`A_Tensor`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `ARaw`
    - AD
    - N
    - Y
    - 原始张量
    - 
  * - `AEigenvalues`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `AIso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`13` `SCF_A_Tensor_Deri1` <br> [`A_Tensor_Deri1`]
    - {rspan}`13` Y
    - `NAtoms`
    - I
    - N
    - N
    - 原子数
    - 
  * - `numOfNucs`
    - I
    - N
    - N
    - 活性核数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elem`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `Isotope`
    - D
    - N
    - Y
    - 原子质量
    - 
  * - `I`
    - D
    - N
    - Y
    - 核自旋
    - 
  * - `PFAC`
    - D
    - N
    - Y
    - 前因子 PFAC=alpha**2 * ge * gN * be * bN（单位为 MHz.au**3）
    - 
  * - `AisoDeri1Raw`
    - AD
    - N
    - Y
    - Aiso 的导数：d1x d1y d1z... d3Nx d3Ny d3Nz
    - MHz Bohr-1
  * - `AdipDeri1Raw`
    - AD
    - N
    - Y
    - Adip 的导数：行对应 d1x d1y d1z... d3Nx d3Ny d3Nz（几何微扰），列对应 xx、yy、zz、xy、xz、yz（自旋偶极微扰）
    - MHz Bohr-1
  * - {rspan}`14` `SCF_Chemical_Shift` <br> [`Chemical_Shift`]
    - {rspan}`14` Y
    - `numOfNucs`
    - I
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - `NUC`
    - I
    - N
    - Y
    - 核索引
    - 
  * - `Elems`
    - I
    - N
    - Y
    - 核的原子序数
    - 
  * - `SDSO`
    - AD
    - N
    - Y
    - 抗磁贡献
    - 
  * - `SPSO`
    - AD
    - N
    - Y
    - 顺磁贡献
    - 
  * - `STot`
    - AD
    - N
    - Y
    - 总张量
    - 
  * - `orientation`
    - AD
    - N
    - Y
    - 本征向量
    - 
  * - `sTotEigen`
    - AD
    - N
    - Y
    - 本征值
    - 
  * - `siso`
    - D
    - N
    - Y
    - 
    - 
  * - `saniso`
    - D
    - N
    - Y
    - 
    - 
  * - {rspan}`9` `SCF_D_Tensor` <br> [`D_Tensor`]
    - {rspan}`9` Y
    - `d_raw`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvalues`
    - AD
    - N
    - N
    - 
    - 
  * - `d_eigenvectors`
    - AD
    - N
    - N
    - 
    - 
  * - `D`
    - D
    - N
    - N
    - 
    - 
  * - `E`
    - D
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `SCF_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `SCF_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `AutoCI_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `CASSCF_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `CIS_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `ICE_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `MCRPA_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `MDCI_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `MP2_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `MRCI_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `RASCI_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `ROCIS_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `RPA_Magnetizability` <br> [``]
    - {rspan}`10` Y
    - `mag_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `mag_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `SCF_Spin_Spin_Coupling` <br> [`Spin_Spin_Coupling`]
    - {rspan}`13` Y
    - `numOfNucPairs`
    - I
    - N
    - N
    - 待计算的核对数
    - 
  * - `numOfNucPairsDSO`
    - I
    - N
    - N
    - 待计算 DSO 项的核对数
    - 
  * - `numOfNucPairsPSO`
    - I
    - N
    - N
    - 待计算 PSO 项的核对数
    - 
  * - `numOfNucPairsFC`
    - I
    - N
    - N
    - 待计算 FC 项的核对数
    - 
  * - `numOfNucPairsSD`
    - I
    - N
    - N
    - 待计算 SD 项的核对数
    - 
  * - `numOfNucPairsSD_FC`
    - I
    - N
    - N
    - 待计算 SD/FC 项的核对数
    - 
  * - `pairsInfo`
    - AI
    - N
    - N
    - 核对信息：第 1 列为 A 的索引，第 2 列为 A 的原子序数，第 3 列为 B 的索引，第 4 列为 B 的原子序数
    - 
  * - `pairsDistances`
    - AD
    - N
    - N
    - 每对核之间的距离
    - 
  * - `pairsTotalSSCIso`
    - AD
    - N
    - N
    - 每对核的自旋–自旋耦合常数
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`13` `SCF_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `SCF_ECD_Spectrum` <br> [`ECD_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `DeltaSCF_Absorption_Spectrum` <br> [`Absorption_Spectrum`]
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`3` `SOC_Energy_Correction`
    - {rspan}`3` N
    - `total_SOC_energy`
    - D
    - N
    - N
    - 
    - 
  * - `total_non_SOC_energy`
    - D
    - N
    - N
    - 
    - 
  * - `nuclear_energy`
    - D
    - N
    - N
    - 
    - 
  * - `SOC_correction`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`14` `STEOM`
    - {rspan}`14` N
    - `S2`
    - AD
    - N
    - N
    - <S**2>
    - 
  * - `PercentageActiveCharacter`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `excitationEnergies`
    - AD
    - N
    - N
    - 各态的总能量
    - 
  * - `Mult`
    - AI
    - Y
    - N
    - 各态的自旋多重度
    - 
  * - `Irrep`
    - AI
    - Y
    - N
    - 各态所属的不可约表示
    - 
  * - `RelCorr`
    - S
    - Y
    - N
    - 相对论校正（SOC 和/或 SSC）
    - 
  * - `NBlocks`
    - I
    - Y
    - N
    - 按自旋多重度划分的块数
    - 
  * - `NRoots`
    - AI
    - Y
    - N
    - 各块中的根数
    - 
  * - `NTotalRoots`
    - I
    - Y
    - N
    - 根的总数
    - 
  * - `Block`
    - AI
    - Y
    - N
    - 各态所属块的索引
    - 
  * - `Root`
    - AI
    - Y
    - N
    - 根在块内的索引
    - 
  * - `FollowIRoot`
    - I
    - Y
    - N
    - 所跟踪的根的索引
    - 
  * - `AvgMult`
    - AD
    - Y
    - N
    - 各 SO/SS 耦合态的平均自旋多重度
    - 
  * - `S2`
    - AD
    - Y
    - N
    - <S**2> 期望值，理想值为 (Mult-1)*(Mult+1)/4
    - 
  * - {rspan}`13` `Absorption_Spectrum`
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`13` `ECD_Spectrum`
    - {rspan}`13` Y
    - `Method`
    - I
    - N
    - N
    - 
    - 
  * - `RelCorrection`
    - I
    - N
    - N
    - QDPT 中的相对论处理类型：0 为未知，1 为无，2 为 SOC，3 为 SSC，4 为 SOC/SSC
    - 
  * - `DensType`
    - I
    - N
    - N
    - 密度类型（电子、自旋等）：0 为未知，1 为电子密度，2 为自旋密度，3 为跃迁电子密度，4 为跃迁自旋密度
    - 
  * - `DeriType`
    - I
    - N
    - N
    - 导数类型（所针对的微扰）：0 为未知，1 为无导数，2 为电偶极，3 为电四极，4 为磁偶极，5 为磁四极
    - 
  * - `DensLevel`
    - I
    - N
    - N
    - // 密度来源（弛豫、非弛豫等）：0 为未知，1 为线性化，2 为非弛豫，3 为弛豫
    - 
  * - `Density_name`
    - S
    - N
    - N
    - 
    - 
  * - `Representation`
    - S
    - N
    - N
    - 可选值：Unknown、Length、Velocity
    - 
  * - `PointGroup`
    - S
    - N
    - N
    - 
    - 
  * - `DoHigherMoments`
    - B
    - N
    - N
    - 
    - 
  * - `NTrans`
    - I
    - N
    - N
    - 
    - 
  * - `ExcitationEnergies`
    - AD
    - N
    - N
    - 
    - 
  * - `States`
    - AI
    - N
    - N
    - 初态和终态：第 1 列为初态，第 2 列为初态的不可约表示，第 3 列为终态，第 4 列为终态的不可约表示
    - 
  * - `Multiplicities`
    - AD
    - N
    - N
    - 第 1 列为初态多重度，第 2 列为终态多重度
    - 
  * - `Temperature`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`20` `THERMOCHEMISTRY_Energies`
    - {rspan}`20` Y
    - `temperature`
    - D
    - N
    - N
    - 
    - 
  * - `pressure`
    - D
    - N
    - N
    - 
    - 
  * - `totalMass`
    - D
    - N
    - N
    - 
    - 
  * - `spinDegeneracy`
    - I
    - N
    - N
    - 
    - 
  * - `elEnergy`
    - D
    - N
    - N
    - 
    - 
  * - `transEnergy`
    - D
    - N
    - N
    - 
    - 
  * - `rotEnergy`
    - D
    - N
    - N
    - 
    - 
  * - `vibEnergy`
    - D
    - N
    - N
    - 
    - 
  * - `numOfFreqs`
    - I
    - N
    - N
    - 
    - 
  * - `freqScalingFactor`
    - D
    - N
    - N
    - 
    - 
  * - `FREQ`
    - AD
    - N
    - N
    - 
    - cm^-1
  * - `zpe`
    - D
    - N
    - N
    - 
    - 
  * - `innerEnergyU`
    - D
    - N
    - N
    - 
    - 
  * - `enthalpyH`
    - D
    - N
    - N
    - 
    - 
  * - `qEl`
    - D
    - N
    - N
    - 
    - 
  * - `qRot`
    - D
    - N
    - N
    - 
    - 
  * - `qVib`
    - D
    - N
    - N
    - 
    - 
  * - `qTrans`
    - D
    - N
    - N
    - 
    - 
  * - `entropyS`
    - D
    - N
    - N
    - 
    - 
  * - `freeEnergyG`
    - D
    - N
    - N
    - 
    - 
  * - `isLinear`
    - B
    - N
    - N
    - 
    - 
  * - {rspan}`1` `VdW_Correction`
    - {rspan}`1` N
    - `vdW`
    - D
    - N
    - N
    - 
    - 
  * - `vdW_atomic`
    - AD
    - Y
    - N
    - 
    - 
  * - {rspan}`2` `Calculation_Status`
    - {rspan}`2` N
    - `version`
    - S
    - N
    - N
    - 
    - 
  * - `progName`
    - S
    - N
    - N
    - 
    - 
  * - `Status`
    - S
    - N
    - N
    - 
    - 
  * - {rspan}`2` `MDCI_EOM_Energies`
    - {rspan}`2` Y
    - `groundRefEnergy`
    - D
    - N
    - N
    - 基态参考能量
    - 
  * - `groundCorrEnergy`
    - D
    - N
    - N
    - 基态相关能
    - 
  * - `groundTotalEnergy`
    - D
    - N
    - N
    - 基态 MDCI 总能量
    - 
  * - {rspan}`10` `CASPT2_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`10` `CAS_CUSTOM_Dipole_Moment` <br> [`Dipole_Moment`]
    - {rspan}`10` Y
    - `dipoleMagnitude`
    - D
    - N
    - N
    - 
    - a.u.
  * - `dipoleElecContrib`
    - AD
    - N
    - N
    - 电子贡献
    - 
  * - `dipoleNucContrib`
    - AD
    - N
    - N
    - 核贡献
    - 
  * - `dipoleTotal`
    - AD
    - N
    - N
    - 总量
    - 
  * - `doAtomicDipole`
    - B
    - N
    - N
    - 
    - 
  * - `atomicDipole`
    - AD
    - Y
    - N
    - 原子偶极矩（NAtoms * X,Y,Z）
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`14` `CASPT2_G_Tensor` <br> [`G_Tensor`]
    - {rspan}`14` Y
    - `g_matrix`
    - AD
    - N
    - N
    - 
    - 
  * - `g_elec`
    - D
    - N
    - N
    - 自由电子 g 值的贡献
    - 
  * - `g_RMC`
    - D
    - N
    - N
    - 约化质量校正
    - 
  * - `g_DSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_PSO`
    - AD
    - N
    - N
    - 
    - 
  * - `g_Tot`
    - AD
    - N
    - N
    - 
    - 
  * - `g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `Delta_g`
    - AD
    - N
    - N
    - 
    - 
  * - `Delta_g_iso`
    - D
    - N
    - N
    - 
    - 
  * - `orientation`
    - AD
    - N
    - N
    - 
    - 
  * - `Method`
    - S
    - N
    - N
    - 
    - 
  * - `Level`
    - S
    - N
    - N
    - 
    - 
  * - `Mult`
    - I
    - N
    - N
    - 
    - 
  * - `State`
    - I
    - N
    - N
    - 
    - 
  * - `Irrep`
    - I
    - N
    - N
    - 
    - 
  * - {rspan}`48` `MDCI_ADLD`
    - {rspan}`48` N
    - `numOfFragments`
    - I
    - N
    - N
    - 片段数
    - 
  * - `ADLDcorrAtomic_Mulliken`
    - AD
    - Y
    - N
    - Mulliken 方案的原子相关贡献
    - 
  * - `ADLDcorrFrag_Mulliken`
    - AD
    - Y
    - N
    - Mulliken 方案的片段相关贡献
    - 
  * - `ADLDdispAtomic_Mulliken`
    - AD
    - Y
    - N
    - Mulliken 方案的原子色散贡献
    - 
  * - `ADLDdispFrag_Mulliken`
    - AD
    - Y
    - N
    - Mulliken 方案的片段色散贡献
    - 
  * - `ADLDcorrAtomic_Loewdin`
    - AD
    - Y
    - N
    - Loewdin 方案的原子相关贡献
    - 
  * - `ADLDcorrFrag_Loewdin`
    - AD
    - Y
    - N
    - Loewdin 方案的片段相关贡献
    - 
  * - `ADLDdispAtomic_Loewdin`
    - AD
    - Y
    - N
    - Loewdin 方案的原子色散贡献
    - 
  * - `ADLDdispFrag_Loewdin`
    - AD
    - Y
    - N
    - Loewdin 方案的片段色散贡献
    - 
  * - `ADLDcorrAtomic_Hirshfeld`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子相关贡献
    - 
  * - `ADLDcorrFrag_Hirshfeld`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段相关贡献
    - 
  * - `ADLDdispAtomic_Hirshfeld`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子色散贡献
    - 
  * - `ADLDdispFrag_Hirshfeld`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段色散贡献
    - 
  * - `ADLDcorrAtomic_Mulliken_aa`
    - AD
    - Y
    - N
    - Mulliken 方案的原子 α–α 相关贡献
    - 
  * - `ADLDcorrFrag_Mulliken_aa`
    - AD
    - Y
    - N
    - Mulliken 方案的片段 α–α 相关贡献
    - 
  * - `ADLDdispAtomic_Mulliken_aa`
    - AD
    - Y
    - N
    - Mulliken 方案的原子 α–α 色散贡献
    - 
  * - `ADLDdispFrag_Mulliken_aa`
    - AD
    - Y
    - N
    - Mulliken 方案的片段 α–α 色散贡献
    - 
  * - `ADLDcorrAtomic_Loewdin_aa`
    - AD
    - Y
    - N
    - Loewdin 方案的原子 α–α 相关贡献
    - 
  * - `ADLDcorrFrag_Loewdin_aa`
    - AD
    - Y
    - N
    - Loewdin 方案的片段 α–α 相关贡献
    - 
  * - `ADLDdispAtomic_Loewdin_aa`
    - AD
    - Y
    - N
    - Loewdin 方案的原子 α–α 色散贡献
    - 
  * - `ADLDdispFrag_Loewdin_aa`
    - AD
    - Y
    - N
    - Loewdin 方案的片段 α–α 色散贡献
    - 
  * - `ADLDcorrAtomic_Hirshfeld_aa`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子 α–α 相关贡献
    - 
  * - `ADLDcorrFrag_Hirshfeld_aa`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段 α–α 相关贡献
    - 
  * - `ADLDdispAtomic_Hirshfeld_aa`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子 α–α 色散贡献
    - 
  * - `ADLDdispFrag_Hirshfeld_aa`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段 α–α 色散贡献
    - 
  * - `ADLDcorrAtomic_Mulliken_bb`
    - AD
    - Y
    - N
    - Mulliken 方案的原子 β–β 相关贡献
    - 
  * - `ADLDcorrFrag_Mulliken_bb`
    - AD
    - Y
    - N
    - Mulliken 方案的片段 β–β 相关贡献
    - 
  * - `ADLDdispAtomic_Mulliken_bb`
    - AD
    - Y
    - N
    - Mulliken 方案的原子 β–β 色散贡献
    - 
  * - `ADLDdispFrag_Mulliken_bb`
    - AD
    - Y
    - N
    - Mulliken 方案的片段 β–β 色散贡献
    - 
  * - `ADLDcorrAtomic_Loewdin_bb`
    - AD
    - Y
    - N
    - Loewdin 方案的原子 β–β 相关贡献
    - 
  * - `ADLDcorrFrag_Loewdin_bb`
    - AD
    - Y
    - N
    - Loewdin 方案的片段 β–β 相关贡献
    - 
  * - `ADLDdispAtomic_Loewdin_bb`
    - AD
    - Y
    - N
    - Loewdin 方案的原子 β–β 色散贡献
    - 
  * - `ADLDdispFrag_Loewdin_bb`
    - AD
    - Y
    - N
    - Loewdin 方案的片段 β–β 色散贡献
    - 
  * - `ADLDcorrAtomic_Hirshfeld_bb`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子 β–β 相关贡献
    - 
  * - `ADLDcorrFrag_Hirshfeld_bb`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段 β–β 相关贡献
    - 
  * - `ADLDdispAtomic_Hirshfeld_bb`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子 β–β 色散贡献
    - 
  * - `ADLDdispFrag_Hirshfeld_bb`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段 β–β 色散贡献
    - 
  * - `ADLDcorrAtomic_Mulliken_ab`
    - AD
    - Y
    - N
    - Mulliken 方案的原子 α–β 相关贡献
    - 
  * - `ADLDcorrFrag_Mulliken_ab`
    - AD
    - Y
    - N
    - Mulliken 方案的片段 α–β 相关贡献
    - 
  * - `ADLDdispAtomic_Mulliken_ab`
    - AD
    - Y
    - N
    - Mulliken 方案的原子 α–β 色散贡献
    - 
  * - `ADLDdispFrag_Mulliken_ab`
    - AD
    - Y
    - N
    - Mulliken 方案的片段 α–β 色散贡献
    - 
  * - `ADLDcorrAtomic_Loewdin_ab`
    - AD
    - Y
    - N
    - Loewdin 方案的原子 α–β 相关贡献
    - 
  * - `ADLDcorrFrag_Loewdin_ab`
    - AD
    - Y
    - N
    - Loewdin 方案的片段 α–β 相关贡献
    - 
  * - `ADLDdispAtomic_Loewdin_ab`
    - AD
    - Y
    - N
    - Loewdin 方案的原子 α–β 色散贡献
    - 
  * - `ADLDdispFrag_Loewdin_ab`
    - AD
    - Y
    - N
    - Loewdin 方案的片段 α–β 色散贡献
    - 
  * - `ADLDcorrAtomic_Hirshfeld_ab`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子 α–β 相关贡献
    - 
  * - `ADLDcorrFrag_Hirshfeld_ab`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段 α–β 相关贡献
    - 
  * - `ADLDdispAtomic_Hirshfeld_ab`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子 α–β 色散贡献
    - 
  * - `ADLDdispFrag_Hirshfeld_ab`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段 α–β 色散贡献
    - 
  * - {rspan}`18` `MDCI_ADEX`
    - {rspan}`18` N
    - `numOfFragments`
    - I
    - N
    - N
    - 片段数
    - 
  * - `ADEXAtomic_Mulliken`
    - AD
    - Y
    - N
    - Mulliken 方案的原子贡献
    - 
  * - `ADEXFrag_Mulliken`
    - AD
    - Y
    - N
    - Mulliken 方案的片段贡献
    - 
  * - `ADEXAtomic_Loewdin`
    - AD
    - Y
    - N
    - Loewdin 方案的原子贡献
    - 
  * - `ADEXFrag_Loewdin`
    - AD
    - Y
    - N
    - Loewdin 方案的片段贡献
    - 
  * - `ADEXAtomic_Hirshfeld`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子贡献
    - 
  * - `ADEXFrag_Hirshfeld`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段贡献
    - 
  * - `ADEXAtomic_Mulliken_aa`
    - AD
    - Y
    - N
    - Mulliken 方案的原子 α–α 贡献
    - 
  * - `ADEXFrag_Mulliken_aa`
    - AD
    - Y
    - N
    - Mulliken 方案的片段 α–α 贡献
    - 
  * - `ADEXAtomic_Loewdin_aa`
    - AD
    - Y
    - N
    - Loewdin 方案的原子 α–α 贡献
    - 
  * - `ADEXFrag_Loewdin_aa`
    - AD
    - Y
    - N
    - Loewdin 方案的片段 α–α 贡献
    - 
  * - `ADEXAtomic_Hirshfeld_aa`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子 α–α 贡献
    - 
  * - `ADEXFrag_Hirshfeld_aa`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段 α–α 贡献
    - 
  * - `ADEXAtomic_Mulliken_bb`
    - AD
    - Y
    - N
    - Mulliken 方案的原子 β–β 贡献
    - 
  * - `ADEXFrag_Mulliken_bb`
    - AD
    - Y
    - N
    - Mulliken 方案的片段 β–β 贡献
    - 
  * - `ADEXAtomic_Loewdin_bb`
    - AD
    - Y
    - N
    - Loewdin 方案的原子 β–β 贡献
    - 
  * - `ADEXFrag_Loewdin_bb`
    - AD
    - Y
    - N
    - Loewdin 方案的片段 β–β 贡献
    - 
  * - `ADEXAtomic_Hirshfeld_bb`
    - AD
    - Y
    - N
    - Hirshfeld 方案的原子 β–β 贡献
    - 
  * - `ADEXFrag_Hirshfeld_bb`
    - AD
    - Y
    - N
    - Hirshfeld 方案的片段 β–β 贡献
    - 
  * - {rspan}`9` `MDCI_LED`
    - {rspan}`9` N
    - `numOfFragments`
    - I
    - N
    - N
    - 片段数
    - 
  * - `sumNonDisStrong`
    - D
    - N
    - N
    - 强电子对非色散相关贡献之和
    - 
  * - `sumNonDisWeak`
    - D
    - N
    - N
    - 弱电子对非色散相关贡献之和
    - 
  * - `electrostRef`
    - AD
    - N
    - N
    - 参考态的静电贡献
    - 
  * - `exchangeRef`
    - AD
    - N
    - N
    - 参考态的交换贡献
    - 
  * - `dispContr`
    - AD
    - N
    - N
    - 强电子对的色散贡献
    - 
  * - `dispWeak`
    - AD
    - N
    - N
    - 弱电子对的色散贡献
    - 
  * - `refInt`
    - AD
    - N
    - N
    - 参考态相互作用能
    - 
  * - `corrInt`
    - AD
    - N
    - N
    - 相互作用能的相关贡献
    - 
  * - `totInt`
    - AD
    - N
    - N
    - 总相互作用能
    - 
  * - {rspan}`6` `Natural_Orbitals`
    - {rspan}`6` N
    - `NEL`
    - I
    - N
    - N
    - 
    - 
  * - `NSOMO`
    - I
    - N
    - N
    - 
    - 
  * - `NDOMO`
    - I
    - N
    - N
    - 
    - 
  * - `NVMO`
    - I
    - N
    - N
    - 
    - 
  * - `NNatoOrbs`
    - I
    - N
    - N
    - 
    - 
  * - `OccUno`
    - AD
    - N
    - N
    - 自然轨道占据数
    - 
  * - `OccUnso`
    - AD
    - N
    - N
    - 自旋自然轨道占据数
    - 
  * - {rspan}`54` `Calculation_Timings`
    - {rspan}`54` N
    - `GTOINT`
    - D
    - Y
    - N
    - 
    - 
  * - `STOINT`
    - D
    - Y
    - N
    - 
    - 
  * - `SCF`
    - D
    - Y
    - N
    - 
    - 
  * - `SCFGRAD`
    - D
    - Y
    - N
    - 
    - 
  * - `GSTEP`
    - D
    - Y
    - N
    - 
    - 
  * - `PLOT`
    - D
    - Y
    - N
    - 
    - 
  * - `MOM`
    - D
    - Y
    - N
    - 
    - 
  * - `MP2`
    - D
    - Y
    - N
    - 
    - 
  * - `CPSCF`
    - D
    - Y
    - N
    - 
    - 
  * - `LOC`
    - D
    - Y
    - N
    - 
    - 
  * - `CIS`
    - D
    - Y
    - N
    - 
    - 
  * - `MRCI`
    - D
    - Y
    - N
    - 
    - 
  * - `REL`
    - D
    - Y
    - N
    - 
    - 
  * - `SOC`
    - D
    - Y
    - N
    - 
    - 
  * - `EPRNMR`
    - D
    - Y
    - N
    - 
    - 
  * - `CASSCF`
    - D
    - Y
    - N
    - 
    - 
  * - `MDCI`
    - D
    - Y
    - N
    - 
    - 
  * - `CHELPG`
    - D
    - Y
    - N
    - 
    - 
  * - `ROCIS`
    - D
    - Y
    - N
    - 
    - 
  * - `MRCC`
    - D
    - Y
    - N
    - 
    - 
  * - `FCI`
    - D
    - Y
    - N
    - 
    - 
  * - `MD`
    - D
    - Y
    - N
    - 
    - 
  * - `FREQ`
    - D
    - Y
    - N
    - 
    - 
  * - `FREQ_NUM`
    - D
    - Y
    - N
    - 
    - 
  * - `COMPOUND`
    - D
    - Y
    - N
    - 
    - 
  * - `CIPSI`
    - D
    - Y
    - N
    - 
    - 
  * - `AUTOCI`
    - D
    - Y
    - N
    - 
    - 
  * - `ESD`
    - D
    - Y
    - N
    - 
    - 
  * - `DLPNOCC`
    - D
    - Y
    - N
    - 
    - 
  * - `MCRPA`
    - D
    - Y
    - N
    - 
    - 
  * - `NEB`
    - D
    - Y
    - N
    - 
    - 
  * - `CONFSC`
    - D
    - Y
    - N
    - 
    - 
  * - `ANMR`
    - D
    - Y
    - N
    - 
    - 
  * - `MM`
    - D
    - Y
    - N
    - 
    - 
  * - `MMGRAD`
    - D
    - Y
    - N
    - 
    - 
  * - `XTB`
    - D
    - Y
    - N
    - 
    - 
  * - `XTBGRAD`
    - D
    - Y
    - N
    - 
    - 
  * - `LFT`
    - D
    - Y
    - N
    - 
    - 
  * - `EXT`
    - D
    - Y
    - N
    - 
    - 
  * - `EXT_HESS`
    - D
    - Y
    - N
    - 
    - 
  * - `ONIOM_S`
    - D
    - Y
    - N
    - 
    - 
  * - `ONIOM_M`
    - D
    - Y
    - N
    - 
    - 
  * - `ONIOM_L`
    - D
    - Y
    - N
    - 
    - 
  * - `PROPINT`
    - D
    - Y
    - N
    - 
    - 
  * - `RESPONSE`
    - D
    - Y
    - N
    - 
    - 
  * - `PROP`
    - D
    - Y
    - N
    - 
    - 
  * - `CASRESP`
    - D
    - Y
    - N
    - 
    - 
  * - `MP2RESP`
    - D
    - Y
    - N
    - 
    - 
  * - `COSMORS`
    - D
    - Y
    - N
    - 
    - 
  * - `AUTOCIRESP`
    - D
    - Y
    - N
    - 
    - 
  * - `GOAT`
    - D
    - Y
    - N
    - 
    - 
  * - `CISRESP`
    - D
    - Y
    - N
    - 
    - 
  * - `EDA`
    - D
    - Y
    - N
    - 
    - 
  * - `AUTOAS`
    - D
    - Y
    - N
    - 
    - 
  * - `SUM`
    - D
    - Y
    - N
    - 
    - 
  * - {rspan}`59` `SCF_Timings`
    - {rspan}`59` N
    - `NSCFIterations`
    - I
    - N
    - N
    - SCF 迭代次数
    - 
  * - `TOTAL`
    - D
    - Y
    - N
    - 
    - 
  * - `PREP`
    - D
    - Y
    - N
    - 
    - 
  * - `GUESS`
    - D
    - Y
    - N
    - 
    - 
  * - `FOCK`
    - D
    - Y
    - N
    - 
    - 
  * - `DENS`
    - D
    - Y
    - N
    - 
    - 
  * - `DIAG`
    - D
    - Y
    - N
    - 
    - 
  * - `ETOT`
    - D
    - Y
    - N
    - 
    - 
  * - `POP`
    - D
    - Y
    - N
    - 
    - 
  * - `TRAFO`
    - D
    - Y
    - N
    - 
    - 
  * - `ORTHO`
    - D
    - Y
    - N
    - 
    - 
  * - `DIIS`
    - D
    - Y
    - N
    - 
    - 
  * - `SOSCF`
    - D
    - Y
    - N
    - 
    - 
  * - `NR`
    - D
    - Y
    - N
    - 
    - 
  * - `SMARTSCF_DIIS`
    - D
    - Y
    - N
    - 
    - 
  * - `SMARTSCF_BFGS`
    - D
    - Y
    - N
    - 
    - 
  * - `SMARTSCF_ORBUP`
    - D
    - Y
    - N
    - 
    - 
  * - `SMARTSCF_SO_GUESS`
    - D
    - Y
    - N
    - 
    - 
  * - `SMARTSCF_AH`
    - D
    - Y
    - N
    - 
    - 
  * - `SMARTSCF_NR`
    - D
    - Y
    - N
    - 
    - 
  * - `SMARTSCF_INFRASTRUCTURE`
    - D
    - Y
    - N
    - 
    - 
  * - `J`
    - D
    - Y
    - N
    - 
    - 
  * - `X`
    - D
    - Y
    - N
    - 
    - 
  * - `XC`
    - D
    - Y
    - N
    - 
    - 
  * - `GRID`
    - D
    - Y
    - N
    - 
    - 
  * - `FSYMMETR`
    - D
    - Y
    - N
    - 
    - 
  * - `PSYMMETR`
    - D
    - Y
    - N
    - 
    - 
  * - `FOCKSTART`
    - D
    - Y
    - N
    - 
    - 
  * - `SOLV`
    - D
    - Y
    - N
    - 
    - 
  * - `SOLV_INIT`
    - D
    - Y
    - N
    - 
    - 
  * - `SOLV_FINAL`
    - D
    - Y
    - N
    - 
    - 
  * - `INT_PREP`
    - D
    - Y
    - N
    - 
    - 
  * - `INT_PRESCREEN`
    - D
    - Y
    - N
    - 
    - 
  * - `INT_BF`
    - D
    - Y
    - N
    - 
    - 
  * - `INT_DENS`
    - D
    - Y
    - N
    - 
    - 
  * - `INT_DENSIO`
    - D
    - Y
    - N
    - 
    - 
  * - `INT_FUNC`
    - D
    - Y
    - N
    - 
    - 
  * - `INT_POT`
    - D
    - Y
    - N
    - 
    - 
  * - `INT_POTIO`
    - D
    - Y
    - N
    - 
    - 
  * - `INT_SKALA`
    - D
    - Y
    - N
    - 
    - 
  * - `INT_SUM`
    - D
    - Y
    - N
    - 
    - 
  * - `SPLITRIJ`
    - D
    - Y
    - N
    - 
    - 
  * - `COSX`
    - D
    - Y
    - N
    - 
    - 
  * - `COSX1C`
    - D
    - Y
    - N
    - 
    - 
  * - `RIJK`
    - D
    - Y
    - N
    - 
    - 
  * - `STABANA`
    - D
    - Y
    - N
    - 
    - 
  * - `DFET`
    - D
    - Y
    - N
    - 
    - 
  * - `NONLOC_DFT`
    - D
    - Y
    - N
    - 
    - 
  * - `ADFT_GUESS`
    - D
    - Y
    - N
    - 
    - 
  * - `ADFT_JDENS`
    - D
    - Y
    - N
    - 
    - 
  * - `ADFT_JMAT`
    - D
    - Y
    - N
    - 
    - 
  * - `ADFT_XDENS`
    - D
    - Y
    - N
    - 
    - 
  * - `ADFT_XMAT`
    - D
    - Y
    - N
    - 
    - 
  * - `ADFT_TMAT`
    - D
    - Y
    - N
    - 
    - 
  * - `ADFT_EQNSOLV`
    - D
    - Y
    - N
    - 
    - 
  * - `ECRISM`
    - D
    - Y
    - N
    - 
    - 
  * - `ECRISM_QESP`
    - D
    - Y
    - N
    - 
    - 
  * - `ECRISM_TOOL`
    - D
    - Y
    - N
    - 
    - 
  * - `ECRISM_FOCK`
    - D
    - Y
    - N
    - 
    - 
  * - `FROZCORE`
    - D
    - Y
    - N
    - 
    - 
  * - {rspan}`7` `Solvation_Details`
    - {rspan}`7` N
    - `Solvent`
    - S
    - N
    - N
    - 
    - 
  * - `Epsilon`
    - D
    - N
    - N
    - 
    - 
  * - `Refrac`
    - D
    - N
    - N
    - 
    - 
  * - `RSolv`
    - D
    - N
    - N
    - 
    - 
  * - `SurfaceType`
    - S
    - N
    - N
    - 
    - 
  * - `CPCMDielEnergy`
    - D
    - N
    - N
    - 
    - 
  * - `NPoints`
    - I
    - N
    - N
    - 
    - 
  * - `SurfaceArea`
    - D
    - N
    - N
    - 
    - 
  * - `VPT2`
    - Y
    - `zpeAnharmonicCorr`
    - D
    - N
    - N
    - 
    - 
  * - {rspan}`7` `Geometry`
    - {rspan}`7` N
    - `NAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `NCorelessECP`
    - I
    - N
    - N
    - 
    - 
  * - `NGhostAtoms`
    - I
    - N
    - N
    - 
    - 
  * - `Coordinates`
    - CC
    - N
    - N
    - 
    - Bohr
  * - `ATNO`
    - AI
    - N
    - N
    - 
    - 
  * - `coreless_ECP`
    - AI
    - Y
    - N
    - 对 cECP 而言为非零值
    - 
  * - `ghostAtoms`
    - AI
    - Y
    - N
    - 对虚原子而言为非零值
    - 
  * - `fragments`
    - AI
    - Y
    - N
    - 片段编号
    - 
:::

:::{raw} latex
\endgroup
:::
