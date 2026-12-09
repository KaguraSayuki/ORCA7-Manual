```{index} DMRG, BLOCK 接口
```

(sec:modelchemistries.dmrg)=
# 密度矩阵重整化群（DMRG）

::: center
*ORCA 中的 `BLOCK` 程序仅支持 Linux 平台。*
:::

`BLOCK` 是 Chan 课题组开发的密度矩阵重整化群（DMRG）算法实现。{cite}`chan2002jcp,chan2004jcp,gosh2008jcp,sharma2012jcp,sharma2011AnnRev` 使用程序的这一部分时，应引用上述文献。`BLOCK` 的运行依赖平台，以往曾有程序崩溃的报告。如遇此类问题，请联系 [`BLOCK` 开发者](https://github.com/sanshar/Block)。

DMRG 是一种变分波函数方法，可用于（i）高效处理大型完全活性空间中的强相关问题，（ii）在电子和轨道数目众多时，以直接增加计算量的方式系统逼近 FCI 解，（iii）以多项式计算成本精确描述链状和环状分子等准一维分子中的电子相关。

与许多量子化学方法相比，DMRG 算法较为复杂，但 `BLOCK` 在实现上为简化操作投入了大量工作，使用户能够以黑箱方式运行。在多数情况下，只需指定一个关键词。

以下示例说明了 DMRG 的应用范围。实际耗时取决于计算配置，在单个 12 核 Xeon Westmere 集群节点上，以下计算需数小时至一天：

-   完全活性空间（CAS）CI 计算，活性空间可达 30 个电子、30 个活性轨道，目标态可取 1 至 10 个。例如，可对 Jacobsen 催化剂采用含 32 个电子、25 个轨道的活性空间。

-   一维链状分子，“宽度”最多为 4 个轨道，轨道总数约为 100，例如 4$\times$25 石墨烯纳米带的 $\pi$ 活性空间。

-   求取电子数少于 20、轨道数不超过 100 的分子的 FCI 基准解，例如在 D$_{\text{2h} }$ 对称性下使用 cc-pVTZ 基组计算 C$_2$（60 个轨道中有 12 个电子）。

-   能量差或总能量的精度约为 1 kcal/mol。

`BLOCK` 程序也能完成以下计算，但难度较大，需要较大内存（例如每核高达 8 GB）和较长计算时间（例如使用多达 6 个 12 核 Xeon Westmere 节点，耗时一天至一周以上）：

-   完全活性空间（CAS）CI 计算，活性空间约含 40 个电子、40 个活性轨道，求取少数几个态。例如，在 Fe(II)–卟吩的计算中，将 Fe 3d、4d 轨道以及卟吩的全部 $\pi$ 和 $\sigma$ 给体轨道纳入活性空间（38 个轨道中有 40 个电子），或选取 Fe 3d 和 S 3p 轨道作为活性空间来计算
    \[Fe$_4$S$_4$(SCH$_3$) $_4$\]$^{2-}$,

-   一维链状分子，“宽度”最多为 6 个轨道，轨道总数约为 100。

-   求取小分子的高精度 FCI 标杆解，例如用 cc-pVDZ 基组计算丁二烯（82 个轨道中有 22 个电子）。

-   能量差或总能量的精度约为 1 kcal/mol。

如果您对上述任何一类计算感兴趣，不妨用 `BLOCK` 尝试 DMRG 计算！

## 技术功能

目前，`BLOCK` 已实现以下功能：

-   适用于量子化学哈密顿算符的高效 DMRG 算法

-   完全自旋适配（SU(2) 对称性）和阿贝尔点群对称性

-   通过态平均处理激发态

独立版 `BLOCK` 的功能可能比外部接口提供的更多。详情见 `BLOCK` 网站 {cite}`chan`。

(sec:modelchemistries.dmrg.papers)=
## 引用方式

发表使用 `BLOCK` 取得的研究成果时，敬请引用以下论文：

-   G. K.-L. Chan and M. Head-Gordon, *J. Chem. Phys.* **116**, 4462 (2002),

-   G. K.-L. Chan, *J. Chem. Phys.* **120**, 3172 (2004),

-   D. Ghosh, J. Hachmann, T. Yanai, and G. K.-L. Chan, *J. Chem. Phys.*, **128**, 144117 (2008),

-   S. Sharma and G. K-.L. Chan, *J. Chem. Phys.* **136**, 124121 (2012).

关于 DMRG 在量子化学中的应用，还可参阅下列 Chan 和 Sharma 的综述及其中的参考文献。

-   G. K-.L. Chan and S. Sharma, *Ann. Rev. Phys. Chem.* **62**, 465 (2011),
(sec:modelchemistries.dmrg.commands)=
## 基本用法 

在 ORCA 中，通过 CASSCF 模块调用 `BLOCK` 程序。`BLOCK` 有两种运行模式：CASCI 模式（不优化轨道）和 CASSCF 模式。要启用 CASCI 模式，请设置 `maxiter 1`。

```orca
%casscf
   maxiter 1 # remove if doing CASSCF
   CIStep DMRGCI
   ...
   end
```

对小分子进行 CASCI 计算时，有时可将全部轨道纳入相关计算。一般而言，与标准 CASSCF 计算一样，用户需自行选择合理的活性空间来处理电子相关（见介绍 CASSCF 的 {ref}`sec:modelchemistries.dmrg.commands.casscf` 节）。

选定参与相关计算的轨道并指定波函数的对称性和量子数后，DMRG 计算的精度由两个因素决定：保留的重整化态的最大数目 $M$，以及轨道的排序和局域化方式。

DMRG 计算中最重要的参数是重整化态数 $M$。它决定了波函数展开的最大规模，在重整化基中的展开长度为 $O(M^2)$。随着 $M$ 增大，DMRG 能量收敛至精确极限（FCI 或 CASCI）。

DMRG 将轨道映射到一维格点上，因此将相互作用强的轨道排在相邻位置时效果最好。由此，DMRG 能量通常会随活性空间内的轨道旋转而变化。对于给定的 $M$，旋转轨道和调整轨道顺序可改善 DMRG 能量。随着 $M$ 增大，DMRG 能量对轨道排序和局域化方式越来越不敏感。

为尽量减少波函数优化步数，通常宜先以较小的 $M$ 进行 DMRG 计算，再将 $M$ 逐步增至最终的最大值。该优化过程由*扫描计划*控制，其中指定了 $M$ 在每个中间取值下的优化步数（扫描次数）。

上述要求可能让 DMRG 计算显得比常规量子化学计算复杂，但 `BLOCK` 提供了一套默认设置，无需手动指定上述参数。强烈建议初学 `BLOCK` 程序时*采用这些默认设置*。在默认模式下，程序自动排列轨道（采用 Fiedler 向量法 {cite}`Fiedler1973,Fiedler1975,Atkins1998,Barcza2011`），并设置默认扫描计划。

以下示例对 C~2~ 分子采用 VTZ 基组，按默认设置进行 CASCI 计算，并计入所有电子的相关效应：

```{literalinclude} ../../orca_working_input/C06S12_405.inp
:language: orca
```

熟悉默认模式后，建议尝试轨道局域化。DMRG 通常受益于局域轨道，因此应使用局域轨道，除非利用分子的高对称性（如 D$_{2h}$ 对称性）能获得足以抵消这一优势的计算收益。建议使用“分别局域化”的轨道，即对占据轨道和虚轨道分别进行局域化。{ref}`sec:dmrg.orcaporphine.detailed` 节给出了卟吩分子的计算示例：采用 cc-pVDZ 基组和分别局域化的轨道，按默认设置进行 DMRG 计算，将整个 $\pi$ 空间（24 个轨道中有 26 个电子）纳入相关计算。

对于给定的 `maxM`，DMRG 计算可能需要很长时间才能达到严格的收敛标准（例如默认容差 1e-9）。为缩短计算时间，可用 `sweeptol` 放宽默认的扫描收敛容差，或用 `maxIter` 控制最大扫描次数。

(sec:modelchemistries.dmrg.commands.casscf)=
### 轨道优化

如上所述，在 CASSCF 计算中使用 `BLOCK` 程序执行“CIStep”，即可在 DMRG 计算中进行轨道优化。这里的优化是将外部空间和内部空间的轨道与活性空间轨道混合，应与活性空间内的轨道旋转和排序区分开来。目前，这种 `CIStep` 尚不支持计算自旋密度及相关性质。

在优化迭代中，必须使活性轨道与前次迭代中的对应轨道保持重叠，并维持原有顺序。`actConstrains` 用于实现这一点，默认启用。

```orca
%casscf
ActConstrains  1 # maintain shape and ordering of active orbitals
...
end
```

带轨道优化的 DMRG 计算通常开销很大。因此，通常宜先用较小的 `maxM` 进行轨道优化（默认设置 `maxM=25` 及相应的扫描方案即可实现），再用较大的 `maxM` 完成最后的单点计算。

### 高级选项

有时需要更精细地控制 DMRG 计算。下文的 *BLOCK 选项完整列表* {ref}`sec:modelchemistries.dmrg.commands.block` 列出了所有关键词。`startM` 命令可更改 DMRG 计算的初始保留态数。也可手动指定整个扫描方案，示例如下：

```orca
%casscf
   ...
  dmrg

    MaxIter          14
    switch_rst       1e-3
    TwoDot_to_oneDot 12
    NSchedule        3
    sche_iteration   0,     4,    8
    sche_M          50,   100,  500
    sche_sweeptol 1e-4,  1e-6, 1e-9
    sche_noise    1e-8, 1e-11,  0.0

  end
end
```

上述命令的含义如下：

-   `MaxIter`，DMRG 执行的最大扫描次数；

-   `NSchedule`，指定扫描方案中要设置的参数组数；

-   `Sche_iteration`，指定在哪些次扫描时更改计算参数。注意，扫描编号从 0 开始；

-   `Sche_M`，每次扫描保留的重整化态数；

-   `Sche_sweeptol`，Davidson 算法的收敛容差；

-   `Sche_noise`，每次扫描加入的微扰噪声量；

-   `Twodot_to_onedot`，指定在哪一次扫描从双位点算法切换为单位点算法。建议先用双位点算法，待 $M$ 达到最大值后再扫描几次，然后切换为单位点算法。若要全程使用双位点或单位点算法，可将 `twodot_to_onedot` 一行分别替换为 `twodot 1` 或 `onedot 1`；

-   `switch_rst`，定义轨道梯度的切换阈值。轨道梯度低于该值时，DMRG 切换为单位点算法，并从前一步的算符和波函数重新启动。这对于避免轨道优化过程中能量振荡至关重要。

默认的 DMRG 扫描计划根据计算模式自动选择。CASCI 和 CASSCF 分别采用各自预定义的扫描计划。

在 CASCI 模式下，默认扫描方案从给定的 `startM` 开始（默认值为 250，扫描 8 次），随后将保留态数增至 1000（扫描 8 次），此后每迭代 4 次增加 1000，直至达到 `maxM`。达到 `maxM` 后再扫描两次，算法即从双位点切换为单位点。

在 CASSCF 模式下，轨道优化只需少得多的重整化态即可使波函数对轨道旋转收敛。因此，默认扫描方案从 `startM` 开始（默认值为 25，扫描 2 次），每扫描 2 次将保留态数加倍，直至达到 `maxM`。随后保持 `maxM` 继续扫描，每 2 个循环将 Davidson 容差 `sche_sweeptol` 和噪声水平 `sche_noise` 均降至原来的十分之一，直至 `sche_sweeptol` 小于 `sweeptol`。

为更好地控制轨道排序，我们还提供了基于加权交换矩阵的遗传算法最小化方法。遗传算法得到的轨道排序通常优于默认排序，但轨道很多时，算法本身也可能较为耗时。可通过以下设置启用遗传算法：

```orca
%casscf
   ...
   DMRG
     auto_ordering GAOPT
   end
end
```

将上述设置放在 `%casscf` 输入块中。

### 故障排查

DMRG 计算最常见的两个问题是：（i）随 `maxM` 增大，结果收敛得比预期慢；（ii）DMRG 扫描陷入局部极小值。问题（i）取决于轨道的排序和选择。可启用遗传算法对轨道排序，以改善收敛性。

若怀疑出现问题（ii），最简单的做法是用 `startM` 增加初始保留态数（例如从 500 增至 1000）。增大 DMRG 扫描方案中的噪声（例如增至原来的 10 倍）有时也能避免陷入局部极小值。可通过 DMRG 外推检验计算是否陷入局部极小值（参见 `BLOCK` 网站上的扩展手册）。

注意，当前的 DMRG-SCF 实现按 Hartree–Fock 占据数确定活性空间轨道的输入顺序，即使这些轨道最终为正则轨道或分组局域化的正则轨道，也遵循这一顺序。该设置由 `hf_occ` 指定，默认从单电子积分推得 Hartree–Fock 占据数。也可选择其他方式获取占据数（见 {ref}`sec:modelchemistries.dmrg.commands.block`）。

有时，能量会在相邻 SCF 循环之间振荡。这种非线性数值行为通常出现在最后几次迭代中，最可能的原因是多体基组不完备，使某些量子数分布（如粒子数、不可约表示对称性和自旋的分布）在分块和截断过程中丢失。此外，当 DMRG-SCF 采用较少的重整化态时，量子数的丢失也是所得势能曲线出现能量不连续的主要原因。

当前版本的 DMRG-SCF 通过锁定量子态数来避免这些问题。当轨道梯度低于关键词 `switch_rst` 定义的阈值（默认为 0.001）时，锁定机制启动。随后，DMRG 从前一步的算符和波函数重新启动，不再加入微扰噪声。锁定量子态并从已有的 DMRG 波函数重新启动，既能使能量平稳收敛至最终值，又能尽量减少迭代次数。注意，当 $M$ 很小时，最终能量的末几位取决于何时开始锁定，因此带有一定的任意性。建议避免在迭代中过早启动锁定，以免轨道解陷入局部极小值。最后，可用足够多的重整化态进行 DMRG 计算，检验所得轨道的质量。使用 `switch_rst` 的默认值时，DMRG-SCF 所得轨道通常足以重现 CASSCF 能量。

(sec:modelchemistries.dmrg.commands.block)=
## 关键词

```orca
%casscf
 ...
 # enable DMRG as CI solver (mandatory)
 CIStep DMRGCI
 
 # refined optional settings for DMRG
 dmrg
 startM   25     # CASSCF mode: number of re-normalized states for a singlee root
          250    # CASCI mode: number of re-normalized states for a single root
 maxM     25     # CASSCF mode: number of re-normalized states for a singlee root
          250    # CASCI mode: number of re-normalized states for a single root
 DryRun   false  # just create an input for Block
 SweepTol 1e-9   # energy tolerance for the sweeps 
 auto_ordering NOREORDER # auto_ordering is an int. If set to 0
                         # or the alias NOREORDER, the reordering is skipped.
               FIEDLER   # (default) let Block optimize the active orbital ordering
               GAOPT     # let Block optimize the active orbital ordering
                         # using genetic algorithm
 hf_occ   0 # user-defined initial Hartree-Fock occupancy manually
          1 # default: initial Hartree-Fock occupancy based on the values of 
              the one-electron integrals
          2 # initial Hartree-Fock occupancy based on the energy ordering 
              of canonical orbitals

 TwoDot_to_OneDot  1  # Switch from two-dot expressions to one-dot
 OneDot  0   # Only one-dot expressions. %In CASCI mode only.
 TwoDot  0   # Only two-dot expressions. %In CASCI mode only.
 switch_rst 1e-3   # Specify the threshold of orbital gradient below which DMRG
                     swithches to one-dot expression by reading previous wavefunction.
 warmup  1   # wilson warm-up type
         2, 3 or 4   # n=3 is the default option. 
                       The full configuration space of the n sites next to the system 
                       constitutes the environment states in the warm-up. 
                       The remaining sites use the Hartree-Fock guess occupation
 nonspinadapted 0   # default: spin-adapted DMRG
                1   # non-spin-adatped DMRG in which the spin-density calculation 
                      is available
                

 # Define a schedule for DMRG
 MaxIter   14   # Specify maximum number of iterations
 NSchedule -1   # default sweep schedule in CASSCF mode 
            0   # default sweep schedule in CASCI mode
           >0   # Number of manual sweep schedule parameters 
                # All schedule parameters must be set if this flag is set manually!
 sche_iteration 0, 4, 8   # vector with sweep-number to execute changes
                          # (schedule parameter)

 sche_M       50,100,500 # vector with corresponding M values (schedule parameter)
 sche_sweeptol 1e-4,1e-6,1e-9  # vector with sweep tolerances (schedule parameter)
 sche_noise     1e-8, 1e-11,0.0 # vector with the noise level (schedule parameter)

 # Define a separate maxM for DMRG-NEVPT2
 nevpt2_maxm 25   # set maximum number of renormalized states 
                    for DMRG-NEVPT2 calculation (default: MaxM)

 end
end
```

(sec:dmrg.orcaporphine.detailed)=
## 示例：卟吩的 $\pi$ 活性空间计算

下面逐步说明如何将卟吩分子的 $\pi$ 轨道局域化，并对该体系进行 CASSCF-DMRG 计算。首先需要获得一组初始轨道，然后旋转待局域化的轨道，再进行局域化，最后运行 CASSCF 计算。第一个输入文件列出完整坐标，之后用 $\left[\dots\right]$ 简写，但每个实际输入文件都必须包含坐标。

1.  首先获得 RHF 轨道：

    ```orcainput
    # To obtain RHF orbitals 
    !cc-pVDZ 
    * xyz 0 1
    N      2.10524     -0.00000     0.00000 
    N     -0.00114      1.95475    -0.00000
    N     -2.14882      0.00000    -0.00000 
    N     -0.00114     -1.95475     0.00000
    C      2.85587     -1.13749    -0.00000
    C      2.85587      1.13749     0.00000 
    C      1.02499      2.75869    -0.00000 
    C     -1.10180      2.78036     0.00000
    C     -2.93934      1.13019    -0.00000
    C     -2.93934     -1.13019     0.00000
    C     -1.10180     -2.78036    -0.00000
    C      1.02499     -2.75869     0.00000
    C      4.23561     -0.67410    -0.00000
    C      4.23561      0.67410     0.00000 
    C      0.69482      4.18829    -0.00000 
    C     -0.63686      4.14584    -0.00000 
    C     -4.25427      0.70589    -0.00000 
    C     -4.25427     -0.70589     0.00000
    C     -0.63686     -4.14584     0.00000 
    C      0.69482     -4.18829     0.00000
    H      5.10469     -1.31153     0.00000 
    H      5.10469      1.31153    -0.00000
    H      1.36066      5.02946     0.00000 
    H     -1.28917      5.00543     0.00000 
    H     -5.12454      1.34852     0.00000 
    H     -5.12454     -1.34852    -0.00000 
    H     -1.28917     -5.00543    -0.00000 
    H      1.36066     -5.02946    -0.00000 
    C      2.46219      2.41307     0.00000 
    C     -2.39783      2.44193     0.00000 
    C     -2.39783     -2.44193    -0.00000 
    C      2.46219     -2.41307    -0.00000 
    H      3.18114      3.22163    -0.00000 
    H     -3.13041      3.24594    -0.00000 
    H     -3.13041     -3.24594     0.00000 
    H      3.18114     -3.22163     0.00000
    H      1.08819      0.00000    -0.00000 
    H     -1.13385     -0.00000     0.00000 
    *  
    ```

2.  接着，调整具有 $\pi$ 特征的轨道的位置，使它们在活性空间中连续排列。（可通过查看分子轨道系数识别 $\pi$ 轨道。）这些轨道在活性空间中相邻后，下一步即可方便地将其局域化。

    ```orca
    #To rotate the orbitals (so that we can localize them in the next step) 
    !cc-pvdz moread noiter 
    %moinp "porphine.gbw" 
    %scf 
        rotate 
        # Swap orbitals
        {70, 72}
        {65, 71}
        {61, 70}
        {59, 69}
        {56, 68}
        {88, 84}
        {92, 85}
        {93, 86}
        {96, 87}
        {99, 88} 
        {102, 89}
        {103, 90}
        {104, 91}
        end
    end 
    * xyz 0 1
    [...] 
    *
    ```

3.  旋转轨道后，使用 `orca_loc` 程序将 13 个占据的 $\pi$ 轨道局域化。输入文件如下。

    ```orca
    porphine_rot.gbw 
    porphine_loc.gbw 
    0
    68
    80
    120
    1e-3
    0.9
    0.9
    1
    ```

4.  占据轨道局域化后，再次使用 `orca_loc` 程序将 11 个 $\pi$ 虚轨道局域化。输入文件如下。
    
    ```orca
    porphine_loc.gbw
    porphine_loc2.gbw
    0
    81
    91
    120
    1e-3
    0.9
    0.9
    1
    ```

5.  完成上述步骤后，运行 CASSCF-DMRG 计算。标准输入文件如下：

    ```orca
    !cc-pVDZ moread pal4 
    %moinp "porphine_loc2.gbw" 
    %MaxCore 16000

    %casscf nel 26
    norb 24
    nroots 1
    CIStep DMRGCI 
    end 
    * xyz 0 1
    [...] 
    *
    ```    
