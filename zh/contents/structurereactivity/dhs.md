```{index} Dewar-Healy-Stewart 法, 夹逼法; DHS
```
(sec:structurereactivity.dhs)=
# Dewar–Healy–Stewart 法
## 理论

除 [NEB](#sec:structurereactivity.neb) 法外，还可以采用 Dewar、Healy 和 Stewart 提出的 DHS 法估算一阶鞍点的几何结构 {cite}`Stewart1983`。与 NEB 一样，DHS 也是一种双端方法，从优化后的反应物和产物几何结构出发，寻找化学反应的过渡态。

在 DHS 法中，两个端点结构逐步向彼此靠近，并在此过程中进行约束几何优化，使两个结构从两侧逐步夹逼一阶鞍点。

{numref}`fig:dhs-ex` 展示了 DHS 法的原始算法。计算从两个初始几何结构出发，分别记为 RB（反应物分支）和 PB（产物分支）。每次 DHS 迭代包含两个阶段：

I. 几何形变：
    将能量较低的结构（本例中的 RB）向能量较高的结构（PB）移动，得到新的几何结构 RB1′。

II. 约束优化：
    固定形变后的结构 RB1′ 与 PB 之间的距离，对 RB1′ 进行优化，得到一对新的结构（PB–RB1），作为下一次 DHS 迭代的起点。

(fig:dhs-ex)=
:::{figure} ../../images/dhs-ex.*

二维势能面上的 DHS 算法示意图。图 I–IV 依次展示了从初始反应物（RB）和产物（PB）几何结构出发，在迭代过程中得到的各组构型。

:::

每次迭代都选取能量较低的结构，使之形变，再以另一结构为支点进行约束优化。例如，在 DHS 的第二步（{numref}`fig:dhs-ex`，III），由 RB1 得到 RB2；在第三步（{numref}`fig:dhs-ex`，IV），PB 的能量已低于 RB2，因此由 PB 得到 PB1。

经过若干次迭代，反应物分支和产物分支的两个结构逐渐靠近，最终从两侧夹逼一阶鞍点。

与 NEB 相比，DHS 法的主要优点是只需两个几何结构便可估计过渡态，而且每次迭代只需对其中一个结构求能量和梯度。然而，原始 DHS 算法在每一步都要完成一次约束几何优化，需要多次求梯度，计算成本可能很高。

ORCA 采用改进的 DHS 方案来降低这部分开销。在缩短结构间距离的步骤中，采用依赖于映像的成对势（IDPP）法 {cite}`IDPP2014` 取代线性插值。此外，每一步只依据势能面的局部二次近似（LQA）进行一步弛豫，在 LQA 信赖域内执行多次微迭代，无需完成整个约束优化过程。

这样，每次 DHS 迭代所需的能量和梯度求值次数显著减少，提高了算法的整体效率。

```{index} Dewar-Healy-Stewart 法, 夹逼法; DHS 优化
```
(sec:structurereactivity.optimization.dhs)=
## 使用 Dewar-Healy-Stewart 法进行优化

(sec:structurereactivity.optimization.dhsstandar)=
### DHS 的标准用法

与 NEB 类似，最简单的 DHS 计算只需要反应物和产物的几何结构。通过标准输入坐标给出一个结构，在 `%dhs` 块中指定另一个结构。

```orca
!DHS # or !DHS-TS (see below) 

%dhs
 product "p.xyz"
end

*xyzfile 0 1 r.xyz

```

DHS 计算开始时，输出的表头会列出本次计算采用的全部参数和选项。

```orca
--------------------------------------------------------------------------------
                                DHS Calculation
--------------------------------------------------------------------------------

DHS Settings:
  Max. no of cycles (MaxIter)         .... Distance based
  Disp. type                          .... IDPP
    IDPP images                       .... 100
  Geometry optimization Steps         .... 1  
  Steep Lenght                        .... 0.400 bohr
  Fine Steep Length                   .... 0.050 bohr
  Reading Products geometry from      .... p.xyz
  Optimize Initial Geometries         .... NO
  Max. no of LQA micro cycles         .... 10000
  LQA Step size scale                 ....  1.0000e-02
  LQA Step size threshould            ....  1.0000e-05
  Initial Reactant Hessian            .... Compute analytically
  Initial Product Hessian             .... Compute analytically
  Update Hessian method               .... Bofill
  Update freq.                        .... Double
  Max Trust Region                    ....  2.0000e-01

Convergence Tolerances:
  RMSD Steep                          .... -4.0000e-01 bohr
  RMSD Fine Steep                     .... -4.0000e-01 bohr
  Dist. Steep                         ....  1.4000e+00 bohr
  Dist. Fine Steep                    ....  8.0000e-01 bohr
   
Keep redirected files                 .... NO
Storing Reactant trajectory in        .... dhs_reactant_ev.xyz
Storing Product trajectory in         .... dhs_product_ev.xyz
Storing TS Guess in                   .... dhs_DHS_TS.xyz
```

随后分别计算反应物和产物几何结构的单点能，比较两者的能量。DHS 第一步选取能量较低的结构进行形变。

在 DHS 的每一步，程序都会输出反应物分支和产物分支各自的能量，以及两个几何结构之间的距离和均方根偏差（RMSD）。

```orca
---------------------------------------------------------------
                        DHS OPTIMIZATION
---------------------------------------------------------------

Moving Reactant
------------------------------------------------------------------------
DHS Step: 0 StepSize:  4.0000e-01
         Energy Rbranch     -14.459925904750 Energy Pbranch     -14.459942517040
         RMSD  1.2298e+00 Dist  3.4783e+00
------------------------------------------------------------------------

...

Moving Products
------------------------------------------------------------------------
DHS Step: 1 StepSize:  4.0000e-01
         Energy Rbranch     -14.459925904750 Energy Pbranch     -14.456909139710
         RMSD  1.0867e+00 Dist  3.0736e+00
------------------------------------------------------------------------

...

Moving Products
------------------------------------------------------------------------
DHS Step: 2 StepSize:  4.0000e-01
         Energy Rbranch     -14.457124865570 Energy Pbranch     -14.456909139710
         RMSD  9.4841e-01 Dist  2.6825e+00
------------------------------------------------------------------------

...

DHS Step: 5 StepSize:  4.0000e-01 
         Energy Rbranch     -14.429064622070 Energy Pbranch     -14.446205143190
         RMSD  5.2237e-01 Dist  1.4775e+00
------------------------------------------------------------------------

...

DHS Step: 6 StepSize:  5.0000e-02 
         Energy Rbranch     -14.429064622070 Energy Pbranch     -14.426141385750
         RMSD  3.8016e-01 Dist  1.0753e+00
------------------------------------------------------------------------

...

DHS Step: 11 StepSize:  5.0000e-02 
         Energy Rbranch     -14.421695702300 Energy Pbranch     -14.420623602820
         RMSD  2.9026e-01 Dist  8.2099e-01
------------------------------------------------------------------------

...

DHS Step: 12 StepSize:  5.0000e-02 
         Energy Rbranch     -14.418642580050 Energy Pbranch     -14.420623602820
         RMSD  2.7267e-01 Dist  7.7124e-01


```
如上面的输出所示，DHS 使用两种步长和两个收敛阈值。当反应物与产物分支之间的距离大于 `StepThresh`（若指定 RMSD 判据，则使用 `RMSDStepThresh`）时，每个 DHS 步骤将两结构之间的距离缩短一个 `Stepsize`（默认 0.40 bohr）。当距离小于 `StepThresh` 时，算法改用 `FineStepsize` 步长（默认 0.05 bohr），直至达到最终收敛阈值 `ConvThresh`（若指定 RMSD 判据，则使用 `RMSDConvThresh`）。此时选取能量较高的结构作为一阶鞍点的最佳候选结构，存入 `_DHS_TS.xyz`。

```orca
                      *************************************************
                      ***               TS CANDIDATE                ***
                      *************************************************
---------------------------------
CARTESIAN COORDINATES (ANGSTROEM)
---------------------------------
  C      0.083114    0.013799   -0.496089
  C     -0.078141    0.022132    0.977579
  O      1.167648   -0.107967   -1.078581
  O     -0.887276    0.090193   -1.358321
  H     -0.002749   -0.022615   -2.067160
  H     -1.045440    0.401505    1.287349
  H      0.034938   -1.006316    1.321258
  H      0.727905    0.609270    1.413965
```

此外，`_reactant_ev_trj.xyz` 和 `_product_ev_trj.xyz` 分别保存每个 DHS 步骤所得的反应物分支和产物分支几何结构。

:::{Note}

-   DHS 根据两个结构各自的能量决定移动哪一个。因此，如果初始结构收敛得不够好，算法可能始终只移动一个分支，使它一路逼近另一个结构。

-   DHS 以映像间的距离定义收敛。因此，只要总位移（DHS 步数 × 步长）超过两个结构之间的初始距离，就一定会达到收敛判据。但所得一阶鞍点候选结构的质量取决于弛豫步骤能否使两个结构足够接近最小能量路径。

:::

(sec:structurereactivity.optimization.dhsts)=
### 使用 DHS 进行过渡态优化

与 NEB 类似，可使用 `!DHS-TS` 关键词将 DHS 与过渡态优化相结合。
在这种情况下，标准 DHS 计算结束后，程序会计算初始 Hessian 矩阵，并从 DHS 得到的一阶鞍点候选结构出发，自动执行过渡态优化。

```orca
                       *****************************
                       * Geometry Optimization Run *
                       *****************************

Geometry optimization settings:
Update method            Update   .... Bofill
Choice of coordinates    CoordSys .... (2022) Redundant Internals
Initial Hessian          InHess   .... Read
Max. no of cycles        MaxIter  .... 50

Convergence Tolerances:
Energy Change            TolE     ....  5.0000e-06 Eh
Max. Gradient            TolMAXG  ....  3.0000e-04 Eh/bohr
RMS Gradient             TolRMSG  ....  1.0000e-04 Eh/bohr
Max. Displacement        TolMAXD  ....  4.0000e-03 bohr
RMS Displacement         TolRMSD  ....  2.0000e-03 bohr
Strict Convergence                .... False
```

如需进一步调整过渡态优化，可直接在 `%geom` 块中设置，详见[过渡态搜索](#sec:structurereactivity.optimization.transitionstate)。


```{index} Dewar-Healy-Stewart 法, 夹逼法; DHS 关键词
```
(sec:structurereactivity.dhs.keywords)=
## 关键词汇总

```orca
! DHS                                # Perform DHS calculation
! DHS-TS                             # DHS calculation followed by TS optimization

%dhs
  # =========================
  # Basic settings
  # =========================
  Product           "product.xyz"    # Product structure (mandatory input)
  PrintLevel        1                # Output verbosity (1 = normal, up to 4 = detailed)

  # =========================
  # Initial geometries
  # =========================
  InitialDist       -1.0             # If > 0.0, generate IDPP band and select initial geometries
  OptimizeInitials  false            # Optimize reactant and product before DHS
  UseGstep          true             # Use ORCA Gstep optimizer (else LQA relaxation)
  PivotInitials     false            # Keep reactant-product distance fixed (only if UseGstep = false)

  # =========================
  # Optimization parameters
  # =========================
  MaxIter           -1               # Max DHS iterations (<0 = automatic detection)
  StepSize          0.40             # Step size for reducing image distance
  FineStepSize      0.05             # Step size below StepTHRESH/RMSDStepTHRESH
  LQAMIters         10000            # Max LQA microiterations
  LQAThresh         1.0e-5           # LQA convergence threshold
  LQATrust          0.2              # LQA trust radius
  LQASZScale        0.01             # LQA step scaling factor

  # =========================
  # Geometry distortion method
  # =========================
  DispType          IDPP             # Options: IDPP (default) | Linear
  NIDPP             100              # Number of IDPP images

  # =========================
  # LQA Hessian settings
  # =========================
  InHess            Analytical       # Initial Hessian:
                                     # HUnit | HLindh | HAlmloef | HSchlegel | HSwart

  LQAHess           LQACalc_BofillUpdate   # Hessian update method:
                                           # LQACalc_ANFreq | LQACalc_NUMFreq
                                           # LQACalc_RuedenbergUpdate
                                           # LQACalc_MSUpdate
                                           # LQACalc_PBSUpdate

  HessDUpdate       true             # Additiona Hessian update after DHS pivoted optimization

  # =========================
  # TS refinement
  # =========================
  InterpolateTS     false            # Interpolate TS between final DHS geometries
  DWINEBCIMS        100              # DWI-NEB-CI interpolation steps (0 = IDPP)
  DWINEBCI_MAXF     0.01             # Force threshold for DWI-NEB-CI

  # =========================
  # Convergence thresholds
  # =========================
  StepThresh        0.8              # Distance threshold (Bohr) to switch to FineStepSize
  RMSDStepThresh   -0.4              # RMSD threshold to switch to FineStepSize
  ConvThresh        2.0e-3           # Distance convergence tolerance (Bohr)
  RMSDConvThresh   -0.4              # RMSD convergence tolerance

  # =========================
  # Gstep convergence settings
  # =========================
  CONVERGENCE       NORMAL           # Options: NORMAL | LOOSE | TIGHT | VERYTIGHT

  TolE              5e-6             # Energy change threshold (a.u.)
  TolRMSG           1e-4             # RMS gradient threshold (a.u.)
  TolMaxG           3e-4             # Max gradient threshold (a.u.)
  TolRMSD           2e-3             # RMS displacement threshold (a.u.)
  TolMaxD           4e-3             # Max displacement threshold (a.u.)

end

```


