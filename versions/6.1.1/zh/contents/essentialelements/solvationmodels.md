```{index} 隐式溶剂化
```

(sec:essentialelements.solvationmodels)=
# 隐式溶剂化

隐式溶剂化模型在量子化学中发挥着重要作用。无需用溶剂分子显式构建多层溶剂化壳层，这类模型即可模拟特定溶剂对溶质的影响。

ORCA 提供以下隐式溶剂模型：

1.   C-PCM{cite}`barone1998,garcia_neese_gcs`：类导体连续介质极化模型

2.   SMD{cite}`marenich2009`：基于密度的溶剂化模型

3.   OpenCOSMO-RS{cite}`gerlachcosmors2022`：COSMO-RS 模型开源实现的接口

4.   ALPB/ddCOSMO/CPCM-X：XTB 中可用的溶剂化模型

ORCA 原生实现了 C-PCM 和 SMD。这两种模型采用带有逼真范德华空腔的可极化连续介质，可用于多种计算，概述如下：


-   采用 HF、DFT 或后 HF 方法，计算分子在介电常数 $\varepsilon$ 有限的溶液中的能量。

-   采用 HF 或任一具有解析梯度的 DFT 方法，优化溶液中的分子结构。

-   使用 HF 或任一 DFT 方法的解析 Hessian 矩阵计算振动频率，前提是该方法在真空中支持相同的计算。

-   通过耦合微扰 SCF 理论计算溶剂对极化率等响应性质的影响。对于 g 张量等磁响应性质，C-PCM 的响应项为零。

-   使用含时 DFT 或 CIS 方法计算溶剂引起的跃迁能位移。除了介电常数，还须提供溶剂的折射率。

-   在多参考微扰和组态相互作用计算中，通过一阶微扰估算溶剂对各态能量和跃迁能的影响。

有关可用隐式溶剂化方法及其用法的详细介绍，见 {ref}`sec:essentialelements.solvationmodels.cpcm.detailed`、{ref}`sec:essentialelements.solvationmodels.smd.detailed`、{ref}`sec:essentialelements.solvationmodels.opencosmors`、{ref}`sec:modelchemistries.semiempirical.xtb` 和 {ref}`sec:oniom` 各节。


(sec:essentialelements.solvationmodels.cpcm.detailed)=
## 类导体极化连续介质模型（C-PCM）
```{index} C-PCM
```

类导体可极化连续介质模型（C-PCM）是类导体表观面电荷法的一种实现。在这类模型中，溶质位于形状与其分子轮廓大致相符的空腔内。空腔表面的表观极化电荷用于描述溶剂反应场，而这些电荷又由溶质决定。它们可视为点电荷，也可用球对称高斯分布描述{cite}`york_gauss`。ORCA 构建空腔的方式取决于电荷的处理方法。采用点电荷时，程序通过 GEPOL{cite}`gepol1,gepol2,gepol3` 算法生成空腔，其表面可取溶剂排除表面（SES）或溶剂可及表面（SAS）。采用高斯电荷时，用户可选择缩放后的范德华表面或 GEPOL 生成的 SES，电荷位置由 Lebedev 求积法确定。该方案称为高斯电荷方案{cite}`garcia_neese_gcs`，其用法详见 {ref}`sec:essentialelements.solvationmodels.gaussian_charge` 节。

在 C-PCM 中，溶剂对孤立体系的分子哈密顿量产生微扰：

$$\hat{H} = \hat{H}^0 + \hat{V}$$

其中，$\hat{H}^0$ 为孤立分子的哈密顿量，$\hat{V}$ 描述溶质与溶剂的相互作用。SCF 过程通过变分使溶质的自由能 $G$ 最小化：

$$G = \left\langle\Psi \left| \hat{H}^0 \right| \Psi \right\rangle+
\frac{1}{2} \left\langle\Psi \left| \hat{V} \right| \Psi \right\rangle$$

采用类导体边界条件时，静电势满足

$$V(\vec{r}) + \sum_i^{N_q} V_{q_i} (\vec{r}) = 0$$

其中，$V$ 和 $V_{q_i}$ 分别是溶质和极化电荷产生的静电势，$\vec{r}$ 是空腔表面上的点，$N_q$ 是溶剂化电荷总数。由此可通过下式确定极化电荷向量：

$$\mathbf{AQ = -V}
$$ (eqn:feps)

向量 $\mathbf{V}$ 的各分量是溶质在各电荷位置产生的静电势。矩阵 $\mathbf{A}$ 的元素具有不同的函数形式，具体取决于电荷的处理方式。对于点电荷：

$$A_{ii} = 1.07 \sqrt{ \frac{4\pi}{S_i} }$$

$$
A_{ij} = \frac{1}{r_{ij} }
$$ (eq:Aijp)

其中，$S_i$ 为第 $i$ 个面元的面积，$r_{ij}=\left| \vec{r}_i - \vec{r}_j \right|$。对于高斯电荷：

$$A_{ii} = \frac{\zeta_i\sqrt{2/\pi} }{F_i}$$

$$A_{ij} = \frac{\mathrm{erf}\left(\zeta_{ij}r_{ij}\right)}{r_{ij} }$$

其中，$\zeta_i$ 为第 $i$ 个高斯电荷的指数（$i$ 属于球 $I$），按 $\zeta_i=\zeta/(R_I\sqrt{w_i})$ 计算。$R_I$ 为球 $I$ 的半径，$w_i$ 为第 $i$ 个 Lebedev 网格点的权重，$\zeta$ 为针对各 Lebedev 网格分别优化的宽度参数 {cite}`york_gauss`。此外，$\zeta_{ij}=\zeta_i\zeta_j/\sqrt{\zeta_i^2+\zeta_j^2}$。函数 $F_i$ 称为切换函数，度量第 $i$ 个高斯电荷对溶剂化能的贡献，计算式为

$$F_i=\prod^{\mathrm{atoms} }_{J,i\notin J}g(\vec{r}_i,\vec{R}_J)$$

其中，$g(\vec{r}_i,\vec{R}_J)$ 为基本切换函数。ORCA 对 $g(\vec{r}_i,\vec{R}_J)$ 采用文献 {cite}`lange2010` 提出的改进切换／高斯（ISWIG）函数：

$$g(\vec{r}_i,\vec{R}_J)=1-\frac{1}{2}\left\{\mathrm{erf}\left[\zeta_i\left(R_J-r_{iJ}\right)\right]+\mathrm{erf}\left[\zeta_i\left(R_J+r_{iJ}\right)\right]\right\}$$

若 $g(\vec{r}_i,\vec{R}_J)<10^{-7}$，则将 $g$ 置为 0。

对于介电常数为 $\varepsilon$ 的溶剂，式 {eq}`eqn:feps` 写作

$$
\mathbf{AQ} = -f(\varepsilon)\mathbf{V}
$$ (eq_cpcm)

其中，$f(\varepsilon)=(\varepsilon - 1)/(\varepsilon + x)$ 为缩放函数，$x$ 的取值范围为 0–2。在 C-PCM 中，$x$ 等于 0。

使用以下输入即可启用 C-PCM：

```orca
! CPCM(solvent)
```

其中，`solvent` 为 {numref}`table:list-solvents` 所列的任一可用溶剂。

(table:list-solvents)=
:::{table} ORCA 中 C-PCM、SMD、openCOSMO-RS 和 ALPB 可用的溶剂。C-PCM 采用 293.15 K 时的介电常数数据{cite}`crcchemistry2014`，氨除外，其沸点为 239.81 K。其他溶剂化模型的数据见相应文献。{cite}`marenich2009`{cite}`cpcmx2023` 注意，ALPB 仅可用于 XTB 计算。ddCOSMO 和 CPCM-X 的溶剂列表见 {numref}`tab:modelchemistries.semiempirical.xtb.solvation.solvents`。
|  溶剂             |   C-PCM     |   SMD      |   COSMO-RS  |  ALPB     |
|:--------------------:|:-----------:|:----------:|:---------:|:---------:|
| 1,1,1-三氯乙烷            | X | X |  |  |
| 1,1,2-三氯乙烷            | X | X |  |  |
| 1,2,4-三甲苯           | X | X |  |  |
| 1,2-二溴乙烷                | X | X | X |  |
| 1,2-二氯乙烷               | X | X | X |  |
| 1,2-乙二醇                   | X | X |  |  |
| 1,4-二氧六环 / 二氧六环            | X | X | X | X |
| 1-溴-2-甲基丙烷          | X | X |  |  |
| 1-溴辛烷 / 溴辛烷      | X | X | X |  |
| 1-溴戊烷                   | X | X |  |  |
| 1-溴丙烷                   | X | X |  |  |
| 1-丁醇 / 正丁醇              | X | X | X |  |
| 1-氯己烷 / 氯己烷    | X | X | X |  |
| 1-氯戊烷                  | X | X |  |  |
| 1-氯丙烷                  | X | X |  |  |
| 1-癸醇 / 正癸醇              | X | X | X |  |
| 1-氟辛烷                   | X | X | X |  |
| 1-庚醇 / 正庚醇            | X | X | X |  |
| 1-己醇 / 正己醇              | X | X | X |  |
| 1-己烯                         | X | X |  |  |
| 1-己炔                         | X | X |  |  |
| 1-碘丁烷                     | X | X |  |  |
| 1-碘十六烷 / 碘代十六烷| X | X | X |  |
| 1-碘戊烷                    | X | X |  |  |
| 1-碘丙烷                    | X | X |  |  |
| 1-硝基丙烷                   | X | X |  |  |
| 1-壬醇 / 正壬醇              | X | X | X |  |
| 1-辛醇 / 正辛醇              | X | X | X | X |
| 1-戊醇 / 正戊醇            | X | X | X |  |
| 1-戊烯                        | X | X |  |  |
| 1-丙醇 / 正丙醇            | X | X | X |  |
| 2,2,2-三氟乙醇           | X | X |  |  |
| 2,2,4-三甲基戊烷 / 异辛烷 | X | X | X |  |
| 2,4-二甲基戊烷              | X | X |  |  |
| 2,4-二甲基吡啶             | X | X |  |  |
| 2,6-二甲基吡啶             | X | X | X |  |
| 2-溴丙烷                   | X | X |  |  |
| 2-丁醇 / 仲丁醇           | X | X | X |  |
| 2-氯丁烷                   | X | X |  |  |
| 2-庚酮                      | X | X |  |  |
| 2-己酮                       | X | X |  |  |
| 2-甲氧基乙醇 / 甲氧基乙醇| X | X | X |  |
| 2-甲基-1-丙醇 / 异丁醇 | X | X | X |  |
| 2-甲基-2-丙醇              | X | X |  |  |
| 2-甲基戊烷                  | X | X |  |  |
| 2-甲基吡啶 / 2methylpyridine| X | X | X |  |
| 2-硝基丙烷                   | X | X |  |  |
| 2-辛酮                       | X | X |  |  |
| 2-戊酮                      | X | X |  |  |
| 2-丙醇 / 异丙醇         | X | X | X |  |
| 2-丙烯-1-醇                    | X | X |  |  |
| (E)-2-戊烯                      | X | X |  |  |
| 3-甲基吡啶                 | X | X |  |  |
| 3-戊酮                      | X | X |  |  |
| 4-庚酮                      | X | X |  |  |
| 4-甲基-2-戊酮 / 4methyl2pentanone| X | X | X |  |
| 4-甲基吡啶                 | X | X |  |  |
| 5-壬酮                       | X | X |  |  |
| 乙酸 / aceticacid         | X | X | X |  |
| 丙酮                          | X | X | X | X |
| 乙腈 / mecn / ch3cn      | X | X | X | X |
| 苯乙酮                     | X | X | X |  |
| 氨                          | X |  | X |  |
| 苯胺                          | X | X | X | X |
| 苯甲醚                          | X | X | X |  |
| 苯甲醛                     | X | X | X | X |
| 苯                          | X | X | X | X |
| 苯甲腈                     | X | X | X |  |
| 苯甲醇 / benzylalcohol   | X | X | X |  |
| 溴苯                     | X | X | X |  |
| 溴乙烷                      | X | X | X |  |
| 三溴甲烷                        | X | X | X |  |
| 丁醛                          | X | X |  |  |
| 丁酸                    | X | X |  |  |
| 丁酮                         | X | X | X |  |
| 丁腈                    | X | X |  |  |
| 乙酸丁酯 / 醋酸丁酯 / butylacetate| X | X | X |  |
| 丁胺                       | X | X |  |  |
| 正丁基苯 / 丁基苯    | X | X | X |  |
| 仲丁基苯 / secbutylbenzene| X | X | X |  |
| 叔丁基苯 / tbutylbenzene| X | X | X |  |
| 二硫化碳 / carbondisulfide / cs2| X | X | X | X |
| 四氯化碳 / ccl4      | X | X | X |  |
| 氯苯                    | X | X | X |  |
| 氯仿 / chcl3               | X | X | X | X |
| α-氯甲苯                  | X | X |  |  |
| 邻氯甲苯                  | X | X |  |  |
| 导体                        | X |  |  |  |
| 间甲酚 / mcresol               | X | X | X |  |
| 邻甲酚                         | X | X |  |  |
| 环己烷                      | X | X | X |  |
| 环己酮                    | X | X | X |  |
| 环戊烷                     | X | X |  |  |
| 环戊醇                    | X | X |  |  |
| 环戊酮                   | X | X |  |  |
| 十氢萘                          | X | X | X |  |
| 顺式十氢萘                      | X | X |  |  |
| 正癸烷 / 癸烷                | X | X | X |  |
| 二溴甲烷                   | X | X |  |  |
| 二丁醚                     | X | X | X |  |
| 邻二氯苯 / odichlorobenzene| X | X | X |
| (E)-1,2-二氯乙烯             | X | X |  |  |
| (Z)-1,2-二氯乙烯             | X | X |  |  |
| 二氯甲烷 / ch2cl2 / dcm   | X | X | X | X |
| 乙醚 / diethylether     | X | X | X | X |
| 二乙硫醚                  | X | X |  |  |
| 二乙胺                     | X | X |  |  |
| 二碘甲烷                    | X | X |  |  |
| 二异丙醚 / diisopropylether| X | X | X |  |
| 顺式-1,2-二甲基环己烷      | X | X |  |  |
| 二甲基二硫醚               | X | X |  |  |
| N,N-二甲基乙酰胺 / 二甲基乙酰胺| X | X | X |  |
| N,N-二甲基甲酰胺（n,n-dimethylformamide / dimethylformamide / dmf）| X | X | X | X |
| dimethylsulfoxide / dmso         | X | X | X | X |
| diphenylether                    | X | X | X |  |
| dipropylamine                    | X | X |  |  |
| n-dodecane / dodecane            | X | X | X |  |
| ethanethiol                      | X | X |  |  |
| ethanol                          | X | X | X | X |
| 乙酸乙酯（ethyl acetate / ethylacetate / ethanoate）| X | X | X | X |
| ethyl methanoate                 | X | X |  |  |
| 苯乙醚（ethyl phenyl ether / ethoxybenzene）| X | X | X |  |
| ethylbenzene                     | X | X | X |  |
| fluorobenzene                    | X | X | X |  |
| formamide                        | X | X |  |  |
| formic acid                      | X | X |  |  |
| furan / furane                   |  |  | X | X |
| n-heptane / heptane              | X | X | X |  |
| n-hexadecane / hexadecane        | X | X | X | X |
| n-hexane / hexane                | X | X | X | X |
| hexanoic acid                    | X | X |  |  |
| iodobenzene                      | X | X | X |  |
| iodoethane                       | X | X |  |  |
| iodomethane                      | X | X |  |  |
| isopropylbenzene                 | X | X | X |  |
| p-isopropyltoluene / isopropyltoluene| X | X |  |  |
| mesitylene                       | X | X | X |  |
| methanol                         | X | X | X | X |
| methyl benzoate                  | X | X |  |  |
| methyl butanoate                 | X | X |  |  |
| methyl ethanoate                 | X | X |  |  |
| methyl methanoate                | X | X |  |  |
| methyl propanoate                | X | X |  |  |
| n-methylaniline                  | X | X |  |  |
| methylcyclohexane                | X | X |  |  |
| n-methylformamide / methylformamide | X | X | X |  |
| nitrobenzene / phno2             | X | X | X |  |
| nitroethane                      | X | X | X |  |
| nitromethane / meno2             | X | X | X | X |
| o-nitrotoluene / onitrotoluene   | X | X |  |  |
| n-nonane / nonane                | X | X | X |  |
| n-octane / octane                | X | X | X |  |
| n-pentadecane / pentadecane      | X | X | X |  |
| 水饱和辛醇（octanol(wet) / wetoctanol / woctanol）|  |  |  | X |
| pentanal                         | X | X |  |  |
| n-pentane / pentane              | X | X | X |  |
| pentanoic acid                   | X | X |  |  |
| pentyl ethanoate                 | X | X |  |  |
| pentylamine                      | X | X |  |  |
| perfluorobenzene / hexafluorobenzene | X | X | X |  |
| phenol                           | X |   | X | X |
| propanal                         | X | X |  |  |
| propanoic acid                   | X | X |  |  |
| propanonitrile                   | X | X |  |  |
| propyl ethanoate                 | X | X |  |  |
| propylamine                      | X | X |  |  |
| pyridine                         | X | X | X |  |
| tetrachloroethene / c2cl4        | X | X | X |  |
| tetrahydrofuran / thf            | X | X | X | X |
| 四氢噻吩-S,S-二氧化物（tetrahydrothiophene-s,s-dioxide） /| X | X |  |  |
| / tetrahydrothiophenedioxide / sulfolane| X | X |  |  |
| tetralin                         | X | X | X |  |
| thiophene                        | X | X |  |  |
| thiophenol                       | X | X |  |  |
| toluene                          | X | X | X | X |
| trans-decalin                    | X | X |  |  |
| tributylphosphate                | X | X | X |  |
| trichloroethene                  | X | X |  |  |
| triethylamine                    | X | X | X |  |
| n-undecane / undecane            | X | X | X |  |
| water / h2o                      | X | X | X | X |
| xylene                           | X | X |  |  |
| m-xylene                         | X | X |  |  |
| o-xylene                         | X | X |  |  |
| p-xylene                         | X | X |  |  |
:::


可在 `%cpcm` 输入块中更精确地设定各隐式溶剂化方法的参数和溶剂参数。所有可用选项见 {ref}`sec:essentialelements.solvationmodels.keyword-list.detailed`。


{ref}`sec:essentialelements.solvationmodels.gaussian_charge` 和 {ref}`sec:essentialelements.solvationmodels.point_charge` 两小节介绍了溶质周围的空腔类型，以及 ORCA 处理溶剂化电荷的方式。ORCA 支持两种溶剂化电荷方案：（i）点电荷方案，（ii）高斯电荷方案。从 ORCA 5.0 起，默认采用高斯电荷方案和范德华（vdW）型空腔（`surfacetype vdw_gaussian`）。早期版本默认采用 `surfacetype gepol_ses` 和点电荷方案。要复现 ORCA 5.0 之前版本的结果，请将 `surfacetype gepol_ses` 写入 `%cpcm` 块。


两种电荷方案分别见 {ref}`sec:essentialelements.solvationmodels.gaussian_charge` 和 {ref}`sec:essentialelements.solvationmodels.point_charge`。各电荷方案与表面类型的组合是否支持解析梯度和解析 Hessian 矩阵，见表 {numref}`table:CPCM-features`。

(table:CPCM-features)=
:::{table} ORCA 的 C-PCM 支持的梯度和 Hessian 矩阵类型。“YES”表示已实现该功能，“NO”表示尚未实现。为便于辨识，以“\*”标出 ORCA 的默认方案（`surfacetype vdw_gaussian`）。
|                      |             |            |           |            |           |
|:--------------------:|:-----------:|:----------:|:---------:|:----------:|:---------:|
|    `surfacetype`     | 电荷类型 |  梯度  |           |  Hessian 矩阵   |           |
|                      |             | 解析 | 数值 | 解析 | 数值 |
|     `gepol_ses`      |    点电荷    |    是     |    是    |    是     |    是    |
|     `gepol_sas`      |    点电荷    |    是     |    是    |    是     |    是    |
|   `vdw_gaussian^*`   |  高斯电荷   |    是     |    是    |    是     |    是    |
| `gepol_ses_gaussian` |  高斯电荷   |     否     |    是    |     否     |    是    |

:::

**注 1：** 要关闭 C-PCM，须在简单输入行中写入以下关键词：

```orca
! NOCPCM
```

例如，使用 `$new_job` 功能串联多个计算时，如果上一步考虑了溶剂化，而下一步需要关闭溶剂化，就需要这一设置。

**注 2：** 如前所述，ORCA 的 C-PCM 默认使用高斯电荷与 vdW 型空腔，其实现遵循文献 {cite}`garcia_neese_gcs`。因此，在 ORCA 计算中使用 C-PCM 时，须同时引用该论文和文献 {cite}`barone1998`。使用 SMD 或 openCOSMO-RS 时也须引用文献 {cite}`garcia_neese_gcs`，因为这些计算同样依赖 C-PCM。 
(sec:essentialelements.solvationmodels.gaussian_charge)=
### 高斯电荷方案的使用

高斯电荷方案避免了传统点电荷面元模型中的库仑奇点。与切换函数结合使用时，该方案可产生光滑的溶剂化势，更重要的是，溶剂化势对外部微扰的导数也是光滑的。因此，强烈建议在 C-PCM 中采用该方案。高斯电荷可与两种溶质空腔表面配合使用：(1) 缩放的 vdW 表面；(2) 溶剂排除表面（SES）。各元素的原子半径按文献 {cite}`lange2010` 的方案选取。除氢采用 1.1 Å 外，有 Bondi 半径数据的元素均采用 Bondi 半径 {cite}`radii_1`。对于 Bondi 未定义半径的 16 种主族元素，采用 Mantina 等人在文献 {cite}`radii_2` 中提出的半径。这些元素是 Be、B、Al、Ca、Ge、Rb、Sr、Sb、Cs、Ba、Bi、Po、At、Rn、Fr 和 Ra。对于 Bondi 和 Mantina 均未涵盖的元素，半径取 2 Å。

-   **缩放的 vdW 空腔**

高斯电荷与缩放 vdW 空腔的组合现为 ORCA 的默认设置，因此只须在输入文件的 `%cpcm` 块中启用 C-PCM。对应设置如下（ORCA 会在内部处理，无须显式写出）：

```orca
%cpcm
  surfacetype vdw_gaussian
end
```

此时，构建缩放 vdW 空腔所用的原子半径 $R_I$（原子编号为 $I$）按下式计算：

$$R_I=f_{scal}R_I^{\mathrm{vdW} }$$

其中，$R_I^{\mathrm{vdW} }$ 为原子 $I$ 的 vdW 半径，$f_{scal}$ 为缩放因子。根据文献 {cite}`lange2010` 的建议，该因子默认为 1.2。可通过输入文件中的 `scale_gauss` 选项（位于 `%cpcm` 块）修改其值。每个原子分配的 C-PCM 电荷数使空腔表面每 Å$^2$ 约有 5.0 个电荷。对氢原子，这一密度约对应 110 个点（110/$(4\pi\times 1.32^2)\approx 5.0$ Å$^{-2}$）。因此，ORCA 会根据原子半径选择不同的离散化精度（Lebedev 网格）。这称为等密度方案。氢原子和非氢原子单位面积电荷数的阈值可分别通过 `thresh_h` 和 `thresh_noth` 指定。也可以用 `num_leb` 为构成空腔的每个球面指定固定数量的 Lebedev 点，与球半径无关。该参数可取 50、110、194、302、434、590、770、974，以及
1202. ORCA 6.0 之前的版本采用后一种方案。

此溶剂化方法支持解析梯度和解析 Hessian 矩阵。

-   **溶剂排除表面**

GEPOL 生成的 SES 也可与高斯电荷方案配合使用。此时，除了在原子球表面放置高斯电荷外，还会在 GEPOL 算法新增的球表面放置高斯电荷。要采用此方案，须按如下方式修改 ORCA 输入：

```orca
%cpcm
  surfacetype gepol_ses_gaussian
end
```

若用少数几层显式溶剂分子描述溶质的溶剂化，通常建议采用溶剂排除表面（SES）。此时，额外添加的 GEPOL 球可防止连续介质溶剂填入显式溶剂分子之间或这些分子与溶质之间的空隙。生成 SES 时，溶剂球沿溶质的 vdW 型表面滚动，其半径由关键词 `rsolv` 控制。该半径默认为 1.30 Å，可将 `rsolv` 在 `%cpcm` 块中设为其他值。新增 GEPOL 球的最小半径由 `rmin` 控制。

此方案不支持解析梯度或解析 Hessian 矩阵，两者均须通过数值方法计算。由于 GEPOL 球与体系中原子的位置相互依赖，采用 SES 得到的解析梯度不如采用 vdW 型空腔时收敛得平滑（见文献 {cite}`garcia_neese_gcs`），可能导致优化得到错误的极小点。Hessian 矩阵也受到同样影响。为避免产生不准确的结果，ORCA 6.0 起不再支持这种表面的解析梯度和解析 Hessian 矩阵。

(sec:essentialelements.solvationmodels.point_charge)=
### 点电荷方案的使用

在此方案中，溶剂化电荷视为点电荷。构成溶质空腔的球彼此相交时，程序不使用切换函数来决定交界处电荷的保留或舍弃。这两个因素会使势能面不连续，导致 SCF 能量及其导数出现数值不稳定。因此，不推荐在 C-PCM 中使用点电荷方案。若仍需使用，可选择两种溶质空腔表面：(1) 溶剂排除表面（SES）；(2) 溶剂可及表面（SAS）。

-   **溶剂排除表面**

与高斯电荷方案一样，点电荷方案也通过 GEPOL 算法生成 SES。区别在于，`surfacetype gepol_ses_gaussian` 用 Lebedev 型网格离散表面，而点电荷方案将表面划分为称作“tesserae”的球面三角形面元。剖分精细程度由 `ndiv` 控制。构建 GEPOL 空腔时，溶质中的 H、C、N、O、F、S、Cl、Br 和 I 使用为 COSMO-RS 模型优化的半径 {cite}`cosmors_radii`，其余元素使用缩放的 Bondi 半径。

要将点电荷方案与 SES 配合使用，请在 `%cpcm` 块中加入以下设置：

```orca
%cpcm
  surfacetype gepol_ses
end
```

-   **溶剂可及表面**

令一个半径为 `rsolv` 的球（代表溶剂分子）沿溶质的 vdW 表面滚动，其球心的轨迹即为此处的溶质空腔表面。与 SES 一样，所得表面也以球面三角形面元离散。要将点电荷方案与 SAS 配合使用，请在 `%cpcm` 块中加入以下设置：

```orca
%cpcm
  surfacetype gepol_sas
end
```

-   **如何缓解点电荷方案中的数值不稳定**

点电荷方案固有的数值不稳定来自电荷的点状性质，以及构成溶质空腔的球在交界处未使用切换函数。事先无法判断 SCF 能量或其导数是否会出现不连续。若仍要采用此方案，无论选择 SES 还是 SAS，均可尝试以下两种办法减轻这一问题：

-   [**更改 `ndiv`** ]{.underline}：参数 `ndiv` 控制溶质空腔中每个球面的三角形数目。调整这一数目也会改变球面相交处的三角形数目，有时可由此解决两个点电荷过近导致元素 $A_{ij}$ 在式 {eq}`eq:Aijp` 中发散、溶剂化电荷值骤增的问题。这一办法只对具体情形有效。由于它无法防止点电荷彼此过近，因此无法保证同一体系在其他几何构型下的 SCF 能量也连续。

-   [**增大 `pmin`** ]{.underline}：此参数用于剔除间距小于 `pmin` 的电荷。`pmin` 的默认值为 0.1 a.u.（$\approx 0.0529$ Å）。增大 `pmin` 即可剔除球面交界处距离过近的电荷对。**注意：** 增大 `pmin` 时须谨慎。这样虽可避免 SCF 能量突然跳变，却可能因移除了大量代表溶剂效应的电荷而使溶质–溶剂相互作用产生系统偏差。

### 在 C-PCM 中计算溶剂化自由能

溶剂化自由能 $\Delta G_{solv}$ 定义为溶质由气相转移到凝聚相的自由能变化，可写为（见文献 {cite}`garcia_neese_gcs` 中的式 27）：

$$
\Delta G_{solv}=E_{solv}(\vec{R}_l,\vec{R}_v)+\Delta G_{el}+\Delta G_{cav}+\Delta G_{disp}
$$ (eq_g_solv)

第一项 $E_{solv}(\vec{R}_v,\vec{R}_l)$ 是气相哈密顿量在液相态下的期望值 $E(\vec{R}_l)$ 与气相势能面上的能量 $E(\vec{R}_v)$ 之差：

$$E_{solv}(\vec{R}_v,\vec{R}_l)=E(\vec{R}_l)-E(\vec{R}_v)$$

式 {eq}`eq_g_solv` 的第二项表示电子极化对 $\Delta G_{solv}$ 的贡献，由分布在溶质空腔表面（vdW 型表面或 SES）上的电荷计算得到。最后，$\Delta G_{cav}$ 为空腔形成能，即在体相溶剂中形成可容纳溶质的空腔所需的可逆功。$\Delta G_{disp}$ 表示溶质溶剂化时色散能的变化。后两项之和即非静电贡献 $\Delta G_{nel}$，它是 $\Delta G_{solv}$ 的组成部分。

$$\Delta G_{nel}=\Delta G_{cav}+\Delta G_{disp}$$

在 ORCA 中，若使用 C-PCM 处理溶剂化（在输入文件中指定 `!CPCM(solvent name)`），无论采用点电荷还是高斯电荷，默认的 SCF 能量及其导数均不含非静电溶剂化贡献。若只需粗略估计 $\Delta G_{nel}$，可采用文献中根据实验数据拟合的经验公式。例如，可利用直链烷烃的水合自由能估算 $\Delta G_{nel}$ {cite}`truong1995`：

$$
\Delta G_{\text{nel} } = 1.321 + 0.0067639\times\mathrm{SASA}
$$ (eq:delta_truong)

其中 SASA 为溶剂可及表面积。对于水中的有机分子，式 {eq}`eq:delta_truong` 有时能较好地估算 $\Delta G_{nel}$；但对于水以外的溶剂，乃至水中的许多溶质，该式都不能很好地描述非静电溶剂化效应。若要在 ORCA 计算中纳入这些效应，还可采用以下两种方法：

1.  将 SMD 模型与 C-PCM 联用（见 {ref}`sec:essentialelements.solvationmodels.smd.detailed` 节）。这是量子化学界最常用的方案。

2.  用高斯电荷计算 $\Delta G_{solv}$ 中的静电贡献，并根据各溶质原子对 SASA 的贡献计算 $\Delta G_{\text{nel} }$。{cite}`garcia_neese_gcs`

在第二种方法中，成腔能 $\Delta G_{cav}$ 通过 Pierotti 和 Claverie 提出的方程计算 {cite}`pierotti1976,claverie1978`。该方法将 $\Delta G_{cav}$ 按半径比 $\overline{\mathbf{R} }$ 的幂次展开，即以溶质球半径 $R_I$ 与溶剂球半径 $R_S$ 的比值为展开变量。以原子 $I$ 为中心的溶质球的成腔能为

$$\Delta G_{cav,I}=-\mathrm{ln}(1-y)+\left(\frac{3y}{1-y}\right)\overline{\mathbf{R} }+\left[\frac{3y}{1-y}+\frac{9}{2}\left(\frac{y}{1-y}\right)^2\right]\overline{\mathbf{R} }^2+\frac{yP}{\rho_Sk_BT}\overline{\mathbf{R} }^3$$

其中，$y=8\pi\rho_SR_S^3/6$，$\rho_S$ 为溶剂密度，$\overline{\mathbf{R} }=R_I/R_S$，$T$ 为温度，$P$ 为压力。若采用溶剂可及表面（SAS），则总 $\Delta G_{cav}$ 为各项 $\Delta G_{cav,I}$ 的加权和，权重因子取决于暴露的表面积 $\mathrm{SASA}_I$（对应球 $I$）：

$$
\Delta G_{cav}=\sum_{i=1}^{N_{\mathrm{sph} }}\frac{\mathrm{SASA}_I}{4\pi R_I^2}\Delta G_{cav,I}=\sum_{i=1}^{N_{el} }\frac{\mathrm{SASA}_i}{4\pi R_I^2}\Delta G_{cav,i}
$$ (eq_g_cav)

上式将对构成 SAS 的全部球（共 $N_{\mathrm{sph} }$ 个）的求和改写为对 SAS 上全部面元（共 $N_{\mathrm{el} }$ 个）的求和。

对于 $\Delta G_{disp}$，假定其与各面元对 SASA 的贡献呈线性关系：

$$
\Delta G_{disp}=\sum_{i=1}^{N_{\mathrm{el} }}\sigma_I\mathrm{SASA}_i
$$ (eq_g_disp)

这里，因子 $\sigma_I$ 为球 $I$ 的原子表面张力，面元 $i$ 位于该球面上。

该方案用式 {eq}`eq_g_cav` 和 {eq}`eq_g_disp` 计算 $\Delta G_{nel}$，并假定采用高斯电荷计算 $\Delta G_{el}$（见式 {eq}`eq_g_solv`）。采用 vdW 型空腔描述静电溶剂化效应时，该溶剂化方法称为 GVDW_nel；采用 SES 型空腔时，则称为 GSES_nel。“G”表示高斯电荷，“nel”表示计入非静电溶剂化效应。GVDW_nel 和 GSES_nel 模型的细节见文献 {cite}`garcia_neese_gcs`。

GVDW_nel 和 GSES_nel 模型已针对含 H、C、N、O 原子的溶质在以下溶剂中的溶剂化进行了参数化：苯、氯仿、环己烷、辛醇、甲苯和水。原子表面张力 $\sigma_I$ 的参数（见式 {eq}`eq_g_disp`）及生成 SAS 所用的溶剂分子半径 $R_S$ 见文献 {cite}`garcia_neese_gcs`。要使用 GVDW_nel 或 GSES_nel，需将 `cds_cpcm` 加入 `%cpcm` 块，并将其设为 2。默认情况下，若将 C-PCM 与高斯电荷方案联用且不计非静电溶剂化效应，`cds_cpcm` 为 0。用 GVDW_nel 方案计算 $\Delta G_{solv}$ 的步骤如下：

1.  在真空中优化溶质（本例为苯甲醚）的几何结构。采用 B3LYP/def2-TZVP 水平并使用 RIJCOSX 的 DFT 计算，其输入如下：

    ```orcainput
    ! B3LYP def2-TZVP D3BJ tightopt

    %maxcore 4000

    * xyz 0 1
    C   0.66588156410505    1.19833878437922    -0.02647672759883
    C   1.95470174000504    0.69483871574862    -0.01927812843331
    C   2.17893173780041   -0.68097630146538     0.00933914777704
    C   1.09270919891774   -1.54252176637089     0.03141990372830
    C  -0.21073409652496   -1.05179390481975     0.02471602253843
    C  -0.42517201252444    0.32533458015547    -0.00499572635290
    H   0.47565631823749    2.26336213776820    -0.05012843684387
    H   2.79210971512409    1.38085300778245    -0.03749594945361
    H   3.18771596563920   -1.07149825338966     0.01433233618265
    H   1.25061585302875   -2.61357041387417     0.05495238973649
    H  -1.03877793934640   -1.74453554370491     0.04346162651229
    O  -1.65366310927299    0.90979347913477    -0.01693978807213
    C  -2.79791686738707    0.07370821312998     0.01117694976431
    H  -2.83142307710305   -0.58944196707467    -0.85867919998175
    H  -3.65619850989594    0.74176224021803    -0.00958531946332
    H  -2.82883648080292   -0.53125300761732     0.92288089996024
    *
    ```

2.  将得到的结构（`anisole.xyz`）用作随后溶液中几何优化的初始结构。本例以水为溶剂，输入如下：

    ```orcainput
    ! B3LYP def2-TZVP D3BJ tightopt CPCM(Water)

    %cpcm
      cds_cpcm 2
    end

    %maxcore 4000

    * xyzfile 0 1 anisole.xyz

    ```

3.  在溶液中体系的输出文件内查找 `FINAL SINGLE POINT ENERGY`，将其记为 $E_s$：

    ```orca
    -------------------------   --------------------
    FINAL SINGLE POINT ENERGY      -346.723542928703
    -------------------------   --------------------
    ```

4.  在真空中体系的输出文件内查找 `FINAL SINGLE POINT ENERGY`，将其记为 $E_0$：

    ```orca
    -------------------------   --------------------
    FINAL SINGLE POINT ENERGY      -346.719657761697
    -------------------------   --------------------

    ```

5.  计算得到 $\Delta G_{solv}=E_s-E_0=-0.003885$ a.u.。换算为 kcal/mol 并保留两位小数，得 $\Delta G_{solv}=-2.44$ kcal/mol，与实验值（-2.45 kcal/mol {cite}`marenich2009`）非常接近。

6.  若要查看 $\Delta G_{nel}$，可在输出的 `CPCM Solvation Model Properties` 块中找到：

    ```orca
    CPCM Solvation Model Properties:
    Surface-charge          :  -0.02580688416088
    Corrected charge        :   0.00000000000000
    Outlying charge corr.   :   0.00005046206545 Eh    0.00137 eV
    Free-energy (cav+disp)  :   0.00272597402638 Eh    0.07418 eV
    ```

这里，$\Delta G_{nel}$ 对应输出项 `Free-energy (cav+disp)`，由式 {eq}`eq_g_cav` 和 {eq}`eq_g_disp` 计算。`Surface-charge` 表示位于 C-PCM 空腔外的溶质净电荷，基本上等于所有 C-PCM 电荷之和（未经 $f(\varepsilon)$ 缩放）。这部分多余电荷对能量及 C-PCM 电荷本身的影响可用所谓的腔外电荷校正加以修正。ORCA 使用基于拉格朗日函数的算法计算该校正 {cite}`pye1999`，但仅输出结果供参考。腔外电荷效应既不计入 SCF 能量，也不计入其导数。校正后的总电荷列于 `Corrected charge`，能量校正项列于 `Outlying charge corr.`。为方便用户，ORCA 还会将校正后的 C-PCM 电荷写入扩展名为 `.cpcm_corr` 的文件。

若改用 GSES_nel 模型，只需将 `surfacetype` `gepol_ses_gaussian` 加入 `%cpcm` 块。

**[注意：]{.underline}** GVDW_nel 和 GSES_nel 模型均不支持解析 Hessian 矩阵，因为尚未实现 $\Delta G_{nel}$ 对核位移的二阶导数。

### CPCM 各项的计算选项 
```{index} C-PCM 计算项选项
```

CPCM 计算有三个主要步骤。第一步是计算量子体系在表面网格上产生的静电势：

$$V\left( \mathbf{r}_{g} \right) = \sum_{A}^{}\frac{Z_{A}}{\left| \mathbf{R}_{A} - \mathbf{r}_{g} \right|} - \sum_{\mu\nu}^{}P_{\mu\nu}\int_{}^{}{\frac{\mu(\mathbf{r})\nu(\mathbf{r})}{\left| \mathbf{r} - \mathbf{r}_{g} \right|}d\mathbf{r}}$$

$$ = \sum_{A}^{}\frac{Z_{A}}{\left| \mathbf{R}_{A} - \mathbf{r}_{g} \right|} - \sum_{\mu\nu}^{}P_{\mu\nu}\left( \mu\nu|g \right)$$

第一项对原子核求和，第二项对基函数求和。 第二步将表面静电势转换为表面屏蔽电荷 **q**。由于各 CPCM 变体在这一步的具体做法略有差异，此处不展开公式。简言之，这一步需要求解维数等于表面面元数的线性方程组，通常采用 Cholesky 分解。

第三步将各表面电荷与量子体系电子之间的相互作用求和，计入 Fock 矩阵：

$$F_{\mu\nu}^{(CPCM)} = - \sum_{g}^{}q_{q}\int_{}^{}{\frac{\mu\left( \mathbf{r} \right)\nu\left( \mathbf{r} \right)}{\left| \mathbf{r} - \mathbf{r}_{g} \right|}d\mathbf{r}}$$

$$= - \sum_{g}^{}q_{q}\left( \mu\nu|g \right)$$

此处对带有表面屏蔽电荷 $q_g$ 的面元求和。

这些计算中最耗时的是三中心静电积分 $(\mu\nu | g)$ 的求值。默认采用 SHARK 提供的高效解析积分算法，也可选择以下方法：

1)  以数值积分方法计算这些积分。
2)  分别采用 RI 密度和 RI 近似计算静电势及 Fock 矩阵贡献。
3)  对积分作多极近似，以计算静电势和 Fock 矩阵元。

可通过下列选项指定这些方法：

```orca
%cpcm UseAnalyticOnRebuild true # if true, full Fock matrix builds
                                # are done with analytic integrals
                                # (strongly recommended)

Vopt v_analytic
 # = v_multipole
 # = v_RI
 # = v_numeric
Fopt f_analytic
 # = f_multipole
 # = f_RI
 # = f_numeric
```

:::{note}
-   根据我们的经验，解析积分仍是最稳妥、最准确的选择。
-   解析积分的表现优于数值积分或多极近似。
-   RI 近似可以节省一些计算开销，但也可能引入不可忽略的误差。
:::


(sec:essentialelements.solvationmodels.cosmo.detailed)=
## 类导体屏蔽溶剂化模型（COSMO）

:::{note}
从 ORCA v4.0.0 起，COSMO 溶剂化模型已移除！
```{index} COSMO
```

*如需使用，请将 C-PCM 溶剂化模型与 COSMO 的 epsilon 函数组合使用！*\
可通过简写 `!CPCMC(solvent)` 指定溶剂，以启用采用 COSMO epsilon 函数的 C-PCM 模型。
:::


(sec:essentialelements.solvationmodels.smd.detailed)=
## SMD 溶剂化模型
```{index} SMD
```

SMD 溶剂化模型由 Cramer 和 Truhlar 课题组提出 {cite}`marenich2009`，用量子力学描述溶质分子的电荷密度，用连续介质描述与之相互作用的溶剂。模型采用溶质的完整电子密度，无须定义原子部分电荷；溶剂则表示为介电介质，在溶质–溶剂界面上具有表面张力。SMD 是一种通用溶剂化模型：只要已知溶剂或液态介质的若干关键描述符，就可用于其中任意带电或不带电的溶质。这些描述符包括介电常数、折射率、体相溶剂的表面张力，以及酸度和碱度参数。忽略浓度贡献时，模型将可观测的溶剂化自由能分为两个主要部分：

$$
\Delta G_{\mathrm{S} } = \Delta G_{\mathrm{ENP} } + \Delta G_{\mathrm{CDS} }.
$$ (eq_smdg)

在 ORCA 中，第一项为体相静电贡献，通过自洽反应场计算得到。计算采用类导体极化连续介质模型（C-PCM）处理静电相互作用，但原子半径取“内禀原子库仑半径”。第二项称为空腔–色散–溶剂结构（CDS）项，来自溶质与第一溶剂化层中溶剂分子之间的短程相互作用。该项由分别正比于溶质各原子的溶剂可及表面积的各项相加而成，比例系数称为原子表面张力，取决于几何结构。CDS 对溶剂化自由能的贡献为

$$\Delta G_{\mathrm{CDS} }=\sum_{k}^{\text{atoms} }\sigma_{k}A_{k}(\textbf{R},{R_{Z_{k} }+r_{s} }) + \sigma^{\mathrm{[M]} }\sum_{k}^{\text{atoms} }A_{k}(\textbf{R},{R_{Z_{k} }+r_{s} }),$$

其中，$\sigma_{k}$ 和 $\sigma^{\mathrm{[M]} }$ 分别为原子 $k$ 的原子表面张力和分子表面张力，$A_{k}$ 为溶剂可及表面积（SASA）。SASA 取决于几何结构 **R**、所有原子的范德华半径集合 ${R_{Z_{k} }}$ 和溶剂半径 $r_{s}$。构造可及表面时，将溶剂半径加到每个原子的范德华半径上。程序采用 Bondi 半径计算 CDS 贡献。

更多细节见 Marenich 等人的原始论文 {cite}`marenich2009`。发表使用 SMD 计算结果的工作时，应引用该论文，并同时引用介绍 ORCA 中 C-PCM 实现的文献 {cite}`garcia_neese_gcs`，因为 SMD 使用了这一实现。

SMD 可与单行列式 SCF 方法（HF 和 DFT）及 CASSCF 方法联用，进行单点计算和几何优化。对于后 SCF 方法，溶剂化校正在参考波函数层面进行。在输入文件中可按如下方式启用 SMD 溶剂化模型：

```orca
! SMD(solvent)
```

其中，`solvent` 是 SMD 库中的 179 种溶剂之一（见 {numref}`table:list-solvents`）。 也可以在 `%cpcm` 块中指定 SMD：

```orca
%cpcm
  smd true             # turn on SMD
  SMDsolvent "solvent" # specify the name of solvent from the list
end
```

无论采用哪种调用方式，ORCA 都会根据所选溶剂自动设置相应的 SMD 默认参数。如有需要，也可在 `%cpcm` 块中手动指定 SMD 计算使用的溶剂描述符。

```orca
%cpcm
  soln      # index of refraction at optical frequencies at 293 K
  soln25    # index of refraction at optical frequencies at 298 K
  sola      # Abraham's hydrogen bond acidity
  solb      # Abraham's hydrogen bond basicity
  solg      # relative macroscopic surface tension
  solc      # aromaticity, fraction of non-hydrogenic solvent atoms
            # that are aromatic carbon atoms
  solh      # electronegative halogenicity, fraction of non-hydrogenic
            # solvent atoms that are F, Cl, or Br
 end
```

下面以水分子在水中溶剂化的输入为例：

```orcainput
! B3LYP def2-SVP tightscf SMD(water)

* xyz 0 1
O  -0.00000018976103    0.00606010894837    0.00000000004527
H   0.76098169249695   -0.58891312953082   -0.00000000000022
H  -0.76098151333900   -0.58891299029372   -0.00000000000022
*
```

在 SCF 计算开始前，程序输出以下 SMD 信息：


```orca
--------------------
CPCM SOLVATION MODEL
--------------------
CPCM parameters:
  Epsilon                                         ...      78.3550
  Refrac                                          ...       1.3328
  Rsolv                                           ...       1.3000
  Surface type                                    ... GAUSSIAN VDW
  Discretization scheme                           ... Constant charge density
    Threshold for H atoms                         ...       5.0000 (charges/Ang^2)
    Threshold for non-H atoms                     ...       5.0000 (charges/Ang^2)
  Epsilon function type                           ...         CPCM
Solvent:                                          ... WATER
SMD-CDS solvent descriptors:
  Soln                                            ...       1.3328
  Soln25                                          ...       1.3323
  Sola                                            ...       0.0000
  Solb                                            ...       0.0000
  Solg                                            ...       0.0000
  Solc                                            ...       0.0000
  Solh                                            ...       0.0000
Radii:
  Scheme                                          ... Element-dependent radii
  Radius for O  used is    2.8724 Bohr (=   1.5200 Ang.)
  Radius for H  used is    2.2677 Bohr (=   1.2000 Ang.)
Calculating surface                               ...        done! (  0.0s)
Cavity surface points                             ...          244
Cavity Volume                                     ...     130.0616
Cavity Surface-area                               ...     129.3354
Calculating surface distance matrix               ...        done! (  0.0s)
Performing Cholesky decomposition & store         ...        done! (  0.0s)
Overall time for CPCM initialization              ...                 0.0s
```

SCF 收敛后，程序输出 SMD 对总能量的贡献（标记为“SMD CDS”）。

```orca
               *****************************************************
               *                     SUCCESS                       *
               *           SCF CONVERGED AFTER  10 CYCLES          *
               *****************************************************

Recomputing exchange energy using gridx3       ... done (    0.056 sec)
Old exchange energy                            :     -1.791736873 Eh
New exchange energy                            :     -1.791694663 Eh
Exchange energy change after final integration :      0.000042211 Eh
Total energy after final integration           :    -76.335230273 Eh

SMD CDS free energy correction energy :                 1.44927     Kcal/mol
Total Energy after SMD CDS correction =               -76.332920707 Eh
             **** ENERGY FILE WAS UPDATED (water.en.tmp) ****

----------------
TOTAL SCF ENERGY
----------------

Total Energy       :        -76.33292070695327 Eh           -2077.12437 eV

Components:
Nuclear Repulsion  :          9.11286213981824 Eh             247.97359 eV
Electronic Energy  :        -85.43200537714571 Eh           -2324.72305 eV
One Electron Energy:       -123.06209110061025 Eh           -3348.68974 eV
Two Electron Energy:         37.63008572346453 Eh            1023.96669 eV
CPCM Dielectric    :         -0.01612924659271 Eh              -0.43890 eV
SMD CDS (Gcds)     :          0.00230956608299 Eh               0.06285 eV
```

ORCA 也提供 SMD18 模型 {cite}`engelageSMD18`。该模型改进了溴和碘的半径，即 C-PCM 部分构建空腔时采用的半径。研究表明，SMD18 能够准确描述溶液中的卤键相互作用。可在简单输入行中使用 `SMD18` 关键词调用：

```orca
! SMD(solvent) SMD18
```

也可通过 `%cpcm` 块调用：

```orca
%cpcm
  SMD18 true  # default = false
end
```

**[注意：]{.underline}**

-   使用 SMD 模型计算溶剂化自由能时，只需按式 {eq}`eq_smdg` 计算 $\Delta G_{\mathrm{S}}$。需注意，SMD 模型对气相和溶液相采用相同的浓度（1 mol/L）。因此，若采用 1 atm 的气相标准态，要将计算所得的 $\Delta G_{\mathrm{S} }$ 与实验值比较，须在计算值 $\Delta G_{\mathrm{S} }$ 上加上 1.89 kcal/mol 的浓度校正项。


```{index} DRACO
```

(sec:essentialelements.solvationmodels.draco)=
## 连续介质溶剂化的动态半径调整（DRACO）

DRACO 通过动态缩放原有的固定原子球半径来调整溶质空腔，从而改善隐式溶剂化模型的表现，尤其是溶剂化自由能的计算精度 {cite}`Plettdraco2024`。

该方法按下式缩放原子 $i$ 的原始半径 $r_i$：

$$
r_{i\text{scale}} = f_{i\text{scale}}r_i
$$ (eq_dracosc)

缩放因子 $f_{i\text{scale}}$ 由下式确定：

$$
f_{i\text{scale}} = \text{erf}(a_Z(q_{\text{eff},i}-b_Z)) + 1
$$ (eq_dracof)

其中，$q_{\text{eff},i}$ 是有效部分电荷，定义为

$$
q_{\text{eff},i} = q_i + k_Zq_i\text{CN}_i
$$ (eq_dracoq)

其中，$q_i$ 是原子部分电荷。参数 $a_Z$、$b_Z$ 和 $k_Z$ 均随元素而异，$\text{CN}_i$ 为分数配位数。

对于氧原子，还需在 $f_{i\text{scale}}$ 中加入一项取决于 Abraham 氢键酸度（$\alpha$）的校正：

$$
f_{i\text{scale}}^{\text{O}} = f_{i\text{scale}} +c_{\text{O}}(0.43-\alpha)
$$ (eq_dracoo)

其中，参数 $c_{\text{O}}$ 在单独使用 C-PCM 时和在 SMD 中取值不同。式 {eq}`eq_dracoo` 的校正仅用于满足 $\alpha<0.43$ 的溶剂。

DRACO 已针对乙腈、DMSO、甲醇和水完成 C-PCM 和 SMD 参数化。式 {eq}`eq_dracof`、{eq}`eq_dracoq` 和 {eq}`eq_dracoo` 中各元素的参数见 <https://github.com/grimme-lab/DRACO>。

要将 DRACO 与 C-PCM 或 SMD 配合使用，可在简单输入行中指定以下关键词：

```orca
! CPCM(solvent) DRACO
```

或

```orca
! SMD(solvent) DRACO
```

也可通过 `%cpcm` 块启用：

```orca
%cpcm
  DRACO true
end
```

在 ORCA 中，式 {eq}`eq_dracoq` 所需的部分电荷默认用电负性均衡（EEQ）电荷模型计算，即 D4 所用的模型 {cite}`caldeweyher2019`。也可选用电荷扩展 Hückel（CEH）模型 {cite}`grimme2023AOmin`。通过 `%cpcm` 块中的以下设置选择 DRACO 的电荷模型：

```orca
%cpcm
  draco_charges ceh  # default = eeq
end
```

若指定使用 CEH 电荷，ORCA 需运行 XTB 计算以生成这些电荷。XTB 版本须为 6.7.1 或更高（较早版本无法生成 CEH 电荷，见 {ref}`sec:programs.general` 节）。式 {eq}`eq_dracoq` 中的分数配位数按 GFN2-XTB 计算所述的方法求得。{cite}`grimme2019xtb`


DRACO 可用于单点能计算（支持 CEH 和 EEQ 电荷）及几何优化（支持 EEQ 电荷）{cite}`wittmann2025draco`。目前尚未实现解析 Hessian 矩阵中的 DRACO 贡献，需要计算 Hessian 矩阵时应指定 `numfreq`。

启用 DRACO 时，空腔表面的离散化采用每个球面电荷数固定的方案，默认每个球面有 194 个 Lebedev 点。如 {ref}`sec:essentialelements.solvationmodels.gaussian_charge` 节所述，未启用 DRACO 的 C-PCM/SMD 计算默认采用等密度方案。对 DRACO 而言，固定点数尤其适用于几何优化，因为构成空腔的球的半径在每个优化步都会改变。若 ORCA 对 DRACO 默认采用等密度方案，同一原子的 Lebedev 网格可能在相邻两步之间发生变化，导致总能量及其梯度不连续。如有需要，仍可用 `DRACOisodens` 选项在 `%cpcm` 块中为 DRACO 计算指定等密度方案：

```orca
%cpcm
  dracoisodens true  # default = false
end
```

```{index} openCOSMO-RS
```

(sec:essentialelements.solvationmodels.opencosmors)=
## OpenCOSMO-RS

ORCA 提供 openCOSMO-RS 接口 {cite}`gerlachcosmors2022,Muellercosmors2025`。openCOSMO-RS 是 COSMO-RS 模型 {cite}`cosmors_1995,cosmors_1998` 的开源实现。该模型广泛用于学术界和工业界的流体相热力学性质预测。

COSMO-RS 的基本思想是将液相中的分子间相互作用描述为相互作用的表面片段的系综。通过对理想导体（$\epsilon = \infty$）中的溶质和溶剂分别进行量子化学计算，得到各表面片段的性质。片段间的相互作用自由能是一组描述符的函数，其中最重要的是屏蔽电荷密度（$\sigma$）。

ORCA 所用 COSMO-RS 模型的完整说明见文献 {cite}`gerlachcosmors2022,Muellercosmors2025`，代码见 <https://github.com/TUHH-TVT>。专为 ORCA 6.0 建立的参数化方案名为 openCOSMO-RS 24a。相应的可执行程序名为 `openCOSMORS`，随 ORCA 6.0 二进制程序一同分发，由 ORCA 在需要时内部调用。

COSMO-RS 是 ORCA 中的一类特殊计算。指定 COSMO-RS 后，ORCA 对溶质和溶剂进行一系列单点能计算，再调用 openCOSMO-RS 可执行程序。计算需要提供溶质和溶剂的几何结构，最终得到溶质在该溶剂中的溶剂化自由能。具体流程如下：

1. 计算气相溶质的单点能。
2. 计算导体（$\epsilon = \infty$）中溶质的单点能。
3. 计算导体（$\epsilon = \infty$）中溶剂的单点能。
4. 调用 openCOSMO-RS 可执行程序进行 COSMO-RS 计算，求得溶剂化性质。

第 1 至第 3 步均为 BP86/def2-TZVPD 水平的 DFT 计算。ORCA 6.0 的 COSMO-RS 参数正是在这一理论水平上标定的。如下文所述，用户可以更换泛函和基组，但不建议这样做。

在第 2 和第 3 步中，为得到光滑的 $\sigma$ 分布曲线，ORCA 会舍弃面积小于 0.01 Å$^2$ 的表面片段。这两步中，构建溶质和溶剂空腔所用的某些元素半径也不同于常规 C-PCM 计算（不使用 COSMO-RS）的默认值。这是因为随附的 openCOSMO-RS 可执行程序采用针对 ORCA 6.0 的专门参数化方案，调整了 COSMO-RS 参数，也调整了 C-PCM 部分若干元素的半径。

第 4 步完成后，ORCA 输出文件将列出溶质在该溶剂中的溶剂化自由能（$\Delta G_{\mathrm{S}}$）。在 ORCA 6.0 中，openCOSMO-RS 的用途仅限于计算 $\Delta G_{\mathrm{S}}$。

(sec:essentialelements.solvationmodels.usecosmors)=
### 运行 ORCA/COSMO-RS 计算
ORCA/COSMO-RS 计算由 `%cosmors` 块控制，需要输入溶质和溶剂两种结构。溶质坐标与其他计算一样直接写入输入文件。溶剂结构则有两种提供方式：

1. 从数据库读取溶剂结构。
2. 用单独的文件提供溶剂结构。

采用方案 1 时，需按如下方式指定溶剂：

```orca
COSMORS(Solvent)
```

也可通过 `%cosmors` 块指定：

```orca
%cosmors
  solvent "Solvent"
end
```

ORCA 内置的溶剂见 {numref}`table:list-solvents`。例如，计算水分子在乙腈中的溶剂化时，输入文件如下：

```orcainput
!COSMORS(Acetonitrile)
* xyz 0 1
O    0.00000006589375       0.00157184228646       0.00000000004493
H    0.77316868532439      -0.58666889665624      -0.00000000000005
H   -0.77316876182122      -0.58666895650640      -0.00000000000005
*
```

若要自行提供溶剂结构（方案 2），需准备一个扩展名为 **.cosmorsxyz** 的独立文件。文件名（不含扩展名）由 `%cosmors` 块中的 `solventfilename` 选项指定。例如，计算丙酮在水中的溶剂化自由能时，ORCA 输入文件如下：

```orcainput
%cosmors
  solventfilename "water"
end

* xyz 0 1
H    1.99757808828569      0.25022586507917      0.72957579847856
C    1.44666788654273      0.06088176074125     -0.18975506731892
H    1.67115809398389      0.82690156694531     -0.93346420198265
H    1.76410010378270     -0.89580894800398     -0.61702931492419
C   -0.03218812888253     -0.00668250402989      0.08117960952503
O   -0.47126229461002     -0.06383203315654      1.21590571064657
C   -0.93671505604705     -0.00759565576779     -1.12174123739234
H   -0.88761294036774      0.97611724740670     -1.59852429171257
H   -0.58940208311204     -0.73299176093053     -1.85998395179737
H   -1.96332366957567     -0.22151553828368     -0.83026305352213
*
```

溶剂（水）的结构存放在 `water.cosmorsxyz` 文件中：

```orca
3
0 1
O    0.00000006589375       0.00157184228646       0.00000000004493
H    0.77316868532439      -0.58666889665624      -0.00000000000005
H   -0.77316876182122      -0.58666895650640      -0.00000000000005
```
第一行是原子数，第二行给出电荷和自旋多重度。

COSMO-RS 的结果位于 ORCA 输出文件中 `OPENCOSMO-RS CALCULATION` 一行之后。程序首先列出理论水平、溶质和溶剂的信息。对于上述丙酮在水中的算例，输出如下：

```orca
------------------------------------------------------------------------------
                          OPENCOSMO-RS CALCULATION
------------------------------------------------------------------------------

----------------------
GENERAL INFORMATION
----------------------
Calculation method                          ... DFT
Functional                                  ... BP86
Basis set                                   ... DEF2-TZVPD

----------------------
SOLUTE INFORMATION
----------------------
Number of atoms                             ...     10
Total charge                                ...      0
Multiplicity                                ...      1

CARTESIAN COORDINATES (ANGSTROEM)
  H      1.997578    0.250226    0.729576
  C      1.446668    0.060882   -0.189755
  H      1.671158    0.826902   -0.933464
  H      1.764100   -0.895809   -0.617029
  C     -0.032188   -0.006683    0.081180
  O     -0.471262   -0.063832    1.215906
  C     -0.936715   -0.007596   -1.121741
  H     -0.887613    0.976117   -1.598524
  H     -0.589402   -0.732992   -1.859984
  H     -1.963324   -0.221516   -0.830263

----------------------
SOLVENT INFORMATION
----------------------
Solvent name                                ... water
Number of atoms                             ...      3
Total charge                                ...      0
Multiplicity                                ...      1

CARTESIAN COORDINATES (ANGSTROEM)
  O      0.000000    0.001572    0.000000
  H      0.773169   -0.586669   -0.000000
  H     -0.773169   -0.586669   -0.000000
```

随后，ORCA 列出每一步量子化学计算的最终单点能，以及相应 ORCA 输出重定向到的文件：

```orca
----------------------------------------------
Single Point Calculation (solute / gas-phase)
----------------------------------------------
Output single point calculation redirected to >test.solute_vac.lastout

FINAL SINGLE POINT ENERGY (Solute-gas-phase)     -193.233975714789

----------------------------------------------
Single Point Calculation (solute / CPCM)
----------------------------------------------
Output single point calculation redirected to >test.solute_cpcm.lastout

FINAL SINGLE POINT ENERGY (Solute-CPCM)     -193.243987123912

----------------------------------------------
Single Point Calculation (solvent / CPCM)
----------------------------------------------
Output single point calculation redirected to >test.solvent_cpcm.lastout

FINAL SINGLE POINT ENERGY (Solvent-CPCM)      -76.479155022866
```

输出上述信息后，ORCA 调用 openCOSMO-RS 可执行程序，在以下部分列出 $\Delta G_{\mathrm{S}}$：

```orca
----------------------
SOLVATION DATA
----------------------
Reference temperature             :          298.15 K
Free energy of solvation (dGsolv) : -0.006626234385 Eh   -4.158026 kcal/mol

Note: In order to calculate the free energy of the solvated solute (Gsolv),
      one should add the computed dGsolv to the "Final Gibbs free energy"
      (Gvac = H-T*S) of the solute in gas-phase. That is: Gsolv = Gvac +
      dGsolv. Here, the Gvac has been calculated previously after a frequency
      calculation of the solute at a certain level of theory and printed
      in the "THERMOCHEMISTRY" block.
```

如 COSMO-RS 输出的最后一段所述，要得到溶质在指定溶剂中的 Gibbs 自由能，应将算得的 $\Delta G_{\mathrm{S}}$ 加到气相溶质的 `Final Gibbs free energy` 上。

**[注意：]{.underline}** 上述 ORCA/openCOSMO-RS 流程对气相和溶液中的溶质使用同一结构。但随溶质及溶剂种类不同，两种环境中的结构可能相差很大。ORCA 也可以对该流程所需的三个体系分别进行结构优化，即 (1) 气相中的溶质、(2) 导体中的溶质、(3) 导体中的溶剂。为此，须通过 `dftfunc` 指定优化所用的理论水平。该设置通常专用于指定 DFT 泛函，但此处例外，允许附加优化关键词：

```orca
%cosmors
  dftfunc  "BP86 tightopt"
end
```

(sec:essentialelements.solvationmodels.opencosmors.keywords)=
### OpenCOSMO-RS 关键词

ORCA 输入文件的 `%cosmors` 块中可设置以下参数：

```orca
%cosmors
  aeff              5.925  # Effective contact area between surface segments (Å^2)
  lnalpha           0.202  # Logarithm of the misfit prefactor
  lnchb             0.166  # Hydrogen bond (HB) strength parameter
  chbt              1.50   # Parameter for the temperature dependence of the HB
  sigmahb           9.61e-3 # HB threshold parameter (e/Å^2)
  rav               0.50   # Radius to average ideal screening charges in Å
  fcorr             2.40   # Parameter adjusted from dielectric screening energies
  ravcorr           1.00   # Additional radius to calculate the misfit energy in Å
  astd              41.624 # Standard surface area (normalization factor) in Å^2
  zcoord            10.0   # Coordination number
  dgsolv_eta       -4.4480 # Offset for the solv. energy calculation
  dgsolv_omegaring  0.2630 # Correction for solv. energy of molecules with rings
  temp              298.15 # Reference temperature in Kelvin
  dftfunc           "BP86" # String for the DFT functional
  dftbas            "def2-TZVPD"  # String for the basis set
  solvent           "THF"  # Solvent from the internal database
  solventfilename   "water" # Name of the .cosmorsxyz solvent file
  orbs_vac          false  # Reuse the gas-phase orbitals for the calculation
                           # involving the solute in a conductor
end
```
不建议更改 COSMO-RS 参数的默认值。

```{index} PTE, PTES
```

(sec:essentialelements.solvationmodels.cc)=
## 耦合簇方法中的隐式溶剂化

对于采用隐式溶剂化描述的体系，耦合簇拉格朗日函数 $\mathcal{L}$ 写为 {cite}`cammi2009,caricato2011,garcia_neese_cc_cpcm`：

$$
\mathcal{L}(\Lambda,T)=\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T} H_0 \mathrm{e}^T|\psi_0\rangle+\frac{1}{2}\mathbf{\overline{Q}}(\Lambda,T)\cdot\mathbf{\overline{V} }(\Lambda,T)
$$ (eq_lag)

其中，$\psi_0$ 为参考波函数，$H_0$ 为孤立分子的哈密顿量。在 CCSD 中，算符 $T$ 由单激发和双激发定义（$T=T_1+T_2$）；$\Lambda$ 为退激发算符，用拉格朗日乘子表示：

$$
T=T_1+T_2=\sum_{ia}t_a^ia_a^+a_i+\sum_{ijab}t_{ab}^{ij}a_a^+a_b^+a_ja_i
$$ (eq_t)

$$
\Lambda=\sum_{ia}\lambda_i^aa_i^+a_a+\frac{1}{2}\sum_{ijab}\lambda_{ij}^{ab}a_i^+a_aa_j^+a_b
$$ (eq_mult)

这里，$t_a^i$ 和 $t_{ab}^{ij}$ 分别为波函数的单激发和双激发振幅，$a_i$ 和 $a_a^+$ 分别为标准的费米子湮灭算符和产生算符。用 $i,j,k,\dots$ 表示正则占据轨道，$a,b,c,\dots$ 表示虚轨道，$p,q,r\dots$ 表示一般轨道指标。

$\mathbf{\overline{Q} }$ 和 $\mathbf{\overline{V} }$ 分别是 C-PCM 算符 $\mathbf{Q}$ 和 $\mathbf{V}$ 的耦合簇期望值；这两个算符分别对应溶剂化电荷向量及各电荷位置处的溶质静电势向量。

$$
\mathbf{\overline{Q}}(\Lambda,T)=\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}\mathbf{Q}\mathrm{e}^T|\psi_0\rangle
$$ (eq_qbar1)

$$
\mathbf{\overline{V}}(\Lambda,T)=\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}\mathbf{V}\mathrm{e}^T|\psi_0\rangle
$$ (eq_vqbar1)

引入算符的正规乘积形式，即可改写式 {eq}`eq_lag`：

$$
X_N=X-\langle\psi_0|X|\psi_0\rangle=X-X_0
$$ (eq_normalf)

将上式代入式 {eq}`eq_lag`，并利用 $\mathbf{Q}$ 和 $\mathbf{V}$ 之间满足的关系式 {eq}`eq_cpcm`，即可将式 {eq}`eq_lag` 写为

$$
\begin{split}
\mathcal{L}(\Lambda,T)=&\langle\psi_0|H_0|\psi_0\rangle+\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}H_{0N}\mathrm{e}^T|\psi_0\rangle+\frac{1}{2}\mathbf{Q}_0\cdot\mathbf{V}_0+\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)+\frac{1}{2}\mathbf{\overline{Q} }_N(\Lambda,T)\cdot\mathbf{\overline{V} }_N(\Lambda,T)=\\
&=E_0+\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}H_{0N}\mathrm{e}^T|\psi_0\rangle+\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)+\frac{1}{2}\mathbf{\overline{Q} }_N(\Lambda,T)\cdot\mathbf{\overline{V} }_N(\Lambda,T)
\end{split}
$$ (eq_lag2)

其中，$\mathbf{Q}_0$ 和 $\mathbf{V}_0$ 分别为用波函数 $\psi_0$ 计算得到的 $\mathbf{Q}$ 向量和 $\mathbf{V}$ 向量，$E_0$ 为参考能量（$E_0=\langle\psi_0|H_0|\psi_0\rangle+\frac{1}{2}\mathbf{Q}_0\cdot\mathbf{V}_0$）。对式 {eq}`eq_lag2` 可采用不同的近似，具体取决于其末项 $\frac{1}{2}\mathbf{\overline{Q} }_N(\Lambda,T)\cdot\mathbf{\overline{V} }_N(\Lambda,T)$ 的计算方式。

ORCA 提供三种 CCSD/CPCM 方案：(i) PTE、(ii) PTE(S) 和 (iii) PTES，默认采用第三种。PTE 是“微扰理论与能量”（perturbation theory and energy）的缩写，S 表示单激发。通过 `CPCMccm` 选择方案。要查看 ORCA 实际使用的 CCSD/C-PCM 方案，可在输出文件的 `ORCA-MATRIX DRIVEN CI` 块中查找以 `CPCM scheme` 开头的行：

```orca
--------------------------------------------------------------------------------
                             ORCA-MATRIX DRIVEN CI
--------------------------------------------------------------------------------

--------------------------------
AUTOMATIC CHOICE OF INCORE LEVEL
--------------------------------

Memory available                           ...   2000.00 MB
Memory needed for S+T                      ...      9.26 MB
Memory needed for J+K                      ...     18.57 MB
Memory needed for DIIS                     ...    129.61 MB
Memory needed for 3-ext                    ...     72.69 MB
Memory needed for 4-ext                    ...    486.14 MB
Memory needed for triples                  ...      0.00 MB
 -> Final InCoreLevel    ... 5

Wavefunction type
-----------------
Correlation treatment                      ...      CCSD
Single excitations                         ... ON
Orbital optimization                       ... OFF
Calculation of Lambda equations            ... ON
Calculation of Brueckner orbitals          ... OFF
Perturbative triple excitations            ... OFF
CPCM scheme                                ... PTE(S)
Calculation of F12 correction              ... OFF
```

以下各节分别介绍 ORCA 支持的 CCSD/C-PCM 方案及其用法。

(sec:essentialelements.solvationmodels.sec_pte)=
### PTE 方案

在 PTE（微扰理论能量）方案中，式 {eq}`eq_lag2` 的最后一项取零（该项不依赖于 $\Lambda$ 和 $T$），因此有

$$
\mathcal{L}(\Lambda,T)=E_0+\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}H_{0N}\mathrm{e}^T|\psi_0\rangle+\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)
$$ (eq_pte_lag)

静电势 $\mathbf{\overline{V} }_N$ 可写为：

$$
\mathbf{\overline{V} }_N(\Lambda,T)=\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}\sum_{pq}\mathbf{v}_{pq}\{p^+q\}\mathrm{e}^T|\psi_0\rangle=\sum_{pq}\mathbf{v}_{pq}\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}\{p^+q\}\mathrm{e}^T|\psi_0\rangle=\sum_{pq}\mathbf{v}_{pq}\Gamma_{pq}
$$ (eq_vnlt)

这里使用了正规序算符的二次量子化形式 $\mathbf{V}_N=\sum_{pq}\mathbf{v}_{pq}\{p^+q\}$，其中 $\mathbf{v}_{pq}$ 是溶质静电势在 MO 基下的分量。矩阵 $\Gamma$ 为 CCSD 弛豫单电子密度矩阵。因此，溶剂对 $T$ 振幅方程的贡献来自 $\mathbf{\overline{V} }_N(\Lambda,T)$ 对 $\Lambda$ 振幅的导数（$\mathbf{Q}_0$ 不依赖于拉格朗日乘子）。此处，哈密顿量 $H_{0N}$ 包含一个依赖 Fock 矩阵元的项（$\sum_{pq}f_{pq}\{p^+q\}$），其函数形式与 $\mathbf{V}_N$ 相同。参考态计算中更新 Fock 矩阵时已计入 C-PCM 项，在 AO 基下该项为 $F_{\mu\nu}^{\mathrm{CPCM} }=\mathbf{Q}_0\cdot\mathbf{V}_{\mu\nu}$，因此 $\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)$ 已隐含在式 {eq}`eq_pte_lag` 中。

得到 $T$ 振幅后，总能量 $E$ 按下式计算：

$$
E=E_0+\langle\psi_0|\mathrm{e}^{-T}(H_{0N}+\mathbf{Q}_0\cdot\mathbf{V}_N)\mathrm{e}^T|\psi_0\rangle=E_0+\sum_{ia}F_{ia}t_a^i+\frac{1}{4}\sum_{ijab}\langle ij||ab\rangle\left(t_{ab}^{ij}+2t_a^it_b^j\right)
$$ (eq_ecc_pte)

因此，在 PTE 方案中，C-PCM 通过 $E_0$ 中的 $\frac{1}{2}\mathbf{Q}_0\cdot\mathbf{V}_0$ 项对 CC 能量作出贡献，并通过 Fock 矩阵元 $F_{ia}$（$F_{ia}=F_{ia}^0+\mathbf{Q}_0\cdot\mathbf{v}_{ia}$）产生隐式贡献。

PTE 方案对应于 `CPCMccm 0`，适用于采用 RHF 或 UHF 参考态的正则 CCSD 和 DLPNO-CCSD。例如，用 PTE 方案对水溶液中的体系进行闭壳层参考态 DLPNO-CCSD 计算时，输入如下：

```orca

! DLPNO-CCSD cc-pVTZ cc-PVTZ/C TightSCF CPCM(Water)

%cpcm
  CPCMccm 0
end

* xyzfile 0 1 water.xyz
```

(sec:essentialelements.solvationmodels.sec_pte_s)=
### PTE(S) 方案

在该方案中（S 表示单激发），式 {eq}`eq_lag2` 的最后一项依赖于 $T$ 振幅，但不依赖于 $\Lambda$ 振幅：

$$
\mathcal{L}(\Lambda,T)=E_0+\langle\psi_0|(1+\Lambda)\mathrm{e}^{-T}H_{0N}\mathrm{e}^T|\psi_0\rangle+\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)+\frac{1}{2}\mathbf{\overline{Q} }_N(T)\cdot\mathbf{\overline{V} }_N(T)
$$ (eq_pte_s_lag)

与 PTE 方案相同，C-PCM 对 $T$ 振幅方程的贡献来自式 {eq}`eq_pte_s_lag` 中的 $\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)$ 项，该项隐含在分子轨道基下的 Fock 矩阵元中。式 {eq}`eq_pte_s_lag` 的最后一项不依赖于 $\Lambda$ 振幅，因此对 $T$ 振幅方程没有贡献。不过，该项通过密度矩阵 $\Gamma$ 的矩阵元 $\gamma_{ai}$ 依赖于 $T$ 振幅，

$$
\gamma_{ai}=t_a^i+\sum_{me}\left(t_{ae}^{im}-t_e^it_a^m\right)\lambda_m^e-\frac{1}{2}\sum_{mnef}\lambda_{mn}^{ef}\left(t_{ef}^{in}t_a^m+t_{af}^{mn}t_e^i\right)
$$ (eq_gai)

因此，该项以下列形式对最终能量 $E$ 作出贡献：

$$
\frac{1}{2}\mathbf{\overline{Q} }_N(T)\cdot\mathbf{\overline{V} }_N(T)=\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)
$$ (eq_pte_s_ec)

由此得到体系总能量的最终表达式：

$$
\begin{split}
E&=E_0+\langle\psi_0|\mathrm{e}^{-T}(H_{0N}+\mathbf{Q}_0\cdot\mathbf{V}_N)\mathrm{e}^T|\psi_0\rangle+\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)=\\
&=E_0+\sum_{ia}F_{ia}t_a^i+\frac{1}{4}\sum_{ijab}\langle ij||ab\rangle\left(t_{ab}^{ij}+2t_a^it_b^j\right)+\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)\end{split}
$$ (eq_ecc_pte_s)

因此，在 PTE(S) 方案中，溶剂化体系的 CC 能量包含三项 C-PCM 贡献：（1）$E_0$ 中的 $\frac{1}{2}\mathbf{Q}_0\cdot\mathbf{V}_0$ 项；（2）隐含在 $\sum_{ia}F_{ia}t_a^i$ 中的 $\sum_{ia}\mathbf{Q}_0\cdot\mathbf{v}_{ia}t_a^i$ 项；（3）$\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)$ 项。

在 ORCA 中，该方案适用于常规 CCSD（RHF 和 UHF）及 DLPNO-CCSD（RHF 和 UHF）。要启用该方案，需在 `%cpcm` 块中加入 `CPCMccm 1`。

```orca

! DLPNO-CCSD cc-pVTZ cc-PVTZ/C TightSCF CPCM(Water)

%cpcm
  CPCMccm 1
end

* xyzfile 0 1 water.xyz
```

(sec:essentialelements.solvationmodels.sec_ptes)=
### PTES 方案

在该方案中，式 {eq}`eq_lag2` 最后一项中的 $\mathbf{\overline{Q} }_N$ 和 $\mathbf{\overline{V} }_N$ 均依赖于 $T$ 振幅，但其中只有一个依赖于 $\Lambda$ 振幅，

$$
\mathcal{L}(\Lambda,T)=E_0+\langle\psi_0|(1+\Lambda)\mathrm{e}^TH_{0N}\mathrm{e}^T|\psi_0\rangle+\mathbf{Q}_0\cdot\mathbf{\overline{V} }_N(\Lambda,T)+\frac{1}{2}\mathbf{\overline{Q} }_N(T)\cdot\mathbf{\overline{V} }_N(\Lambda,T)
$$ (eq_lptes)

C-PCM 项通过两种方式进入这些方程：与 PTE 和 PTE(S) 方案一样，通过 Fock 矩阵元隐式引入；此外，还通过 $\frac{1}{2}\mathbf{\overline{Q} }_N(T)\cdot\mathbf{\overline{V} }_N(\Lambda,T)$ 对 $\Lambda$ 的导数显式引入。若将式 {eq}`eq_lptes` 中最后一个 C-PCM 项记为 $\mathcal{L}_{\mathrm{CPCM} }$，则该项对 $T$ 振幅方程的贡献为：

$$
\frac{\partial\mathcal{L}_{\mathrm{CPCM} }}{\partial \lambda_i^a}=\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left[-\sum_jt_a^j\mathbf{v}_{ji}+\sum_bt_b^i\mathbf{v}_{ab}+\mathbf{v}_{ia}+\sum_{bj}\left(t_{ba}^{ji}-t_a^jt_b^i\right)\mathbf{v}_{bj}\right]
$$ (eq_ltesd1)

$$
\frac{\partial\mathcal{L}_{\mathrm{CPCM} }}{\partial \lambda_{ij}^{ab} }=\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left[-\frac{1}{2}\sum_kt_{ab}^{kj}\mathbf{v}_{ki}+\frac{1}{2}\sum_ct_{ac}^{ij}\mathbf{v}_{bc}-\frac{1}{2}\sum_{ck}\left(t_{ab}^{kj}t_c^i+t_{cb}^{ij}t_a^k\right)\mathbf{v}_{ck}\right]
$$ (eq_ltedd)

能量贡献的表达式与 PTE(S) 方案相同，但由于求解 $T$ 振幅的方程与 PTE(S) 略有不同，所得振幅的数值也不同。

$$
\begin{split}
E&=E_0+\langle\psi_0|\mathrm{e}^{-T}(H_{0N}+\mathbf{Q}_0\cdot\mathbf{V}_N)\mathrm{e}^T|\psi_0\rangle+\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)=\\
&=E_0+\sum_{ia}F_{ia}t_a^i+\frac{1}{4}\sum_{ijab}\langle ij||ab\rangle\left(t_{ab}^{ij}+2t_a^it_b^j\right)+\frac{1}{2}\left(\sum_{ai}t_a^i\mathbf{q}_{ai}\right)\cdot\left(\sum_{ai}t_a^i\mathbf{v}_{ai}\right)\end{split}
$$ (eq_ecc_ptes)

该方案是 ORCA 默认的 CCSD/C-PCM 方法，适用于常规 CCSD（RHF 和 UHF）及 DLPNO-CCSD（RHF 和 UHF）。此时，`%cpcm` 块中的 `CPCMccm` 取值为 2。由于 ORCA 默认采用 PTES 方案，只需在输入文件中指定溶剂信息即可使用该方法。

```orca

! DLPNO-CCSD cc-pVTZ cc-PVTZ/C TightSCF CPCM(Water)

* xyz 0 1
O  -0.00000018976103    0.00606010894837    0.00000000004527
H   0.76098169249695   -0.58891312953082   -0.00000000000022
H  -0.76098151333900   -0.58891299029372   -0.00000000000022
*
```

**CCSD/C-PCM 方案的使用说明**：

-   采用 PTE(S) 或 PTES 方案计算时，T 振幅方程收敛后，程序会在 `COUPLED CLUSTER ENERGY` 块中输出 C-PCM 对总能量的显式贡献（见式 {eq}`eq_ecc_pte_s` 和 {eq}`eq_ecc_ptes`）。这部分能量标记为 `C-PCM corr. term`，已计入相关能 `E(CORR)`。对于上面的输入示例，相应输出如下：

    ```orca
    ----------------------
    COUPLED CLUSTER ENERGY
    ----------------------

    E(0)                                       ...    -76.066903687
    E(CORR)(strong-pairs)                      ...     -0.267203798
    E(CORR)(weak-pairs)                        ...     -0.000106106
    E(CORR)(corrected)                         ...     -0.267309904
    C-PCM corr. term (included in E(CORR))     ...     -0.000003158
    E(TOT)                                     ...    -76.334213591
    Singles Norm <S|S>**1/2                    ...      0.017784967
    T1 diagnostic                              ...      0.006287935
    ```

    这一数值仅为 C-PCM 对相关能的部分贡献；C-PCM 还通过 T 振幅对相关能作出隐式贡献。

-   对于 PTE(S) 和 PTES 方案，ORCA 已实现 C-PCM 对 $\Lambda$ 方程的贡献，因此用户可请求计算非弛豫密度。

(sec:essentialelements.solvationmodels.keyword-list.detailed)=
## `%cpcm` 块的完整关键词列表

可通过 `%cpcm` 块指定的参数和选项如下：

```orca
%cpcm
  epsilon             80.0    # Dielectric constant
  refrac               1.0    # Refractive index
  rsolv                1.3    # Solvent probe radius in Angstroem
                              # (for SES-type cavities)
  rmin                 0.5    # Minimal GEPOL sphere radius in Angstroem
  pmin                 0.1    # Minimal distance between two surface points
                              # in Angstroem
  fepstype            cpcm    # Epsilon function type: cpcm, cosmo
  xfeps                0.0    # X parameter for the feps scaling function
  surfacetype vdw_gaussian    # Cavity surface: gepol_ses, gepol_sas
                                                vdw_gaussian, gepol_ses_gaussian
  ndiv                   5    # Maximum depth for recursive sphere generation
  num_leb              302    # Lebedev points for the Gaussian charge scheme
  radius[N]            1.3    # Atomic radius for atomic number N in Angstroem
  AtomRadii(N,1.4)            # Atomic radius for the Nth atom in Angstroem
  scale_gauss          1.2    # Scaling factor for the atomic radii in the
                                Gaussian charge scheme
  cut_area             0.0    # Cutoff for the area of a surface segment in a.u.
                                Only valid for the Gaussian charge scheme
  cut_swf             1e-7    # Cutoff for the switching function
                                Only valid for the Gaussian charge scheme
  thresh_h             5.0    # Threshold for the charge density on a hydrogen
                                atom in charges/Å^2 (isodensity scheme)
  thresh_noth          5.0    # Threshold for the charge density on non-hydrogen
                                atoms in charges/Å^2 (isodensity scheme)
  solvent          "water"    # Solvent name (for C-PCM)
  smd                 true    # Turn on SMD
  smdsolvent     "ethanol"    # Solvent name for SMD
  soln              1.3611    # Index of refraction at optical frequencies at 293 K
  soln25            1.3593    # Index of refraction at optical frequencies at 298 K
  sola                0.37    # Abraham's hydrogen bond acidity
  solb                0.48    # Abraham's hydrogen bond basicity
  solg               31.62    # Relative macroscopic surface tension
  solc                0.00    # Aromaticity, fraction of non-hydrogenic solvent
                              # atoms that are aromatic carbon atoms
  solh                0.00    # Electronegative halogenicity, fraction of
                              # non-hydrogenic solvent atoms that are F, Cl, or Br
  SMD18              false    # Turn on SMD18
  CPCMccm                0    # Coupled-cluster/C-PCM scheme (default = 2)
  cds_cpcm               0    # Use of the GVDW_nel or GSES_nel scheme
                              # (default = 0)
  draco               true    # Turn on DRACO (default = false)
  dracoisodens       false    # Use isodensity scheme for DRACO (default = false)
  draco_charges        ceh    # Charges used within DRACO (default = eeq)
  vopt          v_analytic    # Method to calculate the ESP at the position
                              # of the charges:
                              #   v_analytic (default): via analytic ESP integrals
                              #   v_numeric: via numerical integration
                              #   v_ri: via the RI-density
                              #   v_multipole: via BUPO
 fopt           f_analytic    # Method to calculate the C-PCM contribution to the
                              # Fock or Kohn-Sham matrix:
                              #   f_analytic (default): via the ESP integrals
                              #   f_numeric: via numerical integration
                              #   f_ri: via the RI-density
                              #   f_multipole: via BUPO
end
```
