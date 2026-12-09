```{index} 弛豫, 磁弛豫
```

(sec:spectroscopyproperties.magrelax)=
# 磁弛豫

(sec:spectroscopyproperties.magrelax.general)=
## 程序概述

ORCA 现可通过 Orca_Magrelax 模块计算磁性分子的磁弛豫时间。 一般而言，具有电子和振动自由度的体系，其哈密顿量可写为 {cite}`lunghi2017intra,atanasov2015smm`：

$$
\begin{split}\hat{H} &= \hat{H}_{spin} + \hat{H}_{ph} + \hat{H}_{sph} \\\hat{H}_{sph} &= \sum_{\alpha} \frac{\partial \hat{H}_{spin}}{\partial Q_{\alpha}} \hat{Q}_{\alpha}+ \frac{1}{2}\sum_{\alpha \beta} \left( \frac{\partial^2 \hat{H}_{spin}}{\partial Q_{\alpha} \partial Q_{\beta}} \right) \hat{Q}_{\alpha} \hat{Q}_{\beta} + \dots \\
&=\sum_{\alpha} \hat{V}_\alpha \hat{Q}_{\alpha}+ \frac{1}{2}\sum_{\alpha \beta} \hat{V}_{\alpha,\beta} \hat{Q}_{\alpha} \hat{Q}_{\beta} + \dots \\\hat{H}_{ph} &= \sum_{\alpha} \hbar \omega_{\alpha} \left( \hat{n}_{\alpha} + \frac{1}{2} \right)
\end{split}
$$
其中，$\hat{H}_{spin}$ 为电子哈密顿量，$\hat{H}_{ph}$ 为声子（振动）哈密顿量。前两项对应于 Born-Oppenheimer 近似。若哈密顿量只含这两项，总波函数就是电子波函数与声子波函数的乘积。$\hat{H}_{sph}$ 项引入电子与声子之间的相互作用，使总波函数成为上述直积态的线性组合。

声子哈密顿量可用谐振子模型近似。耦合项 $\hat{H}_{sph}$ 通常用 $\hat{H}_{spin}$ 的 Herzberg–Teller 展开表示。文献 {cite}`reta2021ab,kragskow2023spin` 将 $\hat{H}_{spin}$ 表示为参数化的自旋哈密顿量，近期研究则采用 CASSCF 哈密顿量 {cite}`mariano2025role`。本方法采用 QDPT 哈密顿量作为 $\hat{H}_{spin}$（{ref}`sec:spectroscopyproperties.qdpt_magnetic_properties`），从而可用无参数的第一性原理方法估算磁弛豫。QDPT 矩阵的导数通过数值方法计算，速率矩阵的元素则用费米黄金规则计算。

$$
\begin{split}
P_{FI}=\frac{2\pi}{\hbar} \int|\langle F|\hat{H}_{pert}^{\mu}|I\rangle|^{2} \delta(E_F-E_I) \rho (E_F) dE_F
\end{split}
$$

其中，$\hat{H}_{pert}^{\mu}$ 为跃迁算符的 $\mu$ 阶微扰展开，表达式如下 {cite}`timm2011time`：

$$
\begin{split}
\hat{H}_{pert}^{\mu}=\sum_{\mu=1}^{\infty}\hat{H}_{sph}(\frac{1}{E_I-H_0+i(0)^{+}}\hat{H}_{sph})^{(\mu-1)}
\end{split}
$$
由此可见，本实现依赖两种无穷阶展开，实际计算时均须截断至有限阶。第一种是 Herzberg–Teller 展开，第二种是微扰理论展开。 

(fig:relaxation mechanisms)=
```{figure} ../images/RelaxationPathwaysSVR.*

电子自由度与声子自由度之间的能量交换机制。
```

若两个展开都截断至一阶，即得到单声子过程的表达式，这一过程也称为 Orbach 弛豫。若将其中一个展开保留至二阶，则得到双声子过程的一项贡献。这类双声子过程统称为拉曼过程。二阶 Herzberg-Teller 展开给出拉曼 I 分量，二阶微扰论给出拉曼 II 分量。

拉曼 I 过程呈快速振荡，当前实现假定其平均贡献为零 {cite}`lunghi2020limit`。余下的 Orbach 过程主导较高温度下的磁弛豫，拉曼过程则主导较低温度下的磁弛豫。 由此得到的 Orbach 过程速率方程如下 {cite}`lunghi2019phonons`：

$$
\begin{split}
\Gamma_{FI}^{-}=\frac{\pi}{2\hbar} \sum_\alpha\int|V_{FI}^\alpha|^{2} \bar{n}(\hbar \omega)\delta(\Delta E_{FI}-\hbar\omega) \rho_{\alpha} (\hbar\omega) d\hbar\omega\\
\Gamma_{Fi}^{+}=\frac{\pi}{2\hbar} \sum_\alpha\int|V_{FI}^\alpha|^{2} (\bar{n}(\hbar \omega)+1)\delta(\Delta E_{FI}+\hbar\omega) \rho_{\alpha} (\hbar\omega) d\hbar\omega
\end{split}
$$

拉曼过程的速率方程为 {cite}`lunghi2022toward`：

$$
\begin{split}
\Gamma_{FI}^{--}=\frac{\pi}{\hbar} \sum_{\alpha,\beta}\int\int|\sum_{C}\frac{V_{FC}^\alpha}{\Delta E_{CI}-\hbar\omega'}+\frac{V_{CI}^\alpha}{\Delta E_{CI}-\hbar\omega}|^{2} \\
\bar{n}(\hbar \omega)\bar{n}(\hbar \omega')\delta(\Delta E_{FI}-\hbar\omega-\hbar\omega') \rho_{\alpha} (\hbar\omega)\rho_{\beta} (\hbar\omega') d\hbar\omega d\hbar\omega'\\
\Gamma_{FI}^{++}=\frac{\pi}{\hbar} \sum_{\alpha,\beta}\int\int|\sum_{C}\frac{V_{FC}^\alpha}{\Delta E_{CI}+\hbar\omega'}+\frac{V_{CI}^\alpha}{\Delta E_{CI}+\hbar\omega}|^{2} \\
(\bar{n}(\hbar \omega)+1)(\bar{n}(\hbar \omega')+1)\delta(\Delta E_{FI}+\hbar\omega+\hbar\omega') \rho_{\alpha} (\hbar\omega)\rho_{\beta} (\hbar\omega') d\hbar\omega d\hbar\omega'\\
\Gamma_{FI}^{-+}=\frac{\pi}{\hbar} \sum_{\alpha,\beta}\int\int|\sum_{C}\frac{V_{FC}^\alpha}{\Delta E_{CI}-\hbar\omega'}+\frac{V_{CI}^\alpha}{\Delta E_{CI}+\hbar\omega}|^{2} \\
(\bar{n}(\hbar \omega)+1)\bar{n}(\hbar \omega')\delta(\Delta E_{FI}-\hbar\omega+\hbar\omega') \rho_{\alpha} (\hbar\omega)\rho_{\beta} (\hbar\omega') d\hbar\omega d\hbar\omega'\\
\Gamma_{FI}^{+-}=\frac{\pi}{\hbar} \sum_{\alpha,\beta}\int\int|\sum_{C}\frac{V_{FC}^\alpha}{\Delta E_{CI}+\hbar\omega'}+\frac{V_{CI}^\alpha}{\Delta E_{CI}-\hbar\omega}|^{2} \\
\bar{n}(\hbar \omega)(\bar{n}(\hbar \omega')+1)\delta(\Delta E_{FI}+\hbar\omega-\hbar\omega') \rho_{\alpha} (\hbar\omega)\rho_{\beta} (\hbar\omega') d\hbar\omega d\hbar\omega'
\end{split}
$$

其中，$V_{FI}^\alpha=\langle F|\hat{V}^\alpha|I\rangle$ 是模式 $\alpha$ 的线性自旋–声子耦合在电子态基底下的矩阵元。对声子模式采用 $\alpha\ge\beta$ 的约定较为方便，相应地，第一项求和中引入因子 $(1-(\delta_{\alpha\beta}/2))$。速率矩阵的对角元由 $\Gamma_{II}=\sum_{F\ne I}-\Gamma_{FI}$ 确定。将速率矩阵对角化，即可得到各弛豫模式 $k$ 的本征值 $-\tau^{-1}_k$。最低本征值对应体系的平衡态，次低本征值即为磁弛豫速率。

(sec:spectroscopyproperties.magrelax.example)=
## 使用 Orca_Magrelax 计算磁弛豫时间 

Orca_Magrelax 可从 ORCA 输入文件调用，也可作为独立模块运行。下例用 $[DyF_2]^{2+}$ 模型体系说明如何通过 ORCA 主程序运行计算。'dyf2casoptfreq' 是此前在 ORCA 中单独完成并已收敛的几何优化及 Hessian 计算，'dyf2cas' 则是在优化后的构型上收敛的 CASSCF 计算。 在 ORCA 中使用 magrelax 时，须在常规 CASSCF 输入中添加以下设置。在 CASSCF 块中将 'projectHSOC' 设为 true，并将 'projectedstates' 设为磁性体系最低多重态的重数。本例最低多重态为 $^6H_{15/2}$，重数为 16。还须在 CASSCF 的 rel 子块中将 'domagrelax' 设为 true。'%qgprop' 块指示程序计算 QDPT 矩阵的数值导数，magrelax 块则进一步指定磁弛豫速率的计算细节。

```orca
!DKH2 DKH-def2-TZVP AutoAux moread
%moinp "dyf2cas.gbw"  # converged CASSCF single point calculation
 
%rel                  # picture change effects for DKH2
 picturechange 2
end
 

%basis                # SARC2 basis for the Dy atom
NewGTO Dy "SARC2-DKH-QZV" end
NewAuxGTO Dy  "SARC/J" end
end

%casscf               #CASSCF settings
   nel 9            # number of electrons in valence                      
   norb 7           # number of orbitals in valence
   mult 6           # list of multiplicities to be considered
   nroots 21        # number of roots corresponding to each multiplicity
   trafostep RI     # Use RI
   maxiter 400      # maximum iterations for CASSCF
   projectHSOC true # project H_SOC = QDPT matrix to the lowest multiplet
   projectedstates 16 # number of states in the lowest multiplet
   rel
   dosoc true       # enables generation of QDPT matrix
   domagrelax true  # stores data from the QDPT driver needed for magrelax
   end
end

%qgprop #quantized geometry properties module (generates derivatives of H_SOC)
MODE DERIV           # compute derivatives
COORDSTYPE ENWNORMAL # displace energy weighted distance along normal modes
STEPSIZE 0.00005     #  base displacement
HESSIAN "dyf2casoptfreq.hess" # hessian file
DERHSOC true         # property for which derivatives are needed (H_SOC)
end
 
%magrelax #magrelax settings
magfld 0.0, 0.0,0.01  # magnetic field in x, y, z directions (in Tesla)
           # use if casscf and qgprop blocks are in a separate file:
           # inputfile "dyf2test_magrelax2_maxsoc" 
HESSIAN "dyf2casoptfreq.hess" # hessian file
temperature 2,150,1   # temperature range start, finish, step size (K)
degenThresh 0.1       # energy threshold for detecting degeneracy (in cm-1)
doRaman false         # orbach is always true raman can be selected
gridMax 8000          # upper limit of integration (Raman only)
gridMin 0             # lower limit of integration (Raman only)
nGrid 2000            # no of integration grid points of integration (Raman only)
keepData true         # keep coupling constants for future runs
end
 
*xyzfile 1 6 dyf2casoptfreq.xyz   #optimized geometry
```

每次从 ORCA 调用 magrelax 时，程序都会生成一个 magrelax 输入文件。修改该文件即可在不同实验条件下重新计算，并读取前一次运行生成的文件。该文件列出了可从 ORCA 内部调用的全部关键词，每行旁边均附有说明。只要 ORCA 主程序所在目录已加入搜索路径，就可在命令行执行 'orca_magrelax dyf2.magrelaxinp' 运行该文件。

```orca
none #DMAGRELAXINP InputFile
dyf2casoptfreq.hess             #DMAGRELAXINP Hessfile
2.000000 150.000000 1.000000    #DMAGRELAXINP templist start, stop, stepsize
0.000000 0.00000000 0.010000    #DMAGRELAXINP magfld x, y, z
1 0 1 0                         #DMAGRELAXINP ratemodes, doRaman, keepData, debug
0.10                            #DMAGRELAXINP degenThresh
1000.00 0.00 1000               #DMAGRELAXINP gridmax, gridmin, ngrid
10.00                           #DMAGRELAXINP gamma
```

(sec:spectroscopyproperties.magrelax.modules)=
## 在不同模块中运行 Orca_Magrelax 计算

在 ORCA 中，其他能够生成 QDPT 矩阵的模块也可用于磁弛豫计算，例如 NEVPT2 或 HQD-NEVPT2。只需在 CASSCF 中启用相应方法，magrelax 计算便会自动采用它。 对于使用 %mrci 块的计算，须将 magrelax 关键词写在相应的 mrci 输入块中，不能写在 CASSCF 块中。运行 MREOM、MRCEPA 或 MRACPF 等需要 mrci 块的方法时，magrelax 相关关键词同样写在 mrci 块中。
```{literalinclude} ../../orca_working_input/magrelaxDyF2_mrci.inp
:language: orca
```

(sec:spectroscopyproperties.magrelax.FAQ)=
## 常见问题与处理方法
* 单点计算中止：QGPROP 为每个振动模式生成 2 个位移构型，因此可能需要对 $(3N-6)\times 2$ 个构型分别进行单点计算。构型的命名格式为 '\<Basename\>.geom-\<geometry index\>'。若某个构型未算完，可根据需要修改设置，单独重算该构型。
* 修改设置后，线性自旋–声子耦合常数的计算没有反映新设置：每次运行 QGPROP 时，程序都会检查位移构型在此前的运行中是否已收敛。为节省时间，找到已收敛的文件后不会重算。如果不需要保留上一次运行的数据，可在 magrelax 块中设置 'keepData false'，每次运行结束后便会删除 magrelax 和 qgprop 的相关数据。
* 积分网格：拉曼计算需要对声子能量进行数值积分。可用 'gridMax'、'gridMin' 和 'nGrid' 分别设置积分上限、下限和网格点数。
* 数值微分网格：由于一阶导数通过数值微分求得，传给 qgprop 的步长可能影响结果的数值稳定性。目前各振动模式的位移按其能量的倒数加权。qgprop 中的 'Stepsize' 关键词用于缩放 1 Å 的基本位移。
* 磁场方向未对齐：当前实现要求用户输入的磁场方向平行于各向异性轴。CASSCF 计算给出的基态克拉默斯双重态（KD）的 g 张量提供了一个旋转矩阵，可用于从分子坐标系的 z 轴方向作旋转变换。
```{index} Magrelax 关键词
```

(sec:spectroscopyproperties.magrelax.keywords)=
## Magrelax 关键词


(tab:spectroscopyproperties.magrelax.method.keywords)=
:::{table} `%method` 块中与 Magrelax 计算有关的输入关键词
| 关键词            | 选项       | 说明                                      |
|:-------------------|:--------------|:-------------------------------------------------|
| `domagrelax`       | `true`        | 保存 magrelax 所需数据                   |
| `projectHSOC`      | 'true'        | 投影 QDPT 基态多重态（始终为 true）      |
| `projectedstates`  | 数值        | 基态多重态的多重度                 |
:::
(tab:spectroscopyproperties.magrelax.qgprop.keywords)=
:::{table} `%qgprop` 块中与 Magrelax 计算有关的输入关键词
| 关键词            | 选项       | 说明                                      |
|:-------------------|:--------------|:-------------------------------------------------|
| `MODE`             | `DERIV`       | 计算导数                            |
| `COORDSTYPE`       | `ENWNORMAL`   | 对简正模式使用能量加权位移|
| `STEPSIZE`         | 数值        | 未加权步长的缩放因子              |
| `HESSIAN`          | 文件名          | Hessian 文件名                                |
| `DERHSOC`          | `true`        | 计算含 SOC 的 QDPT 哈密顿量的导数|
:::
(tab:spectroscopyproperties.magrelax.magrelax.keywords)=
:::{table} `%magrelax` 块中与 Magrelax 计算有关的输入关键词
| 关键词            | 选项       | 说明                                      |
|:-------------------|:--------------|:-------------------------------------------------|
| `magfld`           | 矢量        | 磁场（T）                               |
| `inputfile`        | 文件名          | 跳过 casscf 和 qgprop 时，用于读取数据的输入文件名（不含扩展名，可选）|
| `HESSIAN`          | 文件名          | Hessian 文件名                                |
| `temperature`      | 起始值, 终止值, 步长| 温度的起始值、终止值及步长（K）           |
| `degenThresh`      | 阈值     | 简并阈值（忽略该阈值范围内的态，单位为 cm-1）|
| `doRaman`          | 'true'/'false'| 计入拉曼弛豫（始终计入 Orbach 弛豫）      |
| `gridMax`          | 数值        | 数值积分上限（仅用于拉曼过程）|
| `gridMin`          | 数值        | 数值积分下限（仅用于拉曼过程）|
| `nGrid`            | 数值        | 数值积分网格点数（仅用于拉曼过程）|
| `keepData`         | 'true'/'false'| 保留 magrelax 生成的数据，供后续运行使用    |
:::


