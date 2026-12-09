(sec:modelchemistries.3cmethods)=
```{index} DFT-3c
```
# 复合方法（3c 方法）

复合 [HF](sec:essentials.hartreefock) 和 [DFT](../modelchemistries/DensityFunctionalTheory.md) 方法采用规模较小、专门设计的[基组](../essentials/basisset.md)，并辅以特定校正，仅需接近基组极限的计算所需成本的一小部分，即可达到较高精度。其中最具代表性的是 Grimme 及其合作者提出的“3c”方法。

(sec:modelchemistries.3cmethods.hf3c)=
```{index} HF-3c
```
## HF-3c

HF-3c 是一种基于 [Hartree-Fock](sec:essentials.hartreefock) 的快速方法，用于计算超大分子体系的结构、振动频率和非共价相互作用能 {cite}`sure_hf3c`。电子能量计算从采用小型高斯原子轨道基组的标准 HF 计算出发。所用基组称为 MINIX，它为不同组别的元素选用不同的基函数，见 {numref}`tab:modelchemistries.3cmethods.minix`。在 ORCA 中，HF-3c 可用于直至 Pu（Z = 94）的所有元素。

:::{tabularcolumns} \Y{0.28}\Y{0.72}
:::
(tab:modelchemistries.3cmethods.minix)=
:::{flat-table} MINIX 基组的组成
:header-rows: 1
:class: footnotesize

* - 元素
  - 基组

* - H-He, B-Ne
  - MINIS

* - Li-Be
  - MINIS+1(p)

* - Na-Mg
  - MINIS+1(p)

* - Al-Ar
  - MINIS+1(d)

* - K-Zn
  - SV

* - Ga-Kr
  - SVP

* - Rb-Rn
  - def2-SVP 配合 def-ECPs

* - Fr-Lr
  - def-SVP 配合 def-ECPs

:::

在 HF 能量 $E_{\text{tot} }^{\text{HF/MINIX} }$ 上加三个校正项，分别用于计入 London 色散相互作用、校正基组重叠误差（BSSE），以及弥补基组缺陷引起的键长高估。校正后的总能量为

$$ 
  E_{\text{tot} }^{\text{HF-3c} } = E_{\text{tot} }^{\text{HF/MINIX} } + E_{\text{disp} }^{\text{D3(BJ) }} + E_{\text{BSSE} }^{\text{gCP} } + E_{\text{SRB} }.
$$ (eqn:modelchemistries.3cmethods.hf3c.hf3c)

第一项 $E_{\text{disp} }^{\text{D3(BJ) }}$ 是由 [D3 色散校正](sec:modelchemistries.dispersioncorrections.dftd.theory)方案 {cite}`grimme2010chem` 得到的原子对 London 色散能，采用 Becke-Johnson（BJ）阻尼 {cite}`becke2005chem,johnson2005chem,johnson2006chem`（见 {ref}`sec:modelchemistries.dispersioncorrections.dftd.theory`）。第二项 $E_{\text{BSSE} }^{\text{gCP} }$ 是用于校正 BSSE 的[几何均衡校正（gCP）](sec:essentials.counterpoise.gcp) {cite}`KrusegCP`（见 {ref}`sec:essentials.counterpoise.gcp`）。针对 HF-3c，以 S66 测试集中各复合物的参考相互作用能 {cite}`resac2011chem` 重新拟合了三个常用 D3 参数 $s_8$、$a_1$ 和 $a_2$，得到 $s_8=0.8777$、$a_1=0.4171$ 和 $a_2=2.9149$。与通常做法一样，将 $s_6$ 设为 1，以确保正确的渐近极限；拟合时已计入 gCP 校正。

最后一项 $E_{\text{SRB} }$ 是短程校正，用于弥补小基组或极小基组的缺陷。它校正电负性元素共价键长的系统性高估，按所有原子对求和计算：

$$ 
  E_{\text{SRB} } = -s \sum_{A}^{\text{Atoms} } \sum_{B \neq A}^{\text{Atoms} }(Z_A Z_B)^{3/2}\exp(-\gamma (R_{AB}^{0,\text{D3} })^{3/4}R_{AB})
$$ (eqn:modelchemistries.3cmethods.hf3c.srb)

其中，$R_{AB}^{0,\text{D3} }$ 是 D3 方案中由*从头算*确定的默认截断半径 {cite}`grimme2010chem`，$Z_A$ 和 $Z_B$ 是核电荷。该校正适用于直至氩的所有元素。经验拟合参数 $s=0.03$ 和 $\gamma= 0.7$ 通过以下条件确定：在 107 个小型有机分子的 B3LYP-D3(BJ)/def2-TZVPP 平衡结构上，使各原子所受的 HF-3c 合力趋于零。更多细节见原始文献 {cite}`sure_hf3c`。

HF-3c 只能通过以下简单关键词调用：

```orca
!HF-3c
```

`!HF-3c` 是复合关键词，等价于 `!HF MINIX D3BJ GCP(HF/MINIX) PATOM`，因此无需另行指定基组等设置。选用 `PATOM` 初猜，是因为为默认初猜构建网格可能比实际执行一步 SCF 迭代更耗时。只有在 `%method` 块中手动设置才能更改初猜。

积分处理模式默认为 `Conventional`。将双电子积分存于磁盘，或在条件允许时存于内存，可大幅节省计算量。若要使用 `Direct` 模式，须在 `%scf` 输入块中指定：

```orca
%scf
  SCFMode Direct
end
```

输出分别列出 D3 和 gCP 所用的参数与校正值。由于 SRB 校正也由 `otool_gcp` 计算，其结果列在 gCP 输出部分。`Total correction to HF/MINIX` 是三项校正（D3、gCP 和 SRB）之和，`FINAL SINGLE POINT ENERGY` 是式 {eq}`eqn:modelchemistries.3cmethods.hf3c.hf3c` 给出的 HF-3c 总能量。

```orca
-------------------------------------------------------------------------------
                          DFT DISPERSION CORRECTION

                                DFTD3 V2.1  Rev 6
                          USING Becke-Johnson damping
-------------------------------------------------------------------------------
The default Hartree-Fock  is recognized
Active option DFTDOPT                   ...         4

molecular C6(AA) [au] = 1689.256597


            DFT-D V3
 parameters
 using HF/MINIX parameters
 s6 scaling factor         :     1.0000
 a1 scaling factor         :     0.4171
 s8 scaling factor         :     0.8777
 a2 scaling factor         :     2.9149
 ad hoc parameters k1-k3   :    16.0000     1.3333    -4.0000

 Edisp/kcal,au: -32.163184627631  -0.051255291794
 E6   /kcal   : -18.007221978
 E8   /kcal   : -14.155962649
 % E8         :  44.012938437

-------------------------   ----------------
Dispersion correction            -0.051255292
-------------------------   ----------------


------------------------------------------------------------------------------

                  g C P  - geometrical counterpoise correction

------------------------------------------------------------------------------
Method:  hf/minix

Parameters:   sigma        eta         alpha        beta
              0.1290      1.1526      1.1549       1.1763
Egcp:       0.0723150636 a.u.
Ebas:      -0.0636976872 a.u.
------------------   -----------------
gCP+bas correction         0.008617376
------------------   -----------------
----------------------------   ----------------
Total correction to HF/MINIX       -0.042637915
----------------------------   ----------------


-------------------------   --------------------
FINAL SINGLE POINT ENERGY      -163.002895262171
-------------------------   --------------------
```

对于直至 Xe 的元素，默认采用 Hückel 初猜。对于 Xe 之后的元素，由于相应 ECP 基组缺少 Hückel 参数，且目前尚未实现其他模型，初猜模式改为 `HCore`。若计算只涉及轻元素、因而未使用 ECP，可忽略输出中的 ECP 信息。

(sec:modelchemistries.3cmethods.b973c)=
```{index} B97-3c
```
## B97-3c

B97-3c {cite}`grimme_b973c` 是另一种用于热化学、结构和非共价相互作用的复合 DFT 方法，其设计还特别考虑了过渡金属化学和其他相关效应较强的体系。该方法以 B97 GGA 为基础，结合含三体贡献的 [D3(BJ) 色散校正](sec:modelchemistries.dispersioncorrections.dftd.theory)、短程键长校正和经过修改与精简的三重 $\zeta$ 基组 def2-mTZVP。其计算成本介于 HF-3c 和 [PBEh-3c](sec:modelchemistries.3cmethods.pbeh3c) 之间（对大体系约为 [HF-3c](sec:modelchemistries.3cmethods.hf3c) 的两倍）。ORCA 中的 B97-3c 可用于直至 Pu（Z = 94）的所有元素。

B97-3c 可通过以下简单输入关键词调用：

```orca
!B97-3c
```

(sec:modelchemistries.3cmethods.r2scan3c)=
```{index} r²SCAN-3c
```
## r²SCAN-3c

$r^2$SCAN-3c 复合方法 {cite}`grimme2020r2scan3c` 是一种稳健的通用电子结构方法，可用于热化学、几何结构和非共价相互作用。在初步测试中，对开壳层与闭壳层过渡金属配合物均表现稳定。该方法以 $r^2$SCAN {cite}`furness2020r2scan` meta-GGA 为基础，结合 [D4 色散校正](sec:modelchemistries.dispersioncorrections.dftd.theory) {cite}`ehlert2020r2scand4` 和[几何均衡校正](sec:essentials.counterpoise.gcp) {cite}`KrusegCP`。与 [B97-3c](sec:modelchemistries.3cmethods.b973c) 的 def2-mTZVP 基组相比，改进的三重 $\zeta$ 基组 def2-mTZVPP 对轻主族元素采用了更大且更一致的基组，计算效率却几乎相同。$r^2$SCAN-3c 的计算成本略高于 [B97-3c](sec:modelchemistries.3cmethods.b973c)。ORCA 中的 $r^2$SCAN-3c 可用于直至 Lr（Z = 103）的所有元素。

用以下简单关键词调用：

```orca
!r2SCAN-3c
```

(sec:modelchemistries.3cmethods.pbeh3c)=
```{index} PBEh-3c
```
## PBEh-3c

PBEh-3c 是一种高效的电子结构方法，在几何优化和非共价复合物相互作用能计算中表现尤佳。{cite}`grimme_pbeh3c` 它采用 Perdew-Burke-Ernzerhof（PBE）泛函的全局杂化形式，含较高比例的非局域 Fock 交换（42%），并配合价层双 ζ 高斯原子轨道基组（def2-mSVP）。基组重叠误差（BSSE）和 London 色散效应分别用 [gCP](sec:essentials.counterpoise.gcp) 和 [D3](sec:modelchemistries.dispersioncorrections.dftd.theory) 方案处理（见上文）。基组构成如下：

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:modelchemistries.3cmethods.def2msvp)=
:::{flat-table} def2-mSVP 基组的组成
:header-rows: 1
:class: footnotesize

* - 元素
  - 基组

* - H
  - def2-SV(P)（$\alpha$ 乘以 1.2）

* - He
  - def2-SVP(-p)

* - Li-Be,Na-Kr
  - def2-SV(P)

* - B,Ne
  - Ahlrichs 的 DZ 加上 def2-SVP 的极化函数

* - C-F
  - Ahlrichs 的 DZ 加上 6-31G\* 的极化函数

* - Rb-Rn
  - def2-SVP 配合 def2 ECPs

* - Fr-Lr
  - def-SVP 配合 def-ECPs

:::

分子间和分子内 BSSE 均采用式 {eq}`eqn:essentials.counterpoise.gcp.ecp-gcp` 的 [gCP](sec:essentials.counterpoise.gcp) 表达式处理，但引入了阻尼函数（类似式 {eq}`eqn:modelchemistries.dispersioncorrections.dftd.theory.zero` 中的零阻尼）。与无阻尼形式相比，加入阻尼显著改善了热化学计算结果。London 色散效应采用含三体项和 BJ 阻尼的 [DFT-D3](sec:modelchemistries.dispersioncorrections.dftd.theory) 方案处理。与相关的 HF-3c 方法相比，PBEh-3c 成本略高，但几何结构明显更准确，大致达到 MP2 水平（对非共价结构甚至更好），而成本远低于 MP2。由于含有适量非局域 Fock 交换，该方法较少受到 GGA 中常见的自相互作用误差影响，同时仍可用于 Hartree-Fock 失效的强相关体系。ORCA 中的 PBEh-3c 可用于直至 Pu（Z = 94）的所有元素。

PBEh-3c 可用以下简单关键词调用：

```orca
!PBEh-3c
```

与 HF-3c 一样，直至 Xe 的所有元素默认采用 Hückel 初猜，Xe 之后的元素则改用 `HCore`。若计算只涉及轻元素且未使用 ECP，可忽略输出中的 ECP 信息。

(sec:modelchemistries.3cmethods.b3lyp3c)=
```{index} B3LYP-3c
```
## B3LYP-3c

Grimme 等人为高效计算气相红外光谱而提出了 B3LYP-3c 方法组合。{cite}`grimme2020b3lyp3c` 它将标准 B3LYP 泛函与 [D3(BJ)-ATM 色散校正](sec:modelchemistries.dispersioncorrections.dftd.theory)、def2-mSVP 基组和[几何均衡校正](sec:essentials.counterpoise.gcp)结合使用。ORCA 中的 B3LYP-3c 可用于直至 Pu（Z = 94）的所有元素。可用以下简单输入关键词调用：

```orca
!B3LYP-3c
```

也可手动指定各组成部分：

```orca
!B3LYP D3BJ GCP(DFT/SV(P)) def2-mSVP ABC
```

(sec:modelchemistries.3cmethods.wb97x3c)=
```{index} ωB97X-3c
```
## $\omega$B97X-3c

$\omega$B97X-3c 复合方法 {cite}`grimme2022wb97x3c` 基于 $\omega$B97X-V 泛函，结合了为分子计算专门优化的极化价层双 $\zeta$ 基组（vDZP）和专门适配的 D4 色散校正。vDZP 基组采用大核 ECP；与常规双 $\zeta$ 基组相比，其基组重叠误差和基组不完备误差都很小。在标准基准集上的全面测试表明，$\omega$B97X-3c 的表现可与使用四重 $\zeta$ 基组的高性能杂化 DFT 方法相当，而计算成本仅为后者的一小部分。$\omega$B97X-3c 统一适用于直至 Rn 的所有元素（Z = 1--86）。

用以下简单关键词调用：

```orca
!wB97X-3c
```

若只使用 vDZP 基组，可按如下方式指定（相应的大核 ECP 将自动调用）：

```orca
!vDZP
```

(sec:modelchemistries.3cmethods.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:modelchemistries.3cmethods.keywords.simple)=
:::{flat-table} 3c 复合方法的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `HF-3c`
  - 调用 [HF-3c](sec:modelchemistries.3cmethods.hf3c) 方法

* - `B97-3c`
  - 调用 [B97-3c](sec:modelchemistries.3cmethods.b973c) 方法

* - `LibXC(B97-3c)`
  - 调用 [B97-3c](sec:modelchemistries.3cmethods.b973c) 方法，使用 [LibXC](sec:modelchemistries.dft.libxc)

* - `r2SCAN-3c`
  - 调用 [$r^2$SCAN-3c](sec:modelchemistries.3cmethods.r2scan3c) 方法

* - `PBEh-3c`
  - 调用 [PBEh-3c](sec:modelchemistries.3cmethods.pbeh3c) 方法

* - `B3LYP-3c`
  - 调用 [B3LYP-3c](sec:modelchemistries.3cmethods.b3lyp3c) 方法

* - `wB97X-3c`
  - 调用 [$\omega$B97X-3c](sec:modelchemistries.3cmethods.wb97x3c) 方法

:::
