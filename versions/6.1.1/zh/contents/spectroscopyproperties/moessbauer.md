```{index} 穆斯堡尔谱
```

(sec:spectroscopyproperties.moessbauer)=
# 穆斯堡尔参数

$^{57}$Fe 穆斯堡尔谱探测原子核在 $I = \frac{1}{2}$ 基态与高于基态 14.4 keV 的 $I = \frac{3}{2}$ 激发态之间的跃迁。穆斯堡尔谱的重要特征包括同质异能移（$\delta$）和四极分裂（$\Delta E_\mathrm{Q}$）。理想化的谱图见 {numref}`fig:Moessbauer`。

(fig:Moessbauer)=
```{figure} ../../images/Moessbauer.*

理想化的穆斯堡尔谱，同时标出了同质异能移 $\delta$ 和四极分裂 $\Delta E_\mathrm{Q}$。
```

## 同质异能移
```{index} 同质异能移
```

同质异能移衡量 $\gamma$ 射线吸收能量相对于标准物质（通常为铁箔）的位移。它对核处电子密度敏感，可间接探测共价性及 3d 电子屏蔽作用的变化所引起的价轨道成键变化。因此，可用它探测铁的氧化态、自旋态和配位环境。

利用 DFT 方法可有效预测同质异能移和四极分裂。同质异能移与核处 s 电子密度直接相关，可由下式计算：

$$\delta = \alpha (\rho_0 - C) + \beta
$$ (eqn:MB_isomer_shift)

其中，$\alpha$ 是一个常数，取决于吸收过程中核电荷分布的变化，$\rho_0$ 为核处电子密度 {cite}`Neese2002Moessbauer`。通常选取一系列具有不同氧化态和自旋态的铁化合物，将实验同质异能移对理论计算的电子密度作线性回归，以确定常数 $\alpha$ 和 $\beta$。由于电子密度取决于所用的泛函和基组，每种组合均须单独拟合。文献已汇总多种方法的标定常数（$\alpha$、$\beta$ 和 $C$）。{cite}`roemelt2009moessbauer` 使用规模适中的基组进行 DFT 计算，通常可获得优于 0.10 mm s$^{-1}$ 的精度。

## 四极分裂
```{index} 四极分裂
```

四极分裂源于激发态的核四极矩与核处电场梯度之间的相互作用。核四极矩与激发态核电荷分布的非球形性有关。因此，四极分裂对配位环境和配合物的几何结构极为敏感。

四极分裂与核处**电场梯度**（EFG）张量的最大主分量成正比，可由下式计算：

$$\Delta E_\mathrm{Q} = \frac{1}{2}eQV_{zz} \left( 1+\frac{\eta^2}{3} \right)^{\frac{1}{2} }
$$ (eqn:MB_quadrupole_splitting)

其中，$e$ 为电子电荷，$Q$ 为 Fe 的核四极矩（约 0.16 barn）。$V_{xx}$、$V_{yy}$ 和 $V_{zz}$ 为电场梯度张量的主分量。$\eta$ 定义为

$$\eta = \left| \frac{V_{xx} - V_{yy} }{V_{zz} } \right|$$ (eqn:MB_eta)

它是按 $|V_{zz}| \geq |V_{yy}| \geq |V_{xx}|$ 选取坐标轴时的不对称参数。

电场梯度张量与超精细耦合的偶极贡献密切相关。两者的主要区别在于，电场梯度的计算使用电子密度而非自旋密度，且包含周围原子核的贡献。其计算式为

$$\begin{array}{l}
 V_{\mu \nu } \left( N \right)=-\sum\limits_{kl} { P_{kl} } \left\langle {\phi_{k} \left|{ r_{N}^{-5} \left({ 3\vec{{r} }_{N\mu } \vec{{r} }_{N\nu }
-\delta_{\mu \nu } r_{N}^{2} } \right)} \right|\phi_{l} } \right\rangle\\
\hspace{1.5cm}
+\sum\limits_{A\ne
N} { Z_{A} \vec{{R} }_{AN}^{-5} \left({ 3\vec{{R} }_{AN\mu } \vec{{R} }_{AN\nu }
-\delta_{\mu \nu } R_{AN}^{2} } \right)} \\
 \end{array}
$$ (eqn:248)

其中，$Z_{A}$ 为原子核 $A$ 的核电荷，$\vec{{R} }_{AN}$ 为长度为 $R_{AN}$、由原子核 $A$ 指向原子核 $N$ 的向量。$\mathrm{\mathbf{P} }$ 为一阶密度矩阵。

## 基本用法

以下示例计算铁中心的核处电子密度和四极分裂：

```orca
%eprnmr
  nuclei = all Fe {fgrad, rho}
end
```

使用 CP(PPP) 等含紧缩型基函数（即轨道指数较大的基函数）的基组时，可能需要提高铁原子的径向积分精度。自 ORCA 5.0 起，程序在构建网格时已考虑这一点，默认设置通常就能给出很好的结果。对于特别棘手的情况，可通过调整 ```%METHOD``` 中的 ```SPECIALGRIDINTACC``` 标志进一步提高精度（详见 {ref}`sec:essentialelements.numericalintegration.radgrid` 节）。

输出文件应包含以下几行，可从中直接读出计算所得的四极分裂和 RHO(0) 值（铁核处的电子密度）。将 RHO(0) 代入相应的线性方程（式 {eq}`eqn:MB_isomer_shift`）即可求得同质异能移。

```orca
Moessbauer quadrupole splitting parameter (proper coordinate system)
e**2qQ  = -0.406 MHz = -0.035 mm/s
eta     = 0.871
Delta-EQ=(1/2{e**2qQ}*sqrt(1+1/3*eta**2) = -0.227 MHz = -0.020 mm/s
RHO(0)=  11581.352209571 a.u.**-3   # the electron density at the Fe nucleus.
```

:::{Note}
-   按照同样的步骤，也可用 CASSCF 波函数计算穆斯堡尔参数。对于态平均 CASSCF 计算，后续的穆斯堡尔参数计算使用态平均密度。
:::

## 关键词
```{index} 穆斯堡尔谱关键词
```

与分子中特定原子核相关的性质（NMR 屏蔽、超精细耦合、四极耦合）共用同一套输入语法。先指定要计算性质的原子核，再在花括号内列出要求程序对这些核执行的操作。eprnmr 模块的完整关键词列表见 {ref}`sec:spectroscopyproperties.properties.eprnmr`。以下例子说明其用法：

```orca
%eprnmr
  nuclei = all O { aiso, adip, fgrad, shift, ist=17 }
end
```

这段输入选取分子中的所有氧原子，指定 $^{17}O$ 同位素，并要求计算各向同性和自旋偶极超精细耦合、电场梯度以及 NMR 屏蔽。

:::{warning}
同一行指定的所有原子核都将采用相同的同位素质量及其他参数！
:::


:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.2}\Y{0.3}\Y{0.3}\Y{0.2}
:::
(tab:spectroscopyproperties.moessbauer.keywords.block)=
:::{flat-table} `%eprnmr` 块中与穆斯堡尔参数计算有关的输入关键词
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词
  - 选择范围
  - 操作
  - 说明
* - `nuclei`
  - `all <type>`
  - 
  - 选取元素 `<type>` 的所有原子核
* - 
  - `i1,i2,i3...`
  - 
  - 选取原子 `i1`、`i2`、`i3`……（编号从 1 开始！）
* - 
  - 
  - `{ rho }`
  - 计算所选原子核处的电子密度
* - 
  - 
  - `{ fgrad }`
  - 计算所选原子核处的 EFG
* - 
  - 
  - `{ ist=<N> }`
  - 为所选原子核指定同位素 `<N>`
* - 
  - 
  - `{ QQQ=<N> }`
  - 将所选原子核的四极矩设为 `<N>`
* - 
  - 
  - `{ III=<N> }`
  - 将所选原子核的核自旋设为 `<N>`
* - 
  - 
  - `{ fgrad, rho, ist=57 }`
  - 对所选原子核指定多项操作的示例
:::

:::{raw} latex
\endgroup
:::
