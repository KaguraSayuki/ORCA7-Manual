```{index} ASA
```

(sec:spectroscopyproperties.asa.bandshapes)=
# 使用 `ORCA_ASA` 计算吸收与荧光谱带的带形

**计算谱带带形时，也请考虑使用较新的 ORCA_ESD，其说明见 {ref}`sec:spectroscopyproperties.esd`。**

谱带带形的计算并不简单，但可按照 {ref}`sec:spectroscopyproperties.asa` 所述步骤用 ORCA 完成。从 2.80 版起，ORCA 提供 TD-DFT 解析梯度，使这类计算相当快捷；即使没有专门经验，也可用于较大的分子。

:::{Note}

-   HF 交换成分稍高的泛函通常给出更好的结果，也较少出现 GGA 泛函容易产生的“幽灵态”。

-   RI 或 RIJCOSX 近似可显著加快计算。

-   目前尚无 (D) 校正的解析梯度，因此也无法对双杂化泛函使用这类解析梯度。

:::

以 H$_{2}$CO 分子简要说明计算流程。首先计算 Hessian 矩阵（例如采用 BP86/SV(P)），然后运行一个作业，为 `orca_asa` 程序生成输入。以下例子计算能量最低的五个激发态：

```orcainput
! aug-cc-pVDZ BHandHLYP TightSCF NMGrad 

%tddft nroots 5 end

# this is ASA-specific input
%rr    states 1,2,3,4,5
       HessName "Test-ASA-H2CO-freq.hess"
       ASAInput True
       end 

*int 0 1
 C 0 0 0  0   0     0 
 O 1 0 0  1.2 0     0
 H 1 2 0  1.1 120   0
 H 1 2 3  1.1 120 180
*
```

此次 ORCA 计算生成的 `Test-ASA-H2CO.asa.inp` 文件是后续光谱生成程序的输入文件。它采用 ASCII 格式，形式与 ORCA 输入文件非常相似：

```orca
#
# ASA input
#
%sim     model IMDHO
         method Heller

         AbsRange     25000.0,  100000.0
         NAbsPoints   1024

         FlRange      25000.0,  100000.0
         NFlPoints    1024

         RRPRange     5000.0,  100000.0
         NRRPPoints   1024

         RRSRange        0.0,    4000.0
         NRRSPoints   4000

         # Excitation energies (cm**-1) for which rR spectra will
         # be calculated. Here we choose all allowed transitions
         # and the position of the 0-0 band
         RRSE 58960, 66884, 66602

         # full width half maximum of Raman bands in rR spectra
         # (cm**-1):
         RRS_FWHM 10.0

         AbsScaleMode Ext
         FlScaleMode  Rel
         # RamanOrder=1 means only fundamentals. For 2 combination
         # bands and first overtones are also considered, for 3
         # one has second overtones etc.
         RamanOrder   1

         # E0 means the adiabatic excitation energy
         # EV would mean the vertical one. sprints vertical
         # excitations in the TD-DFT output but for the input into
         # the ASA program the adiabatic excitation energies are
         # estimated. A rigorous calculation would of course in-
         # volve excited state geometry optimization
         EnInput E0

         CAR   0.800
         end

# These are the calculated electronic states and transition moments
# Note that this is in the Franck-Condon approximation and thus
# the transition moments have been calculated vertically
$el_states
5
   1 32200.79   100.00    0.00    -0.0000   0.0000  -0.0000
   2 58960.05   100.00    0.00     0.0000  -0.4219   0.0000
   3 66884.30   100.00    0.00    -0.0000   0.4405   0.0000
   4 66602.64   100.00    0.00    -0.5217  -0.0000   0.0000
   5 72245.42   100.00    0.00     0.0000   0.0000   0.0000

# These are the calculated vibrational frequencies for the totally
# symmetric modes. These are the only ones that contribute. They
# correspond to x, H-C-H bending, C=O stretching and C-H stretching
# respectively
$vib_freq_gs
3
    1     1462.948534
    2     1759.538581
    3     2812.815170

# These are the calculated dimensional displacements for all
# electronic states along all of the totally symmetric modes.
$sdnc
3 5
                   1          2          3          4          5
      1      -0.326244   0.241082  -0.132239   0.559635   0.292190
      2      -1.356209   0.529823   0.438703   0.416161   0.602301
      3      -0.183845   0.418242   0.267520   0.278880   0.231340
```

在此文件中将 `NAbsPoints` 和各光谱的范围设为所需值后，按下列方式调用 `orca_asa`：

```orca
orca_asa Test-ASA-H2CO.asa.inp
```

得到如下输出：

```orca
******************
                                    * O R C A  A S A *
                                    ******************

                    --- A program for analysis of electronic spectra ---


Reading file: Test-ASA-H2CO.asa.inp ... done


         **************************************************************
         *        GENERAL CHARACTERISTICS OF ELECTRONIC SPECTRA        *
         **************************************************************

--------------------------------------------------------------------------------
  State      E0           EV       fosc    Stokes shift  Effective Stokes shift
          (cm**-1)     (cm**-1)              (cm**-1)           (cm**-1)
--------------------------------------------------------------------------------
    1:     30457.24   32200.79   0.000000      0.00                0.00
    2:     58424.56   58960.05   0.031879      0.00                0.00
    3:     66601.54   66884.30   0.039422      0.00                0.00
    4:     66111.80   66602.64   0.055063      0.00                0.00
    5:     71788.55   72245.42   0.000000      0.00                0.00


------------------------------------------------------------------------------------------
                              BROADENING PARAMETETRS (cm**-1)
------------------------------------------------------------------------------------------
             Intrinsic                                    Effective
 State -------------------------  --------------------------------------------------------
                                               Sigma                         FWHM
        Gamma    Sigma    FWHM    --------------------------   ---------------------------
                                    0K       77K     298.15K      0K       77K     298.15K
-------------------------------------------------------------------------------------------
  1:   100.00     0.00   200.00     0.00      0.00      0.00    200.00    200.00    200.00
  2:   100.00     0.00   200.00     0.00      0.00      0.00    200.00    200.00    200.00
  3:   100.00     0.00   200.00     0.00      0.00      0.00    200.00    200.00    200.00
  4:   100.00     0.00   200.00     0.00      0.00      0.00    200.00    200.00    200.00
  5:   100.00     0.00   200.00     0.00      0.00      0.00    200.00    200.00    200.00


Calculating absorption spectrum   ...
The maximum number of grid points ... 5840
Time for absorption               ...       9.569 sec (=   0.159 min)
Writing file: Test-ASA-H2CO.asa.abs.dat ... done
Writing file: Test-ASA-H2CO.asa.abs.as.dat ... done

Generating vibrational states up to the  1-th(st) order  ...   done
Total number of vibrational states                       ...      3

Calculating rR profiles for all vibrational states up to the 1-th order
State 1 ...
The maximum number of grid points ... 6820
Resonance Raman profile is done
State 2 ...
The maximum number of grid points ... 6820
Resonance Raman profile is done
State 3 ...
The maximum number of grid points ... 6820
Resonance Raman profile is done
Writing file: Test-ASA-H2CO.asa.o1.dat... done
Writing file: Test-ASA-H2CO.asa.o1.info... done

Calculating rR spectra involving vibrational states up to the 1-th(st) order
State    1 ... done
State    2 ... done
State    3 ... done

Writing file: Test-ASA-H2CO.asa.o1.rrs.58960.dat      ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.58960.stk      ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.66884.dat      ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.66884.stk      ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.66602.dat      ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.66602.stk      ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.as.58960.dat   ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.as.58960.stk   ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.as.66884.dat   ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.as.66884.stk   ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.as.66602.dat   ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.as.66602.stk   ... done
Writing file: Test-ASA-H2CO.asa.o1.rrs.all.xyz.dat    ... done

TOTAL RUN TIME: 0 days 0 hours 1 minutes 17 seconds 850 msec
```

计算所得的振动分辨吸收光谱见 {numref}`fig:633`。

(fig:633)=
:::{figure} ../../images/633.*

H$_{2}$CO 分子的振动分辨吸收光谱计算结果
:::

最低能量峰对应的荧光光谱计算结果见 {numref}`fig:634`。该峰对应于 S2。尽管这种情形并不符合实际，但足以说明计算方法。

(fig:634)=
:::{figure} ../../images/634.*

H$_{2}$CO 分子最低能量峰对应的荧光光谱计算结果
:::

三个全对称振动模式的共振拉曼（rR）激发轮廓计算结果见 {numref}`fig:635`。

(fig:635)=
:::{figure} ../../images/635.*

H$_{2}$CO 分子三个全对称振动模式的共振拉曼激发轮廓计算结果
:::

正如预期，在主峰对应的激发能附近，增强最显著的是 C$=$O 伸缩振动。能量较高的激发尤其能增强 C-H 振动。在各垂直激发能处计算的 rR 光谱见 {numref}`fig:636`。

(fig:636)=
:::{figure} ../../images/636.*

H$_{2}$CO 分子在各垂直激发能处的共振拉曼光谱计算结果
:::

在这个简单示例中，C$=$O 伸缩振动占主导，各激发波长下的光谱也很相似。然而，不同电子激发态的性质通常各异，因而可能给出截然不同的 rR 光谱。因此，rR 光谱可作为识别所研究电子激发的有力指纹。即使吸收带的振动结构无法分辨，这一点仍然成立，而大分子通常正是这种情况。

`orca_asa` 程序的功能远不止本节所述，完整说明见 {ref}`sec:spectroscopyproperties.asa`。`orca_asa` 也可与其他能提供激发态梯度的电子结构程序对接，还可用于拟合实验数据。因此，实验和理论研究人员都可使用这一工具。
