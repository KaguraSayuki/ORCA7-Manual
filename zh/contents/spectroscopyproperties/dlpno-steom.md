```{index} DLPNO; STEOM-CCSD
```

(sec:spectroscopyproperties.dlpno-steom)=
# 用 DLPNO-STEOM-CCSD 计算激发态

耦合簇方法也可用于研究激发态。STEOM-CCSD 改进了计算代价高昂的 EOM-CCSD，使激发能计算的成本随体系规模增长得更慢。在轨道空间中引入 DLPNO 近似可使理论表述更加紧凑，进一步降低计算成本。方法概述见 {ref}`sec:spectroscopyproperties.steom`。


(sec:spectroscopyproperties.dlpno-steom-dressing.general)=
## PNO 缀饰（实验性关键词） 

在 STEOM-DLPNO-CCSD 方法中，除最后一步 STEOM-CCSD 计算本身外，其余大多数步骤均采用 PNO 近似。在正则表象下进行缀饰时（ORCA 的默认做法），先前在 PNO 水平计算的所有振幅均须重新正则化，这会增加计算成本。PNO 缀饰利用部分 PNO 中间量缩短缀饰时间，但不改变存储空间需求。

PNO 缀饰可缩短计算时间，但会降低激发能的精度。因此，仅建议对某些大型体系（基函数数目 \>2500）使用此选项。

将关键词 $\textbf{DirectDressSTEOM}$ 设为 true 即可启用此选项。

(sec:spectroscopyproperties.dlpno-steom-keyword.general)=
## 沿用自 STEOM-CCSD 的关键词

大多数 STEOM-CCSD 关键词也可用于 DLPNO 版本。详情见 {ref}`sec:spectroscopyproperties.steom`。

## 示例

对于常见有机分子，建议采用以下输入。此处以甲醛为例，使用 def2-TZVP 基组。

下文说明其中若干关键词的一般用法：

```orcainput
! STEOM-DLPNO-CCSD def2-TZVP def2-TZVP/C def2/J TightSCF

%mdci
  NRoots 6
  DoRootWise true
  OThresh 0.005
  VThresh 0.005
  TCutPNOSingles 1e-11
  NDAV 400
  DoStoreSTEOM true
  DoSimpleDens false
  AddL2Term True
  DTol 1e-5
end

* xyz 0 1
  C     0.016227   -0.000000    0.000000
  O     1.236847    0.000000   -0.000000
  H    -0.576537    0.951580   -0.000000
  H    -0.576537   -0.951580   -0.000000
*
```

## 使用技巧

:::{important}
 DLPNO 计算至少需要一套辅助基组，因此本例使用了 def2-TZVP/C 和 def2/J。如不显式指定辅助基组，也可使用通用关键词 "AutoAux"。 
:::

此时，上述输入的第一行应写为
```orca
! STEOM-DLPNO-CCSD def2-TZVP AutoAux TightSCF
```

:::{note}
DLPNO-STEOM-CCSD 尚不支持 UHF 波函数，因此目前无法进行开壳层计算。
:::

- 所有 CCSD 计算均须使用 TIGHTSCF。

- 对所有分子都建议使用 TIGHTPNO，因为额外计算成本不高，而且有助于改善收敛性。

- 调整 OTHRESH、VTHRESH 和 TCutPNOSingles 可提高各根的活性空间成分占比，促进计算收敛。与标准 STEOM-CCSD 的判据不同，这里将活性空间成分占比至少达到 96% 的根视为收敛。还须检查与激发相关的振幅和轨道是否正确、是否符合预期。收紧上述 3 个阈值会提高这一占比，其中 TCutPNOSingles 最为重要。请注意，收紧阈值会使计算成本呈指数增长。多数情况下，TCutPNOSingles 取 $10^{-12}$ 或 $5\times 10^{-12}$ 即已足够。对于 OTHRESH 和 VTHRESH，不建议低于 $10^{-3}$，因为进一步收紧的收益并不明显。还可调整求解的根数来改善收敛性。例如，若只关心最低的 3 个根，通常无需计算大量的根。若某些高能根的活性空间成分占比较低，从求解范围中去掉它们有助于其他根收敛。

- 如相关论文 {cite}`Ghosh2020` 所示，目前默认采用含 L2 项的 STEOM 密度计算激发态性质。

- 选择合适的基组也可在精度无明显损失的情况下加快计算。对多数有机分子，def2-TZVP(-f) 已足够。初步测试也可尝试 def2-SVP。

- STEOM-CCSD 激发能对起始几何结构很敏感。采用不同 DFT 泛函优化几何结构，所得激发能可能有明显差异（约 0.1 eV）。

- 曾出现将关键词 $\textbf{Dorootwise}$ 设为 true 时遗漏某些根的情况。关闭该选项解决了这一问题，但默认情况下应启用它。
