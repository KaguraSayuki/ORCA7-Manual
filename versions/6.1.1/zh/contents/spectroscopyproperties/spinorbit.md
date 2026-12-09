```{index} 自旋–轨道耦合, SOMF, AMFI
```

(sec:spectroscopyproperties.soc)=
# 自旋–轨道耦合算符

性质计算可采用多种自旋–轨道耦合算符 {cite}`neese2005jchemphys`。这些算符基于有效势和平均场方法，可通过 `%rel` 块设置各项参数。注意，SOMF 算符依赖于密度矩阵，因此不同计算（例如 CASSCF 与 MRCI）所用的算符本身就可能不同。

**注意**：ORCA 5.0 中的默认设置略有调整，见下文的 `SOCFlags`。

```orca
%rel
     # ---------------------------------------------------
     # SPIN ORBIT COUPLING OPERATORS
     # ---------------------------------------------------
     SOCType 0  # none
             1  # effective nuclear charge
             2  # DEPRECATED
             3  # mean-field/effective potential (default)
             4  # DEPRECATED
     # ---------------------------------------------------
     # Flags for construction of potential; operative
     # only for SOCType 3.
     # ---------------------------------------------------
     SOCFlags 1,4,3,0 # default if nothing is specified
                      # 1,3,3,0 default if RI is applied and AuxJ available
                      # e.g. when using !RIJCOSX (default for DFT) or !RIJONX     
     # Flag 1 = 0 - do not include 1-electron terms
     #        = 1 - do include 1-electron terms
     # Flag 2 = 0 - do not include Coulomb terms
     #        = 1 - compute Coulomb terms fully numeric
     #        = 2 - compute Coulomb term seminumeric
     #        = 3 - compute Coulomb term with RI approx
     #        = 4 - compute Coulomb term exactly
     # Flag 3 = 0 - do not include exchange terms
     #        = 1 - do include local X-alpha exchange
     #              the X-Alpha parameter can be chosen via
     #              % rel Xalpha 0.7 (default)
     #        = 2 - same as 1 but with sign reversed
     #        = 3 - exchange via one-center exact
     #              integrals including the spin-other
     #              orbit interaction
     #        = 4 - all exchange terms full analytic
     #              (this is expensive)
     # Flag 4 = 0 - do not include DFT local correlation
     #              terms
     #        = 1 - do include local DFT correlation (here
     #              this is done with VWN5)
     #
     SOCMaxCenter 4 # max. number of centers to include in
                    # the integrals (not fully consistently
                    # implemented yet; better leave equal to 4)
     #  The following simple input equivalents can also be used:
     #  SOMF(1X)      = SOCType 3, SOCFlags 1,2,3,0 and SOCMaxCenter 4
     #  RI-SOMF(1X)   = SOCType 3, SOCFlags 1,3,3,0 and SOCMaxCenter 4
     #  VEFF-SOC      = SOCType 3, SOCFlags 1,3,1,1 and SOCMaxCenter 4
     #  VEFF(-2X)-SOC = SOCType 3, SOCFlags 1,3,2,1 and SOCMaxCenter 4
     #  AMFI          = SOCType 3, SOCFlags 1,4,3,0 and SOCMaxCenter 1
     #  NOTE: If you choose the RI option you need to specify an auxiliary basis
     #        set even if the underlying SCF calculation does not make use of any
     #        from of RI!
     # -----------------------------------------------
     # For the effective nuclear charge SOC operator
     # the nuclear charges can be adjusted.
     # -----------------------------------------------
     Zeff[26] 0.0   # set the effective nuclear charge
                    # of iron (Z = 26) to zero
     # -----------------------------------------------
     # Neglecting SOC contributions from particular
     # atoms
     # -----------------------------------------------
     SOCOff 0,5     # turn off the SOC for atoms 0 and 5
                    # this makes sense if the SOC operator
                    # has only one center contributions
                    # (e.g. effective nuclear charge)
```

等效的简单输入关键词列于 {numref}`tab:spectroscopyproperties.soc.keywords.simple`，详见文献 {cite}`neese2005jchemphys`。关于使用预先计算的原子密度的 AMFI-A 方法（已弃用），详见文献 {cite}`ganyushin2013jcp`。

Breit-Pauli 自旋–轨道耦合算符为：

$$\hat{{H} }_{\text{SOC} } =\hat{{H} }_{\text{SOC} }^{\left( 1 \right)}
+\hat{{H} }_{\text{SOC} }^{\left( 2 \right)}$$

其单电子和双电子贡献分别为

$$\hat{{H} }_{\text{SOC} }^{\left( 1 \right)} =\frac{\alpha^{2} }{2}\sum\limits_i
{\sum\limits_A { Z_{A} \frac{\left({ \mathrm{\mathbf{r} }_{i} -\mathrm{\mathbf{R} }_{A} } \right)\times \mathrm{\mathbf{p} }_{i} }{\left|{ \mathrm{\mathbf{r} }_{i} -\mathrm{\mathbf{R} }_{A} } \right|^{3} }\hat{{s} }_{i} } } \equiv \frac{\alpha
^{2} }{2}\sum\limits_i { \sum\limits_A { Z_{A} r_{iA}^{-3} { \mathrm{\mathbf{ \hat{l} }} }_{iA} \mathrm{\mathbf{\hat{{s} }} }_{i} } }
$$ (eqn:240)

$$\hat{{H} }_{\text{SOC} }^{\left( 2 \right)} =-\frac{\alpha^{2} }{2}\sum\limits_i
{\sum\limits_{j\ne i} { \frac{\left({ \mathrm{\mathbf{r} }_{i} -\mathrm{\mathbf{r} }_{j} } \right)\times \mathrm{\mathbf{p} }_{i} }{\left|{ \mathrm{\mathbf{r} }_{i} -\mathrm{\mathbf{r} }_{j} } \right|^{3} }\left({ \mathrm{\mathbf{\hat{{s} }} }_{i}
+2{\mathrm{\mathbf{\hat{s} }} }_{j} } \right)} }
$$ (eqn:241)

$$\hspace{2cm}
\equiv -\frac{\alpha^{2} }{2}\sum\limits_i
{\sum\limits_{j\ne i} { \mathrm{\mathbf{\hat{{l} }} }_{ij} r_{ij}^{-3} \left({\mathrm{\mathbf{\hat{{s} }} }_{i} +2\mathrm{\mathbf{\hat{{s} }} }_{j} } \right)} }
$$ (eqn242)

:::{note}
一种很有吸引力的做法是采用 Hess 等人提出的自旋–轨道平均场（SOMF）方法表示 SOC {cite}`hess1996cpl`。Schimmelpfennig 的 AMFI 程序广泛采用了这一方法 {cite}`schimmelpfennigAMFIprog`，Berning 等人 {cite}`berning2000molphys` 及文献 {cite}`neese2005jchemphys` 对它有详细讨论。在（正交归一的）单电子基中，SOMF 算符的矩阵元为：

$$\begin{array}{c}
 h_{rs}^{K;\text{SOC} } =\left({ p\left|{ \hat{{h} }_{K}^{1el-\text{SOC} } } \right|q}
\right) \\
 +\sum\limits_{rs} { P_{rs} } \left[{ \left({ pq\left|{ \hat{{g} }_{K}^{\text{SOC} } }
\right|rs} \right)-\frac{3}{2}\left({ pr\left|{ \hat{{g} }_{K}^{\text{SOC} } }
\right|sq} \right)-\frac{3}{2}\left({ sq\left|{ \hat{{g} }_{K}^{\text{SOC} } }
\right|pr} \right)} \right] \\
 \end{array}
$$ (eqn:257)

以及：

$$\hat{{h} }_{k}^{1el-\text{SOC} } \left({ \mathrm{\mathbf{r} }_{i} } \right)=\frac{\alpha
^{2} }{2}\sum\limits_i { \sum\limits_A { Z_{A} r_{iA}^{-3} { \mathrm{\mathbf{\hat{l} }} }_{iA;k} } }
$$ (eqn:258)

$$\hat{{g} }_{k}^{\text{SOC} } \left({ \mathrm{\mathbf{r} }_{i,} \mathrm{\mathbf{r} }_{j} }
\right)=-\frac{\alpha^{2} }{2}\mathrm{\mathbf{\hat{{l} }} }_{ij;k} r_{ij}^{-3}
$$ (eqn:259)

$\mathrm{\mathbf{\hat{l} }}_{iA} =(\mathrm{\mathbf{\hat{r} }}_{i} -\mathrm{\mathbf{R} }_{A}
)\times \mathrm{\mathbf{\hat{p} }}_{i}$ 是第 $i$ 个电子相对于原子核 $A$ 的角动量。向量 $\mathrm{\mathbf{\hat{r} }}_{iA} ={\mathrm{\mathbf{\hat{r} }} }_{i} -\mathrm{\mathbf{R} }_{A}$ 的模为 $r_{iA}$，表示第 $i$ 个电子相对于原子 $A$ 的位置。同理，向量 ${\mathrm{\mathbf{\hat{r} }} }_{ij} =\mathrm{\mathbf{\hat{r} }}_{i} -\mathrm{\mathbf{\hat{r} }}_{j}$ 的模为 $r_{ij}$，表示第 $i$ 个电子相对于电子 $j$ 的位置，$\mathrm{\mathbf{\hat{l} }}_{ij} =(\mathrm{\mathbf{\hat{r} }}_{i}
-\mathrm{\mathbf{\hat{r} }}_{j} )\times \mathrm{\mathbf{\hat{p} }}_{i}$ 是前者相对于后者的角动量。**P** 是电子基态的电荷密度矩阵（$P_{pq} =\left\langle { 0SS\left|{E_{q}^{p} } \right|0SS} \right\rangle$，其中 $E_{q}^{p} =a_{p\beta }^{+}
a_{q\beta } +a_{p\alpha }^{+} a_{q\alpha }$，$a_{p\sigma }^{+}$ 和 $a_{q\sigma }$ 分别为通常的费米子产生算符和湮灭算符）。
:::

精确处理这一算符十分困难，因此通常引入平均场和/或有效势方法，将其写成有效单电子算符：

$$\hat{{H} }_{\text{SOC} } \cong \sum\limits_i { \mathrm{\mathbf{\hat{{h} }} }_{i}^{\left({\text{eff} } \right)} \mathrm{\mathbf{\hat{{s} }} }_{i} }
$$ (eqn:243)

最简单的近似是只使用单电子部分，并将核电荷视为可调参数。将核电荷从真实值适当调低，旨在以平均方式计入电子对核电荷的屏蔽。我们的程序采用 Koseki 等人的有效核电荷（{cite}`schmidt1992phys,koseki1995phys,koseki1998phys`）。这一近似引入的误差通常小于 10%，但有时较大，个别情况下可接近 20%。该近似对第一行主族元素和第一过渡系元素（2p 和 3d 元素）效果最好，对更重的元素则不可靠。

更好的近似是准确计入双电子项。略去推导细节，其情形与 Hartree-Fock（或密度泛函）理论类似，同样得到库仑、交换和相关项。用局域 DFT 计算的相关项很小，可以放心忽略；也可选择计入，计算开销不大。库仑项是仅次于单电子项的第二大贡献，精确计算成本很高。在库仑部分，自旋–他轨道相互作用（双电子部分中的第二项）没有贡献，只需处理自旋–自身轨道贡献。由于精确计算通常过于昂贵，建议采用 RI 或半数值近似：两者效率高得多，误差极小（例如在 g 张量计算中通常不超过 1 ppm）。其中 RI 的计算效率更高。即使前面的 SCF 计算未采用任何形式的 RI，也必须指定辅助基组才能使用 RI 近似。对库仑项采用单中心近似会引入大得多的误差。全数值方法既慢，精度也较低，不推荐使用。

交换项包含自旋–自身轨道和自旋–其他轨道两种相互作用的贡献。通过 `Flag 3 = 3` 启用的平均场近似同时考虑了这两种贡献。由于积分和密度矩阵元都具有短程性，单中心近似对交换项的效果远好于对库仑项的效果。将这一交换项与库仑项结合，可得到非常准确的 SOC 算符，推荐使用。DFT-Veff 算符未处理交换项中的自旋–其他轨道部分，因而会产生显著误差（此外，与 HF 相比，局域 DFT 对自旋–自身轨道相互作用的交换贡献低估约 10%，但这并非主要误差来源）。值得注意的是，在精确解析计算 SOMF 算符时，自旋–其他轨道相互作用恰为自旋–自身轨道相互作用的 −2 倍。因此，在 DFT 框架下，只需将 DFT 交换项反号，即可得到准确性*高得多*的 SOC 算符！通过 ` Flag 3 = 2` 可启用此选项。

## 排除原子中心的贡献

在 ORCA 中，可修改自旋–轨道耦合算符，以排除用户指定原子的贡献。例如，可用这种方法定量分析配体对零场分裂（ZFS）的贡献。应用实例见文献 {cite}`suturina2015inorgchem`。

下面以三重态氧分子的 ZFS 为例，计算其中的 SOC 贡献。首先使用以下输入进行常规 ZFS 计算，计入两个氧原子。这里须使用有效核电荷算符，因为已实现的 SOC 算符中只有一部分支持按原子中心分解贡献。

```{literalinclude} ../../orca_working_input/C06S25_511.inp
:language: orca
```

算得的 D 参数约为 2.573 cm$^{-1}$。第二次计算中排除第一个氧原子的贡献，为此将 `%rel` 块修改如下。

```orca
%rel
    SOCType 1
    SOCOff 0
    end
```

此时算得的 D 参数约为 0.643 cm$^{-1}$，与前一次计算结果的一半有明显差异，说明非加和效应很重要。除有效核电荷算符外，也可采用前述 AMFI-A 算符。该算符基于预先计算的原子密度，因此对于有效核电荷算符已不可靠的较重元素，可能更为合适。此方法除上述 CASSCF 计算外，还可用于 DFT、MRCI 和 ROCIS 计算。

(sec:spectroscopyproperties.soc.keywords)=
## 简单输入关键词

:::{raw} latex
\begingroup
\footnotesize
:::
(tab:spectroscopyproperties.soc.keywords.simple)=
:::{flat-table} 选择 SOC 算符处理方式的简单输入关键词及其等效的 `%rel` 块设置
:header-rows: 1
:class: footnotesize
* - 关键词
  - `SOCType`
  - `SOCFlags`
  - `SOCMaxCenter`
* - `ZEFF-SOC`
  - 1
  -
  -
* - `SOMF`
  - 3
  - 1,4,4,0
  - 4
* - `SOMF(1X)`
  - 3
  - 1,2,3,0
  - 4
* - `RI-SOMF`
  - 3
  - 1,3,3,0 
  - 4
* - `RI-SOMF(1X)`
  - 3
  - 1,3,3,0 
  - 4
* - `SOMF(4X)`
  - 3
  - 1,2,4,0
  - 4
* - `RI-SOMF(4X)`
  - 3
  - 1,3,4,0
  - 4
* - `VEFF-SOC`
  - 3
  - 1,3,1,1
  - 4
* - `VEFF(-2X)-SOC`
  - 3
  - 1,3,2,1
  - 4
* - `AMFI`
  - 3
  - 1,4,3,0
  - 1
:::
:::{raw} latex
\endgroup
:::