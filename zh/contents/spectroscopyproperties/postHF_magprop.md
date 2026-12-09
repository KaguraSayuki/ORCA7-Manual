```{index} MP2 磁性质, 用 MP2 计算磁性质, 后 HF 磁性质
```

(sec:spectroscopyproperties.properties.eprnmr.MP2magnetic)=
# MP2 水平的磁性质

目前，在不采用冻结芯近似时，常规 MP2、RI-MP2 和双杂化 DFT 均可计算超精细耦合（不含 $A_\text{orb}$ 项）、g 张量以及不使用 GIAO 的屏蔽张量。超精细耦合的 $A_\text{orb}$ 项仅可用 RI-MP2 和双杂化 DFT 计算，两种方法均可选择是否冻结芯层。采用 RIJCOSX 近似时，相关关键词为 `Z_GridX`、`Z_GridX_RHS`、`KCOpt`、`KC_GridX` 和 `KC_IntAccX`，见 {ref}`sec:modelchemistries.mp2.rijcosxrigrad` 和 {ref}`sec:modelchemistries.mp2.2ndder`。RI-MP2 和双杂化 DFT 均可使用 GIAO 计算 NMR 屏蔽张量和 g 张量，无论是否冻结芯层。有关实现细节，见文献 {cite}`Stoychev2018RIMP2NMR,Tran2020RIMP2GIAO`，可用选项见 {ref}`sec:modelchemistries.mp2.rimp2.response`。对于双杂化 DFT，请在含有 "Method : MP2" 和 "Level : Relaxed density" 的密度标题之后读取正确的性质值。
也可以计算 DLPNO-MP2（以及相应双杂化方法）的屏蔽张量，见 {ref}`sec:modelchemistries.mp2.dlpnoresp`。

(sec:spectroscopyproperties.properties.proponly)=
## 利用已有密度计算性质

有时，用 CCSD 等计算代价较高的相关方法求得密度矩阵后，才发现还需要四极矩或超精细耦合常数（HFCC）等性质。此时可利用已有密度矩阵计算所需性质，省去从头重复整个计算的开销。为此，我们引入了实验性的“仅计算性质”模式。该模式从已有的 *BaseName.gbw* 文件读取分子轨道，从已有的 *BaseName.densities* 文件读取密度，随后仅执行性质计算。请注意，这一做法有多处容易出错，**仅可在别无选择时使用，并务必谨慎对待所得结果**！

以下面的 CCSD 计算为例：

```orcainput
! CCSD def2-SVP

%base "BO-CCSD"

%mdci density unrelaxed end

*xyz 0 2
B 0 0 0
O 0 0 1.2049
*
```

该作业会生成 *BO-CCSD.gbw* 和 *BO-CCSD.densities* 文件。为了在不重复整个计算的情况下获得 CCSD 四极矩和超精细耦合常数，可将这两个文件复制到新目录（强烈建议这样做！），然后使用 `!PropertiesOnly` 关键词启动第二个作业。注意，第二个作业的基名必须与第一个完全相同！

```orcainput
! CCSD def2-SVP

%base "BO-CCSD"

%mdci density unrelaxed end

*xyz 0 2
B 0 0 0
O 0 0 1.2049
*
# Everything above must be the same as in the first job!

# Request the property calculations
! PropertiesOnly 
%elprop
  quadrupole true
end
%eprnmr
  Nuclei = all B { Aiso, Adip }
  Nuclei = all O { Aiso, Adip }
end
```

