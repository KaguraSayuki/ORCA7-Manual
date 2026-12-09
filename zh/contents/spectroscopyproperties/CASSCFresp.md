```{index} CASSCF 线性响应性质
```

(sec:spectroscopyproperties.casscfresp)=
# CASSCF 线性响应性质

## 引言
与 SCF 线性响应（见 {ref}`sec:essentials.cpscf`）类似，在 CASSCF 水平上可通过求解耦合微扰 CASSCF（CP-CASSCF）方程，得到波函数参数对微扰的线性响应，从而计算二阶导数性质。线性响应方程为

$$\frac{\partial^2 E}{\partial\boldsymbol\lambda^2} \frac{\partial\boldsymbol\lambda}{\partial\mathbf R} = -\frac{\partial^2 E}{\partial\boldsymbol\lambda \partial\mathbf R}$$ 

其中，$\boldsymbol\lambda$ 为 CASSCF 波函数参数，$\mathbf R$ 为待求响应所对应的微扰 {cite}`Helgaker1986, vahtras1997`。右端（RHS）的性质梯度是依赖于微扰的已知量，而左端（LHS）取决于波函数参数对 $\mathbf R$ 的响应。因此，须利用试探向量 $\mathbf X$ 迭代求解微扰响应。每次迭代均重新构造表示左端的 sigma 向量。对于微扰 $R_i$，线性响应方程可写为

$$\boldsymbol\sigma = \mathbf H \mathbf X^{(R_i)} = -\mathbf G^{(R_i)}$$

其中，$\mathbf H$ 为与微扰无关的 Hessian 矩阵，$\mathbf G$ 为对应于特定微扰的右端矩阵。线性方程收敛后，将响应参数的解向量与电子密度矩阵及自旋密度矩阵缩并，即得 AO 表象中的响应密度矩阵 $\left[\mathbf P^{\alpha \pm \beta}\right]^{(\mathbf R)}$。再将响应密度与适当的 AO 单电子性质积分缩并，即可计算二阶导数性质中的二阶贡献。

ORCA 通过 `orca_casscfresp` 模块求解这些方程。可用的线性方程求解方法包括 Pople 算法、DIIS 外推、默认的 Davidson 算法以及共轭梯度法（详见 {ref}`sec:spectroscopyproperties.casscfresp.solveroptions`）。右端由 `orca_propint` 模块计算的性质积分构造。求解收敛并生成、保存响应密度后，程序调用 `orca_prop` 模块，将适当的密度和响应密度与所需的性质积分（同样来自 `orca_propint`）缩并。由于方法特有的信息已包含在密度中，`orca_prop` 中的响应性质计算可通用于各种方法。


## 技术说明
CASSCF 线性响应以优化后的 CASSCF 波函数为起点，因此输入中必须包含设置适当的 `%casscf` 块（见 [CASSCF](sec:modelchemistries.casscf)）。态特异性（SS-）CASSCF 响应使用态特异性（`NRoots 1`）CASSCF 波函数。若波函数为态平均（SA）波函数，则计算的是参与平均的整个态空间的响应，而非某个特定根的响应。此时应仔细分析输出，建议仅对简并或近简并的态作平均。

默认情况下，程序先从头进行 CASSCF 计算，再求 CASSCF 响应。也可使用此前已收敛的 CASSCF 轨道：指定 `!MOREAD NoIter`，并通过 `%moinp` 提供相应的 `.gbw` 文件。此时 `%casscf` 块的设置须与先前收敛计算中的相应输入块一致，且务必仔细核查轨道！

线性响应方程迭代求解至残差范数达到收敛阈值（`TolR`）。用户可自行设置该值。默认情况下，ORCA 根据前序 CASSCF 计算的轨道梯度和 CI 梯度容差，选择合理范围内最严格的收敛判据。这通常是最合适的设置；进一步收紧阈值时请谨慎。

须在 `%elprop` 和 `%eprnmr` 块中设置所需性质的相应标志（见 [elprop](sec:spectroscopyproperties.elprop.keywords) 和 [eprnmr](sec:spectroscopyproperties.properties.eprnmr) 关键词说明）。CASSCF 支持全部一阶导数性质，但目前只支持部分二阶导数性质。按求解响应所用的微扰分类，可计算的静态性质如下：
* 电场（$\mathbf E$）
    * 偶极–偶极极化率
    * 偶极–四极极化率
* 四极场（$\mathbf Q$）
    * 四极–四极极化率
* 速度（$\mathbf v$）
    * 速度形式的极化率
* 磁场（$\mathbf B$，**不使用** GIAO）
    * EPR g 张量
    * NMR 化学屏蔽
* 核磁矩（$\mathbf{I}^{(A)}$）
    * EPR A 矩阵（Aorb 贡献）

当前实现计算磁性质时不使用规范原子轨道（GIAO）。因此，必须在 `%eprnmr` 块中指定适当的规范原点！对于 EPR g 张量，建议使用大基组并选择具有化学意义的规范原点。一般而言，应谨慎对待未使用 GIAO 得到的 NMR 化学屏蔽结果。


## 基本用法
以下概述 CASSCF 性质计算所需的输入块：
```orca
! def2-TZVP AutoAux    # (or other appropriate basis & auxiliary)

%casscf
  ...
end

%casresp     # only required to change solver, printing, or preconditioner options
  ...
end

%elprop      # only required if electric property requested
  ...
end

%eprnmr      # only required if magnetic property requested
  ...
  ORI ...
end

* xyzfile ...
```


(sec:spectroscopyproperties.casscfresp.cisolvers)=
## ICE-SCF 及其他 CI 求解器

在 ORCA 7 中，CASSCF 线性响应已支持更多 CI 求解器，包括 CFGCI（*默认*）、CSFCI、ACCCI 和 ICE，通过输入文件中的 `%casscf CIStep` 关键词选择（详见 {ref}`sec:modelchemistries.casscf.basic.cascistep`）。特别值得注意的是，使用 ICE 方法也可计算性质的近似值！

ICE 选择性 CI 算法在大活性空间内近似求取 CASSCF 能量，可得到接近 FCI 的能量。该算法迭代搜索 CI 空间，找出对能量计算最重要的组态态函数（CSF）。随后即可利用选中的 CSF，通过线性响应计算二阶导数性质。

进行此类计算时应注意以下几点：

* 目前仅支持基于 CSF 的 ICE 求解器（`%casscf CI IceType CSFs end end`）。
  * 必须提供参考 CSF（`%casscf Refs { ... } end end`）。
* 目前，通过 `%ice`/`%cipsi` 块调用 ICE 程序时，无法计算线性响应性质。
* 与能量相比，性质对波函数误差更为敏感。
  * 某些 CSF 对性质计算的重要性可能高于其对能量计算的重要性。
  * 可能需要收紧 `%casscf CI` 块中的 `TGen` 和 `TVar` 阈值，以纳入更多 CSF。
  * 可提供更多参考组态，扩大对 CI 空间的搜索范围。
* ICE 性质计算的收敛行为与完整 CAS 响应计算不同。
  * 可收紧 `TolR` 阈值，使性质更充分地收敛。
  * 可能需要增大 `MaxIter`。
* ICE 方法忽略活性轨道之间的非冗余旋转，因此响应计算也忽略这些旋转。


(sec:spectroscopyproperties.casscfresp.solveroptions)=
## 求解器选项

ORCA 为响应计算提供多种线性方程求解器，它们在效率和稳定性方面各有优缺点。更换求解器或调整其设置可能有助于收敛。各求解器简述如下。

### Pople 求解器
Pople 用于求解耦合微扰方程的迭代法采用简单的更新方案，只使用解的局部信息，不对电子 Hessian 的整体结构作假设。因此在难以收敛时通常较稳健，但所需迭代次数可能多于其他求解器，对于表现良好的体系尤其如此。

### DIIS 求解器
迭代子空间直接求逆（DIIS）外推法可选择使用能级移位。该求解器利用历次迭代形成的子空间外推解，可加快许多体系的收敛。其核心假设是可以在先前迭代张成的子空间中使残差向量的范数最小化。对于条件良好的体系，预期其收敛速度快于其他求解器。

**主要特点：**
- `MaxDIIS` 参数控制保存的向量数（默认为 10）。
- 可用能级移位参数 `Shift` 改善稳定性。

### Davidson 型求解器（BHP）
该 Davidson 型线性方程求解器采用子空间迭代法，对于大多数应用稳健且高效。算法先建立一个由试探向量组成的小子空间，再利用预条件残差校正逐次扩展它。与 DIIS 不同，随着维数增大，该子空间保证收敛到所求的解。对于条件良好的问题，每次迭代较高的计算开销可能并无必要。

**主要特点：**
- `MaxRed` 参数控制约化空间大小。
- 可通过 `DoLocking true/false` 开关解锁定功能（默认开启）。

### CG 求解器
预条件共轭梯度法可高效求解条件良好的响应问题。该方法假设 Hessian 为对称正定矩阵。简单情形下预计可快速收敛，但总体稳健性较弱。


## 故障排查
如果输入中指定了 `%casresp` 块，但计算未进入 CASSCF 响应环节，说明所请求的性质不涉及二阶导数，无需求解线性响应方程。如果作业中止，则可检查以下情况：
* 请求的二阶导数性质中至少有一项尚不支持在 CASSCF 水平计算（见上文已实现的性质列表）。
* 可能需要增大 `MaxIter` 或放宽 `TolR`。
* 如果一个或多个微扰的解先达到收敛标准，之后却又不满足该标准，可尝试关闭解锁定。
    * 这可能意味着 `TolR` 过严。
* 请求了磁场相关性质，但未在 `%eprnmr` 块中设置规范原点。
* 可能需要适当的辅助基组（或 `!AutoAux` 关键词），特别是以下情形：
    * 使用残差预条件器（默认开启）
    * 在 `%casscf` 块中指定 `TrafoStep RI`
    * RIJCOSX, RIJONX, RIJK
* 对于一般性的收敛困难，可尝试更换求解器（见 {ref}`sec:spectroscopyproperties.casscfresp.solveroptions`）。
    * 对于难收敛的情形，`Pople` 和 `Davidson` 求解器通常较稳健。
    * 增大 `MaxDIIS` 和/或采用适当的能级移位（例如 0.1-0.3），可使 `DIIS` 求解器处理较棘手的体系。

**注意：** `%elprop`、`%eprnmr` 和 `%method` 块中与求解器有关的选项**不会**影响 CP-CASSCF 方程的求解！


## 输出说明
输出文件的 `ORCA PROPERTY INTEGRAL CALCULATIONS` 部分列出所计算的性质积分类型。`orca_casscfresp` 的输出以 `ORCA CASSCF RESPONSE CALCULATION` 为标题。列出微扰的类型与数目后，程序按实微扰和虚微扰两大类分别计算。同一类型的全部响应方程可同时求解。

每类微扰在输出文件中各占一节。每节先给出轨道范围与 CI 空间的信息，再列出方程的迭代求解过程，包括迭代次数、每个响应方程的残差范数，以及该方程是否达到收敛标准。以下为输出示例（为简洁起见，省去第 3--7 次迭代）：
```orca
 ------------------------------------------------------------------------------

                      SOLVER Davidson-type linear equation solver 

   Iter.                  ||Error||_2   Conv.                (TolR = 1.000e-08)
 ------------------------------------------------------------------------------
    0  (rhs    0)        1.645417e-01     No
       (rhs    1)        1.826041e-01     No
       (rhs    2)        2.047543e-01     No
    1  (rhs    0)        7.069575e-02     No
       (rhs    1)        3.363295e-02     No
       (rhs    2)        7.229274e-02     No
    2  (rhs    0)        9.183136e-03     No
       (rhs    1)        3.922435e-03     No
       (rhs    2)        7.152764e-03     No
(...)
 ------------------------------------------------------------------------------

     All 3 Linear Equations CONVERGED Below 1.000e-08

 ------------------------------------------------------------------------------
    8  (rhs    0)        4.070240e-09    Yes
       (rhs    1)        1.186846e-09    Yes
       (rhs    2)        4.407666e-09    Yes
```

如果通过 `PrintRHSVec` 和 `PrintRspVec` 请求输出右端向量和/或响应向量的重要贡献，程序会在进入所需性质模块之前输出这些信息。示例如下。
```orca
  ---------------------------------
   CASSCF Response Vector Analysis
  ---------------------------------
 square of coefficients of particle-hole and CAS-CI excitations are printed
 if larger than 1.0e-02


IPERT: 0

   (-) I   9 (   9) -> V   0 (  17) :      0.07167 (c= -0.26772137)
(...)
   (-) A   1 (  14) -> V  13 (  30) :      0.07323 (c=  0.27061481)
(...)
   (-) I   4 (   4) -> A   0 (  13) :      0.02915 (c=  0.17074032)
(...)
   (-) CI                                  1.65592 [     7]: 1201
(...)
```
为简洁起见，上例省略了大部分输出。若向量元素的平方大于 `1.0e-02`（`TolPrintVec` 的默认值），程序会列出相应的响应向量贡献。每行开头的 `(+)` 或 `(-)` 表示激发算符的厄米性。在静态 CASSCF 线性响应中，`(+)` 总是表示虚微扰，`(-)` 表示实微扰。这里列出了第一个向量（即 `IPERT: 0`）的四项贡献。

前三项来自粒子–空穴激发，激发方向由箭头左端指向右端。箭头两侧各有三项信息：字母表示非活性（`I`）、活性（`A`）或虚（`V`）轨道；随后的数字是轨道在相应子块中的索引；括号中的数字是轨道的总编号。行右端括号中给出系数（即向量元素），其左侧列出该系数的平方。据此可以分析各激发的相对贡献。

最后一项来自 CI 激发。先列出其权重，再给出方括号中的索引，以及活性电子在各活性轨道中的相应占据组态。

(sec:spectroscopyproperties.casscfresp.keywords)=
## 关键词

(tab:spectroscopyproperties.casscfresp.keywords)=
:::{flat-table} `%casresp` 块的输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `TolR`
  - `<real>`
  - 线性响应方程残差范数的收敛阈值

* -
  -
  - （默认）根据 CAS 收敛情况确定的最严格合理阈值

* - `NormType`
  - `Euclidean`
  - （默认）使用欧几里得范数判断收敛

* -
  - `Maximum` 或 `AbsMax`
  - 使用向量元素的最大绝对值（无穷范数）判断收敛

* -
  - `Taxicab`
  - 使用曼哈顿范数判断收敛

* - `MaxIter`
  - `64`
  - 最大迭代次数

* - `NormalizeVecs`
  - `true`
  - 使用归一化的右端向量求解线性响应方程

* - `VectorStorage`
  - `InCore` 或 `RAM`
  - （默认）在内存中保存右端向量和解向量

* -
  - `Disk`
  - 将右端向量和解向量写入磁盘

* - `PrintRHSVec`
  - `false`
  - 输出右端向量中的重要贡献

* - `PrintRspVec`
  - `false`
  - 输出响应向量中的重要贡献

* - `PrintWF`
  - `CFG`
  - （默认）以组态为基输出右端或响应向量的 CI 部分

* -
  - `CSF`
  - 以 CSF 为基输出右端或响应向量的 CI 部分

* -
  - `DET`
  - 以行列式为基输出右端或响应向量的 CI 部分

* - `TolPrintVec`
  - `1.e-2`
  - 输出右端或响应向量各项贡献的阈值

* - `PreCondType`
  - `full`
  - （默认）对残差向量使用完整预条件器（需辅助基组）

* -
  - `Diag`
  - 对残差向量使用对角预条件器（需辅助基组）

* -
  - `None`
  - 不对残差向量作预条件处理

* - `PreCondMaxRed`
  - `400`
  - 预条件器的子空间 Hessian 维数

* - `DoOrbResp`
  - `true`
  - 计入轨道响应

* - `Solver`
  - `Davidson` 或 `BHP`
  - （默认）Davidson 型算法

* -
  - `Pople`
  - Pople 算法

* -
  - `DIIS`
  - DIIS 外推算法

* -
  - `CG`
  - 共轭梯度算法

* - `MaxDIIS`
  - `10`
  - DIIS 子空间的最大维数（仅适用于 DIIS 求解器）

* - `Shift`
  - `0.0`
  - DIIS 能级移位参数（仅适用于 DIIS 求解器）

* - `DoLocking`
  - `true`
  - 各微扰的解达到收敛标准时将其锁定（仅适用于 Davidson 求解器）

* - `DoOlsen`
  - `false`
  - 使用 Olsen 预条件器（仅适用于 Davidson 求解器）

* - `MaxRed`
  - `200`
  - 每个右端向量对应的约化空间最大维数（仅适用于 Davidson 求解器）

:::

