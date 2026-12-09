```{index} DCD-CAS
```

(sec:modelchemistries.dcdcas2)=
# 动态相关修饰的完全活性空间

在 NEVPT2、CASPT2 等非简并多参考微扰理论（MRPT）方法中，波函数的零阶部分由先前的 CASSCF 计算确定。如果 CASSCF 给出的态中各电子组态的权重有偏差，固定零阶波函数就会带来问题。此时需要采用准简并或多态形式，例如 {ref}`sec:modelchemistries.nevpt2.qdnev` 节介绍的 QD-NEVPT2。这类方法的一个缺点是结果取决于纳入计算的态数。二阶动态相关修饰的完全活性空间方法（DCD-CAS(2)）是一种先微扰后对角化的后 CASSCF 多参考微扰方法，因此可以改变先前 CASSCF 计算得到的 CAS 波函数。{cite}`PathakLang2017DCDCAS` DCD-CAS(2) 提供了另一种非收缩方案，通过构建并对角化经修饰的 CASCI 矩阵，得到包含相关效应的能量，以及在动态相关作用下于 CASCI 空间中重新混合的零阶态。{cite}`PathakLang2017DCDCAS` 如果 CASSCF 已能给出良好的零阶波函数，DCD-CAS(2) 所得能量与 NEVPT2 的结果相近。

## 非相对论 DCD-CAS(2) 理论 

DCD-CAS(2) 方法的基础是求解如下形式的有效哈密顿量的本征值问题

$$H_{IJ}^{\text{DCD}, S} = \langle \Phi_I^{SS} | H | \Phi_J^{SS} \rangle - \sum_{K \in \text{FOIS} } \frac{\langle \Phi_I^{SS} | H | \tilde{\Phi}_K^{SS} \rangle \langle \tilde{\Phi}_K^{SS} | H | \Phi_J^{SS} \rangle }{E_K^S - E_0^S}$$

对每个总自旋 $S$ 分别求解。微扰态 $|\tilde{\Phi}_K^{SS}\rangle$ 的零阶能量 $E_K^S$ 通过在一阶相互作用空间（FOIS，即相对于 CASCI 空间的所有单激发和双激发构成的空间）中对角化 Dyall 哈密顿量得到。有效哈密顿量的形式是经动态相关效应修饰的 CASCI 哈密顿量，方法名称中的 DCD（动态相关修饰）即源于此。$E_0^S$ 取相应总自旋 $S$ 下的 CASSCF 基态能量。这一选择对激发态的适用性不如对基态好，因此激发能存在“基态偏差”。

对于电子由两个非活性轨道（$ij$）激发至两个虚轨道（$ab$）所产生的微扰函数，当以 CASCI 态为基表示 DCD 哈密顿算符时，采用以下替代表达式计算其贡献：

$$\langle \Psi_I^{SS} | H^\text{DCD}(ij \rightarrow ab) | \Psi_J^{SS} \rangle = - \delta_{IJ} E_\text{MP2}$$

$$E_\text{MP2} = \sum_{ijab} \frac{(ib|ja)^2 - (ib|ja)(ia|jb) + (ia|jb)^2}{\epsilon_a + \epsilon_b - \epsilon_i - \epsilon_j}$$

在这一形式中，$ij\rightarrow ab$ 类微扰态对激发能完全没有贡献，这与专用于能量差的组态相互作用方法所作的假设相同。因此，我们将其称为专用于能量差的 DCD-CAS(2) 方法。由于 $ij\rightarrow ab$ 类对动态相关能的贡献最大，这一处理也消除了大部分基态偏差。DCD-CAS(2) 计算默认采用这一选项。为消除其他微扰态类别引起的基态偏差，我们还对最终能量施加微扰校正。默认采用一阶校正，其形式为

$$\Delta E_I = - \Delta_I \sum_{K \in \text{FOIS} } \frac{\langle \tilde{\Psi}_I | H | \tilde{\Phi}_K\rangle \langle \tilde{\Phi}_K | H | \tilde{\Psi}_I \rangle }{(E_K - E_0)^2}$$

$$\Delta_I = \langle \tilde{\Psi}_I | H | \tilde{\Psi}_I \rangle - E_0$$

其中，$\Delta E_I$ 是对第 $I$ 个 DCD-CAS(2) 根 $|\tilde{\Psi}_I\rangle$ 的总能量校正。

## 自旋相关效应的处理

以上理论适用于非相对论或标量相对论哈密顿算符 $H$。若将其改为 $H+V$，其中 $V$ 包含可能与自旋有关的效应，如自旋–轨道耦合（SOC）和自旋–自旋耦合（SSC），则所得理论 {cite}`Lang2019` 在形式上类似于包含所有 CAS 根的准简并微扰理论（QDPT）。自旋相关 DCD-CAS(2) 有效哈密顿算符的形式为

$$\langle \Phi_I^{SM} | H^\text{DCD} | \Phi_J^{S'M'}\rangle = \delta_{SS'} \delta_{MM'} H_{IJ}^{\text{DCD},S,\text{corr} } + \langle \Phi_I^{SM} | V | \Phi_J^{S'M'} \rangle.$$

$$\mathbf{H}^{\text{DCD}, S, \text{corr} } = \mathbf{C}^\text{DCD} \mathbf{E} (\mathbf{C}^\text{DCD})^T.$$

为构建该哈密顿量，首先需解标量相对论 DCD-CAS(2) 问题，用经偏差校正的能量 $\mathbf{E}$ 和 DCD-CAS(2) 的 CI 系数 $\mathbf{C}^\text{DCD}$ 构建矩阵 $\mathbf{H}^{\text{DCD},S,\text{corr} }$，然后以组态态函数（CSF）$|\Phi_I^{SM}\rangle$ 为基，计算构成 V 的各算符的矩阵元。

零场分裂 D 张量采用有效哈密顿量法提取。具体做法是将相对论态投影到非相对论多重态上，结合相对论能量构建 des Cloizeaux 有效哈密顿量，再用模型哈密顿量对其进行拟合（见 {ref}`sec:modelchemistries.mrci.soc.zfs` 节和文献 {cite}`maurice2009`）。当自旋–轨道耦合强到无法将相对论态唯一归属于某个非相对论自旋多重态时，这种方法的适用性就会受到限制。

对于由态 $|\Phi\rangle, |\bar{\Phi}\rangle$ 构成的每个 Kramers 双重态，可通过比较以下自旋哈密顿量提取超精细耦合 A 矩阵和塞曼 g 矩阵

$$H_\text{Zeeman} = \mu_B \vec B \cdot g \cdot \vec S$$

$$H_\text{HFC} = \sum_A \vec I^A \cdot A^A \cdot \vec S$$

将上式与多电子 Zeeman 算符和超精细耦合（HFC）算符在该 Kramers 双重态基中的矩阵表示比较，得到 {cite}`Lang2019`

$$\begin{aligned}
  g_{k1} &= 2\Re \langle \bar{\Phi} | L_k + g_e S_k | \Phi \rangle \\
  g_{k2} &= 2\Im \langle \bar{\Phi} | L_k + g_e S_k | \Phi \rangle \\
  g_{k3} &= 2\langle \Phi | L_k + g_e S_k | \Phi \rangle\end{aligned}$$

$$\begin{aligned}
  A_{k1} &= -2\gamma_A \Re \langle \bar{\Phi} | B_k^\text{HFC}(\vec R_A) | \Phi \rangle \\
  A_{k2} &= -2\gamma_A \Im \langle \bar{\Phi} | B_k^\text{HFC}(\vec R_A) | \Phi \rangle \\
  A_{k3} &= -2\gamma_A \langle \Phi | B_k^\text{HFC}(\vec R_A) | \Phi \rangle\end{aligned}$$

其中，$B_k^\text{HFC}(\vec R_A)$ 是核 $A$ 处超精细磁场矢量的第 $k$ 个分量，$\gamma_A$ 为旋磁比。

## 简单示例

基本用法很简单，只需一个 `%casscf` 块和简单输入关键词 `!DCD-CAS(2) `。以下以 LiF 分子为例。它有两个单重态，可分别定性描述为离子态（Li$^+$ 和 F$^-$）和共价态（中性 Li 的 2s 轨道上有一个电子，中性 F 的 $2p_z$ 轨道上有一个空穴）。在平衡构型附近，基态为离子态，而在解离极限，基态为中性态。在两者之间的某一核间距处，绝热势能曲线发生避免交叉，两个态的性质在此迅速变化（该体系在 (QD)NEVPT2 水平上的势能曲线见 {numref}`fig:lifavoided`）。CASSCF 对中性态的描述优于离子态，导致离子态能量偏高，预测的避免交叉核间距偏小。因此，在实际发生避免交叉的区域，CASSCF 给出的是纯中性态或纯离子态。DCD-CAS(2) 允许各态在动态相关作用下于 CASCI 空间中重新混合，使离子态能量的降幅大于中性态。输入文件如下：

```{literalinclude} ../../orca_working_input/sample_dcdcas2.inp
:language: orca
```

由于标准初猜（`!PAtom`、`!PModel` 等）均无法给出正确的活性轨道（Li 的 2s 和 F 的 $2p_z$），我们从 casorbs.gbw 文件中读取这些轨道。我们还使用 `actorbs locorbs` 选项保留活性轨道的原子特征，以便根据中性和离子成分解释各态。以下是核间距为 5.5 Å 时，CASSCF 和 DCD-CAS(2) 所得 LiF 各态的组成。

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

可以清楚地看到，CASSCF 给出的是纯中性态（以组态 `11` 为主）或纯离子态（以组态 `02` 为主），而 DCD-CAS(2) 所得各态均含有中性和离子成分。计算表明，核间距 5.5 Å 处于避免交叉区域。注意，与 DCD-CAS(2) 的态组成一同输出的能量来自对 DCD-CAS(2) 修饰哈密顿量的对角化。对于激发态，这些能量存在我们所称的*基态偏差*（相关讨论见原始论文 {cite}`PathakLang2017DCDCAS`）。为解决这一问题，我们设计了微扰校正，通常采用一阶偏差校正。输出文件中也列出了校正后的能量，实际使用 DCD-CAS(2) 方法时应采用这些能量：

```orca
---------------------------------------------------------
 BIAS-CORRECTED (ORDER 1) STATE AND TRANSITION ENERGIES
=========================================================
 ROOT     Energy/a.u.    DE/a.u.     DE/eV     DE/cm**-1
=========================================================
   0:  -107.093214435   0.000000     0.000       0.0
   1:  -107.084988306   0.008226     0.224    1805.4
```

:::{Warning}
注意，DCD-CAS(2) 的计算成本大致与 CASCI 空间维数的三次方成正比。因此，当活性空间所含的 CSF 超过数百个时，计算成本就会非常高！
:::


## 关键词列表

以下关键词可与 DCD-CAS(2) 配合使用：

```orca
%casscf
  dcdcas true                # Do a DCD-CAS(2) calculation
  diffded true               # Use difference-dedicated DCD-CAS(2) for the 
                             # ij->ab class
  corrorder 1                # Maximum order for the perturbative bias correction
                             # (lower orders come for free)
  dcd_ritrafo false          # Use RI approximation for electron repulsion
                             # integrals

  dcd_soc false              # Relativistic DCD-CAS(2) with spin orbit coupling
  dcd_ssc false              # Relativistic DCD-CAS(2) with direct electronic
                             # spin-spin coupling
  dcd_domagfield 0           # Number of user-specified finite magnetic fields
  dcd_dtensor false          # Calculate an effective Hamiltonian D-tensor
  dcd_nmultd 1               # The number of nonrelativistic multiplets for which 
                             # the D-tensor is calculated
  dcd_gmatrix false          # Calculate an effective Kramers pair Zeeman g-matrix
  dcd_amatrix false          # Calculate an effective Kramers pair Hyperfine
                             # A-matrix
  dcd_kramerspairs 1         # The number of Kramers pairs for which g and/or A
                             # is calculated
  dcd_magnetization false    # Calculate the magnetization of the molecule in an
                             # external magnetic field

  dcd_cascimode false        # Run relativistic calculation in CASCI mode, i.e.
                             # without the dynamic correlation dressing
  dcd_natorbs false          # Calculate natural orbitals for each state and write
                             # them to disk
  dcd_populations false      # Perform population analysis on the DCD-CAS(2) states
end
```

SSC 计算目前仅支持 RI 积分，因此必须指定辅助基组。若请求 `dcd_magnetization`，可通过 `%casscf` 块中 `rel` 子块的关键词 `MAGTemperatureMIN`、`MAGTemperatureMAX`、`MAGTemperatureNPoints`、`MAGFieldMIN`、`MAGFieldMAX` 和 `MAGNpoints` 指定所用的磁通密度和温度（见 {ref}`sec:modelchemistries.mrci.soc.magnet` 节）。若将关键词 `dcd_domagfield` 设为非 0 值，可用由 x、y、z 分量组成的矩阵输入各磁场（单位为高斯），例如：

```orca
%casscf
  dcdcas true
  ...
  dcd_domagfield 2
  dcd_magneticfields[0] = 10000, 0, 0
  dcd_magneticfields[1] = 0, 10000, 0
end
```

此外，在 CASCI 模式下运行 DCD-CAS(2) 程序时，关键词 `DCD_EDIAG` 的作用类似于 `%mrci` 块中 `soc` 子块的关键词 `EDiag`（见 {ref}`sec:modelchemistries.mrci.soc.zfs` 节）。能量应以原子单位输入，例如：

```orca
%casscf
  ...
  dcdcas true
  dcd_cascimode true
  dcd_soc true
  DCD_EDIAG[0] -2220.920028
  DCD_EDIAG[1] -2220.834377
  DCD_EDIAG[2] -2220.835871
  DCD_EDIAG[3] -2220.810290
  DCD_EDIAG[4] -2220.812293
  DCD_EDIAG[5] -2220.756732
end
```
