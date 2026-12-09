```{index} 数值梯度, NumGrad
```

(sec:essentialelements.numericalgradients)=
# 数值梯度

若无可用的解析梯度，可用以下方式指定计算数值梯度：

```orca
! NumGrad
```

例如：

```orcainput
!CCSD(T) TZVPP
!Opt NumGrad

* int 0 1
C 0 0 0  0   0   0
O 1 0 0  1.2 0   0
H 1 2 0  1.1 120 0
H 1 2 3  1.1 120 180
*
```

:::{note}
-   请注意，数值梯度的计算开销很大。计算一次梯度所需的时间等于 6 $\times$（原子数）$\times$（一次单点计算所需的时间）。

-   数值梯度可在多进程作业中计算，每个位移点均可并行计算（见 {ref}`sec:essentialelements.parallel.calling` 节）。
:::


数值微分的各项设置也可调整：

```orca
%numgrad
  CentralDiff true # You should use two-sided numerical differentiation, but it 
                   # is possible to switch to one-sided numerical differentiation.
  DX 0.005         # Increment in Bohr for the differentiation.
  TransInvar  true # Take advantage of translation invariance
  Accuracy       2 # 2,4,6,8 - number of points used for numerical differentiation
end
```

:::{tip}
   - 高阶数值梯度的计算成本远高于常规的两点数值梯度，因为所需的位移计算次数是后者的两倍、三倍或四倍。
   - 选择高于 `4` 阶的精度通常不划算（计算时间显著增加，精度却仅略有提高）。
   - 对于 DFT，采用高于 `4` 阶的精度甚至可能适得其反，导致数值噪声累积。
   - 强烈建议避免使用 RIJCOSX（或其他引入额外网格的方法）计算高阶精度的梯度，因为数值噪声的影响超过了增加差分点数所带来的精度收益。
   - 高阶精度的数值梯度不能与 `CentralDiff false` 同时使用。
:::