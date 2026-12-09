(sec:structurereactivity.thermochemistry)=
# 热化学
```{index} 热化学, RRHO
```

频率计算自动给出的第二项结果是基于理想气体统计力学的热化学分析，可用于研究生成热、解离能等热化学性质。在低频区，谐振子近似不再适用。为此，程序默认采用 Grimme 的准刚性转子–谐振子（Quasi-RRHO）方法计算熵对自由能的贡献。{cite}`grimme2012chemeurj` 如需关闭 Quasi-RRHO，改用 RRHO，请设置：

```orca
%freq
  QuasiRRHO false
  CutOffFreq 35 # in cm-1
end
```

其中，`CutOffFreq` 控制低频截断阈值，低于该阈值的模式不计入热化学性质。启用 Quasi-RRHO 时，`CutOffFreq` 默认为 1 cm$^{-1}$，因为 Quasi-RRHO 对低频模式的处理比 RRHO 更合理。具体而言，振动频率趋近于零时，Quasi-RRHO 给出的熵贡献趋于常数，而 RRHO 的结果发散。

Quasi-RRHO 在谐振子与刚性转子的熵公式之间平滑插值，使高频振动表现为谐振动，低频振动则表现为具有相同频率的转动。转动与振动对熵的贡献各占一半时的频率称为 Quasi-RRHO 的参考频率 $\omega_0$，可通过 `%freq` 中的 `QRRHORefFreq` 设置（见 {ref}`sec:structurereactivity.frequencies`）。默认值（100 cm$^{-1}$）与 Quasi-RRHO 原始论文 {cite}`grimme2012chemeurj` 一致，其他文献也可能选用不同的值，例如 50 cm$^{-1}$。对于分子平均转动惯量 $B_{\rm{av}}$，ORCA 的实现与原文不同：原文取固定值 $10^{-44} \rm{kg}\cdot\rm{m}^2$，ORCA 则使用当前分子转动惯量的各向同性平均值。与对不同大小的分子统一采用同一转动惯量相比，这样处理在理论上更合理，但由此造成的 Gibbs 自由能差异很小，通常在 0.1 kcal/mol 以内。

转动熵按 Herzberg 给出的表达式 {cite}`Herzberg1945` 计算，其中的对称数由点群的阶确定。[^1] 这一近似效果良好，但有时也需要修改对称数或采用其他表达式 {cite}`Gilson2010`。为此，热化学输出中还列出了分子的转动常数（单位为 cm$^{-1}$）。

(sec:structurereactivity.thermochemistry.example.dissociation)=
## 示例：H$_2$O$_2$ 解离

下面以 H$_{2}$O$_{2}$ 分子中氧–氧键的解离能为例。先运行以下两个作业：

```orcainput
# Calculate a value for the O-O bond strength in H2O2
! B3LYP DEF2-TZVP OPT FREQ BOHRS

* xyz 0 1
 O          -1.396288    -0.075107     0.052125
 O           1.396289    -0.016261    -0.089970
 H          -1.775703     1.309756    -1.111179
 H           1.775687     0.140443     1.711854
*
```

```orcainput
# Now the OH radical job
! B3LYP DEF2-TZVP OPT FREQ BOHRS

* xyz 0 2
 O          -1.396288    -0.075107     0.052125
 H          -1.775703     1.309756    -1.111179
*
```

第一个作业完成频率计算后给出以下输出：

```orca
--------------------------
THERMOCHEMISTRY AT 298.15K
--------------------------

Temperature         ... 298.15 K
Pressure            ... 1.00 atm
Total Mass          ... 34.01 AMU

Throughout the following assumptions are being made:
  (1) The electronic state is orbitally nondegenerate
  (2) There are no thermally accessible electronically excited states
  (3) Hindered rotations indicated by low frequency modes are not
      treated as such but are treated as vibrations and this may
      cause some error
  (4) All equations used are the standard statistical mechanics
      equations for an ideal gas
  (5) All vibrations are strictly harmonic

freq.     370.67  E(vib)   ...       0.21 
freq.     947.27  E(vib)   ...       0.03 
freq.    1313.46  E(vib)   ...       0.01 
freq.    1440.24  E(vib)   ...       0.00 
freq.    3739.49  E(vib)   ...       0.00 
freq.    3739.86  E(vib)   ...       0.00 

------------
INNER ENERGY
------------

The inner energy is: U= E(el) + E(ZPE) + E(vib) + E(rot) + E(trans)
  E(el)   - is the total energy from the electronic structure calculation
            = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
  E(ZPE)  - the zero temperature vibrational energy from the frequency calculation
  E(vib)  - the finite temperature correction to E(ZPE) due to population
            of excited vibrational states
  E(rot)  - is the rotational thermal energy
  E(trans)- is the translational thermal energy

Summary of contributions to the inner energy U:
Electronic energy                ...   -151.55083691 Eh
Zero point energy                ...      0.02631509 Eh      16.51 kcal/mol
Thermal vibrational correction   ...      0.00040105 Eh       0.25 kcal/mol
Thermal rotational correction    ...      0.00141627 Eh       0.89 kcal/mol
Thermal translational correction ...      0.00141627 Eh       0.89 kcal/mol
-----------------------------------------------------------------------
Total thermal energy                   -151.52128823 Eh


Summary of corrections to the electronic energy:
(perhaps to be used in another calculation)
Total thermal correction                  0.00323359 Eh       2.03 kcal/mol
Non-thermal (ZPE) correction              0.02631509 Eh      16.51 kcal/mol
-----------------------------------------------------------------------
Total correction                          0.02954868 Eh      18.54 kcal/mol


--------
ENTHALPY
--------

The enthalpy is H = U + kB*T
                kB is Boltzmann's constant
Total free energy                 ...   -151.52129054 Eh
Thermal Enthalpy correction       ...      0.00094421 Eh       0.59 kcal/mol
-----------------------------------------------------------------------
Total Enthalpy                    ...   -151.52034633 Eh


Note: Rotational entropy computed according to Herzberg
Infrared and Raman Spectra, Chapter V,1, Van Nostrand Reinhold, 1945
Point Group:  C2, Symmetry Number:   2
Rotational constants in cm-1:    10.087644     0.882994     0.851333

Vibrational entropy computed according to the QRRHO of S. Grimme
Chem.Eur.J. 2012 18 9955


-------
ENTROPY
-------

The entropy contributions are T*S = T*(S(el)+S(vib)+S(rot)+S(trans))
     S(el)   - electronic entropy
     S(vib)  - vibrational entropy
     S(rot)  - rotational entropy
     S(trans)- translational entropy
The entropies will be listed as multiplied by the temperature to get
units of energy

Electronic entropy                ...      0.00000000 Eh      0.00 kcal/mol
Vibrational entropy               ...      0.00059250 Eh      0.37 kcal/mol
Rotational entropy                ...      0.00789993 Eh      4.96 kcal/mol
Translational entropy             ...      0.01734394 Eh     10.88 kcal/mol
-----------------------------------------------------------------------
Final entropy term                ...      0.02583637 Eh     16.21 kcal/mol

In case the symmetry of your molecule has not been determined correctly
or in case you have a reason to use a different symmetry number we print
out the resulting rotational entropy values for sn=1,12 :
 --------------------------------------------------------
|  sn= 1 | S(rot)=       0.00855439 Eh      5.37 kcal/mol|
|  sn= 2 | S(rot)=       0.00789993 Eh      4.96 kcal/mol|
|  sn= 3 | S(rot)=       0.00751710 Eh      4.72 kcal/mol|
|  sn= 4 | S(rot)=       0.00724548 Eh      4.55 kcal/mol|
|  sn= 5 | S(rot)=       0.00703479 Eh      4.41 kcal/mol|
|  sn= 6 | S(rot)=       0.00686265 Eh      4.31 kcal/mol|
|  sn= 7 | S(rot)=       0.00671710 Eh      4.22 kcal/mol|
|  sn= 8 | S(rot)=       0.00659102 Eh      4.14 kcal/mol|
|  sn= 9 | S(rot)=       0.00647981 Eh      4.07 kcal/mol|
|  sn=10 | S(rot)=       0.00638033 Eh      4.00 kcal/mol|
|  sn=11 | S(rot)=       0.00629034 Eh      3.95 kcal/mol|
|  sn=12 | S(rot)=       0.00620819 Eh      3.90 kcal/mol|
 --------------------------------------------------------


-------------------
GIBBS FREE ENERGY
-------------------

The Gibbs free energy is G = H - T*S

Total enthalpy                    ...   -151.52034633 Eh
Total entropy correction          ...     -0.02583637 Eh    -16.21 kcal/mol
-----------------------------------------------------------------------
Final Gibbs free energy         ...   -151.54618270 Eh

For completeness - the Gibbs free energy minus the electronic energy
G-E(el)                           ...      0.00465413 Eh      2.92 kcal/mol
```

OH 自由基作业的相应输出如下：

```orca
------------
INNER ENERGY
------------

The inner energy is: U= E(el) + E(ZPE) + E(vib) + E(rot) + E(trans)
 E(el)   - is the total energy from the electronic structure calculation
           = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
 E(ZPE)  - the zero temperature vibrational energy from the frequency calculation
 E(vib)  - the finite temperature correction to E(ZPE) due to population
           of excited vibrational states
 E(rot)  - is the rotational thermal energy
 E(trans)- is the translational thermal energy

Summary of contributions to the inner energy U:
Electronic energy                ...    -75.73492538 Eh
Zero point energy                ...      0.00837287 Eh       5.25 kcal/mol
Thermal vibrational correction   ...      0.00000000 Eh       0.00 kcal/mol
Thermal rotational correction    ...      0.00094418 Eh       0.59 kcal/mol
Thermal translational correction ...      0.00141627 Eh       0.89 kcal/mol
-----------------------------------------------------------------------
Total thermal energy                    -75.72419205 Eh


Summary of corrections to the electronic energy:
(perhaps to be used in another calculation)
Total thermal correction                  0.00236045 Eh       1.48 kcal/mol
Non-thermal (ZPE) correction              0.00837287 Eh       5.25 kcal/mol
-----------------------------------------------------------------------
Total correction                          0.01073332 Eh       6.74 kcal/mol


--------
ENTHALPY
--------

The enthalpy is H = U + kB*T
                kB is Boltzmann's constant
Total free energy                 ...    -75.72419205 Eh
Thermal Enthalpy correction       ...      0.00094421 Eh       0.59 kcal/mol
-----------------------------------------------------------------------
Total Enthalpy                    ...    -75.72324785 Eh


Note: Rotational entropy computed according to Herzberg
Infrared and Raman Spectra, Chapter V,1, Van Nostrand Reinhold, 1945
Point Group:  C2v, Symmetry Number:   1
Rotational constants in cm-1:     0.000000    18.628159    18.628159

Vibrational entropy computed according to the QRRHO of S. Grimme
Chem.Eur.J. 2012 18 9955


-------
ENTROPY
-------

The entropy contributions are T*S = T*(S(el)+S(vib)+S(rot)+S(trans))
     S(el)   - electronic entropy
     S(vib)  - vibrational entropy
     S(rot)  - rotational entropy
     S(trans)- translational entropy
The entropies will be listed as multiplied by the temperature to get
units of energy


Note: Rotational entropy computed according to Herzberg
Infrared and Raman Spectra, Chapter V,1, Van Nostrand Reinhold, 1945
Point Group:  C2v, Symmetry Number:   1
Rotational constants in cm-1:     0.000000    18.628159    18.628159

Vibrational entropy computed according to the QRRHO of S. Grimme
Chem.Eur.J. 2012 18 9955


-------
ENTROPY
-------

The entropy contributions are T*S = T*(S(el)+S(vib)+S(rot)+S(trans))
     S(el)   - electronic entropy
     S(vib)  - vibrational entropy
     S(rot)  - rotational entropy
     S(trans)- translational entropy
The entropies will be listed as multiplied by the temperature to get
units of energy

Electronic entropy                ...      0.00065446 Eh      0.41 kcal/mol
Vibrational entropy               ...      0.00000000 Eh      0.00 kcal/mol
Rotational entropy                ...      0.00321884 Eh      2.02 kcal/mol
Translational entropy             ...      0.01636225 Eh     10.27 kcal/mol
-----------------------------------------------------------------------
Final entropy term                ...      0.02023555 Eh     12.70 kcal/mol


-------------------
GIBBS FREE ENERGY
-------------------

The Gibbs free energy is G = H - T*S

Total enthalpy                    ...    -75.72324785 Eh
Total entropy correction          ...     -0.02023555 Eh    -12.70 kcal/mol
-----------------------------------------------------------------------
Final Gibbs free energy         ...    -75.74348340 Eh

For completeness - the Gibbs free energy minus the electronic energy
G-E(el)                           ...     -0.00855802 Eh     -5.37 kcal/mol
```

下面计算反应 $H_2O_2 \rightarrow 2 OH$ 的自由能变化。

各能量分项如下：

电子能：-151.46985 a.u. -(-151.55084) a.u. = 0.08099 a.u. (50.82 kcal/mol)

零点能：0.01675 a.u. - 0.02631 a.u. = -0.00956 a.u. (-6.00 kcal/mol)

热校正（平动/转动）：0.00472 a.u. - 0.00283 a.u. = 0.00189 a.u. (1.19 kcal/mol)

热焓校正：0.00189 a.u. - 0.00094 a.u. = 0.00095 a.u. (0.60 kcal/mol)

熵项：-0.04047 a.u. -(-0.02584) a.u. = -0.01463 a.u. (-9.18 kcal/mol)

最终的 $\Delta G$ 为 37.43 kcal/mol。

可见，零点能和熵项均对反应总自由能变化有显著贡献。反应产生了新的平动与转动自由度，因此熵项有利于解离。由于 O-O 键的零点振动能消失，零点能校正也有利于解离。热校正和焓校正均较小。

:::{tip}
- 向程序提供温度和压力列表，即可在多组自定义温度和压力下进行热化学计算：

```orca
%freq
  Temp 290, 295, 300         # in Kelvin
  Pressure 1.0, 2.0, 3.0     # in atm
end
```

- 已有 Hessian 矩阵时，可指定关键词 `PrintThermoChem` 和 Hessian 文件名，在多组自定义温度和压力下重新进行热化学分析：

```orca
! PrintThermoChem
%geom
  InHessName "FreqJob.hess" # default: job-basename.hess
end
%freq
  Temp 290, 295, 300         # in Kelvin
  Pressure 1.0, 2.0, 3.0     # in atm
end
```
:::

[^1]: 在温度足够高时，线性分子相应的配分函数为 $Q_{int} = \frac{kT}{\sigma h c B}$，非线性分子则为 $Q_{int} = \frac{1}{\sigma} \sqrt{\frac{\pi}{ABC}(\frac{kT}{hc})^3}$。A、B、C 为相应的转动常数，$\sigma$ 为对称数。如需选用其他对称数，可查阅 ORCA 输出的表格，其中列出了各对称数对应的转动熵贡献。Herzberg 给出的各点群对称数如下：C$_1$, C$_i$, C$_s$: 1; C$_2$, C$_{2v}$, C$_{2h}$: 2; C$_3$, C$_{3v}$, C$_{3h}$: 3; C$_4$, C$_{4v}$, C$_{4h}$: 4; C$_6$, C$_{6v}$, C$_{6h}$: 6; D$_2$, D$_{2d}$, D$_{2h}=$V$_h$: 4; D$_3$, D$_{3d}$, D$_{3h}$: 6; D$_4$, D$_{4d}$, D$_{4h}$: 8; D$_6$, D$_{6d}$, D$_{6h}$: 12; S$_6$: 3; C$_{\infty v}$: 1; D$_{\infty h}$: 2; T, T$_d$: 12; O$_h$: 24.


(sec:structurereactivity.thermochemistry.dboc)=
## 对角 Born-Oppenheimer 校正
```{index} 对角 Born-Oppenheimer 校正, DBOC
```

在高精度热化学计算所需的高阶能量校正中，有一项是对角 Born-Oppenheimer 校正（DBOC）。通过一阶微扰理论可导出其表达式：

$$
E_{DBOC} = \left\langle \Psi_{e}\left( \mathbf{r},\mathbf{R} \right)|{\widehat{T}}_{N}|\Psi_{e}\left( \mathbf{r},\mathbf{R} \right) \right\rangle
$$ (eqn:structurereactivity.thermochemistry.dboc.expression)

为求取 DBOC，需要计算轨道（以及密度）对核扰动的响应，这也是解析 Hessian 计算中开销最大的步骤。因此，最好在求常规热化学校正的同时计算 DBOC。ORCA 在 SCF 水平上实现了这一校正，例如闭壳层和自旋非限制性 Hartree-Fock 与 DFT 方法。

```orca
! DBOC
# or NoDBOC to turn it off (which is the default)
```

**相关文献**

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

HandyYamaguchiJCP1986
```

(sec:structurereactivity.thermochemistry.socc)=
## 总能量的自旋–轨道耦合校正

```{index} 总能量的自旋–轨道耦合校正
```

高精度热化学还需要估算自旋–轨道耦合（SOC）对总能量的影响。ORCA 的多数模块将 SOC 视为微扰，以估计其对分子性质和光谱的影响；而计算其对总能量的贡献则需要相对论双分量理论。ORCA 尚未实现这一理论，因此目前采用以下一阶 SOC 微扰校正。

SCF 能量为：

$$
E_{SCF} = E_{Nuc} + \frac{1}{2}Tr\left( \mathbf{P},\mathbf{H + F} \right)
$$ (eqn:structurereactivity.thermochemistry.socc.scf)

在双分量理论中，Fock 算符为：

$$
\overline{\mathbf{F}}\mathbf{=}\begin{pmatrix}
\mathbf{F}^{\alpha} & \mathbf{0} \\
\mathbf{0} & \mathbf{F}^{\beta}
\end{pmatrix}\mathbf{+}\begin{pmatrix}
{\frac{1}{2}\mathbf{T}}^{z} & {\frac{1}{2}\mathbf{T}}^{x}\mathbf{+}{\frac{i}{2}\mathbf{T}}^{y} \\
{\frac{1}{2}\mathbf{T}}^{x}\mathbf{-}{\frac{i}{2}\mathbf{T}}^{y} & \mathbf{-}{\frac{1}{2}\mathbf{T}}^{z}
\end{pmatrix}
$$ (eqn:structurereactivity.thermochemistry.socc.fock)

其中 $T^{x,y,z}$ 为 SOC 矩阵的三个分量。

随后求解本征值问题：

$$
\overline{\mathbf{F}}\overline{\mathbf{C}}\mathbf{=}\overline{\bm{\varepsilon}}\overline{\mathbf{SC}}
$$ (eqn:structurereactivity.thermochemistry.socc.eigenvalue)

其中双分量重叠矩阵为

$$
\overline{\mathbf{S}}\mathbf{=}\begin{pmatrix}
\mathbf{S} & \mathbf{0} \\
\mathbf{0} & \mathbf{S}
\end{pmatrix}
$$ (eqn:structurereactivity.thermochemistry.socc.overlap)

由本征向量计算双分量密度矩阵：

$$
\overline{\mathbf{P}} = {\breve{\mathbf{C}}}^{\mathbf{*}}{\breve{\mathbf{C}}}^{T}
$$ (eqn:structurereactivity.thermochemistry.socc.density)

其中 $\breve{C}$ 是 $\overline{C}$ 中对应于占据轨道的部分。由此得到近似的双分量能量：

$$
E_{2C} = E_{Nuc} + \frac{1}{2}Tr\left( \overline{\mathbf{P}},\overline{\mathbf{H}}\mathbf{+}\overline{\mathbf{F}} \right)
$$ (eqn:structurereactivity.thermochemistry.socc.energy2c)

因此 SOC 校正即为：

$$
{\Delta}_{SOC} = E_{2C} - E_{SCF}
$$ (eqn:structurereactivity.thermochemistry.socc.delta)

$$
= \frac{1}{2}Tr\left( \overline{\mathbf{P}},\overline{\mathbf{H}}\mathbf{+}\overline{\mathbf{F}} \right) - \frac{1}{2}Tr\left( \mathbf{P},\mathbf{H + F} \right)
$$ (eqn:structurereactivity.thermochemistry.socc.delta.expanded)

上述处理忽略了 SOC 引起的轨道弛豫。这一近似较为粗略，因此在实际应用中，需对此项作一定的经验缩放才能达到较高精度。

**相关文献**

- Kayal, R.; Neese, F. **2025**，准备中。

(sec:structurereactivity.thermochemistry.heat)=
## 高精度热化学：HEAT 方案

```{index} HEAT 方案
```

HEAT（高精度外推从头算热化学，High accuracy Extrapolated Ab initio Thermochemistry）方案由 Gauss、Stanton、Kallay 及其合作者建立，旨在系统地将所得总能量与最精确实验能量之间的偏差控制在 1 kJ/mol 以内。

原始 HEAT 公式包含八项：

$$
E_{HEAT} = E_{HF}^{\infty} + {\Delta}E_{CCSD(T)}^{\infty} +{\Delta}E_{CCSDT} + {\Delta}E_{CCSDTQ} + {\Delta}E_{rel} + {\Delta}E_{ZPE} + {\Delta}E_{DBOC} + {\Delta}E_{SOC}
$$ (eqn:structurereactivity.thermochemistry.heat.formula)

各项贡献如下：

:::{tabularcolumns} \Y{0.18}\Y{0.42}\Y{0.40}
:::
(tab:structurereactivity.thermochemistry.heat.terms)=
:::{flat-table} HEAT 原始方案中的各项及其在 ORCA 中的实现
:header-rows: 1
:class: footnotesize

* - 分项
  - 原始定义
  - ORCA 中的实现

* - 几何结构
  - 在 CCSD(T)/cc-pVQZ 水平上优化
  - 与原始定义相同

* - $E_{HF}^{\infty}$
  - 使用 aug-cc-pCVXZ（X=T,Q,5）基组及公式 $E_{HF}^{X} = E_{HF}^{\infty} + a\exp( - bX)$，将 Hartree-Fock 能量外推至完备基组极限。由这三个能量确定 $E_{HF}^{\infty}$、$a$ 和 $b$。
  - 与原始定义相同

* - ${\Delta}E_{CCSD(T)}^{\infty}$
  - 使用 aug-cc-pCVXZ（X=Q,5）基组及公式 $E_{CCSD(T)}^{X} = E_{CCSD(T)}^{\infty} + aX^{- 3}$，将 CCSD(T) 能量外推至完备基组极限。
  - 与原始定义相同

* - ${\Delta}E_{CCSDT}$
  - 补偿 CCSD(T) 与 CCSDT 的差异。对冻结核 CCSDT 和 CCSD(T) 能量分别作两点外推，再取差值：${\Delta}E_{CCSDT} = E_{CCSDT}^{TQ}(FC) - E_{CCSD(T)}^{TQ}(FC)$。
  - 与原始定义相同

* - ${\Delta}E_{CCSDTQ}$
  - 使用 cc-pVDZ 基组补偿 CCSDT 与 CCSDTQ 的差异。${\Delta}E_{CCSDTQ} = E_{CCSDTQ}^{DZ}(FC) - E_{CCSDT}^{DZ}(FC)$。
  - 与原始定义相同

* - ${\Delta}E_{rel}$
  - 标量相对论效应。利用 CCSD(T)/aug-cc-pCVTZ-DK 密度求 Darwin 项与质量–速度项哈密顿量的期望值。
  - 取采用 aug-cc-pCVTZ 基组的 CCSD(T) 能量与采用 aug-cc-pCVTZ-DK 基组及 DKH 哈密顿量的 CCSD(T) 能量之差进行估算。

* - ${\Delta}E_{ZPE}$
  - 利用在 CCSD(T)/cc-pVQZ 水平上计算的非谐力场求零点能。${\Delta}E_{ZPE} = \frac{1}{2}\sum_{i}^{}\omega_{i} + \frac{1}{4}\sum_{i \leq j}^{}x_{ij}$，其中 $\omega$ 和 $x$ 分别为谐性力常数和三次力常数。
  - 对线性分子和对称陀螺分子，在 CCSD(T)/cc-pVQZ 水平采用谐振近似并引入缩放因子；其余分子使用 VPT2 模块。

* - ${\Delta}E_{DBOC}$
  - 在 SCF 水平计算的对角 Born-Oppenheimer 校正。
  - 与原始定义相同

* - ${\Delta}E_{SOC}$
  - 自旋–轨道耦合校正。采用全价空间 CASSCF，结合单、双激发 CI 和自旋–轨道有效芯势。
  - 采用 {ref}`sec:structurereactivity.thermochemistry.socc` 所述的 SCF 水平一阶校正并作经验缩放。

:::

因此，ORCA 的实现大体遵循原始方案，仅对其中尚不能直接计算的能量分项作了少量调整。HEAT 方案通过 ORCA 随附的 [Compound](sec:workflowsautomation.compound) 脚本 `HEAT.cmp` 执行。

**相关文献**

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

HEAT2004
```

- Kayal, R.; Neese, F. **2025**，准备中。

(sec:structurereactivity.thermochemistry.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.34}\Y{0.66}
:::
(tab:structurereactivity.thermochemistry.keywords.simple)=
:::{flat-table} 本章热化学选项的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `DBOC`
  - 启用对角 Born-Oppenheimer 校正计算

* - `NoDBOC`
  - 关闭对角 Born-Oppenheimer 校正

* - `PrintThermoChem`
  - 由已有的 Hessian 矩阵输出热化学信息

:::

:::{tabularcolumns} \Y{0.28}\Y{0.22}\Y{0.50}
:::
(tab:structurereactivity.thermochemistry.keywords.block)=
:::{flat-table} 本章热化学选项的输入块关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `QuasiRRHO`
  - `true`/`false`
  - 在 `%freq` 中启用或关闭 Quasi-RRHO 处理

* - `CutOffFreq`
  - `<real>`
  - 截断频率，单位为 cm$^{-1}$；低于此值的模式不计入热化学分析

* - `QRRHORefFreq`
  - `<real>`
  - `%freq` 中 Quasi-RRHO 插值所用的参考频率

* - `Temp`
  - `<T1, T2, ...>`
  - 热化学计算的温度列表，单位为 K

* - `Pressure`
  - `<P1, P2, ...>`
  - 热化学计算的压力列表，单位为 atm

* - `InHessName`
  - `"filename.hess"`
  - 在 `%geom` 中指定的、重新进行热化学分析时使用的 Hessian 文件名

* - `PrintHerzbergTable`
  - `true`/`false`
  - 输出 Herzberg 定义的各对称数对应的转动熵校正表，以便在 ORCA 未能正确识别对称性时修正转动熵贡献
:::
