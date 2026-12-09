```{index} NMR, 核磁共振
```

(sec:spectroscopyproperties.nmr)=
# 核磁共振（NMR）参数

(sec:spectroscopyproperties.nmr.shifts)=
## NMR 化学位移

ORCA 的 EPR/NMR 模块可以在 HF、DFT（常规 GGA 泛函和杂化泛函）、CASSCF、RI-MP2、DLPNO-MP2 及双杂化 DFT 水平计算 NMR 化学位移（见 {ref}`sec:spectroscopyproperties.properties.eprnmr.MP2magnetic` 及其中所引文献）。此外，还可以采用 AUTOCI 中的耦合簇方法，包括 GIAO-CC2、GIAO-CCSD、GIAO-CCSD(T) 和 GIAO-CC3（见 {ref}`sec:modelchemistries.autoci.autociresp`）。程序使用含规范因子的原子轨道（GIAO，有时也称 London 轨道）计算 NMR 屏蔽张量。{cite}`londonPR37,ditchfieldJCP72,helgakerChemRev99` 该方法引入依赖于外磁场的基函数，将对规范原点的依赖降至最低，并确保结果随单电子基组的扩大而迅速收敛。{cite}`GaussNIC2000`
注意，CASSCF 线性响应计算目前**不支持** GIAO，必须在 `%eprnmr` 块中指定规范原点（见 {ref}`sec:spectroscopyproperties.casscfresp`）。
eprnmr 模块的完整关键词列表见 {ref}`sec:spectroscopyproperties.properties.eprnmr`。

| NMR 化学位移的计算方法 | GIAO |
|-------------------------------------------------------------|-------|
| [SCF](sec:essentials.cpscf)                          |&check;|
| [RI-MP2 和 DH-DFT](sec:modelchemistries.mp2.rimp2.response) |&check;|
| [DLPNO-MP2](sec:modelchemistries.mp2.dlpnoresp)             |&check;|
| [CASSCF](sec:spectroscopyproperties.casscfresp)             |       |
| [CC2, CCSD, CCSD(T), CC3](sec:modelchemistries.autoci.autociresp) |&check;|


(sec:spectroscopyproperties.nmr.autoci)=
### 用耦合簇方法计算屏蔽张量

在 ORCA 7 中，AUTOCI 可在以 RHF 或 UHF 为参考的 CC2、CCSD、CCSD(T) 和 CC3 水平计算解析 GIAO 屏蔽张量。以下示例请求计算所有原子核的轨道弛豫 CCSD(T) 屏蔽张量：

```orcainput
! AUTOCI-CCSD(T) RHF pcSseg-2 TightSCF

%autoci
  Density Relaxed
end
%eprnmr
  NMRShielding 2
end

* xyz 0 1
  O  0.000000  0.000000  0.000000
  H  0.000000  0.757000  0.587000
  H  0.000000 -0.757000  0.587000
*
```

在 AUTOCI 的 NMR 计算中，GIAO 单电子和双电子积分均完全解析求值。计算同时考虑轨道响应以及相关方法中振幅和乘子的响应。有关响应方程及 CC 求解器的选项，见 {ref}`sec:modelchemistries.autoci.autociresp`。

### 基本用法

化学位移模块的用法如下：

```orcainput
# Ethanol - Calculation of the NMR chemical shieldings at the HF/SVP level of theory
! RHF SVP Bohrs NMR

* xyz 0 1
C        -1.22692181     0.24709455    -0.00000000
C        -0.01354839    -0.54677253     0.00000000
H        -2.09280406    -0.41333631     0.00000000
H        -1.24962478     0.87541936    -0.88916500
H        -1.24962478     0.87541936     0.88916500
O         1.09961824     0.30226226    -0.00000000
H         0.00915178    -1.17509696     0.88916500
H         0.00915178    -1.17509696    -0.88916500
H         1.89207683    -0.21621566     0.00000000
*
```

屏蔽张量的输出详细列出顺磁和抗磁贡献、张量取向、本征值及各向同性部分等信息。每个原子各有一个输出块，如下所示：

```orca
--------------
 Nucleus   0C :
 --------------

Diamagnetic contribution to the shielding tensor (ppm) :
           209.647        -10.519         0.000
           -26.601        215.858         0.000
            -0.000          0.000       200.382

Paramagnetic contribution to the shielding tensor (ppm):
            59.273         18.302        -0.000
            13.380          6.063        -0.000
             0.000         -0.000        -2.770

Total shielding tensor (ppm):
           268.920          7.783        -0.000
           -13.220        221.921        -0.000
             0.000          0.000       197.611


 Diagonalized sT*s matrix:

 sDSO           200.382          214.507          210.998  iso=     208.629
 sPSO            -2.770            7.279           58.057  iso=      20.855
        ---------------  ---------------  ---------------
 Total          197.611          221.786          269.055  iso=     229.484
```

注意，这些屏蔽值的单位均为 ppm，所给出的化学屏蔽为*绝对屏蔽*（见下文）。在各原子的输出块之后，程序汇总每个核的各向同性屏蔽及屏蔽各向异性 {cite}`masonNMR93`：

```orca
Nucleus  Element    Isotropic     Anisotropy
  -------  -------  ------------   ------------
      0       C          229.484         59.356
      1       C          227.642         62.878
      2       H           56.015         12.469
      3       H           55.460         15.284
      4       H           55.460         15.284
      5       O          334.125        110.616
      6       H           47.337         27.101
      7       H           47.337         27.101
      8       H           64.252         32.114
```

因此，预测的两个 $^{13}$C 核的绝对各向同性屏蔽分别为 229.5 和 227.6 ppm，$^{17}$O 核的相应值为 334.1 ppm。尽管使用 GIAO 时结果随基组扩大收敛得既快又平稳，仍建议 NMR 计算使用含大指数紧函数的基组，例如专为屏蔽计算设计的 pcSseg-$n$。不过，在大多数情况下，TZVPP 或 QZVP 应已足够。{cite}`auerJCP2003,ochsenfledJCTC2014`

与实验比较时，必须针对所关注的核种选择参比物。实验 NMR 化学位移通常相对于某种标准测定，例如质子位移可用 CH$_{4}$ 或 TMS 作参比。因此，需要分别计算目标分子和参比分子的屏蔽，从目标分子的计算值中减去参比值即可得到相对屏蔽。参比与目标分子必须使用相同的基组和泛函。若参比选取得当，还可利用误差抵消。也可以选用“内标”，例如以目标化合物自身某个甲基的 $^{13}$C 屏蔽为参比。

以丙酸（CH$_3$-CH$_2$COOH）为例。在 AIST 等数据库（<http://sdbs.db.aist.go.jp>）中可查到其在 CDCl$_3$ 中的 $^{13}$C 谱。各化学位移为 $\delta_1$ = 8.9 ppm、$\delta_2$ = 27.6 ppm、$\delta_3$ = 181.5 ppm。凭化学直觉可知，羧基碳的屏蔽应最弱，因此信号应移向低场（$\delta$ 较大）。下面比较 HF、BP86 和 B3LYP 方法分别搭配 SVP 和 TZVPP 基组所得的结果：

| 方法 | $\sigma_1$ | $\sigma_2$ | $\sigma_3$ |
|:-----------:|:----------:|:----------:|:----------:|
|   HF/SVP    |   191.7    |   176.6    |    23.7    |
|  HF/TZVPP   |   183.5    |   167.1    |    9.7     |
|   B86/SVP   |   181.9    |   165.8    |    26.5    |
|  B86/TZVPP  |   174.7    |   155.5    |    7.6     |
|  B3LYP/SVP  |   181.8    |   165.8    |    22.9    |
| B3LYP/TZVPP |   173.9    |   155.0    |    2.9     |

从这些结果可以看出，首先，使用过小的基组会产生显著影响，差异超过 10 ppm。其次，通过 DFT 引入电子相关后，结果明显改变，而且依赖于所用泛函。最后，上表的数值不能直接与实验值比较，连变化顺序都是相反的。这是因为计算给出的是*绝对屏蔽*，而实验报告的是*相对化学位移*，在本例中以 TMS 为参比。

为得到相对化学位移，先计算参比分子 TMS 的屏蔽 $\sigma_{TMS}$（HF/TZVPP 为 194.1 ppm，BP86/TZVPP 为 184.8 ppm，B3LYP/TZVPP 为 184.3 ppm），然后用 $\delta_{mol} = \sigma_{ref} - \sigma_{mol}$ 求化学位移（单位为 ppm），即可与实验直接比较：

| 方法 | $\delta_1$ | $\delta_2$ | $\delta_3$ |
|:-----------:|:----------:|:----------:|:----------:|
|  HF/TZVPP   |    10.6    |    27.0    |   184.4    |
|  B86/TZVPP  |    10.1    |    29.3    |   177.2    |
| B3LYP/TZVPP |    10.4    |    29.3    |   181.4    |
| 实验值 | 8.9 | 27.6 | 181.5 |

关于 ORCA 中 GIAO 的实现，有几点值得说明。采用 GIAO 会引入相当复杂的分子单电子和双电子积分，并在耦合微扰 SCF 方程的右端引入若干附加项。尤其是双电子贡献，计算可能很耗时。为此，程序实现并测试了 RIJK、RIJDX 和 RIJCOSX 近似。{cite}`stoychevNMRBench` 在 SCF 计算中，默认对 GIAO 积分采用与 SCF 相同的近似，也可以在 eprnmr 输入块中用 `GIAO_2el` 另行指定（见 {ref}`sec:spectroscopyproperties.properties.eprnmr`）。对于 SCF 水平的磁响应，可用 `RITrafo(CPSCF)` 或 `RI4IndexMO(CPSCF)` 为迭代求解的 CP-SCF 方程选用 RI 近似的四指标分子轨道积分，见 {ref}`sec:essentials.cpscf.ritrafo`。
这些设置不会替代 GIAO 性质积分本身。默认的 COSX 网格通常足以准确计算化学位移；对于特殊情形或后 HF 计算，建议使用 `defgrid3`。AUTOCI 耦合簇屏蔽计算要求使用完全解析的 `GIAO_1el` 和 `GIAO_2el` 积分，该类计算默认即采用这一设置。

用户可以选择需要计算屏蔽的原子核。各核共用对应于三个磁场分量的响应解，因此，减少所选核的数目并不能省去这部分响应计算开销。在 HF/DFT 水平上，需要进行 CPSCF 计算；AUTOCI 还需求解相关方法的响应方程。选择原子核的方式与下一节所述超精细耦合和四极耦合的核选择方式完全相同。例如：

```orcainput
! B3LYP def2-TZVP TightSCF 

* int 0 1
C  0 0 0  0 0 0
C  1 0 0  1.35 0 0
H  1 2 0  1.1 120 0
H  1 2 3  1.1 120 180
H  2 1 3  1.1 120 0
H  2 1 3  1.1 120 180
*

%eprnmr  
  Ori    = GIAO
  Nuclei = all C { shift }
  Nuclei = all H { shift }
  end
```

NMR 化学位移计算也支持隐式溶剂模型，因此 NMR 关键词可与 CPCM 输入块一起使用。若计算中包含隐式溶剂，强烈建议也使用同一模型优化几何结构。不过，对于能在 NMR 中观测到的特定溶剂–溶质相互作用（例如氢键），隐式模型无法描述，必须在计算中显式纳入溶剂分子。

```{index} 电子磁化率, 磁化率
```

(sec:spectroscopyproperties.nmr.magnetizability)=
## 电子磁化率

电子磁化率张量描述电子能量在外磁场中的二阶变化。按 ORCA 的符号约定，其定义为

$$
\chi_{\alpha\beta} =
-\left.\frac{\partial^2 E}{\partial B_\alpha\,\partial B_\beta}
\right|_{\mathbf B=\mathbf 0}.
$$

该张量是对称的，其各向同性值为三个对角元的平均值：

$$
\chi_\mathrm{iso} = \frac{1}{3}
\left(\chi_{xx}+\chi_{yy}+\chi_{zz}\right).
$$

ORCA 使用[含规范因子的原子轨道（GIAO）](sec:spectroscopyproperties.nmr.shifts)计算*电子轨道*磁化率。计算包括由耦合微扰 HF 或 Kohn–Sham 方程得到的一阶轨道弛豫，以及能量对磁场的显式二阶贡献。后者包括抗磁单电子项及双电子积分对磁场的依赖。对于 DFT，还计入显式的交换相关（XC）贡献。将响应贡献与显式贡献相加，并按上述定义取整体负号。此计算不包含开壳层体系磁化率中随温度变化的自旋贡献。

限制性及非限制性 HF 和 DFT 均可计算磁化率，支持 LDA、GGA、杂化泛函以及依赖动能密度的 meta-GGA。对于 meta-GGA，**必须采用 Dobson 对动能密度的规范不变处理**。用通常的记号表示为

$$
\tau_\mathrm{D} = \tau -
\frac{|\mathbf j_\mathrm{p}|^2}{2\rho},
$$

其中 $\mathbf j_\mathrm{p}$ 为顺磁电流密度。计算既考虑它对磁场的显式依赖，也考虑耦合微扰响应中相应的 XC 贡献。关于磁响应计算中 $\tau$ 的处理，见 {ref}`sec:spectroscopyproperties.nmr.tau`。计算 meta-GGA 磁化率时不应使用该节介绍的其他 `Tau` 选项。

在 `%eprnmr` 块中使用 `Magnetizability` 关键词即可请求磁化率计算。例如，以下输入采用 TPSS meta-GGA 计算水分子的磁化率：

```orcainput
! TPSS def2-TZVPP TightSCF

%eprnmr
  Magnetizability true
  Tau Dobson
end

* xyz 0 1
O   0.000000   0.000000   0.000000
H   0.000000   0.757000   0.586000
H   0.000000  -0.757000   0.586000
*
```

对于 HF、GGA 或杂化 DFT 计算，在简单输入行中相应更换方法即可。`Tau` 设置仅与依赖动能密度的泛函有关；`Dobson` 也是该设置的默认值。

输出包括一阶响应对能量曲率的贡献张量、显式二阶能量曲率张量，以及由两者合成的完整磁化率张量（原子单位）。程序还给出张量的主值、主轴及各向同性磁化率。按这里的符号约定，各向同性磁化率为负表示轨道响应为抗磁性。与其他磁响应性质一样，要求高精度时应检查基组收敛性、SCF 收敛阈值，以及 DFT 计算所用的数值积分网格。

(sec:spectroscopyproperties.nmr.coupling)=
## NMR 自旋–自旋耦合常数
```{index} NMR 自旋–自旋耦合常数, 自旋–自旋耦合常数 
```

溶液中分子的 NMR 谱所反映的间接自旋–自旋耦合常数包括四项贡献。第一项为抗磁自旋–轨道项：

$$\hat{H}_{DSO}=\frac{1}{2}  \sum_{ikl} \frac{ (\vec{M}_k \times \vec{r}_{ik})(\vec{M}_l \times \vec{r}_{il}) }{r_{ik}^3 ~ r_{il}^3} 
$$ (eqn:SSCC_DSO)

第二项为顺磁自旋–轨道项：

$$\hat{H}_{PSO}=\sum_{ik}\frac{\vec{M}_k ~ \vec{l}_{ik} }{r_{ik}^3}
$$ (eqn:SSCC_PSO)

第三项为 Fermi 接触项：

$$\hat{H}_{FC}=\frac{8 ~ \pi}{3}\sum_{ik}\delta(r_i-r_k) ~ \mathbf{m}_k 
$$ (eqn:SSCC_FC)

第四项为自旋偶极项：

$$\hat{H}_{SD}=\sum_{ik} \mathbf{m}_k^T ~ \frac{3 ~ \mathbf{r}_{ik} ~ \mathbf{r}_{ik}^{~T}-r_{ik}^2 }{ r_{ik}^5} ~ \mathbf{s}_{i}
$$ (eqn:SSCC_SD)

虽然 Fermi 接触项通常占主导地位，ORCA 可在 HF 和 DFT 水平计算全部四项贡献。要同时计算四项，在 eprnmr 输入块中指定 `ssall`；也可以分别用 `ssdso`、`sspso`、`ssfc` 和 `sssd` 请求相应的单项贡献。例如：

```orcainput
! PBE0 pcJ-1 

*xyz 0 1 
O 0.00000        0.00000        0.11779
H 0.00000        0.75545       -0.47116
H 0.00000       -0.75545       -0.47116
*

%eprnmr
 Nuclei = all O { ssall }
 Nuclei = all H { ssfc, sssd }
end
```

结果以 Hz 为单位。默认同位素未必是计算 NMR 性质所需的同位素，建议用 `ist` 明确指定。使用 `PrintReducedCoupling=True` 还可以输出与核同位素无关的约化耦合常数 $K$，单位为 $10^{19}\cdot\mathrm T\cdot \mathrm J^{-2}$。

对于每一对核，须针对其中一个核求解 CP-SCF 方程，这是整个计算的瓶颈。因此，程序仅计算相距不超过指定阈值（默认为 5 埃）的核对之间的自旋–自旋耦合常数。可用 `SpinSpinRThresh` 修改这一距离阈值。

若请求多个核种，还可用 `SpinSpinElemPairs` 仅选择特定元素对（例如只选 C–H 和 H–H，排除 C–C）。类似地，`SpinSpinAtomPairs` 可指定实际参与计算的原子核对。这两个选项所指定集合的并集用于*缩小* `Nuclei` 输入所选定的范围，最后再应用 `SpinSpinRThresh` 距离阈值。

下面用另一个示例说明这些附加选项：

```orcainput
! B3LYP EPR-II

* xyz 0 1 
C     -1.226922    0.247095   -0.000000
C     -0.013548   -0.546773    0.000000
H     -2.092804   -0.413336    0.000000
H     -1.249625    0.875419   -0.889165
H     -1.249625    0.875419    0.889165
O      1.099618    0.302262   -0.000000
H      0.009152   -1.175097    0.889165
H      0.009152   -1.175097   -0.889165
H      1.892077   -0.216216    0.000000
* 

%eprnmr 
  nuclei = all C { ssall, ist = 13 };
  nuclei = all H { ssall, ist = 1  }; 
  nuclei = all O { ssall, ist = 17 }; 
  PrintReducedCoupling true
  SpinSpinRThresh 3.0 # Angstrom
  SpinSpinElemPairs {C C} {O *} # "*" means any element
  SpinSpinAtomPairs {8 *}       # indices start from 0

  # Final selection:
  # C 0 - C 1 
  # C 0 - O 5 
  # C 1 - O 5 
  # C 1 - H 8 
  # H 3 - O 5 
  # H 4 - O 5 
  # O 5 - H 6 
  # O 5 - H 7 
  # O 5 - H 8 
  # H 6 - H 8 
  # H 7 - H 8 
end
```

(sec:spectroscopyproperties.nmr.j.autoci)=
### 耦合簇方法计算自旋–自旋耦合的 Fermi 接触项

AUTOCI 目前可在 CCSD 水平计算间接核自旋–自旋耦合的 Fermi 接触（FC）贡献。该实现采用 UHF 参考态（闭壳层分子也如此），并要求采用轨道不弛豫的处理方式。FC 贡献是对两个原子核的 Fermi 接触微扰的二阶响应。

:::{warning}
**已知问题：CC2/CC3 的轨道不弛豫形式。**
CC2/CC3 的轨道不弛豫形式目前已禁用，将在紧随其后的修复版本中修正。由于 CC 方法计算 $J$ 耦合时必须采用不弛豫形式，目前只有 CCSD 可用。
:::

```orcainput
! AUTOCI-CCSD UHF pcJ-1 TightSCF

%autoci
  Density Unrelaxed
end
%eprnmr
  Nuclei = all N { ssfc }
end

* xyz 0 1
  N  0.000000 0.000000 0.000000
  N  0.000000 0.000000 1.100000
*
```

AUTOCI 仅实现了 FC 贡献，不包括前文所述的自旋偶极、顺磁自旋–轨道和抗磁自旋–轨道贡献，因此不能在 CCSD 计算中用 `ssall` 请求完整耦合常数。目前不支持计算 CCSD(T) 的 $J$ 耦合。
核 $J$ 耦合与电子自旋–自旋相互作用对零场分裂的贡献是不同的物理量。后者见 {ref}`sec:spectroscopyproperties.epr.d.autoci`。

(sec:spectroscopyproperties.nmr.spectrum)=
## 模拟 NMR 谱

从计算所得的 NMR 屏蔽和自旋–自旋耦合常数可以模拟含耦合的 NMR 谱。最常见的 NMR 实验包括去耦 $^{13}C$ 谱和保留耦合的 $^1H$ 谱，这里着重介绍这两种谱。以巴豆酸乙酯为例，模拟完整 NMR 谱需分三步：1）计算自旋–自旋耦合常数；2）计算化学屏蔽；3）采用自旋哈密顿量模拟谱图。这些步骤可分别执行，屏蔽和耦合常数可在不同理论水平上计算，前两步的执行顺序也可互换。

若以 TMS 为参比模拟光谱，还需要 TMS 的屏蔽值（本例中氢和碳的值分别为 31.77 和 188.10 ppm）。下面是用于计算耦合常数的输入文件 `ethylcrotonate_sscc.inp`：

```orcainput
! PBE pcJ-3 autoaux tightscf  

*xyzfile 0 1 ethylcrotonate.xyz

%eprnmr
 Nuclei = all H {ssall}
end
```

自旋–自旋耦合常数保存在 `ethylcrotonate_sscc.property.txt` 中，模拟 NMR 谱时需要读取该文件。下一步计算 NMR 屏蔽，输入文件 `ethylcrotonate_nmr.inp` 如下：

```orcainput
!TPSS pcSseg-3 autoaux tightscf NMR  

*xyzfile 0 1 ethylcrotonate.xyz
```

最后，用 `orca_nmrspectrum` 模拟 NMR 谱。该程序需要单独的输入文件 `ethylcrotonate.nmrspec`，其内容如下（注意末尾必须有 END 语句）：

```orca
NMRShieldingFile = "ethylcrotonate_nmr"   #property file for shieldings
NMRCouplingFile  = "ethylcrotonate_sscc"  #property file for couplings
NMRSpecFreq = 80.00                   #spectrometer freq [MHz] (default 400)
PrintLevel = 0                        #PrintLevel for debugging info
NMRCoal = 1.0                         #threshold for merged lines [Hz] (default 1)
NMRREF[1] 31.77                       #shielding for 1H reference [ppm]
NMRREF[6] 188.10                      #shielding for 13C reference [ppm]
NMREquiv                              #lists of NMR-equivalent nuclei
1 {13 14 15} end                      #H 13,14,15 are equivalent (methyl)
2 {16 17} end                         #H 16 and 17 equivalent (ethyl)
3 {8 10 11} end                       #H 8,10,11 again equivalent methyl
end                                   #end equiv nucl block
END                                   #essential end of input
```

文件中包含以下关键词：\
`NMRShieldingFile` 和 `NMRCouplingFile` 指定 NMR 谱模块读取屏蔽张量和耦合常数的 `.property.txt` 文件。若未给出相应设置，程序将在当前计算的性质文件中查找屏蔽或耦合常数。

`NMRSpecFreq` 指定 NMR 谱仪频率，单位为 MHz。由于屏蔽以 ppm 表示，而耦合常数以 Hz 表示，谱仪频率直接影响谱线的形态。默认值为 400 MHz。

`NMRCoal` 指定并线阈值，单位为 Hz。若两条谱线的间距小于该阈值，模块将其合并成一条强度加倍的谱线。默认值为 1 Hz。

`NMRREF[X]` 指定元素 X 的绝对屏蔽参比值，用于计算模拟谱中的相对化学位移。通常采用单独计算的参比物（如 TMS）的绝对屏蔽值，参比物在模拟谱中的位移为零 ppm。

`NMREquiv` 用于指定 NMR 等价核组。用户须指明各组包含哪些核，通常是在 NMR 时间尺度上相互交换的原子，例如甲基上的质子。程序对用户指定的每组核的屏蔽和耦合常数分别取平均。

准备好上述输入后，用两个参数调用 `orca_nmrspectrum`。第一个参数是包含全部分子信息的 gbw 文件，通常来自 NMR 或自旋–自旋耦合常数计算；第二个参数是上述输入文件的名称：

```orca
orca_nmrspectrum ethylcrotonate_nmr.gbw ethylcrotonate.nmrspec > output
```

执行计算时，NMR 谱模块读取 `ethylcrotonate_sscc.property.txt` 和 `ethylcrotonate_nmr.property.txt`，提取屏蔽和耦合常数，对等价核的数据取平均，再为每个核构造有效 NMR 自旋哈密顿量：

$${H}_{NMR}(p,q)= \sigma_{p} \delta_{pq} + J_{pq} I_p I_q.
$$ (eqn:effNMRspinH)

:::{Caution}
该哈密顿量包含与所考察核自旋耦合的所有原子核。由于程序对每个原子及其耦合核构成的自旋体系直接进行完整对角化，纳入的自旋不宜过多（见 `SpinSpinRThres`）。随后，程序汇集全部自旋激发，逐元素合并为最终谱图。巴豆酸乙酯的 NMR 谱输出如下：

```orca
----------------------------------------------------- 
 NMR Peaks for atom type 1, ref value  31.7700 ppm : 
----------------------------------------------------- 
Atom   shift[ppm]   rel.intensity  
   8        2.34    9.00 
   8        2.36    9.00 
   8        2.25    9.00 
   8        2.27    9.00 
   9        6.34    1.00 
   9        6.36    3.00 
   9        6.38    3.00 
   9        6.41    1.00 
   9        6.14    1.00 
   9        6.16    3.00 
   9        6.19    3.00 
   9        6.21    1.00 
  12        7.95    1.00 
  12        7.85    3.00 
  12        7.75    4.00 
  12        7.65    4.00 
  12        7.56    3.00 
  12        7.47    1.00
  13        1.71    9.00 
  13        1.61   18.00 
  13        1.52    9.00 
  16        4.56    4.00 
  16        4.46   12.00 
  16        4.37   12.00 
  16        4.27    4.00 

----------------------------------------------------- 
 NMR Peaks for atom type 6, ref value 188.1000 ppm : 
----------------------------------------------------- 
Atom   shift[ppm]   rel.intensity  
   2       25.70    1.00 
   3      155.15    1.00 
   4       19.96    1.00 
   5       68.91    1.00 
   6      174.39    1.00 
   7      130.29    1.00 

----------------------------------------------------- 
 NMR Peaks for atom type 8, ref value 104.8826 ppm : 
----------------------------------------------------- 
Atom   shift[ppm]   rel.intensity  
   0        0.00    5.00 
   1      149.74    5.00
```
:::

第一列为产生信号的原子核的原子编号，第二列为谱线位置（ppm），第三列为信号的相对强度。由于未指定氧的参比值，程序自动选用计算结果中的最低值作为参比。

例如，使用 gnuplot 作图，可得到以下 $^{13}C$ 和 $^1H$ 谱图[^1]：

(fig:crotonate)=
```{figure} ../../images/ethyl_crotonate_sim.*

模拟的 $^13C$（上）和 1H（下）NMR 谱。由于仅计算了 HH 耦合，谱中不含任何 CH 耦合，碳谱也没有耦合分裂。
```

这样便于将结果与实验比较，并评估计算参数。不过，该程序的功能比其他一些程序简单，例如未考虑构象自由度。也可以修改相应的性质文件，考察调整计算所得屏蔽或耦合常数对谱图的影响。

(sec:spectroscopyproperties.nmr.tensors)=
## 用 `orca_plot` 显示屏蔽张量

为了显示屏蔽张量，建议在 ORCA NMR 计算中同时使用 `!NMR` 和 `!keepdens` 关键词，生成 `orca_plot` 所需的 `gbw` 和 `density` 文件。以 `orca_plot myjob.gbw -i` 调用 `orca_plot` 进入交互模式（当前目录中必须有 `myjob.gbw`、`myjob.densities` 和 `myjob.property.txt`）。依次选择 `1 - type of plot` 和 `17 - shielding tensor`，确认性质文件的名称，再选择 `11 - Generate the plot`，即可生成 `.cube` 文件，在相应核的位置以椭球表示屏蔽张量。可用 Avogadro 等程序绘图，建议等值面值取 1.0 左右，并为 cube 文件采用较密的网格（例如 100x100x100）。以下是用 Avogadro 为 CF$_3$SCH$_3$ 生成的典型图像[^2]：

(fig:shielding_tensors_cf3)=
```{figure} ../../images/cf3sch3_st.*

CF$_{3}$SCH$_{3}$ 中各原子的屏蔽张量均以相应原子核为中心的椭球表示，椭球的 a、b 和 c 轴对应于屏蔽张量归一化后的主轴。
```

(sec:spectroscopyproperties.nmr.NICS)=
## 与核无关的化学屏蔽
```{index} 与核无关的化学屏蔽, NICS
```

芳香性是化学中的基本概念，其量子化学分析一直备受关注。考察芳香性的一种方法是在 $\pi$ 体系附近对 NMR 环电流效应进行采样。由于此时考察的不是任何实际原子的化学屏蔽，这一物理量称为与核无关的化学屏蔽（NICS）。通常在环中心和/或距环中心一定距离的位置放置一个“哑”原子。在 ORCA 中需使用虚原子（例如 `H:`），以确保程序在目标区域生成 DFT 或 COSX 网格点。出于实现上的需要，该原子还必须至少具有一个基函数，可通过 `NewGTO` 设置。指数足够大的 s 函数不会与分子中的其他基函数发生显著重叠，因此仅用于满足上述要求，本身不影响结果（额外的网格点可能提高数值积分精度，从而改变某些计算结果）。若使用 RI，还必须在 AuxJ、AuxJK 和/或 AuxC 基组中加入一个虚拟拟合函数。苯的典型输入如下：

```orca
! TightSCF NMR PBE def2-TZVP RI def2/J
* gzmt 0 1
 H:                            NewGTO S 1 1 1e6 1 end NewAuxJGTO S 1 1 2e6 1 end
 H:  1   1                     NewGTO S 1 1 1e6 1 end NewAuxJGTO S 1 1 2e6 1 end
 C   1   1.39    2   90
 C   1   1.39    2   90  3   60
 C   1   1.39    2   90  4   60
 C   1   1.39    2   90  5   60
 C   1   1.39    2   90  3  -60
 C   1   1.39    2   90  6   60
 H   3   1.09    4   120 1   180
 H   4   1.09    3   120 1   180
 H   5   1.09    4   120 1   180
 H   6   1.09    5   120 1   180
 H   7   1.09    3   120 1   180
 H   8   1.09    7   120 1   180
*
```

(sec:spectroscopyproperties.nmr.shielding-decomposition)=
## 屏蔽张量的轨道分解
```{index} NMR 屏蔽张量的轨道分解
```

NMR 屏蔽张量可以分解为各轨道或各轨道对的贡献。自然化学屏蔽分析是其中一种方法（见 {ref}`sec:spectroscopyproperties.nbo.ncsanalysis`），这里介绍另一种。核 $A$ 的屏蔽张量可以严格分解如下：

$$\begin{aligned}
\boldsymbol{\sigma}^A &=
  \sum_{p}\left(  \boldsymbol{\sigma}^{A,\text{para} }_p + \boldsymbol{\sigma}^{A,\text{dia} }_p
  \right)\\
\boldsymbol{\sigma}^{A,\text{para/dia} }_i &=
  \boldsymbol{\sigma}^{A,\text{para/dia} }_{ii}
  +\frac{1}{2}\sum_{j\ne i}\left(  \boldsymbol{\sigma}^{A,\text{para/dia} }_{ij} + \boldsymbol{\sigma}^{A,\text{para/dia} }_{ji}
  \right)  +\sum_{a}\left(  \boldsymbol{\sigma}^{A,\text{para/dia} }_{ia} + \boldsymbol{\sigma}^{A,\text{para/dia} }_{ai}
  \right)\\
\boldsymbol{\sigma}^{A,\text{para/dia} }_a &=
  \boldsymbol{\sigma}^{A,\text{para/dia} }_{aa}
  +\frac{1}{2}\sum_{b\ne a}\left(  \boldsymbol{\sigma}^{A,\text{para/dia} }_{ab} + \boldsymbol{\sigma}^{A,\text{para/dia} }_{ba}
  \right) 
\\
\boldsymbol{\sigma}^{A,\text{para} }_{pq} &= D^\mathbf{B}_{pq} h^{\mathbf{M}_A}_{pq}
\\
\boldsymbol{\sigma}^{A,\text{dia} }_{pq} &= D_{pq} h^{\mathbf{B,M}_A}_{pq}
\\
D_{pq} &= \sum_{\mu\nu\kappa\lambda} c_{\mu p} S_{\mu\nu} D_{\nu\kappa} S_{\kappa\lambda} c_{\lambda q}
\\
D^\mathbf{B}_{pq} &= \sum_{\mu\nu\kappa\lambda} c_{\mu p} S_{\mu\nu} D^\mathbf{B}_{\nu\kappa} S_{\kappa\lambda} c_{\lambda q}
\\
h^{\mathbf{M}_A}_{pq} &= \sum_{\mu\nu} c_{\mu p} h^{\mathbf{M}_A}_{\mu\nu} c_{\nu q}
\\
h^{\mathbf{B,M}_A}_{pq} &= \sum_{\mu\nu} c_{\mu p} h^{\mathbf{B,M}_A}_{\mu\nu} c_{\nu q}\end{aligned}$$

注意，对于 SCF 方法（HF 或 DFT），$\boldsymbol{\sigma}^{A,\text{para/dia} }_a=0$。要进行该分析，必须用 `LocOrbGBW` 指定有效的 GBW 文件，其中可包含同一基组下的任意一组正交归一分子轨道，例如正则轨道或局域轨道。不过，上述分解假设满足 Brillouin 条件，若对 NBO 等轨道作分解，可能得到误导性的结果。程序输出超过 0.01 ppm 的轨道贡献，目前该阈值不能由用户修改。设置 `Printlevel=3` 还可以输出各轨道对的贡献。下面的输入示例计算甲醛的 HF 和 RI-MP2 屏蔽，并按 Pipek–Mezey 局域轨道进行分解（虚轨道的局域化效果可能不佳，对虚轨道采用 `AHFB` 更合适）。第二个子计算仅输出局域分子轨道，以便用 Avogadro 查看。

```orcainput
! RI-MP2 NMR TightSCF RIJK pcSseg-1 cc-pwCVDZ/C def2/JK
%base "H2CO_NMR_PM"
%loc
  LocMet PM    # Pipek-Mezey localization
  Occ    true  # localize both occupied
  Virt   true  # and virtual orbitals (better use AHFB for these!)
  T_core -1e5  # including the core
end
%eprnmr
  PrintLevel 3 # print orbital pair contributions (lots of output!)
  LocOrbGBW "H2CO_NMR_PM.loc" # use these orbitals
end
!xyzfile       # store the coordinates
*gzmt 0 1
  O 
  C 1 1.2078
  H 2 1.1161 1 121.74
  H 2 1.1161 1 121.74 3 180
*
# read the localized orbitals and print them in the output
# for easy visualization with Avogadro
$new_job
! HF pcSseg-1 NoRI MORead NoIter PrintBasis PrintMOs
%moinp "H2CO_NMR_PM.loc"
*xyzfile 0 1 H2CO_NMR_PM.xyz
```

(sec:spectroscopyproperties.nmr.tau)=
## meta-GGA 泛函中动能密度 Tau 的处理

在基于 GIAO 的 meta-GGA 计算中，动能密度 $\tau$ 有多种处理方式。不含电流的 $\tau_0$ 不具有规范不变性。忽略产生规范依赖的项可得到一种特设的规范不变处理方式（直至 ORCA 5，这都是默认方法）。Maximoff 和 Scuseria 提出了一种显含磁场的规范不变定义 $\tau_\text{MS}$。{cite}`Maximoff2004` 但是，该方案会给屏蔽张量引入非物理的顺磁贡献。{cite}`Schattenberg2021` 最后一种方案由 Dobson 提出 {cite}`Dobson1993`，具有规范不变性，但即使对纯密度泛函也需求解 CP-SCF 方程。有关这些方案的讨论和比较，见 {cite}`Bates2012`（TDDFT）和 {cite}`Reimann2015,Schattenberg2021`（NMR 屏蔽）。不同方案计算的屏蔽值可能相差很大！其他一些电子结构程序默认采用 MS 方案，因此比较不同程序的结果时应注意。ORCA 中基于 GIAO 的计算按以下方式选择 $\tau$ 的处理方案。使用 meta-GGA 泛函计算[电子磁化率](sec:spectroscopyproperties.nmr.magnetizability)时，仅支持 Dobson 方案。

```orca
%eprnmr	
  Tau 0      # gauge-variant
      GI     # ad-hoc gauge-invariant
      MS     # field-dependent, gauge-invariant version of Maximoff and Scuseria
      Dobson # (default) current density-dependent, gauge-invariant version
             # of Dobson
  end
```

(sec:spectroscopyproperties.properties.eprnmrconv)=
## EPR 和 NMR 张量的笛卡尔指标约定
```{index} EPR 和 NMR 张量的笛卡尔指标约定, NMR 张量的指标约定, EPR 张量的指标约定 
```

NMR 屏蔽张量 $\boldsymbol{\sigma}$ 以及 EPR 的 $g$ 和 $A$ 张量通常都是非对称矩阵，因此必须明确其笛卡尔指标的约定。这些约定决定了相应自旋哈密顿量中矢量、矩阵和矢量相乘的顺序。除非另有说明，ORCA 采用以下约定。

对于 NMR 屏蔽张量，核 Zeeman 哈密顿量为

$$H_{\!I} = -g_N\beta_N\mathbf{B}(\mathbf{1} - \boldsymbol{\sigma})\mathbf{I},$$

其中 $\mathbf{B}$ 为外加磁场矢量。

对于 EPR 的 $g$ 和 $A$ 张量，EPR 自旋哈密顿量为

$$
H_S = \beta_e \mathbf{B}\mathbf{g}\mathbf{S} + \mathbf{S}\mathbf{A}\mathbf{I}.
$$ (eq:g_A_convention)

```{index} 顺磁 NMR 屏蔽张量, PNMR
```
(sec:spectroscopyproperties.pnmr)=
## 顺磁 NMR 屏蔽张量

对于自旋 $S>0$ 的体系，核屏蔽包含一项源于未成对电子顺磁性的贡献。[^3]该贡献随温度变化，称为“顺磁屏蔽”（$\boldsymbol{\sigma}^\mathrm{p}$）。总屏蔽等于该项与不依赖温度的屏蔽贡献（亦称“轨道”贡献）之和：

$$\boldsymbol{\sigma} = \boldsymbol{\sigma}^\mathrm{orb} + \boldsymbol{\sigma}^\mathrm{p}.$$

如果体系的顺磁性可用以下有效 EPR 自旋哈密顿量描述，ORCA 目前支持计算其 $\boldsymbol{\sigma}^\mathrm{p}$：

$$
H_S = \mathbf{S}\mathbf{D}\mathbf{S} + \beta_e \mathbf{B}\mathbf{g}\mathbf{S} + \mathbf{S}\mathbf{A}\mathbf{I}.
$$ (eq:pnmr_SHam)

理论背景见 {cite}`VandenHeuvel2013,Soncini2013`。下面列出主要方程。

对于式 {eq}`eq:pnmr_SHam` 描述的自旋态，顺磁屏蔽张量为

$$
 \boldsymbol{\sigma}^\mathrm{p} = -\frac{\beta_e S(S+1) }{g_N\beta_N 3kT}
 \mathbf{g}\mathbf{Z}\mathbf{A},
$$ (eq:pnmr_sigma)

其中，$\mathbf{Z}$ 是一个无量纲的 $3\times3$ 矩阵，由零场分裂（ZFS）和温度共同决定。对 ZFS 哈密顿量 $\mathbf{S}\mathbf{D}\mathbf{S}$ 进行对角化，得到能级 $E_\lambda$ 和本征态 $|S\lambda a\rangle$；若 $E_\lambda$ 简并，则用 $a$ 区分同一能级的各个简并态。于是 $\mathbf{Z}$ 定义如下（$i,j=x,y,z$）：

$$\begin{gathered}
Z_{ij} = \frac{3}{S(S+1) }\frac{1}{Q_0} \sum_\lambda e^{-E_\lambda/kT}
  \Bigg[\sum_{a,a'}\langle S\lambda a|S_i|S\lambda a'\rangle\langle S\lambda a'|S_j|S\lambda
  a\rangle\\ +2kT\sum_{\lambda'\neq\lambda}\sum_{a,a'} \frac{\langle S\lambda a|S_i|S\lambda'
  a'\rangle\langle S\lambda' a'|S_j|S\lambda a\rangle }{E_{\lambda'}-E_\lambda} \Bigg],\end{gathered}$$
  
其中 $Q_0 = \sum_{\lambda',a} e^{-E_\lambda/kT}$ 为配分函数。按上述方式定义的 $\mathbf{Z}$ 矩阵有一个重要性质：当 $\mathbf{D}/kT$ 趋于零时，该矩阵趋于单位矩阵。

屏蔽的轨道部分 $\boldsymbol{\sigma}^\mathrm{orb}$ 按照与闭壳层分子相同的方式计算。ORCA 支持在非限制性 HF 和 DFT 水平、AUTOCI CC2、CCSD、CCSD(T) 和 CC3 水平（{ref}`sec:spectroscopyproperties.nmr.autoci`）以及 MP2 水平进行这项计算（关于 MP2 的详细信息见 {ref}`sec:spectroscopyproperties.properties.eprnmr.MP2magnetic`）。

`orca_pnmr` 工具使用式
[\[eq:pnmr_sigma\]](#eq:pnmr_sigma){reference-type="eqref"
reference="eq:pnmr_sigma"} 计算 $\boldsymbol{\sigma}^\mathrm{p}$。`orca_pnmr` 的用法见 {ref}`sec:utilities.pnmr`。

[^1]: 使用 gnuplot 绘图的基本命令为
    `plot "mydata" using 2:3 w i, "mydata" using 2:3:1 with labels`

[^2]: 也可用 `orca_plot` 以同样的方式在分子坐标系中显示极化率张量。

[^3]: 关于顺磁 NMR 的全面综述，可参见 {cite}`Pell2018`。


```{index} 自旋–转动常数
```
(sec:spectroscopyproperties.properties.eprnmr.spinrot)=
## 自旋–转动常数

自旋–转动常数的计算使用依赖于微扰的原子轨道，具体方法见 {cite}`Gauss1996_spinrot`。根据该文献的式 34，核 $K$ 的自旋–转动张量 $\mathbf{M}_K$ 与使用 GIAO 计算的核屏蔽张量 $\boldsymbol{\sigma}_K^\text{GIAO}$ 以及将规范原点置于该核处所得的屏蔽张量抗磁部分 $\boldsymbol{\sigma}_K^\text{dia}(\mathbf{R}_K)$ 之间有如下关系：

$$ 
\mathbf{M}_K = 
2 \gamma_K \left( \boldsymbol{\sigma}_K^\text{GIAO}  
- \boldsymbol{\sigma}_K^\text{dia}(\mathbf{R}_K) \right) \mathbf{I}^{-1}
- \mathbf{M}_K^\text{nuc}
$$

其中 $\mathbf{M}_K^\text{nuc}$ 为核贡献（见该文献的式 14），$\mathbf{I}$ 为惯性张量，$\gamma_K$ 为核旋磁比。因此，请求计算自旋–转动常数时，ORCA 还会自动使用 GIAO 计算 NMR 屏蔽。eprnmr 模块的完整关键词列表见 {ref}`sec:spectroscopyproperties.properties.eprnmr`。

以下输入示例计算 H{sub}`2`{sup}`12`C{sup}`17`O 中的 $\mathbf{M}(^{17}\text{O})$：

```orcainput
! HF pcSseg-1 Mass2016 Bohrs
*xyz 0 1
     O        -0.00000000    -0.00000000     1.13863731 M=16.999131
     C        -0.00000000    -0.00000000    -1.14131773 M=12.0
     H        -0.00000000     1.76770755    -2.24076285
     H         0.00000000    -1.76770755    -2.24076285
*
%eprnmr
  Nuclei = all O {srot, ist=17}
end
```

:::{note}
- 可通过 `ist` 选择所需的同位素来改变旋磁比，也可通过 `ssgn` 直接指定核 g 因子。
- 计算惯性张量时采用的质量与所选的同位素无关！上例通过 `Mass2016` 关键词请求使用天然丰度最高的同位素的原子质量，并显式指定了 {sup}`12`C（默认值）和 {sup}`17`O 的质量。
:::


(sec:spectroscopyproperties.properties.eprnmr)=
## EPRNMR 磁性质计算关键词
```{index} EPRNMR 中的 NMR 关键词
```

可在 `%eprnmr` 输入块中请求计算 EPR 和 NMR 响应性质。各个标志列于下方。AUTOCI 支持的方法与性质组合见 {ref}`sec:modelchemistries.autoci.autociresp`。以下 `Solver` 选项适用于 CPSCF；CC 求解器则在 `%autoci` 中用 `LambdaSolver` 和 `RespSolver` 选择。显式双电子 SOC 通过 `%autoci SOC2 true` 启用，且必须使用公共规范原点。

```orca
%eprnmr
  # Calculate the g-tensor with the selected electronic-structure method
  gtensor true
  # Calculate and print one- and two-electron contributions to the g-tensor
  gtensor_1el2el true

  # Calculate the D-tensor
  DTensor so      # spin orbit part
          ss      # spin-spin part
          ssandso # both parts
  DSOC    qro     # quasi-restricted method; must be done with the keyword !uno
          pk      # Pederson-Khanna method.
                  # NOTE: both approximations are only valid for
                  # pure functionals (no HF exchange)
          cp      # coupled-perturbed method (default)
          cvw     # van W\"ullen method
  DSS     direct  # directly use the canonical orbitals for the spin density
          uno     # use spin density from UNOs
          quintet # use the AUTOCI quintet density (DTensor ss)

  PrintLevel n    # Amount of output (default 2)

  # whether to calculate and print the Euler angles via `orca_euler` if the
  # calculation of the g-tensor or the D-tensor is requested
  PrintEuler false

  # For the solution of the CP-SCF equations:
  Solver   Pople  # Pople solver (default)
           CG     # conjugate gradient
           DIIS   # DIIS type solver
  MaxIter  64     # maximum number of iterations
  MaxDIIS  10     # max. number of DIIS vectors (only DIIS)
  Tol      1e-3   # convergence tolerance
  LevelShift 0.05 # level shift for DIIS (ignored otherwise)

  Ori     CenterOfElCharge  # center of electronic charge
          CenterOfNucCharge # center of nuclear charge
          CenterOfSpinDens # center of spin density (default for g-tensor calculations)
          CenterOfMass      # center of mass
          GIAO              # use the GIAO formalism (default for NMR shielding)
          N                 # number of the atom to put the origin
          X,Y,Z             # explicit position of the origin 
                            # in coordinate input units (Angstrom by default)

  # Calculate the NMR shielding tensor
  NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword
               2 # for all nuclei - equivalent to the 'NMR' simple input keyword

  # Calculate the electronic magnetizability tensor (HF and DFT)
  Magnetizability true

  # treatment of 1-electron integrals in the RHS of the CPSCF equations
  giao_1el = giao_1el_analytic   # analytical, default
             giao_1el_numeric    # numerical - for testing only

  # treatment of 2-electron integrals in the RHS of the CPSCF equations
  # various options for combination of approximations in Coulomb (J) and
  # exact (HF) exchange (K) part. For SCF properties the default follows SCF.
  # AUTOCI GIAO NMR/EPR requires and defaults to fully analytic integrals.
  giao_2el = giao_2el_rijk        # RIJK approximation
             giao_2el_same_as_scf # use same scheme as in SCF
             giao_2el_analytic    # fully analytical
             giao_2el_rijonx      # RIJ approximation with analytical K
             giao_2el_cosjonx     # COSJ approximation with analytical K
             giao_2el_rijcosx     # RIJ approximation with COSX approximation
             giao_2el_cosjx       # COSJ approximation with COSX apprxomation
             giao_2el_exactjcosx  # exact J with COSX approximation
             giao_2el_exactjrik   # exact J with RIK approximation
             
  # for g-tensor calculations using the SOMF-operator for the SOC 
  # treatment, the 2-electron contribution to the GIAO terms can be 
  # computed as well, but they take much more time and usually do not
  # contribute significantly and therefore are disabled by default
  do_giao_soc2el false
  # This is distinct from %autoci SOC2 true (explicit two-electron SOC,
  # available only with a common gauge origin).

  # treatment of tau in meta-GGA DFT - see above
  # For meta-GGA magnetizability only Dobson is supported
  Tau = Dobson # (default) Other options for NMR shielding: 0, MS, GI

  # use effective nuclear charges for the gauge correction to the A-tensor
  # (this makes sense if an effective 1-electron SOC operator is used)
  hfcgaugecorrection_zeff true

  # calculate diamagnetic spin-orbit (DSO) integrals needed for the gauge
  # correction to the A-tensor numerically (faster than the analytical way)
  hfcgaugecorrection_numeric true

  # Grid settings for the above: <0 means to use the DFT grid setting
  hfcgaugecorrection_angulargrid -1
  hfcgaugecorrection_intacc      -1
  hfcgaugecorrection_prunegrid   -1
  hfcgaugecorrection_bfcutoff    -1
  hfcgaugecorrection_wcutoff     -1

  Nuclei = all type { flags }
    # Calculate nuclear properties. Here the properties
    # for all nuclei of "type" are calculated ("type" is
    # an element name, for example Cu.)
    # Flags can be the following:
    #   aiso  - calculate the isotropic part of the HFC
    #   adip  - calculate the dipolar part of the HFC
    #   aorb  - 2nd order contribution to the HFC from SOC
    #   fgrad - calculate the electric field gradient
    #   rho   - calculate the electron density at the
    #           nucleus
    #   shift - NMR shielding tensor (orbital contribution)
    #   srot  - spin-rotation tensor
    #   ssdso - spin-spin coupling constants, diamagnetic spin orbit term 
    #   sspso - spin-spin coupling constants, paramagnetic spin orbit term
    #   ssfc  - spin-spin coupling constants, Fermi contact term
    #   sssd  - spin-spin coupling constants, spin dipole term 
    #   ssall - spin-spin coupling constants, calculate all above contributions 
    # AUTOCI CCSD J coupling supports ssfc only, with UHF and
    # Density Unrelaxed; the other J contributions are not implemented.
    # CC2/CC3 J coupling is currently disabled (unrelaxed-formulation bug).

  # In addition you can change several parameters
  # e.g. for a different isotope.
  Nuclei = all N { PPP=39.1, QQQ=0.5, III=1.0 };
      # PPP   - the HFC proportionality factor for this nucleus
      #         = ge*gN*betaE*betaN
      # QQQ   - the quadrupole moment for this nucleus
      # III   - the spin for this nucleus
      # ist   - isotope
      # ssgn  - nuclear g-factor for spin-spin coupling
      #         and spin-rotation constants (overrides ist)

  # For example:
  # calculates the hyperfine coupling for all nitrogen atoms
  Nuclei = all N { aiso, adip, fgrad, rho};

  # calculates the spin-spin coupling constants for all carbon atoms
  # assuming all carbon atoms are 13C
  Nuclei = all C { ssall, ist = 13};

  # You can also calculate properties for individual atoms
  # as in the following example:
  Nuclei = 1,5,8 { aiso, adip};

  # NOTE: Counting starts with atom 1!
  # WARNING: All the nuclei, mentioned in one line 
  # as above will be assigned the same parameters !

  # For spin-spin coupling constants, a distance threshold is 
  # applied in the eprnmr block to restrict the number of couplings
  # to be computed, given in Angstroms:
  SpinSpinRThresh 5.0 # default

  # Coupling can be restricted to certain element pairs
  # (if they are added to the "Nuclei" list and are within RThresh).
  # The syntax accepts multiple pairs of element symbols or
  # atomic numbers or "*" as a wildcard
  SpinSpinElemPairs {C C} {H *} {6 7} # default is {* *}, i.e. all

  # Similarly, coupling can be restricted to certain atom pairs
  # (if they are added to the "Nuclei" list and are within RThresh).
  # The syntax accepts multiple pairs of indices (starting at 0!)
  # or "*" as a wildcard
  SpinSpinAtomPairs {1 0} {5 *} # default is {* *}, i.e. all

  # whether to print reduced spin-spin coupling constants
  PrintReducedCoupling false

  end
```

