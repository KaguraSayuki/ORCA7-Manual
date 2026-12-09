
```{index} 锥形交叉
```

(sec:structurereactivity.conicalintersections)=
# 锥形交叉

可用常规几何优化算法寻找两个态（此处记为 I 和 J）之间锥形交叉缝上的极小点，但优化时需采用以下梯度 {cite}`maeda_updated_2010`：

$$\mathbf{g} = \mathbf{g'}_{diff}  + \mathbf{Pg}_{mean}$$

其中，$\mathbf{g'}_{diff} = 2(E_I-E_J)(\partial E_I / \partial q - \partial E_J / \partial q)$ 平行于梯度差向量；$\mathbf{g}_{mean}$ 为两个态的平均梯度，$\mathbf{P}$ 为投影矩阵，用于消去梯度差方向（$\mathbf{x}$）和非绝热耦合方向（$\mathbf{y}$）上的分量：

$$\mathbf{P} = \mathbf{1} - \mathbf{x x^T} - \mathbf{y y^T}$$

ORCA 目前提供三种解决此问题的方法，下面分别介绍。

(sec:structurereactivity.conicalintersections.gradientprojection)=
## 梯度投影法

这就是上文所述的方法。只要能获得态 I 与态 J 之间的 NACME，程序就默认使用此方法。原则上，这是速度最快、精度最高的方法。可通过以下设置启用：

```orca
%CONICAL 
  METHOD GRADIENT_PROJECTION  #or simply GP
END
```

注意：使用完整的梯度投影法时，启用 ETF（见 {numref}`sec:spectroscopyproperties.tddft.nacmes.etf`）可改善优化效果。

(sec:structurereactivity.conicalintersections.gradientprojectionnoacme)=
## 不使用 NACME 的梯度投影法

完全忽略 NACME 即得到上述方法的一种近似。该方法本质上相当于寻找势能面交叉点。尽管最终的 $\Delta E_{IJ}$ 应为零，但找到的点未必是锥形交叉（CI）交缝空间内的极小点。

```orca
%CONICAL 
  METHOD GP_NONACME
END
```

(sec:structurereactivity.conicalintersections.updatedbranchingplane)=
## 分支平面更新法

该方法以垂直于 $\mathbf{x}$ 的任意单位向量作为 NACME 的初始猜测，再逐步更新，类似于用 BFGS 方法更新 Hessian 矩阵 {cite}`maeda_updated_2010`。由 $\mathbf{x}$ 和 $\mathbf{y}$ 定义的“分支平面”随迭代逐渐逼近真实平面，直至收敛。该方法已被证明具有较高精度，在无法获得 NACME 时为默认方法。可通过以下设置启用：

```orca
%CONICAL 
  METHOD UBP
END
```

此外，可通过以下设置更改优化所用的能量差 $\Delta E_{IJ}$ 阈值：

```orca
%CONICAL 
  ETOL 1e-4 #default
END
```

下面以乙烯的单重基态与第一单重激发态为例，说明如何优化两者之间的锥形交叉。

:::{Note} 目前这项功能仅支持 TD-DFT，适用范围将在
后续版本中。具体选项详见 {ref}`sec:spectroscopyproperties.tddft`。
:::

:::{Note}
虽然程序支持定位 TD-DFT 激发态与参考态之间的 CI，但不建议用这种方法寻找基态与激发态之间的 CI，因为 TD-DFT 无法正确描述这类 CI，甚至会给出错误的交叉空间维数。建议使用 SF-TD-DFT，例如以 $T_1$ 态为参考态，将 $S_0$ 和 $S_1$ 均作为激发态计算（*见下文*）。
:::

```orca
!B3LYP DEF2-SVP CI-OPT
%TDDFT IROOT 1 END
* xyz 0 1
C        0.595560237     -0.010483480     -0.000284187
C       -0.831313750      0.167231832      0.001482505
H       -1.381857976      0.227877089      0.963419721
H        1.265119434      0.874806815      0.006897459
H       -1.382258208      0.243775568     -0.959090898
H        1.027489724     -1.032962768     -0.008829646
*
```

:::{Tip}
进行 CI 优化时，通常可选用介于两个态各自优化结构之间的构型作为初始结构。若优化未能成功，可尝试通过扫描获得更好的初始结构。
:::

CI 优化结果见以下输出。基态与激发态之间的能量差标为 E diff. (CI)，其值已足够接近零，符合锥形交叉的特征。如何在该构型下计算非绝热耦合，见 {numref}`sec:spectroscopyproperties.tddft.nacmes.numnacme` 节。

```
                                    .--------------------.
              ----------------------|Geometry convergence|-------------------------
              Item                value                   Tolerance       Converged
              ---------------------------------------------------------------------
              Energy change       0.0000164283            0.0000050000      NO
              E diff. (CI)        0.0000025162            0.0001000000      YES
              RMS gradient        0.0000068173            0.0001000000      YES
              MAX gradient        0.0000136891            0.0003000000      YES
              RMS step            0.0000358228            0.0020000000      YES
              MAX step            0.0000821130            0.0040000000      YES
              ........................................................
              Max(Bonds)      0.0000      Max(Angles)    0.00
              Max(Dihed)        0.00      Max(Improp)    0.00
              ---------------------------------------------------------------------

              Everything but the energy has converged. However, the energy
              appears to be close enough to convergence to make sure that the
              final evaluation at the new geometry represents the equilibrium energy.
              Convergence will therefore be signaled now


                        ***********************HURRAY********************
                        ***        THE OPTIMIZATION HAS CONVERGED     ***
                        *************************************************


     --------------------------------------------------------------------------- 
                            Redundant Internal Coordinates

                             --- Optimized Parameters ---  
                               (Angstroem and degrees)

         Definition                    OldVal   dE/dq     Step     FinalVal
     ----------------------------------------------------------------------------
      1. B(C   1,C   0)                1.3254 -0.000005 -0.0000    1.3254
      2. B(H   2,C   1)                1.1270  0.000004 -0.0000    1.1270
      3. B(H   3,C   0)                1.1271 -0.000002  0.0000    1.1271
      4. B(H   4,C   1)                1.1271  0.000000 -0.0000    1.1271
      5. B(H   5,C   0)                1.1271 -0.000002  0.0000    1.1271
      6. A(H   3,C   0,H   5)          106.00  0.000001   -0.00    106.00
      7. A(C   1,C   0,H   5)          126.97 -0.000013    0.00    126.97
      8. A(C   1,C   0,H   3)          127.03  0.000011   -0.00    127.03
      9. A(C   0,C   1,H   4)          127.03  0.000013   -0.00    127.03
     10. A(H   2,C   1,H   4)          106.01 -0.000000    0.00    106.01
     11. A(C   0,C   1,H   2)          127.04  0.000009   -0.00    127.04
     12. D(H   2,C   1,C   0,H   5)    106.86 -0.000005    0.00    106.86
     13. D(H   4,C   1,C   0,H   3)    106.76 -0.000005    0.00    106.76
     14. D(H   4,C   1,C   0,H   5)    -73.62 -0.000004    0.00    -73.61
     15. D(H   2,C   1,C   0,H   3)    -72.76 -0.000005    0.01    -72.76

     ----------------------------------------------------------------------------
                  *******************************************************
                  *** FINAL ENERGY EVALUATION AT THE STATIONARY POINT ***
                  ***               (AFTER   12 CYCLES)               ***
                  *******************************************************
```

(sec:structurereactivity.conicalintersections.ciexcitedstates)=
## 激发态之间的 CI 极小点

类似地，同时指定 IROOT 和 JROOT 即可计算两个激发态之间的锥形交叉极小点，如下所示。

```orca
!B3LYP DEF2-SVP CI-OPT
%TDDFT IROOT 2
       JROOT 1
       #IROOTMULT TRIPLET would search in the triplet PES
       #SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT
       # (but remember to set the multiplicity as 3 instead of 1)
END
* xyz 0 1
C        0.595560237     -0.010483480     -0.000284187
C       -0.831313750      0.167231832      0.001482505
H       -1.381857976      0.227877089      0.963419721
H        1.265119434      0.874806815      0.006897459
H       -1.382258208      0.243775568     -0.959090898
H        1.027489724     -1.032962768     -0.008829646
*
```