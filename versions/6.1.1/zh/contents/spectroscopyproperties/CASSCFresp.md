```{index} CASSCF 线性响应
```

(sec:spectroscopyproperties.casscfresp)=
# CASSCF 线性响应

## 引言
与 SCF 线性响应（见 {ref}`sec:essentialelements.cpscf`）类似，在 CASSCF 水平上，可通过求解耦合微扰 CASSCF（CP-CASSCF）方程，得到波函数参数对微扰的线性响应，从而计算二阶导数性质。这些线性响应方程可写为 

$$\frac{\partial^2 E}{\partial\boldsymbol\lambda^2} \frac{\partial\boldsymbol\lambda}{\partial\mathbf R} = -\frac{\partial^2 E}{\partial\boldsymbol\lambda \partial\mathbf R}$$ 

其中，$\boldsymbol\lambda$ 为 CASSCF 波函数参数，$\mathbf R$ 为待求响应所对应的微扰 {cite}`Helgaker1986, vahtras1997`。右端（RHS）的性质梯度是依赖于微扰的已知量，而左端（LHS）取决于波函数参数对 $\mathbf R$ 的响应。因此，须利用试探向量 $\mathbf X$ 迭代求解微扰响应。每次迭代均重新构造表示左端的 sigma 向量。对于微扰 $R_i$，线性响应方程可写为

$$\boldsymbol\sigma = \mathbf H \mathbf X^{(R_i)} = -\mathbf G^{(R_i)}$$

其中，$\mathbf H$ 为与微扰无关的 Hessian 矩阵，$\mathbf G$ 为对应于特定微扰的右端项（RHS）矩阵。线性方程迭代收敛后，可将响应参数的解向量与电子密度矩阵和自旋密度矩阵缩并，得到 AO 响应密度矩阵 $\left[\mathbf P^{\alpha \pm \beta}\right]^{(\mathbf R)}$。再将响应密度与相应的 AO 单电子性质积分缩并，即可计算二阶导数性质中的二阶贡献。

在 ORCA 中，这些方程由 `orca_casscfresp` 程序求解，底层求解器 `BHP22` 是一种 Davidson 型线性方程求解器。右端项由 `orca_propint` 程序计算的性质积分构建。求解收敛且响应密度生成并存储后，ORCA 会调用 `orca_prop` 程序，将相应的密度和响应密度与所需的性质积分（同样来自 `orca_propint`）缩并。由于密度包含各方法特有的信息，`orca_prop` 中的响应性质计算通常适用于所有方法。


## 技术说明
CASSCF 线性响应以优化后的 CASSCF 波函数为起点，因此输入中必须包含设置适当的 `%casscf` 块（见 [CASSCF](sec:modelchemistries.casscf)）。态特异性（SS-）CASSCF 响应使用态特异性（`NRoots 1`）CASSCF 波函数。若波函数为态平均（SA）波函数，则计算的是参与平均的整个态空间的响应，而非某个特定根的响应。此时应仔细分析输出，建议仅对简并或近简并的态作平均。

默认情况下，ORCA 会先从头进行 CASSCF 计算，再计算 CASSCF 响应。也可使用 `!MOREAD NoIter` 并通过 `%moinp` 指定相应的 `.gbw` 文件，以使用先前已收敛的 CASSCF 轨道。此时，务必确保 `%casscf` 块中的输入与先前已收敛计算中同一输入块的内容一致，并仔细检查轨道。

线性响应方程迭代求解至残差范数达到收敛阈值（`TolR`）。用户可自行设置该值。默认情况下，ORCA 根据前序 CASSCF 计算的轨道梯度和 CI 梯度容差，选择合理范围内最严格的收敛判据。这通常是最合适的设置；进一步收紧阈值时请谨慎。

要计算所需性质，必须在 `%elprop` 和 `%eprnmr` 块中设置相应的性质标志（见 {ref}`sec:spectroscopyproperties.elprop` 和 {ref}`sec:spectroscopyproperties.properties.eprnmr`）。CASSCF 支持所有一阶导数性质，但目前仅支持部分二阶导数性质。目前可计算的静态性质包括以下几类（按求响应时所用的微扰分类）：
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


## 故障排查
如果输入中指定了 `%casresp` 块，但计算未进入 CASSCF 响应环节，说明所请求的性质不涉及二阶导数，无需求解线性响应方程。如果作业中止，则可检查以下情况：
* 请求的二阶导数性质中至少有一项尚不支持在 CASSCF 水平计算（见上文已实现的性质列表）。
* 可能需要增大 `MaxIter` 或放宽 `TolR`。
* 如果一个或多个微扰的解先达到收敛标准，之后却又不满足该标准，可尝试关闭解锁定。
    * 这可能意味着 `TolR` 过严。 
* 请求了磁场相关性质，但未在 `%eprnmr` 块中设置规范原点。
* 可能需要适当的辅助基组（或 `!AutoAux` 关键词），特别是以下情形：
    * 试探向量预条件器（默认启用）
    * `%casscf` 块中的 `TrafoStep RI`
    * RIJCOSX、RIJONX
* 指定了 RIJK（**不支持**此选项）

请注意，`%elprop` 和 `%eprnmr` 块中与求解器相关的选项不影响 CP-CASSCF 方程的求解。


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
为简明起见，此处省略了大部分输出。当向量元素的平方大于 `1.0e-02`（`TolPrintVec` 的默认值）时，程序会输出该元素对响应向量的显著贡献。每行以 `(+)` 或 `(-)` 开头，表示激发算符的厄米性。在静态 CASSCF 线性响应中，`(+)` 总是表示虚微扰，`(-)` 总是表示实微扰。对于第一个向量（即 `IPERT: 0`），此处列出了四项贡献。

前三项来自粒子–空穴激发，激发方向由箭头左端指向右端。箭头两侧各有三项信息：字母表示非活性（`I`）、活性（`A`）或虚（`V`）轨道；随后的数字是轨道在相应子块中的索引；括号中的数字是轨道的总编号。行右端括号中给出系数（即向量元素），其左侧列出该系数的平方。据此可以分析各激发的相对贡献。

最后一项来自 CI 激发。先列出其权重，再给出方括号中的索引，以及活性电子在各活性轨道中的相应占据组态。

(sec:spectroscopyproperties.casscfresp.keywords)=
## 关键词
:::{table} `%casresp` 块的输入关键词
| 关键词                        | 选项               | 说明                                                         |
|:-------------------------------|:----------------------|:--------------------------------------------------------------------|
| `TolR`                         | `<real>`              | 收敛阈值（线性响应方程的残差范数）               |
|                                |                       | *（默认）使用合理范围内最严格的阈值*                      |
| `MaxIter`                      | `64`                  | 最大迭代次数                                        |
| `MaxRed`                       | `100`                 | 每个右端项的约化空间最大维数                           |
| `PrintRHSVec`                  | `false`               | 输出右端项向量的显著分量                   |
| `PrintRspVec`                  | `false`               | 输出响应向量的显著分量              |
| `PrintWF`                      | `CFG`                 | *（默认）*以组态为基输出右端项向量或响应向量的 CI 部分  |
|                                | `CSF`                 | 以组态态函数（CSF）为基输出右端项向量或响应向量的 CI 部分                        |
|                                | `DET`                 | 以行列式为基输出右端项向量或响应向量的 CI 部分                |
| `TolPrintVec`                  | `1.e-2`               | 输出右端项向量或响应向量分量的阈值        |
| `PreCondType`                  | `full`                | *（默认）*对试探向量使用完整预条件器（需要辅助基组）|
|                                | `diag`                | 对试探向量使用对角预条件器（需要辅助基组）        |
|                                | `none`                | 不对试探向量进行预条件处理                                  | 
| `PreCondMaxRed`                | `400`                 | 用于预条件处理的 Hessian 子集大小                                    |
| `DoOrbResp`                    | `true`                | 计入轨道响应                                            |
| `DoLocking`                    | `true`                | 各微扰对应的解一旦满足收敛判据，即予锁定   |
| `DoOlsen`                      | `false`               | 使用 Olsen 预条件器                                            |
:::
