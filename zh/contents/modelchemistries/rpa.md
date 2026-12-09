(sec:modelchemistries.rpa)=
```{index} 无规相近似, RPA
```
# 采用恒等分解的无规相近似（RI-RPA）

无规相近似（RPA）在绝热连接涨落耗散（ACFD）框架内描述电子相关 {cite}`langreth1975excmetal,gunnarsson1976exc,langreth1977wavevector`。它用电子体系随频率变化的密度响应表示相关能。自洽场后（post-SCF）RPA 通常以 Kohn-Sham DFT 为参考，其计算成本高于常规 DFT，但能以非经验方式描述电子相关，尤其适合描述长程色散相互作用和电子集体响应。Furche 将 RPA 引入量子化学的开创性工作 {cite}`Furche2001rpaexc,Furche2008rpaks` 建立在 Langreth 和 Perdew 的基础工作 {cite}`langreth1975excmetal` 之上。

恒等分解（[RI](sec:essentials.ri)，亦称密度拟合，DF）通过近似处理电子排斥积分，将 RPA 的计算量标度降至 $\mathcal{O}\left(N^{4}\right)$。ORCA 中 RI-RPA 能量的实现主要遵循 Görling 等人的工作 {cite}`TrushinJCP2021sigma`。我们感谢他们所作的贡献及其在程序实现中给予的帮助。此外，对 RPA 相关能施加 $\sigma$ 泛函校正 {cite}`TrushinJCP2021sigma`，可在保持 RI-RPA 计算量标度的同时显著提高精度。这类校正在多个基准数据集上都取得了良好的结果，例如反应能和过渡态能量可达到 1 kcal/mol 的化学精度 {cite}`TrushinJCP2021sigma`。

ORCA 可为常规 RI-RPA 和带 $\sigma$ 泛函校正的 RI-RPA 计算弛豫密度与解析核梯度。常规 RI-RPA 解析梯度的实现遵循 Burow 等人的工作 {cite}`burow2014analytical`，带 $\sigma$ 泛函校正的方法则采用 Neiss 等人的梯度方案 {cite}`NeissJCP2023sigmagrad`。计算 RI-RPA 或带 $\sigma$ 泛函校正的 RI-RPA 能量及一阶分子性质时，还可用类导体可极化连续介质模型 [(CPCM)](sec:essentials.solvationmodels.cpcm.detailed) 和基于密度的溶剂化模型 [(SMD)](sec:essentials.solvationmodels.smd.detailed) 描述溶剂效应。


(sec:modelchemistries.rpa.theory)=
## 理论
常规 RI-RPA 相关能 $\left(E_{RI-RPA}^{C}\right)$ 由一组参考轨道及其轨道能量计算。实际应用中推荐使用 PBE 轨道和轨道能量，也可采用其他参考。计算时对频率进行数值积分：

$$
E_{RI-RPA}^{C} \approx \frac{1}{2\pi}\sum_{g}^{}{w_{g}\sum_{K}^{}h_{K}}\left( \omega_{g} \right)
$$ (eqn:modelchemistries.rpa.rpac)

$$
h_{K}(\omega) = \log\left( 1 + \sigma_{K}(\omega) \right) - \sigma_{K}(\omega)
$$ (eqn:modelchemistries.rpa.hk)

其中 $\sigma_{K}$ 是用辅助拟合基组（`/C` 型辅助基组）表示的 RPA 响应矩阵 $Q(\omega)$ 的本征值。

$$
Q_{KL}(\omega) = 2\sum_{\eta}^{\{\alpha, \beta\}}\sum_{i}^{}\sum_{a}^{}X_{aK}^{i, \eta}\cdot\lambda_{ia} (\omega) \cdot X_{aL}^{i, \eta}
$$ (eqn:modelchemistries.rpa.xkl)

其中

$$
X_{aK}^{i, \eta}\mathbf{=}\left( ia\eta|K \right)
$$ (eqn:modelchemistries.rpa.xaik)

并且

$$
\lambda_{ia\eta} = \frac{\left(\epsilon_{a\eta} - \epsilon_{i\eta}\right)}{\left( \epsilon_{a\eta} - \epsilon_{i\eta} \right)^{2} + \omega^{2}}
$$ (eqn:modelchemistries.rpa.lambda)

这里，$\epsilon_{i},\epsilon_{a}$ 分别是 SCF 计算得到的占据轨道能量和虚轨道能量，$(ia \eta| K)$ 是分子轨道基中自旋 $\eta$ 的正交归一化三指标电子排斥积分。

采用文献 {cite}`TrushinJCP2021sigma, fauser2021chemical, erhard2022scaled` 报道的优化泛函 $H^{\sigma_f}$，可将 $\sigma$ 泛函校正引入能量表达式：

$$
E_{RI-RPA+\sigma}^{C} \approx \frac{1}{2\pi}\sum_{g}^{}{w_{g}\sum_{K}^{}h_{K}}\left( \omega_{g} \right) -  H^{\sigma_f}\left[\sigma_K\left( \omega_{g} \right)\right]
$$ (eqn:modelchemistries.rpa.rpacsigma)


数值积分可采用以下两种方案：

**A**. Gauss-Legendre 求积。权重和频率由文献 {cite}`TrushinJCP2021sigma` 给出：

$$
w_{g} = w_{g0}\frac{5}{\left( 1 - \omega_{g0} \right)^{2}}
$$ (eqn:modelchemistries.rpa.weights)

$$
\omega_{g} = \frac{5}{2}\left( \frac{1 + \omega_{g0}}{1 - \omega_{g0}} \right)
$$ (eqn:modelchemistries.rpa.frequencies)

其中 $w_{g0}$ 和 $\omega_{g0}$ 是映射到区间 −1 至 1 上的 Gauss-Legendre 权重和节点。

**B**. Minimax 网格 {cite}`kaltak2014low,azizi2023minimax`。该网格专门针对 RI-RPA 相关能的被积函数（式 {eq}`eqn:modelchemistries.rpa.lambda`）优化，只需 10–20 个网格点即可使能量收敛。

Gauss-Legendre 网格需要更多积分点才能收敛。常规 RI-RPA 计算默认采用效率更高的 15 点 Minimax 网格。由于 Minimax 网格未针对 RI-RPA+$\sigma$ 优化，后者默认采用 50 个 Gauss-Legendre 网格点。

(sec:modelchemistries.rpa.basicusage)=
## 基本用法
(sec:modelchemistries.rpa.basicusage.regularrirpa)=
### 常规 RI-RPA

在 ORCA 中，可用简单输入关键词 `!RPAC` 计入 RI-RPA 相关能（先进行参考 DFT 或 HF 计算）：

```orca
! PBE RPAC def2-SVP def2/J def2-SVP/C
# we need a /C basis for RI-RPA and the /J basis for PBE

%method
  RPACNPoints 50  # Number of numerical integration points
                  # (default=15 Minimax grid points for regular RI-RPA and 50 Gauss-Legendre points for RI-RPA-Sigma)
end
```

也可通过 `%method` 块启用：

```orca
! PBE def2-SVP def2/J def2-SVP/C

%method
  DFTRPAC true # Regular RI-RPA
end
```
RI-RPA 通过恒等分解（密度拟合）达到 $\mathcal{O}(N^4)$ 的计算量标度，因此 ORCA 的 RI-RPA 计算输入必须指定 `/C` 辅助基组。

(sec:modelchemistries.rpa.basicusage.rirpasigma)=
### 带 $\sigma$ 泛函校正的 RI-RPA

若要加入 $\sigma$ 泛函校正，须在 `%method` 块中指定 `RPA_Sigma`：

```orca
! PBE def2-SVP def2/J def2-SVP/C

%method
  DFTRPAC RPA_Sigma # Sigma functional correction to RI-RPA
end
```
对于 PBE、PBE0、TPSS 和 B3LYP 这四种 Kohn-Sham DFT 参考，默认使用的优化 $\sigma$ 泛函参数集 {cite}`fauser2021chemical, erhard2022scaled` 分别为 `"PBE_S1"`、`"PBE0_S1"`、`"TPSS_W1"` 和 `"B3LYP_W1"`。可在 method 块中用关键词 `Sigma_DataSet` 指定其他数据集：

```orca
! PBE def2-SVP def2/J def2-SVP/C

%method
  DFTRPAC RPA_Sigma       # Sigma functional correction to RI-RPA
  Sigma_DataSet "PBE_S2"  # Choosing PBE_S2 optimized parameters instead of the default
end
```

(sec:modelchemistries.rpa.basicusage.rirpagradsolvent)=
### 解析梯度与溶剂模型

与常规 ORCA 计算一样，可用关键词 `!EnGrad` 计算解析核梯度。要通过 `CPCM` 计入溶剂效应，可使用如下关键词：

```orca
! PBE RPAC def2-SVP def2/J def2-SVP/C
! engrad
! CPCM(water) # Water as solvent, also same for SMD
```


:::{note}
-   本方法需要进行计算量标度为 $\mathcal{O}\left(N^4\right)$ 的积分变换。使用 `RPA_Sigma` 时，还需对响应矩阵进行约 50 次对角化，矩阵维数等于 RI 基组的大小（`NAuxC`）。对于大分子，这些步骤的开销可能很高。
-   常规 RI-RPA 采用 Minimax 网格，默认包含 15 个积分点；当 `RPACNPoints` 超过 30 时，改用 Gauss-Legendre 求积。
:::

(sec:modelchemistries.rpa.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:modelchemistries.rpa.keywords.simple)=
:::{flat-table} RI-RPA 方法的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `RPAC`
  - 启用无规相近似相关能计算
:::

:::{tabularcolumns} \Y{0.30}\Y{0.22}\Y{0.48}
:::
(tab:modelchemistries.rpa.keywords.block)=
:::{flat-table} RI-RPA 方法的 `%method` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `DFTRPAC`
  - `true`/`RPA_Default`
  - 启用常规 RI-RPA 相关能计算

* -
  - `RPA_Sigma`
  - 启用带 $\sigma$ 泛函校正的 RI-RPA 相关能计算

* - `RPACNPoints`
  - `15`
  - RI-RPA 频率求积的积分点数。常规 RI-RPA 默认为 `15`（Minimax），RI-RPA+$\sigma$ 默认为 `50`（Gauss-Legendre）。

* - `Density`
  - `0`/`1`/`2`
  - 指定输出的密度。能量计算默认采用 `0`（SCF 密度）；`1` 表示 SCF 密度加未弛豫的相关密度，`2` 表示 RI-RPA 总密度。

* - `Sigma_DataSet`
  - `"PBE_S1"`
    `"PBE_S2"`
    `"PBE_W1"`
    `"PBE_P1"`
  - 选择 PBE 的 $\sigma$ 泛函参数集（S1、S2、W1 或 P1，默认值为 `"PBE_S1"`）。

* -
  - `"PBE0_S1"`
    `"PBE0_S2"`
    `"PBE0_W1"`
    `"PBE0_W2"`
    `"PBE0_W3"`
  - 选择 PBE0 的参数集（S1、S2、W1、W2 或 W3，默认值为 `"PBE0_S1"`）。

* -
  - `"TPSS_W1"`
  - TPSS 使用 W1 参数集。

* -
  - `"B3LYP_W1"`
  - B3LYP 使用 W1 参数集。


:::
