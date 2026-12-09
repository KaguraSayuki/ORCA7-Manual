(sec:essentials.relativistic)=
```{index} 相对论计算
```
# 相对论计算

ORCA 提供三种描述相对论效应的近似：

1. 精确二分量（[X2C](sec:essentials.relativistic.x2c)）哈密顿算符；
2. 二阶 Douglas-Kroll-Hess（[DKH](sec:essentials.relativistic.dkh)）哈密顿算符；
3. 采用模型势的零阶正则近似（[ZORA](sec:essentials.relativistic.regularapprox)）。

早期版本的 ORCA 还提供过其他近似，目前已不再支持。

今后的开发将以 X2C 哈密顿算符为重点。在这三种方案中，我们认为 X2C 的功能最为完备，建议用户优先采用。

ORCA 已实现上述三种模型哈密顿算符的标量相对论能量计算，并在整个程序中一致地采用相应处理。标量相对论效应体现为加到单电子矩阵上的附加有效势。ORCA 不提供双电子相互作用的标量相对论校正。目前 ORCA 也不支持在自洽场计算（HF、DFT、CASSCF）中纳入自旋–轨道耦合（SOC），但不排除未来版本增加这一功能的可能。

(sec:essentials.relativistic.basic)=
## 基本用法

ORCA 中相对论方法的使用较为直接，但仍有一些事项需要留意。基本选项可通过简单输入关键词指定，更精细的控制则通过 `%rel` 块实现。完整关键词列表见 {numref}`sec:essentials.relativistic.keywords`。各哈密顿算符特有的设置见下文相应章节。

以下三行输入互斥，分别指定：
- 使用 ZORA 哈密顿算符进行 TPSS 几何优化，搭配[经相对论重收缩的 `ZORA-def2-TZVP` 基组](sec:essentials.basisset.builtin.rel.def2)和 `SARC/J` [辅助基组](sec:essentials.basisset.aux.auxj)；
- 使用二阶 DKH 哈密顿算符进行 DLPNO-CCSD(T) 能量计算，搭配匹配的[相关一致性基组](sec:essentials.basisset.builtin.rel.cc)和适当的 [`AuxC`](sec:essentials.basisset.aux.auxc)；
- 使用 X2C 哈密顿算符和[适当的基组](sec:essentials.basisset.builtin.rel.karlsruhex2c)进行双杂化 DFT 的 NMR 计算。

```orca
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J
# or
! DLPNO-CCSD(T) DKH cc-pVTZ-DK cc-pVTZ/C
# or
! DSD-PBEP86/2013 NMR X2C x2c-TZVPall-s x2c/J
```

相对论计算对基组的要求见 {numref}`sec:essentials.relativistic.basissets`，可用基组列表见 {numref}`sec:essentials.basisset.builtin.rel`。

:::{warning}
- 早期版本的 ORCA 检测到 DKH 或 ZORA 哈密顿算符时，常会自动替换基组或使用别名。现在已不再如此！必须用适当的前缀显式指定基组的相对论版本。对于 Kr 之后的元素，若使用 SARC 基组，也须显式指定。
- 使用 DKH 或 ZORA 的几何优化会自动采用[单中心近似](sec:essentials.relativistic.hamiltonian.1c)，X2C 则不会。计算相对能量时，切勿混用未采用单中心近似的单点能与采用了该近似的几何优化能量。
:::

(sec:essentials.relativistic.basic.props)=
### 标量相对论梯度与性质

三种模型哈密顿算符中，只有 X2C 提供解析梯度，因此它也是几何优化的首选。对于 DKH 和 ZORA，程序会自动切换到[单中心近似](sec:essentials.relativistic.hamiltonian.1c)。用户需要注意：采用单中心近似得到的最终单点能，与未采用该近似的能量不在同一计算水平。单中心近似的精度通常足够，但我们在实际应用中也遇到过它导致几何结构明显错误的情况。因此，在这类计算中，我们强烈建议使用 X2C 哈密顿算符（也可考虑基于 ECP 的计算）。

用相对论方法计算分子性质时，以非相对论方式计算的性质积分可能与相对论哈密顿算符不一致。消除这种不一致的处理称为“绘景变换”（picture change），由 `%rel` 中的 `PictureChange` 关键词控制，在大多数计算中默认启用。

```orca
%rel
  FiniteNuc     true   # Invokes the Gaussian finite nucleus model.
  PictureChange 1 or 2 # First or second order picture change effects.
                       # Second order is potentially more accurate and more expensive.
end
```

DKH 和 X2C 已实现绘景变换效应，ZORA 也有部分实现，但并未覆盖 ORCA 能计算的全部性质。请留意性质积分程序和性质计算程序的输出，两者都会明确说明分子积分中包含哪些绘景变换效应。详见 {numref}`sec:essentials.relativistic.picturechange`。上述示例还启用了有限核模型，见 {numref}`sec:essentials.relativistic.finnuc`。

(sec:essentials.relativistic.hamiltonian)=
## 近似相对论哈密顿算符

相对论计算以单电子定态 Dirac 方程为基础。采用原子单位并扣除静质量能后，该方程为

$$ 
h_{D} \Psi =\left({ \left({ \beta -1} \right)c^{2}+c \boldsymbol\alpha \cdot \boldsymbol p +V} \right)\Psi =E\Psi .
$$ (eqn:essentials.relativistic.hamiltonian.dirac)

旋量 $\Psi$ 可分解为所谓的大分量和小分量：

$$ 
\Psi =
\begin{pmatrix}
\Psi_L \\
\Psi_S
\end{pmatrix}
$$ (eqn:essentials.relativistic.hamiltonian.spinorls)

这两个分量通过 Dirac 方程耦合。具体而言，解出 $\Psi_{S}$ 即得：

$$ 
\Psi_{S} =\frac{1}{2c}\left(1+\frac{E-V}{2c^{2} } \right)^{-1}\boldsymbol\sigma\cdot\boldsymbol p \Psi_{L} =R\Psi_{L}
$$ (eqn:essentials.relativistic.hamiltonian.smallcomponent)

通过以下幺正变换，

$$ 
U=
\begin{pmatrix}
\Omega_+ & - R^+\Omega \\
R\Omega_+ & \Omega_-
\end{pmatrix}
$$ 

其中

$$
\Omega_{+} =\frac{1}{\sqrt{1+R^{+}R} },\Omega_{-} =\frac{1}{\sqrt{ 1+RR^{+} } }
$$

可以将哈密顿算符化为分块对角形式：

$$U^{+}h_{D} U=
\begin{pmatrix}
\tilde h_{++} & 0 \\
0 & \tilde h_{--}
\end{pmatrix}
$$ (eqn:essentials.relativistic.hamiltonian.unitarydecoupling)

因此，（电子态的）大分量须满足下列关系：

$$ 
h_{++} \Psi_{L} =\Omega_{+} \left({ h_{++} +h_{\pm } R+R^{+}\left({ h_{\mp
} +h_{--} R} \right)} \right)\Omega_{+} \Psi_{L} =E_{+} \Psi_{L} .
$$ (eqn:essentials.relativistic.hamiltonian.largecomponent)

ORCA 实现的 DKH 与 ZORA 相对论近似分别以不同方式近似处理精确关系式 {eq}`eqn:essentials.relativistic.hamiltonian.largecomponent`，而 X2C 方法则精确求解模型单电子问题。

(sec:essentials.relativistic.hamiltonian.1c)=
### 单中心近似

单中心近似适用于 DKH、ZORA 和 X2C。在此近似下，式 {eq}`eqn:essentials.relativistic.hamiltonian.dirac` 中的模型势 $V$ 仅含单中心项，即忽略与其他原子的相互作用。这有以下优点：
- 只需在原子基组中对每种原子分别求解式 {eq}`eqn:essentials.relativistic.hamiltonian.unitarydecoupling` 的幺正解耦变换，无需求解整个体系。
- ZORA 和 IORA 均不会出现由规范非不变性引起的误差。
- 最重要的是，由于相对论校正不依赖于分子几何结构，几何微扰（即梯度和 Hessian 矩阵）不产生[绘景变换效应](sec:essentials.relativistic.picturechange)。因此，各相对论方法均可用于几何优化和频率计算，与非相对论计算相比，额外开销可忽略。

已有多篇文献表明，该近似用于计算结构参数和振动频率时精度相当好。因此，需要解析梯度或 Hessian 矩阵的 DKH 和 ZORA 计算均默认启用单中心近似；事实上，未采用该近似时的相应解析计算尚未实现（但可以计算全数值梯度或 Hessian 矩阵）。X2C 已实现几何微扰的绘景变换校正，因此默认不启用单中心近似。可使用简单关键词 `!Rel1C`（开启）和 `!RelFull`（关闭），或通过 `%rel` 块中的 `OneCenter` 关键词显式控制该近似。

:::{warning}
采用单中心近似和未采用单中心近似所得的能量不可直接比较！
:::

(sec:essentials.relativistic.regularapprox)=
```{index} ZORA
```
## 正则近似

在正则近似中，式 {eq}`eqn:essentials.relativistic.hamiltonian.largecomponent` 采用如下近似：

$$ 
R=\frac{c}{2c^{2}-V} \boldsymbol\sigma \cdot \boldsymbol p.
$$ (eqn:essentials.relativistic.regularapprox.r)

在零阶正则近似（ZORA）下，$\Omega_{\pm } =1$，因此 ZORA 变换简化为

$$ 
U_{\mathrm{ZORA} } =
\begin{pmatrix}
1 & -R^+ \\
R & 1
\end{pmatrix}
$$ (eqn:essentials.relativistic.regularapprox.uzora)

相应的哈密顿算符为

$$ 
\tilde{{h} }_{++}^{\mathrm{ZORA} } =V+c \boldsymbol\sigma \cdot \boldsymbol p \frac{1}{2c^{2}-V}c\boldsymbol\sigma \cdot \boldsymbol p.
$$ (eqn:essentials.relativistic.regularapprox.hzora)

在无限阶正则近似（IORA）下，计入 $\Omega_{\pm }$ 后有

$$ 
U_{\mathrm{IORA} } =U_{\mathrm{ZORA} }
\begin{pmatrix}
\Omega_+ & 0 \\
0 & \Omega_-
\end{pmatrix}
$$ (eqn:essentials.relativistic.regularapprox.uiora)

且

$$ 
\tilde{{h} }_{++}^{\mathrm{IORA} } =\Omega_{+} \left({ V+c \boldsymbol\sigma \cdot \boldsymbol p \frac{1}{2c^{2}-V}c \boldsymbol\sigma \cdot \boldsymbol p} \right)\Omega_{+}
$$ (eqn:essentials.relativistic.regularapprox.hiora)

即为相应的哈密顿算符。注意，尽管称为*无限阶*正则近似，它仍*不是*精确解。

ORCA 实现了 ZORA 和 IORA 的无自旋（标量相对论）形式。对上式作如下替换即可得到这两种形式：

$$ 
\boldsymbol\sigma \cdot \boldsymbol p \frac{1}{2c^{2}-V} \boldsymbol\sigma \cdot \boldsymbol p \to \boldsymbol p \frac{1}{2c^{2}-V} \boldsymbol p.
$$ (eqn:essentials.relativistic.regularapprox.spinfree)

正则近似哈密顿算符只包含部分 Darwin 项，不含质量–速度项。式 {eq}`eqn:essentials.relativistic.regularapprox.hiora` 和 {eq}`eqn:essentials.relativistic.regularapprox.hzora` 存在一个问题：所得哈密顿算符对 $V$ 的依赖是非线性的。在 Dirac 方程和 Schrödinger 方程中，给 $V$ 加上一个常数会使能量相应平移：

$$ 
E\to E+\text{const}$$

在正则近似下却没有这一性质。为规避此问题，人们尝试了若干方案，其中之一是缩放 ZORA，另一种是引入模型势代替 $V$。ORCA 提供这两种方案。

(sec:essentials.relativistic.regularapprox.scaledzora)=
### 缩放 ZORA

这一变体源自 van Lenthe 等人的工作 {cite}`vanlenthe1994jcp`。其关键在于以下哈密顿算符的性质：

$$h_{\mathrm{scaledZORA} } =\frac{h_{\mathrm{ZORA} } }{1+\left\langle { \Psi_{L} \left|{c \boldsymbol\sigma \cdot \boldsymbol p \frac{1}{\left({ 2c^{2}-V}
\right)^{2} }c \boldsymbol\sigma \cdot \boldsymbol p} \right|\Psi_{L} } \right\rangle}
$$ (eqn:essentials.relativistic.regularapprox.scaledzora)

*对于类氢离子*，当势 $V$ 改变一个常数时，该算符给出恒定的能量平移 $E\to E+\text{const}$。对于多电子体系，当 $V\to V+\text{const}$ 时，缩放 ZORA 哈密顿算符仍不能给出简单的恒定能量平移。不过，对于类氢原子，它能给出精确的 Dirac 能量；在计算原子电离能时，其表现也优于一阶正则近似。

(sec:essentials.relativistic.zora)=
### 采用模型势的正则近似

该方法的思想源于 Van Wüllen {cite}`vanwuellen1998jcp`，他最初提出将其用于 DFT。我们也将其用于其他方法。在我们的实现中，标量相对论 ZORA 自洽场方程为（原子单位）：

$$ 
\left[{ \mathrm{\mathbf{p} }\frac{c^{2} }{2c^{2}-V }\mathrm{\mathbf{p} }+V_{\mathrm{eff} } } \right]\psi_{i} =\varepsilon_{i} \psi_{i}
$$ (eqn:essentials.relativistic.zora.scf)

其中 $c$ 为光速。此式的形式类似于采用 KS 势 $V_{\mathrm{eff} }$ 的常规非相对论 Kohn--Sham 方程：


$$ 
V_{\mathrm{eff} } \left({ \mathrm{\mathbf{r} }} \right)=-\sum\limits_A { \frac{Z_{A} }{\left|{\mathrm{\mathbf{r} }-\mathrm{\mathbf{R} }_{A} } \right|} } +\int \frac{\rho \left(\mathrm{\mathbf{r}'} \right)}{\left| \mathrm{\mathbf{r} } - \mathrm{\mathbf{r}'} \right|} d\mathrm{\mathbf{r}'} + V_{\text{xc} } \left[ \rho \right](\mathbf r)
$$ (eqn:essentials.relativistic.zora.veff)

（$Z_{A}$ 为核 $A$ 的电荷，$R_{A}$ 为其位置；$\rho (r)$ 为总电子密度，$V_{xc} \left[ \rho \right]$ 为交换–相关势，即交换–相关能对密度的泛函导数。）只需将非相对论动能算符 $T=-\frac{1}{2}\nabla^{2}$ 替换为 ZORA 动能算符：

$$ 
T^{\mathrm{ZORA} }=\mathrm{\mathbf{p} }\frac{c^{2} }{2c^{2}-V }\mathrm{\mathbf{p} }
$$ (eqn:essentials.relativistic.zora.tzora)

在势 $V$ 相对于 $c^{2}$ 很小的区域，该算符自然退化为非相对论动能算符。原则上，$V$ 可取实际的 KS 势，但这样就需要采用特殊方式求解 ZORA 方程，每轮 SCF 迭代都要重新计算动能。这样做不仅开销大，而且由于 ZORA 方法不具备规范不变性，若不作专门处理，还会产生相当大的误差。因此，Van Wüllen {cite}`vanwuellen1998jcp` 提出一种合理的近似，用以下方式构建的模型势 $\tilde{{V} }_{\mathrm{model} }$ 替代势 $V$：

$$ 
\tilde{{V} }_{\mathrm{model} } =-\sum\limits_A { \frac{Z_{A} }{\left|{ \mathrm{\mathbf{r} } -\mathrm{\mathbf{R} }_{A} } \right|} } +\int \frac{\rho_{\mathrm{model} } \left(\mathrm{\mathbf{r}'} \right)}{\left| \mathrm{\mathbf{r} } -\mathrm{\mathbf{r}'} \right|} d\mathrm{\mathbf{r}'} +V_{\text{xc} }^{\text{LDA} } \left[{ \rho^{\mathrm{model} }} \right](\mathbf r)
$$ (eqn:essentials.relativistic.zora.modelpot)

模型密度由球对称的（中性）原子密度叠加而成：

$$ 
\rho_{\mathrm{model} } \left({ \mathrm{\mathbf{r} }} \right)=\sum\limits_A { \rho ^{A}\left({ \mathrm{\mathbf{r} }} \right)}
$$ (eqn:essentials.relativistic.zora.modeldens)

因而，对于带电体系，该密度给不出正确的电子数；它也不含任何自旋极化。不过，在相对论效应显著的近核区域，这仍是合理的近似。原子密度展开为一组 s 型高斯函数之和：

$$ 
\rho^{A}\left({ \mathrm{\mathbf{r} }} \right)=\sum\limits_i { d_{i} \exp \left({-\alpha_{i} \left|{ \mathrm{\mathbf{r} }-\mathrm{\mathbf{R} }_{A} } \right|^{2} } \right)}
$$ (eqn:essentials.relativistic.zora.atomicdens)

拟合系数通过接近基组极限的标量相对论原子 HF 计算以三种方式确定，并以库的形式保存在程序中。拟合密度覆盖截至 Rn 的元素以及锕系元素。用户可通过 `ModelDens` 选择不同的拟合，考察结果对所选密度的依赖程度。这种依赖通常较小，但较重元素和 HF 密度可能例外，因此不推荐使用 HF 密度。可用 `ModelPot` 分别启用或关闭模型势（式 {eq}`eqn:essentials.relativistic.zora.modelpot`）的各项贡献。这些关键词的可用选项见 {numref}`sec:essentials.relativistic.keywords`。例如：

```orca
! ZORA ZORA-def2-TZVP SARC/J
# for more detail use
%rel
     ModelPot 1,1,1,1
     ModelDens rhoZORA
end
```

:::{Attention}
ZORA 方法高度依赖数值积分，尤其需要注意径向积分精度！从 ORCA 5.0 起，默认的格点构建过程已考虑这一点，默认设置通常效果很好。仅在确有困难时，才考虑增大 [`IntAcc` 参数](sec:essentials.numericalintegration.radgrid)，或至少用 `SpecialGridAtoms` 和 `SpecialGridIntAcc` 提高重原子周围的径向积分精度（见 {numref}`sec:essentials.numericalintegration.furtheroptions.specialgrid`）。
:::

(sec:essentials.relativistic.dkh)=
```{index} Douglas-Kroll-Hess (DKH)
```
## Douglas-Kroll-Hess 方法

Douglas-Kroll-Hess（DKH）方法将精确关系式 {eq}`eqn:essentials.relativistic.hamiltonian.largecomponent` 按外势 V 展开。ORCA 实现了一阶和二阶 DKH 方法。一阶 DKH 哈密顿算符为

$$ 
\tilde{h}_{++}^{(1) } =E_{p} +A_{p} VA_{p} +B_{p} V^{(p) }B_{p},
$$ (eqn:essentials.relativistic.dkh.firstorder)

其中，

$$ 
E_{P} =\sqrt{ c^{4}+c^{2}p^{2} }, \, A_{p} =\sqrt{\frac{E_{p} +c^{2} }{2E_{p} }}, \, B_{p} =\frac{c}{\sqrt{ 2E_{p} (E_{p} +c^{2}) } }
$$ (eqn:essentials.relativistic.dkh.epab)

二阶形式为

$$ 
\tilde{{h} }_{++}^{(2) } =\tilde{{h} }_{++}^{(1) } +\frac{1}{2}\left[{ W_{p},O} \right]
$$ (eqn:essentials.relativistic.dkh.secondorder)

其中，

$$ 
\left\{{ W_{p},E_{p} } \right\}=\beta O, \, O=A_{p} \left[{ R_{p},V} \right]A_{p}, \, R_{p} =\frac{c\sigma p}{E_{p} +c^{2} }
$$ (eqn:essentials.relativistic.dkh.wpo)

上式定义了二阶贡献。ORCA 实现了 $\tilde{{h} }_{++}^{(2) }$ 的无自旋部分。

由于相对论动能 $E_{P}$ 在位置空间中没有良好定义，需要变换至 $p^{2}$ 的本征空间。因此，任何 DKH 计算都先将基组解收缩，以保证恒等分解具有足够精度。随后将非相对论动能对角化，在所得空间中计算依赖 $E_{P}$ 的算符。将势 $V$ 和 $V^{(p) }$ 变换到 $p^{2}$ 的本征空间后，把各项相乘组合成一阶或二阶哈密顿算符，再变换回 AO 空间并重新收缩基组。

无自旋 DKH 哈密顿算符包含所有无自旋相对论校正项，如质量–速度项和 Darwin 项。由于势以线性形式进入哈密顿算符，无需缩放或引入模型势，即可使能量在势作如下改变时表现出正确的平移性质：

$$ 
V\to V+\text{const}.$$

就这些方面而言，DKH 哈密顿算符比正则近似哈密顿算符更为严整。

分别使用简单输入关键词 `DKH1` 或 `DKH2`（`DKH` 是后者的别名），配合适当基组，即可请求一阶或二阶 DKH 计算：

```orca
! DKH DKH-def2-TZVP SARC/J
```

大多数计算无需其他设置。可用关键词的完整列表见 {numref}`sec:essentials.relativistic.keywords`。

(sec:essentials.relativistic.dkh.magnetic)=
### 使用 DKH 计算磁性质

对于磁性质，DKH 变换并不唯一，因而 DKH 哈密顿算符及相应的性质算符也不唯一。根据 DKH 第一步的自由粒子 Foldy--Wouthuysen（fpFW）变换是否包含磁场，会得到两种不同的哈密顿算符。如果在 fpFW 变换中包含磁场，所得哈密顿算符是下列规范不变动量的函数：

$$\boldsymbol{\pi}=\textbf{p}+\textbf{A}.$$

因此，在对磁矢势 $\mathbf A$ 作规范变换时，哈密顿算符具有规范不变性，从中导出的性质算符也同样如此。该哈密顿算符称为 f$\pi$FW DKH 哈密顿算符。若在 FW 变换中不包含磁场，所得哈密顿算符仅为动量 $\textbf{p}$ 的函数，因而不具备规范不变性，称为 fpFW DKH 哈密顿算符。两者的比较见 {numref}`tab:essentials.relativistic.dkh.compare`。

:::{tabularcolumns} \Y{0.54}\Y{0.20}\Y{0.26}
:::
(tab:essentials.relativistic.dkh.compare)=
:::{flat-table} fpFW 与 fπFW DKH 哈密顿算符的性质比较。详见文献 {cite}`sandhoefer2012jcp`。
:header-rows: 1
:class: footnotesize

* - 判据
  - fpFW 哈密顿算符
  - fπFW 哈密顿算符

* - 本征值收敛至 Dirac 本征值
  - `?`
  - `yes`

* - 一阶近似有界
  - `no`
  - `yes`

* - 可重现 Pauli 哈密顿算符
  - `no`
  - `yes`

* - 规范不变性
  - `no`
  - `yes`

* - Lorentz 不变性
  - `no`
  - `no`

:::

由表可见，f$\pi$FW DKH 哈密顿算符总体上明显优于 fpFW 哈密顿算符。然而，求性质算符时必须对哈密顿算符求导。对于超精细耦合张量，对 f$\pi$FW DKH 哈密顿算符求所需的导数会产生发散的性质算符。这可能源于将核磁场的来源视为点偶极子这一非物理假设。由于缺乏实验数据，尚无可靠的核磁化分布物理描述，因而假定核磁化分布与核电荷分布相同（见 {ref}`sec:essentials.relativistic.finnuc`）。这一假设也不符合物理实际：磁化来自核中的一个未成对核子，而电荷分布来自核内质子。从物理上讲，磁化分布占据的空间应比电荷分布更大。这或许也解释了为何由此得到的有限核模型不足以消除 f$\pi$FW 超精细耦合张量的发散。因此，超精细耦合张量仅实现了由 fpFW DKH 哈密顿算符导出的形式。对于 g 张量，两种形式均已实现，可通过以下关键词选择：

```orca
%rel
  fpFWtrafo true/false
end
```

此关键词默认为 `true`。g 张量与超精细耦合张量所用性质算符的详细形式见文献 {cite}`sandhoefer2012jcp`。

(sec:essentials.relativistic.x2c)=
```{index} X2C
```
## 精确二分量理论（X2C）

ORCA 的 X2C 实现主要遵循 Franzke、Weigend 及其合作者的工作，涉及能量 {cite}`Peng2013`、梯度 {cite}`Franzke2018`、EPR 超精细耦合 {cite}`Franzke2022`、NMR 自旋–自旋耦合 {cite}`Franzke2021a` 和 NMR 屏蔽 {cite}`Franzke2019`。这些实现也与 Gauss 及其合作者关于梯度和电性质 {cite}`Cheng2011`、Hessian 矩阵 {cite}`Cheng2011a` 及 NMR 屏蔽 {cite}`Cheng2013` 的工作一致。尽管名称中有“二分量”，目前只提供标量相对论（无自旋）形式，实际上是单分量方法，更准确地称为 SF-X2C-1e，与上述 DKH 和 ZORA 方法十分相似。主要区别在于，它对单电子 Dirac 哈密顿算符执行精确解耦，而后两者采用近似解耦。ORCA 已实现 SF-X2C-1e 的能量、梯度和多种性质计算（见下文），点核和有限核模型均适用。

下面简述计算方程，采用前述文献的记号，与前几节略有不同。直接求解单电子 Dirac 方程：

$$\mathbb{D C} = \mathbb{M C E},
\quad \mathbb{C} = \begin{pmatrix} \mathbf C^{\mathrm L}_{+} & \mathbf C^{\mathrm L}_{-} \\ \mathbf C^{\mathrm S}_{+} & \mathbf C^{\mathrm S}_{-} \\ \end{pmatrix}
$$ (eqn:essentials.relativistic.x2c.dirac)

由此得到幺正变换矩阵：

$$ 
\begin{aligned} \mathbb{U} &= \begin{pmatrix} \mathbf U_{++} & \mathbf U_{+-} \\ \mathbf U_{-+} & \mathbf U_{--} \\ \end{pmatrix} = \begin{pmatrix} \mathbf 1 & -\mathbf X^\dagger \\ \mathbf X & \mathbf 1 \\ \end{pmatrix} \begin{pmatrix} \mathbf R & \mathbf 0 \\ \mathbf 0 & \mathbf R' \\ \end{pmatrix} \\ \mathbf X &= \mathbf C^{\mathrm S}_{+} \left(\mathbf C^{\mathrm L}_{+} \right)^{-1}\\ \mathbf R &= \mathbf S^{-\frac{1}{2} } \left(\mathbf S^{-\frac{1}{2} }\tilde{\mathbf S} \mathbf S^{-\frac{1}{2} }\right)^{-\frac{1}{2} } \mathbf S^{\frac{1}{2} }\\ \tilde{\mathbf S} &= \mathbf S + \frac{1}{2c^2}\mathbf X^\dagger \mathbf T \mathbf X \end{aligned}$$

它可将哈密顿算符精确地分块对角化：

$$\mathbb{U^\dagger D U} =
  \begin{pmatrix}
  \mathbf h^{+} & \mathbf 0 \\
  \mathbf 0 & \mathbf h^{-} \\
  \end{pmatrix}
$$ (eqn:essentials.relativistic.x2c.blockdiag)

$$ 
\mathbf h^{+} = 
  \mathbf R^\dagger \mathbf L \mathbf R
$$ (eqn:essentials.relativistic.x2c.hplus)

$$ 
\mathbf L = \mathbf V + \mathbf T \mathbf X + \mathbf X^\dagger \mathbf T 
 +\mathbf X^\dagger \left(\frac{1}{4c^2} \mathbf W - \mathbf T\right) \mathbf X
$$ (eqn:essentials.relativistic.x2c.lmatrix)

其中，$\mathbf V$、$\mathbf T$、$\mathbf S$ 和 $\mathbf W$ 分别为势能、动能、重叠和相对论势（$\hat p\,\hat V\hat p$）的积分矩阵。因此，$\mathbf h^{+}$ 就是后续计算所用的、经相对论校正的单电子哈密顿算符的矩阵形式。

上述各式中的势算符 $\hat V$ 只包含电子与核之间的库仑相互作用。可通过 `%rel ModelPot[4]=1` 选择纳入外部点电荷（默认为 0）。此选项影响能量和 NMR 屏蔽计算，目前尚不能用于梯度或 Hessian 矩阵计算。

最简单的用法是在输入中加入简单关键词 `X2C`，并选择适当的基组：

```orca
! X2C X2C-TZVPall X2C/J
```

(sec:essentials.relativistic.x2c.dlu)=
### DLU 近似

Peng 和 Reiher 提出的幺正变换矩阵的对角局域近似（DLU）{cite}`Peng2012` 将 $\mathbb U$（即 $\mathbf R$ 和 $\mathbf X$）近似为按原子分块的对角矩阵，从而降低 X2C 变换的开销。该近似的精度损失很小，尤其适合梯度和 Hessian 矩阵计算。

$$\begin{aligned}
  \mathbf R &\approx \bigoplus_A \mathbf R_A
&
  \mathbf X &\approx \bigoplus_A \mathbf X_A\end{aligned}$$

其中，$\bigoplus_A$ 表示各原子对角块的直和。随后即可对各原子对角块 $\mathbf h^+_{AA}$ 独立求解式 {eq}`eqn:essentials.relativistic.x2c.dirac` 至 {eq}`eqn:essentials.relativistic.x2c.lmatrix`。非对角块 $\mathbf h^+_{AB}$ 按下式得到：

$$\begin{aligned}
\mathbf h^+_{AB} &= \mathbf R^\dagger_A \mathbf L_{AB} \mathbf R_B \\ \mathbf L_{AB} &= \mathbf V_{AB} + \mathbf T_{AB} \mathbf X_B + \mathbf X^\dagger_A \mathbf T_{AB} + \mathbf X^\dagger_A \left(\frac{1}{4c^2}\mathbf W_{AB} - \mathbf T_{AB}\right) \mathbf X_B\end{aligned}$$

还可对轻原子 $a,b$（原子序数低于某一阈值）采用非相对论近似：

$$\begin{aligned}
  \mathbf X_a &= \mathbf R_a = \mathbf I
\\
  \mathbf W_{ab} &= \mathbf W_{aB} = \mathbf 0
\\
  \mathbf h^+_{ab} &= \mathbf V_{ab} + \mathbf T_{ab}
\\
  \mathbf h^+_{aB} &= \left(\mathbf V_{aB} + \mathbf T_{aB} \mathbf X_B\right) \mathbf R_B\end{aligned}$$

与单中心近似（X2C 也可使用）不同，DLU 的势算符 $\hat V$ 包含所有原子核的贡献。

简单输入关键词 `!DLU-X2C` 可启用 DLU 近似。其他选项可在 `%rel` 块中设置（另见 {numref}`sec:essentials.relativistic.keywords`）：

```orca
%rel
  DLU         false # default - not used
               true # turn DLU on
  LightAtomThresh 0 # (default) highest atomic number treated as non-relativistic
end
```

(sec:essentials.relativistic.x2c.props)=
### X2C 导数与性质

如 {numref}`sec:essentials.relativistic.picturechange` 所述，用相对论方法计算性质时，须对正确的哈密顿算符求导。对于 X2C，该算符为 $\mathbf h^+$（式 {eq}`eqn:essentials.relativistic.x2c.hplus`）。所得导数包含 $\mathbf R$ 和 $\mathbf X$ 的导数贡献，这些贡献往往较小，可通过以下选项忽略，以节省计算时间：

```orca
%rel
  PictureChange 2 # compute the full relativistic Hamiltonian derivative
                1 # neglect derivatives of R and X
                0 # (default) use the non-relativistic operator
end
```

对所有已实现 X2C 校正的性质均采用同一设置。目前包括几何梯度、电偶极矩、电四极矩、极化率、电场梯度、EPR 超精细耦合，以及 NMR 屏蔽和自旋–自旋耦合。对于 Hessian 矩阵，X2C 校正采用半数值方法实现。若指定 DLU 近似，该近似将用于整个计算过程，可大幅降低开销。对于磁性质，只要请求使用 GIAO（例如计算 NMR 屏蔽），小分量基函数就采用限制性磁平衡（RMB）；否则采用限制性动能平衡（RKB），例如计算 NMR 耦合时。与 DKH 一样，用于多种性质计算的自旋–轨道耦合积分仅对单电子项作相对论校正。

对于分量数与原子数成正比的二阶导数性质，例如 NMR 耦合的抗磁自旋–轨道（DSO）项，程序会将计算完整 X2C 二阶导数所需的各种中间量的一阶导数存入磁盘。可通过 `StorageLevel` 减少存储需求，未保存的中间量会在需要时重新计算，因此耗时也会增加。

```orca
%rel
  StorageLevel 0 # do not store anything - not always available
               1 # store integral derivatives
               2 # 1 + derivatives of R and X (default, minimum for DLU)
               3 # 2 + derivatives of L
               4 # 3 + derivatives of S-tilde
               5 # 4 + derivatives of D and M
end
```

(sec:essentials.relativistic.basissets)=
## 相对论计算中的基组

不同标量相对论势在芯区的形状不同，因此各自需要针对相应哈密顿算符优化的专用全电子基组。对于截至 Kr 的元素，已为 DKH 和 ZORA 分别重新收缩 [Ahlrichs](sec:essentials.basisset.builtin.rel.ahlrichs) 和 [Karlsruhe](sec:essentials.basisset.builtin.rel.def2) 基组（这些元素原来的非相对论基组均为全电子基组）；对于 Kr 之后的元素，则专门设计了分段全电子相对论收缩（SARC）基组。{cite}`Pantazis2008,Buehl2008,Pantazis2009,Pantazis2011,Pantazis2012,Rolfes2020` X2C 计算可使用 [x2c-XVPall 系列基组](sec:essentials.basisset.builtin.rel.karlsruhex2c)及其变体。{cite}`Weigend2017-x2c-XVP,Weigend2019-x2c-XVP-s` 所有内置选项见 {ref}`sec:essentials.basisset.builtin.rel`。

规模足够大的非收缩全电子基组总是适用的。同样，非收缩拟合基组也适用于各类 RI 计算。使用 [`!Decontract` 关键词](par:essentials.basisset.basicusage.decontract)可将所选基组解收缩，以用于任意相对论哈密顿算符，也便于比较不同哈密顿算符的结果。

在标量相对论计算中使用大型非收缩基组时，有发生变分塌缩的明显风险。这与点核模型下相对论轨道在核处发散有关。ORCA 为 DKH 和 X2C 提供 Dyall 和 Visscher 的高斯有限核模型。我们建议相对论计算始终启用此功能（`FiniteNuc`，见 {numref}`sec:essentials.relativistic.finnuc`）。

重元素化合物的相对论全电子计算含有径向变化非常陡峭的芯层基函数，这可能给 DFT 和 COSX 等方法的数值积分带来困难。ORCA 会针对陡峭基函数自动调整积分格点。不过，如果结果异常，数值积分仍是一个可能的原因。解决办法是增大积分格点集，尤其是提高[径向积分精度](sec:essentials.numericalintegration.radgrid)（`IntAcc`）。

(sec:essentials.relativistic.picturechange)=
```{index} PictureChange
```
## 绘景变换效应

无论用哪种哈密顿算符求得波函数，计算性质时都须格外注意。可以从两个角度理解这一点。首先，我们从常规 Schrödinger 哈密顿算符转向了更复杂的哈密顿算符。由于性质定义为能量的导数，改变哈密顿算符会改变能量表达式，相应性质的表达式也随之改变。其次，变换 $U$ 不仅改变了哈密顿算符，也改变了波函数。若要用性质算符对波函数的期望值求取相应性质，须保证性质算符与波函数处在同一空间中。为此，可对性质算符或波函数作相应变换。

用同一（准）相对论波函数分别求非相对论性质算符与（准）相对论性质算符的期望值，两者之差称为_绘景变换效应_。由上述讨论可知，这并非物理效应，而是衡量准相对论计算在处理上是否一致。完全一致的计算既需要在（准）相对论水平上确定波函数，也需要使用（准）相对论性质算符。可在 `%rel` 块中启用 `PictureChange` 选项来实现：

```orca
%rel
  PictureChange 1  # or 2 - see below
end
```

（准）相对论与非相对论性质算符有时会给出相近的结果。这时，关闭绘景变换（`PictureChange=0`）可能是良好的近似。对于由价层主导的性质，如电偶极矩和极化率，往往如此。另一方面，若性质算符含有电子–核距离的负次幂，忽略绘景变换效应可能导致严重误差。因此，强烈建议在所有（准）相对论性质计算中启用绘景变换！

对于 DKH2，要完全一致地计入绘景变换效应，须对性质算符和单电子哈密顿算符采用相同阶数的变换，即设置 `PictureChange=2`。设置 `PictureChange=1` 则仅考虑性质算符的一阶变化，能降低计算开销，但节省并不显著，因此不推荐。

对 X2C 同样如此：`PictureChange=2` 是形式上正确的处理，`PictureChange=1` 是近似处理（见 {ref}`sec:essentials.relativistic.x2c.props`）。

默认情况下，ORCA 根据请求的性质按以下规则选择最合适的 `PictureChange` 值，并在输出开头给出警告；若用户显式指定取值，则始终采用用户设置。
- 对 DKH 或 ZORA 的几何微扰，程序启用[单中心近似](sec:essentials.relativistic.hamiltonian.1c)，无需绘景变换校正。对 X2C 则选用 `PictureChange=1`，因为这样可以显著降低计算开销。
- 对其他性质，尤其是对芯区敏感的性质（如 EPR/NMR 性质），采用完整的绘景变换校正。
- 某些相对论哈密顿算符与性质算符的组合尚未实现。此时 ORCA 会打印警告；若预计绘景变换效应显著，程序会直接中止。

(sec:essentials.relativistic.finnuc)=
## 有限核模型

与基本粒子不同，原子核等复合粒子具有一定的空间广延性。在非相对论计算中，将原子核视为点电荷通常是很好的近似，但在相对论计算中，这可能引入不可忽略的误差。ORCA 实现了文献 {cite}`visscher1997atom` 中的高斯有限核模型，可用于 DKH 和 X2C 计算，不适用于 ZORA。可通过 `%rel` 块启用：

```orca
%rel
  FiniteNuc true
end
```

此关键词默认为 `false`。设为 `true` 时，以下积分会计入有限核效应：

- 核势 $V$ 及其对核坐标的导数；
- DKH 和 X2C 中的相对论势积分 $V^{(p) }$；
- 自旋–轨道耦合（SOC）积分的单电子部分；
- 电场梯度（EFG）；
- 接触密度积分；
- EPR 超精细耦合及 NMR 间接自旋–自旋耦合张量的 Fermi 接触项与自旋偶极项；
- 核–轨道耦合积分；
- 角动量积分；
- 基于 GIAO 的 NMR 屏蔽积分。

(sec:essentials.relativistic.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.26}\Y{0.74}
:::
(tab:essentials.relativistic.keywords.simple)=
:::{flat-table} 相对论方法的简单输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `DKH1`
  - 启用一阶 DKH 哈密顿算符
  
* - `DKH2`
  - 启用二阶 DKH 哈密顿算符

* - `DKH`
  - 启用二阶 DKH 哈密顿算符

* - `ZORA`
  - 启用 ZORA 哈密顿算符

* - `IORA`
  - 启用 IORA 哈密顿算符

* - `X2C`
  - 启用 X2C 哈密顿算符

* - `DLU-X2C`
  - 启用 DLU 近似下的 X2C 哈密顿算符

* - `RelDLU`
  - 启用 [DLU 近似](sec:essentials.relativistic.x2c.dlu)（仅限 X2C）

* - `Rel1C`
  - 启用[单中心近似](sec:essentials.relativistic.hamiltonian.1c)

* - `RelFull`
  - 关闭单中心近似和 DLU 近似

:::


:::{tabularcolumns} \Y{0.2}\Y{0.3}\Y{0.5}
:::
(tab:essentials.relativistic.keywords.block)=
:::{flat-table} `%rel` 块中与相对论方法有关的输入关键词。
:header-rows: 1
:class: footnotesize
* - 关键词
  - 选项
  - 说明

* - `Method`
  - `DKH`
  - 启用 DKH 标量相对论哈密顿算符

* - 
  - `ZORA`
  - 启用 ZORA 标量相对论哈密顿算符

* - 
  - `IORA`
  - 启用 IORA 标量相对论哈密顿算符

* - 
  - `IORAmm`
  - 启用采用 van Wüllen 修正度量的 IORA 标量相对论哈密顿算符

* - 
  - `X2C`
  - 启用 X2C 标量相对论哈密顿算符

* - `ModelPot`
  - `1,1,1,1,0`
  - `<VeN>, <VC>, <VXa>, <VLDA>, <VPC>`
    模型势各项的开关（1 表示计入，0 表示不计入）。
    `<VeN>`：核吸引势；
    `<VC>`：库仑势（仅限 ZORA/IORA）；
    `<VXa>`：Xalpha 势（仅限 ZORA/IORA）；
    `<VLDA>`：VWN-5 相关势（仅限 ZORA/IORA）；
    `<VPC>`：点电荷（仅限 X2C）

* - `ModelDens`
  - `rhoDKH`
  - 使用 DKH4 模型密度（默认）。指定模型势的库仑势部分所用拟合原子密度的类型（使用 DKH 时此设置无效）。

* -
  - `rhoZORA`
  - 使用 ZORA 模型密度。

* -
  - `rhoHF`
  - 使用 Hartree-Fock 模型密度。

* - `OneCenter`
  - `false`
  - 若为 true，采用[单中心近似](sec:essentials.relativistic.hamiltonian.1c)。此时近似处理相对论效应，可配合所有方法和势进行几何优化，且 ZORA 或 IORA 不会出现规范非不变性误差。

* - `C`
  - `137.0359895`
  - 指定所用光速（原子单位）。同义词：`VELIT`、`Velocity`

* - `PictureChange`
  - `0`
  - 性质计算不作[绘景变换](sec:essentials.relativistic.picturechange)。默认由程序自动确定设置。
  
* - 
  - `1`
  - 性质计算计入[绘景变换](sec:essentials.relativistic.picturechange)。
  
  
* - 
  - `2`
  - 对 DKH 使用二阶 DKH 变换（见[绘景变换](sec:essentials.relativistic.picturechange)）；对 X2C 计入幺正解耦变换的响应（见 {ref}`sec:essentials.relativistic.x2c`）
  
* - `FiniteNuc`
  - `false`/`true`
  - 是否使用[有限核模型](sec:essentials.relativistic.finnuc)（DKH 或 X2C）。默认值为 `false`。

* - `PrintLevel`
  - `1`
  - 相对论计算相关输出的详细程度（0–4）。为 `%output Print[P_Rel]` 的别名

* - {cspan}`2` *DKH 专用：*

* - `Order`
  - `2`
  - 设置 DKH 哈密顿算符的阶数（1 或 2）

* - `fpFWtrafo`
  - `true` / `false`
  - 采用 DKH 计算 EPR 性质时所用的 Foldy-Wouthuysen 变换类型（见 {numref}`sec:essentials.relativistic.dkh.magnetic`）。
    `true`：fpFW；`false`：fπFW

* - {cspan}`2` *ZORA 专用：*

* - `ScaleZORA`
  - `false`/`true`
  - 是否缩放轨道能量（仅限单点计算）

* - `Xalpha`
  - `0.7`
  - Xalpha 势的默认参数值，仅在计入 VXa 时生效

* - {cspan}`2` *X2C 专用：*

* - `DLU`
  - `false`/`true`
  - 若为 true，对 X2C 使用 [DLU 近似](sec:essentials.relativistic.x2c.dlu)（与 `OneCenter` 互斥）

* - `LightAtomThresh`
  - `0`
  - 在 [DLU 近似](sec:essentials.relativistic.x2c.dlu)中按非相对论方式处理的最大原子序数。

* - `StorageLevel`
  - `0`
  - X2C 中间量存储级别。`0` 表示不存储任何中间量（并非总是可用）。

* - 
  - `1`
  - 存储积分导数。

* - 
  - `2`
  - 在 `1` 的基础上增加 R 和 X 的导数（默认值，也是 DLU 所需的最低级别）。

* - 
  - `3`
  - 在 `2` 的基础上增加 L 的导数。

* - 
  - `4`
  - 在 `3` 的基础上增加 \tilde{S} 的导数。

* - 
  - `5`
  - 在 `4` 的基础上增加 D 和 M 的导数。

:::
