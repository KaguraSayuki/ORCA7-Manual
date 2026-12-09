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

其中，$\hat{{a} }_{p}^{\uparrow }$ 和 $\hat{{b} }_{p}^{\uparrow }$ 分别表示产生 $\alpha$ 和 $\beta$ 电子，$\hat{{a} }_{p}$ 和 $\hat{{b} }_{p}$ 为相应的湮灭算符。矩阵元 $z_{pq}^{-} = z_{pq}^{x} - iz_{pq}^{y}$、$z_{pq}^{+}
= z_{pq}^{x} + iz_{pq}^{y}$ 和 $z_{pq}^{0} = z_{pq}^{z}$（上标 $x$、$y$、$z$ 表示笛卡尔分量）由 {ref}`sec:spectroscopyproperties.epr.d` 所述的矩阵元构造。

在这一表述下，SOC 哈密顿量的矩阵元为：

$$\left\langle {{\Psi}_I^{SM}\left|{ \hat{{H} }_{\text{SOC} } } \right|{\Psi}_J^{S^\prime M^\prime}} \right\rangle=
\sum_{m=0,\pm1}\left(-1\right) \left( \begin{matrix}S^\prime&1\\M^\prime&m\\\end{matrix} \left|{\begin{matrix}
S\\
M\\
\end{matrix} } \right. \right)
\underset{Y_{II^\prime}^{SS^\prime}(m)}{\underbrace{\left\langle {{\Psi}_I^{SS}||H_{-m}^{SOC}||{\Psi}_J^{SS}} \right\rangle}}
$$(eqn:H_SOC)


其中，$m$ 表示标准矢量算符的分量。$\left( \begin{matrix}S^\prime&1\\M^\prime&m\\\end{matrix} \left|{\begin{matrix}
S\\
M\\
\end{matrix} } \right. \right)$ 是 Clebsch–Gordon 系数，对于给定的量子数，其数值唯一，可查表得到。该系数满足一定的选择定则，包含 SOC 矩阵元对 M 的全部依赖。$Y_{II^\prime}^{SS^\prime}(m)$ 为约化矩阵元，仅取决于所涉及两态的标准分量。$Y_{II^\prime}^{SS^\prime}(m)$ 非零的情形只有三种，对应于两态总自旋相同或相差一个单位。{cite}`neese1998inorgchem`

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

  (1) g 张量/矩阵
\
  (2) D 张量/矩阵（零场分裂，ZFS）
\
  (3) A 张量/矩阵（超精细耦合，HFC）
\
  (4) 电场梯度
\
  (5) 磁化强度
\
  (6) 磁化率
\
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
%METHOD (CASSCF, RASCI, MRCI, ROCIS, LFT, AUTOCI)
  REL            # the name of the relativistic block
    DoSOC true   # include the SOC contribution
    DoSSC true   # include the SSC contribution
  END
END
```

从 ORCA 6.1 起，所有接入 QDPT 驱动程序的方法均采用相同结构的相对论输入块，默认块名为 `rel`。在 `%mrci` 块中，本版本仍可使用别名 `soc`，以兼容旧版相对论输入。`soc` 块名将在下一版本中弃用，因此建议使用 `rel` 块名请求 QDPT 性质。

QDPT 关键词如下：
```orca
%METHOD (CASSCF, RASCI, MRCI, ROCIS, LFT, AUTOCI)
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

(sec:spectroscopyproperties.qdpt_magnetic_properties.autoci)=
## 用完全内收缩多参考方法计算磁性质（AUTOCI）

从 ORCA 7.0 起，AUTOCI 框架中的完全内收缩（FIC）多参考电子相关方法已接入通用 QDPT 驱动程序。

因此，可采用高阶动态电子相关方法计算相对论电子态及磁性质，包括以下方法：

- FIC-NEVPT2
- FIC-NEVPT3
- FIC-NEVPT4(SD)
- FIC-MRCI


在此框架下，以计入电子相关的无自旋电子态为基，构造包含自旋–轨道耦合（SOC）、自旋–自旋耦合（SSC）及外磁场相互作用（塞曼相互作用）的 QDPT 哈密顿量：

$$
H_{IJ}^{\mathrm{QDPT}} =
E_I^{\mathrm{FIC}}\delta_{IJ}
+
\langle \Psi_I |
\hat{H}_{\mathrm{SOC}}
+\hat{H}_{\mathrm{SSC}}
+\hat{H}_{\mathrm{Zeeman}}
|\Psi_J \rangle.
$$

其中，$E_I^{\mathrm{FIC}}$ 为所选 AUTOCI 电子相关方法给出的相应无自旋态能量。相对论相互作用矩阵元利用传入 QDPT 驱动程序的电子态信息和跃迁密度信息构造。

将所得 QDPT 哈密顿量对角化，即得相对论本征值和本征向量，据此可计算所请求的磁性质和光谱性质。

特别值得研究的是高阶动态相关对以下磁性质的影响：

- 电子 g 张量和 g 矩阵。
- 零场分裂（ZFS）D 张量。
- 磁化强度。
- 磁化率。
- 外磁场中的塞曼分裂。
- 磁圆二色性（MCD）。

高阶动态相关可显著改变参与自旋–轨道耦合的各电子态之间的相对能量。因此，即使底层 CASSCF 计算的结果已相对于活性空间收敛，FIC-NEVPT3 和 FIC-NEVPT4(SD) 等方法仍可能对磁性质给出显著校正。

在 `%autoci` 输入块的 `rel` 子块中请求磁性质，输入约定与其他接入 QDPT 驱动程序的电子结构方法相同。

### 输入示例：用 FIC-NEVPT4(SD) 计算 g 张量和零场分裂

以下以氧分子为例，先计算态平均 CASSCF(8,6) 参考波函数，再用 FIC-NEVPT4(SD) 计算磁性质。

计算纳入十个三重态和十个单重态，同时请求自旋–轨道和自旋–自旋耦合贡献，以及电子 g 张量和零场分裂 D 张量。

```orca
! X2C X2C-SVPall AutoAux TightSCF

%pal
  nprocs 4
end

%maxcore 4000

# State-averaged CASSCF reference
%casscf
  nel    8
  norb   6
  mult   3,1
  nroots 10,10
end

# Fully internally contracted fourth-order NEVPT
%autoci
  CIType FIC-NEVPT4(SD)

  # QDPT magnetic properties
  rel
    DoSOC     true
    DoSSC     true
    DoGTensor true
    DoDTensor true
    PrintLevel 4
  end
end

*xyz 0 3
O  0.000000  0.000000  0.000000
O  0.000000  0.000000  1.210000
*
```

除非在 `%autoci` 块中显式指定，否则活性空间定义、自旋多重度和根数均沿用 `%casscf` 块的设置。

请注意，此处在 `%autoci` 的 `rel` 子块中请求磁性质，不在 `%casscf` 中请求，因为 QDPT 分析要采用所选的 AUTOCI 电子相关方法。

本例依次执行以下计算：

1. 优化态平均 CASSCF 轨道。
2. 用 FIC-NEVPT4(SD) 处理所选电子态的电子相关。
3. 构造 SOC 哈密顿量并将其对角化。
4. 计算 SOC 对磁性质的贡献。
5. 计入自旋–自旋耦合贡献。
6. 计算同时包含 SOC 和 SSC 贡献的磁性质。

用同一输入即可研究磁性质对动态相关处理水平的依赖，只需将

```orca
CIType FIC-NEVPT4(SD)
```

替换为例如

```orca
CIType FIC-NEVPT2
```

或

```orca
CIType FIC-NEVPT3
```

也可采用下列设置请求完全内收缩的组态相互作用计算：

```orca
CIType FIC-MRCI
```

由此可系统考察激发能及磁性质相对于活性空间和动态电子相关水平的收敛情况。

### 用 AUTOCI 计算磁化强度和磁化率

与其他接入 QDPT 驱动程序的模块相同，在 AUTOCI 输入中按如下方式扩展 `rel` 块，即可请求磁化强度和磁化率：

```orca
%autoci
  CIType FIC-NEVPT4(SD)

  rel
    DoSOC true
    DoSSC true

    # EPR properties
    DoGTensor true
    DoDTensor true

    # Magnetization
    DoMagnetization true
    LebedevPrec 5
    nPointsFStep 5
    MAGFieldStep 100.0

    MAGTemperatureMIN 4.0
    MAGTemperatureMAX 4.0
    MAGTemperatureNPoints 1

    MAGFieldMIN 0.0
    MAGFieldMAX 70000.0
    MAGNPoints 15

    # Magnetic susceptibility
    DoSusceptibility true

    SUSTempMIN 1.0
    SUSTempMAX 300.0
    SUSNPoints 300

    SUSStatFieldMIN 0.0
    SUSStatFieldMAX 0.0
    SUSStatFieldNPoints 1

    PrintLevel 4
  end
end
```

磁性质计算的组织方式及相应输出遵循下一节所述的通用 QDPT 约定。

注意：与所有 QDPT 计算一样，须特别留意活性空间、自旋多重度及参与态相互作用的电子态数。仅有无自旋电子能量收敛，并不能保证磁性质也已收敛。

AUTOCI 与 QDPT 驱动程序的接口也支持非完整活性空间的参考波函数。可采用 RAS、ORMAS 或逐一选取的参考组态，从而对特定的电子激发态空间进行相对论处理。

不完整活性空间的定义及其与光学、磁性质计算的结合方式详见 {ref}`sec:modelchemistries.autoci.incomplete_active_spaces`。

(sec:spectroscopyproperties.qdpt_magnetic_properties.properties_organization)=
## QDPT 磁性质计算流程


所有接入 QDPT 驱动程序的电子结构方法均采用相同的磁性质计算流程，包括 CASSCF、NEVPT2、RASCI、MRCI、ROCIS、LFT，以及 AUTOCI 中的完全内收缩多参考电子相关方法。

首先计算自旋–轨道耦合贡献，并根据所选电子结构方法提供的无自旋电子能量及相应的相对论相互作用矩阵元构造 QDPT 哈密顿量。

对 AUTOCI 方法而言，对角能量来自所选的完全内收缩多参考电子相关计算，如 FIC-NEVPT2、FIC-NEVPT3、FIC-NEVPT4(SD) 或 FIC-MRCI。

后续的对角化、相对论本征态分析以及磁性质和光谱性质计算，对所有接入的方法均采用相同的一般流程。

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

(2) 基于二阶近似及有效哈密顿量近似的 ZFS（D 张量/矩阵）：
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
对于 CASSCF，若纳入所有态，则不含轨道响应的 {ref}`sec:spectroscopyproperties.casscfresp` 与态求和法等价。因此，态求和法的主要优势在于可逐态分解各项贡献。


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

