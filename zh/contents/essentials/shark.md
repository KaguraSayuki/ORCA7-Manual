(sec:essentials.shark)=
# SHARK 积分程序包与任务驱动程序
```{index} SHARK
```

自 ORCA 5.0 起，程序对积分以及构建 Fock 矩阵等相关任务的处理方式发生了重大变化。SHARK 提供高效的基础架构，大幅简化了这些任务，使开发者能够以精简的代码获得优异的性能和高度的可靠性。与 ORCA 5.0 之前的积分实现相比，新架构得以删除数万行代码，其中许多原本是程序中相近功能的重复或近似重复实现。相对于 ORCA 4.2.1 及更早版本，用户在输入和输出中看到的变化有限，但程序内部经历了大规模改造，使 ORCA 的基础架构得以适应未来科学计算的需要。

SHARK 为 ORCA 用户带来的好处包括：

1. 各类任务的执行效率普遍提高。尤其是涉及 GIAO 的复杂双电子积分、双电子自旋–轨道耦合积分和双电子自旋–自旋耦合积分，其计算效率显著提高。积分生成后的处理也大幅提速，尤其有利于需要同时构建多个 Fock 矩阵的计算，例如 CIS/TD-DFT、解析 Hessian 矩阵或响应性质计算。

2. 所有积分均通过经过充分调试的统一接口处理，提高了代码的可靠性。

3. 开发周期缩短。新架构便于编程，开发调用 SHARK 的新代码比过去快得多。

4. SHARK 处理基组的能力明显优于旧架构。无论基组采用分段收缩、一般收缩还是部分一般收缩，整套算法都已针对每类基组分别作了细致优化。

(sec:essentials.shark.integralalgorithm)=
## 积分算法

SHARK 的基础之一是能够高效计算分子积分的新算法。它基于构思精巧的 McMurchie-Davidson 算法。对于给定的双电子积分，有：

$$
({\mu _A}{\nu _B}|{\kappa _C}{\tau _D}) = C\sum\limits_{tuv} { E_t^{\mu \nu ;x}E_u^{\mu \nu ;y}E_v^{\mu \nu ;z} } \sum\limits_{t'u'v'} { E_{t'}^{\kappa \tau ;x}E_{u'}^{\kappa \tau ;y}E_{v'}^{\kappa \tau ;z}{{( - 1) }^{t' + u' + v'} }{R_{t + t',u + u',v + v'} }}
$$ (eqn:essentials.shark.integralalgorithm.mcmurchiedavidson)

其中，

$$
C = 8{\pi ^{{\raise0.5ex\hbox{$\scriptstyle 5$}
\kern-0.1em/\kern-0.15em
\lower0.25ex\hbox{$\scriptstyle 2$} }} } = { 139.947346620998902770103}
$$ (eqn:essentials.shark.integralalgorithm.c)

$\{\mu_A\}$ 表示原始笛卡尔高斯基函数，$A$ 为原子中心，基函数 $\mu$ 以位置 ${{{\mathbf{R} }_A} }$ 为中心。要了解 McMurchie-Davidson 算法的基本思想，可考虑分别以原子 $A$ 和 $B$ 为中心的两个未归一化原始高斯函数：

$$
\begin{aligned}
{ G_A} &= x_A^iy_A^jz_A^k\exp ( - \alpha R_A^2) \\
  { G_B} &= x_B^{i'}y_B^{j'}z_B^{k'}\exp ( - \beta R_B^2)\end{aligned}
$$ (eqn:essentials.shark.integralalgorithm.ga)

利用高斯乘积定理，两个指数函数的乘积可直接改写为：

$$
\exp ( - \alpha R_A^2)\exp ( - \beta R_B^2) = { K_{AB} }\exp\Bigl( - (\alpha  + \beta)r_P^2\Bigr)
$$ (eqn:essentials.shark.integralalgorithm.gb)

其中，

$$
{K_{AB} } = \exp\left( - { \textstyle{{\alpha \beta } \over{ \alpha  + \beta } }}{\left|{ {{\mathbf{R} }_A} - { {\mathbf{R} }_B} } \right|^2}\right)
$$ (eqn:essentials.shark.integralalgorithm.kab)

$r_P^2 = { \left|{ {\mathbf{r} } - { {\mathbf{R} }_P} } \right|^2}$ 表示电子相对于下列点的距离平方：

$$
{{\mathbf{R} }_P} = { \textstyle{\alpha  \over{ \alpha  + \beta } }}{{\mathbf{R} }_A} + { \textstyle{\beta  \over{ \alpha  + \beta } }}{{\mathbf{R} }_B}
$$ (eqn:essentials.shark.integralalgorithm.rp)

该点即新高斯函数的中心。McMurchie 和 Davidson 的巧妙之处在于发现，两个原始笛卡尔高斯函数相乘所得的复杂多项式可以用 Hermite 多项式 $\left\{\Lambda  \right\}$ 简洁地表示。在一维情形下：

$$
x_A^ix_B^{i'} = \sum\limits_{t = 0}^{i + i'} { {E_t} }
$$ (eqn:essentials.shark.integralalgorithm.xaxb)

因此有：

$$
{G_A}{G_B} = { K_{AB} }\sum\limits_{t = 0}^{i + i'} { E_t^{AB} } \sum\limits_{u = 0}^{j + j'} { E_u^{AB} } \sum\limits_{v = 0}^{k + k'} { E_v^{AB}\Lambda _{tuv}^{AB} }
$$ (eqn:essentials.shark.integralalgorithm.gagb)

其中，

$$
\Lambda _{tuv}^{AB} = { \left({ {\partial  \over{ \partial{ X_P} }} } \right)^{\!\!t} }{\left({ {\partial  \over{ \partial{ Y_P} }} } \right)^{\!\!u} }{\left({ {\partial  \over{ \partial{ Z_P} }} } \right)^{\!\!v} }\exp\Bigl( - (\alpha  + \beta )R_P^2\Bigr)
$$ (eqn:essentials.shark.integralalgorithm.lambda)

这样，原来的四中心积分便化为 Hermite 高斯函数的双中心积分之和。这些积分记为：

$$
{R_{t + t',u + u',v + v'} } = \int{ \int{ \Lambda _{tuv}^{AB}({{\mathbf{r} }_1};{{\mathbf{R} }_P})\Lambda _{t'u'v'}^{CD}({{\mathbf{r} }_2};{{\mathbf{R} }_Q})r_{12}^{ - 1}d{{\mathbf{r} }_1}d{{\mathbf{r} }_2} } }
$$ (eqn:essentials.shark.integralalgorithm.r)

根据上述定义，可将 McMurchie-Davidson 算法理解为以下三个步骤：

1. 将左矢侧的函数乘积变换到 Hermite 高斯基。

2. 将右矢侧的函数乘积变换到 Hermite 高斯基。

3. 计算 Hermite 高斯函数的电子排斥积分。

SHARK 利用三个矩阵的乘积高效地完成这三个步骤：

$$
({\mu _A}{\nu _B}|{\kappa _C}{\tau _D}) = { \left({ {{\mathbf{E} }^\text{bra} }{\mathbf{R} }{{\mathbf{E} }^\text{ket} }} \right)_{\mu \nu ,\kappa \tau } }
$$ (eqn:essentials.shark.integralalgorithm.triplematprod)

这里，${{{\mathbf{E} }^\text{bra} }}$ 和 ${{{\mathbf{E} }^\text{ket} }}$ 分别汇集左矢侧和右矢侧壳层乘积中所有成员的 $E$ 系数（即 $E_{\mu \nu ,tuv}^\text{bra}$ 和 $E_{\kappa\tau,tuv}^\text{ket}$），${\mathbf{R} }$ 则汇集 Hermite 高斯函数的积分（${R_{tuv,t'u'v'} }$）。

这种表述具有以下优势：

1. 积分经因子分解后，各步可独立执行。例如，E 矩阵可在计算开始时生成，之后按需复用，存储这些矩阵也没有困难。

2. 矩阵乘法能极为高效地生成目标积分，使硬件达到峰值性能。

3. 原始积分的收缩、从笛卡尔基到球谐基的变换等步骤均可并入 E 矩阵的定义。所得代码效率极高，几乎没有短循环引起的额外开销。

4. 积分程序的编写变得简便而高效。其他类型的积分及导数积分均可用同样的方式处理，RI 近似所需的二指标和三指标排斥积分也很容易用这一形式表示。

5. 单电子积分也很容易用这一方法计算。

本手册旨在说明算法要点，不再展开大量技术细节。

(sec:essentials.shark.libint)=
## Libint

SHARK 和 libint2 积分库已整合到统一的积分计算环境中。仅有一种实现的积分由相应程序计算，例如 F12 积分由 libint 计算，专门的 GIAO、自旋–轨道及自旋–自旋积分由 SHARK 计算。SHARK 还内置了电子排斥积分的导数，包括对几何坐标的二阶导数。若某类积分有多种实现，程序可选择高效的途径。采用混合方案的原因如下。

SHARK 积分算法最擅长处理高角动量函数（$l>2$，尤其是 $f$ 和 $g$ 函数），此时矩阵乘法的效率可带来显著的计算优势。例如，对于四个 $f$ 或 $g$ 函数的积分，其速度可达传统算法的五倍。然而对于低角动量，矩阵乘法会引入额外开销，且 McMurchie-Davidson 算法所需的浮点运算次数并非最少。针对低角动量编写的高度精简例程性能优异，在一定程度上解决了这个问题。但对于中等角动量，矩阵乘法的效率优势尚未显现，积分又过于复杂，难以手工编写专用代码，因此仍有性能损失。这些积分用 libint 计算效率最高，所以程序默认选择 libint 处理相应的积分批次。

(sec:essentials.shark.intengine)=
## 原生积分引擎与 Obara--Saika 积分引擎

对于电子排斥积分，SHARK 提供基于 McMurchie--Davidson 算法的原生实现，以及基于 Obara--Saika 递推关系的实现。两者在性能上互补。一般来说，Obara--Saika 适合包含低角动量壳层的四壳层组合，而角动量较高时，SHARK 的原生实现能发挥矩阵算法的优势。没有一种算法能在所有四壳层组合上都更快。

积分引擎在 `%shark` 块中选择：

```orca
%shark
  IntEngine ObaraSaika   # Automatic Native/Obara--Saika hybrid selection
end
```

使用 `IntEngine Native`（默认设置）时，SHARK 以现有的原生积分内核处理其支持的积分批次。
**`IntEngine ObaraSaika` 不会强制所有积分批次都使用 Obara--Saika 算法。** 此选项启用自动混合模式。对每种受支持的四壳层组合，SHARK 根据各壳层的角动量查询内部决策表，在原生实现与 Obara--Saika 实现之间选择。选择在积分循环内完成，用户无需逐个指定积分算法。

若显式生成电子排斥积分占据了相当一部分计算开销，Obara--Saika 混合模式可能提高效率。具体优势取决于基组、壳层角动量分布及所执行的任务。尤其要注意，SCF 积分计算提速并不意味着解析梯度一定更快。默认的 `Native` 仍是稳妥的选择；对于需要显式积分且计算量大的任务，`ObaraSaika` 值得测试。

**Native/Obara--Saika** 控制的是 *SHARK 内部*的积分算法。`FockFlag` 控制的是当 SHARK 和 libint 均提供相应实现时，选择哪一方的实现。

(sec:essentials.shark.basissets)=
## 基组类型

计算分子积分时，高斯基组的收缩方式是一个重要因素。最一般的方式是“一般收缩”：将给定角动量的全部原始高斯基函数组成向量 $\left\{\phi  \right\}$。通常，每个原始函数都对同一角动量的全部收缩基函数 $\left\{\varphi  \right\}$ 有贡献。因此可写为：

$$
\left(\begin{array}{l}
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
        \end{array}\right)
$$ (eqn:essentials.shark.integralalgorithm.contraction)

其中，${N_l}$ 和 ${M_l}$ 分别是实际基函数数目和原始函数数目。通常，原始函数数目远多于基函数数目。矩阵 ${\mathbf{d} }$ 汇集各角动量对应的收缩系数。原子自然轨道（ANO）基组是这种收缩方式的典型例子，通常由规模很大的原始高斯函数集构成。由于需要生成大量原始高斯基函数积分，这类基组对积分程序包要求很高。若程序未利用一般收缩的结构，同一积分将重复计算 ${N_l}$ 次（四个一般收缩壳层上的积分因而将重复生成 ${N_l^4}$ 次）。对于其能生成的全部单电子和双电子积分，SHARK 都充分利用了一般收缩。积分因子分解在这里尤其有利：对于给定的四原子和四角动量组合，只需两次大型矩阵乘法，即可高效生成所有相应的四指标积分。

与一般收缩相对的是分段收缩，其中每个基函数由若干原始函数组成：

$$
{\varphi _\mu } = \sum\limits_k { {d_{k\mu } }{\phi _k} }
$$ (eqn:essentials.shark.integralalgorithm.basisfunction)

通常，参与一个基函数收缩的原始函数 ${{\phi _k} }$ 均不再出现在任何其他基函数中。Karlsruhe 研究组的 def2 系列是典型的分段收缩基组。大多数积分程序包都易于处理此类基组，SHARK 和 libint 在这种情况下均很高效。第三类基组结合了一般收缩与分段收缩，相关一致性（cc）基组即为一例。我们称之为“部分一般收缩”基组。其中，一部分基函数采用一般收缩（如主族元素的 s 和 p 函数），其余基函数则不采用一般收缩（如极化函数、弥散函数和芯相关函数）。这类基组结构复杂，难以充分利用。ORCA 5 为此提供了专门的代码，将其变换为无冗余的中间基组，使 SHARK 或 libint 能发挥峰值性能。

从不同积分算法的效率与精度来看，设计良好的分段收缩基组可获得最高效率。积分预筛选是任何直接积分算法的关键步骤，在此类基组上效果最好。若按每个基函数所能达到的精度衡量，一般收缩基组最高。但其预筛选效率较低，因为只能按原子与角动量组合筛选，无法细化到单个四壳层组合。因此，只要某一原子与角动量组合产生任何不可忽略的积分，就要计算该组合的全部积分。这会给传统直接积分算法带来可观的额外开销。然而，专为利用一般收缩而设计的算法，包括常规 RI-JK 交换算法，能显著减轻这一负担，因此一般收缩基组在 SCF 计算与几何优化中也具有实用性。相对效率仍取决于基组、体系大小和积分算法。当后续电子相关计算占据大部分总耗时时，一般收缩尤为有利。对于部分一般收缩基组，我们的算法在 SCF 计算中的效率非常接近分段收缩。不过，中间基组比原始轨道基组大，因此某些作业类型仍可能有少量性能损失。

(sec:essentials.shark.taskdrivers)=
## 任务驱动程序

使用传统算法时，量子化学程序往往要在多处对基函数壳层执行嵌套循环，调用积分程序包，再根据任务需要处理所得积分。这些步骤不可避免，但反复编写同类代码既费力又容易出错。即使只是改进收缩或对称性的处理，也需在许多位置修改代码。SHARK 采用面向对象的设计，免除了这些重复工作，程序员无需处理底层细节。开发者只需编写少量代码，将生成的积分分配到所需的数据结构；其余技术细节由 SHARK 接口处理，并由该接口调用底层高效的算法。

按照这一架构，未来 ORCA 中几乎所有计算密集且实现繁复的任务都将由 SHARK 执行，而 ORCA 负责组织和启动任务。ORCA 与 SHARK 通过精简且定义明确的接口交换必要数据，由此形成现代、高效、易用且便于维护的开发环境。

(sec:essentials.shark.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.25}\Y{0.75}
:::
(tab:essentials.shark.keywords.simple)=
:::{flat-table} SHARK 的简单输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `UseShark`
  - 启用 SHARK（默认）

* - `NoUseShark`
  - 已废弃的旧版开关。对于需要分子积分的计算，无法禁用 SHARK。
:::

ORCA 使用 SHARK 作为积分基础架构。旧的非 SHARK 积分代码已不再用于分子积分计算，因此不能通过 `NoUseShark` 选择旧版实现。

:::{tabularcolumns} \Y{0.30}\Y{0.20}\Y{0.50}
:::
(tab:essentials.shark.keywords.block)=
:::{flat-table} `%shark` 块输入关键词及选项。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `IntEngine`
  - `Native`
  - SHARK 原生积分引擎（默认）。

* -
  - `ObaraSaika`
  - 对支持的积分批次，在 SHARK 原生内核与 Obara--Saika 内核之间自动选择；见 {ref}`sec:essentials.shark.intengine`。

* - `UseGeneralContraction`
  - `true`/`false`
  - 启用或关闭一般收缩算法。程序会自动判断收缩类型，通常无需手动设置。

* - `Printlevel`
  - `0`
  - 关闭 SHARK 输出

* -
  - `1`
  - 默认输出量

* -
  - `2`
  - 提高输出详细程度

* -
  - `>2`
  - 输出调试信息（不推荐，会产生大量输出）

* - `PartialGCFlag`
  - `-1`
  - 由程序决定是否使用部分一般收缩（PGC）

* -
  - `0`
  - 不使用 PGC

* -
  - `1`
  - 强制使用 PGC（对 ANO 基组也生效）

* - `FockFlag`
  - `SHARK_libint_hybrid`
  - 默认：同时使用 SHARK 和 libint 的混合模式

* -
  - `force_shark`
  - 在有相应实现时强制使用 SHARK

* -
  - `force_libint`
  - 在有相应实现时强制使用 libint

* - `RIJFlag`
  - `RIJ_Auto`
  - 默认：程序自动选择最佳算法

* -
  - `Split_rij`
  - SHARK 的 Split-RI-J 算法

* -
  - `Split_rij_2003`
  - 对 2003 年原始算法的高效重新实现（最常用）

* -
  - `rij_regular`
  - 传统三中心积分求值（不推荐）

:::
