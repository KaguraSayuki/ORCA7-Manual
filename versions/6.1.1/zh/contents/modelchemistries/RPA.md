
(sec:modelchemistries.rpa)=
# 无规相近似（RPA）
```{index} Random Phase Approximation, RPA
```

无规相近似基于频率依赖的响应函数，与常规 DFT 方法有较大差异。其计算开销高于标准 DFT，与 RI-MP2 属同一量级。它基本不依赖经验参数，却往往能取得良好乃至优异的精度。Furche 在 Langreth 和 Perdew 原始工作的基础上，奠定了 RPA 在量子化学中的应用基础。ORCA 的实现主要遵循 Görling 及其合作者的工作，感谢他们在实现过程中给予的帮助。

RPA 能量由一组输入轨道及其轨道能量计算得到（实际应用中推荐采用 PBE 轨道及其能量）。计算需对频率作数值积分：

$$E_{RPAC} \approx - \frac{\pi}{2}\sum_{g}^{}{w_{g}\sum_{K}^{}h_{K}}\left( \omega_{g} \right)$$

$$h_{K}(\omega) = - log\left( 1 + x_{K}(\omega) \right) + x_{K}(\omega)$$

其中，$x_{K}$ 为 Kohn–Sham 响应矩阵在辅助拟合基组（/C 型辅助基组）下的负特征值。

$$X_{KL}(\omega) = \sum_{i}^{}{\left( \mathbf{X}^{i} \right)^{T}\mathbf{Y}^{i}}(\omega)$$

其中：

$$X_{aK}^{i}\mathbf{=}\left( ia|K \right)$$

$$Y_{aK}^{i}(\omega)\mathbf{=}\left( ia|K \right)\lambda_{ia}(\omega)$$

$$\lambda_{ia} = f_{\sigma}\frac{\epsilon_{i} - \epsilon_{a}}{\left( \epsilon_{i} - \epsilon_{a} \right)^{2} + (\omega)^{2}}$$

其中，$\epsilon_{i},\epsilon_{a}$ 分别为 SCF 计算所得的占据轨道能量和虚轨道能量，$(ia | K)$ 为分子轨道基下的三指标电子排斥积分。对于闭壳层态，$f_{\sigma} = 4$；对于自旋非限制性计算，$f_{\sigma} = 2$。数值积分采用 Gauss–Legendre 求积法，其权重和频率分别为：

$$w_{g} = w_{g0}\frac{5}{\left( 1 - \omega_{g0} \right)^{2}}$$

$$\omega_{g} = \frac{5}{2}\left( \frac{1 + \omega_{g0}}{1 - \omega_{g0}} \right)$$

其中，$w_{g0}$ 和 $\omega_{g0}$ 分别为映射至区间 $[-1,1]$ 的 Gauss–Legendre 求积权重和节点。

在 ORCA 中可按下例调用 RPA：

```orca
! PBE RPAC def2-SVP def2/J def2-SVP/C
# we need a /C basis for RPAC and the /J basis for PBE

%method RPACNPoints 50  # Number of numerical integration points (def=50)
end
```

:::{note}
- 当前为初步实现，仅支持闭壳层和自旋非限制性体系的能量计算。梯度采用数值方法计算。密度矩阵取自底层 DFT 计算，并非真正的 RPA 密度。
- 此方法尚不支持激发态和响应性质计算。
- 该方法需要进行标度为 O(N$^4$) 的积分变换，还需对维数为 NAUXC 的响应矩阵进行约 50 次对角化。对于较大的分子，计算开销可能相当高。
:::

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

LANGRETH19751425
FurchePhysRevB2001
FurcheJCP2008
TrushinJCP2021
```
