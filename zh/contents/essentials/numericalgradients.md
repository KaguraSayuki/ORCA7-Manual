(sec:essentials.numericalgradients.numgrads)=
```{index} 数值梯度, NumGrad
```
# 数值梯度

若无解析梯度，可用简单输入关键词 `!NumGrad` 请求计算数值梯度。

```orca
!NumGrad
```

例如：

```orcainput
!CCSD(T) TZVPP
!Opt NumGrad

* Int 0 1
C 0 0 0  0   0   0
O 1 0 0  1.2 0   0
H 1 2 0  1.1 120 0
H 1 2 3  1.1 120 180
*
```

:::{note}
- 数值梯度的计算开销较大。计算一次梯度所需的时间等于 6 $\times$ 原子数 $\times$ 一次单点计算所需的时间。
- 可采用多进程模式计算数值梯度，对每个位移构型分别执行并行计算（见 {ref}`sec:essentials.parallel.calling`）。
:::

此外，可通过 `%numfreq` 块更改数值微分的各项设置：

```orca
%numgrad
  CentralDiff true # You should use two-sided numerical differentiation, but it
                   # is possible to switch to one-sided numerical differentiation.
  DX 0.005         # Increment in bohr for the differentiation.
  TransInvar true  # Take advantage of translation invariance
  Accuracy 2       # 2,4,6,8 - number of points used for numerical differentiation
end
```

:::{tip}
- 高阶精度数值梯度的开销远高于常规的两点数值梯度，因为所需的位移计算次数是后者的两倍、三倍或四倍。
- 将精度设为高于 `4` 的值通常得不偿失：计算时间显著增加，精度却仅略有提高。
- 对于 DFT，高于 `4` 的精度甚至可能适得其反，导致数值噪声累积。
- 强烈建议避免使用 RIJCOSX（或其他引入额外格点的方法）计算高阶精度梯度，因为数值噪声的影响会超过增加差分点数所带来的精度收益。
- 高阶精度数值梯度不能与 `CentralDiff false` 联用。
:::

(sec:essentials.numericalgradients.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.28}\Y{0.72}
:::
(tab:essentials.numericalgradients.keywords.simple)=
:::{flat-table} 数值梯度的简单输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `NumGrad`
  - 启用数值梯度计算

:::

:::{tabularcolumns} \Y{0.28}\Y{0.22}\Y{0.50}
:::
(tab:essentials.numericalgradients.keywords.block)=
:::{flat-table} 数值梯度的 `%numgrad` 块输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `CentralDiff`
  - `true`
  - 采用双边差分

* -
  - `false`
  - 采用单边差分

* - `DX`
  - `<real>`
  - 差分步长，以 bohr 为单位

* - `TransInvar`
  - `true`
  - 利用平移不变性

* -
  - `false`
  - 不利用平移不变性

* - `Accuracy`
  - `2`
  - 两点数值微分

* -
  - `4`
  - 四点数值微分

* -
  - `6`
  - 六点数值微分

* -
  - `8`
  - 八点数值微分

:::
