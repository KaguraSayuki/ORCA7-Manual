(sec:essentials.cpscf)=
# CP-SCF 选项
```{index} CP-SCF
```

许多计算都需要求解耦合微扰自洽场（CP-SCF）方程，例如计算二阶导数性质（振动频率、极化率、NMR 屏蔽、间接自旋–自旋耦合、超精细耦合、g 张量等）或 MP2 弛豫密度时。在后一种情况下，这些方程称为 Z 向量方程。这组线性方程一般写为

$$
\mathbf A \mathbf U^x = \mathbf B^x
$$ (eqn:essentials.cpcsf.lineq)

其中，$\mathbf U^x$ 是微扰 $x$ 对应的解向量。右端（RHS）矩阵 $\mathbf B^x$ 取决于具体微扰，左端（LHS）矩阵 $\mathbf A$ 与微扰无关，其各项包括双电子排斥积分 $\left(ij\vert ab\right)$ 和 $\left(ia\vert jb\right)$。迭代求解时，右端保持不变，左端响应算符反复作用于试探向量。因此，计算并复用这些乘积中的双电子积分贡献可能占据相当大一部分计算开销。

对于不同微扰，右端积分的计算方式也不同。关于 SCF 积分近似、GIAO 磁响应、MP2 梯度及 MP2 响应性质，分别见 {ref}`sec:essentials.ri.rijcosx`、{ref}`sec:spectroscopyproperties.properties.eprnmr`、{ref}`sec:modelchemistries.mp2.rijcosxrigrad` 和 {ref}`sec:modelchemistries.mp2.rimp2.response`。对于 MP2 Z 向量方程，右端的 RIJCOSX Fock 响应项使用 `Z_GridX_RHS` 指定的 COSX 格点计算。此关键词的用法与 `Z_GridX` 不同：它从 SCF 使用的三套格点中选择一套（详见 {ref}`sec:essentials.ri.rijcosx`、{ref}`sec:essentials.ri.rijcosx.grids` 和 {ref}`sec:essentials.numericalintegration`），建议保留默认值 2。

若 SCF 采用 RIJONX 或 RIJK，CP-SCF 通常沿用相应的处理方式。RI-JK 响应计算支持直接积分、常规积分和变换到 MO 基的积分三种途径。它们的相对效率取决于体系大小和响应方程右端项的数目。

若选用 RIJCOSX 近似处理双电子积分，可通过 `Z_GridX` 和 `Z_IntAccX` 分别控制 COSX 积分的角向和径向格点，详见 {ref}`sec:essentials.numericalintegration.gridothers`。类似地，`Z_Grid` 和 `Z_IntAcc` 控制 DFT 交换–相关（XC）泛函的积分格点。

用 CCSD、CCSD(T) 等相关方法计算性质时，构建线性响应方程右端所需的响应积分要用到 CP-SCF 方程的解，因此须选取与响应计算精度一致的 `Z_Tol`。详见 {ref}`sec:modelchemistries.autoci.autociresp`。

:::{note}
默认设置 `Z_COSX_Alg 0` 会自动选择 COSX 响应算法。大多数计算无需手动更改此设置。
:::


```{index} RITrafo CP-SCF, RI4IndexMO CP-SCF, RI3IndexMO CP-SCF
```

(sec:essentials.cpscf.ritrafo)=
## CP-SCF 中变换到 MO 基的 RI 积分

除了用常规积分算法构建 CP-SCF 矩阵–向量乘积中的双电子贡献，ORCA 还可以一次性将 RI 积分变换到分子轨道（MO）基，并在随后的各次迭代及不同右端项的求解中重复使用。对中等规模体系，这种做法往往效率较高，尤其适合需要求解多个微扰的情形。积分变换有初始计算开销，还需要额外的存储空间，因此其优势取决于活性轨道空间和辅助空间的大小，以及响应向量的数目。

有两种表示方式：

- **四指标 MO 积分：** `RITrafo(CPSCF)` 与 `RI4IndexMO(CPSCF)` 同义。该设置选用响应矩阵所需的、经 RI 近似的四指标 MO 积分块。这些积分块一经生成，便可在响应迭代中高效复用。
- **三指标 MO 积分：** `RI3IndexMO` 请求生成变换后的三指标 RI 中间量，保留 RI 的因子分解形式，无需显式存储相应的四指标块。这样可减少四指标积分的存储量，但迭代过程中需要额外的张量缩并。如下文所述，当前输入解析器对限定任务的写法 `RI3IndexMO(CPSCF)` 存在限制。若可以接受对其他响应任务的影响，请使用不带限定后缀的关键词。

`(CPSCF)` 后缀为电性质和磁性质计算中使用 CP-SCF 响应的模块（包括 `%elprop` 和 `%eprnmr`）选择相应的积分表示。不带后缀的关键词 `RITrafo`/`RI4IndexMO` 和 `RI3IndexMO` 作用于所有支持的任务，包括 CIS/TDA、RPA/TD-DFT 和稳定性分析。每个开关都可用 `NO` 前缀关闭，例如 `NoRITrafo(CPSCF)`、`NoRI4IndexMO(CPSCF)` 或 `NoRI3IndexMO(CPSCF)`。四指标和三指标表示由独立开关控制，对于给定任务，通常只应选择其中一种。

计算需要合适的 RI 辅助基组。采用 RI-JK 参考态时，宜选用相应的 `/JK` 基组。CP-SCF 所用的 RI 积分表示与求解器（`Z_Solver` 或特定性质对应的求解器选项）的选择相互独立，也不改变响应方程的定义。它只影响积分贡献的生成与复用方式。全部开关（包括 `(CIS)` 和 `(STAB)` 变体）见 {ref}`sec:essentials.ri.ritrafo`。

例如，电响应计算可按如下方式选择四指标积分：

```orcainput
! RHF RIJK def2-TZVP def2/JK TightSCF RITrafo(CPSCF)

%elprop
  Polar true
end

* xyz 0 1
O  0.000000  0.000000  0.000000
H  0.000000  0.757000  0.586000
H  0.000000 -0.757000  0.586000
*
```

要使用三指标表示，请采用不带后缀的 `RI3IndexMO` 关键词。这也会为 CIS/TDA、RPA/TD-DFT 和稳定性分析启用三指标 MO 积分变换。解析器对限定任务的关键词 `RI3IndexMO(CPSCF)` 存在已知的不一致行为：它会为其中一个响应模块设置四指标标志，而非三指标标志。在解析器修正前，请避免依赖该关键词。上例所用的四指标设置 `RITrafo(CPSCF)` 不受影响。由于响应方程开始迭代求解前就需要完成积分变换和存储，对于规模很大的计算或仅有少数右端项的情形，直接积分方式可能仍更合适。


(sec:essentials.cpscf.keywords)=
## 关键词

(tab:essentials.cpscf.keywords)=
:::{flat-table} `%method` 块中与 CP-SCF 有关的输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `Z_Solver`
  - `Pople`
  - （默认）用 Pople 算法求解方程

* -
  - `DIIS`
  - 使用 DIIS 算法

* -
  - `CG`
  - 使用共轭梯度算法

* -
  - `BHP`
  - 使用 Davidson 型算法

* - `Z_Tol`
  - `1e-3`
  - 残差范数的收敛容差。

* -
  -
  - （默认值）VeryTightOpt 对应 1e-5；取值随设置而变，从 3e-3（LooseSCF）至 3e-6（ExtremeSCF）

* - `Z_NormType`
  - `Euclidean`
  - 用欧几里得范数判断收敛（默认）

* -
  - `Maximum` 或 `AbsMax`
  - 用向量元素绝对值的最大值（无穷范数）判断收敛

* -
  - `Taxicab`
  - 用曼哈顿范数（街区范数）判断收敛

* - `Z_MaxIter`
  - `128`
  - 最大迭代次数

* - `Z_NormalizeVecs`
  - `true`
  - 使用归一化的右端向量求解线性响应方程

* - `Z_MaxDIIS`
  - `12`
  - DIIS 向量的最大数目

* - `Z_Shift`
  - `0.3`
  - DIIS 的能级移位

* - `Z_GridXC`
  - `1`
  - 左端所用的 XC 角向格点

* - `Z_IntAccXC`
  - `3.467`
  - 左端所用的 XC 径向格点精度

* - `Z_GridX`
  - `1`
  - 左端所用的 COSX 角向格点

* - `Z_IntAccX`
  - `3.067`
  - 左端所用的 COSX 径向格点精度

* - `Z_GridX_RHS`
  - `2`
  - MP2 Z 向量方程右端所用的 COSX 格点（见下文）

* - `Z_COSX_Alg`
  - `0`
  - （默认）自动选择最合适的 COSX 算法

* -
  - `1`
  - 改进预筛选，密度数目较少时效率更高

* -
  - `2`
  - 需要更多内存，密度数目较多时效率更高
:::

自 ORCA 6 起，所有电响应性质计算以及 CIS/TD-DFT 梯度和弛豫密度计算均使用同一组设置。为便于使用，`%elprop` 输入块仍保留相应关键词，它们修改的内部变量与 `%method` 中的对应关键词相同。磁响应 CP-SCF 方程的收敛行为有时有所不同，因此磁响应性质的求解器和收敛容差在 `%eprnmr` 中单独设置。

```orca
%elprop
  Solver     # Alias, see: %method Z_Solver
  Tol        # Alias, see: %method Z_Tol
  MaxIter    # Alias, see: %method Z_MaxIter
  MaxDIIS    # Alias, see: %method Z_MaxDIIS
  LevelShift # Alias, see: %method Z_Shift
end

%eprnmr
  Solver     # Solver for magnetic response, see options at: %method Z_Solver
  Tol        # Convergence tolerance for magnetic response
  MaxIter    # Alias, see: %method Z_MaxIter
  MaxDIIS    # Alias, see: %method Z_MaxDIIS
  LevelShift # Alias, see: %method Z_Shift
end
```

