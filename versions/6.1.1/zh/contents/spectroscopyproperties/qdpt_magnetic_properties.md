```{index} QDPT, 用 QDPT 计算磁性质
```

(sec:spectroscopyproperties.qdpt_magnetic_properties)=
# 通过准简并微扰理论计算磁性质 

(sec:spectroscopyproperties.qdpt_magnetic_properties.general)=
## 准简并微扰理论（QDPT）概述

准简并微扰理论为多种磁性质的计算提供了灵活而准确的方法，几乎可与所有基于波函数的激发态方法配合使用。 

简言之，在非相对论极限下，对于以 CASSCF、MRCI 或 ROCIS 型波函数为零阶波函数的单参考或多参考激发态方法，都可以建立如下激发问题：用零阶波函数与自旋适配的激发组态态函数（CSF）$\left| \Phi_{\mu}^{SS} \right \rangle$ 的线性组合表示所求的态。 

具体形式为：

$$\left| \Psi_{I}^{SS} \right\rangle= \sum\nolimits_{\mu} { C_{\mu l} \left| \Phi_{\mu}^{SS} \right \rangle }
$$ (eqn:H_BO)

这里，上标 $SS$ 表示波函数的自旋量子数为 $S$，自旋投影为 $M_{S} = S$。由于 Born–Oppenheimer（BO）哈密顿量不含复值算符，其解 $\left| \Psi_{I}^{SS}\right\rangle$ 可选为实函数。

求解上述本征值问题，可得到各 CSF 在所选波函数中的展开系数，以及无自旋算符的本征态。以这些本征态为基，通过构造相应的准简并本征值问题，即可展开相应的相对论本征态。具体而言，准简并微扰理论（QDPT）可同时计入自旋–轨道耦合（SOC）、自旋–自旋耦合（SSC）以及塞曼相互作用。在此方法中，以预先选取的 BO 哈密顿量的解 $\left\{{ \Psi_{I}^{SM} }\right\}$ 为基，计算 SOC、SSC 和塞曼算符的矩阵元。


$$\left\langle { \Psi_{I}^{SM} \left|{ \hat{{H} }_{\text{BO} } +\hat{{H} }_{\text{SOC} }
+\hat{{H} }_{\text{SSC} } +\hat{{H} }_{\text{Z} } } \right|\Psi_{J}^{{S}'{M}'} }
\right\rangle=\delta_{IJ} \delta_{S{S}'} \delta_{M{M}'} E_{I}^{\left( S
\right)} +\left\langle { \Psi_{I}^{SM} \left|{ \hat{{H} }_{\text{SOC} }
+\hat{{H} }_{\text{SSC} } +\hat{{H} }_{\text{Z} } } \right|\Psi_{J}^{{S}'{M}'} }
\right\rangle$$ (eqn:H_QDPT)

将该矩阵对角化即可得到耦合态的能级和本征向量。这些本征向量表示 $\hat{{H} }_{\text{BO} }$ 的各个解以复数为系数的线性组合。

有效单电子 SOC 算符的二次量子化形式可写为 {cite}`neese2005jchemphys`：

$$\hat{{H} }_{\text{SOMF} } =\frac{1}{2}\sum\limits_{pq} { z_{pq}^{-}
\hat{{a} }_{p}^{\uparrow } \hat{{b} }_{q} +z_{pq}^{+} \hat{{b} }_{p}^{\uparrow }
\hat{{a} }_{q} +z_{pq}^{0} \left[{ \hat{{a} }_{p}^{\uparrow } \hat{{a} }_{q}
-\hat{{b} }_{p}^{\uparrow } \hat{{b} }_{q} } \right]}
$$ (eqn:H_SOMF)

其中，$\hat{{a} }_{p}^{\uparrow }$ 和 $\hat{{b} }_{p}^{\uparrow }$ 分别为 $\alpha$ 和 $\beta$ 电子的产生算符，$\hat{{a} }_{p}$ 和 $\hat{{b} }_{p}$ 为相应的湮灭算符。矩阵元 $z_{pq}^{-} = z_{pq}^{x} - iz_{pq}^{y}$、$z_{pq}^{+}
= z_{pq}^{x} + iz_{pq}^{y}$ 和 $z_{pq}^{0} = z_{pq}^{z}$（上标 $x$、$y$、$z$ 表示笛卡尔分量）由 {ref}`sec:spectroscopyproperties.epr.D` 一节所述的矩阵元构造。

在这一表述下，SOC 哈密顿量的矩阵元为：

$$\left\langle {{\Psi}_I^{SM}\left|{ \hat{{H} }_{\text{SOC} } } \right|{\Psi}_J^{S^\prime M^\prime}} \right\rangle=
\sum_{m=0,\pm1}\left(-1\right) \left( \begin{matrix}S^\prime&1\\M^\prime&m\\\end{matrix} \left|{\begin{matrix}
S\\
M\\
\end{matrix} } \right. \right)
\underset{Y_{II^\prime}^{SS^\prime}(m)}{\underbrace{\left\langle {{\Psi}_I^{SS}||H_{-m}^{SOC}||{\Psi}_J^{SS}} \right\rangle}}
$$(eqn:H_SOC)


其中，$m$ 表示矢量算符的标准分量。
$\left( \begin{matrix}S^\prime&1\\M^\prime&m\\\end{matrix} \left|{\begin{matrix}
S\\
M\\
\end{matrix} } \right. \right)$ 是 Clebsch–Gordan 系数，其数值唯一，可查表得到。
该系数满足一定的选择定则，并包含 SOC 矩阵元对 M 的全部依赖关系。$Y_{II^\prime}^{SS^\prime}(m)$ 是约化矩阵元，仅取决于所涉两个态的标准分量。$Y_{II^\prime}^{SS^\prime}(m)$ 仅在三种情形下非零，对应于两个态的总自旋相同或相差一个单位。{cite}`neese1998inorgchem`

SSC 哈密顿量为：

$$\hat{{H} }_{\text{SSC} } =-\frac{3g_{e}^{2} \alpha^{2} }{8}\sum\limits_{i\ne j}
{\sum\limits_{m=0,\pm 1,\pm 2} { \frac{\left({ -1} \right)^{m} }{r_{ij}^{5}
} } \left[{ \mathrm{\mathbf{r} }_{ij} \times \mathrm{\mathbf{r} }_{ij} }
\right]_{-m}^{\left( 2 \right)} \left[{ \mathrm{\mathbf{S} }\left( i \right)\times
\mathrm{\mathbf{S} }\left( j \right)} \right]}_{m}^{\left( 2 \right)}
$$ (eqn:H_SSC)

对于多重度相同的态之间的矩阵元，可简化为

$$\begin{array}{l}
 \left\langle { aSM\left|{ \hat{{H} }_{\text{SSC} } } \right|a'SM'} \right\rangle=\frac{\sqrt{ \left({ S+1} \right)\left({ 2S+3} \right)} }{\sqrt{ S\left({2S-1} \right)} } \\
\hspace{2cm}
\times \sum\limits_m { \left({ -1}
\right)^{m} } \left(\begin{matrix}{ S'}  & 2  \\
 { M'}  & m
\end{matrix} \left|{\begin{matrix}
 S  \\
 M  \\
\end{matrix} } \right. \right) \sum\nolimits_{pqrs} { D_{pqrs}^{\left({ -m}
\right)} \left\langle { aSS\left|{ Q_{pqrs}^{0} } \right|a'SS} \right\rangle}
 \end{array}
$$ (eqn:SSC_RMEs)

其中，

$$Q_{pqrs}^{\left( 0 \right)} =\frac{1}{4\sqrt 6 }\left\{{ E_{pq} \delta
_{sr} -S_{ps}^{z} S_{rq}^{z} +\frac{1}{2}\left({ S_{pq}^{z} S_{rs}^{z}
-E_{pq} E_{rs} } \right)} \right\}$$ (eqn:Qpqrs)

表示双电子五重态密度。算符 $E_{pq}=\hat{{a} }_{p}^{\uparrow } \hat{{a} }_{q} +\hat{{b} }_{p}^{\uparrow } \hat{{b} }_{q}$ 和 $S_{pq}^{z} =\hat{{a} }_{p}^{\uparrow } \hat{{a} }_{q} -\hat{{b} }_{p}^{\uparrow }
\hat{{b} }_{q}$ 分别表示单电子密度算符和自旋密度算符。空间部分

$$D_{pqrs}^{\left( 0 \right)} =\frac{1}{\sqrt 6 }\iint{ \varphi_{p}
\left({ \mathrm{\mathbf{r} }_{1} } \right)\varphi_{r} \left({ \mathrm{\mathbf{r} }_{2}
} \right)}\frac{3r_{1z} r_{2z} -\mathrm{\mathbf{r} }_{1} \mathrm{\mathbf{r} }_{2}
}{r_{12}^{5} }\varphi_{q} \left({ \mathrm{\mathbf{r} }_{1} } \right)\varphi
_{s} \left({ \mathrm{\mathbf{r} }_{2} } \right)d\mathrm{\mathbf{r} }_{1} d\mathrm{\mathbf{r} }_{2}
$$ (eqn:Dpqrs)

表示双电子场梯度积分。这些双电子积分可用 RI 近似计算。

最后，以如下形式计入塞曼哈密顿量：

$$\hat{{H} }_{\text{Z} } =\mu_{B} \left({ \mathrm{\mathbf{\hat{{L} }} }+g_{e} \mathrm{\mathbf{\hat{{S} }} }} \right)\mathrm{\mathbf{B} }
$$ (eqn:H_Zeeman)

其中，$\mathrm{\mathbf{\hat{L} }}$ 为总轨道角动量算符，$\mathrm{\mathbf{\hat{S} }}$ 为总自旋算符。

在这一框架下，求解所选相对论哈密顿量即可获得多种磁性质，包括 EPR 性质（{ref}`sec:spectroscopyproperties.properties.eprnmr`）、磁化强度及磁化率（{ref}`sec:modelchemistries.mrci.soc.magnet`）。此外，还可直接考察外磁场对相对论本征态及其本征向量的影响（{ref}`sec:modelchemistries.mrci.soc.magField`）。

QDPT 框架可计算以下磁性质：  

- 常规 QDPT 磁性质  

  (1) g 张量/矩阵 \
  (2) D 张量/矩阵（零场分裂，ZFS） \
  (3) A 张量/矩阵（超精细耦合，HFC） \
  (4) 电场梯度 \
  (5) 磁化强度 \
  (6) 磁化率 \
  (7) 计入磁场的影响

- 特殊处理还包括

  (8) 用二阶态求和近似计算 g 张量/矩阵和 A 张量/矩阵
\
  (9) {ref}`sec:spectroscopyproperties.magrelax` 功能


(sec:spectroscopyproperties.qdpt_magnetic_properties.effective_hamiltonian)=
## 通过有效哈密顿量计算磁性质 

由于低能自旋–轨道态的能量和波函数均已求得，可用有效哈密顿量理论提取 EPR 参数，包括完整的 g 张量、零场分裂（ZFS）张量及超精细 A 张量。

假定基态非简并，将该哈密顿量作用于模型空间的基，即基态的各 $|S, M_S\rangle$ 分量，便可构造相互作用矩阵。

有效哈密顿量的构造同时利用低能自旋–轨道态的能量和波函数。按 des Cloizeaux 的表述，有效哈密顿量再现“精确”哈密顿量的能级 $E_k$，且其本征向量为低能态波函数在模型空间中的投影 $\tilde{\Psi}$：

$$\hat{H}_{\text{eff} }|\tilde{\Psi}_{k}\rangle = E_{k}|\tilde{\Psi}_{k}\rangle$$

随后对这些投影向量作对称正交归一化，得到厄米有效哈密顿量，可写为：

$$\hat{H}_{\text{eff} }|\tilde{\Psi}\rangle = \sum_{k}|S^{-\frac{1}{2} }\tilde{\Psi}_{k}\rangle
E_{k} \langle S^{-\frac{1}{2} }\tilde{\Psi}_{k}|$$

将该哈密顿量在模型空间的行列式基中展开，得到有效相互作用矩阵，再与模型哈密顿量展开所得矩阵比较。通过奇异值分解，即可提取 g、A 和/或 ZFS 张量的全部 9 个元素。


(sec:spectroscopyproperties.qdpt_magnetic_properties.keywords)=
## QDPT 关键词

从 ORCA 6.0 起，所有支持通过准简并微扰理论（QDPT）计算磁性质的电子相关模块均采用统一且更简明的计算方式。按照 ORCA 6.0 的总体架构，所有相关磁性质均由名为 QDPT Driver 的驱动数据结构集中计算。驱动程序根据各模块传入的专用变量，以统一方式计算并输出所请求的性质。目前涉及 `casscf`、`mrci`、`rocis` 和 `lft` 模块。

这样做有两点好处：
1) 用户更容易分析结果； 
2) 更容易将不同模块的结果相互关联并作比较。

启用 QDPT 性质计算的通用关键词如下： 

```orca
%METHOD (casscf, mrci, rasci, rocis, lft, ...)
  REL            # the name of the relativistic block
    DoSOC true   # include the SOC contribution
    DoSSC true   # include the SSC contribution
  END
END
```

从 ORCA 6.1 起，所有接入 QDPT 驱动程序的方法均采用相同结构的相对论输入块，默认块名为 `rel`。在 `%mrci` 块中，本版本仍可使用别名 `soc`，以兼容旧版相对论输入。`soc` 块名将在下一版本中弃用，因此建议使用 `rel` 块名请求 QDPT 性质。 

QDPT 关键词如下：
```orca
%METHOD (CASSCF, RASCI, MRCI, ROCIS, LFT)
  REL
   #-------------------------------------------------------
   # SOC/SSC
   #-------------------------------------------------------
   DoSOC true
   DoSSC true
   PrintLevel 4

   #=======================================================
   # MAGNETIC PROPERIES
   #=======================================================

   #-------------------------------------------------------
   #Do Magnetization Magntization/Susceptibily Properties
   #-------------------------------------------------------
   DoMagnetization true
   DoSusceptibility true
   #-------------------------------------------------------
   LebedevPrec 5           # Precision of the grid for different field
   nPointsFStep 5          # number of steps for numerical differentiation
   MAGFieldStep 100.0      # Size of field step for numerical differentiation
   MAGTemperatureMIN 4.0   # minimum temperature (K) for magnetization
   MAGTemperatureMAX 4.0   # maximum temperature (K) for magnetization
   MAGTemperatureNPoints 1 # number of temperature points for magnetization
   MAGFieldMIN 0.0         # minimum field (Gauss) for magnetization
   MAGFieldMAX 70000.0     # maximum field (Gauss) for magnetization
   MAGNpoints 15           # number of field points for magnetization
   SUSTempMIN 1.0          # minimum temperature (K) for susceptibility
   SUSTempMAX 300.0        # maximum temperature (K) for susceptibility
   SUSNPoints 300          # number of temperature points for susceptibility
   SUSStatFieldMIN 0.0     # minimum static field (Gauss) for susceptibility
   SUSStatFieldMAX 0.0     # maximum static field (Gauss) for susceptibility
   SUSStatFieldNPoints 1   # number of static fields for susceptibility

   #-------------------------------------------------------
   # Magnetic Field Magnetic Filed Perturbation (Zeeman Effect)
   #-------------------------------------------------------
   DoMagneticField true
   Temperature 10, 50, 300
   B 10000, 20000, 30000

   #-------------------------------------------------------
   # EPR g-Tensor/Matrix
   #-------------------------------------------------------
   DoGTensor true
   NDoubGtensor 2

   #-------------------------------------------------------
   # EPR D-Tensor/Matrix (Zero Field Splitting, ZFS)
   #-------------------------------------------------------
   DoDTensor true

   #-------------------------------------------------------
   # EPR A-Tensor/Matrix (Hyperfine, HFC)
   # => Presently only in CASSCF and LFT
   #-------------------------------------------------------
   DoAMatrix true
   AMatrixNuc 0,1

   #-------------------------------------------------------
   # 2nd-order SUM OVER STATES (g-, A-Tensors/Matrices)
   # => Presently only in CASSCF and MRCI
   #-------------------------------------------------------
   DoSOS True

   #-------------------------------------------------------
   # ZFS from an excited state multiplet
   #-------------------------------------------------------
   IStates 4,5,6

   #-------------------------------------------------------
   # Magnetic Relaxation 
   # => Presently only in CASSCF and MRCI
   #-------------------------------------------------------
   DoMagrelax True
   projectHSOC True       # Project QDPT ground multiplet (always true)
   projectedstates Number # Multiplicity of the ground multipler  

   #=======================================================
   # OPTICAL/X-RAY SPECTROSCOPIES
   #=======================================================

   #-------------------------------------------------------
   # (X)MCD (X-ray) Magnetic Circular Dichroism Spectroscopy
   #-------------------------------------------------------
   DoMCD True

   #-------------------------------------------------------
   # XESSOC X-ray Emission Spectroscopy
   #-------------------------------------------------------
   DoXESSOC True

   #-------------------------------------------------------
   # RIXSSOC X-ray Resonance Inelastic Scattering Spectroscopy
   #-------------------------------------------------------
   DoRIXSSOC True
   DoElastic True
  END
END 
```

(sec:spectroscopyproperties.qdpt_magnetic_properties.properties_organization)=
## QDPT 磁性质计算流程 

第一步是在所选的任一可用理论水平上计算 SOC 贡献

```orca
----------------------------------
QDPT WITH CASSCF/NEVPT2/MRCI/LFT... DIAGONAL ENERGIES
----------------------------------


*************************************
COMPUTING QDPT HAMILTONIAN
*************************************
```

首先计算 SOC 对能级分裂的贡献。对于多重度相同的态，先求取下列自旋对角型矩阵元：

$\left\langle { \Psi_{I} }
\right|\sum\limits_{pq} { \mathrm{\mathbf{z} }_{pq}^{x} S_{pq}^{z} } \left| \Psi_{J}
\right\rangle$, $\left\langle { \Psi_{I} }
\right|\sum\limits_{pq} { \mathrm{\mathbf{z} }_{pq}^{y} S_{pq}^{z} } \left| \Psi_{J}
\right\rangle$, $\left\langle { \Psi_{I} }
\right|\sum\limits_{pq} { \mathrm{\mathbf{z} }_{pq}^{z} S_{pq}^{z} } \left| \Psi_{J}
\right\rangle$

而下列矩阵元

$\left\langle { \Psi_{I} }
\right|\sum\limits_{pq} { \mathrm{\mathbf{z} }_{pq}^{x} S_{pq}^{+} } \left| \Psi_{J}
\right\rangle$, $\left\langle { \Psi_{I} }
\right|\sum\limits_{pq} { \mathrm{\mathbf{z} }_{pq}^{y} S_{pq}^{+} } \left| \Psi_{J}
\right\rangle$, $\left\langle { \Psi_{I} }
\right|\sum\limits_{pq} { \mathrm{\mathbf{z} }_{pq}^{z} S_{pq}^{+} } \left| \Psi_{J}
\right\rangle$ 

则在不同多重度的态之间求取。


指定 `PrintLevel > 3` 会输出下表：

```orca
----------------------------------------------------------------------------
                        CALCULATED REDUCED SOC MATRIX ELEMENTS              
----------------------------------------------------------------------------
        Block               Root         <I|Lx S |J> <I|Ly S |J> <I|Lz S |J>
 I(Mult)     J(Mult)      I        J        cm-1        cm-1        cm-1    
----------------------------------------------------------------------------
 0( 3)       0( 3)        0        0         0.00       -0.00       -0.00  
 0( 3)       0( 3)        1        0        -0.00       -0.00        0.00  
 0( 3)       0( 3)        1        1         0.00       -0.00       -0.00  
 0( 3)       0( 3)        2        0         0.00       -0.00       -0.00  
 0( 3)       0( 3)        2        1      -199.78      174.81     -142.34  
...

 0( 3)       1( 1)        0        1        -0.67        0.59       -0.48  
 0( 3)       1( 1)        0        2      -157.31      137.65     -112.09  
 0( 3)       1( 1)        0        3        -0.00       -0.00       -0.00  
 0( 3)       1( 1)        0        4       -79.51      -33.73       70.17  
 0( 3)       1( 1)        0        5        24.77       84.05       68.46
... 
  
```

```orca
*************************************
Doing QDPT with ONLY SOC!
*************************************
```

接下来，程序输出非零 SOC 矩阵元： 

```orca
------------------------------------
NONZERO SOC MATRIX ELEMENTS (cm**-1)
------------------------------------

           Bra                       Ket       
<Block Root S   Ms  | HSOC | Block Root S   Ms>    =  Real-part     Imaginary part
----------------------------------------------------------------------------------
   0    2  1.0  1.0           0     1  1.0  1.0          0.000            -71.172
   0    3  1.0  1.0           0     2  1.0  1.0          0.000              1.542
   0    4  1.0  1.0           0     0  1.0  1.0          0.000             50.048
   0    5  1.0  1.0           0     0  1.0  1.0          0.000            -48.827
   0    5  1.0  1.0           0     4  1.0  1.0          0.000            -40.119
   0    6  1.0  1.0           0     1  1.0  1.0          0.000             -0.197
   0    6  1.0  1.0           0     3  1.0  1.0          0.000              8.724
   0    7  1.0  1.0           0     1  1.0  1.0          0.000             -2.695

...

   1    0  0.0  0.0           0     4  1.0  1.0         16.671            -39.318
   1    0  0.0  0.0           0     5  1.0  1.0        -41.569             12.256
   1    0  0.0  0.0           0     4  1.0  0.0         -0.000            -49.087
   1    0  0.0  0.0           0     5  1.0  0.0         -0.000            -47.869
   1    0  0.0  0.0           0     4  1.0 -1.0         16.671             39.318
   1    0  0.0  0.0           0     5  1.0 -1.0        -41.569            -12.256
   1    1  0.0  0.0           0     0  1.0  1.0          0.294              0.336
   1    1  0.0  0.0           0     4  1.0  1.0         41.742            -12.307
/
...
```

随后输出 SOC 哈密顿量： 

```orca
Note: In the following the full <I|HBO+SOC|J> are printed in the CI Basis.     
      I,J are compound indices for |Block/Mult, Ms, Root>, where the states    
      are ordered first by MultBlock, then Ms and finally Root.                
-----------------
SOC MATRIX (A.U.)
-----------------
```

最后输出经相对论校正的本征值与本征向量：

```orca
Lowest eigenvalue of the SOC matrix:    -149.86223277 Eh
Energy stabilization:    -2.54512 cm-1
Eigenvalues:     cm-1         eV      Boltzmann populations at T =  300.000 K
   0:            0.00        0.0000       3.36e-01
   1:            2.37        0.0003       3.32e-01
   2:            2.37        0.0003       3.32e-01
   3:         7757.65        0.9618       2.33e-17
   4:         7757.66        0.9618       2.33e-17
   5:        11913.81        1.4771       5.15e-26

...

The threshold for printing is 0.0100
Eigenvectors:
                         Weight      Real          Image    : Block Root  Spin   Ms
 STATE   0:       0.0000
                         0.388265     0.410320    -0.468937 :     0    0    1    1
                         0.223270    -0.000000     0.472514 :     0    0    1    0
                         0.388265     0.410320     0.468937 :     0    0    1   -1
 STATE   1:       2.3703
                         0.310686     0.534586     0.157809 :     0    0    1    1
                         0.378606     0.000017    -0.615309 :     0    0    1    0
                         0.310706     0.534623    -0.157747 :     0    0    1   -1
 STATE   2:       2.3703
                         0.300970    -0.214003    -0.505146 :     0    0    1    1
                         0.398078    -0.000007    -0.630934 :     0    0    1    0
                         0.300949    -0.214019     0.505119 :     0    0    1   -1

...


```

接下来计算并输出所有相关 QDPT 性质：

```orca
*************************************
COMPUTING QDPT PROPERTIES
*************************************
```

(1) g 张量/矩阵：
```orca
----------------------------------------------
ELECTRONIC G-MATRIX FROM EFFECTIVE HAMILTONIAN
----------------------------------------------
```

（2）基于二阶近似和有效哈密顿量近似计算零场分裂（ZFS，D 张量/矩阵）
```orca
--------------------------------------------
           ZERO-FIELD SPLITTING
2ND ORDER SOC CONTRIBUTION
--------------------------------------------
--------------------------------------------------------
                  ZERO-FIELD SPLITTING
EFFECTIVE HAMILTONIAN SOC CONTRIBUTION
--------------------------------------------------------
```

(3) 超精细耦合（A 张量/矩阵）：
```orca
-------------------------
QDPT HFC A-MATRICES
-------------------------
```

在 CASSCF 和 LFT 模块中，例如可通过以下设置请求 A 矩阵：
```orca
AMatrix true
AMatrixNuc 0, 2      
```

需要时可指定用于计算的同位素： 

```orca
AMatrix true
AMatrixNuc 0, 2, 3

# e.g. for Nuclei 0, this requires partially or fully populating the
# following quantities:

AMATRIXP[0]=125.6   #the P-value for the hyperfine ge*gN*beta*betaN
AMATRIXQ[0]=3.87    #the quadrupole value (in barn)
AMATRIXIP[0]=2.5    #spin of the isotope for the A-tensor
AMATRIXIQ[0]=0.0    #spin of the isotope of the Q-tensor
AMATRIXTP[0]=237    #AMatrixISTPP[0]
AMATRIXTQ[0]=0      #AMatrixISTPQ[0]

# It follows that for Nuclei 2, one does 
AMATRIXTP[1]=36
...
# and so on.
```

(4) 电场梯度张量：
```orca
---------------------------------------
EFG TENSOR
---------------------------------------
```

(5) 和 (6) 磁化强度与磁化率： 
```orca
-------------------------------------------------
SOC CORRECTED MAGNETIZATION AND/OR SUSCEPTIBILITY
-------------------------------------------------
```

(7) 外磁场贡献： 
```orca
----------------------------------------------------------------------------------------------------------
               SOC TRANSITION MAGNETIC DIPOLE CONTRIBUTIONS IN EXTERNAL MAGNETIC FIELD                
           Magnetic field Bx =       1.00 Gauss  By =       0.00 Gauss  Bz =       0.00 Gauss
----------------------------------------------------------------------------------------------------------
 States       Energy      Energy     Osh.Str           M2            MX             MY             MZ     
              (cm-1)       (eV)        (au)          (au**2)        (au)           (au)           (au)    
----------------------------------------------------------------------------------------------------------
 0  0         0.00       0.0000     0.00000000     0.00000145     0.00090159     0.00061858     0.00050413
 0  1        20.20       0.0025     0.00000000     0.00000126     0.00042808     0.00067630     0.00078545
 1  1         0.00       0.0000     0.00000000     0.00000000     0.00003430     0.00002347     0.00001909
----------------------------------------------------------------------------------------------------------
```

随后，程序输出采用同一校正方案得到的所有相对论校正光谱（见 {ref}`sec:spectroscopyproperties.ops`）。

```orca
--------------------------------------------------------------------------------------------------------
      SOC CORRECTED ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS    
--------------------------------------------------------------------------------------------------------
      Transition         Energy     Energy  Wavelength fosc(D2)      D2       |DX|      |DY|      |DZ|  
                          (eV)      (cm-1)    (nm)  (*population)  (au**2)    (au)      (au)      (au)  
--------------------------------------------------------------------------------------------------------

...

```

(8) 态求和法得到的 g 和 A 张量/矩阵（目前仅 CASSCF 和 MRCI 支持）的输出形式与有效哈密顿量法基本一致，主要区别在于以下标识：
```orca
---------------------------------------------------------------------------
SUM OVER STATES CALCULATION OF THE SPIN HAMILTONIAN (for g and HFC tensors)
---------------------------------------------------------------------------
```
求和所用的矩阵元输出在以下标识之后：
```orca
-----------------------
MATRIX ELEMENT PRINTING
-----------------------
```
对于 g 张量，还会输出各态对 `g(OZ/SOC)` 项的贡献。
```orca
-------------------------------
BREAKDOWN OF g(OZ/SOC) BY STATE
-------------------------------

STATE                                g1           g2           g3
--------------------------------------------------------------------
```
注意，对于 CASSCF，忽略轨道响应的 {ref}`sec:spectroscopyproperties.casscfresp` 等价于对所有态求和。因此，态求和法的主要优势是可以逐态分解各态的贡献。


如果请求 SSC，程序将在第二步计算自旋–自旋耦合贡献，并将其加到 SOC 哈密顿量中，得到 SOC+SSC 的联合贡献。

```orca
-------------------------------------------
Calculating Spin-Spin Coupling Integrals
-------------------------------------------
```

程序随后按完全相同的流程进行分析，输出 SOC+SSC 的结果。
 ```orca
***********************************************************
* DOING EVERYTHING A SECOND TIME: THIS TIME INCLUDING SSC *
***********************************************************

*************************************
COMPUTING QDPT HAMILTONIAN
*************************************

*************************************
Doing QDPT with SOC AND SSC!
*************************************

------------------------------------
NONZERO SOC and SSC MATRIX ELEMENTS (cm**-1)
------------------------------------

           Bra                       Ket       
<Block Root S   Ms  | HSOC + HSSC |  Block Root  S    Ms> =  Real-part  Imaginary part
--------------------------------------------------------------------------------------
   0    2  1.0  1.0                  0     1  1.0  1.0       -0.000        -71.172
   0    3  1.0  1.0                  0     1  1.0  1.0       -0.001          0.000
   0    3  1.0  1.0                  0     2  1.0  1.0        0.020          1.542
   0    4  1.0  1.0                  0     0  1.0  1.0       -0.222         50.048
   0    5  1.0  1.0                  0     0  1.0  1.0       -0.228        -48.827
   0    5  1.0  1.0                  0     4  1.0  1.0        0.332        -40.119
   0    6  1.0  1.0                  0     1  1.0  1.0       -0.030         -0.197

```

这一流程既适用于磁性质，例如 ZFS，

```orca
--------------------------------------------------------
                  ZERO-FIELD SPLITTING
EFFECTIVE HAMILTONIAN SOC and SSC CONTRIBUTION
--------------------------------------------------------
```

也适用于光学性质：

```orca
--------------------------------------------------------------------------------------------------------
  SOC+SSC CORRECTED ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS    
--------------------------------------------------------------------------------------------------------
      Transition         Energy     Energy  Wavelength fosc(D2)      D2       |DX|      |DY|      |DZ|  
                          (eV)      (cm-1)    (nm)  (*population)  (au**2)    (au)      (au)      (au)  
--------------------------------------------------------------------------------------------------------
```

