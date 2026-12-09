(sec:essentials.stabilityanalysis)=
# SCF 稳定性分析
```{index} 稳定性分析
```

SCF 稳定性分析可判断 SCF 解处于局部极小点还是鞍点。{cite}`SeegerPopleXVIIIStability,AhlrichsDFTStability` 该分析适用于 RHF/RKS、UHF/UKS，以及 Hartree--Fock 处理中一般形式的 ROHF 参考态。当前实现尚未包含相应的一般 ROKS 稳定性与响应方程。在后一种情况下，若检测到不稳定性，程序默认使用一组新的非限制性起始轨道重新进行 SCF 计算。以下输入给出了一个示例：

```orca
! BHLYP def2-SVP NORI

%scf
 guess hcore
 HFTyp UHF
 STABPerform true
end

* xyz 0 1 
h 0.0 0.0 0.0
h 0.0 0.0 1.4
*
```

`HCORE` 初猜得到的是具有对称性的限制性初始轨道，因此无法得到非限制性解。其他初猜选项也常出现同样的情况。有关稳定性分析的更多细节，见 {ref}`sec:essentials.stabilityanalysis`。

SCF 稳定性分析在 SCF 解对应的点处计算电子能量对轨道旋转的 Hessian 矩阵，并求出其最低的若干特征值。若存在一个或多个负特征值，则在分析所考虑的空间内，该 SCF 解为鞍点，并非真正的局部极小点。双原子分子的化学键拉长时便常有这种情况：初猜的对称性使计算收敛到限制性解，而非通常在能量上更有利的非限制性解。理论上可考虑多个空间。{cite}`SeegerPopleXVIIIStability` 稳定性矩阵是在与所选参考态相适应的轨道旋转空间内构建的。程序支持限制性和非限制性 HF/KS 以及一般 ROHF 参考态，尚未实现相应的一般 ROKS 形式。旋转空间及后续重启的具体方式取决于参考态类型。{cite}`AhlrichsDFTStability` 下文用 HF 统称 HF 和 KS。请看以下输入（除非另有说明，所列均为默认值）：

```orca
! BHLYP def2-SVP NORI

%scf 
 guess hcore # for illustrative purposes only 
 HFTyp UHF # default based on spin multiplicity
 StabPerform true # default false
 StabRestartUHFifUnstable true # restart the UHF-SCF if unstable 
 StabNRoots 3                  # number of eigenpairs sought
 StabMaxDim 3                  # Davidson expansion space = MaxDim * NRoots
 StabMaxIter 100               # maximum number of Davidson iterations
 StabNGuess 4096               # size of initial guess matrix: 4096 x 4096
 StabDTol 0.0001               # convergence criterion from iteration to iteration
 StabRTol 0.0001               # convergence criterion max residual norm
 Stablambda +0.5               # mixing parameter 
 StabOrbWin -1, -1, -1, -1,  -1, -1, -1, -1 # defines the donor / acceptor spaces
                               # 4 parameters for RHF
                               # 8 paramters for UHF (4 alpha, 4 beta) orbital
			       # window, -1 refers to automatic determination
 StabEWin -5.0, 5.0            # lower and upper cutoff in Eh for automatic
                               # freezing 
 #---------------------------------------------------------------------------------
 # alternative specification using a sub-block: 
 stab
  NRoots 3
  MaxDim 3 # etc.
 end
end

* xyz 0 1 
H 0.0 0.0 0.0
H 0.0 0.0 1.4
*
```

电子 Hessian 矩阵的求解过程在结构上与 TDHF/CIS/TDDFT 相似，因此许多选项也非常接近。关于下列选项的进一步说明，可参阅 TDDFT 一节（{ref}`sec:spectroscopyproperties.tddft`）。通常只需定性判断解是否稳定，求三个根一般就足以找到最低特征值。`StabMaxDim`、`StabMaxIter`、`StabNGuess` 及收敛判据也按这一思路选定。`StabLambda` 对应文献 {cite}`SeegerPopleXVIIIStability` 式 37 中的 $\lambda$，它决定如何混合原 SCF 解与新轨道，以构造新的初猜。该参数的选取并不简单，因为至少在原理上，正值与负值可能产生不同的新解。后续 SCF 能否收敛也取决于它：所有 SCF 过程都需要足够好的初猜，才能在合理的迭代次数内收敛；若初猜不佳，甚至可能完全不收敛。

可指定轨道窗口和能量窗口。相应的 `StabOrbWin` 值会覆盖 `StabEWin` 设置。自动确定窗口时还会考虑 `%method FrozenCore` 设置。测试表明，大幅缩小实际轨道窗口可能显著影响结果，甚至导致定性判断错误。

此方法目前有以下限制：

-   仅支持单点计算及类似任务。对于几何优化等任务，须使用 MORead 初猜功能（{ref}`sec:essentials.initialguess`）读入此处得到的初猜。同样，若要考察某一几何构型的 SCF 稳定性，须提取该构型并单独计算。

-   与 TD-DFT 一样，对于适用的参考态类型，支持 NORI、RIJONX、RIJCOSX 和 RI-JK。RI-JK 计算可采用直接积分、常规积分或变换到 MO 基的中间量。

-   目前尚不支持有限温度计算及相对论计算（采用 ECP 的情形除外）等更高级的功能。

使用稳定性分析时，应结合能量差，并通过打印输出或绘图检查轨道，审慎判断结果。稳定性分析确有价值，但不能当作黑箱使用。

在简单输入行中指定 `Stability`、`SCFStability`、`SCFStab` 或 `Stab`，即可按默认设置执行 SCF 稳定性分析。

```{index} 稳定性分析中的 RI 变换积分, RITrafo(STAB)
```
(sec:essentials.stabilityanalysis.ritrafo)=
## 稳定性分析中变换到 MO 基的 RI 积分

迭代求解稳定性矩阵的特征值时，可复用变换到分子轨道基的 RI 积分，避免每次计算矩阵–向量乘积时都重新构建双电子贡献。用 `RITrafo(STAB)`（同义词为 `RI4IndexMO(STAB)`）可选用经 RI 近似的四指标 MO 积分块，用 `RI3IndexMO(STAB)` 则可保留经度量正交化的三指标 MO 中间量。相应的 `No...` 选项可分别关闭这些设置。这些开关仅作用于稳定性分析；不带后缀的 `RITrafo`、`RI4IndexMO` 和 `RI3IndexMO` 会在所有受支持的 CIS、CP-SCF 和稳定性分析任务中启用相应途径。计算需要合适的 RI 辅助基组，例如 RI-JK 使用的 `/JK` 拟合基组。

例如：

```orcainput
! RHF RIJK def2-SVP def2/JK TightSCF RITrafo(STAB)
%scf
  StabPerform true
end
* xyz 0 1
H 0 0 0
H 0 0 1.4
*
```

这一路径需要先变换并存储积分。对于中等规模体系，若稳定性分析需要多次迭代，复用积分往往能抵偿这些开销。活性 MO 空间较大或内存受限时，直接计算可能更合适。完整关键词列表以及三指标与四指标表示的区别见 {ref}`sec:essentials.ri.ritrafo`。

(sec:essentials.stabilityanalysis.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.25}\Y{0.75}
:::
(tab:essentials.stabilityanalysis.keywords.simple)=
:::{flat-table} SCF 稳定性分析的简单输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `SCFStability`
  - 按默认设置启用稳定性分析
* - `Stability`
  - 按默认设置启用稳定性分析，与 `SCFStability` 等效。
* - `SCFStab`
  - 按默认设置启用稳定性分析，与 `SCFStability` 等效。
* - `Stab`
  - 按默认设置启用稳定性分析，与 `SCFStability` 等效。
* - `RITrafo(STAB)`, `RI4IndexMO(STAB)`
  - 使用经 RI 近似的四指标 MO 积分进行稳定性分析
* - `RI3IndexMO(STAB)`
  - 使用变换后的三指标 RI MO 中间量进行稳定性分析
* - `NoRITrafo(STAB)`, `NoRI4IndexMO(STAB)`, `NoRI3IndexMO(STAB)`
  - 关闭相应的积分变换途径
:::

:::{tabularcolumns} \Y{0.30}\Y{0.15}\Y{0.55}
:::
(tab:essentials.stabilityanalysis.keywords.block)=
:::{flat-table} SCF 稳定性分析的 `%scf` 块输入关键词与选项。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `StabPerform`
  - `true`/`false`
  - 启用或关闭 SCF 稳定性分析

* - `StabRestartUHFifUnstable`
  - `true`/`false`
  - 检测到不稳定性时重新运行 UHF-SCF

* - `StabNRoots`
  - `<int>`
  - 待求特征值与特征向量对的数目（默认值为 `3`）

* - `StabMaxDim`
  - `<int>`
  - Davidson 展开空间维数 = MaxDim * NRoots（MaxDim 默认值为 `3`）

* - `StabMaxIter`
  - `<int>`
  - Davidson 迭代的最大次数（默认值为 `100`）

* - `StabNGuess`
  - `<int>`
  - 初猜矩阵的大小为 4096 × 4096（默认值为 `4096`）

* - `StabDTol`
  - `0.0001`
  - 相邻两次迭代间的变化量收敛判据

* - `StabRTol`
  - `0.0001`
  - 最大残差范数的收敛判据

* - `StabLambda`
  - `+0.5`
  - 混合参数

* - `StabOrbWin`
  - `-1, -1, -1, -1, -1, -1, -1, -1 `
  - 定义给体和受体轨道空间。RHF 的轨道窗口由 4 个参数指定，UHF 由 8 个参数指定（α 和 β 各 4 个）；-1 表示自动确定

* - `StabEWin`
  - `-5.0, 5.0`
  - 自动冻结轨道时以 Eh 为单位的能量下限和上限

:::
