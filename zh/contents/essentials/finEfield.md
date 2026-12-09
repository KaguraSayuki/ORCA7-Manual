(sec:essentials.finEfield)=
# 有限电场
```{index} 电场
```

电场可以显著影响分子的电子结构。通常，对分子施加电场后，分子的电子云沿场方向极化。电荷随之在分子内重新分布，进而影响分子波函数。即使极化效应不显著，电场仍会对分子内带负电和带正电的原子施加方向相反的力，从而影响分子的取向和结构。由于静电效应与极化效应共同起作用，电场可用于调控反应性、分子结构和光谱等 {cite}`shaik2018CSR`。此外，根据体系在微弱偶极或四极电场中的能量、偶极矩或四极矩变化，可以通过数值微分求得多种电性质，包括偶极矩、四极矩、偶极–偶极极化率和四极–四极极化率等。使用 [ORCA Compound Scripts Repository](https://github.com/ORCAQuantumChemistry/CompoundScripts/tree/main/Polarizabilities) 中的 Compound 脚本即可方便地完成此类有限差分性质计算。

相关关键词汇总见 {numref}`tab:essentials.finEfield.keywords.block`。

(sec:essentials.finEfield.dipolar)=
## 偶极电场

在 `%scf` 块中使用 `EField` 关键词，可向计算中加入均匀电场，即偶极电场：

```orca
%scf
  EField 0.1, 0.0, 0.0 # x, y, z components (in au) of the electric field
end
```

虽然该关键词位于 `%scf` 块中，所施加的电场也作用于所有其他方法（后 HF 方法、多参考方法、TDDFT 等）。对于支持此功能且已有解析梯度的方法，程序可以计算电场对解析梯度的贡献，但尚不能计算其对解析 Hessian 矩阵的贡献。

:::{warning}
[GFN-xTB](sec:modelchemistries.semiempirical.xtb) 和力场方法均不支持电场功能，涉及 GFN-xTB 或力场的任何方法也不支持，例如 [QM/XTB](sec:multiscalesimulations.qmmm.orca) 和 [QM/MM](sec:multiscalesimulations.qmmm.orca)。将电场与这些方法联用会导致计算中止。
:::

电场采用如下符号约定：若产生电场的正电荷位于 z 轴负向，负电荷位于 z 轴正向，则电场的 z 分量为正。大多数程序采用同一约定，但也有例外 {cite}`shaik2018CSR`，因此将 ORCA 的结果与其他程序比较时需留意符号。

另一个重要因素是电场的规范原点。规范原点是该电场所产生的电势为零的点（严格地说，是无穷多个零电势点中的一个）。选择不同的规范原点不会改变分子感受到的电场，因此不会影响分子的几何结构和波函数，但会改变分子的能量。默认规范原点为笛卡尔坐标系的 (0,0,0) 点。可在 `%scf` 块中通过 `EFieldOrigin` 选择其他规范原点。

```orca
%scf
 EFieldOrigin CenterOfMass      # use center of mass
              CenterOfNucCharge # use center of nuclear charge
              0.0, 0.0, 0.0     # use given X,Y,Z as origin (default: 0,0,0)
                                # in the units chosen for the coordinates (Angstrom/Bohr)
end
```

注意，电场的默认规范原点不同于 ELPROP 模块所用的默认规范原点，后者为质心。若选择质心或核电荷中心作为电场的规范原点，原点将随分子平移，这会对计算产生重要影响。例如，在电场中对带电分子进行 MD 模拟时，采用随动原点的分子不会加速，而将 `EFieldOrigin` 固定在给定坐标时，分子将持续加速。一般而言，`CenterOfMass` 和 `CenterOfNucCharge` 主要适用于用有限差分计算电性质，因为通常希望以质心或核电荷中心作为所得多极矩或极化率张量的规范原点。模拟外电场引起的波函数、几何结构、反应性或光谱等的变化时，固定原点通常更合适，因为实验电场通常施加在实验室参考系中，而非分子的随动参考系中。

(sec:essentials.finEfield.quadrupolar)=
## 四极电场

与偶极电场类似，可在 `%scf` 块中通过 `QField` 关键词加入四极电场：

```orca
%scf
  QField 0.1, 0.0, 0.0, 0.05, 0.0, 0.0 # xx, yy, zz, xy, xz, yz components (in au)
                                       # of the quadrupolar field
end
```

四极电场与[偶极电场](sec:essentials.finEfield.dipolar)使用相同的规范原点。

(sec:essentials.finEfield.combi)=
## 偶极电场与四极电场的叠加

在 `%scf` 块中分别使用 `EField` 和 `QField` 关键词，可以叠加[偶极电场](sec:essentials.finEfield.dipolar)与[四极电场](sec:essentials.finEfield.quadrupolar)，从而模拟逐渐变化的电场。例如，下列输入指定的电场在规范原点（默认为 (0,0,0)）处的强度为 0.01 au，方向沿 z 轴正向；沿该方向每移动 1 Bohr，场强就增加 0.001 au：


```orca
%scf
  EField 0.0, 0.0, 0.01
  QField 0.0, 0.0, 0.001, 0.0, 0.0, 0.0
end
```

再举一例，也可以模拟离子阱：


```orca
%scf
  QField -0.01, -0.01, -0.01, 0.0, 0.0, 0.0
end
```

在上述四极场设置下，粒子所感受到的电场指向规范原点，场强（以 au 计）为粒子距原点的距离（以 Bohr 计）的 0.01 倍。因此，阳离子被束缚在原点附近，而阴离子被推离原点。目前尚不能计算四极场的解析梯度。

:::{admonition} 电场计算注意事项
:class: note

-   对电场而言，1 个原子单位（au）相当大：1 au = 51.4 V/Angstrom。相比之下，蛋白质中的带电残基以及扫描隧道显微镜（STM）针尖产生的电场通常在约 1 V/Angstrom 以内；在典型电解条件下，电极表面产生的电场通常在 0.1 V/Angstrom 以内 {cite}`shaik2018CSR`。若分子不靠近场源，就更难获得强电场。例如，在相距 1 mm 的两块金属板之间施加 100 V 电压，产生的电场仅为 $10^{-5}$ V/Angstrom。因此，若实验中某一强度的均匀电场似乎能促进反应，而计算未发现此效应，应考虑实验所观察到的反应性是否源于电极表面附近的强局域电场（远高于体系的平均场强），或源于电解等其他效应。反过来，若预测某种分子性质在例如 $>$ 0.1 au 的场强下发生变化，则还需考虑实验上能否方便地实现这一场强。

-   电场破坏分子的转动对称性，即转动分子可能会改变其能量。因此，电场中的几何优化不能使用内坐标。进行几何优化时，程序若检测到电场，就会自动切换到笛卡尔坐标。笛卡尔坐标可正确处理分子转动，但通常收敛较慢，往往需要大量迭代。此外，某些几何优化任务（尤其是过渡态优化）目前只能在内坐标下进行，因此尚不能在这类优化中使用电场。

-   类似地，带电分子的能量不具有平移不变性。然而，若只有偶极电场，没有其他破坏平移对称性的作用（四极场、点电荷、壁势），带电分子将在场中持续加速，其位置永远无法收敛。因此，在纯偶极电场中且无壁势时进行几何优化，即使平移可以降低能量，程序也不允许分子整体平移。MD 模拟则默认允许整体平移。若希望禁止整体平移，可在 MD 运行中使用 `CenterCOM` 关键词固定质心（见 {ref}`moldyn:cmd_run`）。

-   在电场中进行[频率计算](sec:structurereactivity.frequencies)时，程序不会从 Hessian 矩阵中投影掉平移和转动贡献（相当于在 `%freq` 中设置 `ProjectTR false`，详见 {ref}`sec:structurereactivity.frequencies`）。因此，平移和转动模式的频率可以非零，也可能与振动模式混合。当电场极弱但不为零时，电场引起的 Hessian 矩阵平移或转动对称性的真实破缺可能小于数值误差造成的破缺。比较弱场和零场下的频率结果时需注意这一点（零场下 `ProjectTR` 默认为 true）。此外，当平移和转动频率超过 `CutOffFreq`（默认为 1 cm$^{-1}$，见 {ref}`sec:structurereactivity.frequencies`）时，程序会按振动模式计算它们的热化学贡献。

-   程序允许将电场与[隐式溶剂化模型](sec:essentials.solvationmodels)联用，但解释结果时须谨慎，因为溶剂介质并不感受到该电场。在溶质和溶剂均受到电场作用的实验条件下，实际结果可能与计算结果有显著差异。若溶剂对电场的响应很重要，应采用显式溶剂化模型。另一种做法是向体系中加入惰性离子（例如 Na$^+$、Cl$^-$），以模拟隐式溶剂中的电场。类似地，隐式溶剂化模型无法描述电场中双电层的形成及其对溶质性质的影响。因此，若双电层很重要，必须进行显式处理离子的 [MD 模拟](sec:moldyn)。

-   电场除对芯哈密顿量有贡献外，还因偶极积分对磁场的导数而在 GIAO 计算中产生额外贡献。对于偶极电场，程序已实现这些 GIAO 贡献，因此可研究电场对 [NMR 屏蔽](sec:spectroscopyproperties.nmr)的影响，以及作为特例的核独立化学屏蔽（[NICS](sec:spectroscopyproperties.nmr.NICS)）所受的影响；后者可用于分析芳香性。目前 GIAO 计算尚不能使用[四极场](sec:essentials.finEfield.quadrupolar)。

:::

(sec:essentials.finEfield.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.26}\Y{0.28}\Y{0.46}
:::
(tab:essentials.finEfield.keywords.block)=
:::{flat-table} `%scf` 块中与有限电场有关的输入关键词及选项。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `EField`
  - `<x, y, z>`
  - 启用[偶极电场](sec:essentials.finEfield.dipolar)，指定 x、y、z 分量（单位为 au）

* - `QField`
  - `<xx, yy, zz, xz, xz, yz>`
  - 启用[四极电场](sec:essentials.finEfield.quadrupolar)，指定 xx、yy、zz、xz、xz、yz 分量（单位为 au）

* - `EFieldOrigin`
  - `CenterOfMass`
  - 将原点设在质心

* -
  - `CenterOfNucCharge`
  - 将原点设在核电荷中心

* -
  - `<X, Y, Z>`
  - 将原点设在坐标 X,Y,Z 处（默认为 0,0,0），单位与输入坐标所用的单位相同（Angstrom/Bohr）
:::
