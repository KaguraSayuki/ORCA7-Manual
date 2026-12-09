```{index} 几何优化, 几何优化; GeoOpt
```

(sec:structurereactivity.optimization)=
# 几何优化

ORCA 可采用拟牛顿更新法计算平衡结构（极小点和过渡态），可选用常用的 BFGS 更新{cite}`schlegel1987ab,schlegel1995modern,schlegel1998encyclopedia,eckert1997comp,horn1991comp,baker1986comp`、Powell 更新或 Bofill 更新。优化可在冗余内坐标（多数情况下推荐）或笛卡尔位移坐标中进行。两类坐标均可选用以下初始 Hessian 矩阵：对角矩阵、几种模型 Hessian 矩阵（Swart、Lindh、Almloef、Schlegel）、精确 Hessian 矩阵或部分精确 Hessian 矩阵（后两者均推荐用于过渡态优化）。采用冗余内坐标时，可选择多种优化步类型。用户可通过两种方式定义约束：直接指定键长、键角、二面角或笛卡尔坐标约束，或先定义若干片段，再施加片段内部约束及片段之间的相对约束。ORCA 优化器可用作外部优化器，此时能量和梯度由 ORCA 计算。

高效的几何优化需要解析梯度。ORCA 5.0 中，以下方法可提供解析一阶导数：

-   Hartree-Fock（HF）和 DFT（包括 RI、RIJK 和 RIJCOSX 近似）

-   MP2、RI-MP2 和 DLPNO-MP2

-   用于激发态的 TD-DFT

-   CAS-SCF

当解析梯度不可用时，可通过有限位移数值计算一阶导数。这种做法适用于所有方法。

<!-- The coordinate system chosen for geometry optimization affects the
convergence rate, with redundant internal coordinates being usually the
best choice. -->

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
ORCA 默认使用 [RIJ](../essentialelements/RI.md)。如不需要，可使用 `!NORI` 关键词全面禁用 RI。

以下示例优化乙烯的第一激发态：

```
! BLYP SVP OPT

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


```{index} 几何优化; 优化阈值
```
### 几何优化阈值

几何优化的收敛阈值通常可在 `%geom` 块中设置（见 {ref}`sec:structurereactivity.optimization.keywords`）。为便于选择合适的一组阈值，ORCA 提供了几个简单输入关键词，分别为 `!LooseOpt`、`!OPT`（默认）、`!TightOpt` 和 `!VeryTightOpt`。各关键词对应的容差设置汇总于 {numref}`tab:structurereactivity.optimization.thresholds`。单独设置各项阈值的关键词及其他选项见 {numref}`tab:structurereactivity.optimization.keywords.geom`。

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
  - 取值
  - 说明

* - {cspan}`2` *宽松*（`!LooseOpt`/`Convergence loose`）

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

* - {cspan}`1` *常规*（`!Opt`/`Convergence normal`）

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

* - {cspan}`1` *严格*（`!TightOpt`/`Convergence tight`）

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

* - {cspan}`1` *VeryTight* (`!VeryTightOpt`/`Convergence verytight`)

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
:::

:::{raw} latex
\endgroup
:::

```{index} 几何优化; 初始 Hessian 矩阵
```
(sec:structurereactivity.optimization.hessian)=
## 极小化的初始 Hessian 矩阵

几何优化的收敛性在很大程度上取决于初始 Hessian 矩阵的质量。最简单的做法是取单位矩阵（在冗余内坐标中，键长、键角的对角元分别取 0.5、0.2，二面角和非正常扭转角均取 0.1）。也可使用 Schlegel、Lindh、Swart 或 Almlöf 等人提出的简单模型力场，显著改善收敛性。在冗余内坐标中，可用 `InHess` 选项选择初始 Hessian 矩阵，取值为 `unit`、`Almloef`、`Lindh`、`Swart` 或 `Schlegel`，详见 {ref}`sec:structurereactivity.optimization.keywords` 一节的关键词列表。自 2.5.30 版起，这些在内坐标中构建的模型力场也可用于笛卡尔坐标优化。

对于极小化，推荐使用默认的 `Almloef` Hessian 矩阵。`Lindh` 和 `Schlegel` 矩阵的收敛表现与之相近。也可选择参数较少的 `Swart` 模型 Hessian 矩阵，对于弱相互作用体系或不寻常的结构，它有望改善收敛性。当然，最准确的 Hessian 矩阵是精确矩阵。可用 `Read` 读入精确 Hessian 矩阵，也可读入以较低理论水平（或速度更快的方法）计算的矩阵。从 2.5.30 版开始，冗余内坐标也支持此选项。但在极小化中，使用精确矩阵作为初始 Hessian 通常只能稍微加快收敛，而计算初始矩阵本身却要耗费更多时间，因此收益有限。

综上，建议使用简单的模型力场来构造极小化所需的初始 Hessian 矩阵。

```{index} 几何优化; 坐标系
```
(sec:structurereactivity.optimization.coords)=
## 优化所用的坐标系

优化所用的坐标系由 `%geom` 块中的 `coordsys` 变量指定，可设为 `cartesian` 或 `redundant`。默认采用冗余内坐标系。如果使用 `redundant` 优化失败，可尝试 `cartesian`。此时若在笛卡尔位移坐标中采用简单模型力场的 Hessian 矩阵进行优化，收敛只会略慢。若以单位矩阵作为初始 Hessian 矩阵，收敛则会很慢。

以下复合作业 `two_step_opt.inp` 先以半经验方法计算 Hessian 矩阵，再用它启动优化：

```{literalinclude} ../../orca_working_input/C05S02_122.inp
:language: orca
```

:::{Tip}

-   对于过渡金属配合物，无法使用 MNDO、AM1 或 PM3 的 Hessian 矩阵，可改用 ZINDO/1 或 NDDO/1。对于有机分子，后两者的 Hessian 矩阵质量不及 MNDO、AM1 或 PM3，但仍明显优于常规的单位矩阵初猜。

-   如果半经验方法给出的初始 Hessian 矩阵质量不足，可以采用计算较快的 RI-DFT 作业（例如 `BP def2-sv(p) defgrid1`）。

-   对较大分子进行半经验几何优化时，乃至一般情况下随着分子增大，冗余内坐标空间都可能变得很大，弛豫步耗时可能占总计算时间的相当一部分。
:::

在凝聚态分子体系和折叠分子（如 U 形碳链）中，两个原子在空间上可能十分接近，但沿化学键相隔很远。此时对内坐标优化步施加阻尼的效果可能不佳，导致收敛变慢。ORCA 在自动生成内坐标时，会为实际空间距离近、但沿化学键相隔远的原子对添加键，以处理这一问题。参见 {ref}`sec:structurereactivity.optimization.keywords` 一节关键词列表中的 `AddExtraBonds`、`AddExtraBonds_MaxLength` 和 `AddExtraBonds_MaxDist`。

用嵌入模型描述固体体系时，自动生成的内坐标可能过多，使优化程序耗时过长。这类计算通常在优化时固定外围原子、无芯有效芯势（ECP）和点电荷的笛卡尔坐标，因此与它们相关的大多数内坐标都用不到。在 `%geom` 块中指定 `ReduceRedInts true` 后，对于受约束原子，程序只生成必要的内坐标。

注意：如果 `redundant` 坐标中的优化步严重失效，且只设置了笛卡尔约束（或未设置约束），ORCA 会自动退回到 `cartesian` 步。将 CARTFALLBACK 设为 FALSE 可关闭此功能。


(sec:structurereactivity.geomopt.redundantinternal)=
### 冗余内坐标

内坐标有三类：冗余内坐标、旧版冗余内坐标（redundant_old）和新版冗余内坐标（redundant_new，改进了非键合体系的内坐标）。三者使用相同的“原始”内坐标空间，包括伸缩、弯曲、二面角和非正常扭转。仅第一类在常规弯曲角接近 180$^{\circ}$ 时额外使用一种弯曲坐标。采用冗余内坐标时，会保留全部原始内坐标，并将 Hessian 矩阵和梯度变换到这个可能很大的空间中。根据几何结构的更新方法，每步优化可能需要对 Hessian 矩阵进行对角化或求逆，其维数等于优化变量数。非冗余子空间的维数为 3$N_{\mathrm{atoms} }-6(5)$，而冗余内坐标空间的维数可能是其 2–4 倍。由于对角化或求逆的计算量随维数的三次方增长，计算开销很容易达到非冗余空间的 8–64 倍。因此，使用冗余内坐标会产生许多多余运算。当原始内坐标数超过约 2000 时（这种情况并不少见），这些运算可能相当耗时。在能量和梯度求值开销很小的半经验计算中，这一耗时问题可能尤为突出。

其理论基础可简述如下。

设按某种规则构造了 $n_{I}$ 个（冗余的）原始内坐标 $\mathrm{\mathbf{q} }$，另有 $n_{C}
=3N_{\mathrm{atoms} }$ 个笛卡尔坐标 $\mathrm{\mathbf{x} }$。B 矩阵定义为：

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

其中，$\mathrm{\mathbf{U} }$ 是与非零特征值 $\mathrm{\boldsymbol{\Lambda}}$ 对应的特征向量，张成非冗余空间；$\mathrm{\mathbf{R} }$ 是原始内坐标空间中冗余子空间的特征向量。若原始内坐标选取得当，$\mathrm{\mathbf{G} }$ 恰有 3$N_{\mathrm{atoms} }-6(5)$ 个非零特征值。利用该矩阵，可由已知的笛卡尔梯度直接算出内坐标梯度：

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

$\tilde{{H} }$ 的第二项将内坐标空间冗余部分的矩阵元设为很大的值（$\alpha =1000)$。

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

其中 $\mathrm{\mathbf{A} }=\mathrm{\mathbf{B} }^{T}\mathrm{\mathbf{G} }^{-}$。由新的笛卡尔坐标 $\mathrm{\mathbf{x} }_{k+1} =\mathrm{\mathbf{x} }_{k} +\Delta \mathrm{\mathbf{x} }$ 可算得一组试探内坐标 $\mathrm{\mathbf{q} }_{k+1}$。 理想情况下，这组内坐标应与 $\mathrm{\mathbf{q} }_{\text{new} }$ 重合，但实际通常存在偏差。因此，可计算下式以修正笛卡尔坐标步：

$$\Delta \Delta \mathrm{\mathbf{q} }=\mathrm{\mathbf{q} }_{\text{new} } -\mathrm{\mathbf{q} }_{k+1}
$$ (eqn:194)

该差值应趋近于零。由此得到一组新的笛卡尔坐标 $\Delta
\mathrm{\mathbf{x}'}=\mathrm{\mathbf{A} }\Delta \Delta \mathrm{\mathbf{q} }$，再由其得到一组新的内坐标。重复此过程，直至在给定容差内笛卡尔坐标不再变化，且所得内坐标等于 $\mathrm{\mathbf{q} }_{new}$（ORCA 对这两项均采用 10$^{-7}$ 的均方根偏差容限）。

```{index} 几何优化; 约束优化
```
(sec:structurereactivity.geomopt.constrained)=
### 约束优化

利用约束投影算符 $C$ 修正上述投影算符 ${P}'$，即可对冗余内坐标施加约束：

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

```{literalinclude} ../../orca_working_input/C05S02_123.inp
:language: orca
```

```orca
Constraining bond distances        :   { B N1 N2 value C }
Constraining bond angles           :   { A N1 N2 N1 value C }
Constraining dihedral angles       :   { D N1 N2 N3 N4 value C }
Constraining cartesian coordinates :   { C N1 C }
Constraining only X-coordinates    :   { X N1 C }
Constraining only Y-coordinates    :   { Y N1 C }
Constraining only Z-coordinates    :   { Z N1 C }
```

:::{Note}
-   与常规优化一样，约束优化也可使用数值梯度（见 {ref}`sec:essentialelements.numericalgradients`）。此时只对未受约束的坐标计算数值梯度，因此若结构的大部分受到约束，可显著节省计算量。

-   约束输入中的“value”可省略。若未给出，程序将该坐标固定为输入结构中的当前值。笛卡尔约束不能指定目标值，始终固定在初始位置。

-   建议选用与初始结构相差不大的目标值。

-   也可对整组坐标施加约束：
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
%geom Constraints
        { B 0 1 C }
        end
      invertConstraints true # only the C-O distance is optimized
                             # does not affect Cartesian coordinates
      end
```

-   有时只优化氢原子位置并固定其余分子骨架更为合适：

```orca
%geom optimizehydrogens true
      end
```

:::{Note}
-   片段优化是一种特殊情况（见下一节）：此时 `optimizehydrogens` 只保证所有氢原子的位置得到弛豫，并不会固定杂原子。

-   在笛卡尔坐标优化中，只允许使用笛卡尔约束。
:::


(sec:structurereactivity.geomopt.constrainedfragment)=
### 片段约束与分子团簇优化

片段约束选项便于对含多个分子的体系施加约束。它与常规优化的差别在于坐标的构建方式。常规优化按以下步骤建立内坐标。

首先，根据与原子类型有关的距离判据，在符合条件的原子对之间建立键。如果体系中存在彼此不相连的片段（例如含有两个或更多独立分子），则在未成键片段之间距离最近的一对原子上额外定义一个键。其他内坐标都以这组键为基础构建。第二步，由直接相邻的键所涉及的原子构建键角。若键角大于 175$^{\circ}$，则构建特殊的线性角坐标。第三步，由直接相邻的键角所涉及的原子构建二面角和非正常扭转角。

启用片段约束选项后，键集合的构建方式有所不同。用户需定义若干片段（片段定义详见[片段指定](#sec:essentialelements.fragmentation)一节）。

按上述方法分别为每个片段构建完整的片段内键集，构建时不考虑其他片段的原子。使用此选项时，用户还须指定哪些片段彼此相连。片段之间的连接原子可以由用户指定，也可以自动选取。如果指定连接原子 N1 和 N2，就将 N1 与 N2 之间的键作为片段间的连接键。如果未指定，则选择两个片段之间距离最近的一对原子构建连接键。然后沿用前述方法，基于这组新的键构建键角和二面角。

片段约束的具体定义如下。若要约束片段内部结构，则固定所有仅由该片段原子构成的内坐标。若要约束片段 A 和片段 B 之间的连接，则固定同时涉及两片段原子的特定内坐标。对于键长，两个原子须分别属于 A 和 B。对于键角，两个原子属于 A、一个属于 B，或反之。对于二面角，只固定其中两个原子属于 A、另两个属于 B 的坐标。

例如，对于由多个分子组成的体系（如蛋白质活性位点），如果需要施加约束，既可使用前述笛卡尔约束，也可使用 ORCA 的片段约束。定义体系中的片段后，可分别选择优化或固定每个片段的内部结构，还可为选定的片段对固定相对距离和取向。连接片段的原子可由用户指定，也可由程序按最近距离判据自动选择。随后 ORCA 自动选出相应的受约束坐标。下面给出一个实例。

(fig:12)=
```{figure} ../../images/612.*
```

坐标取自晶体结构 \[PDB 编号 2FRJ\]。在气相模型中，只保留蛋白质中对光谱性质起重要作用的一小部分：血红素基团（片段 1）、反应位点附近的关键残基赖氨酸（片段 2）和组氨酸（片段 3）、一个重要的水分子（片段 4）、NO 配体（片段 5），以及与血红素铁配位的一个组氨酸残基的一部分（片段 6）。本次约束优化需要保持血红素基团中杂原子的位置。由于模型中缺少蛋白质主链，必须约束赖氨酸和组氨酸侧链（片段 2 和 3）相对于血红素基团的取向。其余片段（直接与血红素铁结合的片段及水分子）的内部结构和相对于其他片段的位置均充分优化。由于晶体结构未能可靠地确定氢原子位置，血红素基团中的氢原子也要弛豫。

```{literalinclude} ../../orca_working_input/optimization-fragments.inp
:language: orca
```

:::{Note}

-   片段间的连接必须使整个体系连通。

-   一个分子可以划分为多个片段。

-   优化所用的初始 Hessian 矩阵由内坐标构建，因此片段之间的连接方式应反映它们实际的相互作用。

-   此选项可与约束、扫描坐标（见[势能面扫描](./optimizations_scans.md)）及 `optimizeHydrogens` 选项结合使用（此处该选项的含义与常规优化中不同，但较为直观，见 {ref}`sec:structurereactivity.optimization` 一节）。

-   此选项与弛豫扫描结合，有助于定位复杂过渡态，见[势能面扫描](./optimizations_scans.md)。

-   由于必须手动定义约束，即使有原子尚未分配给任何片段，也不会自动启用[自动片段划分](#sec:essentialelements.fragmentation.inputfile)。可通过添加 `%frag` 块启用此功能。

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
-   若有原子尚未分配给任何片段，默认启用[自动片段划分](#sec:essentialelements.fragmentation.inputfile)。用户可显式控制此行为，详见[片段指定](#sec:essentialelements.fragmentation)。
-   若手动指定的片段编号超过片段总数，且已启用[自动片段划分](#sec:essentialelements.fragmentation.inputfile)，则会重新编号，但 `RelaxFrags` 和 `RigidFrags` 的值不会随之更新。
:::

```{index} 几何优化; 偏置势与壁势
```

(sec:structurereactivity.optimization.biaspot)=
## 添加任意偏置势和壁势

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

还可给出至多三个参数：$R_{min}$（单位为 Å）、$E_{AB}$（单位为 kcal/mol）和 α。若三者均未给出，前两者默认分别取范德华半径之和与 25 kcal/mol，$\alpha$ 按上述方式选取。
 
 例如，要定义一个满足 $R_{min}=1.5 \mathring{A}$ 和 $E_{AB}=100kcal/mol$ 的键，可写为：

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

:::{note}
  将 $E_{AB}$ 设为负值会使势反转，得到排斥势。
:::

:::{important}
  ORCA DOCKER 有自己的 `BIAS` 块，所需输入格式与此处不同，详见 {ref}`sec:DOCKER.bondbias` 一节。
:::

(sec:structurereactivity.optimization.wallbias)=
### 壁偏置势

还可添加三种任意设定的“壁势”：椭球形或球形壁势，其形式为

$$\begin{aligned}
    V = \left(\frac{|\mathbf{R} - \mathbf{O}|}{ radius}\right)^{30}\end{aligned}$$

或由 6 个壁面构成的长方体势，其形式为

$$\begin{aligned}
    V = e^{5(\mathbf{R}-wall) }\end{aligned}$$

这些壁势有两种指定方式。一种是显式定义势的原点及其边界，例如：

```orca
%GEOM 
    ELLIPSEPOT 0,0,0,5,3,4 # the last are the a,b and c radii
END
```

或：

```orca
%GEOM 
    SPHEREPOT 0,0,0,5 # the last is the radius
END
```

或：

```orca
%GEOM 
    BOXPOT 0,0,0,4,-4,3,-3,6,-6 # maxx, minx, maxy, miny, maxz and minz last
END
```

对于球形或椭球形壁势，前三个数是中心坐标，其后给出球半径或椭球的三个半轴长 a、b、c。对于长方体壁势，给出 x、y、z 各方向的最大值和最小值。所有数值均以 Å 为单位。

若只给出一个数，壁势将自动以分子的几何中心为中心，在恰能容纳分子的最小球或长方体的尺寸上加上该数值。例如：

```orca
%GEOM 
    SPHEREPOT 2
END
```

或：

```orca
%GEOM 
    BOXPOT 2
END
```

将以分子的几何中心为中心，构建恰能包围分子的最小壁面，再向外扩展 2 Å。仍以球形壁势为例，给出负数，如

```orca
%GEOM 
    SPHEREPOT -2
END
```

将使球的总半径为该数值的绝对值，单位为 Å。

:::{note} 这项设置既适用于常规几何优化，也适用于
全局优化器（GOAT）、NEB、DOCKER、SOLVATOR 等。
:::

```{index} 几何优化; 外力
```

(sec:structurereactivity.optimization.mechanochemistry)=
## 恒定外力与力化学

在 EFEI 框架下 {cite}`marx:ChemRev2012`，可通过牵拉两个指定的原子对分子施加恒定外力。为此，在 geom 块中使用 POTENTIALS：势类型 C 表示恒力，随后依次给出两个原子的编号（从零开始）和以 nN 为单位的力值。

```{literalinclude} ../../orca_working_input/C05S02_147.inp
:language: orca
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
:language: orca
```

(sec:structurereactivity.optimization.internalcoords)=
## 输出内坐标表示的 Hessian 矩阵

已有 Hessian 矩阵时，可按下例以冗余内坐标表示输出：

```{literalinclude} ../../orca_working_input/C05S02_151.inp
:language: orca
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

该优化器可用于含数十万个原子的体系。为避免能量和梯度计算成为瓶颈，这类大型体系应采用 MM 或 QM/MM 方法。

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

也可用下列命令仅优化其他指定元素的原子： command:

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


```{index} 几何优化; ExtOpt, 几何优化; 外部优化器
```

(sec:structurereactivity.optimization.externaloptimizer)=
## 使用外部方法进行优化

ORCA 提供了多种电子结构模型，但仍无法涵盖所有方法。为此，ORCA 提供了外部程序接口，使其自身功能可与外部程序提供的电子结构方法和模型势配合使用。这样便可在 ORCA 框架内使用最新的基于 MNDO 的半经验方法（如 PM7）或神经网络势（如 AIMNet2 和 UMA），例如[优化结构](optimizations.md)、用 [NEB-TS](neb.md) 搜索过渡态，或用 [GOAT](goat.md) 对构象采样。其他仅依赖能量和梯度的计算也受支持。

通过 ORCA 简单输入关键词 `!ExtOpt` 可启用外部程序接口，其作用实质上是替换单点能量或梯度计算所用的电子结构方法。必须同时使用 `!Opt` 或 `!GOAT` 等关键词来指定具体的计算类型。与该计算类型有关的其他关键词（如约束设置）可照常使用。

由于各程序的输出格式通常不同，需要为各外部程序分别编写封装脚本，以接入 ORCA 的外部优化器接口。可在 ORCA 输入文件的 `%method` 块中指定封装脚本的完整路径：

```text
! ExtOpt

%method
  ProgExt "/full/path/to/wrapperscript"
  Ext_Params "optional command line arguments"
end
```

也可在 ORCA 可执行文件所在目录中放置名为 `otool_external` 的脚本或指向该脚本的链接，或者将环境变量 `EXTOPTEXE` 设为外部程序的*完整路径*。

无论采用哪种方式，都可通过 `Ext_Params` 将额外的命令行参数作为一个字符串传入。

:::{note}
所提供的电子结构信息将全部被忽略。
:::

启动 ORCA 后，程序会在每一步自动写出输入文件 `basename_EXT.extinp.tmp`，其中包含以下信息：

```orca
basename_EXT.xyz # xyz filename: string, ending in '.xyz'
0 # charge: integer
1 # multiplicity: positive integer
1 # NCores: positive integer
0 # do gradient: 0 or 1
pointcharges.pc # point charge filename: string (optional)
```

应忽略从 `#` 到行末的注释。文件 `basename_EXT.xyz` 也会写入工作目录。每次均要求计算能量，梯度仅在需要时计算。

随后 ORCA 调用：

```orca
scriptname basename_EXT.extinp.tmp [args]
```

其中 `args` 是通过 ORCA 输入中的 `Ext_Params` 指定的可选命令行参数。这些参数原样传给外部程序。

外部脚本启动能量计算（需要时也计算梯度），最终将结果写入名为 `basename_EXT.engrad` 的文件，其 `basename` 与 XYZ 文件相同。该文件必须采用以下格式：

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
  Print[P_EXT_GRAD] 1 # (default) print the gradient from the ext. program
end
```

:::{important}
[官方 GitHub 仓库](https://github.com/faccts/orca-external-tools/)提供了一些封装脚本及其用法。除已支持的 MOPAC、AIMNet2 和 UMA 等程序和方法外，也可自行编写封装脚本，扩充 ORCA 可调用的方法。欢迎通过拉取请求向仓库提交脚本，与社区共享。
:::

:::{note}
根据操作系统和运行环境，可能需要对封装脚本作适当修改。
:::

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
       优化已达到最大迭代次数，仍未收敛。请仔细检查结果。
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

<!-- Starting from the the simple input form, here is a list of keywords
for optimization options in ORCA: 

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
      # only converged if all criteria are fullfilled. All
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

Keywords for the control of the Hessian (especially important for the TS
optimization):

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
      #  accelerate the convergene of the optimization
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

As for parameter scan runs ORCA has some special options that may help
to speed up the optimization:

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
            = Pmodel   # the PModel guess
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
* - `Opt`
  - 使用默认收敛容差进行优化（别名：`NormalOpt`，参见 {numref}`tab:structurereactivity.optimization.thresholds`）。
* - `LooseOpt`
  - 采用较宽松的收敛容差进行优化（参见 {numref}`tab:structurereactivity.optimization.thresholds`）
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
| 关键词                  | 选项 / 取值            | 说明                                                                 |
|:---------------------------------|:--------------------------|:----------------------------------------------------------------------------|
| `%method`                        | `RunTyp Opt`              | 将作业类型设为几何优化。                                 |
|                                  | `RunTyp=Geom`             | 指定几何优化的另一种写法。                               |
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
  - `{B 10 0 A}`
  - 添加原子 0 与 10 之间的键。
* -
  - `{A 8 9 10 R}`
  - 移除原子 8、9、10 构成的键角。
* -
  - `{D 7 8 9 10 R}`
  - 移除原子 7、8、9、10 构成的二面角。
* - `Constraints`
  - `{B 1 2 value C}`
  - 约束原子 1 与 N 之间的键长。
* -
  - `{A 1 2 3 value C}`
  - 约束原子 1、2、3 构成的键角。
* -
  - `{D 1 2 3 4 value C}`
  - 约束由原子 1–4 定义的二面角。
* -
  - `{C 1 C}`
  - 固定原子 1 的笛卡尔位置。
* -
  - `{B 1 * C}`
  - 约束涉及原子 1 的所有键长。
* -
  - `{B * * C}`
  - 约束所有键长。
* -
  - `{A * 2 * C}`
  - 约束以原子 2 为中心的所有键角。
* -
  - `{A * * * C}`
  - 约束所有键角。
* -
  - `{D * 2 3 * C}`
  - 约束以原子 2 和 3 为中心的所有二面角。
* -
  - `{D * * * * C}`
  - 约束所有二面角。
* - `ReduceRedInts`
  - `true`
  - 生成受约束原子所需的内坐标。
* - `ConnectFragments`
  - `{1 3 O}`
  - 优化连接片段 1 与 3 的内坐标。
* -
  - `{1 3 O N1 N2}`
  - 通过原子 N1 和 N2 连接片段 1 与 3。
* - `ConstrainFragments`
  - `{1}`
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
  - `normal`
  - 默认收敛阈值。
* -
  - `loose`
  - 较宽松的收敛阈值。
* -
  - `tight`
  - 较严格的收敛阈值。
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
  - 每 5 个迭代周期重新计算 Hessian 矩阵。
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
  - 在 5 个迭代周期后重置 Hessian 矩阵中已修改的值。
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
  - 使用 Powell 方法更新 Hessian 矩阵。
* -
  - `Bofill`
  - 采用 Bofill 更新（过渡态优化的默认方法）。
* -
  - `BFGS`
  - 使用 BFGS 更新（几何优化的默认方法）。
* - `HESS_Modification`
  - `Shift_Diag`
  - 平移 Hessian 矩阵的对角元（默认）。
* -
  - `EV_Reverse`
  - 反转对角元的符号。
* - `HESS_MinEV`
  - `0.0001`
  - 允许的最小 Hessian 本征值。
* - `NResetHess`
  - `20`
  - 在 20 步后重建模型 Hessian 矩阵（仅适用于 BFGS）。
* - `NStepsInResetHess`
  - `5`
  - 构建新的模型 Hessian 矩阵时所用的历史步数。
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
  - 箱形势：maxx=4，minx=–4，maxy=3，miny=–3，maxz=6，minz=–6。
* - `OptElement`
  - `N`
  - 仅优化元素为 "N" 的原子（需要 L-OptH，不适用于内坐标）。
:::

:::{raw} latex
\endgroup
:::