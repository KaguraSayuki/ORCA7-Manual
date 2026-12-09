```{index} CAS-DFT
```

(sec:modelchemistries.casdft)=
# CASSCF 与 DFT

完全活性空间自洽场（[CASSCF](sec:modelchemistries.casscf)）方法能够有效描述静态相关效应，例如开壳层分子或共价键解离时出现的静态相关。不过，CASSCF 对动态相关的描述不充分，在实际预测能量和分子性质时，其精度往往不足。

将 CASSCF 与密度泛函理论（[DFT](sec:modelchemistries.dft)）结合的混合方法，为 [NEVPT2](sec:modelchemistries.nevpt2) 和 [CASPT2](sec:modelchemistries.caspt2) 等传统二阶微扰方法提供了另一种选择。

自 ORCA 6.1 起，程序提供以下 CASSCF-DFT 混合方法：
- 长程 CASSCF 与短程 DFT（[srDFT](sec:modelchemistries.casdft.general.srdft)）
- 多组态对密度泛函理论（[MCPDFT](sec:modelchemistries.casdft.general.mcpdft)）

(sec:modelchemistries.casdft.general)=
## 概述


```{index} MCPDFT
```

(sec:modelchemistries.casdft.general.mcpdft)=
### 多组态对密度泛函理论

MCPDFT 按下式计算 Kohn-Sham DFT 能量：

$$
E &= E^{1} + E^{\text{H}} + E^{\text{xc}}[\rho,\Pi] \\
  &= \sum_{pq} h_{pq} D_{pq} + \frac{1}{2} \sum_{pqrs} D_{pq} D_{rs} g_{pqrs} + E^{\text{xc}}[\rho,\Pi]
$$

其中，一体密度矩阵（$D_{pq}$）和二体密度矩阵（$d_{pqrs}$）均来自先前的 CASSCF 计算。

为考虑开壳层体系的自旋极化并提高整体精度， 在计算交换相关（xc）能时使用电子对在同一点的密度（同位对密度）$\Pi(\boldsymbol{r})$：

$$
\Pi = \sum_{pqrs} d_{pqrs} \, \phi_p(\boldsymbol{r}) \, \phi_q(\boldsymbol{r}) \, \phi_r(\boldsymbol{r}) \, \phi_s(\boldsymbol{r})
$$

由此可计算 α 和 β 电子密度：

$$
\rho_{\alpha/\beta} = \frac{1}{2} \left( \rho \pm \sqrt{ \rho^2 - 2 \Pi } \right)
$$ (eqn:casdft-func-trans)

在动态相关受到抑制（$\rho^2 \ge 2\Pi$）的空间点 $\boldsymbol{r}$ 处，可通过式 {eq}`eqn:casdft-func-trans` 直接使用单参考 DFT 中成熟的交换–相关泛函。这种技术称为*泛函转译*。{cite}`LiManni2014`

原始 MCPDFT 方法{cite}`LiManni2014` 在 $\rho^2 < 2\Pi$ 的区域采用 $\rho_{\alpha/\beta} = \frac{1}{2}\rho$ 这一近似。 采用这种处理的 MCPDFT 泛函以前缀 `t` 标识，例如 `tLDA` 表示转译的 LDA。

然而，在许多体系中，$\rho^2 < 2\Pi$ 的区域包含重要信息，不宜忽略或近似处理。 在这些区域内，$\rho_{\alpha/\beta}$ 取复数值，因此需要专门的交换相关泛函及其泛函导数。{cite}`Becke1995,Rodrigues2023` 不作近似地使用式 {eq}`eqn:casdft-func-trans` 称为*复数泛函转译*。{cite}`Rodrigues2023` 这类泛函以前缀 `ct` 标识，例如 `ctLDA`。

ORCA 6.1 提供以下 MCPDFT 泛函：

(tab:modelchemistries.casdft.general.mcpdft)=
:::{table} 可用的 MCPDFT 泛函
| MCPDFT 泛函 | 说明                                                         |
|:------------------|:--------------------------------------------------------------------|
| tLDA              | 转译的局域密度近似（默认为 VWN5）           |
| tPBE              | 转译的 Perdew、Becke、Ernzerhofer（PBE）泛函                         |
| tPBE0             | 转译的 PBE0，含 75 % PBE 交换和 25 % 精确 HF 交换          |
| ctLDA             | 复数转译的局域密度近似（默认为 VWN5）   |
| ctPBE             | 复数转译的 Perdew、Becke、Ernzerhofer（PBE）泛函                 |
| ctPBE0            | 复数转译的 PBE0，含 75 % PBE 交换和 25 % 精确 HF 交换  |
:::

:::{note}
原始 MCPDFT 不具有变分性。通过最小化 MCPDFT 能量得到的变分形式{cite}`Scott2024` 尚未在 ORCA 中实现。
:::

激发态 MCPDFT 方法见 {ref}`sec:modelchemistries.casdft.excited`。

```{index} srDFT
```

(sec:modelchemistries.casdft.general.srdft)=
### 长程 CASSCF 与短程 DFT

当电子彼此接近时，动态电子相关最为显著，因此它是一种短程效应。 srDFT 方法{cite}`Fromager2007` 据此用 DFT 处理相互作用的短程部分，用 CASSCF 处理长程部分（静态相关）。

srDFT 能量表达式为：

$$
E = \bra{0} \hat{H}^{\text{lr}} \ket{0} + E^{\text{sr-H}} + E^{\text{sr-xc}}
$$

其中，$\hat{H}^{\text{lr}}$ 是长程哈密顿算符，以 CASSCF 波函数 $\ket{0}$ 计算其期望值；$E^{\text{sr-H}}$ 和 $E^{\text{sr-xc}}$ 分别为短程 Hartree 能和短程交换相关能。

将显式双电子相互作用按作用距离分开，分别由 CASSCF 和 DFT 处理， 会影响以下两个量：
- *库仑算符**分解为长程（lr）和短程（sr）两部分：

  $$
  \frac{1}{r_{12}} &= \hat{g}^{\text{lr}} + \hat{g}^{\text{sr}} \\
  &= \frac{\text{erf}(\mu r_{12})}{r_{12}} + \frac{\text{erfc}(\mu r_{12})}{r_{12}}
  $$

  相应地得到按作用距离分离的双电子积分

  $$
  g_{pqrs}^{\text{lr}} = \int\int \phi_p(\boldsymbol{r}_1)\phi_q(\boldsymbol{r}_1) \, \hat{g}^{\text{lr}} \, \phi_r(\boldsymbol{r}_2)\phi_s(\boldsymbol{r}_2)
  \, d\boldsymbol{r}_1 \, d\boldsymbol{r}_2
  $$

  以及 $g_{pqrs}^{\text{sr}}$。

- $E^{\text{sr-xc}}$ 中专门构造的**短程交换相关泛函**，其贡献随 CASSCF 所占比例增大而衰减。

经验性的**短程阻尼参数** $\mu$ 控制短程与长程成分的混合比例。 将 $\mu$ 设为 $0$（零）可恢复单参考 Kohn-Sham DFT 能量， 这适用于态特定的基态计算。 反之，将 $\mu$ 增至很大的值（$\mu > 100$），实际上即可恢复 CASSCF 解。

与 [MCPDFT](sec:modelchemistries.casdft.general.mcpdft) 不同，srDFT 能量通过对轨道系数和 CI 系数作变分优化而最小化。目前仅对依赖单电子密度的交换相关泛函实现了这一过程。对于单重态，仅使用总电子密度 $\rho$；对于其他自旋多重度，同时考虑 $\rho$、自旋密度 $m$ 及其导数。{cite}`Hedegaard2018`

收敛后，可利用同位对密度重新计算最终的 srDFT 能量， 做法与 [MCPDFT](sec:modelchemistries.casdft.general.mcpdft) 相同。

ORCA 6.1 提供以下 srDFT 泛函：

(tab:modelchemistries.casdft.general.srdft)=
:::{table} 可用的 srDFT 泛函
| MCPDFT 泛函 | 说明                                                         |
|:------------------|:--------------------------------------------------------------------|
| srLDA             | 短程 LDA（默认为 VWN5）{cite}`hirao2001rangeseparation,Paziani2006`|
| srPBE             | 短程 PBE，亦称 Goll、Werner、Stoll（GWS）泛函 {cite}`Goll2005,Goll2006` |
| srPBE0            | 短程 PBE0，含 75 % srPBE 交换和 25 % 精确短程 HF 交换    |
| sr-ctLDA          | 复数转译的 srLDA                                            |
| sr-ctPBE          | 复数转译的 srPBE                                            |
| sr-ctPBE0         | 复数转译的 srPBE0                                           |
:::

(sec:modelchemistries.casdft.computational)=
## 计算细节

在 ORCA 6.1 中，CASDFT 方法 [MCPDFT](sec:modelchemistries.casdft.general.mcpdft) 和 [srDFT](sec:modelchemistries.casdft.general.srdft) 均在 [TRAH-CASSCF](sec:modelchemistries.casscf.trah) 模块中实现。只需在标准 [CASSCF](sec:modelchemistries.casscf) 输入中加入所需泛函，即可调用相应方法。

例如，对乙烯进行态平均 CASDFT 计算时，可将 $\pi$ 和 ${\pi}^*$ 轨道纳入活性空间：
```orca
! TRAH
! ctPBE

%casscf
 nel    2
 norb   2
 mult   1
 nroots 3
end
```

```orca
! TRAH
! sr-ctPBE

%method
 RangeSepMu 0.40 # Default value
end

%casscf
 nel    2
 norb   2
 mult   1
 nroots 3
end
```

注意，CASDFT 尚不支持 [RIJK](sec:essentialelements.ri.rijk) 近似。

短程泛函也可采用普通转译。 此时须在 `%method` 块中关闭复数转译：
```orca
! TRAH
! sr-ctLDA

%method
 CASDFT
  ComplexTranslation false
 end
end
```

与单参考 [DFT](sec:modelchemistries.dft) 不同，CASDFT **默认不启用** [RIJ](sec:essentialelements.ri.rij) 和 [RIJCOSX](sec:essentialelements.ri.rijcosx) 近似。如需使用，必须在 ORCA 输入文件中显式指定：
```orca
! TRAH
! ctPBE0
! RIJCOSX def2-TZVP/C DefGrid3

%casscf
 nel    2
 norb   2
 mult   3
 nroots 1
end
```


(sec:modelchemistries.casdft.excited)=
## 激发态

与标准 [CASSCF](sec:modelchemistries.casscf.excitedstates) 计算一样，可用态平均（SA）方法计算激发态。

MCPDFT 使用已收敛的 SA-CASSCF 计算给出的态特定一体和二体密度求能量。{cite}`LiManni2014`

对于 srDFT，先用平均密度最小化近似能量， 再用态特定（SS）密度求最终的 srDFT 能量。{cite}`Helmich-Paris2025`

(fig:CASDFT-c2h4-excited)=
:::{subfigure} AB
:subcaptions: below
:class-grid: outline

![(a)](../../images/CASDFT_c2h4_scan.*)
![(b)](../../images/CASDFT_c2h4_scan_around-90.*)

用不同 srLDA 方法计算的乙烯扭转过程中最低的三条势能曲线。
:::

如 {numref}`fig:CASDFT-c2h4-excited` 所示，用 SS 密度计算的 srDFT 势能曲线在乙烯扭转过程中可能出现虚假的极小值。 MCPDFT 也存在类似问题。

为缓解这一问题，可对线性化的 CI-DFT 哈密顿算符进行对角化，将密度相对于平均密度的偏差考虑在内：{cite}`Pedersen2004,Hedegaard2015,Helmich-Paris2025`

$$
E^{\text{CI-DFT}} &\approx \bra{0} \hat{h} \ket{0} + \delta_{1\, \text{srDFT}} \, \bra{0} \hat{g}^{\text{lr}} \ket{0}  \\
&+ E^{\text{(sr)H}}[\rho^{\text{SA}}] + E^{\text{(sr)xc}}[\rho^{\text{SA}},\Pi^{\text{SA}}] \\
&+ \int \left. \left( \frac{ \partial E^{\text{Hxc}}[\rho,\Pi]}{\partial \rho} \right) \right|_* \, \Delta \rho \, d\mathbf{r}
 + \int \left. \left( \frac{ \partial E^{\text{xc}}[\rho,\Pi]}{\partial \Pi} \right) \right|_* \, \Delta \Pi \, d\mathbf{r}
$$

如 {numref}`fig:CASDFT-c2h4-excited` 所示，CI-DFT 形式（例如 `sr-ctLDA`）消除了虚假极小值， 与包含高度电子相关的 [MRCI+Q](sec:modelchemistries.autoci.ficmrci) 方法所得结果最为接近。

可通过简单输入关键词指定 CI-DFT 方法：
```orca
! TRAH
! CI-sr-ctPBE

%casscf
 nel    2
 norb   2
 mult   1
 nroots 3
end
```

也可通过 method 块指定：

```orca
! TRAH
! sr-ctPBE

%method
 CASDFT
  OrthogonalCI true
 end
end

%casscf
 nel    2
 norb   2
 mult   1
 nroots 3
end
```

ORCA 6.1 提供以下 CI-DFT 关键词：

(tab:modelchemistries.casdft.general.ci-dft)=
:::{table} 可用的 CI-DFT 关键词
| CI-DFT 关键词 |
|:---------------|
| CI-ctLDA       |
| CI-ctPBE       |
| CI-ctPBE0      |
|                |
| CI-srLDA       |
| CI-srPBE       |
| CI-srPBE0      |
|                |
| CI-sr-ctLDA    |
| CI-sr-ctPBE    |
| CI-sr-ctPBE0   |
:::

