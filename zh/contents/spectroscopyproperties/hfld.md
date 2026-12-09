```{index} HFLD
```

(sec:spectroscopyproperties.hfld)=
# Hartree-Fock 加伦敦色散（HFLD）方法

HFLD 方法兼具效率与精度 {cite}`HFLD`，可用于定量计算并分析用户指定的两个片段之间的非共价相互作用。从 ORCA 5.0 起，也可使用 HFLD 的开壳层版本。{cite}`HFLDos`

该方法的基本思路是在忽略单体内部电子相关的条件下求解 DLPNO 耦合簇方程，再用 LED 方案从分子间电子相关中提取伦敦色散（LD）能，最后用所得 LD 能校正 HF 水平的相互作用能。因此，HFLD 可视为一种色散校正的 HF 方法，其中片段间的色散相互作用在 DLPNO-CC 水平上计入。该方法特别适于准确定量描述非共价相互作用，例如氢键体系、反应前中间体（如受阻路易斯酸碱对），以及靠色散或静电作用结合的体系中的相互作用。与其他色散校正的 Hartree-Fock 方案一样，对于过渡金属配合物，原则上预期误差较大。

得益于这种方法的计算效率，可以研究含数百个原子的体系中的非共价相互作用。

下面概述该方法的几个要点：

-   **精度与推荐设置** \
    对于非共价相互作用，使用默认 PNO 设置时，HFLD 的精度通常可与 DLPNO-CCSD(T) 相当。HFLD 的默认设置为 TCutPNO = 3.3e-7 和 TCutPairs 1e-5。与 def2-TZVP(-f) 基组配合使用时，这组设置通常记为 `HFLD*`，推荐用于大体系的常规计算 {cite}`HFLDos`。例如，文献 {cite}`altun2021unveiling` 使用 `HFLD*` 设置阐明了维持 DNA 双螺旋稳定性的复杂相互作用模式。若要求很高的精度，建议采用 TightPNO 设置，指定 TCutPNO 1e-8，并用两点基组外推（aug-cc-pVTZ/aug-cc-pVQZ）逼近完备基组（CBS）极限。这组设置通常称为 HFLD 的**金标准**设置 {cite}`HFLDos`。

-   **开壳层 HFLD 方案中的参考行列式** \
    对于开壳层体系，HFLD 使用限制性参考行列式计算 LD 能。若采用 QRO 行列式作为参考，原则上可在 UHF 或 QRO 水平计算参考相互作用能，由此得到 QRO/HFLD 和 UHF/HFLD 两种方案。也可使用限制性开壳层 HF（ROHF）行列式作为 HFLD 计算的参考，得到 ROHF/HFLD 方案。输出中标为 `FINAL SINGLE POINT ENERGY` 的能量默认对应于 UHF/HFLD 方案，该方案通常略为准确。详见文献 {cite}`HFLDos`。

-   **效率** \
    计算色散校正的耗时通常与一次 HF 计算相当，小体系和大体系均如此。

-   **分子间相互作用分析** \
    HFLD 可结合局域能量分解（LED），详细研究分子间相互作用。HFLD 得出的 LED 色散能往往非常接近完整 DLPNO-CCSD(T) 计算的结果。因此，在研究伦敦色散对分子化学的重要性等问题时，HFLD 可作为 DLPNO-CCSD(T) 的低成本替代方法。

-   **其他注意事项** \
    (i) 可在简单输入行中指定 `NormalPNO` 或 `TightPNO` 设置。此时相应的 DLPNO 阈值与 DLPNO-CCSD(T) 方法中的设置完全一致。(ii) HFLD 色散能对占据轨道和 PNO 所用的局域化方案略有依赖。各种用途均推荐使用默认设置。为获得一致的结果，占据轨道与虚轨道的局域化迭代都必须充分收敛。为此，可能需要增大 `LocMaxIter` 或 `LocMaxIterLed`（见下文），但通常仅在使用非常大的基组（如 aug-cc-pV5Z）时才有此需要。(iii) 采用严格收敛的 SCF 解有助于提高结果质量。对于闭壳层体系，可检查输出文件 LED 部分的 "Singles energy" 项。对于闭壳层物种，该项必须小于 1e-6，否则应调整 SCF 迭代设置。LED 方案的全部功能（例如自动划分片段）也均适用于 HFLD。

由于 HFLD 同时依托 DLPNO-CCSD(T) 和 LED 方法，原则上两种方案的选项都可与 HFLD 配合使用。以下给出若干示例：

```orca
! HFLD aug-cc-pVDZ aug-cc-pVDZ/C aug-cc-pVTZ/JK RIJK TightSCF

%mdci
  LED 1               # localization method for the PNOs. Choices:
                      # 1 = PipekMezey 
                      # 2 = FosterBoys (default, recommeded for the HFLD method)
  PrintLevel 3        # Selects large output for LED and prints the
                      # detailed contribution
                      # of each DLPNO-CCSD strong pair
  LocMaxIterLed 600   # Maximum number of localization iterations for PNOs
  LocMaxIter    300   # Maximum number of localization iterations for 
                      # occupied orbitals
  LocTolLed     1e-6  # Absolute threshold for the localization procedure for PNOs
  DoLEDHF true        # Decomposes the reference energy in the LED part. 
                      # By default, it is set to false in HFLD for efficiency reasons.
  TCutPNO    3.33e-7  # cutoff for PNO occupation numbers.  
  TCutPairs  1e-5     # cutoff for estimated pair correlation energies
                      # to be included in the CC treatment
end
```

(sec:spectroscopyproperties.hfld.basicusage)=
## 基本用法

在简单输入行中使用 `!HFLD` 关键词即可调用 Hartree-Fock 加伦敦色散方法：

```orca
! HFLD aug-cc-pvdz aug-cc-pvdz/C
```

(sec:spectroscopyproperties.hfld.example)=
## 示例

输入示例如下。

```orcainput
!  HFLD aug-cc-pvdz aug-cc-pvdz/C verytightscf

*xyz 0 1
C(1)    0.18726407287156      0.08210467619149      0.19811955853244
H(1)    1.07120465088431     -0.00229078749404     -0.46002874025040
H(1)   -0.15524644515923      1.12171178448874      0.04316776563623
O(2)   -1.47509614629583     -1.29358571885374      2.29818864036820
H(2)   -0.87783948760158     -0.98540169212890      1.58987042714267
H(2)   -1.22399221548771     -2.20523304094991      2.47014489963764
*
```

在相应的输出文件中，DLPNO-CC 迭代结果和 LED 输出之后会列出以下信息：

```
----------------------------   ----------------
Inter-fragment dispersion       -0.001871763
----------------------------   ----------------


-------------------------   --------------------
FINAL SINGLE POINT ENERGY      -114.932878050741 
-------------------------   --------------------
```

因此，该加合物的 HFLD 总能量为 -114.932878050741 a.u.。要计算相互作用能，须从该值中减去各单体在复合物几何构型下的 Hartree-Fock 能量，即 CH$_2$ 和 H$_2$O 分别为 -38.884413525377 和 -76.040412827089 a.u.。因此总相互作用能为 -0.00805 a.u.，即 -5.1 kcal/mol（相应的 DLPNO-CCSD(T)/TightPNO/CBS 值为 -5.3 kcal/mol {cite}`altun2018open`）。若要求结合能，还须加上使单体几何构型变为复合物中构型所需的能量。这一项可采用常规计算方法求得，例如 DFT 或 DLPNO-CCSD(T)。

(sec:spectroscopyproperties.hfld.led)= 
## HFLD/LED 联合分析

进行 HFLD/LED 联合分析时，须在 `%mdci` 块中启用 HF/LED 分解：

```orca
! %mdci DoLEDHF True end
```

### 示例

以下为 {numref}`fig:LED_HeatMap` 所示 DNA 超体系的 HFLD/LED 输入示例，采用默认的 `NormalPNO*` 设置：

```orca
! HFLD def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C 
! VeryTightSCF CPCM(water)

%mdci DoLedHF True   # HFLD default: False
      HFFragInter {1 2} {1 3} {2 3} {4 5} {4 6} {5 6}
      end
```

坐标与片段标签的指定方法见 {numref}`sec:spectroscopyproperties.led.multifrag_led`。

HFLD 通过忽略子体系内部的电子相关来简化计算。默认情况下，每个片段均被视作独立的子体系。但一个子体系可以包含多个片段，例如研究 DNA 双螺旋的链间相互作用时便是如此。这时必须明确指定每个子体系由哪些片段组成。可通过 `%mdci` 块中的 `HFFragInter` 指令，逐一指定要从相关计算中排除的片段对。在上例中，该指令将 K 链各片段（1–3）之间以及 L 链各片段（4–6）之间的相关能设为零。片段内部的相关（如 `HFFragInter {1 1} {2 2} ...`）无需显式指定，因为使用 `HFLD` 关键词时会自动将其排除。

要计算相互作用能，还需为每个子体系准备输入文件。如果子体系仅由一个片段组成，对其进行参考水平计算（RHF 或 QRO）即可。这时须从相应子体系的输入中删除 `LED` 关键词、PNO 设置关键词（`LoosePNO`、`NormalPNO` 或 `TightPNO`）以及整个 `%mdci` 块。

对于包含多个片段的子体系，须将参考水平计算与 LED 分析结合使用（RHF/LED 或 QRO/LED）。但当前 ORCA 版本无法单独在参考水平上调用 LED 分析。可改用低成本的 DLPNO-CCSD 或 HFLD 计算，高效获得所需的 LED 数据：

```orca
! HFLD def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C 
! VeryTightSCF CPCM(water) LoosePNO

%mdci DoLedHF True   # HFLD default: False
      maxiter 0
      end
```

本例在 `%mdci` 块中设置 `maxiter 0`，以跳过不必要的耦合簇迭代。设置此类低成本计算时，请勿过度截断相关空间，因为 LED 分析至少要保留一个电子对。此处使用 LoosePNO 设置；如果它排除了所有电子对，则可能需要稍微收紧设置。对于大体系，可使用 HFFragInter 指令有选择地排除片段间相关，进一步降低成本。但应避免排除所有电子对，否则将无法进行 LED 分析。

如果已对单片段子体系进行 DLPNO-CCSD(T) 计算，或已对多片段子体系进行 DLPNO-CCSD(T)/LED 计算，则可直接在 HFLD/LED 联合分析中使用相应的 ORCA 输出文件，无需另行计算子体系。

(sec:spectroscopyproperties.hfld.keywords)=
## 关键词
```{index} HFLD 关键词
```

:::{note}
由于 HFLD 同时依托 DLPNO-CCSD(T) 和 LED 方法，原则上两种方案的选项都可与 HFLD 配合使用。
:::

(tab:spectroscopyproperties.hfld.keywords.simple)=
:::{table} Hartree-Fock 加伦敦色散方法的简单输入关键词
| 关键词 | 说明 |
|:--------------------------------|:--------------------------------------------------|
| `HFLD` | 启用 Hartree-Fock 加伦敦色散方法 |
:::

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.25}\Y{0.2}\Y{0.55}
:::
(tab:spectroscopyproperties.hfld.keywords.block)=
:::{flat-table} Hartree–Fock 加伦敦色散方法在 `%mdci` 块中的输入关键词
:header-rows: 1
:class: longtable
:class: footnotesize
* - 关键词
  - 选项
  - 说明
* - `LED`
  - `1`
  - 使用 Pipek–Mezey 方法局域化 PNO
* - 
  - `2`
  - 使用 Foster–Boys 方法局域化 PNO（自 ORCA 4.2 起为默认选择）
* - `PrintLevel`
  - `3`
  - 选择详细的 LED 输出，并打印每个 DLPNO-CCSD 强对的各项贡献
* - `LocMaxIterLed`
  - `<integer>`
  - PNO 局域化迭代的最大次数（默认为 600）
* - `LocMaxIter`
  - `<integer>`
  - 占据轨道局域化迭代的最大次数（默认为 128）
* - `LocTocLed`
  - `<real>`
  - PNO 局域化过程的绝对阈值（默认为 1e-6）
* - `DoLEDHF`
  - `true/false`
  - 在 LED 部分分解参考能量（出于效率考虑，HFLD 中默认为 false）
* - `TCutPNO`
  - `<real>`
  - PNO 占据数的截断阈值（默认为 3.33e-7）
* - `TCutPairs`
  - `<real>`
  - 根据估算的电子对相关能确定哪些电子对纳入 CC 处理的截断阈值（默认为 1e-5）
:::
:::{raw} latex
\endgroup
:::
