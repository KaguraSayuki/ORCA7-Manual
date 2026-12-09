(sec:workflowsautomatization.compound_detailed)=
# Compound 详解
本节详细介绍 Compound 的用法。 
## 命令

下面列出 *Compound* 中可用的全部命令。

**--------------------------------- 数据集相关命令 --------------------------------**

-   Dataset（{ref}`sec:workflowsautomatization.compound_detailed.commands.dataset.declaration`）

-   MakeReferenceFromDir({ref}`sec:workflowsautomatization.compound_detailed.commands.dataset.makeReferenceFromDir`)
    
-   Print（{ref}`sec:workflowsautomatization.compound_detailed.commands.dataset.print`）

**------------------------------ 文件处理 -----------------------------**
-   CloseFile ({ref}`sec:workflowsautomatization.compound_detailed.commands.closeFile`)

-   OpenFile ({ref}`sec:workflowsautomatization.compound_detailed.commands.openFile`)

**------------------------------- *For* 循环 -------------------------------**
-   Break（{ref}`sec:workflowsautomatization.compound_detailed.commands.break`）

-   Continue（{ref}`sec:workflowsautomatization.compound_detailed.commands.continue`）

-   EndFor ({ref}`sec:workflowsautomatization.compound_detailed.commands.endfor`)

-   For（{ref}`sec:workflowsautomatization.compound_detailed.commands.for`）


**-------------------------------- 几何结构 -------------------------------**

-   Geometry（{ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`）

-   BohrToAngs({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.BohrToAngs`)
   
-   CreateBSSE（{ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.createBSSE`）

-   CreateFragments({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.createFragments`)
  
-   DisplaceAtom({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.displaceAtom`)
  
-   FollowNormalMode({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.followNormalMode`)
     
-   GetAngle({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getAngle`)
   
-   GetAtomicNumbers({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getAtomicNumbers`)

-   GetBondDistance({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getBondDistance`)
  
-   GetCartesians({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getCartesians`)

-   GetGhostAtoms({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getGhostAtoms`)   
   
-   GetNumOfAtoms({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getNumOfAtoms`)

-   MoveAtomToCenter({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.moveAtomToCenter`)   
   
-   Read（{ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.read`）

-   RemoveAtoms({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.removeAtoms`)
   
-   RemoveElements({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.removeElements`)
      
-   WriteXYZFile（{ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.writeXYZFile`）

**-------------------------------- GOAT 相关命令 -------------------------------**

-   GOAT({ref}`sec:workflowsautomatization.compound_detailed.commands.goat`)

-   Get_Energy ({ref}`sec:workflowsautomatization.compound_detailed.commands.goat.getEnergy`)
  
-   Get_Num_Of_Geometries ({ref}`sec:workflowsautomatization.compound_detailed.commands.goat.getNumOfGeometries`)
  
-   ParseEensembleFfile ({ref}`sec:workflowsautomatization.compound_detailed.commands.goat.parseEnsembleFile`)
    
-   Set_Basename ({ref}`sec:workflowsautomatization.compound_detailed.commands.goat.setBasename`)

-   Print（{ref}`sec:workflowsautomatization.compound_detailed.commands.goat.print`）
  
-   WriteXYZFile（{ref}`sec:workflowsautomatization.compound_detailed.commands.goat.writeXYZFile`）  

**------------------------------ *If* 块 ------------------------------**

-   If（{ref}`sec:workflowsautomatization.compound_detailed.commands.if`）

**---------------------------- 线性代数 ----------------------------**

-   Diagonalize（{ref}`sec:workflowsautomatization.compound_detailed.commands.linAlgegra.diagonalize`）

-   InvertMatrix({ref}`sec:workflowsautomatization.compound_detailed.commands.linAlgegra.invertMatrix`)  
 
-   Mat_p_Mat({ref}`sec:workflowsautomatization.compound_detailed.commands.linAlgegra.Mat_p_Mat`)     
   
-   Mat_x_Mat({ref}`sec:workflowsautomatization.compound_detailed.commands.linAlgegra.Mat_x_Mat`)  

-   Mat_x_Scal({ref}`sec:workflowsautomatization.compound_detailed.commands.linAlgegra.Mat_x_Scal`) 

**--------------------------- ORCA 计算 ---------------------------**

-   Basenames（{ref}`sec:workflowsautomatization.compound_detailed.commands.orca.basenames`）

-   ReadMOs（{ref}`sec:workflowsautomatization.compound_detailed.commands.orca.readMOs`） 

**----------------------------- 程序流程控制 -----------------------------**

-   Abort（{ref}`sec:workflowsautomatization.compound_detailed.commands.abort`）

-   End（{ref}`sec:workflowsautomatization.compound_detailed.commands.end`）

-   EndRun ({ref}`sec:workflowsautomatization.compound_detailed.commands.endrun`)

-   GoTo ({ref}`sec:workflowsautomatization.compound_detailed.commands.goto`)

**--------------------------- 性质文件 ----------------------------**

-   GetNumOfInstances({ref}`sec:workflowsautomatization.compound_detailed.commands.propertyFile.getNumOfInstances`) 
   
-   ReadProperty({ref}`sec:workflowsautomatization.compound_detailed.commands.propertyFile.readProperty`) 

**-------------------------- 字符串处理 --------------------------**

-   GetBasename ({ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.getBasename`)

-   GetChar ({ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.getChar`)
  
-   GetSuffix ({ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.getSuffix`)
  
-   Print（{ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.print`）
   
-   Write2File（{ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.write2file`）
   
-   Write2String（{ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.write2string`）

**--------------------------------- 计算步骤 ---------------------------------**

-   &
    ({ref}`sec:workflowsautomatization.compound_detailed.commands.ampersand`)

-   Alias（{ref}`sec:workflowsautomatization.compound_detailed.commands.alias`）

**----------------------------- 计时器 ------------------------------------**

- Timer（{ref}`sec:workflowsautomatization.compound_detailed.commands.timerrelated.timer`）

- Last（{ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.last`）

- Reset（{ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.reset`）

- Start（{ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.start`）

- Stop（{ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.stop`）

- Total（{ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.total`）

**--------------------------- 变量 ----------------------------------**

-  变量（{ref}`sec:workflowsautomatization.compound_detailed.commands.variables.general`）

-  变量赋值（{ref}`sec:workflowsautomatization.compound_detailed.commands.variables.assignement`）

-  变量声明（{ref}`sec:workflowsautomatization.compound_detailed.commands.variables.declaration`）

-  变量函数（{ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions`）

-  变量与 With（{ref}`sec:workflowsautomatization.compound_detailed.commands.variables.with`）

-  GetBool() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getBool` 

-  GetDim1() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getDim1` 

-  GetDim2() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getDim2` 

-  GetDouble() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getDouble` 

-  GetInteger() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getInteger` 

-  GetSize() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getSize` 

-  GetString() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getString` 

-  PrintMatrix() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.printMatrix` 

-  Write2File（{ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.write2file`）

-  Write2String（{ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.write2string`）


(sec:workflowsautomatization.compound_detailed.commands.ampersand)=
### &

在 Compound 块中，*&* 有特殊含义。在 *NewStep* 至 *StepEnd* 块内使用该符号，即可引用块外定义的变量。字符串变量和数值变量均可使用。

**语法：**

**&{*变量*}**

**示例**

```{literalinclude} ../../orca_working_input/ORCA_Test_0958.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.abort)=
### Abort
*Abort* 用于立即退出程序。
**语法：**\
Abort;\
**也可写作：**\
Abort

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_abort.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.alias)=
### Alias

*Alias* 用一个更易辨认的字符串代替整数编号。执行多次计算时，步骤编号可能变得难以辨认，这时别名尤其有用。在 Step_End 命令之后使用 Alias_Step，即可将刚完成的计算步骤编号与指定名称关联。

**语法：**\
Alias $name$;\
**也可写作：**\
Alias $name$\
**示例：**

```{literalinclude} ../../orca_working_input/0960.cmp
:language: orca
```
:::{note}
**Alias** 命令末尾的分号 `;` 可省略。
:::


(sec:workflowsautomatization.compound_detailed.commands.orca.basenames)=
### Basenames
每次使用 *NewStep* 时，*Compound* 都会自动创建变量 *Basenames*，用于保存该步骤的名称。计算运行期间可通过此变量取回步骤名称。它实际上是一个向量，其中下标为 0 的元素对应于执行任何 *new_step* 命令之前的主计算。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_basenames.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.break)=
### Break
在 *For* 循环（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.for`）中，可用 *Break* 在满足特定条件时退出循环。语法如下：


**语法：**\
*For* *variable* *From* *Start value* *To* *End value* *Do*\
*commands*\
**break ;**\
*commands*\
*EndFor;*

**注意** *break* 和 *break;* 两种写法均有效。 

break 将循环索引设为允许的最后一个值，然后跳转到 *EndFor*（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.endfor`）。

**示例：**
```{literalinclude} ../../orca_working_input/ORCA_Test_1796.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.closeFile)=
### CloseFile

在 *Compound* 中，用 *openFile* 命令（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.openFile`）打开的文件必须用 *closeFile* 命令关闭。

**语法：**\
*closeFile*(file);

*file* 是 *openFile* 命令创建的文件指针。示例见 {ref}`sec:workflowsautomatization.compound_detailed.commands.openFile` 段。

(sec:workflowsautomatization.compound_detailed.commands.continue)=
### Continue
在 *For* 循环（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.for`）中，可用 *Continue* 跳过当前迭代，进入下一次迭代。语法如下：


**语法：**\
*For* *variable* *From* *Start value* *To* *End value* *Do*\
*commands*\
**continue ;**\
*commands*\
*EndFor;*

**注意** *continue* 和 *continue;* 两种写法均有效。 

continue 会直接跳转到 *EndFor*（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.endfor`）。

**示例：**
```{literalinclude} ../../orca_working_input/ORCA_Test_1797.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.dataset.declaration)=
### Dataset

*Compound* 提供 *Dataset* 对象，可以像普通变量一样操作，其类型为“*compDataset*”。数据集变量与普通变量的一个重要区别在于声明方式。普通变量可按如下方式声明：
```orca
Variable x;
```
数据集则必须显式声明其类型。数据集声明的语法如下：

**语法：**
```orca
Dataset mySet;
```

**注意** 每行只能声明一个数据集。


下列函数可用于 *Dataset* 对象。 

-   MakeReferenceFromDir({ref}`sec:workflowsautomatization.compound_detailed.commands.dataset.makeReferenceFromDir`)
   
-   Print（{ref}`sec:workflowsautomatization.compound_detailed.commands.dataset.print`）


**示例：**
```{literalinclude} ../../orca_working_input/compound_example_dataset_declaration.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.dataset.makeReferenceFromDir)=
### D.MakeReferenceFromDir

*MakeReferenceFromDir* 命令作用于数据集对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.dataset.declaration`），根据当前目录中的 xyz 文件创建 JSON 格式的参考文件。**注意**：默认情况下，所有体系的电荷均设为 0，自旋多重度均设为 1。

**语法：**\
*mySet.MakeReferenceFromDir(dirName);*

参数与返回值说明：

- *mySet* 是已声明的数据集对象。

- *dirName* 是目录名，该目录中应包含 xyz 文件。 


**示例：**
```{literalinclude} ../../orca_working_input/compound_example_dataset_makeReferenceFromDir.inp
:language: orca
```


(sec:workflowsautomatization.compound_detailed.commands.dataset.print)=
### D.Print

*Print* 命令作用于数据集对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.dataset.declaration`），输出该对象的全部详细信息。

**语法：**\
*mySet.Print();*

参数与返回值说明：

- *mySet* 是已声明的数据集对象。


**示例：**
```{literalinclude} ../../orca_working_input/compound_example_dataset_declaration.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.linAlgegra.diagonalize)=
### Diagonalize
*Compound* 支持矩阵代数运算，其中一项是矩阵对角化。待对角化的矩阵**必须是对称方阵**。请注意，对角化只使用矩阵的上三角部分。运算成功后，函数返回矩阵的本征矢量和本征值。

**语法：**\
*A.Diagonalize(eigenValues, eigenVectors);*

参数与返回值说明：

- *A:* 待对角化的矩阵。
- *eigenValues:* 包含本征值的向量。
- *eigenVectors:* 由原矩阵的本征矢量构成的方阵。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_linAlgebra_diagonalize.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.end)=
### End
除非使用 *EndRun* 命令（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.endrun`），否则每个 Compound 脚本都必须以 *End* 命令结束。*Compound* 执行完脚本后，会将控制权交还给 ORCA 的常规输入读取程序。ORCA 会继续解析 *Compound* 块之后的输入，但不会运行任何计算。

(sec:workflowsautomatization.compound_detailed.commands.endrun)=
### EndRun
也可使用 *EndRun* 代替 *End* 命令（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.endrun`）来结束 *Compound* 脚本的执行。*EndRun* 与 *end* 的区别在于，*EndRun* 会忽略 *Compound* 块之后的全部内容，从而更便于使用 *Compound* 运行完整的工作流程。

(sec:workflowsautomatization.compound_detailed.commands.endfor)=
### EndFor

所有 *For* 循环（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.for`）都必须以 *EndFor* 结束。语法及示例见 *For* 一节（{ref}`sec:workflowsautomatization.compound_detailed.commands.for`）。

**注意** *EndFor* 和 *EndFor;* 两种写法均可。

(sec:workflowsautomatization.compound_detailed.commands.for)=
### For

*For* 循环用于执行重复任务，语法如下：

**语法：**

**For** *变量* **From** *起始值* **To** *终止值* **Do**

*命令*

**EndFor** 或 **EndFor;**

*Variable* 应使用尚未定义的变量名。 *Start value* 和 *End value* 分别给出 *variable* 的起始值和终止值。两者可以是数值、预先定义的变量或这些变量的函数，唯一要求是取值必须为**整数**。循环从起始值执行至 *End value*，包含终止值本身。

**示例：**

```{literalinclude} ../../orca_working_input/0977.cmp
:language: orca
```


(sec:workflowsautomatization.compound_detailed.commands.geometry)=
### 几何结构

*Compound* 提供 *Geometry* 对象，可像普通变量一样操作，类型为“*compGeometry*”。几何结构变量与普通变量的一个重要区别在于声明方式。普通变量可以这样声明：
```
Variable myGeom;
```
几何结构变量则必须显式声明其类型。声明语法如下：

**语法：**
```
Geometry myGeom;

Geometry myGeom1, myGeom2;
```

第二种写法可在同一行定义两个几何结构对象。

下列函数可作用于 *Geometry* 对象。 

-   BohrToAngs({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.BohrToAngs`)
-   CreateBSSE（{ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.createBSSE`）
-   CreateFragments({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.createFragments`)
-   DisplaceAtom({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.displaceAtom`)
-   FollowNormalMode ({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.followNormalMode`)
-   GetAngle({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getAngle`)
-   GetAtomicNumbers({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getAtomicNumbers`)
-   GetBondDistance({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getBondDistance`)
-   GetCartesians({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getCartesians`)
-   GetGhostAtoms({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getGhostAtoms`)   
-   GetNumOfAtoms({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.getNumOfAtoms`)
-   MoveAtomToCenter({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.moveAtomToCenter`)
-   Read（{ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.read`）
-   RemoveAtoms({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.removeAtoms`)
-   RemoveElements({ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.removeElements`)
-   WriteXYZFile（{ref}`sec:workflowsautomatization.compound_detailed.commands.geometry.writeXYZFile`）
   
(sec:workflowsautomatization.compound_detailed.commands.geometry.BohrToAngs)=
### G.BohrToAngs
*BohrToAngs* 命令作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`），将已加载结构的坐标单位从玻尔换算为埃。具体做法是将各坐标乘以 *0.529177249*。 

**语法：**\
*myGeom.BohrToAngs();*

参数与返回值说明：

- *myGeom* 是已载入几何结构的对象。


**示例：**
```{literalinclude} ../../orca_working_input/compound_example_geometry_BohrToAngs.inp
:language: orca
```


(sec:workflowsautomatization.compound_detailed.commands.geometry.createBSSE)=
### G.CreateBSSE

*CreateBSSE* 命令作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`）。如果对象含有*幽灵原子*，*CreateBSSE* 将创建以下五个文件：
- myFilename_FragmentA.xyz
- myFilename_MonomerA.xyz
- myFilename_FragmentB.xyz
- myFilename_MonomerB.xyz
- myFilename_Total.xyz

**语法：**\
*myGeom.CreateBSSE(filename=myFilename);*

参数与返回值说明：

- *myGeom* 是已载入几何结构的对象。

- *filename* 是生成文件所用的主文件名。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_geometry_createbsse.inp
:language: orca
```

**注意** 这些文件以 XYZ 格式保存几何结构，坐标单位为**玻尔**。

(sec:workflowsautomatization.compound_detailed.commands.geometry.createFragments)=
### G.CreateFragments

*CreateBSSE* 命令作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`）。如果对象含有*幽灵原子*，*CreateBSSE* 将创建以下五个文件：
- myFilename_FragmentA.xyz
- myFilename_MonomerA.xyz
- myFilename_FragmentB.xyz
- myFilename_MonomerB.xyz
- myFilename_Total.xyz

**语法：**\
*myGeom.CreateBSSE(filename=myFilename);*

参数与返回值说明：

- *myGeom* 是已载入几何结构的对象。

- *filename* 是生成文件所用的主文件名。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_geometry_createbsse.inp
:language: orca
```

**注意** 这些文件以 XYZ 格式保存几何结构，坐标单位为**玻尔**。

(sec:workflowsautomatization.compound_detailed.commands.geometry.followNormalMode)=
### G.FollowNormalMode

*FollowNormalMode* 命令作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`），使已加载结构中的原子沿选定的简正振动模式发生位移。

**语法：**\
*myGeom.FollowNormalMode(vibrationSN=myVibration, [ScalingFactor=myScalingFactor]);*

参数与返回值说明：

- *myGeom* 是已载入几何结构的对象。

- *vibrationSN* 是振动模式的序号。 **注意** 振动模式从 1 开始编号。

- *scalingFactor* 是简正振动模式的缩放因子，为可选参数。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_geometry_followNormalMode.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.geometry.displaceAtom)=
### G.DisplaceAtom
*DisplaceAtom* 函数作用于几何结构对象，通过改变笛卡尔坐标移动当前结构中的指定原子。位移单位为玻尔。

**语法：**

*res = geom.DisplaceAtom(atomID, dx, dy, dz)*

参数与返回值说明：

*geom* 是已载入的几何结构对象。

*atomID* 为待移动原子的索引，从 0 开始计数。

*dx* 是沿 x 轴的位移，单位为玻尔。

*dy* 是沿 y 轴的位移，单位为玻尔。

*dz* 是沿 z 轴的位移，单位为玻尔。

**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_displaceAtom.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.geometry.getAngle)=
### G.GetAngle
*GetAngle* 函数作用于几何结构对象，返回三个原子所成的角，单位为**度**。

**语法：**

*res = geom.GetAngle(atomA, atomB, atomC)*

参数与返回值说明：

*res* 为 atomA、atomB 和 atomC 三个原子所成的角。

*geom* 是已载入的几何结构对象。

*atomA* 为 atomA 在结构中的索引。

*atomB* 为 atomB 在结构中的索引。

*atomC* 为 atomC 在结构中的索引。

**注意** 原子的排列顺序会影响结果。


**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_getAngle.inp
:language: orca
```


(sec:workflowsautomatization.compound_detailed.commands.geometry.getAtomicNumbers)=
### G.GetAtomicNumbers
*GetAtomicNumbers* 函数作用于几何结构对象，返回一个数组，其中依次保存当前结构中各原子对应元素的原子序数。

**语法：** *atomNumbers = geom.GetAtomicNumbers()*

*atomNumbers* 是用于接收各原子序数的变量。

*geom* 是须事先载入的几何结构对象。

**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_GetAtomicNumbers.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.geometry.getBondDistance)=
### G.GetBondDistance
*GetBondDistance* 函数作用于几何结构对象，返回两个原子之间的距离，单位为**玻尔**。

**语法：**

*res = geom.GetBondDistance(atomA, atomB)*

参数与返回值说明：

*res* 为 atomA 和 atomB 两原子之间的距离。

*geom* 是已载入的几何结构对象。

*atomA* 为 atomA 在结构中的索引。

*atomB* 为 atomB 在结构中的索引。

**注意** 索引从 0 开始。


**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_getBondDistance.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.geometry.getCartesians)=
### G.GetCartesians

函数 *GetCartesians* 作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`），返回 x、y、z 笛卡尔坐标。返回的坐标始终以**玻尔**为单位。

**语法：**

*coords = geom.GetCartesians()*

参数与返回值说明：

*coords*：形状为 (*nAtoms*,3) 的数组，保存以**玻尔**为单位的笛卡尔坐标。

*geom*：已载入的几何结构对象。


**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_GetCartesians.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.geometry.getGhostAtoms)=
### G.GetGhostAtoms   
函数 *GetGhostAtoms* 作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`），返回长度为 nAtoms 的向量。每个分量对应一个原子，若为幽灵原子则取 -1，否则取该元素的原子序数。

**语法：**

*ghostAtoms = geom.GetGhostAtoms()*

参数与返回值说明：

*ghostAtoms*：形状为 (*nAtoms*,1) 的整数向量。幽灵原子记为 -1，其他原子记为该元素的原子序数。

*geom*：已载入的几何结构对象。

**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_getGhostAtoms.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.geometry.getNumOfAtoms)=
### G.GetNumOfAtoms

*GetNumOfAtoms* 返回整数，表示当前几何结构的原子数。

**语法：**

*res = geom.GetNumOfAtoms();*

参数与返回值说明：

*res* 为返回的原子数。

*geom* 为所用几何结构变量的名称（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`）。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_geometry_getNumOfAtoms.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.geometry.moveAtomToCenter)=
### G.MoveAtomToCenter

函数 *MoveAtomToCenter* 作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`），平移笛卡尔坐标，使选定原子位于 (0.0 0.0 0.0)。

**语法：**

*geom.MoveAtomToCenter(atom serial nubmer);*

参数与返回值说明：

*geom*：已载入的几何结构对象。

*atom serial number*：原子在几何结构中的序号。


**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_MoveAtomToCenter.inp
:language: orca
```
**注意**：原子编号**从 0 开始**，即第一个原子的编号为 0，而非 1！


(sec:workflowsautomatization.compound_detailed.commands.geometry.read)=
### G.Read

函数 *Read* 作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`），从先前某一步对应的性质文件中读取几何结构。

**语法：**

*geom.Read([stepID=myStepID], propertySN=myPropertySN)*

参数与返回值说明：

*geom*：将被更新的几何结构对象。

*stepID*：要读取几何结构的步骤编号。若省略，则读取前一步。

*propertySN*：所需几何结构在性质文件中的序号。若省略，则读取最后一个可用结构。

**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_read.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.geometry.removeAtoms)=
### G.RemoveAtoms

函数 *RemoveAtoms* 作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`）。它接受一个原子列表，从已加载的结构中移除所列原子，然后更新几何结构对象。

**语法：**

*geom.RemoveAtoms(atom1, atom2, ...);*

参数与返回值说明：

*geom*：已载入的几何结构对象。

*atom1, atom2, ...*：待删除原子在几何结构中的序号。


**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_RemoveAtoms.inp
:language: orca
```
**注意**：原子编号**从 0 开始**，即第一个原子的编号为 0，而非 1！

(sec:workflowsautomatization.compound_detailed.commands.geometry.removeElements)=
### G.RemoveElements

函数 *RemoveElements* 作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`），从已加载的结构中移除原子序数在给定列表中的所有原子。

**语法：**

*geom.RemoveElements(atomNumber1, atomicNumber2, ...);*

参数与返回值说明：

*geom*：已载入的几何结构对象。

*atomicNumber1, atomicNumber2, ...*：要从当前几何结构中删除的元素的原子序数。


**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_RemoveElements.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.geometry.writeXYZFile)=
### G.WriteXYZFile

函数 *WriteXYZFile* 作用于几何结构对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry`），将当前对象的坐标写入磁盘上的 xyz 文件。默认以**埃**为单位写入坐标。 

**语法：**

*res = geom.WriteXYZFile(filename=myFilename, [useBohr=True/False])*

参数与返回值说明：

*res*：整数返回值。执行成功时返回 '0'。

*myFilename* 为保存坐标的文件名。

*useBohr*：可选布尔参数，取值为 "True" 或 "False"，默认为 "False"。

*geom*：已载入的几何结构对象。

**注意：** 默认单位已更改。现在默认以埃为单位写出 xyz 文件。新增参数 UseBohr，默认为 "False"；设为 "True" 时以玻尔为单位保存几何结构。

**示例：**

```{literalinclude} ../../orca_working_input/compound_example_geometry_WriteXYZ.inp
:language: orca
```



(sec:workflowsautomatization.compound_detailed.commands.goat)=
### GOAT

*Compound* 提供 *GOAT* 对象，可像普通变量一样操作，其类型为“*compGOAT*”。GOAT 对象与普通变量的一个重要区别在于声明方式。普通变量可按如下方式声明：
```
Variable myGoat;
```
GOAT 对象则必须显式声明其类型。声明语法如下：

**语法：**
```
GOAT myGoat;
```

下列函数可作用于 *Geometry* 对象。 

-   Get_Energy ({ref}`sec:workflowsautomatization.compound_detailed.commands.goat.getEnergy`)

-   Get_Num_Of_Geometries ({ref}`sec:workflowsautomatization.compound_detailed.commands.goat.getNumOfGeometries`)

-   ParseEensembleFile ({ref}`sec:workflowsautomatization.compound_detailed.commands.goat.parseEnsembleFile`)

-   Set_Basename ({ref}`sec:workflowsautomatization.compound_detailed.commands.goat.setBasename`)

-   Print（{ref}`sec:workflowsautomatization.compound_detailed.commands.goat.print`）

-   WriteXYZFile（{ref}`sec:workflowsautomatization.compound_detailed.commands.goat.writeXYZFile`）  

**示例：**

```{literalinclude} ../../orca_working_input/compound_example_goat.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.goat.getEnergy)=
### Goat.Get_Energy

函数 *Get_Energy* 作用于 GOAT 对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`），以双精度浮点数返回指定结构的能量。

**语法：**

*res = myGoat.Get_Energy(geomID=myGeomID)*

参数与返回值说明：

*res*：双精度浮点数，表示指定结构的能量。

*myGoat* 为已加载的 GOAT 对象，即已解析过系综文件的对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat.parseEnsembleFile`）。

*myGeomID*：所需结构的编号，从 1 开始。 


**示例：**

  示例见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`


(sec:workflowsautomatization.compound_detailed.commands.goat.getNumOfGeometries)=
### Goat.Get_Num_Of_Geometries

函数 *Get_Num_Of_Geometries* 作用于 GOAT 对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`），以整数返回当前 *GOAT* 对象中的结构数。

**语法：**

*res = myGoat.Get_Num_Of_Geometries()*

参数与返回值说明：

*res*：整数，表示当前 *GOAT* 对象中的结构数。

*myGoat* 为已加载的 GOAT 对象，即已解析过系综文件的对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat.parseEnsembleFile`）。

**示例：**

  示例见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`

(sec:workflowsautomatization.compound_detailed.commands.goat.parseEnsembleFile)=
### Goat.ParseEnsembleFile

函数 *ParseEnsembleFile* 作用于 GOAT 对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`）。它读取 GOAT 计算生成的系综文件，并用其中的各个几何结构及其对应能量更新当前 *GOAT* 对象。

**语法：**

*res = geom.ParseEnesembleFile(filename=myFilename)*

参数与返回值说明：

*res*：整数返回值。执行成功时返回 '0'。

*myFilename* 为保存坐标的文件名。

*myGoat*：已载入的 GOAT 对象。


**示例：**

  示例见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`

**注意：** 旧语法 Parse_Ensemble_File 仍然兼容，但今后将弃用，请避免使用。

(sec:workflowsautomatization.compound_detailed.commands.goat.setBasename)=
### Goat.Set_Basename

函数 *Set_Basename* 作用于 GOAT 对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`），用于设置 GOAT 计算生成的系综文件的基本名。函数会在基本名末尾自动添加扩展名 `'.finalensemble.xyz'`。

**语法：**

*myGoat.Set_Basename(myFilename)*

参数与返回值说明：

*myFilename* 为 GOAT 系综文件的主文件名（**不含扩展名 'finalensemble.xyz'**）。

*myGOAT*：已载入的 GOAT 对象。


**示例：**

示例见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`

(sec:workflowsautomatization.compound_detailed.commands.goat.print)=
### Goat.Print

函数 *Print* 作用于 GOAT 对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`），在输出中打印当前 GOAT 对象的各个几何结构。

**语法：**

*myGoat.Print()*

参数与返回值说明：

*myGoat*：已载入的 GOAT 对象。


**示例：**

示例见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`

(sec:workflowsautomatization.compound_detailed.commands.goat.writeXYZFile)=
### Goat.WriteXYZFile

函数 *WriteXYZFile* 作用于 GOAT 对象（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`），将指定的几何结构写入磁盘上的 XYZ 文件。该函数接受两个参数： 
1. 所需几何结构的编号； 
2. 用于保存该结构的文件名。

**语法：**

*myGoat.WriteXYZFile(geomID=myGeomID, filename=myFilename)*

参数与返回值说明：

*myFilename:* 保存结构时使用的文件名。

*myGeomID*：所需结构的编号，从 1 开始。 


**示例：**

示例见 {ref}`sec:workflowsautomatization.compound_detailed.commands.goat`


(sec:workflowsautomatization.compound_detailed.commands.propertyFile.getNumOfInstances)= 
###  GetNumOfInstances
*GetNumOfInstances* 返回性质文件中指定对象的实例数。

**语法：**

*[res=] GetNumOfInstances(propertyName=myName, [step=myStep], [filename=myFilename], [baseProperty=true/false])*

*其中：*

*res:* 整数，表示所需性质在性质文件中的实例数。

*propertyName:* 字符串别名，指定要读取的变量。

*step:* 指定从哪一步读取性质。省略时读取最后一步的性质文件。

*filename：* 性质文件的文件名。如果同时指定文件名和步骤，程序将忽略步骤，并尝试按给定文件名读取性质文件。 

**注意** 程序会在文件名末尾添加扩展名 *.property.txt*。

*baseProperty：* 布尔值，取 true 或 false，默认为 false。设为 true 时，程序按所请求的通用性质类型读取数据。例如，请求偶极矩时，程序将返回最后一个偶极矩，无论该值对应 MP2 还是 SCF。


 **示例**
```{literalinclude} ../../orca_working_input/compound_example_propertyFile_getNumOfInstances.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.goto)=
### GoTo
*GoTo* 命令允许在 *Compound* 脚本的正常执行流程中跳转。下面通过示例说明其语法。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_goto.inp
:language: orca
```

请注意，用作 *GoTo* 标签的变量必须像普通变量一样预先声明。

(sec:workflowsautomatization.compound_detailed.commands.if)=
### If
*if* 块用于根据条件选择执行分支。*Compound* 中的语法如下：\
**语法：**

**If** *(表达式)* **Then**

*操作*

**Else if** *(表达式)* **Then**

*操作*

**Else**

*操作*

**Endif**

以下示例演示 *Compound* 中 *if* 块的用法。

```{literalinclude} ../../orca_working_input/0976.cmp
:language: orca
```

关于语法，有以下几点需要注意：

*Else if* 和 *Else* 块都可省略。

可用的数值比较运算符为 *'\>'、'\<'、'\>='、'\<='、'='*。

可用的逻辑运算符为 *'and'* 和 *'or'*。

当前版本不支持多重括号。

目前也可以比较字符串。


(sec:workflowsautomatization.compound_detailed.commands.linAlgegra.invertMatrix)=
### InvertMatrix
*Compound* 支持的矩阵代数运算还包括矩阵求逆。待求逆矩阵**必须是实方阵**。 

**语法：**\
*AInvert = A.InvertMatrix();*

参数与返回值说明：

- *A:* 待求逆的矩阵。
- *AInvert:* A 的逆矩阵。也可将结果赋给 A 本身，此时 A 被更新为其逆矩阵。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_linAlgebra_invertMatrix.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.linAlgegra.Mat_p_Mat)=
### Mat_p_Mat
*Compound* 支持矩阵加法。相加的两个矩阵**必须**具有相同的维数。


**语法：**\
*C=Mat_p_Mat(alpha, A, beta, B);*

参数与返回值说明：

- *C:* 结果矩阵。
- *alpha:* 矩阵 A 的系数。
- *A:* 加法运算的左矩阵。
- *beta:* 矩阵 B 的系数。
- *B:* 加法运算的右矩阵。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_linAlgebra_mat_p_mat.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.linAlgegra.Mat_x_Mat)=
### Mat_x_Mat
*Compound* 支持矩阵乘法。一般情况下，可先分别将两个矩阵乘以常数 *alpha* 和 *beta*，因此乘法的一般形式为：

*C=(alpha*A)*(beta*B)

此外，矩阵 A 和 B 均可分别转置。

**语法：**\
*C=Mat_x_Mat(A, B, [transposeA], [transposeB], [alpha], [beta]);*

参数与返回值说明：

- *C:* 结果矩阵。
- *A:* 左乘数矩阵。
- *B:* 右乘数矩阵。
- *transposeA:* 布尔值，指定是否在相乘前转置 A（默认 False）。
- *transposeB:* 布尔值，指定是否在相乘前转置 B（默认 False）。
- *alpha:* 矩阵相乘前用于缩放 A 的标量（默认 1.0）。
- *beta:* 矩阵相乘前用于缩放 B 的标量（默认 1.0）。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_linAlgebra_mat_x_mat.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.linAlgegra.Mat_x_Scal)=
### Mat_x_Scal
*Compound* 支持将矩阵的所有元素乘以同一个标量。函数返回缩放后的矩阵，可赋给另一矩阵，也可赋给括号中的输入矩阵，使其就地更新。

**语法：**\
*C=Mat_x_Scal(alpha, A);*

参数与返回值说明：

- *C:* 结果矩阵。
- *alpha:* 矩阵 A 各元素所乘的标量。
- *A:* 要缩放的矩阵。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_linAlgebra_mat_x_scal.inp
:language: orca
```


(sec:workflowsautomatization.compound_detailed.commands.newgeom)=
### NewGeom

*NewGeom* 提供一组几何结构处理功能。其基本思路是读取一个几何结构，再生成一个或多个具有所需特征的新结构。目前 *NewGeom* 下有 4 种功能，列举如下：Displace、Remove_Atom、Remove_Element。

**注意：** 旧语法 New_Geom 仍然兼容，但今后将弃用，请避免使用。

(sec:workflowsautomatization.compound_detailed.commands.new_geom.displace)=
#### Displace

*Displace* 的用法是先对给定结构进行解析频率计算（目前性质文件不存储数值频率），再从中读取 Hessian 矩阵，沿选定的简正振动模式调整结构。命令语法如下：

**语法：** NewGeom = (Displace, step, hessian, frequency, scaling)

其中：\
*step* 指定从哪一步获取初始几何结构；\
*hessian* 是从性质文件读取的 Hessian 矩阵；\
*frequency* 指定使用哪个简正模式；\
*scaling* 为控制位移幅度的缩放因子。

在 *new_geom* 系列命令中，只有 *Displace* 不将结构写入磁盘，而是在程序内部将新结构传给下一次计算。ORCA 随附的 'iterativeOptimization' 脚本演示了该命令的用法，相关片段如下。**示例：**

```orca
# Define variables
		Variable MaxNTries    =  25; 
		Variable CutOff       = -50;
		Variable displacement = 0.6;
		Variable NNegative =   0;  
		Variable freqs[];
		Variable modes[];
		Variable NFreq;
		Variable limit;
		Variable done;
		Variable FinalEnergy; 
		
		# ===========================================================
		# Start a for loop over number of tries
		# ===========================================================
		For itry From 1 To maxNTries Do
		
		# ----------------------------------
		# Run a geometry optimization
		# ----------------------------------
		New_Step
		! tightopt freq verytightscf nopop def2-TZVP xyzfile
		Step_End
		Read freqs  = THERMO_FREQS[itry];
		Read modes  = HESSIAN_MODES[itry];
		Read NFreq  = THERMO_NUM_OF_FREQS[itry];
		limit = NFreq - 1;
		# ----------------------------------
		#  check for sufficeintly negative 
		#  frequencies
		# ----------------------------------
		NNegative = 0;
		For ifreq From 0 to limit Do
		if ( freqs[ifreq] < CutOff )  then
		New_Geom = (Displace, itry,  modes,  ifreq, displacement);
```

(sec:workflowsautomatization.compound_detailed.commands.openFile)=
### OpenFile

*Compound* 可以将文本文件写入磁盘。写文件前必须先创建文件指针，为此 *Compound* 提供了 *OpenFile* 命令。

**语法：**\
filePtr = *OpenFile*(*Filename*, "*open mode*");

*filePtr* 是预先声明的变量。

*Filename* 是字符串或字符串类型的变量，表示磁盘上的文件名。

有两种*打开模式*： 
- 'w'：创建新文件供写入。如果已有同名文件，其原有内容将被清除。
- 'a'：若文件已存在，新内容将追加到原有内容之后。
  

**示例：**
```{literalinclude} ../../orca_working_input/ORCA_Test_1798.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.new_geom.remove_atom)=
#### Remove_Atom

Remove_atom 按索引从结构中移除一个原子。请注意，ORCA 中的原子索引从 0 开始。执行后，程序会将新结构以 xyz 格式保存到磁盘，仅删去指定索引对应的原子。

**语法：**

NewGeom = ( Remove_atom, atomIndex, \"filename\", stepIndex, \[geometry Index\]);

其中：\
*atom Index* 是待移除原子的编号，可以是整数或变量。\
*filename* 是新 xyz 文件的名称，可使用带引号的字符串或先前定义的变量。程序会自动添加 xyz 扩展名。*step Index* 是提供初始几何结构的步骤编号，必须是整数。*geometry Index* 用于在相应性质文件包含多个几何结构时选择其中一个。省略时默认使用最后一个。

**示例：**

如果使用以下常规 ORCA 输入文件：

```{literalinclude} ../../orca_working_input/runRemoveAtom.inp
:language: orca
```

并配合以下 Compound 文件“removeAtom.cmp”：

```{literalinclude} ../../orca_working_input/removeAtom.cmp
:language: orca
```

就会生成如下所示的 xyz 文件 'newGeom.xyz'：

```orca
2

   H         2.5974927       -0.4116633        0.7667449
   H         2.5931354       -0.4494962       -0.7447820
```

其中已删除 *atomIndex = 0* 对应的第一个原子，即氧原子。

(sec:workflowsautomatization.compound_detailed.commands.new_geom.remove_elements)=
#### Remove_Element

Remove_element 与 Remove_atom 类似，但按元素的原子序数而非原子索引指定待移除的原子。语法如下：

**语法：** NewGeom = ( Remove_Element, atomic number, \"filename\", stepIndex, \[geometry Index\]);

其中：\
*atomic number* 是要移除的原子的原子序数，可以是整数或变量。\
*filename* 是新 xyz 文件的名称，可使用带引号的字符串或先前定义的变量。程序会自动添加 xyz 扩展名。*step Index* 是提供初始几何结构的步骤编号，必须是整数。*geometry Index* 用于在相应性质文件含有多个几何结构时选择其中一个。省略时默认使用最后一个。

**示例：**

如果再次使用 [1.1.7.2](#sec:workflowsautomatization.compound_detailed.commands.new_geom.remove_atom){reference-type="ref"
reference="sec:workflowsautomatization.compound_detailed.commands.new_geom.remove_atom"} 节的输入，将调用的 Compound 文件从 \"removeAtom.cmp\" 改为如下所示的 \"removeElement.cmp\"：

```{literalinclude} ../../orca_working_input/removeElement.cmp
:language: orca
```

则会得到与 {ref}`sec:workflowsautomatization.compound_detailed.commands.new_geom.remove_atom` 节中生成的相同的 xyz 文件，因为原子序数为 8 的原子（即氧原子）会从原始几何结构中移除。


(sec:workflowsautomatization.compound_detailed.commands.newstep)=
### NewStep

NewStep 标志着一份新 ORCA 输入的开始。 

**语法：**

NewStep\
*\...常规 ORCA 输入命令*\
StepEnd

除了不能嵌套另一个 Compound 块以外，块内的 ORCA 输入没有其他限制。每个 *NewStep* 命令都必须用 *Step_End* 结束。下面是一个简单示例。

**注意：** 旧语法 New_Step/Step_End 仍然兼容，但今后将弃用，请避免使用。

**示例：**

```orca
NewStep
! BP86 def2-SVP
StepEnd
```

与常规 ORCA 输入相比，一个基本区别是 *NewStep* 块中可以省略几何结构。ORCA 会自动尝试读取上一步计算的几何结构。如果显式提供几何结构，则使用给定结构。

(sec:workflowsautomatization.compound_detailed.commands.stringrelated.print)=
### Print

用 *print* 命令可以自定义 ORCA 的输出。其语法与 C/C++ 的 printf 命令十分接近，用法如下：

**语法：**\
*print(format string, \[variables\]);*

每个变量都可使用格式说明符，并为说明符设置标志。*print* 目前支持整数、双精度浮点数和字符串三种数据类型。

格式说明符的结构如下： *%\[flags\]\[width\]\[.precision\]specifier*

说明符和标志详见 {numref}`compoundPrintSpecifiers`

(compoundPrintSpecifiers)=
:::{table} Compound 打印格式说明符
| 说明符 |                                       |     |
|:----------|:--------------------------------------|:----|
| s         | 字符串                               |     |
| d         | 整数                              |     |
| lf        | 双精度浮点数                               |     |
|           |                                       |     |
| 标志     |                                       |     |
|           |                                       |     |
| 数值    | 字段宽度                                 |     |
| .number   | 小数点后的位数              |     |
| \-        | 左对齐（默认右对齐） |     |
|           |                                       |     |
:::

**示例：**

```{literalinclude} ../../orca_working_input/0954.cmp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.propertyFile.readProperty)= 
### ReadProperty
*Compound* 的一项基本功能是方便地从性质文件读取 ORCA 的计算结果。

**语法：**

*[res=] readProperty(propertyName=myName, [stepID=myStep], [filename=myFilename], [baseProperty=true/false])*

*参数与返回值说明：* *res:* 可选整数返回值。如果在性质文件中找到指定性质，返回其索引；若不存在，返回 -1。

*propertyName:* 字符串别名，指定要读取的变量。

*stepID:* 指定从哪一步读取性质。省略时读取最后一步的性质文件。

*filename：* 性质文件的文件名。如果同时指定文件名和步骤，程序将忽略步骤，并尝试按给定文件名读取性质文件。 

**注意** 程序会在文件名末尾添加扩展名 *.property.txt*。

*baseProperty：* 布尔值，取 true 或 false，默认为 false。设为 true 时，程序按所请求的通用性质类型读取数据。例如，请求偶极矩时，程序将返回最后一个偶极矩，无论该值对应 MP2 还是 SCF。


 **示例**
```{literalinclude} ../../orca_working_input/compound_example_propertyFile_readProperty.inp
:language: orca
```


(sec:workflowsautomatization.compound_detailed.commands.read_geom)=
### Read_Geom

Read_Geom 从先前的某一步读取几何结构。

**语法：**\
Read_Geom $number$

number 指定要读取几何结构的作业编号。此指令应放在 *NewStep* - *StepEnd* 块之前。

**示例：**

```orca
#Compound Job 1
New_Step
!BP86 def2-SVP
Step_End

#Compound Job 2
New_Step
!BP86 def2-SVP opt
Step_End

#Compound Job 3
Read_Geom 1
New_Step
!CCSD  def2-SVP
Step_End

End  #Final End
```

本例中，第三次计算通过 *Read_MGeom 1* 命令读取第一次计算的几何结构。

(sec:workflowsautomatization.compound_detailed.commands.orca.readMOs)=
### ReadMOs

ReadMOs 从先前的某一步读取分子轨道。

**语法：**\
*ReadMOs(stepNumber);*

参数与返回值说明：

- *stepNumber:* 指定从哪一步读取轨道。

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_readMOs.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.stringrelated.getBasename)=
### S.GetBasename

在 *Compound* 中，字符串具有普通变量的全部功能，此外还提供若干字符串专用函数。*GetBasename* 会搜索字符串；若找到点号，则返回点号前的部分。 

**语法：**

*result = source.GetBasename();*

*其中：*

*result* 为返回的字符串。

*source* 为原字符串。

**注意** 如果原字符串不含点号，返回值是原字符串的副本。

**示例：**

```{literalinclude} ../../orca_working_input/compound_example_string_getBasename.inp
:language: orca
```
(sec:workflowsautomatization.compound_detailed.commands.stringrelated.getChar)=
### S.GetChar

在 *Compound* 中，字符串除了具有普通变量的全部功能外，还有若干专用函数，*GetChar* 即为其中之一。该函数搜索字符串，如果其中含有点号，则返回点号之后的部分。 

**语法：**

*result = source.GetChar(index);*

*其中：*

*result* 为返回的字符串。

*index* 是字符在字符串中的索引。索引从 **0** 开始计数，而非 1。

*source* 为原字符串。

**注意** 如果索引大于字符串长度或为负数，程序将退出。 

**示例：**

```{literalinclude} ../../orca_working_input/compound_example_string_getBasename.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.stringrelated.getSuffix)=
### S.GetSuffix

在 *Compound* 中，字符串具有普通变量的全部功能，此外还提供若干字符串专用函数。*GetSuffix* 会搜索字符串；若找到点号，则返回点号后的部分。 

**语法：**

*result = source.GetSuffix();*

*其中：*

*result* 为返回的字符串。

*source* 为原字符串。

**注意** 如果原字符串不含点号，结果为空字符串。

**示例：**

```{literalinclude} ../../orca_working_input/compound_example_string_getBasename.inp
:language: orca
```


(sec:workflowsautomatization.compound_detailed.commands.endstep)=
### StepEnd

StepEnd 标志着一段 ORCA 输入的结束。在 Compound 块中，每段以 *New_Step* 开始的 ORCA 输入都应以 StepEnd 作为最后一条指令（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.newstep` 节）。

**注意：** 旧语法 New_Step/Step_End 仍然兼容，但今后将弃用，请避免使用。

(sec:workflowsautomatization.compound_detailed.commands.syscmd)=
### Sys_cmd

Sys_cmd 读取并执行一条系统命令。

**语法：**\
Sys_cmd *command*

**示例：**

```orca
SYS_CMD "orca_mapspc test.out SOCABS -x0700 -x1900 -w0.5 -eV -n10000 "
```

(sec:workflowsautomatization.compound_detailed.commands.timerrelated.timer)=
### Timer

*timer* 是用于记录 Compound 任务耗时的对象。使用前须先声明。其声明方式与普通变量略有不同，因为必须显式指定类型。

**语法**

*timer myTimer;*

*其中* 

使用 *timer* 代替常规的 *variable* 命令，将变量类型显式设为 *compTimer*。

*myTimer* 是该对象的一个普通实例。


**示例：**

```{literalinclude} ../../orca_working_input/0961.cmp
:language: orca
```

以下函数专用于 *Timer* 对象。 

- Last（{ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.last`）

- Reset（{ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.reset`）

- Start（{ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.start`）

- Stop（{ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.stop`）

- Total（{ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.total`）

(sec:workflowsautomatization.compound_detailedd.commands.timer.last)=
### T.Last 

Last 作用于 *timer* 对象，以实数返回最近一次计时的值。

**语法**

*myTimer.Last();*

*其中：*

*myTimer:* 先前已初始化的 *timer* 对象。

**示例：**

```{literalinclude} ../../orca_working_input/0961.cmp
:language: orca
```
**注意**：使用 Last 之前，必须先定义 *timer* 对象，再用 *Start* 将其初始化（见 {ref}`sec:workflowsautomatization.compound_detailedd.commands.timer.start`）。


(sec:workflowsautomatization.compound_detailedd.commands.timer.reset)=
### T.Reset 

*Reset* 作用于 *timer* 对象，将计时器恢复到初始状态。

**语法**

*myTimer.Reset();*

*其中：*

*myTimer:* 先前已初始化的 *timer* 对象。

**示例：**

```{literalinclude} ../../orca_working_input/0961.cmp
:language: orca
```


(sec:workflowsautomatization.compound_detailedd.commands.timer.start)=
### T.Start 

*Start* 作用于 *timer* 对象，将计时器置于初始状态。

**语法**

*myTimer.Start();*

*其中：*

*myTimer:* 先前已初始化的 *timer* 对象。

**示例：**

```{literalinclude} ../../orca_working_input/0961.cmp
:language: orca
```


(sec:workflowsautomatization.compound_detailedd.commands.timer.stop)=
### T.Stop

*Stop* 作用于 *timer* 对象，使计时器停止计时。

**语法**

*myTimer.Stop();*

*其中：*

*myTimer:* 先前已初始化的 *timer* 对象。

**示例：**

```{literalinclude} ../../orca_working_input/0961.cmp
:language: orca
```

(sec:workflowsautomatization.compound_detailedd.commands.timer.total)=
### T.Total 

*Total* 作用于 *timer* 对象，以实数返回累计时间。

**语法**

*myTimer.Total();*

*其中：*

*myTimer:* 先前已初始化的 *timer* 对象。

**示例：**

```{literalinclude} ../../orca_working_input/0961.cmp
:language: orca
```


(sec:workflowsautomatization.compound_detailed.commands.variables.general)=
### 变量概述

*Compound* 语言以变量为基础。与其他编程语言类似，使用变量涉及声明和赋值。在 *Compound* 中，变量必须先声明再赋值，这与 C 等语言的语法一致。Python 等语言则允许直接给未声明的变量赋值。Compound 中唯一的例外是 for 循环的索引变量，它不需要预先声明。

*Compound* 支持以下变量数据类型：

-   整数

-   双精度浮点数（Double）

-   字符串

-   布尔值

-   文件指针

除上述数据类型外，*Compound* 还支持 *Geometry* 和 *Timer* 类型的变量，这两种类型另行介绍（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.geometry` 和 {ref}`sec:workflowsautomatization.compound_detailed.commands.timerrelated.timer`）。

*Compound* 中每个变量的用法主要分为 3 类：

- 变量声明（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.general`）
  
- 变量赋值（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.assignement`），以及 
  
- 变量函数（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions`）

(sec:workflowsautomatization.compound_detailed.commands.variables.declaration)=
### 变量声明

目前 *Compound* 支持 6 种变量声明方式，语法如下：

**语法：**

**A.** *Variable name;*

**B.** *Variable name1, name2;*

**C.** *Variable name=value;*

**D.** *Variable name\[$n$\];*

**E.** *Variable name\[$n1$\]\[$n2$\];*

**F.** *Variable name={value1, value2, \...}*;



**注意** 在旧版 *Compound* 中，如果变量是大小未知的矩阵，必须使用以下语法声明：

*Variable name = \[\];*

现在无需再写空方括号，可以按方式 *A* 像普通变量一样声明。

**示例**

```{literalinclude} ../../orca_working_input/0973.cmp
:language: orca
```

各种变量声明方式的说明如下：\
**方式 A** 最简单，只声明一个变量名。

**方式 B** 与 *A* 类似，但可以同时声明多个变量。

**方式 C** 在声明变量的同时赋予初值。此时 *Compound* 会根据给定值自动推断变量类型。

**形式 D** 声明一个指定长度的一维数组。

**形式 E** 声明一个指定大小的二维数组。在这种形式以及相应的*形式 E* 中，均可用先前定义的整型变量代替数值来指定数组大小。

**方式 F** 使用给定的值列表定义数组。数组大小由列表长度自动确定，列表中的值不必都属于同一类型。 

**注意** 以往使用方式 *F* 时必须在变量名后加空方括号，现在已无此要求。

**注意** 每条声明末尾都必须有 **;**，省略分号会导致未定义的行为。

(sec:workflowsautomatization.compound_detailed.commands.variables.assignement)=
### 变量赋值

变量赋值的语法很简单。

**语法：**\
*VariableName = CustomFunction;*

*其中：*

*VariableName* 是已声明的变量。

*CustomFunction* 是数学表达式。 

**示例：**

```{literalinclude} ../../orca_working_input/0974.cmp
:language: orca
```

**注意** 变量赋值语句必须以 **';'** 结束。

(sec:workflowsautomatization.compound_detailed.commands.variables.functions)=
### 变量函数

*Compound* 变量提供若干用于提取变量信息的函数。当前版本中，这些函数的调用方式如下：


**语法：**\
VariableName.Function();

其中 *VariableName* 是已声明的变量。具体返回值取决于所调用的 *Function*。


*Compound* 目前支持以下函数：

-  GetBool() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getBool` 
-  GetDim1() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getDim1` 
-  GetDim2() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getDim2` 
-  GetDouble() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getDouble` 
-  GetInteger() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getInteger` 
-  GetSize() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getSize` 
-  GetString() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.getString` 
-  PrintMatrix() {ref}`sec:workflowsautomatization.compound_detailed.commands.variables.functions.printMatrix` 
  
**示例：**

```{literalinclude} ../../orca_working_input/0974.cmp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.variables.functions.getBool)=
### V.GetBool()

如果变量是布尔值或整数，此函数返回一个布尔值。对于整数，0 对应 *false*，其余整数均对应 *true*。对于其他类型，程序会报错并终止。


**语法：**

*myVar.GetBool();*

*参数说明：* 

*myVar* 是已初始化的变量。

**示例**

```{literalinclude} ../../orca_working_input/compound_example_variables_functions_getDouble.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.variables.functions.getDim1)=
### V.GetDim1()

 此函数返回数组第一维的长度。如果变量是标量，则返回 1。

**语法：**

*myVar.GetDim1();*

*参数说明：* 

*myVar* 是已初始化的变量。

**示例**

```{literalinclude} ../../orca_working_input/compound_example_variables_functions_getDim1.inp
:language: orca
```


(sec:workflowsautomatization.compound_detailed.commands.variables.functions.getDim2)=
### V.GetDim2()

该函数作用于变量，返回数组第二维的长度。如果变量是标量或一维数组，则返回 1。

**语法：**

*myVar.GetDim2();*

*参数说明：* 

*myVar* 是已初始化的变量。

**示例**

```{literalinclude} ../../orca_working_input/compound_example_variables_functions_getDim1.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.variables.functions.getDouble)=
### V.GetDouble()

如果变量为整数或双精度浮点数，此函数返回双精度浮点值。对于其他类型，程序会报错并终止。

**语法：**

*myVar.GetDouble();*

*参数说明：* 

*myVar* 是已初始化的变量。

**示例**

```{literalinclude} ../../orca_working_input/compound_example_variables_functions_getDouble.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.variables.functions.getInteger)=
### V.GetInteger()
如果变量为整数或双精度浮点数，此函数返回整数值。对于其他类型，程序会报错并终止。

**语法：**

*myVar.GetInteger();*

*参数说明：* 

*myVar* 是已初始化的变量。

**示例**

```{literalinclude} ../../orca_working_input/compound_example_variables_functions_getDouble.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.variables.functions.getSize)=
### V.GetSize()

此函数返回变量的大小。对于标量，返回 1；对于一维数组，返回数组大小，与 *GetDim1()* 的返回值相同；对于二维数组，返回 Dim1\*Dim2。

**语法：**

*myVar.GetSize();*

*参数说明：* 

*myVar* 是已初始化的变量。

**示例**

```{literalinclude} ../../orca_working_input/compound_example_variables_functions_getDim1.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.variables.functions.getString)=
### V.GetString()
此函数返回表示变量值的字符串，适用于双精度浮点数、整数和布尔值。

**语法：**

*myVar.GetString();*

*参数说明：* 

*myVar* 是已初始化的变量。

**示例**

```{literalinclude} ../../orca_working_input/compound_example_variables_functions_getDouble.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.variables.functions.printMatrix)=
### V.PrintMatrix()
此函数作用于变量，可按 8 列格式打印数组。

**语法：** *myVar.PrintMatrix([NCols=numOfColumns]);*

*参数说明：* 

*myVar* 是已初始化的变量。

*numOfColumns* 指定输出的列数。此参数可省略，省略时 ORCA 默认按 **4** 列输出。

**示例**

**示例：**
```{literalinclude} ../../orca_working_input/compound_example_variables_functions_printMatrix.inp
:language: orca
```
**注意** 对于标量，此命令仅打印表头，不打印任何数值。

**注意** 此函数仅适用于 *'double'* 或 *'integer'* 类型的数组。对其他类型的变量，程序会报错并退出。

(sec:workflowsautomatization.compound_detailed.commands.variables.with)=
### With

使用 “with” 命令，可以在调用 Compound 脚本时调整脚本文件中已定义的变量。也就是说，即使某个变量已在文件内声明并赋值，调用时仍可更改其值。

可以传入数值、字符串或布尔变量。

数组变量不能以这种方式传入。除此以外，with 中变量赋值的语法与普通 *Compound* 脚本相同。

请注意，使用 *With* 命令时，即使调用的是外部 *Compound* 脚本文件，*%Compound* 块也必须以 *'End'* 结束。\
**语法：**\
**% compound** *\"filename\"*\
**With**\
*var1* = *val1*;\
*var2* = *val2*;\
**End**\
**示例：**

```{literalinclude} ../../orca_working_input/0975.cmp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.stringrelated.write2file)=
### Write2File

使用 *Print* 命令（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.print`）可将内容写入 ORCA 输出文件。如需写入其他文件，可使用 *Compound* 的 *write2File* 命令。其语法与 C 语言的 'fprintf' 命令十分接近。参数定义和语法均与 *Compound 的 'Print'* 命令相同，只需额外指定接收输出的文件对象。

**语法：**\
*Write2File(file variable, format string, \[variables\]);*

*其中：*

*file variable:* 预先声明的变量，对应通过 *OpenFile* 命令打开的文件。 

*格式字符串*和*变量*的语法与 *Print* 命令完全相同，详见 {ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.print`。

**注意** 全部内容写入文件后，请使用 *CloseFile* 命令关闭文件（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.closeFile`）。

**示例：**

```{literalinclude} ../../orca_working_input/ORCA_Test_0955.inp
:language: orca
```

(sec:workflowsautomatization.compound_detailed.commands.stringrelated.write2string)=
### Write2String

如需使用变量构造字符串，可使用 *Compound* 的 *Write2String* 命令。其语法与 *Write2File* 命令（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.write2file`）相同，唯一区别是用文件中已声明的变量名替代文件对象。格式字符串和变量的语法与 *Print* 命令完全相同（见 {ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.print`）。

**语法：**

*Write2String(variable, format string, \[variables\]);*

*参数说明：*

*variable:* 预先声明的变量名。

*格式字符串*和*变量*的语法与 *Print* 命令完全相同，详见 {ref}`sec:workflowsautomatization.compound_detailed.commands.stringrelated.print`。

**示例：**

```{literalinclude} ../../orca_working_input/ORCA_Test_0955.inp
:language: orca
```
(sec:workflowsautomatization.compound_detailed.knownProperties)=
## 可识别的性质列表

下表列出了可从性质文件自动提取的全部已知变量的名称和简要说明。

:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.45}\Y{0.55}
:::

(tab:knownVariables)=
:::{flat-table} compound 块可识别的变量及其简要说明
:header-rows: 1
:class: footnotesize
* - 关键词
  - 说明
* - `AUTOCI_REF_ENERGY`
  - AutoCI 参考能量
* - `AUTOCI_CORR_ENERGY`
  - AutoCI 相关能
* - `AUTOCI_TOTAL_ENERGY`
  - AutoCI 总能量
* - === 能量 ===
  - 
* - `AUTOCI_NUCLEAR_GRADIENT`
  - AutoCI 能量对核坐标的梯度
* - `AUTOCI_NUCLEAR_GRADIENT_NORM`
  - AutoCI 核梯度的范数
* - `AUTOCI_NUCLEAR_GRADIENT_ATOM_NUMBERS`
  - AutoCI 梯度中各原子的原子序数
* - === 电学性质（偶极矩） ===
  - 
* - `AUTOCI_DIPOLE_MAGNITUDE`
  - AutoCI 偶极矩的模
* - `AUTOCI_DIPOLE_ELEC_CONTRIB`
  - AutoCI 偶极矩的电子贡献
* - `AUTOCI_DIPOLE_NUC_CONTRIB`
  - AutoCI 偶极矩的原子核贡献
* - `AUTOCI_DIPOLE_TOTAL`
  - AutoCI 总偶极矩
* - `SCF_ENERGY`
  - SCF 能量
* - === 电学性质（极化率） ===
  - 
* - `AUTOCI_POLAR_ISOTROPIC`
  - AutoCI 各向同性极化率
* - `AUTOCI_POLAR_RAW`
  - AutoCI 原始极化率张量
* - `AUTOCI_POLAR_DIAG_TENSOR`
  - AutoCI 对角化后的极化率张量
* - `AUTOCI_POLAR_ORIENTATION`
  - AutoCI 极化率张量的取向（本征矢量）
* - === 电学性质（四极矩） ===
  - 
* - `AUTOCI_QUADRUPOLE_MOMENT_ISOTROPIC`
  - AutoCI 各向同性四极矩
* - `AUTOCI_QUADRUPOLE_MOMENT_DIAG_TENSOR`
  - AutoCI 对角化后的四极矩张量
* - `AUTOCI_QUADRUPOLE_MOMENT_ELEC_CONTRIB`
  - AutoCI 四极矩的电子贡献
* - `AUTOCI_QUADRUPOLE_MOMENT_NUC_CONTRIB`
  - AutoCI 四极矩的原子核贡献
* - `AUTOCI_QUADRUPOLE_MOMENT_TOTAL`
  - AutoCI 总四极矩
* - === 磁性（D 张量） ===
  - 
* - `AUTOCI_D_TENSOR_EIGENVALUES`
  - AutoCI D 张量的本征值
* - `AUTOCI_D_TENSOR_EIGENVECTORS`
  - AutoCI D 张量的本征向量
* - `AUTOCI_D_TENSOR_RAW`
  - AutoCI 原始 D 张量
* - `AUTOCI_D_TENSOR_D`
  - AutoCI D 张量的 D 值
* - `AUTOCI_D_TENSOR_E`
  - AutoCI D 张量的 E 值
* - `AUTOCI_D_TENSOR_MULTIPLICITY`
  - AutoCI 计算 D 张量所用的自旋多重度
* - === 磁性（G 张量） ===
  - 
* - `AUTOCI_G_TENSOR_RAW`
  - AutoCI 原始 G 张量
* - `AUTOCI_G_TENSOR_ELEC`
  - AutoCI G 张量的电子部分
* - `AUTOCI_G_TENSOR_TOT`
  - AutoCI 总 G 张量
* - `AUTOCI_G_TENSOR_ISO`
  - AutoCI 各向同性 g 值
* - `AUTOCI_G_TENSOR_ORIENTATION`
  - AutoCI G 张量的取向（本征矢量）
* - === 其他 SCF 性质 ===
  - 
* - `SCF_ENERGY`
  - SCF 能量
* - `VDW_CORRECTION`
  - 范德华校正
* - `SCF Electric properties`
  - 
* - `SCF_DIPOLE_MAGNITUDE`
  - SCF 偶极矩（Debye）
* - `SCF_DIPOLE_ELEC_CONTRIB`
  - SCF 偶极矩的电子贡献
* - `SCF_DIPOLE_NUC_CONTRIB`
  - SCF 偶极矩的原子核贡献
* - `SCF_DIPOLE_TOTAL`
  - SCF 总偶极矩
* - `SCF_QUADRUPOLE_ISOTROPIC`
  - SCF 各向同性四极矩
* - `SCF_QUADRUPOLE_DIAG_TENSOR`
  - SCF 对角化后的四极矩张量
* - `SCF_QUADRUPOLE_ELEC_CONTRIB`
  - SCF 四极矩的电子贡献
* - `SCF_QUADRUPOLE_NUC_CONTRIB`
  - SCF 四极矩的原子核贡献
* - `SCF_QUADRUPOLE_TOTAL`
  - SCF 总四极矩
* - `SCF_POLAR_ISOTROPIC`
  - SCF 各向同性极化率
* - `SCF_POLAR_RAW`
  - SCF 原始极化率张量
* - `SCF_POLAR_DIAG_TENSOR`
  - SCF 对角化后的极化率张量
* - === DBOC 能量校正 ===
  - 
* - `DBOC_ENERGY`
  - 对角 Born–Oppenheimer 校正（DBOC）能量
* - === DBOC 能量校正 ===
  - 
* - `DBOC_ENERGY`
  - 对角 Born-Oppenheimer 能量校正
* - === DFT ===
  - 
* - `DFT_NUM_OF_ALPHA_EL`
  - alpha 电子数
* - `DFT_NUM_OF_BETA_EL`
  - beta 电子数
* - `DFT_NUM_OF_TOTAL_EL`
  - 电子总数
* - `DFT_TOTAL_EN`
  - DFT 总能量
* - `DFT_EXCHANGE_EN`
  - DFT 交换能
* - `DFT_CORR_EN`
  - DFT 相关能
* - `DFT_XC_EN`
  - DFT 交换相关能
* - `DFT_NON_LOC_EN`
  - DFT 非局域相关能
* - `DFT_EMBED_CORR`
  - DFT 嵌入校正
* - === gCP 校正 ===
  - 
* - `GCP_CORRECTION`
  - 几何均衡校正（gCP）的能量校正值
* - === MP2 ===
  - 
* - `MP2_REF_ENERGY`
  - 参考 SCF 能量
* - `MP2_CORR_ENERGY`
  - MP2 相关能
* - `MP2_TOTAL_ENERGY`
  - 总能量（SCF + MP2）
* - === MP2 电学性质 ===
  - 
* - `MP2_DIPOLE_MAGNITUDE`
  - MP2 偶极矩（Debye）
* - `MP2_DIPOLE_ELEC_CONTRIB`
  - MP2 偶极矩的电子贡献
* - `MP2_DIPOLE_NUC_CONTRIB`
  - MP2 偶极矩的原子核贡献
* - `MP2_DIPOLE_TOTAL`
  - MP2 总偶极矩
* - `MP2_QUADRUPOLE_ISOTROPIC`
  - MP2 各向同性四极矩
* - `MP2_QUADRUPOLE_DIAG_TENSOR`
  - MP2 对角化后的四极矩张量
* - `MP2_QUADRUPOLE_ELEC_CONTRIB`
  - MP2 四极矩的电子贡献
* - `MP2_QUADRUPOLE_NUC_CONTRIB`
  - MP2 四极矩的原子核贡献
* - `MP2_QUADRUPOLE_TOTAL`
  - MP2 总四极矩
* - `MP2_POLAR_ISOTROPIC`
  - MP2 各向同性极化率
* - `MP2_POLAR_RAW`
  - MP2 原始极化率张量
* - `MP2_POLAR_DIAG_TENSOR`
  - MP2 对角化后的极化率张量
* - === MDCI ===
  - 
* - `MDCI_REF_ENERGY`
  - 参考 SCF 能量
* - `MDCI_CORR_ENERGY`
  - 总相关能
* - `MDCI_TOTAL_ENERGY`
  - 总能量（SCF 能量 + 相关能）
* - `MDCI_ALPHA_ALPHA_CORR_ENERGY`
  - αα 电子对贡献的相关能
* - `MDCI_BETA_BETA_CORR_ENERGY`
  - ββ 电子对贡献的相关能
* - `MDCI_ALPHA_BETA_CORR_ENERGY`
  - αβ 电子对贡献的相关能
* - `MDCI_DSINGLET_CORR_ENERGY`
  - 单重态贡献的相关能（双激发，仅限闭壳层）
* - `MDCI_DTRIPLET_CORR_ENERGY`
  - 三重态贡献的相关能（双激发，仅限闭壳层）
* - `MDCI_SSINGLET_CORR_ENERGY`
  - 单重态贡献的相关能（单激发，仅限闭壳层）
* - `MDCI_STRIPLET_CORR_ENERGY`
  - 三重态贡献的相关能（单激发，仅限闭壳层）
* - `MDCI_TRIPLES_ENERGY`
  - 微扰三激发相关能
* - `MDCI_ALL_ELECTRONS`
  - 电子总数
* - `MDCI_CORR_ELECTRONS`
  - 纳入相关计算的电子数
* - `MDCI_CORR_ALPHA_ELECTRONS`
  - 纳入相关计算的 α 电子数
* - `MDCI_CORR_BETA_ELECTRONS`
  - 纳入相关计算的 β 电子数
* - === MDCI 电学性质 ===
  - 
* - `MDCI_DIPOLE_MAGNITUDE`
  - MDCI 偶极矩（Debye）
* - `MDCI_DIPOLE_ELEC_CONTRIB`
  - MDCI 偶极矩的电子贡献
* - `MDCI_DIPOLE_NUC_CONTRIB`
  - MDCI 偶极矩的原子核贡献
* - `MDCI_DIPOLE_TOTAL`
  - MDCI 总偶极矩
* - `MDCI_QUADRUPOLE_ISOTROPIC`
  - MDCI 各向同性四极矩
* - `MDCI_QUADRUPOLE_DIAG_TENSOR`
  - MDCI 对角化后的四极矩张量
* - `MDCI_QUADRUPOLE_ELEC_CONTRIB`
  - MDCI 四极矩的电子贡献
* - `MDCI_QUADRUPOLE_NUC_CONTRIB`
  - MDCI 四极矩的原子核贡献
* - `MDCI_QUADRUPOLE_TOTAL`
  - MDCI 总四极矩
* - `MDCI_POLAR_ISOTROPIC`
  - MDCI 各向同性极化率
* - `MDCI_POLAR_RAW`
  - MDCI 原始极化率张量
* - `MDCI_POLAR_DIAG_TENSOR`
  - MDCI 对角化后的极化率张量
* - === CASSCF / CASPT2 / DCDCAS ===
  - 
* - `CASSCF_NUM_OF_MULTS`
  - CASSCF 计算中不同自旋多重度的个数
* - `CASSCF_NUM_OF_IRREPS`
  - CASSCF 不可约表示数
* - `CASSCF_FINAL_ENERGY`
  - 最终 CASSCF 能量
* - `PT2_NUM_OF_MULTS`
  - CASPT2 各态自旋多重度
* - `PT2_NUM_OF_IRREPS`
  - CASPT2 不可约表示数
* - `PT2_FINAL_ENERGY`
  - CASPT2 能量
* - `DCDCAS_NUM_OF_MULTS`
  - DCDCAS 自旋多重度的种数
* - `DCDCAS_NUM_OF_IRREPS`
  - DCDCAS 不可约表示数
* - `DCDCAS_FINAL_ENERGY`
  - DCDCAS 能量
* - === 光谱（吸收和圆二色性） ===
  - 
* - `CASSCF_ABS_SPECTRUM`
  - CASSCF 吸收光谱
* - `CASSCF_ABS_SPECTRUM_INFO`
  - CASSCF 光谱的激发信息
* - `CASSCF_ABS_SPECTRUM_NROOTS`
  - CASSCF 吸收光谱的根数
* - `CASSCF_CD_SPECTRUM`
  - CASSCF 圆二色谱
* - `CASSCF_CD_SPECTRUM_INFO`
  - CASSCF 圆二色谱的激发信息
* - `CASSCF_CD_SPECTRUM_NROOTS`
  - CASSCF 圆二色谱的根数
* - `CASPT2_ABS_SPECTRUM`
  - CASPT2 吸收光谱
* - `CASPT2_ABS_SPECTRUM_INFO`
  - CASPT2 光谱的激发信息
* - `CASPT2_ABS_SPECTRUM_NROOTS`
  - CASPT2 吸收光谱的根数
* - `CASPT2_CD_SPECTRUM`
  - CASPT2 圆二色谱
* - `CASPT2_CD_SPECTRUM_INFO`
  - CASPT2 圆二色谱的激发信息
* - `CASPT2_CD_SPECTRUM_NROOTS`
  - CASPT2 圆二色谱的根数
* - `CAS_CUSTOM_ABS_SPECTRUM`
  - 自定义 CASSCF 吸收光谱
* - `CAS_CUSTOM_ABS_SPECTRUM_INFO`
  - 自定义 CASSCF 吸收光谱的激发信息
* - `CAS_CUSTOM_ABS_SPECTRUM_NROOTS`
  - 自定义吸收光谱的根数
* - `CAS_CUSTOM_CD_SPECTRUM`
  - 自定义 CASSCF 圆二色谱
* - `CAS_CUSTOM_CD_SPECTRUM_INFO`
  - 自定义圆二色谱的激发信息
* - `CAS_CUSTOM_CD_SPECTRUM_NROOTS`
  - 自定义圆二色谱的根数
* - `DCDCAS_ABS_SPECTRUM`
  - DCDCAS 吸收光谱
* - `DCDCAS_ABS_SPECTRUM_INFO`
  - DCDCAS 吸收光谱的激发信息
* - `DCDCAS_ABS_SPECTRUM_NROOTS`
  - DCDCAS 吸收光谱的根数
* - === 零场分裂（ZFS） ===
  - 
* - `CASSCF_DTENSOR_EIGENVALUES`
  - CASSCF D 张量的本征值
* - `CASSCF_DTENSOR_RAW_EIGENVECTORS`
  - CASSCF D 张量的原始本征向量
* - `CASSCF_DTENSOR_D`
  - CASSCF 零场分裂的 D 值
* - `CASSCF_DTENSOR_E`
  - CASSCF 零场分裂的 E 值
* - `CASSCF_DTENSOR_MULTIPLICITY`
  - CASSCF 自旋多重度
* - `CASPT2_DTENSOR_EIGENVALUES`
  - CASPT2 D 张量的本征值
* - `CASPT2_DTENSOR_RAW_EIGENVECTORS`
  - CASPT2 D 张量的原始本征向量
* - `CASPT2_DTENSOR_D`
  - CASPT2 零场分裂的 D 值
* - `CASPT2_DTENSOR_E`
  - CASPT2 零场分裂的 E 值
* - `CASPT2_DTENSOR_MULTIPLICITY`
  - CASPT2 自旋多重度
* - `CAS_CUSTOM_DTENSOR_EIGENVALUES`
  - 自定义 CASSCF D 张量的本征值
* - `CAS_CUSTOM_DTENSOR_RAW_EIGENVECTORS`
  - 自定义 CASSCF D 张量的原始本征向量
* - `CAS_CUSTOM_DTENSOR_D`
  - 自定义 CASSCF 零场分裂的 D 值
* - `CAS_CUSTOM_DTENSOR_E`
  - 自定义 CASSCF 零场分裂的 E 值
* - `CAS_CUSTOM_DTENSOR_MULTIPLICITY`
  - 自定义 CASSCF 自旋多重度
* - === CIPSI ===
  - 
* - `CIPSI_SPIN_MULTIPLICITY`
  - CIPSI 自旋多重度
* - `CIPSI_NUM_OF_ROOTS`
  - CIPSI 中根的数目
* - `CIPSI_FINAL_ENERGY`
  - 最终 CIPSI 能量
* - `CIPSI_ENERGIES`
  - 全部 CIPSI 能量
* - === CIS ===
  - 
* - `CIS_FINAL_ENERGY`
  - CIS 最终总能量
* - `CIS_ESCF`
  - SCF 能量
* - `CIS_E0`
  - 基态能量
* - `CIS_ENERGIES`
  - 单重态激发能
* - `CIS_ENERGIESP1`
  - 三重态激发能
* - `CIS_MODE`
  - CIS 计算模式
* - `CIS_NUM_OF_ROOTS`
  - 根数
* - `CIS_ROOT`
  - 待优化的态
* - `CIS_ABS_SPECTRUM_NROOTS`
  - 吸收光谱的根数
* - `CIS_ABS_SPECTRUM`
  - CIS 吸收光谱
* - `CIS_ABS_SPECTRUM_VELOCITY`
  - CIS 吸收光谱（速度表象）
* - `CIS_ABS_SOC_SPECTRUM_NROOTS`
  - 计入 SOC 时吸收光谱的根数
* - `CIS_ABS_SOC_SPECTRUM`
  - 计入 SOC 的 CIS 吸收光谱
* - `CIS_CD_SPECTRUM_NROOTS`
  - 圆二色谱的根数
* - `CIS_CD_SPECTRUM`
  - CIS 圆二色谱
* - `CIS_CD_SOC_SPECTRUM_NROOTS`
  - 计入 SOC 时圆二色谱的根数
* - `CIS_CD_SOC_SPECTRUM`
  - 计入 SOC 的 CIS 圆二色谱
* - === ROCIS ===
  - 
* - `ROCIS_STATE`
  - ROCIS 态
* - `ROCIS_REF_ENERGY`
  - ROCIS 参考能量
* - `ROCIS_CORR_ENERGY`
  - ROCIS 相关能
* - `ROCIS_TOTAL_ENERGY`
  - ROCIS 总能量
* - `ROCIS_ABS_SPECTRUM_NROOTS`
  - ROCIS 吸收光谱的根数
* - `ROCIS_ABS_SPECTRUM`
  - ROCIS 吸收光谱
* - `ROCIS_ABS_SOC_SPECTRUM_NROOTS`
  - 计入 SOC 时吸收光谱的根数
* - `ROCIS_ABS_SOC_SPECTRUM`
  - 计入 SOC 的 ROCIS 吸收光谱
* - `ROCIS_CD_SPECTRUM_NROOTS`
  - ROCIS 圆二色谱的根数
* - `ROCIS_CD_SPECTRUM`
  - ROCIS 圆二色谱
* - `ROCIS_CD_SOC_SPECTRUM_NROOTS`
  - 计入 SOC 时 ROCIS 圆二色谱的根数
* - `ROCIS_CD_SOC_SPECTRUM`
  - 计入 SOC 的 ROCIS 圆二色谱
* - === MRCI ===
  - 
* - `MRCI_ABS_SPECTRUM`
  - MRCI 吸收光谱
* - `MRCI_ABS_SPECTRUM_INFO`
  - MRCI 吸收光谱信息
* - `MRCI_ABS_SPECTRUM_NROOTS`
  - MRCI 吸收光谱的根数
* - `MRCI_CD_SPECTRUM`
  - MRCI 圆二色谱
* - `MRCI_CD_SPECTRUM_INFO`
  - MRCI 圆二色谱信息
* - `MRCI_CD_SPECTRUM_NROOTS`
  - MRCI 圆二色谱的根数
* - `MRCI_DIPOLE_MOMENTS`
  - MRCI 偶极矩
* - `MRCI_DIPOLE_MOMENTS_INFO`
  - MRCI 偶极矩信息
* - `MRCI_DTENSOR_EIGENVECTORS`
  - MRCI D 张量的本征向量
* - `MRCI_DTENSOR_EIGENVALUES`
  - MRCI D 张量的本征值
* - `MRCI_DTENSOR_RAW_EIGENVECTORS`
  - MRCI D 张量的原始本征向量
* - `MRCI_DTENSOR_D`
  - MRCI 零场分裂的 D 值
* - `MRCI_DTENSOR_E`
  - MRCI 零场分裂的 E 值
* - `MRCI_DTENSOR_MULTIPLICITY`
  - MRCI 自旋多重度
* - === EXTRAPOLATION ===
  - 
* - `EXTRAP_SCF_ENERGIES`
  - SCF 不同基组的能量
* - `EXTRAP_CBS_SCF`
  - 外推 SCF 能量（CBS 极限）
* - `EXTRAP_CORR_ENERGIES`
  - 不同基组的相关能
* - `EXTRAP_CBS_CORR`
  - 外推相关能
* - `EXTRAP_CBS_TOTAL`
  - 外推总能量
* - `EXTRAP_CCSDT_X`
  - (T) 对能量的贡献
* - `EXTRAP_NUM_OF_ENERGIES`
  - 外推所用基组数
* - === THERMOCHEMISTRY ===
  - 
* - `THERMO_TEMPERATURE`
  - 温度（°K）
* - `THERMO_PRESSURE`
  - 压力（atm）
* - `THERMO_TOTAL_MASS`
  - 分子总质量（AMU）
* - `THERMO_SPIN_DEGENERACY`
  - 电子简并度
* - `THERMO_ELEC_ENERGY`
  - 电子能量（Eh）
* - `THERMO_TRANS_ENERGY`
  - 平动能（Eh）
* - `THERMO_ROT_ENERGY`
  - 转动能（Eh）
* - `THERMO_VIB_ENERGY`
  - 振动能（Eh）
* - `THERMO_NUM_OF_FREQS`
  - 振动频率数
* - `THERMO_FREQS`
  - 振动频率
* - `THERMO_ZPE`
  - 零点能（Eh）
* - `THERMO_INNER_ENERGY_U`
  - 内能 U（Eh）
* - `THERMO_ENTHALPY_H`
  - 焓 H（Eh）
* - `THERMO_ELEC_ENTROPY`
  - 电子熵 × T（Eh）
* - `THERMO_ROR_ENTROPY`
  - 转动熵 × T（Eh）
* - `THERMO_VIB_ENTROPY`
  - 振动熵 × T（Eh）
* - `THERMO_TRANS_ENTROPY`
  - 平动熵 × T（Eh）
* - `THERMO_ENTROPY_S`
  - 总熵 × T（Eh）
* - `THERMO_FREE_ENERGY_G`
  - 自由能 G（Eh）
* - === EPR-NMR 自旋–自旋耦合 ===
  - 
* - `EPRNMR_SSC_NUM_OF_NUC_PAIRS`
  - SSC 计算使用的核对
* - `EPRNMR_SSC_NUM_OF_NUC_PAIRS_DSO`
  - DSO 项对应的核对
* - `EPRNMR_SSC_NUM_OF_NUC_PAIRS_PSO`
  - PSO 项对应的核对
* - `EPRNMR_SSC_NUM_OF_NUC_PAIRS_FC`
  - Fermi 接触（FC）项对应的核对
* - `EPRNMR_SSC_NUM_OF_NUC_PAIRS_SD`
  - 自旋偶极（SD）项对应的核对
* - `EPRNMR_SSC_NUM_OF_NUC_PAIRS_SD_FC`
  - SD/FC 混合项对应的核对
* - `EPRNMR_SSC_NUM_OF_NUCLEI_PSO`
  - 涉及 PSO 微扰的原子核
* - `EPRNMR_SSC_NUM_OF_NUCLEI_FC`
  - 涉及 SD/FC 微扰的原子核
* - === SOC 能量校正 ===
  - 
* - `SOC_NUCLEAR_ENERGY`
  - 核能量
* - `SOC_2C_ENERGY`
  - 二分量总能量
* - `SOC_NON_SOC_ENERGY`
  - 不含 SOC 的总能量
* - `SOC_ENERGY_CORRECTION`
  - SOC 能量校正
* - === 溶剂化 ===
  - 
* - `SOLVATION_EPSILON`
  - 介电常数
* - `SOLVATION_REFRAC`
  - 折射率
* - `SOLVATION_RSOLV`
  - 溶剂探针半径
* - `SOLVATION_SURFACE_TYPE`
  - 所用空腔表面的类型
* - `SOLVATION_CPCM_DIEL_ENERGY`
  - 计入 CPCM 介电校正的总能量
* - `SOLVATION_NPOINTS`
  - 高斯曲面上的点数
* - `SOLVATION_SURFACE_AREA`
  - 总表面积
* - === 作业基本信息 ===
  - 
* - `JOB_INFO_MULT`
  - 自旋多重度
* - `JOB_INFO_CHARGE`
  - 分子电荷
* - `JOB_INFO_NUM_OF_ATOMS`
  - 原子数
* - `JOB_INFO_NUM_OF_EL`
  - 电子数
* - `JOB_INFO_NUM_OF_FC_EL`
  - 冻结芯电子数
* - `JOB_INFO_NUM_OF_CORR_ELC`
  - 纳入相关计算的电子数
* - `JOB_INFO_NUM_OF_BASIS_FUNCS`
  - 基函数数目
* - `JOB_INFO_NUM_OF_AUXC_BASIS_FUNCS`
  - 辅助基组 C 的基函数数目
* - `JOB_INFO_NUM_OF_AUXJK_BASIS_FUNCS`
  - 辅助基组 JK 的基函数数目
* - `JOB_INFO_NUM_OF_AUX_CABS_BASIS_FUNCS`
  - 辅助基组 JK CABS 的基函数数目
* - `JOB_INFO_TOTAL_EN`
  - 最终总能量
* - === HESSIAN ===
  - 
* - `HESSIAN_MODES`
  - Hessian 矩阵或振动模式
* - === 数学函数 ===
  - 
* - `ABS`
  - 绝对值
* - `COS`
  - 余弦
* - `SIN`
  - 正弦
* - `TAN`
  - 正切
* - `ACOS`
  - 反余弦
* - `ASIN`
  - 反正弦
* - `ATAN`
  - 反正切
* - `COSH`
  - 双曲余弦
* - `SINH`
  - 双曲正弦
* - `TANH`
  - 双曲正切
* - `EXP`
  - 指数函数
* - `LOG`
  - 常用对数（以 10 为底）
* - `LN`
  - 自然对数
* - `SQRT`
  - 平方根
* - `ROUND`
  - 向下取整
:::
:::{raw} latex
\endgroup
:::




