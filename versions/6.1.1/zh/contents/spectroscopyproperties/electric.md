```{index} 电学性质, 电多极矩, 极化率
```

(sec:spectroscopyproperties.elprop)=
# 电性质——电多极矩与极化率

尽管电学性质并非 ORCA 开发的重点，程序仍可计算若干基本电学性质。通过 `%elprop` 块即可指定：

```orca
! B3LYP DEF2-SVP TightSCF

%elprop Dipole       true # dipole moment
        Quadrupole   true # quadrupole moment

        Polar        true # dipole-dipole polarizability
                        1 # equivalent to true (for backward compatibility)
                          # Note: the flags "polar 2" and "polar 3" for
		          # seminumeric and fully numeric polarizabilities are 
                          # not supported anymore! For numerical polarizability 
                          # calculations please use the respective compound scripts
        
        Hyperpol     true # the dip/dip/dip hyperpolarizability

        PolarVelocity true # polarizability w.r.t. velocity perturbations
        PolarDipQuad  true # dipole-quadrupole polarizability
        PolarQuadQuad true # quadrupole-quadrupole polarizability
        end
* int 0 1
   C  0  0  0  0       0         0
   H  1  0  0  1.09  109.4712    0
   H  1  2  0  1.09  109.4712    0
   H  1  2  3  1.09  109.4712  120
   H  1  2  3  1.09  109.4712  240
*
```

对于 HF 和 DFT 计算，通过求解耦合微扰 SCF（CP-SCF）方程解析计算极化率（偶极–偶极、偶极–四极和四极–四极，见 {ref}`sec:essentialelements.cpscf`）。对于 CASSCF 计算，则求解 CP-CASSCF 方程（见 {ref}`sec:spectroscopyproperties.casscfresp`）。CCSD/CCSD(T)（见 {ref}`sec:modelchemistries.autoci.autociresp`）、RI-MP2、DLPNO-MP2 以及双杂化 DFT 方法也支持解析极化率计算。对于正则 MP2，可使用 AUTOCI 进行解析计算（见 {ref}`sec:modelchemistries.autoci.autociresp`），也可对用弛豫密度解析计算的偶极矩求导。其他相关方法只能采用全数值方法。

```orca
---------------------------------------------------
STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
---------------------------------------------------

Method             : SCF
Type of density    : Electron Density
Type of derivative : Electric Field (Direction=X)
Multiplicity       :   1
Irrep              :   0
Relativity type    :
Basis              : AO

The raw cartesian tensor (atomic units):
    12.852429555       -0.002199911        0.000000170
    -0.002199911       12.860507003       -0.000000346
     0.000000170       -0.000000346       12.868107945
diagonalized tensor:
    12.851869269       12.861067290       12.868107945

Orientation:
     0.969064588       -0.246807263        0.000017958
     0.246807263        0.969064586       -0.000050696
    -0.000004890        0.000053560        0.999999999

Isotropic polarizability :  12.86035
```

如预期，极化率张量是各向同性的。

偶极–四极极化率张量以 18 个不同分量的列表输出，第一指标遍历 x、y、z，第二指标遍历 xx、yy、zz、xy、xz、yz。这称为张量的“纯笛卡尔”形式。文献中也可能采用其他约定，其数值与 ORCA 的结果相差一个常数因子。

```orca
---------------------------------------------------
STATIC POLARIZABILITY TENSOR (Dipole/Quadrupole)
---------------------------------------------------

Method             : SCF
Type of density    : Electron Density
Type of derivative : Electric Field (Direction=X)
Multiplicity       :   1
Irrep              :   0
Relativity type    :
Basis              : AO

The raw cartesian tensor (atomic units):
  X- X X :     11.577165985
  X- Y Y :     -5.795339382
  X- Z Z :     -5.797320742
  X- X Y :      0.001285565
  X- X Z :      0.000000155
  X- Y Z :     -0.000000077
  Y- X X :      0.001386387
  Y- Y Y :      8.200445841
  Y- Z Z :     -8.198375727
  Y- X Y :     -5.794687548
  Y- X Z :      0.000000228
  Y- Y Z :     -0.000000121
  Z- X X :     -0.000000151
  Z- Y Y :      0.000000627
  Z- Z Z :     -0.000000812
  Z- X Y :     -0.000000312
  Z- X Z :     -5.798359323
  Z- Y Z :     -8.205110537
```

随后输出张量的“无迹”形式，文献中通常用 $A_{x,xx}, A_{x,xy}$ 等符号表示其分量{cite}`McLean1967JCP,Pedersen2011JCC,Yan2020CTP`。报告偶极–四极极化率张量时，首选无迹形式。部分文献采用与此处相反的符号约定，但总体而言，无迹极化率张量的约定比纯笛卡尔极化率张量的约定更统一。

```orca
-------------------------------------------------------------
STATIC TRACELESS POLARIZABILITY TENSOR (Dipole/Quadrupole)
-------------------------------------------------------------

Method             : SCF
Type of density    : Electron Density
Type of derivative : Electric Field (Direction=X)
Multiplicity       :   1
Irrep              :   0
Relativity type    :
Basis              : AO

The raw cartesian tensor (atomic units):
  X- X X :     17.373496046
  X- Y Y :     -8.685262003
  X- Z Z :     -8.688234043
  X- X Y :      0.001928347
  X- X Z :      0.000000232
  X- Y Z :     -0.000000116
  Y- X X :      0.000351329
  Y- Y Y :     12.298940512
  Y- Z Z :    -12.299291841
  Y- X Y :     -8.692031322
  Y- X Z :      0.000000342
  Y- Y Z :     -0.000000181
  Z- X X :     -0.000000058
  Z- Y Y :      0.000001109
  Z- Z Z :     -0.000001050
  Z- X Y :     -0.000000468
  Z- X Z :     -8.697538984
  Z- Y Z :    -12.307665806
```

四极–四极极化率张量也同时以纯笛卡尔形式和无迹形式输出。报告结果时同样首选无迹形式（其分量通常记作 $C_{xx,xx}, C_{xx,xy}$ 等{cite}`McLean1967JCP,Pedersen2011JCC,Yan2020CTP`）。

```orca
---------------------------------------------------
STATIC POLARIZABILITY TENSOR (Quadrupole/Quadrupole)
---------------------------------------------------

The order in each direction is XX, YY, ZZ, XY, XZ, YZ

Method             : SCF
Type of density    : Electron Density
Type of derivative : Quadrupolar Field (Direction=X)
Multiplicity       :   1
Irrep              :   0
Relativity type    :
Basis              : AO

The raw cartesian tensor (atomic units):
      60.656194448         8.024072323         8.017351959        -0.002591466         0.000000801        -0.000000184
       8.024072323        55.906127614        12.837825709        -6.821368242        -0.000000954        -0.000000529
       8.017351959        12.837825709        55.938851507         6.815300773         0.000000232         0.000000422
      -0.002591466        -6.821368242         6.815300773        16.716647772         0.000000169        -0.000000030
       0.000000801        -0.000000954         0.000000232         0.000000169        16.715850196         6.818791255
      -0.000000184        -0.000000529         0.000000422        -0.000000030         6.818791255        21.534628724
diagonalized tensor:
      11.893291534        13.566719080        26.357187387        46.234564137        52.663246003        76.753292120

Orientation:
      -0.000000018        -0.000019986        -0.000000013        -0.001433194         0.817436692         0.576016666
       0.000000006         0.219691224         0.000000038         0.673107563        -0.405967809         0.577799371
       0.000000008        -0.219450737        -0.000000021        -0.671194117        -0.408640606         0.578232381
      -0.000000035         0.950566746        -0.000000034        -0.310519906        -0.000497156        -0.000034103
       0.816443231         0.000000038         0.577425709        -0.000000037         0.000000027         0.000000000
      -0.577425709        -0.000000003         0.816443231        -0.000000036         0.000000002        -0.000000003

Isotropic polarizability :  37.91138



-------------------------------------------------------------
STATIC TRACELESS POLARIZABILITY TENSOR (Quadrupole/Quadrupole)
-------------------------------------------------------------

The order in each direction is XX, YY, ZZ, XY, XZ, YZ

Method             : SCF
Type of density    : Electron Density
Type of derivative : Quadrupolar Field (Direction=X)
Multiplicity       :   1
Irrep              :   0
Relativity type    :
Basis              : AO

The raw cartesian tensor (atomic units):
      26.331642600       -13.160050722       -13.171591878         0.000221134         0.000000581        -0.000000065
     -13.160050722        22.733889017        -9.573838294        -5.113861448        -0.000000735        -0.000000324
     -13.171591878        -9.573838294        22.745430172         5.113640314         0.000000154         0.000000389
       0.000221134        -5.113861448         5.113640314        12.537485829         0.000000127        -0.000000022
       0.000000581        -0.000000735         0.000000154         0.000000127        12.536887647         5.114093442
      -0.000000065        -0.000000324         0.000000389        -0.000000022         5.114093442        16.150971543
```

:::{note}
-   **与四极矩本身一样，偶极–四极和四极–四极极化率均依赖于 `%elprop` 模块的规范原点。要更改该原点，可使用 `Origin` 关键词，在 `%elprop` 中设置，见 {ref}`sec:spectroscopyproperties.elprop` 节。**
:::

对于不支持解析极化率的方法，可用数值法计算偶极–偶极和四极–四极极化率。可以分别对偶极矩和四极矩关于相应的有限偶极电场和四极电场作一阶有限差分，也可以对总能量关于相应电场作二阶有限差分。后一种计算可用 Compound 脚本完成（见 {ref}`sec:workflowsautomatization.compound`、{ref}`sec:workflowsautomatization.compound_examples`）。

在 MP2 水平上，目前可采用 RI（{ref}`sec:modelchemistries.mp2.rimp2.response`）或 DLPNO（{ref}`sec:modelchemistries.mp2.dlpnoresp`）近似，也可采用全电子正则 MP2 解析计算极化率。对于冻结芯轨道的正则 MP2，则必须对偶极矩进行数值微分才能得到极化率张量。在这类计算中，通常需要采用严格的 SCF 收敛标准，以免二阶导数中出现过大的数值噪声。数值微分时还应试用不同的电场增量。

例如，以下 Compound 作业可在 MP2 水平计算半数值极化率，替代现已弃用的 `Polar 2` 用法：

```{literalinclude} ../../orca_working_input/ORCA_Test_0798.inp
:language: orca
```

文件 `semiNumericalPolarizability.cmp` 的内容如下：

```orca
# ---------------------------------------------------------------------
# Authors: Dimitrios G. Liakos and Frank Neese
# Date   : March-May of 2024
#
# This is a compound script that calculates the 
#  raw porarizability tensor semi-numerically 
#  using the dipole moments.
#
# The idea is the following:
#
# 1. Calculate dipole moment  in the field free case 
# 
# 2. Loop over directions I=X,Y,Z
#    - put a small E-field in direction I+Delta
#    - Solve equations to get the dipole moment D+
#    - put s small E-field in direction I-Delta
#    - Solve equations to get the dipole moment D-
#    - Polarizability alpha(I,J). (D+(I)-D-(I))/(2Delta)	
#    - Diagonalize to get eigenValues, eigenVectors, a_iso
#
# 3. Print polarisability
#
# NOTE: We use the last dipole_moment found in the file. If a specific
#       one is needed the 'myProperty' option should be accordingly
#       adjusted and remove the 'property_Base = true' option.
#
# NOTE: This is not the most general version. It is adjusted for testsuite
#       with 'method' and 'mp2' blocks.
# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
# ----------------------    Variables    ------------------------------
#
# --- Variables to be adjusted (e.g. using 'with' ---------------------
Variable molecule    = "h2o.xyz";        # xyz file with coordinates
Variable charge      = 0;
Variable mult        = 1;
Variable method      = "HF";
Variable basis       = " " ;
Variable restOfInput = "NoFrozenCore VeryTightSCF";
Variable E_Field     = 0.0001;           # Size of Electric field
Variable myProperty  = "Dipole_Moment_Total";
Variable removeFiles = true;             # Remove files in the end of the calculation
# ---------------------------------------------------------------------
# -------------- Rest of the variables --------------------------------
Variable D_Free, D_Minus, D_Plus, a[3][3];    #dipole moment and polarizability
Variable aEigenValues[3], aEigenVectors[3][3], a_iso;
Variable FFieldStringPlus, FFieldStringMinus;
Variable res = -1;

# ----------------------------------------------------------------------
# Field Free 
# ----------------------------------------------------------------------
New_Step
  !&{method} &{basis} &{restOfInput}
  %Method
    z_tol 1e-8
  End
  %MP2
    Density Relaxed
  End
  #*xyzFile &{charge} &{mult} &{molecule}
Step_End
res = D_Free.readProperty(propertyName=myProperty, property_Base=true);

# ------------------------------------------------------------------
# Loop over the x, y, z directions and create the appropriate string
# ------------------------------------------------------------------
for direction from 0 to 2 Do
  #Create the appropriate direction oriented field string
  if (direction = 0) then          #( X direction)
    write2String(FFieldStringPlus,  " %lf, 0.0, 0.0", E_Field);
    write2String(FFieldStringMinus, "-%lf, 0.0, 0.0", E_Field);
  else if (direction = 1) then     #( Y direction)
    write2String(FFieldStringPlus,  " 0.0,  %lf, 0.0", E_Field); 
    write2String(FFieldStringMinus, " 0.0, -%lf, 0.0", E_Field);
  else                             #( Z direction)
    write2String(FFieldStringPlus,  " 0.0,  0.0,  %lf", E_Field);
    write2String(FFieldStringMinus, " 0.0,  0.0, -%lf", E_Field);
  EndIf
  # ----------------------------------------
  # Perform the calculations. 
  # First the plus (+) one  
  # ----------------------------------------
  ReadMOs(1);
  New_Step
    !&{method} &{basis} &{restOfInput}
    %SCF
      EField = &{FFieldStringPlus}
    End
    %Method
      z_tol 1e-8
    End
    %MP2
      Density Relaxed
    End
  Step_End
  res = D_Plus.readProperty(propertyName=myProperty, property_Base=true);
  
  # ----------------------------------------
  # And the minus (-) one
  # ----------------------------------------
  ReadMOs(1);
  New_Step
    !&{method} &{basis} &{restOfInput}
    %SCF
      EField = &{FFieldStringMinus}
    End
    %Method
      z_tol 1e-8
    End
    %MP2
      Density Relaxed
    End
  Step_End
  res = D_Minus.readProperty(propertyName=myProperty, property_Base=true);

  # ------------------------------------------
  # Construct and store SCF polarizability
  # ------------------------------------------
  a[direction][0] = (D_Plus[0]-D_Minus[0])/(2*E_Field);
  a[direction][1] = (D_Plus[1]-D_Minus[1])/(2*E_Field);
  a[direction][2] = (D_Plus[2]-D_Minus[2])/(2*E_Field);

EndFor
# -----------------------------------------
# Diagonalize
# -----------------------------------------
a.Diagonalize(aEigenValues, aEigenVectors);

# -----------------------------------------
# Do some printing
# -----------------------------------------
print( "\n\n");
print( " -------------------------------------------------------\n");
print( "                   COMPOUND                             \n");
print( " Semi analytical calculation of polarizability\n");
print( " -------------------------------------------------------\n");
print( " Method:  %s\n", method);
print( " Basis :  %s\n", basis);
print( " The electric field perturbation used was:    %.5lf a.u.\n", E_Field);
print( " \n\n");

print( " -------------------------------------------------------\n");
print( " Raw electric semi-analytical polarizability tensor\n");
print( " -------------------------------------------------------\n");
For i from 0 to 2 Do
  print("%13.8lf  %13.8lf  %13.8lf\n", a[i][0], a[i][1], a[i][2]);
EndFor
print( " -------------------------------------------------------\n");
print("\n");

print( " -------------------------------------------------------\n");
print( " Raw electric semi-analytical polarizability Eigenvalues\n");
print( " -------------------------------------------------------\n");
print("%13.8lf  %13.8lf  %13.8lf\n", aEigenValues[0], aEigenValues[1], aEigenValues[2]);
print( " -------------------------------------------------------\n");
print("\n");

print( " -------------------------------------------------------\n");
print( " Raw electric semi-analytical polarizability Eigenvectors\n");
print( " -------------------------------------------------------\n");
For i from 0 to 2 Do
  print("%13.8lf  %13.8lf  %13.8lf\n", aEigenVectors[i][0], aEigenVectors[i][1], aEigenVectors[i][2]);
EndFor

print( "\n a isotropic value : %.5lf\n", (aEigenValues[0]+aEigenValues[1]+aEigenValues[2])/3.0);
# 
#
# ---------------------------------------------------
#  Maybe remove unneccesary files
# ---------------------------------------------------
if (removeFiles) then
  sys_cmd("rm *_Compound_* *.bas* ");
EndIf

End
```
有关 Compound 作业的一般性说明，详见 {ref}`sec:workflowsautomatization.compound`。

对于连弛豫密度也无法得到的其他电子相关方法，只能采用全数值方法（使用 compound 脚本），并且需要极其严格的收敛条件。

极化率计算对基组的要求较高。Sadlej 基组很适合计算这一性质（见 {ref}`sec:essentialelements.basisset.builtin`）。对于电性质，ORCA 还支持有限电场计算，详见 {ref}`sec:essentialelements.finEfield` 节。

静态超极化率张量通过解析计算能量对三个偶极微扰的三阶导数求得。目前 SCF 方法（HF、DFT）支持此项计算。输入示例如下：

```orcainput
! RHF def2-SVP TightSCF

%elprop
  hyperpol 1
end

*xyz 0 1
  C       0.000000     -0.000000     -0.528012
  O      -0.000000      0.000000      0.650528
  H      -0.000000      0.931690     -1.116318
  H      -0.000000     -0.931690     -1.116318
*
```

超极化率在输出中列示如下：
```orca
---------------------------------------------------
         STATIC HYPERPOLARIZABILITY TENSOR
---------------------------------------------------

Method             : SCF
Type of density    : Electron Density
Type of derivative : Electric Field (Direction=X)
Multiplicity       :   1
Irrep              :   0
Basis              : AO

  The raw Cartesian tensor (atomic units):

     ( x x x ):          -0.000000
     ( x x y ):          -0.000000
     ( x x z ):           7.076938
     ( x y x ):          -0.000000
     ( x y y ):          -0.000000
     ( x y z ):          -0.000000
     ( x z x ):           7.076938
     ( x z y ):          -0.000000
     ( x z z ):          -0.000000
     ( y x x ):          -0.000000
     ( y x y ):          -0.000000
     ( y x z ):          -0.000000
     ( y y x ):          -0.000000
     ( y y y ):           0.000000
     ( y y z ):          49.371503
     ( y z x ):          -0.000000
     ( y z y ):          49.371503
     ( y z z ):           0.000000
     ( z x x ):           7.076938
     ( z x y ):          -0.000000
     ( z x z ):          -0.000000
     ( z y x ):          -0.000000
     ( z y y ):          49.371503
     ( z y z ):           0.000000
     ( z z x ):          -0.000000
     ( z z y ):           0.000000
     ( z z z ):          44.368713
```

(sec:spectroscopyproperties.atomicelectric)=
## 原子偶极矩与极化率 
```{index} 原子偶极矩与极化率 
```

ORCA 可将电学性质分解为各原子的贡献。其基本思路是将实空间划分为各原子的区域。对于原子 A，其区域由以下光滑权重函数定义：

$$f_{A}\left( \mathbf{r} \right) = \frac{\varrho_{A}^{(0)}(\mathbf{r})}{\sum_{B}^{}{\varrho_{B}^{(0)}(\mathbf{r})}}$$

$\varrho_{A}^{(0)}(r)$ 是中性原子的球对称密度，以一组规模足够大的高斯 s 函数展开，程序中已预先制表。

利用这些划分函数，可将原子多极矩定义为：

$$Q_{l}^{m}(A) = \sum_{\mu\nu}P_{\mu\nu}\int{\mu(\mathbf{r}){\widehat{q}}_{l}^{m}\nu(\mathbf{r})f_{A}\left( \mathbf{r} \right)d\mathbf{r}}$$

其中，**P** 为密度矩阵，${\hat{q}}_{l}^{m}$ 为 l 阶多极矩的 m 分量算符。例如，偶极矩对应 l=1，m=0,+1,-1；四极矩对应 l=2，m=2,1,0,-1,-2，依此类推。对划分后的空间采用数值积分。数值积分精确时，这一构造保证各原子矩之和等于总多极矩。实际数值积分会引入小误差，因此按下式累加得到的矩

$$Q_{l}^{m} = \sum_{A}^{}{Q_{l}^{m}(A)}$$

所得结果与程序同时通过解析积分计算并输出的电多极矩略有偏差。

同一策略也适用于响应性质。例如，极化率可按下式分解为原子贡献：

$$\alpha_{KL}(A) = - \sum_{\mu\nu}\frac{\partial P_{\mu\nu}}{\partial F_{K}}\int{\mu(\mathbf{r})\mathbf{r}_{L}\nu(\mathbf{r})f_{A}\left( \mathbf{r} \right)d\mathbf{r}}$$

其中，**F** 为外电场，密度矩阵对该场的导数即为相应的响应密度。

可使用以下输入启用此项计算：

```orca
%elprop
Polar true
PolarAtom true
Dipole true
DipoleAtom true
Quadrupole true
QuadrupoleAtom true
end
```

:::{note}
-   目前可在 SCF 水平上计算的原子电性质包括偶极矩、四极矩和极化率。
-   带电分子的偶极矩依赖于规范原点。在此处的分解方案中，原子偶极矩以全局原点为参考，带电原子的偶极矩也依赖于规范原点。因此，解释这些局域偶极矩时应谨慎。
:::

PAPER:
-   Grigorash, D.; Müller, S.; Heid, E.; Neese, F.; Liakos, D.; Riplinger, C.; Garcia-Rates, M.; Paricaud, P. Erling H.S.; Smirnova, I.; Yan, W. 将分子间色散作用纳入 openCOSMO-RS 模型的综合方法。第 2 部分：原子极化率。2025 年，已投稿。 

(sec:spectroscopyproperties.properties.elprop.dynamic)=
## 动态电学性质
```{index} 动态电学性质
```

在 SCF 水平上，可使用纯实频率或纯虚频率计算动态（频率依赖的）偶极极化率。
```orca
%elprop
 polar 1
 freq_r 0.08  # purely real frequencies
 #freq_i 0.08 # purely imaginary frequencies 
end
```
上例计算了单个实频率 0.08 a.u. 对应的动态偶极极化率张量。对每个频率，都必须针对微扰算符的每个分量（电偶极算符的 3 个笛卡尔分量）求解线性响应方程。虚频极化率与实频极化率的计算成本相同。对虚频极化率作简单的围道积分即可计算色散系数。

:::{warning} 
ORCA 尚不支持通过解析微分计算动态（频率依赖的）偶极一阶超极化率。
:::

:::{note} 
对于动态（频率依赖的）极化率和超极化率，数值微分更为复杂{cite}`Goncharov2012JCP`。目前尚无基于 Compound 脚本的相应工作流程。
:::

(sec:spectroscopyproperties.properties.elprop.keywords)=
## Elprop 关键词 
```{index} 电性质关键词
```

可在 `%elprop` 输入块中指定计算一阶电性质（电偶极矩和电四极矩）及二阶电性质（极化率）。二阶电性质可通过求解 CP-SCF（见 {ref}`sec:essentialelements.cpscf`）或 CP-CASSCF（见 {ref}`sec:spectroscopyproperties.casscfresp`）方程计算。具体设置如下：

```orca
%elprop
  Dipole     true
  Quadrupole true
  Polar      true
  PolarVelocity true # polarizability w.r.t. velocity perturbations
  PolarDipQuad  true # dipole-quadrupole polarizability
  PolarQuadQuad true # quadrupole-quadrupole polarizability
  Hyperpol      true # the dip/dip/dip hyperpolarizability
  freq_r 0.00   # purely real frequency (default: static calculation)
  freq_i 0.00   # purely imaginary frequency (default: static calculation)
  Solver  CG    # CG(conjugate gradient)
                # other options: DIIS or POPLE(default)
  MaxDIIS  5    # max. dimension of DIIS method
  Shift   0.2   # level shift used in DIIS solver
  Tol     1e-3  # Convergence of the CP-SCF equations
                # (norm of the residual)
  MaxIter 64    # max. number of iterations in CPSCF
  PrintLevel 2
  Origin  CenterOfElCharge  # center of electronic charge
          CenterOfNucCharge # center of nuclear charge
          CenterOfSpinDens	# center of spin density
          CenterOfMass      # center of mass (default)
          N                 # position of atom N (starting at 0)
          X,Y,Z             # explicit position of the origin
                            # in coordinate input units (Angstrom by default)
  end
```

解析计算极化率时，耦合微扰 SCF 法效率最高、精度最好。对总能量求数值二阶导数最耗时，精度也最低。数值微分要求（a）采用严格甚至极严格的 SCF 收敛标准，（b）仔细选择电场增量。电场增量过大会导致截断误差过大，使结果不可靠。增量过小则会使有限差分的数值误差大到无法接受，甚至使整个计算失去意义。
