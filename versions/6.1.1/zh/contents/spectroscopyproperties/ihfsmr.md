```{index} IH-FSMR, 用 IH-FSMR 计算激发态
```

(sec:spectroscopyproperties.ihfsmrcc)=
# 用 IH-FSMR-CCSD 计算激发态

将单激发空间与双激发及更高阶激发空间解耦的另一种途径是采用 Fock 空间多参考耦合簇（FSMRCC）方法。该方法类似于 STEOM-CCSD，但理论表述灵活得多。

(sec:spectroscopyproperties.ihfsmrcc.general)=
## 概述

FSMRCC 最初基于有效哈密顿量（EH）建立。EH 理论的基本思想是从哈密顿算符的完整本征值谱中求出选定的本征值。为此，将整个组态空间划分为模型空间和外部空间，相应的投影算符分别为 $P_{M}$ 和 $Q_{M}$（见 {numref}`fig:ihfsmrcc_ms`）。对 EH 进行对角化即可计入模型空间内各组态相互作用产生的非动态相关。动态相关则源于模型空间组态与外部空间组态之间的相互作用。这一相互作用通过普适波算符 $\Omega$ 引入，其参数化形式使其作用于模型空间时可生成精确波函数。价普适波算符 $\Omega$ 的形式为

$$\begin{aligned}
\Omega=e^{\tilde{S}^{\left( p,h \right)} }\end{aligned}$$

其中，花括号表示簇算符的正规排序，$\tilde{S}^{\left( p,h \right)}$ 定义为

$$\begin{aligned}
\tilde{S}^{\left( p,h \right)}=\sum_{k=0}^{p}\sum_{l=0}^{h}\tilde{S}^{\left( k,l \right)}\end{aligned}$$

簇算符 $\tilde{S}^{\left( k,l \right)}$ 除了能产生空穴和粒子，还能恰好湮灭 k 个活性粒子和 l 个活性空穴。$\tilde{S}^{\left( p,h \right)}$ 包含 Fock 空间所有较低扇区的 $\tilde{S}^{\left( k,l \right)}$ 算符。$\tilde{S}^{\left( 0,0 \right)}$ 等价于标准单参考耦合簇理论中的 $\hat{T}$ 算符。(p,h) 价体系的 EH 可定义为

$$\begin{aligned}
\hat{H}_{eff}=P_{M}^{\left( p,h \right)}\Omega^{-1}\hat{H}\Omega P_{M}^{\left( p,h \right)}\end{aligned}$$

然而，$\Omega^{-1}$ 在某些情况下可能没有良好定义，因此很少采用上述 EH 定义。求解方程时通常采用 Block-Lindgren 方法，其定义为

$$\begin{aligned}
P_{M}^{\left( p,h \right)}\left[  \hat{H}\Omega -\Omega\hat{H}_{eff}\right]P_{M}^{\left( p,h \right)}=0\end{aligned}$$

$$\begin{aligned}
Q_{M}^{\left( p,h \right)}\left[  \hat{H}\Omega -\Omega\hat{H}_{eff}\right]P_{M}^{\left( p,h \right)}=0\end{aligned}$$

(fig:ihfsmrcc_ms)=
```{figure} ../../images/ihfsmrcc_ms.*

在有效哈密顿量（EH）理论中，组态空间分为模型空间和外部空间；在中间哈密顿量（IH）理论中，则分为模型空间、中间空间和外部空间。$P$ 和 $Q$ 表示相应的投影算符。

```

当模型空间与外部空间在能量上分隔不充分时，该方法会遇到收敛困难，通常称为侵入态问题。在中间哈密顿量（IH）表述中，组态空间划分为主空间（M）、中间空间（I）和外部空间（O）三个子空间（见 {numref}`fig:ihfsmrcc_ms`），对应的投影算符分别为 $P_{M}$、$P_{I}$ 和 $Q_{O}$。中间空间在模型空间与外部空间之间起缓冲作用。对 IH 进行对角化后，所得本征值中的一部分对应于 EH 理论给出的主空间本征值。单激发态扇区 (1,1) 的 IH 定义为

$$\begin{aligned}
H_{I}^{\left( 1,1 \right)}=P_{O}^{\left( 1,1 \right)}\bar{H}P_{O}^{\left( 1,1 \right)}+P_{O}^{\left( 1,1 \right)}\bar{H}Y^{\left( 1,1 \right)}P_{M}^{\left( 1,1 \right)}\end{aligned}$$

其中各参数的含义如下：

$$\begin{aligned}
Y^{\left( 1,1 \right)}=Q_{O}^{\left( 1,1 \right)}\left\{S_{2}^{\left( 0,1 \right)} +S_{2}^{\left( 1,0 \right)}+  S_{2}^{\left( 0,1 \right)}S_{1}^{\left( 1,0 \right)} +S_{2}^{\left( 1,0 \right)}S_{1}^{\left( 0,1 \right)}+S_{2}^{\left( 1,0 \right)}S_{2}^{\left( 0,1 \right)}\right\}P_{M}^{\left( 1,1 \right)}\end{aligned}$$

从已收敛的 EOMIP-CCSD 和 EOMEA-CCSD 计算中，分别选取与活性空穴和活性粒子对应的适当本征矢量，对其进行中间归一化，即可分别提取 $S^{\left( 1,0 \right)}$ 和 $S^{\left( 0,1 \right)}$。整个过程如下：

-   求解基态耦合簇方程

-   构造 $\hat{\bar{H} }=e^{-\hat{T} }\hat{H}e^{\hat{T} }$

-   求解 EOMIP 和 EOMEA 方程

-   提取 $\hat{S}$ 振幅

-   构造经第二次相似变换得到的哈密顿量 $H_{I}^{\left( 1,1 \right)}$

-   在 CIS 空间中将 $H_{I}^{\left( 1,1 \right)}$ 对角化

STEOM-CCSD 的自动活性空间选择方案及所有加速选项（包括 bt-PNO 和 COSX）也适用于 IH-FSMR-CCSD。IH-FSMR-CCSD 的各项控制关键词与 {ref}`sec:spectroscopyproperties.steom` 中所述的 STEOM-CCSD 关键词相似。

目前 IH-FSMR-CCSD 尚无 UHF 版本。

(sec:spectroscopyproperties.ihfsmr.properties)=
## 性质

利用收敛的 IH-FSMR-CC 本征矢量，可采用类似 CIS 的简单形式计算跃迁性质。IH-FSMR-CCSD 计算默认计算跃迁矩。

(sec:spectroscopyproperties.ihfsmr.Solvation)=
## 溶剂化校正

可对 IH-FSMR-CCSD 施加简单的微扰校正来近似描述溶剂效应：

$$\begin{aligned}
\omega_{k}=\omega^{0}_{k}+\frac{1}{2} \bar{V}^{\Delta}\bar{Q}^{\Delta}\end{aligned}$$

其中各参数的含义如下：

$$\begin{aligned}
\omega^{0}_{k}=\hat{L_{K} }H_{I}^{\left( 1,1 \right)} \hat{R_{K} }\end{aligned}$$

CPCM 修正通过修正后的 Hartree–Fock 轨道直接进入 $H_{I}^{\left( 1,1 \right)}$。在非平衡情形下，微扰修正可简单写为

$$\begin{aligned}
\omega_{k}^{neq}=\omega^{0,neq}_{k}+\frac{1}{2} \bar{V}\left( P_{\Delta}^{neq}\right) \bar{Q}\left( P_{\Delta}^{neq}\right)\end{aligned}$$

其中各参数的含义如下：

$$\begin{aligned}
P_{\Delta}^{neq}=L_{k}R_{k}\end{aligned}$$

典型输入文件如下：

```{literalinclude} ../../orca_working_input/ihfsmrccPCM.inp
:language: orca
```

上述输入得到如下输出：

```orca
---------------------------------
     CALCULATED SOLVENT SHIFTS   
            CPCM  MODEL          
---------------------------------

Contributions of the 'fast' term to the solvent shift

 State Shift(Eh) Shift(eV) Shift(cm**-1) Shift(nm) E_FSMRCC(eV)  E_FSMRCC+SHIFT(eV)
-------------------------------------------------------------------------------
   0: -0.0058000 -0.158    -1273.0        3.3      7.814          7.656
   1: -0.0133523 -0.363    -2930.5        5.0      9.650          9.287
   2: -0.0053622 -0.146    -1176.9        1.8     10.144          9.998
   3: -0.0078092 -0.212    -1713.9        2.2     10.958         10.746
   4: -0.0040294 -0.110     -884.4        1.0     11.534         11.424
   5: -0.0137147 -0.373    -3010.0        3.3     12.003         11.630
   6: -0.0093172 -0.254    -2044.9        2.2     12.131         11.878
   7: -0.0077514 -0.211    -1701.2        1.7     12.562         12.352
```

该微扰修正仅改变跃迁能，不改变波函数或跃迁矩。
