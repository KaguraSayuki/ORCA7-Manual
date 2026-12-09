(sec:modelchemistries.surff)=
```{index} SURFF, 通用力场, 力场
```
# SURFF：简单、通用且稳健的力场

SURFF{cite}`desouza2026surff` 是 ORCA 7 起提供的一种通用原子间势，以精简模型描述物理相互作用，适合快速计算小分子、蛋白质乃至大型分子聚集体。它覆盖全部 118 种元素，根据输入结构和总电荷自动建立力场。即使体系含有金属，也无需提供体系专用的参数文件。

典型用途包括几何优化、构象搜索、分子动力学，以及描述 QM/MM 计算中的环境。由于计算量随体系大小近似线性增长，且内存需求低，含数百万个原子的体系也可实际计算。

(fig:modelchemistries.surff.surff-large)=
```{figure} ../../images/surff/surff_large.png
:width: 90%
:align: center

使用 SURFF 优化的大体系示例。蓝色为晶体结构，橙色为 SURFF 优化结构。hRMSD 表示重原子的均方根偏差。
```

(sec:modelchemistries.surff.basics)=
## 基本用法

下面以咖啡因的几何优化为例：

```orcainput
! SURFF L-Opt

* XYZ 0 1
C   2.91830000  -1.49450000   0.19310000
N   2.12130000  -0.28190000  -0.04630000
C   2.60350000   0.96290000  -0.23660000
N   1.54990000   1.77550000  -0.41920000
C   0.42220000   1.02740000  -0.34060000
C   0.77890000  -0.28290000  -0.10340000
C  -0.21560000  -1.22960000   0.01450000
O   0.11890000  -2.43660000   0.23320000
N  -1.47950000  -0.82850000  -0.10730000
C  -2.55180000  -1.81750000   0.01440000
C  -1.81800000   0.46470000  -0.34080000
O  -3.03130000   0.77440000  -0.44500000
N  -0.85820000   1.39950000  -0.45820000
C  -1.21740000   2.80260000  -0.71120000
H   2.76290000  -1.83400000   1.25840000
H   2.58370000  -2.31480000  -0.44580000
H   3.98180000  -1.23230000   0.13270000
H   3.66170000   1.17280000  -0.22700000
H  -2.96600000  -1.70900000   1.05380000
H  -3.36030000  -1.47750000  -0.65180000
H  -2.20170000  -2.83840000  -0.18080000
H  -1.90950000   3.14370000   0.08780000
H  -0.28110000   3.40690000  -0.61600000
H  -1.61260000   2.84690000  -1.72710000
*
```

SURFF 首先识别分子连接关系，并确定计算能量所需的平衡键长、力常数和原子电荷等量，再利用所得力场优化几何结构。无需基组。

输出如下：

```orca
SURFF file test.surff.tmp does not exist. Initializing a new force-field.

			          _____ __  ______  ____________
			         / ___// / / / __ |/ ____/ ____/
			         |__ |/ / / / /_/ / /_  / /
			        ___/ / /_/ / __ _/ __/ / __/
			       /____/|____/_/ |_/_/   /_/
			                                        
			 A Simple, Universal and Robust Force Field
			                version 1.0.0
			                                        
Estimated max. memory needed for the run:
	Current memory load  86 MB
	SURFF base data      0 MB
	Memory per thread    0 MB
	Total memory needed  87 MB

Number of atoms              ... 24
Total charge                 ... 0

Initializing basic topology  ... done (0.007 sec)
Finding basic atom types     ... done (0.000 sec)
Initializing bonds           ... done (0.000 sec)
Computing density            ... done (0.010 sec)

(...)

Total time for SURFF initialization: 0.041 sec

Maximum memory used 88 MB
```

第一部分是根据体系的某些特征对内存用量作出的*估算*。只有完整建立力场后，才能确定实际用量。因此，末尾的 `Maximum memory used` 才是 SURFF 建立力场时实际所需的峰值内存。后续步骤通常需要较少的内存。

替代密度模型的迭代最多进行八轮。达到此上限并不一定意味着结果无效。不过，若最终的 MaxPDiff 仍处于 1 的量级，应先检查连接关系及分配的电荷，再继续计算。这意味着 SURFF 很可能无法为该体系生成合适的参数，但这种情况应该很少见。

参数只需生成一次，之后能量与梯度的计算就很简单。每次调用能量和梯度计算时，程序都会读取先前生成的 `surff.tmp` 文件，并输出本次计算更新后的内存估算：

```orca

Reading SURFF file           ... done (0.000 sec)

Estimated max. memory needed for the run:
	Current memory load  86 MB
	SURFF base data      0 MB
	Memory per thread    0 MB
	Total memory needed  87 MB
```

接下来实际计算能量，并按需计算梯度：

```orca
       
Calculating SURFF energy and gradient:
--------------------------------------

Merging clusters             ... done (0.001 sec)
Bond contributions           ... done (0.000 sec)
Angle contributions          ... done (0.000 sec)
Torsion contributions        ... done (0.000 sec)
Improper contributions       ... done (0.000 sec)
Electrostatic contributions  ... done (0.000 sec)
Dispersion contributions     ... done (0.001 sec)

Maximum memory used 88 MB

Total time for SURFF run: 0.003 sec
```

初始化以及能量或梯度求值之前，程序都会输出内存估算。最大内存用量是截至当时记录的峰值，因此可能包含先前初始化力场时的用量。

:::{Important}
`!L-Opt` 最适合与 SURFF 配合使用。这是一种计算量呈线性增长的 L-BFGS 优化器，通常需要更多迭代步，但对于较大体系，其速度比常规 `! Opt` 算法快几个数量级。
:::

对于较大体系，可按通常方式从 `.xyz` 文件读取坐标：

```orca
! SURFF L-Opt

* XYZFile 0 1 molecule.xyz
```

这里的 `0` 表示总电荷，请按实际体系修改。开始前应检查质子化状态，补全缺失的原子，并消除非预期的过近接触。连接关系一旦分配错误，便会贯穿整个计算。

(sec:modelchemistries.surff.howitworks)=
## 工作原理

SURFF 将常规的键伸缩、键角、二面角和非正常二面角项与静电、色散、短程排斥以及有方向性的氢键和 σ 空穴相互作用相结合。

这些能量项中的各个量取决于化学环境。例如，同一种元素在不同分子中的电荷、平衡键长和力常数都可能不同。SURFF 根据分子图、替代密度模型和制表原子性质（电负性、电离能 IP、电子亲和能 EA 等），利用一组约含 250 个拟合参数的精简模型生成这些量。

这里需要区分拓扑和电荷：分子图保持固定，而电荷可通过极化和电荷转移响应周围环境。简化的快速多极近似降低了长程相互作用的计算成本，使 SURFF 在多达 5000 万个原子的体系中仍表现出近似线性的计算量标度（见下图 a）。

(fig:modelchemistries.surff.surff-scaling)=
```{figure} ../../images/surff/surff_scaling.png
:width: 90%
:align: center

SURFF 的计算量标度测试。a）水盒；b）多种化学体系。
```

(sec:modelchemistries.surff.whentouse)=
## 何时使用 SURFF？

当需要迅速获得化学上合理的结构或近似能量时，SURFF 尤其适用，特别是对于规模大或难以参数化的体系。它可用作更昂贵的量子化学计算之前的初步处理，也可用作分子构型采样的势能函数。

其精度取决于所考察的性质和化学体系。对于非共价相互作用和构象能，精度可接近半经验方法，但微小能量差和金属配合物构象的能量排序可能仍需更高水平的计算。覆盖元素广并不意味着对每一种化学环境都具有相同精度。

SURFF 可作为常规势能面用于 ORCA 的 GOAT、DOCKER、SOLVATOR 及其他需要能量和梯度的功能。目前通过对解析梯度进行数值微分来获得振动频率。

:::{Important} 
SURFF 默认采用固定的分子拓扑和谐振子键势，因此无法描述涉及成键、断键或质子转移的连续反应路径。不过，分别对反应物和产物结构初始化后，仍可由两者的能量差粗略估算反应能。对于反应模拟，应在 QM/SURFF 计算中将反应区域置于 QM 部分。
:::

(sec:modelchemistries.surff.topology)=
## 体系拓扑与输入

SURFF 用经过测试、较为细致的算法从笛卡尔坐标建立体系拓扑（分子图）。该算法在多数情况下都能正确工作，但其判断依赖键长和键级阈值，距离仅改变 ±0.1 Å 就可能产生明显差异，因而无法保证在所有情况下都正确。

为此，自 7.0 版起，ORCA 也接受包含分子连接矩阵或拓扑的文件，如 `.mol` 和 `.sdf`：

```orca
! SURFF L-Opt

* MolFile 0 1 molecule.mol
```

```orca
! SURFF L-Opt

* SDFFile 0 1 molecule.sdf
```

:::{Note}
除坐标外，**ORCA 只从这些文件读取原子之间的连接关系**。SURFF 完全忽略文件中指定的键级和原子类型。SURFF 不使用这样的原子类型，键级则在初始化时由程序内部确定。
:::

:::{Note}
其他连接关系格式（如 `.mol2`）应先转换为 `.mol` 或 `.sdf`，再检查转换是否保留了连接关系和原子顺序。
:::

SURFF 总会输出一个 `basename.mol` 文件，其中记录了程序实际识别的分子拓扑。可打开它来检查连接关系。如果与预期不符，可以删除或添加相应的键，再将修改后的文件作为输入来构建所需力场。

如需通过 `* XYZFile` 或 `* XYZ` 更换笛卡尔坐标，同时使拓扑（分子图）独立于坐标并保持固定，可使用：

```orca
%SURFF 
   TopoFile "molecule.mol" 
End
```

这里可使用 `.mol`、`.sdf` 或初次建场后生成的 `surff.tmp` 文件。原子顺序必须与输入严格一致。如果在坐标块中指定了 `.mol` 或 `.sdf` 文件，此关键词不起作用，程序会在输出中说明原因。输入坐标块中给定的拓扑始终具有较高优先级，不会被覆盖。

:::{Important}
对于 SURFF，**拓扑和总电荷共同决定基础参数**。即使从头建场，输入文件中给定或由程序自动生成的拓扑也决定了体系的键长、参考键角和电荷等基本性质。与多数力场不同，无需另行提供参数文件。参数确定后，拓扑在整个计算过程中保持固定。
:::

:::{Note}
因此，同一分子的不同构象只要被识别为具有相同拓扑，就具有完全相同的基础参数。不过，极化后的实际电荷、能量和梯度等均随实际坐标而变。
:::

(sec:modelchemistries.surff.proteins)=
## 蛋白质及其他复杂结构

这里值得强调，SURFF 无需外部参数文件，因为**拓扑和总电荷共同决定基础参数**。对于给定体系，原子之间如何连接决定整套参数。仅相差一根键就可能使电荷、力常数、键长等发生显著变化，对较小体系尤其如此。因此，检查拓扑是准备计算的重要步骤。

处理蛋白质及其他大型复杂体系时，这一点尤其重要。无论是让 SURFF 生成拓扑（可检查生成的 `basename.mol` 文件），还是[通过自定义输入文件](#sec:modelchemistries.surff.topology)完全指定拓扑，都必须确认连接关系合理。

大多数分子建模软件都能打开 `.mol` 文件，并将其中记录的所有键显示在三维视图中。多数软件也能创建 `.mol` 或 `.sdf` 文件，并将视图中显示的键写入其中。在图形界面中可以方便地添加或删除键。即使软件不能直接生成这两种格式，从 `.mol2` 或其他格式转换也很容易。

:::{Important}
ORCA 读取 PDB 文件时，**不会从中读取任何拓扑信息**，只读取笛卡尔坐标。
:::

如果结构取自分子动力学轨迹快照，或几何结构已严重畸变，SURFF 很可能生成与预期不同的拓扑。避免这类问题的最佳方式是自行指定拓扑。

例如，可为蛋白质创建具有预期拓扑的参考 `.mol` 文件，通过 `TopoFile` 关键词读入。参考拓扑和每个坐标文件必须含有相同的原子，且顺序完全一致。满足此条件时，即使几何结构严重畸变，`TopoFile` 也能保持连接关系。此后提供的任何 `.xyz` 或 `.pdb` 坐标输入，即使几何结构截然不同，也会采用同一拓扑，从而保留相同的底层力场。

(sec:modelchemistries.surff.solvation)=
## 隐式溶剂化模型

SURFF 目前使用的隐式溶剂化模型是 [ALPB](../essentials/solvationmodels.md)，其参数与 GFN-FF 所用的完全相同。例如，以下输入

```orca
! SURFF ALPB(Water)
```

将使用隐式水溶剂模型。原版 GFN-FF 程序中可用的溶剂在这里均可使用。

:::{Note}
请注意，ALPB 的计算量呈平方增长，对于大体系，代价会**非常高**。未来我们将开发更适合 SURFF 的线性标度模型，目前仍可使用 ALPB。
:::

(sec:modelchemistries.surff.qmsurff)=
## 通过 QM/SURFF 与其他方法组合

在输入中指定 `! QM/SURFF`，即可将 SURFF 用作 QM/MM 计算的 MM 部分。目前默认采用**加和**方案和**静电**嵌入。详情见 [ORCA 的多尺度计算功能](#sec:multiscalesimulations.qmmm.orca)。

假设体系含有 25 万个原子，希望仅对其中一部分采用较高水平的 DFT 计算。若体系总电荷为零，QM 区电荷为 +3、自旋多重度为 1，则输入如下：

```orca
! QM/SURFF
! PBE0 def2-TZVP

%QMMM 
    QmAtoms {0:250} End # atom indexes start at 0.
    Charge_Total 0 # 0 is the default total charge. change if needed. 
End

* MolFile 3 1 molecule.mol # here goes the charge of the QM part only!
```

ORCA 会自动放置所有连接原子，执行所需计算，最后输出总能量和梯度。这同样可与 ORCA 的其他功能结合使用，例如用 NEB-TS 研究反应。

:::{Important}
目前的 QM/SURFF 不支持隐式溶剂化模型。
:::

(fig:modelchemistries.surff.surff-qmmm)=
```{figure} ../../images/surff/surff_qmmm_ribbon.png
:width: 90%
:align: center

QM/SURFF 分区示例。以球棍模型表示的原子采用较高水平的 QM 方法处理，其余蛋白质部分采用 SURFF。
```

(sec:modelchemistries.surff.printlevels)=
## 输出级别

在 `%SURFF` 块中提高 `PrintLevel`，可获得更详细的力场参数生成信息。设为 `PrintLevel High` 时，首先值得检查的是 SURFF 识别出的片段及为其分配的形式电荷，如下所示：

```orca
Fragment   1, Charge  0.0:

	 0,  1,  2,  3,  4,  5,  6,  7,  8,  9
	10, 11, 12, 13, 14, 15, 16, 17, 18, 19
	20, 21, 22, 23, 
```

这里依次列出片段编号、总形式电荷和原子索引。

随后还会输出参考键角、力常数或势垒、总电荷及其他量。最后的键表中报告的 BDE 是 SURFF 内部使用的量，并非总键解离能。原子的 `Tag` 也不是通常意义上的原子类型，而是 SURFF 用于区分某些化学环境的内部标志。

(sec:modelchemistries.surff.parallel)=
## 使用 OpenMP 并行计算

SURFF 使用 OpenMP 并行，而 ORCA 的其他部分使用 OpenMPI。一般只需像往常一样指定 `! SURFF L-Opt Pal8` 即可。

在这里，`Pal8` 同时适用于 OpenMPI 和 OpenMP。在 QM/SURFF 计算的 QM 阶段，OpenMPI 使用八个核；在 SURFF 阶段，OpenMP 使用八个核。`OMP_NUM_THREADS`、`OMP_STACKSIZE` 等环境变量可能影响 OpenMP 部分。

(sec:modelchemistries.surff.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.26}\Y{0.28}\Y{0.46}
:::
(tab:modelchemistries.surff.keywords.methodblock)=
:::{flat-table} `%SURFF` 块中用于 SURFF 的输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `TopoFile`
  - `"molecule.mol"`、`"molecule.sdf"` 或 `"molecule.surff.tmp"`
  - 用于指定固定拓扑的结构文件，原子顺序须与输入相同。
  
* - `ElecShift`
  - `[double]`
  - 以范德华半径之和乘以该系数，确定电荷转移和极化的截断距离。默认值为 3.5。
  
* - `VdwShift`
  - `[double]`
  - 以范德华半径之和乘以该系数，确定范德华相互作用的截断距离。默认值为 6.0。
  
* - `PauliShift`
  - `[double]`
  - 以范德华半径之和乘以该系数，确定 Pauli 排斥的截断距离。默认值为 2.0。

* - `DensityThresh`
  - `[double]`
  - 密度和电荷模型的收敛判据。默认值为 1e-3。
  
* - `BondType`
  - `Harmonic` 或 `Morse`
  - 键势函数类型。默认值为 `Harmonic`。
  
* - `PrintLevel`
  - `Low`
  - 输出详细程度。默认值为 `Low`。

* - 
  - `Normal`
  - 
  
* - 
  - `High`
  - 
  
* - `ElecEnGradMinE`
  - `[double]`
  - 多极方法的内部阈值。将其与 `ElecEnGradMinF` 同时设为零，可恢复完整的逐对库仑计算。其他情况下请勿更改。
  
* - `ElecEnGradMinF`
  - `[double]`
  - 多极方法的内部阈值。将其与 `ElecEnGradMinE` 同时设为零，可恢复完整的逐对库仑计算。其他情况下请勿更改。
:::
