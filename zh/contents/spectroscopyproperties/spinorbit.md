(sec:spectroscopyproperties.soc)=
```{index} 自旋–轨道耦合, SOMF, AMFI
```
# 自旋–轨道耦合算符

性质计算可采用多种自旋–轨道耦合算符 {cite}`neese2005jchemphys`。这些算符基于有效势和平均场方法，可通过 `%rel` 块设置各项参数。注意，SOMF 算符依赖于密度矩阵，因此不同计算（例如 CASSCF 与 MRCI）所用的算符本身就可能不同。

除非显式选择其他 SOC 算符，SOMF 积分默认沿用构造 SCF Fock 矩阵时的近似。例如，RIJK、RIJCOSX 和 RIJONX 的 SCF 计算分别使用 RIJK-SOMF、RIJCOSX-SOMF 和 RIJONX-SOMF。可通过显式指定 SOC 简单输入关键词，或设置 `%rel` 块中的 `SOCFlags`，覆盖自动选择。不存在一组固定的 `SOCFlags` 值能代表这种自动选择。

例如，可通过以下输入显式指定全解析 SOMF 算符：

```orca
%rel
  SOCType 3
  SOCFlags 1,4,4,0
end
```

这等价于简单输入关键词 `SOMF`。可用的简单输入关键词及其等价的 `%rel` 设置见 {numref}`tab:spectroscopyproperties.soc.keywords.simple`，各个 `%rel` 块选项见 {numref}`tab:spectroscopyproperties.soc.keywords.block`。关于 SOC 算符的详细讨论见 {cite}`neese2005jchemphys`。

AMFI-A 方法（已弃用）采用预先计算的原子密度，详情见 {cite}`ganyushin2013jcp`。

Breit-Pauli 自旋–轨道耦合算符为：

$$\hat{{H} }_{\text{SOC} } =\hat{{H} }_{\text{SOC} }^{\left( 1 \right)}
+\hat{{H} }_{\text{SOC} }^{\left( 2 \right)}$$ (eqn:spectroscopyproperties.soc.bpco)

其单电子和双电子贡献分别为

$$\hat{{H} }_{\text{SOC} }^{\left( 1 \right)} =\frac{\alpha^{2} }{2}\sum\limits_i
{\sum\limits_A { Z_{A} \frac{\left({ \mathrm{\mathbf{r} }_{i} -\mathrm{\mathbf{R} }_{A} } \right)\times \mathrm{\mathbf{p} }_{i} }{\left|{ \mathrm{\mathbf{r} }_{i} -\mathrm{\mathbf{R} }_{A} } \right|^{3} }\hat{{s} }_{i} } } \equiv \frac{\alpha
^{2} }{2}\sum\limits_i { \sum\limits_A { Z_{A} r_{iA}^{-3} { \mathrm{\mathbf{ \hat{l} }} }_{iA} \mathrm{\mathbf{\hat{{s} }} }_{i} } }
$$ (eqn:spectroscopyproperties.soc.bpco.1el)

$$\hat{{H} }_{\text{SOC} }^{\left( 2 \right)} =-\frac{\alpha^{2} }{2}\sum\limits_i
{\sum\limits_{j\ne i} { \frac{\left({ \mathrm{\mathbf{r} }_{i} -\mathrm{\mathbf{r} }_{j} } \right)\times \mathrm{\mathbf{p} }_{i} }{\left|{ \mathrm{\mathbf{r} }_{i} -\mathrm{\mathbf{r} }_{j} } \right|^{3} }\left({ \mathrm{\mathbf{\hat{{s} }} }_{i}
+2{\mathrm{\mathbf{\hat{s} }} }_{j} } \right)} }
$$ (eqn:spectroscopyproperties.soc.bpco.2el)

$$\hspace{2cm}
\equiv -\frac{\alpha^{2} }{2}\sum\limits_i
{\sum\limits_{j\ne i} { \mathrm{\mathbf{\hat{{l} }} }_{ij} r_{ij}^{-3} \left({\mathrm{\mathbf{\hat{{s} }} }_{i} +2\mathrm{\mathbf{\hat{{s} }} }_{j} } \right)} }
$$ (eqn:spectroscopyproperties.soc.bpco.2el.angular)

:::{note}
一种很有吸引力的做法是采用 Hess 等人提出的自旋–轨道平均场（SOMF）方法表示 SOC {cite}`hess1996cpl`。Schimmelpfennig 的 AMFI 程序广泛采用了这一方法 {cite}`schimmelpfennigAMFIprog`，Berning 等人 {cite}`berning2000molphys` 及文献 {cite}`neese2005jchemphys` 对它有详细讨论。在（正交归一的）单电子基中，SOMF 算符的矩阵元为：

$$\begin{array}{c}
 h_{pq}^{K;\text{SOC} } =\left({ p\left|{ \hat{{h} }_{K}^{1el-\text{SOC} } } \right|q}
\right) \\
 +\sum\limits_{rs} { P_{rs} } \left[{ \left({ pq\left|{ \hat{{g} }_{K}^{\text{SOC} } }
\right|rs} \right)-\frac{3}{2}\left({ pr\left|{ \hat{{g} }_{K}^{\text{SOC} } }
\right|sq} \right)-\frac{3}{2}\left({ sq\left|{ \hat{{g} }_{K}^{\text{SOC} } }
\right|pr} \right)} \right] \\
 \end{array}
$$ (eqn:spectroscopyproperties.soc.somf)

其中：

$$\hat{{h} }_{k}^{1el-\text{SOC} } \left({ \mathrm{\mathbf{r} }_{i} } \right)=\frac{\alpha
^{2} }{2}\sum\limits_i { \sum\limits_A { Z_{A} r_{iA}^{-3} { \mathrm{\mathbf{\hat{l} }} }_{iA;k} } }
$$ (eqn:spectroscopyproperties.soc.somf.1el)

$$\hat{{g} }_{k}^{\text{SOC} } \left({ \mathrm{\mathbf{r} }_{i,} \mathrm{\mathbf{r} }_{j} }
\right)=-\frac{\alpha^{2} }{2}\mathrm{\mathbf{\hat{{l} }} }_{ij;k} r_{ij}^{-3}
$$ (eqn:spectroscopyproperties.soc.somf.2el)

$\mathrm{\mathbf{\hat{l} }}_{iA} =(\mathrm{\mathbf{\hat{r} }}_{i} -\mathrm{\mathbf{R} }_{A}
)\times \mathrm{\mathbf{\hat{p} }}_{i}$ 是第 $i$ 个电子相对于核 $A$ 的角动量。矢量 $\mathrm{\mathbf{\hat{r} }}_{iA} ={\mathrm{\mathbf{\hat{r} }} }_{i} -\mathrm{\mathbf{R} }_{A}$ 的模为 $r_{iA}$，表示第 $i$ 个电子相对于原子 $A$ 的位置。类似地，模为 $r_{ij}$ 的矢量 ${\mathrm{\mathbf{\hat{r} }} }_{ij} =\mathrm{\mathbf{\hat{r} }}_{i} -\mathrm{\mathbf{\hat{r} }}_{j}$ 表示第 $i$ 个电子相对于电子 $j$ 的位置，$\mathrm{\mathbf{\hat{l} }}_{ij} =(\mathrm{\mathbf{\hat{r} }}_{i}
-\mathrm{\mathbf{\hat{r} }}_{j} )\times \mathrm{\mathbf{\hat{p} }}_{i}$ 是它相对于该电子的角动量。**P** 是电子基态的电荷密度矩阵（$P_{pq} =\left\langle { 0SS\left|{E_{q}^{p} } \right|0SS} \right\rangle$，其中 $E_{q}^{p} =a_{p\beta }^{+}
a_{q\beta } +a_{p\alpha }^{+} a_{q\alpha }$，$a_{p\sigma }^{+}$ 和 $a_{q\sigma }$ 分别为通常的费米子产生和湮灭算符）。
:::

精确处理这一算符十分困难，因此通常引入平均场和/或有效势方法，将其写成有效单电子算符：

$$\hat{{H} }_{\text{SOC} } \cong \sum\limits_i { \mathrm{\mathbf{\hat{{h} }} }_{i}^{\left({\text{eff} } \right)} \mathrm{\mathbf{\hat{{s} }} }_{i} }
$$ (eqn:spectroscopyproperties.soc.effective)

最简单的近似是只使用单电子部分，并将核电荷视为可调参数。将核电荷从真实值适当调低，旨在以平均方式计入电子对核电荷的屏蔽。我们的程序采用 Koseki 等人的有效核电荷（{cite}`schmidt1992phys,koseki1995phys,koseki1998phys`）。这一近似引入的误差通常小于 10%，但有时较大，个别情况下可接近 20%。该近似对第一行主族元素和第一过渡系元素（2p 和 3d 元素）效果最好，对更重的元素则不可靠。

更好的近似是准确计入双电子项。略去推导细节，其情形与 Hartree-Fock（或密度泛函）理论类似，同样得到库仑、交换和相关项。用局域 DFT 计算的相关项很小，可以放心忽略；也可选择计入，计算开销不大。库仑项是仅次于单电子项的第二大贡献，精确计算成本很高。在库仑部分，自旋–他轨道相互作用（双电子部分中的第二项）没有贡献，只需处理自旋–自身轨道贡献。由于精确计算通常过于昂贵，建议采用 RI 或半数值近似：两者效率高得多，误差极小（例如在 g 张量计算中通常不超过 1 ppm）。其中 RI 的计算效率更高。即使前面的 SCF 计算未采用任何形式的 RI，也必须指定辅助基组才能使用 RI 近似。对库仑项采用单中心近似会引入大得多的误差。全数值方法既慢，精度也较低，不推荐使用。

自旋–自身轨道与自旋–他轨道相互作用对交换项均有贡献。通过 `Flag 3 = 3` 启用的平均场近似计入这两项。由于积分和密度矩阵元均为短程量，单中心近似对交换项的效果远好于对库仑项的效果。与库仑项结合后，即可得到精度很高且计算成本低的 SOC 算符。下文介绍更完整的交换处理方法。DFT-Veff 算符没有处理交换中的自旋–他轨道部分，因而产生明显误差（相较于 HF，局域 DFT 对自旋–自身轨道相互作用交换贡献的低估约为 10%，但这并非主要误差来源）。值得注意的是，在 SOMF 算符的精确解析计算中，自旋–他轨道相互作用恰为自旋–自身轨道相互作用的 -2 倍。因此在 DFT 框架中，只需将 DFT 交换项反号，就能得到*好得多*的 SOC 算符！可通过 `Flag 3 = 2` 启用这一处理。

(sec:spectroscopyproperties.soc.intapproxsomf)=
## SOMF 的积分近似

SOMF 近似将双电子自旋–轨道相互作用化为依赖于密度矩阵的有效单电子算符。余下的类库仑和类交换贡献可用不同的积分近似计算。以下实现采用与 SCF 计算相同的积分策略：

- **`RIJK-SOMF`** 对类库仑贡献和类交换贡献均采用恒等分解近似，分别为 RI-J 和 RI-K。
- **`RIJCOSX-SOMF`** 对类库仑贡献使用 RI-J，对类交换贡献使用球链（COSX）半数值近似。
- **`RIJONX-SOMF`** 对类库仑贡献使用 RI-J，对类交换贡献作解析计算，不采用 RI-K 或 COSX 近似。

这些方法在各自的积分近似下保留完整的交换贡献，没有像 `RI-SOMF(1X)` 那样将其限制为单中心积分。作为比较，`SOMF` 对库仑和交换贡献均作解析计算，而 `RI-SOMF(1X)` 将 RI-J 与单中心交换近似结合使用。

**自动选择。** 除非用户指定特定的 SOC 算符，ORCA 会选择与 SCF 积分处理方式对应的 SOMF 积分近似。因此，使用 `RIJK`、`RIJCOSX` 或 `RIJONX` 的 SCF 计算分别会选用 `RIJK-SOMF`、`RIJCOSX-SOMF` 或 `RIJONX-SOMF`。库仑和交换均作全解析处理时对应 `SOMF`。可用相应的简单输入关键词（如 `RIJK-SOMF`）覆盖自动选择，也可在 `%rel` 中显式指定全部四个 `SOCFlags` 标志值。

所有基于 RI 的变体都需要用于库仑贡献的适当辅助基组，`RIJK-SOMF` 还需要适用于 RI-K 的辅助基组。如果 SCF 计算尚未提供所需辅助基组，就必须另行指定。可用关键词及其等价的 `%rel` 设置汇总于 {numref}`tab:spectroscopyproperties.soc.keywords.simple`。

(sec:spectroscopyproperties.soc.exclatomiccenters)=
## 排除原子中心的贡献

在 ORCA 中，可修改自旋–轨道耦合算符，以排除用户指定原子的贡献。例如，可用这种方法定量分析配体对零场分裂（ZFS）的贡献。应用实例见文献 {cite}`suturina2015inorgchem`。

下面以三重态氧分子的 ZFS 为例，计算其中的 SOC 贡献。首先使用以下输入进行常规 ZFS 计算，计入两个氧原子。这里须使用有效核电荷算符，因为已实现的 SOC 算符中只有一部分支持按原子中心分解贡献。

```orcainput
! def2-TZVP def2-TZVP/C

%casscf 
  Nel 8
  NOrb 6
  Mult 3,1
  NRoots 1,3
  rel 
    DoSOC true
  end
end

%rel
  SOCType 1
end

*XYZ 0 3
O 0 0 0
O 0 0 1.207
*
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
## 关键词

:::{tabularcolumns} \Y{0.20}\Y{0.10}\Y{0.15}\Y{0.15}\Y{0.40}
:::
(tab:spectroscopyproperties.soc.keywords.simple)=
:::{flat-table} 选择 SOC 算符的简单输入关键词及其等价的 `%rel` 块设置
:header-rows: 1
:class: footnotesize

* - 关键词
  - `SOCType`
  - `SOCFlags`
  - `SOCMaxCenter`
  - 说明

* - `ZEFF-SOC`
  - `1`
  -
  -
  - 有效核电荷近似

* - `SOMF`
  - `3`
  - `1,4,4,0`
  - `4`
  - 库仑和交换贡献均采用全解析计算

* - `RIJONX-SOMF`
  - `3`
  - `1,3,4,0`
  - `4`
  - 库仑贡献采用 RI-J，交换贡献采用全解析计算

* - `RIJK-SOMF`
  - `3`
  - `1,3,5,0`
  - `4`
  - 库仑贡献采用 RI-J，交换贡献采用 RI-K

* - `RIJCOSX-SOMF`
  - `3`
  - `1,3,6,0`
  - `4`
  - 库仑贡献采用 RI-J，交换贡献采用 COSX

* - `SOMF(1X)`
  - `3`
  - `1,2,3,0`
  - `4`
  - 半数值库仑贡献与单中心交换贡献

* - `RI-SOMF`
  - `3`
  - `1,3,3,0`
  - `4`
  - `RI-SOMF(1X)` 的别名

* - `RI-SOMF(1X)`
  - `3`
  - `1,3,3,0`
  - `4`
  - 库仑贡献采用 RI-J，交换贡献采用单中心近似

* - `SOMF(4X)`
  - `3`
  - `1,2,4,0`
  - `4`
  - 库仑贡献采用半数值计算，交换贡献采用全解析计算

* - `RI-SOMF(4X)`
  - `3`
  - `1,3,4,0`
  - `4`
  - 库仑贡献采用 RI-J，交换贡献采用全解析计算；等价于 `RIJONX-SOMF`

* - `VEFF-SOC`
  - `3`
  - `1,3,1,1`
  - `4`
  - 有效势包含 RI-J 库仑、局域 X-alpha 交换及局域 DFT 相关贡献

* - `VEFF(-2X)-SOC`
  - `3`
  - `1,3,2,1`
  - `4`
  - 有效势与 `VEFF-SOC` 相同，但将局域交换贡献反号

* - `AMFI`
  - `3`
  - `1,4,3,0`
  - `1`
  - 采用单中心积分的原子平均场近似

:::

若未显式选择 SOC 算符，程序会根据 SCF 计算的积分处理方式自动选择 SOMF 积分近似。详见 {ref}`sec:spectroscopyproperties.soc.intapproxsomf`。

:::{tabularcolumns} \Y{0.18}\Y{0.22}\Y{0.16}\Y{0.44}
:::
(tab:spectroscopyproperties.soc.keywords.block)=
:::{flat-table} `%rel` 块中与构造自旋–轨道耦合算符有关的关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 子选项
  - 说明

* - {cspan}`3` **SOC 算符的选择**

* - `SOCType`
  - `0`
  -
  - 不使用自旋–轨道耦合算符

* -
  - `1`
  -
  - 有效核电荷近似

* -
  - `2`
  -
  - 已弃用

* -
  - `3`
  -
  - 默认：平均场/有效势算符

* -
  - `4`
  -
  - 已弃用

* - {cspan}`3` **平均场/有效势算符的构造**

* - `SOCFlags`
  - `1,4,4,0`
  -
  - 全解析 SOMF 算符的设置示例。四个标志依次指定单电子、库仑、交换和相关贡献的处理方式。仅对 `SOCType 3` 有效；若未显式指定，则自动选择积分近似。

* -
  - Flag 1
  -
  - *单电子贡献*

* -
  -
  - `0`
  - 忽略单电子贡献

* -
  -
  - `1`
  - 计入单电子贡献

* -
  - Flag 2
  -
  - *库仑贡献*

* -
  -
  - `0`
  - 忽略库仑贡献

* -
  -
  - `1`
  - 全数值计算（不推荐）

* -
  -
  - `2`
  - 半数值计算

* -
  -
  - `3`
  - 恒等分解近似（RI-J）

* -
  -
  - `4`
  - 全解析计算

* -
  - Flag 3
  -
  - *交换贡献*

* -
  -
  - `0`
  - 忽略交换贡献

* -
  -
  - `1`
  - 局域 X-alpha 交换近似

* -
  -
  - `2`
  - 反号的局域 X-alpha 交换近似

* -
  -
  - `3`
  - 解析单中心交换积分，计入自旋–他轨道相互作用

* -
  -
  - `4`
  - 全解析交换积分

* -
  -
  - `5`
  - 交换项采用恒等分解近似（RI-K）

* -
  -
  - `6`
  - 交换项采用球链近似（COSX）

* -
  - Flag 4
  -
  - *相关贡献*

* -
  -
  - `0`
  - 忽略局域 DFT 相关

* -
  -
  - `1`
  - 使用 VWN5 计入局域 DFT 相关

* - `Xalpha`
  - `0.7`
  -
  - 局域交换近似的默认 X-alpha 参数（`SOCFlags` 的 Flag 3 = `1` 或 `2`）

* - `SOCMaxCenter`
  - `4`
  -
  - 默认值：积分中包含的原子中心数上限。对于 `4` 以外的取值，各部分实现尚不完全一致；常规 SOMF 计算建议保留 `4`。

* -
  - `1`
  -
  - 将积分限制为单中心贡献，与 AMFI 近似相同

* - {cspan}`3` **有效核电荷**

* - `Zeff[Z]`
  - `0.0`
  -
  - 原子序数为 `Z` 的元素的有效核电荷示例值。对 `SOCType 1` 生效。例如，`Zeff[26] 0.0` 将铁的有效核电荷设为零。

* - {cspan}`3` **排除原子中心**

* - `SOCOff`
  - `0,5`
  -
  - 要排除其 SOC 贡献的原子索引列表示例。原子索引从零开始。适用于支持按单个原子中心分解贡献的 SOC 算符。

:::

:::{tabularcolumns} \Y{0.18}\Y{0.22}\Y{0.16}\Y{0.44}
:::
(tab:spectroscopyproperties.soc.keywords.casscf)=
:::{flat-table} `%casscf` 块中与自旋–轨道耦合计算有关的关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 子选项
  - 说明

* - {cspan}`3` **相对论设置：rel 子块**

* - `rel` ... `end`
  -
  -
  - 打开和关闭相对论设置子块

* -
  - `DoSOC`
  - `true`
  - 启用自旋–轨道耦合计算

:::