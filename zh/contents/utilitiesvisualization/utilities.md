```{index} 实用工具
```

(sec:utilities)=
# 实用程序

:::{tabularcolumns} \Y{0.20}\Y{0.80}
:::

:::{list-table}
* - orca_2aim
  - 生成用于 AIM 分析的 WFN 和 WFX 文件
* - orca_2json
  - 将 gbw 文件中的信息转换为 JSON 文件
* - orca_2mkl
  - 生成可供 molekel、molden 或其他可视化程序读取的 ASCII 文件
* - orca_asa
  - 计算吸收光谱、荧光光谱和共振拉曼光谱的谱带形状
* - orca_chelpg
  - 计算由静电势拟合得到的原子电荷
* - orca_euler
  - 根据 `.property.txt` 文件计算欧拉角
* - orca_exportbasis
  - 以 ORCA 或 GAMESS-US 格式输出任意基组
* - orca_fitpes
  - 拟合双原子分子的势能曲线
* - orca_mapspc
  - 生成可导入绘图程序的文件
* - orca_mergefrag
  - 合并两个独立 .gbw 文件中的分子轨道系数
* - orca_pltvib
  - 生成用于制作振动动画的文件
* - orca_pnmr
  - 计算顺磁性 NMR 屏蔽张量
* - orca_vib
  - 根据已完成的频率计算求取振动频率（也用于计算同位素位移）
* - otool_gcp
  - 计算几何均衡校正（GCP）
* - otool_xtb
  - 使 ORCA 能够调用 [Grimme lab](https://github.com/grimme-lab/xtb/releases/tag/v6.7.1) 的独立 xTB 程序
:::

与 ORCA 配合使用的软件：

:::{tabularcolumns} \Y{0.20}\Y{0.80}
:::

:::{list-table}
* - gennbo
  - Weinhold 的 NBO 分析软件包，须另行向 University of Wisconsin 购买。网上免费提供的较早版本也可能适用。
* - Molekel
  - 分子可视化程序（见 {ref}`sec:utilities.plots.surface.molekel`）
* - gOpenMol
  - 分子可视化程序（见 {ref}`sec:utilities.plots.surface.gopenmol`）
* - Avogadro
  - 支持 ORCA 的分子建模与可视化程序（登录 [ORCA Forum](https://orcaforum.kofo.mpg.de/) 后进入 Downloads 页面，另见[原始仓库](http://avogadro.cc)）
* - Chemcraft
  - 支持 ORCA 的分子建模与可视化程序（见[下载页面](https://www.chemcraftprog.com/)）
* - SEQCROW
  - 支持 ORCA 的分子建模与可视化程序（见[代码仓库](https://github.com/QChASM/SEQCROW)）
:::

各模块均可独立运行。不过，通常通过 ORCA 主驱动程序执行所有操作更方便，它会自动管理整个工作流。

ORCA 以一组预编译的可执行文件形式分发，无须专门安装。将文件放入自选目录即可。为确保各组件能够正确相互调用，应将该目录加入系统的 PATH 环境变量。也可以在输入文件中手动指定各组件的位置。

xtb 工具（建议使用 6.7.1 或更高版本）须从 [Grimme lab 的仓库](https://github.com/grimme-lab/xtb/releases/tag/v6.7.1)另行下载。下载后，将 xtb 可执行文件置于 ORCA 二进制文件所在目录。

我们经常使用 [Chemcraft](http://www.chemcraftprog.com) 进行可视化和分析。虽然它是 Windows 程序，但在 macOS 或 Linux 系统上通过 Wine、虚拟机或远程桌面也能很好地使用。

另一种常用的可视化方案是将 [ChimeraX](https://www.cgl.ucsf.edu/chimerax/) 与 [SEQCROW 插件](https://github.com/QChASM/SEQCROW)配合使用。

[OpenBabel](http://openbabel.org/) 是一款用途广泛的常用工具，可在多种化学文件格式之间进行转换。

最后，[Avogadro](http://avogadro.cc) 很适合编辑分子几何结构，也能生成 ORCA 输入文件。包含最新 ORCA 专用修改的 Avogadro 版本可从 [ORCA Forum 下载区](https://orcaforum.kofo.mpg.de/filebase/)获取。

最后，[Avogadro](http://avogadro.cc) 是编辑分子几何结构的出色工具，也能直接生成 ORCA 输入文件。登录 [ORCA Forum](https://orcaforum.kofo.mpg.de/) 后，即可进入 ORCA Downloads 页面，获取包含最新 ORCA 专用修改的 Avogadro 版本。

如需了解更多信息或提出建议，请访问 [ORCA Forum](https://orcaforum.kofo.mpg.de/)。


```{index} orca_mapspc
```

(sec:utilities.mapspc)=
## orca_mapspc

实用程序 `orca_mapspc` 为常用绘图软件生成输入文件，既可绘制计算所得的线状光谱，也可绘制卷积后相应的连续谱带轮廓。使用 `orca_mapspc` 输出文件绘制光谱的示例见 {ref}`sec:spectroscopyproperties.tddft.semiemp`、{ref}`sec:spectroscopyproperties.vib.ir`、{ref}`sec:spectroscopyproperties.vib.raman` 和 {ref}`sec:spectroscopyproperties.rocis.rixs`。

`orca_mapspc` 的命令格式如下：

```orca
orca_mapspc  Output-file Spectrum Options
```
其中各参数的含义如下：
```orca
  Outfile-file    = name of an ORCA output file
                  name of an ORCA Hessian file (for IR and Raman)

  Spectrum        = abs    - Absorption spectra
                    cd     - CD spectra
                    ir     - IR spectra
                    raman  - Raman spectra

  Options         -x0value: Start of the x-axis for the plot
                  -x1value: End of the x-axis for the plot
                  -wvalue : Full-width at half-maximum height in
                            cm**-1 for each transition
                  -nvalue : Number of points to be used
```

要查看支持的全部光谱类型和高级选项，可在终端中不带参数运行 `orca_mapspc`。

```orca
orca_mapspc
```

程序将列出支持的所有光谱类型和选项：

```orca
------------------------------------------------------------------------------
usage: orca_mapspc Output-file {ABS, ABSV, ABSQ, ABSFFMIO, CD, IR, VCD, RAMAN,
                                NRVS, VDOS, MCD, CDV, CDFFMIO, SOCCD, SOCCDV,
				SOCCDFFMIO, SOCABS, SOCABSV, SOCABSQ, 
                                SOCABSFFMIO, XES, XESV, XESQ, XESFFMIO, XAS,
				XASV, XASQ, XASFFMIO, XESSOC, XESSOCV, XESSOCQ,
				XESSOCFFMIO, XASSOC, XASSOCV, XASSOCQ,
				XASSOCFFMIO, RIXS, RIXSSOC, TRANSABS, TRANSCD,
				TRANSSOCABS} -options
------------------------------------------------------------------------------
----General options ----
  -o  output file 
  -cm use cm**-1 (default) 
  -eV use eV (default cm**-1) 
  -g0  use Gaussian lineshape default 
  -l0  use Lorentz  lineshape (only for ABS, ABSV, ABSQ, ABSFFMIO, SOCABS,
                               SOCABSV, SOCABSQ, SOCABSFFMIO,  XES, XESV,
			       XESQ,XESFFMIO, XAS, XASV, XASQ, XASFFMIO,
			       XESSOC, XASSOC, RIXS, RIXSSOC
			       or Transient spectra)
  -v0  use Voigt lineshape (only for ABS, ABSV, ABSQ, ABSFFMIO, SOCABS,
                            SOCABSV, SOCABSQ, SOCABSFFMIO, XES, XESV, XESQ,
			    XESFFMIO, XAS, XASV, XASQ, XASFFMIO, XESSOC,
			    XASSOC, RIXS, RIXSSOC, or Transient spectra)
  -x0 initial point of spectrum 
  -x1 final   point of spectrum 
  -w  line width for Gaussian/Lorenzian linewidth 
  -q  line width for the Gaussian part of Voigt linewidth 
  -kw coeffitient for the line width calculated as kw*sqrt(energy) 
  -n  number of points 
----The following additional options are for IR/VCD/RAMAN spectra types----
  -fac   number for shifting the frequencies 
----The following additional options are for RIXS and RIXSSOC spectra types----
  -x2 initial point of the spectrum along y axis
  -x3 final   point of the spectrum along yaxis 
  -g1, -l1, -v1  line width for Gaussian/Lorenzian linewidth along y axis 
  -m  number of points for the emission spectrum 
  -eaxis plot option for the emission axis: (1) for Energy transfer
                                            (2) for emission spectrum 
  -uex  number of user defined cuts at constant Excitation Energy axis 
  -udw  number of user defined cuts at constant Emission/ Energy Transfer axis 
  -dx   number for shifting the spectra along the Excitation /Emission Energy axis 
  -kg coeffitient for the line width calculated as kg*sqrt(energy) 
  -umem control the memory demand 
----Using external files----
  paras.inp: a list of energy ranges with desired broadening parameters
             for x axis: E_start E_stop Width
             for y axis: 0 0 0 E_start E_stop Width
             for xy axis: E_start1 E_stop1 Width1 E_start2 E_stop2 Width2
  udex.inp: a list of energies for taking cuts at constant Excitation Energy axis
            (Only for RIXS/RIXSOC)
  udem.inp: a list of energies for taking cuts at constant Emission/ Energy
            Transfer axis (Only for RIXS/RIXSOC)
  gfsp.inp: a list of ground-final state pairs to generate individual state pair
            RIXS planes and respective analysis planes (Only for ROCIS RIXS/RIXSOC)
------------------------------------------------------------------------------------------------------------------------------------------------------------------
```
下文按类别详细介绍 ``orca_mapspc`` 支持的光谱关键词。

### 光学吸收光谱与 X 射线吸收光谱

这些关键词用于计算光学或 X 射线波段的吸收光谱，描述分子在特定能量下对光的吸收。

#### 偶极近似

偶极近似假定电偶极项在相互作用中占主导地位。

- **ABS**（偶极长度表象下的光学或 X 射线吸收光谱）

  - *说明*：采用长度表象下的电偶极算符 $(\mu = -er)$ 绘制吸收光谱。
  - *用途*：适用于以偶极跃迁为主的紫外–可见吸收光谱或 X 射线吸收光谱（XAS）。
  - *应用场景*：常用于各类化学体系的紫外–可见光谱或 XAS。
  - *输出*：强度（振子强度，或紫外–可见光谱的吸光度 $\epsilon$）随能量（也可用波长等表示）的变化。
  - *注意*：对低能跃迁较准确，对高能 X 射线跃迁的可靠性较低。
  - *约定*：振子强度 $f_{osc}~= 4.31*10^{-9} * \epsilon$。

- **ABSV**（偶极速度表象下的光学吸收光谱）

  - *说明*：采用速度表象下的偶极算符 $(\mu \propto p)$。
  - *用途*：可作为 ``ABS`` 的替代形式，用于改善数值稳定性或交叉验证。
  - *应用场景*：验证 ``ABS`` 结果。
  - *输出*：与 ``ABS`` 类似。
  - *注意*：对于精确波函数，此形式与 ``ABS`` 等价；采用近似方法时，两者可能有差异。

#### 超出偶极近似的处理

这些方法计入高阶相互作用（如电四极和磁偶极作用），以提高精度。

- **ABSFFMIO**（采用半经典完整光–物质相互作用算符的吸收光谱）

  - *说明*：用半经典完整光–物质相互作用算符绘制光谱，其中包含偶极近似以外的项。
  - *用途*：适合准确描述四极或磁偶极贡献显著的体系。
  - *应用场景*：推荐用于常规 X 射线吸收光谱（如 K 边 XAS）或含有电偶极禁阻跃迁的光学光谱。
  - *输出*：包含偶极及更高阶贡献的常规光谱表，给出强度（振子强度，或紫外–可见光谱的吸光度 $\epsilon$）随能量（也可用波长等表示）的变化。
  - *注意*：此方法对大多数应用都较稳健，推荐使用。

- **ABSQ**（包含电偶极、电四极及磁偶极贡献的吸收光谱）

  - *说明*：采用超出偶极近似的多极展开，计入电偶极（长度表象）、电四极及磁偶极贡献。
  - *用途*：为有经验的用户提供详细光谱信息，尤其适用于禁阻跃迁。
  - *应用场景*：需要复杂或深入分析的 X 射线吸收光谱（如过渡金属 K 边）。
  - *输出*：处理下列所有可用表格：
  1. **依赖原点的表格**。
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点无关的表格**，采用多极展开二阶项给出的经校正的高阶矩 {cite}`jacob2012`。
  - *注意*：若在原计算的输入中指定了 **DecomposeFosc**，即可生成供深入分析使用的完整数据。

### 光学与 X 射线波段的圆偏振光谱

这些关键词处理圆偏振光的光谱，适用于圆二色性（CD）和磁圆二色性（(X)MCD）。

- **CD**（圆二色性）

  - *说明*：绘制左旋和右旋圆偏振光的吸收差。
  - *用途*：研究手性分子或不对称跃迁。
  - *应用场景*：对映异构体或手性配合物的紫外–可见光谱。
  - *输出*：$(\Delta\epsilon)$ 随能量（也可用波长等表示）的变化。
  - *注意*：要求体系具有手性。
  - *约定*：旋光强度 $R ~= 22.94 * \Delta\epsilon$。

- **MCD**（磁圆二色性）

  - *说明*：绘制计算得到的外磁场下左旋和右旋圆偏振光的吸收差。
  - *用途*：研究 MCD 过程中的自旋–轨道耦合或塞曼效应。
  - *应用场景*：过渡金属配合物或磁性材料的光学（MCD）或 X 射线（XMCD）光谱性质。
  - *输出*：左、右圆偏振吸收之差给出 (X)MCD 强度，两者之和给出 ABS/XAS 强度；两种强度均表示为能量（也可用波长等表示）的函数。
  - *注意*：需要在支持该功能的模块（TD-DFT、CASSCF、MRCI、RASCI、ROCIS、LFT 等）中通过 DoMCD 关键词进行磁场模拟计算。

- **CDV**（速度表象下的圆二色性）

  - *说明*：速度表象下的 ``CD``。
  - *用途*：提供另一种表述，以改善数值稳定性。
  - *应用场景*：验证 ``CD`` 结果。
  - *输出*：与 ``CD`` 类似。

- **CDFFMIO**（采用完整光–物质相互作用算符的圆二色性）

  - *说明*：绘制用半经典完整光–物质相互作用算符生成的 ``CD`` 光谱，包含偶极近似以外的项。
  - *用途*：超出偶极近似，提高名义上偶极禁阻跃迁的 CD 光谱精度。
  - *应用场景*：以电偶极禁阻跃迁为主的 CD 光谱。
  - *输出*：超出偶极近似的 CD 光谱，给出 $(\Delta\epsilon)$ 随能量（也可用波长等表示）的变化。

### 计入自旋–轨道耦合（SOC）的光谱

下列关键词将自旋–轨道耦合纳入计算，适用于以下情形：
1. 体系的多重态结构显著，例如 L 边 XAS。
2. 体系含有重元素，例如镧系或锕系元素。
3. 需要研究自旋禁阻跃迁。

- **SOCABS**（计入 SOC 的吸收光谱）

  - *说明*：偶极长度表象下计入 SOC 的吸收光谱。
  - *用途*：考虑 SOC 对光学吸收或 X 射线吸收的影响。
  - *应用场景*：SOC 效应占主导的 ABS/XAS 光谱。
  - *输出*：计入 SOC 的吸收光谱，给出强度（振子强度，或紫外–可见光谱的吸光度 $\epsilon$）随能量（也可用波长表示）的变化。

- **SOCABSV**（速度表象下计入 SOC 的吸收光谱）

  - *说明*：速度表象下的 ``SOCABS``。
  - *用途*：为 ``SOCABS`` 提供另一种表述，可用于改善数值稳定性或交叉验证。
  - *应用场景*：验证 ``SOCABS`` 结果。
  - *输出*：与 ``SOCABS`` 类似。

- **SOCABSFFMIO**（采用完整光–物质相互作用算符并计入 SOC 的吸收光谱）

  - *说明*：在 ``SOCABS`` 中计入偶极近似以外的强度贡献。
  - *用途*：推荐用于超出偶极近似的常规 SOC-ABS/XAS 光谱处理。
  - *应用场景*：例如，高对称性过渡金属体系或含重元素体系的 XAS。
  - *输出*：采用 FFMIO 算符所得的常规吸收光谱，包含偶极近似以外的贡献及 SOC 校正。给出强度（振子强度，或紫外–可见光谱的吸光度 $\epsilon$）随能量（也可用波长表示）的变化。

- **SOCABSQ**（包含电偶极、电四极和磁偶极贡献并计入 SOC 的吸收光谱）

  - *说明*：在 ``SOCABS`` 中计入偶极近似以外的强度贡献。
  - *用途*：以多极展开形式给出 SOC 吸收光谱的详细数据表。
  - *应用场景*：需要深入分析的含 SOC 的 X 射线吸收光谱，例如 L 边光谱。
  - *输出*：处理所有可用表格，包括：
  1. **依赖原点的表格**。
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点无关的表格**，使用多极展开二阶项给出的经校正的高阶矩 {cite}`jacob2012`。
  - *注意*：若在原计算的输入中指定了 **DecomposeFosc**，即可生成供专业人员深入分析的完整数据。


- **SOCCD**（计入 SOC 的圆二色性光谱）

  - *说明*：计入自旋–轨道耦合的 ``CD``。
  - *用途*：描述手性体系中的 SOC 效应。
  - *应用场景*：具有复杂多重态结构的体系的光学 CD 光谱，例如含镧系或锕系金属中心的体系。
  - *输出*：计入 SOC 的 CD 光谱，给出 $(\Delta\epsilon)$ 随能量（也可用波长表示）的变化。

- **SOCCDV**（速度表象下计入 SOC 的圆二色性光谱）

  - *说明*：速度表象下的 ``SOCCD``。
  - *用途*：为 ``SOCCD`` 提供另一种表述。
  - *应用场景*：验证结果或改善数值稳定性。
  - *输出*：与 ``SOCCD`` 类似。

- **SOCCDFFMIO**（采用完整光–物质相互作用算符并计入 SOC 的圆二色性光谱）

  - *说明*：在 ``SOCCD`` 中计入偶极近似以外的强度贡献。
  - *用途*：推荐用于超出偶极近似的常规 SOC-CD 光谱处理。
  - *应用场景*：具有复杂多重态结构的高对称性过渡金属体系或含重元素体系的 CD 研究。
  - *输出*：采用 FFMIO 算符所得的 CD 光谱，包含偶极近似以外的贡献及 SOC 校正，给出 $(\Delta\epsilon)$ 随能量（也可用波长表示）的变化。

### X 射线发射光谱（XES）

这些关键词用于绘制 X 射线发射光谱。光谱可由 %xes 模块生成，
也可由能够在 OPE 框架下计算 XES 的电子相关方法生成。

- **XES**（X 射线发射光谱）

  - *说明*：在偶极长度表象下处理 XES。
  - *用途*：处理内层电子电离后由电子辐射退激产生的 X 射线发射光谱。
  - *应用场景*：材料的 X 射线光谱研究。
  - *输出*：发射光谱，即强度（振子强度）随能量（例如以电子伏特计）的变化。

- **XESV**（速度表象下的 X 射线发射光谱）

  - *说明*：速度表象下的 ``XES``。
  - *用途*：为 ``XES`` 提供另一种表述。
  - *输出*：与 ``XES`` 类似。

- **XESFFMIO**（采用完整光–物质相互作用算符的 X 射线发射光谱）

  - *说明*：在 ``XES`` 中计入偶极近似以外的强度贡献。
  - *用途*：推荐用于超出偶极近似的常规 XES 光谱处理。
  - *输出*：采用 FFMIO 算符所得的超出偶极近似的 XES 光谱，给出强度（振子强度）随能量（例如以电子伏特计）的变化。

- **XESQ**（包含电偶极、电四极和磁偶极贡献的 X 射线发射光谱）

  - *说明*：在 ``XES`` 中采用超出偶极近似的多极展开，计入电偶极（长度表象）、电四极和磁偶极贡献。
  - *用途*：为需要深入分析的专业用户提供详细的 XES 光谱。
  - *输出*：与 ``ABSQ`` 一样，处理所有可用表格，包括：
  1. **依赖原点的表格**。
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点无关的表格**，使用多极展开二阶项给出的经校正的高阶矩 {cite}`jacob2012`。
  - *注意*：若在原计算的输入中指定了 **DecomposeFosc**，即可生成供专业人员深入分析的完整数据。

- **XESSOC**（计入 SOC 的 X 射线发射光谱）

  - *说明*：计入自旋–轨道耦合的 ``XES``。
  - *用途*：处理内层电子电离后由电子辐射退激产生的 X 射线发射光谱，并考虑 SOC 效应。
  - *应用场景*：推荐用于常规 SOC-XES 光谱处理。
  - *输出*：计入 SOC 效应的发射光谱，给出强度（振子强度）随能量（例如以电子伏特计）的变化。

- **XESSOCV**（速度表象下计入 SOC 的 X 射线发射光谱）

  - *说明*：速度表象下的 ``XESSOC``。
  - *用途*：为 ``XESSOC`` 提供另一种表述。
  - *输出*：与 ``XESSOC`` 类似。

- **XESSOCFFMIO**（采用完整光–物质相互作用算符并计入 SOC 的 X 射线发射光谱）

  - *说明*：在 ``XESSOC`` 中计入偶极近似以外的强度贡献。
  - *用途*：推荐用于超出偶极近似的常规 SOC-XES 光谱处理。
  - *输出*：用 FFMIO 算符绘制的 X 射线发射光谱，包含偶极近似以外的贡献及 SOC 校正，给出强度（振子强度）随能量（例如以电子伏特计）的变化。

- **XESSOCQ**（包含电偶极、电四极和磁偶极贡献并计入 SOC 的 X 射线发射光谱）

  - *说明*：计入非偶极贡献的 ``XESSOC``。
  - *用途*：在需要深入分析时，提供详细的 SOC-XES 光谱。
  - *输出*：与 ``SOCABSQ`` 一样，处理所有可用表格，包括：
  1. **依赖原点的表格**。
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点无关的表格**，使用多极展开二阶项给出的经校正的高阶矩 {cite}`jacob2012`。
  - *注意*：若在原计算的输入中指定了 **DecomposeFosc**，即可生成供专业人员深入分析的完整数据。

### X 射线吸收光谱（XAS）

这些关键词用于绘制 %xes 模块生成的 X 射线吸收光谱。

- **XAS**（X 射线吸收光谱）

  - *说明*：在偶极长度表象下绘制 XAS。
  - *用途*：处理探测内层电子激发的光谱，例如 K 边光谱。
  - *应用场景*：单电子 DFT X 射线吸收光谱。
  - *输出*：X 射线能区的吸收光谱，给出强度（振子强度）随能量（例如以电子伏特计）的变化。

- **XASV**（速度表象下的 X 射线吸收光谱）

  - *说明*：速度表象下的 ``XAS``。
  - *用途*：为 ``XAS`` 提供另一种表述。
  - *输出*：与 ``XAS`` 类似。


- **XASFFMIO**（采用完整光–物质相互作用算符的 X 射线吸收光谱）

  - *说明*：在 ``XAS`` 中计入偶极近似以外的强度贡献。
  - *用途*：推荐用于超出偶极近似的常规 XAS 光谱处理。
  - *输出*：采用 FFMIO 算符所得的超出偶极近似的 XAS 光谱，给出强度（振子强度）随能量（例如以电子伏特计）的变化。

- **XASQ**（包含电偶极、电四极和磁偶极贡献的 X 射线吸收光谱）
  - *说明*：在 ``XASS`` 中采用超出偶极近似的多极展开，计入电偶极（长度表象）、电四极和磁偶极贡献。
  - *用途*：为需要深入分析的专业用户提供详细的 XAS 光谱。
  - *输出*：与 ``ABSQ`` 一样，处理所有可用表格，包括：
  1. **依赖原点的表格**。
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点无关的表格**，使用多极展开二阶项给出的经校正的高阶矩 {cite}`jacob2012`。
  - *注意*：若在原计算的输入中指定了 **DecomposeFosc**，即可生成供专业人员深入分析的完整数据。

- **XASSOC**（计入 SOC 的 X 射线吸收光谱）

  - *说明*：计入自旋–轨道耦合的 ``XAS``。
  - *用途*：处理与内层电子电离有关的 X 射线吸收光谱，并考虑 SOC 效应。
  - *应用场景*：推荐用于常规 SOC-XAS 光谱处理。
  - *输出*：计入 SOC 的吸收光谱，给出强度（振子强度）随能量（例如以电子伏特计）的变化。

- **XASSOCV**（速度表象下计入 SOC 的 X 射线吸收光谱）

  - *说明*：速度表象下的 ``XASSOC``。
  - *用途*：为 ``XASSOC`` 提供另一种表述。
  - *输出*：与 ``XASSOC`` 类似。

- **XASSOCFFMIO**（采用完整光–物质相互作用算符并计入 SOC 的 X 射线吸收光谱）

  - *说明*：在 ``XASSOC`` 中计入偶极近似以外的强度贡献。
  - *用途*：推荐用于超出偶极近似的常规 SOC-XAS 光谱处理。
  - *输出*：采用 FFMIO 算符所得的 X 射线吸收光谱，包含偶极近似以外的贡献及 SOC 校正，给出强度（振子强度）随能量（例如以电子伏特计）的变化。

- **XASSOCQ**（包含电偶极、电四极和磁偶极贡献并计入 SOC 的 X 射线吸收光谱）

  - *说明*：在 ``XASSOC`` 中采用超出偶极近似的多极展开，计入电偶极（长度表象）、电四极和磁偶极贡献。
  - *用途*：为需要深入分析的专业用户提供详细的 XASSOC 光谱。
  - *输出*：与 ``SOCABSQ`` 一样，处理所有可用表格，包括：
  1. **依赖原点的表格**。
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点无关的表格**，使用多极展开二阶项给出的经校正的高阶矩 {cite}`jacob2012`。
  - *注意*：若在原计算的输入中指定了 **DecomposeFosc**，即可生成供专业人员深入分析的完整数据。

### 共振非弹性 X 射线散射（RIXS）

以下关键词用于处理以不同方法生成的 RIXS 光谱。

- **RIXS**（共振非弹性 X 射线散射）

  - *说明*：处理描述散射 X 射线能量损失的 RIXS 光谱，以入射能量为一轴，以发射能量或能量损失为另一轴。
  - *用途*：探测电子结构和振动结构。
  - *应用场景*：过渡金属、催化剂。
  - *输出*：二维光谱，以及固定发射能量或入射能量时的一维截线谱。
  - *注意*：见 {ref}`sec:spectroscopyproperties.rocis.rixs`。

- **RIXSSOC**（计入 SOC 的共振非弹性 X 射线散射）

  - *说明*：计入自旋–轨道耦合的 ``RIXS``。
  - *用途*：描述 SOC 对 RIXS 光谱的影响。
  - *应用场景*：多重态结构显著的化学体系的 RIXS 光谱（2p3d RIXS）。
  - *输出*：计入 SOC 的二维光谱，以及固定发射能量或入射能量时的一维截线谱。
  - *注意*：见 {ref}`sec:spectroscopyproperties.rocis.rixs`。

### 瞬态光谱

下列关键词用于计算泵浦–探测实验的时间分辨光谱。

- **TRANSABS**（瞬态吸收光谱）

  - *说明*：处理瞬态吸收光谱。
  - *用途*：模拟吸收随时间的变化。
  - *应用场景*：光化学研究，以及时间分辨或泵浦–探测紫外吸收研究。
  - *输出*：瞬态吸收光谱，即强度随能量的变化。

- **TRANSCD**（瞬态圆二色性）

  - *说明*：处理瞬态 CD 光谱。
  - *用途*：模拟 CD 随时间的变化。
  - *应用场景*：手性体系的时间分辨或泵浦–探测 CD 光谱。
  - *输出*：$(\Delta\epsilon)$ 随能量的变化。

- **TRANSSOCABS**（计入 SOC 的瞬态吸收光谱）

  - *说明*：计入自旋–轨道耦合的 ``TRANSABS``。
  - *用途*：考虑 SOC 对瞬态吸收的影响。
  - *应用场景*：具有复杂多重态结构的化学体系的时间分辨或泵浦–探测 ABS/XAS/XUV 光谱。
  - *输出*：计入 SOC 的瞬态吸收光谱，即强度随能量的变化。

### 振动光谱

以下关键词用于计算与振动跃迁有关的光谱。

- **IR**（红外光谱）

  - *说明*：处理红外吸收光谱。
  - *用途*：模拟振动跃迁。
  - *应用场景*：分子振动分析和结构分析。
  - *输出*：强度随波数的变化。

- **VCD**（振动圆二色性）

  - *说明*：处理振动 CD 光谱。
  - *用途*：探测手性振动跃迁。
  - *应用场景*：手性分子，例如生物分子。
  - *输出*：$(\Delta\epsilon)$ 随波数的变化。

- **RAMAN**（拉曼光谱）

  - *说明*：处理拉曼散射光谱。
  - *用途*：通过拉曼散射模拟振动跃迁。
  - *应用场景*：分子振动分析和结构分析。
  - *输出*：强度随波数的变化。

- **NRVS**（核共振振动光谱）

  - *说明*：处理核共振振动光谱。
  - *用途*：探测与核跃迁（如 Fe-57 的核跃迁）耦合的振动模式。
  - *应用场景*：生物无机化学分析。
  - *输出*：强度随能量的变化。

- **VDOS**（振动态密度）

  - *说明*：处理振动态密度。
  - *用途*：给出振动模式的分布。
  - *应用场景*：固体或大型体系的分析。
  - *输出*：态密度随能量的变化。

### 一般说明

- *偶极算符的长度与速度表象*：对于精确波函数，长度表象（``ABS``）和速度表象（``ABSV``）等价；近似计算中二者可能给出不同结果。
- *超出偶极近似*：``FFMIO`` 和 ``Q`` 关键词包含四极项与磁偶极项，这些项对 X 射线光谱十分重要。
- *自旋–轨道耦合*：研究重元素或自旋禁阻跃迁时，``SOC`` 关键词至关重要。
- *深入分析与常规分析*：``Q`` 变体为专业用户提供详细输出，常规分析应使用 ``FFMIO`` 变体。
- *ORCA 设置要求*：部分关键词需要特定设置。例如，``SOC`` 需要相对论方法，瞬态吸收方法需要指定 ``DOTRANS true/all``。

### 使用示例

注意：

-   `orca_mapspc` 的输入可以是常规 ORCA 输出文件；对于红外、拉曼等振动光谱，也可以使用 .hess 文件。

-   除非另行指定，默认采用高斯线型。
    

-   `orca_mapspc` 生成两个输出文件：

    -   `Input-file.spc.dat`（spc $=$ abs、cd、ir 或 raman）：包含绘制连续谱带轮廓所需的数据。

    -   `Input-file.spc.stk`：包含各跃迁的波数和强度，用于绘制线状光谱。

-   对于吸收光谱，.dat 文件有五列：波数（单位为倒厘米）、总强度，以及对应入射光束电场矢量沿 x、y、z 轴偏振的三个强度分量。这些偏振分量尤其有助于解释偏振单晶光谱。

-   若 ORCA 输出文件中有多组同类型的光谱，`orca_mapspc` 会自动处理所有这些数据。例如，若 ORCA 输出同时包含 CASSCF 和 NEVPT2 激发数据，程序会分别处理两种方法的光谱。假设名为 My-NEVPT2.out 的 ORCA 输出文件同时包含 CASSCF 和 NEVPT2 吸收数据，将该文件传给 `orca_mapspc`：
	
```orca
orca_mapspc My-NEVPT2.out SOCABS -x07000 -x18000 -eV -n10000 -w2.0 -l
```

`orca_mapspc` 随后输出：

```orca
Mode is SOCABS
Entering SOC-ABS reading
Using eV units
Using Lorentzian shape
Multiple SOCABS (2) spectra detected ...
----------------------------------
Plotting SOCABS Spectrum 0
----------------------------------
Cannot read the paras.inp file ... 
taking the line width parameter from the command line 
Number of peaks            ...   4455
Start energy [eV]          ...  7000.00
Stop energy [eV]           ...  8000.00
Peak FWHM [eV]             ...     2.00
Number of points           ...   10000
----------------------------------
Plotting SOCABS Spectrum 1
----------------------------------
Cannot read the paras.inp file ... 
taking the line width parameter from the command line 
Number of peaks            ...   4455
Start energy [eV]          ...  7000.00
Stop energy [eV]           ...  8000.00
Peak FWHM [eV]             ...     2.00
Number of points           ...   10000
```

最后，程序会分别生成对应于 CASSCF 和 NEVPT2 的数据文件：

```orca
CASSCF:
       My-NEVPT2.out.0.socabs.dat
       My-NEVPT2.out.0.socabs.stk
NEVPT2:
       My-NEVPT2.out.1.socabs.dat
       My-NEVPT2.out.1.socabs.stk
```

My-NEVPT2.out 中的其他光谱数据（如 CD 光谱）也可以同样处理。

(sec:utilities.chelpg)=
## orca_chelpg

`orca_chelpg` 程序按 Breneman 和 Wiberg 的方法 {cite}`breneman1990` 计算 CHELPG 原子电荷。程序在分子周围的规则网格上拟合原子电荷，使之再现静电势（ESP），同时约束所有原子电荷之和等于分子总电荷。默认设置详见 {ref}`sec:spectroscopyproperties.pop.chelpg`。

从终端运行该程序时，只须提供一个参数，即 gbw 文件名：

```orca
orca_chelpg  MyJob.gbw
```

还可通过可选参数指定包含溶质总密度矩阵的文件名。

(sec:utilities.pltvib)=
## orca_pltvib

频率计算完成后，可将 `orca_pltvib` 与 gOpenMol（或 xmol）配合使用，生成振动模式的动画或图像。其用法简便，详见 {ref}`sec:spectroscopyproperties.vib.animation`，其中也简要介绍了如何在 gOpenMol 中绘制这些图像。

程序为每个振动模式生成 20 帧动画。首帧和末帧均对应过渡态（TS），中间各帧按 $sin(2\pi frame/20-1) * displacement$ 计算，由此得到围绕平衡几何结构平滑振荡的动画。

(sec:utilities.vib)=
## orca_vib

`orca_vib` 是一个独立运行的小型振动分析程序。用户可以调整原子质量等参数，这些参数影响预测的振动频率，但独立于电子结构计算本身。

程序以 `.hess` 文件为输入，产生的输出与常规 ORCA 频率计算的输出基本相同。`.hess` 是用户可编辑的纯文本文件，因而可以手动调整，例如用于预测同位素位移或自定义原子质量。

`orca_vib` 的用法及示例见 {ref}`sec:spectroscopyproperties.vib.isotopeshifts`。将屏幕输出重定向至文本文件后，可用 `orca_mapspc` 进一步处理振动数据，根据修改后的 Hessian 生成绘制 IR、拉曼或 NRVS 光谱所需的数据文件。

(sec:utilities.loc)=
## orca_loc

轨道定域化是量子化学中的常用技术。不同的定域化泛函产生了不同的方法，其中最常用的是 Foster-Boys（FB）和 Pipek-Mezey（PM）方法。ORCA 提供六种定域化方法：Pipek-Mezey 法（PM）、Foster-Boys 法（FB）、基于内禀原子轨道（IAO）的 PM 法、基于 IAO 的 FB 法、价层虚轨道的 PM 定域化（PMVVO），以及定域内禀价层虚轨道法（LIVVO）。

FB 定域化有三种算法可选：常规算法（`FB`）；速度较快的 `NEWBOYS`，推荐用于大型体系的虚分子轨道定域化；以及增广 Hessian FB 算法（`AHFB`），适用于需要严格收敛轨道的情形，例如为局域电子相关方法选用适当容差时。

`AHFB` 算法系统地向局部极小点收敛，以避免收敛到其他类型的驻点。计算分三个阶段：(i) 用 `NEWBOYS` 得到初始定域轨道。(ii) 用增广 Hessian 法进行极大化（有理函数优化）。根据轨道数选择直接对角化或 Davidson 对角化，以兼顾大小体系的计算效率。(iii) 如果优化失败，但增广 Hessian 的特征值结构正确，则启动 Newton-Raphson 极大化。

`AHFB` 中用户唯一可调的参数是容差 Tol。当特征值结构正确，且轨道梯度 $4 \left<i|\mathbf{r}|j\right> \left(  \left<j|\mathbf{r}|j\right> - \left<i|\mathbf{r}|i\right> \right)$ 的最大元素小于 Tol 时，即判定收敛。其他定域化方法则以相邻两次迭代间定域化泛函变化量之和为收敛判据。

Gerald Knizia 开发的内禀原子轨道与内禀键轨道（`IAOIBO`）定域化方法 {cite}`knizia2013` 包含以下步骤：(i) 将占据分子轨道投影到极小基组上，得到 IAO。ORCA 默认由原子收敛后的 SCF 分子轨道生成 IAO，原始方法则采用 MINI 或 STO-3G 基组。ORCA 默认设置所得的 IAO 电荷与原始方法非常接近。可通过 `IAOBasis` 关键词更改默认设置。(ii) 使用 PM 泛函进行定域化，由这些 IAO 得到 IBO。(iii) 将 IBO 反变换回原基组。

注意：程序在 IAOIBO 定域化前输出正则分子轨道的 IAO 部分电荷。务必纳入全部占据分子轨道，遗漏任一占据轨道都会使 IAO 电荷失去意义。

ORCA 对上述方法作了改进，用 FB 代替 PM 作为定域化泛函，由此得到 IAOBOYS 方法。对于大型体系，IAOBOYS 的计算效率高于标准 FB 方法。注意，目前基于 IAO 的定域化仅适用于占据分子轨道。

价层虚轨道（VVO）可按文献 {cite}`Derricotte2017LIVVO` 所述方法定域化。简而言之，对 IAO 与虚分子轨道之间的重叠矩阵作奇异值分解可得到 VVO。VVO 的数目等于 IAO 数目减去占据分子轨道数目。输入 `orca_loc` 时必须提供完整的虚轨道窗口！输出中会列出最终的 VVO 窗口。其余虚分子轨道不作修改，因此与 VVO 不正交。随后可以用 PM 或 IBO 判据对 VVO 进行定域化，相应关键词分别为 `PMVVO` 和 `LIVVO`。后者对应于文献 {cite}`Derricotte2017LIVVO` 中的定域内禀价层虚轨道。

在 ORCA 中可通过两种方式指定分子轨道定域化：(i) 在输入文件中用 `%loc` 块直接指定；(ii) 对预先计算的分子轨道运行 `orca_loc` 工具。

在输入文件的 `%loc` 块中指定定域化时，可设置以下选项：

```orca
%loc   
LocMet      PM            # Localization method e.g. PIPEK-MEZEY 
            FB            # FOSTER-BOYS
            IAOIBO        # IAOIBO 
            IAOBOYS       # IAOBOYS
            NEWBOYS       # FOSTER-BOYS
            AHFB          # Augmented Hessian Foster-Boys
            PMVVO         # PM-localized valence virtual orbitals
            LIVVO         # localized intrinsic valence virtual orbitals
LocMetVirt  0             # If given, used for the virtual space instead of LocMet;
                          # the same options are available
Tol         1e-6          # absolute convergence tolerance for the localization sum
                          # default value is 1e-6
                          # In the case of AHFB, however, this is the gradient
			  # threshold !
Random      0             # Always take the same seed for start for localization
                          # (For testing/debug purpose,optional)
            1             # Take a random seed for start of localization (default)
PopMethod   MULLIKEN      # Population method for the final analysis
            LOEWDIN       # of the localized orbitals (default: Mulliken) 
PrintLevel  2             # Amount of printing 
OrbSpread   false         # Whether to compute and print the localized orbital
                          # spread: sqrt(<i|(r-<i|r|i>)^2|i>)
MaxIter     64            # Max number of iterations 
T_Bond      0.85          # Thresh that classifies orbitals in bond-like at
                          # the printing 
T_Strong    0.95          # Thresh that classifies orbitals into strongly-localized
                          # at the printing 
OCC         true          # Localize the occupied space 
T_CORE      -99.9         # The Energy window for the first OCC MO to be localized
                          # (in a.u.)
                          # Here, we localize all occupied MOs including
			  # core orbitals.
VIRT        true          # Localize the virtual space 
IAOBasis    SCF_SV        # (default) Basis of MOs obtained from HF/SV calculations 
            STO_3G        # STO-3G
            MINI          # MINI
            ANO_SZ        # ANO-SZ
            ANO_RCC_MB    # ANO-RCC-MB
            MINAO_AUTO_PP # MINAO-AUTO-PP basis (presumes ECPs beyond Kr)
end
```

ORCA 通过迭代对分子轨道进行定域化。当定域化泛函值在 Tol 参数规定的容差内达到自洽时，迭代收敛。在 %loc 块中将 `OCC` 或 `VIRT` 设为 true，可分别对占据轨道或虚轨道子空间进行定域化。若 `OCC` 和 `VIRT` 均为 true，程序将依次对两个子空间分别进行定域化。虚轨道的定域化方法由 `LocMetVirt` 指定；若未指定，则采用 `LocMet` 的设置。定域轨道以标准 `.gbw` 格式保存，文件扩展名为 `.loc.gbw`。

注意：使用定域占据轨道可能改变总能量。对于 RHF 和 UHF，这通常不会造成问题。但对于 CASSCF，仅设置 OCC 标志并不充分，因为在整个占据轨道空间内任意旋转轨道时，CASSCF 能量并非保持不变。

从命令行调用 `orca_loc` 时，须提供单独的文本输入文件，其中列出全部所需参数。若不指定输入，`orca_loc` 会显示帮助信息，列出所有可用选项。通常需要在 `orca_loc` 输入中指定输入和输出 gbw 文件、轨道范围以及定域化方法。容易混淆的是算符参数 op 所在的行（alpha $=$ 0，beta $=$ 1）。对于 RHF、ROHF 和 CASSCF，该参数应设为零。`orca_loc` 的输入文件如下：

```orca
Myjob.gbw     # input orbitals 
Myjob.loc.gbw # output orbitals 
10            # orbital window: first orbital to be localized e.g. first active 
15            # orbital window: last orbital to be localized e.g. last active 
0             # localization method:
              # 1=PIPEK-MEZEY,2=FOSTER-BOYS,3=IAO-IBO,4=IAO-BOYS,5=NEW-BOYS,
	      # 6=AHFB,7=PMVVO,8=LIVVO
# The following parameters are optional
# However, if you want to change one of them, all preceding ones have to be
# set, too.
0             # operator: 0 for alpha, 1 for beta
128           # maximum number of iterations 
1e-6          # convergence tolerance of the localization functional value 
0.0           # relative convergence tolerance of the localization functional value              
0.95          # printing thresh to call an orbital strongly localized 
0.85          # printing thresh to call an orbital bond-like
2             # printlevel
1             # use Cholesky Decomposition (0=false, 1=true)
1             # randomize seed for localization (0=false, 1=true)
0             # IAO basis (0-5 in the order given above)
0             # Population analysis method (0=Mulliken, 1=Loewdin)
0             # Print orbital spread (0=false, 1=true)
```

若将此输入文件命名为 myloc.inp，运行 `orca_loc myloc.inp` 即生成包含定域轨道的 Myjob.loc.gbw。请确保 Myjob.gbw 与 myloc.inp 位于同一目录。

(sec:utilities.blockf)=
## orca_blockf

`orca_blockf` 工具可对 `.gbw` 文件中任意指定子空间内的轨道进行正则化。此处的正则化是指对 Fock 矩阵在指定轨道子空间内的矩阵块进行对角化。

在命令行中按如下方式运行 `orca_blockf`：

```orca
orca_blockf Fock.gbw Orbitals.gbw Output.gbw firstOrb lastOrb 
```

运行时需要两个 `.gbw` 文件。程序用第一个文件（上例中的 Fock.gbw）重建 Fock 矩阵，第二个文件（上例中的 Orbitals.gbw）提供待重新正则化的轨道。若未指定输出 `gbw` 文件名，程序会覆盖第二个参数指定的 `gbw` 文件。

该程序的进一步说明见 {ref}`sec:modelchemistries.mrci.soc.lzfs`。

(sec:utilities.plot)=
## orca_plot

`orca_plot` 可将 ORCA 计算得到的多种轨道和密度写入可直接绘图的文件（如 `.plt` 和 `.cube`），供外部二维和三维绘图软件使用。有两种调用方式：

1) 在 ORCA 输入文件中使用 `%plots` 块。这种方式可在计算过程中自动生成绘图数据（如 .plt 或 .cube 文件）。详见 {ref}`sec:utilities.plots`。

2) 计算结束后，使用已生成的 `.gbw` 文件交互运行，可用参数如下：

```orca
gbwfile     # name of gbw-file
-i          # interactive use of orca_plot
-m 256      # max. memory in MB (if needed)
```

如有需要，可用 -m 选项控制绘图作业的内存用量。例如，若 gbw 文件名为 my.gbw，可在终端中如下调用 `orca_plot`：

```orca
orca_plot my.gbw -i
```

程序将列出可用选项：

```orca
1 - Enter type of plot                          
2 - Enter no of orbital to plot
3 - Enter operator of orbital (0=alpha,1=beta)
4 - Enter number of grid intervals
5 - Select output file format
6 - Plot CIS/TD-DFT difference densities
7 - Plot CIS/TD-DFT transition densities
8 - Set AO(=1) vs MO(=0) to plot
9 - List all available densities
10 - Perform Density Algebraic Operations

11 - Generate the plot
12 - exit this program

```

下面通过上述菜单演示如何用 `orca_plot` 绘制不同类型的图。

(sec:utilities.plot.orbital_plots)=
### 绘制轨道图

以对吡啶分子进行单点能计算的 ORCA 输入文件为例：

(sec:utilities.plot.inpscfplot)=
```orca
! RHF def2-SVP 

*xyz 0 1
C        0.690940233      0.417992301     -1.170801378
C        0.690940233      1.616339301     -0.458357378
C        0.690940233      1.560238301      0.936438622
N        0.690940233      0.417992301      1.635468622
C        0.690940233     -0.724253699      0.936438622
C        0.690940233     -0.780354699     -0.458357378
H        0.690940233      0.417992301     -2.257043378
H        0.690940233      2.574997301     -0.967574378
H        0.690940233      2.478336301      1.521602622
H        0.690940233     -1.642351699      1.521602622
H        0.690940233     -1.739012699     -0.967574378
*       

```

要绘制最高占据分子轨道（HOMO），首先在 ORCA 输出文件的 `ORBITAL ENERGIES` 部分确定其轨道编号（此例为 20）：

 ```orca
----------------
ORBITAL ENERGIES
----------------

  NO   OCC          E(Eh)            E(eV) 
   0   2.0000     -15.563726      -423.5105 
 ...
 Occupied Orbitals Manifold
 ...
  20   2.0000      -0.349834        -9.5195 
 ...
 Unoccupied Orbitals Manifold
 ...
  21   0.0000       0.111722         3.0401 
 ...

```

接着，为选项 `2`、`3`、`4`、`5` 和 `8` 指定相应设置：

```orca

Enter a number: 2       
Enter MO: 20

Enter a number: 3
Enter OP: 0

Enter a number: 4
Enter NGRID: 80

Enter a number: 5
File-Format is presently: 7 
(7 -  3D   Gaussian cube)

Enter a number: 8
Enter 0(MO) or 1(AO): 0

```

选择 `11` 生成轨道图。如果不再需要绘制其他图，选择 `12` 退出 `orca_plot`。也可以在同一次运行中依次绘制多幅图。

```orca
11 - Generate the plot
Enter a number: 11 =>

PlotType       ... MO-PLOT
MO/Operator    ... 20 0
Output file    ... pyridine_scf.mo20a.cube
Format         ... Grid3d/Cube
Resolution     ... 80 80 80

Calling PlotGrid3d with ATOM-A,B=0,0
Entering PlotGrid3d with Plottype =1
                 *** PLOTTING FINISHED ***
Output file: pyridine_scf.mo20a.cube

```

此操作生成一个 `.cube` 文件，可用可视化程序显示 HOMO。将该 cube 文件读入 [ChimeraX](https://www.cgl.ucsf.edu/chimerax/) 所得的 HOMO 见 {numref}`fig:Pyridine_HOMO`。

(fig:Pyridine_HOMO)=
```{figure} ../../images/orca_plot_pyridine_HOMO.*

吡啶的最高占据分子轨道（HOMO）
```

(sec:utilities.plot.list_densities)=
### 列出可绘制的密度
如需绘制密度图，可用选项 `1` 和 `9` 列出可用密度。

例如，对于上面的吡啶算例，选项 `1` 将列出计算中得到的下列可用密度。
                
    
```orca
Enter a number: 1
-----------------------------------------------------------------------
Reading Over   2 Saved Densities                                    ...
-----------------------------------------------------------------------
-----------------------------------------------------------------------
Plot-Type is presently: 1
-----------------------------------------------------------------------
Searching for Ground State Electron or Spin Densities:              ...
-----------------------------------------------------------------------
     1 -   molecular orbitals                  
     2 -   (scf) electron density               ......  (scfp    )  => AVAILABLE
     3 -   (scf) spin density                   ......  (scfr    )  - NOT AVAILABLE
     4 -   natural orbitals                    
     5 -   corresponding orbitals              
     6 -   atomic orbitals                     
     7 -   mdci electron density                ......  (mdcip   )  - NOT AVAILABLE
     8 -   mdci spin density                    ......  (mdcir   )  - NOT AVAILABLE
     9 -   OO-RI-MP2 density                    ......  (pmp2re  )  - NOT AVAILABLE
    10 -   OO-RI-MP2 spin density               ......  (pmp2ur  )  - NOT AVAILABLE
    11 -   MP2 relaxed density                  ......  (pmp2re  )  - NOT AVAILABLE
    12 -   MP2 unrelaxed density                ......  (pmp2ur  )  - NOT AVAILABLE
    13 -   MP2 relaxed spin density             ......  (rmp2re  )  - NOT AVAILABLE
    14 -   MP2 unrelaxed spin density           ......  (rmp2ur  )  - NOT AVAILABLE
    15 -   LED dispersion interaction density   ......  (ded21   )  - NOT AVAILABLE
    16 -   Atom pair density                   
    17 -   Shielding Tensors                   
    18 -   Polarisability Tensor               
    19 -   AutoCI relaxed density               ......  (autocipr)  - NOT AVAILABLE
    20 -   AutoCI unrelaxed density             ......  (autocipu)  - NOT AVAILABLE
    21 -   AutoCI relaxed spin density          ......  (autocirr)  - NOT AVAILABLE
    22 -   AutoCI unrelaxed spin density        ......  (autociru)  - NOT AVAILABLE

```

本例中只有 SCF 电子密度（选项 `2`）可用，可以通过 `orca_plot` 处理该密度，为可视化软件准备输入文件。选择此项以生成所需的 `scfp` 文件：

```orca
Enter Type: 2
The default name of the density would be: pyridine_scf.scfp
Is this the one you want (y/n)?
```

随后，在选项 `9` 列出的可用密度文件中即可看到新生成的文件。

```orca
---------------------
List of density names
---------------------

Index:                                                   Name of Density
------------------------------------------------------------------------
    0:                                                 pyridine_scf.scfp
```

按照前面生成 HOMO 的 cube 文件时所用的步骤，也可生成显示吡啶 SCF 电子密度所需的文件（cube、plt 等）。选择 `11` 后，终端将输出：

```orca
PlotType       ... DENSITY-PLOT
ElDens File    ... pyridine_scf.scfp
Output file    ... MyElDens
Format         ... Grid3d/Cube
Resolution     ... 80 80 80

Calling PlotGrid3d with ATOM-A,B=0,0
Entering PlotGrid3d with Plottype =2
                 *** PLOTTING FINISHED ***
 Output file: pyridine_scf.eldens.cube
```

将生成的 cube 文件读入 [ChimeraX](https://www.cgl.ucsf.edu/chimerax/)，得到的 SCF 电子密度图见 {numref}`fig:Pyridine_ElDens`。

(fig:Pyridine_ElDens)=
```{figure} ../../images/orca_plot_pyridine_ElDens.*

吡啶的 SCF 电子密度
```

(sec:utilities.plot.algebraic_operations)=
### 进行代数运算

从 ORCA 6 起，可对计算所得密度进行简单的代数运算。菜单选项 `10` 列出了当前支持的运算：

```orca
Enter a number: 10
-----------------------------------------------------------------------
Available Algebraic Operations:
-----------------------------------------------------------------------
       1 - Pair Densities Addition
       2 - Pair Densities Subtraction
       3 - Pair Densities Multiplication
       4 - Pair Densities Division
       5 - Density Normalization
       6 - Make Natural Orbitals
       7 - Make Natural Transition Orbitals
       8 - Make Natural Difference Orbitals
       9 - Leave Section - Return to Main Menu
```

要进行这些运算，所需的态密度或跃迁密度必须已存入 `.densities` 文件。可在输入中使用 `!KeepDens` 或 `!KeepTransDensity` 关键词，将相应密度写入磁盘。

注意：保存数百乃至数千个这样的密度时应留意磁盘容量，它们可能占用数百 GB 的空间。

在吡啶的 SCF 计算之外，现在用以下输入进行常规（正则轨道）CCSD 计算：

```orca
! CCSD def2-SVP KeepDens

*xyz 0 1
C        0.690940233      0.417992301     -1.170801378
C        0.690940233      1.616339301     -0.458357378
C        0.690940233      1.560238301      0.936438622
N        0.690940233      0.417992301      1.635468622
C        0.690940233     -0.724253699      0.936438622
C        0.690940233     -0.780354699     -0.458357378
H        0.690940233      0.417992301     -2.257043378
H        0.690940233      2.574997301     -0.967574378
H        0.690940233      2.478336301      1.521602622
H        0.690940233     -1.642351699      1.521602622
H        0.690940233     -1.739012699     -0.967574378
*       

```

此时，`orca_plot` 菜单的选项 `1` 将同时列出 scf 和 mdci 电子密度。

```orca
-----------------------------------------------------------------------
Plot-Type is presently: 1
-----------------------------------------------------------------------
Searching for Ground State Electron or Spin Densities:              ...
-----------------------------------------------------------------------
     1 -   molecular orbitals                          
     2 -   (scf) electron density        ......  (scfp    )  => AVAILABLE
     3 -   (scf) spin density            ......  (scfr    )  - NOT AVAILABLE
     4 -   natural orbitals             
     5 -   corresponding orbitals       
     6 -   atomic orbitals              
     7 -   mdci electron density         ......  (mdcip   )  => AVAILABLE

```

将 CCSD 和 HF 电子密度相减，即可求得电子相关引起的密度变化。为此，选择 `Available Algebraic Operations` 菜单中的选项 `2`（Pair Densities Subtraction，即两个密度相减）：

```orca
---------------------
List of density names
---------------------

Index:                                                   Name of Density
------------------------------------------------------------------------
    0:                                                pyridine_ccsd.scfp
    1:                                              pyridine_ccsd.P0.tmp
    2:                                               pyridine_ccsd.mdcip


-----------------------------------------------------------------------
Performing Algebraic Operations Over Densities: => SUBTRACTION
-----------------------------------------------------------------------
Number of Densities to be Processed from the List =>   2:
-----------------------------------------------------------------------
Enter FileName for Density[  0]: pyridine_ccsd.scfp
Provide a Scale Factor for Density[  0] (Default => 1.00): 1
Enter FileName for Density[  1]: pyridine_ccsd.mdcip
Provide a Scale Factor for Density[  1] (Default => 1.00): 1
-----------------------------------------------------------------------
INTERPRETTING EQUATION:
-----------------------------------------------------------------------
1/sqrt(N) * [(1.00) * {pyridine_ccsd.scfp} - (1.00) * {pyridine_ccsd.mdcip}]
-----------------------------------------------------------------------

PlotType       ... DENSITY-PLOT
ElDens File    ... pyridine_ccsd.scfp_minus_pyridine_ccsd.mdcip
Output file    ... pyridine_ccsd.scfp_minus_pyridine_ccsd.mdcip.cube
Format         ... Grid3d/Cube
Resolution     ... 80 80 80

```

生成的 `pyridine_ccsd.scfp_minus_pyridine_ccsd.mdcip.cube` 文件可直接用 [ChimeraX](https://www.cgl.ucsf.edu/chimerax/) 等软件显示（见 {numref}`fig:Pyridine_ElDens_CCSD_minus_HF`）。

(fig:Pyridine_ElDens_CCSD_minus_HF)=
```{figure} ../../images/orca_plot_pyridine_ElDens_CCSD_minus_HF.*

吡啶的 CCSD 与 HF 电子密度之差（CCSD−HF）
```

注意：生成的密度保存在密度容器中，可进一步处理或保存以备后用。此时选择 `9`，即可在可用密度中看到该差分密度。

```orca
---------------------
List of density names
---------------------

Index:                                                   Name of Density
------------------------------------------------------------------------
    0:                                                pyridine_ccsd.scfp
    1:                                              pyridine_ccsd.P0.tmp
    2:                                               pyridine_ccsd.mdcip
    3:                      pyridine_ccsd.scfp_minus_pyridine_ccsd.mdcip

```

(sec:utilities.plot.natural_transition_difference_orbitals)=
### 绘制自然跃迁轨道（NTO）和自然差分轨道（NDO）

无论采用何种理论水平，`orca_plot` 都可利用已有的态密度或跃迁密度生成自然跃迁轨道（NTO）和自然差分轨道（NDO）。相应功能位于 `Available Algebraic Operations` 菜单中：

- 选项 `6`：由态密度生成自然轨道（NO）。
- 选项 `7`：由跃迁密度生成自然跃迁轨道（NTO）。
- 选项 `8`：由一对态密度生成自然差分轨道（NDO）。

这些操作既适用于非相对论态密度和跃迁密度，也适用于相对论态密度和跃迁密度。

下面以吡啶分子的态平均 CASSCF(7,8) 计算为例。为进行这项分析，须在输入行中加入 `!KeepTransDensity` 关键词，将相应密度保存到磁盘。对应的 ORCA 输入如下：

```orca
! def2-SVP KeepTransDensity 
  
%casscf
 nel 8
 norb 7
 mult 1
 nroots 10
end


*xyz 0 1
C        0.690940233      0.417992301     -1.170801378
C        0.690940233      1.616339301     -0.458357378
C        0.690940233      1.560238301      0.936438622
N        0.690940233      0.417992301      1.635468622
C        0.690940233     -0.724253699      0.936438622
C        0.690940233     -0.780354699     -0.458357378
H        0.690940233      0.417992301     -2.257043378
H        0.690940233      2.574997301     -0.967574378
H        0.690940233      2.478336301      1.521602622
H        0.690940233     -1.642351699      1.521602622
H        0.690940233     -1.739012699     -0.967574378
*

```

运行该计算后，除 CASSCF 电子密度外，还可获得所有相关的 CASSCF 态密度和跃迁密度。在 `orca_plot` 主菜单中选择 `1` 即可查看：

```orca
-----------------------------------------------------------------------
Plot-Type is presently: 1
-----------------------------------------------------------------------
Searching for Ground State Electron or Spin Densities:              ...
-----------------------------------------------------------------------
   1 -   molecular orbitals                     
   2 -   (scf) electron density                  ......  (scfp          )  => AVAILABLE
   3 -   (scf) spin density                      ......  (scfr          )  - NOT AVAILABLE
   ...
-----------------------------------------------------------------------
Searching for State or Transition State AO Electron Densities:      ...
-----------------------------------------------------------------------
  23 -   CIS unrelaxed transition AO density     ......  (Tdens-CIS     )  - NOT AVAILABLE
  24 -   ROCIS unrelaxed transition AO density   ......  (Tdens-ROCIS   )  - NOT AVAILABLE
  25 -   CAS unrelaxed transition AO density     ......  (Tdens-CAS     )  => AVAILABLE
  ...
-----------------------------------------------------------------------
Searching for State or Transition State MO Electron Densities:      ...
-----------------------------------------------------------------------
  29 -   CIS unrelaxed transition MO density     ......  (Tdens-CISMO   )  - NOT AVAILABLE
  30 -   ROCIS unrelaxed transition MO density   ......  (Tdens-ROCISMO )  - NOT AVAILABLE
  31 -   CAS unrelaxed transition MO density     ......  (Tdens-CASMO   )  => AVAILABLE
  ...

```

现在可以生成对计算所得态 1 贡献最大的 NTO 和 NDO。

```orca
ROOT   1:  E=    -246.3609192216 Eh  5.176 eV  41749.8 cm**-1
      0.82391 [   346]: 2212100
      0.06447 [   295]: 2112200

```

在 `Available Algebraic Operations` 菜单中选择 `7 =>NTOs`，即可按如下方式找到用于生成 NTO 的 AO 基跃迁密度 ${D}_{01}$ 文件：

```orca
-----------------------------------------------------------------------
Performing Algebraic Operations Over Densities: => MAKE_NTOS
-----------------------------------------------------------------------
Enter FileName for Density[  0]: Tdens-CAS-0-0-0-1
Provide a Scale Factor for Density[  0] (Default => 1.00): 1
-----------------------------------------------------------------------
NATURAL TRANSITION ORBITALS GENERATION:
-----------------------------------------------------------------------
Warning: The one-electron matrix doesn't exist - is recalculated (SHARK)
Calculating the overlap matrix            ... done!

------------------------------------------------
NATURAL TRANSITION ORBITALS FOR STATE     1 1A  
------------------------------------------------

STATE    1 1A  :  E=   0.190226 au      5.176 eV    41749.8 cm**-1

Threshold for printing occupation numbers 1.0000e-04

     0  : n=  1.28519446
     1  : n=  0.03997952
     2  : n=  0.01505089
     3  : n=  0.00336119

=> Natural Transition Orbitals (donor   ) were saved in Tdens-CAS-0-0-0-1.1-1A_nto-donor.gbw
=> Natural Transition Orbitals (acceptor) were saved in Tdens-CAS-0-0-0-1.1-1A_nto-acceptor.gbw
-----------------------------------------------------------------------
Provide a Number of NTOs to plot (Default => 1): 1
-----------------------------------------------------------------------
-----------------------------------------------------------------------
Reading Donor NTO-file   : Tdens-CAS-0-0-0-1.1-1A_nto-donor.gbw
-----------------------------------------------------------------------
Generating cube file for Donor NTO[0]:=> Tdens-CAS-0-0-0-1.1-1A_nto-donor.gbw.0.cube
-----------------------------------------------------------------------
Reading Acceptor NTO-file   : Tdens-CAS-0-0-0-1.1-1A_nto-acceptor.gbw
-----------------------------------------------------------------------
Generating cube file for Acceptor NTO[0]:=> Tdens-CAS-0-0-0-1.1-1A_nto-acceptor.gbw.0.cube
Current-settings:

PlotType       ... MO-PLOT
MO/Operator    ... 0 0
Output file    ... Tdens-CAS-0-0-0-1.1-1A_nto-acceptor.gbw.0.cube
Format         ... Grid3d/Cube
Resolution     ... 80 80 80

```

在 `Available Algebraic Operations` 菜单中选择 `8 =>NDOs`，即可按如下方式得到用于生成 NDO 的 AO 基态密度差 $D_{00}-D_{11}$ 文件：

```orca
-----------------------------------------------------------------------
Performing Algebraic Operations Over Densities: => MAKE_NDOS
-----------------------------------------------------------------------
Enter FileName for Density[  0]: Tdens-CAS-0-0-0-0
Provide a Scale Factor for Density[  0] (Default => 1.00): 1
Enter FileName for Density[  1]: Tdens-CAS-0-0-1-1
Provide a Scale Factor for Density[  1] (Default => 1.00): 1
-----------------------------------------------------------------------
NATURAL DIFFERENCE ORBITALS GENERATION:
-----------------------------------------------------------------------
Warning: The one-electron matrix doesn't exist - is recalculated (SHARK)
Calculating the overlap matrix            ... done!

------------------------------------------------
NATURAL DIFFERENCE ORBITALS FOR STATE     1 1A  
------------------------------------------------

STATE    1 1A  :  E=   0.190226 au      5.176 eV    41749.8 cm**-1

Threshold for printing occupation numbers 1.0000e-04

     0  : n=  0.49881235
     1  : n=  0.08492368
     2  : n=  0.06708141
     3  : n=  0.01254920
     4  : n=  0.00667407
     5  : n=  0.00006162

=> Natural Difference Orbitals (donor   ) were saved in Tdens-CAS-0-0-0-0-Tdens-CAS-0-0-1-1.1-1A_ndo-donor.gbw
=> Natural Difference Orbitals (acceptor) were saved in Tdens-CAS-0-0-0-0-Tdens-CAS-0-0-1-1.1-1A_ndo-acceptor.gbw
-----------------------------------------------------------------------
Provide a Number of NDOs to plot (Default => 1): 1
-----------------------------------------------------------------------
-----------------------------------------------------------------------
Reading Donor NDO-file   : Tdens-CAS-0-0-0-0-Tdens-CAS-0-0-1-1.1-1A_ndo-donor.gbw
-----------------------------------------------------------------------
Generating cube file for Donor NDO[0]:=> Tdens-CAS-0-0-0-0-Tdens-CAS-0-0-1-1.1-1A_ndo-donor.gbw.0.cube
-----------------------------------------------------------------------
Reading Acceptor NDO-file   : Tdens-CAS-0-0-0-0-Tdens-CAS-0-0-1-1.1-1A_ndo-acceptor.gbw
-----------------------------------------------------------------------
Generating cube file for Acceptor NDO[0]:=> Tdens-CAS-0-0-0-0-Tdens-CAS-0-0-1-1.1-1A_ndo-acceptor.gbw.0.cube
Current-settings:

PlotType       ... MO-PLOT
MO/Operator    ... 0 0
Output file    ... Tdens-CAS-0-0-0-0-Tdens-CAS-0-0-1-1.1-1A_ndo-acceptor.gbw.0.cube
Format         ... Grid3d/Cube
Resolution     ... 80 80 80

```

利用生成的 cube 文件，可显示相应的 NTO 和 NDO 给体–受体轨道对，见 {numref}`fig:Pyridine_s1_casscf_nto_ndo`。

(fig:Pyridine_s1_casscf_nto_ndo)=
```{figure} ../../images/orca_plot_pyridine_pyridine_s1_casscf_nto_ndo.*

吡啶态 1 的 SA-CASSCF(8,7) NTO/NDO 给体–受体轨道对
```

始终处理 AO 基下的密度既方便又更准确。尤其要注意，不能对 MO 基下的约化密度进行这种处理，从原理上说这种处理也不正确。

(sec:utilities.plot.relativistic_nto_ndo)=
#### 由相对论态密度和跃迁密度生成 NTO 和 NDO

NTO/NDO 分析也适用于在准简并微扰理论（QDPT）框架下得到的自旋–轨道耦合电子态。这些态可表示为非相对论或标量相对论参考态的线性组合：

$$
|\widetilde{\Psi}_P\rangle = \sum_I c_I^P |\Psi_I\rangle,
$$

其中，指标 $I$ 遍历参考态的各个自旋分量。两个 SOC 态 $P$ 和 $Q$ 之间的无自旋相对论单粒子跃迁密度为

$$
d_{pq}^{PQ} =
\langle \widetilde{\Psi}_P | \hat{E}_{qp} | \widetilde{\Psi}_Q \rangle
= \sum_{I,J} (c_I^P)^* c_J^Q D_{pq}^{IJ},
$$

其中

$$
\hat{E}_{qp} = a_{q\alpha}^{\dagger}a_{p\alpha}
             + a_{q\beta}^{\dagger}a_{p\beta},
$$

且

$$
D_{pq}^{IJ} = \langle \Psi_I | \hat{E}_{qp} | \Psi_J \rangle.
$$

特别地，$d^{PP}$ 和 $d^{QQ}$ 分别表示相应的态密度。由于 QDPT 本征向量通常为复数，由此得到的态密度和跃迁密度也可能为复数。

将实部最大化有助于显示和解释复值相对论 NTO 和 NDO 的化学意义，而对复密度矩阵进行精确分解则可保留完整的自旋–轨道耦合电子信息。

下述矩阵分解均在正交归一的轨道表象中进行。处理 AO 基密度时，须计入基函数的重叠度量。

**相对论自然跃迁轨道（NTO）**

对于复跃迁密度 $d = R + iI$，可以选择两个 SOC 态的相对相位，使跃迁密度的实部最大化。相位旋转给出

$$
d_\varphi = e^{-i\varphi}d,
$$

其实部为

$$
\operatorname{Re}(d_\varphi) = R\cos\varphi + I\sin\varphi.
$$

通过最大化实部的 Frobenius 范数，可解析求得最优相位 $\varphi_{\mathrm{opt}}$：

$$
\varphi_{\mathrm{opt}} = \frac{1}{2}\operatorname{atan2}
\left(
2\langle R,I\rangle_F,\;
\|R\|_F^2-\|I\|_F^2
\right),
$$

其中

$$
\langle R,I\rangle_F = \operatorname{Tr}(R^{\mathrm T}I).
$$

随后，对相位优化后跃迁密度的实部作实奇异值分解（SVD）：

$$
\operatorname{Re}(d_{\varphi_{\mathrm{opt}}}^{PQ})
= U\Sigma V^{\mathrm T}.
$$

$U$ 和 $V$ 的列向量分别定义给体 NTO 和受体 NTO，相应轨道对的权重为奇异值的平方 $\sigma_k^2$。

这样得到的实值 NTO 保留了 SOC 引起的参考态混合信息，并可存入 `.gbw` 文件以供可视化。

取实部是为便于可视化而作的近似。完整复跃迁密度的奇异值在相位旋转下保持不变，但取实部后所得的奇异值未必与之相同。一般而言，即使优化了相位，仍有残余虚部。

**相对论自然差分轨道（NDO）**

NDO 分析首先构造两个相对论态密度之差：

$$
\Delta P = d^{PP} - d^{QQ},
$$

其中 $P$ 和 $Q$ 分别表示 SOC 终态和初态。

与跃迁密度不同，态密度和差分密度均为厄米矩阵，在相应 SOC 态的整体相位旋转下保持不变。因此无须对差分密度进行整体相位优化。

在实空间轨道基中，差分密度的实对称部分描述标量电荷密度的重新分布。因此，对这一部分作对角化即可得到实值 NDO：

$$
\operatorname{Re}(\Delta P) = W\Lambda W^{\mathrm T}.
$$

$W$ 的列向量表示 NDO，对应的本征值 $\lambda_i$ 表征电子密度的重新分布：

- $\lambda_i > 0$：电子附着（受体 NDO）。
- $\lambda_i < 0$：电子脱离（给体 NDO）。
- $\lambda_i \approx 0$：轨道占据数的变化可忽略。

颠倒相减顺序，给体和受体的归属也随之互换。

与相对论 NTO 一样，取实部可得到便于存入 `.gbw` 文件和绘图的实值轨道。对差分密度取实部后所得的本征值，未必与完整复厄米差分密度的本征值相同。

**相对论 NTO 和 NDO 的生成与可视化**

只要密度容器中已有相应的 QDPT 态密度和跃迁密度（AO 基），即可在 `orca_plot` 中使用与非相对论情形相同的代数运算。

```orca
orca_plot jobname.gbw -i
```

在主菜单中选择 `9` 以列出可用密度。根据电子结构方法和 QDPT 处理方式，密度标签可能包含以下名称：

- `Tdens-CASQDSOC`
- `Tdens-CASPTQDSOC`
- `Tdens-ROCISQDSOC`
- `Tdens-LFTQDSOC`

应从本次计算的密度容器中选取实际的密度名称。尤其要注意，索引应取目标 SOC 态的编号，而非原始无自旋根的编号。

在 `orca_plot` 主菜单中选择 `10`，进入可用代数运算菜单：

```orca
-----------------------------------------------------------------------
Available Algebraic Operations:
-----------------------------------------------------------------------
       1 - Pair Densities Addition
       2 - Pair Densities Subtraction
       3 - Pair Densities Multiplication
       4 - Pair Densities Division
       5 - Density Normalization
       6 - Make Natural Orbitals - Not Available
       7 - Make Natural Transition Orbitals
       8 - Make Natural Difference Orbitals
       9 - Leave Section - Return to Main Menu
```

要生成相对论 NTO，选择 `7`，并提供目标 SOC 态对之间的 AO 基跃迁密度。程序将优化复跃迁密度的相位，取其实部，再进行实奇异值分解。

要生成相对论 NDO，选择 `8`，并提供同一次 QDPT 处理得到的两个相应的 AO 基态密度。程序构造差分密度，并将其实对称部分对角化。

与非相对论情形一样，所得给体和受体 NTO、NDO 均存入 `.gbw` 文件，随后可用 `orca_plot` 生成 cube 文件以供绘图。

因此，从相对论密度生成 NTO 和 NDO 可沿用非相对论情形的工作流程，用以从化学角度解释自旋–轨道耦合态之间的电子跃迁和电子密度重分布。

注意：处理完整的 AO 基态密度和跃迁密度既方便又更准确。这项分析不适用于 MO 基下的约化密度，使用这种密度在原理上也是不正确的。这一点对非相对论和相对论情形均适用。


(sec:utilities.plot.ESP)=
### 绘制静电势图

从 ORCA 6.1 起，`orca_plot` 可根据密度容器中任意可用的态密度生成静电势（ESP）。

完成电子结构计算后（例如使用前述[输入文件](sec:utilities.plot.inpscfplot)），在 `orca_plot` 中执行以下步骤：

首先选择 `1 - Enter type of plot`，然后选择 `43 - Electrostatic potential`。

```orca
    41 -   ROCIS QDPT unrelaxed transition AO density ......  (Tdens-ROCISQDSOC )  - NOT AVAILABLE
    42 -   LFT QDPT unrelaxed transition AO density   ......  (Tdens-LFTQDSOC   )  - NOT AVAILABLE
-----------------------------------------------------------------------
    43 -   Electrostatic Potential   
```

程序将提示输入态密度的名称，以指定用哪个态密度计算静电势。

```orca
Enter Type: 43

---------------------
List of density names
---------------------

Index:                                                   Name of Density
------------------------------------------------------------------------
    0:                                                 pyridine_scf.scfp


Enter Name for an STATE Density: pyridine_scf.scfp
```

最后选择 `11 - Generate the plot`，计算静电势并生成文件 `pyridine_scf.scfp.esp.cube`。

所得 `.cube` 文件包含静电势数据。可以直接显示静电势，也可以在兼容的图形界面工具中按静电势为密度图着色。


(fig:Pyridine_ElDensESP)=
```{figure} ../../images/orca_plot_pyridine_ElDens_ESPcolour.*

按静电势着色的吡啶 SCF 电子密度
```

(sec:utilities.plot.tips)=
### 密度绘图的其他提示

1) 除了使用菜单选项 `9`，也可直接读取 `.densities` 文件中所有密度的列表，查看计算目录中有哪些可用密度：

```orca
orca_plot mymol.densities
```

2) 对于计算量较大的绘图任务，也可并行运行 `orca_plot`：

```orca
mpirun -np 4 /orca_path/orca_plot_mpi MyGBWFile.gbw -i MyGBWFile
```

3) 对于 CIS 或 TD-DFT 计算，可用 `orca_plot` 直接从 .cis 计算数据生成基态和激发态之间的差分密度。程序为此提供了一个额外的交互菜单项，其用法应该很直观。从 ORCA 6 起，还可通过 `Algebraic Operations` 工具菜单直接对生成的态密度和跃迁密度执行这些运算。

3) 对于 CIS 或 TD-DFT 计算，也可用 `orca_plot` 从 `.cis` 文件生成基态与激发态之间的差分密度。这项功能通过一个额外的交互菜单选项实现，用法应该很直观。从 ORCA 6 起，也可通过 `Algebraic Operations` 菜单直接处理生成的态密度和跃迁密度，得到这些差分密度。

(sec:utilities.plot.inputfile)=
### 通过输入文件运行 orca_plot

除了使用交互菜单，还可通过输入文件指定所需图形并运行 `orca_plot`。此时应按如下方式调用程序：

```orca
orca_plot my_gbw_name.gbw my_inputfile_name.inp
```

`orca_plot` 输入文件的语法结构固定。下例是一个有效的输入文件，用于绘制第一个 α 分子轨道：

```orca
1                 # plot type (1=MO)
7                 # plot format (7=Gaussian cube)
0 0               # orbital (n. 0) operator (n. 0=alpha)
0                 # to which state does density belong
-                 # input file
testorcaplot.cube # output file
10                # number of contours
0                 # contour mode linear or not
0                 # draw a molecular skeleton?
0                 # draw atoms as spheres?
0                 # use color?
100 100 100       # dim1, dim2, dim3: resolution in each dimension
-10.0 10.0        # minX, maxX: grid extents in Bohr
-10.0 10.0        # minY, maxY: grid extents in Bohr
-10.0 10.0        # minZ, maxZ: grid extents in Bohr
0 1 2             # at1, at2, at3: orientation defining atoms
1.0 0.0 0.0       # v1: orientation defining vectors
0.0 1.0 0.0       # v2: orientation defining vectors
0.0 0.0 1.0       # v3: orientation defining vectors
```

这种方式的一个优点是可自由调整体数据的立方网格范围（通过 `minX`、`maxX` 等参数）。可选绘图类型和格式与交互模式相同。等值线图和体数据绘图的更多选项见 {ref}`sec:utilities.plots` 中对 `%plots` 块的说明。

(sec:utilities.2mkl)=
## orca_2mkl：生成旧版 Molekel 和 Molden 的输入文件

`orca_2mkl` 将 `.gbw` 文件转换为 ASCII 格式的 `.mkl` 文件。除 ORCA 专用的内部标志外，`.mkl` 文件包含的信息与 `.gbw` 文件基本相同。ASCII 格式适用于外部程序，例如可由 Molekel 读入以显示分子轨道，也可由自定义后处理脚本读取。因此，`.mkl` 文件为开发第三方工具接口提供了方便的起点。`orca_2mkl` 的调用方式如下：

```orca
orca_2mkl BaseName 
      (will produce BaseName.mkl from BaseName.gbw)
orca_2mkl BaseName -molden
      (writes a file in molden format)
orca_2mkl BaseName -mkl
      (writes a file in MKL format)
```

任何与 gbw 同格式的轨道文件（例如包含 QRO、UNO、UCO 等轨道的文件）均可使用 `orca_2mkl` 转换为 mkl 和 Molden 格式：

```orca
orca_2mkl gbw_type_file.extension mkl_file.extension -mkl -anyorbs 
# or
orca_2mkl gbw_type_file.extension molden_file.extension -molden -anyorbs
```

`orca_2mkl` 也支持反向转换，即由 `.mkl` 文件生成 `.gbw` 类型的文件：

```orca
orca_2mkl BaseName -gbw
      (will produce BaseName.gbw out of BaseName.mkl)
```

利用这一功能可将外部来源的分子轨道导入 ORCA。尽管该功能用得较少，适用范围也有限，这里仍予介绍，供有兴趣的用户尝试。ORCA 手册配套的 CASSCF 教程给出了一个示例。

一些第三方工具可在其他量子化学程序的波函数文件与 MKL 格式之间双向转换，例如 MOKIT（https://gitlab.com/jxzou/mokit）。与 `orca_2mkl` 配合使用，即可方便地在其他程序中使用 ORCA 生成的分子轨道，也可以反向操作。例如，可先用 ORCA 的 TRAH 方法使难以收敛的 SCF 计算达到收敛，再把轨道交给没有 TRAH 收敛算法的程序。也可以从其他程序读入难处理体系的轨道，用 ORCA 中该程序不支持的泛函或方法计算高水平单点能，从而无须从 PModel 初猜开始收敛波函数。MOKIT 还可将 MKL 格式转换为 PySCF 格式，以便在 Python 环境中处理 ORCA 分子轨道。

(sec:utilities.2aim)=
## orca_2aim

该工具读取 `.gbw` 文件，生成 `.wfn` 和 `.wfx` 文件，供其他程序进行电子密度拓扑分析。开壳层和闭壳层波函数均适用。可在 ORCA 输入文件的简单输入行中加入 `! AIM` 来调用，也可在终端中执行：

```orca
orca_2aim BaseName 
      (will produce BaseName.wfn and BaseName.wfx from BaseName.gbw)
```

(sec:utilities.vpot)=
## orca_vpot

`orca_vpot` 计算用户指定的一组点处的静电势。可通过输入文件或交互模式运行，需要四个参数：

```orca
orca_vpot  MyJob.gbw  MyJob.scfp  MyJob.vpot.xyz  MyJob.vpot.out
```

*第一项*：包含正确几何结构和基组的 `gbw` 文件。

*第二项*：该基组下所需的密度矩阵（可使用 `KeepDens` 关键词保留）。

*第三项*：以原子单位（AU）给出目标点坐标的 ASCII 文件，例如：

```
6                 (number_of_points)
  5.0 0.0  0.0    (XYZ coordinates)
 -5.0 0.0  0.0
  0.0 5.0  0.0
  0.0-5.0  0.0
  0.0 0.0  5.0
  0.0 0.0 -5.0
```

*第四项*：用于保存计算所得静电势的目标文件，例如：

```
6                 (number of points)
 VX1  VY1  VZ1    (potential for first point)
 VX2  VY2  VZ2    (potential for second point)
  etc.
```

可以直接读取该文件，按需使用其中的静电势。

可按如下方式并行调用 `orca_vpot`：

```
mpirun -np 4 /full_path/orca_vpot_mpi MyJob.gbw MyJob.scfp MyJob.pot.xyz MyJob.pot.out
```

可用以下命令检查 MyJob.densities 中有哪些可用密度：

```
orca_vpot  MyJob.densities
```

如果 `.gbw` 和 `.densities` 文件的基本名不同，必须将 `.densities` 文件的基本名作为第五个参数传入：

```
orca_vpot  MyJob.gbw  OtherJob.scfp  MyJob.pot.xyz  MyJob.pot.out  OtherJob
```

不带参数运行 `orca_vpot` 会显示帮助信息。

(sec:utilities.euler)=
## orca_euler

`orca_euler` 计算超精细耦合（HFC）或核四极耦合（NQC）张量相对于参考张量（通常为 g 张量或 D 张量）的取向。如果在同一次 ORCA 计算中既求得 HFC 或 NQC 张量，又求得 g 或 D 张量，作业结束时即会自动调用 `orca_euler`。只要有先前 NQC/HFC 和 D 或 g 张量计算生成的 .property.txt 文件，也可独立运行该程序。

张量之间的相对取向用 3×3 旋转矩阵 R 表示，由三个欧拉角 $\alpha$、$\beta$ 和 $\gamma$ 参数化。依次绕不同的轴旋转三次，使张量 A 与张量 B 对齐，即可确定 A 相对于 B 的取向。常用的 z-y-z 约定如下：

-   **将 A$_{xyz}$ 绕自身的 $z$ 轴逆时针旋转 $\alpha$，得到 A$_{x'y'z'}$。**

-   **将 A$_{x'y'z'}$ 绕自身的 $y'$ 轴逆时针旋转 $\beta$，得到 A$_{x''y''z''}$。**

-   **将 A$_{x''y''z''}$ 绕自身的 $z''$ 轴逆时针旋转 $\gamma$，使其与 B 对齐。**

`orca_euler` 的选项如下：

```orca
orca_euler prop-file options

  file    = basename of an ORCA .property.txt file

  options  
   -refg/-refD:         Reference tensor (g-tensor or D-tensor, default is -refg)
   -conv zyz/-conv zxz: Euler rotation convention (default is zyz)
   -order:              Ordering of the reference tensor (x, y, z) with respect to 
                        ORCA output (min, mid, max)
   -plotA:              plot the HFC-tensors
   -plotQ:              plot the NQC-tensors
   -detail:             print detailed information
```

注意：

-   默认仅当 $S$ \>$\frac{1}{2}$ 且 D\>0.3 cm$^{-1}$ 时，才使用 D 张量作为参考。其他情况下均使用 g 张量。如果 `.property.txt` 文件中有相应张量，可用 --`refg` 或 --`refD` 手动选择参考张量。

-   欧拉旋转默认采用 z-y-z 约定。可用 --`conv zxz` 选项手动选择 z-x-z 约定。

-   默认按主值大小为 g 张量或 D 张量指定坐标轴：g$_{\text{min} }\to  g_{x}$，g$_{\text{mid} }\to g_{y}$，g$_{\text{max} }\to  g_{z}$（D 张量同理）。独立运行程序时，可通过 --`order` 选项手动更改此顺序，如下所示：

|                |                                          |
|---------------:|:-----------------------------------------|
|  -order 3 2 1: | min $\to$ z                              |
|                | mid $\to$ y                              |
|                | max $\to$ x                              |
| -order 1 -2 3: | min $\to$ x                              |
|                | mid $\to$ y（方向反转） |
|                | max $\to$ z                              |

-   运行 `orca_euler` 时使用 --`plotA` 或 --`plotQ`，可生成用于绘制核超精细耦合张量或核四极耦合张量的 `.xyz` 文件。例如，3 号原子（从零开始编号）的 HFC 张量保存为 `prop-file.3.A.xyz`，对应的 NQC 张量保存为 `prop-file.3.Q.xyz`。这些 xyz 文件含四个虚拟原子（He、Ne、Ar、Kr）。从 He 指向 Ne、Ar、Kr 的向量依次定义张量的 x、y、z 轴。

-   要输出旋转矩阵的具体定义和相对取向的更多信息，请使用 --`detail` 选项。

(sec:utilities.exportbasis)=
## orca_exportbasis

`orca_exportbasis` 输出 ORCA 使用的基组。必须给出基组名，写法与 ORCA 输入行中相同。可选参数包括 ECP 基组、指定原子的列表和输出文件名。输出采用 ASCII 格式，可直接查看和手动编辑。可选用 `ORCA` 格式，直接将基组复制到输入文件中；也可选用 `GAMESS-US` 格式，通过 %basis 块指定为外部基组。

**注意：** 含特殊字符的基组名称可能需要用一对引号（" 或 '）括起，程序才能正确识别。

`orca_exportbasis` 的用法和选项如下：

```
USAGE: orca_exportbasis keywords options

       -b, --basis  : name of basis set                                                        
                      def2-svp                                                                 
                      'def2-tzvp(-f)' - string to be passed with literals                       

EXAMPLE: orca_exportbasis -b svp
```

```
Additional Options:

       -e, --ecp    : ecp basis                                                                
                      sdd                                                                      
                      default        - ECP-part of basis (if present)                          

       -f, --format : output format                                                            
                      ORCA           - to be read via %basis NewGTO                           
                      GAMESS-US      - to be read as %basis GTOName 'mybasis.bas'             
                      default        - ORCA                                       
       -a, --atoms  : list of elements                                                         
                      Cu             - single element                                          
                      Ga Ge As Se    - list of elements separated by blanks                    
                      default        - whole periodic table is printed                         

       -o, --outfile: name of outputfile                                                       
                      mybasis.bas                                                              
                      default        - derived name                                            

EXAMPLE: orca_exportbasis -b svp -e sdd -a Ag -f GAMESS-US -o mybasis.bas
```

下一次 ORCA 计算时，可在 %basis 块中调用以 `GAMESS-US` 格式保存的输出文件，详见 {ref}`sec:essentials.basisset.file`。

```orca
%basis
GTOName      "mybasis.bas"
GTOAuxJName  "myauxjbasis.bas"
GTOAuxJKName "myauxjkbasis.bas"
GTOAuxCName  "myauxjcbasis.bas"
end
```

(sec:utilities.eca)=
## orca_eca

`orca_eca` 利用计算所得的交换耦合常数，对自旋哈密顿量进行对角化，求出所有可能自旋态的相对能量。所得自旋态的绝对能量和相对能量分别写入 `*.en` 和 `*.en0` 文件，各位点的自旋期望值写入 `*.sp` 文件。下例计算 Mn(III) 与 Mn(IV) 之间交换耦合常数为 -152.48 cm\*\*-1 的体系的自旋能级序列。

```orca
%sim
ms_bs 0.5 # Arbitrary spin state 
end

# specification of spin centers
$spins 2 
1 2.0  # Spin on first manganese
2 1.5  # Spin on second manganese

# Exchange coupling constant (H = -2J S1 S2)
$ecc 1
1 -152.48
    
$aiso_bs 2 # A false segment just to print the *.sp file
1 0.00
2 0.00
```

(sec:utilities.pnmr)=
## orca_pnmr

`orca_pnmr` 利用 EPR 的 $g$、$A$ 和 $D$ 张量计算 NMR 屏蔽张量的顺磁贡献（理论背景见 {ref}`sec:spectroscopyproperties.pnmr`）。它是独立程序，可在 ORCA 主计算结束后通过命令行执行。也可通过 `-i` 选项从输入文件读取用户提供的 $g$/$A$/$D$ 张量。注意，`orca_pnmr` 要求 $g$ 和 $A$ 张量遵循 {ref}`sec:spectroscopyproperties.properties.eprnmrconv` 所述约定。

`orca_pnmr` 的用法和选项如下：

```orca
USAGE:    orca_pnmr BaseName [-i] [-v]

OPTIONS:  -i  : read from the input file "BaseName.pnmr.inp"
          -v  : print more output (Z matrices)
```

不带任何选项运行时，`orca_pnmr` 将尝试从 `BaseName.property.txt` 中提取 $g$、$D$ 和 $A$ 张量，计算 298 K 下的顺磁屏蔽。只有通过 EPRNMR 模块计算得到的张量才能使用此功能。手动编辑 `BaseName.pnmr.inp`（内容见下文），再用 --`i` 选项运行 `orca_pnmr`，则能更灵活地控制计算。

```orca
3    # Spin multiplicity (2S+1)
298  # Temperature range minimum [K]
300  # Temperature range maximum [K]
1    # Temperature step [K]
1    # Have g-tensor? 0 or 1
  2.004689   0.000000  -0.000000 # Cartesian g-tensor
  0.000000   2.004689   0.000000 # (if available)
  0.000000   0.000000   2.002123
1    # Have D-tensor? 0 or 1
 -0.514341  -0.000000  -0.000000 # Cartesian D-tensor [cm-1]
 -0.000000  -0.514341  -0.000000 # (if available)
 -0.000000  -0.000000   1.028682
2    # Number of A-tensors
0O   # First nucleus (index,element)
-72.358765                       # Prefactor [MHz]
-78.989514   0.000000  -0.000000 # Cartesian A-tensor [MHz]
  0.000000 -78.989514  -0.000000
 -0.000000  -0.000000  53.478581
1O   # Next nucleus (index,element)
-72.358765                       # Prefactor [MHz]
-78.989516   0.000000  -0.000000 # Cartesian A-tensor [MHz]
  0.000000 -78.989516  -0.000000
 -0.000000  -0.000000  53.478580
# ... Further nuclei
```

-   $D$ 和 $g$ 张量为可选项。如果未提供，`orca_pnmr` 将采用自由电子的各向同性 $g$ 值，并设 $D = 0$。

-   必须提供 $A$ 张量。如果某个原子核没有相应的 $A$ 张量，就无法计算该核的顺磁 NMR 屏蔽。

(sec:utilities.lft)=
## orca_lft

从 ORCA 5.0 起，ORCA 提供名为 `orca_lft` 的独立多重态计算程序。

-   `orca_lft` 面向实验光谱学研究者。

-   它可以执行任意次数的光谱模拟，重点是 X 射线光谱。

本节简要介绍 `orca_lft` 的主要功能。详细说明和示例讨论见 `orca_lft` 教程。

1.  只要能手动提供特定配体场理论（LFT）问题的单电子和双电子积分信息，例如 LFT 矩阵的对角元（LFT 轨道能量）和 Slater-Condon 参数，就可以计算给定 LFT 中心（离子）的多种光谱性质。

2.  实验光谱学研究者因此可在实际实验进行期间完成大量光谱模拟。

任何 LFT 问题都可用单电子 $H_{LF}$ 矩阵元和 Slater-Condon 双电子积分 F0、F2、F4（对于 d 壳层也可用 Racah 参数 A、B、C）来参数化，见 {numref}`fig:LFT_Integrals`。

(fig:LFT_Integrals)=
```{figure} ../../images/LFT_Integrals.*

以单电子能量和 Slater-Condon 参数（SCP）定义 LFT 问题

```

实际计算时需要知道：

1.  给定 LFT 问题的 Slater-Condon 参数。

2.  $H_{LF}$ 矩阵元或它们之间的关系（配体场分裂、10Dq、AOM 模型）。

orca_lft 的计算流程如下：

-   根据用户指定的 LFT 问题（离子类型、电子数、所涉及的壳层和自旋多重度）求解一般组态相互作用（CI）问题。

-   计算各自旋多重度下所有可能的非相对论态。

-   在组态态函数（CSF）基中计算跃迁密度。

-   在指定的 LFT 基（如 2p3d）中计算所需的跃迁矩。

-   在非相对论极限下计算多种性质，重点为 X 射线光谱（ABS、XAS、XES、RIXS）。

-   采用准简并微扰理论计算经相对论校正的相应态。

-   给出多种经相对论校正的性质（ABS、XAS、XES、RIXS、MCD、XMCD、g 张量、D 张量、超精细耦合和电场梯度）。

`orca_lft` 需要自己的输入文件。在终端中直接执行

```orca
orca_lft
```

即可显示用法说明：

```
********************************************************************
Simulate or Fit Spectra
********************************************************************

====================================================================
Usage: orca_lft BaseName.lft.inp [options]
====================================================================

--------------------------------------------------------------------
[Options]:
--------------------------------------------------------------------
-sim                       Simulate Spectra
-fit                       Fit Spectra (This is not yet availiable!)
--------------------------------------------------------------------

********************************************************************
Generate Initial Input
********************************************************************

====================================================================
Usage: orca_lft BaseName [options]
====================================================================
```

程序还列出各项运行选项：

```
------------------------------------------------------------------------------------------------------------
[Options]:
------------------------------------------------------------------------------------------------------------
-p_case                       Requests  p-shell case
-d_case                       Requests  d-shell case
-f_case                       Requests  f-shell case
-sp_case                      Requests sp-shell case
-ps_case                      Requests sp-shell case
-sd_case                      Requests sd-shell case
-ds_case                      Requests ds-shell case
-sf_case                      Requests sf-shell case
-fs_case                      Requests fs-shell case
-pd_case                      Requests pd-shell case
-dp_case                      Requests dp-shell case
-pf_case                      Requests pf-shell case
-fp_case                      Requests fp-shell case
-df_case                      Requests pf-shell case
-fd_case                      Requests fp-shell case
-spd_case                     Requests spd-shell case
-spf_case                     Requests spf-shell case
-sdf_case                     Requests sdf-shell case
-pdf_case                     Requests pdf-shell case
-soc                          Requests Input with SOC Constants
-atnoN                        Sets Atomic Number N
------------------------------------------------------------------------------------------------------------
-Special Cases for known Elements. LFT Parameters are filled from an internal AILFT NEVPT2 database

--------------------------------------Supported Oxidation States--------------------------------------------
Presently Default Oxidation States are supported except for Fe:
Main Elements                 -> O
TM Elements (Fe(26))          -> I,II,III
TM Elements (All other)       -> II
Lanthanide/Actinide Elements  -> III
--------------------------------------------Valence Cases---------------------------------------------------
-atnoN  -2s2p_case            Requests 2s2p-shell case for element with atomic number N (4-9)  
-atnoN  -3s3p_case            Requests 3s3p-shell case for element with atomic number N (12-18)
-atnoN  -4s4p_case            Requests 4s4p-shell case for element with atomic number N (20,31-36)
-atnoN  -4s4p_case            Requests 5s5p-shell case for element with atomic number N (38,49-54)
-atnoN  -3d4s_case            Requests 3d4s-shell case for element with atomic number N (22-29)
-atnoN  -4d5s_case            Requests 4d5s-shell case for element with atomic number N (40-47)
-atnoN  -5d6s_case            Requests 4d6s-shell case for element with atomic number N (72-79)
-atnoN  -4f5d_case            Requests 4d5d-shell case for element with atomic number N (59-70)
-atnoN  -5f6d_case            Requests 5d6d-shell case for element with atomic number N (91-102)
-----------------------------------------Core-Valence Cases------------------------------------------------
-atnoN  -1s3d_case            Requests 1s3d-shell case for element with atomic number N (22-29)
-atnoN  -2p3d_case            Requests 2p3d-shell case for element with atomic number N (22-29)
-atnoN  -3p3d_case            Requests 3p3d-shell case for element with atomic number N (22-29)
--------------------------------------Core-Valence XES Cases------------------------------------------------
-atnoN  -1s2p3d_case          Requests 1s2p3d-shell case for element with atomic number N (22-29)
-atnoN  -1s3p3d_case          Requests 1s3p3d-shell case for element with atomic number N (22-29)
------------------------------------------------------------------------------------------------------------
```

以及各项光谱模拟选项：

```
************************************************************************************************************
Spectra Simulation Options for the BaseName.lft.inp:
************************************************************************************************************

------------------------------------------------------------------------------------------------------------
TIP: Switch ON a Property calculation as DoProperty true:
------------------------------------------------------------------------------------------------------------

------------------------------------------------------------------------------------------------------------
General Input Parameters:
------------------------------------------------------------------------------------------------------------
NEl                           Sets the number of electrons
Shell_PQN                     Sets the principle quantum number per type of shells (s,p,d,f)
LFTCase                       !!!ALTERNATIVE TO Shell_PQN!!! Sets the given LFT problem (2p3d, 1s3p3d, ...)
----------------------------------------------------------------------------------------------------------- 
LFTCase WILL replace Shell_PQN                                                
----------------------------------------------------------------------------------------------------------- 
(e.g. Shell_PQN = 0,2,3,0 for a 2p3d calculation)
Mult                          Sets the Multiplicity/Multiplicities
NRoots                        Sets the number of Roots/Multiplicity
TMultiplets (0.01)            Threshold for the Multiplets grouping in eV
DoeV                          All values in eV. This is default. If set false the cm-1 unit is used throughout
DoRAS                         Requests a RASCI calculation
RAS(nel: m1 h/ m2 / m3 p)     Computes the X-Ray Emission Spectra

RAS-reference with nel electrons
m1= number orbitals in RAS-1
h = max. number of holes in RAS-1
m2= number of orbitals in RAS-2 (any number of electrons or holes)
m3= number of orbitals in RAS-3
p = max. number of particles in RAS-3

DoElastic                     Computes in addition the Elastic Scattering terms in RIXS/RIXSSOC calculations
------------------------------------------------------------------------------------------------------------
Non Relativistic Spectroscopic Properties:
------------------------------------------------------------------------------------------------------------
DoABS/DoXAS                   Computes the Absorption like Spectra
DoCD                          Computes the CD Spectra
DoXES                         Computes the X-Ray Emission Spectra
DoRIXS                        Computes the RIXS Spectra
DoQuadrupole                  Computes the ABS,XAS,RIXS Spectra beyond dipole approximation
------------------------------------------------------------------------------------------------------------
Relativistically Corrected Spectroscopic Properties:
------------------------------------------------------------------------------------------------------------
DoSOC                         Requests the Spin Orbit Coupling Calculations
Note that this turned on automatically if zeta SOC
constant are provided
------------------------------------------------------------------------------------------------------------
DoABS/DoXAS                   Computes the SOC Corrected Absorption like Spectra
DoCD                          Computes the SOC Corrected CD Spectra
DoMCD/DoXMCD                  Computes the SOC Corrected MCD/XMCD Spectra
DoXESSOC:                     Computes the SOC Corrected XES Spectra
DoRIXSSOC:                    Computes the SOC Corrected RIXS Spectra
DoQuadrupole                  Computes the SOC Corrected ABS,XAS, XES RIXS Spectra beyond dipole approximation
------------------------------------------------------------------------------------------------------------
Magnetic Properties:
------------------------------------------------------------------------------------------------------------
DoMagnetization               Computes the Magnetization
DoSusceptibility              Computes the Susceptibilities
DoGTensor                     Computes the g-Tensors/Matrices
DoDTensor                     Computes the Zero-Field Splittings
DoATensor                     Computes the Hyperfine Tensors
DoEFGTensor                   Computes the Electric Field Gradient Tensors
(also Moesbauer Parameters in the presence of Fe centers)
------------------------------------------------------------------------------------------------------------
Variable Parameters (if they are not given, default values are used)
------------------------------------------------------------------------------------------------------------
Temperature(300)              Temperature to be used in the SOC calculations
MagneticField(0)              Magnetic Field (in Gauss)
NPointsPsi(10)                Solid Angle Integration points Psi for MCD and XMCD
NPointsPhi(10)                Solid Angle Integration points Phi for MCD and XMCD
NPointsTheta(10)              Solid Angle Integration points Theta for MCD and XMCD
------------------------------------------------------------------------------------------------------------
Variable Parameters needed for Magnetization and Susceptibility calculations
------------------------------------------------------------------------------------------------------------
LebedevIntegrationPoints(26)  Number for Integration points for Lebedev)
LebedevPrec(5)                Precision of the grid for different field directions
(meaningful values range from 1 (smallest) to 10 (largest)
nPointsFStep (5)              Number of steps for numerical differentiation
(def: 5, meaningful values are 3, 5 7 and 9)
MAGTemperatureMIN(4.0)        Minimum Temperature (K) for Magnetization
MAGTemperatureMAX(4.0)        Maximum Temperature (K) for Magnetization
MAGTemperatureNPoints(1)      Number of Temperature points for Magnetization
MAGFieldStep(100.0)           Size of Field step for numerical differentiation (def: 100 Gauss)
MAGFieldMin(0.0)              Minimum Field (Gauss) for Magnetization
MAGFieldMax(70000.0)          Minimum Field (Gauss) for Magnetization
MAGNPoints(15)                Number of Field points for Magnetization
SUSTempMin(1)                 Minimum Temperature (K) for Susceptibility
SUSTempMxn(300.0)             Maximum Temperature (K) for Susceptibility
SUSNPoints(300)               Number of Temperature points for Susceptibility
SUSStatFieldMIN(0.0)          Minimum Static Field (Gauss) for Susceptibility
SUSStatFieldMAX(1)            Maximum Static field (Gauss) for Susceptibility
SUSStatFieldNPoints(1)        Number of Static Fields for Susceptibility
------------------------------------------------------------------------------------------------------------
```

要独立运行 `orca_lft`，可用以下命令处理输入文件（`Basename.lft.inp`）：

```orca
orca_lft BaseName.lft.inp -sim
```

也可按如下方式调用 orca 主程序：

```orca
orca BaseName.lft.inp
```

这两种运行方式各自的优点见 `orca_lft` 教程。

`orca_lft` 还可自动生成符合格式要求的初始输入文件。例如，运行下列命令即可生成仅含基本框架的输入文件 `basename.lft_pd.inp`：

```orca
orca_lft BaseName -pd_case
```

```
-----------------------------------------------------------------
Initial Input: BaseName.lft_pd.inp for Orca_LFT has been generated: 
-----------------------------------------------------------------
```

与其他常用的多重态程序一样，在生成的示例输入中填入所需的 LFT 参数并指定要模拟的光谱性质后，即可开始模拟。

```orca
%lft


#-----Parameters------
NEl= 0
Shell_PQN= 0, 2, 3, 0
Mult= 0
NRoots= -1
#--------------------


#---Slater-Condon Parameters---
#---All Values in eV---
PARAMETERS
F0pp =  0.00
F2pp =  0.00
F0dd =  0.00
F2dd =  0.00
F4dd =  0.00
F0pd =  0.00
F2pd =  0.00
G1pd =  0.00
G3pd =  0.00
end
#--------------------


#---Diagonal LFT-Matrix Elelemnts---
#---All Values in eV---
FUNCTIONS
0   0 " 0.00"
1   1 " 0.00"
2   2 " 0.00"
3   3 " 0.00"
4   4 " 0.00"
5   5 " 0.00"
6   6 " 0.00"
7   7 " 0.00"
end
#--------------------


#---SPECTRA/PROPERTIES---
DoABS true
#---------
end


*xyz 0 0
Atom 0.00 0.00 0.00
*
```

还可利用内置的 NEVPT2 数据库生成特定体系的初始输入。以 Ni(II) 的 2p3d 配体场计算为例，方法如下：

```orca
orca_lft BaseName -atno28 -2p3d_case
```

```
------------------------------------------------------------------------------
Creating input for Atom Ni(II) ...
------------------------------------------------------------------------------

-----------------------------------------------------------------
Initial Input: BaseName.lft_pd.inp for Orca_LFT has been generated: 
-----------------------------------------------------------------
```

生成的 `BaseName.lft_pd.inp` 已填入内置 NEVPT2 数据库中的 LFT 参数，这些参数来自预先计算的 CASCI/NEVPT2 AILFT 结果。所得输入可直接用于 $Ni^{II}$ 计算，内容如下：

```orca
%lft


#-----Parameters------
NEl= 14
LFTCase 2p3d
Mult= 3, 1
NRoots= 25, 30
#--------------------


#---Slater-Condon Parameters---
#---All Values in eV---
PARAMETERS
F0pp =  85.88
F2pp =  54.77
F0dd =  23.31
F2dd =  13.89
F4dd =  9.14
F0pd =  33.03
F2pd =  7.76
G1pd =  6.42
G3pd =  2.11
end
#--------------------


#---Diagonal LFT-Matrix Elelemnts---
#---All Values in eV---
FUNCTIONS
0   0 " 0.00"
1   1 " 0.00"
2   2 " 0.00"
3   3 "1138.35"
4   4 "1138.35"
5   5 "1138.35"
6   6 "1138.35"
7   7 "1138.35"
end
#--------------------


#---SPECTRA/PROPERTIES---
DoABS true
#---------
end


*xyz 2 3
Ni 0.00 0.00 0.00
*
```

另一种做法是按从头算配体场理论一节（{ref}`sec:modelchemistries.casscf.AbInitioLFT`）所述，实际进行一次双壳层 AILFT 计算，生成相应的 `.nevpt2.lft.inp` 文件：

```orca
!NoIter NEVPT2 def2-SVP def2-SVP/C


%method
frozencore fc_none
end

#--------------------
#Rotate Orbitals
#--------------------
%scf
rotate
{2,6,90}
{3,7,90}
{4,8,90}
end
end

#--------------------
#General Options
#--------------------
%casscf
nel 14
norb 8
mult 3,1
nroots 100,100

LFTCase 2p3d
rel
dosoc true
end
end


*xyz 2 3
Ni      0.0000000000      0.0000000000      0.0000000000
*
```

`orca_lft` 输入文件的结构如下。

文件包含以下部分：

-   通用参数块，用于定义要处理的配体场问题：
    
    ```orca
    -----Parameters------ 
    NEl= 14 
    LFTCase 2p3d 
    #Shells_PQN 0,2,3,0, Alternative definition using s,p,d,f main quantum numbers Mult= 3, 1
    NRoots= 25, 30 
    --------------------
    ```

-   PARAMETERS 块，用于定义 Slater-Condon 参数（SCP）和自旋–轨道耦合常数：
    
    ```orca
    ---Slater-Condon Parameters---
    ---All Values in eV--- 
    PARAMETERS
    F0pp = 85.88 
    F2pp = 54.77 
    F0dd = 23.31 
    F2dd = 13.89 
    F4dd = 9.14 
    F0pd = 33.03 
    F2pd = 7.76 
    G1pd = 6.42 
    G3pd = 2.11 
    end 
    --------------------
    ```

    ```orca
    ---SOC-CONSTANTS---
    ---All Values in eV--- 
    PARAMETERS 
    ZETA_P = 10.68
    ZETA_D = 0.08 
    end 
    --------------------
    ```

-   FUNCTIONS 块，用于定义 LFT 矩阵：

    ```orca
    ---Diagonal LFT-Matrix Elelemnts---
    ---All Values in eV--- 
    FUNCTIONS
    0   0 " 0.00"
    1   1 " 0.00"
    2   2 " 0.00"
    3   3 "1138.35"
    4   4 "1138.35"
    5   5 "1138.35"
    6   6 "1138.35"
    7   7 "1138.35"
    end
    --------------------
    ```

-   Properties 块，用于指定要模拟的性质：

    ```orca
    ---SPECTRA/PROPERTIES--- 
    DoABS true 
    --------------------
    ```

-   xyz 块，用于指定离子、电荷、自旋多重度和坐标 (0. 0. 0.)：

    ```orca
    *xyz 2 3 Ni 0.0000000000 0.0000000000 0.0000000000
    ```


:::{note}
值得强调的是，`orca_lft` 的 FUNCTIONS 和 PARAMETERS 子块提供以下功能：

-   可对单电子 LFT 矩阵和 Slater-Condon 参数进行任意参数化。
-   可对参数进行扫描。

利用这些功能，可在不施加对称性限制的情况下开展各类模拟。下文给出 FUNCTIONS 和 PARAMETERS 子块的用法示例。更详细的 `orca_lft` 教程即将提供，其中将包含完整算例。
:::

下面使用以下输入模拟 $Ni^{2+}$ 的 L 边 X 射线吸收光谱（XAS）：

```
%lft


  #-----Parameters------
  NEl= 14
  LFTCase 2p3d
  Mult= 3, 1
  NRoots= 25, 30
  #--------------------
  
  
  #---Slater-Condon Parameters---
  #---All Values in eV---
  PARAMETERS
    F0pp =  85.88
    F2pp =  54.77
    F0dd =  23.31
    F2dd =  13.89
    F4dd =  9.14
    F0pd =  33.03
    F2pd =  7.76
    G1pd =  6.42
    G3pd =  2.11
  end
  #--------------------
  
  
  #---Diagonal LFT-Matrix Elelemnts---
  #---All Values in eV---
  FUNCTIONS
    0   0 " 0.00"
    1   1 " 0.00"
    2   2 " 0.00"
    3   3 "1138.35"
    4   4 "1138.35"
    5   5 "1138.35"
    6   6 "1138.35"
    7   7 "1138.35"
  end
  #--------------------
  
  #---SOC-CONSTANTS---
  #---All Values in eV---
  PARAMETERS
    ZETA_P = 11.341 
    ZETA_D = 0.085 
  end   
  #--------------------
  
  #---SPECTRA/PROPERTIES---
  DoABS true
  Rel
    DoSOC true
  End
  #---------
end


*xyz 2 3
Ni 0.00 0.00 0.00
*
```

:::{note}
- 从 ORCA 6.1 起，orca_lft 已与 QDPT 驱动程序对接。
- 因此，{ref}`sec:spectroscopyproperties.qdpt_magnetic_properties` 所述的所有 QDPT 性质均可在 Rel 块中指定。
:::

第一步，定义待求解的配体场问题：

```
------------------------------------------------------------------------------
                      L I G A N D    F I E L D    T H E O R Y
------------------------------------------------------------------------------


==============================================================================
                      LFT PARAMETERS DEFINITION BLOCK
==============================================================================


Number of electrons        = 14
Multiplicities             = 3 1 
Roots                      = 25 30 
Shells included            = 0 2 3 0 


----------------------------------------------------------
Definition of the ligand field basis set:
----------------------------------------------------------
   0  = pz     
   1  = px     
   2  = py     
   3  = dz2    
   4  = dxz    
   5  = dyz    
   6  = dx2y2  
   7  = dxy    


----------------------------------------------------------
Definition of the static ligand field by the user:
There are 11 ligand field parameters

----------------------------------------------------------
  Nr.               Name       Initial Value
  -----------------------------------------
    1               F0PP          85.880000
    2               F2PP          54.770000
    3               F0DD          23.310000
    4               F2DD          13.890000
    5               F4DD           9.140000
    6               F0PD          33.030000
    7               F2PD           7.760000
    8               G1PD           6.420000
    9               G3PD           2.110000
   10             ZETA_P          11.341000
   11             ZETA_D           0.085000


----------------------------------------------------------
Definition of the ligand field functions by the user:
There are 8 ligand field functions

----------------------------------------------------------
  Nr.      H-element         value   function
  ----------------------------------------------
 1   H(0,0)      0.000000000   0.00
 2   H(1,1)      0.000000000   0.00
 3   H(2,2)      0.000000000   0.00
 4   H(3,3)   1138.350000000  1138.35
 5   H(4,4)   1138.350000000  1138.35
 6   H(5,5)   1138.350000000  1138.35
 7   H(6,6)   1138.350000000  1138.35
 8   H(7,7)   1138.350000000  1138.35
```

随后定义组态相互作用（CI）问题：

```
=> Defining the CI spaces and setting up the CI             ... 
==============================================================================
                             CI SETUP AND SOLUTION BLOCK
==============================================================================


Making Checks...
  Multiplicty =   3, #(configurations) =     28 #(CSF's) =     28 #(Roots) = 25 
  NRoots<NCSFs Adjussting  ==> (CSF's) =     25
Setting up CI...
  Multiplicty =   3, #(configurations) =     28 #(CSF's) =     25 #(Roots) = 25 
=============================================================================
                             CI SETUP AND SOLUTION BLOCK
=============================================================================


Making Checks...
  Multiplicty =   1, #(configurations) =     36 #(CSF's) =     36 #(Roots) = 30 
  NRoots<NCSFs Adjussting  ==> (CSF's) =     30
Setting up CI...
  Multiplicty =   1, #(configurations) =     36 #(CSF's) =     30 #(Roots) = 30 
CI setup done

```

接着求解 CI 问题：

```
-----------------------------
 LFT-CI TRANSITION ENERGIES
------------------------------

LOWEST ROOT (ROOT 0, MULT 3) =    460.113216547 Eh 12520.317 eV

STATE ROOT MULT  DE/a.u.     DE/eV    DE/cm**-1
   1:   1    3   0.000000     0.000      0.0
   2:   2    3   0.000000     0.000      0.0
   3:   3    3   0.000000     0.000      0.0
   4:   5    3   0.000000     0.000      0.0
   5:   4    3   0.000000     0.000      0.0
   6:   6    3   0.000000     0.000      0.0
   7:   0    1   0.086266     2.347  18933.2
   8:   1    1   0.086266     2.347  18933.2
   9:   2    1   0.086266     2.347  18933.2
  10:   3    1   0.086266     2.347  18933.2
  11:   4    1   0.086266     2.347  18933.2
  12:   7    3   0.099001     2.694  21728.2
  13:   8    3   0.099001     2.694  21728.2
  14:   9    3   0.099001     2.694  21728.2
  15:   5    1   0.132624     3.609  29107.7
  16:   6    1   0.132624     3.609  29107.7
  17:   7    1   0.132624     3.609  29107.7
  18:   8    1   0.132624     3.609  29107.7
  19:   9    1   0.132624     3.609  29107.7
  20:  10    1   0.132624     3.609  29107.7
  21:  12    1   0.132624     3.609  29107.7
  22:  11    1   0.132624     3.609  29107.7
  23:  13    1   0.132624     3.609  29107.7
  24:  14    1   0.331652     9.025  72789.3
  25:  15    1  29.897078   813.541 6561650.2
  26:  16    1  29.897078   813.541 6561650.2
  27:  17    1  29.897078   813.541 6561650.2
  28:  18    1  29.897078   813.541 6561650.2
  29:  19    1  29.897078   813.541 6561650.2
  30:  10    3  29.915627   814.046 6565721.2
  31:  11    3  29.915627   814.046 6565721.2
  32:  13    3  29.915627   814.046 6565721.2
  33:  12    3  29.915627   814.046 6565721.2
  34:  14    3  29.915627   814.046 6565721.2
  35:  15    3  29.915627   814.046 6565721.2
  36:  16    3  29.915627   814.046 6565721.2
  37:  17    3  29.978158   815.747 6579445.1
  38:  18    3  29.978158   815.747 6579445.1
  39:  19    3  29.978158   815.747 6579445.1
  40:  20    3  29.978158   815.747 6579445.1
  41:  21    3  29.978158   815.747 6579445.1
  42:  22    3  30.016020   816.777 6587754.9
  43:  23    3  30.016020   816.777 6587754.9
  44:  24    3  30.016020   816.777 6587754.9
  45:  20    1  30.087356   818.719 6603411.3
  46:  21    1  30.087356   818.719 6603411.3
  47:  22    1  30.087356   818.719 6603411.3
  48:  23    1  30.106270   819.233 6607562.6
  49:  24    1  30.106270   819.233 6607562.6
  50:  25    1  30.106270   819.233 6607562.6
  51:  26    1  30.106270   819.233 6607562.6
  52:  27    1  30.106270   819.233 6607562.6
  53:  29    1  30.106270   819.233 6607562.6
  54:  28    1  30.106270   819.233 6607562.6
```

同时给出多重态分析：

```
---------------------------------------------------
Atomic calculation : Multiplet analysis (LFT)
---------------------------------------------------
11 multiplets found (Threshold = 0.01 eV)
  0 3F | E =     0.000 eV | 2p(6)3d(8) 
  1 3P | E =     2.694 eV | 2p(6)3d(8) 
  2 3F | E =   814.046 eV | 2p(5)3d(9) 
  3 3D | E =   815.747 eV | 2p(5)3d(9) 
  4 3P | E =   816.777 eV | 2p(5)3d(9) 
  5 1D | E =     2.347 eV | 2p(6)3d(8) 
  6 1G | E =     3.609 eV | 2p(6)3d(8) 
  7 1S | E =     9.025 eV | 2p(6)3d(8) 
  8 1D | E =   813.541 eV | 2p(5)3d(9) 
  9 1P | E =   818.719 eV | 2p(5)3d(9) 
 10 1F | E =   819.233 eV | 2p(5)3d(9) 
---------------------------------------------------
```

随后在 QDPT 框架下计算自旋–轨道耦合：

```
*************************************
Doing QDPT with ONLY SOC!
*************************************

------------------------------------
NONZERO SOC MATRIX ELEMENTS (cm**-1)
------------------------------------

Bra                        Ket       
<Block Root S Ms  | HSOC | Block Root S  Ms>  =  Real-part     Imaginary part
-----------------------------------------------------------------------------
0    1  1.0  1.0           0     0  1.0  1.0       0.000           -685.571
0    3  1.0  1.0           0     2  1.0  1.0       0.000            342.781
0    4  1.0  1.0           0     2  1.0  1.0       0.000              0.134
0    4  1.0  1.0           0     3  1.0  1.0       0.000             -2.946
0    5  1.0  1.0           0     2  1.0  1.0       0.000              0.987
0    5  1.0  1.0           0     3  1.0  1.0       0.000              7.920
0    5  1.0  1.0           0     4  1.0  1.0       0.000          -1022.995
0    6  1.0  1.0           0     2  1.0  1.0       0.000             -3.379

...

1   29  0.0  0.0           0    17  1.0 -1.0   -2850.628           3039.103
1   29  0.0  0.0           0    18  1.0 -1.0   -16745.172           2885.219
1   29  0.0  0.0           0    19  1.0 -1.0   -1533.311           4672.283
1   29  0.0  0.0           0    20  1.0 -1.0     105.943            -43.140
1   29  0.0  0.0           0    21  1.0 -1.0      14.076             39.149

Note: In the following the full <I|HBO+SOC|J> are printed in the CI Basis.     
I,J are compound indices for |Block/Mult, Ms, Root>, where the states    
are ordered first by MultBlock, then Ms and finally Root.  

...
```

接着输出经 SOC 校正的态：

```
The threshold for printing is 0.0010
Eigenvectors:
                         Weight      Real          Image    : Block Root    Spin   Ms
 STATE   0:       0.0000
                         0.014868    -0.121920     0.001813 :     0    0    1    1
                         0.158642     0.118778     0.380175 :     0    1    1    1
                         0.022316     0.003329     0.149347 :     0    2    1    1
                         0.073524    -0.037132     0.268598 :     0    3    1    1
                         0.071062    -0.251422     0.088592 :     0    4    1    1
                         0.068532    -0.250758     0.075180 :     0    5    1    1
                         0.010310     0.057750     0.083513 :     0    6    1    1
                         0.003333    -0.030103    -0.049264 :     0    0    1    0
                         0.007037     0.072029    -0.042999 :     0    1    1    0
                         0.245464     0.484256     0.104691 :     0    2    1    0
                         0.052920    -0.229815    -0.010229 :     0    3    1    0
                         0.017953     0.132002     0.022989 :     0    4    1    0
                         0.005423    -0.072174     0.014613 :     0    5    1    0
                         0.003723     0.024970     0.055669 :     0    6    1    0
                         0.018821     0.098122     0.095882 :     0    0    1   -1
                         0.081892    -0.206481     0.198135 :     0    1    1   -1
                         0.002458    -0.042784     0.025041 :     0    2    1   -1
                         0.057211    -0.099749     0.217397 :     0    3    1   -1
                         0.039565     0.098450     0.172838 :     0    4    1   -1
                         0.043388     0.182357     0.100666 :     0    5    1   -1
                         0.001044     0.019418     0.025827 :     0    6    1   -1
 STATE   1:       0.0000
                         0.042839    -0.206750    -0.009682 :     0    0    1    1
                         0.030129    -0.131357    -0.113467 :     0    1    1    1
                         0.004821    -0.067710    -0.015378 :     0    2    1    1
                         0.096567     0.259529     0.170915 :     0    3    1    1
                         0.019022    -0.134583    -0.030166 :     0    4    1    1
                         0.029125    -0.070877     0.155246 :     0    5    1    1
                         0.024443     0.150354     0.042856 :     0    6    1    1
                         0.126000    -0.140903    -0.325802 :     0    0    1    0
                         0.066620    -0.112104    -0.232493 :     0    1    1    0
                         0.034344    -0.075363    -0.169305 :     0    2    1    0
                         0.043496    -0.012839    -0.208161 :     0    3    1    0
                         0.035068    -0.017670     0.186428 :     0    4    1    0
                         0.088777    -0.019366    -0.297325 :     0    5    1    0
                         0.032394    -0.009435    -0.179735 :     0    6    1    0
                         0.033273    -0.179716    -0.031232 :     0    0    1   -1
                         0.038086    -0.175066     0.086245 :     0    1    1   -1
                         0.058972    -0.201976     0.134823 :     0    2    1   -1
                         0.091992     0.163866    -0.255226 :     0    3    1   -1
                         0.051908    -0.117870     0.194975 :     0    4    1   -1
                         0.015287    -0.106696    -0.062470 :     0    5    1   -1
                         0.036319     0.039383    -0.186462 :     0    6    1   -1
...
STATE 104: 6683223.2237
                         0.048335    -0.215907     0.041467 :     0   17    1    1
                         0.001350    -0.015566    -0.033287 :     0   18    1    1
                         0.058642    -0.018471    -0.241456 :     0   19    1    1
                         0.014743    -0.111453    -0.048181 :     0   20    1    1
                         0.019424    -0.128940     0.052904 :     0   21    1    1
                         0.013441    -0.042408    -0.107900 :     0   22    1    1
                         0.013136     0.106586    -0.042134 :     0   23    1    1
                         0.027360    -0.066625    -0.151399 :     0   24    1    1
                         0.030687     0.028711     0.172808 :     0   17    1    0
                         0.005134    -0.016659    -0.069691 :     0   18    1    0
                         0.006811    -0.016403    -0.080880 :     0   20    1    0
                         0.100510    -0.057415    -0.311791 :     0   21    1    0
                         0.054414    -0.044209    -0.229041 :     0   23    1    0
                         0.048345    -0.215766     0.042306 :     0   17    1   -1
                         0.001057    -0.001549     0.032472 :     0   18    1   -1
                         0.060316     0.071066     0.235085 :     0   19    1   -1
                         0.015880    -0.093356     0.084643 :     0   20    1   -1
                         0.019274    -0.138702    -0.005996 :     0   21    1   -1
                         0.013436    -0.004756     0.115817 :     0   22    1   -1
                         0.013139     0.114517     0.004987 :     0   23    1   -1
                         0.026471    -0.005403     0.162611 :     0   24    1   -1
                         0.050526     0.219718    -0.047434 :     1   20    0    0
                         0.293497    -0.532819     0.097985 :     1   21    0    0
                         0.064015     0.249661    -0.041039 :     1   22    0    0
```

随后给出经 SOC 校正的吸收光谱（本例为 XAS）：

```
--------------------------------------------------------------------------------------------------------
      SOC CORRECTED ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS    
--------------------------------------------------------------------------------------------------------
      Transition         Energy     Energy  Wavelength fosc(D2)      D2       |DX|      |DY|      |DZ|  
                          (eV)      (cm-1)    (nm)  (*population)  (au**2)    (au)      (au)      (au)  
--------------------------------------------------------------------------------------------------------
  1-3.0A  ->  2-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-3.0A  ->  1-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-3.0A  ->  2-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  1-3.0A  ->  3-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  2-3.0A  ->  3-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-3.0A  ->  3-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  1-3.0A  ->  4-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  2-3.0A  ->  4-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  2-3.0A  ->  5-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  2-3.0A  ->  6-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-3.0A  ->  4-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  1-3.0A  ->  7-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  1-3.0A  ->  6-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  2-3.0A  ->  7-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  1-3.0A  ->  5-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-3.0A  ->  6-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-3.0A  ->  7-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-3.0A  ->  5-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  1-3.0A  ->  8-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  2-3.0A  ->  8-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-3.0A  ->  8-3.0A    0.000000       0.0     0.0   0.000000000   0.00000   0.00000   0.00000   0.00000
  2-3.0A  ->  9-3.0A    0.171933    1386.7  7211.2   0.000000000   0.00000   0.00000   0.00000   0.00000
  1-3.0A  ->  9-3.0A    0.171933    1386.7  7211.2   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-3.0A  ->  9-3.0A    0.171933    1386.7  7211.2   0.000000000   0.00000   0.00000   0.00000   0.00000
  1-3.0A  -> 10-3.0A    0.171933    1386.7  7211.2   0.000000000   0.00000   0.00000   0.00000   0.00000
  2-3.0A  -> 10-3.0A    0.171933    1386.7  7211.2   0.000000000   0.00000   0.00000   0.00000   0.00000
  0-3.0A  -> 10-3.0A    0.171933    1386.7  7211.2   0.000000000   0.00000   0.00000   0.00000   0.0

...

2-3.0A  -> 45-3.0A   808.419525 6520343.9     1.5   0.001132627   0.00052   0.01199   0.00520   0.01856
1-3.0A  -> 45-3.0A   808.419525 6520343.9     1.5   0.000466250   0.00021   0.00950   0.00818   0.00742
0-3.0A  -> 45-3.0A   808.419525 6520343.9     1.5   0.001659029   0.00075   0.01729   0.00696   0.02018
2-3.0A  -> 46-3.0A   808.419525 6520343.9     1.5   0.001163057   0.00053   0.01282   0.00222   0.01896
1-3.0A  -> 46-3.0A   808.419525 6520343.9     1.5   0.000718139   0.00033   0.00902   0.01359   0.00780
0-3.0A  -> 46-3.0A   808.419525 6520343.9     1.5   0.000710800   0.00032   0.01397   0.01112   0.00211
2-3.0A  -> 47-3.0A   808.419525 6520343.9     1.5   0.002893681   0.00132   0.02588   0.01640   0.01943
1-3.0A  -> 47-3.0A   808.419525 6520343.9     1.5   0.001285542   0.00058   0.02045   0.00869   0.00955
2-3.0A  -> 48-3.0A   808.419525 6520343.9     1.5   0.000921831   0.00042   0.00885   0.01380   0.01228
```

按通常方式用 orca_mapspc（见 {ref}`sec:utilities.mapspc`）处理 `*.out` 文件，即可生成 \*.dat 和 \*.stk 文件。利用这些文件绘制的 XAS 见 {numref}`fig:LFT_XAS`。

(fig:LFT_XAS)=
```{figure} ../../images/Ni_L_edge_LFT_XAS.*

用 orca_lft 模拟的 $Ni^{2+}$ L 边 X 射线吸收光谱：孤立镍原子（红色）以及处于八面体场中的镍原子。
```

orca_lft 的灵活性来自模型的完全可参数化性，具体由 PARAMETERS 和 FUNCTIONS 子块的以下功能实现：
- **参数扫描**
对任一给定参数，例如 d 壳层的自旋–轨道耦合（SOC）常数 `ZETA_D`，均可作如下设置：
- *开启或关闭相应作用*：例如，`ZETA_D= 0.0` 将其关闭。
- *在给定范围内扫描*：例如，`ZETA_D= 0.0, 0.1, 11` 在 0.0–0.1 eV 范围内扫描 11 步。
- **定义新参数**
- *用户可在 PARAMETERS 子块中自定义任意数量和类型的参数*，例如 `10Dq= 1.2`。
- **PARAMETERS 和 FUNCTIONS 子块中的代数关系**
- *PARAMETERS 子块中的代数关系*：
```orca
`DOh = 1.2`
`D1 = {-0.4*DOh}`
`D2 = {0.6*DOh}`
```
- *FUNCTIONS 子块中的代数关系*：
```orca
`3   3 "1138.35 + D2" # => dz2`
`4   4 "1138.35 + D1" # => dxz`
```

因此，可针对具体的实验化学问题建立配体场理论（LFT）模型，并按需选择参数化方式。

以上述镍配合物为例，现引入八面体配体场，使 d 轨道壳层在保持能量重心不变的条件下发生分裂，取 10Dq=1.2 eV。

此时输入如下：

```orca
%lft


  #-----Parameters------
  NEl= 14
  LFTCase 2p3d
  Mult= 3, 1
  NRoots= 25, 30
  #--------------------


  #---Slater-Condon Parameters---
  #---All Values in eV---
  PARAMETERS
    F0pp =  85.88
    F2pp =  54.77
    F0dd =  23.31
    F2dd =  13.89
    F4dd =  9.14
    F0pd =  33.03
    F2pd =  7.76
    G1pd =  6.42
    G3pd =  2.11
    DOh = 1.2
    D1 = {-0.4*DOh}
    D2 = {0.6*DOh}
  end
  #--------------------


  #---Diagonal LFT-Matrix Elelemnts---
  #---All Values in eV---
  FUNCTIONS
    0   0 " 0.00"
    1   1 " 0.00"
    2   2 " 0.00"
    3   3 "1138.35 + D2" # => dz2
    4   4 "1138.35 + D1" # => dxz
    5   5 "1138.35 + D1" # => dyz
    6   6 "1138.35 + D2" # => dx2-y2
    7   7 "1138.35 + D1" # => dxy
  end
  #--------------------

  #---SOC-CONSTANTS---
  #---All Values in eV---
  PARAMETERS
    ZETA_P = 11.341
    ZETA_D = 0.085
  end
  #--------------------

  #---SPECTRA/PROPERTIES---
  DoABS true
  Rel
    DoSOC true
  End
  #---------
End

*xyz 2 3
Ni 0.00 0.00 0.00
*
```

运行上述输入，可见新参数 `DOH`、`D1` 和 `D2` 已成功定义：

```orca
----------------------------------------------------------
Definition of the ligand field basis set:
----------------------------------------------------------
   0  = pz     
   1  = px     
   2  = py     
   3  = dz2    
   4  = dxz    
   5  = dyz    
   6  = dx2y2  
   7  = dxy    


----------------------------------------------------------
Definition of the static ligand field by the user:
There are 14 ligand field parameters

----------------------------------------------------------
  Nr.               Name       Initial Value
  -----------------------------------------
    1               F0PP          85.880000
    2               F2PP          54.770000
    3               F0DD          23.310000
    4               F2DD          13.890000
    5               F4DD           9.140000
    6               F0PD          33.030000
    7               F2PD           7.760000
    8               G1PD           6.420000
    9               G3PD           2.110000
   10                DOH           1.200000
   11                 D1          -0.480000
   12                 D2           0.720000
   13             ZETA_P          11.341000
   14             ZETA_D           0.085000
```
八面体（Oh）配体场分裂在单电子 LFT 矩阵中体现如下：

```orca
----------------------------------------------------------
Definition of the ligand field functions by the user:
There are 8 ligand field functions

----------------------------------------------------------
  Nr.      H-element         value   function
  ----------------------------------------------
 1   H(0,0)      0.000000000   0.00
 2   H(1,1)      0.000000000   0.00
 3   H(2,2)      0.000000000   0.00
 4   H(3,3)   1139.070000000  1138.35 + D2
 5   H(4,4)   1137.870000000  1138.35 + D1
 6   H(5,5)   1137.870000000  1138.35 + D1
 7   H(6,6)   1139.070000000  1138.35 + D2
 8   H(7,7)   1137.870000000  1138.35 + D1


=> Defining the one-electron LFT matrix                     ... done
----------------------------------------------------------
The ligand field one electron eigenfunctions:
----------------------------------------------------------
Orbital    Energy (eV) Energy(cm-1)          pz         px         py         dz2        dxz        dyz       dx2-y2       dxz
    1          0.000        0.0           1.000000   0.000000   0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
    2          0.000        0.0           0.000000   1.000000   0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
    3          0.000        0.0           0.000000   0.000000   1.000000   0.000000   0.000000   0.000000   0.000000   0.000000
    4       1137.870  9177541.4           0.000000   0.000000   0.000000   0.000000   1.000000   0.000000   0.000000   0.000000
    5       1137.870  9177541.4           0.000000   0.000000   0.000000   0.000000   0.000000   1.000000   0.000000   0.000000
    6       1137.870  9177541.4           0.000000   0.000000   0.000000   0.000000   0.000000   0.000000   0.000000   1.000000
    7       1139.070  9187220.1           0.000000   0.000000   0.000000   0.000000   0.000000   0.000000   1.000000   0.000000
    8       1139.070  9187220.1           0.000000   0.000000   0.000000   1.000000   0.000000   0.000000   0.000000   0.000000
```

计算正常结束后，即可处理 Ni 的 L 边 X 射线吸收光谱并绘制所得数据。{numref}`fig:LFT_XAS` 中的蓝线表明，模拟结果能够再现诸如 $Ni(H_{2}O)_6$ 等体系的 Ni L 边 X 射线吸收光谱的特征。

:::{note}
- 即将提供的详细教程将进一步介绍 orca_lft 的功能。
:::

(sec:utilities.crystalprep)=
## orca_crystalprep

ORCA 提供 `orca_crystalprep` 工具，用于根据晶体学 `.cif` 文件或 `.xyz` 超胞结构准备嵌入团簇计算。程序可自动生成超胞几何结构，将原子分配到采用不同理论水平处理的区域，重新调整电荷分布，并生成 ORCA 嵌入团簇计算所需的输入文件。

无论采用 `Simple` 嵌入团簇方法，还是采用 [MOL-CRYSTAL-QMMM](sec:multiscalesimulations.mol-cryst-qmmm) 或 [IONIC-CRYSTAL-QMMM](sec:multiscalesimulations.ionic-cryst-qmmm) 方案，第一步都是构建足够大的晶格模型。该模型既要包含描述目标性质所需的所有原子，也要提供充分的嵌入环境。

随后将晶格划分为多个区域（见 [CRYSTAL-QMMM](sec:multiscalesimulations.cryst-qmmm) 一节），其中可定义：

1. **量子团簇（QC）区**：采用目标电子结构方法进行量子力学处理的原子。
2. **Hartree-Fock（HF）区**：环绕 QC 区的可选中间区域，采用 Hartree-Fock 方法处理。
3. **点电荷（PC）区**：用一组点电荷表示周围晶体产生的静电势。
4. **边界（ECP）区**：在量子区（QC 区，或已定义的 HF 区）与 PC 区之间放置一层有效芯势，防止电子非物理地泄漏到点电荷环境中。

区域定义完毕后，可按需调整电荷分布，使整个嵌入体系保持电中性。最后将几何结构、区域定义和电荷信息整合到输入文件中，即可在 ORCA 中运行嵌入团簇计算。

`orca_crystalprep` 将上述流程自动化，以便高效、一致地准备嵌入团簇计算，减少手工设置。

:::{WARNING}
与以往版本相比，ORCA 7.0 中的 `orca_crystalprep` 有以下不兼容变更：
- 电荷 `Neutralization` 方案现采用解析公式，取代原有的迭代过程。
- 晶胞和超胞生成算法已重新设计，生成的原子索引可能与早期版本不同。
- 已修正若干空间群的对称操作。
:::

### 基本用法

不带参数运行 `~/orca_crystalprep` 即可查看用法说明和可用的命令行选项：

```orca
================================================================================
                                ORCA CRYSTALPREP
================================================================================

Usage

  orca_crystalprep <Input>
    Run CrystalPrep using an existing input file.

  orca_crystalprep [options]
    Run CrystalPrep using command-line options.

  orca_crystalprep <name> -geninput
    Generate an initial CrystalPrep input file.

Options

  Input formats
  -------------
  -cif            Read CIF input
  -xyz            Read XYZ input

  Supercell generation
  --------------------
  -scnxmxl        Build an n x m x l supercell
  -natsc N        Build a supercell with at least N atoms

  Embedding cluster
  -----------------
  -embedding      Generate an embedding cluster
  -qc_layers      Number of QC layers
  -hf_layers      Number of HF layers
  -ecp_layers     Number of ECP layers
  -pc_layers      Number of point-charge layers

  Utilities
  ---------
  -geninput       Generate an initial input file
  
```

`-geninput` 选项可生成包含 `orca_crystalprep` 全部关键词的输入模板：

```orca
~/orca_crystalprep <name> -geninput
```

生成的文件列出了每个选项的说明和示例。只需取消本次计算所需关键词的注释并修改其值。模板中的默认设置适用于基本的嵌入计算，实际使用时应根据目标晶体体系调整各项取值。

```orca
# This file contains all available CrystalPrep options.
# Uncomment only the options required for your calculation.
# For a complete description of each option, please refer to the manual.
# Default settings are provided for a basic embedding calculation.
# Example values should be adapted to the specific crystal system.

%crystalprep

#===========================================================
# Input structure
#===========================================================

# Select input format
DoCIF true
#DoXYZ true

# Input file
#InputCIF "structure.cif"
#InputXYZ "structure.xyz"


#===========================================================
# Crystal information and Unit Cell
#===========================================================

# Define space group information if not available in CIF
#SpaceGroupNumber 1
#HMSymbol "P 1"
#HallSymbol "P 1"

# Retrieve symmetry operations from the internal database
#DoSymmetryOperations true

# Maximize connectivity in unit cell
#DoMolecularFragments true


#===========================================================
# Atom types, oxidation states and spin
#===========================================================

# Define atom types when multiple oxidation states exist
# Element "Label" Charge Spin

#Types
#  Na "Na+"  1.0  0.0
#  Cl "Cl+7" +7.0  0.0
#  O  "O1"  -2.00 0.0
#  O  "O2"   -1.00 0.5
#end


#===========================================================
# SuperCell generation
#===========================================================

# Generate a SuperCell
DoSuperCell true

# Generate by dimensions
SCDimension "10x10x10"

# Alternative: generate by target number of atoms
#SuperCellAtoms 200

# Keep lattice symmetric
DoSymmetricSC true

# Cut SuperCell to a hemisphere
#DoHemisphereSC true


#===========================================================
# Automatic QC and ECP region generation
#===========================================================

# Automatic QC center detection and coordination definition

#NewQCCenter Cl 17
#  Coordination O 4 1.5
#end

#NewQCCenter Cl 20
#  Coordination O 4
#end

#NewQCCenter Cr 5
#  Coordination Cl 4 2.5
#  Coordination F 2 1.9
#end

#NewQCCenter Na 10
#  Coordination O 2 5.5
#end

#NewQCCenter K 10 end

# Automatically generate ECP layers around QC region
#AutoECPLayer 4

# Extend automatic ECP layer generation beyond the QC region
#ExtendAutoECPLayer true


#===========================================================
# QC charge and multiplicity
#===========================================================

#QCCharge 0
#QCMult 1


#===========================================================
# Embedding cluster
#===========================================================

# Enable Embedding Cluster generation
DoEmbedding true

# Load QC cluster to assign QC atoms
#LoadQCCluster true
#InputQCXYZ "QCstructure.xyz"

# Manual assignment of atoms to regions
#NQCAtoms 4
#QCAtoms 0,1,2,3

#NECPAtoms 5
#ECPAtoms 4,5,6,7,8

#NHFAtoms 6
#HFAtoms 9,10,11,12,13,14

#NPCAtoms 8
#PCAtoms 15,16,17,18,19,20,21,22

# Automatic layer generation
DoLayers true

# Layer origin control
#ShiftOrigin true
#ChosenAtom atom_index

# Layer generation options
#QCLayers 1
#HFLayers 0
#ECPLayers 3
#PCLayers 0

# Layer radius increment
#RadIncCutLayers 5.0
#CellVolumeFraction 0.1

# Reorder atom indexes based on final layers
Reorder true


#===========================================================
# Neutralization
#===========================================================

# Neutralize QC charge with a selected region
#Neutralize true

# Region to modify charges for neutralization
#NeutralizingRegion AllAtoms
# Alternative:
#NeutralizingRegion PC2Atoms

# Method to modify charges for neutralization
#NeutralizingScheme SCALEQ
# Alternative:
#NeutralizingScheme SHIFTQ

# Neutralization threshold
#NeutralizingThresh 1e-8


#===========================================================
# Generate embedding inputs
#===========================================================

# Generate Simple embedding input files
#DoSimpleInput true

# Generate QMMM input files
#DoICQMMMInput true
#DoMCQMMMInput true

# Region selection for generated QMMM inputs
#SetHFAtoms true
#HFLayerGTO "GTOName"
#HFLayerECP "ECPName"

#SetECPAtoms true
#ECPLayerECP "ECPName"

#SetPCAtoms true
#SetPC2Atoms true


#===========================================================
# End of CrystalPrep input
#===========================================================

end
```

### CIF 文件处理

要读取并处理 CIF 文件，最简 `orca_crystalprep` 输入只需包含 `DoCIF true`，并用 `InputCIF` 指定 CIF 文件名。

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
end
```

`orca_crystalprep` 可提取生成嵌入团簇计算文件所需的晶体学信息，包括：

**空间群信息**

| 说明 | CIF 标签 | 
| --- | --- |
| 晶系 | `_symmetry_cell_setting` 或 `_space_group_crystal_system` |
| Hall 符号 | `_symmetry_space_group_name_Hall` 或 `_space_group_name_Hall` |
| Hermann-Mauguin 符号 | `_symmetry_space_group_name_H-M` 或 `_space_group_name_H-M_alt` |
| 国际晶体学表空间群编号 | `_symmetry_Int_Tables_number` 或 `_space_group_IT_number` |
| 晶胞参数 | `_cell_angle_alpha`, `_cell_angle_beta`, `_cell_angle_gamma`, `_cell_length_a`, `_cell_length_b`, `_cell_length_c`, `_cell_volume` |

**原子位点**

| 说明 | CIF 标签 |
| --- | --- |
| 元素 | `_atom_site_type_symbol` |
| 类型标签  | `_atom_site_label` |
| 坐标 | `_atom_site_fract_x`, `_atom_site_fract_y`, `_atom_site_fract_z`, `_atom_site_Cartn_x`, `_atom_site_Cartn_y`, `_atom_site_Cartn_z` |

**原子类型**

| 说明 | CIF 标签 |
| --- | --- |
| 元素 | `_atom_type_symbol` |
| 类型标签 | `_atom_type_description` |
| 电荷 | `_atom_type_oxidation_number` |
| 自旋 | `_atom_type_spin` |

:::{Note}
   `_atom_type_spin` 是 ORCA 专用标签，不属于标准 CIF 规范。
:::   

**对称操作**

| 说明 | CIF 标签 |
| --- | --- |
| 晶胞中的等价位置 | `_symmetry_equiv_pos_as_xyz`, `_space_group_symop_operation_xyz` |


以下列 CIF 文件为例（为便于教学，根据 {cite}`Zhang2006NaClO4` 简化而成）：

```
_space_group_IT_number           62
_symmetry_cell_setting           orthorhombic
_symmetry_space_group_name_Hall  '-P 2ac 2n'
_symmetry_space_group_name_H-M   'P n m a'
_cell_angle_alpha                90.00
_cell_angle_beta                 90.00
_cell_angle_gamma                90.00
_cell_length_a                   9.300
_cell_length_b                   5.800
_cell_length_c                   7.400
_cell_volume                     399.16
loop_
_symmetry_equiv_pos_as_xyz
'x, y, z'
'-x+1/2, -y, z+1/2'
'-x, y+1/2, -z'
'x+1/2, -y+1/2, -z+1/2'
'-x, -y, -z'
'x-1/2, y, -z-1/2'
'x, -y-1/2, z'
'-x-1/2, y-1/2, z-1/2'
loop_
_atom_site_type_symbol
_atom_site_label
_atom_site_fract_x
_atom_site_fract_y
_atom_site_fract_z
Na Na1 0.319 0.750 0.332
Cl Cl1 0.568 0.250 0.192
O  O1 0.580 0.451 0.304
O  O1 0.431 0.250 0.103
O  O1 0.685 0.250 0.066
loop_
_atom_type_symbol
_atom_type_description
_atom_type_oxidation_number
Na Na1 +1.0
Cl Cl1 +7.0
O  O1  -2.0
```

运行 `orca_crystalprep CP.inp` 后得到：

```orca
================================================================================
                                ORCA CRYSTALPREP
================================================================================

--------------------------------------------------------------------------------
Processing CIF
--------------------------------------------------------------------------------

Input file : NaClO4.cif

Unit Cell
-----------
  Crystal system  : orthorhombic
  Space Group ID  : 62
  Hermann-Mauguin : P n m a
  Hall            : -P 2ac 2n

  Cell parameters
    a             : 9.300  Ang
    b             : 5.800  Ang
    c             : 7.400  Ang
    Alpha         : 90.00
    Beta          : 90.00
    Gamma         : 90.00
    Cell Volume   : 399.16 Ang^3

  Asymmetric Unit
    Atom     Type         Z    x     y     z    ox   spin
    -----------------------------------------------------
     Na     0(Na1)       11 0.319 0.750 0.332  1.00  0.00
     Cl     1(Cl1)       17 0.568 0.250 0.192  7.00  0.00
     O      2(O1)         8 0.580 0.451 0.304 -2.00  0.00
     O      2(O1)         8 0.431 0.250 0.103 -2.00  0.00
     O      2(O1)         8 0.685 0.250 0.066 -2.00  0.00

================================================================================
                    ORCA CRYSTALPREP COMPLETED SUCCESSFULLY
================================================================================
```

:::{Note}
在 `orca_crystalprep` 中，可使用以下关键词覆盖 CIF 文件提供的 Hall 符号、Hermann-Mauguin 符号、空间群编号和对称操作：

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
  SpaceGroupNumber 25       #Set group number to 25
  HallSymbol  "Pmm2"        #Set "Pmm2" as Hall symbol
  HMSymbol    "P 2 -2"      #Set "P 2 -2" as Hermann-Mauguin label
  DoSymmetryOperations true #Force ORCA to use its internal database to generate symmetry operations
end
```

`orca_crystalprep` 支持的全部 `HallSymbol` 和 `HMSymbol` 取值见 {numref}`tab:utilitiesvisualization.utilities.crystalprep.spacegroupsymbols`。
:::

### 生成超胞

沿晶格矢量复制晶胞即可生成超胞。`orca_crystalprep` 提供两种生成方式：`SCDimension` 和 `SuperCellAtoms`。

#### SCDimension

在输入文件中加入 `DoSuperCell true` 和 `SCDimension "4x5x6"`：

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
  DoSuperCell true
  SCDimension "4x5x6"
end
```

程序首先应用对称操作生成完整晶胞。对称操作可由 CIF 文件提供，也可根据 Hall 符号、Hermann-Mauguin 符号或空间群编号从内部数据库检索。所得结构写入 `.cif_unitcell.xyz` 文件。


```
--------------------------------------------------------------------------------
Building Unit Cell
--------------------------------------------------------------------------------


Unit cell vectors
-----------------
 a : (9.300000,0.000000,0.000000)
 b : (0.000000,5.800000,0.000000)
 c : (0.000000,0.000000,7.400000)

Applying symmetry operations                     ... done

Atomic Positions (Fractional Coordinates)
-----------------------------------------

    Atom         x            y            z
  --------------------------------------------------
     Na       0.3190       0.7500       0.3320
     Na       0.1810       0.2500       0.8320
     Na       0.6810       0.2500       0.6680
     Na       0.8190       0.7500       0.1680
     Cl       0.5680       0.2500       0.1920
     Cl       0.9320       0.7500       0.6920
     Cl       0.4320       0.7500       0.8080
     Cl       0.0680       0.2500       0.3080
     O        0.5800       0.4510       0.3040
     O        0.9200       0.5490       0.8040
     O        0.4200       0.9510       0.6960
     O        0.0800       0.0490       0.1960
     O        0.4200       0.5490       0.6960
     O        0.0800       0.4510       0.1960
     O        0.5800       0.0490       0.3040
     O        0.9200       0.9510       0.8040
     O        0.4310       0.2500       0.1030
     O        0.0690       0.7500       0.6030
     O        0.5690       0.7500       0.8970
     O        0.9310       0.2500       0.3970
     O        0.6850       0.2500       0.0660
     O        0.8150       0.7500       0.5660
     O        0.3150       0.7500       0.9340
     O        0.1850       0.2500       0.4340

Writing XYZ file: NaClO4.cif_unitcell.xyz

```

随后，程序按 `SCDimension` 指定的范围复制晶胞，生成超胞。例如，`SCDimension "4x5x6"` 对应沿晶格矢量的复制范围 `a[0,4]`、`b[0,5]` 和 `c[0,6]`，因此沿 `a`、`b`、`c` 三个方向分别有 5、6、7 个晶胞，共 210 个晶胞。所得几何结构写入 `.cif_4x5x6.xyz` 文件。

```
--------------------------------------------------------------------------------
Building SuperCell
--------------------------------------------------------------------------------

SuperCell dimensions    : 4 x 5 x 6

Generating range-based lattice
------------------------------
  Lattice range         : a[0,4], b[0,5], c[0,6]
  Unit cells            : 210
  Total atoms           : 5040

Central lattice cell    : (  2,   2,   3)
  Total atoms           : 5040

Writing XYZ file: NaClO4.cif_4x5x6.xyz
```

可用 `DoSymmetricSC true` 调整生成方式：平移各方向的晶格索引范围，使超胞以原点为中心。

:::{Note}
`DoSymmetricSC true` 调整晶格索引范围，使生成的超胞关于原点对称。
本例中，调整后的范围为 `a[-2,2]`、`b[-2,2]` 和 `c[-3,3]`。
:::

```orca
--------------------------------------------------------------------------------
Building SuperCell
--------------------------------------------------------------------------------

SuperCell dimensions    : 4 x 5 x 6
DoSymmetricSC requested.
Adjusting lattice range to maintain symmetry about the origin.

Generating range-based lattice
------------------------------
  Lattice range         : a[-2,2], b[-2,2], c[-3,3]
  Unit cells            : 175
  Total atoms           : 4200

Central lattice cell    : (  0,   0,   0)
  Total atoms           : 4200

Writing XYZ file: NaClO4.cif_4x5x6.xyz
```

最后，可用 `DoHemisphereSC true` 将生成的超胞裁切为半球。

```
--------------------------------------------------------------------------------
Building SuperCell
--------------------------------------------------------------------------------

SuperCell dimensions    : 4 x 5 x 6
DoSymmetricSC requested.
Adjusting lattice range to maintain symmetry about the origin.

Generating range-based lattice
------------------------------
  Lattice range         : a[-2,2], b[-2,2], c[-3,3]
  Unit cells            : 175
  Total atoms           : 4200

Central lattice cell    : (  0,   0,   0)

Hemispherical SuperCell
-----------------------
  Trimming geometry to requested hemisphere.
  XYZ center            :  4.650, 2.900, 3.700
             Radius     :  8.775
  Total atoms           : 750

Writing XYZ file: NaClO4.cif_4x5x6.xyz
```

#### SuperCellAtoms

也可通过 `SuperCellAtoms` 生成超胞：从中心晶胞向周围扩展，直至原子数达到或超过指定值。

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
  DoSuperCell true
  SuperCellAtoms 5000
end
```

此时，程序围绕中心晶胞构建球形点阵，自动确定所需晶胞数。晶胞关于原点对称添加，直到原子数达到或超过指定值。

```orca
--------------------------------------------------------------------------------
Building SuperCell
--------------------------------------------------------------------------------

SuperCell target        : >= 5000 atoms

Generating spherical lattice
----------------------------
  Target atoms          : 5000
  Unit cell atoms       : 24
  Minimum unit cells    : 208
  Spherical unit cells  : 231
  Total atoms           : 5544

Central lattice cell    : (  0,   0,   0)
  Total atoms           : 5544

Writing XYZ file: NaClO4.cif_5000.xyz
```

#### 分子晶体

对于分子晶体，往往需要避免超胞边界截断分子中的化学键。`DoMolecularFragments true` 启用预处理步骤，重新分配原子的位置，尽可能保全分子内的成键连接。这样可在生成的晶胞内保留完整分子，避免分子被超胞边界分割。

以下列苯的最简 CIF 文件为例（为便于教学，根据 {cite}`Katrusiak2010Benzene` 简化而成）：

```
_symmetry_space_group_name_Hall  '-P 2ybc'
_cell_angle_alpha                90.00
_cell_angle_beta                 110.55
_cell_angle_gamma                90.00
_cell_length_a                   5.522
_cell_length_b                   5.439
_cell_length_c                   7.672
loop_
_atom_site_label
_atom_site_type_symbol
_atom_site_fract_x
_atom_site_fract_y
_atom_site_fract_z
C1 C -0.2568 -0.0180 -0.1130
H1 H -0.4295 -0.0291 -0.1896
C2 C -0.0797 -0.2000 -0.1205
H2 H -0.1333 -0.3340 -0.2001
C3 C -0.1738  0.1750  0.0073
H3 H -0.2930  0.2929  0.0125
```

随后可用以下输入生成一个最简 `2x2x2` 超胞：

```orca
%crystalprep
  DoCIF true
  InputCIF "benzene.cif"
  DoSuperCell True
  SCDimension "2x2x2"
  DoMolecularFragments true
end
```

{numref}`fig:ncrystalprep-ucmolfrag` 比较了未启用 `DoMolecularFragments`（左）与启用 `DoMolecularFragments true` 时生成的晶胞。启用后，程序将部分原子移至晶胞边界另一侧，尽可能保全分子内的成键连接。

(fig:ncrystalprep-ucmolfrag)=
:::{figure} ../../images/ncrystalprep-ucmolfrag.*
苯的晶胞。左图直接处理 CIF 生成，右图使用 `DoMolecularFragments true` 生成。
:::

{numref}`fig:ncrystalprep-scmolfrag` 给出了未启用 `DoMolecularFragments`（左）和启用 `DoMolecularFragments true`（右）时生成的 2x2x2 超胞。左图以蓝色标出被超胞边界截断的苯分子。

(fig:ncrystalprep-scmolfrag)=
:::{figure} ../../images/ncrystalprep-scmolfrag.*
苯的 2x2x2 超胞。左图直接处理 CIF 生成，右图使用 `DoMolecularFragments true` 生成。
:::


### 构建嵌入团簇

生成超胞后，可用 `orca_crystalprep` 将原子分配到多尺度计算所需的各个区域。`orca_crystalprep` 区分五种区域：`QCAtoms`、`HFAtoms`、`ECPAtoms`、`PCAtoms` 和 `PC2Atoms`。

1. `QCAtoms` 区：采用所选电子结构方法处理的原子。
2. `HFAtoms` 区：以 Hartree-Fock 水平描述的原子，在量子团簇与嵌入环境之间形成过渡区。
3. `ECPAtoms` 区：采用有效芯势（ECP）表示的原子，用于防止电子密度向周围的点电荷区泄漏。
4. `PCAtoms` 区：以点电荷表示的原子，用于再现晶体环境的长程静电贡献。
5. `PC2Atoms` 区：未分入上述区域的剩余原子，也用点电荷表示。

:::{Note}
若未指定 `PCAtoms` 区，所有剩余原子将自动归入 `PCAtoms`，并省略 `PC2Atoms` 区。
:::

#### 手动分配

第一种分区方式是在输入中明确指定原子在超胞中的索引。例如：

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
  DoSuperCell true
  SuperCellAtoms 5000
  DoEmbedding true
  NQCAtoms 4
  QCAtoms 0,1,2,3
  NHFAtoms 5
  HFAtoms 4,5,6,7,8
  NECPAtoms 7
  ECPAtoms 9,10,11,12,13,14,15
  NPCAtoms 13
  PCAtoms 16,17,18,19,20,21,22,23,24,25,26,27,28
end
```

此输入将索引为 0 至 3 的原子分入 `QC` 区，并将其坐标写入 `.cif_5000_QC.xyz`。类似地，索引为 4 至 8、9 至 15 和 16 至 28 的原子分别归入 HF、ECP 和 PC 区，并写入相应的 `.cif_5000_HF.xyz`、`.cif_5000_ECP.xyz` 和 `.cif_5000_PC.xyz` 文件。

其余原子（本例中索引为 29 至 5543）自动归入 `PC2` 区并写入 `.cif_5000_PC2.xyz`。

```orca
--------------------------------------------------------------------------------
Generating Embedding Cluster Input
--------------------------------------------------------------------------------

Assigning QC Cluster List              ... done.

Embedding layers
----------------
  QC atoms  : 4
  HF atoms  : 5
  ECP atoms : 7
  PC atoms  : 13

...

Writing Cluster XYZ Files
-------------------------
  Writing QC XYZ file  : NaClO4.cif_5000_QC.xyz
  Writing HF XYZ file  : NaClO4.cif_5000_HF.xyz
  Writing ECP XYZ file : NaClO4.cif_5000_ECP.xyz
  Writing PC XYZ file  : NaClO4.cif_5000_PC.xyz
  Writing PC2 XYZ file : NaClO4.cif_5000_PC2.xyz

```

#### 按层划分

第二种方法是将超胞分层，以此划分嵌入区域。启用 `DoEmbedding true` 后，设置 `DoLayers true` 即可让程序沿径向自动分层，直至所有原子均有归属。

程序随后根据 `QCLayers`、`HFLayers`、`ECPLayers` 和 `PCLayers` 分别指定的层数，将各层原子分配到相应区域。未分入这些区域的原子归入 `PC2` 区。

首先须选定一个原子作为团簇中心。默认选取最靠近超胞几何中心的原子。也可在输入文件中加入 `ShiftOrigin true` 和 `ChosenAtom atom_index` 来指定中心原子。

每一层包含所选中心给定半径范围内尚未归入内层的全部原子。

第一层的半径为 0.1 Å，以确保其中只有选定的中心原子。后续各层的半径按以下两种准则之一增加：

1. 固定半径增量，由输入文件中的 `RadIncCutLayers` 指定。
2. 体积递增准则：根据超胞几何结构确定目标体积，并由此计算半径。体积分数由 `CellVolumeFraction` 指定，再乘以层号。

:::{Note}
分层时产生的空层将被丢弃。
:::

例如，以下输入生成 8 层，分别保存在 `.cif_5000_*.xyz` 文件中：

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
  DoSuperCell true
  SuperCellAtoms 5000
  DoEmbedding true
  DoLayers true
  QCLayers 2
  HFLayers 1
  ECPLayers 3
  PCLayers 1
end
```

最内侧的 2 层分入 `QC` 区，第 3 层分入 `HF` 区，随后 3 层分入 `ECP` 区，再下一层分入 `PC` 区。最后一层的全部剩余原子分入 `PC2` 区。

```orca
--------------------------------------------------------------------------------
Generating Embedding Cluster Input
--------------------------------------------------------------------------------


Embedding layers
----------------
  QC layers  : 2
  HF layers  : 1
  ECP layers : 3
  PC layers  : 1

Cluster origin
--------------
  XYZ center             : 4.650, 2.900, 3.700
  Closest atom to center : O (1848) 5.394, 2.616, 2.250
  Shifted origin         : 5.394, 2.616, 2.250

Creating Layers
---------------
Layer generation method: SuperCell volume fraction
  SuperCell volume  : 92205.960000
  Volume fraction   : 1.000000

Automatic layer generation
--------------------------
  Number of layers  : 8

  Writing layer XYZ files
  -----------------------
    Writing Layer 0 : NaClO4.cif_5000_0.xyz
    Writing Layer 1 : NaClO4.cif_5000_1.xyz
    Writing Layer 2 : NaClO4.cif_5000_2.xyz
    Writing Layer 3 : NaClO4.cif_5000_3.xyz
    Writing Layer 4 : NaClO4.cif_5000_4.xyz
    Writing Layer 5 : NaClO4.cif_5000_5.xyz
    Writing Layer 6 : NaClO4.cif_5000_6.xyz
    Writing Layer 7 : NaClO4.cif_5000_7.xyz

...

Writing Cluster XYZ Files
-------------------------
  Writing QC XYZ file  : NaClO4.cif_5000_QC.xyz
  Writing HF XYZ file  : NaClO4.cif_5000_HF.xyz
  Writing ECP XYZ file : NaClO4.cif_5000_ECP.xyz
  Writing PC XYZ file  : NaClO4.cif_5000_PC.xyz
  Writing PC2 XYZ file : NaClO4.cif_5000_PC2.xyz
```

#### 以预定义的 QC 原子为起点分层

也可以先指定一组 `QC` 原子，再进行分层。此时，每个原子的距离取其到最近 `QC` 原子的距离，无须指定单个中心原子。所有预定义的 `QC` 原子到最近 `QC` 原子的距离均为零，因而都归入第一层。

与常规分层相同，层的边界可按固定半径增量（`RadIncCutLayers`）或体积递增准则生成。后一种情况下，参考体积由预定义 `QC` 原子的空间分布确定。

例如，下列输入使用预定义的 `QC` 团簇，并通过逐层扩展生成其余嵌入区域：

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
  DoSuperCell true
  SuperCellAtoms 5000
  DoEmbedding true
  DoLayers true
  NQCAtoms 5
  QCAtoms 924, 1848, 3696, 3234, 4620
  QCLayers 2
  HFLayers  1
  ECPLayers 3
  PCLayers 1
  RadIncCutLayers 3.0
end
```

本例的第一层包含五个预定义的 `QC` 原子（924、1848、3696、3234 和 4620）。第二层包含到该 `QC` 团簇的最小距离小于 3.1 Å 的其余原子。这两层共同构成 `QC` 区（`QCLayers 2`）。随后按 3.0 Å 的半径增量（`RadIncCutLayers 3.0`）逐层向外扩展，划分其余嵌入区域。

也可不逐一列出原子索引，而是设置 `LoadQCCluster true`，并通过 `InputQCXYZ` 指定一个已对齐的 XYZ 几何结构文件，从中读入 `QC` 原子。以下 `Ref.xyz` 文件可得到与上例相同的 `QC` 区：


```
  5

 O        5.3940       0.2842       2.2496
 Cl       5.2824       1.4500       1.4208
 O        4.0083       1.4500       0.7622
 O        6.3705       1.4500       0.4884
 O        5.3940       2.6158       2.2496
```

下面的输入文件生成的 `QC` 区等同于手动指定 `QCAtoms 924, 1848, 3696, 3234, 4620`。

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
  DoSuperCell true
  SuperCellAtoms 5000
  DoEmbedding true
  DoLayers true
  LoadQCCluster true
  InputQCXYZ "Ref.xyz"
  QCLayers 2
  HFLayers  1
  ECPLayers 3
  PCLayers 1
  RadIncCutLayers 3.0
end
```

#### AutoQC

对于含中心原子及其简单配体的晶体，`orca_crystalprep` 从 ORCA 7.0 起提供自动化方法，可在处理 CIF 和生成超胞时生成 `QC` 和 `ECP` 区。

使用该方法时，须通过一个或多个 `NewQCCenter` 块定义 `QC` 中心。每个块指定待选中心原子的元素及数目，以及用于识别所需局部环境的配位原子和配位要求。

通用格式如下：

```orca
NewQCCenter atom_symbol number_of_centers
  Coordination atom_symbol number_of_ligands optional_distance_threshold
end
```

输入可包含多个 `NewQCCenter` 块，每个块可包含任意多个 `Coordination` 条目。

例如：

1. 查找 170 个 $\mathrm{ClO_4}$ 单元，要求每个氯原子周围有四个配位氧原子，且 Cl-O 距离 ≤ 1.5 Å：

```orca
NewQCCenter Cl 170
  Coordination O 4 1.5
end
```

2. 也可显式列出四个配位原子，定义相同的 $\mathrm{ClO_4}$ 环境：

```orca
NewQCCenter Cl 170
  Coordination O 1 1.5
  Coordination O 1 1.5
  Coordination O 1 1.5
  Coordination O 1 1.5
end
```

3. 查找 20 个 $\mathrm{ClO_4}$ 单元，按共价半径确定 Cl-O 成键距离：

```orca
NewQCCenter Cl 20
  Coordination O 4
end
```

4. 同时查找 73 个按共价半径识别的 $\mathrm{ClO_4}$ 单元和 10 个 Na-O 距离 ≤ 5.5 Å 的 $\mathrm{NaO_2}$ 单元：

```orca
NewQCCenter Cl 73
  Coordination O 4 
end

NewQCCenter Na 10
  Coordination O 2 5.5
end
```

:::{Note}
- 若指定多个 `QC` 中心定义，不同中心所选的原子可能重叠，相应的原子列表不一定互斥。
- 配体按 `Coordination` 条目的顺序分配。因此，若同一种配位元素采用不同的距离阈值，应先列出较短的距离。
:::

5. 若仅需指定 10 个钠原子，不对配体配位作要求，可用：

```orca
NewQCCenter Na 10 end
```

##### AutoECP

定义至少一个 `NewQCCenter` 块后，使用 `AutoECPLayer N` 即可生成 ECP 区。将 `QC` 原子沿每个晶格方向最多平移 `N` 个晶胞，所得体积范围内的所有原子均纳入考虑。

此外，`ExtendAutoECPLayer` 可将与已有 ECP 区原子共价成键的原子一并纳入（例如在 $\mathrm{NaClO_4}$ 算例中补入与 Cl 中心成键的 O 原子）。

:::{Note}
`ExtendAutoECPLayer` 用于补齐小配体中遗漏的原子。对于大型共价体系，应避免使用此选项，否则可能将超胞中的很大一部分都纳入 ECP 区。
:::

{numref}`fig:ncrystalprep-autoecp` 示意了用以下输入生成各区域的过程：

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
  DoSuperCell true
  SuperCellAtoms 5000
  DoEmbedding true
  NewQCCenter Cl 2
    Coordination O 4 1.5
  end
  AutoECPLayer 1
  ExtendAutoECPLayer true
end
```

首先生成晶胞。{numref}`fig:ncrystalprep-autoecp` a) 中的黄色原子构成所得晶胞，其中有些 $\mathrm{ClO_4}$ 单元跨越晶胞边界。接着，`NewQCCenter` 根据指定的配位准则查找两个 $\mathrm{ClO_4}$ 单元。选中的 Cl 中心属于该晶胞，在 {numref}`fig:ncrystalprep-autoecp` b) 中以绿色标出。注意，与 Cl 成键的一个氧原子位于晶胞之外。

接着，`AutoECPLayer 1` 将两个 `QC` 区的 $\mathrm{ClO_4}$ 单元沿各晶格方向平移 ±1 个晶胞，将所得体积范围内的原子纳入 `ECP` 区，如 {numref}`fig:ncrystalprep-autoecp` c) 所示。最后，`ExtendAutoECPLayer true` 补入与 ECP 区成键但先前遗漏的原子，在 {numref}`fig:ncrystalprep-autoecp` d) 中以紫色标出。其余未分入 `QC` 或 `ECP` 区的原子构成 `PC` 区，在 {numref}`fig:ncrystalprep-autoecp` e) 中以透明方式显示。

(fig:ncrystalprep-autoecp)=
:::{figure} ../../images/ncrystalprep-autoecp.*
$\mathrm{NaClO_4}$ 的 2x2x2 超胞。左图直接由 CIF 文件生成，右图使用 `DoMolecularFragments true` 生成。
:::

:::{Note}
将原子分配到各区后，`Reorder` 关键词（默认启用）重新编排原子索引：先列出 `QC` 原子，随后依次为 `HF`、`ECP`、`PC` 和 `PC2` 原子。
:::


### 准备输入文件

`orca_crystalprep` 可为以下三类计算生成输入文件和辅助文件：

1. [`MOL-CRYSTAL-QMMM`](sec:multiscalesimulations.mol-cryst-qmmm)：用量子力学方法处理中心原子组，其他原子作为该量子区的周期性副本。

2. [`IONIC-CRYSTAL-QMMM`](sec:multiscalesimulations.ionic-cryst-qmmm)：按前述方法将体系划分为嵌入区域，采用分子力学方法处理 `PC` 和 `PC2` 区的原子。

3. `simple input` 准备模式：生成点电荷文件，并指定 `ECP` 和 `HF` 区。

#### QC 区的电荷与自旋多重度

完成体系分区后，必须确定 `QC` 区的总电荷与自旋多重度，才能生成输入文件。

`orca_crystalprep` 可根据 CIF 文件中的氧化态和自旋信息自动指定原子电荷与自旋。为此，`_atom_site` 循环必须为每个原子提供一个 `_atom_site_label` 条目：

```orca
loop_
_atom_site_type_symbol
_atom_site_label
_atom_site_fract_x
_atom_site_fract_y
_atom_site_fract_z
Na Na1 0.319 0.750 0.332
Cl Cl1 0.568 0.250 0.192
O  O1 0.580 0.451 0.304
O  O1 0.431 0.250 0.103
O  O1 0.685 0.250 0.066
```

随后可在 `_atom_type_` 循环中定义原子类型。`orca_crystalprep` 使用 `_atom_type_oxidation_number` 指定原子电荷，并使用 ORCA 专用的 `_atom_type_spin` 条目指定原子自旋值。

```orca
loop_
_atom_type_symbol
_atom_type_description
_atom_type_oxidation_number
_atom_type_spin
Na Na1 +1.0 0.0
Cl Cl1 7.0 0.0
O  O1 -2.00 0.0
```

若 CIF 文件没有 `_atom_type` 部分，也可在 `orca_crystalprep` 输入文件中通过 `Types` 块直接定义原子类型：

```orca
Types
  _atom_type_symbol "_atom_type_description" _atom_type_charge _atom_type_spin
end
```

例如：

```orca
Types
  Na  "Na1"     1.0   0.0
  Cl  "Cl1"    -1.0   0.0
  O   "O0"      0.0   1.0
  O   "O-1"    -1.0   0.5
  O   "O-2"    -2.0   0.0
  Cu  "Cu+2"    2.0   0.5
  Ni  "Ni+3"    3.0   1.5
  Fe  "Fe+3"    3.0   2.5
  Fe  "Fe2a"    2.0   2.0
  Fe  "Fe2b"    2.0  -2.0
end
```

根据氧化态和自旋信息，`orca_crystalprep` 自动估算 `QC` 区的总电荷与自旋多重度。

也可通过 `QCCharge` 和 `QCMult` 显式指定 `QC` 区的电荷与多重度。

#### 分子晶体

就 `orca_crystalprep` 的输入要求而言，分子晶体方案最简单，因为无须生成嵌入层。

此方案将整个晶胞指定为 `QC` 区，超胞中的其他分子均视为该 `QC` 区的周期性副本。`DoMolecularFragments true` 在这里尤其有用，它能尽量保全 `QC` 晶胞内的化学键，避免分割分子。

对于苯的算例，采用此方案时，`orca_crystalprep` 会生成一个 `.MCQMMM.inp` 文件，可与生成的超胞 `.xyz` 几何结构文件配合使用。

```orca
%crystalprep
  DoCIF true
  InputCIF "benzene.cif"
  DoSuperCell true
  SuperCellAtoms 5000
  DoMolecularFragments true
  DoMCQMMMInput true
end
```

生成的输入将中心晶胞中的原子作为 QM 区：

```orca
!Mol-Crystal-QMMM
#Include Method


%qmmm
#--------Define the Cluster---------
NUnitCellAtoms  24
QMAtoms {0:23} end
#--------Charge Convergence---------
CONV_Charges false
ENFORCETOTALCHARGE true
CHARGE_TOTAL    0
PrintLevel 4
end
#-----------------------------------

*xyzfile  0  1 benzene.cif_5000.xyz
```

#### 离子晶体 QM/MM

对于 [IONIC-CRYSTAL-QMMM](sec:multiscalesimulations.ionic-cryst-qmmm) 方案，按上述步骤生成嵌入区，因此必须设置 `DoEmbedding true` 并指定 `QC` 区的层。

随后可指定如何将生成的各层分入 `QC`、`HF`、`ECP`、`PC` 和 `PC2` 区，以及用于描述 `HF` 和 `ECP` 区电子结构的方式。

离子晶体 QM/MM 计算需要力场。力场保存在 `*.prms` 文件中，并配有相应的 `.metainfo` 文件，详见 {ref}`sec:multiscalesimulations.qmmm.orca`。`orca_crystalprep` 通过运行 `orca_mm -makeff` 自动生成这些文件，同时为 `PC` 和 `PC2` 区分配点电荷。

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
  DoSuperCell true
  SuperCellAtoms 5000

  NewQCCenter Cl 2
    Coordination O 4 1.5
  end

  AutoECPLayer 3
  ExtendAutoECPLayer true

  DoEmbedding true
  DoICQMMMInput true
end
```

这里，`orca_crystalprep` 生成一个 `.ORCAFF.prms` 拓扑文件，以及一个记录各区原子归属的 `.pdb` 文件。

```orca
!Ionic-Crystal-QMMM
#Include Method


%qmmm
#--------Define the Cluster---------
ORCAFFFilename= "NaClO4.cif_5000.ORCAFF.prms"
Use_QM_InfoFromPDB true
Use_QM3_InfoFromPDB true
ECPLayerECP= "SDD"
#--------Charge Convergence---------
CONV_Charges false
ENFORCETOTALCHARGE true
CHARGE_TOTAL    0
PrintLevel 4
end
#-----------------------------------

*pdbfile -2  1 NaClO4.cif_5000.pdb
```

PDB 文件中纳入哪些区域由下列 `orca_crystalprep` 输入关键词控制：

```orca
SetHFAtoms true
SetECPAtoms true
SetPCAtoms true
SetPC2Atoms true
```

可用以下设置选择分配给 `HF` 和 `ECP` 区的基组和 `ECP`：

```orca
HFLayerGTO "GTOName"
HFLayerECP "ECPName"
ECPLayerECP "ECPName"
```

启用 `EnforceTotalCharge true` 选项后，离子晶体 QM/MM 方案可在内部处理电中性条件。

#### 简单输入

使用 `DoSimpleInput` 时，`orca_crystalprep` 根据 CIF 文件或自身输入中定义的原子类型，为 `PC` 和 `PC2` 区分配电荷，生成点电荷表示。`QC`、`HF` 和 `ECP` 区直接写入生成的输入文件。

完成初始电荷分配后，可修改电荷以补偿 `QC` 区的总电荷。启用电荷中和功能即可进行此项校正。

##### 电荷中和

设置 `Neutralize true` 时，`NeutralizingRegion` 指定调整哪些原子的电荷来补偿 `QC` 电荷。

选择 `NeutralizingRegion AllAtoms` 时，将调整除 `QC` 和 `HF` 区以外的所有原子的电荷，以补偿 `QC` 电荷。选择 `NeutralizingRegion PC2Atoms` 时，只调整 `PC2` 区原子。若未定义 `PC2` 区，则自动使用 `AllAtoms` 选项。

`NeutralizingScheme` 决定如何在所选原子之间分配电荷校正量。

`NeutralizingScheme SCALEQ`（默认）分别缩放正、负电荷：正电荷乘以 `(1.0 + α)`，负电荷乘以 `(1.0 - α)`，其中 α 由电中性条件确定。

`NeutralizingScheme SHIFTQ` 给所选中和区域内的每个原子加上相同的电荷校正量 `ΔQ`，使体系达到电中性。

例如：

```orca
%crystalprep
  DoCIF true
  InputCIF "NaClO4.cif"
  DoSuperCell true
  SuperCellAtoms 5000

  NewQCCenter Cl 2
    Coordination O 4 1.5
  end

  AutoECPLayer 3
  ExtendAutoECPLayer true

  DoEmbedding true
  QCCharge -2
  QCMult 1.0

  DoSimpleInput true
  NeutralizingRegion AllAtoms
end
```

电荷中和后，`orca_crystalprep` 生成点电荷文件，以及包含 `QC` 和 `ECP` 区的相应 ORCA 输入文件。

上例生成一个含 3872 个点电荷的 `.xyz.pc` 文件：

```orca
3872
1.000000 -6.333300 10.150000 -4.943200
1.000000 -15.633300 4.350000 -4.943200
1.000000 -15.633300 4.350000 9.856800
1.000000 -15.633300 10.150000 2.456800
1.000000 -6.333300 4.350000 -12.343200
1.000000 -6.333300 4.350000 17.256800
1.000000 -6.333300 15.950000 2.456800
1.000000 2.966700 10.150000 -12.343200
1.000000 2.966700 15.950000 -4.943200
1.000000 -15.633300 -1.450000 -4.943200
1.000000 -15.633300 -1.450000 9.856800
1.000000 -15.633300 10.150000 -4.943200
1.000000 -15.633300 10.150000 9.856800
1.000000 -6.333300 -7.250000 -4.943200
1.000000 -6.333300 -7.250000 9.856800
1.000000 -6.333300 -1.450000 -12.343200
...
```

此外还会生成一个 `.Simple.inp` 文件，其中包含 `QC` 区及归入 `ECP` 区的原子，并引用 `PC` 电荷文件。

```orca
#!Include Method


%pointcharges "NaClO4.cif_5000_PC.xyz.pc"


*xyz -2  1
Cl 5.282400 1.450000 1.420800
Cl 8.667600 4.350000 5.120800
O  5.394000 2.615800 2.249600
O  8.556000 3.184200 5.949600
O  5.394000 0.284200 2.249600
O  8.556000 5.515800 5.949600
O  4.008300 1.450000 0.762200
O  9.941700 4.350000 4.462200
O  6.370500 1.450000 0.488400
O  7.579500 4.350000 4.188400
Na> 1.0 2.966700 4.350000 2.456800 NewECP "SDD" end
Na> 1.0 -6.333300 4.350000 2.456800 NewECP "SDD" end
Na> 1.0 2.966700 -1.450000 2.456800 NewECP "SDD" end
Na> 1.0 2.966700 4.350000 -4.943200 NewECP "SDD" end
Na> 1.0 2.966700 4.350000 9.856800 NewECP "SDD" end 
Na> 1.0 2.966700 10.150000 2.456800 NewECP "SDD" end
Na> 1.0 12.266700 4.350000 2.456800 NewECP "SDD" end
Na> 1.0 -6.333300 -1.450000 2.456800 NewECP "SDD" end
Na> 1.0 -6.333300 4.350000 -4.943200 NewECP "SDD" end
...
```

### 处理 XYZ 超胞

除了从 CIF 结构生成输入文件，还可设置 `DoXYZ true` 并用 `InputXYZ` 指定文件名，处理含有预先生成的超胞的 XYZ 文件。

```orca
%crystalprep
  DoXYZ true
  InputXYZ "4501704.xyz"
end
```

处理 XYZ 超胞时，依赖晶胞参数的功能不可用，但仍可将超胞划分为嵌入层和区域。

由于 XYZ 文件不含原子标签和晶体学位点信息，分配电荷和中和电荷时按原子序数指定原子类型。因此，氧化态和自旋值只能按元素定义。


(sec:utilities.crystalprep.keywords)=
### 输入关键词

:::{tabularcolumns} \Y{0.20}\Y{0.10}\Y{0.15}\Y{0.55}
:::
(tab:utilitiesvisualization.utilities.crystalprep.spacegroupsymbols)=
:::{flat-table} `orca_crystalprep` 用于识别晶体空间群的 Hall 符号和 Hermann-Mauguin 符号。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 空间群编号
  - Hall 符号
  - Hermann-Mauguin 符号
* - 1
  - `A 1`, `B 1`, `C 1`, `I 1`, `F 1`, `P 1`
  - `A1`, `B1`, `C1`, `I1`, `F1`, `P1`
* - 2
  - `-A 1`, `-B 1`, `-C 1`, `-I 1`, `-F 1`, `-P 1`
  - `A-1`, `B-1`, `C-1`, `I-1`, `F-1`, `P-1`
* - 3
  - `P 2y`, `P 2`, `P 2x`
  - `P121`, `P112`, `P211`
* - 4
  - `P 2yb`, `P 2c`, `P 2xa`
  - `P1211`, `P1121`, `P2111`
* - 5
  - `C 2y`, `A 2y`, `I 2y`, `A 2`, `B 2`, `I 2`, `B 2x`, `C 2x`, `I 2x`, `F 2`, `F 2x`, `F 2y`
  - `C121`, `A121`, `I121`, `A112`, `B112`, `I112`, `B211`, `C211`, `I211`, `F112`, `F211`, `F121`
* - 6
  - `P -2y`, `P -2`, `P -2x`
  - `P1m1`, `P11m`, `Pm11`
* - 7
  - `P -2yc`, `P -2yac`, `P -2ya`, `P -2a`, `P -2ab`, `P -2b`, `P -2xb`, `P -2xbc`, `P -2xc`
  - `P1c1`, `P1n1`, `P1a1`, `P11a`, `P11n`, `P11b`, `Pb11`, `Pn11`, `Pc11`
* - 8
  - `C -2y`, `A -2y`, `I -2y`, `A -2`, `B -2`, `I -2`, `B -2x`, `C -2x`, `I -2x`, `F -2`, `F -2x`, `F -2y`
  - `Cm`, `Cm:b1`, `Cmb1`, `C1m1`, `Cm:b2`, `Cmb2`, `A1m1`, `Cm:b3`, `Cmb3`, `I1m1`, `Im`, `Cm:c1`, `Cmc1`, `A11m`, `Cm:c2`, `Cmc2`, `B11m`, `Bm`, `Cm:c3`, `Cmc3`, `I11m`, `Cm:a1`, `Cma1`, `Bm11`, `Cm:a2`, `Cma2`, `Cm11`, `Cm:a3`, `Cma3`, `Im11`, `F11m`, `Fm11`, `F1m1`
* - 9
  - `C -2yc`, `A -2yac`, `A -2yab`, `I -2ya`, `A -2ya`, `C -2ybc`, `C -2yac`, `I -2yc`, `A -2a`, `B -2bc`, `B -2ab`, `I -2b`, `B -2b`, `A -2ac`, `A -2ab`, `I -2a`, `B -2xb`, `C -2xbc`, `C -2xac`, `I -2xc`, `C -2xc`, `B -2xbc`, `B -2xab`, `I -2xb`, `F -2d`, `F -2yd`, `F -2xd`
  - `Cc`, `Cc:b1`, `Ccb1`, `C1c1`, `Cc:b2`, `Ccb2`, `A1n1`, `Cc:b3`, `Ccb3`, `I1a1`, `Ia`, `Cc:-b1`, `Cc-b1`, `A1a1`, `Aa`, `Cc:-b2`, `Cc-b2`, `C1n1`, `Cc:-b3`, `Cc-b3`, `I1c1`, `Cc:c1`, `Ccc1`, `A11a`, `Cc:c2`, `B11n`, `Cc:c3`, `Ccc3`, `I11b`, `Ib`, `Cc:-c1`, `Cc-c1`, `B11b`, `Bb`, `Cc:-c2`, `Cc-c2`, `A11n`, `Cc:-c3`, `Cc-c3`, `I11a`, `Cc:a1`, `Cca1`, `Bb11`, `Cc:a2`, `Cca2`, `Cn11`, `Cc:a3`, `Cca3`, `Ic11`, `Cc:-a1`, `Cc-a1`, `Cc11`, `Cc:-a2`, `Cc-a2`, `Bn11`, `Cc:-a3`, `Cc-a3`, `Ib11`, `F11d`, `F1d1`, `Fd11`
* - 10
  - `-P 2y`, `-P 2`, `-P 2x`
  - `P2/m`, `P2/m:b`, `P2/mb`, `P12/m1`, `P2/m:c`, `P2/mc`, `P112/m`, `P2/m:a`, `P2/ma`, `P2/m11`
* - 11
  - `-P 2yb`, `-P 2c`, `-P 2xa`
  - `P21/m`, `P21/m:b`, `P21/mb`, `P121/m1`, `P21/m:c`, `P21/mc`, `P1121/m`, `P21/m:a`, `P21/ma`, `P21/m11`
* - 12
  - `-C 2y`, `-A 2y`, `-I 2y`, `-A 2`, `-B 2`, `-I 2`, `-B 2x`, `-C 2x`, `-I 2x`, `-F 2`, `-F 2x`, `-F 2y`
  - `C2/m`, `C2/m:b1`, `C2/mb1`, `C12/m1`, `C2/m:b2`, `C2/mb2`, `A12/m1`, `A2/m`, `C2/m:b3`, `C2/mb3`, `I12/m1`, `I2/m`, `C2/m:c1`, `C2/mc1`, `A112/m`, `C2/m:c2`, `C2/mc2`, `B112/m`, `B2/m`, `C2/m:c3`, `C2/mc3`, `I112/m`, `C2/m:a1`, `C2/ma1`, `B2/m11`, `C2/m:a2`, `C2/ma2`, `C2/m11`, `C2/m:a3`, `C2/ma3`, `I2/m11`, `F112/m`, `F2/m11`, `F12/m1`
* - 13
  - `-P 2yc`, `-P 2yac`, `-P 2ya`, `-P 2a`, `-P 2ab`, `-P 2b`, `-P 2xb`, `-P 2xbc`, `-P 2xc`
  - `P2/c`, `P2/c:b1`, `P2/cb1`, `P12/c1`, `P2/c:b2`, `P2/cb2`, `P12/n1`, `P2/n`, `P2/c:b3`, `P2/cb3`, `P12/a1`, `P2/a`, `P2/c:c1`, `P2/cc1`, `P112/a`, `P2/c:c2`, `P2/cc2`, `P112/n`, `P2/c:c3`, `P2/cc3`, `P112/b`, `P2/b`, `P2/c:a1`, `P2/ca1`, `P2/b11`, `P2/c:a2`, `P2/ca2`, `P2/n11`, `P2/c:a3`, `P2/ca3`, `P2/c11`
* - 14
  - `-P 2ybc`, `-P 2yn`, `-P 2yab`, `-P 2ac`, `-P 2n`, `-P 2bc`, `-P 2xab`, `-P 2xn`, `-P 2xac`, `-B 2ybc`
  - `P21/c`, `P21/c:b1`, `P21/cb1`, `P121/c1`, `P21/c:b2`, `P21/cb2`, `P121/n1`, `P21/n`, `P21/c:b3`, `P21/cb3`, `P121/a1`, `P21/a`, `P21/c:c1`, `P21/cc1`, `P1121/a`, `P21/c:c2`, `P21/cc2`, `P1121/n`, `P21/c:c3`, `P21/cc3`, `P1121/b`, `P21/b`, `P21/c:a1`, `P21/ca1`, `P21/b11`, `P21/c:a2`, `P21/ca2`, `P21/n11`, `P21/c:a3`, `P21/ca3`, `P21/c11`, `B121/c1`
* - 15
  - `-C 2yc`, `-A 2yac`, `-A 2yab`, `-I 2ya`, `-A 2ya`, `-C 2ybc`, `-C 2yac`, `-I 2yc`, `-A 2a`, `-B 2bc`, `-B 2ab`, `-I 2b`, `-B 2b`, `-A 2ac`, `-A 2ab`, `-I 2a`, `-B 2xb`, `-C 2xbc`, `-C 2xac`, `-I 2xc`, `-C 2xc`, `-B 2xbc`, `-B 2xab`, `-I 2xb`, `F 2ycuw -1c`
  - `C2/c`, `C2/c:b1`, `C2/cb1`, `C12/c1`, `C2/c:b2`, `C2/cb2`, `A12/n1`, `A2/n`, `C2/c:b3`, `C2/cb3`, `I12/a1`, `I2/a`, `C2/c:-b1`, `C2/c-b1`, `A12/a1`, `A2/a`, `C2/c:-b2`, `C2/c-b2`, `C12/n1`, `C2/c:-b3`, `C2/c-b3`, `I12/c1`, `I2/c`, `C2/c:c1`, `C2/cc1`, `A112/a`, `C2/c:c2`, `C2/cc2`, `B112/n`, `B2/n`, `C2/c:c3`, `C2/cc3`, `I112/b`, `I2/b`, `C2/c:-c1`, `C2/c-c1`, `B112/b`, `B2/b`, `C2/c:-c2`, `C2/c-c2`, `A112/n`, `C2/c:-c3`, `C2/c-c3`, `I112/a`, `C2/c:a1`, `C2/ca1`, `B2/b11`, `C2/c:a2`, `C2/ca2`, `C2/n11`, `C2/c:a3`, `C2/ca3`, `I2/c11`, `C2/c:-a1`, `C2/c-a1`, `C2/c11`, `C2/c:-a2`, `C2/c-a2`, `B2/n11`, `C2/c:-a3`, `C2/c-a3`, `I2/b11`, `F12/d1`
* - 16
  - `P 2 2`
  - `P222`
* - 17
  - `P 2c 2`, `P 2a 2a`, `P 2 2b`
  - `P2221`, `P2122`, `P2212`
* - 18
  - `P 2 2ab`, `P 2bc 2`, `P 2ac 2ac`
  - `P21212`, `P22121`, `P21221`
* - 19
  - `P 2ac 2ab`
  - `P212121`
* - 20
  - `C 2c 2`, `A 2a 2a`, `B 2 2b`
  - `C2221`, `C2221S`, `A2122`, `B2212`
* - 21
  - `C 2 2`, `A 2 2`, `B 2 2`
  - `C222`, `A222`, `B222`
* - 22
  - `F 2 2`
  - `F222`
* - 23
  - `I 2 2`
  - `I222`
* - 24
  - `I 2b 2c`
  - `I212121`
* - 25
  - `P 2 -2`, `P -2 2`, `P -2 -2`
  - `Pmm2`, `P2mm`, `Pm2m`
* - 26
  - `P 2c -2`, `P 2c -2c`, `P -2a 2a`, `P -2 2a`, `P -2 -2b`, `P -2b -2`
  - `Pmc21`, `Pcm21`, `P21ma`, `P21am`, `Pb21m`, `Pm21b`
* - 27
  - `P 2 -2c`, `P -2a 2`, `P -2b -2b`
  - `Pcc2`, `P2aa`, `Pb2b`
* - 28
  - `P 2 -2a`, `P 2 -2b`, `P -2b 2`, `P -2c 2`, `P -2c -2c`, `P -2a -2a`
  - `Pma2`, `Pbm2`, `P2mb`, `P2cm`, `Pc2m`, `Pm2a`
* - 29
  - `P 2c -2ac`, `P 2c -2b`, `P -2b 2a`, `P -2ac 2a`, `P -2bc -2c`, `P -2a -2ab`
  - `Pca21`, `Pbc21`, `P21ab`, `P21ca`, `Pc21b`, `Pb21a`
* - 30
  - `P 2 -2bc`, `P 2 -2ac`, `P -2ac 2`, `P -2ab 2`, `P -2ab -2ab`, `P -2bc -2bc`
  - `Pnc2`, `Pcn2`, `P2na`, `P2an`, `Pb2n`, `Pn2b`
* - 31
  - `P 2ac -2`, `P 2bc -2bc`, `P -2ab 2ab`, `P -2 2ac`, `P -2 -2bc`, `P -2ab -2`
  - `Pmn21`, `Pnm21`, `P21mn`, `P21nm`, `Pn21m`, `Pm21n`
* - 32
  - `P 2 -2ab`, `P -2bc 2`, `P -2ac -2ac`
  - `Pba2`, `P2cb`, `Pc2a`
* - 33
  - `P 2c -2n`, `P 2c -2ab`, `P -2bc 2a`, `P -2n 2a`, `P -2n -2ac`, `P -2ac -2n`
  - `Pna21`, `Pbn21`, `P21nb`, `P21cn`, `Pc21n`, `Pn21a`
* - 34
  - `P 2 -2n`, `P -2n 2`, `P -2n -2n`
  - `Pnn2`, `P2nn`, `Pn2n`
* - 35
  - `C 2 -2`, `A -2 2`, `B -2 -2`
  - `Cmm2`, `A2mm`, `Bm2m`
* - 36
  - `C 2c -2`, `C 2c -2c`, `A -2a 2a`, `A -2 2a`, `B -2 -2b`, `B -2b -2`
  - `Cmc21`, `Ccm21`, `A21ma`, `A21am`, `Bb21m`, `Bm21b`
* - 37
  - `C 2 -2c`, `A -2a 2`, `B -2b -2b`
  - `Ccc2`, `A2aa`, `Bb2b`
* - 38
  - `A 2 -2`, `B 2 -2`, `B -2 2`, `C -2 2`, `C -2 -2`, `A -2 -2`
  - `Amm2`, `Bmm2`, `B2mm`, `C2mm`, `Cm2m`, `Am2m`
* - 39
  - `A 2 -2c`, `A 2 -2b`, `B 2 -2c`, `B 2 -2a`, `B -2c 2`, `B -2a 2`, `C -2b 2`, `C -2a 2`, `C -2b -2b`, `C -2a -2a`, `A -2c -2c`, `A -2b -2b`
  - `Abm2`, `Bma2`, `B2cm`, `C2mb`, `Cm2a`, `Ac2m`
* - 40
  - `A 2 -2a`, `B 2 -2b`, `B -2b 2`, `C -2c 2`, `C -2c -2c`, `A -2a -2a`
  - `Ama2`, `Bbm2`, `B2mb`, `C2cm`, `Cc2m`, `Am2a`
* - 41
  - `A 2 -2ac`, `A 2 -2ab`, `B 2 -2bc`, `B 2 -2ab`, `B -2bc 2`, `B -2ab 2`, `C -2bc 2`, `C -2ac 2`, `C -2bc -2bc`, `C -2ac -2ac`, `A -2ac -2ac`, `A -2ab -2ab`
  - `Aba2`, `Bba2`, `B2cb`, `C2cb`, `C2cb`, `Cc2a`, `Ac2a`
* - 42
  - `F 2 -2`, `F -2 2`, `F -2 -2`
  - `Fmm2`, `F2mm`, `Fm2m`
* - 43
  - `F 2 -2d`, `F -2d 2`, `F -2d -2d`
  - `Fdd2`, `F2dd`, `Fd2d`
* - 44
  - `I 2 -2`, `I -2 2`, `I -2 -2`
  - `Imm2`, `I2mm`, `Im2m`
* - 45
  - `I 2 -2c`, `I -2a 2`, `I -2b -2b`
  - `Iba2`, `I2cb`, `Ic2a`
* - 46
  - `I 2 -2a`, `I 2 -2b`, `I -2b 2`, `I -2c 2`, `I -2c -2c`, `I -2a -2a`
  - `Ima2`, `Ibm2`, `I2mb`, `I2cm`, `Ic2m`, `Im2a`
* - 47
  - `-P 2 2`
  - `Pmmm`, `P2/m2/m2/m`
* - 48
  - `P 2 2 -1n`, `-P 2ab 2bc`
  - `Pnnn`, `Pnnn:1`, `Pnnn1`, `PnnnS`, `Pnnn:2`, `Pnnn2`, `PnnnZ`
* - 49
  - `-P 2 2c`, `-P 2a 2`, `-P 2b 2b`
  - `Pccm`, `Pmaa`, `Pbmb`
* - 50
  - `P 2 2 -1ab`, `-P 2ab 2b`, `P 2 2 -1bc`, `-P 2b 2bc`, `P 2 2 -1ac`, `-P 2a 2c`
  - `Pban`, `Pban:1`, `Pban1`, `PbanS`, `Pban:2`, `Pban2`, `PbanZ`, `Pncb`, `Pncb:1`, `Pncb1`, `PncbS`, `Pncb:2`, `Pncb2`, `PncbZ`, `Pcna`, `Pcna:1`, `Pcna1`, `PcnaS`, `Pcna:2`, `Pcna2`, `PcnaZ`
* - 51
  - `-P 2a 2a`, `-P 2b 2`, `-P 2 2b`, `-P 2c 2c`, `-P 2c 2`, `-P 2 2a`
  - `Pmma`, `Pmmb`, `Pbmm`, `Pcmm`, `Pmcm`, `Pmam`
* - 52
  - `-P 2a 2bc`, `-P 2b 2n`, `-P 2n 2b`, `-P 2ab 2c`, `-P 2ab 2n`, `-P 2n 2bc`
  - `Pnna`, `Pnnb`, `Pbnn`, `Pcnn`, `Pncn`, `Pnan`
* - 53
  - `-P 2ac 2`, `-P 2bc 2bc`, `-P 2ab 2ab`, `-P 2 2ac`, `-P 2 2bc`, `-P 2ab 2`
  - `Pmna`, `Pnmb`, `Pbmn`, `Pcnm`, `Pncm`, `Pman`
* - 54
  - `-P 2a 2ac`, `-P 2b 2c`, `-P 2a 2b`, `-P 2ac 2c`, `-P 2bc 2b`, `-P 2b 2ab`
  - `Pcca`, `Pccb`, `Pbaa`, `Pcaa`, `Pbcb`, `Pbab`
* - 55
  - `-P 2 2ab`, `-P 2bc 2`, `-P 2ac 2ac`
  - `Pbam`, `Pmcb`, `Pcma`
* - 56
  - `-P 2ab 2ac`, `-P 2ac 2bc`, `-P 2bc 2ab`
  - `Pccn`, `Pnaa`, `Pbnb`
* - 57
  - `-P 2c 2b`, `-P 2c 2ac`, `-P 2ac 2a`, `-P 2b 2a`, `-P 2a 2ab`, `-P 2bc 2c`
  - `Pbcm`, `Pcam`, `Pmca`, `Pmab`, `Pbma`, `Pcmb`
* - 58
  - `-P 2 2n`, `-P 2n 2`, `-P 2n 2n`
  - `Pnnm`, `Pmnn`, `Pnmn`
* - 59
  - `P 2 2ab -1ab`, `-P 2ab 2a`, `P 2bc 2 -1bc`, `-P 2c 2bc`, `P 2ac 2ac -1ac`, `-P 2c 2a`
  - `Pmmn`, `Pmmn:1`, `Pmmn1`, `PmmnS`, `Pmmn:2`, `Pmmn2`, `PmmnZ`, `Pnmm`, `Pnmm:1`, `Pnmm1`, `PnmmS`, `Pnmm:2`, `Pnmm2`, `PnmmZ`, `Pmnm`, `Pmnm:1`, `Pmnm1`, `PmnmS`, `Pmnm:2`, `Pmnm2`, `PmnmZ`
* - 60
  - `-P 2n 2ab`, `-P 2n 2c`, `-P 2a 2n`, `-P 2bc 2n`, `-P 2ac 2b`, `-P 2b 2ac`
  - `Pbcn`, `Pcan`, `Pnca`, `Pnab`, `Pbna`, `Pcnb`
* - 61
  - `-P 2ac 2ab`, `-P 2bc 2ac`
  - `Pbca`, `P21/b21/c21/a`, `Pcab`
* - 62
  - `-P 2ac 2n`, `-P 2bc 2a`, `-P 2c 2ab`, `-P 2n 2ac`, `-P 2n 2a`, `-P 2c 2n`
  - `Pnma`, `Pmnb`, `Pbnm`, `Pcmn`, `Pmcn`, `Pnam`
* - 63
  - `-C 2c 2`, `-C 2c 2c`, `-A 2a 2a`, `-A 2 2a`, `-B 2 2b`, `-B 2b 2`
  - `Cmcm`, `Ccmm`, `Amma`, `Amam`, `Bbmm`, `Bmmb`
* - 64
  - `-C 2bc 2`, `-C 2ac 2`, `-C 2bc 2bc`, `-C 2ac 2ac`, `-A 2ac 2ac`, `-A 2ab 2ab`, `-A 2 2ac`, `-A 2 2ab`, `-B 2 2bc`, `-B 2 2ab`, `-B 2bc 2`, `-B 2ab 2`
  - `Cmca`, `Cmce`, `Ccmb`, `Abma`, `Acam`, `Bbcm`, `Bmab`
* - 65
  - `-C 2 2`, `-A 2 2`, `-B 2 2`
  - `Cmmm`, `C2/m2/m2/m`, `Ammm`, `A2/m2/m2/m`, `Bmmm`, `B2/m2/m2/m`
* - 66
  - `-C 2 2c`, `-A 2a 2`, `-B 2b 2b`
  - `Cccm`, `Amaa`, `Bbmb`
* - 67
  - `-C 2b 2`, `-C 2a 2`, `-C 2b 2b`, `-C 2a 2a`, `-A 2c 2c`, `-A 2b 2b`, `-A 2 2c`, `-A 2 2b`, `-B 2 2a`, `-B 2 2c`, `-B 2c 2`, `-B 2a 2`
  - `Cmma`, `Cmmb`, `Abmm`, `Acmm`, `Bmcm`, `Bmam`
* - 68
  - `C 2 2 -1bc`, `C 2 2 -1ac`, `-C 2b 2bc`, `-C 2a 2ac`, `-C 2b 2c`, `-C 2a 2c`, `A 2 2 -1ac`, `A 2 2 -1ab`, `-A 2a 2c`, `-A 2a 2b`, `-A 2ac 2c`, `-A 2ab 2b`, `B 2 2 -1bc`, `B 2 2 -1ab`, `-B 2bc 2b`, `-B 2ab 2b`, `-B 2b 2bc`, `-B 2b 2ab`
  - `Ccca`, `Ccca:1`, `Ccca1`, `CccaS`, `Cccb`, `Cccb:1`, `Cccb1`, `CccbS`, `Ccca:2`, `Ccca2`, `CccaZ`, `Cccb:2`, `Cccb2`, `CccbZ`, `Abaa`, `Abaa:1`, `Abaa1`, `AbaaS`, `Acaa`, `Acaa:1`, `Acaa1`, `AcaaS`, `Abaa:2`, `Abaa2`, `AbaaZ`, `Acaa:2`, `Acaa2`, `AcaaZ`, `Bbcb`, `Bbcb:1`, `Bbcb1`, `BbcbS`, `Bbab`, `Bbab:1`, `Bbab1`, `BbabS`, `Bbcb:2`, `Bbcb2`, `BbcbZ`, `Bbab:2`, `Bbab2`, `BbabZ`
* - 69
  - `-F 2 2`
  - `Fmmm`, `F2/m2/m2/m`
* - 70
  - `F 2 2 -1d`, `-F 2uv 2vw`
  - `Fddd`, `Fddd:1`, `Fddd1`, `FdddS`, `Fddd:2`, `Fddd2`, `FdddZ`
* - 71
  - `-I 2 2`
  - `Immm`, `I2/m2/m2/m`
* - 72
  - `-I 2 2c`, `-I 2a 2`, `-I 2b 2b`
  - `Ibam`, `Imcb`, `Icma`
* - 73
  - `-I 2b 2c`, `-I 2a 2b`
  - `Ibca`, `Icab`
* - 74
  - `-I 2b 2`, `-I 2a 2a`, `-I 2c 2c`, `-I 2 2b`, `-I 2 2a`, `-I 2c 2`
  - `Imma`, `Immb`, `Ibmm`, `Icmm`, `Imcm`, `Imam`
* - 75
  - `P 4`
  - `P4`
* - 76
  - `P 4w`
  - `P41`
* - 77
  - `P 4c`
  - `P42`
* - 78
  - `P 4cw`
  - `P43`
* - 79
  - `I 4`
  - `I4`
* - 80
  - `I 4bw`
  - `I41`
* - 81
  - `P -4`
  - `P-4`
* - 82
  - `I -4`
  - `I-4`
* - 83
  - `-P 4`
  - `P4/m`
* - 84
  - `-P 4c`
  - `P42/m`
* - 85
  - `P 4ab -1ab`, `-P 4a`
  - `P4/n`, `P4/n:1`, `P4/n1`, `P4/nS`, `P4/n:2`, `P4/n2`, `P4/nZ`
* - 86
  - `P 4n -1n`, `-P 4bc`
  - `P42/n`, `P42/n:1`, `P42/n1`, `P42/nS`, `P42/n:2`, `P42/n2`, `P42/nZ`
* - 87
  - `-I 4`
  - `I4/m`
* - 88
  - `I 4bw -1bw`, `-I 4ad`
  - `I41/a`, `I41/a:1`, `I41/a1`, `I41/aS`, `I41/a:2`, `I41/a2`, `I41/aZ`
* - 89
  - `P 4 2`
  - `P422`
* - 90
  - `P 4ab 2ab`
  - `P4212`
* - 91
  - `P 4w 2c`
  - `P4122`
* - 92
  - `P 4abw 2nw`
  - `P41212`
* - 93
  - `P 4c 2`
  - `P4222`
* - 94
  - `P 4n 2n`
  - `P42212`
* - 95
  - `P 4cw 2c`
  - `P4322`
* - 96
  - `P 4nw 2abw`
  - `P43212`
* - 97
  - `I 4 2`
  - `I422`
* - 98
  - `I 4bw 2bw`
  - `I4122`
* - 99
  - `P 4 -2`
  - `P4mm`
* - 100
  - `P 4 -2ab`
  - `P4bm`
* - 101
  - `P 4c -2c`
  - `P42cm`
* - 102
  - `P 4n -2n`
  - `P42nm`
* - 103
  - `P 4 -2c`
  - `P4cc`
* - 104
  - `P 4 -2n`
  - `P4nc`
* - 105
  - `P 4c -2`
  - `P42mc`
* - 106
  - `P 4c -2ab`
  - `P42bc`
* - 107
  - `I 4 -2`
  - `I4mm`
* - 108
  - `I 4 -2c`
  - `I4cm`
* - 109
  - `I 4bw -2`
  - `I41md`
* - 110
  - `I 4bw -2c`
  - `I41cd`
* - 111
  - `P -4 2`
  - `P-42m`
* - 112
  - `P -4 2c`
  - `P-42c`
* - 113
  - `P -4 2ab`
  - `P-421m`
* - 114
  - `P -4 2n`
  - `P-421c`
* - 115
  - `P -4 -2`
  - `P-4m2`
* - 116
  - `P -4 -2c`
  - `P-4c2`
* - 117
  - `P -4 -2ab`
  - `P-4b2`
* - 118
  - `P -4 -2n`
  - `P-4n2`
* - 119
  - `I -4 -2`
  - `I-4m2`
* - 120
  - `I -4 -2c`
  - `I-4c2`
* - 121
  - `I -4 2`
  - `I-42m`
* - 122
  - `I -4 2bw`
  - `I-42d`
* - 123
  - `-P 4 2`
  - `P4/mmm`, `P4/m2/m2/m`
* - 124
  - `-P 4 2c`
  - `P4/mcc`
* - 125
  - `P 4 2 -1ab`, `-P 4a 2b`
  - `P4/nbm`, `P4/nbm:1`, `P4/nbm1`, `P4/nbmS`, `P4/nbm:2`, `P4/nbm2`, `P4/nbmZ`
* - 126
  - `P 4 2 -1n`, `-P 4a 2bc`
  - `P4/nnc`, `P4/nnc:1`, `P4/nnc1`, `P4/nncS`, `P4/nnc:2`, `P4/nnc2`, `P4/nncZ`
* - 127
  - `-P 4 2ab`
  - `P4/mbm`
* - 128
  - `-P 4 2n`
  - `P4/mnc`
* - 129
  - `P 4ab 2ab -1ab`, `-P 4a 2a`
  - `P4/nmm`, `P4/nmm:1`, `P4/nmm1`, `P4/nmmS`, `P4/n21/m2/m`, `P4/nmm:2`, `P4/nmm2`, `P4/nmmZ`
* - 130
  - `P 4ab 2n -1ab`, `-P 4a 2ac`
  - `P4/ncc`, `P4/ncc:1`, `P4/ncc1`, `P4/nccS`, `P4/ncc:2`, `P4/ncc2`, `P4/nccZ`
* - 131
  - `-P 4c 2`
  - `P42/mmc`
* - 132
  - `-P 4c 2c`
  - `P42/mcm`
* - 133
  - `P 4n 2c -1n`, `-P 4ac 2b`
  - `P42/nbc`, `P42/nbc:1`, `P42/nbc1`, `P42/nbcS`, `P42/nbc:2`, `P42/nbc2`, `P42/nbcZ`
* - 134
  - `P 4n 2 -1n`, `-P 4ac 2bc`
  - `P42/nnm`, `P42/nnm:1`, `P42/nnm1`, `P42/nnmS`, `P42/nnm:2`, `P42/nnm2`, `P42/nnmZ`
* - 135
  - `-P 4c 2ab`
  - `P42/mbc`
* - 136
  - `-P 4n 2n`
  - `P42/mnm`
* - 137
  - `P 4n 2n -1n`, `-P 4ac 2a`
  - `P42/nmc`, `P42/nmc:1`, `P42/nmc1`, `P42/nmcS`, `P42/nmc:2`, `P42/nmc2`, `P42/nmcZ`
* - 138
  - `P 4n 2ab -1n`, `-P 4ac 2ac`
  - `P42/ncm`, `P42/ncm:1`, `P42/ncm1`, `P42/ncmS`, `P42/ncm:2`, `P42/ncm2`, `P42/ncmZ`
* - 139
  - `-I 4 2`, `-F 4 2`
  - `I4/mmm`, `I4/m2/m2/m`, `F4/m2/m2/m`, `F4/mmm`
* - 140
  - `-I 4 2c`
  - `I4/mcm`
* - 141
  - `I 4bw 2bw -1bw`, `-I 4bd 2`
  - `I41/amd`, `I41/amd:1`, `I41/amd1`, `I41/amdS`, `I41/amd:2`, `I41/amd2`, `I41/amdZ`
* - 142
  - `I 4bw 2aw -1bw`, `-I 4bd 2c`
  - `I41/acd`, `I41/acd:1`, `I41/acd1`, `I41/acdS`, `I41/acd:2`, `I41/acd2`, `I41/acdZ`
* - 143
  - `P 3`
  - `P3`
* - 144
  - `P 31`
  - `P31`
* - 145
  - `P 32`
  - `P32`
* - 146
  - `R 3`, `P 3*`
  - `R3`, `R3:H`, `R3H`, `R3:R`, `R3R`
* - 147
  - `-P 3`
  - `P-3`
* - 148
  - `-R 3`, `-P 3*`
  - `R-3`, `R-3:H`, `R-3H`, `R-3:R`, `R-3R`
* - 149
  - `P 3 2`
  - `P312`
* - 150
  - `P 3 2"`
  - `P321`
* - 151
  - `P 31 2c (0 0 1)`, `P 31 2 (0 0 4)`
  - `P3112`
* - 152
  - `P 31 2"`
  - `P3121`
* - 153
  - `P 32 2c (0 0 -1)`, `P 32 2 (0 0 2)`
  - `P3212`
* - 154
  - `P 32 2"`
  - `P3221`
* - 155
  - `R 3 2"`, `P 3* 2`
  - `R32`, `R32:H`, `R32H`, `R32:R`, `R32R`
* - 156
  - `P 3 -2"`
  - `P3m1`
* - 157
  - `P 3 -2`
  - `P31m`
* - 158
  - `P 3 -2"c`
  - `P3c1`
* - 159
  - `P 3 -2c`
  - `P31c`
* - 160
  - `R 3 -2"`, `P 3* -2`, `T 3 -2"`
  - `R3m`, `R3m:H`, `R3mH`, `R3m:R`, `R3mR`, `R3mHR`
* - 161
  - `R 3 -2"c`, `P 3* -2n`
  - `R3c`, `R3c:H`, `R3cH`, `R3c:R`, `R3cR`
* - 162
  - `-P 3 2`
  - `P-31m`
* - 163
  - `-P 3 2c`
  - `P-31c`
* - 164
  - `-P 3 2"`
  - `P-3m1`, `P-32/m1`
* - 165
  - `-P 3 2"c`
  - `P-3c1`
* - 166
  - `-R 3 2"`, `-P 3* 2`
  - `R-3m`, `R-32/m`, `R-3m:H`, `R-3mH`, `R-32/m:H`, `R-32/mH`, `R-3m:R`, `R-3mR`, `R-32/m:R`, `R-32/mR`
* - 167
  - `-R 3 2"c`, `-P 3* 2n`
  - `R-3c`, `R-3c:H`, `R-3cH`, `R-3c:R`, `R-3cR`
* - 168
  - `P 6`
  - `P6`
* - 169
  - `P 61`
  - `P61`
* - 170
  - `P 65`
  - `P65`
* - 171
  - `P 62`
  - `P62`
* - 172
  - `P 64`
  - `P64`
* - 173
  - `P 6c`
  - `P63`
* - 174
  - `P -6`
  - `P-6`
* - 175
  - `-P 6`
  - `P6/m`
* - 176
  - `-P 6c`
  - `P63/m`
* - 177
  - `P 6 2`
  - `P622`
* - 178
  - `P 61 2 (0 0 -1)`, `P 61 2 (0 0 5)`
  - `P6122`
* - 179
  - `P 65 2 (0 0 1)`
  - `P6522`
* - 180
  - `P 62 2c (0 0 1)`, `P 62 2 (0 0 4)`
  - `P6222`
* - 181
  - `P 64 2c (0 0 -1)`, `P 64 2 (0 0 2)`
  - `P6422`
* - 182
  - `P 6c 2c`
  - `P6322`
* - 183
  - `P 6 -2`
  - `P6mm`
* - 184
  - `P 6 -2c`
  - `P6cc`
* - 185
  - `P 6c -2`
  - `P63cm`
* - 186
  - `P 6c -2c`
  - `P63mc`
* - 187
  - `P -6 2`
  - `P-6m2`
* - 188
  - `P -6c 2`
  - `P-6c2`
* - 189
  - `P -6 -2`
  - `P-62m`
* - 190
  - `P -6c -2c`
  - `P-62c`
* - 191
  - `-P 6 2`
  - `P6/mmm`, `P6/m2/m2/m`
* - 192
  - `-P 6 2c`
  - `P6/mcc`
* - 193
  - `-P 6c 2`
  - `P63/mcm`
* - 194
  - `-P 6c 2c`
  - `P63/mmc`, `P63/m2/m2/c`
* - 195
  - `P 2 2 3`
  - `P23`
* - 196
  - `F 2 2 3`
  - `F23`
* - 197
  - `I 2 2 3`
  - `I23`
* - 198
  - `P 2ac 2ab 3`
  - `P213`
* - 199
  - `I 2b 2c 3`
  - `I213`
* - 200
  - `-P 2 2 3`
  - `Pm-3`, `P2/m-3`, `Pm3`
* - 201
  - `P 2 2 3 -1n`, `-P 2ab 2bc 3`
  - `Pn-3`, `Pn-3:1`, `Pn-31`, `Pn-3S`, `Pn3`, `Pn-3:2`, `Pn-32`, `Pn-3Z`
* - 202
  - `-F 2 2 3`
  - `Fm-3`, `F2/m-3`, `Fm3`
* - 203
  - `F 2 2 3 -1d`, `-F 2uv 2vw 3`
  - `Fd-3`, `Fd-3:1`, `Fd-31`, `Fd-3S`, `Fd3`, `Fd-3:2`, `Fd-32`, `Fd-3Z`
* - 204
  - `-I 2 2 3`
  - `Im-3`, `I2/m-3`, `Im3`
* - 205
  - `-P 2ac 2ab 3`
  - `Pa-3`, `Pa3`
* - 206
  - `-I 2b 2c 3`
  - `Ia-3`, `Ia3`
* - 207
  - `P 4 2 3`
  - `P432`
* - 208
  - `P 4n 2 3`
  - `P4232`
* - 209
  - `F 4 2 3`
  - `F432`
* - 210
  - `F 4d 2 3`
  - `F4132`
* - 211
  - `I 4 2 3`
  - `I432`
* - 212
  - `P 4acd 2ab 3`
  - `P4332`
* - 213
  - `P 4bd 2ab 3`
  - `P4132`
* - 214
  - `I 4bd 2c 3`
  - `I4132`
* - 215
  - `P -4 2 3`
  - `P-43m`
* - 216
  - `F -4 2 3`
  - `F-43m`
* - 217
  - `I -4 2 3`
  - `I-43m`
* - 218
  - `P -4n 2 3`
  - `P-43n`
* - 219
  - `F -4c 2 3`, `F -4a 2 3`
  - `F-43c`
* - 220
  - `I -4bd 2c 3`
  - `I-43d`
* - 221
  - `-P 4 2 3`
  - `Pm-3m`, `P4/m-32/m`, `Pm3m`
* - 222
  - `P 4 2 3 -1n`, `-P 4a 2bc 3`
  - `Pn-3n`, `Pn-3n:1`, `Pn-3n1`, `Pn-3nS`, `Pn-3n:2`, `Pn-3n2`, `Pn-3nZ`
* - 223
  - `-P 4n 2 3`
  - `Pm-3n`, `P2/m-3n`, `Pm3n`
* - 224
  - `P 4n 2 3 -1n`, `-P 4bc 2bc 3`
  - `Pn-3m`, `Pn-3m:1`, `Pn-3m1`, `Pn-3mS`, `Pn3m`, `Pn-3m:2`, `Pn-3m2`, `Pn-3mZ`
* - 225
  - `-F 4 2 3`
  - `Fm-3m`, `F4/m-32/m`, `Fm3m`
* - 226
  - `-F 4c 2 3`, `-F 4a 2 3`
  - `Fm-3c`, `F2/m-3c`, `Fm3c`
* - 227
  - `F 4d 2 3 -1d`, `-F 4vw 2vw 3`
  - `Fd-3m`, `Fd-3m:1`, `Fd-3m1`, `Fd-3mS`, `Fd3m`, `Fd-3m:2`, `Fd-3m2`, `Fd-3mZ`
* - 228
  - `F 4d 2 3 -1cd`, `F 4d 2 3 -1ad`, `-F 4cvw 2vw 3`, `-F 4ud 2vw 3`
  - `Fd-3c`, `Fd-3c:1`, `Fd-3c1`, `Fd-3cS`, `Fd3c`, `Fd-3c:2`, `Fd-3c2`, `Fd-3cZ`
* - 229
  - `-I 4 2 3`
  - `Im-3m`, `I4/m-32/m`, `Im3m`
* - 230
  - `-I 4bd 2c 3`
  - `Ia-3d`, `Ia3d`
:::

:::{tabularcolumns} \Y{0.20}\Y{0.10}\Y{0.15}\Y{0.55}
:::
(tab:utilitiesvisualization.utilities.crystalprep.keywords)=
:::{flat-table} `%crystalprep` 输入块的选项。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 选项
  - 类型
  - 默认值
  - 说明
* - `PrintLevel`
  - 整数
  - `1`
  - 控制自动分片时输出信息的详细程度。
* - `DoCIF`
  - 布尔值
  - `false`
  - 选用 CIF 输入文件。
* - `DoXYZ`
  - 布尔值
  - `false`
  - 选用 XYZ 输入文件。
* - `InputCIF`
  - 字符串
  - `None`
  - CIF 文件名。
* - `InputXYZ`
  - 字符串
  - `None`
  - XYZ 文件名。
* - `SpaceGroupNumber`
  - 整数
  - 
  - 定义或重新指定空间群。
* - `HMSymbol`
  - 字符串
  - 
  - 定义或重新指定 Hermann-Mauguin 符号。
* - `HallSymbol`
  - 字符串
  - 
  - 定义或重新指定 Hall 符号。
* - `DoSymmetryOperations`
  - 布尔值
  - 
  - 根据内部数据库指定或重新指定晶胞对称操作。
* - `Types  End`
  - ORCA 输入块
  - 
  - 定义原子类型、氧化态和自旋，见示例。
* - `DoMolecularFragments`
  - 布尔值
  - false
  - 尽可能保全晶胞内分子的成键连接。
* - `DoSuperCell`
  - 布尔值
  - false
  - 生成超胞。
* - `SCDimension`
  - 字符串
  - ""
  - 指定沿 a、b、c 方向复制晶胞的范围，格式为 "axbxc"。
* - `SuperCellAtoms`
  - 整数
  - 0
  - 通过指定最少原子数来设定超胞大小。
* - `DoSymmetricSC`
  - 布尔值
  - false
  - 使沿 a、b、c 方向的晶胞复制范围关于 0 对称。
* - `DoHemisphereSC`
  - 布尔值
  - false
  - 将超胞裁切为半球。
* - `NewQCCenter Coordination End`
  - ORCA 输入块
  - 
  - 定义自动识别的 `QC` 中心及配体，见示例。
* - `AutoECPLayer`
  - 整数
  - 0
  - 在 `NewQCCenter` 块生成的 `QC` 区周围自动生成 `ECP` 层。
* - `ExtendAutoECPLayer`
  - 布尔值
  - false
  - 扩展 `AutoECPLayer` 的范围以纳入成键原子。
* - `QCCharge`
  - 浮点数
  - 0.0
  - 定义 `QC` 区的电荷。
* - `QCMult`
  - 浮点数
  - 0.0
  - 定义 `QC` 区的自旋多重度。
* - `DoEmbedding`
  - 布尔值
  - false
  - 启用嵌入团簇生成功能。
* - `LoadQCCluster`
  - 布尔值
  - false
  - 从 XYZ 文件载入 `QC` 团簇。
* - `InputQCXYZ`
  - 字符串
  - ""
  - `InputQCXYZ` 文件名。
* - `NQCAtoms`
  - 整数
  - 0
  - 手动分配到 `QC` 区的原子数。
* - `QCAtoms`
  - 整数列表
  - 
  - 手动指定的 `QC` 区原子索引。
* - `NHFAtoms`
  - 整数
  - 0
  - 手动分配到 `HF` 区的原子数。
* - `HFAtoms`
  - 整数列表
  - 
  - 手动指定的 `HF` 区原子索引。
* - `NECPAtoms`
  - 整数
  - 0
  - 手动分配到 `ECP` 区的原子数。
* - `ECPAtoms`
  - 整数列表
  - 
  - 手动指定的 `ECP` 区原子索引。
* - `NPCAtoms`
  - 整数
  - 0
  - 手动分配到 `PC` 区的原子数。
* - `PCAtoms`
  - 整数列表
  - 
  - 手动指定的 `PC` 区原子索引。
* - `DoLayers`
  - 布尔值
  - false
  - 启用自动分层。
* - `ShiftOrigin`
  - 布尔值
  - false
  - 允许手动选择分层原点。
* - `ChosenAtom`
  - 整数
  - 
  - `ShiftOrigin` 使用的原子索引。
* - `QCLayers`
  - 整数
  - 1
  - 分配给 `QC` 区的层数。
* - `HFLayers`
  - 整数
  - 0
  - 分配给 `HF` 区的层数。
* - `ECPLayers`
  - 整数
  - 1
  - 分配给 `ECP` 区的层数。
* - `PCLayers`
  - 整数
  - 0
  - 分配给 `PC` 区的层数。
* - `RadIncCutLayers`
  - 双精度浮点数
  - 
  - 晶体分层时采用的固定半径增量。
* - `CellVolumeFraction`
  - 双精度浮点数
  - 
  - 晶体分层时采用的体积分数增量。
* - `Reorder`
  - 布尔值
  - true
  - 按最终区域归属重新排列原子索引，顺序为 QC<HF<ECP<PC<PC2。
* - `Neutralize`
  - 布尔值
  - false
  - 在 `DoSimpleInput` 模式中用指定区域中和 `QC` 区的电荷。
* - `NeutralizingRegion`
  - ALLATOMS/PC2Atoms
  - ALLATOMS
  - 指定中和过程中调整电荷的区域。
* - `NeutralizingScheme`
  - SCALEQ/SHIFTQ
  - SCALEQ
  - 指定中和过程中调整电荷的方法。
* - `NeutralizingThresh`
  - 浮点数
  - 1e-8
  - 电荷中和阈值。
* - `DoSimpleInput`
  - 布尔值
  - false
  - 生成简单嵌入方案的输入文件。
* - `DoICQMMMInput`
  - 布尔值
  - false
  - 生成 [IONIC-CRYSTAL-QMMM](sec:multiscalesimulations.ionic-cryst-qmmm) 输入文件。
* - `DoMCQMMMInput`
  - 布尔值
  - false
  - 生成 [MOL-CRYSTAL-QMMM](sec:multiscalesimulations.mol-cryst-qmmm) 输入文件。
* - `SetHFAtoms`
  - 布尔值
  - false
  - 为生成的 [IONIC-CRYSTAL-QMMM](sec:multiscalesimulations.ionic-cryst-qmmm) 输入文件指定 `HF` 区。
* - `SetECPAtoms`
  - 布尔值
  - false
  - 为生成的 [IONIC-CRYSTAL-QMMM](sec:multiscalesimulations.ionic-cryst-qmmm) 输入文件指定 `ECP` 区。
* - `SetPCAtoms`
  - 布尔值
  - false
  - 为生成的 [IONIC-CRYSTAL-QMMM](sec:multiscalesimulations.ionic-cryst-qmmm) 输入文件指定 `PC` 区。
* - `SetPC2Atoms`
  - 布尔值
  - false
  - 为生成的 [IONIC-CRYSTAL-QMMM](sec:multiscalesimulations.ionic-cryst-qmmm) 输入文件指定 `PC2` 区。
* - `HFLayerGTO`
  - 字符串
  - "LANL2DZ"
  - HF 区所用的 GTO 基组类型。
* - `HFLayerECP`
  - 字符串
  - "HayWadt"
  - HF 区所用的 ECP 类型。
* - `ECPLayerECP`
  - 字符串
  - "SDD"
  - ECP 区所用的 ECP 类型。
:::
