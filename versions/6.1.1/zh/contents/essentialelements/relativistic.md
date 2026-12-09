(sec:essentialelements.relativistic)=
# 相对论计算

ORCA 提供三种描述相对论效应的近似：

1. 精确二分量（[X2C](sec:essentialelements.relativistic.x2c)）哈密顿量
2. 二阶 Douglas–Kroll–Hess（[DKH](sec:essentialelements.relativistic.dkh)）哈密顿量 
3. 采用模型势的零阶正则近似（[ZORA](sec:essentialelements.relativistic.regularapprox)）

早期版本的 ORCA 还提供过其他近似，目前已不再支持。

今后的开发将以 X2C 哈密顿算符为重点。在这三种方案中，我们认为 X2C 的功能最为完备，建议用户优先采用。 

ORCA 已实现上述三种模型哈密顿算符的标量相对论能量计算，并在整个程序中一致地采用相应处理。标量相对论效应体现为加到单电子矩阵上的附加有效势。ORCA 不提供双电子相互作用的标量相对论校正。目前 ORCA 也不支持在自洽场计算（HF、DFT、CASSCF）中纳入自旋–轨道耦合（SOC），但不排除未来版本增加这一功能的可能。 

(sec:essentialelements.relativistic.basic)=
## 基本用法

ORCA 中相对论方法的实现较为直接，但使用时仍须留意。可通过简单输入关键词设置基本选项，通过 `%rel` 块进行更精细的控制。完整的关键词列表见 {numref}`sec:essentialelements.relativistic.keywords`。各哈密顿量还有专用设置，详见下文相应小节。

以下三行输入互斥，分别指定：
- 使用 ZORA 哈密顿量进行 TPSS 几何优化，配合[经相对论重收缩的 `ZORA-def2-TZVP`](sec:essentialelements.basisset.builtin.rel.def2) 基组和 `SARC/J` [辅助基组](sec:essentialelements.basisset.aux.auxj)；
- 使用二阶 DKH 哈密顿量计算 DLPNO-CCSD(T) 能量，配合匹配的[相关一致性基组](sec:essentialelements.basisset.builtin.rel.cc)和合适的 [`AuxC`](sec:essentialelements.basisset.aux.auxc)；
- 使用 X2C 哈密顿量和[合适的基组](sec:essentialelements.basisset.builtin.rel.karlsruhex2c)进行双杂化 DFT 核磁共振计算。

```orca
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J
# or
! DLPNO-CCSD(T) DKH cc-pVTZ-DK cc-pVTZ/C
# or
! DSD-PBEP86/2013 NMR X2C x2c-TZVPall-s x2c/J
```

相对论计算对基组的要求见 {numref}`sec:essentialelements.relativistic.basissets`，可用基组列表见 {numref}`sec:essentialelements.basisset.builtin.rel`。

:::{warning}
- 早期版本的 ORCA 检测到 DKH 或 ZORA 哈密顿算符时，常会自动替换基组或使用别名。现在已不再如此！必须用适当的前缀显式指定基组的相对论版本。对于 Kr 之后的元素，若使用 SARC 基组，也须显式指定。
- 使用 DKH 或 ZORA 进行几何优化时，会自动采用[单中心近似](sec:essentialelements.relativistic.hamiltonian.1c)，X2C 则不会。计算相对能量时，不要混用未采用单中心近似的单点计算能量与采用该近似的几何优化能量。
:::

(sec:essentialelements.relativistic.basic.props)=
### 标量相对论梯度与性质

三种模型哈密顿量中，只有 X2C 支持解析梯度，因此 X2C 也是几何优化的首选方法。对于 DKH 和 ZORA，程序会自动切换到[单中心近似](sec:essentialelements.relativistic.hamiltonian.1c)。用户须注意，采用单中心近似所得的最终单点能与未采用该近似所得的能量不一致。单中心近似的精度通常足够，但在实际应用中，我们也遇到过由此得到明显错误的几何结构的情况。因此，我们强烈建议在几何优化中使用 X2C 哈密顿量，也可以考虑采用有效芯势（ECP）的计算。

用相对论方法计算分子性质时，按非相对论方法计算的性质积分可能与相对论哈密顿量不一致。消除这种不一致的过程称为“表象变换”，由 `%rel` 中的 `PictureChange` 关键词控制，在大多数计算中默认启用。

```orca
%rel 
  FiniteNuc     true   # Invokes the Gaussian finite nucleus model.
  PictureChange 1 or 2 # First or second order picture change effects.
                       # Second order is potentially more accurate and more expensive.
end
```

DKH 和 X2C 均已实现表象变换效应，ZORA 也已部分实现。但这些实现尚未涵盖 ORCA 可计算的所有性质。请留意性质积分程序和性质计算程序的输出，两者都会明确列出分子积分中包含的表象变换效应。详见 {numref}`sec:essentialelements.relativistic.picturechange`。上例还使用了有限核模型，见 {numref}`sec:essentialelements.relativistic.finnuc`。

(sec:essentialelements.relativistic.hamiltonian)=
## 近似相对论哈密顿算符

相对论计算以单电子定态 Dirac 方程为基础。采用原子单位并扣除静质量能后，该方程为

$$h_{D} \Psi =\left({ \left({ \beta -1} \right)c^{2}+c \boldsymbol\alpha \cdot \boldsymbol p +V} \right)\Psi =E\Psi .
$$ (eqn:rel-h-dirac)

旋量 $\Psi$ 可分解为所谓的大分量和小分量：

$$\Psi =
\begin{pmatrix}
\Psi_L \\
\Psi_S
\end{pmatrix}
$$ (eqn:rel-spinorLS)

这两个分量通过 Dirac 方程耦合。具体而言，解出 $\Psi_{S}$ 即得：

$$\Psi_{S} =\frac{1}{2c}\left(1+\frac{E-V}{2c^{2} } \right)^{-1}\boldsymbol\sigma\cdot\boldsymbol p \Psi_{L} =R\Psi_{L}
$$ (eqn:exact-relativistic)

通过以下幺正变换，

$$U=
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
$$ (eqn:rel-unitary-decoupling)

因此，（电子态的）大分量须满足下列关系：

$$h_{++} \Psi_{L} =\Omega_{+} \left({ h_{++} +h_{\pm } R+R^{+}\left({ h_{\mp
} +h_{--} R} \right)} \right)\Omega_{+} \Psi_{L} =E_{+} \Psi_{L} .
$$ (eqn:exact-relativistic-2c)

ORCA 实现的近似相对论方法（DKH 和 ZORA）分别以不同的近似关系代替精确关系 {eq}`eqn:exact-relativistic-2c`，而 X2C 形式则精确求解模型单电子问题。

(sec:essentialelements.relativistic.hamiltonian.1c)=
### 单中心近似

单中心近似适用于 DKH、ZORA 和 X2C 三种方法。在此近似下，{eq}`eqn:rel-h-dirac` 中的模型势 $V$ 仅包含单中心项，即忽略与其他原子的相互作用。这有以下几个优点：
- 幺正解耦变换 {eq}`eqn:rel-unitary-decoupling` 只需针对每种原子在其原子基组中求解，无需求解整个体系。
- ZORA 和 IORA 均不会出现由规范非不变性引起的误差。
- 最重要的是，由于相对论校正与分子几何结构无关，几何微扰（即梯度或 Hessian 矩阵）没有[绘景变换效应](sec:essentialelements.relativistic.picturechange)。因此，所有相对论方法均可用于几何优化和频率计算，相对于非相对论计算，额外开销可忽略不计。

多篇文献表明，该近似用于计算结构参数和振动频率时相当准确。因此，需要解析梯度或解析 Hessian 矩阵的 DKH 和 ZORA 计算默认启用该近似。实际上，这类计算仅在该近似下实现（但也可采用全数值梯度或 Hessian 矩阵）。X2C 已实现几何微扰的绘景变换校正，因此默认不启用单中心近似。可通过简单关键词 `!Rel1C`（开启）和 `!RelFull`（关闭），或通过 `%rel` 块中的 `OneCenter` 关键词显式控制该近似。

:::{warning}
采用单中心近似和未采用单中心近似所得的能量不可直接比较！
:::

```{index} ZORA
```
(sec:essentialelements.relativistic.regularapprox)=
## 正则近似

在正规近似下，{eq}`eqn:exact-relativistic-2c` 可近似写为

$$R=\frac{c}{2c^{2}-V} \boldsymbol\sigma \cdot \boldsymbol p.
$$ (eqn:166)

在零阶正则近似（ZORA）下，$\Omega_{\pm } =1$，因此 ZORA 变换简化为

$$U_{\mathrm{ZORA} } =
\begin{pmatrix}
1 & -R^+ \\
R & 1
\end{pmatrix}
$$ (eqn:167)

相应的哈密顿算符为

$$\tilde{{h} }_{++}^{\mathrm{ZORA} } =V+c \boldsymbol\sigma \cdot \boldsymbol p \frac{1}{2c^{2}-V}c\boldsymbol\sigma \cdot \boldsymbol p.
$$ (eqn:168)

在无限阶正则近似（IORA）下，计入 $\Omega_{\pm }$ 后有

$$U_{\mathrm{IORA} } =U_{\mathrm{ZORA} }
\begin{pmatrix}
\Omega_+ & 0 \\
0 & \Omega_-
\end{pmatrix}
$$ (eqn:169)

和

$$\tilde{{h} }_{++}^{\mathrm{IORA} } =\Omega_{+} \left({ V+c \boldsymbol\sigma \cdot \boldsymbol p \frac{1}{2c^{2}-V}c \boldsymbol\sigma \cdot \boldsymbol p} \right)\Omega_{+}
$$ (eqn:170)

即为相应的哈密顿算符。注意，尽管称为*无限阶*正则近似，它仍*不是*精确解。

ORCA 实现了 ZORA 和 IORA 的无自旋（标量相对论）形式。对上式作如下替换即可得到这两种形式：

$$\boldsymbol\sigma \cdot \boldsymbol p \frac{1}{2c^{2}-V} \boldsymbol\sigma \cdot \boldsymbol p \to \boldsymbol p \frac{1}{2c^{2}-V} \boldsymbol p.
$$ (eqn:171)

正规近似哈密顿量仅包含部分 Darwin 项，不含质量–速度项。关系式 {eq}`eqn:170` 和 {eq}`eqn:168` 存在一个问题：所得哈密顿量非线性地依赖于 $V$，因此，给 $V$ 加上一个常数（在 Dirac 方程和 Schrödinger 方程中，这会使能量发生相应变化）

$$E\to E+\text{const}$$

在正则近似下却没有这一性质。为规避此问题，人们尝试了若干方案，其中之一是缩放 ZORA，另一种是引入模型势代替 $V$。ORCA 提供这两种方案。

### 缩放 ZORA

这一变体源自 van Lenthe 等人的工作 {cite}`vanlenthe1994jcp`。其关键在于以下哈密顿算符的性质：

$$h_{\mathrm{scaledZORA} } =\frac{h_{\mathrm{ZORA} } }{1+\left\langle { \Psi_{L} \left|{c \boldsymbol\sigma \cdot \boldsymbol p \frac{1}{\left({ 2c^{2}-V}
\right)^{2} }c \boldsymbol\sigma \cdot \boldsymbol p} \right|\Psi_{L} } \right\rangle}
$$ (eqn:172)

*对于类氢离子*，当势 $V$ 改变一个常数时，会产生恒定的能量位移 $E\to E+\text{const}$。对于多电子体系，当 $V\to
V+\text{const}$ 时，标度化 ZORA 哈密顿量仍不能给出简单的恒定能量位移。不过，它能给出类氢原子的精确 Dirac 能量，在计算原子电离能时也优于一阶正规近似。

(sec:essentialelements.relativistic.zora)=
### 采用模型势的正则近似

该方法的思想源于 Van Wüllen {cite}`vanwuellen1998jcp`，他最初提出将其用于 DFT。我们也将其用于其他方法。在我们的实现中，标量相对论 ZORA 自洽场方程为（原子单位）：

$$\left[{ \mathrm{\mathbf{p} }\frac{c^{2} }{2c^{2}-V }\mathrm{\mathbf{p} }+V_{\mathrm{eff} } } \right]\psi_{i} =\varepsilon_{i} \psi_{i}
$$ (eqn:173)

其中 $c$ 为光速。此式的形式类似于采用 KS 势 $V_{\mathrm{eff} }$ 的常规非相对论 Kohn--Sham 方程：

$$V_{\mathrm{eff} } \left({ \mathrm{\mathbf{r} }} \right)=-\sum\limits_A { \frac{Z_{A} }{\left|{\mathrm{\mathbf{r} }-\mathrm{\mathbf{R} }_{A} } \right|} } +\int \frac{\rho \left( \mathrm{\mathbf{r}'} \right)}{\left| \mathrm{\mathbf{r} } - \mathrm{\mathbf{r}'} \right|}
d\mathrm{\mathbf{r}'} + V_{\text{xc} } \left[ \rho \right](\mathbf r)
$$ (eqn:174)

（$Z_{A}$ 为核 $A$ 的电荷，$R_{A}$ 为其位置；$\rho (r)$ 为总电子密度，$V_{xc} \left[ \rho \right]$ 为交换–相关势，即交换–相关能对密度的泛函导数。）只需将非相对论动能算符 $T=-\frac{1}{2}\nabla^{2}$ 替换为 ZORA 动能算符：

$$T^{\mathrm{ZORA} }=\mathrm{\mathbf{p} }\frac{c^{2} }{2c^{2}-V }\mathrm{\mathbf{p} }
$$ (eqn:175)

显然，在势 $V$ 远小于 $c^{2}$ 的区域，该算符化为非相对论动能算符。$V$ 可以取实际的 KS 势，但这要求以特殊方式求解 ZORA 方程，在每次 SCF 迭代中重新计算动能。这种做法开销很大，而且由于 ZORA 方法不具有规范不变性，若不采取特殊措施，还会产生相当大的误差。因此，Van Wüllen {cite}`vanwuellen1998jcp` 提出，用模型势 $\tilde{{V} }_{\mathrm{model} }$ 代替势 $V$ 是一种合理的近似。该模型势的构造如下：

$$
\tilde{{V} }_{\mathrm{model} } =-\sum\limits_A { \frac{Z_{A} }{\left|{ \mathrm{\mathbf{r} }
-\mathrm{\mathbf{R} }_{A} } \right|} } +\int \frac{\rho_{\mathrm{model} } \left( \mathrm{\mathbf{r}'} \right)}{\left| \mathrm{\mathbf{r} }
-\mathrm{\mathbf{r}'} \right|}
d\mathrm{\mathbf{r}'} +V_{\text{xc} }^{\text{LDA} } \left[{ \rho^{\mathrm{model} }} \right](\mathbf r)
$$ (eqn:176)

模型密度由球对称的（中性）原子密度叠加而成：

$$\rho_{\mathrm{model} } \left({ \mathrm{\mathbf{r} }} \right)=\sum\limits_A { \rho
^{A}\left({ \mathrm{\mathbf{r} }} \right)}
$$ (eqn:177)

因而，对于带电体系，该密度给不出正确的电子数；它也不含任何自旋极化。不过，在相对论效应显著的近核区域，这仍是合理的近似。原子密度展开为一组 s 型高斯函数之和：

$$\rho^{A}\left({ \mathrm{\mathbf{r} }} \right)=\sum\limits_i { d_{i} \exp \left({-\alpha_{i} \left|{ \mathrm{\mathbf{r} }-\mathrm{\mathbf{R} }_{A} } \right|^{2} } \right)}
$$ (eqn:178)

采用三种不同方式，通过接近基组极限的标量相对论原子 HF 计算确定拟合系数，并将其以库的形式存储在程序中。直至 Rn 的各元素以及锕系元素均有拟合密度可用。用户可通过变量 `ModelDens` 选择拟合方案，考察结果对这一选择的敏感性（通常应很小，但较重元素以及使用 HF 密度时可能例外；不推荐使用 HF 密度）。变量 `ModelPot` 可分别开启或关闭模型势（式 {eq}`eqn:176`）的各个分量。这些关键词的可用选项见 {numref}`sec:essentialelements.relativistic.keywords`。例如：

```orca
! ZORA ZORA-def2-TZVP SARC/J
# for more detail use
%rel
     ModelPot 1,1,1,1
     ModelDens rhoZORA
end
```

:::{Attention}
ZORA 方法高度依赖数值积分，因此务必注意径向积分精度！从 ORCA 5.0 起，默认的网格构造过程已考虑这一点，默认设置通常就能取得很好的效果。仅在特别棘手的情况下，才需考虑增大 [`IntAcc` 参数](sec:essentialelements.numericalintegration.radgrid)，或至少使用 `SpecialGridAtoms` 和 `SpecialGridIntAcc` 提高重原子周围的径向积分精度（见 {numref}`sec:essentialelements.numericalintegration.detailsandoptions`）。
:::


```{index} Douglas–Kroll–Hess（DKH）方法
```
(sec:essentialelements.relativistic.dkh)=
## Douglas-Kroll-Hess 方法

Douglas–Kroll–Hess（DKH）方法将精确关系式 {eq}`eqn:exact-relativistic-2c` 按外势 V 展开。ORCA 实现了一阶和二阶 DKH 方法。一阶 DKH 哈密顿量为

$$\tilde{h}_{++}^{(1) } =E_{p} +A_{p} VA_{p} +B_{p} V^{(p) }B_{p} ,
$$ (eqn:179)

其中

$$E_{P} =\sqrt{ c^{4}+c^{2}p^{2} }, \, A_{p} =\sqrt{\frac{E_{p} +c^{2} }{2E_{p} }}, \, B_{p} =\frac{c}{\sqrt{ 2E_{p} (E_{p} +c^{2}) } }
$$ (eqn:180)

二阶形式为

$$\tilde{{h} }_{++}^{(2) } =\tilde{{h} }_{++}^{(1) } +\frac{1}{2}\left[{ W_{p} ,O} \right]$$ (eqn:181)

其中各参数的含义如下：

$$\left\{{ W_{p} ,E_{p} } \right\}=\beta O, \, O=A_{p} \left[{ R_{p} ,V}
\right]A_{p}, \, R_{p} =\frac{c\sigma p}{E_{p} +c^{2} }
$$ (eqn:182)

上式定义了二阶贡献。ORCA 实现了 $\tilde{{h} }_{++}^{(2) }$ 的无自旋部分。

由于相对论动能 $E_{P}$ 在位置空间中没有良好定义，需要变换至 $p^{2}$ 的本征空间。因此，任何 DKH 计算都先将基组解收缩，以保证恒等分解具有足够精度。随后将非相对论动能对角化，在所得空间中计算依赖 $E_{P}$ 的算符。将势 $V$ 和 $V^{(p) }$ 变换到 $p^{2}$ 的本征空间后，把各项相乘组合成一阶或二阶哈密顿算符，再变换回 AO 空间并重新收缩基组。

无自旋 DKH 哈密顿算符包含所有无自旋相对论校正项，如质量–速度项和 Darwin 项。由于势以线性形式进入哈密顿算符，无需缩放或引入模型势，即可使能量在势作如下改变时表现出正确的平移性质：

$$V\to V+\text{const}.$$

就这些方面而言，DKH 哈密顿算符比正则近似哈密顿算符更为严整。

分别使用简单输入关键词 `DKH1` 或 `DKH2`（`DKH` 是后者的别名），配合适当基组，即可请求一阶或二阶 DKH 计算：

```orca
! DKH DKH-def2-TZVP SARC/J
```

大多数计算无需其他设置。完整的可用关键词列表见 {numref}`sec:essentialelements.relativistic.keywords`。

(sec:essentialelements.relativistic.dkh.magnetic)=
### 使用 DKH 计算磁性质

对于磁性质，DKH 变换并不唯一，因而 DKH 哈密顿算符及相应的性质算符也不唯一。根据 DKH 第一步的自由粒子 Foldy--Wouthuysen（fpFW）变换是否包含磁场，会得到两种不同的哈密顿算符。如果在 fpFW 变换中包含磁场，所得哈密顿算符是下列规范不变动量的函数：

$$\boldsymbol{\pi}=\textbf{p}+\textbf{A}.$$

因此，该哈密顿量在磁矢势 $\mathbf A$ 的规范变换下保持不变，由它导出的性质算符也具有规范不变性。该哈密顿量称为 f$\pi$FW DKH 哈密顿量。若 FW 变换不包含磁场，所得哈密顿量仅依赖于动力学动量 $\textbf{p}$，因而不具有规范不变性。后一种哈密顿量称为 fpFW DKH 哈密顿量。两者的比较见表 {numref}`table:compdkhham`。

(table:compdkhham)=
:::{table} fpFW 与 fπFW DKH 哈密顿算符的性质比较。详见文献 {cite}`sandhoefer2012jcp`。

| 判据                    | fpFW 哈密顿量 | fπFW 哈密顿量     |
|:-----------------------------|:----------------:|:--------------------:|
| 本征值是否收敛到 Dirac 本征值  | ? |    是          |
| 一阶哈密顿量有界         |        否        |         是          |
| 再现 Pauli 哈密顿量 |        否        |         是          |
| 规范不变性             |        否        |         是          |
| Lorentz 不变性           |        否        |          否          |
:::

由表可见，应优先选用 f$\pi$FW DKH 哈密顿量，而非 fpFW 哈密顿量。然而，要得到性质算符，必须对相应的哈密顿量求导。对于超精细耦合张量，对 f$\pi$FW DKH 哈密顿量求所需的导数会得到发散的性质算符。这可能是因为将核磁场的源视为点偶极子的假设不符合物理实际。由于缺乏实验数据，无法从物理上描述原子核的磁化强度分布，因此假定其与核电荷分布相同，见 {ref}`sec:essentialelements.relativistic.finnuc` 节。这一假设不符合物理实际，因为磁化源于核内的一个未配对核子，而电荷分布来自核内的质子。因此，从物理上看，磁化分布占据的空间体积应大于电荷分布。这也可能解释了为何由此得到的有限核模型仍不足以消除 f$\pi$FW 超精细耦合张量的发散。因此，超精细耦合张量仅实现了由 fpFW DKH 哈密顿量导出的形式。对于 g 张量，两种形式均已实现，可通过以下关键词选用

```orca
%rel fpFWtrafo true/false end
```

此关键词默认为 `true`。g 张量与超精细耦合张量所用性质算符的详细形式见文献 {cite}`sandhoefer2012jcp`。

```{index} X2C
```
(sec:essentialelements.relativistic.x2c)=
## 精确二分量理论（X2C） 

ORCA 的 X2C 实现主要遵循 Franzke、Weigend 及其合作者的工作，涉及能量 {cite}`Peng2013`、梯度 {cite}`Franzke2018`、EPR 超精细耦合 {cite}`Franzke2022`、NMR 自旋–自旋耦合 {cite}`Franzke2021a` 和 NMR 屏蔽 {cite}`Franzke2019`。这些实现也与 Gauss 及其合作者关于梯度和电性质 {cite}`Cheng2011`、Hessian 矩阵 {cite}`Cheng2011a` 及 NMR 屏蔽 {cite}`Cheng2013` 的工作一致。尽管名称中有“二分量”，目前只提供标量相对论（无自旋）形式，实际上是单分量方法，更准确地称为 SF-X2C-1e，与上述 DKH 和 ZORA 方法十分相似。主要区别在于，它对单电子 Dirac 哈密顿算符执行精确解耦，而后两者采用近似解耦。ORCA 已实现 SF-X2C-1e 的能量、梯度和多种性质计算（见下文），点核和有限核模型均适用。

下面简述计算方程，采用前述文献的记号，与前几节略有不同。直接求解单电子 Dirac 方程：

$$\mathbb{D C} = \mathbb{M C E},
\quad
  \mathbb{C} =
  \begin{pmatrix}
  \mathbf C^{\mathrm L}_{+} & \mathbf C^{\mathrm L}_{-} \\
  \mathbf C^{\mathrm S}_{+} & \mathbf C^{\mathrm S}_{-} \\
  \end{pmatrix} 
$$ (eq:x2c-DCSCE)

由此得到幺正变换矩阵：

$$\begin{aligned}
  \mathbb{U} &= 
  \begin{pmatrix}
  \mathbf U_{++} & \mathbf U_{+-} \\
  \mathbf U_{-+} & \mathbf U_{--} \\
  \end{pmatrix}
  = 
  \begin{pmatrix}
  \mathbf 1 & -\mathbf X^\dagger \\
  \mathbf X & \mathbf 1 \\
  \end{pmatrix}
  \begin{pmatrix}
  \mathbf R & \mathbf 0 \\
  \mathbf 0 & \mathbf R' \\
  \end{pmatrix}
\\
  \mathbf X &= \mathbf C^{\mathrm S}_{+} \left( \mathbf C^{\mathrm L}_{+} \right)^{-1}\\
  \mathbf R &= \mathbf S^{-\frac{1}{2} } \left(\mathbf S^{-\frac{1}{2} }\tilde{\mathbf S} \mathbf S^{-\frac{1}{2} }\right)^{-\frac{1}{2} } \mathbf S^{\frac{1}{2} }\\
  \tilde{\mathbf S} &= \mathbf S + \frac{1}{2c^2}\mathbf X^\dagger \mathbf T \mathbf X
\end{aligned}$$

它可将哈密顿算符精确地分块对角化：

$$\mathbb{U^\dagger D U} =
  \begin{pmatrix}
  \mathbf h^{+} & \mathbf 0 \\
  \mathbf 0 & \mathbf h^{-} \\
  \end{pmatrix}
$$ (eq:x2c-UDU)

$$\mathbf h^{+} = 
  \mathbf R^\dagger \mathbf L \mathbf R
$$ (eq:x2c-h)

$$ \mathbf L = \mathbf V + \mathbf T \mathbf X + \mathbf X^\dagger \mathbf T 
 +\mathbf X^\dagger \left(\frac{1}{4c^2} \mathbf W - \mathbf T\right) \mathbf X
$$ (eq:x2c-L)

其中，$\mathbf V$、$\mathbf T$、$\mathbf S$ 和 $\mathbf W$ 分别为势能、动能、重叠和相对论势（$\hat p\,\hat V\hat p$）的积分矩阵。因此，$\mathbf h^{+}$ 就是后续计算所用的、经相对论校正的单电子哈密顿算符的矩阵形式。

上述各式中的势算符 $\hat V$ 只包含电子与核之间的库仑相互作用。可通过 `%rel ModelPot[4]=1` 选择纳入外部点电荷（默认为 0）。此选项影响能量和 NMR 屏蔽计算，目前尚不能用于梯度或 Hessian 矩阵计算。

最简单的用法是在输入中加入简单关键词 `X2C`，并选择适当的基组：

```orca
! X2C X2C-TZVPall X2C/J
```

(sec:essentialelements.relativistic.x2c.dlu)=
### DLU 近似

Peng 和 Reiher 提出的幺正变换矩阵的对角局域近似（DLU）{cite}`Peng2012` 将 $\mathbb U$（即 $\mathbf R$ 和 $\mathbf X$）近似为按原子分块的对角矩阵，从而降低 X2C 变换的开销。该近似的精度损失很小，尤其适合梯度和 Hessian 矩阵计算。

$$\begin{aligned}
  \mathbf R &\approx \bigoplus_A \mathbf R_A
&
  \mathbf X &\approx \bigoplus_A \mathbf X_A\end{aligned}$$

其中，$\bigoplus_A$ 表示各原子对角块的直和。于是，可对各原子对角块 $\mathbf h^+_{AA}$ 分别求解方程 {eq}`eq:x2c-DCSCE` 至 {eq}`eq:x2c-L`。非对角块 $\mathbf h^+_{AB}$ 由下式给出：

$$\begin{aligned}
    \mathbf h^+_{AB}  &= \mathbf R^\dagger_A \mathbf L_{AB} \mathbf R_B
\\
    \mathbf L_{AB} &= \mathbf V_{AB} + \mathbf T_{AB} \mathbf X_B + \mathbf X^\dagger_A \mathbf T_{AB} + \mathbf X^\dagger_A \left(\frac{1}{4c^2}\mathbf W_{AB} - \mathbf T_{AB}\right) \mathbf X_B\end{aligned}$$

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

可通过简单输入关键词 `!DLU-X2C` 启用 DLU 近似。`%rel` 块还提供其他选项（另见 {numref}`sec:essentialelements.relativistic.keywords`）：

```orca
%rel
  DLU         false # default - not used
               true # turn DLU on
  LightAtomThresh 0 # (default) highest atomic number treated as non-relativistic
end
```

(sec:essentialelements.relativistic.x2c.props)=
### X2C 导数与性质

如 {numref}`sec:essentialelements.relativistic.picturechange` 所述，用相对论方法计算性质时，须对正确的哈密顿量求导。对于 X2C，该哈密顿量为 $\mathbf h^+$（式 {eq}`eq:x2c-h`）。所得导数包含来自 $\mathbf R$ 和 $\mathbf X$ 的导数贡献，这些贡献通常很小。因此，可通过以下选项将其忽略，以节省部分计算时间：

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

(sec:essentialelements.relativistic.basissets)=
## 相对论计算中的基组

不同标量相对论势在原子实区域的形状不同，因此每种势都需要针对相应哈密顿量优化的专用全电子基组。对于直至 Kr 的各元素，已有针对 DKH 和 ZORA 重新收缩的 [Ahlrichs](sec:essentialelements.basisset.builtin.rel.ahlrichs) 和 [Karlsruhe](sec:essentialelements.basisset.builtin.rel.def2) 基组（这些元素的原始非相对论基组均为全电子基组）。对于 Kr 之后的元素，则专门构建了分段全电子相对论收缩（SARC）基组。{cite}`Pantazis2008,Buehl2008,Pantazis2009,Pantazis2011,Pantazis2012,Rolfes2020` X2C 计算可使用 [“x2c-XVPall”基组](sec:essentialelements.basisset.builtin.rel.karlsruhex2c)及其变体。{cite}`Weigend2017-x2c-XVP,Weigend2019-x2c-XVP-s` 所有可用的内置基组见 {ref}`sec:essentialelements.basisset.builtin.rel` 节。

只要规模足够大，未收缩的全电子基组总是适用。同样，未收缩的拟合基组适用于各种形式的 RI 计算。使用 [`!Decontract` 关键词](par:essentialelements.basisset.basicusage.decontract)可解除所选基组的收缩，使其适用于任意相对论哈密顿量，也可用于比较不同哈密顿量。

在标量相对论计算中使用大型未收缩基组时，存在明显的变分塌缩风险。这与点核模型下相对论轨道会发散有关。对于 DKH 和 X2C，ORCA 提供了 Dyall 和 Visscher 的高斯有限核模型。建议在相对论计算中始终启用此功能（`FiniteNuc`），见 {numref}`sec:essentialelements.relativistic.finnuc`。 

重元素化合物的相对论全电子计算涉及非常陡峭的内层基函数，因此 DFT 和 COSX 等方法中的数值积分可能较为困难。ORCA 可针对陡峭基函数自动调整积分网格。不过，如果结果异常，数值积分可能是问题的来源之一。解决办法是增大积分网格，尤其是提高[径向积分精度](sec:essentialelements.numericalintegration.radgrid)（`IntAcc`）。 

```{index} PictureChange
```
(sec:essentialelements.relativistic.picturechange)=
## 绘景变换效应

无论用哪种哈密顿算符求得波函数，计算性质时都须格外注意。可以从两个角度理解这一点。首先，我们从常规 Schrödinger 哈密顿算符转向了更复杂的哈密顿算符。由于性质定义为能量的导数，改变哈密顿算符会改变能量表达式，相应性质的表达式也随之改变。其次，变换 $U$ 不仅改变了哈密顿算符，也改变了波函数。若要用性质算符对波函数的期望值求取相应性质，须保证性质算符与波函数处在同一空间中。为此，可对性质算符或波函数作相应变换。

无论如何，分别用非相对论和（准）相对论性质算符对同一（准）相对论波函数求期望值，两者之差称为_绘景变换效应_。由上述讨论可知，它并非物理效应，而是反映准相对论计算的一致程度。完全一致的计算要求在（准）相对论水平上求得波函数，同时使用（准）相对论性质算符。为此，可在 `%rel` 块中启用 `PictureChange` 选项：

```orca
%rel PictureChange 1 end  # or 2 - see below
```

（准）相对论与非相对论性质算符有时会给出相近的结果。这时，关闭绘景变换（`PictureChange=0`）可能是良好的近似。对于由价层主导的性质，如电偶极矩和极化率，往往如此。另一方面，若性质算符含有电子–核距离的负次幂，忽略绘景变换效应可能导致严重误差。因此，强烈建议在所有（准）相对论性质计算中启用绘景变换！

对于 DKH2，要完全一致地计入绘景变换效应，须对性质算符和单电子哈密顿算符采用相同阶数的变换，即设置 `PictureChange=2`。设置 `PictureChange=1` 则仅考虑性质算符的一阶变化，能降低计算开销，但节省并不显著，因此不推荐。

类似的论证也适用于 X2C，其中 `PictureChange=2` 是形式上正确的做法，`PictureChange=1` 是近似处理（见 {ref}`sec:essentialelements.relativistic.x2c.props`）。

默认情况下，ORCA 根据请求的性质按以下规则选择最合适的 `PictureChange` 值，并在输出开头给出警告；若用户显式指定取值，则始终采用用户设置。
- 使用 DKH 或 ZORA 处理几何微扰时，会启用[单中心近似](sec:essentialelements.relativistic.hamiltonian.1c)，无需绘景变换校正。使用 X2C 时则选用 `PictureChange=1`，因为它能显著降低计算开销。
- 对其他性质，尤其是对芯区敏感的性质（如 EPR/NMR 性质），采用完整的绘景变换校正。
- 某些相对论哈密顿算符与性质算符的组合尚未实现。此时 ORCA 会打印警告；若预计绘景变换效应显著，程序会直接中止。

(sec:essentialelements.relativistic.finnuc)=
## 有限核模型

与基本粒子不同，原子核等复合粒子具有一定的空间广延性。在非相对论计算中，将原子核视为点电荷通常是很好的近似，但在相对论计算中，这可能引入不可忽略的误差。ORCA 实现了文献 {cite}`visscher1997atom` 中的高斯有限核模型，可用于 DKH 和 X2C 计算，不适用于 ZORA。可通过 `%rel` 块启用：

```orca
%rel FiniteNuc true end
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

(sec:essentialelements.relativistic.keywords)=
## 关键词

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:essentialelements.relativistic.keywords.simple)=
:::{table} 相对论方法的简单输入关键词。
:class: footnotesize
| 关键词             | 说明                                                                                   |
|:--------------------|:----------------------------------------------------------------------------------------------|
| `DKH1`              | 启用一阶 DKH 哈密顿量                                                      |
| `DKH2`, `DKH`       | 启用二阶 DKH 哈密顿量                                                     |
| `ZORA`              | 启用 ZORA 哈密顿量                                                                 |
| `IORA`              | 启用 IORA 哈密顿量                                                                 |
| `X2C`               | 启用 X2C 哈密顿量                                                                  |
| `DLU-X2C`           | 启用 DLU 近似下的 X2C 哈密顿量                                         |
| `RelDLU`            | 启用 [DLU 近似](sec:essentialelements.relativistic.x2c.dlu)（仅适用于 X2C）         |
| `Rel1C`             | 启用[单中心近似](sec:essentialelements.relativistic.hamiltonian.1c)      |
| `RelFull`           | 禁用单中心近似和 DLU 近似                                                 |
:::
:::{raw} latex
\endgroup
:::


:::{raw} latex
\begingroup
\footnotesize
:::
:::{tabularcolumns} \Y{0.2}\Y{0.3}\Y{0.5}
:::
(tab:essentialelements.relativistic.keywords.block)=
:::{flat-table} `%rel` 块中用于相对论方法的输入关键词。
:header-rows: 1
:class: longtable
:class: footnotesize
* - 关键词
  - 选项
  - 说明
* - {rspan}`3` `Method`
  - `DKH`
  - {rspan}`3`标量相对论哈密顿量
* - `ZORA`
* - `IORA`
* - `X2C`
* - `ModelPot`
  - `<VeN>, <VC>, <VXa>, <VLDA>, <VPC>`
  - 模型势各分量的标志位（1 表示包含，0 表示不包含）。`<VeN>` 为核吸引项，`<VC>` 为库仑项（仅限 ZORA/IORA），`<VXa>` 为 Xalpha 项（仅限 ZORA/IORA），`<VLDA>` 为 VWN-5 相关项（仅限 ZORA/IORA），`<VPC>` 为点电荷项（仅限 X2C）
* - {rspan}`2` `ModelDens`
  - `rhoDKH`
  - {rspan}`2` 用于库仑模型势和 PModel 初猜的拟合原子密度
* - `rhoZORA`
* - `rhoHF`
* - `OneCenter`
  - `false`
  - 若为 true，则使用[单中心近似](sec:essentialelements.relativistic.hamiltonian.1c)
* - `C`
  - 137.0359895
  - 所用光速（原子单位）。同义关键词：`VELIT`、`VELOCITY`
* - `PictureChange`
  - 0, 1, 2
  - 性质计算的[绘景变换](sec:essentialelements.relativistic.picturechange)。0 表示禁用，1 表示启用，2 表示完整处理（DKH/X2C）。默认自动确定
* - `FiniteNuc`
  - `false`
  - 是否使用[有限核模型](sec:essentialelements.relativistic.finnuc)（DKH 或 X2C）
* - `PrintLevel`
  - 1
  - 相对论计算相关输出的详细程度（0–4）。为 `%output Print[P_Rel]` 的别名
* - {cspan}`2` DKH 专用选项
* - `Order`
  - 2
  - DKH 哈密顿量的阶数（1 或 2）
* - `fpFWtrafo`
  - `true`
  - 使用 DKH 计算 EPR 性质时所用的 Foldy–Wouthuysen 变换类型（见 {numref}`sec:essentialelements.relativistic.dkh.magnetic`）。`true` 表示 fpFW，`false` 表示 fπFW
* - {cspan}`2` ZORA 专用选项
* - `Xalpha`
  - 0.7
  - Xalpha 势的默认参数值，仅在计入 VXa 时生效
* - `ScaleZORA`
  - `false`
  - 是否缩放轨道能量（仅限单点计算）
* - {cspan}`2` X2C 专用选项
* - `DLU`
  - `false`
  - 若为 true，则在 X2C 中使用 [DLU 近似](sec:essentialelements.relativistic.x2c.dlu)（与 `OneCenter` 互斥）
* - `LightAtomThresh`
  - 0
  - 在 [DLU 近似](sec:essentialelements.relativistic.x2c.dlu)中按非相对论方式处理的元素的最大原子序数 
* - `StorageLevel`
  - 2
  - X2C 中间量的存储级别（0–5），见 {numref}`sec:essentialelements.relativistic.x2c.props`
:::
:::{raw} latex
\endgroup
:::
