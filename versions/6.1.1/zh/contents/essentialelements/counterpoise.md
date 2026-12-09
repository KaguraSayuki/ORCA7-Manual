```{index} 均衡校正
```

(sec:essentialelements.counterpoise)=
# 均衡校正

(sec:essentialelements.counterpoise.bbcp)=
## Boys-Bernardi 均衡校正（BB-CP）

计算分子间弱相互作用时，需要考虑基组重叠误差（BSSE）。在描述二聚体时，A 上的基函数有助于降低片段 B 的能量，反之亦然。因此，基组效应会使计算所得的能量偏向于二聚体形成。为校正这种偏差，Boys 和 Bernardi 的方法估算在二聚体基组下计算时各单体的能量，从而使单体相对于二聚体得到稳定。这一效应可能占相互作用能的相当大一部分，因此应予考虑。Boys 和 Bernardi 给出的片段 A、B 间相互作用能的原始公式为：

$$
\Delta E = E^{AB}_{AB}(AB) - E^{A}_{A}(A) - E^{B}_{B}(B) - \left[E^{AB}_{A}(AB) - E^{AB}_{A}(A) + E^{AB}_{B}(AB) - E^{AB}_{B}(B)\right]
$$ (eqn:5)

这里，$E_{X}^{Y} \left( Z \right)$ 表示在片段 Y 的优化几何结构下，使用片段 Z 的基组计算的片段 X 的能量。因此，需要依次进行以下计算：

1. 使用某一基组 Z 优化二聚体和各单体的几何结构，得到 $E_{AB}^{AB} \left({ AB} \right)$、$E_{A}^{A} \left( A \right)$ 和 $E_{B}^{B} \left( B \right)$。 

2. 从优化后的二聚体结构中删除片段 A（或 B），用基组 Z 重新进行单点能计算，分别得到 $E_{B}^{AB} \left( B \right)$ 和 $E_{A}^{AB} \left( A
\right)$。 

3. 最后，保持二聚体中的几何构型，用二聚体基组分别计算 A 和 B 的能量，得到 $E_{A}^{AB} \left({ AB} \right)$ 和 $E_{B}^{AB} \left({ AB}
\right)$。

为便于执行最后一步，ORCA 提供了一种特殊记法，可以移除某些原子的电子和核电荷，同时保留分配给它们的基组。只需在相应元素符号后添加冒号“:”。下面以冻结芯 MP2 水二聚体计算为例：

```
#
# Calculations for Boys-Bernardi CP correction
#

# --------------------------------------------
# First the monomer. In principle, you only need
# to run it once, but we keep it for clarity.
# --------------------------------------------
! RHF MP2 cc-pVTZ VeryTightSCF PModel
%id "monomer"
* xyz 0 1
 O     7.405639     6.725069     7.710504
 H     7.029206     6.234628     8.442160
 H     8.247948     6.296600     7.554030
*

$new_job
! RHF MP2 cc-pVTZ VeryTightSCF PModel
%id "monomer"
* xyz 0 1
 O     7.405639     6.725069     7.710504
 H     7.029206     6.234628     8.442160
 H     8.247948     6.296600     7.554030
*

# --------------------------------------------
# now the dimer
# --------------------------------------------
$new_job
! RHF MP2 cc-pVTZ VeryTightSCF PModel
%id "dimer"
* xyz 0 1
O   7.439917   6.726792   7.762120
O   5.752050   6.489306   5.407671
H   7.025510   6.226170   8.467436
H   8.274883   6.280259   7.609894
H   6.313507   6.644667   6.176902
H   5.522285   7.367132   5.103852
*

# --------------------------------------------
# Now the calculations of the monomer at the
# dimer geometry
# --------------------------------------------
$new_job
! RHF MP2 cc-pVTZ VeryTightSCF PModel
%id "monomer_1"

* xyz 0 1
O   7.439917   6.726792   7.762120
H   7.025510   6.226170   8.467436
H   8.274883   6.280259   7.609894
*

$new_job
! RHF MP2 cc-pVTZ VeryTightSCF PModel
%id "monomer_1"
* xyz 0 1
O   5.752050   6.489306   5.407671
H   6.313507   6.644667   6.176902
H   5.522285   7.367132   5.103852
*

# --------------------------------------------
# Now the calculation of the monomer at the
# dimer geometry but with the dimer basis set
# --------------------------------------------
$new_job
! RHF MP2 cc-pVTZ VeryTightSCF PModel
%id "monomer_2"
* xyz 0 1
O   7.439917   6.726792   7.762120
O : 5.752050   6.489306   5.407671
H   7.025510   6.226170   8.467436
H   8.274883   6.280259   7.609894
H : 6.313507   6.644667   6.176902
H : 5.522285   7.367132   5.103852
*

$new_job
! RHF MP2 cc-pVTZ VeryTightSCF PModel
%id "monomer_2"
* xyz 0 1
O : 7.439917   6.726792   7.762120
O   5.752050   6.489306   5.407671
H : 7.025510   6.226170   8.467436
H : 8.274883   6.280259   7.609894
H   6.313507   6.644667   6.176902
H   5.522285   7.367132   5.103852
*
```
通过上述计算可得到各项能量，据此计算 BB-CP 校正：

(tab:essentialelements.counterpoise.bbcp)=
:::{table} Boys-Bernardi 均衡校正所需的各项能量及最终的二聚化能。

| 组分                   | E [a.u.]            | E [kcal/mol]  | 
|:----------------------------|--------------------:|--------------:|
| $E^{AB}_{AB}(AB)$           | -152.646980         |               |
| $E^{A}_{A}(A)$              | -76.318651          |               |
| $E^{B}_{B}(B)$              | -76.318651          |               |
| $E^{AB}_{A}(AB)$            | -76.320799          |               |
| $E^{AB}_{A}(A)$             | -76.318635          |               |
| $E^{AB}_{B}(AB)$            | -76.319100          |               |
| $E^{AB}_{B}(B)$             | -76.318605          |               |
| $\Delta E_{dim.}$           | -0.009677           | -6.07         |
| $\Delta E_{BB-CP}$          | 0.002659            | 1.67          |
| $\Delta E_{dim., corr.}$    | -0.007018           | -4.40         |
:::     

本例得到的 BSSE 校正为 1.67 kcal/mol。


也可用 `GhostFrags` 关键词将整个片段中的原子设为幽灵原子，如下所示。定义片段的不同方法见 {ref}`sec:essentialelements.coordinates`。

```
! MP2 cc-pVTZ VeryTightSCF PModel
* xyz 0 1
  O   7.439917   6.726792   7.762120
  O   5.752050   6.489306   5.407671
  H   7.025510   6.226170   8.467436
  H   8.274883   6.280259   7.609894
  H   6.313507   6.644667   6.176902
  H   5.522285   7.367132   5.103852
*
%frag
  Definition
    1 {0 2 3} end
    2 {1 4 5} end
  end
end
%geom
  GhostFrags {1} end # space-separated list and X:Y ranges accepted
end
```

从 ORCA 6.0 起，ORCA 支持使用解析梯度进行带均衡校正的几何优化。这样，使用规模适中的基组不仅能得到准确的相互作用能，还能得到准确的非共价复合物几何结构。使用此功能时，不能仅在上述输入文件中添加 `!Opt`，而应使用 ORCA [复合脚本库](https://github.com/ORCAQuantumChemistry/CompoundScripts/blob/main/GeometryOptimization/BSSEOptimization.cmp)中的专用复合脚本 `BSSEOptimization.cmp`。详细用法见脚本注释。

(sec:essentialelements.counterpoise.gcp)=
## 几何均衡校正（gCP）

gCP 校正 {cite}`KrusegCP` 的核心思想是在分子体系的能量上加入半经验校正项 $\Delta E_{\text{gCP} }$，消除 BSSE 导致的人为过度结合。由于按原子计算校正，gCP 也能校正分子内 BSSE。其参数化使它在分子间相互作用的情形下近似于 Boys-Bernardi 均衡校正（CP）$\Delta E_{CP}$，即

$$\Delta E_{CP}\approx \Delta E_{\text{gCP} }$$ (eqn:ecp-gcp)

例如，对形成复合物的反应 $A+B\to C$，校正量为

$$\Delta E_{\text{gCP} }=E_{\text{gCP} }(C)-E_{\text{gCP} }(A)-E_{\text{gCP} }(B)$$ (eqn:de-gcp)

实际计算时，只需将 $E_{\text{gCP} }$ 加到 HF/DFT 能量上：

$$E_{\text{total}}  =  E_{\text{HF/DFT}} + E_{\text{gCP} }$$ (eqn:etot-gcp)

ORCA 会自动完成这一步（`FINAL SINGLE POINT ENERGY` 已包含 gCP 校正）。

对全部 $N$ 个原子求和时，gCP 校正的核心方程为：

$$E_{\text{gCP} }  =  \sigma \cdot \sum_{a}^{N} \sum_{b \neq a}^{N}  e_a^{\text{miss} }  \cdot f_{\text{dec} }(R_{ab})$$ (eqn:gcp)

其中，能量 $e_a^{\text{miss} }$ 衡量所选目标基组（通常为小基组）的不完备程度，$f_{\text{dec} }(R_{ab})$ 是依赖于原子间距 $R_{ab}$ 的衰减函数。每种 `method/basis set` 组合都需要 4 个参数，缩放因子 $\sigma$ 是其中之一。详见 gCP 原始论文 {cite}`KrusegCP`。

gCP 提供用于几何优化的解析梯度。由于采用半经验形式，即使对于非常大的体系，也可在数秒内算出校正量。

(sec:essentialelements.counterpoise.gcp.basicusage)=
### 基本用法
可用关键词 `!GCP(level)` 启用 gCP 校正，其中 `level` 由方法（Hartree–Fock，`HF`；或密度泛函理论，`DFT`）与基组标识组成。可用基组及其对应关键词见 {numref}`tab:essentialelements.counterpoise.gcp`。例如，在采用 def2-SV(P) 基组的 B3LYP 计算中，可通过以下输入启用 gCP：

```orca
! B3LYP def2-SV(P) GCP(DFT/SV(P))
```
也可在输入文件的 `%method` 块中指定 gCP 设置：

```orca
! B3LYP def2-SV(P)

%method
  DoGCP       true
  GCPMETHOD   dft/sv(p)
end
```

(tab:essentialelements.counterpoise.gcp)=
:::{table} 已参数化的基组一览。`!GCP(level)` 中的关键词 `level` 由 `HF` 或 `DFT` 与 `basis set` 关键词组合而成。有效输入示例：`!GCP(HF/MINIS)`、`!GCP(DFT/LANL)`、`!GCP(HF/TZ)`、`!GCP(DFT/631GD)`、$\ldots$

| 已参数化的基组     | 定义          | HF  | DFT | 
|:---------------------------|:--------------------|:---:|:---:|
| MINIS                      | MINIS               | 是 | 是 |
| SV                         | SV                  | 是 | 是 |
| 6-31G(d)                   | 631GD               | 是 | 是 |
| 6-31G(d) + LANL2DZ（Sc–Zn） | LANL                | 否  | 是 |
| def2-SV(P)                 | SV(P)               | 否  | 是 |
| def2-SVP                   | SVP                 | 是 | 是 |
| def2-TZVP                  | TZ                  | 是 | 是 |
:::

所有打印级别都会输出 gCP 程序的警告。采用默认打印级别时，唯一的附加输出是 `FINAL SINGLE POINT ENERGY` 之前的最终 gCP 校正量。使用 `!LargePrint` 或 `%output Print[P_gCP] 2 end` 会列出 gCP 的 `level`、上述 4 个参数和计算得到的校正量。若需更多细节，可进一步提高打印级别（见下文）。

程序可能给出若干警告和提示。第 5 周期及以后周期的元素按其第 4 周期同族元素处理，例如 Sn 使用 Ge 的参数。此时程序会输出提示。若 SCF 计算所用基组与请求的 gCP 计算对应的基组不一致，程序也会提示。例如，以下为四甲基锡的输入：

```orca
! HF def2-SVP GCP(HF/MINIS)
*xyzfile 0 1 tetramethyltin.xyz
```

其中 Sn 应使用 Ge 的参数，且 ORCA 的基组（def2-SVP）与 gCP 的基组（MINIS）不一致。相应输出如下：

```orca
 ** NOTE ** -> element sn will be treated as ge
NOTIFICATION: Different basis set in ORCA and otool_gcp:
ORCA: 142  gCP: 32 
If you are NOT using ECPs, check your basis set inputs!
------------------   -----------------
gCP correction             0.073031339
------------------   -----------------
```

程序允许基组不一致，因为轻微的不匹配可能只引入很小的误差。但仍须谨慎判断所得结果。通过这种方式，也可对使用未经参数化的基组的计算施加 gCP 校正；此时两种基组的基函数数目和指数应当十分接近！

还须注意，对于所选的 gCP `level`，某些元素可能未经参数化。若大分子中只有少数原子的处理不够精确或未被处理，预计误差较小。要查看所用的全部参数及各原子的贡献，请设置打印级别 `%output Print[P_gCP] 3 end`。例如，对上述四甲基锡输入使用此打印级别，会得到以下输出：

```orca
------------------------------------------------------------------------------
                                                                              
                  g C P  - geometrical counterpoise correction     
                                                                              
------------------------------------------------------------------------------
Method:  hf/minis 
  
 ** NOTE ** -> element sn will be treated as ge
Parameters:   sigma        eta         alpha        beta 
              0.1290      1.1526      1.1549       1.1763 
Nbf:   32  
NAtoms:   17  
  
gCP element parameters: 
  elem   emiss   nbas    elem   emiss   nbas    elem   emiss   nbas
    h    0.04240    1      he   0.02832    1      li   0.25266    2
    be   0.19720    2      b    0.22424    5      c    0.27995    5
    n    0.35791    5      o    0.47901    5      f    0.63852    5
    ne   0.83235    5      na   1.23292    6      mg   1.34339    6
    al   1.44828    9      si   1.61336    9      p    1.76814    9
    s    1.99201    9      cl   2.23311    9      ar   2.49323    9
    k    3.02964   10      ca   3.38998   10      sc   0.00000    0
    ti   0.00000    0      v    0.00000    0      cr   0.00000    0
    mn   0.00000    0      fe   0.00000    0      co   0.00000    0
    ni   0.00000    0      cu   0.00000    0      zn   0.00000    0
    ga   0.00000    0      ge   0.00000    0      as   0.00000    0
    se   0.00000    0      br   0.00000    0      kr   0.00000    0
  
      #     ON  sites    Nvirt           Emiss    BSSE [kcal/mol]
      1      6     15      2.0          0.2799         10.0090
      2     32     16    -16.0          0.0000          0.0000
      3      6     15      2.0          0.2799         10.0084
      4      6     15      2.0          0.2799         10.0095
      5      6     15      2.0          0.2799         10.0083
      6      1     15      0.5          0.0424          0.4827
      7      1     15      0.5          0.0424          0.4828
      8      1     15      0.5          0.0424          0.4828
      9      1     15      0.5          0.0424          0.4827
     10      1     15      0.5          0.0424          0.4827
     11      1     15      0.5          0.0424          0.4827
     12      1     15      0.5          0.0424          0.4828
     13      1     15      0.5          0.0424          0.4827
     14      1     15      0.5          0.0424          0.4828
     15      1     15      0.5          0.0424          0.4827
     16      1     15      0.5          0.0424          0.4827
     17      1     15      0.5          0.0424          0.4827
Egcp:       0.0730313386 a.u.
NOTIFICATION: Different basis set in ORCA and otool_gcp:
ORCA: 142  gCP: 32 
If you are NOT using ECPs, check your basis set inputs!
------------------   -----------------
gCP correction             0.073031339
------------------   -----------------
```

由此可见，Sn 原子（原子贡献列表中编号为 2 的原子）没有贡献，因为其 `Emiss` 为零（在给定的 gCP `level` 下未对 Sn 参数化）。这一点可从 `gCP element parameters` 部分得到确认：使用 `!GCP(HF/MINIS)` 时，Sn 的 `emiss` 列为零。改用 `!GCP(HF/SVP)` 重新运行此例后，Sn 也有贡献，如以下输出所示。此次计算的基组失配程度也小得多，因此两次计算中，此次的 gCP 校正应更准确。

```orca
------------------------------------------------------------------------------
                                                                              
                  g C P  - geometrical counterpoise correction     
                                                                              
------------------------------------------------------------------------------
Method:  hf/svp 
  
 ** NOTE ** -> element sn will be treated as ge
Parameters:   sigma        eta         alpha        beta 
              0.2054      1.3157      0.8136       1.2572 
Nbf:   148  
NAtoms:   17  
  
gCP element parameters: 
  elem   emiss   nbas    elem   emiss   nbas    elem   emiss   nbas
    h    0.00811    5      he   0.00805    5      li   0.11358    9
    be   0.02837    9      b    0.04937   14      c    0.05538   14
    n    0.07278   14      o    0.10031   14      f    0.13327   14
    ne   0.17360   14      na   0.18114   15      mg   0.12556   18
    al   0.16719   18      si   0.14984   18      p    0.14540   18
    s    0.16431   18      cl   0.18299   18      ar   0.20567   18
    k    0.20096   24      ca   0.29966   24      sc   0.32599   31
    ti   0.30549   31      v    0.29172   31      cr   0.29380   31
    mn   0.29179   31      fe   0.29673   31      co   0.30460   31
    ni   0.24204   31      cu   0.35419   31      zn   0.35072   31
    ga   0.35002   32      ge   0.34578   32      as   0.34953   32
    se   0.36731   32      br   0.38201   32      kr   0.39971   32
  
      #     ON  sites    Nvirt           Emiss    BSSE [kcal/mol]
      1      6     16     11.0          0.0554          2.5093
      2     32     16     16.0          0.3458          6.8274
      3      6     16     11.0          0.0554          2.5092
      4      6     16     11.0          0.0554          2.5094
      5      6     16     11.0          0.0554          2.5092
      6      1     16      4.5          0.0081          0.1703
      7      1     16      4.5          0.0081          0.1703
      8      1     16      4.5          0.0081          0.1703
      9      1     16      4.5          0.0081          0.1703
     10      1     16      4.5          0.0081          0.1703
     11      1     16      4.5          0.0081          0.1703
     12      1     16      4.5          0.0081          0.1703
     13      1     16      4.5          0.0081          0.1703
     14      1     16      4.5          0.0081          0.1703
     15      1     16      4.5          0.0081          0.1703
     16      1     16      4.5          0.0081          0.1703
     17      1     16      4.5          0.0081          0.1703
Egcp:       0.0301322002 a.u.
NOTIFICATION: Different basis set in ORCA and otool_gcp:
ORCA: 142  gCP: 148 
If you are NOT using ECPs, check your basis set inputs!
------------------   -----------------
gCP correction             0.030132200
------------------   -----------------
```

:::{admonition} 一般建议

-   小基组除了产生较大的 BSSE，还存在其他普遍性缺陷。这些效应并不总能清楚地区分。

-   若计算成本允许，始终优先采用大基组（三重 $\zeta$ 或更高）。

-   gCP 只对有一定规模的分子才有意义。

-   gCP 应始终与色散校正联用。gCP 与 D3 或 D4 的组合已得到充分测试，与 NL 联用也有良好效果（见 {ref}`sec:modelchemistries.dispersioncorrections`）。

-   已有研究表明，对于常用的 B3LYP 与
6-31G(d) 组合，采用 DFT-D3 和 gCP 可显著提高计算精度 {cite}`KruseB3LYPgCPD3`。为方便使用，ORCA 定义了关键词 `!B3LYP-gCP-D3/6-31G*`，它等价于 `!B3LYP 6-31G* D3BJ GCP(DFT/631GD)`。
:::


:::{admonition} 技术说明
-   `!GCP(HF/MINIS)` 会自动设置重新拟合的 D3 参数，这一做法源自
gCP 原始论文的建议。

-   gCP 方法通过外部工具 **otool_gcp** 实现，
该工具基于原论文所用的 Fortran 程序。因此，也可从命令行直接调用可执行文件 `otool_gcp`（用 `otool_gcp -h` 可查看选项概览）。 

-   也可读取外部参数文件（`$HOME/.gcppar`），所用的关键词为
`!GCP(FILE)`。更多信息见 Grimme 课题组提供的 gcp 程序手册（[gCP 手册](https://www.chemie.uni-bonn.de/grimme/de/software/gcp/mangcp.pdf)）。 

-   计算期间，ORCA 会写出以下临时输出文件：
`BASENAME.gcp.in.tmp` 和 `BASENAME.gcp.out.tmp` 分别保存 `otool_gcp` 的输入和输出。
:::

(sec:essentialelements.counterpoise.gcp.keywords)=
### 关键词
```{index} 均衡校正关键词
```

(tab:essentialelements.counterpoise.gcp.keywords.simple)=
:::{table} gCP 校正的简单输入关键词。
| 关键词                         | 说明                                                          |
|:--------------------------------|:---------------------------------------------------------------------|
| `GCP(<level>)`                  | 启用与 `<level>` 所指定理论级别对应的 gCP 校正          |
:::

(tab:essentialelements.counterpoise.gcp.keywords.block)=
:::{table} gCP 校正的 `%method` 块输入关键词及选项。
| 关键词                         | 选项            | 说明                                      |
|:--------------------------------|:------------------|:-------------------------------------------------|
| `DoGCP`                         | `true`/`false`    | 启用或禁用 gCP 校正           |
| `GCPMETHOD`                     | `<level>`         | 指定 gCP 级别字符串，例如 `dft/svp`     |
|                                 | `hf/minis`        | HF 与 MINIS 基组组合的参数化方案     |
|                                 | `hf/sv`           | HF 与 SV 基组组合的参数化方案        |
|                                 | `hf/631gd`        | HF 与 6-31G(d) 基组组合的参数化方案  |
|                                 | `hf/svp`          | HF 与 def2-SVP 基组组合的参数化方案  |
|                                 | `hf/tz`           | HF 与 def2-TZVP 基组组合的参数化方案 |
|                                 | `dft/minis`       | DFT 与 MINIS 基组组合的参数化方案    |
|                                 | `dft/sv`          | DFT 与 SV 基组组合的参数化方案       |
|                                 | `dft/631gd`       | DFT 与 6-31G(d) 基组组合的参数化方案 |
|                                 | `dft/lanl`        | DFT 与混合基组 6-31G(d) + LANL2DZ（Sc–Zn）组合的参数化方案        |
|                                 | `dft/sv(p)`       | DFT 与 def2-SV(P) 基组组合的参数化方案 |
|                                 | `dft/svp`         | DFT 与 def2-SVP 基组组合的参数化方案 |
|                                 | `dft/tz`          | DFT 与 def2-TZVP 基组组合的参数化方案|
|                                 | `file`            | 从外部参数文件 `$HOME/.gcppar` 读取参数 |
| `GCP.D3MINIS`                   | `true`/`false`    | 使用专为 HF/MINIS 重新拟合的 DFT-D3 参数（默认值为 true） |
:::
