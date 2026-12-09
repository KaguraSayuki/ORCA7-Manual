```{index} PNO-EOM-CC, 用 PNO-CC 计算激发态
```

(sec:spectroscopyproperties.dleom)=
# 用基于 PNO 的耦合簇方法计算激发态

尽管 DLPNO-CC 近似在基态计算中取得了成功，PNO 在激发态计算中的应用成效却较为有限。要为激发态构建一种基于 PNO 的方案，同时保持基态计算中速度与精度之间的平衡，并非易事。一种折中做法是将基态 DLPNO 计算所得的量反变换至正则基，再用于常规的正则 EOM 计算。由于 EOM-CCSD 或 STEOM-CCSD 方法的主要瓶颈在基态计算，这种做法有其依据。也可像 EOM-CCSD(2) 方法那样，用 MP2 振幅近似基态 CCSD 振幅。然而，当参考 HF 波函数无法为基态波函数提供合理的零阶近似时，这种做法并不可靠，可能产生很大误差。这里介绍的反变换 PNO 方案（bt-PNO）既适用于开壳层体系（以 UHF 的 QRO 或 ROHF 为参考），也适用于闭壳层体系（以 RHF 为参考）。

(sec:spectroscopyproperties.dleom.general)=
## 概述

将基态 DLPNO-CCSD 振幅反变换至虚轨道空间需要三步。首先将振幅从 PNO 基变换至投影原子轨道（PAO）基，再变换至原子轨道（AO）基，最后变换至正则分子轨道（MO）基[640]。以闭壳层情形为例，有

$$d_{\tilde{\mu}\tilde{a}_{ij} }^{ij}T^{ij}_{\tilde{a}_{ij}\tilde{b}_{ij} }d_{\tilde{b}_{ij}\tilde{\mu} }^{ij} \Rightarrow
L_{\mu\tilde{\mu} }^{ij}T^{ij}_{\tilde{\mu}\tilde{\nu} }L_{\tilde{\nu}\nu}^{ij} \Rightarrow
C_{a\mu }^{ij}T^{ij}_{\mu\nu}C_{\nu b}^{ij} \Rightarrow
T^{ij}_{ab},$$

$$d_{\tilde{\mu}\tilde{a}_{ii} }^{i}T^{i}_{\tilde{a}_{ii} } \Rightarrow
L_{\mu\tilde{\mu} }^{i}T^{i}_{\tilde{\mu} } \Rightarrow
C_{a\mu }^{i}T^{i}_{\mu} \Rightarrow
T^{i}_{a},$$

其中，$\mu,\nu,\ldots$ 表示 AO 基函数，$\tilde{\mu},\tilde{\nu},\ldots$ 表示 PAO。未纳入的轨道对用 MP2 振幅处理。如果所有阈值均设为零，反变换所得振幅与正则 RI-EOM-CCSD 振幅完全相同。另一方面，当所有阈值均收紧至极限时，所得结果为 EOM-CCSD(2) 的结果。对于开壳层和闭壳层体系，所有 EOM-CCSD 变体以及 STEOM-CCSD 均可采用这种基于 PNO 的激发态方法。

下面列出了影响基于 DLPNO-CCSD 的激发态计算的全部参数：

```orca
%mdci
#bt-PNO-EOM and STEOM parameters - defaults displayed
DoEOMMP2 true        # MP2 correction for missing pairs
DoRECAN  true        # recanonicalization of the occupied
                     # orbitals before the excited state calculation
                     #(only relevant for the RHF implementation)
end
```

(sec:spectroscopyproperties.dleom.energy)=
## 参考态能量

基于 PNO 的 EOM-CCSD 或 STEOM-CCSD 参考能量包含对多种截断量的微扰校正，因此与基态 DLPNO-CCSD 计算收敛时输出的能量略有不同。

```
----------------------
COUPLED CLUSTER ENERGY
----------------------

E(0)                                       ...   -113.913498239
E(CORR)(strong-pairs)                      ...     -0.401457078
E(CORR)(weak-pairs)                        ...     -0.000339627
E(CORR)(corrected)                         ...     -0.401796705
E(TOT)                                     ...   -114.315294944
```

在 bt-PNO-EOM-CCSD 方案中，类 CI 激发态处理中所用的参考态由反变换后的 DLPNO 振幅确定（弱对采用 MP2 振幅）。EOM 计算开始时会输出与这组振幅对应的能量。

```
Dressing integrals for EOM-CCSD            ... 
Reference state energy for EOM-DLPNO-CCSD     ...   -114.314954945

done (    0.4)
```

因此，计算激发态（电离态或电子附着态）的总能量时，需要将激发能加到 bt-PNO-EOM-CCSD 的参考态能量上。

(sec:spectroscopyproperties.dleom.localorbitals)=
## 局域轨道的使用

在 EOM-CC 和 STEOM-CC 的 Davidson 对角化过程中，使用局域轨道会使特定初猜向量难以追踪。因此，建议将 DoRECAN 设为 true，在基态 DLPNO-CCSD 计算完成后对占据轨道重新正则化（仅适用于闭壳层 RHF 实现）。重新正则化不会影响 EOM-CCSD 能量。然而，STEOM-CC 能量对轨道旋转不具不变性，使用局域轨道与使用正则轨道所得的能量可能略有差异。开壳层 bt-PNO 的实现采用另一种流程：先将所有量变换至离域基，再进行反变换和激发态计算。

(sec:spectroscopyproperties.dleom.tips)=
## bt-PNO 计算的使用技巧

-   采用 tightPNO 设置时，bt-PNO 方案所得结果与正则 EOM-CCSD 结果之差在 0.01 eV 以内，计算成本却仅为后者的一小部分 {cite}`Dutta2016PNO`。因此，建议优先采用 bt-PNO 方案。

-   采用 RHF 参考态时，应在 mdci 输入块中设置 'DLPNOLINEAR true' 和 'NEWDOMAINS true'，以启用 2015 年的完全线性标度实现。该实现比 bt-PNO 方案默认采用的 2013 年实现更为稳健。

-   对于 bt-PNO-EOM（仅 RHF）和 bt-PNO-STEOM（RHF、采用 QRO 的 UHF 或 ROHF），跃迁矩仅可在线性近似下计算。
