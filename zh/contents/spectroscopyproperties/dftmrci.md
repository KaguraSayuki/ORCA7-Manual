```{index} DFT/MRCI, DFTMRCI
```

(sec:spectroscopyproperties.dftmrci)=
# DFT/MRCI

:::{warning}
  DFT/MRCI 接口已停止维护。用户仍可按现状使用该接口，但我们不提供技术支持，也不保证通过该接口得到的结果正确。
:::


`DFT/MRCI`（密度泛函理论/多参考组态相互作用）最初由 Waletzke 和 Grimme 开发 {cite}`Grimme1999jcp`，随后由 Marian 及其合作者扩展。{cite}`Marian2019wcms`
Marian 课题组通过其主页分发 DFT/MRCI 程序和用户手册，可向该组索取。{cite}`dftmrci`
ORCA 提供了 DFT/MRCI 程序接口，可将后续 DFT/MRCI 计算所需的全部文件写入工作目录。
使用 `dftmrci` 关键词即可输出这些文件：

```orcainput
! RKS BHLYP def2-SVP def2-SVP/C DFTMRCI

* XYZFile 0 1 coord.xyz
```

这将生成输入文件 `*.DFTMRCI.inp` 和 `*.bkji` 文件，后者包含 DFT/MRCI 程序所需的经变换的三指标积分。

:::{admonition} 补充说明
:class: note
- 指定 `DFTMRCI` 关键词时，必须为此次计算指定 RI-C 拟合基组（此处为 `def2-SVP/C`）。
- DFT/MRCI 接口以串行方式运行，增加 MPI 核数无法加速。对于大分子和大型基组，预计运行时间较长。
- DFT/MRCI 哈密顿量的参数是针对 BHLYP 泛函确定的。{cite}`becke1993chem1`
- 仅应使用限制性计算（`RKS`）生成的中间量。
:::


