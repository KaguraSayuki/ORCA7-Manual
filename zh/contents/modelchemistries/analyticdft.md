(sec:modelchemistries.analyticdft)=
# 解析密度泛函理论（ADFT）
```{index} 解析 DFT, ADFT
```

通称“解析密度泛函理论”（ADFT）的方法是 DFT 的一种变体，可以避开 DFT 中广泛使用的数值积分。早期的网格 DFT 方案将密度矩阵对角化，对密度的本征值应用密度泛函，再作反变换。这些方法虽然可行，但后来逐渐被数值积分取代。

ORCA 提供了另一种方案，目前仅适用于最简单的密度泛函，即 Hartree-Fock-Slater（HFS）方法，以及在其基础上略作参数化得到的 X-Alpha 方法。该方案采用两套不同的辅助基组分别拟合库仑势和交换势。对于库仑相互作用，这就是熟知的 RI-J 近似。
对于交换作用，ADFT 的构造思路与此类似，但由于 Slater 交换势对密度的依赖是非线性的，推导也更复杂。

交换能为：

$$
E_{X}^{\sigma} = - \frac{3}{4}\left( \frac{6}{\pi} \right)^{\frac{1}{3}}\int_{}^{}{\rho_{\sigma}^{4/3}\left( \mathbf{r} \right)}
$$ (eqn:modelchemistries.analyticdft.ex)

由此得到交换势：

$$
V_{X}^{\sigma}\left( \mathbf{r} \right) = - \left( \frac{6}{\pi} \right)^{\frac{1}{3}}\rho_{\sigma}^{1/3}\left( \mathbf{r} \right)
$$ (eqn:modelchemistries.analyticdft.vx)

$$
C_{X} = - \left( \frac{6}{\pi} \right)^{\frac{1}{3}} = - 1.24\ldots
$$ (eqn:modelchemistries.analyticdft.cx)

将 $C_{X}$ 替换为 ${\frac{3}{2}\alpha C}_{X}$，即得到 X-Alpha 方法。经验参数 $\alpha$ 的默认值为 2/3，此时还原为 HFS 方法。不过经验表明，取 2/3 到 1 之间的值更合适，其中 0.7 是广泛采用的默认值。

为处理这种非整次幂，我们采用 Cook 以及 Dunlap 等人发展的技术。其思路是在另一套辅助基组中直接展开 ${\rho_{\sigma}(r)}^{\frac{1}{3}}$：

$$
{\rho_{\sigma}\left( \mathbf{r} \right)}^{1/3} = \sum_{K}^{}{a_{K}^{\sigma}A_{K}(\mathbf{r})}
$$ (eqn:modelchemistries.analyticdft.rho13)

实际上还要用到下式（即使并非必需，引入这一展开也很方便）：

$$
{\rho_{\sigma}\left( \mathbf{r} \right)}^{2/3} = \sum_{K}^{}{b_{K}^{\sigma}B_{K}(\mathbf{r})}
$$ (eqn:modelchemistries.analyticdft.rho23)

函数 {A} 和 {B} 是未收缩的交换辅助基函数。最简单的选择是从库仑拟合基组导出这些辅助基组，必要时可限制最高角动量。也可选用程序目前提供的四套拟合基组，其规模从 `!XFit/1` 到 `!XFit/4` 依次增大。

根据理论推导，两套拟合基组的指数应按不同因子缩放。A 基组的指数乘以 1/3，B 基组的指数乘以 2/3。Dunlap 指出，只需缩放 s 函数的指数。我们采纳了这一建议，并发现所得结果与缩放全部指数的结果差别不大。

确定拟合系数 {a} 和 {b} 需要求解一组非线性方程，例如可采用 Newton-Raphson 法。用数值积分求这些系数效率更高，但这就违背了本方法的初衷。需要满足的方程如下：

$$
\frac{\partial E}{\partial a_{K}^{\sigma}} = C_{X}\left\{ \sum_{\mu\nu}^{}{P_{\mu\nu}^{\sigma}(\mu\nu A_{K})} - \sum_{LM}^{}{a_{L}^{\sigma}b_{M}^{\sigma}(A_{K}A_{L}B_{M})} \right\}
$$ (eqn:modelchemistries.analyticdft.delea)

$$
\frac{\partial E}{\partial b_{M}^{\sigma}} = \frac{1}{2}C_{X}\left\{ - \sum_{KL}^{}{a_{K}^{\sigma}a_{L}^{\sigma}\left( A_{K}A_{L}B_{M} \right)} + \sum_{N}^{}{b_{N}^{\sigma}(B_{M}B_{N})} \right\}
$$ (eqn:modelchemistries.analyticdft.deleb)

其中，$(A_{K}A_{L}B_{M})$ 为三中心重叠积分，$\mu,\nu$ 为基函数，$P^{\sigma}$ 为自旋 $\sigma = \alpha,\beta$ 对应的密度矩阵。上式可写成：

$$
\left( \mathbf{H}(\mathbf{a})^{AB} \overline{\mathbf{S}}^{- 1} \mathbf{H}(\mathbf{a})^{AB+} \right) \mathbf{a}
= \mathbf{P}^{X}
$$ (eqn:modelchemistries.analyticdft.densmat)

其中各量定义为

$$
P_{K}^{X;\sigma} = \sum_{\mu\nu}^{}P_{\mu\nu}^{\sigma}(\mu\nu A_{L})
$$ (eqn:modelchemistries.analyticdft.p)

$$
{\overline{S}}_{MN} = (B_{M}B_{N})
$$ (eqn:modelchemistries.analyticdft.s)

$$
H_{KM}^{AB;\sigma} = \sum_{L}^{}{a_{L}^{\sigma}\left( A_{K}A_{L}B_{M} \right)}
$$ (eqn:modelchemistries.analyticdft.h)

解上述方程得到 $a$，再由下式求得 $b$：

$$
\mathbf{b} = \overline{\mathbf{S}}^{- 1} \mathbf{H}(\mathbf{a})^{AB+} \mathbf{a}
$$ (eqn:modelchemistries.analyticdft.b)

ORCA 的实现大体上遵循上述流程，并针对三中心重叠积分编写了优化代码。

ORCA 的实现支持闭壳层和自旋非限制性体系的能量、解析几何梯度、响应性质、激发能及数值 Hessian 矩阵的计算。与数值积分相比，本实现的能量计算较慢，其余各步则更快。

ADFT 的一个独特之处在于，可以对分子中各原子的交换作用分别采用不同的缩放因子。原子的 X-Alpha 研究表明，最优 $\alpha$ 值因原子而异，因此这种做法有其依据。经推导，只需按下式缩放交换计算中的密度矩阵即可：

$$
P_{\mu_{A}\nu_{B}}^{\sigma} \rightarrow P_{\mu_{A}\nu_{B}}^{\sigma}\left( {\frac{3}{2}\alpha_{A}} \right)^{3/8}\left( {\frac{3}{2}\alpha_{B}} \right)^{3/8}
$$ (eqn:modelchemistries.analyticdft.densmatxc)

除了统一取 0.7，alpha 值还有多种选取方式。例如，可以拟合这些值以重现原子的 Hartree-Fock 能量或耦合簇能量，也可以通过优化使其重现分子能量学数据。

**相关文献**

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

PhysRevA52R3397
WerpetinskiJCP1997
ZopeJCTC2005
```
- Neese, F. 2026，准备中。

(sec:modelchemistries.analyticdft.basicusage)=
## 基本用法

使用简单输入关键词 `!ADFT` 即可启用 ADFT，其他选项可在 `%method` 块中设置。全部相关关键词见 {numref}`tab:modelchemistries.analyticdft.keywords.simple` 和 {numref}`tab:modelchemistries.analyticdft.keywords.block`。

```orca
! ADFT def2-SVP def2/J XFit/3

%method 
   ADFTNRTol 1e-9           # tol. for NR equation solution (def=1e-9)
   ADFTNRMaxIter 6          # max no of NR iterations (def=15)
   ADFTLmaxAuxJ  5          # max L allowed in the AUXJ basis (def=3)
   ADFTLmaxAuxX  5          # max L allowed in the AUXX basis (def=2)
   ADFTXAlpha  [36] 0.71337 # array with alpha values for each element
end
```

:::{Note}
-   ADFT 仅适用于 HFS/X-Alpha 方法。输入其他泛函名称没有意义，程序会忽略它们。这是因为交换势的拟合方式专为这一泛函设计；换用其他泛函，整套理论都会不同。
-   此实现仍属实验性质。开发它既是因为这一理论构造本身优美，也是因为在计算化学发展初期，研究者曾用这一方法完成了许多工作。我们希望通过这种“回归本源”的尝试，为无网格 DFT 探索新的应用方向。
:::

(sec:modelchemistries.analyticdft.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:modelchemistries.analyticdft.keywords.simple)=
:::{flat-table} ADFT 的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `ADFT`
  - 使用默认参数启用 ADFT 近似
* - `ADFT(XAlpha)`
  - 启用采用 X$\alpha$ 模型的 ADFT
* - `ADFT(HF)`
  - 启用 ADFT，使用针对 Hartree–Fock 优化的参数（H–Kr 元素的默认参数化方案）
* - `ADFT(CC)`
  - 启用 ADFT，使用针对耦合簇计算优化的参数（H–Zn 元素的默认参数化方案）
* - `XFit/1`
  - 选择 `XFit/1` 拟合基组
* - `XFit/2`
  - 选择 `XFit/2` 拟合基组
* - `XFit/3`
  - 选择 `XFit/3` 拟合基组（推荐）
* - `XFit/4`
  - 选择 `XFit/4` 拟合基组（推荐）
::: 

:::{tabularcolumns} \Y{0.30}\Y{0.22}\Y{0.48}
:::
(tab:modelchemistries.analyticdft.keywords.block)=
:::{flat-table} ADFT 的 `%method` 块输入关键词及选项
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `ADFTNRTol`
  - `<real>`
  - 用 Newton–Raphson 法求解方程时的收敛容差（默认值：`1e-9`）
* - `ADFTNRMaxIter`
  - `<int>`
  - Newton–Raphson 最大迭代次数（默认值：`15`）
* - `ADFTLmaxAuxJ`
  - `<int>`
  - AUXJ 基组允许的最高角动量（默认值：`3`）
* - `ADFTLmaxAuxX`
  - `<int>`
  - AUXX 基组允许的最高角动量（默认值：`2`）
* - `ADFTXAlpha`
  - `[<element>] <value>`
  - 存储各元素 $\alpha$ 值的数组（例如 `[36] 0.71337`）
:::
