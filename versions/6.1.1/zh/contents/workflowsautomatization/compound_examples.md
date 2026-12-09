(sec:workflowsautomatization.compound_examples)=
# Compound 示例

(sec:workflowsautomatization.compound_examples.introduction)=
## 引言

Compound 脚本库见 https://github.com/ORCAQuantumChemistry/CompoundScripts 。

(sec:workflowsautomatization.compound_examples.HelloWorld)=
## 你好，世界

**说明**

这是最简单的脚本，却展示了 *Compound* 的一个重要特点：它可以在不启动常规 ORCA 计算的情况下驱动其他任务。本例的任务只是输出一条消息。

**文件名**

helloWorld.inp

**脚本**
```{literalinclude} ../../orca_working_input//compound_library_examples/helloWorld.inp
:language: orca
```


## 依次运行多个作业

**说明**

ORCA 的 *'New_Job'* 功能将在未来弃用，应停止使用。本例展示了如何用 *Compound* 依次运行一系列计算。

**文件名**

replaceNewJob.inp

**脚本**
```{literalinclude} ../../orca_working_input//compound_library_examples/replaceNewJob.inp
:language: orca
```

**注释**

从 *Compound* 的用法来看，这个脚本还可以写得更紧凑、清晰且通用。此处只为说明，如何用 *Compound* 替换旧版 ORCA 计算中即将弃用的 *'New_Job'* 功能。 

## 高精度总能量计算

**说明**

本脚本采用 N. J. DeYonker、T. R. Cundari 和 A. K. Wilson 在 J. Chem. Phys. 124, 114104 (2006) 中发表的方案，计算高精度的分子总能量。

**文件名**

ccCA_CBS_2.cmp

**脚本**
```{literalinclude} ../../orca_working_input//compound_library_examples/replaceNewJob.inp
:language: orca
```

**注释**

值得注意的是，该方案直接对总能量进行外推，没有分别外推 HF 能量和相关能。

## 扫描
**说明**

这是一维几何扫描的示例脚本，扫描坐标设为 Ne-Ne 核间距，可按具体需要修改。

**文件名**

scan_1D_1M_1P.cmp

**脚本**
```{literalinclude} ../../orca_working_input//compound_library_examples/scan_1D_1M_1P.cmp
:language: orca
```

**注释**

脚本中的两个变量 *removeFiles* 和 *DoPython* 值得注意。若将前者设为 *true*，计算结束后脚本会调用系统命令删除不再需要的文件。若将 *DoPython* 设为 *true*，脚本会读取生成的 *.csv* 文件，写出用于绘制结果的 *Python* 脚本，然后运行该脚本生成图形。


## 极化率的数值计算


**说明**

本脚本通过施加电场的单点能计算，以数值方法求取分子的极化率。 

**文件名**

numericalPolarizability.cmp

**脚本**
```{literalinclude} ../../orca_working_input//compound_library_examples/numericalPolarizability.cmp
:language: orca
```

**注释**

本例还使用了 *Compound* 提供的线性代数函数 *diagonalize*。

(sec:workflowsautomatization.compound_examples.iterativeopt)=
## 迭代优化
**说明**

本脚本先优化几何结构，再计算频率。如果出现虚频，就根据 Hessian 矩阵调整几何结构并重新优化。

**文件名**

iterativeOptimization.cmp

**脚本**
```{literalinclude} ../../orca_working_input//compound_library_examples/iterativeOptimization.cmp
:language: orca
```

## 梯度外推

**说明**

本脚本以两点外推法分别外推分子梯度中的 Hartree-Fock 部分和电子相关部分，从而可以利用外推所得的梯度进行几何优化。

**文件名**

gradientExtrapolation.cmp

**脚本**
```{literalinclude} ../../orca_working_input/compound_library_examples/gradientExtrapolation.cmp
:language: orca
```

**注释**

## 采用 BSSE 校正梯度的几何优化

**说明**

本脚本用经过基组重叠误差（BSSE）校正的梯度优化分子几何结构。其中的关键步骤是调用第二个脚本来计算经过 BSSE 校正的梯度。 

**文件名**

BSSEOptimization.cmp

**脚本**
```{literalinclude} ../../orca_working_input/compound_library_examples/BSSEOptimization.cmp
:language: orca
```

**注释**

初始结构中应包含幽灵原子。

## 伞式翻转脚本 
**说明**

本脚本计算 NH_3 伞式翻转的势能，并确定势能面上极小点和极大点的位置。

**文件名**

Umbrella.cmp

**脚本**
```{literalinclude} ../../orca_working_input/compound_library_examples/Umbrella.cmp
:language: orca
```

## 多参考计算
**说明**

本脚本计算自由原子的电子密度，并据此建立原子电子密度库。

**文件名**

atomDensities.inp

**脚本**
```{literalinclude} ../../orca_working_input/compound_library_examples/atomDensities.inp
:language: orca
```

**注释**

值得注意的是，脚本会根据所选原子采用不同的计算方法：一种是进行 CASSCF 计算，给出电子数、根数等参数；另一种是进行简单的 Hartree-Fock 计算。


## GoTo
**说明**

本简例演示如何在 *Compound* 中使用 *GoTo* 命令。

**文件名**

goTo_Example.inp

**脚本**
```{literalinclude} ../../orca_working_input/compound_library_examples/goTo_Example.inp
:language: orca
```
