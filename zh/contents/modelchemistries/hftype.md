(sec:modelchemistries.hftype)=
```{index} HFTyp
```
# 波函数类型：RHF/RKS、UHF/UKS、ROHF/ROKS 等

所计算的波函数类型主要由 `%scf` 块中的 `HFTyp` 变量控制。若未指定 `HFTyp`，程序会检查输入的自旋多重度。对于多重度为 1 的闭壳层分子，默认采用 RHF/RKS；对于多重度大于 1 的开壳层分子，则调用 UHF/UKS。`RHF` 执行自旋限制性闭壳层计算 {cite}`szabo1989modern`，`UHF` 执行自旋非限制性计算。

对于 DFT 计算，`RKS`、`UKS` 和 `ROKS` 分别是 `RHF`、`UHF` 和 `ROHF` 的同义关键词。限制性开壳层 DFT 方法（`ROKS`）仅适用于具有 $n$ 个未配对电子且满足 $S=n/2$ 的高自旋态。程序不会对 `UKS` 波函数进行自旋纯化。

```orca
%scf
  HFTyp RHF     # closed-shell (RKS for DFT)
        UHF     # unrestricted open-shell (UKS for DFT)
        ROHF    # restricted open-shell (ROKS for DFT)
        CASSCF  # complete active space SCF
end
```

某些情况下，可对开壳层体系进行 RHF/RKS 计算，以获得“半电子”型波函数 {cite}`dewar1968am`。程序不对总能量作校正。这类计算有时能达到可接受的收敛效果，所得轨道可用作 ROHF、UHF 或 MRCI 计算的初始轨道。对于过渡金属配合物尤其需要谨慎，因为 RHF/RKS 轨道与 ROHF 或 UHF 轨道可能相差很大，不宜过度解读由此得到的波函数。设置方式如下：

```orca
%method
  AllowRHF  true
end
# or simply: ! AllowRHF
```

(sec:modelchemistries.hftype.rohf)=
## ROHF 选项

进行 ROHF 计算时 {cite}`mcweeny1974mol,brobowicz1977methods,carbo1978general,binkley1974mol,edwards1987theor,muller1994chem,kollmar1996chem,kollmar1997int,bofill1998comp`，程序会根据初猜轨道及其能量判断体系属于何种开壳层情形。多数简单情形均可正确识别，但有时仍需用户指定。

最简单的 ROHF 情形是 `HighSpin`：开壳层中的所有未配对电子均呈铁磁耦合（自旋彼此平行），从而达到可能的最高多重度。设置如下：

```orca
%scf
  HFTyp       ROHF
  ROHF_Case   HighSpin
  ROHF_NEl[1] 4         # number of electrons in the open shell
end
```

ROHF 模块还提供了一项源自 Mike Zerner 工作的功能 {cite}`stavrev1997int,zerner1989int`。对于给定组态，可以对其*全部态*取平均（`CAHF`），也可以仅对其中*具有指定自旋的全部态*取平均（`SAHF`）。特别是，`SAHF` 使大多数高对称性简并情形易于处理，所得轨道也很适合作为 CI 计算的输入。

```orca
%scf
  HFTyp         ROHF
  ROHF_Case     CAHF  # configuration-averaged HF
                SAHF  # spin-averaged HF
  ROHF_NumOp    3     # number of operators (3, 2, or 1)
  ROHF_NOrb[1]  2,1   # number of orbitals in each open shell
  ROHF_NEl[1]   1,1   # number of electrons in each open shell
end
```

下面的假想示例可表示八面体 d$^{3}$ 过渡金属配合物的一个激发态。体系有五个开壳层轨道，前三个轨道共含两个电子，后两个轨道共含一个电子。SAHF 计算采用相同的输入，只需将 `CAHF` 替换为 `SAHF`。

```orca
%scf
  HFTyp         ROHF
  ROHF_Case     CAHF  # configuration-averaged HF
  ROHF_NumOp    3     # 3 operators in this case: closed, open1, open2
  ROHF_NOrb[1]  3,2   # 3 orbitals in first open shell, 2 in the second
  ROHF_NEl[1]   2,1   # 2 electrons in first open shell, 1 in the second
end
```

ROHF 模块还支持将 SCF 收敛至指定的组态态函数（`CSF-ROHF`）{cite}`gouveia2024JPCA`，从而得到接近 MCSCF 计算的结果。可以用以下两种方式指定。

一种方式是显式给出自旋耦合方式。

```orca
%scf
  HFTyp     ROHF
  ROHF_Case User_CSF        # user-defined CSF
  ROHF_Ref  {1 1 -1 -1} end # CSF to be converged to a 2-open-shell antiferromagnetically coupled state
end
```

另一种方式是给出各壳层的轨道数，使每个后续开壳层的自旋与前一壳层反平行耦合。

```orca
%scf
  HFTyp       ROHF
  ROHF_Case   AF_CSF  # user-defined CSF
  ROHF_AFOrbs 2,2   # coupling situation
end
```

以 Fe(III) 二聚体为例，每个铁中心局部均处于高自旋态，两中心之间则反铁磁耦合。求这一体系的 ROHF 解首先需要一组初猜轨道，可采用 UHF 计算所得的准限制性轨道（QRO），也可取自高自旋 ROHF、SAHF 或 CAHF 计算。无论采用哪种方法，都须将轨道局域化并重新排序，使同一铁中心的 3d 轨道连续排列。然后即可按如下方式对反铁磁耦合的 CSF 进行 CSF-ROHF 计算：

```orca
%scf
  HFTyp     ROHF
  ROHF_Case User_CSF                        # user-defined CSF
  ROHF_Ref  {1 1 1 1 1 -1 -1 -1 -1 -1} end  # 2 open shells coupling antiparallel
end

or

%scf
  HFTyp       ROHF
  ROHF_Case   AF_CSF  # user-defined CSF
  ROHF_AFOrbs 5,5     # 2 open shells coupling antiparallel
end
```

选择 `User_CSF` 时，CSF-ROHF 程序能从 CSF 定义中识别双占轨道和虚轨道。程序通过轨道旋转将这些轨道移出 ROHF 所定义的开壳层，随后照常计算：

```orca
%scf
  HFTyp     ROHF
  ROHF_Case User_CSF                  # user-defined CSF
  ROHF_Ref  {1 1 2 1 -1 -1 0 -1} end  # the DOMO will be rotated to
                                      # the closed shell and the VMO
                                      # will be rotated to the virtual space
end
```

也可通过 `ROHFOp Case User` 关键词直接输入 ROHF 变量。例如，三个电子占据三个轨道的高自旋情形对应两个算符，按 Zerner 约定，矢量耦合系数为 $a=1$ 和 $b=2$。

```orca
%scf
  HFTyp     ROHF
  ROHFOp    
    Case    User      # manual input of ROHF variables
    Nop     2         # number of operators
    Norb[1] 3         # number of open-shell orbitals
    Nel[1]  3         # number of open-shell electrons
    A[1,1]  1         # Coulomb vector in the open shell
    B[1,1]  2         # exchange vector in the open shell
  end
end
```

ROHF 理论的一个难点是 Fock 算符的定义具有一定的任意性。不同定义给出相同的波函数，但收敛性质有所不同，而且随体系而变。因此，ORCA 允许用户选择不同形式。尝试其他形式，有时可使原本发散或收敛缓慢的 ROHF 计算顺利收敛。

`ROHF_Restrict` 也是一个有用的选项。如果怀疑 ROHF 不收敛是因为某个开壳层轨道与一个闭壳层轨道反复互换，可尝试设置 `ROHF_Restrict true` 来抑制这种行为。这既不能保证收敛，也不能保证体系停留在目标态，但可减少迭代中出现不受控制的大步长的机会。

```orca
%scf
  ROHF_Mode 0 # construct F according to Pulay (default)
            1 # construct F as in the GAMESS program
            2 # construct F according to Kollmar

  ROHF_Restrict false # restrict orbital interchanges and off-diagonal elements
                      # (default = false)

  # a complete list of ROHF variables
  ROHFOp
    Case      User  # manual input of ROHF variables
    NOp       2     # number of operators
    NOrb[1]   3     # number of open-shell orbitals
    NEl[1]    3     # number of open-shell electrons
    A[1,1]    1     # Coulomb vector in the open shell
    B[1,1]    2     # exchange vector in the open shell
    Mode      2     # use the Kollmar operator
    Restrict  false # do not restrict
  end
end
```

(sec:modelchemistries.hftype.uhfno)=
```{index} UHF 自然轨道
```
## UHF 自然轨道

程序可以生成 UHF 自然轨道（UNO），便于直观地展示开壳层波函数。语法如下：

```orca
%scf
  UHFNO true
end
# or simply: ! UNO
```

UNO 的各种输出选项见 {ref}`sec:spectroscopyproperties.pop`，绘图方法见 {ref}`sec:utilities.plots`。程序通常会保存 `BaseName.uno` 文件，其中 `BaseName` 默认取输入文件名去掉 `.inp` 后缀后的部分。相应的 GBW 文件名为 `BaseName.gbw`。`.uno` 文件是标准 GBW 文件，包含几何结构、基组和 UNO 轨道，例如可用来启动 ROHF 计算。

(sec:modelchemistries.hftype.unoucoqro)=
```{index} UNO, UCO, QRO
```
## UNO、UCO 和 QRO 的输入设置

对于开壳层体系，建议在输入行中使用关键词 `! UNO` 和 `! UCO`。程序将生成准限制性分子轨道（`QRO`）、非限制性自然自旋轨道（`UNSO`）、非限制性自然轨道（`UNO`）和非限制性对应轨道（`UCO`）。输出中还会列出 UCO 重叠值，据此可清楚判断体系中的自旋耦合情况。下面给出输入示例和部分输出。

```orca
! B3LYP def2-SVP UNO UCO TightSCF
```

输出中的 UCO 重叠部分如下：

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

重叠值通常小于 0.85 的轨道对表示自旋耦合对；接近 1.00 和 0.00 的值则分别对应双占轨道和单占轨道。

(sec:modelchemistries.hftype.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.28}\Y{0.72}
:::
(tab:modelchemistries.hftype.keywords.simple)=
:::{flat-table} 控制波函数类型的简单输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `AllowRHF`
  - 允许对开壳层体系进行 RHF/RKS 计算

* - `UNO`
  - 生成 UHF 自然轨道

* - `UCO`
  - 生成非限制性对应轨道及相关的开壳层分析文件

:::

:::{tabularcolumns} \Y{0.18}\Y{0.20}\Y{0.18}\Y{0.44}
:::
(tab:modelchemistries.hftype.keywords.block)=
:::{flat-table} `%scf` 块中与波函数类型选择和分析有关的关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 子选项
  - 说明

* - `HFTyp`
  - `RHF`
  -
  - 选择限制性波函数

* -
  - `UHF`
  -
  - 选择非限制性波函数

* -
  - `ROHF`
  -
  - 选择限制性开壳层波函数

* -
  - `CASSCF`
  -
  - 选择 CASSCF 波函数

* - `UHFNO`
  - `true`
  -
  - 生成 UHF 自然轨道

* - `ROHF_Case`
  - `HighSpin`
  -
  - 选择高自旋 ROHF 处理方式

* -
  - `CAHF`
  -
  - 选择组态平均 HF 处理方式

* -
  - `SAHF`
  -
  - 选择自旋平均 HF 处理方式

* -
  - `User_CSF`
  -
  - 选择由用户定义的 CSF-ROHF 处理方式

* -
  - `AF_CSF`
  -
  - 选择反铁磁耦合的 CSF-ROHF 处理方式

* - `ROHF_NEl[1]`
  - `4`
  -
  - `HighSpin` 示例中开壳层内的电子数

* -
  - `1,1`
  -
  - CAHF/SAHF 示例中各开壳层的电子数

* -
  - `2,1`
  -
  - 八面体 d$^{3}$ 示例中各开壳层的电子数

* - `ROHF_NumOp`
  - `3`
  -
  - CAHF/SAHF 示例中的 ROHF 算符数

* - `ROHF_NOrb[1]`
  - `2,1`
  -
  - CAHF/SAHF 示例中各开壳层的轨道数

* -
  - `3,2`
  -
  - 八面体 d$^{3}$ 示例中各开壳层的轨道数

* - `ROHF_Ref`
  - `{1 1 -1 -1} end`
  -
  - 用户为两个开壳层反铁磁耦合态指定的参考 CSF

* -
  - `{1 1 1 1 1 -1 -1 -1 -1 -1} end`
  -
  - 用户为两个各含 5 个轨道、彼此反平行耦合的开壳层指定的参考 CSF

* -
  - `{1 1 2 1 -1 -1 0 -1} end`
  -
  - 用户指定的参考 CSF，支持识别双占轨道（DOMO）和虚轨道（VMO）

* - `ROHF_AFOrbs`
  - `2,2`
  -
  - 反平行耦合的壳层划分示例

* -
  - `5,5`
  -
  - 两个各含 5 个轨道的开壳层反平行耦合时的壳层划分

* - `ROHF_Mode`
  - `0`
  -
  - 按 Pulay 方案构造 Fock 算符（默认）

* -
  - `1`
  -
  - 按 GAMESS 程序采用的方式构造 Fock 算符

* -
  - `2`
  -
  - 按 Kollmar 方案构造 Fock 算符

* - `ROHF_Restrict`
  - `false`
  -
  - 限制轨道互换和非对角元；默认值为 `false`

* -
  - `true`
  -
  - 启用对轨道互换和非对角元的限制

* - {cspan}`3` **ROHF 算符设置（ROHFOp 子块）**

* - `ROHFOp` ... `end`
  -
  -
  - 开始和结束 ROHF 算符子块

* -
  - `Case`
  - `User`
  - 手动定义 ROHF 算符及耦合参数

* -
  - `NOp`
  - `2`
  - 手动设置 `ROHFOp` 的示例中的算符数

* -
  - `NOrb[1]`
  - `3`
  - 手动设置 `ROHFOp` 的示例中的开壳层轨道数

* -
  - `NEl[1]`
  - `3`
  - 手动设置 `ROHFOp` 的示例中的开壳层电子数

* -
  - `A[1,1]`
  - `1`
  - 手动设置 `ROHFOp` 的示例中的开壳层库仑矢量

* -
  - `B[1,1]`
  - `2`
  - 手动设置 `ROHFOp` 的示例中的开壳层交换矢量

* -
  - `Mode`
  - `2`
  - 在手动设置 `ROHFOp` 的示例中使用 Kollmar 算符

* -
  - `Restrict`
  - `false`
  - 在手动设置 `ROHFOp` 的示例中不施加限制



:::
