(sec:structurereactivity.mecp)=
# 最低能量交叉点（MECP）
```{index} MECP
```

MECP 优化用于寻找两个不同势能面（PES1 和 PES2）相交处的结构。优化同时满足两个条件：使 PES1 的能量 $E_{1}$ 最小，并使两个势能面的能量差平方 $\left({ E_{1} -E_{2} } \right)^{2}$ 最小。本实现的基本思路遵循 Harvey 等人在 {cite}`harvey1998theor` 中提出的方法。

为此，需构造两个不同的梯度。

用于极小化的第一个梯度为

$$
\mathbf{f}=\frac{\partial }{\partial q}\left({ E_{1} -E_{2} }
\right)^{2}=2\left({ E_{1} -E_{2} } \right)\cdot x_{1}
$$ (eqn:structurereactivity.mecp.gradient.f)

其中，$x_1$ 为梯度差向量，

$$
x_{1} =\left[{ \left({ \frac{\partial E_{1} }{\partial q} } \right)-\left({\frac{\partial E_{2} }{\partial q} } \right)} \right]
$$ (eqn:structurereactivity.mecp.gradient.x1)

在 MECP 附近，该向量与交叉超线正交。

另一个梯度为

$$
\mathbf{g}=\left({ \frac{\partial E_{1} }{\partial q} }
\right)-\frac{x_{1} }{\left|{ x_{1} } \right|}\left[{ \left({ \frac{\partial
E_{1} }{\partial q} } \right)\cdot \frac{x_{1} }{\left|{ x_{1} } \right|} }
\right]
$$ (eqn:structurereactivity.mecp.gradient.g)

该梯度与 $x_1$ 正交。

将两个梯度相加，即得势能面交叉优化的有效梯度

$$
\mathbf{g}_{\mathbf{SC} } =\mathbf{\, g+f}
$$ (eqn:structurereactivity.mecp.gradient.gsc)

交叉超线定义为 PES1 上与 $x_1$ 正交的 $3N-7$ 维子空间。MECP 优化的目标是在此子空间中找到能量最低的点。

MECP 优化可使用以下选项。

```orca
%mecp
   SurfCrossOpt true  # switches on the MECP optimization
                      #  alternatively use: ! SurfCrossOpt
   SurfCrossNumFreq true # switches on the MECP effective Hessian
                         #  calculation
                         #  alternatively use: ! SurfCrossNumFreq
 # separate MO input for the second spin state (PES2)
   moinp "Myfile.gbw"# MO input for PES2
 # information on the electronic structure of PES 2
   Mult 3            # multiplicity of PES2
   brokenSym 1,1     # broken symmetry for PES2
 # CASSCF options for PES2 (also see the CASSCF chapter)
   casscf_nel 6       # number of active space electrons
   casscf_norb 6      # number of active orbitals
   casscf_mult 1,3    # multiplicities singlet and triplet
   casscf_nroots 4,2  # four singlets, two triplets
   casscf_bweight 2,1 # singlets and triplets weighted 2:1
   casscf_weights[0] = 0.5,0.2,0.2,0.2 # singlet weights
   casscf_weights[1] = 0.7,0.3         # triplet weights
end
```

(sec:structurereactivity.mecp.hessian)=
## 有效 Hessian 矩阵与简正模式

对于沿交叉超线的运动，我们计算简正模式和力常数的方法与 Harvey 等人提出的方法有所不同。这里无法进行标准频率分析，但可采用类似的步骤。

考虑沿交叉超线的位移（与 $x_1$ 正交），将两个势能面的能量分别在 MECP 附近作二阶 Taylor 展开：

$$
\mathbf{E}_{A} =E_{\mathrm{MECP} } +\frac{1}{2}\Delta
q^{T}H_{\mathrm{eff},A} \Delta q
$$ (eqn:structurereactivity.mecp.hessian.taylor)

:::{tabularcolumns} \Y{0.35}\Y{0.65}
:::
(tab:structurereactivity.mecp.hessian.symbols)=
:::{flat-table} 有效 Hessian 矩阵表达式中的符号
:header-rows: 1
:class: footnotesize

* - 符号
  - 含义

* - $\mathbf{E}_{A}$
  - PES1 上的能量 $E_{1}$ 或 PES2 上的能量 $E_{2}$

* - $H_{\mathrm{eff},A}$
  - PES1 或 PES2 的有效 Hessian 矩阵

* - $\Delta q$
  - 沿交叉超线的位移

:::

将有效 Hessian 矩阵对角化，可得到交叉超线上的简正模式，从而判断 MECP 优化是否收敛到交叉超线的 $3N-7$ 维子空间中的极小点。

计算有效 Hessian 矩阵时，首先分别计算两个势能面的二阶导数矩阵。随后通过投影从各 Hessian 矩阵中消去共 6 个转动和平动自由度，以及梯度差向量 $x_1$ 对应的方向。后一步排除了垂直于交叉超线的运动，因为在该方向上不满足驻点条件。

(sec:structurereactivity.mecp.examples)=
## 示例

下面以 [FeO]$^{+}$ 的四重态与六重态为例，说明 MECP 优化。

```orcainput
! B3LYP TZVP Opt SurfCrossOpt SlowConv

%mecp
   Mult 4
end

* xyz +1 6
Fe 0.000000     0.000000     0.000000
O  0.000000     0.000000     1.670000
*
```

:::{tip}
通常可选用两个自旋态中任一态的极小点结构或过渡态（TS）结构，作为 MECP 优化的初始猜测。若这种做法无效，可尝试通过扫描获得更合适的初始结构。
:::

以下输出给出了 MECP 优化结果。两个势能面在核间距为 1.994 Å 时相交。这个简单体系只有一个自由度，因此也可通过参数扫描定位 MECP。供比较的扫描结果见 {numref}`fig:structurereactivity.mecp.examples.feoscan`。图中可见，交叉点处的 Fe-O 距离约为 2 Å。

对于含两个以上原子的体系，仅靠扫描已不足以定位交叉点，需要进行 MECP 优化。

```orca
***********************HURRAY********************
***        THE OPTIMIZATION HAS CONVERGED     ***
*************************************************

-------------------------------------------------------------------
                   Redundant Internal Coordinates
                   --- Optimized Parameters ---
                   (Angstroem and degrees)
  Definition                   OldVal   dE/dq     Step     FinalVal
   -------------------------------------------------------------------
1. B(O   1,Fe  0)              1.9940 -0.000001  0.0000    1.9940
   -------------------------------------------------------------------

      *******************************************************
      *** FINAL ENERGY EVALUATION AT THE STATIONARY POINT ***
      ***               (AFTER    8 CYCLES)               ***
      *******************************************************

    -------------------------------------   ----------------
    Energy difference between both states       -0.000000004
    -------------------------------------   ----------------
```

(fig:structurereactivity.mecp.examples.feoscan)=
:::{figure} ../../images/614.*
:width: 50%
[FeO]$^+$ 四重态与六重态的参数扫描（B3LYP/SV(P)）。
:::

一个更接近实际、具有多个自由度的例子，是对 CH$_{3}$O $\leftrightarrow$ CH$_{2}$OH 异构化反应路径上的结构进行 MECP 优化。

```orcainput
! B3LYP SV SurfCrossOpt SurfCrossNumFreq

%mecp
   Mult 1
end

*xyz 1 3
 C     0.000000     0.000000     0.000000
 H     0.000000     0.000000     1.300000
 H     1.026719     0.000000    -0.363000
 O    -0.879955     0.000000    -1.088889
 H    -0.119662    -0.866667     0.961546
*
```

:::{note}
要验证 MECP 优化所得的驻点是否为极小点，需使用 `SurfCrossNumFreq` 调用专用于交叉点的频率分析。
:::

(sec:structurereactivity.mecp.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:structurereactivity.mecp.keywords.simple)=
:::{flat-table} MECP 优化的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `SurfCrossOpt`
  - 启用 MECP 优化

* - `SurfCrossNumFreq`
  - 启用 MECP 有效 Hessian 矩阵计算

:::

:::{tabularcolumns} \Y{0.32}\Y{0.22}\Y{0.46}
:::
(tab:structurereactivity.mecp.keywords.block)=
:::{flat-table} MECP 优化的 `%mecp` 输入块关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `SurfCrossOpt`
  - `true`
  - 启用 MECP 优化

* - `SurfCrossNumFreq`
  - `true`
  - 启用 MECP 有效 Hessian 矩阵计算

* - `MoInp`
  - `"Myfile.gbw"`
  - PES2 的分子轨道输入文件

* - `Mult`
  - `<int>`
  - PES2 的自旋多重度

* - `BrokenSym`
  - `<int>,<int>`
  - PES2 的破缺对称性设置

* - `CASSCF_Nel`
  - `<int>`
  - 活性空间电子数

* - `CASSCF_Norb`
  - `<int>`
  - 活性轨道数

* - `CASSCF_Mult`
  - `<int>,<int>,...`
  - 各 CASSCF 态的自旋多重度

* - `CASSCF_Nroots`
  - `<int>,<int>,...`
  - 各自旋多重度对应的根数

* - `CASSCF_Bweight`
  - `<int>,<int>,...`
  - 不同自旋多重度的相对权重

* - `CASSCF_Weights[n]`
  - `<real>,<real>,...`
  - 多重度分块 `n` 中各态的权重

:::
