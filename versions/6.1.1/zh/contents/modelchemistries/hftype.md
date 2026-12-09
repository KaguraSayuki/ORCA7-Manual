(sec:modelchemistries.hftype)=
# 波函数类型：RHF/RKS、UHF/UKS、ROKS 等

`%scf` 块中的 `HFTyp` 是控制所计算波函数类型的基本变量。如果未指定 `HFTyp`，程序会检查输入中给出的自旋多重度：多重度为 1 的闭壳层分子默认采用 RHF/RKS，多重度大于 1 的开壳层分子则采用 UHF/UKS。`RHF` 执行自旋限制性闭壳层计算 {cite}`szabo1989modern`，UHF 则执行自旋非限制性计算。 

在 DFT 计算中，`RKS`、`UKS` 和 `ROKS` 可分别作为 `RHF`、`UHF` 和 `ROHF` 的同义关键词。限制性开壳层 DFT 方法（`ROKS`）仅适用于有 $n$ 个未成对电子且满足 $S=n/2$ 的高自旋态。程序不会对 `UKS` 波函数进行自旋纯化。

```orca
%scf
  HFTyp  RHF     # closed-shell (RKS for DFT)
         UHF     # unrestricted open-shell (UKS for DFT)
         ROHF    # restricted open-shell (ROKS for DFT)
         CASSCF  # complete active space SCF
end
```

在某些情况下，可对开壳层体系使用 RHF/RKS，以得到“半电子”型波函数 {cite}`dewar1968am`。总能量未经校正！这类半电子计算有时能达到可接受的收敛程度，所得轨道可用作 ROHF、UHF 或 MRCI 计算的输入。对于过渡金属配合物尤其需要谨慎，其 RHF/RKS 轨道与 ROHF 或 UHF 轨道差异较大，因此不宜过度解读此类计算所得的波函数。计算设置如下：

```orca
%method AllowRHF true end
# or simply: ! AllowRHF
```

(sec:modelchemistries.hftype.rohf)=
## ROHF 选项

在 ROHF 计算{cite}`mcweeny1974mol,brobowicz1977methods,carbo1978general,binkley1974mol,edwards1987theor,muller1994chem,kollmar1996chem,kollmar1997int,bofill1998comp`中，程序会尝试根据初猜轨道及其能量判断开壳层类型。程序能正确识别大多数“简单”情形，但有时也需要用户稍加协助。

最简单的 ROHF 情形是 `HIGHSPIN`。此时开壳层中的所有未成对电子均以铁磁方式耦合（自旋彼此平行），因而具有可能的最高自旋多重度。可按如下方式指定这种情形：

```orca
%scf
  HFTyp       ROHF
  ROHF_case   HIGHSPIN
  ROHF_NEl[1] 4          # number of electrons in the open-shell
end
```

ROHF 程序还有一项源于 Mike Zerner 工作的强大功能{cite}`stavrev1997int,zerner1989int`。对于给定组态，可以对其*所有*态取平均（`CAHF`），也可以对其中*给定自旋的所有态*取平均（`SAHF`）。尤其是 `SAHF`，可方便地处理大多数高对称性简并情形，所得轨道很适合作为 CI 计算的输入。

```orca
%scf
  HFTyp         ROHF
  ROHF_case     CAHF    # configuration averaged HF
                SAHF    # spin averaged HF
  ROHF_NumOp    3       # number of operators (3, 2 or 1)
  ROHF_NOrb[1]  2,1     # number of orbitals in each open-shell
  ROHF_NEl[1]   1,1     # number of electrons in each open-shell
end
```

下面的假想示例可表示八面体 d$^{3}$ 过渡金属配合物的一个激发态。此例有五个开壳层轨道，前三个轨道共有两个电子，后两个轨道共有一个电子。SAHF 计算的输入只需将 CAHF 替换为 SAHF。

```orca
%scf
  HFTyp         ROHF
  ROHF_case     CAHF   # configuration averaged HF
  ROHF_NumOp    3      # 3 operators in this case: closed, open1, open2
  ROHF_NOrb[1]  3,2    # 3 orbitals in first open shell, 2 in the second
  ROHF_NEl[1]   2,1    # 2 electrons in first open shell, 1 in the second
end
```

ROHF 模块还支持将 SCF 收敛至指定的组态态函数（`CSF-ROHF`）{cite}`gouveia2024JPCA`，从而得到接近 MCSCF 计算的结果。可以用以下两种方式指定。

一种方式是显式给出自旋耦合方式。
```orca
%scf
  HFTyp      ROHF
  ROHF_CASE  USER_CSF          # User defined CSF
  ROHF_REF   {1 1 -1 -1} end   # CSF to be converged to a 2 open shell antiferromagnetically coupled
end
```

也可以指定每个壳层的轨道数。此时，从第二个开壳层起，每个开壳层都与前一个开壳层以自旋反平行的方式耦合。
```orca
%scf
  HFTyp       ROHF
  ROHF_CASE   AF_CSF          # User defined CSF
  ROHF_AFORBS 2,2             # Coupling Situation
end
```

以 Fe(III) 二聚体为例，每个铁中心局部均为高自旋态，两个中心之间则呈反铁磁耦合。要求得该体系的 ROHF 解，首先需要一组初猜轨道。初猜轨道可取自 UHF 计算的 QRO，也可取自高自旋 ROHF 计算，甚至可取自 SAHF 或 CAHF 计算。无论采用哪种方法，都需将轨道局域化并重新排序，使每个铁中心的 3d 轨道各自连续排列。随后即可对反铁磁耦合的 CSF 进行 CSF-ROHF 计算，如下所示：

```orca
%scf
  HFTyp      ROHF
  ROHF_CASE  USER_CSF                         # User defined CSF
  ROHF_REF   {1 1 1 1 1 -1 -1 -1 -1 -1} end   # 2 open shells coupling antiparallel
end

or

%scf
  HFTyp       ROHF
  ROHF_CASE   AF_CSF                          # User defined CSF
  ROHF_AFORBS 5,5                             # 2 open shells coupling antiparallel
end
```

选用 `USER_CSF` 时，CSF-ROHF 程序可以识别 CSF 定义中的双占据轨道和虚轨道。程序会通过轨道旋转将这些轨道移出 ROHF 方法所定义的开壳层，随后计算正常进行：

```orca
%scf
  HFTyp      ROHF
  ROHF_CASE  USER_CSF                   # User defined CSF
  ROHF_REF   {1 1 2 1  -1 -1 0 -1} end  # the DOMO will be rotated to
                                        # the closed-shell and the VMO
					# will be rotated to the virtual space. 
end
```

也可以用 `ROHFOPT Case User` 关键词直接输入 ROHF 变量。例如，三个电子占据三个轨道的高自旋情形有两个算符，矢量耦合系数为 $a=1$ 和 $b=2$（采用 Zerner 约定）。

```orca
%scf
  HFTyp      ROHF
  ROHFOP  Case    User  # manual input of ROHF variables
    Nop     2           # number of operators
    Norb[1] 3           # number of open-shell orbitals
    Nel[1]  3           # number of open-shell electrons
    A[1,1]  1           # Coulomb vector in the open shell
    B[1,1]  2           # Exchange vector in the open shell
  end
end
```

ROHF 理论的一个不便之处在于 Fock 算符的定义有一定的任意性。不同定义给出相同的波函数，但收敛特性不同，而且可能因体系而异。因此，ORCA 允许用户选择 Fock 算符的形式。尝试不同形式，有时就能使原本发散或收敛缓慢的 ROHF 计算顺利收敛。

`ROHF_Restrict` 也可能有用。如果怀疑 ROHF 计算不收敛是因为一个开壳层轨道和一个闭壳层轨道反复互换，可以尝试设置 `ROHF_Restrict true` 来避免这种情况。该设置既不能保证奏效，也不能保证体系保持在目标态，但可降低迭代步过大且失控的可能性。

```orca
%scf
  ROHF_Mode 0   # construct F according to Pulay (default)
            1   # construct F as in the Gamess program
            2   # construct F according to Kollmar

  ROHF_Restrict false # restrict orbital interchanges and off-diagonal elements
                      # (default=false)
                      
  # a complete list of ROHF variables
  ROHFOP 
    Case      User   # manual input of ROHF variables
    Nop       2      # number of operators
    Norb[1]   3      # number of open-shell orbitals
    Nel[1]    3      # number of open-shell electrons
    A[1,1]    1      # Coulomb vector in the open shell
    B[1,1]    2      # Exchange vector in the open shell
    Mode      2      # use the Kollmar operator
    Restrict  false  # do not restrict
  end
end
```

(sec:modelchemistries.hftype.uhfno)=
## UHF 自然轨道
```{index} UHF 自然轨道
```

程序可以生成 UHF 自然轨道（UNO），便于直观地展示开壳层波函数。语法如下：

```orca
%scf
  UHFNO true
end
# or simply: ! UNO
```

输出一节 {ref}`sec:spectroscopyproperties.pop` 介绍了 UNO 的各种打印选项。UNO 也可以绘图，见绘图一节 {ref}`sec:utilities.plots`。程序通常会保存文件 `BaseName.uno`，其中 `BaseName` 默认为去掉 `.inp` 后的输入文件名。相应的 gbw 文件名为 `BaseName.gbw`。`.uno` 文件是标准的 gbw 文件，包含几何结构、基组和 UNO 轨道，例如可用于启动 ROHF 计算。

(sec:modelchemistries.hftype.unoucoqro)=
## UNO、UCO 和 QRO 的输入 

```{index} UNO, UCO, QRO
```

对于开壳层体系，建议在输入行中使用关键词 `!UNO` `!UCO`。这样会生成准限制性分子轨道（`QRO`）、非限制性自然自旋轨道（`UNSO`）、非限制性自然轨道（`UNO`）和非限制性对应轨道（`UCO`）。输出中还会列出 UCO 的重叠积分，可清楚反映体系中的自旋耦合情况。下面给出输入示例及部分输出。

```orca
!B3LYP def2-SVP UNO UCO TightSCF
```

输出中 UCO 重叠积分部分的格式如下：

```orca
***UHF Corresponding Orbitals were saved in MyJob.uco***

----------------------
Orbital    Overlap(*)
----------------------
.
.
.
96:       0.99968
97:       0.99955
98:       0.99947
99:       0.99910
100:      0.99873
101:      0.99563
102:      0.74329
103:      0.00000
```

自旋耦合轨道对的重叠积分通常小于 0.85。接近 1.00 和 0.00 的值分别对应双占据轨道和单占据轨道。
