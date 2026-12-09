```{index} STEOM
```

(sec:spectroscopyproperties.steom)=
# 用 STEOM-CCSD 计算激发态

```{index} 用 STEOM 计算激发态
```

EOM-CCSD 计算激发能的成本按 O($N^{6}$) 增长，对于大体系往往难以承受，因此需要更紧凑的波函数拟设。通过第二次相似变换，可将最终的矩阵对角化限制在 CIS 空间内。Marcel Nooijen 及其合作者据此提出的 STEOM-CCSD 方法 {cite}`Rodney1997JCP` 可高效、准确地计算激发能。

(sec:spectroscopyproperties.steom.general)=
## 概述

标准 EOM-CC 方法在单、双激发空间中对角化变换后的哈密顿量，求得相对于参考态的电离态、电子附着态或激发态。STEOM-CC 进一步作第二次相似变换：

$$\begin{aligned}
\hat{G}=\{e^{\hat{S} }\}^{-1}\hat{\bar{H} }\{e^{\hat{S} }\}\end{aligned}$$

变换算符 $\hat{S}$ 包含单激发和双激发，定义为

$$\begin{aligned}
\hat{S}=\hat{S}^{IP}+\hat{S}^{EA},\end{aligned}$$

$$\begin{aligned}
\hat{S}^{IP}=S_{i^{\prime} }^{m}\hat{E}^{m}_{i^{\prime} }+\dfrac{1}{2}S^{mb}_{ij}\hat{E}^{mb}_{ij},\end{aligned}$$

$$\begin{aligned}
\hat{S}^{EA}=S^{a^{\prime} }_{e}\hat{E}_{e}^{a^{\prime} }+\dfrac{1}{2}S^{ab}_{ej}\hat{E}^{ab}_{ej}.\end{aligned}$$

在上式中，$m$ 和 $e$ 分别为空穴型和粒子型活性指标，撇号表示仅取非活性轨道。算符 $\hat{S}$ 的振幅按如下条件确定：在二次量子化表示下，变换后的哈密顿量的以下矩阵元为零。

$$\begin{aligned}
g_{i^{\prime} }^{m}=g_{ij}^{mb}=g^{a^{\prime} }_{e}=g^{ab}_{ej}=0\end{aligned}$$

此外，求解 CCSD 方程后 $\bar{H}$ 中原本为零的矩阵元仍然为零。上述方程对 $\hat{S}$ 是线性的，等价于单价粒子问题的福克空间多参考耦合簇方程。但为保证数值稳定性，实际将这些方程改写为矩阵对角化问题，分别作为 IP-EOM-CCSD 和 EA-EOM-CCSD 问题求解。随后，从已收敛的计算中选取对应于活性空穴和活性粒子的适当本征向量，施以中间归一化，分别提取 $\hat{S}^{IP}$ 和 $\hat{S}^{EA}$。完整流程如下：

-   求解基态耦合簇方程。

-   构造经第一次相似变换的哈密顿量 $\hat{\bar{H} }=e^{-\hat{T} }\hat{H}e^{\hat{T} }$。

-   求解 IP-EOM 和 EA-EOM 方程。

-   提取 $\hat{S}$ 振幅。

-   构造经第二次相似变换的哈密顿量 $\hat{\bar{G} }=e^{-\hat{S} }\hat{\bar{H} }e^{\hat{S} }$。

-   在 CIS 空间中将 $\hat{\bar{G} }$ 对角化。

该方法的优势在于，可将一次 O($N^{6}$) 标度的迭代对角化替换为两个 O($N^{5}$) 标度的迭代步骤、一个 O($N^{5}$) 标度的非迭代步骤和一个 O($N^{4}$) 标度的迭代矩阵对角化步骤。所谓“隐式三激发”项保证了激发态的电荷转移可分性，而 EOM-CCSD 不具备这一性质。此外，由于最后的对角化在 CIS 空间内完成，自旋适配很容易实现，无需采用复杂的自旋轨道实现即可得到自旋多重度为三的激发态。

近来，STEOMCC 方法也已在 UHF 框架下推广至开壳层体系 {cite}`huntington2017UHFSTEOM` {cite}`casanova_neese_2024`。此时算符 $\hat{S}^{IP}$ 和 $\hat{S}^{EA}$ 的表达式为

$$\begin{aligned}
\hat{S}^{IP}&=\frac{1}{2}\sum_{i,e,a,b}s_{ie}^{ab}\big\{\hat{a}^{\dagger}\,\hat{b}^{\dagger}\,\hat{e}\,\hat{i}\big\}+\sum_{\bar{i},e,\bar{a},b}s_{\bar{i}e}^{\bar{a}b}\big\{\hat{\bar{a} }^{\dagger}\,\hat{b}^{\dagger}\,\hat{e}\,\hat{\bar{i} }\big\}\nonumber\\
&+\frac{1}{2}\sum_{\bar{i},\bar{e},\bar{a},\bar{b} }s_{\bar{i}\bar{e} }^{\bar{a}\bar{b} }\big\{\hat{\bar{a} }^{\dagger}\,\hat{\bar{b} }^{\dagger}\,\hat{\bar{e} }\,\hat{\bar{i} }\big\}+\sum_{i,\bar{e},a,\bar{b} }s_{i\bar{e} }^{a\bar{b} }\big\{\hat{a}^{\dagger}\,\hat{\bar{b} }^{\dagger}\,\hat{\bar{e} }\,\hat{i}\big\},\\
\widehat{S}_{-}&=\frac{1}{2}\sum_{i,j,a,m}s_{ij}^{am}\big\{\hat{a}^{\dagger}\,\hat{m}^{\dagger}\,\hat{j}\,\hat{i}\big\}+\sum_{\bar{i},j,\bar{a},m}s_{\bar{i}j}^{\bar{a}m}\big\{\hat{\bar{a} }^{\dagger}\,\hat{m}^{\dagger}\,\hat{j}\,\hat{\bar{i} }\big\}\nonumber\\
&+\frac{1}{2}\sum_{\bar{i},\bar{j},\bar{a},\bar{m} }s_{\bar{i}\bar{j} }^{\bar{a}\bar{m} }\big\{\hat{\bar{a} }^{\dagger}\,\hat{\bar{m} }^{\dagger}\,\hat{\bar{j} }\,\hat{\bar{i} }\big\}+\sum_{i,\bar{j},a,\bar{m} }s_{i\bar{j} }^{a\bar{m} }\big\{\hat{a}^{\dagger}\,\hat{\bar{m} }^{\dagger}\,\hat{\bar{j} }\,\hat{i}\big\}.\end{aligned}$$

这里用上划线区分 $\beta$ 轨道和 $\alpha$ 轨道。求解附着一个 $\alpha$ 电子的 UHF EA-EOM-CCSD 方程，即可得到振幅 $\big\{s_{ie}^{ab}, s_{\bar{i}e}^{\bar{a}b}\big\}$；振幅 $\big\{s_{\bar{i}\bar{e} }^{\bar{a}\bar{b} }, s_{i\bar{e} }^{a\bar{b} }\big\}$ 则从附着一个 $\beta$ 电子的 UHF EA-EOM-CCSD 计算中提取。类似地，分别针对移去一个 $\alpha$ 电子和一个 $\beta$ 电子求解彼此解耦的 UHF IP-EOM-CCSD 问题，即可得到两组振幅 $\big\{s_{ij}^{am}, s_{\bar{i}j}^{\bar{a}m}\}$ 和 $\big\{s_{\bar{i}\bar{j} }^{\bar{a}\bar{b} }, s_{i\bar{j} }^{a\bar{m} }\big\}$。因此，一次 UHF STEOMCC 计算包含两次独立的 IP 计算（计算量为 O($N^{5}$)）和两次独立的 EA 计算（计算量为 O($N^{5}$)）。

EOM-CCSD 的所有加速选项也适用于 STEOMCC，包括 CCSD(2)（仅适用于 RHF 实现）和 COSX。STEOMCC 计算中最重要的步骤是 IP-EOM 和 EA-EOM 计算。这些步骤由 EOM-CCSD 模块执行，相关关键词与 {ref}`sec:spectroscopyproperties.eom` 中所述相同。RHF STEOM 模块专用的关键词如下：

```orca
%mdci
#
#RHF STEOM parameters - defaults displayed
DoCISNat true     # automatic selection of active space       
NActIP  3         # number of states defined as active in the IP calculation
NActEA  2         # number of states defined as active in the EA calculation
DoTriplet false   # target state of triplet multiplicity
DoDbFilter true   # filters out states with doubles excitation  character 
DoNewActSch true  # new active space selection scheme for STEOM-CCSD                             
DoSOLV            # perturbative correction for solvation effects (experimental) 
#
#Default values for automatic active space selection scheme
OThresh 0.001   # Cut off occupation of CIS natural orbitals in IP calculation 
VThresh 0.001   # Cut off occupation of CIS natural orbitals in EA calculation 
IPSThrs 80      #  The percentage singles threshold for the IP calculation
EASThrs 80      #  The percentage singles threshold for the EA calculation
end
```

UHF STEOM 模块的相关关键词如下：

```orca
%mdci
#UHF STEOM parameters - defaults displayed
DoCISNat true        # automatic selection of active space       
NActIP_a  3          # number of states defined as active in the IP calculation 
                     # for the removal of an α electron
NActIP_b  3          # number of states defined as active in the IP calculation 
                     # for the removal of a β electron
NActEA_a  2          # number of states defined as active in the EA calculation 
                     # for the attachment of an α electron
NActEA_b 2           # number of states defined as active in the EA calculation 
                     # for the attachment of a β electron
DoDbFilter true      # filters out states with doubles excitation  character 
UseQROs  false       # use QROs or not
DoNewActSch true     # new active space selection scheme for STEOM-CCSD                             
#Default values for automatic active space selection scheme
OThresh 0.001        # Cut off occupation of CIS natural orbitals in tIP calculations
VThresh 0.001        # Cut off occupation of CIS natural orbitals in EA calculations 
IPSThrs 80           #  The percentage singles threshold for the IP calculations
EASThrs 80           #  The percentage singles threshold for the EA calculations
end
```

(sec:spectroscopyproperties.steom.active)=
## 活性空间的选择

STEOM-CC 结果取决于 EOMIP 和 EOMEA 计算中选作活性根的数目。ORCA 利用态平均 CIS 自然跃迁轨道（NTO）自动选择这些根。初始 CIS 计算默认包含的根数等于 STEOM 所请求的根数（`NRoots`），也可通过增大 `NRootsCISNAT` 纳入更多根。随后根据预设占据数阈值选择 EOMIP 和 EOMEA 计算的活性轨道，相应阈值分别由 `OThresh` 和 `VThresh` 控制。有两种活性空间选择方式：一种按 NTO 占据百分比选择，见文献 {cite}`Dutta2017STEOM`；另一种是较新且更稳健的绝对占据数判据，也是当前实现的默认选择。将 `DoNewActSch` 设为 false 可恢复旧的占据百分比方案（不推荐）。

也可手动选择活性空间：将 `DoCISNat` 设为 false，再将 `NActIP` 和 `NActEA`（RHF STEOM）或 `NActIP_a`、`NActIP_b`、`NActEA_a` 和 `NActEA_b`（UHF STEOM）设为所需值。但不建议在常规计算中这样做。下面是一个闭壳层分子活性轨道选择过程的输出片段：

```orca
------------------------------------------
STATE AVERAGED NATURAL ORBITALS FOR ACTIVE SPACE SELECTION
------------------------------------------

Solving eigenvalue problem for the occupied space  ... Occupied block occupation :  
     0   0.000478 
     1   0.002266 
     2   0.169928 
     3   0.171663 
     4   0.310125 
     5   0.345541 
Orbital taken as active for IP roots:  
     0   0.345541 
     1   0.310125 
     2   0.171663 
     3   0.169928 
done
Solving eigenvalue problem for the virtual space   ... Virtual block occupation :  
     6   0.640886 
     7   0.332262 
     8   0.017272 
     9   0.005326 
    10   0.001752 
    11   0.000667 
    12   0.000574 
    13   0.000540 
    14   0.000160 
    15   0.000150 
    16   0.000139 
    17   0.000086 
    18   0.000082 
    19   0.000037 
    20   0.000023 
    21   0.000016 
    22   0.000013 
    23   0.000008 
    24   0.000003 
    25   0.000002 
    26   0.000001 
    27   0.000000 
    28   0.000000 
    29   0.000000 
    30   0.000000 
    31   0.000000 
    32   0.000000 
    33   0.000000 
    34   0.000000 
    35  -0.000000 
Orbital taken as active for EA roots :  
     0   0.640886 
     1   0.332262 
     2   0.017272 
done
 No of roots active in IP calculation:    4  
 No of roots active in EA calculation:    3
```

(sec:spectroscopyproperties.steom.tddftguess)=
## 使用 TD-DFT 密度选择活性空间 

除了利用 CIS 计算选择活性空间的根，也可采用基于 TD-DFT 的计算。请注意，使用 DFT Kohn-Sham 轨道计算 CCSD 基态能量可能导致不稳定并给出错误结果。

这一做法的主要用途是以 TD-DFT 电子密度启动 STEOM-CCSD 计算。TD-DFT 密度通常优于 CIS 密度，对某些化合物（例如金属配合物）尤其如此。计算所得的 TD-DFT 密度通常也比 CIS 密度稳定，但计算速度会变慢。

输入须按如下方式编写：

```orca
!RHF/UHF BHANDHLYP STEOM-CCSD TZVP 

%mdci
nroots 10
tddftguess true
end

%tddft
nroots 10
end

*xyz 0 1
```

可以使用任何 DFT 泛函，但建议选用含有相当比例 HF 交换的泛函。此外，还须在 mdci 块中将关键词 `TDDFTGuess` 设为 true，并加入含 `NRoots` 关键词的 tddft 块。两个输入块（`%mdci` 和 `%tddft`）中指定的根数必须相同。从 ORCA 6 起，也可对 UHF 参考态使用 TD-DFT 初猜。

(sec:spectroscopyproperties.steom.reliability)=
## 所算激发能的可靠性 

对 STEOM-CC 计算的任一态，只有当主导激发落在活性空间内时，其激发能才可靠。可用所得态的活性空间成分百分比检验这一点。该*后验*诊断量对闭壳层体系定义为

$$\begin{aligned}
A = \frac{\sum\limits_{m,e} C(m,e) \cdot C(m,e) }{\sum\limits_{i,a} C(i,a) \cdot C(i,a) }*100\end{aligned}$$

在 UHF 框架下则为

$$\begin{aligned}
A =\frac{\sum\limits_{m,e}C(m,e) \cdot C(m,e)+\sum\limits_{\bar{m},\bar{e} }C(\bar{m},\bar{ e}) \cdot C(\bar{m},\bar{ e}) }{\sum\limits_{i,a}C(i,a) \cdot C(i,a)+\sum\limits_{\bar{i},\bar{a} }C(\bar{i},\bar{a}) \cdot C(\bar{i},\bar{a}) } \cdot 100.\end{aligned}$$

若某个根的 $A$ 大于 98.0，即认为该根相对于活性空间已收敛。{cite}`Dutta2018eomvert`

```orca
------------------
STEOM-CCSD RESULTS
------------------

IROOT=  1:  0.145412 au     3.957 eV   31914.3 cm**-1
  Amplitude    Excitation
  -0.169361     4 ->   8
  -0.984822     7 ->   8

Percentage Active Character     99.86

  Amplitude    Excitation in Canonical Basis
  -0.166580     4 ->   8
  -0.975432     7 ->   8
  -0.124356     7 ->  13

IROOT=  2:  0.309409 au     8.419 eV   67907.5 cm**-1
  Amplitude    Excitation
   0.994141     7 ->   9

Percentage Active Character     99.78

  Amplitude    Excitation in Canonical Basis
  -0.990029     7 ->   9

IROOT=  3:  0.336993 au     9.170 eV   73961.4 cm**-1
  Amplitude    Excitation
  -0.994078     5 ->   8

Percentage Active Character     99.10

  Amplitude    Excitation in Canonical Basis
  -0.984116     5 ->   8
  -0.136769     5 ->  13

IROOT=  4:  0.357473 au     9.727 eV   78456.2 cm**-1
  Amplitude    Excitation
   0.181761     4 ->  10
   0.728209     6 ->   8
   0.611668     7 ->  10
  -0.191540     7 ->  12

Percentage Active Character     94.10

Warning:: the state may have not converged with respect to active space 
-------------------- Handle with Care -------------------- 

  Amplitude    Excitation in Canonical Basis
  -0.184144     4 ->  10
  -0.725183     6 ->   8
  -0.633718     7 ->  10

IROOT=  5:  0.386654 au    10.521 eV   84860.8 cm**-1
  Amplitude    Excitation
   0.980406     4 ->   8
  -0.178551     7 ->   8

Percentage Active Character     99.79

  Amplitude    Excitation in Canonical Basis
   0.971678     4 ->   8
   0.122877     4 ->  13
  -0.179242     7 ->   8

IROOT=  6:  0.444881 au    12.106 eV   97640.1 cm**-1
  Amplitude    Excitation
  -0.995150     6 ->   9

Percentage Active Character     99.69

  Amplitude    Excitation in Canonical Basis
  -0.989966     6 ->   9
```

如果某个态的 $\% active  character$ 小于 98，该态可能尚未相对于活性空间收敛，其激发能的可靠性也较低。此时应请求更多的根。

(sec:spectroscopyproperties.steom.remove)=
## 排除具有双激发特征的 IP 和 EA 态

为使 STEOM-CCSD 给出准确结果，第二次相似变换应仅纳入以单激发为主的态所对应的 $\hat{S}$ 振幅。ORCA 通过两项措施实现这一点。首先，默认启用根跟踪（`FollowCIS`），使求解收敛至以单激发初猜向量为主的态，从而避免计算相对于基态具有双激发特征的“卫星态”。其次，在已收敛的 IP 和 EA 根中，单激发成分百分比低于预设阈值（由 `IPThresh` 和 `EAThresh` 控制）的态会自动从第二次相似变换中排除。

```orca
EOM-CCSD RESULTS
----------------

IROOT=  1:  0.105316 au     2.866 eV   23114.2 cm**-1
  Amplitude    Excitation
   0.697547     x ->   8
IROOT=  2:  0.217925 au     5.930 eV   47829.1 cm**-1
  Amplitude    Excitation
  -0.701454     x ->   9
IROOT=  3:  0.304098 au     8.275 eV   66741.8 cm**-1
  Amplitude    Excitation
  -0.700458     x ->  10
IROOT=  4:  0.350387 au     9.535 eV   76901.1 cm**-1
  Amplitude    Excitation
   0.702705     x ->  11
IROOT=  5:  0.651462 au    17.727 eV  142979.4 cm**-1
  Amplitude    Excitation
   0.637352     x ->  12
   0.121747     x ->   8     4 ->  10
   0.177039     x ->   8     5 ->   9
   0.109987     x ->   9     5 ->   8
  -0.206789     x ->   8     7 ->  10
  -0.109870     x ->  10     7 ->   8

EA STATE=  0:  percentage singles     95.282 
EA STATE=  1:  percentage singles     96.981 
EA STATE=  2:  percentage singles     96.540 
EA STATE=  3:  percentage singles     97.844 
EA STATE=  4:  percentage singles     68.884 

Warning: high double excitation character, excluding from the STEOM transformation
 Final no active EA roots:    4
```

使用 CIS 自然跃迁轨道时，以双激发为主的 IP 态和 EA 态可能出现收敛困难。将 `DoDbFilter` 设为 true 可解决这一问题。

(sec:spectroscopyproperties.store)=
## 跃迁密度与差分密度

与 CIS 和 TD-DFT 计算类似，可在 STEOM 计算结束时将最终本征向量保存到文件“*job.cis*”中。在输入中设置 `DoStoreSTEOM true` 即可生成该文件，然后用 `orca_plot` 处理，得到差分密度和/或跃迁密度。

也可在 STEOM-CCSD 框架中进行自然跃迁轨道分析，方法见 {ref}`sec:spectroscopyproperties.tddft.natTransOrb`。将关键词 `DoSTEOMNatTransOrb` 设为 true 即可启用。

(sec:spectroscopyproperties.steom.properties)=
## 性质

STEOM 模块可采用多种近似计算偶极矩和跃迁矩（以及振子强度）。请引用我们关于这些经校正的 STEOM 跃迁密度的论文 {cite}`ghosh_new_2020`！从 ORCA 5 起，程序采用新的默认设置（`DoSimpleDens false`），其结果远优于以往的类 CIS 近似；采用完整方案时，质量可与 CC3 相当。

```orca
%mdci

DosimpleDens false  # Default, using STEOM-CCSD density + some doubles effect.
AddL2term true

DosimpleDens false  # using the STEOM-CCSD density + some doubles effect.
AddL2term true      # + neglected GS doubles
UpdateL1 true

DosimpleDens false  # using the STEOM-CCSD density + some doubles effect.
AddL2term true      # + neglected GS double + doubles from EOM-CCSD
UpdateL1 true       # (expensive, but of CC3 quality - see reference)
AddDDTerm true

end
```

如文献 {cite}`ghosh_new_2020` 所述，默认情况下，所有计算均应使用设置 `AddL2term true` 时得到的 STEOM-CCSD 密度。

(sec:spectroscopyproperties.steom.solvatation)=
## 溶剂化（实验性） 

在 STEOM-CCSD 中，可使用 ORCA 的 CPCM 溶剂化方案校正激发能和密度。 

要使用此功能，须在 `%mdci` 块中将关键词 `DoSolv` 设为 true，并给出简单关键词 `CPCM`（或 `SMD`）及溶剂名称。

```orca
!CPCM(ethanol) STEOM-CCSD TightSCF def2-TZVP def2-TZVP/C def2/J 

%mdci
Nroots 5
DoSolv true
end
```

(sec:spectroscopyproperties.steom.SOC)=
## 自旋–轨道耦合（实验性） 

使用关键词 `STEOMSOC true` 可在 STEOM-CCSD 中计算单重态与三重态之间的自旋–轨道耦合。请注意，目前所有 SOC 矩阵元和性质均**仅由右本征向量**计算！

(sec:spectroscopyproperties.steom.core)=
## 芯层激发

STEOM-CCSD（以及 bt-PNO-STEOM-CCSD）方法也可用于计算分子的 K 边芯层激发能。详见 {ref}`sec:spectroscopyproperties.eomcore.core-excitation`。

(sec:spectroscopyproperties.steom.trans)=
## 瞬态吸收

使用关键词 `DoTrans true` 可计算瞬态吸收谱，通过 `IRoot` 关键词选择目标激发态。
