(sec:essentialelements.shark)=
# SHARK 积分程序包与任务驱动程序

## 前言

自 ORCA 5.0 起，程序对积分以及构建 Fock 矩阵等相关任务的处理方式发生了重大变化。SHARK 提供高效的基础架构，大幅简化了这些任务，使开发者能够以精简的代码获得优异的性能和高度的可靠性。与 ORCA 5.0 之前的积分实现相比，新架构得以删除数万行代码，其中许多原本是程序中相近功能的重复或近似重复实现。相对于 ORCA 4.2.1 及更早版本，用户在输入和输出中看到的变化有限，但程序内部经历了大规模改造，使 ORCA 的基础架构得以适应未来科学计算的需要。

SHARK 为 ORCA 用户带来的好处包括：

1.  各类任务的执行效率普遍提高。尤其是涉及 GIAO 的复杂双电子积分、双电子自旋–轨道耦合积分和双电子自旋–自旋耦合积分，其计算效率显著提高。积分生成后的处理也大幅提速，尤其有利于需要同时构建多个 Fock 矩阵的计算，例如 CIS/TD-DFT、解析 Hessian 矩阵或响应性质计算。

2.  所有积分均通过经过充分调试的统一接口处理，提高了代码的可靠性。

3.  开发周期缩短。新架构便于编程，开发调用 SHARK 的新代码比过去快得多。

4.  SHARK 处理基组的能力明显优于旧架构。无论基组采用分段收缩、一般收缩还是部分一般收缩，整套算法都已针对每类基组分别作了细致优化。

## SHARK 积分算法

SHARK 的基础之一是能够高效计算分子积分的新算法。它基于构思精巧的 McMurchie-Davidson 算法。对于给定的双电子积分，有：

$$({\mu _A}{\nu _B}|{\kappa _C}{\tau _D}) = C\sum\limits_{tuv} { E_t^{\mu \nu ;x}E_u^{\mu \nu ;y}E_v^{\mu \nu ;z} } \sum\limits_{t'u'v'} { E_{t'}^{\kappa \tau ;x}E_{u'}^{\kappa \tau ;y}E_{v'}^{\kappa \tau ;z}{{( - 1) }^{t' + u' + v'} }{R_{t + t',u + u',v + v'} }}$$

其中，

$$C = 8{\pi ^{{\raise0.5ex\hbox{$\scriptstyle 5$}
\kern-0.1em/\kern-0.15em
\lower0.25ex\hbox{$\scriptstyle 2$} }} } = { 139.947346620998902770103}$$

$\{\mu_A\}$ 表示原始笛卡尔高斯基函数，$A$ 为原子中心，基函数 $\mu$ 以位置 ${{{\mathbf{R} }_A} }$ 为中心。要了解 McMurchie-Davidson 算法的基本思想，可考虑分别以原子 $A$ 和 $B$ 为中心的两个未归一化原始高斯函数：

$$\begin{aligned}
{ G_A} &= x_A^iy_A^jz_A^k\exp ( - \alpha R_A^2) \\
  { G_B} &= x_B^{i'}y_B^{j'}z_B^{k'}\exp ( - \beta R_B^2)\end{aligned}$$

利用高斯乘积定理，两个指数函数的乘积可直接改写为：

$$\exp ( - \alpha R_A^2)\exp ( - \beta R_B^2) = { K_{AB} }\exp\Bigl( - (\alpha  + \beta)r_P^2\Bigr)$$

其中

$${K_{AB} } = \exp\left( - { \textstyle{{\alpha \beta } \over{ \alpha  + \beta } }}{\left|{ {{\mathbf{R} }_A} - { {\mathbf{R} }_B} } \right|^2}\right)$$

$r_P^2 = { \left|{ {\mathbf{r} } - { {\mathbf{R} }_P} } \right|^2}$ 表示电子相对于下列点的距离平方：

$${{\mathbf{R} }_P} = { \textstyle{\alpha  \over{ \alpha  + \beta } }}{{\mathbf{R} }_A} + { \textstyle{\beta  \over{ \alpha  + \beta } }}{{\mathbf{R} }_B}$$

该点即新高斯函数的中心。McMurchie 和 Davidson 的巧妙之处在于发现，两个原始笛卡尔高斯函数相乘所得的复杂多项式可以用 Hermite 多项式 $\left\{\Lambda  \right\}$ 简洁地表示。在一维情形下：

$$x_A^ix_B^{i'} = \sum\limits_{t = 0}^{i + i'} { {E_t} }$$

因此有：

$${G_A}{G_B} = { K_{AB} }\sum\limits_{t = 0}^{i + i'} { E_t^{AB} } \sum\limits_{u = 0}^{j + j'} { E_u^{AB} } \sum\limits_{v = 0}^{k + k'} { E_v^{AB}\Lambda _{tuv}^{AB} }$$

其中

$$\Lambda _{tuv}^{AB} = { \left({ {\partial  \over{ \partial{ X_P} }} } \right)^{\!\!t} }{\left({ {\partial  \over{ \partial{ Y_P} }} } \right)^{\!\!u} }{\left({ {\partial  \over{ \partial{ Z_P} }} } \right)^{\!\!v} }\exp\Bigl( - (\alpha  + \beta )R_P^2\Bigr)$$

这样，原来的四中心积分便化为 Hermite 高斯函数的双中心积分之和。这些积分记为：

$${R_{t + t',u + u',v + v'} } = \int{ \int{ \Lambda _{tuv}^{AB}({{\mathbf{r} }_1};{{\mathbf{R} }_P})\Lambda _{t'u'v'}^{CD}({{\mathbf{r} }_2};{{\mathbf{R} }_Q})r_{12}^{ - 1}d{{\mathbf{r} }_1}d{{\mathbf{r} }_2} } }$$

根据上述定义，可将 McMurchie-Davidson 算法理解为以下三个步骤：

1.  将左矢侧的函数乘积变换到 Hermite 高斯基。

2.  将右矢侧的函数乘积变换到 Hermite 高斯基。

3.  计算 Hermite 高斯函数的电子排斥积分。

SHARK 利用三个矩阵的乘积高效地完成这三个步骤：

$$({\mu _A}{\nu _B}|{\kappa _C}{\tau _D}) = { \left({ {{\mathbf{E} }^\text{bra} }{\mathbf{R} }{{\mathbf{E} }^\text{ket} }} \right)_{\mu \nu ,\kappa \tau } }$$

这里，${{{\mathbf{E} }^\text{bra} }}$ 和 ${{{\mathbf{E} }^\text{ket} }}$ 分别汇集左矢侧和右矢侧壳层乘积中所有成员的 $E$ 系数（即 $E_{\mu \nu ,tuv}^\text{bra}$ 和 $E_{\kappa\tau,tuv}^\text{ket}$），${\mathbf{R} }$ 则汇集 Hermite 高斯函数的积分（${R_{tuv,t'u'v'} }$）。

这种表述具有以下优势：

1.  对积分进行因式分解后，各步骤可独立执行。例如，可在计算开始时求出 E 矩阵，并在需要时重复使用。存储这些矩阵并不困难。

2.  通过矩阵乘法可极其高效地生成目标积分，并使硬件达到峰值性能。

3.  原始积分的收缩、从笛卡尔基到球谐基的变换等步骤均可并入 E 矩阵的定义。所得代码效率极高，几乎没有短循环引起的额外开销。

4.  积分程序的编写变得简便而高效。其他类型的积分及导数积分均可用同样的方式处理，RI 近似所需的二指标和三指标排斥积分也很容易用这一形式表示。

5.  单电子积分也很容易用这一方法计算。

本手册旨在说明算法要点，不再展开大量技术细节。

## SHARK 与 libint

截至 ORCA 4.2.1，ORCA 的积分计算几乎完全依赖 libint2 积分库，该库以效率高、功能强著称。从 ORCA 5.0 起，SHARK 和 libint 均用于积分计算，且 libint 已完全集成到 SHARK 编程环境中。若某类积分仅有一个程序包支持，就由该程序包计算（例如，GIAO、自旋–轨道耦合（SOC）和自旋–自旋积分由 SHARK 计算，F12 积分和二阶导数积分由 libint 计算）。对于两个程序包均支持的积分，程序会选择效率最高的计算途径。采用这种混合策略的原因如下：

SHARK 积分算法最适合高角动量函数（$l>2$；$d$ 函数），此时高效的矩阵乘法可大幅加快计算。例如，计算四个 $f$ 函数或四个 $g$ 函数的积分时，速度最高可达传统积分算法的五倍。然而，在低角动量下，矩阵乘法会带来额外开销，而且 McMurchie–Davidson 算法所需的浮点运算次数也并非最少。针对低角动量函数高度优化的例程运行效率很高，在一定程度上缓解了这一问题。但对于中等角动量函数，矩阵乘法的效率优势尚未显现，积分又过于复杂，难以手工编写代码，因此性能仍受影响。libint 计算这类积分的效率最高，因此程序默认选用 libint 批量计算这类积分。

## 基组类型

计算分子积分时，高斯基组的收缩方式是一个重要因素。最一般的方式是“一般收缩”：将给定角动量的全部原始高斯基函数组成向量 $\left\{\phi  \right\}$。通常，每个原始函数都对同一角动量的全部收缩基函数 $\left\{\varphi  \right\}$ 有贡献。因此可写为：

$$\left(\begin{array}{l}
          \varphi_1 \\
          \varphi_2 \\
          ~\vdots \\
          \varphi_{{N_l} }
        \end{array}\right) =
  \left(\begin{array}{llll}{ {d_{11} }} & { {d_{11} }} &  \cdots  & { {d_{1{M_l} }} }  \\
   { {d_{21} }} & { {d_{21} }} &  \cdots  & { {d_{2{M_l} }} }  \\
    ~\vdots  &  ~\vdots  &  \ddots  &  ~\vdots   \\
   { {d_{{N_l}1} }} & { {d_{{N_l}2} }} &  \cdots  & { {d_{{N_l}{M_l} }} }
        \end{array}\right)        \left(\begin{array}{l}
          \phi_1 \\
          \phi_2 \\
          ~\vdots \\
          \phi_{{M_l} }
        \end{array}\right)$$

其中，${N_l}$ 和 ${M_l}$ 分别是实际基函数数目和原始函数数目。通常，原始函数数目远多于基函数数目。矩阵 ${\mathbf{d} }$ 汇集各角动量对应的收缩系数。原子自然轨道（ANO）基组是这种收缩方式的典型例子，通常由规模很大的原始高斯函数集构成。由于需要生成大量原始高斯基函数积分，这类基组对积分程序包要求很高。若程序未利用一般收缩的结构，同一积分将重复计算 ${N_l}$ 次（四个一般收缩壳层上的积分因而将重复生成 ${N_l^4}$ 次）。对于其能生成的全部单电子和双电子积分，SHARK 都充分利用了一般收缩。积分因子分解在这里尤其有利：对于给定的四原子和四角动量组合，只需两次大型矩阵乘法，即可高效生成所有相应的四指标积分。

与一般收缩相对的是分段收缩，其中每个基函数由若干原始函数组成：

$${\varphi _\mu } = \sum\limits_k { {d_{k\mu } }{\phi _k} }$$

通常，用于收缩形成某个基函数的各个 ${{\phi _k} }$ 均不参与其他基函数的收缩。卡尔斯鲁厄研究组的“def2”基组就是典型例子。大多数积分程序包都能轻松处理这类基组，SHARK 和 libint 的效率都很高。

第三类基组将一般收缩与分段收缩相结合，例如相关一致性（cc）基组。我们称之为“部分一般收缩”基组。在这类基组中，部分基函数采用一般收缩（例如主族元素的 s 和 p 函数），其余基函数（例如极化函数、弥散函数和芯层相关函数）则不采用一般收缩。这类基组结构复杂，难以充分发挥其优势。ORCA 5 提供了专用代码，将这类基组变换为无冗余的中间基组，使 SHARK 或 libint 达到最佳性能。

比较不同积分算法的效率与精度可见，构造得当的分段收缩基组可达到最高效率。预筛选是所有积分直接算法的必要步骤，对这类基组效果最好。就单个基函数而言，一般收缩基组可达到最高精度。但此时预筛选只能针对原子与角动量的组合进行，无法细化到单个壳层四元组，因此效率较低。只要某一原子与角动量组合有一个积分不可忽略，就必须计算该组合的全部积分，造成相当大的额外开销。因此，使用一般收缩基组的 SCF 计算始终无法达到使用分段收缩基组时的效率。如果这一点影响不大，例如后续的耦合簇或 MRCI 计算占据了大部分计算时间，则很值得尝试一般收缩。对于部分一般收缩基组，我们的算法在 SCF 计算中的效率非常接近分段收缩基组。但由于中间基组比原始轨道基组大，某些类型的作业可能略有性能损失。

## 任务驱动程序

使用传统算法时，量子化学程序往往要在多处对基函数壳层执行嵌套循环，调用积分程序包，再根据任务需要处理所得积分。这些步骤不可避免，但反复编写同类代码既费力又容易出错。即使只是改进收缩或对称性的处理，也需在许多位置修改代码。SHARK 采用面向对象的设计，免除了这些重复工作，程序员无需处理底层细节。开发者只需编写少量代码，将生成的积分分配到所需的数据结构；其余技术细节由 SHARK 接口处理，并由该接口调用底层高效的算法。

按照这一架构，未来 ORCA 中几乎所有计算密集且实现繁复的任务都将由 SHARK 执行，而 ORCA 负责组织和启动任务。ORCA 与 SHARK 通过精简且定义明确的接口交换必要数据，由此形成现代、高效、易用且便于维护的开发环境。

(sec:essentialelements.shark.keywords)=
## SHARK 用户接口

尽管 SHARK 系统庞大而复杂，我们在设计时仍尽量使其接口简明易用。 

简单输入行中有用于启用（默认）或禁用 SHARK 的关键词：

```orca
! UseShark
! NoUseShark
```

:::{deprecated} 6.0.0
程序已移除旧版非 SHARK 代码，因此在需要积分的计算中，已无法禁用 SHARK。MM 计算则属于无需积分的例子。
:::

此外，还可在 `%shark` 块中设置以下几个标志：

```orca
%shark
 UseGeneralContraction false  # turns general contraction algorithm on or
                              # off. There normally is no need to set this
                              # flag since the program will find the
                              # contraction case automatically
 Printlevel 1                 # Amount of output generated. Choose 0 to
                              # suppress output and 2 for more output.
                              # Everything else is debug level printing and
                              # will fill your harddrive very quickly with
                              # unusable information
 PartialGCFlag -1             # Let the program decide whether to use PGC
                0             # do not use it
                1             # Enforce PGC (even for ANO bases)
 FockFlag SHARK_libint_hybrid # default: best of both worlds
          force_shark         # Force Shark where possible
          force_libint        # Force libint where possible
 RIJFlag  RIJ_Auto            # default: program decides the best way
          Split_rij           # new SHARK Split-RI-J algorithm
          Split_rij_2003      # Highly efficient re-implementation of the
                              # Original 2003 algorithm. Mostly used!
          rij_regular         # Use traditional 3 center integrals
                              # (not recommended)
end
```