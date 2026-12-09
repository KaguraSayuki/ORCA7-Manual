```{index} 过渡态
```

(sec:structurereactivity.optimization.transitionstate)=
# 过渡态搜索

## 过渡态搜索理论

ORCA 的过渡态搜索采用成熟的本征向量跟踪算法，使用 Baker 实现的分区有理函数优化（P-RFO）步 {cite}`baker1986comp`。该算法属于拟 Newton 型算法。

将能量的 Taylor 级数展开截断至二次项，得到：

$$E=E_{0} +g_{q}\,^{+}\Delta q_{q} +\frac{1}{2}\Delta q\, ^{+}\mathrm{H}_{q} \Delta q
$$ (eqn:200)

从当前点移向驻点的 Newton-Raphson 步为：

$$\Delta q=- \mathrm{H}_{q}^{-1} g_{q} =\sum{ -\frac{V_{i}^{+} g_{q} V_{i} }{b_{i} }}
$$ (eqn:201)

其中，$V_{i}$ 和 $b_{i}$ 分别是 Hessian 矩阵 $\mathrm{H}_{q}$ 的本征向量和本征值。这一步指向势能面上最近的驻点。根据当前点处势能面的曲率，该驻点可能是极小点，也可能是鞍点。

只需平移上式中 Hessian 矩阵的本征值 $b_{i}$，即可引导优化步趋向具有所需特征的驻点（其 Hessian 矩阵恰有一个负本征值）。过渡态搜索可分为两个优化问题：沿一个 Hessian 本征模式使能量极大化，沿其余 3$N-7(6)$ 个本征模式使能量极小化。为此引入两个不同的平移参数 $\lambda_{p}$ 和 $\lambda_{n}$。其中，$\lambda_{p}$ 用于沿其极大化的本征模式，$\lambda_{n}$ 用于平移其余待极小化模式的 Hessian 本征值。这样可选择沿任意模式极大化，而不限于本征值最小的模式。从与上述两个优化问题分别对应的 RFO 矩阵出发，可得到 $\lambda_{p}$ 和 $\lambda_{n}$ 满足的关系：

$$\lambda_{p} =\frac{1}{2}b_{k} +\frac{1}{2}\sqrt{ b_{k}^{2} +4F_{k}^{2} } \quad
\text{and} \quad \sum\limits_{i\ne k} { \frac{F_{i}^{2} }{\lambda_{n} -b_{i} } } = \lambda_{n}
$$ (eqn:202)

其中，$F_{i} =V_{i}^{+} g$ 为梯度 $g$ 沿 Hessian 本征模式 $V_{i}$ 的分量，$\lambda_{n}$ 需迭代求解。$\lambda_{n}$ 的解必须为负且小于 $b_{2}$（若跟踪的并非最低模式，则必须小于 $b_{1}$）。当 Hessian 矩阵有多个负本征值时，这些条件可能无法满足，因而需要修正 Hessian 矩阵。在 ORCA 的实现中，此时会对 Hessian 矩阵的对角元作平移或改变其符号。

确定平移参数后，按下式计算 P-RFO 步 $h$：

$$\Delta q_{k} = -\frac{\bar{{F} }_{k} V_{k} }{b_{k} -\lambda_{p} } \quad  \text{and} \quad \Delta q_{i} = -\frac{\bar{{F} }_{i} V_{i} }{b_{i} -\lambda_{n} } \quad \text{with} \quad i=1\dots n,\, \, \, i\ne k
$$ (eqn:203)

$$\Delta q=\sum\limits_{j=1}^n { \Delta q_{j} }
$$ (eqn:204)


(sec:structurereactivity.optimization.transitionstate.intro)=
## 过渡态搜索入门

如果能为过渡态（TS）提供合理的初始结构，可用 OptTS 和 ScanTS 关键词寻找相应的过渡态。本例采用前述势能面弛豫扫描中能量最高的结构：

```orca
! B3LYP SV(P) TightSCF SlowConv OptTS       
# performs a TS optimization with the EF-algorithm
# Transition state: H-atom abstraction from CH4 to OH-radical

%geom 
   Calc_Hess true  # calculation of the exact Hessian
                   #  before the first optimization step
end

* int 0 2
    C  0 0 0 0.000000   0.000   0.000
    H  1 0 0 1.285714   0.000   0.000
    H  1 2 0 1.100174 107.375   0.000
    H  1 2 3 1.100975 103.353 119.612
    H  1 2 3 1.100756 105.481 238.889
    O  2 1 3 1.244156 169.257  17.024
    H  6 2 1 0.980342 100.836  10.515
*
```

:::{Note}

-   需要有合理的过渡态初始结构。在几乎所有情况下，势能面弛豫扫描都有助于获得这样的结构（参见上例）。

-   与常规几何优化不同，过渡态优化需要精确 Hessian 矩阵、混合 Hessian 矩阵，或对选定的二阶导数作修正。

-   HF 和 SCF 方法支持解析 Hessian 计算，包括采用 RI 和 RIJCOSX 近似的情形；正则 MP2 也支持解析 Hessian 计算。

-   检查优化后结构的本征模式，确认只有一个虚频，并检查其对应的模式。可用 `orca_pltvib`（见 {ref}`sec:spectroscopyproperties.vib.animation`）或其他能够读取 ORCA 输出文件的可视化程序显示该模式。

-   若在过渡态优化过程中计算 Hessian 矩阵，结果将保存为 basename.001.hess。若多次重算，后续矩阵依次保存为 basename.002.hess、basename.003.hess，依此类推。

-   若使用混合 Hessian 矩阵，须在过渡态优化初期（完成前 3 至 5 个迭代周期后）仔细检查算法是否沿正确的模式搜索（见下方提示）。若模式有误，可通过 inhess read 关键词重新读入同一混合 Hessian 矩阵，并尝试用 `TS_Mode` 关键词指定其他目标模式（见下文）。
:::

上例中的过渡态模式具有局域性。在这种情况下，可用以下命令将弛豫扫描与过渡态优化直接结合：

```orca
! ScanTS
```

具体用法见下例：

```
! B3LYP SV(P) TightSCF SlowConv
! ScanTS 
# perform a relaxed surface scan and TS optimization
#  in one calculation
%geom 
     scan 
        B 1 0 = 2.0, 1.0, 15 
     end 
end
* int 0 2
 C     0   0   0   0.000000     0.000     0.000
 H     1   0   0   1.999962     0.000     0.000
 H     1   2   0   1.095870   100.445     0.000
 H     1   2   3   1.095971    90.180   119.467
 H     1   2   3   1.095530    95.161   238.880
 O     2   1   3   0.984205   164.404    27.073
 H     6   2   1   0.972562   103.807    10.843
*
```

:::{Note}

-   算法先执行弛豫扫描，越过能量最高点后停止扫描，选取能量最高的优化结构，计算能量对扫描坐标的二阶导数，最后进行过渡态优化。

-   若希望扫描越过最高点后继续进行直至最后一个扫描点，请设置：

```orca
%geom
  fullScan true # do not abort the scan with !ScanTS
end
```
:::

ORCA 的过渡态搜索采用拟 Newton 型 Hessian 本征模式跟踪算法。{cite}`schlegel1987ab,schlegel1995modern,schlegel1998encyclopedia,eckert1997comp,horn1991comp,baker1986comp,hess2008chem,harvey1998theor,li2002theor` 该算法沿一个本征模式（通常为最低模式）使能量极大化，沿 Hessian 矩阵的其余 $3N-7$(6) 个本征模式使能量极小化。

:::{Tip}

-   在优化早期即可检查搜索是否指向预期的过渡态。完成第一个优化步后，输出中会列出如下冗余内坐标信息：

```orca
---------------------------------------------------------------------------
                     Redundant Internal Coordinates
                        (Angstroem and degrees)
   Definition                Value    dE/dq     Step   New-Value comp.(TS mode)
----------------------------------------------------------------------------
 1. B(H  1,C  0)              1.2857  0.013136  0.0286    1.3143      0.58
 2. B(H  2,C  0)              1.1002  0.014201 -0.0220    1.0782
 3. B(H  3,C  0)              1.1010  0.014753 -0.0230    1.0779
 4. B(H  4,C  0)              1.1008  0.014842 -0.0229    1.0779
 5. B(O  5,H  1)              1.2442 -0.015421 -0.0488    1.1954      0.80
 6. B(H  6,O  5)              0.9803  0.025828 -0.0289    0.9514
 7. A(H  1,C  0,H   2)        107.38 -0.001418   -0.88    106.49
 8. A(H  1,C  0,H   4)        105.48 -0.002209   -0.46    105.02
 9. A(H  1,C  0,H   3)        103.35 -0.003406    0.08    103.43
10. A(H  2,C  0,H   4)        113.30  0.001833    0.35    113.65
11. A(H  3,C  0,H   4)        113.38  0.002116    0.26    113.64
12. A(H  2,C  0,H   3)        112.95  0.001923    0.45    113.40
13. A(C  0,H  1,O   5)        169.26 -0.002089    4.30    173.56
14. A(H  1,O  5,H   6)        100.84  0.003097   -1.41     99.43
15. D(O  5,H  1,C   0,H   2)   17.02  0.000135    0.24     17.26
16. D(O  5,H  1,C   0,H   4) -104.09 -0.000100    0.52   -103.57
17. D(O  5,H  1,C   0,H   3)  136.64  0.000004    0.39    137.03
18. D(H  6,O  5,H   1,C   0)   10.52  0.000078   -0.72      9.79
----------------------------------------------------------------------------
```
:::

Hessian 矩阵的每个本征模式都可表示为冗余内坐标的线性组合。表格最后一列标出了对所跟踪的上坡模式贡献较大的内坐标。列出的数值表示相应内坐标在过渡态本征向量中的分量大小，即该内坐标在构成过渡态模式的线性组合中所占的份额。因此，此时已可判断优化跟踪的模式是否正确。本例中所跟踪的模式正是所需的模式，因为我们关心的是 O5 从 C0 夺取 H1 的过程。

-   若希望跟踪最低本征值以外的模式，可通过 `TS_Mode` 关键词直接指定模式编号，也可指定一个应在该模式中占较大分量的内坐标。

:::{Tip}
-   搜索涉及断键的过渡态时，键长可能略大于成键判据的截断距离，使相应内坐标未被纳入冗余内坐标集，导致收敛缓慢甚至完全不收敛。为避免这种情况，可以定义参与过渡态搜索的活性原子区，例如由断裂键两端的原子组成。在自动生成内坐标时，程序会增大这些原子及其相邻原子的成键半径，使过渡态中正在断裂或形成的键更容易被识别。见下文关键词表中的 `TS_Active_Atoms` 和 `TS_Active_Atoms_Factor`。
:::

(sec:structurereactivity.optimization.transitionstate.hessian)=
### 过渡态计算所用的 Hessian 矩阵

用于极小化的简单初始 Hessian 矩阵不足以进行过渡态（TS）优化。过渡态优化寻找的是一阶鞍点，即势能面上沿过渡态模式方向曲率为负的点。过渡态模式也称为过渡态向量，是过渡态几何结构处 Hessian 矩阵唯一具有负本征值的本征向量。从初猜结构出发，ORCA 的过渡态优化算法需要沿过渡态模式向能量升高的方向移动。因此，初始结构应接近过渡态，初始 Hessian 矩阵也必须反映该处势能面的负曲率。简单的力场 Hessian 矩阵仅描述谐势，曲率为正，无法反映这一特征。

最直接的方法是先用弛豫扫描寻找合适的初猜结构，再在过渡态优化之前计算精确 Hessian 矩阵。由此可得到具有负本征值的过渡态本征向量（能否得到取决于初猜结构的质量），同时也可得到所有其他本征模式的精确力常数，这些力常数应为正。对于 HF、DFT 和 MP2，首选解析 Hessian 计算，详见振动频率一节（{ref}`sec:structurereactivity.frequencies`）。

如果只有梯度可用（典型例子是 CASSCF），数值计算精确 Hessian 矩阵非常耗时。相对于简单的力场 Hessian 矩阵，我们所需的特殊信息仅在于具有负本征值的过渡态模式，因此可以考虑是否有必要精确计算整个矩阵。

根据过渡态模式的性质，ORCA 提供两种加速 Hessian 计算的办法：构建混合 Hessian 矩阵，或计算单个内坐标对应的 Hessian 矩阵元。两者都以力场 Hessian 矩阵为基础，只精确计算其中一部分。如果过渡态模式高度局域，例如仅涉及一个键的断裂或形成，则可仅精确计算能量对构成过渡态模式的那个内坐标（正在形成或断裂的键长）的二阶导数。如果过渡态模式较复杂、较离域，例如协同质子转移反应，通常可使用混合 Hessian 矩阵，只对参与过渡态模式的原子数值计算二阶导数（详见 {ref}`sec:structurereactivity.optimization`）。在更复杂的情况下，如果这两种方法均不奏效，仍可用完整的精确 Hessian 矩阵启动过渡态优化。

数值频率计算的开销很大。可以先在较低理论水平或使用较小基组计算 Hessian 矩阵，再将其用作后续过渡态优化的输入：

```orca
%geom
  inhess   Read                   # this command comes with:
  InHessName "yourHessian.hess"   # filename of Hessian input file
end
```

另一种节省计算时间的办法是，仅对过渡态优化的关键原子计算精确 Hessian 矩阵元，其余部分采用近似值。这一选项尤其适用于大体系：如果过渡过程中只有分子的一小部分改变几何结构，就无需完整的精确 Hessian 信息。程序精确计算所选原子的耦合项，并用初始模型 Hessian 矩阵填充其余矩阵元：

```orca
%geom
  Calc_Hess true
  Hybrid_Hess {0 1 5 6} end   # calculates a Hybrid Hessian with
                              # exact calculation for atoms 0, 1, 5 and 6
end
```

对一些分子而言，过渡态附近的势能面形状很不适合采用 Newton-Raphson 步。此时可让 ORCA 每隔一定步数重新计算 Hessian 矩阵：

```orca
%geom
  Recalc_Hess  5   # calculate the Hessian at the beginning
                   # and recalculate it after 5,10,15,... steps
end
```

另一种办法是启用信赖半径更新。如果 Newton-Raphson 步的表现偏离预期，程序会缩小步长；如果势能面近似为二次曲面，则允许采用较大的步长：

```orca
%geom
  Trust 0.3 # Trust <0 - use fixed trust radius (default: -0.3 au)
            # Trust >0 - use trust radius update, i.e. 0.3 means: 
            # start with trust radius 0.3 and use trust radius update 
end
```

(sec:structurereactivity.optimizatiom.transitionstate.coords)=
### 过渡态优化的特殊坐标

-   搜索断键过程的过渡态时，冗余内坐标列表中可能没有与该键对应的内坐标，而纳入该坐标有助于加快收敛。在这种情况或其他情况下，均可在自动生成的冗余内坐标集合中添加或移除坐标（也可参见 TS_Active_Atoms 关键词）：

```orca
# add ( A ) or remove ( R ) internal coordinates
%geom
  modify_internal
      { B 10 0 A }      # add a bond between atoms 0 and 10
      { A 8 9 10 R }    # remove the angle defined
                        # by atoms 8, 9 and 10
      { D 7 8 9 10 R }  # remove the dihedral angle defined
  end                   # by atoms 7, 8, 9 and 10
end
```

## ScanTS 选项

对于较为局域的过渡态模式（仅涉及一个键长或一个键角，不涉及多个原子的协同运动），ORCA 提供 ScanTS 功能，在一次计算中完成弛豫扫描和过渡态优化。扫描结束后，算法选取扫描中能量最高的优化结构作为初猜，并选取其两侧相邻的结构，用于计算能量对扫描坐标的二阶导数。例如，如果第 4 个扫描点的结构能量最高，则用 `basename.004.xyz` 作为过渡态优化的初猜，用 `basename.003.xyz` 和 `basename.005.xyz` 计算二阶导数。在后续过渡态优化的第一步之前，程序计算这三个结构的能量和梯度，并将梯度转换到内坐标表示。随后对两侧结构（本例中为 003 和 005）的内坐标梯度作有限差分，得到扫描坐标对应的 Hessian 对角元。

为构建初始 Hessian 矩阵，程序先生成模型力场 Hessian 矩阵（仅对角元非零），再用精确计算的 Hessian 对角元替换模型矩阵中相应内坐标的对角元。

如果已经进行了常规弛豫扫描而未接着优化过渡态，仍可利用所得结构执行同样的操作。弛豫扫描总会为每个扫描点的优化结构生成 xyz 文件和 gbw 文件。可单独启动过渡态优化，以能量最高的结构作为起始结构。此外，还需通过 Hess_Internal 关键词提供上述两个相邻结构的文件（见下文），并指定需要计算 Hessian 对角元的内坐标（此前扫描的坐标）。这种精确 Hessian 计算仅适用于一个内坐标：

```orca
%geom
  Hess_Internal
     {B 1 0 C}               # previously scanned coordinate
     XYZ1 "scanName.003.xyz" # the xyz-files of the structures
     XYZ2 "ScanName.005.xyz" #  next to the highest energy point
     GBW1 "ScanName.003.gbw" # the gbw-files of the structures
     GBW2 "ScanName.005.xyz" #  next to the highest energy
                             # the gbw-files are optional
   end
end
```

对于其他内坐标，也可以直接修改内坐标 Hessian 矩阵的对角元，无需另作计算。只需指定数值，单位为 Eh/Bohr$^2$。

```orca
Hess_Internal
  {A 3 2 1 D 2.0} # define a diagonal Hessian value of
                  #  2 Eh/Bohr2 for the angle between
                  #  atoms 3 2 1
  {B 1 0 D -0.5}  # define a diagonal Hessian value of
                  #  -0.5 Eh/Bohr2 for the bond between
                  #  atoms 1 and 0
end
```

可以为多个内坐标指定这样的 Hessian 对角元；指定值将直接取代力场模型 Hessian 矩阵中的相应值。

(sec:structurereactivity.geomopt.hybridhess)=
## 混合 Hessian 矩阵

在过渡态优化中，可采用混合 Hessian 矩阵代替完整 Hessian 计算。只精确计算对优化重要的部分。为此将原子分为两类：与其他原子的耦合需要精确处理的原子（E），以及其耦合可近似处理的原子（A）。

第一步，在冗余内坐标下构建 Almloef 模型 Hessian 矩阵，并将其变换到笛卡尔坐标。该矩阵提供 A/A 原子对的二阶导数矩阵元。第二步，采用与数值频率计算相同的方法，数值计算 E/E 与 E/A 原子对之间的二阶导数矩阵元：

$$\frac{\boldsymbol{\Delta E} }{\Delta i_{B} \Delta j_{C} }=\frac{\boldsymbol{\Delta E} }{\Delta j_{C} \Delta i_{B} }=\frac{g_{j,C}^{i,B} -g_{j,C}^{eq.}}{displ.}
$$ (eqn:205)

其中：

|                 |                                                                                    |
|:----------------|:-----------------------------------------------------------------------------------|
| $i,j$           | x、y 或 z 方向                                                              |
| $B,C$           | E/E、E/A 或 A/E 原子对                                                             |
| $displ.$        | 位移大小                                                          |
| $g_{j,C}^{eq.}$ | 当前几何结构下原子 $C$ 沿 $j$ 方向所受的力                             |
| $g_{j,C}^{i,B}$ | 原子 $B$ 沿 $i$ 方向位移后，原子 $C$ 所受力在 $j$ 方向上的分量 |


(sec:structurereactivity.geomopt.partialhess)=
## 部分 Hessian 振动分析

ORCA 实现了 Li 和 Jensen 发表于 {cite}`li2002theor` 的部分 Hessian 振动分析（PHVA）方法，用于分析 QM/MM 优化所得结构的驻点性质。

```orca
# PHVA after a QM/MM optimization in the (dispersion-/PC-) field
# caused by the MM-atoms
! NumFreq
%LJCoefficients "temp.LJ" # file with the Lennard Jones
                          #  coefficients for dispersion interaction
                          # obtained from last QM/MM run
%pointcharges "temp.pc"   # file with the point charges for
                          #  electrostatic interaction
                          # obtained from last QM/MM run
 #
%freq
    PARTIAL_Hess {0 1 2}  # atoms which are "frozen" and which make
                          #  the boundary to the MM-system
     end
   end
```

:::{note}
-   此方法仅应用于 QM/MM 优化所得的结构，用以验证驻点性质和估算零点能（ZPE）。
:::

下面简述这一过程。在 PHVA 中，将体系分为 $B$（含 $n$ 个原子）和 $C$（含 $N-n$ 个原子）两部分。令原子集 $B$ 对应于化学变化发生的区域。部分 Hessian 矩阵按如下形式构建：

$$\begin{pmatrix}
K_{BB} & 0  \\
 0  & K_{CC}^{\varepsilon }\\
\end{pmatrix}
$$ (eqn:206)

其中：

$$K_{BB} \quad : x,y,z \quad \text{direction}$$

$$K_{CC}^{\varepsilon } =
\begin{pmatrix}
\varepsilon & 0 & 0 \\
 0 & \ddots & 0  \\
 0  & 0 & \varepsilon \\
\end{pmatrix}, \, \varepsilon =10^{-8} \, \text{au},
$$ (eqn:207)

这相当于令 $C$ 中原子的质量接近无穷大。

由此得到的本征值分为以下几组：

-   六个零本征值，其模式对应于整个分子的平动和转动。

-   $3(N - n) - 6$ 个小本征值（小于 1 cm$^{-1})$，相应模式主要对应区域 $C$ 的内部运动。

-   三个本征值（通常小于 10 cm$^{-1})$，相应模式主要对应区域 $C$ 相对于区域 $B$ 的运动。

-   $(3n - 3)$ 个本征值，其模式主要对应于 $B$ 与 $C$ 的相对运动以及区域 $B$ 内部的运动。


(sec:structurereactivity.optimization_ts.keywords)=
## 过渡态理论关键词

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.3}\Y{0.4}
:::

(tab:ts.options)=
:::{flat-table} 过渡态几何优化的 `%geom` 块输入关键词及选项
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项 / 取值
  - 说明
* - `OptTS`
  - 
  - 优化过渡态结构。用简单输入关键词 `!OptTS` 启用
* - `Scan`
  - 
  - 进行过渡态扫描时必须包含 `!ScanTS`。
* - 
  - `B 1 2 = v1, v2, N`
  - 分 N 步将原子 1 与原子 2 之间的键长从 v1 扫描至 v2。
* - 
  - `B 1 2 [v1 v2 ...]`
  - 按各步自定义的键长值扫描原子 1 与原子 2 之间的键长。
* - 
  - `A 1 2 3`
  - 扫描原子 1、2、3 构成的键角。
* - 
  - `D 1 2 3 4`
  - 扫描原子 1、2、3、4 构成的二面角。
* - `Simul_Scan`
  - `true`
  - 启用同步多维扫描（最多 3 个坐标）。
* - `FullScan`
  - `true`
  - 强制在过渡态优化前完成整个势能面扫描（`!ScanTS`）。
* - `TS_search`
  - `EF`
  - 使用本征向量跟踪法搜索过渡态。
* - `TS_Mode`
  - `{M 0}`
  - 跟踪本征向量 0（最低模式）。
* - 
  - `{B 0 1}`
  - 跟踪原子 0 与 1 之间的键。
* - 
  - `{A 2 1 0}`
  - 跟踪原子 2、1、0 构成的键角。
* - 
  - `{D 3 2 1 0}`
  - 跟踪原子 3、2、1、0 构成的二面角。
* - `TS_Active_Atoms`
  - `{ 1 2 3 }`
  - 参与过渡态的原子。例如，在质子转移中，包括质子及其受体和供体。
* - `TS_Active_Atoms_Factor`
  - `1.5`
  - 上述原子的成键截断距离所乘的因子。默认为 1.5，即增大 50%。
* - `inhess`
  - `unit`
  - 以单位矩阵作为初始 Hessian 矩阵启动优化。
* - 
  - `Read`
  - 从外部文件读取 Hessian 矩阵。需要指定 `InHessName`。
* - `InHessName`
  - `"filename.hess"`
  - 指定包含 Hessian 矩阵的文件（例如 `.hess`、`.opt`、`.carthess`）。
* - 
  - `Lindh`
  - 使用 Lindh 模型 Hessian 矩阵（仅适用于冗余坐标）。
* - 
  - `Almloef`
  - 使用 Almloef 模型 Hessian 矩阵。
* - 
  - `Schlegel`
  - 使用 Schlegel 模型 Hessian 矩阵。
* - 
  - `Swart`
  - 使用 Swart 和 Bickelhaupt 的模型 Hessian 矩阵。
* - 
  - `XTB0`
  - 使用 GFN0-xTB Hessian 矩阵。
* - 
  - `XTB1`
  - 使用 GFN1-xTB Hessian 矩阵。
* - 
  - `XTB2`
  - 使用 GFN2-xTB Hessian 矩阵。
* - 
  - `GFNFF`
  - 使用 GFN-FF Hessian 矩阵。
* - `Calc_Hess`
  - `true`
  - 在优化开始时计算数值 Hessian 矩阵。
* - `Recalc_Hess`
  - `5`
  - 每 5 个迭代周期重新计算 Hessian 矩阵。
* - `Hybrid_Hess`
  - `{0 1 5 6} end`
  - 对指定原子精确计算 Hessian 矩阵元，其余部分采用模型值。
* - `NumHess`
  - `true`
  - 请求计算数值 Hessian 矩阵。
* - `Hess_Internal`
  - `{A 3 2 1 D 2.0}`
  - 手动设置原子 3-2-1 所成键角对应的 Hessian 矩阵元（Eh/Bohr²）。
* - 
  - `reset 5`
  - 在 5 个迭代周期后重置 Hessian 矩阵中已修改的值。
* - 
  - `{B 1 0 C}`
  - 指定弛豫扫描后用于改进 Hessian 矩阵的坐标。
* - 
  - `XYZ1` `"scanName.003.xyz"`
  - 扫描最高点前一个点的结构文件。
* - 
  - `XYZ2` `"ScanName.005.xyz"`
  - 扫描最高点后一个点的结构文件。
* - 
  - `GBW1` `"ScanName.003.gbw"`
  - 扫描最高点前一个点的 GBW 文件（可选）。
* - 
  - `GBW2` `"ScanName.005.xyz"`
  - 扫描最高点后一个点的 GBW 文件（可选）。
* - `Update`
  - `Powell`
  - 使用 Powell 方法更新 Hessian 矩阵。
* - 
  - `Bofill`
  - 采用 Bofill 更新（过渡态优化的默认方法）。
* - 
  - `BFGS`
  - 使用 BFGS 更新（几何优化的默认方法）。
* - `HESS_Modification`
  - `Shift_Diag`
  - 平移 Hessian 矩阵的对角元（默认）。
* - 
  - `EV_Reverse`
  - 反转对角元的符号。
* - `HESS_MinEV`
  - `0.0001`
  - 允许的最小 Hessian 本征值。
* - `NResetHess`
  - `20`
  - 在 20 步后重建模型 Hessian 矩阵（仅适用于 BFGS）。
* - `NStepsInResetHess`
  - `5`
  - 构建新的模型 Hessian 矩阵时所用的历史步数。
* - `Trust`
  - `-0.3`
  - 使用固定信赖半径 0.3 au（负号表示固定）。
* - `modify_internal`
  - `{B 10 0 A}`
  - 添加原子 0 与 10 之间的键。
* - 
  - `{A 8 9 10 R}`
  - 移除原子 8、9、10 构成的键角。
* - 
  - `{D 7 8 9 10 R}`
  - 移除原子 7、8、9、10 构成的二面角。
:::
:::{raw} latex
\endgroup
:::
