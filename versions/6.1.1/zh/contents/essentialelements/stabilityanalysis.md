```{index} 稳定性分析
```

(sec:essentialelements.stabilityanalysis)=
# SCF 稳定性分析

SCF 稳定性分析可判断 SCF 解位于局部极小点还是鞍点。{cite}`SeegerPopleXVIIIStability,AhlrichsDFTStability` 该分析适用于 RHF/RKS 和 UHF/UKS。对于后者，若检测到不稳定性，默认使用新的非限制性初始轨道重新进行 SCF 计算。以下输入为例：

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

HCORE 产生对称的限制性初猜，无法由此得到非限制性解。其他初猜选项也常有这种情况。关于稳定性分析的更多细节，见 {ref}`sec:essentialelements.stabilityanalysis` 节。

SCF 稳定性分析在 SCF 解处计算电子能量对轨道旋转的 Hessian 矩阵，并求其最低的几个本征值。若有一个或多个负本征值，则在分析所考虑的空间内，该 SCF 解为鞍点，并非真正的局部极小点。典型例子是键被拉长的双原子分子：由于初猜的对称性，计算会得到限制性解，而此时非限制性解往往更有利。理论上可在多种空间内进行分析{cite}`SeegerPopleXVIIIStability`。不过，ORCA 仅支持在 UHF/UKS 空间内分析 RHF/RKS 解或 UHF/UKS 解。因此，该功能仅适用于 DFT 和 HF 的 SCF 部分。{cite}`AhlrichsDFTStability` 下文用 HF 统指 HF 和 KS。以下为输入示例（除非另有说明，所列均为默认值）：

```orca
! BHLYP def2-SVP NORI

%scf 
 guess hcore # for illustrative purposes only 
 HFTyp UHF # default based on spin multiplicity
 STABPerform true # default false
 STABRestartUHFifUnstable true # restart the UHF-SCF if unstable 
 STABNRoots 3                  # number of eigenpairs sought
 STABMaxDim 3                  # Davidson expansion space = MaxDim * NRoots
 STABMaxIter 100               # maximum number of Davidson iterations
 STABNGuess 4096               # size of initial guess matrix: 4096 x 4096
 STABDTol 0.0001               # convergence criterion from iteration to iteration
 STABRTol 0.0001               # convergence criterion max residual norm
 STABlambda +0.5               # mixing parameter 
 STABORBWIN -1, -1, -1, -1,  -1, -1, -1, -1 # defines the donor / acceptor spaces
                               # 4 parameters for RHF
                               # 8 paramters for UHF (4 alpha, 4 beta) orbital
			       # window, -1 refers to automatic determination
 STABEWIN -5.0, 5.0            # lower and upper cutoff in Eh for automatic
                               # freezing 
 #---------------------------------------------------------------------------------
 # alternative specification using a sub-block: 
 stab
  NRoots 3
  MaxDim 3 # etc.
 end
end

* xyz 0 1 
h 0.0 0.0 0.0
h 0.0 0.0 1.4
*
```

电子 Hessian 矩阵的求解流程与 TDHF/CIS/TDDFT 类似，因此许多选项也很相似。建议参阅 TDDFT 一节（{ref}`sec:spectroscopyproperties.tddft` 节），以了解此处部分选项的含义。通常只需定性判断解是否稳定，因此求三个根应足以找到最低本征值。`StabMaxDim`、`StabMaxIter`、`StabNGuess` 及收敛判据也按同一原则选取。参数 `StabLambda` 对应文献 {cite}`SeegerPopleXVIIIStability` 式 37 中的 $\lambda$，决定如何将原 SCF 解与新轨道混合以生成新的初猜。该参数的取值并不简单，因为正值和负值可能得到不同的新解，至少原则上如此。后续 SCF 计算的收敛性也取决于该参数，因为所有 SCF 方法都需要足够好的初猜，才能在合理的迭代次数内收敛；初猜过差甚至可能完全不收敛。

可以指定轨道窗口和能量窗口。注意，相应的 `StabORBWIN` 取值将覆盖 `StabEWIN`。自动确定窗口时还会受到 `%method FrozenCore` 设置的影响。测试表明，大幅缩小实际轨道窗口会显著影响结果，甚至导致定性判断错误。

此方法目前有以下限制：

-   仅支持单点计算一类的任务。若要在几何优化等计算中使用此处得到的初猜，必须通过 MORead 功能读入初猜轨道，见 {ref}`sec:essentialelements.initialguess`。同样，若要分析几何优化等计算中某一结构的 SCF 稳定性，必须提取该结构并单独计算。

-   与 TDDFT 相同，支持 NORI、RIJONX 和 RIJCOSX，不支持 RI-JK。

-   目前尚不支持有限温度计算及相对论计算（采用 ECP 的情形除外）等更高级的功能。

使用稳定性分析时，应结合能量差，并通过打印输出或绘图检查轨道，审慎判断结果。稳定性分析确有价值，但不能当作黑箱使用。

在简单输入行中指定 STABILITY、SCFSTABILITY、SCFSTAB 或 STAB，即可按默认设置进行 SCF 稳定性分析。
