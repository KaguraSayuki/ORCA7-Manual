```{index} 快速多极子法（FMM）
```

(sec:multiscalesimulations.fmm)=
# 快速多极子法

快速多极子法（FMM）提出于 20 世纪 80 年代 {cite}`Greengard1987`，旨在缩短大型体系中双中心相互作用的计算时间，使计算时间对粒子数 $N$（粒子可以是原子、点电荷等）的依赖由二次关系（O($N^2$)）降为准线性关系（O$(Nlog(N))$）。该算法尤其适用于难以忽略的长程相互作用。例如，库仑相互作用（1/r）是各类体系中的基本相互作用，其计算量随中心数呈二次增长。

ORCA 使用 FMM 加速静电嵌入下的 QMMM 计算，即 FMM-QMMM（参见 {ref}`sec:multiscalesimulations.qmmm-embedding`）。 


(sec:multiscalesimulations.fmm.octree)=
## 八叉树的层次结构

已有许多文献详细讲解了这一主题，推荐参考 {cite}`Anisimov2019` 和 {cite}`Helgaker2013`。下文仅介绍主要参数。

该算法通过划分空间，分别处理短程和长程相互作用，并对后者作近似处理（参见 {ref}`sec:multiscalesimulations.fmm`）。为此，先将整个体系置于一个立方盒中，再逐层将每个盒子划分为 8 个子盒（层级 L：$\text{L}=0 \rightarrow \text{L}=\text{L}_{\text{max}}$），由此形成八叉树结构（见图 {numref}`fig:FMM_pres`）。 

(fig:FMM_pres)=
```{figure} ../../images/FMM_treeBoxes.*

将体系划分为多个盒子的二维示意图。
```

在最深层 $\text{L}=\text{L}_{\text{max}}$，可为每个盒子定义一层最近邻盒子（NN），它们产生近场（NF，<em>即</em>短程部分）。其余盒子产生的静电势定义为远场（FF，<em>即</em>长程部分）。 

$$\begin{aligned}
\forall B \;\; ,\;\; \textbf{V}_B = \textbf{V}_B^{\textbf{NF}} + \textbf{V}_B^{\textbf{FF}}
\end{aligned}$$

如图 {numref}`fig:FMM_pres` 所示，远场可分为局部远场（LFF，绿色）和远端远场（RFF，灰色），从而形成如下层间递推关系：

$$\begin{aligned}
\forall B \;\; \textbf{V}_B^{\textbf{FF}} &= \textbf{V}_B^{{\textcolor{darkgreen}{\textbf{LFF}}}} + \textbf{V}_B^{\textbf{RFF}}\\
 &= \textbf{V}_B^{{\textcolor{pinegreen}{\textbf{LFF}}}} + \textbf{W}_{Parent(B)\rightarrow B}^T \textbf{V}_{Parent(B)}^{\textbf{FF}}
 \end{aligned}$$
 
LFF 盒子位于父盒的近场内、子盒的近场外，最多有 189 个。RFF 势来自构成盒子 B 的父盒远场的那些盒子。因此，每一层只需计算 LFF 项，其余静电势均由父盒继承。

可在输入中通过 FMMQMMM_Levels 直接设置层数 $\text{L}_{\text{max}}$，也可由给定的盒子边长推算层数（FMMQMMM_BoxDimInp 指定 $\text{L}_{\text{max}}$ 层的盒子边长）。推荐采用后一种方式（默认），盒子边长取约 9.0 Bohr（FMMQMMMM_BoxDimInp 9.0）。若将 FMMQMMM_DoBoxDimOpt 设为 TRUE（默认值），程序将在保持 $\text{L}_{\text{max}}$ 不变的前提下尽量缩小盒子边长，使算法在精度和效率两方面均达到最优。

```orca
%method
  DOFMMQMMM            True  # turn ON the use of the FMM   
  FMMQMMM_BoxDimInp     9.0  # higher boundary to set up the dimension (in Bohr!)
  FMMQMMM_DoBoxDimOpt  True  # optimize the box dimension
end
```

$\text{L}_{\text{max}}$ 越大，盒子越多。$\text{L}=2$ 时仅有 64 个盒子，$\text{L}=6$ 时程序生成的盒子超过 200,000 个（$8^6$）。当 $\text{L}_{\text{max}} \geq 7$ 时，生成的盒子超过 200 万个，可能出现内存不足，因此应确保有足够的可用内存（参见 {ref}`sec:essentialelements.input.globalmemuse`）。 

<!---
 If a system is particularly dense, the dimension of the box at $\text{L}_{\text{max}}$ can be divided by 2 in order to make the method more effciient. Similarly, for a system with a sparse distribution of particle the input dimension of the box at $\text{L}_{\text{max}}$ can be set to 18.0 Bohr.
-->

(sec:multiscalesimulations.fmm.FF)=
## 远场相互作用的近似处理 
在以 O(0,0,0) 为原点的空间中，设 P（$\textbf{r}_P$）为某一电荷分布（如高斯函数的重叠分布或点电荷分布）的中心。取 P 附近一点 A，令 A = (q$_A$; $\textbf{r}_A$)，其中 q$_A$ 为点电荷的电荷量；若考虑高斯函数的重叠分布，则 q$_A = -1$。此时，该电荷就是电子的电荷，电子相对于高斯重叠分布中心的位置为 $\textbf{r}_{AP} = \textbf{r}_{A} - \textbf{r}_{P} $。类似地，设 Q（$\textbf{r}_Q$）为某一电荷分布的中心，B 为 Q 附近的一点，且 B = (q$_B$; $\textbf{r}_B$)。记 $\textbf{r}_{QP} = \textbf{r}_Q-\textbf{r}_P$。

A 与 B 之间的库仑相互作用可表示为：

$$\begin{aligned}
    U_{AB} = f\Big( \frac{1}{|\textbf{r}_a-\textbf{r}_b|} \Big)
,\end{aligned}$$

该算法因远场相互作用的计算方式而得名。对 $\frac{1}{|\textbf{r}_a-\textbf{r}_b|}$ 项作多极展开，得到下式：

$$\begin{aligned}
\frac{1}{|\textbf{r}_A-\textbf{r}_B|}  = \sum_{l=0}^{\infty} \sum^{l}_{m=-l} \sum_{j=0}^{\infty} \sum^{j}_{k=-j} (-1)^j R_{l,m}(\textbf{r}_{AP})I_{l+j,m+k}(\textbf{r}_{QP})R_{j,k}(\textbf{r}_{BQ}) 
,\end{aligned}$$
该级数仅在两中心充分分离时收敛，因此需要设置近场层。$R_{l,m}$ 和 $I_{l,m}$ 分别为经缩放的正则和非正则实心球谐函数 {cite}`Perez1996`： 

$$\begin{aligned}
R_{l,m}(\textbf{r}) &= \frac{1}{\sqrt{(l-m)!(l+m)!}} \textbf{r}^l \sqrt{\frac{4\pi}{2l+1}} Y_{l,m}(\textbf{r}) \\
I_{l,m}(\textbf{r}) &= \sqrt{(l-m)!(l+m)!} \frac{1}{\textbf{r}^{l+1}} \sqrt{\frac{4\pi}{2l+1}} Y_{l,m}(\textbf{r}) 
\end{aligned}$$

$Y_{l,m}$ 为次数为 $l$、阶数为 $m$ 的球谐函数。该式的详细推导见 {cite}`Anisimov2019`。

现在可将电荷分布 $\textbf{Q}(\textbf{r},P)$ 以 P（$\textbf{r}_P$）为中心的多极展开写为：

$$\begin{aligned}
\textbf{Q}(\textbf{r},P) = f\Big(\sum_{l=0}^{\infty} \sum^{l}_{m=-l} R_{l,m}(\textbf{r}-\textbf{r}_P) \Big)
\end{aligned}$$

实际计算中： 

$$\begin{aligned}
\textbf{Q}(\textbf{r},P) \approx f\Big(\sum_{l=0}^{\textcolor{blue}{MAM}} \sum^{l}_{m=-l} R_{l,m}(\textbf{r}-\textbf{r}_P) \Big)
\end{aligned}$$
$\textbf{Q}$ 是一个向量，其分量 $Q_{l,m}$ 由一对指标（$l$，$m$）确定。对于点电荷 A（q$_A$，$\textbf{r}$），有

$$\begin{aligned}
   Q_{l,m}^A(\textbf{r},P) = q_A \times R_{l,m}(\textbf{r}-\textbf{r}_P) 
,\end{aligned}$$

对于高斯重叠分布 $\braket{\mu|\nu}$，则有

$$\begin{aligned}
   Q_{l,m}^{\mu\nu}(\textbf{r},P) &= \bra{\mu}R_{l,m}(\textbf{r}-\textbf{r}_P)\ket{\nu}\\
   &=  \int \mu(\textbf{r'})R_{l,m}(\textbf{r}-\textbf{r}_P)\nu(\textbf{r'}) d\textbf{r'}
\end{aligned}$$

因此，对于中心位于 $\textbf{r}_B$ 的高斯重叠分布 $\braket{\mu |\nu}$ 与远场中的点电荷 A（q$_A$，$\textbf{r}_A$），可用下列展开式近似计算两者之间的静电相互作用：

$$\begin{aligned}
\frac{\int q_A \mu(\textbf{r})\nu(\textbf{r})d\textbf{r}}{|\textbf{r}_A-\textbf{r}_B|}  \approx   \textbf{Q}^{\mu\nu}(\textbf{r}_b,P')  \textbf{I}(\textbf{r}_{PP'})\textbf{Q}^A(\textbf{r}_A,P)  
,\end{aligned}$$

其中，$P$ 和 $P$′ 分别为两个多极展开的中心，I 为相互作用矩阵。

展开的截断参数 MAM 是所用缩放实心球谐函数的最大角动量。在本方法中，嵌入环境中点电荷的展开与 QM 部分高斯重叠分布的展开使用相同的 MAM 值，可通过关键词 FMMQMMM_MAM 设置。推荐设置 FMMQMMM_MAM = 20，以获得约 0.0001–0,0001 Ha 的精度。取较低的 MAM=15 时，通常可达到 1 mHa（0.63 kcal·mol$^{-1}$）的精度。实际精度取决于体系，因此建议从 MAM=20 开始，再观察降至 15 后的表现。MAM 的可选范围为 1–25。

```orca
%method
  DOFMMQMMM             True  # turn ON the use of the FMM   
  FMMQMMM_MAM             20  # default Maximum Angular Momentum
end
```

(sec:multiscalesimulations.fmm.VFMM)=
## “超”快速多极子法（VFMM）

利用层间递推关系，只需在每一层计算与 LFF 盒子的相互作用，即可得到盒子中心处的远场。此时，$V^{LFF}$ 的计算成为算法的瓶颈。为加速计算，程序提供了一个选项，可对 LFF 区域内的各个盒子（共 >189 个）采用不同的 MAM 截断参数。该选项 FMMQMMMM_DoVFMM 默认为 ON。当 MAM 小于 15 时，应将其设为 OFF，因为此时启用该选项会使精度损失过大，而效率提升有限。

```orca
%method
  DOFMMQMMM             True  # turn ON the use of the FMM   
  FMMQMMM_DoVFMM        True  # use the Very Fast Multipole Method 
end
```
(sec:multiscalesimulations.fmm.reco)=
## 推荐输入设置
采用静电嵌入时，若体系含有超过 10,000 个点电荷（ECM）或 MM 原子（QMMM），建议启用快速多极法（FMM），以加快静电势计算。不过，若使用超过 24 个处理器进行并行计算，且嵌入环境较小，启用 FMM 带来的加速效果可能微乎其微。

:::{caution}
FMM-QMMM 不能替代 QMMM 关键词。
:::


有两个参数可调：展开的截断参数 MAM 和最深层的盒子尺寸（$\text{L}_{\text{max}}$）。要使用推荐的默认参数，可直接在关键词行中指定 FMM-QMMM，也可在 %method 块中设置相应参数： 

```orca
#keyword line
! FMM-QMMM

#OR through method block

%method
 DOFMMQMMM            True  # turn ON the use of the FMM   
 USEFMMQMMM           True  # turn ON the use of the FMM  
 ###parameters:
 FMMQMMM_DoVFMM       True  # use the Very Fast Multipole Method 
 FMMQMMM_MAM            20  # Maximum Angular Momentum
 FMMQMMM_Levels          0  # number of levels set to 0, will be set automatically
                            # by box dimension 
 FMMQMMM_BoxDimInp     9.0  # higher boundary to set up the dimension (in Bohr!)
 FMMQMMM_DoBoxDimOpt  True  # optimize the box dimension
end
```
默认情况下，输出中会列出算法使用的参数。建议在最初几次计算时检查这些参数：
```orca
----------------------
SHARK INTEGRAL PACKAGE
----------------------

[...]

Use FMM for one center integrals with PCs

- - - - - - - FMM PARAMETERS- - - - - - - 
num PCs              75894
VFMM                  USED
MAM                   20
Input box dim        9.000
Refined box dim      5.197
Tree depth/levels      6
- - - - - - - - - - - - - - - - - - - - - 
```

可修改相应的输出选项，关闭这部分输出。

```orca
%method
 FMMQMMM_Printing 1 # remove FMM PARMETERS printing, default value is  2
end
```

(sec:multiscalesimulations.fmm.example)=
## 示例
通过关键词行调用推荐的 FMM 参数：
```orca
!QMMM wB97X-D3BJ RIJCOSX FMM-QMMM

%qmmm
 ORCAFFFilename "file.prms"
 Embedding Electrostatic
 ChargeAlteration CS
 QMAtoms {2016:2026} end
end


*pdbfile 0 1 file.pdb
```

将 MAM 从 20（通过关键词行调用时的取值）改为 15，并使用 5 层：

```orca
!QMMM wB97X-D3BJ RIJCOSX

%method
  DOFMMQMMM             True  # turn ON the use of the FMM   
  USEFMMQMMM            True  # turn ON the use of the FMM  
  ###parameters:
  FMMQMMM_DoVFMM        True  # use the Very Fast Multipole Method 
  FMMQMMM_MAM             15  # maximum Angular Momentum
  FMMQMMM_Levels           5  # number of levels
end

%qmmm
 ORCAFFFilename "file.prms"
 Embedding Electrostatic
 ChargeAlteration CS
 QMAtoms {2016:2026} end
end


*pdbfile 0 1 file.pdb
```

指定盒子尺寸，不对其进行优化：

```orca
!QMMM wB97X-D3BJ RIJCOSX

%method
  DOFMMQMMM             True  # turn ON the use of the FMM   
  USEFMMQMMM            True  # turn ON the use of the FMM  
  ###parameters:
  FMMQMMM_DoVFMM        True  # use the Very Fast Multipole Method 
  FMMQMMM_MAM             15  # Maximum Angular Momentum
  FMMQMMM_Levels           0  # number of levels
  FMMQMMM_BoxDimInp      9.0  # higher boundary to set up the dimension (in Bohr!)
  FMMQMMM_DoBoxDimOpt   False # does not optimize the box dimension
end

%qmmm
 ORCAFFFilename "file.prms"
 Embedding Electrostatic
 ChargeAlteration CS
 QMAtoms {2016:2026} end
end


*pdbfile 0 1 file.pdb
```

指定盒子尺寸并要求对其进行优化：

```orca
!QMMM wB97X-D3BJ RIJCOSX

%method
  DOFMMQMMM             True  # turn ON the use of the FMM   
  USEFMMQMMM            True  # turn ON the use of the FMM  
  ###parameters:
  FMMQMMM_DoVFMM        True  # use the Very Fast Multipole Method 
  FMMQMMM_MAM             15  # Maximum Angular Momentum
  FMMQMMM_Levels           0  # number of levels
  FMMQMMM_BoxDimInp      9.0  # higher boundary to set up the dimension (in Bohr!)
  FMMQMMM_DoBoxDimOpt   True  # optimize the box dimension
end

%qmmm
 ORCAFFFilename "file.prms"
 Embedding Electrostatic
 ChargeAlteration CS
 QMAtoms {2016:2026} end
end


*pdbfile 0 1 file.pdb
```