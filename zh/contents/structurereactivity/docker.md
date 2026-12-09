(sec:structurereactivity.docker)=
```{index} DOCKER, 自动对接
```
# DOCKER：自动对接算法

化学和物理学中的许多重要现象都发生在分子彼此相互作用时。给定两个分子，怎样摆放它们才能得到相互作用最有利的“位姿”？这正是 ORCA DOCKER 试图回答的问题。这里的对接是指将两个体系组合起来，寻找其最有利的相互作用方式。

:::{note}
相比 ORCA 6.0，ORCA 6.1 中 DOCKER 的速度与精度均有显著提升。所得结果也可能因此发生变化，原因在于对接精度得到了提高。
:::

(sec:structurereactivity.docker.waterdimer)=
## 示例 1：简单的水二聚体

先看一个简单的例子。给定两个水分子，如何找到最优的二聚体结构？使用 DOCKER，只需如下输入：

```orcainput
!xTB

%docker Guest "water.xyz" end

*XYZ 0 1
O  -2.13487    2.63905   -0.01809
H  -1.16698    2.61938    0.02397
H  -2.41372    2.24598    0.82256
*
```

`water.xyz` 是一个包含同一水分子结构的 `.xyz` 文件。可以在注释行（默认是第二行）依次指定电荷和自旋多重度：

```orca
3
0 1
O  -2.13487    2.63905   -0.01809
H  -1.16698    2.61938    0.02397
H  -2.41372    2.24598    0.82256
```

常规 ORCA 输入中给出的分子作为主体；客体结构始终通过 `Guest` 从外部文件读入。

输出开头如下：

```orca
                               ***************
                               * ORCA Docker *
                               ***************

Reading guests from file             water.xyz
Number of structures read from file  1
Charge and multiplicity of guest     from file
Docking approach                     independent
Docking level                        normal
Optimizing host                      .... -5.070544 Eh
Optimizing guest                     .... -5.070544 Eh
```

程序先列出客体结构文件名、读入的结构数及其他信息，然后优化主体与客体，默认使用 GFN2-XTB。本例中两者是相同的分子。

:::{note}
如果未给出自旋多重度和电荷，程序假定客体为中性闭壳层体系。
:::

:::{note}
DOCKER 目前**仅**支持 GFN-XTB、GFN-FF、SURFF 和 [`ExtOpt`](sec:structurereactivity.optimization.externalmethods) 方法，前三种可与 ALPB 溶剂化模型配合使用。后续将扩展至其他方法。
:::

接下来输出一些附加信息，详见 {ref}`sec:structurereactivity.docker.output`：

```orca
Starting Docker
---------------
Guest structure                      .... structure number 1
Guest charge and multiplicity        .... (0 , 1)
Final charge and multiplicity        .... (0 , 1)
PES used for swarm intelligence      .... CDP
Setting random seed                  .... done
Creating spatial grid
   Grid Max Dimension                5.50 Angs
   Angular Grid Step                 32.73 degrees
   Cartesian Grid Step               0.50 Angs
   Points per Dimension              11 points
Initializing workers
   Population Density                0.50 worker/Ang^2
   Population Size                   57
Swarm intelligence search
   Minimization Algorithm            mutant particle swarm
   Min, Max Iterations               (3 , 10)
```

随后开始实际对接，经过若干次迭代后停止：

```orca
   Iter   Emin          avDE         stdDE            Time
          (Eh)       (kcal/mol)    (kcal/mol)        (min)
   -------------------------------------------------------

       1 -10.147462     2.756033     1.821981         0.03
       2 -10.147462     2.121389     1.610208         0.03
       3 -10.148583     2.313606     1.365227         0.03
       4 -10.148583     1.846998     1.188680         0.02
       5 -10.148583     1.587332     1.168207         0.02
No new minimum found after 3 (MinIter) steps.
```

此阶段的目的是尽量多地收集局部极小点，为不同结构间各种可能的相互作用方式获得初猜。为此，程序允许两个结构分别进行部分优化；这一阶段并不搜索主体或客体各自的多个构象。

收集所有候选解后，从中选取一部分进行最终的完整优化：

```orca
Running final optimization
   Maximum number of structures      7
   Minimum energy difference         0.10 kcal/mol
   Maximum RMSD                      0.25 Angs
   Optimization strategy             regular
   Coordinate system                 redundant 2022
   Fixed host                        false

   Struc   Eopt       Interaction Energy       Time
           (Eh)               (kcal/mol)      (min)
   ------------------------------------------------

    1      -10.149006          -4.968378       0.01
    2      -10.149005          -4.967965       0.01
    3      -10.149007          -4.968825       0.01
    4      -10.149007          -4.968641       0.01
    5      -10.149007          -4.968743       0.01
    6      -10.149006          -4.968116       0.01
    7      -10.149007          -4.968678       0.01
```

输出还会自动列出 `Interaction Energy`（相互作用能），即最终复合物能量减去主体和客体各自能量之和。相互作用能最低的最优结构保存至 `Basename.docker.xyz`。如需查看其余结构，可在 `Basename.docker.struc1.all.optimized.xyz` 中找到，输出说明如下：

```orca
All optimized structures saved to  :      Basename.docker.struc1.all.optimized.xyz

-------------------------------------
LOWEST INTERACTION ENERGY:  -4.968825 kcal/mol (structure 3)
-------------------------------------

(...)

The lowest energy structure was 1, with energy -10.149007.
Docked structures saved to    Basename.docker.xyz
```

:::{note}
文件名 `Basename.docker.struc1.all.optimized.xyz` 中的 `struc1` 表示这是第一个参与对接的客体。后文还会介绍多个客体的对接，这一编号用于组织相应的输出文件。
:::

至此计算完成。将结果可视化即可看到预期的结构：

(fig:structurereactivity.docker.waterdimer.figure)=
:::{figure} ../../images/docker_water_dimer.*
:width: 70%
在 GFN2-XTB 势能面上找到的最终水二聚体结构。
:::

(sec:structurereactivity.docker.uracildimer)=
## 示例 2：尿嘧啶二聚体

再看一个稍复杂的例子：尿嘧啶二聚体。

```orcainput
! xTB Pal16

%docker Guest "uracil.xyz" end

*XYZ 0 1
N    -0.2707028    0.7632994    1.0276159
H    -0.5957915    1.3097757    1.8163465
C    -0.3386212    1.3810817   -0.2276640
O    -0.7270425    2.5346295   -0.3329857
N     0.3638189   -1.2896563    0.1949192
H     0.0796815    0.9143946   -2.3190044
C     0.3781329   -0.7736192   -1.0714063
H     0.6499130   -1.4675080   -1.8526542
C     0.0669084    0.5154897   -1.3194961
H     0.4818502   -2.2779688    0.3498201
C    -0.0016589   -0.5616540    1.3117092
O    -0.0864879   -1.0482643    2.4227999
*
```

与前面的水分子示例一样，`uracil.xyz` 中给出的是同一个尿嘧啶结构。

本例得到的结果更加多样，有许多不同的对接位姿进入最终优化：

```orca
   Struc   Eopt       Interaction Energy       Time
           (Eh)               (kcal/mol)      (min)
   ------------------------------------------------

    1      -49.248577         -11.723457       0.08
    2      -49.250442         -12.893758       0.08
    3      -49.245624          -9.870339       0.03
    4      -49.252991         -14.493130       0.06
    5      -49.248470         -11.656256       0.05
    6      -49.259335         -18.474228       0.05
    7      -49.259269         -18.432902       0.08
    8      -49.254913         -15.699019       0.03
    9      -49.254927         -15.708244       0.03
   10      -49.241672          -7.390198       0.02
   11      -49.246534         -10.441269       0.03
```

结果表明，编号为 6 的结构具有最低的相互作用能：

```orca
-------------------------------------
LOWEST INTERACTION ENERGY: -18.474228 kcal/mol (structure 6)
-------------------------------------
```

下图给出了所得结构及其相对能量：

(fig:structurereactivity.docker.uracildimer.figure)=
:::{figure} ../../images/docker_uracil.*
DOCKER 生成的尿嘧啶二聚体结构（已去除重复结构）及其相对能量，单位为 kcal/mol。
:::

:::{note}
最终优化后可能出现重复结构。目前程序**不会**自动去除重复结果；本例中已手动去重。
:::

:::{important}
`Pal16` 标志表示 XTB 将并行运行。若让 ORCA DOCKER 的多个工作进程分别承担对接任务，则可显著提高并行效率。后续版本将实现这种更高效的并行方式。
:::

(sec:structurereactivity.docker.repeatguest)=
## 示例 3：多次添加同一种客体

假设要依次添加多个相同的客体，例如在尿嘧啶周围逐个加入三个水分子，可使用如下输入：

```orcainput
! xTB Pal16

%docker
    Guest        "water.xyz"
    NRepeatGuest 3
end

*XYZ 0 1
N    -0.2707028    0.7632994    1.0276159
H    -0.5957915    1.3097757    1.8163465
C    -0.3386212    1.3810817   -0.2276640
O    -0.7270425    2.5346295   -0.3329857
N     0.3638189   -1.2896563    0.1949192
H     0.0796815    0.9143946   -2.3190044
C     0.3781329   -0.7736192   -1.0714063
H     0.6499130   -1.4675080   -1.8526542
C     0.0669084    0.5154897   -1.3194961
H     0.4818502   -2.2779688    0.3498201
C    -0.0016589   -0.5616540    1.3117092
O    -0.0864879   -1.0482643    2.4227999
*
```

程序将 `water.xyz` 中的客体添加三次，每次都以上一步的最优复合物为主体。三个步骤的结果分别写入 `Basename.docker.struc1.all.optimized.xyz`、`Basename.docker.struc2.all.optimized.xyz` 和 `Basename.docker.struc3.all.optimized.xyz`。最终结果仍写入 `Basename.docker.xyz`，同时还会生成 `Basename.docker.build.xyz`，其中依次保存每轮迭代后的最优结果。

从 `Basename.docker.xyz` 读取的结果如下：

(fig:structurereactivity.docker.repeatguest.figure)=
:::{figure} ../../images/docker_water_cumulative.*
:width: 70%
三个客体逐次累积对接所得的结构。
:::

:::{note}
默认情况下，主体始终参与优化。可用 `%docker FixHost true end` 固定主体。
:::

(sec:structurereactivity.docker.bestguest)=
## 示例 4：寻找最佳客体

另一种常见需求是：给定一组客体或同一客体的多个构象（见 {ref}`sec:structurereactivity.GOAT`），从中找出“最佳客体”，即相互作用能最低者。

为此，只需提供一个含多个结构的 XYZ 文件。DOCKER 会逐一尝试对接该文件中的所有结构：

```orcainput
!xTB

%docker Guest "uracil_water.xyz" end

*xyz 0 1
N    -0.2707028    0.7632994    1.0276159
H    -0.5957915    1.3097757    1.8163465
C    -0.3386212    1.3810817   -0.2276640
O    -0.7270425    2.5346295   -0.3329857
N     0.3638189   -1.2896563    0.1949192
H     0.0796815    0.9143946   -2.3190044
C     0.3781329   -0.7736192   -1.0714063
H     0.6499130   -1.4675080   -1.8526542
C     0.0669084    0.5154897   -1.3194961
H     0.4818502   -2.2779688    0.3498201
C    -0.0016589   -0.5616540    1.3117092
O    -0.0864879   -1.0482643    2.4227999
*
```

本例的 `uracil_water.xyz` 文件如下：

```orca
3
0 1
O  -2.13487    2.63905   -0.01809
H  -1.16698    2.61938    0.02397
H  -2.41372    2.24598    0.82256
12
0 1
N    -0.2707028    0.7632994    1.0276159
H    -0.5957915    1.3097757    1.8163465
C    -0.3386212    1.3810817   -0.2276640
O    -0.7270425    2.5346295   -0.3329857
N     0.3638189   -1.2896563    0.1949192
H     0.0796815    0.9143946   -2.3190044
C     0.3781329   -0.7736192   -1.0714063
H     0.6499130   -1.4675080   -1.8526542
C     0.0669084    0.5154897   -1.3194961
H     0.4818502   -2.2779688    0.3498201
C    -0.0016589   -0.5616540    1.3117092
O    -0.0864879   -1.0482643    2.4227999
```

文件中先列出水分子，再列出尿嘧啶分子。程序先添加水，再添加尿嘧啶，但两次对接分别独立进行。输出开头略有不同：

```orca
                               ***************
                               * ORCA Docker *
                               ***************

Reading guests from file             uracil_water.xyz
Number of structures read from file  2
Charge and multiplicity of guests    from file
Docking approach                     independent
Docking level                        normal
```

这次程序从文件中读入两个结构，`Docking approach` 标记为 `independent`，表示各结构分别独立对接。

全部计算结束后的输出如下：

```orca
-------------------------------------
LOWEST INTERACTION ENERGY: -18.482854 kcal/mol (structure 6)
-------------------------------------

Total time for docking:       4.84 minutes

The lowest energy structure was 2, with energy -49.259349.
Docked structures saved to    Basename.docker.xyz
```

结构 2（尿嘧啶）的相互作用能最低，表明其与主体的相互作用强于水分子。文件 `Basename.docker.xyz` 将包含所有最终结构，按相互作用能排序。

(fig:structurereactivity.docker.bestguest.figure)=
:::{figure} ../../images/docker_independent.*
:width: 70%
水和尿嘧啶分别与一个尿嘧啶主体分子独立对接。
:::

:::{note}
默认情况下，对接使用固定的随机数种子，在同一台机器上重复计算应总能得到相同结果。若希望对接完全随机，可添加 `%docker RandomSeed true end`。
:::

:::{note}
如需用速度更快的 GFN-FF 代替 GFN2-XTB，可使用 `!Dock(GFN-FF)`。如需进一步加快对接并接受较低的精度，可使用 `!QuickDock`。
:::

:::{note}
若要尝试客体的多个构象，可在此直接指定 GOAT 输出的构象系综文件 `Basename.finalensemble.xyz`，程序会将整个系综中的构象逐一与指定主体对接。
:::

其他选项详见 {ref}`sec:structurereactivity.docker.keywords`。

(sec:structurereactivity.docker.theory)=
## 理论基础

DOCKER 的基本思路是根据给定势能面（PES）上的能量和梯度，利用一种群体智能方法 {cite}`shami_particle_2022` 搜索局部极小点，从而确定主体与客体之间最有利的相对位姿。

群体智能算法最初用于模拟蜜蜂、蚂蚁等动物的群体行为。如下面的例子所示，这类算法也很适合解决对接问题。算法的基本步骤如下：

1. 优化主体和客体。
2. 在主体周围构建空间网格。
3. 随机生成一组初始候选解。
4. 利用群体智能搜索局部极小点。
5. 使用 SURFF 对其中大量极小点结构进行预优化。
6. 从第 4 步找到的最佳候选解中选取一部分，进行完整优化。
7. 将能量最低的结构作为最优解。

为说明初始候选解如何通过“演化”找到不同的局部极小点，下面以取代联苯为主体。下图展示了作为客体的水分子与初始主体的对接过程。

每个灰球代表水分子的一个候选位置，图中略去了水分子的旋转角。初始位置无偏地分布在主体周围。随着迭代进行，算法逐渐发现，分子两端的某些位置比芳环附近的位置能量更低，符合预期；候选解也随之向这些位置聚集。

最后，选取水分子分别结合在主体两端的候选结构，进行完整优化。结果表明，水分子与右侧羟基结合时最为有利。

(fig:structurereactivity.docker.theory.pso)=
:::{figure} ../../images/docker_PSO.*
水分子与取代联苯的对接过程。
:::

:::{important}
目前 DOCKER 只能与快速 GFN-XTB 方法配合使用，后续将推广到其他方法。目前算法也尚未充分利用并行计算，未来版本有望进一步提速。
:::

(sec:structurereactivity.docker.output)=
## 详解输出

输出中包含网格和群体优化的详细信息。以下摘自前面的水二聚体示例：

```orca
Creating spatial grid
   Grid Max Dimension                5.50 Angs
   Angular Grid Step                 32.73 degrees
   Cartesian Grid Step               0.50 Angs
   Points per Dimension              11 points
Initializing workers
   Population Density                0.50 worker/Ang^2
   Population Size                   57
Swarm intelligence search
   Minimization Algorithm            mutant particle swarm
   Min, Max Iterations               (3 , 10)
```

此处的 `Population Density` 决定在主体周围的初始网格上放置多少个候选解，可通过 `%docker SwarmPopDensity 0.50 end` 控制。除非在 `%docker` 中用 `SwarmPopSize` 显式指定，否则种群大小由该密度直接决定。

另一项重要信息是 `Min, Max Iterations`，分别表示开始检查收敛之前至少要执行的迭代次数，以及允许的最大迭代次数。可在 `%docker` 中通过 `SwarmMinIter` 和 `SwarmMaxIter` 修改。

在随后的群体搜索（即“演化步”）中，按与 `!SloppyOpt` 相同的判据对主体和客体进行部分优化，并将优化收敛后的能量用于判断搜索是否收敛。仍以前述算例为例，输出如下：

:::{note}
所有优化均遵循 `%geom` 块中指定的约束和壁势。可用 `%docker FixHost true end` 冻结主体。
:::

```orca
   Iter   Emin          avDE         stdDE            Time
          (Eh)       (kcal/mol)    (kcal/mol)        (min)
   -------------------------------------------------------

       1 -10.147462     2.756033     1.821981         0.03
       2 -10.147462     2.121389     1.610208         0.03
       3 -10.148583     2.313606     1.365227         0.03
       4 -10.148583     1.846998     1.188680         0.02
       5 -10.148583     1.587332     1.168207         0.02
No new minimum found after 3 (SwarmMinIter) steps.
```

此处依次列出迭代次数、搜索过程中最优解的能量、各解相对于最低能量解的平均能量差及其标准差。观察最优解的能量即可判断种群是否正向较低能量演化；后两项则反映所得能量的分散程度。

如果连续 `SwarmMinIter` 次迭代都未发现新的极小点，则认为算法已收敛，并将最优的一组候选解送入最终优化。

(sec:structurereactivity.docker.finalsteps)=
## 最终优化

演化结束后，从候选解中选取 $max(sqrt(SwarmPopSize),5)$ 个结构进行最终的完整优化。输出如下：

```orca
Running final optimization
   Maximum number of structures      7
   Minimum energy difference         0.10 kcal/mol
   Maximum RMSD                      0.25 Angs
   Optimization strategy             regular
   Coordinate system                 redundant 2022
   Fixed host                        false
```

为避免重复优化相同的解，程序根据能量差与结构差异进行筛选。能量差须至少达到 `Minimum energy difference`，结构差异则按四元数法进行最优旋转后所得的 RMSD 和 `Maximum RMSD` 判据判断。如果原子总数超过 300，还会自动切换到笛卡尔坐标。可设置 `AutoCoordSys false` 禁用自动切换，也可设置 `%geom CoordSys Cartesian end` 在整个对接过程中使用笛卡尔坐标。

如果某些结构的优化失败，程序会将其标记为 `optimization failed`，如下例所示：

```orca
   Struc   Eopt       Interaction Energy       Time
           (Eh)               (kcal/mol)      (min)
   ------------------------------------------------

    1      -10.149006          -4.968378       0.01
    2      -10.149005          -4.967965       0.01
    3       optimization failed                0.01
    4      -10.149007          -4.968641       0.01
   (...)
```

这仅表示部分候选解未能完成最终优化。在输出文件中，这些结构的能量被设为 1000 Eh，以标明计算未完成。如需增加迭代次数或更改最终收敛判据，按常规方法在 `%geom` 块中设置即可。

(sec:structurereactivity.docker.bondbias)=
## 在对接过程中添加键偏置

用于几何优化的键偏置（见 {ref}`sec:structurereactivity.optimization.bondbias`）同样可用于 DOCKER，但输入方式略有不同。

由于 DOCKER 一开始并不知道原子总数，因此在 `%docker` 块中应先给出原子在客体中的编号，再给出另一个原子在主体中的编号，不能使用最终复合物中的原子编号。

例如，要在对接过程中对客体原子 2 和主体原子 19 之间的键施加偏置，可使用：

```orca
%docker
  Bias { B 2 19 } end
end
```

此处的参数及其默认值与 `%geom` 块中相同。

:::{note}
在 SOLVATOR 中使用 `ClusterMode Docking`（默认）时，这些设置也会生效。客体原子编号对应于输出所列的溶剂原子编号。
:::

:::{important}
在 `%docker` 块中添加的偏置会覆盖 `%geom` 块中指定的其他偏置。
:::

(sec:structurereactivity.docker.grid)=
## 定义网格的中心与范围

如上所述，客体分子借助空间网格放置。默认以主体分子的几何中心为中心构建网格。若需要将网格置于其他位置，可自行指定中心和范围。

可以直接用笛卡尔坐标定义中心：

```orca
%docker
  GridCenter 1.00, 0.642, -1.234 # coordinates in Angstroem
end
```

也可给出原子列表，程序将取这些原子的几何中心。如果只指定一个原子，就以该原子为中心：

```orca
%docker
  GridCenterAtoms {0:5 7} end # numbers starting from 0, as usual
end
```

:::{important}
如果指定了 `GridCenterAtoms` 且对主体进行优化（默认行为），则**完成几何优化后**才确定网格中心。使用 `GridCenter` 时，中心固定在指定的笛卡尔坐标处。
:::

可通过下列设置控制网格从中心向外延伸的范围：

```orca
%docker
  GridExtent 15 # extent in Angstroem
end
```

网格将在 x、y、z 三个方向上从中心向外延伸指定的距离。网格须为立方体，各维度的范围相同。未指定范围时使用默认值。

:::{note}
即使指定的网格范围包含已有原子也没有问题。与默认设置一样，程序只会在这些原子周围布置网格点。
:::

(sec:structurereactivity.docker.extopt)=
## 将 DOCKER 与其他方法结合

通过 [`ExtOpt`](sec:structurereactivity.optimization.externalmethods) 功能，DOCKER 还可与其他方法结合，包括 ORCA 中的方法和外部 AI/ML 势（见 {ref}`sec:structurereactivity.optimization.externalmethods`）。外部方法可通过 `SwarmPES` 用于群体智能搜索阶段，通过 `PreOptPES` 用于预优化阶段，也可通过简单输入关键词指定，仅用于最终优化。

外部方法的定义方式与上述章节完全相同。每次运行 DOCKER 只能使用一种外部方法，它可以用于上述任一阶段或全部阶段。在群体搜索阶段，与常规做法一样，外部方法**仅**进行单点计算，不进行优化。

(sec:structurereactivity.docker.tips)=
## 使用提示

1. 要快速切换对接所用的势能面，可使用 `!Dock(GFN2-XTB)`、`!Dock(GFN1-XTB)`、`!Dock(GFN0-XTB)` 或 `!Dock(GFN-FF)`。
2. 如需以较低精度换取更快的对接速度，可使用 `!QuickDock`。
3. 对接流程从简到繁分为四级：`Screening`、`Quick`、`Normal`（默认）和 `Complete`。设置示例为 `%docker DockLevel Complete end`。
4. 如需增加最终优化的结构数，可修改 `%docker` 中的 `NOpt`。
5. 如果客体的拓扑结构在对接过程中发生变化，该结构将被舍弃。可通过 `%docker CheckTopo false end` 关闭此项检查。

:::{important}
截至 ORCA 6.1 发布时，该算法尚未发表，相关论文正在准备中。
:::

(sec:structurereactivity.docker.keywords)=
## 关键词

DOCKER 的简单输入关键词见 {numref}`tab:structurereactivity.docker.keywords.simple`，`%docker` 块的全部选项汇总于 {numref}`tab:structurereactivity.docker.keywords.block`。

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:structurereactivity.docker.keywords.simple)=
:::{flat-table} DOCKER 算法的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `QuickDock`
  - 将 `DockLevel` 设为 `Quick`

* - `NormalDock`
  - 将 `DockLevel` 设为 `Normal`

* - `CompleteDock`
  - 将 `DockLevel` 设为 `Complete`

* - `Dock(GFN-FF)`
  - 使用 `GFN-FF` 作为对接势能面

* - `Dock(GFN0-XTB)`
  - 使用 `GFN0-XTB` 作为对接势能面

* - `Dock(GFN1-XTB)`
  - 使用 `GFN1-XTB` 作为对接势能面

* - `Dock(GFN2-XTB)`
  - 使用 `GFN2-XTB` 作为对接势能面

:::

:::{tabularcolumns} \Y{0.25}\Y{0.22}\Y{0.53}
:::
(tab:structurereactivity.docker.keywords.block)=
:::{flat-table} DOCKER 算法的 `%docker` 块输入关键词
:class: footnotesize
:header-rows: 1

* - 关键词
  - 选项
  - 说明

* - `Guest`
  - `"filename.xyz"`
  - 从指定的 `.xyz` 文件读取客体，文件可包含多个结构。每个客体可在其注释行中分别给出电荷和自旋多重度。仅当注释行中恰有两个整数时才读取，否则忽略。

* - `DockLevel`
  - `Screening`
  - 指定整体对接策略。

* -
  - `Quick`
  - 影响种群密度、最终优化的结构数等设置。默认为 `normal`。

* -
  - `Normal`
  -

* -
  - `Complete`
  -

* - `PrintLevel`
  - `Low`
  -

* -
  - `Normal`
  - 默认值。

* -
  - `High`
  - 输出多个附加文件。

* - `NRepeatGuest`
  - `1`
  - 重复添加 `Guest` 文件内容的次数。

* - `Cumulative`
  - `true`/`false`
  - 将 `Guest` 文件中的结构逐个累加到前一步的复合物上。默认为 `false`，即各客体独立对接。

* - `GuestCharge`
  - `0`
  - 指定客体电荷（默认：`0`）。

* - `GuestMult`
  - `1`
  - 指定客体自旋多重度（默认：`1`）。电荷和多重度也可通过 `"filename.xyz"` 的注释行指定，见上文。

* - `RandomSeed`
  - `true`/`false`
  - 是否使搜索完全随机，从而每次得到不同结果（默认：`false`）。

* - `FixHost`
  - `true`/`false`
  - 在所有步骤中冻结主体坐标（默认：`false`）。

* - `OptLevel`
  - `SloppyOpt`
  - DOCKER 内部默认采用的优化级别。

* -
  - `LooseOpt`
  -

* -
  - `NormalOpt`
  -

* - `AutoCoordSys`
  - `true`/`false`
  - 对接时自动采用笛卡尔坐标（默认：`false`）。

* - `AllowMetalCoord`
  - `true`/`false`
  - 允许 DOCKER 将原子放置到足够靠近金属的位置以形成配位键。默认为 `false`，此时配位键只能在优化过程中形成。

* - `MBondFac`
  - `1.0`
  - 判断金属成键时对半径施加的乘数。默认为 `1.0`。

* - {cspan}`1` *网格选项：*

* - `GridCenter`
  - `1.00, 0.642, -1.234`
  - 网格中心的笛卡尔坐标，单位为 Å。

* - `GridCenterAtoms`
  - `{0:5 7} end`
  - 用于确定几何中心的原子列表。

* - `GridExtent`
  - `15`
  - 网格沿单个维度从中心向外延伸的距离，单位为 Å。

* - {cspan}`1` *群体智能搜索步骤：*

* - `PopDensity`
  - `5.0`
  - 每平方埃的种群密度。默认值取决于对接级别。

* - `PopSize`
  - `500`
  - 以固定值指定种群大小。

* - `SwarmMaxIter`
  - `10`
  - 最大迭代次数。

* - `SwarmMinIter`
  - `3`
  - 开始检查收敛之前所需的最少迭代次数，也是判定收敛所需的最少连续无变化步数。

* - `SwarmPopDensity`
  - `0.5`
  - 根据主体网格确定的种群密度。

* - `SwarmPopSize`
  - `150`
  - 以固定值指定群体搜索的种群大小。

* - `SwarmPES`
  - `CDP`
  - 指定**仅**在演化阶段使用的势能面。默认的 `CDP` **远快于**其他选项。

* -
  - `GFNFF`
  - 可与最终优化所用的势能面不同。

* -
  - `GFN0xTB`
  -

* -
  - `GFN1xTB`
  -

* -
  - `GFN2xTB`
  -

* -
  - `SURFF`
  -

* -
  - `ExtOpt`
  -

* - `CheckTopo`
  - `true`/`false`
  - 对接期间检查主体和客体的拓扑结构。默认为 `true`。

* - {cspan}`1` *预优化：*

* - `PreOpt`
  - `true`/`false`
  - 控制是否执行预优化。默认：`true`。

* - `PreOptPES`
  - `SURFF`
  - 可与最终优化所用的势能面不同。默认为 `surff`。

* -
  - `GFNFF`
  -

* -
  - `ExtOpt`
  -

* - {cspan}`1` *最终优化：*

* - `NOpt`
  - `10`
  - 以固定值指定待优化的结构数。

* - `NoOpt`
  - `true`/`false`
  - 跳过所有结构的优化（默认：`false`）。

:::
