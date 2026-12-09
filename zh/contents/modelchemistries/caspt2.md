(sec:modelchemistries.caspt2)=
# 完全活性空间微扰理论（CASPT2 和 CASPT2-K）
```{index} CASPT2
```

完全内收缩 CASPT2（FIC-CASPT2）支持实能级位移、虚能级位移和 IPEA 位移。{cite}`caspt2,caspt2Shift,caspt2IShift` ORCA 采用重新表述的 CASPT2 形式，完全避开了常规实现中出现的四阶约化密度矩阵。{cite}`kollmar_d4efficient_2021` 其中的一些思想也见于 Sokolov 等人近期报道的工作。{cite}`sokolov_mradc_2020` 这一改动使大活性空间计算成为可能，且无需采用累积量展开等近似。

OpenMOLCAS 中 IPEA 位移的处理与 ORCA 略有不同。{cite}`openmolcas2019` 在 ORCA 中，IPEA 位移 $\lambda$ 按下式加入广义 Fock 算符在内收缩 CSF $\Phi^{pr}_{qs}=E^p_qE^r_s|\Psi^0>$ 之间的矩阵元：

$$<\Phi^{p'r'}_{q's'}|\hat{F}|\Phi^{pr}_{qs}>+=<\Phi^{p'r'}_{q's'}|\Phi^{pr}_{qs}> \cdot \frac{\lambda}{2}\cdot (4+\gamma^p_p-\gamma^q_q+\gamma^r_r-\gamma^s_s),$$

其中，$\gamma^p_q=<\Psi^0|E^p_q|\Psi^0>$ 为对自旋取迹的激发算符的期望值。{cite}`caspt2ipea2` 指标 p、q、r、s 泛指分子轨道（非活性轨道、活性轨道或虚轨道）。即使撇开 ORCA 的具体实现，IPEA 位移本身的普适性仍存疑，因此默认关闭。{cite}`zobel_ipea_2016` ORCA 还提供另一种称为 **CASPT2-K** 的形式，它直接修改零阶哈密顿算符。{cite}`caspt2k` 该方法针对向活性空间加入电子和从中移去电子的激发类别，额外引入两个 Fock 矩阵。这两个矩阵由对应于电子电离和电子附着过程的广义 Koopmans 矩阵导出。与常规 CASPT2 相比，所得方法较少受到侵入态的影响，同时精度也更高。详细讨论见 Kollmar 等人的论文。{cite}`caspt2k`

CASPT2 和 CASPT2-K 与 [NEVPT2](sec:modelchemistries.nevpt2) 属于同一类方法，两者的调用方式均与 FIC-NEVPT2 相同，也都可结合 [RI 近似](sec:modelchemistries.nevpt2.ri)使用。不过，CASPT2 的这些形式需要存储完整波函数，因此可处理的体系范围比 ORCA 的 NEVPT2 实现小得多。下文列出了[可用选项](sec:modelchemistries.caspt2.keywords)。

```orca
%casscf
  ...

  # mandatory
  PTMethod  FIC_CASPT2  # canonical CASPT2 approach
            FIC_CASPT2K # CASPT2-K with revised H0

  # optional
  TrafoStep RI      # optional for RI approximation for CASSCF and CASPT2
  PTSettings
    CASPT2_ishift 0.0    # imaginary level-shift
    CASPT2_rshift 0.0    # real      level-shift
    CASPT2_IPEAshift 0.0 # IPEA shift.
  end
end
```

在任一有效的 CASSCF 输入中，也可加入以下简单关键词来设置 CASPT2：

```orca
!CASPT2       # FIC-CASPT2
!CASPT2K      # FIC-CASPT2-K
!RI-CASPT2    # FIC-CASPT2 with RI approximation
!RI-CASPT2K   # FIC-CASPT2-K with RI approximation
%casscf ...
```

## 氮分子示例

本节将 CASPT2 结果与前面计算的 N$_{2}$ 分子 [NEVPT2 势能面](sec:modelchemistries.nevpt2.n2)进行比较。

```orcainput
! HF def2-SVP NoFrozenCore 
%casscf 
   NEl  6
   NOrb 6
   Mult 1
   PTMethod FIC_CASPT2 # fully internally contracted CASPT2
end

# scanning from the outside to the inside
%paras
	R = 2.5,0.7, 30
end

*xyz 0 1
N 0.0 0.0 0.0
N 0.0 0.0 {R}
*
```

CASPT2 在开始计算前会输出各项设置。应检查输出中的**参考态权重**，权重偏小表明存在侵入态。程序还会输出微扰表达式中各类激发的**最小分母**（见下面的输出节选）。分母过小可能导致侵入态问题。


```orca
---------------------------------------------------------------
ORCA-CASSCF
---------------------------------------------------------------

...
PT2-SETTINGS:
A PT2 calculation will be performed on top of the CASSCF wave function (PT2=CASPT2)   
CASPT2 Real Levelshift            ...  0.00e+00
CASPT2 Im.  Levelshift            ...  0.00e+00
CASPT2 IPEA Levelshift            ...  0.00e+00
...
---------------------------------------------------------------
                           < CASPT2  >
---------------------------------------------------------------
...
-----------------------------------
CASPT2-D Energy =     -0.171839049
-----------------------------------

Class V0_ijab: dE=     -0.013891923
Class Vm1_iab: dE=     -0.034571085
Class Vm2_ab : dE=     -0.040985427
Class V1_ija : dE=     -0.003511548
Class V2_ij  : dE=     -0.000579508
Class V0_ia  : dE=     -0.075176596
Class Vm1_a  : dE=     -0.002917335
Class V1_i   : dE=     -0.000205627

smallest energy denominator IJAB =      3.237539973
smallest energy denominator ITAB =      2.500295823
smallest energy denominator IJTA =      2.339868413
smallest energy denominator TUAB =      1.664398302
smallest energy denominator IJTU =      1.342421639
smallest energy denominator ITAU =      1.496042538
smallest energy denominator TUVA =      0.706288250
smallest energy denominator ITUV =      0.545304334

...
 Iter           EPT2     EHylleraas  residual norm    Time
    1    -0.17183905    -0.17057203     0.03246225     0.0
    2    -0.17057203    -0.17119523     0.00616509     0.0
    3    -0.17117095    -0.17121211     0.00086389     0.0
    4    -0.17120782    -0.17121281     0.00013292     0.0
    5    -0.17121273    -0.17121282     0.00000990     0.0
    6    -0.17121283    -0.17121282     0.00000159     0.0
    7    -0.17121282    -0.17121282     0.00000020     0.0
 
 CASPT2 calculation converged in 7 iterations

...
 ===============================================================
 CASPT2 Results  
 ===============================================================
   *********************
   MULT 1, ROOT 0 
   *********************
   
  Class V0_ijab :        dE = -0.013831560889
  Class Vm1_iab :        dE = -0.034124733943
  Class Vm2_ab  :        dE = -0.041334010085
  Class V1_ija  :        dE = -0.003446396316
  Class V2_ij   :        dE = -0.000584401134
  Class V0_ia   :        dE = -0.074688029120
  Class Vm1_a   :        dE = -0.002962355569
  Class V1_i    :        dE = -0.000241331405

 ---------------------------------------------------------------
         Total Energy Correction : dE = -0.17121281846205
 ---------------------------------------------------------------
         Reference  Energy       : E0 = -108.66619981448225
         Reference Weight        : W0 = 0.94765190644139
 ---------------------------------------------------------------
         Total Energy (E0+dE)    : E  = -108.83741263294431
 ---------------------------------------------------------------
```

在进入 CASPT2 迭代之前，程序会先输出 CASPT2-D 的结果。{cite}`caspt2` 出现侵入态时，残差方程可能不收敛，但程序仍会继续运行。因此，每次 CASPT2 计算都应检查收敛情况。本例使用小基组，未出现侵入态。

(fig:caspt2scan)=
```{figure} ../../images/n2_caspt2_scan.*

采用 CASSCF(6,6) 和 CASPT2 计算得到的 N$_2$ 分子势能面（def2-SVP 基组）。
```

{numref}`fig:caspt2scan` 中的 CASPT2 势能面与 FIC-NEVPT2 给出的势能面确实非常接近。FIC-NEVPT2 无需迭代，效率更高，也因没有侵入态而更稳健。图中还给出了 CASPT2-K 的结果，这一方法通常介于上述两种方法之间。正如预期，在解离极限处，参考波函数以开壳层特征为主，CASPT2-K 与 CASPT2 的偏差也最大。本例中三种方法的差异很小。但对于一些难以处理的体系，例如 CASPT2-K 论文中研究的铬二聚体，结果可能有显著差异。{cite}`caspt2k` 尽管存在不足，CASPT2 仍具有重要的历史地位，至今应用广泛。未来我们可能考虑进一步扩展，例如实现 (X)MS-CASPT2。{cite}`xmscaspt2`

(sec:modelchemistries.caspt2.keywords)=
## 关键词

```orca
%casscf
  ...

  MULT   1,3 # multiplicity block
  NRoots 3,2 # number of roots for the MULT blocks

  TrafoStep RI      # optional for RI approximation for CASSCF and CASPT2
  PTMethod  FIC_CASPT2  # canonical CASPT2 approach
            FIC_CASPT2K # CASPT2-K with revised H0

  # detailed settings (this is optional)
  PTSettings
    CASPT2_ishift 0.0    # imaginary level-shift
    CASPT2_rshift 0.0    # real      level-shift
    CASPT2_IPEAshift 0.0 # IPEA shift.
    MaxIter       20     # maximum for the CASPT2 iterations
    MaxDIIS       7      # maximum dimension of the DIIS expansion
    
    # intruder state warnings
    TSmallDenom   1e-2   # printing thresh for small denominators

    # general settings
    NThresh 1e-6  # FIC-CASPT2 cut off for linear dependencies
    D4Tpre  1e-12 # truncation of the 4-pdm
    D3Tpre  1e-14 # truncation of the 3-pdm
    EWIN  -3,1000 # Energy window for the frozencore setting fc_ewin

    # option to skip the PT2 correction for all states except for the ones
    # specified for a selected multiplicity block and root 
    # selectedRoots[block]  = root number counting from 0.
    selectedRoots[0]=0,1 # compute MULT=1 root=0,1 and skip all others.

    #CASPT2-K specific options
    TReg 1e-2 # default for the Tikhonov reguralization
  end

end
```
