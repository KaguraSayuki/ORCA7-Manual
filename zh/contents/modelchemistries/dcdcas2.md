(sec:modelchemistries.dcdcas2)=
```{index} DCD-CAS
```
# 动态相关修饰的完全活性空间方法（DCD-CAS）

在 NEVPT2 或 CASPT2 等非简并多参考微扰理论（MRPT）方法中，波函数的零阶部分由先前的 CASSCF 计算固定下来。如果 CASSCF 态中各电子组态的混合比例存在偏差，这种处理就会产生问题。此时需要采用准简并或多态形式，例如 {ref}`sec:modelchemistries.nevpt2.qdnev` 中介绍的 QD-NEVPT2。这些方法的不足是结果依赖于纳入计算的态数。二阶动态相关修饰完全活性空间方法（DCD-CAS(2)）是一种先微扰后对角化的 CASSCF 后 MRPT 方法，因此能改变先前 CASSCF 给出的 CAS 波函数。{cite}`PathakLang2017DCDCAS` DCD-CAS(2) 采用非收缩形式，构造经动态相关修饰的 CASCI 矩阵。将其对角化，可得包含相关效应的能量，以及在动态相关作用下于 CASCI 空间内重新混合的零阶态。{cite}`PathakLang2017DCDCAS` 若 CASSCF 已能给出良好的零阶波函数，DCD-CAS(2) 所得能量与 NEVPT2 相近。

(sec:modelchemistries.dcdcas2.theory)=
## 理论

非相对论 DCD-CAS(2) 方法通过求解如下有效哈密顿算符的本征值问题得到各态：

$$ 
H_{IJ}^{\text{DCD}, S} = \langle \Phi_I^{SS} | H | \Phi_J^{SS} \rangle - \sum_{K \in \text{FOIS} } \frac{\langle \Phi_I^{SS} | H | \tilde{\Phi}_K^{SS} \rangle \langle \tilde{\Phi}_K^{SS} | H | \Phi_J^{SS} \rangle }{E_K^S - E_0^S}
$$ (eqn:modelchemistries.dcdcas2.theory.effectivehamiltonian)

对每个总自旋 $S$ 分别求解。在一阶相互作用空间（FOIS，即相对于 CASCI 空间的全部单激发和双激发构成的空间）中对 Dyall 哈密顿算符进行对角化，即得微扰函数 $|\tilde{\Phi}_K^{SS}\rangle$ 的零阶能量 $E_K^S$。有效哈密顿算符的形式相当于用动态相关效应修饰的 CASCI 哈密顿算符，方法名称中的 DCD 即源于此。$E_0^S$ 取相应总自旋 $S$ 下的 CASSCF 基态能量。这一选择对激发态不如对基态合适，因而激发能存在“基态偏差”。

对于电子由两个非活性轨道（$ij$）激发至两个虚轨道（$ab$）所产生的微扰函数，当以 CASCI 态为基表示 DCD 哈密顿算符时，采用以下替代表达式计算其贡献：

$$ 
\langle \Psi_I^{SS} | H^\text{DCD}(ij \rightarrow ab) | \Psi_J^{SS} \rangle = - \delta_{IJ} E_\text{MP2}
$$ (eqn:modelchemistries.dcdcas2.theory.ijab)

$$ 
E_\text{MP2} = \sum_{ijab} \frac{(ib|ja)^2 - (ib|ja)(ia|jb) + (ia|jb)^2}{\epsilon_a + \epsilon_b - \epsilon_i - \epsilon_j}
$$ (eqn:modelchemistries.dcdcas2.theory.emp2)

在这一形式中，$ij\rightarrow ab$ 类微扰函数对激发能完全没有贡献，这与专用于能量差的组态相互作用方法所用的假设相同。因此，我们称之为专用于能量差的 DCD-CAS(2) 方法。由于 $ij\rightarrow ab$ 类对动态相关能的贡献最大，这一处理也消除了大部分基态偏差。DCD-CAS(2) 计算默认采用此选项。为进一步消除其他类别微扰函数的基态偏差，还对最终能量施加微扰校正。一阶校正（默认选择）的形式如下：

$$ 
\Delta E_I = - \Delta_I \sum_{K \in \text{FOIS} } \frac{\langle \tilde{\Psi}_I | H | \tilde{\Phi}_K\rangle \langle \tilde{\Phi}_K | H | \tilde{\Psi}_I \rangle }{(E_K - E_0)^2}
$$ (eqn:modelchemistries.dcdcas2.theory.biascorr)

$$ 
\Delta_I = \langle \tilde{\Psi}_I | H | \tilde{\Psi}_I \rangle - E_0
$$ (eqn:modelchemistries.dcdcas2.theory.delta)

其中，$\Delta E_I$ 是对第 $I$ 个 DCD-CAS(2) 根 $|\tilde{\Psi}_I\rangle$ 的总能量校正。

(sec:modelchemistries.dcdcas2.theory.spin)=
### 自旋相关效应的处理

以上理论适用于非相对论或标量相对论哈密顿算符 $H$。若将其改为 $H+V$，其中 $V$ 包含可能与自旋有关的效应，如自旋–轨道耦合（SOC）和自旋–自旋耦合（SSC），则所得理论 {cite}`Lang2019` 在形式上类似于包含所有 CAS 根的准简并微扰理论（QDPT）。自旋相关 DCD-CAS(2) 有效哈密顿算符的形式为

$$ 
\langle \Phi_I^{SM} | H^\text{DCD} | \Phi_J^{S'M'}\rangle = \delta_{SS'} \delta_{MM'} H_{IJ}^{\text{DCD},S,\text{corr} } + \langle \Phi_I^{SM} | V | \Phi_J^{S'M'} \rangle
$$ (eqn:modelchemistries.dcdcas2.spin.effectivehamiltonian)

$$ 
\mathbf{H}^{\text{DCD}, S, \text{corr} } = \mathbf{C}^\text{DCD} \mathbf{E} (\mathbf{C}^\text{DCD})^T
$$ (eqn:modelchemistries.dcdcas2.spin.corrmatrix)

为构造该算符，首先需求解标量相对论 DCD-CAS(2) 问题，由偏差校正后的能量 $\mathbf{E}$ 和 DCD-CAS(2) 的 CI 系数 $\mathbf{C}^\text{DCD}$ 构造矩阵 $\mathbf{H}^{\text{DCD},S,\text{corr} }$，再以 CSF $|\Phi_I^{SM}\rangle$ 为基计算构成 $V$ 的各算符的矩阵元。

零场分裂 $D$ 张量采用有效哈密顿算符技术提取：将相对论态投影到非相对论多重态上，结合相对论能量构造 des Cloizeaux 有效哈密顿算符，再使模型哈密顿算符与之拟合（见 {ref}`sec:modelchemistries.mrci.soc.zfs` 和文献 {cite}`maurice2009`）。如果自旋–轨道耦合强到无法将相对论态唯一归属于某个非相对论自旋多重态，这种方法就有局限。

对于由 $|\Phi\rangle, |\bar{\Phi}\rangle$ 两个态组成的每个 Kramers 双重态，可通过比较下列自旋哈密顿算符来提取超精细 $A$ 矩阵和 Zeeman $g$ 矩阵：

$$ 
H_\text{Zeeman} = \mu_B \vec B \cdot g \cdot \vec S
$$ (eqn:modelchemistries.dcdcas2.spin.zeeman)

$$ 
H_\text{HFC} = \sum_A \vec I^A \cdot A^A \cdot \vec S
$$ (eqn:modelchemistries.dcdcas2.spin.hfc)

将上式与多电子 Zeeman 算符和超精细耦合（HFC）算符在该 Kramers 双重态基中的矩阵表示比较，得到 {cite}`Lang2019`

$$ 
\begin{aligned}
  g_{k1} &= 2\Re \langle \bar{\Phi} | L_k + g_e S_k | \Phi \rangle \\
  g_{k2} &= 2\Im \langle \bar{\Phi} | L_k + g_e S_k | \Phi \rangle \\
  g_{k3} &= 2\langle \Phi | L_k + g_e S_k | \Phi \rangle
\end{aligned}
$$ (eqn:modelchemistries.dcdcas2.spin.gmatrix)

$$ 
\begin{aligned}
  A_{k1} &= -2\gamma_A \Re \langle \bar{\Phi} | B_k^\text{HFC}(\vec R_A) | \Phi \rangle \\
  A_{k2} &= -2\gamma_A \Im \langle \bar{\Phi} | B_k^\text{HFC}(\vec R_A) | \Phi \rangle \\
  A_{k3} &= -2\gamma_A \langle \Phi | B_k^\text{HFC}(\vec R_A) | \Phi \rangle
\end{aligned}
$$ (eqn:modelchemistries.dcdcas2.spin.amatrix)

其中，$B_k^\text{HFC}(\vec R_A)$ 是原子核 $A$ 所在位置处磁超精细场矢量的第 $k$ 个分量，$\gamma_A$ 为旋磁比。

(sec:modelchemistries.dcdcas2.basicusage)=
## 基本用法

只需设置 `%casscf` 块和简单输入关键词 `! DCD-CAS(2)`。下例计算 LiF 分子。它有两个单重态，可分别定性描述为离子态（Li$^+$ 和 F$^-$）与共价态（中性 Li 的 2s 轨道上有一个电子，中性 F 的 $2p_z$ 轨道上有一个空穴）。在平衡键长附近基态为离子态，在解离极限处基态为中性态。在二者之间的某一距离，两条绝热势能曲线出现避免交叉，两个态的性质在此处迅速改变（该体系在 (QD)NEVPT2 水平的势能曲线见 {numref}`fig:lifavoided`）。CASSCF 对中性态的描述优于离子态，因而离子态能量过高，预测的避免交叉核间距偏小。在实际发生避免交叉的区域，CASSCF 给出的两个态分别为纯中性态和纯离子态。DCD-CAS(2) 允许各态在动态相关作用下于 CASCI 空间内重新混合，使离子态能量比中性态下降得更多。输入如下：

```orcainput
! def2-TZVP DCD-CAS(2)
! MORead

%moinp "casorbs.gbw" # guess with active orbitals in place

%casscf
  NEl     2
  NOrb    2
  Mult    1
  NRoots  2
  ActOrbs LocOrbs
end

*XYZ 0 1
Li 0.0 0.0 0.0
F  0.0 0.0 5.5
*
```

由于标准初猜（`! PAtom`、`! PModel` 等）均不能给出正确的活性轨道（Li 2s 和 F $2p_z$），这里从 `casorbs.gbw` 文件读入轨道。还使用 `ActOrbs LocOrbs` 选项保留活性轨道的原子特征，以便根据中性和离子组分分析各态。下面列出核间距为 5.5 Å 时，CASSCF 和 DCD-CAS(2) 给出的 LiF 态组成。

```orca
---------------------------------------------
CAS-SCF STATES FOR BLOCK  1 MULT= 1 NROOTS= 2
---------------------------------------------

ROOT   0:  E=    -106.8043590118 Eh
      0.99395 [     1]: 11
      0.00604 [     2]: 02
ROOT   1:  E=    -106.7485794535 Eh  1.518 eV  12242.2 cm**-1
      0.99396 [     2]: 02
      0.00604 [     1]: 11
```

```orca
---------------------------------------
      DCD-CAS(2) STATES
---------------------------------------

ROOT   0:  E=    -107.0917611937 Eh
      0.60590 [     2]: 02
      0.39410 [     1]: 11
ROOT   1:  E=    -107.0837717163 Eh  0.217 eV   1753.5 cm**-1
      0.60590 [     1]: 11
      0.39410 [     2]: 02
```

可以看出，CASSCF 态分别为纯中性态（以组态 `11` 为主）和纯离子态（以组态 `02` 为主），而 DCD-CAS(2) 态均含有中性和离子组分。计算表明，5.5 的核间距处于避免交叉区域。与 DCD-CAS(2) 态组成一同输出的能量来自对 DCD-CAS(2) 修饰哈密顿算符的对角化。对于激发态，这些能量存在前述*基态偏差*（讨论见原始文献 {cite}`PathakLang2017DCDCAS`）。为解决这一问题，方法中引入了微扰校正，默认采用一阶偏差校正。输出文件也列出了校正后的能量；在实际应用 DCD-CAS(2) 时应使用这些能量：

```orca
---------------------------------------------------------
 BIAS-CORRECTED (ORDER 1) STATE AND TRANSITION ENERGIES
=========================================================
 ROOT     Energy/a.u.    DE/a.u.     DE/eV     DE/cm**-1
=========================================================
   0:  -107.093214435   0.000000     0.000       0.0
   1:  -107.084988306   0.008226     0.224    1805.4
```

:::{warning}
DCD-CAS(2) 的计算成本大致随 CASCI 空间大小的三次方增长。因此，若活性空间含有超过数百个 CSF，计算将非常昂贵！
:::

(sec:modelchemistries.dcdcas2.keywords)=
## 关键词

以下关键词可与 DCD-CAS(2) 配合使用：

:::{tabularcolumns} \Y{0.28}\Y{0.72}
:::
(tab:modelchemistries.dcdcas2.keywords.simple)=
:::{flat-table} 与 DCD-CAS(2) 计算相关的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `DCD-CAS(2)`
  - 启用 DCD-CAS(2) 方法

* - `MORead`
  - 从先前的 GBW 文件读取轨道

:::

:::{tabularcolumns} \Y{0.22}\Y{0.22}\Y{0.14}\Y{0.42}
:::
(tab:modelchemistries.dcdcas2.keywords.block)=
:::{flat-table} `%casscf` 块中与 DCD-CAS(2) 计算相关的关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 子选项
  - 说明

* - `DCDCAS`
  - `true`
  -
  - 执行 DCD-CAS(2) 计算

* - `DiffDed`
  - `true`
  -
  - 对 ij $\rightarrow$ ab 类采用专用于能量差的 DCD-CAS(2) 处理

* - `CorrOrder`
  - `1`
  -
  - 微扰偏差校正的最高阶数（无需额外计算即可得到各低阶校正）

* - `DCD_RITrafo`
  - `false`
  -
  - 对电子排斥积分使用 RI 近似

* - `DCD_SOC`
  - `false`
  -
  - 进行包含自旋–轨道耦合的相对论 DCD-CAS(2) 计算

* - `DCD_SSC`
  - `false`
  -
  - 进行包含直接电子自旋–自旋耦合的相对论 DCD-CAS(2) 计算。SSC 仅在采用 RI 积分时实现，因此必须指定辅助基组。

* - `DCD_DoMagField`
  - `0`
  -
  - 用户指定的有限磁场数

* - `DCD_MagneticFields[0]`
  - `10000, 0, 0`
  -
  - 若 `DCD_DoMagField` 设为非零值，则以 xyz 分量矩阵形式添加磁场（单位为高斯）。可用 `DCD_MagneticFields[1]` 等继续添加磁场。

* - `DCD_DTensor`
  - `false`
  -
  - 用有效哈密顿算符计算 D 张量

* - `DCD_NMultD`
  - `1`
  -
  - 要计算 D 张量的非相对论多重态数目

* - `DCD_GMatrix`
  - `false`
  -
  - 计算 Kramers 对的有效 Zeeman g 矩阵

* - `DCD_AMatrix`
  - `false`
  -
  - 计算 Kramers 对的有效超精细 A 矩阵

* - `DCD_KramersPairs`
  - `1`
  -
  - 要计算 g 矩阵和/或 A 矩阵的 Kramers 对数目

* - `DCD_Magnetization`
  - `false`
  -
  - 计算分子在外磁场中的磁化强度。可通过 `%casscf` 块内 `rel` 子块的关键词 `MAGTemperatureMIN`、`MAGTemperatureMAX`、`MAGTemperatureNPoints`、`MAGFieldMIN`、`MAGFieldMAX` 和 `MAGNPoints` 指定磁通密度和温度取值（见 {ref}`sec:modelchemistries.mrci.soc.magnet`）。

* - `DCD_CASCIMode`
  - `false`
  -
  - 以 CASCI 模式执行相对论计算，即不加入动态相关修饰

* - `DCD_NatOrbs`
  - `false`
  -
  - 计算各态的自然轨道并写入磁盘

* - `DCD_Populations`
  - `false`
  -
  - 对 DCD-CAS(2) 各态进行布居分析

* - `DCD_EDIAG[0]`
  - `-2220.920028`
  -
  - 以 CASCI 模式运行 DCD-CAS(2) 时，此选项的用法与 `%mrci` 块中 `soc` 子块的 `EDiag` 关键词类似（见 {ref}`sec:modelchemistries.mrci.soc.zfs`）。能量应以原子单位输入。可用 `DCD_EDIAG[1]` 等继续添加能量。

:::
