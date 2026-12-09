```{index} 原子分解方法; ADLD(D), 原子分解方法; ADLD(D4);
```

(sec:spectroscopyproperties.adlddnl)=
# ADLD(D/NL)：DFT-D/NL 伦敦色散能的原子分解

从 6.1 版起，ORCA 提供了一种可与多种电子结构方法结合使用的方法，用于在原子尺度上定量分析伦敦色散（LD）能，详见 {cite}`baldinelli2024unraveling` 和 {cite}`regni2025ADLD`。这一分解方案的特例包括 [DFT-D](sec:modelchemistries.dispersioncorrections) 色散能的原子分解（例如 DFT-D4 对应 ADLD(D4)），适用于 D2、D3 和 D4；从第 7 版起，还可对 [DFT-NL](sec:modelchemistries.dispersioncorrections.nl.theory) 的非局域色散能进行原子分解。针对基于 DLPNO 的 LED 方法提出的原始方案见 [ADLD(LED) 一节](sec:spectroscopyproperties.led.ad)。

(sec:spectroscopyproperties.adlddnl.dftd)=
## ADLD(D)：DFT-D 伦敦色散能的原子分解

(sec:spectroscopyproperties.adlddnl.dftd.theory)=
### 理论

为求得各原子的 DFT-D 色散能，将每个原子对的色散贡献均分给组成该对的两个原子，并对所有原子求和：

$$ E_{\text{disp}}^{\text{DFT-D}} (AB) = \sum_{A>B} \epsilon_{AB}^{\text{DFT-D}} = \frac{1}{2} \sum_{A} \sum_{B \neq A} \epsilon_{AB}^{\text{DFT-D}} = \sum_{A} \epsilon_{A}^{\text{DFT-D}} (AB)
$$ (eqn:spectroscopyproperties.adlddnl.dftd.theory.ab) 

如果计算中包含三体效应，分解时也计入三体贡献：

$$ E_{\text{disp}}^{\text{DFT-D}} (ABC) = \sum_{A>B>C} \epsilon_{ABC}^{\text{DFT-D}} = \frac{1}{6} \sum_{A} \sum_{B \neq A \neq C} \sum_{C \neq A \neq B}\epsilon_{ABC}^{\text{DFT-D}} = \sum_{A} \epsilon_{A}^{\text{DFT-D}} (ABC)
$$ (eqn:spectroscopyproperties.adlddnl.dftd.theory.abc) 

(sec:spectroscopyproperties.adlddnl.dftd.basicusage)=
### 基本用法

在简单输入行中使用 `!ADLD` 关键词即可启用 LD 能量的原子分解。

```orca
! PBE D3 def2-TZVP ADLD
```

(sec:spectroscopyproperties.adlddnl.dftd.example)=
### 示例

以下输入文件以水二聚体为例，在 B3LYP-D4/def2-TZVP 水平上分析各原子的色散能：

```orcainput
! B3LYP D4 def2-TZVP ADLD

# H2O dimer geometry optimized at the B3LYP-D4/def2-TZVP level.

* xyz 0 1
  O       0.00736774224494      0.01160693915772      0.01654049355157
  H       0.96923953706804      0.01163512314627     -0.00786387302697
  H      -0.23645852051665      0.94172445362186     -0.01797690491825
  O      -0.98965374142797     -1.29474095640989      2.41552530001642
  H      -0.69837507632022     -0.90508483715064      1.57804074703869
  H      -1.52582551183659     -2.04783550111168      2.15519678840530
*
```

相应的输出如下。程序以原子单位列出各原子的 LD 能量，并给出总色散能。其他 -D 校正采用相同的输出格式。

```orca
------------------------------------------------------------
      ADLD - Atomic Decomposition of London Dispersion      
------------------------------------------------------------

Atom   Type     Dispersion (a.u.)
---------------------------------
 1      O            -0.000523477  
 2      H            -0.000128807  
 3      H            -0.000128264  
 4      O            -0.000477971  
 5      H            -0.000163561  
 6      H            -0.000120093  

Total dispersion     -0.001542174
```

(sec:spectroscopyproperties.adlddnl.dftd.keywords)=
### 关键词

:::{tabularcolumns} \Y{0.35}\Y{0.65}
:::
(tab:spectroscopyproperties.adlddnl.dftd.keywords.simple)=
:::{flat-table} ADLD(D) 的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `ADLD`
  - 启用伦敦色散能的原子分解
:::


```{index} 原子分解方法; ADLD(NL);
```

(sec:spectroscopyproperties.adldnl.dftnl)=
## ADLD(NL)：DFT-NL 伦敦色散能的原子分解

(sec:spectroscopyproperties.adldnl.dftnl.theory)=
### 理论

VV10 相关能 $E_c^{\mathrm{VV10}}$ 由非局域贡献 $E_c^{\mathrm{NL}}$ 和常数项 $\beta N$ 组成：

$$
E_c^{\mathrm{VV10}} = E_c^{\mathrm{NL}} + \beta N
$$ (eqn:spectroscopyproperties.adlddnl.dftnl.theory.vv10) 

非局域项描述长程色散相互作用，常数项 $\beta N$ 则保证 $E_c^{\mathrm{VV10}}$ 在均匀电子气极限下为零，从而避免重复计入与该校正配合使用的泛函已描述的相关能。ADLD(NL) 仅分解二重积分 $E_c^{\mathrm{NL}}$。在按 Becke 方案划分的原子网格上计算该项可得：

$$
E_c^{\mathrm{NL}} = \frac{1}{2} \sum_{A} \sum_{i \in A} \sum_{B} \sum_{j \in B} \epsilon_{ij}^{AB},
\qquad
\epsilon_{ij}^{AB} = w_{Ai}\, n(r_{Ai})\, w_{Bj}\, n(r_{Bj})\, \phi(r_{Ai}, r_{Bj})
$$ (eqn:spectroscopyproperties.adlddnl.dftnl.theory.becke) 

其中，$w_{Ai}$ 为求积权重，网格点 $r_{Ai} = R_A + r_i$ 由以原子核 $A$ 为中心的单中心网格 $r_i$ 生成。

与 [ADLD(D)](sec:spectroscopyproperties.adlddnl.dftd) 类似，将每个成对项 $\epsilon_{ij}^{AB}$ 均分给两个相互作用的中心，原子 $A$ 的贡献因而为：

$$
E_{c,A}^{\mathrm{NL}} = \frac{1}{2} \sum_{i \in A} \sum_{B} \sum_{j \in B} \epsilon_{ij}^{AB},
\qquad
\sum_{A} E_{c,A}^{\mathrm{NL}} = E_c^{\mathrm{NL}}
$$ (eqn:spectroscopyproperties.adlddnl.dftnl.theory.decomp) 

无论在 SCF 完成后计算非局域项（NL），还是自洽地计算非局域项（SCNL），均可应用这一分解方案。

:::{admonition} 使用建议
分解结果对原子网格非常敏感。如需更高精度，可通过 `%method` 块中的 `VdWIntAcc` 关键词增加径向网格点数。详情见 {numref}`sec:essentials.numericalintegration.gridothers.nonlocal`。
:::

(sec:spectroscopyproperties.adlddnl.dftnl.basicusage)=
### 基本用法

在简单输入行中使用 `!ADLD` 关键词即可启用非局域 LD 能量的原子分解。

```orca
! B3LYP NL def2-TZVP ADLD
```

(sec:spectroscopyproperties.adlddnl.dftnl.example)=
### 示例

以下输入文件以水二聚体为例，在 B3LYP-NL/def2-TZVP 水平上分析各原子的色散能：

```orcainput
! B3LYP NL def2-TZVP ADLD

# H2O dimer

* xyz 0 1
  O       0.00736774224494      0.01160693915772      0.01654049355157
  H       0.96923953706804      0.01163512314627     -0.00786387302697
  H      -0.23645852051665      0.94172445362186     -0.01797690491825
  O      -0.98965374142797     -1.29474095640989      2.41552530001642
  H      -0.69837507632022     -0.90508483715064      1.57804074703869
  H      -1.52582551183659     -2.04783550111168      2.15519678840530
*
```

相应的输出如下。程序以原子单位列出各原子的 LD 能量及其总和。

```orca
------------------------------------------------------------
      ADLD - Atomic Decomposition of London Dispersion
------------------------------------------------------------

Atom   Type     Dispersion (a.u.)
---------------------------------
 1      O            -0.006872107
 2      H            -0.001730968
 3      H            -0.001698711
 4      O            -0.006913180
 5      H            -0.002298695
 6      H            -0.001728019

Total dispersion     -0.021241680
```

(sec:spectroscopyproperties.adlddnl.dftnl.keywords)=
### 关键词

:::{tabularcolumns} \Y{0.35}\Y{0.65}
:::
(tab:spectroscopyproperties.adlddnl.dftnl.keywords.simple)=
:::{flat-table} ADLD(NL) 的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `ADLD`
  - 启用伦敦色散能的原子分解
:::