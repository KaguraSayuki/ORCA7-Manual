(sec:spectroscopyproperties.elprop)=
```{index} 电学性质, 电多极矩, 极化率
```
# 电学性质

通过 `%elprop` 输入块可请求计算电偶极矩、电四极矩和电极化率。所用响应方程取决于电子结构方法：HF 和 DFT 使用 CP-SCF 方程（{ref}`sec:essentials.cpscf`），CASSCF 使用 CP-CASSCF 方程（{ref}`sec:spectroscopyproperties.casscfresp`），AUTOCI 方法则使用耦合簇响应方程（{ref}`sec:modelchemistries.autoci.autociresp`）。

:::{note}
对于给定的电子结构方法，解析响应可避免数值微分中的有限场步长误差。计算数值导数时，电子结构方程必须严格收敛，场强增量也须选取适当。增量过大会增大截断误差，过小则会放大数值噪声。
:::

以下各节详述相应计算。


(sec:spectroscopyproperties.elprop.momentsandpolarizabilities)=
```{index} 电多极矩, 极化率
```
## 电多极矩与极化率

尽管电学性质并非 ORCA 开发的重点，程序仍可计算若干基本电学性质。通过 `%elprop` 块即可指定：

```orca
! B3LYP def2-SVP TightSCF

%elprop
  Dipole         true # dipole moment
  Quadrupole     true # quadrupole moment

  Polar          true # dipole-dipole polarizability
                 1    # equivalent to true (for backward compatibility)
                      # Note: the flags "Polar 2" and "Polar 3" for
                      # seminumeric and fully numeric polarizabilities are
                      # not supported anymore! For numerical polarizability
                      # calculations please use the respective compound scripts

  Hyperpol       true # the dip/dip/dip hyperpolarizability

  PolarVelocity  true # polarizability w.r.t. velocity perturbations
  PolarDipQuad   true # dipole-quadrupole polarizability
  PolarQuadQuad  true # quadrupole-quadrupole polarizability
end

* Int 0 1
   C  0  0  0  0       0         0
   H  1  0  0  1.09  109.4712    0
   H  1  2  0  1.09  109.4712    0
   H  1  2  3  1.09  109.4712  120
   H  1  2  3  1.09  109.4712  240
*
```

偶极–偶极、偶极–四极和四极–四极极化率均可解析计算。HF 和 DFT 求解耦合微扰 SCF 方程（{ref}`sec:essentials.cpscf`），CASSCF 则求解 CP-CASSCF 方程（{ref}`sec:spectroscopyproperties.casscfresp`）。基于 RHF 或 UHF 参考态的 AUTOCI CC2、CCSD、CCSD(T) 和 CC3 方法（见 {ref}`sec:spectroscopyproperties.elprop.autoci`），以及 RI-MP2、DLPNO-MP2 和双杂化 DFT 方法，也支持解析静态极化率。对于正则 MP2，可使用 AUTOCI 作解析计算，也可对用弛豫密度计算的解析偶极矩求导；冻结芯层时须遵守下述限制。对于不支持解析响应的方法，须采用数值微分。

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

随后输出张量的“无迹”形式，文献中通常记为 $A_{x,xx}, A_{x,xy}$ 等 {cite}`McLean1967JCP,Pedersen2011JCC,Yan2020CTP`。报告偶极–四极极化率张量时，推荐使用这一形式。部分文献采用与此处相反的符号约定，但总体而言，无迹极化率张量的约定比纯笛卡尔形式更统一。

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

四极–四极极化率张量同样以纯笛卡尔和无迹两种形式输出。报告结果时也推荐使用无迹形式（通常记为 $C_{xx,xx}, C_{xx,xy}$ 等 {cite}`McLean1967JCP,Pedersen2011JCC,Yan2020CTP`）。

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
-   **与四极矩本身一样，偶极–四极及四极–四极极化率取决于 `%elprop` 模块的规范原点。可在 `%elprop` 中通过 `Origin` 关键词更改规范原点，见 {ref}`sec:spectroscopyproperties.elprop`。**
:::

(sec:spectroscopyproperties.elprop.autoci)=
(sec:spectroscopyproperties.elprop.ritrafo)=
### 电响应计算中的 RI 变换积分

计算 HF 和 DFT 极化率时，求解 CP-SCF 响应方程可采用积分直接法、常规 RI 或经 RI 变换的 MO 中间量。具体而言，`RITrafo(CPSCF)`（同义关键词为 `RI4IndexMO(CPSCF)`）选择经 RI 近似的四指标 MO 积分，可在多个微扰或多次响应迭代中重复使用，对中等规模体系尤其高效。另一选项 `RI3IndexMO` 保留经度量正交化的三指标 MO 积分，不构造四指标块，可通过增加缩并运算来减少存储需求。不带任务限定符的 `RI3IndexMO` 标志也适用于其他响应任务。

例如：

```orcainput
! PBE0 RIJK def2-TZVP def2/JK TightSCF RITrafo(CPSCF)
%elprop
  Polar true
end
* xyz 0 1
O  0.000000  0.000000  0.000000
H  0.000000  0.757000  0.586000
H  0.000000 -0.757000  0.586000
*
```

:::{note}
对于任务专用选项 `RI3IndexMO(CPSCF)`，已知有一处响应计算的输入解析行为不一致。如果可以接受更广的适用范围，可改用不带限定符的 `RI3IndexMO` 设置。四指标的任务专用选项不受影响。详见 {ref}`sec:essentials.cpscf.ritrafo` 和 {ref}`sec:essentials.ri.ritrafo`。
:::

### 耦合簇方法的电多极矩和静态极化率

AUTOCI 可在 RHF 或 UHF 参考态下，以 CC2、CCSD、CCSD(T)、CC3 和 CCSDT 水平计算偶极矩与四极矩。CC2、CCSD、CCSD(T) 和 CC3 支持长度规范及速度规范下的静态偶极极化率，也支持静态偶极–四极和四极–四极极化率。各方法支持的性质汇总于 {ref}`sec:modelchemistries.autoci.autociresp`。

在固定核构型、施加静电场 $\mathbf{F}$ 的条件下，长度规范的偶极极化率为

$$
\alpha_{ij}=-\left.\frac{\mathrm{d}^2E}
{\mathrm{d}F_i\,\mathrm{d}F_j}\right|_{\mathbf{F}=0}.
$$ (eq:elprop.autoci.alpha)

以下输入要求进行轨道弛豫的 CCSD 计算，求取电多极矩及长度规范下的多极极化率：

```orcainput
! AUTOCI-CCSD RHF aug-cc-pVDZ TightSCF

%autoci
  Density Relaxed
end
%elprop
  Dipole true
  Quadrupole true
  Polar true
  PolarDipQuad true
  PolarQuadQuad true
end

* xyz 0 1
  O  0.000000  0.000000  0.000000
  H  0.000000  0.757000  0.587000
  H  0.000000 -0.757000  0.587000
*
```

在 `%elprop` 块中设置 `PolarVelocity true` 可请求静态速度规范偶极极化率。`Density Unrelaxed` 选择轨道未弛豫的计算，`Density Relaxed` 则计入 HF 轨道的响应。由于 {ref}`sec:spectroscopyproperties.nmr.j.autoci` 中所述的已知程序错误，目前已停用 CC2/CC3 的未弛豫形式。这里的轨道弛豫并不以 CC 能量为目标优化轨道。CC 响应求解器由 `%autoci RespSolver` 选择，独立于 `%elprop` 中用于 CPSCF 的 `Solver` 选项。这些新增功能适用于静态极化率，下文所述的动态极化率、超极化率及原子分解功能并未因此扩展。

### 数值极化率

对于不支持解析极化率的方法，可通过数值微分计算偶极–偶极和四极–四极极化率。一种做法是对有限偶极或四极电场下的相应偶极矩或四极矩作一阶有限差分；另一种是对总能量关于相应电场作二阶有限差分。后者可用 compound 脚本实现（见 {ref}`sec:workflowsautomation.compound`、{ref}`sec:workflowsautomation.compound_examples`）。

在 MP2 水平，可采用 RI（{ref}`sec:modelchemistries.mp2.rimp2.response`）或 DLPNO（{ref}`sec:modelchemistries.mp2.dlpnoresp`）近似解析计算极化率，全电子正则 MP2 也支持解析计算。但在冻结芯层的正则 MP2 中，须对偶极矩作数值微分才能得到极化率张量。此类计算需要严格收敛 SCF，以免二阶导数中数值噪声过大。还应测试数值微分所用的有限场增量。

例如，以下 Compound 作业可在 MP2 水平计算半数值极化率，替代现已弃用的 `Polar 2` 用法：

```orcainput
*XYZ 0 1
  O   0.00000000000000      0.05591162058341      0.05591162058342
  H   0.00000000000000     -0.06629333722358      1.01038171664016
  H   0.00000000000000      1.01038171664017     -0.06629333722358
*

%Compound "semiNumericalPolarizability.cmp"
  with
    method      = "MP2";
    basis       = "aug-cc-pVDZ cc-pVDZ/C";
    restOfInput = "VeryTightSCF PModel NoFrozenCore";
  end
```

文件 `semiNumericalPolarizability.cmp` 的内容如下：

```orca
# ---------------------------------------------------------------------
# Authors: Dimitrios G. Liakos and Frank Neese
# Date   : March-May of 2024
#
# This is a compound script that calculates the
#  raw polarizability tensor semi-numerically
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
# 3. Print polarizability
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
#  Maybe remove unnecessary files
# ---------------------------------------------------
if (removeFiles) then
  sys_cmd("rm *_Compound_* *.bas* ");
EndIf

End
```

关于 Compound 作业的一般说明，见 {ref}`sec:workflowsautomation.compound`。

对于连弛豫密度也无法得到的其他电子相关方法，只能采用全数值方法（使用 compound 脚本），并且需要极其严格的收敛条件。

极化率计算对基组的要求较高。Sadlej 基组很适合这一性质（见 {ref}`sec:essentials.basisset.builtin`）。ORCA 也可进行有限电场计算，这对研究电学性质很有用。详见 {ref}`sec:essentials.finEfield`。

静态超极化率张量通过解析计算能量对三个偶极微扰的三阶导数求得。目前 SCF 方法（HF、DFT）支持此项计算。输入示例如下：

```orcainput
! RHF def2-SVP TightSCF

%elprop
  Hyperpol 1
end

*XYZ 0 1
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

(sec:spectroscopyproperties.elprop.atomic)=
```{index} 原子偶极矩与极化率
```
## 原子偶极矩与极化率

ORCA 可将电学性质分解为各原子的贡献。其基本思路是将实空间划分为各原子的区域。对于原子 A，其区域由以下光滑权重函数定义：

$$ 
f_{A}\left( \mathbf{r} \right) = \frac{\varrho_{A}^{(0)}(\mathbf{r})}{\sum_{B}^{}{\varrho_{B}^{(0)}(\mathbf{r})}}
$$ (eqn:spectroscopyproperties.elprop.atomic.partition)

$\varrho_{A}^{(0)}(r)$ 是中性原子的球对称密度，以一组规模足够大的高斯 s 函数展开，程序中已预先制表。

利用这些划分函数，可将原子多极矩定义为：

$$ 
Q_{l}^{m}(A) = \sum_{\mu\nu}P_{\mu\nu}\int{\mu(\mathbf{r}){\widehat{q}}_{l}^{m}\nu(\mathbf{r})f_{A}\left( \mathbf{r} \right)d\mathbf{r}}
$$ (eqn:spectroscopyproperties.elprop.atomic.multipole)

其中，**P** 为密度矩阵，${\hat{q}}_{l}^{m}$ 为 l 阶多极矩的 m 分量算符。例如，偶极矩对应 l=1，m=0,+1,-1；四极矩对应 l=2，m=2,1,0,-1,-2，依此类推。对划分后的空间采用数值积分。数值积分精确时，这一构造保证各原子矩之和等于总多极矩。实际数值积分会引入小误差，因此按下式累加得到的矩

$$ 
Q_{l}^{m} = \sum_{A}^{}{Q_{l}^{m}(A)}
$$ (eqn:spectroscopyproperties.elprop.atomic.accumulated)

与解析积分得到的矩存在微小偏差；程序也会计算并输出解析积分结果。

同一策略也适用于响应性质。例如，极化率可按下式分解为原子贡献：

$$ 
\alpha_{KL}(A) = - \sum_{\mu\nu}\frac{\partial P_{\mu\nu}}{\partial F_{K}}\int{\mu(\mathbf{r})\mathbf{r}_{L}\nu(\mathbf{r})f_{A}\left( \mathbf{r} \right)d\mathbf{r}}
$$ (eqn:spectroscopyproperties.elprop.atomic.polarizability)

其中，**F** 为外电场，密度矩阵对该场的导数即为相应的响应密度。

可使用以下输入启用此项计算：

```orca
%elprop
  Polar          true
  PolarAtom      true
  Dipole         true
  DipoleAtom     true
  Quadrupole     true
  QuadrupoleAtom true
end
```

:::{note}
- 目前在 SCF 水平可计算的原子电学性质包括偶极矩、四极矩及极化率。
- 带电分子的偶极矩依赖于规范原点。在此处的分解方案中，原子偶极矩以全局原点为参考，带电原子的偶极矩也依赖于规范原点。因此，解释这些局域偶极矩时应谨慎。
:::

**相关文献：**

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

grigorash2026atomicpolarizabilities
```

(sec:spectroscopyproperties.elprop.dynamic)=
```{index} 动态电学性质
```
## 动态电学性质

在 SCF 水平，ORCA 可计算纯实频率或纯虚频率下的动态（频率依赖）极化率。支持以下电多极算符对：

- 偶极–偶极
- 偶极–四极
- 四极–四极

(sec:spectroscopyproperties.elprop.dynamic.input)=
### 输入

下例在单个实频率 0.08 a.u. 下计算动态偶极–偶极极化率张量（默认类型）：

```orca
%elprop
  Polar  1
  #PolarDipQuad true
  #PolarQuadQuad true
  Freq_r 0.08    # purely real frequencies
  #Freq_i 0.08   # purely imaginary frequencies
end
```

若要使用虚频率，将 `Freq_r` 替换为 `Freq_i`。

(sec:spectroscopyproperties.elprop.dynamic.cost)=
### 计算成本

对于每个频率，ORCA 都要为微扰算符的每个分量求解一组线性响应方程：电偶极有三组（每个笛卡尔分量一组），电四极有六组。因此，成本随所请求的频率数和算符分量数增长。

虚频率与实频率下计算极化率的成本相同。虚频率极化率尤其有用，因为通过简单的虚频围道积分即可得到色散系数。

(sec:spectroscopyproperties.elprop.dynamic.limit)=
### 局限性

:::{warning}
ORCA 尚不支持速度规范下的动态（频率依赖）偶极极化率。

ORCA 尚不支持通过解析微分计算动态（频率依赖）一阶超极化率。
:::

:::{note}
通过数值微分计算动态极化率和超极化率较为复杂 {cite}`Goncharov2012JCP`。目前尚无相应的 compound 脚本流程。
:::

(sec:spectroscopyproperties.elprop.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.22}\Y{0.48}
:::
(tab:spectroscopyproperties.elprop.keywords.block)=
:::{flat-table} 用于计算电学性质的 `%elprop` 块输入关键词
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `Dipole`
  - `true`
  - 计算电偶极矩

* - `DipoleAtom`
  - `true`
  - 将偶极矩分解为原子贡献

* - `Quadrupole`
  - `true`
  - 计算电四极矩

* - `QuadrupoleAtom`
  - `true`
  - 将四极矩分解为原子贡献

* - `Polar`
  - `true` 或 `1`
  - 计算偶极–偶极极化率

* - `PolarAtom`
  - `true`
  - 将偶极–偶极极化率分解为原子贡献

* - `PolarVelocity`
  - `true`
  - 计算对速度微扰的极化率；AUTOCI 支持的静态情形见 {ref}`sec:spectroscopyproperties.elprop.autoci`

* - `PolarDipQuad`
  - `true`
  - 计算偶极–四极极化率

* - `PolarQuadQuad`
  - `true`
  - 计算四极–四极极化率

* - `Hyperpol`
  - `true` 或 `1`
  - 计算静态一阶偶极–偶极–偶极超极化率

* - `Freq_r`
  - `0.00`
  - 指定计算动态极化率的纯实频率

* - `Freq_i`
  - `0.00`
  - 指定计算动态极化率的纯虚频率

* - `Solver`
  - `Pople`
  - 选择 Pople 线性响应求解器（默认）

* - 
  - `DIIS`
  - 选择 DIIS 线性响应求解器

* - 
  - `CG`
  - 选择 CG 线性响应求解器

* - `MaxDIIS`
  - `5`
  - DIIS 子空间的最大维数

* - `Shift`
  - `0.2`
  - DIIS 求解器使用的能级移位

* - `Tol`
  - `1e-3`
  - CP-SCF 方程的收敛阈值（残差范数）

* - `MaxIter`
  - `64`
  - CP-SCF 的最大迭代次数

* - `PrintLevel`
  - `2`
  - 控制 `%elprop` 的输出详细程度

* - `Origin`
  - `CenterOfMass`
  - 将规范原点设在质心（默认）

* - 
  - `CenterOfElCharge`
  - 对依赖原点的电学性质，将规范原点设在电荷中心

* - 
  - `CenterOfNucCharge`
  - 将规范原点设在核电荷中心

* - 
  - `CenterOfSpinDens`
  - 将规范原点设在自旋密度中心

* - 
  - `N`
  - 将规范原点设在原子 N 的位置（编号从 0 开始）
* - 
  - `X,Y,Z`
  - 将规范原点设在显式给定的位置，单位与坐标输入一致（默认为 Å）
:::