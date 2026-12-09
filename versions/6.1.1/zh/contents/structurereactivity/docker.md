```{index} DOCKER
```

(sec:structurereactivity.docker)=
# DOCKER：自动对接算法

许多最重要的化学和物理现象都发生在分子彼此相互作用时。给定任意两个分子，怎样摆放才能获得最佳的相互作用“构型”？这正是 ORCA DOCKER 要解决的问题。这里的对接是指将两个体系组合起来，寻找相互作用最优构型的过程。

:::{note}
  与 ORCA 6.0 相比，ORCA 6.1 中的 DOCKER 在速度和精度上均有显著提升。这些改动也可能使结果发生变化，原因仅在于结果更加准确。
:::

## 示例 1：简单的水二聚体

先看一个简单的例子。给定两个水分子，如何找到最优的二聚体构型？使用 DOCKER 很容易做到，只需以下输入：

```orcainput
!XTB

%DOCKER GUEST "water.xyz" END

* xyz 0 1
O  -2.13487    2.63905   -0.01809
H  -1.16698    2.61938    0.02397
H  -2.41372    2.24598    0.82256
*
```

其中，`water.xyz` 是一个 `.xyz` 文件，包含相同的水分子结构。可在注释行（默认为第二行）依次给出电荷和自旋多重度：

```orca
3
0 1
O  -2.13487    2.63905   -0.01809
H  -1.16698    2.61938    0.02397
H  -2.41372    2.24598    0.82256
```

常规 ORCA 输入中给出的分子作为 `HOST`，而 `GUEST` 始终通过外部文件指定。 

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

这里列出包含 `GUEST` 结构的文件名、读入的结构数及其他信息。随后程序优化主体和客体（本例中二者相同），默认使用 GFN2-XTB。

:::{note}
  若未指定自旋多重度和电荷，则假定 `GUEST` 为中性闭壳层体系。
:::

:::{note}
  DOCKER 目前**仅**支持 GFN-XTB 和 GFN-FF 方法以及 ALPB 溶剂化模型。以后将支持其他方法和模型。
:::

随后还会输出一些信息，详见相应章节（见 {ref}`sec:structurereactivity.docker`）：

```orca
Starting Docker
---------------
Guest structure                      .... structure number 1
Guest charge and multiplicity        .... (0 , 1)
Final charge and multiplicity        .... (0 , 1)
PES used for swarm intelligence      .... GFN2-XTB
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

目的是尽可能多地收集局部极小值，即为不同结构之间所有可能的相互作用模式找到初始猜测。为此，程序允许对两个结构都进行部分优化，但在此过程中不会搜索主体或客体的多个构象。

收集所有解后，从中选取一部分进行最终的完全优化：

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

如上所示，程序还会自动输出 `Interaction Energy`，即最终复合物的能量减去主体与客体的能量之和。相互作用能最低的最终结构保存在 `Basename.docker.xyz` 文件中。其余结构均保存在 `Basename.docker.struc1.all.optimized.xyz` 中，以备需要。输出如下：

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
 文件名 `Basename.docker.struc1.all.optimized.xyz` 中的 `struc1` 表示第一个参与对接的客体。后面还可以对接多个客体，这样命名只是为了便于整理输出。
:::

至此，对接完成。将结果可视化后，可见其符合预期：

(fig:docker_water_dimer)=
:::{figure} ../../images/docker_water_dimer.*
:width: 70%
在 GFN2-XTB 势能面上找到的最终水二聚体结构。
:::

## 示例 2：尿嘧啶二聚体

再看一个稍复杂的例子：尿嘧啶二聚体。

```orcainput
! XTB PAL16

%DOCKER GUEST "uracil.xyz" END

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

其中，`uracil.xyz` 与前面的水分子文件一样，给出的是同一个结构。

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

结果表明，6 号结构的相互作用能最低：

```orca
-------------------------------------
LOWEST INTERACTION ENERGY: -18.474228 kcal/mol (structure 6)
-------------------------------------
```

下图给出了所得结构及其相对能量：

(fig:docker_uracil)=
:::{figure} ../../images/docker_uracil.*
DOCKER 生成的尿嘧啶二聚体结构（已去除重复结构）及其相对能量，单位为 kcal/mol。
:::

:::{note}
 最终优化后可能出现重复结构，目前**不会**自动去重。本例已手动去重。
:::

:::{important}
`PAL16` 标志表示 XTB 将并行运行。ORCA DOCKER 还可以将任务分配给多个工作进程并行执行，从而大幅提高效率。后续版本将实现这种并行方式。
:::

## 示例 3：多次添加同一种客体

若要多次添加同一种客体，例如将三个水分子依次加到尿嘧啶上，可使用以下输入：

```orcainput
! XTB PAL16

%DOCKER
    GUEST        "water.xyz"
    NREPEATGUEST 3
END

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

程序将 `water.xyz` 中的客体连续添加三次，每次都加到上一步得到的最佳复合物上。三个步骤分别生成文件 `Basename.docker.struc1.all.optimized.xyz`、`Basename.docker.struc2.all.optimized.xyz` 和 `Basename.docker.struc3.all.optimized.xyz`。最终结果仍写入 `Basename.docker.xyz`，另外还会生成 `Basename.docker.build.xyz`，记录每次迭代后的最佳结果。

`Basename.docker.xyz` 中的结果如下：

(fig:docker_water_cumulative)=
:::{figure} ../../images/docker_water_cumulative.*
:width: 70%
三个客体的逐次对接
:::

:::{note}
  默认情况下，始终对 `HOST` 进行优化。可使用 `%DOCKER FIXHOST TRUE END` 将其固定。
:::


## 示例 4：寻找最佳客体

另一种常见情形是，给定一组客体或同一客体的一组构象（见 {ref}`sec:structurereactivity.GOAT`），希望找出“最佳客体”，即相互作用能最低的客体。

为此，只需提供一个含多个结构的 XYZ 文件。DOCKER 会逐一尝试对接该文件中的所有结构：

```orcainput
! XTB

%DOCKER GUEST "uracil_water.xyz" END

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

其中先列出一个水分子，再列出一个尿嘧啶分子。程序先添加水，再添加尿嘧啶，两次对接彼此独立。此时的初始输出略有不同：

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

此时程序从文件中读入两个结构，`Docking approach` 显示为 `independent`，表示各结构将独立对接。

全部计算结束后的输出如下：

```orca
-------------------------------------
LOWEST INTERACTION ENERGY: -18.482854 kcal/mol (structure 6)
-------------------------------------

Total time for docking:       4.84 minutes

The lowest energy structure was 2, with energy -49.259349.
Docked structures saved to    Basename.docker.xyz
```

可以看出，结构 2（尿嘧啶）的相互作用能最低，说明它与 `HOST` 的相互作用比所给水分子更强。此时，文件 `Basename.docker.xyz` 包含按相互作用能排序的所有最终结构。

(fig:docker_independent)=
:::{figure} ../../images/docker_independent.*
:width: 70%
水和尿嘧啶分别与一个尿嘧啶分子的独立对接
:::

:::{note}
 默认情况下，对接使用固定的随机种子，在同一台机器上应始终得到相同结果。若要让每次对接都完全随机，可添加 `%DOCKER RANDOMSEED TRUE END`。
:::

:::{note}
 若要用更快的 GFN-FF 替代 GFN2-XTB，可使用 `!DOCK(GFNFF)`。若要进一步加快对接并接受较低的精度，可使用 `!QUICKDOCK`。
:::

:::{note}
 若要测试 `GUEST` 的多个构象，可直接指定 GOAT 输出的构象集合文件 `Basename.finalensemble.xyz`，程序会将其中所有构象分别与给定的 `HOST` 对接。 
:::

其他选项的详细汇总见 {ref}`sec:structurereactivity.docker.keywords`。

## 理论基础

DOCKER 的基本思想是利用一种群体智能算法 {cite}`shami_particle_2022`，根据给定势能面（PES）上的能量和梯度搜索局部极小值，从而确定 `HOST` 的最佳位置。

群体智能算法源于对蜜蜂、蚂蚁等动物行为的模拟，很适合这里的对接问题（见下文）。算法的基本步骤如下：

1. 优化 `HOST` 和 `GUEST`；
2. 在 `HOST` 周围建立空间网格；
3. 随机生成一组初始候选解；
4. 利用群体智能算法搜索局部极小值；
5. 用 GFN-FF 对其中大量极小值结构进行预优化；
6. 从第 4 步找到的解中选取一部分最优解，进行完全优化；
7. 将能量最低的结构作为最优解。

以下图中作为 `HOST` 的取代联苯为例，简要说明初始候选解如何通过“演化”找到不同的局部极小值。图中展示了一个水分子（`GUEST`）与初始 `HOST` 的对接过程。 

每个灰色小球代表水分子的一个可能位置（此处忽略其转动角度）。起初，这些位置无偏地分布在 `HOST` 周围。随着迭代推进，算法逐渐发现，分子两侧的候选解比芳环处的候选解能量更低，符合预期。候选解开始向这些位置收敛。

最后，选取水分子分别结合在两侧的候选结构，对体系进行完全优化。结果表明，水分子与右侧羟基结合时最稳定。

(fig:docker_PSO)=
:::{figure} ../../images/docker_PSO.*
水分子与取代联苯的对接过程。
:::

:::{important}
  目前 DOCKER 只能与快速的 GFN-XTB 方法配合使用，以后将扩展到其他方法。目前其并行潜力也尚未充分发挥，后续版本有望大幅提速。
:::

## 详解输出

网格和群体优化的详细信息见输出。以下内容取自前文的水二聚体示例：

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

这里的 `Population Density` 决定在 `HOST` 周围的初始网格上放置多少个候选解，可通过 `%DOCKER SWARMPOPDENSITY 0.50 END` 调整。种群大小由此直接确定，除非通过 `SWARMPOPSIZE` 在 `%DOCKER` 块中显式指定。 

另一项重要信息是 `Min, Max Iterations`，分别表示开始检查收敛前所需的最少迭代次数和允许的最多迭代次数。可通过设置 `%DOCKER` 块中的 `SWARMMINITER` 和 `SWARMMAXITER` 修改这两个值。

随后，在群体搜索过程中（此处称为“演化步骤”），程序按与 `!SLOPPYOPT` 相同的标准对 `HOST` 和 `GUEST` 进行部分优化，并以优化收敛时的能量作为群体搜索的收敛判据。仍以前例说明，输出如下：

 :::{note}
  所有优化均遵循 `%GEOM` 块中指定的约束和/或壁势。使用 `%DOCKER FIXHOST TRUE END` 即可冻结 `HOST`。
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

这里列出迭代次数、搜索过程中找到的最优解的能量，以及各解相对于最低能量解的平均能量差及其标准差。第一项能量指标表明体系是否正向能量更低的解演化，后两项则反映所得能量的分散程度。

若连续 `SWARMMINITER` 次迭代均未找到新的极小值，则认为算法已收敛，并选取最优解进行最终优化。

## 最后几个步骤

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
 为避免重复优化，程序会筛选结构，仅保留能量差至少达到 `Minimum energy difference` 且满足 `Maximum RMSD` 判据的结构（RMSD 在用四元数法完成最优旋转后计算）。若原子总数超过 300，程序还会自动切换为笛卡尔坐标系。设置 `AUTOCOORDSYS FALSE` 可禁止自动切换，设置 `%GEOM COORDSYS CARTESIAN END` 则可在整个对接过程中使用笛卡尔坐标。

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

这仅表示部分候选结构在最终优化中未能完全收敛。输出文件将其能量标为 1000 Eh，以表明相应计算未完成。若要增加迭代次数或修改最终收敛标准，可照常在 `%GEOM` 块中设置。

(sec:DOCKER.bondbias)=
## 在对接过程中施加键偏置

几何优化中使用的键偏置（见 {ref}`sec:structurereactivity.optimization.bondbias` 节）也可用于 DOCKER，但输入格式略有不同。 

由于 DOCKER 起初并不知道原子总数，`%DOCKER` 块中必须先给出原子在 `GUEST` 中的编号，再给出另一原子在 `HOST` 中的编号，不能使用最终复合物中的原子编号。

例如，要在对接过程中对 `GUEST` 的 2 号原子与 `HOST` 的 19 号原子之间的键施加偏置，可使用：

```orca
%DOCKER 
  BIAS { B 2 19 } END 
END
```

此处的参数及其默认值均与 `%GEOM` 块相同。

:::{note}
使用 `CLUSTERMODE DOCKING`（默认设置）时，该偏置也适用于 SOLVATOR。`GUEST` 的原子编号对应于输出中所列的溶剂原子编号。
:::

:::{important}
在 `%DOCKER` 块中添加的偏置会覆盖 `%GEOM` 块中的任何其他偏置。
:::

(sec:DOCKER.controlcenter)=
## 定义网格中心和范围

如上所述，程序借助空间网格放置 `GUEST` 分子。默认以主体分子的几何中心为中心构建网格。若需改变网格位置，可自行指定中心和范围。

可直接用笛卡尔坐标指定网格中心： 

```orca
%DOCKER 
  GRIDCENTER 1.00, 0.642, -1.234 # coordinates in Angstroem 
END
```

也可指定一组原子，以这些原子的几何中心为网格中心。若只指定一个原子，则以该原子为中心：

```orca
%DOCKER 
  GRIDCENTERATOMS {0:5 7} END # numbers starting from 0, as usual
END
```

:::{important}
 若指定了 `GRIDCENTERATOMS`，且对 `HOST` 进行优化（默认情况），则仅在几何优化**之后**才确定网格中心。若使用 `GRIDCENTER` 选项，中心将固定在指定的笛卡尔坐标处。
:::

可通过下列设置控制网格从中心向外延伸的范围：

```orca
%DOCKER 
  GRIDEXTENT 15 # extent in Angstroem 
END
```

网格从中心沿 x、y、z 各方向均延伸指定的距离。网格必须为立方体，三个方向的尺寸相同。若未指定范围，则使用默认值。

:::{note}
网格范围可以包含已有原子的区域。与默认情况一样，程序只在这些原子周围构建网格。
:::

## 使用提示

1. 要快速切换对接所用的势能面，可使用 `!DOCK(GFN2-XTB)`、`!DOCK(GFN1-XTB)`、`!DOCK(GFN0-XTB)` 或 `!DOCK(GFN-FF)`。
2. 也可使用 `!QUICKDOCK` 进行速度更快、精度较低的对接。
3. 对接流程分为四个级别，由简到繁依次为 `SCREENING`、`QUICK`、`NORMAL`（默认）和 `COMPLETE`。设置示例为 `%DOCK DOCKLEVEL COMPLETE END`。
4. 要增加最终优化的结构数，可调整 `%DOCKER` 块中的 `NOPT`。
5. 若客体的拓扑在对接过程中发生变化，该结构将被舍弃。设置 `%DOCK CHECKGUESTTOPO FALSE END` 可关闭此检查。

:::{important}
 截至 ORCA 6.1 发布时，该算法尚未发表，相关论文正在准备中。
:::

(sec:structurereactivity.docker.keywords)=
## 关键词

{numref}`tab:structurereactivity.docker.keywords.simple` 列出了与 GOAT 相关的简单输入关键词。`%docker` 块的所有选项汇总于 {numref}`tab:structurereactivity.docker.keywords.block`。

:::{raw} latex
\begingroup
\footnotesize
:::

(tab:structurereactivity.docker.keywords.simple)=
:::{table} DOCKER 算法的简单输入关键词
:class: footnotesize
| 关键词                         | 说明                                                             |
|:--------------------------------|:------------------------------------------------------------------------|
| `QUICKDOCK `                    | 设置 `DOCKLEVEL QUICK`                                                   |
| `NORMALDOCK `                   | 设置 `DOCKLEVEL NORMAL`                                                  |
| `COMPLETEDOCK `                 | 设置 `DOCKLEVEL COMPLETE`                                                |
| `DOCK(GFN-FF)`                  | 设置 `EVPES GFNFF`                                                       |
| `DOCK(GFN0-XTB)`                | 设置 `EVPES GFN0XTB`                                                     |
| `DOCK(GFN1-XTB)`                | 设置 `EVPES GFN1XTB`                                                     |
| `DOCK(GFN2-XTB)`                | 设置 `EVPES GFN2XTB`                                                     |
:::

:::{raw} latex
\endgroup
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.2}\Y{0.6}
:::

(tab:structurereactivity.docker.keywords.block)=
:::{flat-table} DOCKER 算法的 `%docker` 块输入关键词
:class: footnotesize
* - 关键词
  - 选项
  - 说明
* - `GUEST`
  - `"filename.xyz"`
  - 用于读取一个或多个客体的 .xyz 文件，可包含多个结构。各客体可在各自的注释行中指定不同的电荷和自旋多重度。仅当注释行恰好给出两个整数时才读取这两个值，否则忽略。
* - `DOCKLEVEL`
  - `screening`
  - 指定整体对接策略。
* -
  - `quick`
  - 影响种群密度、最终优化的结构数等参数。默认值为 `normal`。
* -
  - `normal`
  - 
* -
  - `complete`
  - 
* - `PRINTLEVEL`
  - `low`
  - 
* -
  - `normal`
  - 默认值
* -
  - `high`
  - 将输出大量额外文件！
* - `NREPEATGUEST`
  - `1`
  - 重复添加 `"GUEST"` 文件内容的次数
* - `CUMULATIVE`
  - `true`
  - 是否按顺序将 `"GUEST"` 文件中的客体逐个添加到前一步的结果上？默认值为 `false`，即各客体独立对接。
* - `GUESTCHARGE`
  - `0`
  - 指定客体的电荷（默认为 0）
* - `GUESTMULT`
  - `3`
  - 同理，指定客体的自旋多重度（默认为 1）。电荷和自旋多重度也都可在 `"filename.xyz"` 的注释行中给出，见上文。
* - `RAMDOMSEED`
  - `true`
  - 是否使对接过程完全随机，从而使每次运行得到不同的结果（默认为 `false`）
* - `FIXHOST`
  - `true`
  - 是否在所有步骤中冻结 HOST 的坐标？（默认值为 `false`）
* - `OPTLEVEL`
  - `sloppyopt`
  - 在 DOCKER 中使用默认优化判据
* -
  - `looseopt`
  - 
* -
  - `normalopt`
  - 
* - `AUTOCOORDSYS`
  - `false`
  - 对接时自动使用笛卡尔坐标（默认值为 `false`）
* - `ALLOWMETALCOORD`
  - `true`
  - 允许 DOCKER 将原子放置在足够靠近金属的位置，以形成配位键。默认值为 `false`，此时配位键只能在优化过程中形成。优化可以在 DOCKER 中进行，也可以在其外部进行。
* - `MBONDFAC`
  - `1.0`
  - 判定原子与金属是否成键时使用的半径缩放因子。默认值为 1.0。

* - *网格选项：*
  - 
  - 
* - `GRIDCENTER`
  - `1.00, 0.642, -1.234`
  - 中心点的笛卡尔坐标，单位为 Å
* - `GRIDCENTERATOMS`
  - `{0:5 7} end`
  - 用于计算几何中心的原子列表
* - `GRIDEXTENT`
  - `15`
  - 从中心沿一个维度延伸的距离，单位为 Å

* - *群体智能步骤：*
  - 
  - 
* - `POPDENSITY`
  - `5.0`
  - 种群密度，以每平方埃的个体数表示。默认值取决于对接级别。
* - `POPSIZE`
  - `500`
  - 指定固定的种群大小
* - `SWARMMAXITER`
  - `10`
  - 最大迭代次数
* - `SWARMMINITER`
  - `3`
  - 开始检查收敛所需的最少步数，以及判定收敛所需的结果相同的最少步数
* - `SWARMPOPDENSITY`
  - `0.5`
  - 基于 HOST 网格的种群密度
* - `SWARMPOPSIZE`
  - `150`
  - 指定固定的群体个体数
* - `SWARMPES`
  - `cdp`
  - 指定**仅**在演化步骤中使用的势能面。默认选项 `cdp` 比其他选项**快得多**。
* -
  - `gfnff`
  - 可与最终优化所用的势能面不同。
* -
  - `gfn0xtb`
  - 
* -
  - `gfn1xtb`
  - 
* -
  - `gfn2xtb`
  - 
* - `CHECKTOPO`
  - `false`
  - 是否在对接过程中检查主体和客体的拓扑结构？默认值为 `true`。

* - *预优化：*
  - 
  - 
* - `PREOPT`
  - `false`
  - 控制是否执行 PreOpt 步骤。默认值为 `true`。

* - *最终优化：*
  - 
  - 
* - `NOPT`
  - `10`
  - 指定待优化结构的固定数目
* - `NOOPT`
  - `false`
  - 是否跳过所有结构的优化？（默认值为 `false`）
:::

:::{raw} latex
\endgroup
:::
