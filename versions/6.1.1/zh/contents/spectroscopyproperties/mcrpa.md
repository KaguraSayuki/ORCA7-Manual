```{index} MCRPA
```

(sec:spectroscopyproperties.mcrpa)=
# 用 MCRPA 计算激发态

MCRPA 是 [CASSCF](sec:modelchemistries.casscf) 线性响应理论的另一名称。电子基态的 [CASSCF](sec:modelchemistries.casscf) 计算收敛后，可使用 ORCA 的 MCRPA 程序计算以下各项：
- 激发能
- 振子强度（紫外/可见吸收光谱的强度）
- 旋光强度（电子圆二色谱的强度）
- 用于模拟 XAS 光谱的芯层激发能，主要适用于开壳层和强关联体系。

运行这些计算前，请先熟悉 [CASSCF](sec:modelchemistries.casscf) 计算的一般方法。

## 概述

MCRPA 激发能和跃迁矩由 CASSCF 波函数的线性响应函数的极点和留数求得。{cite}`Yeager1979,Joergensen1988,Helmich-Paris2019a` 这些极点和留数由下列广义本征值方程确定：

$$\begin{aligned}
\mathbf{E}^{(2) } \, \boldsymbol{\lambda} =   \mathbf{S}^{(2) } \, \boldsymbol{\lambda}\, \omega \text{,}\end{aligned}$$

方程中包含二阶导数矩阵 $\mathbf{E}^{(2) }$ 和 $\mathbf{S}^{(2) }$，本征值 $\omega$ 对应于电子激发能。由于同时涉及描述电子激发与退激发的两类算符，二阶导数矩阵 $\mathbf{E}^{(2) }$ 和 $\mathbf{S}^{(2) }$ 具有如下配对结构：

$$ \left[ \left( \begin{array}{cc}
          \mathbf{A}   & \mathbf{B} \\
          \mathbf{B}^* & {\mathbf{A}}^*
        \end{array} \right)
        - \omega
        \left(
        \begin{array}{cc}
          \boldsymbol{\Sigma}   &  \boldsymbol{\Delta}  \\
          -\boldsymbol{\Delta}^* & -\boldsymbol{\Sigma}^*
        \end{array}
        \right)\right]
    \left(
    \begin{array}{c}
      \mathbf{X} \\
      \mathbf{Y}^*
    \end{array} \right)
= \left(
    \begin{array}{c}
      \mathbf{0} \\
      \mathbf{0}
    \end{array}
    \right)
$$

上述本征值方程适用于所有变分波函数方法，例如 [DFT](sec:modelchemistries.dft)、[HF](sec:essentialelements.hartreefock) 和 [CASSCF](sec:modelchemistries.casscf) 等。唯一区别在于所用的

算符流形和不含时哈密顿量 $\hat{H}$。在 CASSCF 线性响应方程和本征值方程中，超矩阵 $\mathbf{A}$、$\mathbf{B}$、$\boldsymbol{\Sigma}$ 和 $\boldsymbol{\Delta}$ 具有如下结构：

$$\begin{aligned}
&
\begin{array}{cc}
\mathbf{A} = \left(\begin{array}{cc}
\bra{0} [ q_i, [\hat{H}, q_j^{\dagger} ] ]    \ket{0} & \bra{0} [ [ q_i, \hat{H} ], R_j^{\dagger} ]  \ket{0} \\
\bra{0} [  R_i , [ \hat{H}, q_j^{\dagger} ] ] \ket{0} & \bra{0} [ R_i, [ \hat{H}, R_j^{\dagger} ] ]  \ket{0}
\end{array}
\right)%
&
\boldsymbol\Sigma = \left(\begin{array}{cc}
\bra{0} [ q_i, q_j^{\dagger} ] \ket{0} & \bra{0} [ q_i, R_j^{\dagger} ] \ket{0} \\
\bra{0} [ R_i, q_j^{\dagger} ] \ket{0} & \bra{0} [ R_i, R_j^{\dagger} ] \ket{0}
\end{array}
\right) \\[2.0em]
\mathbf{B} = \left(\begin{array}{cc}
\bra{0} [ q_i, [\hat{H}, q_j ] ]    \ket{0} & \bra{0} [ [ q_i, \hat{H} ], R_j ] \ket{0} \\
\bra{0} [  R_i , [ \hat{H}, q_j ] ] \ket{0} & \bra{0} [ R_i, [ \hat{H}, R_j ] ] \ket{0}
\end{array}
\right)%
&
\boldsymbol\Delta = \left(\begin{array}{cc}
\bra{0}  [ q_i, q_j ] \ket{0}  & \bra{0} [ q_i, R_j ] \ket{0} \\
\bra{0}  [ R_i, q_j ] \ket{0}  & \bra{0} [ R_i, R_j ] \ket{0}
\end{array}
\right)
\end{array}
\end{aligned}$$

描述电子激发的算符分为两类：一类是轨道激发算符 $q_i^{\dagger}$ 和退激发算符 $q_i$，

$$\begin{aligned}
 &
 \begin{array}{lcr}
 q_i^{\dagger} = E_{pq} = a^{\dagger}_{p\alpha} a_{q\alpha} + a^{\dagger}_{p\beta} a_{q\beta} \text{,}
&
 q_i        = E_{qp}  \text{,}
&
\text{ with }  \quad p > q
 \end{array}\end{aligned}$$

另一类是所谓的态转移算符：

$$\begin{aligned}
&
\begin{array}{lcr}
 R_i^{\dagger} = \ket{i}\bra{0} \text{,}
&
 R_i        = \ket{0}\bra{i} \text{,}
&
 \text{ with }  i \ne 0
\end{array}\end{aligned}$$

紫外–可见吸收光谱及电子圆二色谱（ECD）的强度由跃迁矩求得。跃迁矩可直接通过以下点积计算：

$$\begin{aligned}
\bra{0} \hat{V} \ket{f} = 
\left(\begin{array}{c}
\mathbf{X}^f \\
(\mathbf{Y}^f)^*
\end{array}\right)^{\dagger}
\left(\begin{array}{c}
\mathbf{C} \\
\mathbf{D}^*
\end{array}\right)
\end{aligned}$$

由根 $f$ 的本征向量 $\mathbf{X}$ 和 $\mathbf{Y}$ 以及偶极算符 $\hat{V}$ 的电子梯度 $\mathbf{C}$ 和 $\mathbf{D}$ 求得。

$$\begin{aligned}
\begin{array}{lr}
\mathbf{C} = \left(\begin{array}{c}
\bra{0} [ q_i, \hat{V} ] \ket{0} \\
\bra{0} [ R_i, \hat{V} ] \ket{0}
\end{array}\right)
&
\mathbf{D} = \left(\begin{array}{c}
\bra{0} [ q^{\dagger}_i, \hat{V} ] \ket{0} \\
\bra{0} [ R^{\dagger}_i, \hat{V} ] \ket{0}
\end{array}\right)
\end{array}
\end{aligned}$$

程序采用经专门调整的 Davidson 算法迭代求解本征值方程，同时确定能量最低的 N 个根。最耗时的步骤是用电子 Hessian 矩阵 $\mathbf{E}^{(2) }$ 变换试探向量，每个向量均包含轨道和 CI 系数两部分。实际计算所用方程与最小化 CASSCF 基态能量时计算电子梯度的方程非常相似。其他计算细节见 {ref}`sec:spectroscopyproperties.mcrpa.computational`。

(fig:MCRPA-ni-II-h2o-6)=
```{figure} ../../images/MCRPA_ni-II-h2o-6.*

六水合 Ni(II) 配离子的结构与前线轨道。
```
以下以八面体配位的六水合镍(II)配合物为例，用 MCRPA 计算其最低的几个价层激发能（结构和前线轨道见图 {numref}`fig:MCRPA-ni-II-h2o-6`）。首先，将 Ni 的 3d 和 4d 轨道纳入活性空间，使三重态基态的 CASSCF 计算收敛。随后运行 MCRPA 计算，只需用 `NRoots` 指定所需的根数。
```orca
%casscf
 nel    10  # number of active electrons
 norb   10  # number of active orbitals
 nroots  1  # only the ground state
 mult    3  # triplet multiplicity
end

%mcrpa
 NRoots 15  # number of roots / excited states
end
```
注意，与态平均 CASSCF 不同，MCRPA 的激发能不依赖于 `NRoots`，这一点与 [TDDFT](sec:spectroscopyproperties.tddft) 和 [EOM-CC](sec:spectroscopyproperties.eom) 计算相同。

也可设置 `DoOrbResp false`，在 MCTDA 或 MCRPA 计算中省略轨道响应部分。此时得到的是 [CASCI](sec:modelchemistries.casscf.excitedstates) 激发能。注意，这种 MCRPA 计算使用的是针对 CASSCF 基态优化的轨道。

(sec:spectroscopyproperties.mcrpa.results)=
## 跃迁分析

收敛后，程序对每个态列出激发向量（本征向量）中贡献最大的分量。将其与以下基态 CI 系数比较：
```orca
---------------------------------------------
CAS-SCF STATES FOR BLOCK  0 MULT= 3 NROOTS= 1
---------------------------------------------

ROOT   0:  E=   -1962.8698444660 Eh
      0.98088 [     0]: 2221100000
```
可以看出，最低激发态主要来自活性轨道 3（d<sub>yz</sub>）向活性轨道 4 和 5（d<sub>z<sup>2</sup></sub> 与 d<sub>x<sup>2</sup>-y<sup>2</sup></sub> 的混合）的跃迁。

```orca
STATE    1 3A  :  E=   0.033027 au      0.899 eV     7248.5 cm**-1


   (+) CI                                  0.72808 [    21]: 2212100000
   (+) CI                                  0.25245 [    27]: 2211200000
```
`(+)` 表示本征向量的上分量。

默认以组态为基输出 CI 本征向量中最大的元素。将 `PrintWF` 改为 `DET` 或 `CSF`，可分别以行列式或组态态函数（CSF）为基输出。

注意，CI 系数的解释也取决于活性轨道的选择，默认采用自然轨道。

有些跃迁主要来自本征向量轨道部分所描述的单电子激发。对于六水合 Ni(II) 配离子，这些激发态主要是里德伯态。下面列出第 24 个激发态中贡献最大的轨道对（上分量 `(+)` 和下分量 `(-)`）。
```orca
STATE   24 3A  :  E=   0.469596 au     12.778 eV   103064.3 cm**-1

   (+) I  24 (  35) -> V   0 (  49) :      0.01744 (c=  0.13206324)
   (+) I  26 (  37) -> V   2 (  51) :      0.02398 (c= -0.15485895)
   (+) I  24 (  35) -> V   4 (  53) :      0.02513 (c=  0.15853501)
   (+) A   0 (  39) -> V   0 (  49) :      0.26647 (c= -0.51620412)
   (+) A   7 (  46) -> V   0 (  49) :      1.55291 (c=  1.24615978)
   (+) A   0 (  39) -> V  16 (  65) :      0.11782 (c= -0.34324922)
   (+) A   7 (  46) -> V  16 (  65) :      0.73241 (c=  0.85580859)


   (-) I   0 (  11) -> A   0 (  39) :      0.05738 (c=  0.23954155)
```

(sec:spectroscopyproperties.mcrpa.ntos)=
## 自然跃迁轨道
```{index} 自然跃迁轨道（MCRPA）
```

除直接分析激发向量的各部分外，将自然跃迁轨道（NTO）可视化也有助于理解跃迁 {cite}`Martin2003,Helmich-Paris2019a`。NTO 由 MCRPA 基态到激发态 f 的跃迁密度矩阵 $\rho_{pq}^{0\to f}$ 经奇异值分解得到，因此不依赖于分子轨道各子空间（非活性、活性及虚轨道）内部的任何幺正变换，也不依赖于轨道类型（正则轨道、局域轨道、自然轨道等）。

与 [TDDFT](sec:spectroscopyproperties.tddft.natTransOrb) 和 [ROCIS](sec:spectroscopyproperties.rocis.natTransOrb) 类似，每个态均得到两组轨道，分别描述电子跃迁中给出电子的轨道（占据轨道和活性轨道）与接受电子的轨道（活性轨道和虚轨道）。CASSCF 波函数的 $\rho_{pq}^{0\to f}$ 在轨道空间中的结构见 {numref}`fig:MCRPA-nto-tdm`。

(fig:MCRPA-nto-tdm)=
```{figure} ../../images/MCRPA_nto-tdm.*

MCRPA 跃迁密度矩阵 $\rho_{pq}^{0\to f}$ 的结构
```

激发向量的组态部分对 $\rho_{pq}^{0\to f}$ 的活性–活性块有贡献，因此也计入了 NTO 分析。

要计算 NTO，只需在输入中开启 `DoNTO` 标志（`DoNTO true`）：

```orca
%mcrpa
 nroots    20    # number of roots
 DoNTO     true  # generate NTOs for converged roots
 NTOThresh 5e-5  # NTO selection threshold
end
```

程序会对**所有**根计算奇异值大于 `NTOThresh` 阈值的全部 NTO。

```orca
------------------------------------------------
NATURAL TRANSITION ORBITALS FOR STATE     1 3A  
------------------------------------------------

STATE    1 3A  :  E=   0.033027 au      0.899 eV     7248.5 cm**-1

Threshold for printing occupation numbers 1.0000e-03

     0  : n=  0.99567919
     1  : n=  0.02731085
     2  : n=  0.02231787
     ...

=> Natural Transition Orbitals (donor   ) were saved in ni-II-h2o-6-cas-8-10-mcrpa.mcrpa.1-3A_nto-donor.gbw
=> Natural Transition Orbitals (acceptor) were saved in ni-II-h2o-6-cas-8-10-mcrpa.mcrpa.1-3A_nto-acceptor.gbw
```

在上例中，态 1 最重要的给体和受体 NTO（由 `NTOThresh` 控制）写入 `gbw` 类型的文件。可用 `orca_plot` 程序（见 {ref}`sec:utilities.plot`）对 NTO 作图。对于给体 NTO，使用
```orca
orca_plot ni-II-h2o-6-cas-8-10-mcrpa.mcrpa.1-3A_nto-donor.gbw -i
```
对于受体 NTO，使用
```orca
orca_plot ni-II-h2o-6-cas-8-10-mcrpa.mcrpa.1-3A_nto-acceptor.gbw -i
```
如输出所示，NTO 按奇异值从大到小排序，最重要的 NTO 对的索引为 0。

Ni(H<sub>2</sub>O)<sub>6</sub><sup>2+</sup> 能量最低的三个价层 <sup>3</sup>T<sub>g</sub> 跃迁各自贡献最大的 NTO 对（索引为 0）见图 {numref}`fig:MCRPA_ni-II-h2o-6-ntos`。

(fig:MCRPA_ni-II-h2o-6-ntos)=
```{figure} ../../images/MCRPA_ni-II-h2o-6-ntos.*

Ni(H<sub>2</sub>O)<sub>6</sub><sup>2+</sup> 的最低能跃迁。
```

(sec:spectroscopyproperties.mcrpa.xas)=
## X 射线吸收光谱
```{index} 用 MCRPA 计算 XAS 光谱
```

MCRPA 模块还可利用芯层–价层分离（CVS）近似计算 X 射线吸收谱（XAS）。{cite}`Helmich-Paris2021c` 此类计算应采用与基态 CASSCF 或价激发能 MCRPA 计算相同的活性空间。为了求得 MCRPA 芯层激发，CVS 近似引入以下两项限制：
- 省略本征向量的组态部分，因为它描述价层活性轨道内部的价激发。
- 根据用户给出的芯层轨道列表，将本征向量的轨道部分限制为芯层–活性和芯层–虚轨道对。

以下 CVS-MCRPA 输入可用于计算臭氧最低的几个氧 K 边跃迁：
```orca
%casscf
 nel    12 # number of active electrons
 norb    9 # number of active orbitals
 nroots  1 # only the ground state
 mult    1 # singlet multiplicity
end

%mcrpa
 NRoots 15            # number of roots / excited states
 DoCVS  true          # turn on core valence separation
 OrbWin 0, 2, -1, -1  # select on the lowest 3 core orbitals
 DoNTO  true          # generate NTOs for converged roots
end
```
此处用 `OrbWin` 选取前 3 个非活性分子轨道，它们主要由三个 O 原子各自的 1s 原子轨道展开。虚轨道不受限制（首、末虚轨道的索引均设为 `-1`）。

注意，与其他[多参考方案](sec:casscf.CoreExitedStates.detailed)不同，CVS-MCRPA 计算中不得将芯层轨道加入活性空间。

下面给出最低四个芯层激发的主导 NTO 对：
(fig:MCRPA-cvs-ozone)=
```{figure} ../../images/MCRPA_ozone-cvs-ntos.*

CVS-MCRPA 计算得到的臭氧最低能氧 K 边跃迁。
```

(sec:spectroscopyproperties.mcrpa.computational)=
## 计算细节

### 大分子

本程序面向中型及更大的开壳层分子。其计算量随体系大小增长的标度与 ORCA 的一阶 CASSCF 能量算法相同，但前因子较大，因为计算成本原则上随根数线性增长。

本实现以原子轨道（AO）为基础，计算瓶颈在于根据各态的多个赝 AO 密度构建 Fock 矩阵。每个态最多有 6 个赝 AO 密度。强烈建议采用 [RIJCOSX](sec:essentialelements.ri.rijcosx) 近似，以显著降低计算成本。

MCRPA 计算中第二耗时的是带有 3 个活性指标的双电子积分 $g_{ptuv}$。考虑到程序面向较大体系，积分变换目前仅实现了恒等分解（RI）近似。

对辅助基组的要求与 CASSCF 程序相同（见 {ref}`sec:spectroscopyproperties.casscfresp`），具体如下：

-   若在 `Direct` 或 `Conventional` 模式下构造 Fock 矩阵，则采用 /C 基组对 $g_{ptuv}$ 积分作 RI 近似。

-   若采用 [RIJCOSX](sec:essentialelements.ri.rijcosx) 近似计算 Fock 矩阵，则 Fock 矩阵和 $g_{ptuv}$ 积分均使用 /JK 辅助基组。

目前尚不支持 [RIJK](sec:essentialelements.ri.rijk) 近似。

### 收敛性

运行 MCRPA 前，建议先用很严格的标准使态特定 CASSCF 能量计算收敛。[TRAH-CASSCF](sec:modelchemistries.casscf.trah) 特别适合这一目的。性质计算通常假定电子梯度为零，否则求解本征值方程或响应方程时可能出现数值问题。

本征值和本征向量由专门求解大规模 TDA 或 RPA 本征值方程的 Davidson 算法变体确定。{cite}`Olsen1988,Helmich-Paris2019a` 本征值和本征向量的精度完全由 `TolR`（默认值为 1.e-5）决定，程序将每个根的残差向量的 Frobenius 范数与该阈值比较。

与 CASSCF 方程类似，MCTDA 和 MCRPA 的收敛速度也受分子轨道选择的影响。轨道类型须在 `%casscf` 输入块中设置。MCRPA 程序不会改变已收敛的轨道和 CI 系数。对大多数计算，默认设置最合适，即非活性轨道和虚轨道采用*正则轨道*，活性轨道采用*自然轨道*，详见 {ref}`sec:modelchemistries.casscf.actorbs` 小节。对于双核过渡金属配合物等多中心体系，*局域化轨道*更合适。对于单金属配合物，纯化的 d 或 f 轨道（`ActOrbs dorbs` 或 `ddorbs`，以及 `forbs`）往往有助于分析激发，但通常会使本征值方程收敛得更慢。

为加快本征值方程的收敛，先选取部分元素构造相应子空间的完整 Hessian 和度量矩阵，直接对角化后用所得本征向量启动迭代。这称为 P 空间法或 `full` 方法，默认用于生成初始本征向量，也用于构造 TDA/RPA Davidson 算法的预条件器（`PreCond full`）。P 空间法分别对角化轨道–轨道块和组态–组态块，此处忽略轨道与组态间的耦合。P 空间的大小由关键词 `PreConMaxRed` 控制，默认为 400。增大 P 空间维数有望加快收敛，但完全对角化的成本随维数的三次方增长。也可采用近似对角 Hessian {cite}`chaban1997theor` 和度量矩阵作预条件处理（`PreCond diag`），但不能用它们生成初始本征向量。建议使用 `Precond full`。


(sec:spectroscopyproperties.mcrpa.keywords)=
## 关键词列表
```{index} MCRPA 关键词
```


```orca
%mcrpa

  NRoots       0         # The number of desired roots

  TolR         1e-5      # Convergence threshold for residual norm
  PrintWF      CFG       # print CI part in (CFG (default), CSF, or DET basis)
  TolPrint     1e-2      # Threshold for printing elements of excitation vector

  MaxRed       200       # maximum size of reduces space for ALL VECTORS IN TOTAL
  MaxIter      100       # maximum number of (Davidson) iterations
                         
  TDA          false     # Switch off full TD-CASSCF (Tamm-Dancoff approximation)
  
  DoNTO        false     # Generate Natural Transition Orbitals
  NTOThresh    1e-3      # Threshold for printing occupation numbers

  DoCVS        false     # toggle core valence separation (CVS) for XAS
  OrbWin       i0, i1, a0, a1 # first and last inactive and virtual MO, respectively

  PreCond      full      # (default) P-space preconditioner uses parts of exact
                         # Hessian matrix
               diag      # diagonal preconditioner approximate diagonal
	                 # Hessian elements

  PreConMaxRed 400       # dimension of exact Hessian for preconditioning

  DoOrbResp    true      # turn orbital response off -> CAS-CI method

  DoCD                  true  # circular dichroism calculation
  DoDipoleLength        true  # electric moments in a length formulation
  DoDipoleVelocity      true  # electric moments in a velocity formulation
  DoFullSemiclassical   false # request the calculation of complete semiclassical multipolar moments
  DecomposeFosc         false # request the decomposition of the oscillator strengths in a multipolar expansion.

```
