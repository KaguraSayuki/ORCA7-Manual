```{index} IRC
```

(sec:structurereactivity.irc)=
# 内禀反应坐标

内禀反应坐标（IRC）是一种特殊的最小能量路径，连接过渡态（TS）与从该过渡态沿下坡方向最先到达的中间体。因此，计算 IRC 可判断某个过渡态是否与给定的反应物和/或产物直接相连。ORCA 采用 Morokuma 等人提出的方法。{cite}`Morokuma:JCP1977` IRC 方法沿能量对核坐标的梯度追踪路径。由于过渡态处的梯度可忽略，首先需根据 Hessian 矩阵的本征模式对过渡态结构施加初始位移，以到达梯度不可忽略的区域。为得到初始位移，先将最低频模式（hessMode=0）的本征向量归一化，再乘以 Scale_Displ_SD（默认取值使预期能量变化为 Init_Displ_DE）。将所得位移向量分别乘以 +1 和 -1，再加到初始结构上，即得到正、反两个方向的初始位移。若用户指定下坡方向（例如接续先前未收敛的 IRC 计算），则假定梯度非零，因而不施加初始位移。

施加初始位移后，开始 IRC 迭代。每次迭代包含两个主要步骤，每个步骤又包含多次单点能和梯度计算：

1.  初始最速下降（SD）步：

    1.  将起始几何结构（G0）的梯度（grad0）归一化，再乘以 Scale_Displ_SD，将所得位移向量（SD1）施加到 G0 上。

2.  可选（若 SD_ParabolicFit 为 true）：若 SD1 使能量升高，则沿位移向量方向进行线搜索：

        1.  将 SD1 缩放至原来的 0.5 倍（SD2 = 0.5 x SD1），再加到 G0 上。

        2.  利用三个单点能（G0、施加 SD1 后的结构以及施加 SD2 后的结构）作抛物线拟合，求使能量最低的位移向量 SD3。SD3 与 SD1、SD2 同向，但长度可不同。

        3.  关键词 Interpolate_only 控制 SD3 的长度是否必须介于 0 与 SD1 的长度之间。启用此限制时，最大长度由 SD1 决定，最小长度为零。

    3.  在所得结构 G1（G0+SD1 或 G0+SD3）处计算梯度（grad1）。

2.  可选（若 Do_SD_Corr 为 true）：校正最速下降步：

    1.  根据 grad0 和 grad1 计算校正向量，对第一步 SD 位移（SD1 或 SD3）进行修正，使所得结构更接近 IRC。

    2.  将此向量归一化，再乘以 Scale_Displ_SD_Corr 与 SD1 或 SD3 长度的乘积，将所得位移向量（SDC1）施加到 G1 上。

    3.  可选（若 SD_Corr_ParabolicFit 为 true）：

        1.  若施加 SDC1 后能量升高，则将 SDC1 缩放至 0.5 倍（SDC2 = 0.5 x SD1）；若能量降低，则将 SDC1 缩放至 2 倍（SDC2 = 2 x SD1）。随后将 SDC2 加到 G1 上。

        2.  利用三个单点能（G1、施加 SDC1 后的结构以及施加 SDC2 后的结构）作抛物线拟合，求使能量最低的位移向量 SDC3。SDC3 与 SDC1、SDC2 同向，但长度可不同。

        3.  关键词 Interpolate_only 控制 SDC3 的长度是否必须介于 0 与 SDC1 的长度之间。启用此限制时，最大长度由 SDC1 决定，最小长度为零。

    4.  在所得结构 G2（G1+SDC1 或 G1+SDC3）处计算梯度（grad2）。

3.  检查新结构处的梯度是否收敛。

4.  可选（若 Adapt_Scale_Displ 为 true）：

    1.  若所得总步长小于 Scale_Displ_SD 的 0.5 倍，则将 Scale_Displ_SD 乘以 0.5。

    2.  若所得总步长大于 Scale_Displ_SD 的 2 倍，则将 Scale_Displ_SD 乘以 2。

    3.  Scale_Displ_SD 不得小于其初值的 1/16，也不得大于其初值的 4 倍。

## 基本用法

可使用以下关键词：

```orcainput
! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC 
* xyz 0 2
  C  -0.000   0.001   -0.000
  H   1.290   0.005   -0.006
  H  -0.330   1.050   -0.002
  H  -0.252  -0.532   -0.929
  H  -0.286  -0.545    0.911
  O   2.499   0.220    0.065
  H   2.509   1.085    0.525
*
```

:::{Note}
-   IRC 计算应使用与几何优化和频率计算相同的方法和基组。

-   IRC 关键词可单独使用，也可与 OptTS、ScanTS、NEB-TS、AnFreq 或 NumFreq 关键词配合使用。

-   默认情况下，IRC 程序会检查在 IRC 计算之前是否已计算过 Hessian 矩阵。若未计算过，且 %irc 块中也未指定 Hessian 矩阵，则在 IRC 计算开始时计算新的 Hessian 矩阵。

-   最终轨迹（\_IRC_Full_trj.xyz）合并了正向和反向路径，从一个端点延伸至另一个端点，可用于显示完整的 IRC。正向（\_IRC_F\_trj.xyz 和 \_IRC_F.xyz）及反向（\_IRC_B\_trj.xyz 和 \_IRC_B.xyz）的轨迹与 xyz 文件分别保存对应方向的 IRC 路径和最终几何结构。
:::

(sec:structurereactivity.irc.keywords)=
## 关键词
```orca
! IRC
%irc
   MaxIter    20
   PrintLevel 1   
   Direction  both # both - default
                   # forward
                   # backward
                   # down
 # Initial displacement  
   InitHess   read # by default ORCA uses the Hessian from AnFreq or NumFreq, or
                   # computes a new one
                   # read    - reads the Hessian that is defined via Hess_Filename
                   # calc_anfreq  - computes the analytic Hessian
                   # calc_numfreq - computes the numeric Hessian 
   Hess_Filename "h2o.hess"  # input Hessian for initial displacement, must be used
                             # together with InitHess = read
   hessMode   0  # Hessian mode that is used for the initial displacement. Default 0                
   Init_Displ_DE      # DE (default) - energy difference
                      # length       - step size
   Scale_Init_Displ 0.1 # step size for initial displacement from TS. Default 0.1 a.u.
   DE_Init_Displ    2.0 # energy difference that is expected for initial displacement 
                        #  based on provided Hessian (Default: 2 mEh)
 # Steps
   Follow_CoordType cartesian # default and only option
   Scale_Displ_SD       0.15  # Scaling factor for scaling the 1st SD step
   Adapt_Scale_Displ    true  # modify Scale_Displ_SD when the step size becomes 
                              # smaller or larger
   SD_ParabolicFit      true  # Do a parabolic fit for finding an optimal SD step
                              # length
   Interpolate_only     true  # Only allow interpolation for parabolic fit, not
                              # extrapolation
   Do_SD_Corr           true  # Apply a correction to the 1st SD step
   Scale_Displ_SD_Corr  0.333 # Scaling factor for scaling the correction step to 
                              # the SD step. It is multiplied by the length of the 
                              # final 1st SD step
   SD_Corr_ParabolicFit true  # Do a parabolic fit for finding an optimal correction
                              # step length
 # Convergence thresholds - similar to LooseOpt
   TolRMSG   5.e-4      # RMS gradient (a.u.)
   TolMaxG   2.e-3      # Max. element of gradient (a.u.)
 # Output options   
   Monitor_Internals # Up to three internal coordinates can be defined 
      {B 0 1}        # for which the values are printed during the IRC run.
      {B 1 5}        # Possible are (B)onds, (A)ngles, (D)ihedrals and (I)mpropers
   end 
 end
```

注意

-   当 direction=down（下坡）时，无需初始位移，因此也无需 Hessian 矩阵。
