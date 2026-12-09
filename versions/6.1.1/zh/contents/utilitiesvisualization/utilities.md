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

最后，[Avogadro](http://avogadro.cc) 是一款出色的分子几何结构编辑工具，也可生成 ORCA 输入文件。包含最新 ORCA 相关修改的 Avogadro 版本可从 [ORCA 下载](https://orcaforum.kofo.mpg.de/app.php/dlext/)网站获取。

最后，[Avogadro](http://avogadro.cc) 是编辑分子几何结构的出色工具，也能直接生成 ORCA 输入文件。登录 [ORCA Forum](https://orcaforum.kofo.mpg.de/) 后，即可进入 ORCA Downloads 页面，获取包含最新 ORCA 专用修改的 Avogadro 版本。

如需更多信息和建议，请访问 [ORCA 论坛](https://orcaforum.kofo.mpg.de/index.php)。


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
  - *约定*：振子强度 $f_{osc}~= 4.31*10^{-9} * \epsilon$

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
  - *说明*：适用于大多数应用，结果稳健，推荐使用。

- **ABSQ**（包含电偶极、电四极及磁偶极贡献的吸收光谱）

  - *说明*：采用超出偶极近似的多极展开，计入电偶极（长度表象）、电四极及磁偶极贡献。
  - *用途*：为有经验的用户提供详细光谱信息，尤其适用于禁阻跃迁。
  - *应用场景*：需要复杂或深入分析的 X 射线吸收光谱（如过渡金属 K 边）。
  - *输出*：处理所有可用的数据表，包括： 
  1. **依赖原点的表格**。 
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点选择无关的数据表**，采用多极展开二阶项中的修正高阶矩 {cite}`jacob2012`。           
  - *说明*：若在计算输入中指定了 **DecomposeFosc**，即可生成供高级分析或专家分析使用的完整数据。

### 光学与 X 射线波段的圆偏振光谱

这些关键词处理圆偏振光的光谱，适用于圆二色性（CD）和磁圆二色性（(X)MCD）。

- **CD**（圆二色性）

  - *说明*：绘制左旋和右旋圆偏振光的吸收差。
  - *用途*：研究手性分子或不对称跃迁。
  - *应用场景*：对映异构体或手性配合物的紫外–可见光谱。
  - *输出*：$(\Delta\epsilon)$ 随能量（也可用波长等表示）的变化。
  - *注意*：要求体系具有手性。
  - *约定*：旋光强度为 $R ~= 22.94 * \Delta\epsilon$

- **MCD**（磁圆二色性）

  - *说明*：绘制计算得到的外磁场下左旋和右旋圆偏振光的吸收差。
  - *用途*：研究 MCD 过程中的自旋–轨道耦合或塞曼效应。
  - *适用场景*：过渡金属配合物或磁性材料的光学磁圆二色性（MCD）或 X 射线磁圆二色性（XMCD）光谱性质。
  - *输出*：左、右圆偏振强度之差，即 (X)MCD 强度，以及两者之和，即 ABS/XAS 强度，均表示为能量（或波长等）的函数。
  - *说明*：需在支持此功能的模块（TD-DFT、CASSCF、MRCI、RASCI、ROCIS、LFT 等）中使用 DoMCD 关键词进行磁场模拟。

- **CDV**（速度表象下的圆二色性）

  - *说明*：速度表象下的 ``CD``。
  - *用途*：提供另一种表述，以改善数值稳定性。
  - *应用场景*：验证 ``CD`` 结果。
  - *输出*：与 ``CD`` 类似。

- **CDFFMIO**（采用完整光–物质相互作用算符的圆二色性）

  - *说明*：绘制用半经典完整光–物质相互作用算符生成的 ``CD`` 光谱，包含偶极近似以外的项。
  - *用途*：超越偶极近似，提高名义上偶极禁阻跃迁的圆二色性（CD）光谱精度。 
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
  - *输出*：处理所有可用的数据表，包括： 
  1. **依赖原点的表格**。 
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点选择无关的数据表**，采用多极展开二阶项中的修正高阶矩 {cite}`jacob2012`。           
  - *说明*：若在计算输入中指定了 **DecomposeFosc**，即可生成供高级分析或专家分析使用的完整数据。


- **SOCCD**（计入 SOC 的圆二色性光谱）

  - *说明*：计入自旋–轨道耦合的 ``CD``。
  - *用途*：描述手性体系中的 SOC 效应。
  - *适用场景*：具有复杂多重态结构的化学体系的光学 CD 光谱，例如含镧系或锕系金属中心的体系。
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

这些关键词用于绘制 X 射线发射光谱。光谱可由 %xes 模块生成， 也可由能够在 OPE 框架下计算 XES 的电子相关方法生成。

- **XES**（X 射线发射光谱）

  - *说明*：在偶极长度表象下处理 XES。
  - *用途*：处理内层电子电离后由电子辐射退激产生的 X 射线发射光谱。
  - *应用场景*：材料的 X 射线光谱研究。
  - *输出*：发射光谱，给出强度（振子强度）随能量（如以电子伏特计）的变化。

- **XESV**（速度表象下的 X 射线发射光谱）

  - *说明*：速度表象下的 ``XES``。
  - *用途*：为 ``XES`` 提供另一种表述。
  - *输出*：与 ``XES`` 类似。

- **XESFFMIO**（采用完整光–物质相互作用算符的 X 射线发射光谱）

  - *说明*：在 ``XES`` 中计入偶极近似以外的强度贡献。
  - *用途*：推荐用于超出偶极近似的常规 XES 光谱处理。
  - *输出*：使用 FFMIO 算符得到的超越偶极近似的 X 射线发射光谱（XES），给出强度（振子强度）随能量（如以电子伏特计）的变化。

- **XESQ**（包含电偶极、电四极和磁偶极贡献的 X 射线发射光谱）

  - *说明*：在 ``XES`` 中采用超出偶极近似的多极展开，计入电偶极（长度表象）、电四极和磁偶极贡献。
  - *用途*：为需要深入分析的专业用户提供详细的 XES 光谱。
  - *输出*：与 ``ABSQ`` 相同，处理所有可用的数据表，包括： 
  1. **依赖原点的表格**。 
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点选择无关的数据表**，采用多极展开二阶项中的修正高阶矩 {cite}`jacob2012`。           
  - *说明*：若在计算输入中指定了 **DecomposeFosc**，即可生成供高级分析或专家分析使用的完整数据。

- **XESSOC**（计入 SOC 的 X 射线发射光谱）

  - *说明*：计入自旋–轨道耦合的 ``XES``。
  - *用途*：处理由芯层电子电离后电子退激发产生的 X 射线发射光谱，计及自旋–轨道耦合（SOC）效应。
  - *应用场景*：推荐用于常规 SOC-XES 光谱处理。
  - *输出*：计及 SOC 效应的发射光谱，给出强度（振子强度）随能量（如以电子伏特计）的变化。

- **XESSOCV**（速度表象下计入 SOC 的 X 射线发射光谱）

  - *说明*：速度表象下的 ``XESSOC``。
  - *用途*：为 ``XESSOC`` 提供另一种表述。
  - *输出*：与 ``XESSOC`` 类似。

- **XESSOCFFMIO**（采用完整光–物质相互作用算符并计入 SOC 的 X 射线发射光谱）

  - *说明*：在 ``XESSOC`` 中计入偶极近似以外的强度贡献。
  - *用途*：推荐用于超出偶极近似的常规 SOC-XES 光谱处理。
  - *输出*：使用 FFMIO 算符得到的超越偶极近似的 X 射线发射光谱，包含 SOC 修正，以强度（振子强度）对能量（如以电子伏特计）作图。

- **XESSOCQ**（包含电偶极、电四极和磁偶极贡献并计入 SOC 的 X 射线发射光谱）

  - *说明*：计入非偶极贡献的 ``XESSOC``。
  - *用途*：在需要深入分析时，提供详细的 SOC-XES 光谱。
  - *输出*：与 ``SOCABSQ`` 相同，处理所有可用的数据表，包括： 
  1. **依赖原点的表格**。 
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点选择无关的数据表**，采用多极展开二阶项中的修正高阶矩 {cite}`jacob2012`。           
  - *说明*：若在计算输入中指定了 **DecomposeFosc**，即可生成供高级分析或专家分析使用的完整数据。

### X 射线吸收光谱（XAS）

这些关键词用于绘制 %xes 模块生成的 X 射线吸收光谱。

- **XAS**（X 射线吸收光谱）

  - *说明*：在偶极长度表象下绘制 XAS。
  - *用途*：处理探测内层电子激发的光谱，例如 K 边光谱。
  - *适用场景*：单电子 DFT X 射线吸收光谱。
  - *输出*：X 射线能区的吸收光谱，给出强度（振子强度）随能量（如以电子伏特计）的变化。

- **XASV**（速度表象下的 X 射线吸收光谱）

  - *说明*：速度表象下的 ``XAS``。
  - *用途*：为 ``XAS`` 提供另一种表述。
  - *输出*：与 ``XAS`` 类似。


- **XASFFMIO**（采用完整光–物质相互作用算符的 X 射线吸收光谱）

  - *说明*：在 ``XAS`` 中计入偶极近似以外的强度贡献。
  - *用途*：推荐用于超出偶极近似的常规 XAS 光谱处理。
  - *输出*：使用 FFMIO 算符得到的超越偶极近似的 X 射线吸收光谱（XAS），给出强度（振子强度）随能量（如以电子伏特计）的变化。

- **XASQ**（包含电偶极、电四极和磁偶极贡献的 X 射线吸收光谱）
  - *说明*：在 ``XASS`` 中采用超出偶极近似的多极展开，计入电偶极（长度表象）、电四极和磁偶极贡献。
  - *用途*：为需要深入分析的专业用户提供详细的 XAS 光谱。
  - *输出*：与 ``ABSQ`` 相同，处理所有可用的数据表，包括： 
  1. **依赖原点的表格**。 
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点选择无关的数据表**，采用多极展开二阶项中的修正高阶矩 {cite}`jacob2012`。           
  - *说明*：若在计算输入中指定了 **DecomposeFosc**，即可生成供高级分析或专家分析使用的完整数据。

- **XASSOC**（计入 SOC 的 X 射线吸收光谱）

  - *说明*：计入自旋–轨道耦合的 ``XAS``。
  - *用途*：处理基于芯层电子电离过程生成的 X 射线吸收光谱，计及 SOC 效应。
  - *应用场景*：推荐用于常规 SOC-XAS 光谱处理。
  - *输出*：计及 SOC 效应的吸收光谱，给出强度（振子强度）随能量（如以电子伏特计）的变化。

- **XASSOCV**（速度表象下计入 SOC 的 X 射线吸收光谱）

  - *说明*：速度表象下的 ``XASSOC``。
  - *用途*：为 ``XASSOC`` 提供另一种表述。
  - *输出*：与 ``XASSOC`` 类似。

- **XASSOCFFMIO**（采用完整光–物质相互作用算符并计入 SOC 的 X 射线吸收光谱）

  - *说明*：在 ``XASSOC`` 中计入偶极近似以外的强度贡献。
  - *用途*：推荐用于超出偶极近似的常规 SOC-XAS 光谱处理。
  - *输出*：使用 FFMIO 算符得到的超越偶极近似的 X 射线吸收光谱，包含 SOC 修正，给出强度（振子强度）随能量（如以电子伏特计）的变化。 

- **XASSOCQ**（包含电偶极、电四极和磁偶极贡献并计入 SOC 的 X 射线吸收光谱）

  - *说明*：在 ``XASSOC`` 中采用超出偶极近似的多极展开，计入电偶极（长度表象）、电四极和磁偶极贡献。
  - *用途*：为需要深入分析的专业用户提供详细的 XASSOC 光谱。
  - *输出*：与 ``SOCABSQ`` 相同，处理所有可用的数据表，包括： 
  1. **依赖原点的表格**。 
  2. **经原点调整的表格** {cite}`debeer2008tddft`。
  3. **与原点选择无关的数据表**，采用多极展开二阶项中的修正高阶矩 {cite}`jacob2012`。           
  - *说明*：若在计算输入中指定了 **DecomposeFosc**，即可生成供高级分析或专家分析使用的完整数据。

### 共振非弹性 X 射线散射（RIXS）

以下关键词用于处理以不同方法生成的 RIXS 光谱。

- **RIXS**（共振非弹性 X 射线散射）

  - *说明*：处理描述散射 X 射线能量损失的 RIXS 光谱，以入射能量为一轴，以发射能量或能量损失为另一轴。
  - *用途*：探测电子结构和振动结构。
  - *应用场景*：过渡金属、催化剂。
  - *输出*：二维光谱，以及固定发射能量或入射能量得到的一维截面谱。 
  - *注意*：见 {ref}`sec:spectroscopyproperties.rocis.rixs`。

- **RIXSSOC**（计入 SOC 的共振非弹性 X 射线散射）

  - *说明*：计入自旋–轨道耦合的 ``RIXS``。
  - *用途*：描述 SOC 对 RIXS 光谱的影响。
  - *应用场景*：多重态结构显著的化学体系的 RIXS 光谱（2p3d RIXS）。
  - *输出*：计及 SOC 效应的二维光谱，以及固定发射能量或入射能量得到的一维截面谱。 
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
  - *适用场景*：生物无机化学分析。
  - *输出*：强度随能量的变化。

- **VDOS**（振动态密度）

  - *说明*：处理振动态密度。
  - *用途*：给出振动模式的分布。
  - *适用场景*：固体或大型体系的分析。
  - *输出*：态密度随能量的变化。

### 一般说明

- *偶极算符的长度与速度表象*：对于精确波函数，长度表象（``ABS``）和速度表象（``ABSV``）等价；近似计算中二者可能给出不同结果。
- *超出偶极近似*：``FFMIO`` 和 ``Q`` 关键词包含四极项与磁偶极项，这些项对 X 射线光谱十分重要。
- *自旋–轨道耦合*：研究重元素或自旋禁阻跃迁时，``SOC`` 关键词至关重要。
- *深入分析与常规分析*：``Q`` 变体为专业用户提供详细输出，常规分析应使用 ``FFMIO`` 变体。
- *ORCA 设置要求*：部分关键词需要特定设置。例如，``SOC`` 需要相对论方法，瞬态吸收方法需要指定 ``DOTRANS true/all``。

### 使用示例

NOTE:

-   `orca_mapspc` 的输入可以是常规 ORCA 输出文件；对于红外、拉曼等振动光谱，也可以使用 .hess 文件。

-   除非另行指定，默认采用高斯线型。
    

-   `orca_mapspc` 生成两个输出文件：

    -   `Input-file.spc.dat`（spc $=$ abs、cd、ir 或 raman）：包含绘制连续谱带轮廓所需的数据。

    -   `Input-file.spc.stk`：该文件包含各跃迁的波数和强度，用于绘制线状光谱。

-   对于吸收光谱，.dat 文件包含五列：波数（单位为倒数厘米）、总强度，以及入射光束电场矢量沿 x、y、z 轴的三个偏振分量。这些偏振分量尤其有助于解释单晶偏振光谱。

-   当 ORCA 输出文件中含有多个同类光谱时，`orca_mapspc` 会自动处理所有这些光谱数据。例如，若输出同时包含 CASSCF 和 NEVPT2 激发数据，程序会处理这两种方法各自的光谱数据。假设名为 My-NEVPT2.out 的 ORCA 输出文件同时含有 CASSCF 和 NEVPT2 吸收数据，可将该文件传给 `orca_mapspc`： 
	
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

局域化是量子化学中广泛使用的技术。通过定义不同的泛函，人们发展了多种局域化方法，其中最常用的是 Foster–Boys（FB）法和 Pipek–Mezey（PM）法。ORCA 提供六种局域化方法：Pipek–Mezey 法（PM）、Foster–Boys 法（FB）、基于内禀原子轨道（IAO）的 PM 法、基于 IAO 的 FB 法、价层虚轨道的 PM 局域化（PMVVO）以及局域化内禀价层虚轨道法（LIVVO）。

FB 局域化有三种算法：常规算法（`FB`）、速度更快的 `NEWBOYS` 算法（推荐用于大型体系的虚分子轨道局域化），以及增广 Hessian FB 算法（`AHFB`）。最后一种适于获得严格收敛的轨道，例如为局域相关方法选用适当的收敛容差时。

`AHFB` 算法系统地向局部极小点收敛，以避免收敛到其他类型的驻点。计算分三个阶段：(i) 用 `NEWBOYS` 得到初始定域轨道。(ii) 用增广 Hessian 法进行极大化（有理函数优化）。根据轨道数选择直接对角化或 Davidson 对角化，以兼顾大小体系的计算效率。(iii) 如果优化失败，但增广 Hessian 的特征值结构正确，则启动 Newton-Raphson 极大化。

`AHFB` 中用户唯一可调的参数是容差 Tol。当特征值结构正确，且轨道梯度 $4 \left<i|\mathbf{r}|j\right> \left(  \left<j|\mathbf{r}|j\right> - \left<i|\mathbf{r}|i\right> \right)$ 的最大元素小于 Tol 时，即判定收敛。其他定域化方法则以相邻两次迭代间定域化泛函变化量之和为收敛判据。

Gerald Knizia {cite}`knizia2013` 提出的内禀原子轨道与内禀键轨道局域化方法（`IAOIBO`）分三步进行。(i) 将占据分子轨道投影到极小基组上，得到 IAO。原方法使用 MINI 或 STO-3G 基组，ORCA 默认使用各原子收敛的 SCF 轨道生成 IAO。ORCA 默认计算的 IAO 电荷与原方法所得电荷非常接近。可用 `IAOBasis` 关键词更改默认设置。(ii) 使用 PM 泛函将这些 IAO 局域化，得到内禀键轨道（IBO）。(iii) 将 IBO 反变换至原基组。 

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

ORCA 通过迭代对分子轨道进行局域化。当局域化泛函值达到自洽时，迭代即收敛，收敛阈值由 Tol 参数控制。在 %loc 块中将 `OCC` 或 `VIRT` 设为 true，即可对相应的占据轨道或虚轨道子空间进行局域化。若将 `OCC` 和 `VIRT` 均设为 true，则依次对两个子空间各进行一次局域化。虚轨道的局域化方法可由 `LocMetVirt` 关键词指定，未指定时默认采用 `LocMet`。局域化轨道以标准 `.gbw` 文件格式保存，扩展名为 `.loc.gbw`。 

注意：使用定域占据轨道可能改变总能量。对于 RHF 和 UHF，这通常不会造成问题。但对于 CASSCF，仅设置 OCC 标志并不充分，因为在整个占据轨道空间内任意旋转轨道时，CASSCF 能量并非保持不变。

从命令行调用 `orca_loc` 程序时，需要单独提供一个包含全部必要参数的文本输入文件。若未指定输入，`orca_loc` 会显示帮助信息，列出所有可用选项。通常需在 `orca_loc` 的输入中指定输入和输出 gbw 文件、轨道范围及局域化方法。容易混淆的是算符行 op（alpha $=$ 0 或 beta $=$ 1）。对于 RHF（ROHF）和 CASSCF，应将其设为 0。`orca_loc` 的输入文件如下：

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
0             # Population analysis method (0=Mulliken, 1=Lowedin)
0             # Print orbital spread (0=false, 1=true)
```

若该输入文件名为 myloc.inp，运行命令 "orca_loc myloc.inp" 即可生成包含局域化轨道的 Myjob.loc.gbw 文件。请确保 Myjob.gbw 与 myloc.inp 位于同一目录。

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

`orca_plot` 可为 ORCA 计算的多种轨道和密度生成可直接绘图的文件（如 `.plt` 和 `.cube`），供外部二维或三维图形软件显示。有两种调用方式：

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

选择 `11` 生成图形。若无需继续绘图，可退出 `orca_plot`，退出选项为 `12`。若还需绘制其他图形，可在同一次运行中依次生成。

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

这样会生成一个 `.cube` 文件，可用可视化软件显示最高占据分子轨道（HOMO）。将该 cube 文件导入 `Chimera` 后得到的 HOMO 图像见 {numref}`fig:Pyridine_HOMO`。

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

此时只有 SCF 电子密度（选项 `2`）可用。可用 `orca_plot` 处理该密度，为可视化软件准备输入文件。选择此选项即可生成所需的 `scfp` 文件：      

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

将生成的 cube 文件读入 Chimera，绘得的 SCF 电子密度如 {numref}`fig:Pyridine_ElDens` 所示。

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
       6 - Make Natural Transition Orbitals
       7 - Make Natural Difference Orbitals
       8 - Leave Section - Return to Main Menu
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

现在，`orca_plot` 菜单的选项 `1` 会同时列出 scf 和 mdci 电子密度。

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

下面用 CCSD 电子密度减去 HF 电子密度，求得相关电子密度。为此，在 `Available Algebraic Operations` 菜单中选择选项 `2`（两个密度相减）：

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

生成的 `pyridine_ccsd.scfp_minus_pyridine_ccsd.mdcip.cube` 文件可直接用 Chimera 等软件显示（见 {numref}`fig:Pyridine_ElDens_CCSD_minus_HF`）。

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

无论采用何种理论水平，`orca_plot` 都可利用已有的态密度或跃迁密度生成自然跃迁轨道（NTO）和自然差分轨道（NDO）。下面以吡啶分子的态平均 CASSCF(7,8) 计算为例。为进行这项分析，需在输入行中加入 `!KeepTransDensity` 关键词，将相关密度保存到磁盘。相应的 ORCA 输入如下：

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

运行此计算后，除 CASSCF 电子密度外，还可获得所有相关的 CASSCF 态密度和跃迁密度。在 `orca_plot` 主菜单中选择选项 `1` 即可查看：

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

在 `Available Algebraic Operations` 菜单中选择 `6 =>NTOs`，即可找到用于生成 NTO 的原子轨道（AO）基跃迁密度 ${D}_{01}$ 文件，如下所示：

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

在 `Available Algebraic Operations` 菜单中选择 `7 =>NDOs`，即可找到用于生成 NDO 的 AO 基态密度差 $D_{00}-D_{11}$ 文件，如下所示：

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

(sec:utilities.plot.ESP)=
### 绘制静电势图

从 ORCA 6.1 起，`orca_plot` 可根据密度容器中任意可用的态密度生成静电势（ESP）。

完成电子结构计算后（例如使用此[输入](#sec:utilities.plot.inpscfplot)），在 `orca_plot` 中按以下步骤操作：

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

(sec:utilities.2mkl)=
## orca_2mkl：生成旧版 Molekel 和 Molden 的输入文件

`orca_2mkl` 工具可将 `.gbw` 文件转换为 ASCII 格式的 `.mkl` 文件。除 ORCA 专用的内部标志外，`.mkl` 文件与 `.gbw` 文件所含信息基本相同。ASCII 格式便于外部程序使用，例如可用 Molekel 读取并可视化，也可用自编脚本读取并进行后处理。因此，`.mkl` 文件便于开发与第三方工具的接口。`orca_2mkl` 的调用方式如下：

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

`orca_2mkl` 也可反向转换，从 `.mkl` 文件生成 `.gbw` 类型的文件： 

```orca
orca_2mkl BaseName -gbw
      (will produce BaseName.gbw out of BaseName.mkl)
```

利用这一功能可将外部来源的分子轨道导入 ORCA。尽管该功能用得较少，适用范围也有限，这里仍予介绍，供有兴趣的用户尝试。ORCA 手册配套的 CASSCF 教程给出了一个示例。

一些第三方工具（如 MOKIT，https://gitlab.com/jxzou/mokit）可在其他量子化学程序的波函数文件格式与 MKL 格式之间双向转换。配合 `orca_2mkl`，即可在其他程序中使用 ORCA 生成的分子轨道，反之亦然。例如，可用 ORCA 的 TRAH 方法使难以收敛的 SCF 计算收敛，再将收敛轨道传给没有 TRAH 收敛算法的程序。也可从其他程序读入难收敛体系的轨道，再用 ORCA 采用该程序不支持的泛函或方法计算高水平单点能，无需从 PModel 初猜开始收敛波函数。MOKIT 还可将 MKL 格式转换为 PySCF 格式，从而在 Python 环境中处理 ORCA 分子轨道。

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

张量之间的相对取向用 3×3 旋转矩阵 R 表示，矩阵由三个欧拉角 $\alpha$、$\beta$ 和 $\gamma$ 参数化。这三个角通过依次绕不同轴旋转三次，使张量 A 与张量 B 对齐，从而确定 A 相对于 B 的取向。按常用的 z-y-z 约定，旋转顺序如下：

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

NOTE:

-   默认仅当 $S$ \>$\frac{1}{2}$ 且 D\>0.3 cm$^{-1}$ 时，才使用 D 张量作为参考。其他情况下均使用 g 张量。如果 `.property.txt` 文件中有相应张量，可用 --`refg` 或 --`refD` 手动选择参考张量。

-   欧拉旋转默认采用 z–y–z 约定。可用 --`conv zxz` 选项手动选择 z-x-z 约定。

-   默认按主值大小为 g 张量或 D 张量指定坐标轴：g$_{\text{min} }\to  g_{x}$，g$_{\text{mid} }\to g_{y}$，g$_{\text{max} }\to  g_{z}$（D 张量同理）。独立运行程序时，可通过 --`order` 选项手动更改此顺序，如下所示：

|                |                                          |
|---------------:|:-----------------------------------------|
|  -order 3 2 1： | 最小值 $\to$ z                              |
|                | 中间值 $\to$ y                              |
|                | 最大值 $\to$ x                              |
| -order 1 -2 3： | 最小值 $\to$ x                              |
|                | mid $\to$ y（方向反转） |
|                | 最大值 $\to$ z                              |

-   使用 `orca_euler` 程序的 --`plotA` 或 --`plotQ` 选项，可生成 `.xyz` 格式的文件，用于绘制核超精细耦合张量和核四极耦合张量。例如，编号为 3 的原子（从 0 开始编号）的 HFC 张量保存为 `prop-file.3.A.xyz`，相应的 NQC 张量保存为 `prop-file.3.Q.xyz`。这些 xyz 文件包含四个虚拟原子（He、Ne、Ar、Kr），用它们之间的向量定义张量轴的方向：x 轴从 He 指向 Ne，y 轴从 He 指向 Ar，z 轴从 He 指向 Kr。

-   要输出旋转矩阵的具体定义和相对取向的更多信息，请使用 --`detail` 选项。

(sec:utilities.exportbasis)=
## orca_exportbasis

`orca_exportbasis` 工具用于输出 ORCA 使用的基组。必须按 ORCA 输入行中的写法指定基组名称。可选参数包括 ECP 基组、指定原子的列表和输出文件名。输出采用 ASCII 格式，可查看并手动编辑。基组可按 `ORCA` 格式导出，直接复制到输入文件中，也可按 `GAMESS-US` 格式导出，在 %basis 块中作为外部基组调用。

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

以 `GAMESS-US` 格式保存的输出文件可在下一次 ORCA 计算的 %basis 块中调用，见 {ref}`sec:essentialelements.basisset.file`。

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

`orca_pnmr` 程序利用 EPR 的 $g$、$A$ 和 $D$ 张量计算 NMR 屏蔽张量的顺磁贡献（理论背景见 {ref}`sec:spectroscopyproperties.pnmr` 节）。该程序可在 ORCA 主计算完成后从命令行独立运行。也可使用 `-i` 选项，从输入文件读取用户提供的 $g$/$A$/$D$ 张量。注意，`orca_pnmr` 要求 $g$ 和 $A$ 张量遵循 {ref}`sec:spectroscopyproperties.properties.eprnmrConv` 节所述的约定。

`orca_pnmr` 的用法和选项如下：

```orca
USAGE:    orca_pnmr BaseName [-i] [-v]

OPTIONS:  -i  : read from the input file "BaseName.pnmr.inp"
          -v  : print more output (Z matrices)
```

不带选项运行时，`orca_pnmr` 会尝试从 `BaseName.property.txt` 文件中提取 $g$、$D$ 和 $A$ 张量，并计算 298 K 下的顺磁屏蔽值。此功能仅适用于用 EPRNMR 模块计算的张量。若要更灵活地控制计算，可手动编辑 `BaseName.pnmr.inp`（内容见下文），然后运行 `orca_pnmr` 并指定 --`i` 选项。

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

1.  目的是让用户能手动提供给定配体场理论（LFT）问题的单电子和双电子积分信息，例如 LFT 矩阵的对角元（LFT 轨道能量）和 Slater–Condon 参数，从而计算给定 LFT 中心（离子）的各种光谱性质。

2.  实验光谱学研究者因此可在实际实验进行期间完成大量光谱模拟。

任何 LFT 问题都可用单电子 $H_{LF}$ 矩阵元和 Slater–Condon 双电子积分 F0、F2、F4（或 d 壳层的 Racah 参数 A、B、C）进行参数化（见 {numref}`fig:LFT_Integrals`）。

(fig:LFT_Integrals)=
```{figure} ../../images/LFT_Integrals.*

用单电子能量和 Slater–Condon 参数（SCP）定义 LFT 问题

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

-   可计算多种经相对论校正的性质（ABS、XAS、XES、RIXS、MCD、XMCD、g 张量、D 张量、超精细耦合和电场梯度）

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

在生成的示例输入中填入所需的 LFT 参数并指定要计算的光谱性质后，即可像使用其他标准多重态程序一样开始模拟。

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

生成的 `BaseName.lft_pd.inp` 文件已填入内部 NEVPT2 数据库提供的 LFT 参数，这些参数来自预先计算的 CASCI/NEVPT2 AILFT 数值。得到的 $Ni^{II}$ 计算输入可直接运行，内容如下：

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

也可按从头算配体场理论一节（{ref}`sec:modelchemistries.casscf.AbInitioLFT`）所述，实际运行双壳层 AILFT 计算，生成相应的 `.nevpt2.lft.inp` 文件。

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

-   单电子 LFT 矩阵和 Slater–Condon 参数均可任意参数化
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

按常规方法用 orca_mapspc（{ref}`sec:utilities.mapspc`）处理 `*.out` 文件，即可生成 \*.dat 和 \*.stk 文件。用这些文件绘制的 XAS 谱见 {numref}`fig:LFT_XAS`。

(fig:LFT_XAS)=
```{figure} ../../images/Ni_L_edge_LFT_XAS.*

用 orca_lft 模拟的 $Ni^{2+}$ L 边 X 射线吸收光谱：孤立镍原子（红色）以及处于八面体场中的镍原子。
```

orca_lft 的功能之所以强大，在于它可以完全参数化。PARAMETERS 和 FUNCTIONS 子块的内置功能提供了这种灵活性。 
- **参数扫描** 对于任一参数，例如 D 壳层的自旋–轨道耦合（SOC）常数 `ZETA_D`，均可进行以下操作：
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

运行上述输入即可看到，新参数 `DOH`、`D1` 和 `D2` 均已成功定义：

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
单电子 LFT 矩阵按如下方式计入 Oh 对称性下的配体场分裂：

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
- 近期将提供详细教程，进一步介绍 orca_lft 的功能。
:::

(sec:utilities.crystalprep)=
## orca_crystalprep

ORCA 提供的 `orca_crystalprep` 工具可处理晶体学 `.cif` 文件或 `.xyz` 超胞文件，生成嵌入团簇计算所需的输入。

无论采用常规方法还是 Ionic-Crystal-QMMM 方法，嵌入团簇计算通常都需要定义 3 个区域：

1.  量子团簇（QC），采用量子力学方法处理。

2.  点电荷区（PC），用于表示固体环境。

3.  边界区（BR 或 ECP），位于 QC 与 PC 之间，主要用于防止两区之间发生电荷转移。

因此，首先必须生成超胞（.xyz），并按计算方案划分区域。其次，必须配平体系电荷。最后，将这些信息整合为适用的计算输入。

这一过程包含多个步骤，往往还涉及多个平台，因而

1.  操作复杂，

2.  耗时较长，

3.  使用不便。

`orca_crystalprep` 工具可自动生成适用于 ORCA 嵌入团簇计算的输入，使经验丰富的用户和初学者都能轻松设置此类计算。

`orca_crystalprep` 需要专用输入。在终端中直接执行：

```orca
orca_crystalprep
```

即可查看用法说明

```
**********************************************************************
Generate initial ORCA CrystalPrep Input
**********************************************************************

======================================================================
Usage: orca_crystalprep [Basename Input] [options]
======================================================================

----------------------------------------------------------------------
[Options]:
----------------------------------------------------------------------
-geninput                     Generate Initial Input
----------------------------------------------------------------------

**********************************************************************
Generate ORCA Embedding Cluster Inputs using the CrystalPrep Utility
**********************************************************************

======================================================================
Usage: orca_crystalprep [CrystalPrep Input]
======================================================================
```

以及各个选项：

```
------------------------------------------------------------------------------------------------------------
[CrystalPrep Input Options]:
-------------------------------------------------------------------------------------------------------------
General Definitions
-------------------------------------------------------------------------------------------------------------
DoCIF                       true                     This will process a .cif file                         
DoXYZ                       true                     This will process a .xyz file                         
InputCIF                    "CIFFileName"            Set the name of the CIFFileName                     
InputXYZ                    "XYZFileName"            Set the name of the XYZFileName                     
-------------------------------------------------------------------------------------------------------------
SuperCell Construction Definitions
-------------------------------------------------------------------------------------------------------------
DoSuperCell                 true                     Flag to generate a SuperCell                          
SCDimension                 "axbxc"                  The Dimension of the SuperCell (e.g. "1x1x1")     
InputCIF                    "CIFFileName"            Set the name of the CIFFileName                     
InputXYZ                    "XYZFileName"            Set the name of the XYZFileName                     
-------------------------------------------------------------------------------------------------------------
Special Tasks on SuperCells
-------------------------------------------------------------------------------------------------------------
DoFractional                 true                    Flag to Transform Cartesian to Fractional coordinates   
DoSymmetryOperations         true                    Flag to enforce using built in Symmetry Operations      
DoHemiSphereSC               true                    Flag to request a Hemisphere Super Cell build           
DoSymetricSC                 true/false              Flag to request a Symmetric Super Cell build            
                             false => Origin Build    :  0 - ra,   0 - rb,   0 - rc  => Default for Now!                     
                             true  => Symmetric Build :  -ra - ra, -rb - rb, -rc - rc                                         
-------------------------------------------------------------------------------------------------------------
Embedding Cluster Definitions
-------------------------------------------------------------------------------------------------------------
DoEmbedding                  true                    Flag to generate the files for the embedding approach   
UseVolumeCriterion           true                    Volume Criterion to generate layers                     
UseDistanceCriterion         true                    Distance Criterion to generate layers                   
CellVolumeFraction           value                   Cell(UniCell/SuperCell) fraction (default 1.0)          
DoMolecularFragments         value                   Define Molecular Fragments during the build             
DoSimpleInput                true                    Flag to generate a conventional Embedding Cluster input 
DoICQMMMInput                true                    Flag to generate a Ionic-Crystal-QMMM input             
DoMCQMMMInput                true                    Flag to generate a Mol-Crystal-QMMM input               
WritePDB                     true                    Flag to run a Ionic-Crystal-QMMM input from a PDF file  
QCCharge                     Charge Number           Specify the total QC Charge                             
QCMult                       Multiplicity Number     Specify the total Multiplicity                          
-------------------------------------------------------------------------------------------------------------
Special Tasks on Embedding Cluster Construction/Definition
-------------------------------------------------------------------------------------------------------------
DoLayers                     true                    Request Layers Definition                               
1) Layers Definition. There are 2 Options:                                                                   
             a) The Differnt regions are build in layers as multipoles of the UnitCell                       
             b) The Differnt regions are build in layers around a predefined QC cluster via a QCAtom List    
QCLayers                     QC Layers Number        Specify the number of the QC Layers                     
ECPLayers                    ECP Layers Number       Specify the number of the ECP Layers                     
PCLayers                     PC Layers Number        Specify the number of the PC Layers                     
HFLayers                     HF Layers Number        Specify the number of the HF Layers                     
Example Input
QCLayers 1 
2) Atoms Definition. This is alternative to Layers Definition (e.g. DoLayers false)                          
NQCAtoms                     QC Atoms  Number        Specify the number of the QC Atoms                      
NHFAtoms                     HF Atoms  Number        Specify the number of the HF Atoms                      
NECPAtoms                    ECP Atoms  Number       Specify the number of the ECP Atoms                     
NPCAtoms                     PC Atoms  Number        Specify the number of the PC Atoms                      
QCAtoms                      QC Atoms  List          Specify the List   of the QC Atoms (e.g. 0,1,4,10...    
HFAtoms                      HF Atoms  List          Specify the List   of the HF Atoms (e.g. 0,1,4,10...    
ECPAtoms                     ECP Atoms  List         Specify the List   of the ECP Atoms (e.g. 0,1,4,10...   
PCAtoms                      PC Atoms  List          Specify the List   of the PC Atoms (e.g. 0,1,4,10...    
Example Input
NQAtoms= 4 
QCAtoms 0,1,4,10 
-------------------------------------------------------------------------------------------------------------
Request an Explicit Atom Definion in Ionic-Crystal-QMMM 
HINT: This is automatically Set to true if an Atom List (QC Atoms, ECP Atoms, ...) is provided by the user
-------------------------------------------------------------------------------------------------------------
SetQCAtoms                   true                    Set explicitely the QC Atoms                            
SetHFAtoms                   true                    Set explicitely the HF Atoms                            
SetECPAtoms                  true                    Set explicitely the ECP Atoms                           
SetPCAtoms                   true                    Set explicitely the PC Atoms                            
SetPC2Atoms                  true                    Set explicitely the PC2 Atoms                           
-------------------------------------------------------------------------------------------------------------
Load a User Defined QC Cluster
-------------------------------------------------------------------------------------------------------------
LoadQCCluster                true                    Load the QC Cluster                                     
InputXYZ                   "QCXYZFileName"         Set the name of the QC XYZFileName                      
-------------------------------------------------------------------------------------------------------------
NOTE: This ALWAYS requires to build symmetric Super Cells. Hence DoSymetricSC turns on by default!           
-------------------------------------------------------------------------------------------------------------
STEPS:                                                                                                       
      1) Build a minimal (1x1x1 or 2x2x2) and define the QC cluster that is saved as QCXYZFileName           
      2) Build the actual SuperCell (e.g. 10x10x10) by Loading the QC cluster                                
         and define the QC cluster that is saved as QCXYZFileName                                            
      3) Build the Embedded Cluster around the Loaded QC employin the Layers scheme                          
-------------------------------------------------------------------------------------------------------------
Redefine SuperCell Origin. This is for shifting the center origin to a desired atom during the SC Construction  
This Helps to automatically construct desired Cluster structures using the Layers Definition 
-------------------------------------------------------------------------------------------------------------
ShiftOrigin                  true                    Request Origin Shift  to a particular Atom              
ChosenAtom                   an Atom Number          The Number of the Chosen atom (e.g. 2)                  
-------------------------------------------------------------------------------------------------------------
Neutralize the Embedded Cluster in the Simple Input
Note that in the Ionic-Crustal QMMM Input this step is taken care on demand during the QM/MM run
-------------------------------------------------------------------------------------------------------------
ChargePoints                the charge points        Specify the number of the charge points (default 1000)  
ChargeStep                  the charge points        Define the step during the iterations (default 0.01)    
ChargeThres                 the threshold            Define the neutralization threshold (default 0.01)      
Neutralization Schemes:                                                                                      
NeutralizingScheme1         true                 ->  Neutralization is based on All Charges                  
NeutralizingScheme2         true                 ->  Neutralization is based on different charges            
                                                     Equiping the ECP and PC regions                         
NeutralizingScheme3         true                 ->  Neutralization is based on PC2 Region                   
-------------------------------------------------------------------------------------------------------------
Special Definitions for the .metainfo File in the Ionic-Crustal QMMM
This helps Setting Charge/Spin in a specific atom type
It can also aid the neutralization step of the Embedded Cluster in the Simple Input 
-------------------------------------------------------------------------------------------------------------
NAtomTypes                  Number of Atom Types     Specify The Atom types that will be defined             
Example Input
#-------------------------
#Atom Type Charge Spin
#-------------------------
AtomTypes 2
Co    1    2.0   1.5
Co    2    3.0   0
end
This specifies the local Spin and Charge of a Td HS Co2+ center (Type 1) and a OH Co3+ center (Type 2)
During the Embedding cluster construction
-------------------------------------------------------------------------------------------------------------
```

首先，可运行以下命令，让 `orca_crystalprep` 工具生成自身所需的输入：

```orca
orca_crystalprep crystalprep.inp -geninput
```

这将生成一个初始输入文件：

```
---------------------------------------------------------------------------------
Initial Input: crystalprep.inp for Orca_CrystalPrep has been generated. All Done! 
---------------------------------------------------------------------------------
```

其内容如下：

```orca
%crystalprep


#************************
#Read CIF/XYZ
#************************
DoCIF true  

#------------------------
#INPUT CIF/XYZ
#------------------------
#InputCIF "CIFName.cif"
#------------------------
#Set Special Tasks
#------------------------
#SpaceGroupNumber 200

#************************
#Generate SuperCell      
#************************
DoSuperCell true
SCDimension "1x1x1"

#************************
#Setup Embedding Approach
#************************
DoEmbedding true
DoLayers true

#------------------------
#Atom Type Charge Spin
#------------------------
#NAtomTypes 2
#Co 1 2.0  1.5
#Co 2 3.0  0.0

#************************
#Generate Inputs
#************************
#DoSimpleInput true
#DoICQMMMInput true

#Neutralize true
#QCCharge 0
#QCMult 1
#------------------------
end
```

如 {numref}`fig:CrystalPrep_ICQMMM` 所示，指定所需的 `*.cif` 或 `*.xyz` 文件名并设置相应选项，即可生成可直接运行的嵌入团簇计算输入。

(fig:CrystalPrep_ICQMMM)=
```{figure} ../../images/CrystalPrep_ICQMMM.*

嵌入团簇 IC-QM/MM 输入的生成
```

默认采用分层方法构建嵌入团簇结构，各结构层按晶胞的整数倍或分数倍生成。

晶胞分数以体积为单位，用以下关键词指定：

```orca
CellVolumeFraction N #by default N=1
```

下面以 NaCl 为例详细说明。目标是生成一套完整的嵌入团簇计算输入，包括：

1.  由 nacl.cif 文件构建的 20×20×20 超胞，

2.  含 1 个 QC 层和 1 个 ECP 层的嵌入团簇，以及

3.  一份 IC-QM/MM 嵌入团簇计算输入。

使用以下 ORCA 输入文件，通过 `%crystalprep` 块调用 `orca_crystalprep` 程序，即可完成上述准备工作：

```orca
%crystalprep


#************************
#Read CIF/XYZ
#************************
DoCIF true

#------------------------
#INPUT CIF/XYZ
#------------------------
InputCIF "nacl.cif"

#************************
#Generate SuperCell
#************************
DoSuperCell true
SCDimension "20x20x20"

#************************
#Setup Embedding Approach
#************************
DoEmbedding true
DoLayers true

#------------------------
#Atom Type Charge Spin
#------------------------
NAtomTypes 2
Na 0  1.0  0.0
Cl 1 -1.0  0.0

#************************
#Generate Inputs
#************************
DoICQMMMInput true
QCCharge 0
QCMult 1  
#------------------------
end
```

首先，`the orca_crystalprep` 处理 nacl.cif 文件，生成晶胞和所要求的 20×20×20 超胞：

```
-------------------------------------------------------------
Reading Information from the provided CIF file: nacl.cif
-------------------------------------------------------------

------------------------Unit Cell Parameters-----------------
Hermann-Mauguin Space Group:     P1
Space Group ID:                1
Unit Cell Symmetry:                
Unit Cell Volume:             46.09
Unit Cell alpha angle:        60.00
Unit Cell beta angle:         60.00
Unit Cell gamma angle:        60.00
Unit Cell alpha length:       4.024
Unit Cell beta length:        4.024
Unit Cell gamma length:       4.024
Atom   Type   AO    x     y     z    occ
Na     0     11 0.000 0.000 0.000  1.00
Cl     1     17 0.500 0.500 0.500  1.00
Done
-------------------------------------------------------------

----------Making a SuperCell with 20x20x20 dimensions-----------
Unit Cell:
0          1          2    
0       4.024000   0.000000   0.000000
1       0.000000   4.024000   0.000000
2       0.000000   0.000000   4.024000

Transformation Matrix:
0          1          2    
0      80.480000   0.000000   0.000000
1       0.000000  80.480000   0.000000
2       0.000000   0.000000  80.480000


---------------------------------------------------------------------
Saving xyz file: nacl4.cif_20x20x20.xyz                   ...Done
---------------------------------------------------------------------
```

随后，开始构建嵌入团簇结构：

```
------------Making a Embedding Cluster Input ------------
------------Using the Layers Approach with: ------------
QC_Layers: 1
ECP_Layers: 1
PC_Layers: 1
--------------
Preparing Inputs ...
```

接着，将距超胞（`.xyz`）中心最近的原子指定为中心：

```
-------------------------------
The Center of XYZ Coordinates
-------------------------------
41.246, 41.246, 41.246
-------------------------------
Closest Atom to Center
-------------------------------
Na(4630) 40.240, 40.240, 40.240
-------------------------------
Shifting Origin to closest atom
-------------------------------
40.240, 40.240, 40.240
```

然后自动生成各层：

```
--------------------------------------
Saving Generated Layers XYZ Files ...
--------------------------------------
Saving Layer 0 XYZ File: nacl.cif_20x20x20.xyz_0.xyz
Saving Layer 1 XYZ File: nacl.cif_20x20x20.xyz_1.xyz
Saving Layer 2 XYZ File: nacl.cif_20x20x20.xyz_2.xyz
Saving Layer 3 XYZ File: nacl.cif_20x20x20.xyz_3.xyz
Saving Layer 4 XYZ File: nacl.cif_20x20x20.xyz_4.xyz
Saving Layer 5 XYZ File: nacl.cif_20x20x20.xyz_5.xyz
Saving Layer 6 XYZ File: nacl.cif_20x20x20.xyz_6.xyz
Saving Layer 7 XYZ File: nacl.cif_20x20x20.xyz_7.xyz
Saving Layer 8 XYZ File: nacl.cif_20x20x20.xyz_8.xyz
Saving Layer 9 XYZ File: nacl.cif_20x20x20.xyz_9.xyz

--------------------------------------
Saving Generated Layers PDB File ...
--------------------------------------
```

接下来构建嵌入团簇：

```
--------------------------------------
Saving Generated Cluster XYZ Files ...
--------------------------------------
Saving QC XYZ File: nacl.cif_20x20x20.xyz_QC.xyz
Saving ECP Region XYZ File: nacl.cif_20x20x20.xyz_ECP.xyz
Saving PC Region XYZ File: nacl.cif_20x20x20.xyz_PC.xyz
```

最后，生成 IC-QM/MM 嵌入团簇：

```
--------------------------------------
Saving Embedding Cluster Inputs ...
--------------------------------------
Saving ICQMMM Input: nacl.cif_20x20x20.xyz.ICQMMM.inp
Done
--------------------------------------------------------------
```

离子晶体 QM/MM 计算需要生成一个简单的力场，并将其存入 `*.prms` 文件，见 {ref}`sec:multiscalesimulations.qmmm.orca` 节。所需信息（包括电荷和自旋）取自 `.metainfo` 文件。借助 `orca_crystalprep` 工具，可从外部设置 `.metainfo` 文件中的电荷和自旋，方法如下：

首先，在处理 .cif 文件时，为不对称单元中识别出的所有原子分配原子类型。

```
Atom   Type   AO    x     y     z    occ
Na     0     11 0.000 0.000 0.000  1.00
Cl     1     17 0.500 0.500 0.500  1.00
```

在 `orca_crystalprep` 的输入中，可按如下方式为指定原子类型设置电荷和自旋：

```orca
NAtomTypes 2
Na 0  1.0  0.0
Cl 1 -1.0  0.0
```

随后通过 `.metainfo` 文件传递这些信息。

```orca
18522 
# atom nr. - element - atom type - formal charge - formal spin - molecule nr
0  Na   0  1  0           1
1  Na   0  1  0           1
2  Na   0  1  0           1
...

9261  Cl   1 -1  0        1
9262  Cl   1 -1  0        1
9263  Cl   1 -1  0        1
...
```

完成准备步骤后，构建的嵌入团簇如 {numref}`fig:Embedded_Cluster` 所示。

(fig:Embedded_Cluster)=
```{figure} ../../images/Embedded_Cluster.*

生成的嵌入团簇。QC 为 ${Na_4}{Cl_4}$，红点表示 ECP 区，绿色和紫色小点表示 PC 区。
```

生成的 IC-QM/MM 嵌入团簇计算输入如下：

```orca
!Ionic-Crystal-QMMM
#Include Method
```

```orca
%qmmm
#--------Define the Cluster---------
ORCAFFFilename= ""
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

*pdbfile 0  1 nacl.cif_20x20x20.pdb
```

从 ORCA 6.1 开始，orca_crystalprep 工具在以下方面扩展了功能：

- **处理多种 .cif 文件**

原则上，程序可处理任意类型的 .cif 文件，为从分子到固体的各类化学体系构建多种超胞，涵盖不同的结构复杂度和空间群对称性，如图 {numref}`fig:SuperCells_CrystalPrep` 所示。自国际晶体学联合会（IUCr）推出晶体学信息文件（.cif）以来，其文件结构已发生显著变化。早期 .cif 文件，尤其是 CIF 核心词典标准化之前生成的文件，头部格式往往不一致，缺少 _symmetry_space_group_name_H-M、_cell_length_a 或 _atom_site_label 等标准数据项。这些文件常采用自定义记号或缩写，单位、对称操作、出版物引用等重要元数据也往往不完整，甚至完全缺失。符合 IUCr 核心 CIF 词典和 mmCIF 词典的现代 .cif 文件遵循严格定义的语法，并包含丰富的元数据，有助于数据互操作、结果复现和自动化处理。具体改进包括明确的数据块命名约定、记录原子位置的分层循环结构，以及通过 _space_group_symop_operation_xyz 等数据项明确定义的对称操作。鉴于这些差异，现代 .cif 解析器必须足够灵活，既能兼容不同的文件结构，又能准确提取其中的晶体学信息。这包括正确识别和解读《国际晶体学表》所定义的全部 230 个晶体学空间群及其相应子群的对称操作和晶格参数。这种稳健性对于晶体学和材料科学中可靠的对称性分析、结构精修和高通量计算流程至关重要。为此，Orca_crystalprep 内置了对称操作库，并会尝试修复 .cif 文件中可能存在的缺陷。若未检测到对称操作，程序会自动启用该库，也可通过关键词 `SymmetryOperations true` 显式启用。 



以 CeO2 为例，用 orca_crystalprep 生成球形超胞的输入文件如下 


(fig:SuperCells_CrystalPrep)=
```{figure} ../../images/SuperCells_CrystalPrep.*

使用 orca_crystalprep 工具生成的各类超胞

```

```orca
%crystalprep


#************************
#Read CIF/XYZ
#************************
DoCIF true                #Turn on the cif file reading

#------------------------
#INPUT CIF/XYZa
#------------------------
InputCIF "CeO2.cif"       #The cif file 
#------------------------
#Set Special Tasks
#------------------------

#************************
#Generate SuperCell
#************************
DoSuperCell true           #Turn on the supecell construction
SCDimension "10x10x10"     #Construct a 10x10x10 supercell
DoSymetricSC true          #Construct symmetric supercell 
DoSymmetryOperations true  #Use the buildin Crystallographic database
DoHemiSphereSC true/false  #Build the supecell in cubic or hemisphere fashion
PrintLevel 2
#************************
#Setup Embedding Approach
#************************
DoEmbedding false          #Turn off the Embended Cluster generation
```

运行后，程序将处理 .cif 文件

```orca
*************** ORCA CRYSTALPREP TOOL ************

-------------------------------------------------------------
Reading Information from the provided CIF file: CeO2.cif
-------------------------------------------------------------

------------------------Unit Cell Parameters-----------------
Hermann-Mauguin Space Group:     P1
Space Group ID:                1
Unit Cell Symmetry:                
Unit Cell Volume:            163.40
Unit Cell alpha angle:        90.00
Unit Cell beta angle:         90.00
Unit Cell gamma angle:        90.00
Unit Cell alpha length:       5.467
Unit Cell beta length:        5.467
Unit Cell gamma length:       5.467
Atom   Type  AO    x     y     z    occ   ox
 Ce     0    58 0.000 0.000 0.000  1.00  4.00
 Ce     1    58 0.000 0.500 0.500  1.00  4.00
 Ce     2    58 0.500 0.000 0.500  1.00  4.00
 Ce     3    58 0.500 0.500 0.000  1.00  4.00
 O      4     8 0.250 0.750 0.750  1.00 -2.00
 O      5     8 0.750 0.250 0.250  1.00 -2.00
 O      6     8 0.250 0.250 0.250  1.00 -2.00
 O      7     8 0.750 0.750 0.750  1.00 -2.00
 O      8     8 0.750 0.750 0.250  1.00 -2.00
 O      9     8 0.250 0.250 0.750  1.00 -2.00
 O     10     8 0.750 0.250 0.750  1.00 -2.00
 O     11     8 0.250 0.750 0.250  1.00 -2.00
Done
-------------------------------------------------------------

----------Making a SuperCell with 10x10x10 dimensions-----------
Doing Symmetry Operations ...
Detected   1 Operations for 
Hermann-Mauguin Space Group:     P1
Space Group ID:                  1
Done
Unit Cell:
                  0          1          2    
      0       5.467000   0.000000   0.000000
      1       0.000000   5.467000   0.000000
      2       0.000000   0.000000   5.467000

Transformation Matrix:
                  0          1          2    
      0      54.670000   0.000000   0.000000
      1       0.000000  54.670000   0.000000
      2       0.000000   0.000000  54.670000

-----------------------------
Super Cell Origin:   0,   0,   0
-----------------------------
-----------------------------
The Center of XYZ Coordinates
-----------------------------
2.278, 2.278, 2.278

---------------------------------------------------------------------
Saving xyz file: CeO2.cif_10x10x10.xyz                   ...Done
---------------------------------------------------------------------


*************** ORCA CRYSTALPREP TOOL TERMINATED SUCCESFULLY ************
```

并生成图 {numref}`fig:CeO2_Supecells_CrystalPrep` 所示的 10x10x10 球形超胞。默认采用立方体构建方式（a），启用关键词 `DoHemiSphereSC` 时则采用半球构建方式（b）。立方体方案适合构建嵌入团簇以研究体相化学问题，例如计算半导体的光学带隙（{cite}`Dittmer2019`）。半球方案则有望用于构建研究表面问题的嵌入团簇，例如计算分子在表面的吸附能（{cite}`kubas2016surface`）。


(fig:CeO2_Supecells_CrystalPrep)=
```{figure} ../../images/CeO2_Supecells_CrystalPrep.*

分别采用立方体（左）和半球（右）方式构建的 CeO2 10x10x10 超胞
```

- **启用自定义 QC.xyz 文件的加载功能**

从 ORCA 6.1 起，可直接在 orca_crystalprep 中生成并加载自定义 QC 文件。 

启用关键词 `DoSymetricSC` 即可使生成的所有超胞具有相同的中心。因此，对于 CeO2，可先生成一个 1x1x1 或 2x2x2 的最小超胞，再构建或调整 QC.xyz 文件（本例为 Ce24O64.xyz）。随后设置 `LoadQCCluster true`，重新运行 orca_crystalprep 即可加载该 QC 文件。 

```orca
%crystalprep


#************************
#Read CIF/XYZ
#************************
DoCIF true

#------------------------
#INPUT CIF/XYZa
#------------------------
InputCIF "CeO2.cif"
InputQCXYZ "Ce24O64.xyz"
LoadQCCluster true
#------------------------
#Set Special Tasks
#------------------------
#SpaceGroupNumber 200

#************************
#Generate SuperCell
#************************
DoSuperCell true
SCDimension "10x10x10"
PrintLevel 2
#************************
#Setup Embedding Approach
#************************
DoEmbedding true
DoSymetricSC true
DoSymmetryOperations true
DoHemiSphereSC true
CellVolumeFraction 0.01
DoLayers true
ECPLayers 3
#------------------------
#Atom Type Charge Spin
#------------------------
NAtomTypes 12
 Ce     0    4.0  0.0
 Ce     1    4.0  0.0
 Ce     2    4.0  0.0
 Ce     3    4.0  0.0
 O      4    -2.0  0.0
 O      5    -2.0  0.0
 O      6    -2.0  0.0
 O      7    -2.0  0.0
 O      8    -2.0  0.0
 O      9    -2.0  0.0
 O     10    -2.0  0.0
 O     11    -2.0  0.0

#************************
#Generate Inputs
#************************
#------------------------
# Simple/IC-QMMM inputs
#------------------------
DoICQMMMInput true

#------------------------
#QCCharge 0
#QCMult 1
#------------------------
end
```

这样即可生成图 {numref}`fig:CeO2_embedded_cluster` 所示的嵌入团簇，其中包含自定义量子团簇 QC=$[Ce_{24}O_{48}]^0$ 和 3 层有效芯势（ECP）。

在此情况下，程序默认根据所选 QC 团簇的体积生成 ECP 区和点电荷（PC）区的各层。此时宜用 `CellVolumeFraction 0.01` 指定晶胞体积的一个较小分数，以相应的体积作为生成各层的判据。

(fig:CeO2_embedded_cluster)=
```{figure} ../../images/CeO2_embedded_cluster.*

由量子团簇 QC=$[Ce_{24}O_{48}]^0$ 和 3 层 ECP 构建的 CeO2 嵌入团簇
```

最后，orca_crystalprep 生成如下 IC-QM/MM 输入文件 

```orca
!Ionic-Crystal-QMMM
#Include Method


%qmmm
#--------Define the Cluster---------
ORCAFFFilename= "CeO2.cif_10x10x10.ORCAFF.prms"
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

*pdbfile 0  1 CeO2.cif_10x10x10.pdb

```

QC、ECP 和 PC 区的信息从生成的 `.pdb` 文件中读取。

-   有关 IC-QM/MM 和一般 QM/MM 模块的更多信息，见 {ref}`sec:multiscalesimulations.qmmm.orca` 节。

-   有关 `orca_crystalprep` 工具和嵌入方法的更多细节与示例，见教程《用嵌入团簇方法处理固体》。
