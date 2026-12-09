```{index} EPR
```

(sec:spectroscopyproperties.epr)=
# 电子顺磁共振（EPR）参数

电子顺磁共振探测电子基态的磁子能级。在 `%eprnmr` 输入块中，可以请求计算如下形式的自旋哈密顿量的参数：

$$H_S = \beta_e \mathbf{B}\mathbf{g}\mathbf{S} + \sum_N\mathbf{S}\mathbf{A}_N\mathbf{I}_N
      + \mathbf{S}\mathbf{D}\mathbf{S}
$$ (eq:epr_SH)

这些性质通过解析导数或响应理论方法求得。基于耦合簇（CC）的解析响应方法见 {ref}`sec:modelchemistries.autoci.autociresp`。采用准简并微扰理论计算自旋哈密顿量参数的方法见 {ref}`sec:spectroscopyproperties.qdpt_magnetic_properties`。eprnmr 模块的完整关键词列表见 {ref}`sec:spectroscopyproperties.properties.eprnmr`。EPR 张量的笛卡尔指标约定见 {ref}`sec:spectroscopyproperties.properties.eprnmrconv`。

(sec:spectroscopyproperties.epr.g)=
## g 张量
```{index} g 张量
```

g 张量决定 EPR 谱中信号的位置，可以作为能量的二阶导数求得。ORCA 已在以下理论水平实现这一计算：SCF 方法（HF 和 DFT）、CASSCF、全电子 MP2（或 RI-MP2）、双杂化 DFT，以及 AUTOCI 耦合簇方法（CC2、CCSD、CCSD(T) 和 CC3）。

### 理论

g 张量包含四项贡献，均可用 ORCA 求得：

$$
\mathbf{g} = g_e\mathbf{1} + \mathbf{g}^{\text{RMC} }
              +\mathbf{g}^{\text{DSO} } + \mathbf{g}^{\text{PSO}}.
$$ (eq:g_contrib)

各项贡献如下：

- **自旋 Zeeman** 贡献为各向同性，由一个常数，即自由电子 g 值 $g_{e} = 2.002319\dots$ 表征：

  $$
  g_{\mu \nu }^{{ \text{SZ} } } =\delta_{\mu \nu } g_{e}
  $$ (eqn:249)

  因此，这一项无需计算。其余各项使 g 值偏离自由电子值，该偏差有时称为 g 位移。

- 一阶**相对论质量校正**通常是一个较小的标量相对论校正项，可以用自旋密度求相应的期望值：

  $$\mathbf{g}^{ \text{RMC} } =-\frac{\alpha^{2} g_e}{2S}\sum\limits_{k,l}
  {P_{kl}^{\alpha -\beta } \left\langle { \phi_{k} \left|{ \hat{{T} }}
  \right|\phi_{l} } \right\rangle}.
  $$ (eqn:250)

- **抗磁自旋–轨道**项（也称规范校正）是另一项通常较小的一阶校正：

  $$g_{\mu \nu }^{ \text{DSO} } =\frac{\alpha^2 g_e}{4S}\sum\limits_{k,l}
  {P_{kl}^{\alpha -\beta } \left\langle { \phi_{k} \left|{ \sum\limits_A { \xi
  \left({ r_{A} } \right)\left[{ \mathrm{\mathbf{r} }_{A} \mathrm{\mathbf{r} }_{O} -\mathrm{\mathbf{r} }_{A,\mu } \mathrm{\mathbf{r} }_{O,\nu } } \right]} } \right|\phi_{l} }
  \right\rangle}.
  $$ (eqn:251)

- 二阶**轨道 Zeeman/自旋–轨道耦合（SOC）**贡献通常是分子 g 值偏离自由电子值的主要来源：

  $$g_{\mu \nu }^{ \text{PSO} } = - \frac{g_e}{2S}\sum\limits_{k,l} { \frac{\partial
  P_{kl}^{\alpha -\beta } }{\partial B_{\mu } }\left\langle { \phi_{k} \left|{h_{\nu }^{\text{SOC} } } \right|\phi_{l} } \right\rangle}.
  $$ (eqn:252)
  
  计算此项需要求解响应方程以获得受微扰的自旋密度。ORCA 针对磁场微扰求解，具体做法取决于理论水平。在 SCF 水平求解耦合微扰 SCF 方程（见 {ref}`sec:essentials.cpscf`），在 CASSCF 水平则求解 CP-CASSCF 方程（见 {ref}`sec:spectroscopyproperties.casscfresp`）。

在耦合簇水平，受微扰的密度由相应的 CC 响应方程求得。式 {eq}`eqn:252` 描述的是与有效单电子 SOC 算符的缩并。显式处理双电子 SOC 时，还需要将双电子 SOC 积分与双粒子密度响应缩并；仅凭单粒子表达式无法表示这一贡献。

上述各式中，$S$ 为总自旋，$\alpha$ 为精细结构常数，$P^{\alpha -\beta }$ 为自旋密度矩阵，$\phi$ 表示基函数，$\hat{T}$ 为动能算符，$\xi \left({ r_{A} } \right)$ 为近似径向算符，$h^{\text{SOC} }$ 为有效单电子自旋–轨道算符的空间部分，$B_{\mu }$ 为磁场的一个分量。

### 基本用法

下面以一个简单的 g 张量计算为例：

```orcainput
! BP86 Def2-SVP TightSCF g-tensor SOMF(1X)
* int 1 2
   O  0  0  0  0      0  0
   H  1  0  0  1.1056 0  0
   H  1  2  0  1.1056 109.62 0
*
```

最简单的做法是像上例那样在简单输入行中请求计算 g 张量，也可以在 `%eprnmr` 块中指定 `gtensor true`。显式给出 `SOMF(1X)` 关键词，表示对自旋–轨道平均场（SOMF）算符的交换项采用单中心近似。这里保留该关键词是为了明确示例输出所用的算符；常规 g 张量计算**无需**指定它。

若未指定 SOC 算符，SOMF 积分采用与构建 SCF Fock 矩阵相应的近似。因此，`RIJK`、`RIJCOSX` 和 `RIJONX` 分别选用 `RIJK-SOMF`、`RIJCOSX-SOMF` 和 `RIJONX-SOMF`。这些近似同时处理 SOMF 中的类库仑项和类交换项，而 `SOMF(1X)` 将类交换部分限制为单中心积分。可以显式指定 SOC 关键词，或在 `%rel` 中设置 `SOCFlags`，以覆盖自动选择，见 {ref}`sec:spectroscopyproperties.soc`。

输出如下，其中列出了 g 张量的各项贡献，包括相对论质量校正、抗磁自旋–轨道项（即规范校正）和顺磁自旋–轨道项（即 OZ/SOC），并给出各向同性 g 值及总张量的取向。

```orca
-------------------
ELECTRONIC G-MATRIX
-------------------

The g-matrix:
              2.0104321   -0.0031354   -0.0000000
             -0.0031354    2.0081968   -0.0000000
             -0.0000000   -0.0000000    2.0021275

Breakdown of the contributions
 gel          2.0023193    2.0023193    2.0023193
 gRMC        -0.0003174   -0.0003174   -0.0003174
 gDSO(tot)    0.0000808    0.0001539    0.0001515
 gPSO(tot)    0.0000449    0.0038301    0.0104898
             ----------   ----------   ----------
 g(tot)       2.0021275    2.0059858    2.0126431 iso=  2.0069188
 Delta-g     -0.0001917    0.0036665    0.0103238 iso=  0.0045995

 Orientation:
  X           0.0000000    0.5762906   -0.8172448
  Y           0.0000000    0.8172448    0.5762906
  Z           1.0000000   -0.0000000    0.0000000
```

在 SCF 水平计算 g 张量时，对基组大小的要求不高。能够给出可靠 SCF 结果的基组（至少为带极化函数的价层双 ζ 基组），通常也能给出可靠的 g 张量。对于许多分子，Hartree-Fock 近似能给出合理预测，但在某些情形下会完全失效。DFT 更稳健，失效的分子少得多。在各类密度泛函中，杂化泛函似乎最准确。

:::{note}
默认根据 SCF 的积分近似选择 SOMF 的积分近似。其中可用的选项有 `RIJK-SOMF`、`RIJCOSX-SOMF` 和 `RIJONX-SOMF`，也可以显式覆盖默认选择。可用的 SOMF 算符及其对辅助基组的要求见 {ref}`sec:spectroscopyproperties.soc`。
:::

(sec:spectroscopyproperties.epr.gaugeorigin)=
### 规范原点的处理

精确的 g 张量与磁场的规范原点无关。在采用公共规范原点的近似计算中，结果可能人为地依赖于原点位置，尤其是在轨道基组较小时。使用含规范因子的原子轨道（GIAO）可以消除磁响应对任意选定原点的依赖。

**g 张量计算默认以自旋密度中心为规范原点**（`Ori CenterOfSpinDens`）。对于局域化的自旋密度，选择这一公共原点通常是合理的，但并不具有严格的规范无关性。也可用 `Ori GIAO` 显式选择 GIAO。此处的默认设置适用于 g 张量；NMR 屏蔽有其自身的默认设置。

SCF、RI-MP2 以及 AUTOCI 的 CC2、CCSD、CCSD(T) 和 CC3 计算均可使用 GIAO，但须满足下文所述的 SOC 算符限制。CASSCF 线性响应目前尚不支持 GIAO，必须采用公共规范原点。


| EPR g 张量的计算方法 | GIAO | CGO |
|--------------------------------------------------------|-------|-------|
| [SCF](sec:essentials.cpscf)                     |&check;|&check;|
| [RI-MP2](sec:modelchemistries.mp2.rimp2.response)              |&check;|&check;|
| [CASSCF](sec:spectroscopyproperties.casscfresp)        |       |&check;|
| [CC2, CCSD, CCSD(T), CC3](sec:modelchemistries.autoci.autociresp)|&check;|&check;|

对于 AUTOCI，表中标为支持 GIAO 的情形采用有效单电子 SOC 处理。显式双电子 SOC（`%autoci SOC2 true`）仅支持公共规范原点。下文推荐的 CC g 张量计算方案也采用公共规范原点，并使用 SOMF。

选用 GIAO 形式时，默认解析计算 GIAO 单电子积分，而双电子 GIAO 积分通常采用与 SCF 相同的近似。`%eprnmr` 块中 `giao_1el` 和 `giao_2el` 的可用选项见 {ref}`sec:spectroscopyproperties.properties.eprnmr`。
在 SCF 水平计算 g 张量时，CP-SCF 响应方程也可使用经 RI 变换的分子轨道积分，用 `RITrafo(CPSCF)` 或 `RI4IndexMO(CPSCF)` 选择，详见 {ref}`sec:essentials.cpscf.ritrafo`。这些开关控制响应方程中的积分表示方式，与 GIAO 积分所用的近似分别设置。
就计算时间而言，对于苯基自由基（41 个电子）等小体系，SCF 过程和 GIAO 双电子积分都适合采用 `rijk` 近似。对于叶绿素自由基（473 个电子）等较大体系，`rijcosx` 近似可大幅缩短计算时间。标准网格设置（`DefGrid2`）在许多情况下已足够，但要求特别高的计算可能需要 `DefGrid3`。注意，目前的 CC-NMR/EPR 实现要求完全解析地计算 `giao_1el` 和 `giao_2el`；请求 CC-NMR/EPR 计算时，默认即采用这种方式。

若在分子中选择物理上合适的位置作为公共规范原点，通常可得到合理的 g 张量。默认原点为自旋密度中心，也可在 `%eprnmr` 中用 `Ori` 指定其他公共原点。如果 g 位移很小（约几百 ppm），或自旋密度在空间中分布较广，建议检查结果对公共原点位置的依赖性，或与 GIAO 计算结果比较。例如：

```orcainput
! PBE0 def2-TZVP RIJK def2/JK TightSCF g-tensor

%eprnmr
  Ori GIAO             # Explicitly request a GIAO g-tensor
end

* xyzfile 0 2 radical.xyz
```

在此例中，除非显式指定其他 SOC 算符，否则 RIJK 型 SCF 近似还会自动选用 `RIJK-SOMF`。

(sec:spectroscopyproperties.epr.g.autoci)=
### 用耦合簇方法计算 g 张量

推荐采用以 UHF 为参考的轨道不弛豫 CCSD 方法，以自旋密度中心为公共规范原点，并使用 SOMF 算符。以下输入显式指定了这些选项：

```orcainput
! AUTOCI-CCSD UHF aug-cc-pVTZ TightSCF

%autoci
  Density Unrelaxed
end
%rel
  SOCType 3
  SOCFlags 1,4,4,0
end
%eprnmr
  GTensor true
  Ori CenterOfSpinDens
end

* xyz 0 2
  C  0.000000 0.000000 0.000000
  N  0.000000 0.000000 1.170000
*
```

`Density Unrelaxed` 在相关响应计算中固定参考轨道，但仍需求解振幅和乘子的响应方程。`Ori CenterOfSpinDens` 选择公共规范原点，不启用 GIAO。

除有效核电荷、SOMF(1X) 和 SOMF 近似外，AUTOCI 还可求取显式单电子和双电子 Breit–Pauli SOC 贡献。用以下输入请求显式双电子处理：

```orca
%autoci
  SOC2 true
end
```

该选项要求采用公共规范原点，不能与 `Ori GIAO` 同用。`%eprnmr do_giao_soc2el` 则控制 SOMF 算符对 GIAO 项的双电子贡献。上文推荐的 SOMF 计算不启用 `SOC2 true`。

g 张量包含相对论质量校正、规范校正及轨道 Zeeman/SOC 响应。对于难以收敛的 UHF 响应计算，可以在 `%autoci` 中设置 `RespSolver GMRES` 代替默认的 Pople 求解器。该选项控制 CC 响应方程的求解器，与 `%eprnmr` 中选择的 CPSCF 求解器相互独立。

```{index} g 张量关键词
```
### 关键词

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.3}\Y{0.4}
:::
(tab:spectroscopyproperties.epr.g.keywords.block)=
:::{flat-table} `%eprnmr` 块中与 g 张量计算有关的输入关键词。更多 GIAO 选项见 {ref}`sec:spectroscopyproperties.properties.eprnmr`。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词
  - 选项
  - 说明
* - `gtensor`
  - `true/false`
  - 计算 g 张量。
* - `gtensor_1el2el`
  - `true/false`
  - 输出 g 张量的单电子和双电子贡献。
* - `ori`
  - `GIAO`
  - 使用 GIAO 形式（计算 g 张量时须显式指定）。
* - 
  - `CenterOfElCharge`
  - 以电子电荷中心为公共规范原点。
* - 
  - `CenterOfNucCharge`
  - 以核电荷中心为公共规范原点。
* -
  - `CenterOfSpinDens`
  - 以自旋密度中心为公共规范原点（**g 张量的默认设置**）。
* - 
  - `CenterOfMass`
  - 以质心为公共规范原点。
* - 
  - `N`
  - 以原子 `N` 为公共规范原点。
* - 
  - `x, y, z`
  - 以位置 `x, y, z` 为公共规范原点（单位与输入坐标相同，默认为埃）。
* - `do_giao_soc2el`
  - `true/false`
  - 是否计入 SOMF 算符对 GIAO 项的双电子贡献（通常贡献小而计算开销大，默认关闭）。
:::

:::{raw} latex
\endgroup
:::

(sec:spectroscopyproperties.epr.hyperfine)=
## 超精细耦合
```{index} 超精细耦合
```


超精细耦合表征电子自旋与分子中某个原子核自旋之间的相互作用。在典型 EPR 谱中，这种相互作用导致信号分裂。

(sec:spectroscopyproperties.epr.hyperfine.contrib)=
### 理论
超精细耦合包含四项贡献，均可用 ORCA 求得：

$$
\mathbf{A}_N = a_{iso}\mathbf{1} + \mathbf{A}^{\text{dip} }
              +\mathbf{A}^{\text{orb} } + \mathbf{A}^{\text{GC}}.
$$ (eqn:spectroscopyproperties.epr.hyperfine.contrib.acontributions)

各项贡献如下：

- 各向同性的 **Fermi 接触项**源于所考察原子核处的非零自旋密度。对于核 $N$，该项按下式计算：

  $$a_{\text{iso} } \left( N \right)=\left( \frac{4}{3}\pi
  \left\langle { S_{z} } \right\rangle^{-1} \right)g_{e} g_{N} \beta_{e}
  \beta_{N} \rho \left({ \vec{{R} }_{N} } \right)$$ (eqn:spectroscopyproperties.epr.hyperfine.contrib.aiso)

  其中，$\left\langle { S_{z} } \right\rangle$ 是总自旋 z 分量的期望值，$g_{e}$ 和 $g_{N}$ 分别为电子和原子核的 g 因子，$\beta_{e}$ 和 $\beta_{N}$ 分别为电子磁子和核磁子。$\rho \left({ \vec{{R} }_{N} } \right)$ 是核处的自旋密度。常用的比例因子为 $P_{N} = \alpha^2 g_{e}
  g_{N} \beta_{e} \beta_{N}$，在 ORCA 中其单位为 MHz bohr$^{3}$。

- **自旋偶极项**源于磁性核与电子磁矩之间通过空间发生的偶极–偶极相互作用。它同样可通过自旋密度计算期望值：

  $$A_{\mu \nu}^{\text{dip} } \left( N \right) =
  P_N \sum\limits_{kl} \rho_{kl}
  \left\langle\phi_k \left| r_N^{-5} \left(3\vec{r}_{N \mu}\vec{r}_{N \nu}
  -\delta_{\mu \nu}r_N^2 \right)\right|\phi_l \right\rangle
  $$ (eqn:spectroscopyproperties.epr.hyperfine.contrib.adip)

  其中，$\mathrm{\mathbf{\rho } }$ 为自旋密度矩阵，$\vec{{r} }_{N}$ 为从所考察的原子核指向电子的矢量，其模为 $r_{N}$（$\left\{\phi \right\}$ 为基函数集合）。

- 二阶**自旋–轨道贡献**源于自旋–轨道耦合算符与核自旋–电子轨道耦合算符的交叉项。计算该项需求解耦合微扰方程，因此开销较大。可采用 SCF、CASSCF、MP2 或 CC 响应方法求解。对于有效单电子 SOC 算符，该项可写为：

  $$A_{\mu \nu }^{\text{orb} } \left( N \right)=-\frac{1}{2S}P_{N} \sum\limits_{kl}
  {\frac{\partial \rho_{kl} }{\partial I_{\nu } }\left\langle { \phi_{k}
  \left|{ h_{\mu }^{\text{SOC} } } \right|\phi_{l} } \right\rangle}
  $$ (eqn:spectroscopyproperties.epr.hyperfine.contrib.aorb)

  在 (CAS)SCF 水平上，通过求解相对于核自旋–电子轨道耦合（NOC）微扰的耦合微扰 SCF 方程，求得自旋密度的导数。该微扰的算符为

  $$h_{\nu }^{\text{NOC} } \left( N \right)=\sum\limits_i { r_{iA}^{-3} l_{i,\nu
  }^{\left( N \right)} }
  $$ (eqn:spectroscopyproperties.epr.hyperfine.contrib.hnoc)

  其中对电子求和，$N$ 为所考察的原子核。

  自 ORCA 7 起，SCF 方法还可用所谓的“$S^{(0)}$”微扰（输出中记作 `SOC0`）计算该项。此方法只需计算波函数对三个全局微扰的响应，即可高效求得所有指定核的自旋–轨道贡献，而上述常规 `NucOrb` 处理需要 $3N$ 个微扰。具体做法是计算对三重态 SOC 算符的响应，并将其 $m_l = 0$ 分量与 NOC 算符缩并：

  $$A_{\mu \nu }^{\text{orb} } \left( N \right)=-\frac{1}{2S}P_{N} \sum\limits_{kl}
  {\frac{\partial \rho_{kl} }{\partial S^{(0)}_{\nu } }\left\langle { \phi_{k}
  \left|{ h_{\mu }^{\text{NOC} } } \right|\phi_{l} } \right\rangle}
  $$ (eqn:spectroscopyproperties.epr.hyperfine.contrib.aorbs0)

  这是 SCF 的默认处理方式，也可显式请求常规方法。


- **规范校正贡献**（有时也称抗磁贡献）通常很小，但对于获得严格规范不变的结果不可或缺。我们近期的研究表明，在核自旋与电子自旋相距很远的极限下，规范校正可能起关键作用。这与 NMR 赝接触化学位移（PCS）有关。{cite}`LangPCS`

:::{note}
对于较重的核，二阶超精细耦合（HFC）可能相当显著；对于过渡金属配合物，宜将其计入。可用的自旋–轨道耦合算符处理方法见 {ref}`sec:spectroscopyproperties.soc`。
:::

(sec:spectroscopyproperties.epr.hyperfine.autoci)=
### 用耦合簇方法计算超精细耦合

对于以 UHF 为参考的 CC2、CCSD、CCSD(T)、CC3 和 CCSDT，AUTOCI 可由自旋密度求得 Fermi 接触和自旋偶极贡献。在 CC2、CCSD、CCSD(T) 和 CC3 水平还可求得自旋–轨道贡献。这三项分别通过 `aiso`、`adip` 和 `aorb` 选择。前两项为一阶性质，`aorb` 则需要进行响应计算。

以下示例采用轨道弛豫的 CCSD 方法计算这三项贡献：

```orcainput
! AUTOCI-CCSD UHF aug-cc-pVTZ TightSCF

%autoci
  Density Relaxed
end
%rel
  SOCType 3
  SOCFlags 1,4,4,0
end
%eprnmr
  Nuclei = all C { aiso, adip, aorb }
  Nuclei = all N { aiso, adip, aorb }
end

* xyz 0 2
  C  0.000000 0.000000 0.000000
  N  0.000000 0.000000 1.170000
*
```

### 基本用法
可以在 `%eprnmr` 输入块中请求超精细耦合和四极耦合。由于可能需要同时指定多个感兴趣的核，输入方式也相应较为细致。

下面以 CN 自由基为例，说明如何计算超精细耦合张量和电场梯度张量：

```orcainput
! PBE0 def2-MSVP TightSCF
* int 0 2
   C  0  0  0  0     0  0
   N  1  0  0  1.170 0  0
*
%eprnmr  Nuclei = all C { aiso, adip }
         Nuclei = 2 { aiso, adip, fgrad }
         end
```

本例计算所有碳原子以及第 2 个原子（此处为氮）的超精细耦合张量，并另外计算氮核处的电场梯度。

:::{Note}
-   原子编号从 1 开始。

-   注意：同一行中指定的所有原子核都会被赋予相同的同位素质量！如果要指定不同种类的核（例如 C 和 H），每种核必须另起一行。

-   `Nuclei` 语句必须放在原子坐标定义*之后*，否则程序无法确定“`all`”指哪些原子核。
:::

输出如下，其中详细列出了超精细耦合的各项贡献，以及张量的取向、本征值和各向同性部分。如果请求了四极耦合，还会列出四极耦合张量。

```orca
-----------------------------------------
ELECTRIC AND MAGNETIC HYPERFINE STRUCTURE
-----------------------------------------

 -----------------------------------------------------------
 Nucleus   0C : A:ISTP=   13 I=  0.5 P=134.1903 MHz.au**3
                Q:ISTP=   13 I=  0.5 Q=  0.0000 barn
 -----------------------------------------------------------
 Raw HFC matrix (all values in MHz):
 -----------------------------------
               695.8952           0.0000          -0.0000
                 0.0000         543.0617          -0.0000
                -0.0000          -0.0000         543.0617

 A(FC)         594.0062         594.0062         594.0062
 A(SD)         -50.9445         -50.9445         101.8890
             ----------       ----------       ----------
 A(Tot)        543.0617         543.0617         695.8952  A(iso)=594.0062
 Orientation:
  X           0.0000000        0.0000000       -1.0000000
  Y          -0.8111216       -0.5848776       -0.0000000
  Z          -0.5848776        0.8111216        0.0000000

Notes:  (1) The A matrix conforms to the "SAI" spin Hamiltonian convention.
        (2) Tensor is right-handed.

 -----------------------------------------------------------
 Nucleus   1N : A:ISTP=   14 I=  1.0 P= 38.5677 MHz.au**3
                Q:ISTP=   14 I=  1.0 Q=  0.0204 barn
 -----------------------------------------------------------
 Raw HFC matrix (all values in MHz):
 -----------------------------------
                13.2095         -0.0000          0.0000
                -0.0000        -45.6036         -0.0000
                 0.0000         -0.0000        -45.6036

 A(FC)         -25.9993        -25.9993        -25.9993
 A(SD)          39.2088        -19.6044        -19.6044
             ----------      ----------      ----------
 A(Tot)         13.2095        -45.6036        -45.6036  A(iso)=-25.9993
 Orientation:
  X           1.0000000       0.0000000      -0.0000000
  Y          -0.0000000       0.9996462       0.0265986
  Z           0.0000000      -0.0265986       0.9996462

Notes:  (1) The A matrix conforms to the "SAI" spin Hamiltonian convention.
        (2) Tensor is right-handed.

 Raw EFG matrix (all values in a.u.**-3):
 -----------------------------------
            -0.1832      -0.0000       0.0000
            -0.0000       0.0916       0.0000
             0.0000       0.0000       0.0916

 V(El)       0.6468       0.6468      -1.2935
 V(Nuc)     -0.5551      -0.5551       1.1103
         ----------   ----------   ----------
 V(Tot)      0.0916       0.0916      -0.1832
 Orientation:
  X      -0.0000003    0.0000002    1.0000000
  Y       0.9878165    0.1556229    0.0000003
  Z      -0.1556229    0.9878165   -0.0000002

Note: Tensor is right-handed


 Quadrupole tensor eigenvalues (in MHz;Q= 0.0204 I=  1.0)
  e**2qQ            =    -0.880 MHz
  e**2qQ/(4I*(2I-1))=    -0.220 MHz
  eta               =     0.000
  NOTE: the diagonal representation of the SH term
  I*Q*I = e**2qQ/(4I(2I-1))*[-(1-eta),-(1+eta),2]
```

若在同一作业中还计算了 EPR 的 g 张量或 D 张量（见下一节），ORCA 会自动输出超精细耦合张量或四极耦合张量相对于分子 g 张量或 D 张量的取向。详见 {ref}`sec:utilities.euler`。

:::{note}
对于重核，可能需要考虑相对论效应。ORCA 提供多种准相对论哈密顿量来处理标量相对论效应。可用方案及选择建议见 {ref}`sec:essentials.relativistic`。注意，相对论计算对基组可能有特殊要求。在计算相对论性质时，还应重视绘景变换校正（见 {ref}`sec:essentials.relativistic.picturechange`）。
使用 DFT 进行准相对论计算时，也应格外注意数值积分精度，尤其是涉及较重的核（如过渡金属核）时。
:::

:::{note}
使用 DLPNO-CCSD 计算超精细耦合常数时，建议在简单关键词行中采用专门设计的截断设置 `!DLPNO-HFC1` 或 `!DLPNO-HFC2`，分别对应文献 {cite}`saitow2018dlpnohfc` 中的“Default1”和“Default2”设置。
:::

若要提取少核过渡金属配合物的 *A* 张量，可按文献 {cite}`Pantazis2009ChemEurJ` 所述方法处理输出中的 `A(iso)` 值。

### 关于基组的说明

针对能量和几何优化设计的标准基组，用于计算超精细耦合（以及四极耦合）时往往不够理想，对比 Ne 更重的原子尤其如此。应选用能够描述核附近电子结构的基组。一种做法是使用针对“芯层性质”计算设计的基组。以下均为可选方案：

-   Barone 等人的 `EPR-II` 基组：仅适用于少数轻元素（H、B、C、N、O、F）。其基本质量相当于带极化函数的双 ζ 基组，并在芯区增加了灵活性，应能给出合理结果。

-   Kutzelnigg 等人的 `IGLO-II` 和 `IGLO-III` 基组：精度较高，但也仅适用于部分第一、第二行元素。

-   CP 基组：对于第一过渡系金属也有较高精度。

-   未收缩的 Partridge 基组：这是逼近 HF 极限的通用基组，常规使用的开销可能过大，但很适合用作校准。

-   Jensen 的 `pcH` 基组专为超精细耦合计算设计，所覆盖的元素也有限（见 {ref}`sec:essentials.basisset.builtin.jensen`）。

如果 ORCA 尚未为所研究的元素提供专用基组，通常需要按计算要求调整基组。可手动添加指数较大的 s 型原始高斯函数，或解除芯层基函数的收缩（解除收缩的功能见 {ref}`sec:essentials.basisset`）。
可以先检查现有基组：在 `%output` 块中加入 `Print[p_basis] 2`，或在简单输入行中加入 `PrintBasis`，程序便会以可供基组输入块使用的格式输出基组。随后即可增删原始函数、解除芯层函数的收缩等。下面是以输入格式输出的碳原子 DZP 基组：

```orca
# Basis set for element : C
  NewGTO 6
  s 5
   1  3623.8613000000      0.0022633312
   2   544.0462100000      0.0173452633
   3   123.7433800000      0.0860412011
   4    34.7632090000      0.3022227208
   5    10.9333330000      0.6898436475
  s 1
   1     3.5744765000      1.0000000000
  s 1
    1    0.5748324500      1.0000000000
  s 1
    1    0.1730364000      1.0000000000
  p 3
    1    9.4432819000      0.0570590790
    2    2.0017986000      0.3134587330
    3    0.5462971800      0.7599881644
  p 1
    1    0.1520268400      1.0000000000
  d 1
    1    0.8000000000      1.0000000000
  end;
```

这段输出很容易解读。例如，“`s 5`”给出了第一个基函数的角动量类型和原始函数数目。接下来的五行分别列出组成该基函数的每个原始函数的编号、指数和收缩系数（未归一化）。

**如果添加了指数非常大的紧函数，且使用 DFT 计算，就*必须*增大积分网格，否则结果会不准确。** 目前程序检测到紧函数时，会在一定程度上自动调整网格。如需进一步提高积分精度，可在 `Method` 块中增大 `IntAcc`，以增加所有原子的径向网格点数；也可仅提高特定原子的积分精度，这样开销较小。详见 {ref}`sec:essentials.numericalintegration`。
在本例中，加大芯区基组并提高积分精度引起的变化相对有限，约为 3%。不过，如果追求较高精度，这一差异仍值得重视。

### 超精细耦合关键词
```{index} 超精细耦合关键词
```

:::{warning}
同一行指定的所有原子核均会被赋予相同的同位素质量及其他参数！
:::


(tab:spectroscopyproperties.epr.hyperfine.keywords.block)=
:::{table} `%eprnmr` 块中与超精细耦合计算有关的输入关键词
:class: footnotesize
| 关键词 | 选择范围 | 操作 | 说明 |
|:----------------|:------------------|:------------------|:-------------------------------------------------|
| `nuclei` | `all <type>` | | 选择元素 `<type>` 的全部原子核 |
| | `i1,i2,i3...` | | 选择原子 `i1`、`i2`、`i3` 等（编号从 1 开始！） |
| | | `{ aiso  }` | 计算各向同性 Fermi 接触贡献 |
| | | `{ adip  }` | 计算自旋偶极贡献 |
| | | `{ aorb  }` | 计算自旋–轨道贡献 |
| | | `{ ist=<N> }` | 为所选原子核指定同位素 `<N>` |
| | | `{ PPP=<N> }` | 将所选原子核的超精细耦合比例因子 $\alpha^2 g_e g_N \beta_E \beta_N$ 设为 `<N>` |
| | | `{ III=<N> }` | 将所选原子核的核自旋设为 `<N>` |
| | | `{ aiso, adip, aorb }` | 对所选原子核同时请求多项操作的示例 |
| `AvoidS0Resp` 或 `AvoidSOC0Resp` | `false` | | 计算自旋–轨道贡献（Aorb）时避开 $S^{(0)}$ 响应，采用常规方法 |
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.35}\Y{0.15}\Y{0.5}
:::
:::{flat-table} `%eprnmr` 块中用于调整抗磁规范校正的选项。除非有特殊原因，一般无需使用这些设置。
:header-rows: 1
:class: longtable

* - 关键词
  - 选项
  - 说明
* - `hfcgaugecorrection_zeff`
  - `true/false`
  - 使用有效核电荷计算规范校正。
* - `hfcgaugecorrection_numeric`
  - `true/false`
  - 数值计算 DSO 积分（较快）。
* - `hfcgaugecorrection_angulargrid`
  - `-1`
  - 小于 0 时使用 DFT 网格设置。
* - `hfcgaugecorrection_intacc`
  - `-1`
  - 小于 0 时使用 DFT 网格设置。
* - `hfcgaugecorrection_prunegrid`
  - `-1`
  - 小于 0 时使用 DFT 网格设置。
* - `hfcgaugecorrection_bfcutoff`
  - `-1`
  - 小于 0 时使用 DFT 网格设置。
* - `hfcgaugecorrection_wcutoff`
  - `-1`
  - 小于 0 时使用 DFT 网格设置。
:::
:::{raw} latex
\endgroup
:::

(sec:spectroscopyproperties.epr.d)=
## 零场分裂
```{index} 零场分裂
```

对于基态总自旋 $S$\>1/2 的过渡金属配合物，零场分裂（ZFS）通常是自旋哈密顿量（SH）中的主导项（综述及参考文献见 {ref}`sec:appendix.publications`）。在 Born-Oppenheimer 哈密顿量下，$2S+1$ 个 $M_{S}$ 子能级严格简并；零场分裂使这些子能级即使在没有外磁场时也发生分裂。

### 理论

零场分裂有两项重要贡献 {cite}`harriman1978ESR`：

- 由直接**自旋–自旋**相互作用产生的一阶项：

  $$D_{KL}^{ \text{SS} } =\frac{1}{2}\frac{\alpha^{2} }{S\left({ 2S-1}
  \right)}\left\langle { 0SS\left|{ \sum\limits_i { \sum\limits_{j\ne i}
  {\frac{r_{ij}^{2} \delta_{KL} -3\left({ \mathrm{\mathbf{r} }_{ij} } \right)_{K}
  \left({ \mathrm{\mathbf{r} }_{ij} } \right)_{L} }{r_{ij}^{5} }\left\{{2\hat{{s} }_{zi} \hat{{s} }_{zj} -\hat{{s} }_{xi} \hat{{s} }_{xj}
  -\hat{{s} }_{yi} \hat{{s} }_{yj} } \right\}} } } \right|0SS} \right\rangle$$ (eqn:253)

  其中，$K$、$L=$x,y,z，$\alpha$ 为精细结构常数（原子单位下 $\approx$ 1/137），$\mathrm{\mathbf{r} }_{ij}$ 为电子间的位移矢量，其模为 $r_{ij}$，$\hat{{s} }_{i}$ 为第 $i$ 个电子的自旋矢量算符。$\left|0SS \right\rangle$ 是 Born-Oppenheimer 哈密顿量的精确基态本征函数，总自旋为 $S$，投影量子数为 $M_{S} = S$。自旋–自旋相互作用为一阶项，求值并无特殊困难。

- 二阶**自旋–轨道**贡献则复杂得多。若自旋–轨道耦合（SOC）算符可用有效单电子算符（$\hat{{H} }_{\text{SOC} } =\sum\nolimits_i { \mathrm{\mathbf{\hat{{h} }} }_{i}^{\text{SOC} } { \mathrm{\mathbf{\hat{s} }} }_{i} } )$ 近似表示，文献 {cite}`neese1998inorgchem` 推导出以下对态求和（SOS）公式，用于计算 ZFS 张量的 SOC 贡献：

  $$D_{KL}^{\text{SOC}-\left( 0 \right)} =-\frac{1}{S^{2} }\sum\limits_{b\left({ S_{b}
  =S} \right)} { \Delta_{b}^{-1} \left\langle { 0^{SS}\left|{ \sum\limits_i
  {\hat{{h} }_{i}^{K;\text{SOC} } \hat{{s} }_{i,0} } } \right|b^{SS} } \right\rangle\left\langle { b^{SS}\left|{ \sum\limits_i { \hat{{h} }_{i}^{L;\text{SOC} }
  \hat{{s} }_{i,0} } } \right|0^{SS} } \right\rangle}
  $$ (eqn:254)

  $$D_{KL}^{\text{SOC}-\left({ -1} \right)} =-\frac{1}{S\left({ 2S-1}
  \right)}\sum\limits_{b\left({ S_{b} =S-1} \right)} { \Delta_{b}^{-1}
  \left\langle { 0^{SS}\left|{ \sum\limits_i { \hat{{h} }_{i}^{K;\text{SOC} }
  \hat{{s} }_{i,+1} } } \right|b^{S-1S-1} } \right\rangle\left\langle {b^{S-1S-1}\left|{ \sum\limits_i { \hat{{h} }_{i}^{L;\text{SOC} } \hat{{s} }_{i,-1} } }
  \right|0^{SS} } \right\rangle}
  $$ (eqn:255)

  $$\begin{array}{l}
  D_{KL}^{\text{SOC}-\left({ +1} \right)} =-\frac{1}{\left({ S+1} \right)\left({2S+1} \right)} \cdot \\
  \hspace{2cm}
  \sum\limits_{b\left({ S_{b} =S+1} \right)} { \Delta_{b}^{-1}
  \left\langle { 0^{SS}\left|{ \sum\limits_i { \hat{{h} }_{i}^{K;\text{SOC} }
  \hat{{s} }_{i,-1} } } \right|b^{S+1S+1} } \right\rangle\left\langle {b^{S+1S+1}\left|{ \sum\limits_i { \hat{{h} }_{i}^{L;\text{SOC} } \hat{{s} }_{i,+1} } }
  \right|0^{SS} } \right\rangle}
  \end{array}
  $$ (eqn:256)

  这里，第 $i$ 个电子的单电子自旋算符用球矢量算符分量 $s_{i,m}$ 表示，其中 $m=0,\pm 1$；$\Delta_{b} =E_{b} -E_{0}$ 为激发至多重态 $\left| b^{SS} \right\rangle$ 所需的能量（在 BO 哈密顿量下，所有 $M_{S}$ 分量均简并）。

:::{note}
在波函数理论框架中，二阶自旋–轨道项可用上述对态求和形式计算。下一节重点介绍基于 SCF 解析导数或响应理论的形式。也可参阅准简并微扰理论（QDPT），特别是当体系的零场分裂较大时，该方法更可靠。
:::

:::{note}
可用的自旋–轨道耦合算符处理方法见 {ref}`sec:spectroscopyproperties.soc`。
:::

### 基本用法

以下以一个假想 Mn(III) 配合物的计算为例。

```orcainput
! BP86 def2-SVP SOMF(1X)

%eprnmr DTensor  ssandso  
        DSOC     cp  # qro, pk, cvw
        DSS      uno # direct
        end

* int  1 5
Mn 0 0 0  0 0 0
 O 1 0 0  2.05   0   0
 O 1 2 0  2.05  90   0
 O 1 2 3  2.05  90 180
 O 1 2 3  2.05 180   0
 F 1 2 3  1.90  90  90
 F 1 2 3  1.90  90 270
 H 2 1 6  1.00 127   0
 H 2 1 6  1.00 127 180
 H 3 1 6  1.00 127   0
 H 3 1 6  1.00 127 180
 H 4 1 6  1.00 127   0
 H 4 1 6  1.00 127 180
 H 5 1 6  1.00 127   0
 H 5 1 6  1.00 127 180
*
```

输出列出 D 张量的各项贡献。与 g 张量不同，D 张量还包含自旋翻转项的贡献。

:::{note}
SOC 贡献有四种不同的处理形式，这本身就反映了计算这一性质的难度。可用选项如下：

-   QRO 方法已有详细文献说明 {cite}`neese2006am`，其理论基础见早期工作 {cite}`neese1998inorgchem`。该方法能给出合理结果，但处理较为简化，已由下述 CP 方法取代。
  
-   Pederson-Khanna 模型于 1999 年根据定性分析提出 {cite}`pedersonkhanna1999gtensor-zfs`。该模型的自旋翻转项所用的前因子也不正确。为便于比较，我们仍实现了该方法。原始形式仅适用于局域泛函，ORCA 将其扩展至杂化泛函和 HF。

-   默认的耦合微扰方法是对计算 ZFS 的 DFT 方法的推广。该方法对自旋翻转项采用修正的前因子，并针对 SOC 微扰求解一组耦合微扰方程，因此适用于杂化泛函。详见 {cite}`Neese2007zfs`。
:::

上述 SOC 方法适用于 HF、DFT 和杂化 DFT。AUTOCI 的自旋–自旋贡献将在下文介绍。

在 SCF 水平，DSS 部分是涉及体系自旋密度的期望值。详细的校准研究 {cite}`sinnecker2006` 表明，自旋非限制性 DFT 的结果有时表现不稳定，而开壳层自旋限制性 DFT 的结果准确得多。因此，“UNO”选项允许从单占据的非限制性自然轨道构造限制性自旋密度，并用其计算 SS 项。

对于采用正则轨道的 UKS/UHF 波函数，DSS 部分含有表现不稳定的自相互作用项。因此，这类计算建议采用 `UNO`。{cite}`riplinger2009epr` 如果仍使用 `DIRECT`，ORCA 会在输出的相应部分给出警告。

:::{note}
如果使用 (DLPNO-/LPNO-)CCSD 等相关波函数方法计算 D 张量，则不应使用 `DSS=UNO` 选项。
:::

(sec:spectroscopyproperties.epr.d.autoci)=
### 用耦合簇方法计算零场分裂的自旋–自旋贡献

ORCA 7 可对以 UHF 为参考的 CC2、CCSD、CCSD(T)、CC3 和 CCSDT 计算电子自旋–自旋贡献 $D^{\mathrm{SS}}$。这是由双粒子密度得到的一阶性质。该 AUTOCI 实现不提供自旋–轨道贡献 $D^{\mathrm{SOC}}$。

对于满足 $M_S=S$ 且 $S\geq1$ 的参考态，通过将自旋偶极积分与 AO 基中的五重态密度缩并求得该张量：

$$
D^{\mathrm{SS}}_{KL}
=\frac{g_e^2\alpha^2}{8S(2S-1)}
\sum_{\mu\nu\kappa\lambda}
d^{\mathrm{SS},KL}_{\mu\nu\kappa\lambda}
q^{\mu\kappa}_{\nu\lambda}.
$$ (eq:epr.autoci.dss)

这里 $K,L=x,y,z$，$g_e$ 为自由电子 g 值，$\alpha$ 为精细结构常数。空间积分 $d^{\mathrm{SS},KL}_{\mu\nu\kappa\lambda}$ 采用化学家记号的 $(11|22)$ 指标顺序，积分核为 $(r_{12}^2\delta_{KL}-3r_{12,K}r_{12,L})/r_{12}^5$。五重态密度 $q$ 由双粒子密度作二阶自旋张量缩并 $2s_{1z}s_{2z}-s_{1x}s_{2x}-s_{1y}s_{2y}$ 并变换至 AO 基得到。上式的前因子对应于裸四算符矩阵元 $\langle a^\dagger a^\dagger a a\rangle$ 的归一化约定，不含 $1/2$ 因子。
“五重态密度”的名称指二阶自旋张量的五个分量，并不要求电子态为五重态。

以下为三重态 O$_2$ 的轨道弛豫 CCSD 计算示例：

```orcainput
! AUTOCI-CCSD UHF cc-pVDZ TightSCF

%autoci
  Density Relaxed
  QuintetDensity Relaxed
end
%eprnmr
  DTensor ss
  DSS quintet
end

* xyz 0 3
  O  0.000000 0.000000 0.000000
  O  0.000000 0.000000 1.210000
*
```

`QuintetDensity Relaxed` 请求轨道弛豫的五重态密度，`DSS quintet` 指定将该密度与自旋–自旋积分缩并。SCF 的 `DSS direct` 和 `DSS uno` 选项不计算这种相关双粒子密度。

(sec:spectroscopyproperties.epr.d.detail)=
### 耦合微扰形式的理论详述

2007 年，我们提出了一种用解析导数表述 ZFS 计算的方法。{cite}`Neese2007zfs` 从 Born-Oppenheimer 哈密顿量的精确解出发，可能最便于理解。为此，考虑基态能量（$E=\left\langle { 0^{SS}\left|{\hat{{H} }} \right|0^{SS} } \right\rangle)$ 对如下通用形式的自旋相关单电子算符的二阶导数：

$$\hat{{h} }^{K;\left( m \right)}=x_{K}^{\left( m \right)} \sum\limits_{pq}
{h_{pq}^{K} \hat{{S} }_{pq}^{\left( m \right)} }
$$ (eqn:260)

其中，$h_{pq}^{K}$ 是算符空间部分第 $K$ 个分量的矩阵（假定为纯虚厄米矩阵，SOC 算符的空间分量即满足此性质），$\hat{{S} }_{pq}^{\left( m
\right)}$ 是自旋矢量算符的二次量子化形式（$m=0,\pm 1$）。$x_{K}^{\left( m \right)}$ 是形式上的微扰参数。使用 BO 算符的精确本征函数，可得一阶导数：

$$\left.{ \frac{\partial E}{\partial x_{K}^{\left( m \right)} } }
\right|_{x_{K}^{\left( m \right)} =0} =\sum\limits_{pq} { h_{pq}^{K}
P_{pq}^{\left( m \right)} }
$$ (eqn:261)

其中自旋密度的分量为

$$P_{pq}^{\left( m \right)} =\left\langle { 0^{SS}\vert \hat{{S} }_{pq}^{\left(m \right)} \vert 0^{SS} } \right\rangle$$ (eqn:262)

当 $m'=-m$ 时，再对第二个分量求导所得的二阶导数为

$$\left.{ \frac{\partial^{2}E}{\partial x_{K}^{\left( m \right)} \partial
x_{L}^{\left({ -m} \right)} } } \right|_{x_{K}^{\left( m \right)}
=x_{L}^{\left({ -m} \right)} =0} =\sum\limits_{pq} { h_{pq}^{K}
\frac{\partial P_{pq}^{\left( m \right)} }{x_{L}^{\left({ -m} \right)} } }
$$ (eqn:263)

自旋密度的导数可写为

$$\frac{\partial P_{pq}^{\left( m \right)} }{x_{L}^{\left({ -m} \right)}
}=\left\langle { 0_{L}^{SS\left({ -m} \right)} \vert \hat{{S} }_{pq}^{\left( m
\right)} \vert 0^{SS} } \right\rangle+\left\langle { 0^{SS}\vert
\hat{{S} }_{pq}^{\left( m \right)} \vert 0_{L}^{SS\left({ -m} \right)} }
\right\rangle$$ (eqn:264)

将受微扰的波函数按未受微扰的态展开，取至一阶得

$$\left| 0_L^{SS\left(-m\right)}\right\rangle=
-\sum\limits{n \ne 0} \Delta_n^{-1} \left| n \right \rangle \left\langle n \left| \hat{h}^
{L;\left(-m\right)} \right| 0^{SS} \right \rangle
$$ (eqn:265)

其中，$\left| n \right\rangle$ 可以是任一 $\left| b^{S'M'} \right\rangle$ 态。由此得

$$\frac{\partial^{2}E}{\partial x_{K}^{\left( m \right)} \partial
x_{L}^{\left({ -m} \right)} }=\sum\limits_{pq} { h_{pq}^{K} \frac{\partial
P_{pq}^{\left( m \right)} }{x_{L}^{\left({ -m} \right)} } }
$$ (eqn:266)

$$\hspace{2cm}
=-\sum\limits_{n\ne 0} { \Delta
_{n}^{-1} \left[{ \left\langle { 0^{SS}\vert \hat{{h} }^{L;\left({ -m}
\right)}\vert n} \right\rangle\left\langle { n\vert \hat{{h} }^{K;\left( m
\right)}\vert 0^{SS} } \right\rangle+\left\langle { 0^{SS}\vert
\hat{{h} }^{K;\left( m \right)}\vert n} \right\rangle\left\langle { n\vert
\hat{{h} }^{L;\left({ -m} \right)}\vert 0^{SS} } \right\rangle} \right]}
$$ (eqn:267)

这一等式对精确态成立。对于近似电子结构方法，解析导数形式更有吸引力，因为实际计算中不可能对无穷多个态求和，而且求解析导数的开销低于计算多电子激发态的开销。

利用式 {eq}`eqn:266`，可将 **D** 张量 SOC 贡献的各分量改写为

$$D_{KL}^{\text{SOC}-\left( 0 \right)} =\frac{1}{2S^{2} }\sum\limits_{pq}
{h_{pq}^{K;\text{SOC} } \frac{\partial P_{pq}^{\left( 0 \right)} }{\partial
x_{L}^{\left( 0 \right)} } }
$$ (eqn:268)

$$D_{KL}^{\text{SOC}-\left({ -1} \right)} =\frac{1}{S\left({ 2S-1}
\right)}\sum\limits_{pq} { h_{pq}^{K;\text{SOC} } \frac{\partial P_{pq}^{\left({ +1}
\right)} }{\partial x_{L}^{\left({ -1} \right)} } }
$$ (eqn:269)

$$D_{KL}^{\text{SOC}-\left({ +1} \right)} =\frac{1}{\left({ S+1} \right)\left({ 2S+1}
\right)}\sum\limits_{pq} { h_{pq}^{K;\text{SOC} } \frac{\partial P_{pq}^{\left({ -1}
\right)} }{\partial x_{L}^{\left({ +1} \right)} } }
$$ (eqn:270)

这些方程具有普适性，可与任何能够写成二次量子化形式的非相对论或标量相对论电子结构方法结合使用。下面将这一形式应用于自洽场（HF、DFT）参考态。

对于 DFT 或 HF 基态，可进一步推导如下。

SCF 能量为

$$E_{\text{SCF} } =V_{\text{NN} } +\left\langle { \mathrm{\mathbf{Ph} }^{+} } \right\rangle+\frac{1}{2}\int{ \int{ \frac{\rho \left({ \mathrm{\mathbf{r} }_{1} } \right)\rho
\left({ \mathrm{\mathbf{r} }_{2} } \right)}{\left|{ \mathrm{\mathbf{r} }_{1} -\mathrm{\mathbf{r} }_{2} } \right|}d\mathrm{\mathbf{r} }_{1} d\mathrm{\mathbf{r} }_{2} } }
-\frac{1}{2}a_{\text{X} } \sum\limits_{\mu \nu \kappa \tau \sigma } { P_{\mu \kappa
}^{\sigma } P_{\nu \tau }^{\sigma } \left({ \mu \nu \vert \kappa \tau }
\right)} +c_{\text{DF} } E_{\text{XC} } \left[{ \rho_{\alpha } ,\rho_{\beta } } \right]$$ (eqn:271)

其中，$V_{\text{NN} }$ 是核间排斥能，$h_{\mu \nu }$ 是包含动能项和电子与原子核吸引项的单电子算符矩阵元（$\left\langle { \mathrm{\mathbf{ab} }}
\right\rangle$ 表示矩阵乘积 $\mathrm{\mathbf{ab} }$ 的迹）。按通常做法，将分子自旋轨道 $\psi_{p}^{\sigma }$ 用原子中心基函数展开（$\sigma =\alpha ,\beta )$：

$$\psi_{p}^{\sigma } \left({ \mathrm{\mathbf{r} }} \right)=\sum\limits_\mu{ c_{\mu
p}^{\sigma } \phi_{\mu } \left({ \mathrm{\mathbf{r} }} \right)}
$$ (eqn:272)

其中 $c_{\mu p}^{\sigma }$ 为分子轨道系数。双电子积分定义为
are defined as:

$$\left({ \mu \nu \vert \kappa \tau } \right)=\int{ \int{ \phi_{\mu } \left({\mathrm{\mathbf{r} }_{1} } \right)\phi_{\nu } \left({ \mathrm{\mathbf{r} }_{1} }
\right)r_{12}^{-1} \phi_{\kappa } \left({ \mathrm{\mathbf{r} }_{2} } \right)\phi
_{\tau } \left({ \mathrm{\mathbf{r} }_{2} } \right)d\mathrm{\mathbf{r} }_{1} d\mathrm{\mathbf{r} }_{2} } }
$$ (eqn:273)

混合参数 $a_{\text{X} }$ 控制 Hartree-Fock 交换的比例，具有半经验性质。$E_{\text{XC} } \left[{ \rho_{\alpha } ,\rho
_{\beta } } \right]$ 表示交换相关能。参数 $c_{\text{DF} }$ 是整体缩放因子，通过设置这些参数，可从 Hartree-Fock 理论（$a_{\text{X} } =1, c_{\text{DF} } =0)$ 过渡到纯 DFT（$a_{\text{X} }
=0, c_{\text{DF} } =1)$，再到杂化 DFT（$0<a_{\text{X} } <1, c_{\text{DF} } =1$）。轨道满足自旋非限制性 SCF 方程：

$$F_{\mu \nu }^{\sigma } =h_{\mu \nu } +\sum\limits_{\kappa \tau } { P_{\kappa
\tau } \left({ \mu \nu \vert \kappa \tau } \right)-a_{\text{X} } P_{\kappa \tau
}^{\sigma } \left({ \mu \kappa \vert \nu \tau } \right)} +c_{\text{DF} } \left({ \mu
\vert V_{XC}^{\alpha } \vert \nu } \right)$$ (eqn:274)

其中 $V_{XC}^{\sigma } =\frac{\delta E_{XC} }{\delta \rho_{\sigma } \left({\mathrm{\mathbf{r} }} \right)}$，$P_{\mu \nu } =P_{\mu \nu }^{\alpha } +P_{\mu
\nu }^{\beta }$ 为总电子密度矩阵。对于 SOC 微扰，通常认为基组不依赖于微扰。在自旋非限制性处理中，一阶导数为

$$\frac{\partial E_{\text{SCF} } }{\partial x_{K}^{\left( m \right)}
}=\sum\limits_{i_{\alpha } } { \left({ i_{\alpha } \vert h^{K}s_{m} \vert
i_{\alpha } } \right)} +\sum\limits_{i_{\beta } } { \left({ i_{\beta } \vert
h^{K}s_{m} \vert i_{\beta } } \right)} =0
$$ (eqn:275)

求二阶导数需要受微扰的轨道。但在自旋相关微扰下，轨道不能再视为纯自旋向上或向下的轨道。对于自旋分量为 $m$ 的微扰，轨道对其第 $L$ 个分量的响应展开为

$$\psi_{i}^{\alpha ;\left( m \right)L} \left({ \mathrm{\mathbf{r} }}
\right)=\sum\limits_{a_{\alpha } } { U_{a_{\alpha } i_{\alpha } }^{\left( m
\right);L} \psi_{a}^{\alpha } \left({ \mathrm{\mathbf{r} }} \right)}
+\sum\limits_{a_{\beta } } { U_{a_{\beta } i_{\alpha } }^{\left( m \right);L}
\psi_{a}^{\beta } \left({ \mathrm{\mathbf{r} }} \right)}
$$ (eqn:276)

$$\psi_{i}^{\beta ;\left( m \right)L} \left({ \mathrm{\mathbf{r} }}
\right)=\sum\limits_{a_{\alpha } } { U_{a_{\alpha } i_{\beta } }^{\left( m
\right);L} \psi_{a}^{\alpha } \left({ \mathrm{\mathbf{r} }} \right)}
+\sum\limits_{a_{\beta } } { U_{a_{\beta } i_{\beta } }^{\left( m \right);L}
\psi_{a}^{\beta } \left({ \mathrm{\mathbf{r} }} \right)}
$$ (eqn:277)

由于自旋矢量算符各分量的矩阵元为纯实数，而 SOC 算符空间部分的矩阵元为纯虚数，一阶系数也必为纯虚数。总 SCF 能量的二阶导数为

$$
\begin{split}
 \frac{\partial^{2}E_{\text{SCF} } }{\partial x_{K}^{\left( m \right)} \partial x_{L}^{\left({ -m} \right)} }=\sum\limits_{i_{\alpha } a_{\alpha } }
{\left\{{ U_{a_{\alpha } i_{\alpha } }^{\left({ -m} \right);L\ast } \left({a_{\alpha } \vert h^{K}s_{m} \vert i_{\alpha } } \right)+U_{a_{\alpha }
i_{\alpha } }^{\left({ -m} \right);L} \left({ i_{\alpha } \vert h^{K}s_{m}
\vert a_{\alpha } } \right)} \right\}} \\
 +\sum\limits_{i_{\alpha } a_{\beta } } { \left\{{ U_{a_{\beta } i_{\alpha }
}^{\left({ -m} \right);L\ast } \left({ a_{\beta } \vert h^{K}s_{m} \vert
i_{\alpha } } \right)+U_{a_{\beta } i_{\alpha } }^{\left({ -m} \right);L}
\left({ i_{\alpha } \vert h^{K}s_{m} \vert a_{\beta } } \right)} \right\}}
\\
 +\sum\limits_{i_{\beta } a_{\alpha } } { \left\{{ U_{a_{\alpha } i_{\beta }
}^{\left({ -m} \right);L\ast } \left({ a_{\alpha } \vert h^{K}s_{m} \vert
i_{\beta } } \right)+U_{a_{\alpha } i_{\beta } }^{\left({ -m} \right);L}
\left({ i_{\beta } \vert h^{K}s_{m} \vert a_{\alpha } } \right)} \right\}}
\\
 +\sum\limits_{i_{\beta } a_{\beta } } { \left\{{ U_{a_{\beta } i_{\beta }
}^{\left({ -m} \right);L\ast } \left({ a_{\beta } \vert h^{K}s_{m} \vert
i_{\beta } } \right)+U_{a_{\beta } i_{\beta } }^{\left({ -m} \right);L}
\left({ i_{\beta } \vert h^{K}s_{m} \vert a_{\beta } } \right)} \right\}}
\end{split}
$$(eqn:278)

分别考察 $m=0, \pm 1$ 三种情形，可得 **D** 张量各分量的表达式：

$$D_{KL}^{\left( 0 \right)} =-\frac{1}{4S^{2} }\sum\limits_{\mu \nu }
{\frac{\partial P_{\mu \nu }^{\left( 0 \right)} }{\partial x_{L}^{\left( 0
\right)} }\left({ \mu \vert h^{K;\text{SOC} }\vert \nu } \right)}
$$ (eqn:279)

$$D_{KL}^{\left({ +1} \right)} =\frac{1}{2\left({ S+1} \right)\left({ 2S+1}
\right)}\sum\limits_{\mu \nu } { \left({ \mu \vert h^{K;\text{SOC} }\vert \nu }
\right)\frac{\partial P_{\mu \nu }^{\left({ -1} \right)} }{\partial
x_{L}^{\left({ +1} \right)} } }
$$ (eqn:280)

$$D_{KL}^{\left({ -1} \right)} =\frac{1}{2S\left({ 2S-1}
\right)}\sum\limits_{\mu \nu } { \left({ \mu \vert h^{K;\text{SOC} }\vert \nu }
\right)} \frac{\partial P_{\mu \nu }^{\left({ +1} \right)} }{\partial
x_{L}^{\left({ -1} \right)} }
$$ (eqn:281)

这里为受微扰的密度选取了一种特定形式。它们在原子轨道基中的表达式为

$$\frac{\partial P_{\mu \nu }^{\left( 0 \right)} }{\partial x_{L}^{\left( 0
\right)} }=\sum\limits_{i_{\alpha } a_{\alpha } } { U_{a_{\alpha } i_{\alpha
} }^{\left( 0 \right);L} c_{\mu i}^{\alpha } c_{\nu a}^{\alpha } }
+\sum\limits_{i_{\beta } a_{\beta } } { U_{a_{\beta } i_{\beta } }^{\left( 0
\right);L} c_{\mu i}^{\beta } c_{\nu a}^{\beta } }
$$ (eqn:282)

$$\frac{\partial P_{\mu \nu }^{\left({ +1} \right)} }{\partial x_{L}^{\left({-1} \right)} }=\sum\limits_{i_{\alpha } a_{\beta } } { U_{a_{\beta }
i_{\alpha } }^{\left({ -1} \right);L} c_{\mu i}^{\alpha } c_{\nu a}^{\beta }
} -\sum\limits_{i_{\beta } a_{\alpha } } { U_{a_{\alpha } i_{\beta }
}^{\left({ -1} \right);L} c_{\mu a}^{\alpha } c_{\nu i}^{\beta } }
$$ (eqn:283)

$$\frac{\partial P_{\mu \nu }^{\left({ -1} \right)} }{\partial x_{L}^{\left({+1} \right)} }=-\sum\limits_{i_{\alpha } a_{\beta } } { U_{a_{\beta }
i_{\alpha } }^{\left({ +1} \right);L} c_{\mu a}^{\beta } c_{\nu i}^{\alpha }
} +\sum\limits_{i_{\beta } a_{\alpha } } { U_{a_{\alpha } i_{\beta }
}^{\left({ +1} \right);L} c_{\mu i}^{\beta } c_{\nu a}^{\alpha } }
$$ (eqn:284)

ORCArun 中实现的耦合微扰方程具体如下。微扰的一般形式为 $h^{K}\hat{{s} }_{m}$。式 {eq}`eqn:279`–{eq}`eqn:284` 以及下文的式 {eq}`eqn:285`–{eq}`eqn:290` 均已完成自旋积分，并将右端与自旋有关的因子移入式 {eq}`eqn:279`–{eq}`eqn:281` 的前因子中。需要求解的线性方程显式写为：

$m=0$:

$$\left({ \varepsilon_{a_{\alpha } }^{\left( 0 \right)} -\varepsilon
_{i_{\alpha } }^{\left( 0 \right)} } \right)U_{a_{\alpha } i_{\alpha }
}^{K\left( 0 \right)} +a_{\text{X} } \sum\limits_{j_{\alpha } b_{\alpha } }
{U_{b_{\alpha } j_{\alpha } }^{K\left( m \right)} \left\{{ \left({ b_{\alpha
} i_{\alpha } \vert a_{\alpha } j_{\alpha } } \right)-\left({ j_{\alpha }
i_{\alpha } \vert a_{\alpha } b_{\alpha } } \right)} \right\}} =-\left({a_{\alpha } \vert h^{K}\vert i_{\alpha } } \right)$$ (eqn:285)

$$\left({ \varepsilon_{a_{\beta } }^{\left( 0 \right)} -\varepsilon
_{i_{\beta } }^{\left( 0 \right)} } \right)U_{a_{\beta } i_{\beta }
}^{K\left( 0 \right)} +a_{\text{X} } \sum\limits_{j_{\beta } b_{\beta } }
{U_{b_{\beta } j_{\beta } }^{K\left( m \right)} \left\{{ \left({ b_{\beta }
i_{\beta } \vert a_{\beta } j_{\beta } } \right)-\left({ j_{\beta } i_{\beta
} \vert a_{\beta } b_{\beta } } \right)} \right\}} =-\left({ a_{\beta }
\vert h^{K}\vert i_{\beta } } \right)$$ (eqn:286)

$m=+1$:

$$\left({ \varepsilon_{a_{\alpha } }^{\left( 0 \right)} -\varepsilon
_{i_{\beta } }^{\left( 0 \right)} } \right)U_{a_{\alpha } i_{\beta }
}^{K\left({ +1} \right)} +a_{\text{X} } \sum\limits_{j_{\alpha } b_{\alpha } }
{U_{b_{\beta } j_{\alpha } }^{K\left({ +1} \right)} \left({ b_{\beta }
i_{\beta } \vert a_{\alpha } j_{\alpha } } \right)} -a_{\text{X} }
\sum\limits_{b_{\alpha } j_{\beta } } { U_{b_{\beta } j_{\alpha } }^{K\left({+1} \right)} \left({ j_{\beta } i_{\beta } \vert a_{\alpha } b_{\alpha } }
\right)} =-\left({ a_{\alpha } \vert h^{K}\vert i_{\beta } } \right)$$ (eqn:287)

$$\left({ \varepsilon_{a_{\beta } }^{\left( 0 \right)} -\varepsilon
_{i_{\alpha } }^{\left( 0 \right)} } \right)U_{a_{\beta } i_{\alpha }
}^{K\left({ +1} \right)} +a_{\text{X} } \sum\limits_{j_{\beta } b_{\alpha } }
{U_{b_{\alpha } j_{\beta } }^{K\left({ +1} \right)} \left({ b_{\alpha }
i_{\alpha } \vert a_{b} j_{\beta } } \right)} -a_{\text{X} } \sum\limits_{b_{\beta }
j_{\alpha } } { U_{b_{\beta } j_{\alpha } }^{K\left({ +1} \right)} \left({j_{\alpha } i_{\alpha } \vert a_{\beta } b_{\beta } } \right)} =0
$$ (eqn:288)

$m=-1$:

$$\left({ \varepsilon_{a_{\beta } }^{\left( 0 \right)} -\varepsilon
_{i_{\alpha } }^{\left( 0 \right)} } \right)U_{a_{\beta } i_{\alpha }
}^{K\left({ -1} \right)} +a_{\text{X} } \sum\limits_{j_{\beta } b_{\alpha } }
{U_{b_{\alpha } j_{\beta } }^{K\left({ -1} \right)} \left({ b_{\alpha }
i_{\alpha } \vert a_{b} j_{\beta } } \right)} -a_{\text{X} } \sum\limits_{b_{\beta }
j_{\alpha } } { U_{b_{\beta } j_{\alpha } }^{K\left({ -1} \right)} \left({j_{\alpha } i_{\alpha } \vert a_{\beta } b_{\beta } } \right)} =-\left({a_{\beta } \vert h^{K}\vert i_{\alpha } } \right)$$ (eqn:289)

$$\left({ \varepsilon_{a_{\alpha } }^{\left( 0 \right)} -\varepsilon
_{i_{\beta } }^{\left( 0 \right)} } \right)U_{a_{\alpha } i_{\beta }
}^{K\left({ -1} \right)} +a_{\text{X} } \sum\limits_{j_{\alpha } b_{\alpha } }
{U_{b_{\beta } j_{\alpha } }^{K\left({ -1} \right)} \left({ b_{\beta }
i_{\beta } \vert a_{\alpha } j_{\alpha } } \right)} -a_{\text{X} }
\sum\limits_{b_{\alpha } j_{\beta } } { U_{b_{\beta } j_{\alpha } }^{K\left({-1} \right)} \left({ j_{\beta } i_{\beta } \vert a_{\alpha } b_{\alpha } }
\right)} =0
$$ (eqn:290)

注意，这些耦合微扰（CP）方程不含库仑势的贡献，也不含其他局域势（如 DFT 中的交换相关势）的贡献。因此，在没有 HF 交换时，可直接得到如下解：

$$U_{a_{\alpha } i_{\alpha } }^{K\left( 0 \right)} =-\frac{\left({ a_{\alpha }
\vert h^{K}\vert i_{\alpha } } \right)}{\varepsilon_{a_{\alpha } }^{\left(0 \right)} -\varepsilon_{i_{\alpha } }^{\left( 0 \right)} }
$$ (eqn:291)

$$U_{a_{\beta } i_{\beta } }^{K\left( 0 \right)} =-\frac{\left({ a_{\beta }
\vert h^{K}\vert i_{\beta } } \right)}{\varepsilon_{a_{\beta } }^{\left( 0
\right)} -\varepsilon_{i_{\beta } }^{\left( 0 \right)} }
$$ (eqn:292)

$$U_{a_{\alpha } i_{\beta } }^{K\left({ +1} \right)} =-\frac{\left({ a_{\alpha
} \vert h^{K}\vert i_{\beta } } \right)}{\varepsilon_{a_{\alpha } }^{\left(0 \right)} -\varepsilon_{i_{\beta } }^{\left( 0 \right)} }
$$ (eqn:293)

$$U_{a_{\beta } i_{\alpha } }^{K\left({ +1} \right)} =0
$$ (eqn:294)

$$U_{a_{\beta } i_{\alpha } }^{K\left({ -1} \right)} =-\frac{\left({ a_{\beta
} \vert h^{K}\vert i_{\alpha } } \right)}{\varepsilon_{a_{\beta } }^{\left(0 \right)} -\varepsilon_{i_{\alpha } }^{\left( 0 \right)} }
$$ (eqn:295)

$$U_{a_{\alpha } i_{\beta } }^{K\left({ -1} \right)} =0
$$ (eqn:296)

值得注意的是，“反向自旋翻转系数”$U_{a_{\beta }
i_{\alpha } }^{K\left({ +1} \right)}$ 和 $U_{a_{\alpha } i_{\beta }
}^{K\left({ -1} \right)}$ 仅在存在 HF 交换时才非零。在 CP 方程的微扰展开中，它们为二阶量（V$^{2}$/$\Delta \varepsilon^{2})$，而其他系数为一阶量（V/$\Delta \varepsilon$，其中 V 表示微扰的矩阵元）。因此，这些贡献为 $\alpha^{4}$ 阶；为始终保持 $\alpha^{2}$ 阶精度，原则上可以将其略去。不过，本方法仍保留了这些项。

式 {eq}`eqn:285`–{eq}`eqn:290` 称为 CP-SOC（耦合微扰自旋–轨道耦合）方程，可用标准技术求解。它们正是与求取 g 张量时所解的 CP-SCF 磁响应方程相对应的方程，后者此前已有详细讨论 {cite}`perdew1992physa`。容易验证，在没有 HF 交换时，将式 {eq}`eqn:291`–{eq}`eqn:296` 代入式 {eq}`eqn:279`–{eq}`eqn:284`，便可还原为 **D** 张量 SOC 贡献的修正 Pederson-Khanna 型处理 {cite}`perdew1996phys`。在上述理论框架下，Pederson-Khanna 公式可改写为

$$\begin{split}
 D_{KL}^{\left({ \text{SOC};\text{PK} } \right)} =\frac{1}{4S^{2} }\sum\limits_{i_{\beta }
,a_{\beta } } { \left({ \psi_{i}^{\beta } \left|{ h^{K;\text{SOC} } } \right|\psi
_{a}^{\beta } } \right)U_{a_{\beta } i_{\beta } }^{L;\left( 0 \right)} }
+\frac{1}{4S^{2} }\sum\limits_{i_{\alpha } ,a_{\alpha } } { \left({ \psi
_{i}^{\alpha } \left|{ h^{K;\text{SOC} } } \right|\psi_{a}^{\alpha } }
\right)U_{a_{\alpha } i_{\alpha } }^{L;\left( 0 \right)} } \\
\hspace{3cm}
-\frac{1}{4S^{2} }\sum\limits_{i_{\alpha
} ,a_{\beta } } { \left({ \psi_{i}^{\alpha } \left|{ h^{K;\text{SOC} } }
\right|\psi_{a}^{\beta } } \right)U_{a_{\beta } i_{\alpha } }^{L;\left({-1} \right)} } -\frac{1}{4S^{2} }\sum\limits_{i_{\beta } ,a_{\alpha } }
{\left({ \psi_{i}^{\alpha } \left|{ h^{K;\text{SOC} } } \right|\psi_{a}^{\alpha
} } \right)U_{a_{\alpha } i_{\beta } }^{L;\left({ +1} \right)} }
\end{split}
$$ (eqn:297)

该式由二阶非自洽微扰理论导出，未借助自旋耦合关系。对于不含 Hartree-Fock 交换的特殊情形，与本文方法的主要区别在于：本文自旋翻转贡献前采用式 {eq}`eqn:268`–{eq}`eqn:270` 中的正确前因子，而式 {eq}`eqn:297` 使用 $\pm$ 1/(4$S^{2})$。在存在 HF 交换时，PK 方法的一致推广可取为式 {eq}`eqn:279`–{eq}`eqn:281`，并使用 $\pm$ 1/(4$S^{2})$ 前因子。ORCA 将这一方案作为可选方法实现。

为完整起见，SCF 情形下的自旋–自旋项可方便地按下式计算：

$$D_{KL}^{\left( \text{SS} \right)} =\frac{g_{e}^{2} }{4}\frac{\alpha^{2} }{S\left({2S-1} \right)}\sum\limits_{\mu \nu } { \sum\limits_{\kappa \tau } { \left\{{P_{\mu \nu }^{\alpha -\beta } P_{\kappa \tau }^{\alpha -\beta } -P_{\mu
\kappa }^{\alpha -\beta } P_{\nu \tau }^{\alpha -\beta } } \right\}} }
\left\langle { \mu \nu \left|{ r_{12}^{-5} \left\{{ 3r_{12,K} r_{12,L}
-\delta_{KL} r_{12}^{2} } \right\}} \right|\kappa \tau } \right\rangle$$ (eqn:298)

该式由 McWeeny 和 Mizuno 导出，Sinnecker 和 Neese 对此作了较详细的讨论。{cite}`sinnecker2006` 该研究发现，如果基于自旋非限制性 SCF 计算，DFT 方法倾向于高估自旋–自旋贡献。开壳层自旋限制性计算与实验的相关性要好得多。这一现象的成因并不容易解释，但文献 {cite}`hammer1999phys` 表明，在自旋污染较小时，ROKS 结果与基于自旋非限制性自然轨道（UNO）行列式所得的结果几乎无法区分。因此，ORCA 也提供用 UNO 行列式计算自旋–自旋项的选项。

### ZFS 关键词
```{index} 零场分裂关键词
```

(tab:spectroscopyproperties.epr.d.keywords.block)=
:::{table} `%eprnmr` 块中与 ZFS 计算有关的输入关键词
| 关键词 | 选项 | 说明 |
|:----------------|:-----------------|:-------------------------------------------------|
| `dtensor` | `ss` | 计算自旋–自旋部分 |
| | `so` | 计算自旋–轨道部分 |
| | `ssandso` | 同时计算两部分 |
| `DSOC` | `qro` | 使用准限制性方法计算 SOC，必须与 `!UNO` 同用 |
| | `pk` | 使用 Pederson-Khanna 方法计算 SOC |
| | `cp` | 使用耦合微扰方法计算 SOC（默认） |
| | `cvw` | 使用 van Wüllen 方法计算 SOC |
| `DSS` | `direct` | 直接使用正则轨道计算自旋密度 |
| | `uno` | 使用由 UNO 得到的自旋密度 |
| | `quintet` | 使用 AUTOCI 五重态密度，见 {ref}`sec:spectroscopyproperties.epr.d.autoci` |
| `printEuler` | `true/false` | 是否通过 `orca_euler` 计算 Euler 角 |
:::

