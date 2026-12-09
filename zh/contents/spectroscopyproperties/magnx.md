```{index} 破缺对称性波函数与交换耦合
```

(sec:spectroscopyproperties.magnx)=
# 破缺对称性波函数与交换耦合

Heisenberg--Dirac--van Vleck 哈密顿量以唯象参数 $J_{\mathrm{AB} }$ 描述两个自旋体系之间的相互作用。估算这一参数的常用方法是“破缺对称性”方法。其唯象哈密顿量为：

$$H_{\mathrm{HDvV} } = -2J_{\mathrm{AB} } \vec{{S} }_{\mathrm{A} } \vec{{S} }_{\mathrm{B} }
$$ (eqn:HDvV)

不难证明，该哈密顿量产生一系列呈阶梯状排列的自旋态，自旋从 $S=S_{\mathrm{A} } + S_{\mathrm{B} }$ 逐级减至 $S=\left|{ S_{\mathrm{A} } - S_{\mathrm{B} }} \right|$。若参数 $J_{\mathrm{AB} }$ 为正，则体系“A”与“B”之间为*铁磁耦合*，因为最高自旋态的能量最低。若 $J_{\mathrm{AB} }$ 为负，则为*反铁磁耦合*，最低自旋态的能量最低。

破缺对称性方法试图求得打破空间对称性和自旋对称性的波函数。可以将其看作一种“简易 MC-SCF”，即在单行列式框架下模拟多行列式特征。这一方法的理论优缺点、存在的问题及其基本假设均值得详细讨论，此处仅介绍如何在 ORCA 中应用该方法。

对于“位点 A”上局域的 $N_{\mathrm{A} }$ 个未成对电子和“位点 B”上局域的 $N_{\mathrm{B} }$ 个未成对电子，可通过两次独立的自旋非限制性 SCF 计算求得参数 $J_{\mathrm{AB} }$：(a) 自旋为 $S=\frac{\left({ N_{\mathrm{A} } + N_{\mathrm{B} }} \right)}{2}$ 的高自旋态计算；(b) $M_{S} = \frac{\left({ N_{\mathrm{A} } -N_{\mathrm{B} } }
\right)}{2}$ 的破缺对称性计算，其中 $N_{\mathrm{A} }$ 个自旋向上的电子准局域在“位点 A”，$N_{\mathrm{B} }$ 个自旋向下的电子准局域在“位点 B”。可采用以下几种表达式提取 $J_{\mathrm{AB} }$ {cite}`GinsbergJACS1980,NoodlemanJCP1981,NoodlemanCP1986,BenciniJACS1980,Yamaguchi1986,SodaCPL2000`：

$$J_{\mathrm{AB} } = - \frac{\left({ E_{\mathrm{HS} } -E_{\mathrm{BS} } } \right)}{\left({ S_{\mathrm{A} } +S_{\mathrm{B} } } \right)^{2} }
$$ (eqn:J_weak)

$$J_{\mathrm{AB} } = -\frac{\left({ E_{\mathrm{HS} } -E_{\mathrm{BS} } } \right)}{\left({ S_{\mathrm{A} } +S_{\mathrm{B} } } \right)\left({ S_{\mathrm{A} } +S_{\mathrm{B} } +1} \right)}
$$ (eqn:J_strong)

$$J_{\mathrm{AB} } =-\frac{\left({ E_{\mathrm{HS} } -E_{\mathrm{BS} } } \right)}{\left\langle { S^{2} } \right\rangle_{\mathrm{HS} } -\left\langle { S^{2} } \right\rangle_{\mathrm{BS} } }
$$ (eqn:J_Yamaguchi)

我们倾向于采用最后一个定义（式 {eq}`eqn:J_Yamaguchi`），因为它在整个耦合强度范围内均近似成立，而前两式分别对应弱耦合极限和强耦合极限。

要使用破缺对称性方法，请输入：

```orca
%scf BrokenSym NA,NB
     end
```

程序随后依次执行若干步骤：先计算高自旋态的能量和波函数，再将轨道局域化，最后重新迭代直至收敛到破缺对称性态。

:::{Caution}
请确保输入坐标中的“位点 A”是未成对电子数较多的位点！
:::

该方法最常用于研究过渡金属配合物中的自旋耦合、金属与自由基之间的耦合，以及计算化学键均裂过程的势能面。对于实验观测到的能级分裂，杂化 DFT 方法通常能给出合理的半定量结果。

以下简单示例计算拉伸的 Li$_{2}$ 分子的单重态–三重态能量分裂：

```orcainput
#
# Example of a broken symmetry calculation
#
! B3LYP DEF2-SVP TightSCF
%scf BrokenSym 1,1
     end
* xyz 0 3
  Li  0  0  0
  Li  0  0  4
*
```

ORCA 还提供了生成破缺对称性解的另一种机制。该机制利用各自旋分量的密度，通过关键词 `FlipSpin` 和 `FinalMs` 调用。其做法是先使高自旋波函数收敛，再将用户指定中心上密度的 $\alpha$ 和 $\beta$ 自旋块互换。原则上，该方法可生成任意自旋排列。用法如下：

```orcainput
#
# Example of a broken symmetry calculation using the "FlipSpin" feature
#
! B3LYP DEF2-SVP TightSCF
%scf 
     FlipSpin 1
       # Flip spin is a vector and you can give a list of atoms
       # on which you want to have the spin flipped. For example
       #  FlipSpin 17,38,56  
       # REMEMBER: counting starts at atom 0!
     FinalMs  0
       # The desired Ms value of the broken symmetry determinant.
       # This value MUST be given since the program cannot determine it by itself.
     end
* xyz 0 3
  Li  0  0  0
  Li  0  0  4
*
```

最后，还可尝试通过 SCF 稳定性分析打破对称性（见 {ref}`sec:essentials.stabilityanalysis`）。使用 **ORCA-ECA** 工具将上述自旋哈密顿量对角化，即可求得自旋基态（见 {ref}`sec:utilities.eca`）。

## 近似自旋投影法

Yamaguchi 及其合作者提出的近似自旋投影（AP）法用于消除自旋污染对交换耦合常数的影响。{cite}`Yamaguchi1986,Yamaguchi1988,Saito2010` 在该方案中，体系的能量为

$$
E_{\mathrm{AP} }=\alpha E_{\mathrm{BS} }-\left(\alpha - 1\right)E_{\mathrm{HS} }
$$ (eq_eap)

参数 $\alpha$ 由下式计算：

$$
\alpha=\frac{S^{\mathrm{HS} }\left(S^{\mathrm{HS} }+1\right) - S_Z^{\mathrm{BS} }\left(S_Z^{\mathrm{BS} }+1\right)}{\langle\hat{\mathbf{S} }^2\rangle^{\mathrm{HS} }-\langle\hat{\mathbf{S} }^2\rangle^{\mathrm{BS} }}
$$ (alpha_yam)

其中，$S_Z^{\mathrm{BS} }$ 为破缺对称性（BS）态总自旋的 $z$ 分量（$S_Z^{\mathrm{BS} }=(N_{\alpha}-N_{\beta})/2$）。也可采用 Noodleman 的方案 {cite}`NoodlemanCP1986`，此时 $\alpha$ 按下式计算：

$$
\alpha=\frac{S^{\mathrm{HS} }\left(S^{\mathrm{HS} }+1\right) - S_Z^{\mathrm{BS} }\left(S_Z^{\mathrm{BS} }+1\right)}{\left(S^{\mathrm{HS} }\right)^2}
$$ (alpha_nood)

或采用 Ruiz 的方案 {cite}`Ruiz_BS_1999`，此时 $\alpha$ 为

$$
\alpha=\frac{S^{\mathrm{HS} }\left(S^{\mathrm{HS} }+1\right) - S_Z^{\mathrm{BS} }\left(S_Z^{\mathrm{BS} }+1\right)}{S^{\mathrm{HS} }\left(S^{\mathrm{HS} }+1\right)}
$$ (alpha_ruiz)

通过 `%scf` 块中的 `APMethod` 选项指定 AP 方法：

```orca
%scf BrokenSym NA,NB
     APMethod 3  # 1 = Noodleman
                 # 2 = Ruiz
                 # 3 = Yamaguchi
end
```

默认值为 `APMethod 0`，对应常规 BS 计算。Yamaguchi 的 AP 方法可用于单点能计算和几何优化。采用该方法优化几何结构时，式 {eq}`eq_eap` 对核位移 $X$ 的梯度为

$$
\frac{\partial E_{\mathrm{AP} }}{\partial X}=\alpha\frac{\partial E_{\mathrm{BS} }}{\partial X}-\left(\alpha-1\right)\frac{\partial E_{\mathrm{HS} }}{\partial X}+\frac{\partial\alpha}{\partial X}\left(E_{\mathrm{BS} } - E_{\mathrm{HS} }\right)
$$ (der_alpha_yam)

最后一项含有导数 $\frac{\partial\alpha}{\partial X}$。ORCA 采用 Saito 和 Thiel 提出的方法，在几何优化的每一轮迭代中求解 CP-SCF 方程。{cite}`Saito2012` 这类计算的成本高于 Noodleman 或 Ruiz 的方案，因为在后两种方案中 $\frac{\partial\alpha}{\partial X}=0$。

(sec:spectroscopyproperties.magnx.decompositionpath)=
# 磁交换耦合的分解
```{index} 磁交换耦合分解
```

分解法（{cite}`DecompositionPath_2013,DecompositionPath_2015,DecompositionPath_2020,DecompositionPath_2023a`）通过依次弛豫高自旋（HS）行列式和破缺对称性行列式，提取两个磁性位点 $A$ 与 $B$ 之间磁交换耦合 $J_{ab}$ 的主要物理贡献。ORCA 目前的实现针对含两个磁性中心的体系，使用 Yamaguchi 公式。对于含更多中心的体系，Yamaguchi 公式不再适用，须采用不同的分解策略。用 ORCA 执行此类分解所需的[输入文件生成器](https://gitlab.com/gdavid123/input-files-generator)可在此获取。（{cite}`DecompositionPath_2023b,DecompositionPath_2024`）

根据 Heisenberg-Dirac-van Vleck 哈密顿量，

$$H_\text {HDvV} = -2J_{AB}\vec{S}_A\vec{S}_B$$

磁交换耦合可分解为三项主要的物理贡献：i）磁性中心之间的铁磁性直接交换 $J_0$；ii）反铁磁性动能交换贡献 $\Delta J_\text {KE}$，反映磁性中心在低自旋态中的弛豫；iii）自旋极化效应 $\Delta J_\text {SP}$，对应于芯层（非磁性）轨道在 HS 与 BS 行列式中响应的差异。视体系而定，自旋极化贡献可为铁磁性或反铁磁性。

要从 DFT 或 HF 计算中提取这些贡献，首先通过限制性开壳层（HS.RO）或准限制性开壳层（HS.qRO）形式的 HS 态计算获得一组初始轨道。由此确定一组双占据分子轨道，以及与未成对电子数相应的一组单占据分子轨道（SOMO）。随后对 SOMO 作局域化，默认采用 Pipek-Mezey 方法，得到一组局域磁性轨道。翻转其中一个中心上电子的自旋，即得第一个 BS 行列式；不优化任何轨道，直接计算其能量（BS.NOpt）。利用 HS.RO 和 BS.NOpt 行列式，即可计算第一项直接交换贡献：

$$J_0 = -\frac{E_\text{HS.RO}-E_\text{BS.NOpt} }{\left < S^{2} \right >_\text{HS.RO} - \left < S^{2} \right >_\text{BS.NOpt } }$$

若采用 HS.qRO，则有

$$J_0 = -\frac{E_\text{HS.qRO}-E_\text{BS.NOpt} }{\left < S^{2} \right >_\text{HS.qRO} - \left < S^{2} \right >_\text{BS.NOpt} }$$

为计算第二项动能交换贡献，从 BS.NOpt 行列式出发，在冻结的芯层（非磁性）轨道产生的场中弛豫磁性轨道，得到新的冻结芯层 BS 行列式（BS.FC）。利用 BS.FC 与 HS.RO 或 HS.qRO 行列式，再扣除直接交换贡献，即可求得动能交换：

$$\Delta J_\text{KE} = -\frac{E_\text{HS.(q)RO}-E_\text{BS.FC} }{\left < S^{2} \right >_\text{HS.(q)RO} - \left < S^{2} \right >_\text{BS.FC} } - J_0$$
为计算自旋极化效应的贡献，分别从 HS.RO/HS.qRO 和 BS.NOpt 行列式出发，冻结磁性轨道（FM）并允许芯层轨道弛豫，分别得到 HS.FM 和 BS.FM 行列式。利用这两个新行列式并扣除直接交换贡献，可按下式求得自旋极化效应：

$$\Delta J_\text{SP} = -\frac{E_\text{HS.FM }-E_\text{BS.FM} }{\left < S^{2} \right >_\text{HS.(q)RO} - \left < S^{2} \right >_\text{BS.Nopt} } - J_0$$

除了按常规做法将完全弛豫的 HS 和 BS 行列式代入 Yamaguchi 公式外，也可将这三项贡献相加来估算磁交换耦合，即所谓的重组法：

$$ J_\Sigma = J_0 + \Delta J_\text{KE} + \Delta J_\text{SP}$$

要进行分解，请输入：

```orca
%scf DecompositionPath NA,NB
     end
```
其中，`NA` 和 `NB` 分别为位点 $A$ 和 $B$ 上的未成对电子数。程序随后按上述步骤完成分解。如以 HS.RO 定义参考轨道，须使用 HFTyp=ROHF；如采用 HS.qRO，则须使用 HFTyp=UHF。

:::{Caution}
请确保输入坐标中的“位点 A”是未成对电子数较多的位点！
:::
