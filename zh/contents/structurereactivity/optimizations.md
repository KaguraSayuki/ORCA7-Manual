```{index} 几何优化, 几何优化; GeoOpt
```

(sec:structurereactivity.optimization)=
# 几何优化

ORCA 可采用拟 Newton 法计算极小点和过渡态结构，支持常用的 BFGS 更新 {cite}`schlegel1987ab,schlegel1995modern,schlegel1998encyclopedia,eckert1997comp,horn1991comp,baker1986comp`，也支持 Powell 或 Bofill 更新。优化可在冗余内坐标（多数情况下推荐）或笛卡尔位移坐标下进行。对于这两类坐标，初始 Hessian 矩阵均可选用对角矩阵、模型 Hessian 矩阵（`Swart`、`Lindh`、`Almloef`、`Schlegel`）、精确 Hessian 矩阵或部分精确 Hessian 矩阵（后两种推荐用于过渡态优化）。采用冗余内坐标时，有多种优化步可选。约束可通过两种方式定义：直接指定键长、键角、二面角、笛卡尔坐标或广义冗余坐标约束；也可先定义若干片段，再对片段内部及片段间的相对位置施加约束。ORCA 优化器还可用作外部优化器，由 ORCA 完成能量和梯度计算。

高效的几何优化需要解析梯度。ORCA 5.0 中，以下方法可提供解析一阶导数：

-   Hartree-Fock（HF）和 DFT（包括 RI、RIJK 和 RIJCOSX 近似）

-   MP2、RI-MP2 和 DLPNO-MP2

-   用于激发态的 TD-DFT

-   CAS-SCF

当解析梯度不可用时，可通过有限位移数值计算一阶导数。这种做法适用于所有方法。

<!-- 几何优化所用的坐标系影响收敛速度，冗余内坐标通常是最佳选择。 -->

某些过渡态（TS）定位方法需要二阶导数矩阵（Hessian 矩阵）。对于 HF、DFT 和 MP2，ORCA 已实现解析二阶导数。此外，ORCA 还提供多种构造过渡态优化所需近似初始 Hessian 矩阵的方法。对于复杂过渡态，将微动弹性带法与过渡态搜索算法结合（NEB-TS、ZOOM-NEB-TS）尤为有用。对于涉及激发态的化学过程，锥形交叉优化器是一项重要功能。此外，ORCA 还支持最低能量交叉点（MECP）优化。

对于非常大的体系，ORCA 提供了高效的 L-BFGS 优化器，它使用 orca_md 模块。也可通过本节末尾介绍的简单关键词调用。

```{index} 几何优化; 基本用法
```

(sec:structurereactivity.optimization.geometry)=
## 基本用法

几何优化模块的用法比较直接。[^1] 下面给出几个典型示例：

```
! BLYP SVP Opt
* int 0 1
    C  0 0 0 0.0000   0.000    0.00
    O  1 0 0 1.2029   0.000    0.00
    H  1 2 0 1.1075 122.016    0.00
    H  1 2 3 1.1075 122.016  180.00
*
```
ORCA 默认采用 [RIJ](../essentials/ri.md)。如不希望使用 RI，可用 `!NoRI` 关键词将其整体关闭。

以下示例优化乙烯的第一激发态：

```
! LIBXC(BLYP) SVP OPT

%tddft
   IRoot 1
end

* xyz 0 1
 C     0.000000     0.000000     0.666723
 C     0.000000     0.000000    -0.666723
 H     0.000000    -0.928802     1.141480
 H    -0.804366    -0.464401    -1.341480
 H     0.000000     0.928802     1.241480
 H     0.804366     0.464401    -1.241480
*
```

```{index} 几何优化; 活性原子
```

(sec:structurereactivity.optimization.activeatoms)=
### 仅优化选定原子

默认优化所有原子。若只需优化部分原子，可在 `%geom` 块中用 `ActiveAtoms` 指定需要弛豫的原子：

```orcainput
! BLYP SVP Opt

%geom
   ActiveAtoms {9:11} end
end

*XYZ 0 1
O     125.579039    162.321955    143.128620
H     125.982719    163.172550    143.462957
H     124.973215    162.637830    142.414716
O     126.792073    164.807080    143.714209
H     126.835315    165.092624    142.773768
H     126.147575    165.416006    144.124886
O     126.710539    165.351346    140.915821
H     125.848133    165.590017    140.516837
H     127.327961    165.853193    140.351369
O     126.445020    162.340461    140.511452
H     126.726524    163.274879    140.540323
H     126.489551    162.091892    141.480564
O     128.862801    160.950711    140.757618
H     127.981852    161.079858    140.343626
H     129.193837    161.864525    140.706226
*
```

在采用 `ActiveAtoms` 的常规几何优化中，只有活性原子参与优化。列表以外的原子通过约束固定在初始笛卡尔位置，其核坐标在整个优化过程中保持不变。

能量和梯度仍针对整个体系计算。优化器使用扩展活性区内的梯度分量，因此即使固定原子不移动，活性原子仍会感受到它们产生的静态场。原子编号和范围的指定方式与其他原子选择相同，例如 `{0 2 5:8}`，也可组合多个条目。

:::{Warning}
对于多尺度模拟和分子动力学，请在 `%qmmm` 块中定义活性区（见 {ref}`sec:multiscalesimulations.qmmm-active`）。
:::

:::{Warning}
如果在 `%geom` 块中定义了 `ActiveAtoms`，又在同一作业中请求频率计算，例如使用 `!Opt Freq` 或 `!Freq`，程序将执行部分 Hessian 振动分析（PHVA）。详见 {ref}`sec:structurereactivity.geomopt.partialhess` {cite}`li2002theor`。这一行为同样适用于纯 QM 计算，并不限于多尺度计算。若需整个体系的频率，请从 `%geom` 中移除 `ActiveAtoms`。
:::

```{index} 几何优化; 优化阈值
```
### 几何优化阈值

几何优化的收敛阈值通常可通过 `%geom` 块控制（见 {ref}`sec:structurereactivity.optimization.keywords`）。为方便使用，ORCA 提供若干简单输入关键词，用于选择成组的合理阈值：`!CrudeOpt`、`!SloppyOpt`、`!LooseOpt`、`!Opt`/`!NormalOpt`（默认）、`!TightOpt` 和 `!VeryTightOpt`。各关键词对应的容差汇总于 {numref}`tab:structurereactivity.optimization.thresholds`。单项关键词及控制优化阈值的其他选项见 {numref}`tab:structurereactivity.optimization.keywords.geom`。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.6}
:::
(tab:structurereactivity.optimization.thresholds)=
:::{flat-table} 各几何优化收敛关键词对应的阈值
:header-rows: 1
:class: longtable
:class: footnotesize

* - 变量
  - 数值
  - 说明

* - {cspan}`2` *Crude* (`!CrudeOpt`/`Convergence crude`)

* - `TolE`
  - 4e-4
  - 允许的最大能量变化（原子单位）
* - `TolMaxG`
  - 1e-2
  - 允许的最大梯度分量（原子单位）
* - `TolRMSG`
  - 5e-3
  - 允许的最大均方根梯度（原子单位）
* - `TolMaxD`
  - 1000
  - 允许的最大位移（原子单位）
* - `TolRMSD`
  - 1000
  - 允许的最大均方根位移（原子单位）
* - `TolESC`
  - 1000
  - 势能面交叉点优化中允许的最大能量差

* - {cspan}`2` *Sloppy* (`!SloppyOpt`/`Convergence sloppy`)

* - `TolE`
  - 8e-5
  - 允许的最大能量变化（原子单位）
* - `TolMaxG`
  - 5e-3
  - 允许的最大梯度分量（原子单位）
* - `TolRMSG`
  - 1e-3
  - 允许的最大均方根梯度（原子单位）
* - `TolMaxD`
  - 3e-2
  - 允许的最大位移（原子单位）
* - `TolRMSD`
  - 2e-2
  - 允许的最大均方根位移（原子单位）
* - `TolESC`
  - 3e-3
  - 势能面交叉点优化中允许的最大能量差

* - {cspan}`2` *Loose* (`!LooseOpt`/`Convergence loose`)

* - `TolE`
  - 3e-5
  - 允许的最大能量变化（原子单位）
* - `TolMaxG`
  - 2e-3
  - 允许的最大梯度分量（原子单位）
* - `TolRMSG`
  - 5e-4
  - 允许的最大均方根梯度（原子单位）
* - `TolMaxD`
  - 1e-2
  - 允许的最大位移（原子单位）
* - `TolRMSD`
  - 7e-3
  - 允许的最大均方根位移（原子单位）
* - `TolESC`
  - 1e-3
  - 势能面交叉点优化中允许的最大能量差

* - {cspan}`2` *Normal* (`!Opt`/`Convergence normal`)

* - `TolE`
  - 5e-6
  - 允许的最大能量变化（原子单位）
* - `TolMaxG`
  - 3e-4
  - 允许的最大梯度分量（原子单位）
* - `TolRMSG`
  - 1e-4
  - 允许的最大均方根梯度（原子单位）
* - `TolMaxD`
  - 4e-3
  - 允许的最大位移（原子单位）
* - `TolRMSD`
  - 2e-3
  - 允许的最大均方根位移（原子单位）
* - `TolESC`
  - 1e-4
  - 势能面交叉点优化中允许的最大能量差

* - {cspan}`2` *Tight* (`!TightOpt`/`Convergence tight`)

* - `TolE`
  - 1e-6
  - 允许的最大能量变化（原子单位）
* - `TolMaxG`
  - 1e-4
  - 允许的最大梯度分量（原子单位）
* - `TolRMSG`
  - 3e-5
  - 允许的最大均方根梯度（原子单位）
* - `TolMaxD`
  - 1e-3
  - 允许的最大位移（原子单位）
* - `TolRMSD`
  - 6e-4
  - 允许的最大均方根位移（原子单位）
* - `TolESC`
  - 2e-5
  - 势能面交叉点优化中允许的最大能量差

* - {cspan}`2` *VeryTight* (`!VeryTightOpt`/`Convergence verytight`)

* - `TolE`
  - 2e-7
  - 允许的最大能量变化（原子单位）
* - `TolMaxG`
  - 3e-5
  - 允许的最大梯度分量（原子单位）
* - `TolRMSG`
  - 8e-6
  - 允许的最大均方根梯度（原子单位）
* - `TolMaxD`
  - 2e-4
  - 允许的最大位移（原子单位）
* - `TolRMSD`
  - 1e-4
  - 允许的最大均方根位移（原子单位）
* - `TolESC`
  - 4e-6
  - 势能面交叉点优化中允许的最大能量差
:::

:::{raw} latex
\endgroup
:::

```{index} 几何优化; 初始 Hessian 矩阵
```
(sec:structurereactivity.optimization.hessian)=
## 极小化的初始 Hessian 矩阵

几何优化的收敛性在很大程度上取决于初始 Hessian 矩阵的质量。最简单的选择是单位矩阵（对于冗余内坐标，键长取 0.5，键角取 0.2，二面角和非正常扭转角取 0.1）。ORCA 还提供 Schlegel、Lindh、Swart 或 Almlöf 提出的简单模型力场，可显著改善收敛性。在冗余内坐标下，通过 `InHess` 选项指定初始 Hessian 矩阵，可取 `unit`、`Almloef`、`Lindh`、`Swart` 或 `Schlegel`，另见 {ref}`sec:structurereactivity.optimization.keywords` 一节的关键词表。从 2.5.30 版开始，这些在内坐标下构建的模型力场也可用于笛卡尔坐标优化。

对于极小化，推荐使用默认的 `Almloef` Hessian 矩阵。`Lindh` 和 `Schlegel` 矩阵的收敛表现与之相近。也可选择参数较少的 `Swart` 模型 Hessian 矩阵，对于弱相互作用体系或不寻常的结构，它有望改善收敛性。当然，最准确的 Hessian 矩阵是精确矩阵。可用 `Read` 读入精确 Hessian 矩阵，也可读入以较低理论水平（或速度更快的方法）计算的矩阵。从 2.5.30 版开始，冗余内坐标也支持此选项。但在极小化中，使用精确矩阵作为初始 Hessian 通常只能稍微加快收敛，而计算初始矩阵本身却要耗费更多时间，因此收益有限。

综上，建议使用简单的模型力场来构造极小化所需的初始 Hessian 矩阵。

```{index} 几何优化; 坐标系
```
(sec:structurereactivity.optimization.coords)=
## 优化所用的坐标系

在 `%geom` 块中，可将 `coordsys` 设为 `cartesian` 或 `redundant` 来选择优化坐标系。默认使用冗余内坐标。如果采用 `redundant` 优化失败，可尝试 `cartesian`。在笛卡尔位移坐标下，如果使用简单的模型力场 Hessian 矩阵，收敛只会稍慢；若以单位矩阵作为初始 Hessian，收敛将非常缓慢。

以下复合作业 `two_step_opt.inp` 先以半经验方法计算 Hessian 矩阵，再用它启动优化：

```orcainput
* int 0 1
C 0 0 0 0 0 0
O 1 0 0 1.3 0 0
H 1 2 0 1.1 110 0
H 1 2 3 1.1 110 180
*

%compound
# Step 1: semiempirical calculation of the Hessian
New_Step
! AM1 NumFreq
Step_End

# Step 2: optimization starting from previous Hessian
New_Step
!B3LYP def2-svp def2/J Opt
%geom
InHess
 Read
InHessName "two_step_opt_Compound_1.hess"
# this file must be either a .hess file from a
# frequency run or, a .opt/.carthess file left over from a
# previous geometry optimization
end
Step_End

End
```

:::{Tip}

-   对于过渡金属配合物，无法使用 MNDO、AM1 或 PM3 的 Hessian 矩阵，可改用 ZINDO/1 或 NDDO/1。对于有机分子，后两者的 Hessian 矩阵质量不及 MNDO、AM1 或 PM3，但仍明显优于常规的单位矩阵初猜。

-   如果半经验方法给出的初始 Hessian 矩阵质量不足，可以采用计算较快的 RI-DFT 作业（例如 `BP def2-sv(p) defgrid1`）。

-   对较大分子进行半经验几何优化时，乃至一般情况下随着分子增大，冗余内坐标空间都可能变得很大，弛豫步耗时可能占总计算时间的相当一部分。
:::

在凝聚态分子体系和折叠分子（如 U 形碳链）中，有些原子在空间上非常接近，沿成键路径却相隔许多个键。此时内坐标优化步的阻尼可能效果不佳，使收敛减慢。为处理这一问题，ORCA 在自动生成内坐标时，会为实空间距离较近、沿成键路径相距较远的原子对添加键坐标。详见 {ref}`sec:structurereactivity.optimization.keywords` 一节关键词表中的 `AddExtraBonds`、`AddExtraBonds_MaxLength` 和 `AddExtraBonds_MaxDist`。

对于采用嵌入模型描述的固体，自动生成的内坐标集可能非常大，使优化程序耗费过多计算时间。此类计算通常在优化过程中固定外围原子、无芯电子的有效芯势（ECP）中心和点电荷的笛卡尔位置，因此不需要与它们有关的大多数内坐标。在 `%geom` 块中指定 `ReduceRedInts true`，就只会为受约束原子生成必要的内坐标。

注意：如果 `redundant` 坐标中的优化步严重失效，且只设置了笛卡尔约束（或未设置约束），ORCA 会自动退回到 `cartesian` 步。将 CARTFALLBACK 设为 FALSE 可关闭此功能。


(sec:structurereactivity.geomopt.redundantinternal)=
### 冗余内坐标

冗余内坐标以伸缩、弯曲、二面角及非正常扭转为基本坐标；当常规弯曲坐标对应的键角接近 180$^{\circ}$ 时，还使用另一类弯曲坐标。该方法保留全套基本内坐标，并将 Hessian 矩阵与梯度变换到这个可能很大的空间中。
非冗余子空间的维数为 3$N_{\mathrm{atoms} }-6(5)$，而冗余内坐标空间的维数可能是它的 2–4 倍。由于对角化或求逆的计算量随维数的三次方增长，相对于非冗余坐标，这部分开销很容易达到 8–64 倍。因此，冗余内坐标会引入大量多余运算。当基本内坐标数超过约 2000 时（这种情况并不少见），这些运算可能相当耗时。对于能量和梯度求值都较便宜的半经验计算，这一耗时问题尤为突出。

其理论基础可简述如下。

设按某种规则构造了 $n_{I}$ 个（冗余的）基本内坐标 $\mathrm{\mathbf{q} }$，并有 $n_{C} =3N_{\mathrm{atoms} }$ 个笛卡尔坐标 $\mathrm{\mathbf{x} }$。B 矩阵定义为：

$$B_{ij} =\frac{\partial q_{i} }{\partial x_{j} }
$$ (eqn:183)

这是一个矩形矩阵。为求内坐标梯度，需要计算 $\mathrm{\mathbf{B} }$ 的“广义逆”。由于基本内坐标集存在冗余，该矩阵秩亏，求逆时必须谨慎。实际计算中先构造 $n_{I} \times n_{I}$ 矩阵 $\mathrm{\mathbf{G} }$：

$$\mathrm{\mathbf{G} } = \mathrm{\mathbf{BB} }^{T}
$$ (eqn:184)

$\mathrm{\mathbf{G} }$ 的广义逆记作 $\mathrm{\mathbf{G} }^{-}$，由 $\mathrm{\mathbf{G} }$ 的本征值和本征向量定义：

$$\mathrm{\mathbf{G} }^{-}=
\begin{pmatrix}
\mathbf{U} \\
\mathbf{R}
\end{pmatrix}^{T}
\begin{pmatrix}
\boldsymbol{\Lambda^{-1}} & \mathbf{0} \\
\mathbf{0} & \mathbf{0}
\end{pmatrix}
\begin{pmatrix}
    \mathbf{U}\\
    \mathbf{R}
\end{pmatrix}
$$ (eqn:185)

其中，$\mathrm{\mathbf{U} }$ 为非零本征值 $\mathrm{\boldsymbol{\Lambda}}$ 对应的本征向量，它们张成非冗余空间；$\mathrm{\mathbf{R} }$ 为基本内坐标空间中冗余子空间的本征向量。如果基本内坐标集选取得当，$\mathrm{\mathbf{G} }$ 应恰有 3$N_{\mathrm{atoms} }-6(5)$ 个非零本征值。利用上述矩阵，即可由已知的笛卡尔梯度计算内坐标梯度：

$$\mathrm{\mathbf{g} }_{q} =\mathrm{\mathbf{G} }^{-} \mathrm{\mathbf{Bg} }_{x}
$$ (eqn:186)

初始 Hessian 矩阵直接在冗余内坐标空间中构建。在几何优化过程中，可以更新该矩阵本身，也可以更新其逆矩阵。

在生成 Newton 步之前，必须确保位移仅发生在内坐标空间的非冗余部分。为此，定义投影算符 ${P}'$：

$$\mathbf{{P}'=GG^{-}=G^{-}G}
$$ (eqn:187)

将其同时作用于梯度和 Hessian 矩阵：

$$\boldsymbol{\tilde{g}_{q} = { P}'g_{q} }
$$ (eqn:188)

$$\boldsymbol{\tilde{H}_{q} = { P}'H_{q} { P}'}+\alpha \left({ \mathbf{1-{P}'} } \right)$$ (eqn:189)

$\tilde{{H} }$ 表达式中的第二项将内坐标空间冗余部分所对应的矩阵元设为很大的值（$\alpha =1000$）。

(sec:structurereactivity.geomopt.modifredint)=
#### 修改冗余内坐标

ORCA 根据给定的初始几何结构自动构建冗余内坐标集。用户可通过输入指令手动添加或移除指定坐标，修改这套默认坐标。有时引入特定的冗余坐标会有所帮助，甚至是必要的。例如，显式添加关键的键长坐标可显著加快[过渡态几何优化](#sec:structurereactivity.optimizatiom.transitionstate.coords)；沿指定的广义冗余坐标进行[约束优化](#sec:structurereactivity.geomopt.constrained)或[扫描](#sec:structurereactivity.optimization.relaxedsurfacegic)时，则必须先定义该坐标。

可在 `%geom` 中通过 `modify_internal` 块对内坐标作简单修改。每条坐标定义都用花括号 `{}` 括起。第一个字符指明坐标类型：`B` 表示键长，`A` 表示键角，`D` 表示二面角，`C` 表示笛卡尔坐标的 X、Y、Z 三个分量，也可用 `X`、`Y`、`Z` 单独指定某一分量。接下来按坐标类型给出所涉及的原子编号（从零开始）。通配符 `*` 表示任意原子。最后指定操作，`A` 表示添加，`R` 表示移除。以下是一些典型示例：

```orca
%geom
  modify_internal
      { B 10 0 A }      # add a bond between atoms 10 and 0
      { B 10 * A }      # add all bonds to atom 10
      { B  * * A }      # add all possible bonds
      { A 8 9 10 R }    # remove the angle defined by 8-9-10
      { A 8 9 * R }     # remove all angles defined by 8-9-*
      { A 8 * 9 R }     # remove all angles of the form 8-*-9
      { A * * 9 R }     # remove all angles *-*-9
      { A * * * R }     # remove all angles
      { D 7 8 9 10 R }  # remove dihedral 7-8-9-10
      { D 7 8 9 * R }   # remove all dihedrals 7-8-9-*
      { D 7 8 * * R }   # remove all dihedrals 7-8-*-*
      { D 7 * * * R }   # remove all dihedrals 7-*-*-*
      { C 7 A }         # add X, Y, Z Cartesian coordinates of atom 7
      { X 7 A }         # add X Cartesian of atom 7
      { Y 7 A }         # add Y Cartesian of atom 7
      { Z 7 A }         # add Z Cartesian of atom 7
      { Z * A }         # add Z Cartesian for all atoms
      ...
  end
end
```

:::{important}
  - `modify_internal` 输入最多包含 200 对花括号 `{}`。
  - 冗余内坐标的数量上限为：键长和笛卡尔坐标 20 000 个、键角 40 000 个、二面角 60 000 个。应谨慎使用通配符 `*`，因为它可能生成大量坐标。
  - 将 `*` 与添加操作 `A` 配合使用时，接近线性的键角会自动排除。
  - 采用模型 Hessian 矩阵时，笛卡尔分量由内坐标 Hessian 矩阵反变换得到。因此，移除键长（`B`）、键角（`A`）或二面角（`D`）坐标可能改变赋给笛卡尔分量的模型 Hessian 矩阵元。若移除全部键长、键角及二面角，模型 Hessian 矩阵默认为单位矩阵。
  - 若需自行指定初始 Hessian 矩阵笛卡尔分量的值，可在 `%geom` 块中设置 `DCARTINHESS true`，并将 `DCARTIHESS` 设为所需值。
  - 对冗余内坐标的修改按 `modify_internal` 块中指定的顺序依次执行。
  - 冗余坐标默认在内坐标空间构建，因此无法移除笛卡尔坐标。
:::

:::{warning}
- 修改冗余内坐标属于高级功能。移除必要的坐标可能导致收敛困难；如果矩阵维数降为零，甚至可能导致程序崩溃。
:::

(sec:structurereactivity.geomopt.incgic)=
```{index} 广义内坐标, GIC
```
#### 引入广义内坐标

ORCA 还接受用户定义的广义内坐标（GIC），可将键长、键角、二面角和笛卡尔分量组合成最多含八项的线性组合。这些定义必须写在 `%geom` 内的 `Add_GIC`（添加广义内坐标）块中。每个 GIC 用一对花括号 `{}` 括起，在括号内指定相应的线性组合。

例如，可按下列方式引入 0–4 与 0–5 两个键长之差：

```orca
%geom
  Add_GIC { 1.0 {B 0 4} -1.0 {B 0 5} } end
end
```

在 ORCA 输出的冗余内坐标表末尾可以找到这一坐标。

```orca
    ---------------------------------------------------------------------------
                         Redundant Internal Coordinates
                            (Angstroem and degrees)

        Definition                    Value    dE/dq     Step     New-Value
    ----------------------------------------------------------------------------
...
    18. GC(
        1.0000 B(Cl  4,C   0)
       -1.0000 B(Br  5,C   0)
        )                              -1.01 -0.020964    0.00     -1.01
    ----------------------------------------------------------------------------
```

同理，键角项的格式为 `{A - - - }`，二面角项为 `{D - - - - }`，笛卡尔分量分别为 `{X - }`、`{Y - }` 和 `{Z - }`。

一个 `Add_GIC` 块可定义多个 GIC，同一输入也可包含多个 `Add_GIC` 块。例如，以下输入

```orca
%geom
Add_GIC {1.0 {B 0 4} - 1.0 {B 0 5}}
        {-0.73 {A 0 1 2} + 0.44 {D 4 0 1 5} + 0.33 {X 4}}
end
Add_GIC {0.95 {Y 4} - 0.55 {Z 5}} end
end
```

会生成如下输出：

```orca
    -----------------------------------------------------------------
                    Redundant Internal Coordinates


    -----------------------------------------------------------------
         Definition                    Initial Value    Approx d2E/dq
    -----------------------------------------------------------------
...
     23. GC(
        1.0000 B(Cl  4,C   0)
       -1.0000 B(Br  5,C   0)
           )                            -1.3531         0.331883
     24. GC(
       -0.7300 A(C   0,H   1,H   2)
        0.4400 D(Br  5,H   1,C   0,Cl  4)
        0.3300 C_X(Cl  4)
           )                             0.7802         0.010000
     25. GC(
        0.9500 C_Y(Cl  4)
       -0.5500 C_Z(Br  5)
           )                             0.1772         0.176705
    -----------------------------------------------------------------
```

:::{important}
  - 在 `Add_GIC` 中，线性组合的每个分量都必须显式给出数值系数。**不允许**写成 `{ {B 0 4} - {B 0 5} }`，也不允许使用圆括号写成 `{ 0.5 ({B 0 4} - {B 0 5}) }`。本例应显式写为 `{ 0.5 {B 0 4} - 0.5 {B 0 5} }`。
  - 每个 GIC 定义的线性组合最多包含 8 项。
  - ORCA 不检查 GIC 是否重复，用户须自行确保每个定义唯一。
  - 与冗余内坐标不同，ORCA 对 GIC 的数量没有硬性上限。但 GIC 的各分量会自动纳入冗余内坐标集，因此可用的坐标总数仍受到间接限制。
  - 不允许引入接近线性的键角，因为此时相应内坐标会出现数值问题。
  - GIC 可能与冗余内坐标重复。例如，定义 `Add_GIC { 1.0 {B 0 4} } end` 会使键长 0–4 重复出现。这并非毫无影响：在冗余坐标下，几何优化步会分摊到重复坐标上，因而优化结果可能出现数值差异。
:::

(sec:structurereactivity.geomopt.coordsteps)=
### 坐标更新步

更新坐标最简单的选择是拟 Newton（QN）步：

$$\boldsymbol{\Delta q = -\tilde{H}_{q}^{-1}\tilde{g}_{q} }
$$ (eqn:190)

更精细的选择是有理函数优化（RFO）步，通过对角化增广 Hessian 矩阵得到：

$$\begin{pmatrix}
\mathbf{H}_{q} & \mathbf{g}_{q}\\
\mathbf{g}_{q} & 0
\end{pmatrix}
\begin{pmatrix}
\Delta \mathbf{q} \\
 1
\end{pmatrix}
= v
\begin{pmatrix}
\Delta \mathbf{q} \\
 1
\end{pmatrix}
$$ (eqn:191)

当结构趋近平衡几何结构时，最低本征值 $\nu_{0}$ 趋近于零。这种优化方式还可控制步长：接近收敛时，RFO 步趋近拟 Newton 步；在此之前则采用阻尼步。无论采用哪种方法，$\Delta \mathrm{\mathbf{q} }$ 各分量的绝对值均不得超过 `MaxStep`，步向量的总长度不得超过 `Trust`。对于 RFO，通过在半径为 `Trust` 的超球面上极小化预测能量来满足限制，步向量的方向也因而发生变化。对于拟 Newton 步，则只按比例缩短步向量。

因此，新几何结构为：

$$\mathrm{\mathbf{q} }_{\text{new} } =\mathrm{\mathbf{q} }_{\text{old} } +\Delta \mathrm{\mathbf{q} }
$$ (eqn:192)

新的冗余内坐标集对应哪些笛卡尔坐标？这个问题较为复杂，因为内坐标与笛卡尔坐标之间具有很强的非线性关系，且内坐标步长并非无穷小。因此需用迭代方式更新笛卡尔坐标。先考虑第一步线性近似：

$$\Delta \mathrm{\mathbf{x} }=\mathrm{\mathbf{A} }\Delta \mathrm{\mathbf{q} }
$$ (eqn:193)

其中 $\mathrm{\mathbf{A} }=\mathrm{\mathbf{B} }^{T}\mathrm{\mathbf{G} }^{-}$。由新的笛卡尔坐标 $\mathrm{\mathbf{x} }_{k+1} =\mathrm{\mathbf{x} }_{k} +\Delta \mathrm{\mathbf{x} }$ 可算得一组试探内坐标 $\mathrm{\mathbf{q} }_{k+1}$。
理想情况下，这组内坐标应与 $\mathrm{\mathbf{q} }_{\text{new} }$ 重合，但实际通常存在偏差。因此，可计算下式以修正笛卡尔坐标步：

$$\Delta \Delta \mathrm{\mathbf{q} }=\mathrm{\mathbf{q} }_{\text{new} } -\mathrm{\mathbf{q} }_{k+1}
$$ (eqn:194)

这一差值应趋近于零。由此得到新的笛卡尔位移 $\Delta \mathrm{\mathbf{x}'}=\mathrm{\mathbf{A} }\Delta \Delta \mathrm{\mathbf{q} }$，进而得到一组新的内坐标。重复这一过程，直至笛卡尔坐标不再变化，且输出内坐标与 $\mathrm{\mathbf{q} }_{new}$ 在指定容差内一致（ORCA 对这两项均要求均方根偏差不超过 10$^{-7}$）。

(sec:structurereactivity.geomopt.constrained)=
```{index} 几何优化; 约束优化
```
### 约束优化

要对冗余内坐标施加约束，可用约束投影算符 $C$ 修正上述投影算符 ${P}'$：

$$\mathbf{P}=\mathbf{{P}'-{P}'C}\left({ \mathbf{CPC} }
\right)^{\mathbf{-1} }\mathbf{C{P}'}
$$ (eqn:197)

$C$ 是一个对角矩阵，受约束坐标对应的对角元为 1，其余为 0。用修正后的投影算符对梯度和 Hessian 矩阵作投影：

$$\tilde{{g} }_{q} =Pg_{q}
$$ (eqn:198)

$$\tilde{{H} }_{q} =PH_{q} P+\alpha \left({ 1-P} \right)$$ (eqn:199)

(sec:structurereactivity.optimization.constrained)=
#### 约束优化示例

在一些情况下，约束优化尤其有用。以下示例说明其用法：

```orcainput
! RKS B3LYP/G SV(P) Opt
%geom Constraints
        { B 0 1 1.25 C }
        { A 2 0 3 120.0 C }
        end
      end

* int 0 1
    C  0 0 0 0.0000   0.000    0.00
    O  1 0 0 1.2500   0.000    0.00
    H  1 2 0 1.1075 122.016    0.00
    H  1 2 3 1.1075 122.016  180.00
*
```

```orca
Constraining bond distances        :   { B N1 N2 value C }
Constraining bond angles           :   { A N1 N2 N1 value C }
Constraining dihedral angles       :   { D N1 N2 N3 N4 value C }
Constraining cartesian coordinates :   { C N1 C }
Constraining only X-coordinates    :   { X N1 C }
Constraining only Y-coordinates    :   { Y N1 C }
Constraining only Z-coordinates    :   { Z N1 C }
Constraining GIC defined in ADD_GIC:   { G N1 value C }
```

:::{Note}
-   与常规优化一样，约束优化也可以使用数值梯度（见 {ref}`sec:essentials.numericalgradients.numgrads`）。此时只对未受约束的坐标计算数值梯度；如果结构中有很大一部分被固定，可节省大量计算。

-   约束输入中的“value”可省略。若未给出，程序将该坐标固定为输入结构中的当前值。笛卡尔约束不能指定目标值，始终固定在初始位置。

-   建议选用与初始结构相差不大的目标值。

-   对 GIC 施加约束时，应在 [`Add_GIC`](#sec:structurereactivity.geomopt.incgic) 块中定义该坐标。`N1` 表示从零开始计数的 GIC 编号。

-   GIC 约束中的位置和距离应以 Å 表示，角度应以弧度表示。

-   对键长、键角和二面角，可使用通配符 `*` 对整组坐标施加约束。
:::

```orca
all bond lengths where N1 is involved       : { B N1 * C}
all bond lengths                            : { B * * C}
all bond angles where N2 is the central atom: { A * N2 * C }
all bond angles                             : { A * * * C }
all dihedral angles with central bond N2-N3 : { D * N2 N3 * C }
all dihedral angles                         : { D * * * * C }
```

-   对笛卡尔约束（全部分量或仅 X/Y/Z 分量），可指定原子列表：

```orca
a list of atoms (10 to 17) with Cartesian constraints  : { C 10:17 C}
a list of atoms (0 to 5) with Cartesian Y constraints  : { Y 0:5 C}
```

-   如果只有少数坐标需要优化，可使用 `invertConstraints` 选项：

```orca
%geom Constraints { B 0 1 C } end
      invertConstraints true # only the C-O distance is optimized
                             # does not affect Cartesian coordinates
end
```

-   有时只优化氢原子位置并固定其余分子骨架更为合适：

```orca
%geom optimizehydrogens true end
```

:::{Note}
-   片段优化是一种特殊情况（见下一节）：此时 `optimizehydrogens` 只保证所有氢原子的位置得到弛豫，并不会固定杂原子。

-   在笛卡尔坐标优化中，只允许使用笛卡尔约束。
:::


(sec:structurereactivity.geomopt.constrainedfragment)=
### 片段约束与分子团簇优化

片段约束选项便于对含多个分子的体系施加约束。它与常规优化的差别在于坐标的构建方式。常规优化按以下步骤建立内坐标。

首先，根据与原子类型有关的距离判据，在符合条件的原子对之间建立键。如果体系中存在彼此不相连的片段（例如含有两个或更多独立分子），则在未成键片段之间距离最近的一对原子上额外定义一个键。其他内坐标都以这组键为基础构建。第二步，由直接相邻的键所涉及的原子构建键角。若键角大于 175$^{\circ}$，则构建特殊的线性角坐标。第三步，由直接相邻的键角所涉及的原子构建二面角和非正常扭转角。

启用片段约束后，键集的构建方式有所不同。用户首先定义各片段（定义方法详见[片段指定](#sec:essentials.fragmentation)一节）。

按上述方法分别为每个片段构建完整的片段内键集，构建时不考虑其他片段的原子。使用此选项时，用户还须指定哪些片段彼此相连。片段之间的连接原子可以由用户指定，也可以自动选取。如果指定连接原子 N1 和 N2，就将 N1 与 N2 之间的键作为片段间的连接键。如果未指定，则选择两个片段之间距离最近的一对原子构建连接键。然后沿用前述方法，基于这组新的键构建键角和二面角。

片段约束的具体定义如下。若要约束片段内部结构，则固定所有仅由该片段原子构成的内坐标。若要约束片段 A 和片段 B 之间的连接，则固定同时涉及两片段原子的特定内坐标。对于键长，两个原子须分别属于 A 和 B。对于键角，两个原子属于 A、一个属于 B，或反之。对于二面角，只固定其中两个原子属于 A、另两个属于 B 的坐标。

例如，对于由多个分子组成的体系（如蛋白质活性位点），如果需要施加约束，既可使用前述笛卡尔约束，也可使用 ORCA 的片段约束。定义体系中的片段后，可分别选择优化或固定每个片段的内部结构，还可为选定的片段对固定相对距离和取向。连接片段的原子可由用户指定，也可由程序按最近距离判据自动选择。随后 ORCA 自动选出相应的受约束坐标。下面给出一个实例。

(fig:12)=
```{figure} ../../images/612.*
```

坐标取自晶体结构 \[PDB 编号 2FRJ\]。在气相模型中，只保留蛋白质中对光谱性质起重要作用的一小部分：血红素基团（片段 1）、反应位点附近的关键残基赖氨酸（片段 2）和组氨酸（片段 3）、一个重要的水分子（片段 4）、NO 配体（片段 5），以及与血红素铁配位的一个组氨酸残基的一部分（片段 6）。本次约束优化需要保持血红素基团中杂原子的位置。由于模型中缺少蛋白质主链，必须约束赖氨酸和组氨酸侧链（片段 2 和 3）相对于血红素基团的取向。其余片段（直接与血红素铁结合的片段及水分子）的内部结构和相对于其他片段的位置均充分优化。由于晶体结构未能可靠地确定氢原子位置，血红素基团中的氢原子也要弛豫。

```orcainput
# !! If you want to run this optimization: be aware
# !!  that it will take some time!
! BP86 SV(P) Opt
%geom
    ConstrainFragments { 1 } end # constrain all internal
                                 # coordinates of fragment 1
    ConnectFragments
     {1 2 C 12 28}  # connect the fragments via the atom pair 12/28 and 15/28 and
     {1 3 C 15 28}  #  constrain the internal coordinates connecting
                    #  fragments 1/2 and 1/3
      {1 5 O}
      {1 6 O}
      {2 4 O}
      {3 4 O}
    end
    optimizeHydrogens true  # do not constrain any hydrogen position
  end
* xyz 1 2
Fe(1)     -0.847213     -1.548312     -1.216237 newgto "TZVP" end
 N(5)     -0.712253     -2.291076      0.352054 newgto "TZVP" end
 O(5)     -0.521243     -3.342329      0.855804 newgto "TZVP" end
 N(6)     -0.953604     -0.686422     -3.215231 newgto "TZVP" end
 N(3)     -0.338154     -0.678533      3.030265 newgto "TZVP" end
 N(3)     -0.868050      0.768738      4.605152 newgto "TZVP" end
 N(6)     -1.770675      0.099480     -5.112455 newgto "TZVP" end
 N(1)     -2.216029     -0.133298     -0.614782 newgto "TZVP" end
 N(1)     -2.371465     -2.775999     -1.706931 newgto "TZVP" end
 N(1)      0.489683     -2.865714     -1.944343 newgto "TZVP" end
 N(1)      0.690468     -0.243375     -0.860813 newgto "TZVP" end
 N(2)      1.284320      3.558259      6.254287
 C(2)      5.049207      2.620412      6.377683
 C(2)      3.776069      3.471320      6.499073
 C(2)      2.526618      2.691959      6.084652
 C(3)     -0.599599     -0.564699      6.760567
 C(3)     -0.526122     -0.400630      5.274274
 C(3)     -0.194880     -1.277967      4.253789
 C(3)     -0.746348      0.566081      3.234394
 C(6)      0.292699      0.510431     -6.539061
 C(6)     -0.388964      0.079551     -5.279555
 C(6)      0.092848     -0.416283     -4.078708
 C(6)     -2.067764     -0.368729     -3.863111
 C(1)     -0.663232      1.693332     -0.100834
 C(1)     -4.293109     -1.414165     -0.956846
 C(1)     -1.066190     -4.647587     -2.644424
 C(1)      2.597468     -1.667470     -1.451465
 C(1)     -1.953033      1.169088     -0.235289
 C(1)     -3.187993      1.886468      0.015415
 C(1)     -4.209406      0.988964     -0.187584
 C(1)     -3.589675     -0.259849     -0.590758
 C(1)     -3.721903     -2.580894     -1.476315
 C(1)     -4.480120     -3.742821     -1.900939
 C(1)     -3.573258     -4.645939     -2.395341
 C(1)     -2.264047     -4.035699     -2.263491
 C(1)      0.211734     -4.103525     -2.488426
 C(1)      1.439292     -4.787113     -2.850669
 C(1)      2.470808     -3.954284     -2.499593
 C(1)      1.869913     -2.761303     -1.932055
 C(1)      2.037681     -0.489452     -0.943105
 C(1)      2.779195      0.652885     -0.459645
 C(1)      1.856237      1.597800     -0.084165
 C(1)      0.535175      1.024425     -0.348298
 O(4)     -1.208602      2.657534      6.962748
 H(3)     -0.347830     -1.611062      7.033565
 H(3)     -1.627274     -0.387020      7.166806
 H(3)      0.121698      0.079621      7.324626
 H(3)      0.134234     -2.323398      4.336203
 H(3)     -1.286646      1.590976      5.066768
 H(3)     -0.990234      1.312025      2.466155
 H(4)     -2.043444      3.171674      7.047572
 H(2)      1.364935      4.120133      7.126900
 H(2)      0.354760      3.035674      6.348933
 H(2)      1.194590      4.240746      5.475280
 H(2)      2.545448      2.356268      5.027434
 H(2)      2.371622      1.797317      6.723020
 H(2)      3.874443      4.385720      5.867972
 H(2)      3.657837      3.815973      7.554224
 H(2)      5.217429      2.283681      5.331496
 H(2)      5.001815      1.718797      7.026903
 H(6)     -3.086380     -0.461543     -3.469767
 H(6)     -2.456569      0.406212     -5.813597
 H(6)      1.132150     -0.595619     -3.782287
 H(6)      0.040799      1.559730     -6.816417
 H(6)      0.026444     -0.139572     -7.404408
 H(6)      1.392925      0.454387     -6.407850
 H(1)      2.033677      2.608809      0.310182
 H(1)      3.875944      0.716790     -0.424466
 H(1)      3.695978     -1.736841     -1.485681
 H(1)      3.551716     -4.118236     -2.608239
 H(1)      1.487995     -5.784645     -3.308145
 H(1)     -1.133703     -5.654603     -3.084826
 H(1)     -3.758074     -5.644867     -2.813441
 H(1)     -5.572112     -3.838210     -1.826943
 H(1)     -0.580615      2.741869      0.231737
 H(1)     -3.255623      2.942818      0.312508
 H(1)     -5.292444      1.151326     -0.096157
 H(1)     -5.390011     -1.391441     -0.858996
 H(4)     -1.370815      1.780473      7.384747
 H(2)      5.936602      3.211249      6.686961
*
```


:::{Note}

-   片段间的连接必须使整个体系连通。

-   一个分子可以划分为多个片段。

-   优化所用的初始 Hessian 矩阵由内坐标构建，因此片段之间的连接方式应反映它们实际的相互作用。

-   此选项可与约束、扫描坐标（见[势能面扫描](./optimizations_scans.md)）及 `optimizeHydrogens` 选项配合使用。注意，此处 `optimizeHydrogens` 的含义与常规优化中不同，见 {ref}`sec:structurereactivity.optimization`。

-   此选项与弛豫扫描结合，有助于定位复杂过渡态，见[势能面扫描](./optimizations_scans.md)。

-   由于约束必须手动定义，即使有原子尚未归入片段，程序也不会自行启用[自动分片](#sec:essentials.fragmentation.automatic)。如需启用，可在输入中加入 `%frag` 块。

:::

```{index} 几何优化; 刚体优化
```

(sec:structurereactivity.optimization.rigidbody)=
## 将片段视为刚体的优化

若希望将一个或多个片段视为刚体进行优化，即每个片段只允许质心平动和整体转动，可使用关键词 `!RIGIDBODYOPT`。

它必须与优化标志配合使用，例如 `!OPT RIGIDBODYOPT` 或 `!L-OPT RIGIDBODYOPT`。无论采用哪种方式定义片段，所有已定义的片段都会按刚体处理。

如需更细致地控制优化，可分别为体系中各个已定义的片段指定不同的优化方式，类似于上述片段优化。可用选项包括 `FixFrags`、`RelaxHFrags`、`RelaxFrags` 和 `RigidFrags`，见 {ref}`sec:structurereactivity.optimization.keywords`。

以下是一个较复杂的示例：

```orcainput
! L-Opt # or !COPT or !OPT

*xyzfile 0 1 geometry.xyz

%frag
 Definition
  1 {0:12} end
  2 {13:17} end
  3 {18:38} end
  4 {39:53} end
 end
end

%geom
 RelaxFrags {1} end     # Fragment 1 is fully relaxed
 RigidFrags {2 3 4} end # Fragments 2, 3 and 4 are treated as rigid bodies each.
end
```

:::{Note}
手动定义片段必须在输入坐标之后进行。
:::

:::{important}
-   如果有原子尚未归入任何片段，程序默认启用[自动分片](#sec:essentials.fragmentation.automatic)。用户可显式控制这一行为，详见[片段指定](#sec:essentials.fragmentation)。
-   如果手动指定的片段编号超过片段总数，且启用了[自动分片](#sec:essentials.fragmentation.automatic)，程序会重新编排片段编号，但不会相应更新 `RelaxFrags` 和 `RigidFrags` 的取值。
:::

(sec:structurereactivity.optimization.biaspot)=
```{index} 偏置势
```
## 偏置势

在某些应用中，需要在几何优化过程中加入自定义偏置势。例如，优化分子间复合物时，为使两个组分保持接触，避免其中一个在优化过程中远离另一个，可添加壁势。也可加入键偏置势，引导 DOCKER 将一个结构对接到另一个结构的特定区域。

:::{note}
  这些壁势和偏置势均已与 ORCA 的其他电子结构方法集成，Hessian 矩阵中也计入了它们的贡献。
:::

(sec:structurereactivity.optimization.bondbias)=
### 键偏置势

自 ORCA 6.1 起，可以在任意两个原子之间添加键偏置势。该势采用对称的类 Morse 势，在原子 A 与 B 之间引入一个虚拟键：

$$\begin{aligned}
    V = E_{AB}(1-e^{-\alpha(R_{AB}-R_{min}})^2)\end{aligned}$$

其中，$E_{AB}$ 是从势阱底部到顶部的能量差，$R_{min}$ 为平衡距离，$\alpha$ 为衰减参数。若未指定，程序会自动确定该参数，使势在 $2 \times R_{min}$ 处达到 50% 强度。势的形状如下：

(fig:bias)=
:::{figure} ../../images/geom_bondbias.png
:width: 70%
:::

在原子 0 与 1 之间添加简单偏置势的输入如下：

```orca
%GEOM
  BIAS { B 0 1 } END
END
```

另外最多可指定三个参数：以 $\mathring{A}$ 为单位的 $R_{min}$、以 kcal/mol 为单位的 $E_{AB}$，以及衰减参数 alpha。若三者均未指定，平衡距离默认取两原子范德华半径之和，势阱深度取 25 kcal/mol，$\alpha$ 则按上述方法确定。

例如，若要定义 $R_{min}=1.5~\mathring{A}$、$E_{AB}=100kcal/mol$ 的键偏置势，可使用：

```orca
%GEOM
  BIAS { B 0 1 1.5 100 } END
END
```

对这三个参数中的任意一个使用星号（*），即可采用该参数的默认值。例如，若只想设置势阱深度并保留默认距离，可使用：

```orca
%GEOM
  BIAS { B 0 1 * 100 } END
END
```

也可定义多个偏置势。以下是水分子的几何优化示例，其中每个 O-H 键都施加了一个偏置势：

```orca
! Opt

%geom
 bias
  { B 0 1 1.5 100 }
 end
 bias
  { B 0 2 1.5 100 }
 end
end

%paras
 R     = 0.958
 Alpha = 104.4776
end

* int 0 1
O  0  0  0  0  0       0
H  1  0  0 {R} 0       0
H  1  2  0 {R} {Alpha} 0
*
```

:::{note}
  将 $E_{AB}$ 设为负值会使势反转，得到排斥势。
:::

:::{important}
  ORCA 的 DOCKER 有自己的 `BIAS` 块，所需输入格式与此处不同，详见 {ref}`sec:structurereactivity.docker.bondbias`。
:::

(sec:structurereactivity.optimization.wallbias)=
```{index} 几何优化; 壁势
```
### 壁势

(sec:structurereactivity.optimization.wallbias.smooth)=
```{index} 壁势; 平滑壁势
```
#### 平滑壁势

可通过 `%geom` 块定义多种自定义壁势。用 `WallType` 指定壁势类型，默认为 `WallType Smooth`。

```orca
%geom
  WallType Smooth
end
```

对于这一 `WallType`，椭球形或球形壁势的形式为

$$
  V = \left(\frac{|\mathbf{R} - \mathbf{O}|}{ radius}\right)^{\alpha}
$$ (eqn:structurereactivity.optimization.wallbias.smooth.potsphere)

其中 $\mathbf{O}$ 为原点，$\alpha$ 为壁势指数。

具有六个壁面的长方体盒形势采用以下形式：

$$
  V = e^{5(\mathbf{R}-wall)}.
$$ (eqn:structurereactivity.optimization.wallbias.smooth.potbox)

可通过 `WallExponent` 设置壁势指数 $\alpha$（默认值为 30）。

```orca
%geom
  WallExponent 30
end
```

有两种方法可以定义壁势的空间范围。第一种是以 Å 为单位显式给出势的原点和边界，例如：

```orca
%geom
  EllipsePot  0,0,0,5,3,4           # the last are the a,b and c radii
  SpherePot   0,0,0,5               # the last is the radius
  BoxPot      0,0,0,4,-4,3,-3,6,-6  # maxx, minx, maxy, miny, maxz and minz last
end
```

对球形或椭球形壁势，前三个数值为中心坐标，随后给出球半径或椭球的三个半轴 a、b、c；对于盒形势，则在中心坐标之后给出 x、y、z 各方向的最大值和最小值。

第二种方法只指定一个数值。壁势自动以分子的几何中心为中心，在刚好包住分子的最小球或盒子的基础上向外扩展指定的距离。例如，以下设置

```orca
%geom
  SpherePot 2
  BoxPot    2
end
```

会先以几何中心为中心，构建恰好包住分子的最小壁面，再向外扩展 2 Å。对于球形壁势，也可给出负值，例如

```orca
%geom
  SpherePot -2
end
```

此时球的总半径固定为所给数值的绝对值，本例为 2 Å。

:::{note}
这些设置适用于常规几何优化，也适用于全局优化器（GOAT）、NEB 等。
:::

:::{important} DOCKER 和 SOLVATOR 各有内部算法，根据固定半径或尺寸及体系的几何中心自动构建壁面。
要强制使用单一固定壁面，**唯一**的办法是给出完整的坐标描述，即同时指定中心和尺寸。即便如此，当溶剂分子开始接触预设壁面时，SOLVATOR 仍可能按比例扩大壁面，为新加入的溶剂分子腾出空间。
:::

(sec:structurereactivity.optimization.wallbias.reflective)=
```{index} 壁势; 反射壁势
```
#### 反射壁势

还可定义连续性较弱的反射壁势。在壁面以内，该势不起作用；只有原子移至壁外时才会受到它的作用。

对于各种壁面形状，此势均采用以下形式：

$$
V = k \left(R - O\right)^{\alpha}
$$ (eqn:structurereactivity.optimization.wallbias.reflective.pot)

在 `%geom` 块中通过 `WallType Reflect` 调用：

```orca
%geom
  WallType Reflect
end
```

与其他 `WallType` 一样，可通过 `WallExponent` 设置壁势指数 $\alpha$（默认值为 30）。壁势力常数 $k$ 由 `WallForceK` 控制（默认值为 25 au）。

```orca
%geom
  WallType      Reflect
  WallExponent  30
  WallForceK    25
end
```

:::{note}
壁势力常数 $k$ 仅对反射壁势生效，不影响默认的 `WallType Smooth`。
:::

(sec:structurereactivity.optimization.wallbias.keywords)=
#### 关键词

:::{tabularcolumns} \Y{0.24}\Y{0.24}\Y{0.52}
:::
(tab:sec:structurereactivity.optimization.wallbias.keywords.geomblock)=
:::{flat-table} 定义壁面偏置势的 `%geom` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `WallType`
  - `Smooth`
  - 使用[平滑壁势](sec:structurereactivity.optimization.wallbias.smooth)（默认）。

* -
  - `Reflect`
  - 使用[反射壁势](sec:structurereactivity.optimization.wallbias.reflective)。

* - `WallExponent`
  - `30`
  - 设置壁势指数 $\alpha$（默认值为 30）。

* - `WallForceK`
  - `25`
  - 设置壁势力常数 $k$（默认值为 25）。仅影响 `WallType Reflect`。

* - `EllipsePot`
  - `0,0,0,5,3,4`
  - 设置椭球形壁势的原点（前三个数值）和三个半轴长度（随后三个数值）。

* - `SpherePot`
  - `0,0,0,5`
  - 设置球形壁势的原点（前三个数值）和半径。

* -
  - `2`
  - 仅给出一个值时，先以分子几何中心为中心构造恰好包住分子的最小壁面，再向外扩展指定距离（Å）。若给出负值，则半径固定为该值的绝对值。

* - `BoxPot`
  - `0,0,0,4,-4,3,-3,6,-6`
  - 依次设置原点（前三个数值）和 $x_{max}$、$x_{min}$、$y_{max}$、$y_{min}$、$z_{max}$、$z_{min}$。

* -
  - `2`
  - 仅给出一个值时，先以分子几何中心为中心构造恰好包住分子的最小盒子，再向外扩展指定距离（Å）。若给出负值，则各方向的延伸距离固定为该值的绝对值。
:::

(sec:structurereactivity.optimization.mechanochemistry)=
```{index} 几何优化; 外力
```
## 恒定外力与力化学

在 EFEI 框架下 {cite}`marx:ChemRev2012`，可通过牵拉两个指定的原子对分子施加恒定外力。为此，在 geom 块中使用 POTENTIALS：势类型 C 表示恒力，随后依次给出两个原子的编号（从零开始）和以 nN 为单位的力值。

```orcainput
! def2-svp  OPT
%geom
  POTENTIALS
    { C 2 3 4.0 }
  end
end

 * xyz 0 1
O          0.73020       -0.07940       -0.00000
O         -0.73020        0.07940       -0.00000
H          1.21670        0.75630        0.00000
H         -1.21670       -0.75630        0.00000
 *
```

结果显示在 SCF 过程的输出中，其中总能量已包含外力项。

```orca
----------------
TOTAL SCF ENERGY
----------------

Total Energy       :         -150.89704913 Eh           -4106.11746 eV

Components:
Nuclear Repulsion  :           36.90074715 Eh            1004.12038 eV
External potential :           -0.25613618 Eh              -6.96982 eV
Electronic Energy  :         -187.54166010 Eh           -5103.26802 eV
```

(sec:structurereactivity.optimization.internalcoords)=
## 输出内坐标表示的 Hessian 矩阵

已有 Hessian 矩阵时，可按下例以冗余内坐标表示输出：

```orcainput
! opt
%geom inhess read
      inhessname "h2o.hess"
      PrintInternalHess true
end
*xyz 0 1
  O      0.000000    0.000000    0.000000
  H      0.968700    0.000000    0.000000
  H     -0.233013    0.940258    0.000000
*
```

:::{Note}
-   对于输入文件 `printHess.inp`，内坐标 Hessian 矩阵存储在 `printHess_internal.hess` 中。

-   相应的冗余内坐标列表存储在 `printHess.opt` 中。

-   虽然必须指定 `!Opt` 关键词，但不会实际执行优化。ORCA 在保存内坐标 Hessian 矩阵后即退出。
:::

```{index} 几何优化; 复用模型 Hessian 矩阵
```

(sec:structurereactivity.optimization.modelHess)=
## 使用先前计算的模型 Hessian 矩阵

如果几何优化中断，或因其他原因希望使用先前计算中已经更新的模型 Hessian 矩阵，可在新计算中读入 `basename.opt` 文件、`basename.carthess` 文件或初始 Hessian 矩阵。

```orca
%GEOM
    InHess     READ
    InHessName "basename.carthess"
END
```

```{index} 几何优化; L-BFGS 优化器
```

(sec:structurereactivity.optimization.lbfgs)=
## 使用 L-BFGS 优化器进行几何优化

L-BFGS 优化器在笛卡尔坐标下进行优化。调用方式如下：

```orca
! L-Opt
! MM
%MM
  ORCAFFFILENAME "CHMH.ORCAFF.prms"
END
*pdbfile 0 1 CHMH.pdb
```

该优化器可处理含数十万个原子的体系。对于如此大的体系，应采用 MM 或 QM/MM 方法，以免能量和梯度计算成为瓶颈。

默认的最大迭代次数为 200，可按如下方式增大：

```orca
! L-Opt
%GEOM
  maxIter 500 # default 200
END
*pdbfile 0 1 CHMH.pdb
```

用以下命令可以仅优化氢原子的位置：

```orca
! L-OptH
```

也可用下列命令仅优化其他指定元素的原子：
command:

```orca
! L-OptH
%GEOM
 OptElement F  # optimize fluorine only when L-OptH is invoked.
               # Does not work with optimization in internal coordinates.
END
```

:::{Note}
若要使用先前版本（ORCA 5 和 ORCA 6.0）提供的 `L-Opt` 功能，需指定 `MD-L-Opt` 或 `MD-L-OptH`。
:::

[^1]: 模块用法简单，并不意味着几何优化本身总是容易。有时即使看不出明显困难，收敛情况也可能很差，需要更好的初始结构才能到达驻点。特别棘手的是柔性结构，其中多个单键可自由转动，且存在较软的二面角模式。有时可以先在计算开销较低的理论水平上计算 Hessian 矩阵，再以该矩阵为初猜，在笛卡尔坐标下进行优化。


```{index} 几何优化; ExtOpt, 几何优化; 外部方法
```

(sec:structurereactivity.optimization.externalmethods)=
## 使用外部方法进行优化

ORCA 提供了多种电子结构模型，但无法涵盖所有方法。通过外部程序接口，可将外部程序提供的电子结构方法和模型势与 ORCA 的功能结合使用。例如，可以在 ORCA 框架内使用基于 MNDO 的较新半经验方法（如 PM7）或神经网络势（如 AIMNet2 和 UMA），进行[结构优化](optimizations.md)、用 [NEB-TS](neb.md) 搜索过渡态，或用 [GOAT](goat.md) 采样构象。其他仅依赖能量、梯度和 Hessian 矩阵的计算也受支持。

使用 ORCA 的简单输入关键词 `!ExtOpt` 启用外部程序接口。它实质上替换了各单点能量、梯度或 Hessian 计算所用的电子结构方法。必须同时使用 `!Opt`、`!GOAT` 或 `!Freq` 等关键词来指定具体作业类型。与作业类型相关的其他设置（例如约束）可照常使用。

各程序的输出格式通常不同，因此需要针对各程序编写封装脚本，将它们接入 ORCA 的外部优化接口。

:::{hint}
[官方 GitHub 仓库](https://github.com/faccts/orca-external-tools/)提供了编写封装脚本的 Python 框架，已支持 MOPAC、AIMNet2 和 UMA 等程序和方法。用户也可自行编写封装脚本，扩展 ORCA 可调用的方法。欢迎通过拉取请求向该仓库贡献脚本，与社区共享。
:::

可在 ORCA 输入文件的 `%method` 块中给出封装脚本的完整路径：

```orcainput
! ExtOpt

%method
  ProgExt "/full/path/to/wrapperscript"
  Ext_Params "optional command line arguments"
end
```

也可在 ORCA 可执行文件所在目录中放置名为 `otool_external` 的脚本或指向该脚本的链接，或者将环境变量 `EXTOPTEXE` 设为外部程序的*完整路径*。

无论采用哪种方式，都可通过 `Ext_Params` 将额外的命令行参数作为一个字符串传入。

:::{important}
输入中指定的电子结构信息（泛函、基组、隐式溶剂化等）**不会传给外部程序**。如外部方法需要这些设置，必须在 `Ext_Params` 中指定。
:::

(sec:structurereactivity.optimization.externalmethods.input)=
### 外部脚本的输入格式

启动 ORCA 后，程序会在每一步自动写出输入文件 `basename_EXT.extinp.tmp`，其中包含以下信息：

```orca
basename_EXT.xyz # xyz filename: string, ending in '.xyz'
0 # charge: integer
1 # multiplicity: positive integer
1 # NCores: positive integer
0 # do gradient: 0 or 1
pointcharges.pc # point charge filename: string (optional)
0 # do Hessian: 0 or 1 (optional)
```

从 `#` 起至行末的内容是注释，读取时应忽略。
程序还会在工作目录中写出 `basename_EXT.xyz`。
每一步都请求能量，仅在需要时计算梯度或 Hessian 矩阵。

(sec:structurereactivity.optimization.externalmethods.input.pc)=
#### 点电荷文件
可选的点电荷文件采用以下格式：
```text
<NPointCharges>
<Q> <X> <Y> <Z>
...
```
其中 `<Q>` 为以原子单位表示的电荷值（浮点数），`<X>`、`<Y>` 和 `<Z>` 为以 Å 表示的笛卡尔坐标。若体系含点电荷，所接入的方法必须在能量和梯度计算中计入它们。计算梯度时，接口还必须给出点电荷本身的梯度，详见下文。

(sec:structurereactivity.optimization.externalmethods.execution)=
### 执行外部脚本

随后 ORCA 调用：

```orca
scriptname basename_EXT.extinp.tmp [args]
```

其中 `args` 是通过 ORCA 输入中的 `Ext_Params` 指定的可选命令行参数。这些参数原样传给外部程序。

(sec:structurereactivity.optimization.externalmethods.output)=
### 外部脚本的输出格式

外部脚本启动能量、梯度或 Hessian 计算，最终将结果写入 `basename_EXT.engrad`，其中的 `basename` 与 XYZ 文件相同。该文件必须采用以下格式：

```orca
#
# Number of atoms: must match the XYZ
#
3
#
# The current total energy in Eh
#
-5.504066223730
#
# The current gradient in Eh/bohr: Atom1X, Atom1Y, Atom1Z, Atom2X, etc.
#
-0.000123241583
0.000000000160
-0.000000000160
0.000215247283
-0.000000001861
0.000000001861
-0.000092005700
0.000000001701
-0.000000001701
```
从 `#` 起至行末的注释将被忽略，只有注释的行也会被忽略。

脚本还可将相关输出写入 `STDOUT` 和/或 `STDERR`。`STDOUT` 会显示在 ORCA 的标准输出中，或被重定向至临时文件并在之后删除。这取决于作业类型（例如，`NumFreq` 中各位移结构的输出总会被重定向）和 ORCA 的输出设置：

```orca
%output
  Print[P_EXT_OUT]  1 # (default) print the external program output
end
```

(sec:structurereactivity.optimization.externalmethods.output.pcgrad)=
#### 点电荷梯度
从 ORCA 7 开始，若请求梯度且提供了点电荷文件，脚本还必须生成 `basename_EXT.pcgrad` 文件，给出点电荷本身的梯度，单位为 Eh/bohr。格式如下：
```text
<NPointCharges>
<PC1GradX> <PC1GradY> <PC1GradZ>
...
```

请注意，ORCA 目前不支持在存在点电荷时计算 Hessian 矩阵，因此实际使用中两者互斥。
so the two are mutually exclusive in practice.

(sec:structurereactivity.optimization.externalmethods.output.hess)=
#### Hessian 文件

从 ORCA 7 开始，可通过输入文件请求 Hessian 矩阵。此时脚本还须生成 `basename_EXT.hess`，其最少应包含以下内容：
```orca
$orca_hessian_file

# Raw Cartesian Hessian in atomic units.
$hessian
9
                    0                  1                  2                  3                  4
    0      2.4309659100E-01   7.4547259000E-02  -1.8841559650E-01  -6.0829219500E-02  -1.0430097640E-01
    1      7.4547259000E-02   4.1724966000E-01   1.7138810660E-01  -1.3382120690E-01  -3.6300802930E-01
    2     -1.8841559650E-01   1.7138810660E-01   2.7919598840E-01  -1.9773597200E-02  -1.1150718580E-01
    3     -6.0829219500E-02  -1.3382120690E-01  -1.9773597200E-02   5.3590756900E-02   1.0648762350E-01
    4     -1.0430097640E-01  -3.6300802930E-01  -1.1150718580E-01   1.0648762350E-01   3.7848104580E-01
    5     -2.6203284000E-03  -8.3366926900E-02  -4.5944037800E-02   1.0791008500E-02   1.1841363580E-01
    6     -1.8226737150E-01   5.9273947900E-02   2.0818919380E-01   7.2384626000E-03  -2.1866471000E-03
    7      2.9753717400E-02  -5.4241630700E-02  -5.9880920800E-02   2.7333583400E-02  -1.5473016500E-02
    8      1.9103592490E-01  -8.8021179700E-02  -2.3325195060E-01   8.9825888000E-03  -6.9064499000E-03
                    5                  6                  7                  8
     0     -2.6203284000E-03  -1.8226737150E-01   2.9753717400E-02   1.9103592490E-01
     1     -8.3366926900E-02   5.9273947900E-02  -5.4241630700E-02  -8.8021179700E-02
     2     -4.5944037800E-02   2.0818919380E-01  -5.9880920800E-02  -2.3325195060E-01
     3      1.0791008500E-02   7.2384626000E-03   2.7333583400E-02   8.9825888000E-03
     4      1.1841363580E-01  -2.1866471000E-03  -1.5473016500E-02  -6.9064499000E-03
     5      5.8519839600E-02  -8.1706801000E-03  -3.5046708900E-02  -1.2575801700E-02
     6     -8.1706801000E-03   1.7502890890E-01  -5.7087300800E-02  -2.0001851370E-01
     7     -3.5046708900E-02  -5.7087300800E-02   6.9714647200E-02   9.4927629600E-02
     8     -1.2575801700E-02  -2.0001851370E-01   9.4927629600E-02   2.4582775230E-01

$end
```

该文件由以 `$` 开头的关键词行组成。视关键词而定，后面可能需要按特定格式给出值，随后留一空行。首个关键词必须是 `$orca_hessian_file`，最后一个必须是 `$end`，这两个关键词都不带值。

另一个必需的关键词是 `$hessian`，其后须给出 Hessian 矩阵的维数（$3 N_\text{Atoms}$）。接下来是以原子单位表示、未经变换的笛卡尔 Hessian 矩阵，按完整对称矩阵存储。行和列的顺序均与梯度一致（Atom1X、Atom1Y、Atom1Z、Atom2X 等），行号和列号均从 0 开始，见上例。每行包含一个行号及 5 列矩阵元，最后一个列块可少于 5 列。

注释只允许出现在各节之间，且必须以 `#` 开头。可以包含 `$atoms`、`$vibrational_frequencies`、`$dipole_derivatives`、`$ir_spectrum` 等其他关键词，但 ORCA 会忽略它们，即目前该接口不支持 IR/Raman/VCD 光谱。

```{index} 几何优化; 优化常见问题
```

(sec:structurereactivity.optimization.faq)=
## 优化常见问题

### 预期某反应的势垒很低甚至极低，却找不到过渡态（TS），该怎么办？

对于这种难以定位的过渡态，建议沿关键反应坐标进行非常精细的弛豫扫描（例如键长每步改变 0.01 Å），见[势能面扫描](./optimizations_scans.md)。这样可以在非常平坦的势能面上找到能量最高的点，用于最终的过渡态优化。

### 几何优化时某些原子移到一起甚至重叠，导致优化失败，如何解决？

这通常是因为涉及这些原子的初始分子轨道构造有误或质量不佳。请先检查问题原子上的基组定义，再检查相应的分子轨道。

```{index} 几何优化; 优化关键词
```

(sec:structurereactivity.optimization.notes)=
## 几何优化的一般说明

:::{note}

-   SCF 默认采用 `TightSCF`，以免梯度中积累过多的数值噪声。

-   即使优化没有收敛，ORCA 输出仍可能以 \"\*\*\*\*ORCA TERMINATED NORMALLY\*\*\*\*\" 结束。因此，不能仅凭这一行判断几何优化是否收敛。若优化作业因达到最大迭代次数而终止，程序会输出以下消息：
:::

:::{Warning}
       The optimization did not converge but reached the maximum number of
       optimization cycles. Please check your results very carefully.
:::

成功收敛的作业则会输出以下消息：

```
***********************HURRAY********************
***        THE OPTIMIZATION HAS CONVERGED     ***
*************************************************
```

:::{tip}

-   极少数情况下，冗余内坐标优化会失败。此时可尝试 `COPT`（笛卡尔坐标优化）。这种方式通常更稳定，但可能需要多得多的优化步才能收敛。

-   对于笛卡尔坐标优化，初猜 Hessian 矩阵在内坐标中构建，因此收敛速度应只比内坐标优化略慢。如果确实收敛缓慢，可先计算一个 Hessian 矩阵（也可使用较低的理论水平），再用 `InHess read` 读入，以改善收敛性。

-   过渡态优化初期需要的势能面曲率信息比模型 Hessian 矩阵所能提供的更多。首选解析 Hessian 矩阵，HF、DFT 和 MP2 均可用。对于其他方法（例如 CAS-SCF），需进行数值求值。不过，启动过渡态优化时无需计算完整矩阵。实践中，ORCA 对精确 Hessian 矩阵的近似处理效果良好。视过渡态模式的性质，建议直接结合弛豫扫描结果进行过渡态优化，或采用混合 Hessian 矩阵作为初始矩阵。注意，这些近似矩阵不能替代优化结束时的精确 Hessian 矩阵；后者始终是验证所得结构为极小点还是一阶鞍点的必要依据。
:::

(sec:structurereactivity.optimization.keywords)=
## 几何优化关键词

<!-- 从简单输入形式开始，
以下列出 ORCA 中控制优化选项的关键词：

```orca
%method RunTyp Opt # use geometry optimization.
                   #(equivalent is RunTyp=Geom)
        end

# or simply "! Opt" in the keyword line

# details of the optimization are controlled here
%geom
      MaxIter 50  # max. number of geometry iterations
                  #  (default is 3N (N = number of atoms), at least 50 )
      # coordinate type control
      coordsys redundant     # redundant internal coords (2022)
               cartesian     # Cartesian coordinates
      # fallback option to Cartesian step if internals fail
      cartfallback true
      # transition state (TS) optimization
      TS_search EF      # Switch on TS search, EF means
                        #  "eigenvector following"
                        #  alternatively use "! OptTS"
      TS_Mode {M 0} end # Choose the mode to follow uphill in the
                        #  TS optimization. {M X}: eigenvector of
                        #  the Hessian with X. lowest eigenvalue
                        #  (start counting at zero) (default: X=0)
      # Instead of a mode choose an internal coordinate strongly
      #  involved in the eigenmode followed uphill
      TS_Mode {B 0 1} end      # bond between atoms 0 and 1  or
      TS_Mode {A 2 1 0} end    # angle between atoms 2, 1 and 0  or
      TS_Mode {D 3 2 1 0} end  # dihedral of atoms 3, 2, 1 and 0
      # add or remove internal coordinates from the automatically
      #  generated set of redundant internal coords
      modify_internal
          { B 10 0 A }      # add a bond between atoms 0 and 10
          { A 8 9 10 R }    # remove the angle defined
                            #  by atoms 8, 9 and 10
          { D 7 8 9 10 R }  # remove the dihedral angle defined
          end               #  by atoms 7, 8, 9 and 10
      # constrain internal coordinates:
      Constraints
          { B N1 N2 value C }       # the bond between N1 and N2
          { A N1 N2 N1 value C }    # the angle defined by N1, N2
                                    #  and N3
          { D N1 N2 N3 N4 value C } # the dihedral defined by N1,
                                    #  N2, N3 and N4
          { C N1 C }                # the cartesian position of N1
          { X N1 C }                # the cartesian X-position of N1
          { Y N1 C }                # the cartesian Y-position of N1
          { Z N1 C }                # the cartesian Z-position of N1
          { C N1:N2 C }             # the cartesian positions of N1 through N2
          { X N1:N2 C }             # the cartesian X-positions of N1 through N2
          { Y N1:N2 C }             # the cartesian Y-positions of N1 through N2
          { Z N1:N2 C }             # the cartesian Z-positions of N1 through N2
          { B N1 * C}       # all bonds involving N1
          { B * * C}        # all bonds
          { A * N2 * C }    # all angles with N2 as central atom
          { A * * * C }     # all angles
          { D * N2 N3 * C } # all dihedrals with N2 and N3 as
                            #  central atoms
          { D * * * * C }   # all dihedrals
      end
      # scan an internal coordinate:
      Scan B N1 N2 = value1, value2, N end
        # perform constrained optimizations with varying N1-N2-
        #  distance from value1 up to value2 in N steps;
        #  works as well for angles (use A N1 N2 N3) and for
        #  dihedrals (use D N1 N2 N3 N4)
      Scan B N1 N2 [value1 value2 value3 ... valueN] end
        # perform constrained optimizations with N1-N2-distances
        #  as given in the list;
        #  works as well for angles (use A N1 N2 N3) and for
        #  dihedrals (use D N1 N2 N3 N4)
      # perform a simultaneous multidimensional scan
      # possible for up to 3 different scan parameters. They each must
      # have an identical number of scan steps
      simul_Scan true # default false
      fullScan true   # if !ScanTS is requested, fullScan assures
                      #  that the relaxed surface scan is fully
                      #  carried out before the TS optimization is
                      #  started (Default is false)
      # fragment optimization:
      #  1. all atoms have to belong to a fragment
      #  2. you have to connect the fragments
      ConnectFragments
          {1 2 C}      # constrain the internal coordinates
                       #  connecting fragments 1 and 2
          {1 2 C N1 N2}# constrain the internal coordinates
                       #  connecting fragments 1 and 2, the
                       #  fragments are connected via atoms
                       #  N1 and N2
          {1 3 O}      # optimize the internal coordinates
                       #  connecting fragments 1 and 3
          {1 3 O N1 N2}# optimize the internal coordinates
                       #  connecting fragments 1 and 3, the
                       #  fragments are connected via atoms
                       #  N1 and N2
      end
      #  3. you can constrain the fragment internally
      ConstrainFragments  # constrain all internal coordinates
          { 1 }           #  containing only atoms of fragment 1
      end
      # optimize hydrogens
      optimizeHydrogens true
        # in the context of a normal optimization all internal
        #  coordinates not involving any hydrogens are constrained
        # in the context of a fragment optimization all internal
        #  coordinates involving hydrogens are optimized (also in a
        #  constrained fragment)
      # freeze the hydrogen positions with respect to the
      #  heteroatoms
      freezeHydrogens true
      # invert the defined constraints, i.e. optimize the
      #  constraints and constrain the remaining coordinates
      # this only works for the redundant internal coordinates
      # Cartesian coordinates are not affected by invertConstraints
      invertConstraints true      # step type control
      Step     qn       # quasi-Newton step
               rfo      # Rational function step (Default for !Opt)
               prfo     # partitioned RFO step (Default for !OptTS)
      # Step size control
      MaxStep 0.3 # maximum step length in internal coordi-
                  #  nates. Default is 0.3 au
      Trust -0.3 # Initial trust radius. Default is -0.3 au
                 # Trust <0 - use fixed trust radius
                 #  of size -trust. I.e. -0.3 means fix
                 #  the trust radius at 0.3
                 # Trust >0 - use trust radius update. I.e. 0.3
                 #  means start with trust radius 0.3 and update
                 #  the trust radius after each optimization step
      # Convergence tolerances. Note that the calculation is
      # only converged if all criteria are fulfilled. All
      # values given are default values.
      TolE 5e-6      # Energy change (a.u.)
      TolRMSG  1e-4  # RMS gradient (a.u.)
      TolMaxG  3e-4  # Max. element of gradient (a.u.)
      TolRMSD  2e-3  # RMS displacement (a.u.)
      TolMaxD  4e-3  # Max. displacement (a.u.)
      # keyword for frequently used sets of convergence thresholds
      Convergence normal    # Default
                  loose
                  tight
      ProjectTR false # project translation and rotation
                      # default is false. MUST be false for
                      # redundant internals
  end
```

以下关键词控制 Hessian 矩阵的处理方式
（对过渡态优化尤为重要）：

```orca
# initial Hessian control
      inhess   unit      # unit matrix
               Read      # Hessian in a .hess file (e.g. from
                         #  a previous NumFreq run), this command
                         #  comes with the following:
               InHessName "filename.hess" # filename of
                                          # Hessian input file
                                          # a previous .opt file
                                          # or a previous .carthess file
               # these only for redundants
               Lindh     # Lindh's model Hessian
               Almloef   # Almloef's model Hessian
               Schlegel  # Schlegel's model Hessian
               Swart     # Swart and Bickelhaupt`s model Hessian
               XTB0      # GFN0-xTB Hessian
               XTB1      # GFN1-xTB Hessian
               XTB2      # GFN2-xTB Hessian
               GFNFF     # GFN-FF Hessian
      # additional Hessian control for TS optimization
      Calc_Hess true  # calculate the Hessian numerically at the beginning
      Recalc_Hess  5  # calculate the Hessian at the beginning
                      #  and recalculate it after 5,10,.. cycles
      Hybrid_Hess {0 1 5 6} end # calculates a Hybrid Hessian
                                # exact calculation for
                                # atoms 0, 1, 5 and 6; works also
                                # with Calc_Hess and Recalc_Hess
      NumHess true      # requests use of numerical Hessian
      # modification of the internal Hessian
      Hess_Internal
        {A 3 2 1 D 2.0} # define a diagonal Hessian value of
                        #  2 Eh/Bohr2 for the angle between
                        #  atoms 3 2 1. This can also be done for
                        #  bonds, dihedrals and Cartesian
                        #  coordinates.) The Hessian values of
                        #  multiple coordinates can be modified
        reset 5    # reset the modified internal Hessian values
                   #  after 5 cycles
        # The following is only recommended
        #  after a relaxed surface scan
        #  in this example of the scan coordinate B 1 0;
        #  "basename.004.xyz" contains the optimized structure
        #  of the scan step with highest energy
        {B 1 0 C}
        XYZ1 "scanName.003.xyz" # the xyz-files of the structures
        XYZ2 "ScanName.005.xyz" #  next to the highest energy point
        GBW1 "ScanName.003.gbw" # the gbw-files of the structures
        GBW2 "ScanName.005.xyz" #  next to the highest energy
                                # the gbw-files are optional
       end
      # Hessian update procedure
      Update   Powell
               Bofill  # default for TS optimization
               BFGS    # default for geometry optimization
      # Hessian modification (only for P-RFO step)
      HESS_Modification Shift_Diag # shift the diagonal elements
                                   #  (default)
                        EV_Reverse # reverse the
                                   #  diagonal elements
      # Minimal value of Hessian eigenvalues (only P-RFO step)
      HESS_MinEV 0.0001  # if an absolute Hessian eigenvalue
                         #  is smaller than this value, it is
                         #  set to HESS_MinEV
      # Rebuilding the model Hessian after a number of cycles can
      #  accelerate the convergence of the optimization
      NResetHess 20 # Set the number of geometry steps after which
                    #  a new model Hessian is built (only with BFGS
                    #  update)
      NStepsInResetHess 5  # since previous steps and gradients are
                           #  available, it is possible to include
                           #  information about the PES in the
                           #  newly built Hessian (via a BFGS
                           #  update). This number should be
                           #  smaller than NResetHess
  end
```

对于参数扫描作业，ORCA 提供了一些特殊选项，
可用于加快优化：

```orca
%geom UseSOSCF false # switches the converger to SOSCF
                     # after the first point. SOSCF may
                     # converge better than DIIS if the
                     # starting orbitals are good.
                     # default = false
      ReducePrint true # reduce printout after the first
                       # point default=true
 # the initial guess can be changed after the first
 # point. The default is MORead. The MOs of the pre-
 # vious point will in many cases be a very good guess
 # for the next point. In some cases however, you may
 # want to be more conservative and use a general guess.
 OptGuess   = OneElec  # the one electron matrix
            = Hueckel  # the extended Hueckel guess
            = PAtom;   # the PAtom guess
            = PModel   # the PModel guess
            = MORead   # MOs of the prev. point (default)
 end
``` -->

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:structurereactivity.optimization.keywords.simple)=
:::{flat-table} 几何优化的简单输入关键词
:class: footnotesize
* - 关键词
  - 说明
* - `CrudeOpt`
  - 使用极粗略收敛容差进行优化（参见 {numref}`tab:structurereactivity.optimization.thresholds`）。
* - `SloppyOpt`
  - 使用粗略收敛容差进行优化（参见 {numref}`tab:structurereactivity.optimization.thresholds`）。
* - `LooseOpt`
  - 使用宽松收敛容差进行优化（参见 {numref}`tab:structurereactivity.optimization.thresholds`）。
* - `Opt`
  - 使用默认收敛容差进行优化（别名：`NormalOpt`，参见 {numref}`tab:structurereactivity.optimization.thresholds`）。
* - `TightOpt`
  - 使用严格收敛容差进行优化（参见 {numref}`tab:structurereactivity.optimization.thresholds`）。
* - `VeryTightOpt`
  - 使用非常严格收敛容差进行优化（参见 {numref}`tab:structurereactivity.optimization.thresholds`）。
* - `COpt`
  - 在笛卡尔坐标下优化（可与 `TightOpt` 等配合使用）。
:::
:::{raw} latex
\endgroup
:::

:::{raw} latex
\begingroup
\footnotesize
:::

(tab:structurereactivity.optimization.keywords.method)=
:::{table} 几何优化的 `%method` 块输入关键词及选项
:class: footnotesize
| 关键词 | 选项 / 取值 | 说明 |
|:---------------------------------|:--------------------------|:----------------------------------------------------------------------------|
| `%method` | `RunTyp Opt` | 将作业类型设为几何优化。 |
| | `RunTyp=Geom` | 指定几何优化的另一种写法。 |
:::

:::{raw} latex
\endgroup
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.25}\Y{0.25}\Y{0.5}
:::
(tab:structurereactivity.optimization.keywords.geom)=
:::{flat-table} 几何优化的 `%geom` 块输入关键词及选项
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词
  - 选项 / 取值
  - 说明
* - `MaxIter`
  - `50`
  - 几何迭代的最大次数（默认为 max(3N, 50)）。
* - `coordsys`
  - `redundant`
  - 使用冗余内坐标。
* -
  - `cartesian`
  - 使用笛卡尔坐标。
* - `cartfallback`
  - `true`
  - 内坐标步失败时改用笛卡尔步。

* - `modify_internal`
  - `{B 10 0 A} end`
  - 添加（`A`）原子 `0` 与 `10` 之间的键长（`B`）。可用 `*` 作通配符。
* -
  - `{B 10 0 R} end`
  - 移除（`R`）原子 `0` 与 `10` 之间的键长（`B`）。可用 `*` 作通配符。
* -
  - `{A 8 9 10 A} end`
  - 添加（`A`）原子 `8`-`9`-`10` 的键角（`A`）。可用 `*` 作通配符。
* -
  - `{A 8 9 10 R} end`
  - 移除（`R`）原子 `8`-`9`-`10` 的键角（`A`）。可用 `*` 作通配符。
* -
  - `{D 7 8 9 10 A} end`
  - 添加（`A`）原子 `7`-`8`-`9`-`10` 的二面角（`D`）。可用 `*` 作通配符。
* -
  - `{D 7 8 9 10 R} end`
  - 移除（`R`）原子 `7`-`8`-`9`-`10` 的二面角（`D`）。可用 `*` 作通配符。
* -
  - `{C 7 A} end`
  - 添加（`A`）原子 `7` 的 X、Y、Z 三个笛卡尔坐标（`C`）。可用 `*` 作通配符。
* -
  - `{X 7 A} end`
  - 添加（`A`）原子 `7` 的笛卡尔坐标 `X`，`Y` 和 `Z` 同理。可用 `*` 作通配符。
* - `Add_GIC`
  - `{ w1 {} + w2 {} + ... + w8 {} }`
  - 添加一个广义冗余坐标。
     `w1` 至 `w8` 须显式指定为浮点数。
     每对花括号 `{}` 中须指定键长（`{B - -}`）、键角（`{A - - -}`）、
     二面角（`{D - - -}`）或笛卡尔分量（`{X -}`、`{Y -}` 或 `{Z -}`）。
* - `setcartinhess`
  - `false`
  - 是否指定模型 Hessian 矩阵中笛卡尔分量的对角元。
* - `dcartinhess`
  - `1.0`
  - 模型 Hessian 矩阵中笛卡尔分量的对角元。
* - `Constraints`
  - `{B 1 2 value C} end`
  - 约束原子 1 与 N 之间的键长。
* -
  - `{A 1 2 3 value C} end`
  - 约束原子 1、2、3 构成的键角。
* -
  - `{D 1 2 3 4 value C} end`
  - 约束原子 1–4 构成的二面角。
* -
  - `{C 1 C} end`
  - 固定原子 1 的笛卡尔位置。
* -
  - `{B 1 * C} end`
  - 约束涉及原子 1 的所有键长。
* -
  - `{B * * C} end`
  - 约束所有键长。
* -
  - `{A * 2 * C} end`
  - 约束以原子 2 为中心的所有键角。
* -
  - `{A * * * C} end`
  - 约束所有键角。
* -
  - `{D * 2 3 * C} end`
  - 约束以原子 2 和 3 为中心的所有二面角。
* -
  - `{D * * * * C} end`
  - 约束所有二面角。
* -
  - `{G 0 value C} end`
  - 约束 `Add_GIC` 中定义的 GIC 0。
* - `ReduceRedInts`
  - `true`
  - 生成受约束原子所需的内坐标。
* - `ConnectFragments`
  - `{1 3 O} end`
  - 优化连接片段 1 与 3 的内坐标。
* -
  - `{1 3 O N1 N2} end`
  - 通过原子 N1 和 N2 连接片段 1 与 3。
* - `ConstrainFragments`
  - `{1} end`
  - 约束片段 1 内的所有内坐标。
* - `Frags`
  - `X {0:12}`
  - 定义含原子 0–12 的片段 X。其他原子默认归入片段 1。
* - `AUTOFRAG`
  - `true`
  - 根据拓扑自动选择片段。
* - `FixFrags`
  - `{1}`
  - 冻结指定片段中所有原子的坐标。
* - `RelaxHFrags`
  - `{1}`
  - 弛豫指定片段中的氢原子。指定 !L-OptH 时为默认行为。
* - `RelaxFrags`
  - `{1}`
  - 弛豫指定片段中的所有原子。指定 !L-Opt 时为默认行为。
* - `RigidFrags`
  - `{1}`
  - 将片段视为刚体，允许其位置与取向弛豫。
* - `optimizeHydrogens`
  - `true`
  - 优化涉及氢原子的坐标，约束其余坐标。
* - `freezeHydrogens`
  - `true`
  - 固定氢原子相对于杂原子的位置。
* - `ActiveAtoms`
  - `{0:2} end`
  - 仅优化指定的原子。见 {ref}`sec:structurereactivity.optimization.activeatoms`。
* - `invertConstraints`
  - `true`
  - 反转已定义的约束（仅适用于冗余内坐标）。
* - `Step`
  - `qn`
  - 采用拟 Newton 步。
* -
  - `rfo`
  - 采用有理函数优化步（`!Opt` 的默认设置）。
* -
  - `prfo`
  - 采用分区 RFO 步（`!OptTS` 的默认设置）。
* - `MaxStep`
  - `0.3`
  - 内坐标中的最大步长（默认：0.3 au）。
* - `Trust`
  - `-0.3`
  - 使用 0.3 au 的固定信赖半径（负号表示固定）。
* - `TolE`
  - `5e-6`
  - 能量变化的收敛阈值（a.u.）。
* - `TolRMSG`
  - `1e-4`
  - 均方根梯度的收敛阈值（a.u.）。
* - `TolMaxG`
  - `3e-4`
  - 最大梯度分量的收敛阈值（a.u.）。
* - `TolRMSD`
  - `2e-3`
  - 均方根位移的收敛阈值（a.u.）。
* - `TolMaxD`
  - `4e-3`
  - 最大位移的收敛阈值（a.u.）。
* - `Convergence`
  - `crude`
  - 极粗略的收敛阈值。
* -
  - `sloppy`
  - 粗略的收敛阈值。
* -
  - `loose`
  - 宽松的收敛阈值。
* -
  - `normal`
  - 默认收敛阈值。
* -
  - `tight`
  - 严格的收敛阈值。
* -
  - `verytight`
  - 非常严格的收敛阈值。
* - `ProjectTR`
  - `false`
  - 禁用平动和转动投影（采用内坐标时必须为 false）。
* - `inhess`
  - `unit`
  - 以单位矩阵作为初始 Hessian 矩阵启动优化。
* -
  - `Read`
  - 从外部文件读取 Hessian 矩阵。需要指定 `InHessName`。
* - `InHessName`
  - `"filename.hess"`
  - 包含 Hessian 矩阵的文件（`.hess`、`.opt`、`.carthess`）。
* -
  - `Lindh`
  - 使用 Lindh 模型 Hessian 矩阵（仅适用于冗余坐标）。
* -
  - `Almloef`
  - 使用 Almloef 模型 Hessian 矩阵。
* -
  - `Schlegel`
  - 使用 Schlegel 模型 Hessian 矩阵。
* -
  - `Swart`
  - 使用 Swart 和 Bickelhaupt 的模型 Hessian 矩阵。
* -
  - `XTB0`
  - 使用 GFN0-xTB Hessian 矩阵。
* -
  - `XTB1`
  - 使用 GFN1-xTB Hessian 矩阵。
* -
  - `XTB2`
  - 使用 GFN2-xTB Hessian 矩阵。
* -
  - `GFNFF`
  - 使用 GFN-FF Hessian 矩阵。
* - `Calc_Hess`
  - `true`
  - 在优化开始时计算数值 Hessian 矩阵。
* - `Recalc_Hess`
  - `5`
  - 每 5 个循环重新计算 Hessian 矩阵。
* - `Hybrid_Hess`
  - `{0 1 5 6} end`
  - 对指定原子精确计算 Hessian 矩阵元，其余采用模型值。
* - `NumHess`
  - `true`
  - 请求计算数值 Hessian 矩阵。
* - `Hess_Internal`
  - `{A 3 2 1 D 2.0}`
  - 设置原子 3-2-1 所成键角的 Hessian 矩阵元（Eh/Bohr²）。
* -
  - `reset 5`
  - 5 个循环后重置修改过的 Hessian 矩阵元。
* -
  - `{B 1 0 C}`
  - 弛豫扫描后用于改进 Hessian 矩阵的坐标。
* -
  - `XYZ1` `"scanName.003.xyz"`
  - 扫描最高点前一个点的结构文件。
* -
  - `XYZ2` `"ScanName.005.xyz"`
  - 扫描最高点后一个点的结构文件。
* -
  - `GBW1` `"ScanName.003.gbw"`
  - 扫描最高点前一个点的 GBW 文件（可选）。
* -
  - `GBW2` `"ScanName.005.xyz"`
  - 扫描最高点后一个点的 GBW 文件（可选）。
* - `Update`
  - `Powell`
  - 用 Powell 方法更新 Hessian 矩阵。
* -
  - `Bofill`
  - 采用 Bofill 更新（过渡态优化的默认方法）。
* -
  - `BFGS`
  - 采用 BFGS 更新（几何优化的默认方法）。
* - `HESS_Modification`
  - `Shift_Diag`
  - 平移 Hessian 矩阵对角元（默认）。
* -
  - `EV_Reverse`
  - 反转对角元的符号。
* - `HESS_MinEV`
  - `0.0001`
  - 允许的最小 Hessian 本征值。
* - `NResetHess`
  - `20`
  - 20 步后重建模型 Hessian 矩阵（仅适用于 BFGS）。
* - `NStepsInResetHess`
  - `5`
  - 构造新模型 Hessian 矩阵时所用的先前步数。
* - `UseSOSCF`
  - `false`
  - 第一个几何点之后使用 SOSCF，收敛性可能优于 DIIS。
* - `ReducePrint`
  - `true`
  - 第一个几何点之后减少输出。
* - `OptGuess`
  -
  - 控制初猜，默认为 `MORead`。
* -
  - `OneElec`
  - 使用单电子矩阵初猜。
* -
  - `Hueckel`
  - 使用扩展 Hückel 初猜。
* -
  - `PAtom`
  - 使用 PAtom 初猜。
* -
  - `PModel`
  - 使用 PModel 初猜。
* -
  - `MORead`
  - 使用前一个几何点的分子轨道（默认）。
* - `AddExtraBonds`
  - `true`
  - 为靠近的原子对添加额外的键。
* - `AddExtraBonds_MaxLength`
  - `10`
  - 判定是否添加额外键时，两原子之间沿连接路径允许的最大键数。
* - `AddExtraBonds_MaxDist`
  - `5`
  - 考虑添加额外键的最大距离（Å）。
* - `BIAS`
  - `{B 0 1}`
  - 在原子 1 与 2 之间引入虚拟键以施加类 Morse 势。
* - `ELLIPSEPOT`
  - `0,0,0,5,3,4`
  - 中心为 (0,0,0) 的椭球形势，半轴为 a=5、b=3、c=4。
* - `SPHEREPOT`
  - `0,0,0,5`
  - 中心为 (0,0,0)、半径为 5 的球形势。
* - `BOXPOT`
  - `0,0,0,4,-4,3,-3,6,-6`
  - 盒形势：maxx=4、minx=-4、maxy=3、miny=-3、maxz=6、minz=-6。
* - `OptElement`
  - `N`
  - 仅优化元素为 "N" 的原子（需要 L-OptH，不适用于内坐标）。
:::

:::{raw} latex
\endgroup
:::
