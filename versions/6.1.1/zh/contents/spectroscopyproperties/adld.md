```{index} 原子分解方法; ADLD(D), 原子分解方法; ADLD(D4)
```

(sec:spectroscopyproperties.adldd)=
# ADLD(D)：DFT-D 伦敦色散能的原子分解

自 6.1 版起，ORCA 提供了一种可与多种电子结构方法结合使用、在原子尺度上定量分析伦敦色散能（LD）的方法，详见 {cite}`baldinelli2024unraveling` 和 {cite}`regni2025ADLD`。该分解方案的一个特例是对 [DFT-D](sec:modelchemistries.dispersioncorrections) 伦敦色散能进行原子分解（例如，DFT-D4 对应 ADLD(D4)）。该方案适用于 D2、D3 和 D4。用于基于 DLPNO 的 LED 方法的原始方案见 [ADLD(LED) 一节](sec:spectroscopyproperties.led.ad)。

(sec:spectroscopyproperties.adld.dftd.theory)=
## 理论

为求得各原子的 DFT-D 色散能，将每个原子对的色散贡献均分给组成该对的两个原子，并对所有原子求和：

$$ E_{\text{disp}}^{\text{DFT-D}} (AB) = \sum_{A>B} \epsilon_{AB}^{\text{DFT-D}} = \frac{1}{2} \sum_{A} \sum_{B \neq A} \epsilon_{AB}^{\text{DFT-D}} = \sum_{A} \epsilon_{A}^{\text{DFT-D}} (AB)
$$ (eqn:spectroscopyproperties.adld.dftd.theory.ab) 

如果计算中包含三体效应，分解时也计入三体贡献：

$$ E_{\text{disp}}^{\text{DFT-D}} (ABC) = \sum_{A>B>C} \epsilon_{ABC}^{\text{DFT-D}} = \frac{1}{6} \sum_{A} \sum_{B \neq A \neq C} \epsilon_{ABC}^{\text{DFT-D}} = \sum_{A} \epsilon_{A}^{\text{DFT-D}} (ABC)
$$ (eqn:spectroscopyproperties.adld.dftd.theory.abc) 

(sec:spectroscopyproperties.adld.dftd.basicusage)=
### 基本用法

在简单输入行中使用 `!ADLD` 关键词即可启用 LD 能量的原子分解。

```orca
! PBE D3 def2-TZVP ADLD
```

(sec:spectroscopyproperties.adld.dftd.example)=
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

(sec:spectroscopyproperties.adld.dftd.keywords)=
### 关键词

(tab:spectroscopyproperties.ADLD.dftd.keywords.simple)=
:::{table} 对采用 DFT-D 校正计算的伦敦色散能进行原子分解的简单输入关键词。
| 关键词                         | 说明                                      |
|:--------------------------------|:-------------------------------------------------|
| `ADLD`                          | 启用伦敦色散能的原子分解             |
:::
