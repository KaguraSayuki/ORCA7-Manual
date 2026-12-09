(sec:modelchemistries.fci)=
```{index} Full-CI, FCI
```
# 全组态相互作用

ORCA 提供多种精确和近似方法来求解全组态相互作用（FCI）问题。可通过 CASSCF 模块（见 {ref}`sec:modelchemistries.casscf`）或 ICE 模块（见 {ref}`sec:modelchemistries.iceci`）调用这些方法。

(sec:modelchemistries.fci.basicusage)=
## 基本用法

下面使用 CASSCF 模块计算氢化锂分子的 FCI 能量。通常需要在输入中指定活性空间，即指定采用 FCI 波函数形式处理的活性电子数和活性轨道数。当所有电子和轨道均参与 FCI 计算时，可在 `%casscf` 块中使用关键词 `DoFCI`，由程序自动设置对应的活性空间。本例关注单重基态；使用关键词 `Mult` 和 `NRoots` 也可计算任意自旋多重度的激发态。FCI 对轨道旋转具有不变性，因此 CASSCF 模块会跳过轨道优化。不过，为减少 FCI 迭代次数，仍应选择合理的轨道，例如已收敛的 Hartree-Fock 计算所得的轨道。

```orcainput
# Hartree-Fock orbitals
!def2-TZVP RHF

*XYZ 0 1
  Li 0 0 0
  H  0 0 1.597
*
```

Hartree-Fock 计算还会输出体系的电子总数和轨道总数，如下所示。

```orca
Number of Electrons    NEL             ....    4
Basis Dimension        Dim             ....   20
```

本例中有 4 个电子和 20 个轨道，对应 CAS(4,20)。读入收敛的 RHF 轨道后，即可开始 FCI 计算。

```orcainput
!def2-TZVP ExtremeSCF

!MORead
%MOInp "RHF.gbw"

%MaxCore 2000

%casscf
  DoFCI true # sets NEL 4 and NORB 20 in this example.
end

*XYZ 0 1
  Li 0 0 0
  H  0 0 1.597
*
```

输出列出了详细的 CI 设置、组态态函数（CSF）的数目以及 CI 收敛阈值。

```orca
CI-STEP:
  CI strategy                         ... General CI
  Number of multiplicity blocks       ...    1
  BLOCK  1 WEIGHT=   1.0000
  Multiplicity                      ...    1
  #(Configurations)                 ... 8455
  #(CSFs)                           ... 13300
  #(Roots)                          ...    1
  ROOT=0 WEIGHT=    1.000000

  PrintLevel                        ...    1
  N(GuessMat)                       ...       512
  MaxDim(CI)                        ...        10
  MaxIter(CI)                       ...        64
  Energy Tolerance CI               ...  1.00e-13
  Residual Tolerance CI             ...  1.00e-13
  Shift(CI)                         ...  1.00e-04
  ...
```

接下来，程序输出实际的 CI 迭代过程、最终能量，以及以各组态（CFG）表示的波函数组成。

```orca
------------------
CAS-SCF ITERATIONS
------------------


  MACRO-ITERATION   1:
  --- Inactive Energy E0 = 0.99407115 Eh
  --- All densities will be recomputed
  CI-ITERATION   0:
  -8.012799617   0.526896429727 (    0.25)
  CI-ITERATION   1:
  -8.047996328   0.001601312242 (    0.25)
  CI-ITERATION   2:
  -8.048134967   0.000022625293 (    0.25)
  CI-ITERATION   3:
  -8.048137773   0.000000462227 (    0.25)
  CI-ITERATION   4:
  -8.048137841   0.000000035496 (    0.25)
  CI-ITERATION   5:
  -8.048137845   0.000000001357 (    0.25)
  CI-ITERATION   6:
  -8.048137845   0.000000000254 (    0.25)
  CI-ITERATION   7:
  -8.048137845   0.000000000006 (    0.25)
  CI-ITERATION   8:
  -8.048137845   0.000000000001 (    0.25)
  CI-ITERATION   9:
  -8.048137845   0.000000000000 (    0.25)
  CI-PROBLEM SOLVED
  DENSITIES MADE

  <<<<<<<<<<<<<<<<<<INITIAL CI STATE CHECK>>>>>>>>>>>>>>>>>>

  BLOCK  1 MULT= 1 NROOTS= 1
  ROOT   0:  E=      -8.0481378449 Eh
  0.97242 [     0]: 22000000000000000000
  0.00296 [    99]: 20000002000000000000
  0.00258 [    89]: 20000010001000000000
  0.00252 [    85]: 20000020000000000000
```

除能量外，CASSCF 模块还可计算多种性质，如 g 张量和零场分裂（ZFS），详见 {ref}`sec:modelchemistries.casscf.properties`。

精确求解 FCI 问题的计算量随体系规模急剧增长，因而只适用于较小的问题（活性空间至多约为 16 个电子、16 个轨道）。更大的体系可用近似方法处理，例如 {ref}`sec:modelchemistries.dmrg` 中介绍的密度矩阵重整化群（DMRG）方法，或 {ref}`sec:modelchemistries.iceci` 中介绍的迭代组态扩展（ICE）方法。作为对照，下面用 ICE-CI 波函数重新计算本例，演示一种获得近似全 CI 结果的较传统做法。

```orcainput
!def2-TZVP ExtremeSCF

!MORead
%MOInp "RHF.gbw"

%MaxCore 2000

%ice
  NEl 4
  NOrb 20
end

*XYZ 0 1
  Li 0 0 0
  H  0 0 1.597
*
```

控制精度的首要参数是 `TGen`。程序将其与更详细的设置一并输出。顺带指出，波函数的展开与截断可以 CSF、组态或行列式为基进行。Chilkuri 等人详细讨论了这些策略。{cite}`chilkuri_ice1,chilkuri_ice2`

```orca
ICE-CI:
  General Strategy                 ... CONFIGURATIONS (all CSFs to a given CFG, spin adapted)
  Max. no of macroiterations       ...   12
  Variational selection threshold  ... -1.000e-07
  negative! => TVar will be set to 1.000e-07*Tgen=1.000e-11
  Generator selection threshold    ... 1.000e-04
  Excitation level                 ... 2
  Selection on initial CSF list    ... YES
  Selection on later CSFs lists    ... YES

  ...

******************************
*  ICECI MACROITERATION   3  *
******************************

# of active configurations =   2808
Initializing the CI            ...  (CI/Run=3,2 UseCC=0)done (  0.0 sec)
Building coupling coefficients ... (CI/Run=3,2)Calling BuildCouplings_RI UseCCLib=0 DoRISX=0
CI_BuildCouplings NCFG= 2808 NORB=20 NEL=4 UseCCLib=0 MaxCore=2000
PASS 1 completed. NCFG= 2808 NCFGK= 8416 MaxNSOMOI=4 MaxNSOMOK=4
PASS 2 completed.
PASS 3 completed.
Memory used for RI tree              =    2.99 MB (av. dim=    35)
Memory used for ONE tree             =    1.32 MB (av. dim=    46)
Memory used for coupling coefficients=    0.01 MB
done (    0 sec)
Now calling CI solver (4095 CSFs)

****Iteration    0****
Maximum residual norm  :     0.000293130557

****Iteration    1****
Maximum residual norm  :     0.000000565920

****Iteration    2****
Maximum residual norm  :     0.000001755176

****Iteration    3****
Maximum residual norm  :     0.000000435942
Rebuilding the expansion space

****Iteration    4****

*** CONVERGENCE OF ENERGIES REACHED ***
CI problem solved in   0.4 sec

CI SOLUTION :
STATE   0 MULT= 1: E=     -8.0481340246 Eh W=  1.0000 DE= 0.000 eV      0.0 cm**-1
0.97249  : 22000000000000000000
Selecting new configurations         ... (CI/Run=3,2)done (  0.0 sec)
# of selected configurations          ...   2747
# of generator configurations         ...     43 (NEW=1 (CREF=43))
Performing single and double excitations relative to generators ... done (0.0 sec)
# of configurations after S+D         ...   7038
Selecting from the generated configurations  ... done (  0.1 sec)
# of configurations after Selection  ...   2808
Root   0:     -8.048134025       -0.000000023      -8.048134048
==>>> CI space seems to have converged. No new configurations
maximum energy change                ... 1.727e-05 Eh

               ********* ICECI IS CONVERGED *********
  Initializing the CI            ...  (CI/Run=3,3 UseCC=0)done (  0.0 sec)
  Building coupling coefficients ... (CI/Run=3,3)Calling BuildCouplings_RI UseCCLib=0 DoRISX=
  CI_BuildCouplings NCFG= 2808 NORB=20 NEL=4 UseCCLib=0 MaxCore=2000
  PASS 1 completed. NCFG= 2808 NCFGK= 8416 MaxNSOMOI=4 MaxNSOMOK=4
  PASS 2 completed.
  PASS 3 completed.
  Memory used for RI tree              =    2.99 MB (av. dim=    35)
  Memory used for ONE tree             =    1.32 MB (av. dim=    46)
  Memory used for coupling coefficients=    0.01 MB
  done (    0 sec)
  Now calling CI solver (4095 CSFs)

  ****Iteration    0****
  Maximum residual norm  :     0.000000471011

  ****Iteration    1****

  *** CONVERGENCE OF ENERGIES REACHED ***
  CI problem solved in   0.1 sec

  CI SOLUTION :
  STATE   0 MULT= 1: E=     -8.0481340245 Eh W=  1.0000 DE= 0.000 eV      0.0 cm**-1
  0.97249  : 22000000000000000000
```

使用 Hartree-Fock 轨道和默认设置时，ICE 经 3 次宏迭代收敛，能量为 $-8.048134047513~E_\text{h}$。本例与精确解的偏差仅为 $3.8 \times 10^{-6}~E_\text{h}$。

(sec:modelchemistries.fci.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.26}\Y{0.22}\Y{0.52}
:::
(tab:modelchemistries.fci.keywords.casscf.block)=
:::{flat-table} `%casscf` 块中与 FCI 计算有关的输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `DoFCI`
  - `true`
  - 自动选择包含全部轨道和电子的活性空间，并在 `%casscf` 模块中求解 FCI 问题

* - `Mult`
  - `<int>`
  - 指定目标态的自旋多重度

* - `NRoots`
  - `<int>`
  - 指定要求解的根数

:::

:::{tabularcolumns} \Y{0.26}\Y{0.22}\Y{0.52}
:::
(tab:modelchemistries.fci.keywords.ice.block)=
:::{flat-table} `%ice` 块中与近似 FCI 计算有关的输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `NEl`
  - `<int>`
  - 指定活性电子数

* - `NOrb`
  - `<int>`
  - 指定活性轨道数

* - `TGen`
  - `<real>`
  - 生成组态的选择阈值，用于控制 ICE 的精度

:::
