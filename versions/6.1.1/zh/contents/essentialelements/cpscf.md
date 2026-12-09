```{index} CP-SCF
```

(sec:essentialelements.cpscf)=
# CP-SCF 选项

许多计算都需要求解耦合微扰自洽场（CP-SCF）方程，例如计算二阶导数性质（振动频率、极化率、NMR 屏蔽、间接自旋–自旋耦合、超精细耦合、g 张量等）或 MP2 弛豫密度时。在后一种情况下，这些方程称为 Z 向量方程。这组线性方程一般写为

$$\mathbf A \mathbf U^x = \mathbf B^x,$$

其中，$\mathbf U^x$ 为微扰 $x$ 对应的解向量。方程右端（RHS）矩阵 $\mathbf B^x$ 取决于具体微扰，而左端（LHS）矩阵 $\mathbf A$ 与微扰无关，其中包含双电子排斥积分 $\left(ij\vert ab\right)$ 和 $\left(ia\vert jb\right)$ 等项。求解时采用迭代法，每一步都重新构建左端，右端则保持不变。因此，生成和变换双电子积分是求解 CP-SCF 方程最耗时的步骤。

求解这些方程的 ORCA 模块支持以下选项，所列数值为默认值：

```orca
%method
  Z_Solver     Pople # (default) Use the Pople algorithm to solve the equations
               DIIS  # Use the DIIS algorithm
               CG    # Use the conjugate gradient algorithm
  Z_Tol        1e-3  # Convergence tolerance for the residual norm. 
                     # Default is 1e-5 for VeryTightOpt
                     # and varies from 3e-3 to 3e-6 from LooseSCF to ExtremeSCF
  Z_MaxIter    128   # Maximum number of iterations
  Z_MaxDIIS    12    # Maximum number of DIIS vectors
  Z_Shift      0.3   # Level shift for DIIS
  Z_GridXC     1     # XC angular grid used for the LHS
  Z_IntAccXC   3.467 # XC radial grid accuracy used for the LHS
  Z_GridX      1     # COSX angular grid used for the LHS
  Z_IntAccX    3.067 # COSX radial grid accuracy used for the LHS
  Z_GridX_RHS  2     # COSX grid used for the RHS of MP2 Z-vector eqs (see below)
  Z_COSX_Alg   0     # (default) choose the best COSX algorithm automatically
               1     # better prescreening, more efficient for few densities
               2     # uses more memory, more efficient for many densities
end
```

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

若选用 RIJCOSX 近似处理双电子积分，可通过 `Z_GridX` 和 `Z_IntAccX` 分别控制 COSX 积分的角向和径向格点，详见 {ref}`sec:essentialelements.numericalintegration.gridothers`。类似地，`Z_Grid` 和 `Z_IntAcc` 控制 DFT 交换–相关（XC）泛函的积分格点。

方程右端积分的计算方式随微扰而异。SCF 梯度、采用 GIAO 的 EPR/NMR 计算、MP2 梯度和 MP2 二阶导数分别见 {ref}`sec:essentialelements.ri.rijcosx`、{ref}`sec:spectroscopyproperties.properties.eprnmr`、{ref}`sec:modelchemistries.mp2.rijcosxrigrad`、{ref}`sec:modelchemistries.mp2.2ndder` 和 {ref}`sec:modelchemistries.mp2.rimp2.response`。在 MP2 的 Z 向量方程中，右端的 RIJCOSX Fock 响应项使用 `Z_GridX_RHS` 指定的 COSX 格点计算。该参数的用法与 `Z_GridX` 不同，它从 SCF 使用的三套格点中选择一套（详见 {ref}`sec:essentialelements.ri.rijcosx`、{ref}`sec:essentialelements.ri.rijcosx.grids` 和 {ref}`sec:essentialelements.numericalintegration`），建议保留默认值 2。

如果 SCF 使用 RIJONX 或 RIJK 近似，CP-SCF 也采用相同的近似。但对于这些项，RI-K 近似的计算效率不高。

用 CCSD、CCSD(T) 等相关方法计算性质时，构建线性响应方程右端所需的响应积分要用到 CP-SCF 方程的解，因此须选取与响应计算精度一致的 `Z_Tol`。详见 {ref}`sec:modelchemistries.autoci.autociresp`。

:::{note}
在 ORCA 6.0.0 中，结合 COSX 运行 RPA 或 CP-SCF 时，程序会固定使用一种内存消耗较大的算法，这并非原先的设计意图。ORCA 6.0.1 已修正这一问题，默认自动选择算法。因此，这两类计算的结果与 ORCA 6.0.0 可能有极小的差别，尤其是在密度数目较少时。常规能量、梯度等计算均不受影响。
:::
