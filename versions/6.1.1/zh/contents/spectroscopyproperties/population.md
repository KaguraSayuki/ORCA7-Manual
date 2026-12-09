```{index} 布居分析
```

(sec:spectroscopyproperties.pop)=
# 布居分析

与原子布居有关的量并非可观测量，因此不属于分子的固有性质，但在解释实验和计算结果时很有用。ORCA 提供多种方法来分析计算所得的 SCF 波函数。默认情况下，ORCA 通过 [Mulliken](sec:spectroscopyproperties.pop.mulliken)、[Löwdin](sec:spectroscopyproperties.pop.loewdin) 和 [Mayer](sec:spectroscopyproperties.pop.mayer) 布居分析，给出有关分子轨道和化学键的详细信息。

:::{seealso}
这些方法通常会产生大量方法特有的输出，一般建议参阅[输出控制](sec:essentialelements.output)一节。

`!ReducedPOP` 关键词尤其有用。它精简了布居分析部分的输出，列出各原子的轨道布居，并按基函数类型给出贡献百分比，有助于判断分子轨道的性质。
:::

(sec:spectroscopyproperties.pop.mulliken)=
## Mulliken 布居分析
```{index} Mulliken 布居分析
```

尽管 Mulliken 布居分析 {cite}`mulliken1955pop` 存在一些公认的严重局限，它仍是大多数量子化学程序采用的标准方法。该方法依据各基函数在分子中的原子归属以及基函数之间的重叠，对总密度进行划分。若将总电荷密度记为 $\rho \left({ \vec{r} } \right)$，电子总数记为 $N$，则有

$$\int{ \rho \left({ \vec{r} } \right)d\vec{r} } =N
$$ (eqn:299)

利用密度矩阵 $\mathrm{\mathbf{P} }$ 和基函数 $\phi$，可将密度写成

$$\rho \left({ \vec{r} } \right)=\sum\limits_{\mu \nu } { P_{\mu \nu } \phi
_{\mu } \left({ \vec{r} } \right)\phi_{\nu } \left({ \vec{r} } \right)}
$$ (eqn:300)

因此有

$$\int{ \rho \left({ \vec{{r} }} \right)d\vec{{r} }} =\sum\limits_{\mu \nu }
{P_{\mu \nu } \underbrace{ \int{ \phi_{\mu } \left({ \vec{{r} }} \right)\phi
_{\nu } \left({ \vec{{r} }} \right)d\vec{{r} }} }_{S_{\mu \nu } } }
$$ (eqn:301)

$$%\hspace{1cm}
=\sum\limits_{\mu \nu } { P_{\mu
\nu } S_{\mu \nu } }
$$ (eqn:302)

将每个基函数归属于相应的原子中心后，上式可改写为

$$\hspace{2.5cm}
=\sum\limits_A { \sum\limits_B
{\sum\limits_\mu{ ^{A}\sum\limits_\nu{ ^{B}P_{\mu \nu }^{AB} S_{\mu \nu
}^{AB} } } } }
$$ (eqn:303)

$$\hspace{4cm}
=\sum\limits_A { \sum\limits_\mu{^{A}\sum\limits_\nu{ ^{A}P_{\mu \nu }^{AA} S_{\mu \nu }^{AA} } } }
+2\sum\limits_A { \sum\limits_{B<A} { \sum\limits_\mu{ ^{A}\sum\limits_\nu{^{B}P_{\mu \nu }^{AB} S_{\mu \nu }^{AB} } } } }
$$ (eqn:304)

Mulliken 提议将第二项中每对原子的贡献在两者之间平分，据此将中心 $A$ 上的电子数 $N_{A}$ 定义为

$$N_{A} =\sum\limits_\mu{ ^{A}\sum\limits_\nu{ ^{A}P_{\mu \nu }^{AA} S_{\mu
\nu }^{AA} } } +\sum\limits_{B\ne A} { \sum\limits_\mu{ ^{A}\sum\limits_\nu{^{B}P_{\mu \nu }^{AB} S_{\mu \nu }^{AB} } } }
$$ (eqn:305)

从而满足 $\sum\limits_A { N_{A} } =N$。于是，分子中原子的电荷为

$$Q_{A} =Z_{A} -N_{A}
$$ (eqn:306)

其中，$Z_{A}$ 为原子 $A$ 的核芯电荷。分别以不同原子为中心的两个基函数所产生的交叉项称为重叠电荷。ORCA 据此定义 Mulliken 键级：

$$B_{AB} =2\sum\limits_\mu{ ^{A}\sum\limits_\nu{ ^{B}P_{\mu \nu }^{AB} S_{\mu
\nu }^{AB} } }
$$ (eqn:307)

(sec:spectroscopyproperties.pop.mulliken.basicusage)=
### 基本用法

可用输入关键词 `!MULLIKEN` 启用 Mulliken 布居分析：

```orca
! MULLIKEN
```
也可在 `%output` 块中使用 `Print[ P_Mulliken ] 1` 关键词请求此项输出。

```orca
%output
  Print[ P_Mulliken ] 1  # default = on
end
```

还可在 `%output` 块中设置其他选项，控制 Mulliken 布居分析的输出细节。Mulliken 布居分析默认开启。

```orca
%output
  Print[ P_AtCharges_M  ] 1     # Print atomic charges
  Print[ P_OrbCharges_M ] 1     # Print orbital charges
  Print[ P_FragCharges_M] 1     # Print fragment charges
  Print[ P_BondOrder_M  ] 1     # Print bond orders
  Print[ P_FragBondOrder_M ] 1  # Print fragment b.o.
  Print[ P_ReducedOrbPop_M ] 1  # Print reduced orb. Charges
  Print[ P_AtPopMO_M    ] 1     # Print atomic charges in each MO
  Print[ P_OrbPopMO_M   ] 1     # Print orbital populaiton for each MO
  Print[ P_ReducedOrbPopMO_M] 1 # Print reduced orbital pop for each MO
  Print[ P_FragPopMO_M  ] 1     # Print the fragment population for for each MO
end
```

通过这些选项可以获得有关计算所得波函数的详细信息，比直接查看分子轨道更方便。“约化轨道布居”是按角动量类型归并的布居。例如，将某个原子上所有 p$_{z}$ 轨道的布居相加，便得到该原子 p$_{z}$ 函数的约化轨道布居。

注意，对于[有限温度 HF 或 KS-DFT](sec:essentialelements.scf.finitetemp) 计算（`SmearTemp` $>$ 0 K、分数占据数或 [FOD 分析](sec:spectroscopyproperties.fod)），仅输出基于 $\rho^{FOD}$ 的 Mulliken 约化轨道电荷。 


(sec:spectroscopyproperties.pop.loewdin)=
## Löwdin 布居分析
```{index} Löwdin 布居分析
```

Löwdin 分析 {cite}`szabo1989modern` 比 Mulliken 分析更直观一些。Löwdin 方法利用对称正交化矩阵 $\mathrm{\mathbf{S} }^{-1/2}$ 变换基组，使不同基函数之间的重叠积分均为零。变换后的基函数虽然是多中心的，但在最小二乘意义下尽可能接近原先严格局域的原子基函数。布居分析正是利用了变换前后基函数的这种相似性。密度矩阵的变换为

$$\mathrm{\mathbf{P} }^{L}=\mathrm{\mathbf{S} }^{1/2}\mathrm{\mathbf{PS} }^{1/2}
$$ (eqn:308)

于是，原子布居为

$$N_{A} =\sum\limits_\mu{ ^{A}P_{\mu \mu }^{L} }
$$ (eqn:309)

键级按 Wiberg 指数 {cite}`wiberg1968tetrahedron` 定义。该指数最早用于半经验方法，这些方法从一开始便采用 Löwdin 基组：

$$B_{AB} =\sum\limits_\mu{ ^{A}\sum\limits_\nu{ ^{B}\left({ P_{\mu \nu }^{L} }
\right)^{2} } }
$$ (eqn:310)


(sec:spectroscopyproperties.pop.loewdin.basicusage)=
### 基本用法

可以使用输入关键词 `!LOEWDIN` 启用 Löwdin 布居分析。该分析默认开启，提供的信息比 Mulliken 分析略为详细。

```orca
! MULLIKEN
```
也可在 `%output` 块中使用 `Print[ P_Loewdin ] 1` 关键词请求此项输出：

```orca
%output
  Print[ P_Loewdin ] 1  # default = on
end
```

通过 `%output` 块可以控制 Löwdin 布居分析的输出细节：

```orca
%output
  Print[ P_AtCharges_L  ] 1     # Print atomic charges
  Print[ P_OrbCharges_L ] 1     # Print orbital charges
  Print[ P_FragCharges_L] 1     # Print fragment charges
  Print[ P_BondOrder_L  ] 1     # Print bond orders
  Print[ P_FragBondOrder_L ] 1  # Print fragment b.o.
  Print[ P_ReducedOrbPop_L ] 1  # Print reduced orb. Charges
  Print[ P_AtPopMO_L    ] 1     # Print atomic charges in each MO
  Print[ P_OrbPopMO_L   ] 1     # Print orbital population for each MO
  Print[ P_ReducedOrbPopMO_L] 1 # Print reduced orbital pop for each MO
  Print[ P_FragPopMO_L  ] 1     # Print the fragment population for each MO
end
```

此外，可以在 `%method` 块中设置输出键级的阈值。

```orca
%method
  LOEWDIN_BONDORDERTHRESH 0.05
end
```


(sec:spectroscopyproperties.pop.fmopop)=
## 前线分子轨道布居
```{index} 前线分子轨道布居分析
```

由于前线轨道通常尤为受关注，可使用“`FMOPop`”关键词请求输出 HOMO 和 LUMO 的 [Mulliken](sec:spectroscopyproperties.pop.mulliken) 和 [Löwdin](sec:spectroscopyproperties.pop.loewdin) 布居：

```orca
! FMOPop
```

输出中将分别列出 HOMO 和 LUMO 这两个前线轨道的 Mulliken 和 Löwdin 布居：

```orca
----------------------------------------------
FRONTIER MOLECULAR ORBITAL POPULATION ANALYSIS
----------------------------------------------

ANALYZING ORBITALS: HOMO=   6 LUMO=   7

-------------------------------------------------------------------------
   Atom        Q(Mulliken)     Q(Loewdin)     Q(Mulliken)     Q(Loewdin) 
              <<<<<<<<<<<<HOMO>>>>>>>>>>>>   <<<<<<<<<<<<LUMO>>>>>>>>>>>>
-------------------------------------------------------------------------
   0-C         0.937186        0.906827       0.804044        0.755610
   1-O         0.062814        0.093173       0.195956        0.244390
-------------------------------------------------------------------------
```


(sec:spectroscopyproperties.pop.mayer)=
## Mayer 布居分析
```{index} Mayer 布居分析
```

Mayer 成键分析 {cite}`mayer1983chem,mayer1984int,mayer1985theor,mayer1987modelling` 是定义具有化学意义的指标的另一种思路。Mayer 原子电荷与 Mulliken 电荷相同。Mayer 键级定义为

$$B_{AB} =\sum\limits_\mu{ ^{A}\sum\limits_\nu{ ^{B}\left({ \mathrm{\mathbf{PS} }}
\right)_{\mu \nu } \left({ \mathrm{\mathbf{PS} }} \right)_{\nu \mu } +\left({ \mathrm{\mathbf{RS} }} \right)_{\mu \nu }
\left({ \mathrm{\mathbf{RS} }} \right)_{\nu \mu } } }
$$ (eqn:311)

这里，$\mathrm{\mathbf{P} }$ 为总电子密度矩阵，$\mathrm{\mathbf{R} }$ 为自旋密度矩阵。由此得到的 Mayer 键级很有用。原子 $A$ 的 Mayer 总价定义为

$$V_{A} =2N_{A} -\sum\limits_\mu{ ^{A}\sum\limits_\nu{ ^{A}\left({ \mathrm{\mathbf{PS} }} \right)_{\mu \nu } \left({ \mathrm{\mathbf{PS} }} \right)_{\nu \mu } } }
$$ (eqn:312)

在常见成键情形下，采用常规基组时，$V_{A}$ 应较接近原子 $A$ 在化学意义上的价数（例如碳原子应接近四价）。成键价为

$$X_{A} =V_{A} -\sum\limits_{B\ne A} { B_{AB} }
$$ (eqn:313)

最后，自由价（衡量继续成键能力的指标）为

$$F_{A} =V_{A} -X_{A}
$$ (eqn:314)


(sec:spectroscopyproperties.pop.mayer.basicusage)=
### 基本用法

可以使用 `!MAYER` 关键词启用 Mayer 布居分析：

```orca
! MAYER
```

也可在 `%output` 块中使用 `Print[ P_Mayer ] 1` 关键词请求此项输出：

```orca
%output
  Print[ P_Mayer ] 1  # default = on
end
```

此项分析的输出简短，无法进一步调整其详略。Mayer 布居分析默认开启。此外，可以在 `%method` 块中设置输出键级的阈值。

```orca
%method
  MAYER_BONDORDERTHRESH 0.1
end
```


(sec:spectroscopyproperties.pop.natural)=
## 自然布居分析
```{index} 自然布居分析, NBO 分析
```

如果可以使用 Weinhold 课题组开发的 `gennbo` 程序的某个版本[^a]，即可通过 [NBO 接口](sec:spectroscopyproperties.nbo)进行自然布居分析。

[^a]: 有关 NBO 程序的信息见 <http://nbo7.chem.wisc.edu>。

:::{important}
只有正确配置 NBO 程序后才会执行自然布居分析（NPA），否则 ORCA 将跳过此项分析。
:::


(sec:spectroscopyproperties.pop.natural.basicusage)=
### 基本用法

可以使用 `!NPA` 关键词启用自然布居分析：

```orca
! NPA
```

也可在 `%output` 块中使用 `Print[ P_NPA ] 1` 关键词请求此项输出：

```orca
%output
  Print[ P_NPA ] 1  # default = off
end
```


(sec:spectroscopyproperties.pop.hirshfeld)=
## Hirshfeld 布居分析
```{index} Hirshfeld 布居分析
```


Hirshfeld 划分法是“分子中的原子”（AIM）方法中最常用的方案之一。{cite}`hirshfeld1977` 在该方法中，分子内原子 A 的密度 $\rho_A(\vec{r})$ 写为

$$
\rho_A(\vec{r}) = \rho(\vec{r})w_A(\vec{r})
$$ (eq_aim_charge)

这里，$\rho(\vec{r})$ 为位置 $\vec{r}$ 处的总电荷密度，$w_A(\vec{r})$ 为权重函数。在 Hirshfeld 方法中，该函数为

$$
w_A(\vec{r}) = \frac{\rho_A^0(\vec{r})}{\rho^0(\vec{r})}
$$ (eq_w_hirshfeld)
其中，$\rho_A^0(\vec{r})$ 为原子 $A$ 的参考自由原子密度，$\rho^0(\vec{r})=\sum_A\rho_A^0(\vec{r})$ 为各参考原子密度叠加而成的前分子密度。式 {eq}`eq_aim_charge` 中所用的这一比值称为“持股份额”（_stockholder_）。由式 {eq}`eq_aim_charge` 和式 {eq}`eq_w_hirshfeld` 可以算得 Hirshfeld 电荷：

$$
Q_A^{\mathrm{Hirsh.}} = Z_A -\int\rho_A(\vec{r})d\vec{r}
$$ (eq_q_hirshfeld)

在 ORCA 的 Hirshfeld 方法中，每种元素的参考自由原子密度均用一组高斯 s 函数拟合得到。


(sec:spectroscopyproperties.pop.hirshfeld.basicusage)=
### 基本用法

可以使用输入关键词 `!HIRSHFELD` 启用 Hirshfeld 布居分析。

```orca
! HIRSHFELD
```
也可在 `%output` 块中使用 `Print[ P_Hirshfeld ] 1` 关键词请求此项输出：

```orca
%output
  Print[ P_Hirshfeld ] 1  # default = off
end
```


(sec:spectroscopyproperties.pop.hirshfeld.example)=
### 示例

下面以水分子为例，计算其 Hirshfeld 电荷：

```orcainput
!HF cc-pVDZ TightSCF HIRSHFELD

* xyz 0 1
  O    0.00000006589375       0.00157184228646       0.00000000004493
  H    0.77316868532439      -0.58666889665624      -0.00000000000005
  H   -0.77316876182122      -0.58666895650640      -0.00000000000005
*
```

ORCA 在输出文件中给出以下信息：

```orca
------------------
HIRSHFELD ANALYSIS
------------------

Total integrated alpha density =      4.999998580
Total integrated beta density  =      4.999998580

  ATOM     CHARGE      SPIN
   0 O   -0.333756    0.000000
   1 H    0.166879    0.000000
   2 H    0.166879    0.000000

  TOTAL   0.000003    0.000000
```

```{index} MBIS
```

(sec:spectroscopyproperties.pop.mbis)=
## MBIS 电荷
```{index} MBIS 布居分析
```


最小基组迭代持股份额法（MBIS）是 Hirshfeld 方法的一种变体。{cite}`mbis2016` 其基本思想是，将参考自由原子密度 $\rho_A^0(\vec{r})$ 展开为一组以该原子为中心的 s 型 Slater 函数 $\rho_{Ai}^0(\vec{r})$，并采用最小函数集：

$$
\rho_A^0(\vec{r}) = \sum_{i=1}^{m_A}\rho_{Ai}^0(\vec{r})
$$ (eq_sum_mbis)

其中 $\rho_{Ai}^0(\vec{r})$ 为

$$
\rho_{Ai}^0(\vec{r}) = \frac{N_{Ai}}{\sigma_{Ai}^38\pi}\mathrm{exp}\left(-\frac{\left|\vec{r}-\vec{R_A}\right|}{\sigma_{Ai}}\right)
$$ (eq_rai_mbis)

这里，$m_A$ 是原子 $A$ 的壳层数。各壳层的布居数 $N_{Ai}$ 和宽度 $\sigma_{Ai}$ 可分别写为

$$
N_{Ai} = \int\rho(\vec{r})\frac{\rho_{Ai}^0(\vec{r})}{\rho^0(\vec{r})}d\vec{r}
$$ (eq_nai_mbis)

$$
\sigma_{Ai}=\frac{1}{3N_{Ai}}\int\rho(\vec{r})\frac{\rho_{Ai}^0(\vec{r})}{\rho^0(\vec{r})}\left|\vec{r}-\vec{R_A}\right| d\vec{r}
$$ (eq_sai_mbis)

MBIS 方法采用迭代算法计算分子中原子（AIM）的密度 $\rho_A(\vec{r})$。（1）为各 $N_{Ai}$ 和 $\sigma_{Ai}$ 生成初始估计值，并按式 {eq}`eq_sum_mbis` 和 {eq}`eq_rai_mbis` 计算前原子密度。（2）按式 {eq}`eq_nai_mbis` 和 {eq}`eq_sai_mbis` 求得一组新的 $N_{Ai}$ 和 $\sigma_{Ai}$。（3）若 $\rho_A(\vec{r})$ 已收敛，则停止迭代，否则返回步骤（1），使用 $N_{Ai}$ 和 $\sigma_{Ai}$ 的最新估计值。

MBIS 迭代结束后，按下式计算 MBIS 电荷：

$$
Q_A^{\mathrm{MBIS.}} = Z_A -\int\rho_A(\vec{r})d\vec{r}
$$ (eq_q_mbis)


(sec:spectroscopyproperties.pop.mbis.basicusage)=
### 基本用法

可以使用输入关键词 `!MBIS` 启用 MBIS 布居分析。

```orca
! MBIS
```
也可在 `%output` 块中使用 `Print[ P_MBIS ] 1` 关键词请求此项输出：

```orca
%output
  Print[ P_MBIS ] 1  # default = off
end
```

MBIS 电荷的收敛阈值默认为 $10^{-6}$，可通过 `%method` 块中的 `MBIS_CHARGETHRESH` 参数修改：

```orca
%method
  MBIS_CHARGETHRESH 0.0001
end
```


(sec:spectroscopyproperties.pop.mbis.quantities)=
### 与 MBIS 有关的物理量
ORCA 还可以输出以下与 MBIS 有关的物理量： 

1. 原子偶极矩， 
2. 原子四极矩，
3. 原子八极矩，以及 
4. MBIS 密度的三阶径向矩 $\left(\langle r^3\rangle_A = \int \left|\vec{r}-\vec{R_A}\right|^3\rho_A(\vec{r})d\vec{r}\right)$。 

这些性质的输出由 `%method` 块中的 `MBIS_LARGEPRINT` 控制：

```orca
%method
  MBIS_LARGEPRINT true  # default = false
end
```

若启用此选项，程序将在电荷达到收敛阈值后额外执行一次迭代。

计算原子偶极矩、四极矩和八极矩时，默认以各原子自身的中心为原点。也可通过 `%method` 块中的 `MBIS_ORIGIN_MULT` 关键词定义所有原子共用的全局原点：

```orca
%method
  MBIS_ORIGIN_MULT  CenterOfCoords     # origin of coordinate system (0,0,0)
                    CenterOfMass       # center of mass
                    CenterOfNucCharge  # center of nuclear charge
                    CenterXYZ          # arbitrary position, set coordinates
		                       # with MBIS_ORIMULT_XYZ
                    CenterOfEachAtom   # center of each atom (default)
  MBIS_ORIMULT_XYZ  x,y,z # set the coordinates, otherwise 0,0,0 (unit: Angstrom)
end
```

(sec:spectroscopyproperties.pop.mbis.example)=
### 示例

以下用 cc-pVDZ 基组对氯仿分子进行 HF 计算，并请求 MBIS 电荷：

```orca
!HF cc-pVDZ TightSCF MBIS

* xyz 0 1
  C   -0.00000997794639     -0.00091664148112      0.45499807439812
  H    0.00000069467312      0.00031189002174      1.53703126401237
  Cl   0.00003188789531      1.69433732001280     -0.08420513240263
  Cl   1.46635420502892     -0.84684178730039     -0.08421103795485
  Cl  -1.46637680965097     -0.84689178125304     -0.08420916805301
*
```

ORCA 在输出文件末尾给出以下信息：

```orca
------------------
MBIS ANALYSIS
------------------

Convergence threshold (charges)      ...        1.000e-06
Number of iterations                 ...        46

Total integrated alpha density       ...     29.000001385
Total integrated beta density        ...     29.000001385

  ATOM     CHARGE    POPULATION     SPIN
   0 C    0.208633    5.791367    0.000000
   1 H    0.169417    0.830583    0.000000
   2 Cl  -0.126877   17.126877    0.000000
   3 Cl  -0.125586   17.125586    0.000000
   4 Cl  -0.125590   17.125590    0.000000

  TOTAL  -0.000003   58.000003    0.000000

 MBIS VALENCE-SHELL DATA:
  ATOM   POPULATION   WIDTH(A.U.)
   0 C    4.122213    0.508675
   1 H    0.830583    0.358785
   2 Cl   8.532439    0.524031
   3 Cl   8.531380    0.523959
   4 Cl   8.531381    0.523959
```
第二个块对应价层 Slater 函数，其特征由布居数 $N_{A,v}$ 和宽度 $\sigma_{A,v}$ 描述。

```{index} CHELPG
```

(sec:spectroscopyproperties.pop.chelpg)=
## CHELPG 电荷
```{index} CHELP 电荷
```

还可以采用 Breneman 和 Wiberg 提出的基于网格静电势求电荷的方法（CHELPG）计算原子电荷。{cite}`breneman1990` 在这一方法中，通过拟合原子电荷来再现分子周围规则网格上的静电势，同时约束所有原子电荷之和等于分子的总电荷。还可添加一个约束，使 CHELPG 电荷同时再现分子的总偶极矩。

(sec:spectroscopyproperties.pop.chelpg.basicusage)=
### 基本用法

在 ORCA 中，既可在计算中直接请求 CHELPG 电荷，也可用独立工具 [`orca_chelpg`](sec:utilities.chelpg) 计算。采用第一种方式时，在输入文件的简单输入行中加入 `!CHELPG` 即可。

```orca
! CHELPG
```

其他设置可通过 `%chelpg` 块控制。

```orca
%chelpg
  GRID 0.3       # Spacing of the regular grid in Angstroems
  RMAX 2.8       # Maximum distance of all atoms to any gridpoint in Angstroems
  VDWRADII COSMO # VDW Radii of Atoms, COSMO default
           BW    # Breneman, Wiberg radii
  DIPOLE FALSE   # If true, then the charges also reproduce the total dipole moment
end
```

默认使用 COSMO 范德华半径剔除靠近原子核的网格点，因为所有原子都有相应的半径定义。BW 半径与之接近，但仅对少数原子类型有定义。

所得电荷可能在一定程度上取决于分子的空间取向，在对称分子中也可能出现人为差异。增大 CHELPG 网格可尽量减小这些影响，具体可设置 `%chelpg` 块中的 `GRID` 参数，或使用简单输入关键词 `!CHELPG(LARGE)`。

```orca
! CHELPG(LARGE)
```

若要求计算所得的 CHELPG 电荷同时再现分子的总偶极矩和静电势，必须在 `%chelpg` 块中加入以下设置：

```orca
%chelpg
  DIPOLE TRUE  # The default is set to FALSE
end
```

具体而言，该约束分别作用于总偶极矩的 $x$、$y$、$z$ 分量，使它们准确再现由单电子积分算得的总偶极矩的三个分量。


```{index} RESP
```

(sec:spectroscopyproperties.pop.resp)=
## RESP 电荷
```{index} RESP 电荷
```

ORCA 也可以计算 RESP 电荷 {cite}`baylyRESP_1993`。该方法在 CHELPG 电荷拟合中加入限制，以避免过拟合。在主输入行中使用 `!RESP` 即可按默认设置计算。

如原始论文所述，计算 RESP 电荷时可采用二次或双曲型惩罚函数，默认采用双曲型。两种形式最多需要两个惩罚参数，默认值为 $a=0.0005$ 和 $b=0.1$。

可以在 `%CHELPG` 块中按以下方式修改这些值：

```orca
%chelpg
  RESPWA 0.01   # for the a value
  RESPWB 0.002  # for the b value
end
```

惩罚函数的形式可按以下方式选择：

```orca
%chelpg
  RESPPENALTY QUADRATIC # default is HYPREBOLIC
end
```

如有需要，还可以通过专用文件为各原子分别指定 $a$ 参数和参考电荷 $q_0$：

```orca
%chelpg
  RESPWFILE     "wfilename" # these will define the weights (or a parameters)
                            # for each atom
  RESPQREFFILE  "qfilename" # these might define reference charges different
                            # from zero
end
```

两个文件的格式均类似于 `.xyz` 文件：第一行为原子数，第二行为注释，其后每行仅含一个数，依次给出各原子的权重或参考电荷。权重和参考电荷必须分别保存于两个文件中。

:::{Note}
  这里所得的 RESP 电荷与其他软件的结果**不一定相同**。主要有两个原因：各程序使用的网格不同；有些软件采用分阶段拟合，先使用一组权重，再改用另一组，而这里不采用这种处理方式。
:::

(sec:spectroscopyproperties.pop.lsa)=
## 局域自旋分析
```{index} 局域自旋分析
```

在化学中，常用局域自旋态描述开壳层体系之间的相互作用。例如，在双核或寡核过渡金属簇中，处于局域高自旋态的开壳层离子之间的“交换耦合”已得到广泛研究。有机化学中的双自由基也是表现出这一现象的典型体系。然而在量子力学中，总自旋是整个体系的性质，并非局域性质。总自旋的平方 $S^2$ 以及总自旋在 z 轴上的投影 $S_z$ 均与非相对论哈密顿量对易，因此可以按好量子数 $S$ 和 $M$ 将非相对论哈密顿量的本征函数分类：

$${\mathbf{S} }_{}^2\left|{ \Psi _{}^{SM} } \right\rangle = S(S + 1)\left|{ \Psi _{}^{SM} } \right\rangle$$

$$S_z^{}\left|{ \Psi _{}^{SM} } \right\rangle = M\left|{ \Psi _{}^{SM} } \right\rangle$$

其中，$\left|{ \Psi _{}^{SM} } \right\rangle$ 是非相对论哈密顿量的精确本征函数，或是仍以总自旋为好量子数的近似波函数。总自旋为各电子自旋之和：

$${\mathbf{S} } = \sum\limits_i { {\mathbf{s} }(i) }$$

因此，

$${\mathbf{S} }_{}^2 = \sum\nolimits_{i,j} { {\mathbf{s} }(i){\mathbf{s} }(j) }$$

是体系的双电子性质。要为局域自旋这一具有明确化学意义的概念给出严格的量子力学描述，并非易事。对此已有多种处理方案，这里采用 Clark 和 Davidson 提出的方法 {cite}`clark2001localspin`。以下方程已在 ORCA 的 SCF 和 CASSCF 模块中实现。

Clark 和 Davidson 定义了满足以下性质的片段投影算符：

$$P_A^{}P_B^{} = \delta _{AB}^{}P_A^{}$$

以及：

$$\sum\limits_A { P_A^{} }  = 1$$

利用下列恒等式：

$${\mathbf{S} } = \sum\limits_i { \sum\limits_A { {\mathbf{s} }(i)P_{A(i) }^{} } }$$

$${\mathbf{S} } = \sum\limits_A { \sum\limits_i { {\mathbf{s} }(i)P_A^{}(i) } }$$

$$\,\,\,\, = \sum\limits_A { {\mathbf{S} }_A^{}(i) }$$

他们证明，局域自旋算符满足自旋算符的标准关系：

$${\mathbf{S} }_A^{} = { \mathbf{S} }_A^\dagger$$

$${\mathbf{S} }_A^{} \times{ \mathbf{S} }_A^{} = i\hbar{ \mathbf{S} }_A^{}$$

因此有

$${\mathbf{S} }_{}^2 = \sum\limits_A { \sum\limits_B { {\mathbf{S} }_A^{}{\mathbf{S} }_B^{} } }$$

由此还得到一个重要关系：

$${\mathbf{S} }_A^{}{\mathbf{S} }_B^{} = \sum\limits_i { \sum\limits_j { {\mathbf{s} }(i){\mathbf{s} }(j) } P_A^{}(i)P_B^{}(j) }$$

$$\,\,\,\,\,\,\,\,\,\,\,\, = { \textstyle{3 \over 4} }\delta _{AB}^{}\sum\limits_A { P_A^{}(i) }  + \sum\limits_i { \sum\limits_{j > i} { {\mathbf{s} }(i){\mathbf{s} }(j)\{ P_A^{}(i)P_B^{}(j) + P_A^{}(j)P_B^{}(i)\} } }$$

引入一阶和二阶密度矩阵：

$$\gamma ({\mathbf{x} },{\mathbf{x'} }) = N\int{ \Psi ({\mathbf{x} },{\mathbf{x} }_2^{},...,{\mathbf{x} }_N^{})\Psi _{}^*({\mathbf{x'} },{\mathbf{x} }_2^{},...,{\mathbf{x} }_N^{}) } d{\mathbf{x} }_2^{}...d{\mathbf{x} }_N^{}$$

$$\Gamma ({\mathbf{x} }_1^{},{\mathbf{x'} }_1^{};{\mathbf{x} }_2^{},{\mathbf{x'} }_2^{}) = \left({
\begin{matrix}
   N  \cr 
   2  \cr 
\end{matrix}
} \right)\int{ \Psi ({\mathbf{x} }_1^{},{\mathbf{x} }_2^{},...,{\mathbf{x} }_N^{})\Psi _{}^*({\mathbf{x'} }_1^{},{\mathbf{x'} }_2^{},...,{\mathbf{x} }_N^{}) } d{\mathbf{x} }_3^{}...d{\mathbf{x} }_N^{}$$

（其中 ${\textstyle{N \choose 2} }= { \textstyle{1 \over 2} }N(N - 1)$）。 于是得到

$$\left\langle { {\mathbf{S} }_A^{}{\mathbf{S} }_B^{} } \right\rangle = { \textstyle{3 \over 4} }\delta _{AB}^{}tr(\gamma P_A^{}) + 2tr(P_A^{}(1)P_B^{}(2){\mathbf{s} }(1){\mathbf{s} }(2)\Gamma (1,1;2,2))$$

位点 A 上的电子数和 $S_z^A$ 的期望值可表示如下：

$$\left\langle { S_z^A} \right\rangle = { \textstyle{1 \over 2} }tr(\gamma _{}^{\alpha  - \beta }P_A^{})$$

$$\left\langle { N_{}^A} \right\rangle = tr(\gamma _{}^{\alpha  + \beta }P_A^{})$$

用分子轨道表示即为

$$\left\langle { S_z^A} \right\rangle = { \textstyle{1 \over 2} }\sum\limits_{p,q} { \gamma _{pq}^{\alpha  - \beta }\left\langle { p|P_A^{}|q} \right\rangle}$$

$$\left\langle { N_{}^A} \right\rangle = \sum\limits_{p,q} { \gamma _{pq}^{\alpha  + \beta }\left\langle { p|P_A^{}|q} \right\rangle}$$

McWeeny 和 Kutzelnigg {cite}`mcweeny1968independentparticle` 证明，在求 s(1)s(2) 的期望值时，双体密度中相关的不可约部分可以用不含自旋变量的二阶密度矩阵表示：

$$R_0^{(0) }(1,1';2,2') =  - { \textstyle{1 \over 3} }\Gamma (1,1';2,2') - { \textstyle{2 \over 3} }\Gamma (2,1';1,2')$$

$$\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\, =  - { \textstyle{1 \over 3} }\sum\limits_{pqrs} { \Gamma _{rs}^{pq}p(1)q(1')r(2)s(2') }  + 2\Gamma _{rs}^{pq}p(2)q(1')r(1)s(2')$$

$$\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\, =  - { \textstyle{1 \over 3} }\sum\limits_{pqrs} { (\Gamma _{rs}^{pq} + 2\Gamma _{ps}^{rq})p(1)q(1')r(2)s(2') }$$

对自旋积分后，归一化因子为 $3 \over 4$。由此得到

$$\left\langle { {\mathbf{S} }_A^{}{\mathbf{S} }_B^{} } \right\rangle = { \textstyle{3 \over 4} }\delta _{AB}^{}tr(\gamma P_A^{}) + { \textstyle{6 \over 4} }tr(P_A^{}(1)P_B^{}(2)R_0^{(0) }(1,1;2,2))$$

执行积分后得

$$\left\langle { {\mathbf{S} }_A^{}{\mathbf{S} }_B^{} } \right\rangle = { \textstyle{3 \over 4} }\delta _{AB}^{}tr(\gamma P_A^{}) - \underbrace{ {\textstyle{6 \over 4} }{\textstyle{1 \over 3} }}_{{\textstyle{1 \over 2} }}\sum\limits_{pqrs} { (\Gamma _{rs}^{pq} + 2\Gamma _{ps}^{rq})P_{pq}^AP_{rs}^B}$$

这便是最终表达式，可能也是最紧凑的形式。投影算符有多种定义方式，最简单的是对基组作 Löwdin 正交化：

$$\left|{ \mu_L^A} \right\rangle = \sum\limits_{\nu _{}^A} { \left|{ \nu _{}^A} \right\rangle S_{\mu \nu }^{ - 1/2} }$$

其中，$L$ 表示 Löwdin 基组。分子轨道在该正交基中的表示为

$${\mathbf{c} }_L^{} = { \mathbf{S} }_{}^{ + 1/2}{\mathbf{c} }$$

密度矩阵则为

$${\mathbf{P} }_L^{} = { \mathbf{S} }_{}^{ + 1/2}{\mathbf{PS} }_{}^{ + 1/2}$$

片段投影算符定义为

$$P_A^{} = \sum\limits_{\mu _L^{} \in A} { \left|{ \mu _L^{} } \right\rangle\left\langle { \mu _L^{} } \right|}$$

Clark 和 Davidson 提出了一种稍复杂的投影算符，先消除片段内部基函数间的重叠。为此引入矩阵 U，对于两个片段，其形式为

$${\mathbf{U} } = \left( 
    \begin{matrix}{ {\mathbf{S} }_A^{ - 1/2} } & { \mathbf{0} }  \cr{ \mathbf{0} } & { {\mathbf{S} }_B^{ - 1/2} }  \cr 
 \end{matrix}
 \right)$$

其中，下标 A 所标识的矩阵块对应于属于片段 A 的基函数。类似地，

$${\mathbf{U} }_{}^{ - 1} = \left( 
    \begin{matrix}{ {\mathbf{S} }_A^{ + 1/2} } & { \mathbf{0} }  \cr{ \mathbf{0} } & { {\mathbf{S} }_B^{ + 1/2} }  \cr 

 \end{matrix}
 \right)$$

则初步变换后的重叠矩阵为

$${\mathbf{\overline S} } = { \mathbf{U} }_{}^\dagger{ \mathbf{SU} }$$

该矩阵的片段内对角块均为单位矩阵，其他位置仍有非零元素。最后对这一重叠矩阵作正交化，得到全局正交的 Löwdin 基组。相应的分子轨道系数按下式变换：

$${\mathbf{c} }_L^{} = { \mathbf{S} }_{}^{ + 1/2}{\mathbf{U} }_{}^{ - 1}{\mathbf{c} }$$

对于两个分子轨道 i 和 j，投影算符的矩阵元为

$$\left\langle { i|P_A^{}|j} \right\rangle = \sum\limits_{\mu _L^{} \in A} { \sum\limits_{\kappa _L^B\tau _L^C} { \left\langle { \kappa _L^B|\mu _L^A} \right\rangle\left\langle { \mu _L^A|\tau _L^C} \right\rangle c_{\kappa i}^Lc_{\tau j}^L} }$$

$$\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\, = \sum\limits_{\mu _L^{} \in A} { \sum\limits_{\kappa _L^B\tau _L^C} { \delta _{AB}^{}\delta _{AC}^{}\delta _{\kappa \mu }^{}\delta _{\tau \mu }^{}c_{\kappa i}^Lc_{\tau j}^L} }$$

$$\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\, = \sum\limits_{\mu _L^{} \in A} { c_{\mu i}^Lc_{\mu j}^L}$$

对于单个自旋非限制性行列式，Herrmann 等人 {cite}`herrmann2005localspin` 给出了期望值的正确表达式：

$$\begin{aligned}
  & \left\langle { {\mathbf{S} }_A^{}{\mathbf{S} }_B^{} } \right\rangle = { \textstyle{3 \over 4} }\delta _{AB}^{}\left\{{ \sum\limits_i { P_{ii}^A}  + \sum\limits_{\bar i} { P_{\bar i\bar i}^A} } \right\} \cr 
  & \,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\, + { \textstyle{1 \over 4} }\left\{{ \sum\limits_{ij} { P_{ii}^AP_{jj}^B}  + \sum\limits_{\bar i\bar j} { P_{\bar i\bar i}^AP_{\bar j\bar j}^B}  - \sum\limits_{ij} { P_{ij}^AP_{ij}^B}  - \sum\limits_{\bar i\bar j} { P_{\bar i\bar j}^AP_{\bar i\bar j}^B}  - \sum\limits_{\bar ij} { P_{\bar i\bar i}^AP_{jj}^B}  - \sum\limits_{i\bar j} { P_{ii}^AP_{\bar j\bar j}^B} } \right\} \cr 
  & \,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\, - \sum\limits_{i\bar j} { P_{i\bar j}^AP_{i\bar j}^B}  \cr\end{aligned}$$

ORCA 的实现采用了这一表达式。

局域自旋分析使用简便，只需将分子划分为[片段](#sec:essentialelements.fragmentation)，其余步骤均自动完成。例如，在解离极限下，两个氮原子的总自旋为 S=0，而每个氮原子局部均处于高自旋态（S=3/2）。考虑以下测试作业：

```orcainput
! HF def2-SVP UHF TightSCF PModel 

%scf brokensym 3,3 end 

* xyz 0 1
N(1) 0 0 0
N(2) 0 0 1094
*
```

相应的输出为：

```orca
-------------------
LOCAL SPIN ANALYSIS (Loewdin* projector)
-------------------


(1) A.E. Clark; E.R. Davison J. Chem. Phys. (2001), 115(16), pp 7382-7392 
(2)  C. Herrmann, M. Reiher, B.A. Hess J. Chem. Phys. (2005) 122, art 034102-1

Number of fragments       = 2
Number of basis functions = 28
Number of atoms           = 2

   ... Fragment AO indices were mapped
   ... intra-fragment orthogonalization completed
   ... Global Loewdin orthogonalizer constructed
   ... Loewdin orthogonalized occupied orbitals constructed


 <SA*SB>        1            2     
----------------------------------
   1    :     3.7568  
   2    :    -2.2500       3.7568  


               <SzA>      Seff(A)
        --------------------------
   1    :     1.5000      1.5017
   2    :    -1.5000      1.5017
```

结果与预期完全一致。同样的分析也可在 CASSCF 水平上进行：

```orcainput
! HF def2-SVP UHF TightSCF PModel

%casscf nel 6 norb 6 nroots 1 end 

* xyz 0 1
N(1) 0 0 0
N(2) 0 0 1094
*
```

结果如下：

```orca
<SA*SB>        1            2     
----------------------------------
   1    :     3.7500  
   2    :    -3.7500       3.7500  


               <SzA>*      Seff(A)
        --------------------------
   1    :       n.a.      1.5000
   2    :       n.a.      1.5000

* = for a singlet state all <SzA> values are zero by definition
```

这一结果也明确验证了上述预期。此外，若 nroots > 1，输出还会分别列出每个根对应的态的分析结果。

再看一个稍复杂的例子：典型的反铁磁耦合 Fe(III) 过渡金属二聚体。可采用如下输入：

```orcainput
! PBE def2-SV(P) TightSCF KDIIS SOSCF PModel

%scf
  brokensym 5,5
end


* xyz -2 1
Fe(1)	-1.93818	 0.53739	-0.00010
Fe(2)	 1.06735	 0.47031	 0.00029
S(3)	-0.38935	 2.59862	-0.00983
S(3)	-0.48170	-1.59050	 0.01091
S(1)	 2.68798	 0.43924	 1.99710
S(1)	 2.68692	 0.42704	-1.99712
S(2)	-3.55594	 0.56407	-1.99889
S(2)	-3.55850	 0.58107	 1.99646
H(1)	 3.91984	 0.39462	 1.47608
H(1)	 3.91940	 0.39536	-1.47662
H(2)	-4.78410	 0.69179	-1.48280
H(2)	-4.78991	 0.49249	 1.47983
*
```

其中，两个桥连硫原子分别归入两个金属位点，各分配一个。

```orca
 <SA*SB>        1            2            3
-----------------------------------------------
   1    :     7.3346
   2    :    -4.5300       7.3349
   3    :    -0.7229      -0.7230       1.9403


               <SzA>      Seff(A)
        --------------------------
   1    :     1.7561      2.2540
   2    :    -1.7562      2.2541
   3    :     0.0001      0.9800
```

计算结果符合预期。各位点的局域自旋接近高自旋 Fe(III) 离子的理想值 2.5。

(sec:spectroscopyproperties.pop.UNO)=
## UHF 自然轨道（UNO）的布居分析
```{index} UHF 自然轨道（UNO）的布居分析
```

要对 [UHF 自然轨道](sec:modelchemistries.hftype.uhfno)进行布居分析，可以在 `%output` 块中设置相应的输出选项：

```orca
%output
  Print[ P_UNO_OccNum     ] = 1;        # Occupation numbers
  Print[ P_UNO_AtPopMO_M  ] = 0;        # Mulliken atom pop. per UNO
  Print[ P_UNO_OrbPopMO_M] = 0;         # Mulliken orbital pop. per UNO
  Print[ P_UNO_ReducedOrbPopMO_M] = 0;  # Mulliken reduced orbital pop. per UNO
  Print[ P_UNO_AtPopMO_L  ] = 0;        # Loewdin atom pop. per UNO
  Print[ P_UNO_OrbPopMO_L] = 0;         # Loewdin orbital pop. per UNO
  Print[ P_UNO_ReducedOrbPopMO_L] = 0;  # Loewdin reduced orbital pop. per UNO
end
```

## 关键词
```{index} 布居分析关键词
```

布居分析的常用关键词汇总于 {numref}`tab:spectroscopyproperties.pop.keywords.simple`、{numref}`tab:spectroscopyproperties.pop.keywords.block.output`、{numref}`tab:spectroscopyproperties.pop.keywords.block.method` 和 {numref}`tab:spectroscopyproperties.pop.keywords.block.chelpg`。

(tab:spectroscopyproperties.pop.keywords.simple)=
:::{table} 布居分析的简单输入关键词。
| 关键词                         | 说明                                                                                                                       |
|:--------------------------------|:----------------------------------------------------------------------------------                                                |
| `AllPop`                        | 启用所有布居分析                                                                                                 |
| `NoPop`                         | 关闭所有布居分析                                                                                               |
| `ReducedPop`                    | 输出各分子轨道的约化轨道布居                                                                                         |
| `NoReducedPop`                  | 关闭约化轨道布居的输出                                                                               |
| `Mulliken`                      | 启用[Mulliken](sec:spectroscopyproperties.pop.mulliken) 分析                                                 |
| `NoMulliken`                    | 关闭 Mulliken 分析                                                                                          |
| `Loewdin`                       | 启用[Löwdin](sec:spectroscopyproperties.pop.loewdin) 分析                                                    |
| `NoLoewdin`                     | 关闭 Löwdin 分析                                                                                            |
| `Mayer`                         | 启用[Mayer](sec:spectroscopyproperties.pop.mayer) 分析                                                       |
| `NoMayer`                       | 关闭 Mayer 分析                                                                                             |
| `NPA`                           | 启用[NPA](sec:spectroscopyproperties.pop.natural) 分析，需使用 NBO 程序                                                     |
| `NBO`                           | 启用[NPA](sec:spectroscopyproperties.pop.natural) 和 [NBO](sec:spectroscopyproperties.nbo) 分析，需使用 NBO 程序  |
| `NoNBO`                         | 关闭 NBO 分析                                                                                                                   |
| `NoNPA`                         | 关闭 NPA 和 NBO 分析                                                                                                           |
| `MBIS`                          | 启用[MBIS](sec:spectroscopyproperties.pop.mbis) 分析                                                         |
| `CHELPG`                        | 计算[CHELPG](sec:spectroscopyproperties.pop.chelpg) 电荷                                                   |
| `CHELPG(LARGE)`                 | 计算[CHELPG](sec:spectroscopyproperties.pop.chelpg) 电荷，采用大型网格                                   |
:::

(tab:spectroscopyproperties.pop.keywords.block.output)=
:::{table} 布居分析的 `%output` 块输入关键词及选项。
| 关键词                         | 选项                    | 说明                                            |
|:--------------------------------|:--------------------------|:-------------------------------------------------------|
| `Print[ <option> ]`             | `P_Mayer`                 | 输出Mayer布居分析（默认开启）         |
|                                 | `P_NatPop`                | 输出自然布居分析（默认关闭）      |
|                                 | `P_NPA`                   | 输出自然布居分析（默认关闭）      |
|                                 | `P_Hirshfeld`             | 输出Hirshfeld布居分析（默认关闭）    |
|                                 | `P_MBIS`                  | 输出MBIS布居分析（默认关闭）         |
|                                 | `P_Mulliken`              | 输出Mulliken布居分析（默认开启）      |
|                                 | `P_AtCharges_M`           | 输出Mulliken分析中的原子电荷                          |
|                                 | `P_OrbCharges_M`          | 输出Mulliken分析中的轨道电荷                         |
|                                 | `P_FragCharges_M`         | 输出Mulliken分析中的片段电荷                        |
|                                 | `P_FragBondOrder_M`       | 输出Mulliken分析中的片段间键级                    |
|                                 | `P_BondOrder_M`           | 输出Mulliken分析中的键级                             |
|                                 | `P_ReducedOrbPop_M`       | 输出Mulliken分析中的约化轨道电荷                 |
|                                 | `P_FragPopMO_M`           | 输出Mulliken分析中的各分子轨道的片段布居         |
|                                 | `P_FragOvlMO_M`           | 输出Mulliken分析中的各片段对的重叠布居   |
|                                 | `P_AtPopMO_M`             | 输出Mulliken分析中的各分子轨道的原子电荷               |
|                                 | `P_OrbPopMO_M`            | 输出Mulliken分析中的各分子轨道的轨道布居          |
|                                 | `P_ReducedOrbPopMO_M`     | 输出Mulliken分析中的各分子轨道的约化轨道布居  |
|                                 | `P_Loewdin`               | 输出 Löwdin 布居分析（默认开启）       |
|                                 | `P_AtCharges_L`           | 输出Löwdin分析中的原子电荷                           |
|                                 | `P_OrbCharges_L`          | 输出Löwdin分析中的轨道电荷                          |
|                                 | `P_FragCharges_L`         | 输出Löwdin分析中的片段电荷                         |
|                                 | `P_FragBondOrder_L`       | 输出Löwdin分析中的片段间键级                     |
|                                 | `P_BondOrder_L`           | 输出Löwdin分析中的键级                              |
|                                 | `P_ReducedOrbPop_L`       | 输出Löwdin分析中的约化轨道电荷                  |
|                                 | `P_FragPopMO_L`           | 输出Löwdin分析中的各分子轨道的片段布居          |
|                                 | `P_FragOvlMO_L`           | 输出Löwdin分析中的各片段对的重叠布居    |
|                                 | `P_AtPopMO_L`             | 输出Löwdin分析中的各分子轨道的原子电荷                |
|                                 | `P_OrbPopMO_L`            | 输出Löwdin分析中的各分子轨道的轨道布居           |
|                                 | `P_ReducedOrbPopMO_L`     | 输出Löwdin分析中的各分子轨道的约化轨道布居   |
|                                 | `P_Fragments`             | 输出片段信息                             |
|                                 | `P_GUESSPOP`              | 输出初猜的布居                        |
|                                 | `P_UNO_FragPopMO_M`       | 输出各 UNO 的 Mulliken 片段布居             |
|                                 | `P_UNO_OrbPopMO_M`        | 输出各 UNO 的 Mulliken 轨道布居                    |
|                                 | `P_UNO_AtPopMO_M`         | 输出各 UNO 的 Mulliken 原子电荷                  |
|                                 | `P_UNO_ReducedOrbPopMO_M` | 输出各 UNO 的 Mulliken 约化轨道布居            |
|                                 | `P_UNO_FragPopMO_L`       | 输出各 UNO 的 Löwdin 片段布居              |
|                                 | `P_UNO_OrbPopMO_L`        | 输出各 UNO 的 Löwdin 轨道布居                     |
|                                 | `P_UNO_AtPopMO_L`         | 输出各 UNO 的 Löwdin 原子电荷                   |
|                                 | `P_UNO_ReducedOrbPopMO_L` | 输出各 UNO 的 Löwdin 约化轨道布居             |
|                                 | `P_UNO_OccNum`            | 输出各 UNO 的占据数                       |
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.25}\Y{0.2}\Y{0.55}
:::
(tab:spectroscopyproperties.pop.keywords.block.method)=
:::{flat-table} 布居分析的 `%method` 块输入关键词及选项。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词
  - 选项
  - 说明
* - `LOEWDIN_BONDORDERTHRESH`
  - `<real>`
  - 设置 Löwdin 键级的输出阈值（默认 0.05）
* - `MAYER_BONDORDERTHRESH`
  - `<real>`
  - 设置 Mayer 键级的输出阈值（默认 0.1）
* - `MBIS_CHARGETHRESH`
  - `<real>`
  - 设置 MBIS 电荷的收敛阈值（默认 $10^{-6}$）
* - `MBIS_LARGEPRINT`
  - `true`/`false`
  - 启用[与 MBIS 有关的物理量](sec:spectroscopyproperties.pop.mbis.quantities)的输出（默认 false）
* - `MBIS_ORIGIN_MULT`
  - `CenterOfCoords`
  - 将 MBIS 性质计算的原点设为坐标系原点 (0,0,0)
* - 
  - `CenterOfMass`
  - 将 MBIS 性质计算的原点设为质心
* - 
  - `CenterOfNucCharge`
  - 将 MBIS 性质计算的原点设为核电荷中心
* - 
  - `CenterXYZ`
  - 将 MBIS 性质计算的原点设为任意位置，用 `MBIS_ORIMULT_XYZ` 指定坐标
* - 
  - `CenterOfEachAtom`
  - 分别以各原子的中心为原点计算 MBIS 性质（默认）
* - `MBIS_ORIMULT_XYZ`
  - `<x,y,z>`
  - 指定坐标，未指定时取 0,0,0（单位为埃）
:::

:::{raw} latex
\endgroup
:::

(tab:spectroscopyproperties.pop.keywords.block.chelpg)=
:::{table} CHELPG 电荷计算的 `%chelpg` 块输入关键词及选项。
| 关键词                         | 选项                    | 说明                                                                     |
|:--------------------------------|:--------------------------|:--------------------------------------------------------------------------------|
| `GRID`                          | `<real>`                  | 规则网格间距，单位为 Å（默认 0.3）                                |
| `RMAX`                          | `<real>`                  | 原子与网格点之间的最大距离，单位为 Å（默认 2.8）             |
| `VDWRADII`                      | `COSMO`                   | 使用原子的 COSMO 范德华半径（默认）                           |
|                                 | `BW`                      | 使用 Breneman 和 Wiberg 半径                                       |
| `DIPOLE`                        | `false`/`true`            | 若为 true，所得电荷还将再现总偶极矩（默认值为 `false`） |
:::
