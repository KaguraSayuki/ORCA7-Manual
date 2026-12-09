```{index} 限制性开壳层微扰理论（ROPT2）
```

(sec:modelchemistries.ropt2)=
# 限制性开壳层微扰理论（CSF-ROPT2）
本节介绍二阶限制性开壳层微扰理论（CSF-ROPT2）及其在 `orca_mp2` 模块中的实现。


(sec:modelchemistries.ropt2.theory)=
## 理论
二阶限制性开壳层微扰理论（ROPT2）可用于通过 [CSF-ROHF 方法](sec:modelchemistries.hftype.rohf)获得的任意组态态函数（CSF）波函数。
该方法以较低的计算成本补回 ROHF 波函数中缺失的动态相关。


该方法采用 Dyall 哈密顿算符，并将其分解为活性部分和非活性部分：


$$ 
\hat{H}_{Dyall} = \hat{H}_{inact} + \hat{H}_{act}
$$ (eqn:modelchemistries.ropt2.dyall)

$$
\hat{H}_{inact} = \sum_{i}^{DOMOs} F^{C}_{ii}\hat{E}^{i}_{i} + \sum_{a}^{VMOs}F^{C}_{aa}\hat{E}^{a}_{a} + C
$$ (eqn:modelchemistries.ropt2.inact)

$$
C = 2 \sum_{i}^{DOMOs}h_{ii} + \sum_{i,j}^{DOMOs} [2(ii|jj) - (ij|ij)] - 2\sum_{i}^{DOMOs}F^{C}_{ii}
$$ (eqn:modelchemistries.ropt2.const)

$$
\hat{H}_{act} = \sum_{t,u}^{SOMOs} h^{eff}_{tu} \hat{E}^{t}_{u} + \frac{1}{2} \sum_{t,u,v,w}^{SOMOs} (tu|vw) (\hat{E}^{t}_{u}\hat{E}^{v}_{w} - \delta_{vu}\hat{E}^{t}_{w})
$$ (eqn:modelchemistries.ropt2.act)

上式中，$h_pq$ 为单电子积分，$(pq|rs)$ 为双电子积分，$\delta_{pq}$ 为 Kronecker δ，$\hat{E}^{p}_{q}$ 为单重态激发算符。
算符 $F^{C}_{pq}$ 的表达式为：

$$
F_{pq}^{C} = h_{pq} + \sum_{i}^{DOMOs}[2(pq|ii) - (pi|qi)] + \sum_{I}^{N_{open}} \sum_{t \in I}\left[(pq|tt) - \frac{1}{2}(pt|qt)\right]
$$ (eqn:modelchemistries.ropt2.fock)

$h_{eff}$ 定义为：

$$
h_{eff} = h_{tu} + \sum_{i}^{DOMOs} [2(tu|ii) - (ti|ui)]
$$ (eqn:modelchemistries.ropt2.heff)

对 Dyall 哈密顿算符按子空间分块，即可定义零阶哈密顿算符：

$$
\hat{H}_{0} = \hat{P}_{ROHF} \hat{H}_{Dyall} \hat{P}_{ROHF} + \hat{P}_{CAS - 1} \hat{H}_{Dyall} \hat{P}_{CAS-1} + \sum_{k,l}\hat{P}_{S_{l}^{(k)}} \hat{H}_{Dyall} \hat{P}_{S_{l}^{(k)}}
$$ (eqn:modelchemistries.ropt2.zeroth)

其中，$\hat{P}_{ROHF}$ 是投影到 CSF-ROHF 空间的算符，$\hat{P}_{CAS-1}$ 是投影到互补 CAS 空间的算符，该空间由 CSF-ROHF 参考态的单占分子轨道（SOMO）张成；
$\hat{P}_{S_{l}^{(k)}}$ 是投影到微扰子空间 $S_{l}^{(k)}$ 的算符。

一阶修正波函数用各 $S_{l}^{(k)}$ 空间中的微扰函数展开。二阶能量校正为：

$$
E_{ext}^{(2)} = - \sum_{\mu} \frac{\left\langle {\Psi^{(0)} \left|{ \hat{H} } \right|\Psi_{\mu}^{(k)}} \right\rangle \left\langle {\Psi_{\mu}^{(k)} \left|{ \hat{H} } \right|\Psi^{(0)}} \right\rangle}{E_{\mu}^{(0)}-E^{(0)}}
$$ (eqn:modelchemistries.ropt2.energy)

在各微扰子空间内分别将 $\hat{H_{0}}$ 对角化，即可得到相应的微扰函数 $\left|\Psi_{\mu}^{(k)} \right\rangle$。各子空间的定义见 {numref}`tab:modelchemistries.ropt2.perturbers`。

:::
(tab:modelchemistries.ropt2.perturbers)=
:::{list-table} 各微扰类别的微扰函数定义
:header-rows: 1
* - 子空间
  - 微扰算符
* - $S_{ijab}^{(0)}$
  - $\hat{V}_{ijab}^{(0)} = \hat{E}^{i}_{a}\hat{E}^{j}_{b}$
* - $S_{ija}^{(+1)}$
  - $\hat{V}_{ija}^{(+1)} = \hat{E}^{i}_{a}\hat{E}^{j}_{t}$
* - $S_{iab}^{(-1)}$
  - $\hat{V}_{iab}^{(-1)} = \hat{E}^{i}_{a}\hat{E}^{t}_{b}$
* - $S_{ij}^{(+2)}$
  - $\hat{V}_{ij}^{(+2)} = \hat{E}^{i}_{t}\hat{E}^{j}_{u}$
* - $S_{ab}^{(-2)}$
  - $\hat{V}_{ab}^{(-2)} = \hat{E}^{t}_{a}\hat{E}^{u}_{b}$
* - $S_{ia}^{(0)}$
  - $\hat{V}_{ia}^{(0)} = \hat{E}^{i}_{a}\hat{E}^{u}_{v}$ <br>
    $\hat{V}_{ia}^{(0)'} = \hat{E}^{i}_{t}\hat{E}^{u}_{a}$
* - $S_{i}^{(+1)}$
  - $\hat{V}_{i}^{(+1)} = \hat{E}^{i}_{t}\hat{E}^{u}_{v}$
* - $S_{a}^{(-1)}$
  - $\hat{V}_{a}^{(-1)} = \hat{E}^{t}_{a}\hat{E}^{u}_{v}$
:::

互补 CAS 空间中各 CSF 的能量校正采用组态相互作用法求得：在 CAS 空间的单激发和双激发 CSF 张成的空间中，将 CI 矩阵对角化。
相应的校正为：

$$
\Delta E_{CISD} = E_{CISD} - E_{CSF-ROHF}
$$ (eqn:modelchemistries.ropt2.cisdcorr)

$E_{CISD}$ 是参考态 $\left|\Psi^{(0)} \right\rangle$ 所占比例最大的本征向量对应的能量。程序选择本征向量时，对该比例采用的默认阈值为 90%，
可通过关键词 `CISDThresh` 修改。

若要在 ROPT2 过程中使用 CISD 密度，可将关键词 `CISDdens` 设为 `true`。

CSF-ROPT2 的最终能量表达式为：

$$
E_{CSF-ROPT2} = E_{CSF-ROHF} + \Delta E_{CISD} + E_{ext}^{(2)} \left[ \Gamma_{CSF-ROHF} \right]
$$ (eqn:modelchemistries.ropt2.finalE)

若指定使用 CISD 密度，则表达式为：

$$
E_{CSF-ROPT2[CISD]} = E_{CSF-ROHF} + \Delta E_{CISD} + E_{ext}^{(2)} \left[ \Gamma_{CISD} \right]
$$ (eqn:modelchemistries.ropt2.finalECISD)



(sec:modelchemistries.ropt2.usage)=
## 基本用法
下面以双铁配合物 [Fe<sub>2</sub>S<sub>2</sub>(SCH<sub>3</sub>)<sub>4</sub>]<sup>2-</sup> 的 $S = 5$ 态和 $S = 0$ 态为例。这两个态可用 {numref}`ropt2fig:fedimer` 所示的分支图表示。

(ropt2fig:fedimer)=
```{figure} ../../images/fedimer_ropt.*

a) 双铁配合物 [Fe<sub>2</sub>S<sub>2</sub>(SCH<sub>3</sub>)<sub>4</sub>]<sup>2-</sup> 的分子结构。b) 表示该配合物 S = 5 态 CSF 的分支图。c) 表示该配合物 S = 0 态 CSF 的分支图。
```

可用简单输入关键词 `!CSF-ROPT2` 启用 CSF-ROPT2：

```orca
! cc-pVTZ cc-pVTZ/C TightSCF CSF-ROPT2
# The RI approximation is on by default, hence we need a /C auxiliary basis.

# The ROHF set up is made in the SCF block.
%scf
  HFTyp ROHF
  ROHF_Case HighSpin
  ROHF_Nel[1] 10
end
```

输出中列出了最终的 CSF-ROPT2 总能量以及各微扰子空间的贡献：

```orca
-------------------------------------------------------
SCF Energy:                 -5068.367276152941 Eh
PT Class Vijab:        dE = -1.967705451786 Eh
PT Class Viab:         dE = -0.353278397270 Eh
PT Class Vab:          dE = -0.114467966424 Eh
PT Class Vija:         dE = -0.157865250588 Eh
PT Class Vij:          dE = -0.035637104231 Eh
PT Class Via:          dE = -0.238473322705 Eh
PT Class Va:           dE = -0.000000048462 Eh
PT Class Vi:           dE = -0.000000000069 Eh
Total PT Energy Correction: -2.867427541535 Eh
-------------------------------------------------------

Total CSF-ROPT2 time: 175.593384 sec 
Integral time:        160.375889 sec 
Densities time:       0.198052 sec 

------------------------------------------------
CSF-ROPT2 TOTAL ENERGY:     -5071.234703694 Eh
------------------------------------------------
```
 
对于 $S = 0$ 态，输入如下：

```orca
! cc-pVTZ cc-pVTZ/C TightSCF CSF-ROPT2
# The RI approximation is on by default, hence we need a /C auxiliary basis.

# The ROHF set up is made in the SCF block.
%scf
  HFTyp ROHF
  ROHF_Case AF_CSF
  ROHF_AFOrbs 5,5
end
```

此时输出还会列出 CISD 校正：

```orca
-------------------------------------------------------
SCF Energy:                 -5068.363560456137 Eh
PT Class Vijab:        dE = -1.969594440637 Eh
PT Class Viab:         dE = -0.350604926264 Eh
PT Class Vab:          dE = -0.114790648276 Eh
PT Class Vija:         dE = -0.154661902323 Eh
PT Class Vij:          dE = -0.035235153303 Eh
PT Class Via:          dE = -0.236783301591 Eh
PT Class Va:           dE = -0.000154464561 Eh
PT Class Vi:           dE = -0.000206941224 Eh
CISD correction:            -0.008897020928 Eh
Total PT Energy Correction: -2.870928799108 Eh
-------------------------------------------------------

Total CSF-ROPT2 time: 162.242251 sec 
Integral time:        145.900692 sec 
Densities time:       0.212734 sec 

------------------------------------------------
CSF-ROPT2 TOTAL ENERGY:     -5071.234489255 Eh
------------------------------------------------
```


(sec:modelchemistries.ropt2.keywords)=
## 关键词

:::
(tab:modelchemistries.ropt2.keywords.simple)=
:::{flat-table} 选择 CSF-ROPT2 的简单输入关键词
:header-rows: 1
* - 关键词
  - 说明
* - `CSF-ROPT2`
  - 启用 CSF-ROPT2。RI 近似默认设为 `true`。
:::

:::
(tab:modelchemistries.ropt2.keywords.block)=
:::{flat-table} `%mp2` 块中影响 CSF-ROPT2 方法的输入关键词
:header-rows: 1
* - 关键词
  - 选项
  - 说明
* - `RI`
  - `true`
  - 在双电子积分变换步骤中使用恒等分解近似 [RI](sec:essentials.ri)（默认值：`true`）。
* - `CISDdens`
  - `true`
  - 在微扰计算中使用 CISD 密度，从而启用 CSF-ROPT2[CISD] 方法（默认值：`false`）。
* - `CISDThresh`
  - `0.95`
  - 设置选择 CISD 向量的阈值，该向量用于 CSF-ROPT2 的内部相关计算（默认值：`0.90`）。
* - `DoCEPA`
  - `false`
  - 在 CSF-ROPT2 的内部相关计算中使用 CEPA(0)。不能与 `CISDdens` = `true` 同时使用（默认值：`false`）。
:::
