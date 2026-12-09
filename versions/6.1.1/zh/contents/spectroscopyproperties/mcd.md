```{index} 圆二色性, 磁圆二色性
```

(sec:spectroscopyproperties.mcd)=
# （磁）圆二色谱与吸收光谱的模拟 

(sec:spectroscopyproperties.mcd.general)=
## 程序概述

ORCA 现可在各理论水平下使用同一套实现，模拟包含自旋–轨道耦合贡献的光谱。{cite}`foglia_mcd_2022`

按照能量损失方法，态 $\tilde{P}$ 与态 $\tilde{Q}$ 之间跃迁的吸收截面可表示为：

$$\begin{split}
     \sigma_{\tilde{P}\tilde{Q} } = \frac{4 \pi^2}{c (E_{\tilde{Q} }-E_{\tilde{P} }) } |T_{\tilde{P}\tilde{Q} }|^2,
\end{split}$$

其中，c 为光速；$E_{\tilde{P} }$ 和 $E_{\tilde{Q} }$ 分别为态 ${\tilde{P} }$ 和 ${\tilde{Q} }$ 的能量；$T_{{\tilde{P} }{\tilde{Q} }}$ 为态 ${\tilde{P} }$ 与 ${\tilde{Q} }$ 之间的跃迁矩，其计算表达式取决于所采用的近似。

在光与物质相互作用的偶极近似下，跃迁矩具有如下形式：

$$\begin{split}
     T_{{\tilde{P} }{\tilde{Q} }} =& { \sum_{i=1}^N  \bra{{\tilde{P} }}
     \mathcal{E} \cdot \hat{\textbf{p} }_i
     %
     \ket{{\tilde{Q} }} }, \\
\end{split}$$

其中，对所有电子 $i$ 求和；$\hat{\textbf{p} }_i$ 为线动量算符，$\mathcal{E}$ 为入射光的偏振矢量。

要计入跃迁中的全部电学和磁学机制，须使用完整的场–物质相互作用算符（FFMIO），由此得到跃迁矩的表达式 {eq}`eqn:exactTM`。

$$\begin{split}
     T_{{\tilde{P} }{\tilde{Q} }} =& \frac{e}{m_e} \sum_{i=1}^N  \bra{{\tilde{P} }}
     \mathcal{E} \cdot \Big[     e^{i\textbf{k}\cdot \hat{\textbf{r} }_i }
     %\textbf{\hat{r}_i} }
     %
     \hat{\textbf{p} }_i \Big]\ket{{\tilde{Q} }}
     %
\end{split}
$$ (eqn:exactTM)

其中，$\hat{r}_i$ 为第 i 个电子的位置算符，$\textbf{k}$ 为沿光传播方向的波矢，其模与波长的关系为 $\lambda = 2 \pi / |\textbf{k}|$。

对于可自由转动的分子，必须考虑分子相对于入射光方向的所有可能取向。在某些情况下，例如在偶极近似下计算线偏振光的吸收时，可对取向效应作解析平均。但通常仍须选取若干分子取向进行数值积分，这些取向在式 {eq}`eqn:OrientAver` 中以 $o$ 表示。

$$\begin{split}
     <\sigma_{{\tilde{P} }{\tilde{Q} }}> = \sum_o w_o \frac{4 \pi^2}{c (E_{{\tilde{Q} }}(o)-E_{\tilde{P} }(o)) } |T_{{\tilde{P} }{\tilde{Q} }}(o)|^2
\end{split}
$$ (eqn:OrientAver)

其中，$w_o$ 为相应取向在数值求积中的权重。

本实现用于计算体系在外加磁场 B 作用下对圆偏振光的吸收。对于每个取向 $o$，磁场均通过塞曼微扰改变状态 $\tilde{P}$ 和 $\tilde{Q}$。计算结果给出左（−）、右（+）圆偏振光的吸收之差（$\Delta$f$_{osc}$），以及对应于线偏振光吸收的振子强度之和（f$_{osc}$）。分子取向由三个欧拉角 $\chi$、$\theta$ 和 $\phi$ 构成的旋转矩阵确定。其中，$\chi$ 是在垂直于外磁场方向或入射光方向的平面内的转角，对其作解析积分，而 $\theta$ 和 $\phi$ 则在网格上取值。

最后，通过 QDPT 求得状态 $\tilde{P}$ 和 $\tilde{Q}$。具体而言，将这些状态按 $\hat{H}_{0}$ 的非相对论本征态（$\{I,J\}$）展开，通过对复矩阵进行对角化得到展开系数（$d_{I\tilde{Q} }$）。该矩阵包含在 $\{I,J\}$ 基底下表示的 $\hat{H}_{0}$、SOC 和塞曼项，若所选电子结构理论实现了 SSC，还包含 SSC 项。

$$\begin{split}
    \bra{\Psi_I^{SM} }\hat{H}_{0}+\hat{H}_{SOC}+\hat{H}_{Zeeman}\ket{\Psi_J^{S'M'} }= \delta_{IJ}\delta_{SS'}\delta_{MM'}E_I^S +  \bra{\Psi_I^{SM} }\hat{H}_{SOC}+\hat{H}_{Zeeman}\ket{\Psi_J^{S'M'} }
\end{split}    
$$ (eqn:mcdqdpt)

(sec:spectroscopyproperties.mcd.example)=
## 在 TDDFT 模块中运行并分析 MCD 计算 

计算磁圆二色性（MCD）的最简输入须将关键词 DoMCD 设为 true，并给出外磁场 B 的强度（单位为高斯）。TD-DFT 模块的输入示例如下：

```{literalinclude} ../../orca_working_input/MCD.inp
:language: orca
```

该作业的输出文件给出振子强度估计值（f$_{osc}$），以及左旋与右旋圆偏振光的吸收之差（$\Delta$f$_{osc}$）：

```orca
------------------------------------------------------------------------------
           MCD Transitions via transition electric dipole moments
                B =  50000.00 Gauss  T =   300.000 K
------------------------------------------------------------------------------

                   dfosc             fosc           dfosc/fosc

 0 -> 1       -0.0000000000       0.0000000003      -0.0663180503
 0 -> 2        0.0000000000       0.0000000005       0.0000209714
 0 -> 3        0.0000000000       0.0000000003       0.0661609417
 0 -> 4       -0.0000000001       0.0000000004      -0.2991916107
 0 -> 5       -0.0000000000       0.0000000006      -0.0009270335
 0 -> 6        0.0000000001       0.0000000004       0.2984154405
 0 -> 7        0.0000000003       0.0000000008       0.3721777693
 0 -> 8       -0.0000000000       0.0000000009      -0.0002960328
 0 -> 9       -0.0000000003       0.0000000008      -0.3689867758
 0 ->10       -0.0000050986       0.1741092913      -0.0000292840
```

若各态的能量次序随分子与外磁场之间的相对取向而改变，上述结果可能不准确。为获得准确结果，须使用 `orca_mapspc` 程序对所有取向进行后处理。程序将结果保存到扩展名为 `.cis-el.dipole-length.1.mcd` 的文件中： 

```orca
orca_mapspc fur-mcd.cis-el.exact.1.mcd MCD -x050000 -x155000 -n10000 -w2000
```

本例在 50000 至 55000 cm$^{-1}$ 范围内（-x050000 -x155000）生成光谱（单位为 M$^{-1}$），取 10000 个点（-n10000），并以半高全宽为 2000 cm$^{-1}$ 的归一化高斯函数展宽（-w2000）。

设置多个 B 值即可在一次运行中完成多组 MCD 计算。还可分别将关键词 `DoDipoleVelocity` 和 `DoFullSemiClassical` 设为 true，以电偶极（ED）速度形式和 FFMIO 算符计算跃迁矩：

```{literalinclude} ../../orca_working_input/MCDfull.inp
:language: orca
```

程序在输出文件中分别列出各项设置的结果： 

```orca
------------------------------------------------------------------------------
           MCD Transitions via transition electric dipole moments
                B =  50000.00 Gauss  T =   300.000 K
------------------------------------------------------------------------------

                   dfosc              fosc            dfosc/fosc

 0 -> 1       -0.0000000000       0.0000000003      -0.0663180503
 .
 .
 .
 ------------------------------------------------------------------------------
           MCD Transitions via transition velocity dipole moments
                B =  50000.00 Gauss  T =   300.000 K
------------------------------------------------------------------------------

                   dfosc              fosc            dfosc/fosc

 0 -> 1       -0.0000000001       0.0000000013      -0.0477214281
.
.
.

------------------------------------------------------------------------------
           MCD Transitions via full Semi-classical formulation
                B =  50000.00 Gauss  T =   300.000 K
------------------------------------------------------------------------------

                   dfosc              fosc            dfosc/fosc

 0 -> 1       -0.0000000001       0.0000000016      -0.0731029604
.
.
.
```

后处理结果保存在扩展名为 `.cis-el.dipole-length.1.mcd`、`.cis-el.dipole-vel.1.mcd` 和 `.cis-el.exact.1.mcd` 的文件中。

$\textbf{NOTE:}$ 需要强调的是，计算所得的 $\Delta$f$_{osc}$ 对应于所选跃迁矩下左、右圆偏振光的吸收之差。对于两种 ED 近似，$\Delta$f$_{osc}$ 均对应于 MCD 信号。选用 FFMIO 时，得到的是自然圆二色性与磁致圆二色性之和。若在 FFMIO 方案下只需 MCD 光谱，则须另将 B 设为 0.0，计算并扣除自然圆二色性。

(sec:spectroscopyproperties.mcd.modules)=
## 在其他模块中运行 MCD 计算
```{index} MCD 关键词
```

STEOM-CCSD、CAS、ROCIS 和 MRCI 等其他模块也可进行 MCD 计算。所用关键词与上述 TDDFT 模块相同，输入文件示例如下。 

```orca
%mrci
     DoDipoleLength true
     DoDipoleVelocity true
     DoFullSemiClassical true
     Soc
          DoSoc true
          DoMCD true
          B 50000.0
     end
end
```

```orca
%casscf
     DoDipoleLength true
     DoDipoleVelocity true
     DoFullSemiClassical true
     rel 
          DoSoc true
          DoMCD true
          B 50000.0
     end
end
```

```orca
%rocis
  DoDipoleLength true
  DoDipoleVelocity true
  DoFullSemiClassical true
  rel
   DoSOC true
   DoMCD true
   B 50000.0
  end
end
```

```orca
%mdci
     DoSOC true
     DoMCD true
     DoDipoleLength true
     DoDipoleVelocity true
     B 50000.0
end
```

请注意，计算 MCD 时，必须准确描述跃迁矩以及计算塞曼微扰所需的角动量。因此，用户须据此选择合适的电子结构方法。

(sec:spectroscopyproperties.mcd.keywordlist)=
## 相关关键词列表

```orca
%selected module
  DoMCD false         # Enables the use of the MCD module
  DoDipoleVelocity true # Use the electric dipolar velocity formulation 
                        # for the light-matter interaction
  DoFullSemiClassical false  # Use the full semiclasical ligth-matter
                             # interaction transition moments
  MCDGridtype 1      # Grid for the molecular orientational average
                            # 1 = Lebedev grid (default)
                            # 2 = Regular grid
  MCDLebedev 14    # Number of points if Lebedev grid is selected
                   # 6, 12, 14(default), 26, 50, 110, 194, 302, 434, 590, 770
  NPOINTSPHI 10    # Number of points for phi angle if regular grid is selected
  NPOINTSTHETA 10  # Number of points for theta angle if regular grid is selected
  B 3000.0          # Magnetic field in Gauss
  Temperature 300.0 # Self-explanatory. One temperature must be defined 
                    # for each B value 
end
```
