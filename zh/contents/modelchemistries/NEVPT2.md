```{index} NEVPT2
```

(sec:modelchemistries.nevpt2)=
# N 电子价态微扰理论（NEVPT2）
N 电子价态微扰理论（NEVPT）属于内收缩方法，适用于 CASSCF/CAS-CI 型参考波函数。Angeli 等人发展的 NEVPT2 有两种形式：强收缩 NEVPT2（SC-NEVPT2）和部分收缩 NEVPT2（PC-NEVPT2）。{cite}`angeli2001journal,angeli2001chemical,angeli2002journal` 虽然 Angeli 等人将后者命名为“部分收缩”，其波函数实际上采用完全内收缩（FIC）。因此，本手册用“FIC-NEVPT2”代替 PC-NEVPT2。NEVPT2 具有多项优良性质：

-   由于选用 Dyall 哈密顿算符 {cite}`dyall1995journal` 作为零阶哈密顿算符，**不存在侵入态问题**。

-   **零阶哈密顿算符在微扰函数空间中为对角形式**，因而无需求解线性方程组。

-   **严格满足大小一致性**：两个互不相互作用的体系的总能量，等于两个孤立体系各自能量之和。

-   **在活性子空间内作酉变换时保持不变**。

-   **强收缩形式**：微扰函数仅通过各自的活性部分相互作用。不同子空间相互正交，因而无需额外耗时进行正交化。

-   **完全内收缩形式**：对非活性子空间内及虚轨道子空间内的轨道旋转均具有不变性。
    
这两种方法给出的能量精度均与 CASPT2 相近。{cite}`havenith_calibration_2004,schapiro_assessment_2013` ORCA 同时实现了强收缩和完全内收缩 NEVPT2，并提供多种近似方案，显著扩大了可处理的体系规模，使 NEVPT2 适于大规模应用，包括使用[大型基组](sec:modelchemistries.nevpt2.f12)、处理[大分子](sec:modelchemistries.nevpt2.dlpno)和采用[扩展的活性空间](sec:modelchemistries.nevpt2.ice)。

除相关能校正外，ORCA 还可在 NEVPT2 水平下计算多种光谱性质，包括 UV、IR、CD 和 MCD 光谱及 EPR 参数。这些性质通过 {ref}`sec:modelchemistries.casscf.properties` 中介绍的准简并微扰理论计算。在这一形式中，NEVPT2 校正以“改进的对角能量”引入。对于强收缩 NEVPT2，ORCA 还提供了多态扩展 [QD-NEVPT2](sec:modelchemistries.nevpt2.qdnev)。{cite}`angeli_qdnevpt2,vanvleck` 该方法在动态相关的影响下重新确定参考波函数。当这种参考态弛豫对体系十分重要时，所得光谱性质会更准确。

**在可正常运行的 CASSCF 输入中，只需添加一个关键词即可进行 NEVPT2 计算。**
```orca
!SC-NEVPT2    # for the strongly contracted NEVPT2
!FIC-NEVPT2   # for the fully internally contracted NEVPT2
!DLPNO-NEVPT2 # for the DLPNO variant of the FIC-NEVPT2
! ...
%casscf ...
```
也可在 CASSCF 块中调用相应方法，并在 `PTSettings` 子块中调整详细设置。

后续小节将介绍部分[详细设置](sec:modelchemistries.nevpt2.keywords)。由于历史原因，准简并 NEVPT2 等少数功能仅支持强收缩 NEVPT2。已有研究表明，强收缩并不适合作为构建线性标度方法的起点。{cite}`sivalingam_comparison_2016` 因此，较新加入的 DLPNO 和 F12 校正均以 FIC 形式为基础。{cite}`guo_sparsemapssystematic_2016,guo_nevpt2_f12_2017,guo_dlpnof12_2021`
[]{#nevpt2frozen label="nevpt2frozen"} ORCA 默认采用冻结芯近似，可通过简单关键词 `!NoFrozenCore` 关闭。冻结芯设置详见 {ref}`sec:essentials.frozencore`。

(sec:modelchemistries.nevpt2.n2)=
## 简单示例：$N_2$ 基态
以氮分子基态为例。指定 CASSCF 计算细节后，可在简单输入行添加 `!SC-NEVPT2`，也可在 `%casscf` 块中指定 `PTMethod SC_NEVPT2`。请留意两种关键词的拼写差异：出于技术原因，简单输入使用连字符，而块输入使用下划线。

```orca
!def2-svp nofrozencore PAtom
%casscf nel  6
        norb 6
        mult 1
        PTMethod SC_NEVPT2 # SC_NEVPT2 for strongly contracted NEVPT2
                           # FIC_NEVPT2 for the fully internally
			   # contracted NEVPT2
                           # DLPNO_NEVPT2 for the FIC-NEVPT2 with DLPNO
                           # DLPNO requires: trafostep RI and an aux basis
end

* xyz 0 1
N       0.0     0.0     0.0
N       0.0     0.0     1.09768
*
```

为便于控制计算流程，建议将计算分为两步。首先使 CASSCF 波函数收敛并检查所得轨道；随后读入已收敛的轨道，进行实际的 NEVPT2 计算。

```orca
---------------------------------------------------------------
                        ORCA-CASSCF
---------------------------------------------------------------

...
PT2-SETTINGS:
A PT2 calculation will be performed on top of the CASSCF wave function (PT2=SC-NEVPT2)
...
---------------------------------------------------------------
                         < NEVPT2  >
---------------------------------------------------------------
...
 ===============================================================
                       NEVPT2 Results
===============================================================
   *********************
    MULT 1, ROOT 0
   *********************

  Class V0_ijab :        dE = -0.017748
  Class Vm1_iab :        dE = -0.023171
  Class Vm2_ab  :        dE = -0.042194
  Class V1_ija  :        dE = -0.006806
  Class V2_ij   :        dE = -0.005056
  Class V0_ia   :        dE = -0.054000
  Class Vm1_a   :        dE = -0.007091
  Class V1_i    :        dE = -0.001963

---------------------------------------------------------------
         Total Energy Correction : dE = -0.15802909
---------------------------------------------------------------
         Zero Order Energy       : E0 = -108.98888640
---------------------------------------------------------------
         Total Energy (E0+dE)    : E  = -109.14691549
---------------------------------------------------------------
```

用 SC-NEVPT2 引入动态相关后，能量降低了 150 mEh。ORCA 还输出每个“激发类别 V”对一阶波函数的贡献。对于对应 CAS(0,0) 的单参考波函数，`V0_ijab` 激发类别恰好给出 MP2 相关能。

在 {ref}`sec:modelchemistries.casscf.breakingbonds` 中，我们已用 CASSCF 研究了 N$_{2}$ 分子的解离。在 `%casscf` 块中加入 `PTMethod SC_NEVPT2`，还可得到 NEVPT2 校正。

```orcainput
! def2-svp nofrozencore 
%casscf nel  6
        norb 6
        mult 1
        PTMethod SC_NEVPT2
end

# scanning from the outside to the inside
%paras
	R = 2.5,0.7, 30
end

*xyz 0 1
N 0.0 0.0 0.0
N 0.0 0.0 {R}
*
```

(fig:11)=
```{figure} ../../images/611.*

使用 CASSCF(6,6) 和 NEVPT2 计算得到的 N$_2$ 分子势能面（def2-SVP 基组）。
```

原则上，CASSCF 的所有选项均可用于 NEVPT2。NEVPT2 作为 CASSCF 的子模块实现，因此会继承 CASSCF 的全部设置（如 `!tightscf`、`!UseSym`、`!RIJCOSX` 等）。

(sec:modelchemistries.nevpt2.ri)=
## RI、RIJK 和 RIJCOSX 近似

在 [CASSCF](sec:modelchemistries.casscf.basic.ri) 阶段设置 RI 近似后，NEVPT2 会采用相应的 RI 选项。程序计算三指标积分，将一部分存储在磁盘上；带有两个内部指标的三指标积分则保留在主存中。双电子积分在需要时即时组装。辅助基组必须足够大，才能拟合 CASSCF 轨道梯度和 Hessian 矩阵以及 NEVPT2 部分所涉及的积分。此处仅用 /J 型辅助基组是不够的。

```orca
%casscf
  ...
  TrafoStep RI   # enable RI approximation in CASSCF and NEVPT2
  PTMethod  SC_NEVPT2 # or the NEVPT2 approach or your choice
end
```
还可采用 `!RIJCOSX` 或 `!RIJK` 技术近似处理 Fock 算符，以进一步加速计算。使用 `RIJCOSX` 时，须为 `AuxJ` 辅助基组槽额外指定一个辅助基组。有关基组槽的说明见 {ref}`sec:essentials.basisset.builtin`。


```orca
#RIJCOSX one-liner
! def2-svp def2/J RIJCOSX def2-svp/C

# Commented out: alternative definition via %basis block
#%basis
#auxJ "def2/J"
#auxC "def2-svp/C"
#end
```

`RIJK` 只需要一套辅助基组（位于 `AuxJK` 槽），但其规模必须足以拟合构建 Fock 矩阵、计算轨道梯度和 Hessian 矩阵以及计算相关能时所涉及的积分。与 COSX 不同，RIJK 还可在 `conv` 模式下运行，即将原子轨道积分存储在磁盘上。

```orca
#RIJK one-liner: !conv is recommended.
! def2-svp def2/JK RIJK

# Commented out: Alternative definition via %basis block
#%basis
#auxJK "def2/JK" 
#end
```

上述方法可处理多达 2000 个基函数的体系。下一小节介绍的 DLPNO-NEVPT2 可用于更大的分子。[CASSCF 教程](https://orcaforum.kofo.mpg.de/filebase/index.php?file/55-casscf-tutorial/)中给出了多个示例。

(sec:modelchemistries.nevpt2.dlpno)=
## 超越 RI 近似：DLPNO-NEVPT2

对于超过 80 个原子的体系，推荐采用 DLPNO-NEVPT2，该方法将 DLPNO 与 FIC-NEVPT2 相结合。{cite}`guo_sparsemapssystematic_2016` 即使对大型体系，它也能恢复 99.9% 的 FIC-NEVPT2 相关能。
DLPNO-NEVPT2 与其所基于的 FIC-NEVPT2 具有相似的输入结构。下例计算 {numref}`fig:DLPNONEVFe` 中的 Fe(II) 配合物，活性空间由金属的 3d 轨道组成。采用 8 个核（2.60 GHz Intel E5-2670 CPU）时，整个计算约需 9 小时，其中一次 CASSCF 迭代约需 3 小时。方法详见我们的论文。{cite}`guo_sparsemapssystematic_2016` 可在 `PTSettings` 子块中设置 DLPNO 专用参数，相应关键词与手册其他章节介绍的 [DLPNO 耦合簇方法](sec:modelchemistries.mdci.localcorrelation)相同。
最重要的参数是 `TCutPNO`、`TCutMKN` 和 `TCutDO`。不过，推荐使用简单关键词 `!TightPNO`、`!NormalPNO` 或 `!LoosePNO` 调节精度。与常规 FIC-NEVPT2 不同，DLPNO 的振幅方程需要求解一个线性方程组。程序通过 DIIS 求解器迭代求解，该求解器有独立的控制参数。

```orca
# DLPNO-NEVPT2 calculation for quintet state of FeC72N2H100
!PAL8 def2-TZVP def2/JK
!moread noiter
%moinp "FeC72N2H100.gbw-CASSCF"
%MaxCore 8000
%casscf
  nel 6
  norb 5 
  mult 5
  
  # mandatory for DLPNO-NEVPT2:
  PTMethod DLPNO_NEVPT2  # will automatically set `TrafoStep RI`
    
    
  # optional settings reapting the defaults
  PTSettings
    # DLPNO specific settings (see DLPNO-NEVPT2 article):
    TCutPNO      1e-8 # cutoff for PNO occupation numbers
    TCutPNO_Core 1e-2 # cutoff for PNO occupation numbers for core orbitals 
    TCutMKN      1e-3 # cutoff for Mulliken populations in the PNO
                      # integral transformation
    TCutDO       1e-2 # cutoff for the sparse map construction of domain
    TCutDOij     1e-5 # cutoff for the differential overlap matrix of ij pairs 
                      # in the prescreening step
    
    # DLPNO DIIS solver settings:
    MaxIter    30    # maximum number of iterations
    MaxDIIS    7     # DIIS max. dimension
    DIISDamp1  0.5   # damping of the residual before DIIS is switched ON
    DIISDamp2  0     # damping of the residual after DIIS is switched ON
    LevelShift 0.2   # LevelShift during update
    LMP2TolE   1e-7  # energy convergence criteria
    LMP2TolR   5e-7  # residual convergence criteria
    LMP2Damp   1.0   # damping for the LMP2 amplitude update
    
  end
end
*xyz 0 5 FeC72N2H100.xyz
```

与 RI-NEVPT2 一样，这些计算也需要辅助基组。应选用 /C 型或精度更高的 /JK 型。除 Guo 等人的论文 {cite}`guo_sparsemapssystematic_2016` 外，[CASSCF 教程](https://orcaforum.kofo.mpg.de/filebase/index.php?file/55-casscf-tutorial/)中也以交换耦合参数的计算为例，简要讨论了该方法的精度。上面的输入示例已将 `PTSettings` 子块中的默认设置注释掉。

如前所述，可用 RIJK 或 RIJCOSX 近似加快 CASSCF 步骤。二者均适用于 DLPNO-NEVPT2，RIJK 的结果通常比 RIJCOSX 更准确。除关键词行外，输入文件与之前几乎相同：

```orca
# The combination of RIJK with DLPNO-NEVPT2
!PAL8 def2-TZVP def2/JK conv RIJK
```

(fig:DLPNONEVFe)=
```{figure} ../../images/DLPNO-NEV-Fe.*

FeC$_{72}$N$_{2}$H$_{100}$ 的结构。
```

(sec:modelchemistries.nevpt2.f12)=
## 显式相关：NEVPT2-F12 和 DLPNO-NEVPT2-F12
```{index} NEVPT2-F12, DLPNO-NEVPT2-F12
```

与单参考 MP2 理论一样，NEVPT2 的相关能随基组增大而缓慢收敛。除基组外推外，R12/F12 也是逼近基组极限的常用方法。F12 与外推技术的比较见 Liakos 等人的研究。{cite}`liakos2013basissetMP2` ORCA 可采用 RI 近似对 FIC-NEVPT2 波函数施加 F12 校正。{cite}`guo_nevpt2_f12_2017` 由于相关积分的计算成本很高，RI 近似不可省略。与单参考 MP2-F12 完全相同，输入中需要指定 [F12 基组](sec:essentials.basisset.builtin.f12)、[F12 互补辅助基组](sec:essentials.basisset.aux.cabs)以及足够大的 RI 辅助基组（/JK 或 /C）。CASSCF 波函数本身也受基组不完备性影响。启用 `F12` 时，程序会对 CASSCF 参考态加入称为 CABS 单激发校正的微扰项。{cite}`kong_perturbative_2010`

```orcainput
# aug-cc-pvdz/C used as RI basis
 ! cc-pvdz-F12 aug-cc-pvdz/C cc-pvdz-f12-cabs
 %casscf nel 8
         norb 6
         mult 3,1

         # mandatory:
         TrafoStep RI        # RI approximation must be on for F12
         PTMethod FIC_NEVPT2 # FIC-NEVPT2
         PTSettings
           F12 true    # request the F12 correction and CABS singles correction.
         end
 end
 *xyz 0 3
  O      0.0 0.0 0.0
  O      0.0 0.0 1.207
 *
```

NEVPT2-F12 的线性标度形式 DLPNO-NEVPT2-F12 可处理含数千个基函数的体系。{cite}`guo_dlpnof12_2021,guo_nevpt2_f12_2017` 除 `DLPNO_NEVPT2` 关键词外，其输入结构与 NEVPT2-F12 相同。

```orcainput
# aug-cc-pvdz/C used as RI basis
! cc-pvdz-F12 aug-cc-pvdz/C cc-pvdz-f12-cabs
%casscf nel 8
        norb 6
        mult 3,1

        # mandatory:
        TrafoStep RI           # RI approximation must be on for F12
        PTMethod DLPNO_NEVPT2  # DLPNO variant
        PTSettings
          F12 true             # request the F12 correction and CABS singles correction.
        end
end
*xyz 0 3
 O      0.0 0.0 0.0
 O      0.0 0.0 1.207
*
```

DLPNO-NEVPT2-F12 算法在非活性轨道子空间和活性轨道子空间内部各自作酉旋转时保持不变。收紧 DLPNO 截断阈值（`TCutPNO`、`TCutDO`、`TCutCMO` 和 `TCutDOij`）即可重现常规 NEVPT2-F12 的结果，即使内部轨道和活性分子轨道均已局域化也是如此。

## 约化密度矩阵的处理
NEVPT2 需要计算高阶约化密度矩阵（RDM）。当活性空间达到或超过 CAS(10,10) 时，这一步很容易成为主要瓶颈。标准实现采用 Dyall 的降阶方案 {cite}`dyall_choice_1995`，最高仅涉及四阶约化密度矩阵（4-RDM）。{cite}`angeli2002journal` 若不采用降阶方案，则全秩 NEVPT2（FR-NEVPT2）需要 5-RDM 及其收缩。{cite}`guo_nevpt2_approx2_2021` 对于 [ICE 等近似 CAS-CI 参考波函数](sec:modelchemistries.nevpt2.ice)，应采用全秩形式。

ORCA 采用一种高效的 NEVPT2 等价形式，无需显式构建 4-RDM 和 5-RDM。{cite}`kollmar_d4efficient_2021` 基本思路与 Sokolov 等人近期报道的方法类似。{cite}`sokolov_mradc_2020` 算法需要存储内存开销较大的中间量，其规模随 CAS-CI 空间中组态态函数（CSF）的数目增长。使用 `D4Step fly` 可省去该中间量，以增加计算时间为代价降低内存需求。

```orca
%casscf
  ...
  PTMethod     FIC_NEVPT2  # or SC_NEVPT2

  # detailed settings (optional)
  PTSettings
  D4Step efficient # efficient: calling the default RDM handling
                   # fly      : slower but more economic code
                   #
                   # Cu4 : cumulant approximation of the 4-RDM
                   # Cu34: cumulant approximation of the 3-RDM and 4-RDM
  D4TPre 1e-12     # default PS approximation 4-RDM 
  D3TPre 1e-14     # default PS approximation 3-RDM 
  imaginary 0.0    # imaginary shift (only for FIC-NEVPT2)
end
```

### 预筛选近似（PS，默认）
为加快高阶 RDM 的计算，ORCA 对参考波函数采用预筛选近似（PS）。{cite}`guo_nevpt2_approx1_2021` 仅保留权重大于指定参数 `D4TPre` 的组态。对于三阶密度矩阵，可用 `D3TPre` 作类似筛选。这两个参数均可在 CASSCF 模块的 `PTSettings` 子块中调整。两者都设为零时，可恢复精确的 NEVPT2 能量。此近似适用于所有 NEVPT2 变体（SC、FIC 和 DLPNO-FIC）。默认阈值 `D4TPre 1e-12` 和 `D3TPre=1e-14` 选得非常保守，因为降低筛选精度可能引入伪侵入态。{cite}`guo_nevpt2_approx1_2021,guo_nevpt2_approx2_2021`

这些近似自然也会影响“组态 RI”。这里，一个组态对应一组轨道占据完全相同的 CSF。程序会为每个态分别输出 CI 空间和 RI 空间的维数。

```orca
  D3 Build          ... CI space truncated: 141 -> 82  CFGs
                    ... RI space truncated: 141 -> 141 CFGs
  D4 Build          ... CI space truncated: 141 -> 82  CFGs
                    ... RI space truncated: 141 -> 141 CFGs
```

### 累积量近似（可选）
累积量展开可显著降低计算成本，近期已有研究重新评估了这一近似。{cite}`guo_nevpt2_approx1_2021` 应谨慎对待所得结果，因为可能出现伪侵入态。{cite}`falseintruder` 出现这种情况时，虚能级位移是唯一的缓解手段。{cite}`forsberg_ishift_1997` 目前仅 FIC-NEVPT2 实现了虚能级位移。

```orca
PTSettings
  D4Step Cu4    # Cu4  : approximate the 4-RDM
                # Cu34 : approximate the 3-RDM and 4-RDM
  imaginary 0.0 # imaginary shift (only for FIC-NEVPT2)
end
```

## 伪侵入态与虚能级位移
对约化密度矩阵或参考波函数采用过于粗略的近似，会引入伪侵入态。{cite}`guo_nevpt2_approx1_2021,guo_nevpt2_approx2_2021` 是否出现这一问题高度依赖于体系。其征兆是单空穴激发类（标记为“V_i”或“ITUV”）或单粒子激发类（标记为“V_a”或“TUVA”）的相关能贡献不合理，例如贡献为正，或相对于双空穴双粒子激发类（标记为“V_ijab”或“IJAB”）的贡献过大。当 Koopmans 能量或能量分母为负时，ORCA 会输出警告，便于检查。

```orca
...
WARNING: Denominator is negative for DEpsilon ITUV i=2 mu=1 : -344.12813836782095 < 0    
WARNING: Denominator is negative for DEpsilon ITUV i=2 mu=2 : -228.47393616112132 < 0    
WARNING: Denominator is negative for DEpsilon ITUV i=2 mu=3 : -218.57612632153200 < 0    
WARNING: Denominator is negative for DEpsilon ITUV i=2 mu=4 : -127.85082085035380 < 0    
Skipped =       126 of          432 LowestEV=-3.843455e+02 ... done in        0.1 sec    
 Reached max. number of intruder state warning (5). Thus, warnings were suppressed for   
 this class to limit the output! 

WARNING: Koopmans matrices have at least one negative eigenvalue (-1.519147e+06) 
         Please check your results carefully.         
```
为避免输出大量重复信息，警告条数由 `MaxWarnings` 限制（默认值为 5）。遇到这些警告时，建议检查约化密度矩阵采用的近似。例如，在 PS 近似中收紧阈值（`D4TPre=1e-14`）通常即可缓解问题。累积量近似尤其容易产生伪侵入态，因此应避免使用。

最后还可加入虚能级位移，以缓解侵入态的影响。{cite}`forsberg_ishift_1997` 虚能级位移（默认值为 0.0）仅适用于常规 FIC-NEVPT2 实现。

```orca
PTSettings
  imaginary 0.2 # imaginary shift (only for FIC-NEVPT2) . default = 0.0
  MaxWarnings 5 # Max number of denominator warnings before going silent. 
end
```
(sec:modelchemistries.nevpt2.ice)=
## 大活性空间：ICE-NEVPT2
```{index} ICE-NEVPT2
```


标准 CAS-CI 求解器常规可处理的活性空间可达 CAS(14,14)。更大的活性空间可采用 [ICE 方法](sec:modelchemistries.iceci.cistep)。{cite}`chilkuri_ice1,chilkuri_ice1` 最近对 FIC-NEVPT2 的扩展支持 ICE 参考波函数，使活性空间可达 CAS(34,34)。{cite}`guo_icenevpt2_2025` Guo 等人表明，对于近似 CAS-CI 解，采用 Dyall 降阶方案的常规实现会引入伪侵入态。因此，对 ICE 参考波函数，ORCA 默认采用全秩 NEVPT2（FR-NEVPT2）形式，计入额外的 5-RDM 贡献。可用 `CASCI_Approx true` 启用这些贡献。
默认 ICE 参数 `TVar` 针对 ICE-CASSCF 迭代设计，并不十分适合 NEVPT2。此时高阶 RDM 的计算是主要瓶颈，沿用同一阈值在计算上并不可行。Guo 等人表明，设置 `TVar 1e-7`（=TGen × $10^{-3}$）即可在精度和效率之间取得合理平衡。依照该论文的方案，建议分两步计算：先用默认参数使 ICE-CASSCF 收敛并检查所得轨道；再读入第一步已收敛的轨道，以较大的 `TVar` 运行 FIC-NEVPT2。此类计算推荐采用 `D4Step fly` 算法，以免在处理 RDM 时存储内存开销很大的中间量。

```orca
# Starting with converged CASSCF orbitals
!MORead NoIter
%moinp "converged.ice-casscf.gbw" 
%casscf
  ...
  # mandatory keywords for ICE-NEVPT2
  CIStep ICE 
  PTMethod FIC_NEVPT2  
  CI
    TVar 1e-7 # ICE parameter TVar for ICE-NEVPT2 runs.
              # TVar ~ TGen x 1e-3 - this is larger than the default.
  end
  
  
  # optional settings (repeating the defaults)
  PTSettings
    D4Step fly        # memory saving algorithm for larger active spaces
    CASCI_Approx true # setting FR-NEVPT2
    D4TPre 0.0        # recommendation: disabling PS approximation.
                      # No benefit from screening here.
    D3TPre 1e-14      # recommendation: default PS approximation for 3-RDM.
  end
```

## 大活性空间：DMRG-NEVPT2
大活性空间还可采用 DMRG 方法。利用 Chan 课题组开发的方法 {cite}`guo_dmrg_nevpt2_2016`，可分别在 FIC-NEVPT2 和 SC-NEVPT2 框架内进行 DMRG-NEVPT2 计算。约化密度矩阵由 [BLOCK 程序](https://github.com/sanshar/Block)提供。该程序依赖平台，以往曾有崩溃报告；如需排查问题，请直接联系 BLOCK 开发者。除常规 [DMRG 输入](sec:modelchemistries.dmrg)外，还须在 DMRG 块中指定额外的参数 `nevpt2_MaxM`。


```orca
%casscf 
  cistep DMRGCI
  %dmrg 
    ...
    nevpt2_MaxM 2000 # (see Note below)
  end
  PTMethod SC_NEVPT2 # or FIC_NEVPT2
end
```



## 选择要进行 NEVPT2 计算的态

默认情况下，ORCA 对 CASSCF 输入块中定义的所有态进行 NEVPT2 计算。有时只需要其中几个态，可使用 `SelectedRoots[block]` 输入掩码指定这些态，跳过其余态。其中“block”表示自旋多重度块的编号。块与根均从 0 开始编号。

```orca
!NEVPT2 ...
%casscf
  ...
  MULT   3,1 # multiplicity block
  NRoots 2,3 # number of roots for the MULT blocks

  # detailed settings (optional) for the PT2 approaches
  PTSettings
    # option to skip the PT2 correction for all states except for the ones
    # specified for a selected multiplicity block and root 
    # selectedRoots[block]  = root number counting from 0.
    selectedRoots[1]=0,1 # compute MULT=1 root=0,1 and skip all others.
    
  end
end
```

## 未弛豫密度和自然轨道

对于 FIC-NEVPT2，可要求计算态特定的未弛豫密度：

$$\gamma(p,q)=\langle\Psi_I|E^p_q|\Psi_I\rangle,$$

其中，$\Psi_I$ 表示第 I 个态的 NEVPT2 波函数，由零阶和一阶波函数组成：

$$ \Psi_I = |0\rangle + |1\rangle.$$

这部分代码使用 ORCA 的 AGE 工具链实现。{cite}`lechner2024code` 精确计算未弛豫密度需要 CAS-CI 参考波函数的高阶约化密度矩阵（RDM）。用关键词 `FirstOrder` 将未弛豫密度近似至一阶可避免这一开销；此时省略了计算成本较高的二阶贡献 $\langle 1|E^p_q)|1\rangle$。
若希望保留二阶项，可采用成本较低的累积量近似 `Cu4` 或 `Cu34`。前者近似处理 4-RDM，后者还近似处理 3-RDM，以加快矩阵的计算。

用 `NatOrbs true` 可从未弛豫密度生成自然轨道。ORCA 将各态所得轨道分别保存为 GBW 文件，后缀为“.mult.A.root.B.pt2.nat”，其中 A 表示多重度，B 表示根编号。若设置 `!UseSymmetry`，后缀还会包含该态所属的不可约表示。一些分析工具需要 NEVPT2 自然轨道，例如 [MultiWFN 程序](https://pubs.aip.org/aip/jcp/article/161/8/082503/3309709/A-comprehensive-electron-wavefunction-analysis)。这些轨道也可用于自然轨道迭代（`!MORead NoIter`），或用于系统地扩展活性空间。{cite}`nevpt2natorbs`

```orca
%casscf
  ...
  PTMethod     FIC_NEVPT2  
  
  # detailed settings (optional)
  PTSettings
    # densities are disabled by default
    Density Unrelaxed  # unrelaxed density <0+1|E(p,q)|0+1> 
            Cu4        # cumulant 4-rdm approximated unrel. density 
            Cu34       # cumulant 3/4-rdm approximated unrel. density
            FirstOrder # approximate unrel. density <0|E(p,q)|1>
    
    NatOrbs True       # produces the natural orbitals (default=False)
  end
end
```

ORCA 会对每个态分别进行布居分析。添加 `!KeepDens` 关键词后，NEVPT2 密度会以“Tdens-CASNEV”为前缀存入密度容器（磁盘上的 **.densities** 文件），可用它交互式地绘制密度图（见 {ref}`sec:utilities.plot`）。

以下是典型的输出片段：

```orca
Unrelaxed Density     ...
Incorizing ADC        ... done in      0.6 sec
Norm <Psi|Psi>        ... done in      0.1 sec (NORM=     1.064186836)
RDM1 <Psi|E|Psi>      ... done in      0.7 sec
Reference Weight      ...     0.939684618
Trace RDM1            ...    20.000000000 (prior correction)

*** Repeating the population analysis with unrelaxed density.
Orbital energies/occupations assumed diagonal. ***
(Note: Temporarily storing unrelaxed densities as cas.scfp)
------------------------------------------------------------------------------
ORCA POPULATION ANALYSIS
------------------------------------------------------------------------------

...
Natural Orbital Occupation Numbers:
...
N[  4] =   1.98812992
N[  5] =   1.98308480
N[  6] =   1.93858508
N[  7] =   1.49303660
N[  8] =   1.49303660
N[  9] =   1.48519842
N[ 10] =   1.48519842
N[ 11] =   0.05922342
N[ 12] =   0.00921465
N[ 13] =   0.00921465
N[ 14] =   0.00794869
N[ 15] =   0.00620254
...
 ===============================================================
 NEVPT2 Results  
 ===============================================================
 ...
```



## 态平均 SC-NEVPT2
```{index} 态平均 SC-NEVPT2
```

在 Dyall 哈密顿算符的定义中 {cite}`dyall1995journal`，选择能使 Fock 算符对角化的 CASSCF 轨道（赝正则化）。因此，使用态平均 CASSCF 波函数时，NEVPT2 需要为每个态构建并对角化各自的 Fock 算符，从而得到每个态专属的一组轨道。由于每组轨道都需要一次积分变换，态数较多或分子较大时效率会迅速下降。这是 NEVPT2 的**默认**设置，输出如下：

```orca
NEVPT2-SETTINGS:
Orbitals      ... canonical for each state
```

对于 **SC-NEVPT2**，可用 `canonstep` 关键词指定其他轨道处理方式。

```orca
%casscf
  ...
  # detailed settings (optional)
  PTSettings 
  # SC-NEVPT2 specific options
  canonstep      0         # state-averaged orbitals and specific orbital energies
                 canonical # canonical for each state (default)
                 averaged  # state-averaged orbitals and orbital energies
                 relaxed   # 1-step orbital relaxation
                           # and canonical for each state (partially relaxed)
  end
end
```

态平均 CASSCF 的最终轨道使态平均 Fock 算符对角化。若对所有态使用同一组轨道，可显著节省计算量。`canonstep 0` 将各态自身 Fock 算符的对角元作为轨道能量。这是 ORCA 3.0 及更早版本的默认设置。当参与平均的各态性质相似时，这些选项效果最好。对于 SC-NEVPT2，我们还实现了另外两种 `canonsteps` 设置，以便在精度与速度之间取舍。`canonstep averaged` 采用更强的近似，直接使用态平均计算的轨道能量。在这一近似水平下，双空穴双粒子微扰类（标记为“V_ijab”或“IJAB”）对激发能没有贡献。

如果所考察的几个态性质相差很大，这些近似的质量就会较差，应予关闭。在实际 SC-NEVPT2 计算之前，先对每个态分别部分弛豫态平均轨道，可以改善结果。{cite}`domingo2012tca` 通常难以分别优化每个激发态的轨道，因此 `canonstep relaxed` 会尝试对每个态执行一步最速下降，再使用正则化轨道运行 SC-NEVPT2。也可用一步 Newton-Raphson 迭代代替采用近似对角 Hessian 的最速下降步。

```orca
%casscf
  ...
  PTMethod SC_NEVPT2
  # detailed settings
  PTSettings 
  canonstep relaxed # orbital relaxation for each state
  gstep SOSCF true  # steepest descent step
  NR    false       # Newton-Raphson   step
  end
end
```

即使态平均计算已经收敛，单个态的梯度仍可能很大。如果两种方法均超出各自的收敛半径，轨道弛豫可能失败。ORCA 会增大阻尼后重试；若轨道更新仍失败，程序将保留初始轨道。手动设置整体阻尼有时有助于弛豫。

```orca
%casscf
  ...
  PTMethod SC_NEVPT2
  # detailed settings
  PTSettings
    gscaling 0.5 # damp gradient with a pre-factor
  end
end
```

(sec:modelchemistries.nevpt2.qdnev)=
## 准简并 SC-NEVPT2
```{index} 准简并 SC-NEVPT2
```

前面各节介绍的 NEVPT2 遵循“先对角化、后微扰”的方案。零阶波函数通过对角化 CAS-CI 矩阵确定。由 CAS-CI 向量张成的空间通常称为“模型空间”。随后的微扰理论假定模型空间已能良好描述所考察的态。因此，一阶波函数校正 $\Psi^{(1) }_I$ 不改变参考态 $\left|I\right\rangle$ 的组成。波函数和能量的校正来自参考态与一阶相互作用空间中各函数 $\left|k\right\rangle$ 的相互作用：

$$\Psi^{(1) }_I = \sum_{K} C_K \left|K\right\rangle$$

$$E^{(2) }_I = \sum_{K} \frac{\left\langle I\left|H\right|K\right\rangle\left\langle K\left|H\right|I\right\rangle}{E^{(0) }_I-E_K}$$

若在 CASSCF 水平上不能正确描述态间相互作用及混合，这种做法便会产生问题。氟化锂的解离是一个典型例子。

```orcainput
!def2-tzvp nevpt2 nofrozencore

%casscf
  nel 2
  norb 2 #Li(2s), F(2pz)
  mult 1
  nroots 2
end

# unrelaxed scan r=3 to r=7
%paras
r = 3,7,200
end

*xyz 0 1
Li 0 0 0
F 0 0 {r}
*
```

本例中，$\Sigma^+$ 对称性的基态与第一激发态不应发生交叉；然而，NEVPT2 水平的曲线却异常地出现两次交叉。

(fig:lifavoided)=
```{figure} ../../images/lif.*

以 CAS(2,2) 为参考，通过 SC-NEVPT2 和 QD-SC-NEVPT2 得到的基态与第一激发态 Li-F 解离曲线。
```

在准简并微扰理论框架内，可使参考态重新组合。具体做法是构建有效哈密顿算符，允许对二阶能量引入非对角校正：

$$H_{IJ}=\delta_{IJ}E^{(0) }_I + \sum_{K} \frac{\left\langle I\left|H\right|K\right\rangle\left\langle K\left|H\right|J\right\rangle}{E^{(0) }_I-E_K}$$

将该有效哈密顿算符对角化，可得到改进的能量以及使参考态重新混合的旋转矩阵（由右本征向量构成）。用关键词 `QDType` 即可启用 SC-NEVPT2 的准简并扩展 {cite}`AngeliQDNEV`。

```orca
%casscf
  ...
  PTMethod SC_NEVPT2     # Must be SC_NEVPT2
  PTSettings
    PrintLevel 1         # default printing
    
    # mandatory
    QDType QD_VanVleck # QD_VanVleck: Hermitian  eff. Hamiltonian (recommended)
                       # QD_Bloch   : non-Hermitian eff. 
                       # 0: disabled (default)
           
    # optional: compute the QD-Corrected density.
    QDPopulationAnalysis True # Repeat population analysis with the corrected density
    QDNatOrbs            True # Get natural orbitals with the corrected density
  end
end
```

设置 `PrintLevel 4` 时，ORCA 在计算结束时输出有效哈密顿矩阵及其本征向量。

```orca
===============================================================
                      QD-NEVPT2 Results
===============================================================
  *********************
   MULT 1,
  *********************

  Total Hamiltonian to be diagonalized
                  0          1
     0    -107.074594  -0.012574
     1      -0.011748-107.003810

  Right Eigenvectors
                 0          1
    0      -0.987232   0.170171
    1      -0.159292  -0.985414

--------------------------
        ROOT = 0
--------------------------
        Total Energy Correction : dE = -0.25309172934720
        Zero Order Energy       : E0 = -106.82353108218946
        Total Energy (E0+dE)    : E  = -107.07662281153667

--------------------------
        ROOT = 1
--------------------------
        Total Energy Correction : dE = -0.23103459727281
        Zero Order Energy       : E0 = -106.77074682157986
        Total Energy (E0+dE)    : E  = -107.00178141885267
```

按此方式构造的哈密顿算符是非厄米的（`QDType QD_Bloch`）。因此，使用修正后的波函数计算期望值等性质，需要同时使用左、右本征向量。对 Bloch 形式中的一般矩阵进行对角化，有时会得到复数本征值及本征向量，这是非物理的计算假象。尽管本征值的虚部通常很小，这样的结果仍不可靠，ORCA 会输出警告。

```orca
--- complex eigenvalues and eigenvectors
  WARNING! QD-Matrix has eigenvalues with imaginary component! iE(0)=-0.000016                                                                                                            
  WARNING! QD-Matrix has eigenvalues with imaginary component! iE(1)=0.000016
```

`QD_VanVleck` 选项避免了对一般非厄米矩阵进行本征分解。相应方程由二阶 Van Vleck 微扰理论导出，所得有效哈密顿算符为厄米算符。{cite}`vanvleck` 这种处理等价于将 Bloch 哈密顿算符对称化。所得解始终为实数，计算性质也很方便。因此，**ORCA 推荐采用 `QD_VanVleck`**。不同有效哈密顿算符理论的详细比较见文献。{cite}`redmond,brandow`\
各种准简并 NEVPT2 形式的能量分母都对近似十分敏感。采用平均轨道及轨道能量的正则化选项（`canonstep 0/2`）往往会减小能量分母。为避免产生假象，计算仅允许使用 `canonstep 1`，以便每个态都有各自的一组轨道。

若在 casscf 模块中请求计算[零场分裂](sec:modelchemistries.casscf.properties)等性质，程序还会输出以修正后的 CI 向量和能量计算的结果。

此外，设置 `QDPopulationAnalysis true` 可用修正后的参考波函数得到的未弛豫密度重新进行布居分析。采用 `!KeepDens` 指令时，这些密度以“Tdens-CAS-DPDICPT2”为名称存入密度容器，并附上含多重度和根编号的态标识后缀。按照 ORCA 的约定，电子密度和自旋密度的后缀分别以“.p”和“.r”结束。下文给出密度容器的输出示例（“orca_plot jobname.densities”）。对于在 `orca_prop` 中处理的[性质](sec:orcaarchitecture.architecture.properties)，如 [Mössbauer 参数](sec:spectroscopyproperties.moessbauer)，程序会在修正密度可用且允许使用时据此重新计算。

```orca
Index:                                                   Name of Density    
------------------------------------------------------------------------    
    0:                                                          cas.scfp    
    1:                             Tdens-CAS-DPDICPT2MO.mult.1.iroot.0.p    
    2:                               Tdens-CAS-DPDICPT2.mult.1.iroot.0.p    
    3:                             Tdens-CAS-DPDICPT2MO.mult.1.iroot.1.p    
    4:                               Tdens-CAS-DPDICPT2.mult.1.iroot.1.p    
    5:                               Tdens-CAS-DPDICPT2.mult.1.iroot.0.r    
    6:                               Tdens-CAS-DPDICPT2.mult.1.iroot.1.r    
                                                                            

```

设置 `QDNatorbs true` 也可用修正密度生成自然轨道。轨道存储在后缀为“mult.A.iroot.B.QD-NEVPT2.natorbs”的 GBW 文件中，其中 A 表示多重度，B 表示根编号。


(sec:modelchemistries.nevpt2.keywords)=
## 关键词
```{index} NEVPT2 关键词
```


也可通过 `%casscf` 块中的 `PTMethod` 关键词设置 NEVPT2。请留意，块输入中的方法关键词使用下划线。更详细的设置在 `PTSettings` 子块中调整。这些方法需要高阶约化密度矩阵，并非所有 CIStep 都已实现此功能。除默认 CIStep 外，还支持 `CSFCI`、`ACCCI`、`ICE` 和 `DMRGCI`。

```orca
%casscf

  # usual CASSCF settings defining the active space and states of interest
  ...
  MULT   3,1 # multiplicity block
  NRoots 2,3 # number of roots for the MULT blocks

  CIStep    ICE     # CFGCI  : CSF based CI (default)
                    # CSFCI  : CSF based CI
                    # ACCCI  : fast, but memory intense
                    # ICE    : larger active spaces with ICE FIC-NEVPT2
                    # DMRGCI : larger active spaces with DMRG SC-NEVPT2

  TrafoStep RI      # RI approximation for CASSCF and NEVPT2

  # calling the PT2 method of choice
  PTMethod    SC_NEVPT2    # strongly contracted NEVPT2
              FIC_NEVPT2   # fully internally contracted / partially
	                   # contracted NEVPT2
              DLPNO_NEVPT2 # FIC-NEVPT2 using the DLPNO framework for
	                   # large molecules

  # detailed settings (optional) for the PT2 approaches
  PTSettings
    PrintLevel 1      # default printing
    EWIN  -3,1000     # Energy window for the frozencore setting fc_ewin
    NThresh 1e-6      # FIC-NEVPT2 cut off for linear dependencies
    
    # handling of reduced density matrices:
    D4Step  efficient # efficient: default 4-RDM handling 
                      # fly      : memory saving algorithm for larger active spaces 
                      # cu4 : cumulant approximation of the 4-RDM
                      # cu34: cumulant approximation of the 3-RDM and 4-RDM
    D4Tpre  1e-12     # PS approximation of the 4-pdm
    D3Tpre  1e-14     # PS approximation of the 3-pdm
    
    # false intruder state related options:
    TSMallDenom 1e-2 # printing thresh for small denominators
    MaxWarnings  5   # max number of warning before going silent
    imaginary    0.0 # imaginary shift for FIC-NEVPT2

    # option to skip the PT2 correction for all states except for the ones
    # specified for a selected multiplicity block and root 
    # selectedRoots[block]  = root number counting from 0.
    selectedRoots[1]=0,1 # compute MULT=1 root=0,1 and skip all others.
    

    # SC-NEVPT2 specific features:
    QDType    QD_VanVleck      # QD_VanVleck: Van Vleck (recommended)
                               # QD_Bloch: Bloch Hamiltonian
                               # 0: disabled
    QDNatOrbs True             # get revised density and natural orbitals
    QDPopulationAnalysis True  # get revised density and repeat population analysis
    
    # SC-NEVPT2 state-average orbital canonicalization options:
    CanonStep   canonical # canonical for each state (default)
                averaged  # state-average
                relaxed   # canonical and partially relaxed for each state.
                0         # state-average, but state-specific orbital energies
                
    # canonstep=relaxed additional control parameters:
    GScaling 0.5          # damping factor for the stepsize
    GStep    NR           # relax with NR
             SOSCF        # relax with SOSCF
             SUPERCI_PT   # relax with perturbation based SuperCI
    
    # FIC-NEVPT2 specific features:
    F12       true      # add F12 correction  and CABSSingles correction for CASSCF
    Density   unrelaxed # unrelaxed density generated for each state. 
    NatOrbs   true      # computes the natural orbitals
    
    # DLPNO specific settings for expert users (see DLPNO-NEVPT2 article):
    TCutPNO      1e-8 # cutoff for PNO occupation numbers
    TCutPNO_Core 1e-2 # cutoff for PNO occupation numbers for core orbitals 
    TCutMKN      1e-3 # cutoff for Mulliken populations in the PNO
                      # integral transformation
    TCutDO       1e-2 # cutoff for the sparse map construction of domain
    TCutDOij     1e-5 # cutoff for the differential overlap matrix of ij
                      # pairs in the Prescreen step
    # DLPNO DIIS solver settings:
    MaxIter    30    # maximum number of iterations
    MaxDIIS    7     # DIIS max. dimension
    DIISDamp1  0.5   # damping of the residual before DIIS is switched ON
    DIISDamp2  0     # damping of the residual after DIIS is switched ON
    LevelShift 0.2   # LevelShift during update
    LMP2Damp   1.0   # damping for the LMP2 amplitude update
    LMP2TolE   1e-7  # energy convergence criteria
    LMP2TolR   5e-7  # residual convergence criteria
  end
end

