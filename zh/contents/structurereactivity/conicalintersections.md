(sec:structurereactivity.conicalintersections)=
# 锥形交叉
```{index} 锥形交叉
```

可用常规几何优化算法寻找两个态（此处记为 I 和 J）之间锥形交叉缝上的极小点，但优化时需采用以下梯度 {cite}`maeda_updated_2010`：

$$\mathbf{g} = \mathbf{g'}_{diff}  + \mathbf{Pg}_{mean}$$
(eqn:structurereactivity.conicalintersections.gradient.total)=

其中，$\mathbf{g'}_{diff} = 2(E_I-E_J)(\partial E_I / \partial q - \partial E_J / \partial q)$ 平行于梯度差向量；$\mathbf{g}_{mean}$ 为两个态的平均梯度，$\mathbf{P}$ 为投影矩阵，用于消去梯度差方向（$\mathbf{x}$）和非绝热耦合方向（$\mathbf{y}$）上的分量：

$$
\mathbf{P} = \mathbf{1} - \mathbf{x x^T} - \mathbf{y y^T}
$$ (eqn:structurereactivity.conicalintersections.gradient.projection)

ORCA 提供三种求解方法，分述如下。

(sec:structurereactivity.conicalintersections.gradientprojection)=
## 梯度投影法

此方法即上文所述的梯度投影法。只要能得到态 I 与态 J 之间的非绝热耦合矩阵元（NACME），程序就会默认选用它。原则上，这是速度最快、精度最高的方法。可通过以下设置调用：

```orca
%conical
  Method Gradient_Projection  # or simply GP
end
```

注意：使用完整的梯度投影法时，启用 ETF（见 {numref}`sec:spectroscopyproperties.tddft.nacmes.etf`）可改善优化效果。

(sec:structurereactivity.conicalintersections.gradientprojectionnonacme)=
## 忽略 NACME 的梯度投影法

完全忽略非绝热耦合矩阵元，即得到上述方法的一种近似。该近似实质上相当于寻找势能面的交叉点。尽管最终的 $\Delta E_{IJ}$ 应为零，所得结构却未必是锥形交叉缝上的极小点。

```orca
%conical
  Method GP_NoNACME
end
```

(sec:structurereactivity.conicalintersections.updatedbranchingplane)=
## 分支平面更新法

先任选一个垂直于 $\mathbf{x}$ 的单位向量作为非绝热耦合矩阵元的初猜，再逐步更新该向量，类似于用 BFGS 方法更新 Hessian 矩阵 {cite}`maeda_updated_2010`。由 $\mathbf{x}$ 和 $\mathbf{y}$ 张成的分支平面随迭代逐渐逼近真实的分支平面，直至收敛。实践表明，该方法精度良好；无法获得 NACME 时，程序默认采用此方法。设置如下：

```orca
%conical
  Method UBP
end
```

此外，可通过以下设置更改优化所用的能量差 $\Delta E_{IJ}$ 阈值：

```orca
%conical
  ETol 1e-4 # default
end
```

(sec:structurereactivity.conicalintersections.example.groundexcited)=
## 示例：基态与激发态之间的锥形交叉

下面以乙烯的单重基态与第一单重激发态为例，说明如何优化两者之间的锥形交叉。

:::{note}
目前该功能仅支持 TD-DFT，后续版本将扩展其适用范围。具体选项详见 {ref}`sec:spectroscopyproperties.tddft`。
:::

:::{note}
虽然程序支持定位 TD-DFT 激发态与参考态之间的锥形交叉（CI），但不推荐用这种方式寻找基态与激发态之间的 CI，因为 TD-DFT 无法正确描述这类交叉，甚至会给出错误的交叉空间维数。建议采用自旋翻转 TD-DFT（SF-TD-DFT）：例如，以 $T_1$ 态作为参考态，将 $S_0$ 和 $S_1$ 都作为激发态计算（见下文）。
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

:::{tip}
通常可选取介于两个态各自优化结构之间的几何结构作为 CI 优化的初猜。若此法无效，可尝试通过扫描获得更好的初始结构。
:::

以下是 CI 优化的输出。基态与激发态的能量差列在 E diff. (CI) 一项中，可见两态的能量已足够接近，符合锥形交叉的要求。关于如何在该几何结构下计算非绝热耦合，见 {numref}`sec:spectroscopyproperties.tddft.nacmes.numnacme`。

```text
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
## 激发态之间锥形交叉缝上的极小点

类似地，同时指定 `IROOT` 和 `JROOT` 即可求取两个激发态之间锥形交叉缝上的极小点，如下所示。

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

(sec:structurereactivity.conicalintersections.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.32}\Y{0.68}
:::
(tab:structurereactivity.conicalintersections.keywords.simple)=
:::{flat-table} 锥形交叉优化的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `CI-OPT`
  - 启用锥形交叉优化

:::

:::{tabularcolumns} \Y{0.30}\Y{0.22}\Y{0.48}
:::
(tab:structurereactivity.conicalintersections.keywords.block)=
:::{flat-table} 锥形交叉优化的 `%conical` 输入块关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `Method`
  - `Gradient_Projection` or `GP`
  - 完整梯度投影法；可获得 NACME 时的默认方法

* -
  - `GP_NoNACME`
  - 忽略 NACME 的梯度投影法

* -
  - `UBP`
  - 分支平面更新法；无法获得 NACME 时的默认方法

* - `ETol`
  - `<real>`
  - CI 优化采用的能量差阈值

:::
