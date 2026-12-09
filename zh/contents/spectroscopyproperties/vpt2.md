```{index} VPT2, GVPT2
```

(sec:spectroscopyproperties.vpt2)=
# 使用 VPT2/GVPT2 和 `orca_vpt2` 进行非谐分析与振动校正

在谐振近似下计算（解析）Hessian 矩阵后，可进一步求取三次及半四次力场和性质的高阶导数。为此，VPT2 模块先计算 Hessian，再沿每个自由度生成两个位移构型，并在每个位移构型上重新计算 Hessian；若要求振动校正，还要重新计算相应性质。这些数据用于按二阶振动微扰理论进行非谐分析。由于数值求导需要大量计算，VPT2 的成本较高，而且对收敛条件、所用近似及其他设置引入的数值噪声十分敏感。可通过简单输入命令 `!VPT2` 或 `%vpt2` 块中的 VPT2 关键词启动计算。通过 `%VPT2` 块可作更细致的控制，以下对水分子的分析即为一例。

```orcainput
# VPT2 Analysis of H2O - with default values 
!RHF def2-SVP ExtremeSCF VPT2

%vpt2
    VPT2                On      # do a VPT2 analysis, same as !VPT2 (see above) 
    AnharmDisp          0.05    # anharmonic displacement factor
    HessianCutoff       1e-14   # cut-off for Hessian matrix element
    PrintLevel          0       # VPT2 print level, 4 being maximum
    MinimiseOrcaPrint   false   # minimises the remaining orca output
                                #  in the calculation of anharmonic constants for
				#  combination bands, overtones and fundamental
				#  frequencies two thresholds can be applied :
    FermiThreshold      10.0    # threshold for de-perturbing diverging terms 
    MinFreqThreshold    1.0     # threshold for discarding small freq. contrib. 
    OvertoneThreshold   2.0     # for overtone intensities, a similar, separate
                                # threshold controls whether diverging denominator
				# contributions are de-perturbed  
    Avgprop               0     # no property derivatives are evaluated, this can
                                # be set to NMR, ATensor, JCouplings, GTensor
end

end

%method
    Z_Tol               1e-14
end

* xyz 0 1
  O   0.00000000000000      0.06256176106279      0.06256176106280
  H   0.00000000000000     -0.06185639479702      0.99929463373422
  H   0.00000000000000      0.99929463373424     -0.06185639479703
*
```

分析完成后，工作目录中应有一个 `<basename>.vpt2` 文件，其中保存了全部力场和性质导数。它是 `orca_vpt2` 程序的输入文件，初始位移计算完成后会自动调用该程序。也可通过命令 `orca_vpt2 <basename>.vpt2` 单独运行。

:::{Note} 
***关于 VPT2 计算的几点说明：***

-   VPT2 的初始几何结构**务必严格收敛**。对于小分子，仅使用 `!TightOPT` 选项还不够！可根据具体结构尝试调整 `%geom` 块中的 `TolE`、`TolRMSG` 和 `TolMaxG`。

-   同样，SCF 也必须充分收敛。建议使用 `ExtremeSCF`，或至少采用 `VeryTightSCF`。

-   CP-SCF 方程至少应收敛至 $10^{-12}$（可通过 `%method` 块中的 `Z_Tol` 设置调整）。

-   对于 DFT 计算，强烈建议使用 `DEFGRID3` 等精细积分网格。

-   **目前尚不支持线性分子。**

-   目前仅支持可计算解析 Hessian 的方法。**对于不提供解析 Hessian 的 DFT 泛函，无法进行 VPT2 计算。**

-   默认使用更新后的原子质量生成半四次力场（见 {ref}`sec:structurereactivity.frequencies.massdependencies`）。这些质量也会写入 `<basename>.vpt2` 文件。

-   运行 `orca_vpt2 <basename>.vpt2` 即可利用已有计算结果重新进行 VPT2 分析。

-   VPT2 支持有限的重启功能。如果运行目录中已有 `<basename>.hess` 或 `<basename>_eprnmr.property.txt` 文件，程序会跳过相应点的计算，并使用文件中已有的数据。

-   对于存在费米共振或简正振动频率较低的分子（请按前述说明仔细检查几何结构！），程序采用 GVPT2 的去微扰方案。该方案使用多个阈值（单位为 cm$^{-1}$），可在 VPT2 输入块中调整（见上例）。
:::

VPT2 振动分析可提供以下结果：
- 位移及位移平方的期望值
- 离心畸变常数
- Watson 对称约化与非对称约化哈密顿量的参数
- 非谐常数
- 费米共振分析
- 转动常数及振动–转动常数
- 基频跃迁（非谐频率）
- 振转零点能
- 泛频、组合频带及其强度（与 NEARIR 不同，此处采用完整的 VPT2/GVBT2 处理）
- 供 SPCAT 等程序使用的专用文件接口

若要使用 SPCAT 等程序根据计算数据模拟光谱，ORCA 可生成专用文件，用作编写输入的基础。运行 VPT2 计算时，在 `%output` 块中按如下方式启用：

```orca
%output 
 Pickettname "pickett.txt"
end
```

ORCA 将生成名为 `pickett.txt` 的文件，其中包含计算数据和 `.var` 文件模板。修改模板后即可用作 SPCAT 等程序的输入。此功能仍在改进和扩展中。

(sec:spectroscopyproperties.vpt2.properties)=
## 使用 VPT2 计算分子性质的振动校正
```{index} 用 VPT2 计算振动校正
```

VPT2 还可用于计算分子性质的零点振动校正。目前支持 NMR 化学屏蔽、自旋–自旋耦合常数以及 g 张量和 A 张量，需要依次进行两次计算。第一次按上例进行 VPT2 计算，输入文件（`<basename>.inp`）包含 `VPT2` 命令及计算 Hessian 所用的理论水平。第二次计算（输入文件可命名为 `<basename>_Prop.inp`）求取性质导数，并在最后调用 VPT2。性质导数计算需要读入力场计算生成的 `<basename>.hess` 和 `<basename>.vpt2` 文件。为此，应指定 `%geom inhess read` 并配合命令 `inhessname "<basename>.hess"`。之所以分两步，是因为能量、几何结构和频率以外的性质往往需要专门的方法与基组。在 VPT2 输入块中分别设置 `AnharmDisp` 和 `PropDisp`，即可为力场和性质导数的数值计算指定不同位移步长。两者的默认值均为 0.05。计算后，各位移构型分别保存在 `myjob_DH001.xyz`、`myjob_DP001.xyz` 等文件中。

以下以甲醇 $^{13}$C NMR 化学位移的振动校正为例，在 B3LYP/def2-TZVP 水平计算非谐力场，在 TPSS/pcSseg-2 水平计算屏蔽张量。首先给出标准输入文件，本例命名为 `vpt2_methanol_FF.inp`，其中指定 Hessian 的计算水平并给出 VPT2 输入块：

```orcainput
!B3LYP D3 def2-TZVP def2/J def2/JK DEFGRID3 ExtremeSCF VPT2

%method
    Z_Tol  1e-12
end

* xyz 0 1
C  -1.09849212248373      0.14540972773089     -0.00000275092982
O   0.32138758531316      0.08706714755687     -0.00001212477411
H   0.66732439683790      0.98510769198508      0.00001819506998
H  -1.45583606337199     -0.88374271593276      0.00000595999622
H  -1.49206267729630      0.64725244577978      0.89143349761200
H  -1.49208273899904      0.64724452288014     -0.89144277697426
*
```

第二个输入文件可命名为 `vpt2_methanol_NMR.inp`，使用相同的几何结构，并指定计算屏蔽张量的理论水平：

```orca
!TPSS pcSseg-2 Autoaux ExtremeSCF NMR

%geom inhess read
 inhessname "vpt2_methanol_FF.hess"
end

%vpt2
  VPT2          on
  AvgProp       NMR
  HessianCutoff 1e-12
end

%method
  Z_Tol         1e-12
end

* xyz 0 1
C  -1.09849212248373      0.14540972773089     -0.00000275092982
O   0.32138758531316      0.08706714755687     -0.00001212477411
H   0.66732439683790      0.98510769198508      0.00001819506998
H  -1.45583606337199     -0.88374271593276      0.00000595999622
H  -1.49206267729630      0.64725244577978      0.89143349761200
H  -1.49208273899904      0.64724452288014     -0.89144277697426
*
```

在同一目录中依次用 ORCA 运行上述两个输入文件，输出中将给出每个原子屏蔽张量的零点振动校正。原子 0 是甲醇的碳原子，其结果如下：

```orca
----- 
 Vibrationally averaged isotropic shieldings 
 ---- 

Atom 0 :

 mode    <q>       <q2>      dS/dQ    d2S/dQ2
-----------------------------------------------
   0  -0.000017   0.202578  -0.000089  -5.922644
   1  -0.034052   0.057707   8.269988  -5.666515
   2  -0.036827   0.055687   5.667278 -13.843941
   3   0.000002   0.051446   0.000073  -7.353936
   4   0.027471   0.043993   0.423409  -6.207061
   5  -0.009357   0.040649 -12.736464   3.762324
   6  -0.000001   0.040278  -0.001621  -2.224536
   7   0.001277   0.039898  -1.266298  -3.916647
   8  -0.031609   0.020149  51.647411 -21.635780
   9  -0.000021   0.019859   0.035760 -61.239749
  10  -0.010397   0.019376  18.573156 -50.591165
  11  -0.026641   0.015808  -8.871055  -6.654795
-----------------------------------------------

zpv correction to isotropic shift :  -4.840215 ppm
-----------------------------------------------
```

因此，零点振动对甲醇中碳原子绝对屏蔽常数的校正为 -4.8 ppm。结合位移及位移平方的期望值，以及屏蔽对各简正模式的一阶、二阶导数，还可以判断哪些自由度对振动校正的贡献较大。

计算 H–H 自旋–自旋耦合常数的类似输入如下：

```orca
!TPSS pcJ-2 Autoaux ExtremeSCF NMR

%geom inhess read
 inhessname "vpt2_methanol_FF.hess"
end

%maxcore 4096

%vpt2
  VPT2          on
  AvgProp       JCOUPLING
  AnharmDisp    0.05
  HessianCutoff 1e-12
end

%method
  Z_Tol         1e-12
end

%eprnmr
  Tol           1e-10
end

* xyz 0 1
C  -1.09849212248373      0.14540972773089     -0.00000275092982
O   0.32138758531316      0.08706714755687     -0.00001212477411
H   0.66732439683790      0.98510769198508      0.00001819506998
H  -1.45583606337199     -0.88374271593276      0.00000595999622
H  -1.49206267729630      0.64725244577978      0.89143349761200
H  -1.49208273899904      0.64724452288014     -0.89144277697426
*

%eprnmr
Nuclei = all H {ssfc}
end

```

如前所述，完全相同的步骤也适用于 A 张量。以下以 NH$_2$ 自由基为例，其 VPT2 输入文件为 `vpt2_NH2_FF.inp`：

```orcainput
!UKS BP86 def2-svp def2/J ExtremeSCF defgrid3

%vpt2
    VPT2                On
end

%method
    Z_Tol               1e-12
end

* xyz 0 2
N   -0.01498947828047     -0.01894387811818      0.00000000000000
H   1.03197835263254      0.00908678452370      0.00000000000000
H   -0.22855980523269      1.00639225931822      0.00000000000000
*
```

用于指定 A 张量计算理论水平的输入文件（例如 `vpt2_NH2_A.inp`）如下：

```orca
!UKS BP86 def2-SVP TightSCF

%geom inhess read
 inhessname "vpt2_NH2_FF.hess"
end

%vpt2
    VPT2                On
    AvgProp             Atensor
end

*xyz 0 2
N   -0.01498947828047     -0.01894387811818      0.00000000000000
H   1.03197835263254      0.00908678452370      0.00000000000000
H   -0.22855980523269      1.00639225931822      0.00000000000000
*

%eprnmr
Nuclei = all N { aiso, adip }
Nuclei = all H { aiso, adip }
end
```

类似地，将 `%vpt2` 块中的 `Atensor` 换为 `Gtensor`，即可计算 g 张量（此时可省略 `%eprnmr` 块）。

计算振动校正的一个便捷做法是使用 compound 脚本。给定名为 `NH2.inp` 的输入文件：

```orca
* xyz 0 2
N   0.00312611577632      0.00395297373474      0.00000000000000
H   1.01930353842041      0.00049997276783      0.00000000000000
H   -0.23400058507735      0.99208221922117      0.00000000000000
*

%Compound "NH2.cmp"
```

以及相应的 compound 脚本 `NH2.cmp`：

```orca
New_Step
!UHF def2-SVP VeryTightSCF  

%vpt2
    VPT2                On      
end

%method
    Z_Tol               1e-12
end

* xyz 0 2
N   0.00312611577632      0.00395297373474      0.00000000000000
H   1.01930353842041      0.00049997276783      0.00000000000000
H   -0.23400058507735      0.99208221922117      0.00000000000000
*
Step_End

New_Step
!UHF def2-SVP VeryTightSCF 

%geom inhess read
 inhessname "NH2_Compound_1.hess"
end

%vpt2
    VPT2                On
    AvgProp             Atensor
end

*xyz 0 2
N   0.00312611577632      0.00395297373474      0.00000000000000
H   1.01930353842041      0.00049997276783      0.00000000000000
H   -0.23400058507735      0.99208221922117      0.00000000000000
*

%eprnmr 
Nuclei = all N { aiso, adip }
Nuclei = all H { aiso, adip }
end

Step_End

END
```
即可在一次计算中获得类似结果。

:::{Note} 
请确认 Hessian 文件名正确，且输入文件中**不得**包含 compound 块。也可直接运行 `orca_vpt2` 重新进行 VPT2 分析。例如，若非谐力场计算名为 `myjob_ff`，性质导数计算名为 `myjob_prop`，只需调用 `orca_vpt myjob_ff.vpt2 myjob_prop.vpt2`。
:::
