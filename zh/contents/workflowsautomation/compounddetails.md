(sec:workflowsautomation.compound_detailed)=
# Compound 详解
本节详细介绍 Compound 的用法。 
## 命令

下面列出 *Compound* 中可用的全部命令。

**-----------------------------   AutoDeltaSCF 相关命令  ----------------------------**

-   AutoDeltaSCF ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf`)

-   GetNumberOfExcitations ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.getnumberofexcitations`)

-   GetOccupationString ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.getoccupationstring`)

-   IsROHFGroundState ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.isrohfgroundstate`)

-   IsTripletGroundState ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.istripletgroundstate`)

-   MakeTripletConstraintStringAlpha ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletconstraintstringalpha`)

-   MakeTripletConstraintStringBeta ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletconstraintstringbeta`)

-   MakeTripletOccupationStringAlpha ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletoccupationstringalpha`)

-   MakeTripletOccupationStringBeta ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletoccupationstringbeta`)

-   PrintSpectrum ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.printspectrum`)

-   PrintSpectralLine ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.printspectralline`)

-   SetInitialConfigurations ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.setinitialconfigurations`)

-   SetStartOfExcitedStateCalculations ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.setstartofexcitedstatecalculations`)

-   TripletGetAlphaConstraintString ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetalphaconstraintstring`)

-   TripletGetAlphaOccupationString ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetalphaoccupationstring`)

-   TripletGetBetaConstraintString ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetbetaconstraintstring`)

-   TripletGetBetaOccupationString ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetbetaoccupationstring`)

**--------------------------------- 数据集相关命令 --------------------------------**

-   Dataset({ref}`sec:workflowsautomation.compound_detailed.commands.dataset.declaration`)

-   MakeReferenceFromDir({ref}`sec:workflowsautomation.compound_detailed.commands.dataset.makeReferenceFromDir`)
    
-   Print({ref}`sec:workflowsautomation.compound_detailed.commands.dataset.print`)

**------------------------------ 文件处理 -----------------------------**
-   CloseFile
    ({ref}`sec:workflowsautomation.compound_detailed.commands.closeFile`)

-   OpenFile
    ({ref}`sec:workflowsautomation.compound_detailed.commands.openFile`)

**------------------------------- *For* 循环 -------------------------------**
-   Break
    ({ref}`sec:workflowsautomation.compound_detailed.commands.break`)

-   Continue
    ({ref}`sec:workflowsautomation.compound_detailed.commands.continue`)

-   EndFor
    ({ref}`sec:workflowsautomation.compound_detailed.commands.endfor`)

-   For
    ({ref}`sec:workflowsautomation.compound_detailed.commands.for`)


**-------------------------------- 几何结构 -------------------------------**

-   Geometry({ref}`sec:workflowsautomation.compound_detailed.commands.geometry`)

-   BohrToAngs({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.BohrToAngs`)
   
-   CreateBSSE({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.createBSSE`)

-   CreateFragments({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.createFragments`)
  
-   DisplaceAtom({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.displaceAtom`)
  
-   FollowNormalMode({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.followNormalMode`)
     
-   GetAngle({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getAngle`)
   
-   GetAtomicNumbers({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getAtomicNumbers`)

-   GetBondDistance({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getBondDistance`)
  
-   GetCartesians({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getCartesians`)

-   GetGhostAtoms({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getGhostAtoms`)   
   
-   GetNumOfAtoms({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getNumOfAtoms`)

-   MoveAtomToCenter({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.moveAtomToCenter`)   
   
-   Read({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.read`)

-   RemoveAtoms({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.removeAtoms`)
   
-   RemoveElements({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.removeElements`)
      
-   WriteXYZFile({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.writeXYZFile`)

**--------------------------------   GOAT 相关命令  -------------------------------**

-   GOAT({ref}`sec:workflowsautomation.compound_detailed.commands.goat`)

-   Get_Energy ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.getEnergy`)
  
-   Get_Num_Of_Geometries ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.getNumOfGeometries`)
  
-   ParseEensembleFfile ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.parseEnsembleFile`)
    
-   Set_Basename ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.setBasename`)

-   Print ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.print`)
  
-   WriteXYZFile ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.writeXYZFile`)  

**------------------------------ *If* 块 ------------------------------**

-   If
    ({ref}`sec:workflowsautomation.compound_detailed.commands.if`)

**---------------------------- 线性代数 ----------------------------**

-   Diagonalize({ref}`sec:workflowsautomation.compound_detailed.commands.linAlgegra.diagonalize`)

-   InvertMatrix({ref}`sec:workflowsautomation.compound_detailed.commands.linAlgegra.invertMatrix`)  
 
-   Mat_p_Mat({ref}`sec:workflowsautomation.compound_detailed.commands.linAlgegra.Mat_p_Mat`)     
   
-   Mat_x_Mat({ref}`sec:workflowsautomation.compound_detailed.commands.linAlgegra.Mat_x_Mat`)  

-   Mat_x_Scal({ref}`sec:workflowsautomation.compound_detailed.commands.linAlgegra.Mat_x_Scal`) 

**--------------------------- ORCA 计算 ---------------------------**

-   Basenames({ref}`sec:workflowsautomation.compound_detailed.commands.orca.basenames`)

-   ReadMOs({ref}`sec:workflowsautomation.compound_detailed.commands.orca.readMOs`) 

**----------------------------- 程序流程控制 -----------------------------**

-   Abort
    ({ref}`sec:workflowsautomation.compound_detailed.commands.abort`)

-   End
    ({ref}`sec:workflowsautomation.compound_detailed.commands.end`)

-   EndRun
    ({ref}`sec:workflowsautomation.compound_detailed.commands.endrun`)

-   GoTo
    ({ref}`sec:workflowsautomation.compound_detailed.commands.goto`)

**--------------------------- 性质文件 ----------------------------**

-   GetNumOfInstances({ref}`sec:workflowsautomation.compound_detailed.commands.propertyFile.getNumOfInstances`) 
   
-   ReadProperty({ref}`sec:workflowsautomation.compound_detailed.commands.propertyFile.readProperty`) 

**-------------------------- 字符串处理 --------------------------**

-   GetBasename ({ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.getBasename`)

-   GetChar ({ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.getChar`)
  
-   GetSuffix ({ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.getSuffix`)
  
-   Print ({ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.print`)
   
-   Write2File ({ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.write2file`)
   
-   Write2String ({ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.write2string`)

**--------------------------------- 计算步骤 ---------------------------------**

-   &
    ({ref}`sec:workflowsautomation.compound_detailed.commands.ampersand`)

-   Alias
    ({ref}`sec:workflowsautomation.compound_detailed.commands.alias`)

**----------------------------- 计时器 ------------------------------------**

- Timer ({ref}`sec:workflowsautomation.compound_detailed.commands.timerrelated.timer`)

- Last ({ref}`sec:workflowsautomation.compound_detailedd.commands.timer.last`)

- Reset ({ref}`sec:workflowsautomation.compound_detailedd.commands.timer.reset`)

- Start ({ref}`sec:workflowsautomation.compound_detailedd.commands.timer.start`)

- Stop ({ref}`sec:workflowsautomation.compound_detailedd.commands.timer.stop`)

- Total ({ref}`sec:workflowsautomation.compound_detailedd.commands.timer.total`)

**--------------------------- 变量 ----------------------------------**

-  变量 ({ref}`sec:workflowsautomation.compound_detailed.commands.variables.general`)

-  变量赋值 ({ref}`sec:workflowsautomation.compound_detailed.commands.variables.assignement`)

-  变量声明 ({ref}`sec:workflowsautomation.compound_detailed.commands.variables.declaration`)

-  变量函数 ({ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions`)

-  变量与 With ({ref}`sec:workflowsautomation.compound_detailed.commands.variables.with`)

-  GetBool() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getBool` 

-  GetDim1() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getDim1` 

-  GetDim2() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getDim2` 

-  GetDouble() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getDouble` 

-  GetInteger() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getInteger` 

-  GetSize() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getSize` 

-  GetString() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getString` 

-  PrintMatrix() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.printMatrix` 

-  Write2File ({ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.write2file`)

-  Write2String ({ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.write2string`)


(sec:workflowsautomation.compound_detailed.commands.ampersand)=
### &

在 Compound 块中，*&* 有特殊含义。在 *NewStep* 至 *StepEnd* 块内使用该符号，即可引用块外定义的变量。字符串变量和数值变量均可使用。

**语法：**

**&{*variable*}**

**示例**

```orcainput
# --------------------------------------------
# This script checks the options for the 
#             '&' symbol
# --------------------------------------------
%Compound 

  Variable method   = "BP86";              #string variable'
  Variable basis    = "def2-TZVP def2/J";
  Variable name     = "base";
  Variable number   = 0;                   #integer variable
  Variable distance = 0.8;                 #double variable
  New_step
    ! &{method} &{basis} TightSCF
    %base "&{name}_&{number}"              #combination of variables
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 &{distance} 
    *
  Step_End
  # ------------------------------------------
  # Add some printing
  # ------------------------------------------
  print("SUMMARY OF VARIABLES\n");
  print("Method:   %s\n",    method);
  print("Basis:    %s\n",    basis);
  print("Name:     %s\n",    name);
  print("Number:   %d\n",    number);
  print("Distance: %.2lf\n", distance);
End
```

(sec:workflowsautomation.compound_detailed.commands.abort)=
### Abort
*Abort* 用于立即退出程序。
**语法：**\
Abort;\
**也可写作：**\
Abort

**示例：**
```orcainput
%Compound
for i from 0 to 4 do
  print("i: %d\n", i);
  if (i=2) then 
    abort;
  endif
endfor
End
```

(sec:workflowsautomation.compound_detailed.commands.alias)=
### Alias

*Alias* 用一个更易辨认的字符串代替整数编号。执行多次计算时，步骤编号可能变得难以辨认，这时别名尤其有用。在 Step_End 命令之后使用 Alias_Step，即可将刚完成的计算步骤编号与指定名称关联。

**语法：**\
Alias $name$;\
**也可写作：**\
Alias $name$\
**示例：**

```orcainputcompound
# ----------------------------------
# This script checks 'alias' keyword
# ----------------------------------
Variable numOfSteps = 20;
Variable Range      = 4.0;
Variable distStart  = 0.4;
Variable Step       = Range/numOfSteps;
Variable distance;
Variable Energies[numOfSteps];
Variable simpleInput  = "BP86 def2-SVP def2/J";

For index from 0 to numOfSteps-1 Do
  Distance =  distStart+ index*Step;
  New_Step
    !&{simpleInput} 
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 &{Distance}
    *
  Step_End
  Alias currStep;
  print("Current step: %d\n", currStep);
  Read Energies[index] = JOB_INFO_TOTAL_EN[currStep];
EndFor

print("--------------------------------------\n");
print("       Compound Printing              \n");
print("%s  %12s  %16s \n","Step",  "Distance", "Energy");
print("--------------------------------------\n");
For index from 0 to numOfSteps - 1 Do
  Distance = distStart + index*Step;
  print("%4d  %12.4lf   %16.8lf \n", index, Distance, Energies[index]);
EndFor

End
```
:::{note}
**Alias** 命令末尾的分号 ';' 可以省略。
:::


(sec:workflowsautomation.compound_detailed.commands.autodeltascf)=
### AutoDeltaSCF

DeltaSCF 计算针对特定电子态，因此计算 DeltaSCF 单光子吸收光谱时，每条谱线至少需要设置一次 DeltaSCF 计算。谱线一多，准备工作就会迅速增加。*Compound* 提供 *AutoDeltaSCF* 对象，可自动完成这项工作。

通过显式声明创建 *AutoDeltaSCF* 对象：

**语法：**
```
AutoDeltaSCF myAutoDeltaSCF;
```

在声明时可以向 *AutoDeltaSCF* 对象传入附加设置。使用自旋纯化或自旋限制性开壳层（ROHF）形式时，需要相应设置。

**语法：**
```
AutoDeltaSCF myAutoDeltaSCF(SpinPurification = true) # Set up for spin purification
AutoDeltaSCF myAutoDeltaSCF(AutoDeltaSCFROHF = true) # Set up for ROHF
```

*AutoDeltaSCF* 对象提供以下功能：

-   AutoDeltaSCF ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf`)

-   GetNumberOfExcitations ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.getnumberofexcitations`)

-   GetOccupationString ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.getoccupationstring`)

-   IsROHFGroundState ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.isrohfgroundstate`)

-   IsTripletGroundState ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.istripletgroundstate`)

-   MakeTripletConstraintStringAlpha ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletconstraintstringalpha`)

-   MakeTripletConstraintStringBeta ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletconstraintstringbeta`)

-   MakeTripletOccupationStringAlpha ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletoccupationstringalpha`)

-   MakeTripletOccupationStringBeta ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletoccupationstringbeta`)

-   PrintSpectrum ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.printspectrum`)

-   PrintSpectralLine ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.printspectralline`)

-   SetInitialConfigurations ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.setinitialconfigurations`)

-   SetStartOfExcitedStateCalculations ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.setstartofexcitedstatecalculations`)

-   TripletGetAlphaConstraintString ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetalphaconstraintstring`)

-   TripletGetAlphaOccupationString ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetalphaoccupationstring`)

-   TripletGetBetaConstraintString ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetbetaconstraintstring`)

-   TripletGetBetaOccupationString ({ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetbetaoccupationstring`)

下例计算分子的基态及由 HOMO 到 LUMO 跃迁形成的激发态。

**示例：**

```orcainput
# Example for the usage of AutoDeltaSCF objects in compound

%Compound
  variable vInputXYZ = "inp.xyz";
	variable vMultiplicity = "1";
	variable vCharge = "0";
	variable vSolvent = "";
	variable vSpinRestriction = "UKS";
	variable vMethod = "PBE";
	variable vBasis = "def2-SVP";
	variable vNRoots = 1;

	Print("\nStarting ground state calculation.\n");

	New_Step
		! &{vSpinRestriction} &{vMethod} &{vBasis} KeepInts
		*xyzfile &{vCharge} &{vMultiplicity} &{vInputXYZ}
	Step_End

	Alias aGSStep; # Ground state step
	variable GroundStateEnergy;
	Read GroundStateEnergy = JOB_INFO_TOTAL_EN[aGSStep];

	variable vOccStr; # Occupation string
	AutoDeltaSCF DSCF; # AutoDeltaSCF variable
	DSCF.SetInitialConfigurations(StepID = aGSStep, AutoDeltaSCFNRoots = vNRoots);
	DSCF.SetStartOfExcitedStateCalculations(StepID = aGSStep);
	variable vExE; # Excited state energy

	Print("\nPerforming excited state calculation.");
	ReadMOs(aGSStep);
	vOccStr = DSCF.GetOccupationString(ExcitationID = 1);
	New_Step
		! &{vSpinRestriction} &{vMethod} &{vBasis} DeltaSCF FRSOSCF
		%scf
		AlphaConf &{vOccStr}
		DoMOM 0
		end
	Step_End
	Alias aExcitedStateStep;
	Read vExE = JOB_INFO_TOTAL_EN[aExcitedStateStep];
	Print("Initial occupation: %s; Final energy: %21.16lf\n", vOccStr, vExE);
End
```

在本例中，HOMO→LUMO 单激发 DeltaSCF 态发生了自旋对称性破缺。这是 UHF 形式下单激发 DeltaSCF 态的一般特征，因此需要对所得性质加以校正。具体做法是对所有相关性质进行自旋纯化：对每个单重态激发（更准确地说，是混合自旋激发），还须计算对应的 DeltaSCF 三重态激发。采用自旋纯化时，光谱中也就自然包含了三重态跃迁。可用 *AutoDeltaSCF* 自动计算自旋纯化的 DeltaSCF 光谱，示例见
{ref}`sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectrum`

为避免在构造 DeltaSCF 波函数时破坏自旋对称性、随后还需对全部性质作*事后校正*，可以采用基于 ROHF 的单组态态函数形式。此时，单激发 DeltaSCF 态的波函数为纯单重态，可直接使用。还可另行计算三重态跃迁并将其纳入光谱。使用 *AutoDeltaSCF* 自动计算 ROHF DeltaSCF 光谱的示例见
{ref}`sec:workflowsautomation.compound_examples.autodeltascf.rohfspectrum`

若要在 *AutoDeltaSCF* 光谱中利用点群对称性，则每条谱线的所有计算步骤都必须使用点群对称性。

目前，自旋限制性开壳层形式仅支持 ROHF，今后可能支持 ROKS。

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.getnumberofexcitations)=
### AutoDeltaSCF.GetNumberOfExcitations

**语法：**
```
res = myAutoDeltaSCF.GetNumberOfExcitations()
```

参数与返回值说明：
```
res: 整数，表示待计算的激发数。

myAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf`.

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.getoccupationstring)=
### AutoDeltaSCF.GetOccupationString

**语法：**
```
res = myAutoDeltaSCF.GetOccupationString(ExcitationID = myExcitationID)
```

参数与返回值说明：
```
res: 字符串，包含 myExcitationID 所标识单激发的 HOMO 和 LUMO 附近轨道占据数。

myExcitationID: 激发编号。

myAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.isrohfgroundstate)=
### AutoDeltaSCF.IsROHFGroundState

**语法：**
```
res = myAutoDeltaSCF.IsROHFGroundState(ExcitationID = myExcitationID)
```

参数与返回值说明：
```
res: 布尔值，指示编号为 *myExcitationID* 的 DeltaSCF ROHF 激发态计算（单重态或三重态）是否对应于 ROHF 基态计算（单重态或三重态）。

myAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf.rohfspectrum`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.istripletgroundstate)=
### AutoDeltaSCF.IsTripletGroundState

**语法：**
```
res = myAutoDeltaSCF.IsTripletGroundState(ExcitationID = myExcitationID)
```

参数与返回值说明：
```
res: 布尔值，指示编号为 myExcitationID 的 DeltaSCF 三重激发态计算是否对应于三重基态计算。

myAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectrum`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletconstraintstringalpha)=
### AutoDeltaSCF.MakeTripletConstraintStringAlpha

**语法：**
```
res = myAutoDeltaSCF.MakeTripletConstraintStringAlpha(myOccupationString)
```

参数与返回值说明：
```
res: 与 myOccupationString 对应的三重态激发的 AlphaConstr 约束字符串。

myAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。

myOccupationString: 自旋混合激发态的 AlphaConf 占据数字符串。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectralline`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletconstraintstringbeta)=
### AutoDeltaSCF.MakeTripletConstraintStringBeta

**语法：**
```
res = myAutoDeltaSCF.MakeTripletConstraintStringBeta(myOccupationString)
```

参数与返回值说明：
```
res: 与 myOccupationString 对应的三重态激发的 BetaConstr 约束字符串。

MyAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。

myOccupationString: 自旋混合激发态的 AlphaConf 占据数字符串。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectralline`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletoccupationstringalpha)=
### AutoDeltaSCF.MakeTripletOccupationStringAlpha

**语法：**
```
res = myAutoDeltaSCF.MakeTripletOccupationStringAlpha(myOccupationString)
```

参数与返回值说明：
```
res: 与 myOccupationString 对应的三重态激发的 AlphaConf 占据数字符串。

MyAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。

myOccupationString: 自旋混合激发态的 AlphaConf 占据数字符串。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectralline`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.maketripletoccupationstringbeta)=
### AutoDeltaSCF.MakeTripletOccupationStringBeta

**语法：**
```
res = myAutoDeltaSCF.MakeTripletOccupationStringBeta(myOccupationString)
```

参数与返回值说明：
```
res: 与 myOccupationString 对应的三重态激发的 BetaConf 占据数字符串。

MyAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。

myOccupationString: 自旋混合激发态的 AlphaConf 占据数字符串。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectralline`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.printspectrum)=
### AutoDeltaSCF.PrintSpectrum

**语法：**
```
myAutoDeltaSCF.PrintSpectrum(PrintROHFTriplets = false, PrintGMH = false)
```

参数与返回值说明：
```
myAutoDeltaSCF: 已调用 SetInitialConfigurations 和 SetStartOfExcitedStateCalculations 的 AutoDeltaSCF 变量。全部 DeltaSCF 计算均须事先完成。

PrintROHFTriplets: 是否输出 ROHF 三重态跃迁（默认 false）。若设为 true，则假定每次三重态 DeltaSCF 计算都紧接在相应的单重态计算之后，即每两次计算中的第二次为三重态计算。简单的混合自旋 AutoDeltaSCF 计算不能输出三重态跃迁，因为如果已计算这些跃迁，就应进行自旋纯化。启用自旋纯化时总会输出三重态跃迁。

PrintGMH: 是否按广义 Mulliken-Hush 方法计算并输出各电子激发态相对于基态的透热耦合。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.printspectralline)=
### AutoDeltaSCF.PrintSpectralLine

输出仅包含指定谱线的光谱。

**语法：**
```
myAutoDeltaSCF.PrintSpectralLine(
  OccupationString = myOccupationString, PrintROHFTriplets = false, PrintGMH = false)
```

参数与返回值说明：
```
myAutoDeltaSCF: 已调用 SetInitialConfigurations 和 SetStartOfExcitedStateCalculations 的 AutoDeltaSCF 变量。全部 DeltaSCF 计算均须事先完成。

myOccupationString: 与所选激发对应的混合自旋 *AlphaConf* 占据数字符串。

PrintROHFTriplets: 是否输出 ROHF 三重态跃迁（默认 false）。若设为 true，则假定每次三重态 DeltaSCF 计算都紧接在相应的单重态计算之后，即每两次计算中的第二次为三重态计算。简单的混合自旋 AutoDeltaSCF 计算不能输出三重态跃迁，因为如果已计算这些跃迁，就应进行自旋纯化。启用自旋纯化时总会输出三重态跃迁。

PrintGMH: 是否按广义 Mulliken-Hush 方法计算并输出各电子激发态相对于基态的透热耦合。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.setinitialconfigurations)=
### AutoDeltaSCF.SetInitialConfigurations

*SetInitialConfigurations* 设置待计算的 DeltaSCF 激发态数目及其初始组态。调用前必须完成基态 SCF 计算，并取得对应的 *Compound* 步骤编号。

**语法：**
```
myAutoDeltaSCF.SetInitialConfigurations(
  StepID = myGroundStateStepID, AutoDeltaSCFNRoots = myNRoots)

myAutoDeltaSCF.SetInitialConfigurations(
  StepID = myGroundStateStepID, EnergyInterval = myEnergyInterval)
```

参数与返回值说明：
```
myGroundStateStepID: 基态 SCF 计算对应的 Compound 步骤编号。

myNRoots: 目标根数（激发数）。对单激发按占据轨道与虚轨道之间的能量差从小到大生成初始组态，直至达到指定数目。

myEnergyInterval: 允许的最大轨道能量差。对占据轨道与虚轨道能量差低于该值的全部单激发生成初始组态。
```

必须在 *AutoDeltaSCFNRoots* 和 *EnergyInterval* 中恰选一个关键词。同时指定两者可能产生冲突。

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_detailed.commands.autodeltascf`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.setstartofexcitedstatecalculations)=
### AutoDeltaSCF.SetStartOfExcitedStateCalculations

**语法：**
```
myAutoDeltaSCF.SetStartOfExcitedStateCalculations(StepID = myGroundStateStep)
```

参数与返回值说明：
```
myGroundStateStep: 基态 SCF 计算对应的 Compound 步骤编号。

myAutoDeltaSCF: 一个 AutoDeltaSCF 变量。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetalphaconstraintstring)=
### AutoDeltaSCF.TripletGetAlphaConstraintString

**语法：**
```
res = myAutoDeltaSCF.TripletGetAlphaConstraintString(ExcitationID = myExcitationID)
```

参数与返回值说明：
```
res: 字符串，包含与 myExcitationID 所标识的单激发相对应的三重态激发中，alpha 自旋通道内受冻结与释放约束的轨道索引。

myExcitationID: 激发编号。

myAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectrum`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetalphaoccupationstring)=
### AutoDeltaSCF.TripletGetAlphaOccupationString

**语法：**
```
res = myAutoDeltaSCF.TripletGetAlphaOccupationString(ExcitationID = myExcitationID)
```

参数与返回值说明：
```
res: 字符串，包含与 myExcitationID 所标识的单激发相对应的三重态激发中，HOMO 和 LUMO 附近的 alpha 轨道占据数。

myExcitationID: 激发编号。

myAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectrum`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetbetaconstraintstring)=
### AutoDeltaSCF.TripletGetBetaConstraintString

**语法：**
```
res = myAutoDeltaSCF.TripletGetBetaConstraintString(ExcitationID = myExcitationID)
```

参数与返回值说明：
```
res: 字符串，包含与 myExcitationID 所标识的单激发相对应的三重态激发中，beta 自旋通道内受冻结与释放约束的轨道索引。

myExcitationID: 激发编号。

myAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectrum`

(sec:workflowsautomation.compound_detailed.commands.autodeltascf.tripletgetbetaoccupationstring)=
### AutoDeltaSCF.TripletGetBetaOccupationString

**语法：**
```
res = myAutoDeltaSCF.TripletGetBetaOccupationString(ExcitationID = myExcitationID)
```

参数与返回值说明：
```
res: 字符串，包含与 myExcitationID 所标识的单激发相对应的三重态激发中，HOMO 和 LUMO 附近的 beta 轨道占据数。

myExcitationID: 激发编号。

myAutoDeltaSCF: 已调用 SetInitialConfigurations 的 AutoDeltaSCF 变量。
```

**示例：**

示例见 {ref}`sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectrum`

(sec:workflowsautomation.compound_detailed.commands.orca.basenames)=
### Basenames
每次使用 *NewStep* 时，*Compound* 都会自动在变量 *Basenames* 中记录该步骤的名称，供计算运行期间查询。该变量实质上是一个向量，索引 0 对应执行任何 *new_step* 命令之前的主计算。

**示例：**
```orcainput
*xyz 0 1
  H 0.0 0.0 0.0
  H 0.0 0.0 0.8
*
%Compound
  new_step
    !BP86
  step_end
  alias lala;
  print("Basaenames[0]: %s\n", basenames[0]);
  print("Basaenames[1]: %s\n", basenames[lala]);
End
```

(sec:workflowsautomation.compound_detailed.commands.break)=
### Break
在 *For* 循环中（见 {ref}`sec:workflowsautomation.compound_detailed.commands.for`），可以用 *Break* 在满足特定条件时退出循环。语法如下：


**语法：**\
*For* *variable* *From* *Start value* *To* *End value* *Do*\
*commands*\
**break ;**\
*commands*\
*EndFor;*

**注意**　*break* 和 *break;* 两种写法均有效。

break 的实际操作是将当前循环索引设为最后一个允许值，再跳转到 *EndFor*（见 {ref}`sec:workflowsautomation.compound_detailed.commands.endfor`）。

**示例：**
```orcainput
#
# This a script to check Compound 'break' command
#
%Compound
print(" Test for 'break'\n");
print(" It should print 0, 1 and 2\n");
for i from 0 to 6 Do
  if (2*i > 4) then
    break
  endIF
  print("index: %d\n", i);
EndFor

print("Continued outside the 'for' loop\n");

End
```

(sec:workflowsautomation.compound_detailed.commands.closeFile)=
### CloseFile

在 *Compound* 中用 *openFile* 打开的文件（见 {ref}`sec:workflowsautomation.compound_detailed.commands.openFile`），必须用 *closeFile* 关闭。

**语法：**\
*closeFile*(file);

*file* 是 *openFile* 命令创建的文件指针。示例见 {ref}`sec:workflowsautomation.compound_detailed.commands.openFile`。

(sec:workflowsautomation.compound_detailed.commands.continue)=
### Continue
在 *For* 循环中（见 {ref}`sec:workflowsautomation.compound_detailed.commands.for`），可以用 *Continue* 跳过当前迭代，继续下一次迭代。语法如下：


**语法：**\
*For* *variable* *From* *Start value* *To* *End value* *Do*\
*commands*\
**continue ;**\
*commands*\
*EndFor;*

**注意**　*continue* 和 *continue;* 两种写法均有效。

continue 的实际操作是跳转到 *EndFor*（见 {ref}`sec:workflowsautomation.compound_detailed.commands.endfor`）。

**示例：**
```orcainput
# -----------------------------------------------------
# This is a script to check Compound 'continue' command
# ----------------------------------------------------
%Compound
print(" Test for 'continue'\n");
print(" It should print 0, 1, 2 and 4\n");
for i from 0 to 4 Do
  if ( i=3) then
    continue;
  endIf
  print("index: %d\n", i);
EndFor
End
```

(sec:workflowsautomation.compound_detailed.commands.dataset.declaration)=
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

**注意**　每行只能声明一个数据集。


下列函数可用于 *Dataset* 对象。

-   MakeReferenceFromDir({ref}`sec:workflowsautomation.compound_detailed.commands.dataset.makeReferenceFromDir`)
    
-   Print({ref}`sec:workflowsautomation.compound_detailed.commands.dataset.print`)

此外，还可使用下表列出的函数。setter 和 getter 函数分别修改和读取数据集的一个属性，调用方式分别为 *mySet.SetAttributeName(value);* 和 *value = mySet.GetAttributeName();*。

:::{flat-table} 数据集函数
:header-rows: 1

* - 函数
  - 说明
* - `SetSetName` / `GetSetName`
  - 数据集名称。
* - `SetSource` / `GetSource`
  - 数据集来源（例如参考文献）。
* - `SetRefFile` / `GetRefFile`
  - 数据集的 JSON 参考文件名。
* - `SetRunCMPFile` / `GetRunCMPFile`
  - 运行数据集计算所用的 *.cmp* 方法文件名。
* - `SetReadCMPFile` / `GetReadCMPFile`
  - 读回数据集结果所用的 *.cmp* 方法文件名。
* - `SetRunCommand` / `GetRunCommand`
  - 运行数据集计算的命令。
* - `SetIsPredefined` / `GetIsPredefined`
  - 数据集是否为预定义数据集。
* - `SetSuperset` / `GetSuperset`
  - 该数据集所属的超集名称。
* - `SetORCAHeadDir` / `GetORCAHeadDir`
  - 运行数据集计算所用 ORCA 的根目录。
* - `SetORCADatasetDir` / `GetORCADatasetDir`
  - 存储数据集的目录。
* - `SetGeometriesDir` / `GetGeometriesDir`
  - 包含数据集几何结构的目录。
* - `SetResultsDir` / `GetResultsDir`
  - 存储数据集计算结果的目录。
* - `SetReadProperty` / `GetReadProperty`
  - 从计算结果中读回的性质别名。
* - `SetStep` / `GetStep`
  - 与数据集关联的步骤编号。
* - `GetMolecule` / `GetNumOfMolecules`
  - 访问数据集中的分子及其数目。
* - `GetReaction` / `GetNumOfReactions`
  - 访问数据集中的反应及其数目。
* - `GetSPValue` / `GetReactionValue`
  - 单点计算或反应的参考值。
* - `GetCharges` / `GetCharge`
  - 数据集中各分子的电荷。
* - `GetMultiplicities` / `GetMultiplicity`
  - 数据集中各分子的自旋多重度。
* - `ReadReferenceFile`
  - 读取数据集的 JSON 参考文件（见 *D.MakeReferenceFromDir* 一节的示例）。
* - `RunORCA`
  - 使用 *.cmp* 方法文件运行数据集的全部计算或所选计算。
* - `ReadORCA`
  - 读回数据集的计算结果。
* - `GatherResults`
  - 将数据集的计算结果汇入参考文件。
:::



**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for dataset definition
# -----------------------------------------------------
%Compound
  dataset mySet;
  mySet.Print();
End
```

(sec:workflowsautomation.compound_detailed.commands.dataset.makeReferenceFromDir)=
### D.MakeReferenceFromDir

*MakeReferenceFromDir* 命令作用于数据集对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.dataset.declaration`）。它根据当前目录中的 *xyz 文件创建 JSON 参考文件。
**注意**　默认将所有电荷设为 0，自旋多重度设为 1。

**语法：**\
*mySet.MakeReferenceFromDir(dirName);*

参数与返回值说明：

- *mySet* 是已声明的数据集对象。

- *dirName* 是目录名，该目录中应包含 xyz 文件。


**示例：**
```orcainput
%Compound
  # ------------------------------------
  #   This is a compound script that will 
  #   check dataset.MakeReferenceFromDir 
  #   function
  #   NOTE: The script assumes that some
  #         xyz files rest in the current
  #         directory
  # ------------------------------------

  # First some definitions
  Variable name = "mySet";
  Variable numOfMolecules = 0;
  dataset mySet;
  Variable myDir="./";
  mySet.MakeReferenceFromDir(myDir);
  mySet.ReadReferenceFile();
  mySet.Print();
End
```


(sec:workflowsautomation.compound_detailed.commands.dataset.print)=
### D.Print

*Print* 命令作用于数据集对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.dataset.declaration`），输出该对象的全部详细信息。

**语法：**\
*mySet.Print();*

参数与返回值说明：

- *mySet* 是已声明的数据集对象。


**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for dataset definition
# -----------------------------------------------------
%Compound
  dataset mySet;
  mySet.Print();
End
```

(sec:workflowsautomation.compound_detailed.commands.linAlgegra.diagonalize)=
### Diagonalize
*Compound* 支持矩阵代数运算，其中一项是矩阵对角化。待对角化的矩阵**必须是对称方阵**。请注意，对角化只使用矩阵的上三角部分。运算成功后，函数返回矩阵的本征矢量和本征值。

**语法：**\
*A.Diagonalize(eigenValues, eigenVectors);*

参数与返回值说明：

- *A:* 待对角化的矩阵。
- *eigenValues:* 包含本征值的向量。
- *eigenVectors:* 由原矩阵的本征矢量构成的方阵。

**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for diagonalization
# -----------------------------------------------------
%Compound
  Variable Dim=3;
  Variable A[Dim][Dim];
  Variable eigenVal;
  Variable eigenVec;
  for i from 0 to Dim-1 Do
    for j from 0 to Dim-1 Do
      if (i<=j) then
        A[i][j] = i+j+1;
      else
        A[i][j] =  A[j][i];
      EndIf
    EndFor
  EndFor
  A.Diagonalize(eigenVal, eigenVec);
  A.PrintMatrix(); 
  eigenVal.PrintMatrix();
  eigenVec.PrintMatrix();
End
```

(sec:workflowsautomation.compound_detailed.commands.donotrunstep)=
### DoNotRunStep
将 *DoNotRunStep* 放在 *New_Step - Step_End* 块内（见 {ref}`sec:workflowsautomation.compound_detailed.commands.newstep`），可阻止该步骤作为常规作业提交。程序仍会完整准备该步输入，包括替换变量和写出文件，只跳过实际的 ORCA 运行。此命令旨在与 *ORCAFunctions* 类（见 {ref}`sec:workflowsautomation.compound_detailed.commands.orcafunctions`）配合使用，以便用户手动运行计算的各个环节。

**语法：**\
DoNotRunStep;

**示例：**
```orcainput
# ------------------------------------------------------------------
# Prepare a step but do not run it. It can be driven manually
# with the ORCAFunctions class (see the ORCAFunctions section).
# ------------------------------------------------------------------
%Compound
  New_Step
    DoNotRunStep;
    ! B3LYP def2-SVP TightSCF
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    *
  Step_End
  ORCAFunctions.ORCA_SinglePoint(0);
End
```

(sec:workflowsautomation.compound_detailed.commands.end)=
### End
每个 Compound 脚本都须以 *End* 结束，使用 *EndRun* 命令（见 {ref}`sec:workflowsautomation.compound_detailed.commands.endrun`）的情况除外。*Compound* 执行完脚本后，将控制权交回常规 ORCA 输入读取流程。ORCA 继续解析 *Compound* 部分之后的输入，但不再执行计算。

(sec:workflowsautomation.compound_detailed.commands.endrun)=
### EndRun
*EndRun* 是结束 *Compound* 脚本执行的另一种命令，可代替 *End*（见 {ref}`sec:workflowsautomation.compound_detailed.commands.endrun`）。两者的区别在于，*EndRun* 会忽略 *Compound* 块之后的全部内容，因而更便于使用 *Compound* 运行完整的工作流程。

(sec:workflowsautomation.compound_detailed.commands.endfor)=
### EndFor

所有 *For* 循环（见 {ref}`sec:workflowsautomation.compound_detailed.commands.for`）都必须用 *EndFor* 结束。语法和示例见 *For* 一节（{ref}`sec:workflowsautomation.compound_detailed.commands.for`）。

**注意**　*EndFor* 和 *EndFor;* 两种写法均可。

(sec:workflowsautomation.compound_detailed.commands.for)=
### For

*For* 循环用于执行重复任务，语法如下：

**语法：**

**For** *variable* **From** *Start value* **To** *End value* **Do**

*commands*

**EndFor** 或 **EndFor;**

*Variable* 应使用尚未定义的变量名。
*Start value* 和 *End value* 分别给出 *variable* 的起始值和终止值。两者可以是数值、预先定义的变量或这些变量的函数，唯一要求是取值必须为**整数**。循环从起始值执行至 *End value*，包含终止值本身。

**示例：**

```orcainputcompound
# ---------------------------------------
# This is a script to check 'for' loops
# ---------------------------------------

# ---------------------------------
# Some necessary initial definitions
# ----------------------------------
Variable x = {0.0, 1.0, 2.0, 3.0, 4.0};
Variable f;
Variable loopStart;
Variable upLimit;

# -----------------------------------
# Case 1. 
# Constant Start / Constant End
# -----------------------------------
print(" --------------  Case 1 --------------\n");
print("     Constant Start / Constant End    \n");
print("          f = index*x[index]          \n");
print( "      for index from 0 to 4 Do     \n");
print(" -------------------------------------\n");
for index from 0 to 4 Do
  f = index*x[index];
  print("Index: %3d    x[index]:  %.2lf   f:   %.2lf\n", index, x[index], f); 
EndFor

loopStart = 0;
upLimit   = 4;
print(" --------------  Case 2 --------------\n");
print("     Variable Start / Variable End    \n");
print("          f = index*x[index]          \n");
print( "   for index from loopStart to upLimit Do\n");
print(" -------------------------------------\n");
for index from loopStart to upLimit Do
  f = index*x[index];
  print("Index: %3d    x[index]:  %.2lf   f:   %.2lf\n", index, x[index], f); 
EndFor


loopStart  = 1;
upLimit    = 3;
print(" --------------  Case 3 --------------    \n");
print("     function Start / function End        \n");
print("          f = index*x[index]              \n");
print( "   for index from start-1 to upLimit+1 Do\n");
print(" -------------------------------------    \n");
for index from loopStart-1 to upLimit+1 Do
  f = index*x[index];
  print("Index: %3d    x[index]:  %.2lf   f:   %.2lf\n", index, x[index], f);
EndFor

End
```


(sec:workflowsautomation.compound_detailed.commands.geometry)=
### Geometry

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

-   BohrToAngs({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.BohrToAngs`)
-   CreateBSSE ({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.createBSSE`)
-   CreateFragments({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.createFragments`)
-   DisplaceAtom({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.displaceAtom`)
-   FollowNormalMode ({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.followNormalMode`)
-   GetAngle({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getAngle`)
-   GetAtomicNumbers({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getAtomicNumbers`)
-   GetBondDistance({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getBondDistance`)
-   GetCartesians({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getCartesians`)
-   GetGhostAtoms({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getGhostAtoms`)   
-   GetNumOfAtoms({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getNumOfAtoms`)
-   MoveAtomToCenter({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.moveAtomToCenter`)
-   Read({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.read`)
-   RemoveAtoms({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.removeAtoms`)
-   RemoveElements({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.removeElements`)
-   WriteXYZFile({ref}`sec:workflowsautomation.compound_detailed.commands.geometry.writeXYZFile`)
   
(sec:workflowsautomation.compound_detailed.commands.geometry.BohrToAngs)=
### G.BohrToAngs
*BohrToAngs* 命令作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`），将已载入的几何结构坐标从玻尔换算为埃，实际操作是将各坐标乘以 *0.529177249*。

**语法：**\
*myGeom.BohrToAngs();*

参数与返回值说明：

- *myGeom* 是已载入几何结构的对象。


**示例：**
```orcainput
# ----------------------------------------------------
# This is a script to check the BohrToAngs function
# -----------------------------------------------------
*xyz 0 1
  O      -1.69296787   -0.05579265    0.00556629
  H      -2.01296504    0.84704339   -0.01586469
  H      -0.73325076    0.04238910    0.00084302
*

%Compound
  Geometry myGeom;
  Variable CC;
  New_Step
    !BP86
  Step_End
  myGeom.Read();
  myGeom.BohrToAngs();
  CC = myGeom.GetCartesians();
  CC.PrintMatrix();
End
```


(sec:workflowsautomation.compound_detailed.commands.geometry.createBSSE)=
### G.CreateBSSE

*CreateBSSE* 命令作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`）。若对象包含*幽灵原子*，*CreateBSSE* 将创建以下五个文件：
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
```orcainput
# --------------------------------------------------------
# This is a scrtipt to check the geom.CreateBSSE command
# -------------------------------------------------------

*xyz 0 1
o:      -1.69296787   -0.05579265    0.00556629
h:      -2.01296504    0.84704339   -0.01586469
h:      -0.73325076    0.04238910    0.00084302
o        1.23009925    0.02698440   -0.00375550
h        1.60672086   -0.41139567    0.76236888
h        1.60236356   -0.44922858   -0.74915800
*

%Compound
  Geometry monomerA;
  variable myFilename     = "BSSE";
  Variable method         = "BP86";

  # --------------------------------------
  # Calculation for Fragment A
  # --------------------------------------
  New_Step
    !&{method} 
  Step_End

  # -------------------------------------
  # Read the geometry of Fragment A
  # -------------------------------------
  monomerA.Read();

  # -------------------------------------
  # Create the missing xyz files
  # -------------------------------------
  monomerA.CreateBSSE(filename=myFilename);

End
```

**注意**　这些文件以 XYZ 格式保存几何结构，坐标单位为**玻尔**。

(sec:workflowsautomation.compound_detailed.commands.geometry.createFragments)=
### G.CreateFragments

*CreateBSSE* 命令作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`）。若对象包含*幽灵原子*，*CreateBSSE* 将创建以下五个文件：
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
```orcainput
# --------------------------------------------------------
# This is a scrtipt to check the geom.CreateBSSE command
# -------------------------------------------------------

*xyz 0 1
o:      -1.69296787   -0.05579265    0.00556629
h:      -2.01296504    0.84704339   -0.01586469
h:      -0.73325076    0.04238910    0.00084302
o        1.23009925    0.02698440   -0.00375550
h        1.60672086   -0.41139567    0.76236888
h        1.60236356   -0.44922858   -0.74915800
*

%Compound
  Geometry monomerA;
  variable myFilename     = "BSSE";
  Variable method         = "BP86";

  # --------------------------------------
  # Calculation for Fragment A
  # --------------------------------------
  New_Step
    !&{method} 
  Step_End

  # -------------------------------------
  # Read the geometry of Fragment A
  # -------------------------------------
  monomerA.Read();

  # -------------------------------------
  # Create the missing xyz files
  # -------------------------------------
  monomerA.CreateBSSE(filename=myFilename);

End
```

**注意**　这些文件以 XYZ 格式保存几何结构，坐标单位为**玻尔**。

(sec:workflowsautomation.compound_detailed.commands.geometry.followNormalMode)=
### G.FollowNormalMode

*FollowNormalMode* 命令作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`），沿选定的简正振动模式对已载入的几何结构施加位移。

**语法：**\
*myGeom.FollowNormalMode(vibrationSN=myVibration, [ScalingFactor=myScalingFactor]);*

参数与返回值说明：

- *myGeom* 是已载入几何结构的对象。

- *vibrationSN* 是振动模式的序号。
**注意**　振动模式从 1 开始编号。

- *scalingFactor* 是简正振动模式的缩放因子，为可选参数。

**示例：**
```orcainput
# ----------------------------------------------------
# This is a script to check the followNormalMode function
# -----------------------------------------------------
*xyz 0 1
  O      -1.69296787   -0.05579265    0.00556629
  H      -2.01296504    0.84704339   -0.01586469
  H      -0.73325076    0.04238910    0.00084302
*

%Compound
  Geometry myGeom;
  Variable CC, normalModes;
  Variable res = -1;
  New_Step
    !BP86 Freq
  Step_End
  myGeom.Read();
  myGeom.FollowNormalMode(vibrationSN=7, scalingFactor=0.8);
  CC = myGeom.GetCartesians();
  CC.PrintMatrix();
End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.displaceAtom)=
### G.DisplaceAtom
*DisplaceAtom* 函数作用于几何结构对象，通过改变笛卡尔坐标移动当前结构中的指定原子。位移单位为玻尔。

**语法：**

*res = geom.DisplaceAtom(atomID, dx, dy, dz)*

参数与返回值说明：

*geom* 是已载入的几何结构对象。

*atomID* 是待移动原子的索引，从 0 开始计数。

*dx* 是沿 x 轴的位移，单位为玻尔。

*dy* 是沿 y 轴的位移，单位为玻尔。

*dz* 是沿 z 轴的位移，单位为玻尔。

**示例：**

```orcainput
# ------------------------------------
# This is to test Geometry function
#         DisplaceAtom
# ------------------------------------
%Compound
  Variable dist=0.1;
  Geometry myGeom;
  NewStep
    !BP86
    *xyz 0 1
       O  0.000  0.000   0.394
       H -0.755  0.000  -0.197
       H  0.755  0.000  -0.197
    *
  StepEnd
  myGeom.Read();
  myGeom.DisplaceAtom(0, 0.0, 0.0, -dist);  #Move the z coordinate of Oxygen
  myGeom.WriteXYZFile(filename="displaced.xyz");

End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.getAngle)=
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

**注意**　原子的排列顺序会影响结果。


**示例：**

```orcainput
# ------------------------------------
# This is to test Geometry function
#           GetAngle  
# ------------------------------------
%Compound
  Variable dist;
  Geometry myGeom;
  New_Step
    !BP86
    *xyz 0 1
       O  0.00000000  0.00000000   0.39393904
       H -0.75503878  0.00000000  -0.19696952
       H  0.75503878  0.00000000  -0.19696952
    *
  Step_End
  myGeom.Read();  #Reads teh geometry of the previous step
  print( " -------------------------------------------------------\n");
  print( "  Compound Geometry functions test (GetAngle) \n");
  print( "  It should print 103.9051 Degrees\n");
  print( " -------------------------------------------------------\n");
  print( " The angle between atom %d, atom %d and atom %d  is: %.4lf Degreess\n", 
           1, 0, 2, myGeom.GetAngle(1,0,2));

End
```


(sec:workflowsautomation.compound_detailed.commands.geometry.getAtomicNumbers)=
### G.GetAtomicNumbers
*GetAtomicNumbers* 函数作用于几何结构对象，返回一个数组，其中依次保存当前结构中各原子对应元素的原子序数。

**语法：**
*atomNumbers = geom.GetAtomicNumbers()*

*atomNumbers* 是用于接收各原子序数的变量。

*geom* 是须事先载入的几何结构对象。

**示例：**

```orcainput
*xyz 0 1
  O      -1.69296787   -0.05579265    0.00556629
  H      -2.01296504    0.84704339   -0.01586469
  H      -0.73325076    0.04238910    0.00084302
*

%Compound
  Geometry myGeom;
  Variable atomicNumbers;

  New_Step
    !BP86
  Step_End
  myGeom.Read();
  atomicNumbers = myGeom.GetAtomicNumbers();
  print("\nCompound \n");
  for i from 0 to atomicNumbers.GetSize()-1 Do
    print("Atom '%d': atomic number: %d\n", i, atomicNumbers[i]);
  EndFor
End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.getBondDistance)=
### G.GetBondDistance
*GetBondDistance* 函数作用于几何结构对象，返回两个原子之间的距离，单位为**玻尔**。

**语法：**

*res = geom.GetBondDistance(atomA, atomB)*

参数与返回值说明：

*res* 为 atomA 和 atomB 两原子之间的距离。

*geom* 是已载入的几何结构对象。

*atomA* 为 atomA 在结构中的索引。

*atomB* 为 atomB 在结构中的索引。

**注意**　索引从 0 开始。


**示例：**

```orcainput
# ------------------------------------
# This is to test Geometry function
#    GetBondDistance
# ------------------------------------
%Compound
  Variable dist;
  Geometry myGeom;
  New_Step
    !BP86
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    * 
  Step_End
  myGeom.Read();  #Reads teh geometry of the previous step
  print( " -------------------------------------------------------\n");
  print( "  Compound Geometry functions test (GetBondDistance) \n");
  print( "  It should print 1.5118\n");
  print( " -------------------------------------------------------\n");
  print( " The distance between atom %d and atom %d  is: %.4lf Bohr\n", 
           0, 1, myGeom.GetBondDistance(0,1));

End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.getCartesians)=
### G.GetCartesians

*GetCartesians* 函数作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`），返回 x、y、z 笛卡尔坐标。返回坐标的单位始终为**玻尔**。

**语法：**

*coords = geom.GetCartesians()*

参数与返回值说明：

*coords*：形状为 (*nAtoms*,3) 的数组，保存以**玻尔**为单位的笛卡尔坐标。

*geom*：已载入的几何结构对象。


**示例：**

```orcainput
# ----------------------------------------------------
# This is a script to check the GetCartesians function
# NOTE: It always return it in Bohrs!
# -----------------------------------------------------
*xyz 0 1
  O      -1.69296787   -0.05579265    0.00556629
  H      -2.01296504    0.84704339   -0.01586469
  H      -0.73325076    0.04238910    0.00084302
*

%Compound
  Geometry myGeom;
  Variable CC;
  New_Step
    !BP86
  Step_End
  myGeom.Read();
  CC = myGeom.GetCartesians();
  for i from 0 to CC.GetDim1()-1 Do
    print("%12.9lf  %12.9lf  %12.9lf\n", 
    CC[i][0], CC[i][1], CC[i][2]);
  endFor
End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.getGhostAtoms)=
### G.GetGhostAtoms   
*GetGhostAtoms* 函数作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`），返回长度为 nAtoms 的向量。其中，幽灵原子对应的元素值为 -1，其余原子对应的元素值为原子序数。

**语法：**

*ghostAtoms = geom.GetGhostAtoms()*

参数与返回值说明：

*ghostAtoms*：形状为 (*nAtoms*,1) 的整数向量。幽灵原子记为 -1，其他原子记为该元素的原子序数。

*geom*：已载入的几何结构对象。

**示例：**

```orcainput
# ----------------------------------------------------
# This is a script to check the getGhostAtoms function
# -----------------------------------------------------
*xyz 0 1
o:      -1.69296787   -0.05579265    0.00556629
h:      -2.01296504    0.84704339   -0.01586469
h:      -0.73325076    0.04238910    0.00084302
o        1.23009925    0.02698440   -0.00375550
h        1.60672086   -0.41139567    0.76236888
h        1.60236356   -0.44922858   -0.74915800
*

%Compound
  Geometry myGeom;
  Variable ghostAtoms;
  New_Step
    !BP86 
  Step_End
  myGeom.Read();
  ghostAtoms = myGeom.GetGhostAtoms();
  ghostAtoms.PrintMatrix();
End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.getgeomfromxyzfile)=
### G.GetGeomFromXYZFile
*GetGeomFromXYZFile* 从 *xyz* 文件中读取一个几何结构，并存入几何结构变量。

**语法：**\
*myGeom.GetGeomFromXYZFile(Filename="myFilename", [GeometryNumber=myNumber], [UseBohr=true/false]);*

参数与返回值说明：

*myGeom:* 预先声明的几何结构变量（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`）。

*Filename:* 必填字符串，指定 *xyz* 文件名。

*GeometryNumber:* 可选整数。当文件包含多个几何结构时，以此选择要读取的结构。默认值为 1，即第一个结构。

*UseBohr:* 可选布尔值，默认为 *False*。设为 *True* 时，文件中的坐标按玻尔而非埃解释。

**示例：**
```orcainput
# ----------------------------------------------------
# This is a script to test Geometry function
#         GetGeomFromXYZFile
# -----------------------------------------------------
%Compound
  Geometry myGeom;
  myGeom.GetGeomFromXYZFile(Filename="test.xyz", GeometryNumber=2, UseBohr=False);
  myGeom.WriteXYZFile(Filename="copy.xyz");
End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.getNumOfAtoms)=
### G.GetNumOfAtoms

*GetNumOfAtoms* 返回整数，表示当前几何结构的原子数。

**语法：**

*res = geom.GetNumOfAtoms();*

参数与返回值说明：

*res* 为返回的原子数。

*geom* 是所用几何结构变量的名称（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`）。

**示例：**
```orcainput
*xyz 0 1
  O      -1.69296787   -0.05579265    0.00556629
  H      -2.01296504    0.84704339   -0.01586469
  H      -0.73325076    0.04238910    0.00084302
*

%Compound
  Geometry myGeom;
  Variable numOfAtoms = 0;

  New_Step
    !BP86
  Step_End
  Alias currStep;
  myGeom.Read(currStep);
  numOfAtoms = myGeom.GetNumOfAtoms();
  print("\nCompound \n");
  print("Number of atoms: %d (it should print 3)\n", numOfAtoms);

End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.getnumofgeomsinxyzfile)=
### G.GetNumOfGeomsInXYZFile
*GetNumOfGeomsInXYZFile* 返回 *xyz* 文件包含的几何结构数目，可与 *GetGeomFromXYZFile*（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry.getgeomfromxyzfile`）配合使用。

**语法：**\
*num = myGeom.GetNumOfGeomsInXYZFile(Filename="myFilename");*

参数与返回值说明：

*myGeom:* 预先声明的几何结构变量（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`）。

*Filename:* 必填字符串，指定 *xyz* 文件名。

*num:* 用于接收文件中几何结构数目的整数。

**示例：**
```orcainput
# ----------------------------------------------------
# This is a script to test Geometry function
#        GetNumOfGeomsInXYZFile
# -----------------------------------------------------
%Compound
  Variable numGeoms;
  Geometry myGeom;
  numGeoms = myGeom.GetNumOfGeomsInXYZFile(Filename="test.xyz");
  print("The file contains %d geometries\n", numGeoms);
End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.moveAtomToCenter)=
### G.MoveAtomToCenter

*MoveAtomToCenter* 函数作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`），平移笛卡尔坐标，使指定原子位于原点 (0.0 0.0 0.0)。

**语法：**

*geom.MoveAtomToCenter(atom serial nubmer);*

参数与返回值说明：

*geom*：已载入的几何结构对象。

*atom serial number*：原子在几何结构中的序号。


**示例：**

```orcainput
# ----------------------------------------------------
# This is a script to check the moveAtomToCenter function
# -----------------------------------------------------
*xyz 0 1
  O      -1.69296787   -0.05579265    0.00556629
  H      -2.01296504    0.84704339   -0.01586469
  H      -0.73325076    0.04238910    0.00084302
*

%Compound
  Geometry myGeom;
  Variable CC;
  New_Step
    !BP86
  Step_End
  myGeom.Read();
  myGeom.MoveAtomToCenter(0);
  myGeom.BohrToAngs();
  CC = myGeom.GetCartesians();
  CC.PrintMatrix();
End
```
**注意**　编号**从 0 开始**，第一个原子的编号为 0，而非 1。


(sec:workflowsautomation.compound_detailed.commands.geometry.read)=
### G.Read

*Read* 函数作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`），从先前某一步的性质文件读取几何结构。

**语法：**

*geom.Read([stepID=myStepID], propertySN=myPropertySN)*

参数与返回值说明：

*geom*：将被更新的几何结构对象。

*stepID*：要读取几何结构的步骤编号。若省略，则读取前一步。

*propertySN*：所需几何结构在性质文件中的序号。若省略，则读取最后一个可用结构。

**示例：**

```orcainput
# ----------------------------------------------------
# This is a script to check the Read function for 
#   geometries
# -----------------------------------------------------
*xyz 0 1
  O      -1.69296787   -0.05579265    0.00556629
  H      -2.01296504    0.84704339   -0.01586469
  H      -0.73325076    0.04238910    0.00084302
*

%Compound
  Geometry myGeom;
  Variable CC;
  New_Step
    !BP86 opt
  Step_End
  myGeom.Read(propertySN=2);
End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.removeAtoms)=
### G.RemoveAtoms

*RemoveAtoms* 函数作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`）。它接受一份原子列表，从已载入的结构中删除这些原子，并更新几何结构对象。

**语法：**

*geom.RemoveAtoms(atom1, atom2, ...);*

参数与返回值说明：

*geom*：已载入的几何结构对象。

*atom1, atom2, ...*：待删除原子在几何结构中的序号。


**示例：**

```orcainput
# ----------------------------------------------------
# This is a script to check the RemoveAtoms function
# -----------------------------------------------------
*xyz 0 1
  O      -1.69296787   -0.05579265    0.00556629
  H      -2.01296504    0.84704339   -0.01586469
  H      -0.73325076    0.04238910    0.00084302
*

%Compound
  Geometry myGeom;
  Variable numOfAtoms;
  New_Step
    !BP86
  Step_End
  myGeom.Read();
  numOfAtoms = myGeom.GetNumOfAtoms();
  print("Number of atoms before: %d (It should print 3)\n", numOfAtoms);
  myGeom.RemoveAtoms(0);  #Remove the first atom
  numOfAtoms = myGeom.GetNumOfAtoms();
  print("Number of atoms after : %d (It should print 2)\n", numOfAtoms);
End
```
**注意**　编号**从 0 开始**，第一个原子的编号为 0，而非 1。

(sec:workflowsautomation.compound_detailed.commands.geometry.removeElements)=
### G.RemoveElements

*RemoveElements* 函数作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`），从已载入的结构中删除原子序数出现在给定列表中的所有原子。

**语法：**

*geom.RemoveElements(atomNumber1, atomicNumber2, ...);*

参数与返回值说明：

*geom*：已载入的几何结构对象。

*atomicNumber1, atomicNumber2, ...*：要从当前几何结构中删除的元素的原子序数。


**示例：**

```orcainput
# ----------------------------------------------------
# This is a script to check the RemoveElements function
# -----------------------------------------------------
*xyz 0 1
  O      -1.69296787   -0.05579265    0.00556629
  H      -2.01296504    0.84704339   -0.01586469
  H      -0.73325076    0.04238910    0.00084302
*

%Compound
  Geometry myGeom;
  Variable numOfAtoms;
  Variable CC;
  New_Step
    !BP86
  Step_End
  myGeom.Read();
  numOfAtoms = myGeom.GetNumOfAtoms();
  CC = myGeom.GetCartesians();
  CC.PrintMatrix();
  print("Number of atoms before: %d (It should print 3)\n", numOfAtoms);
  myGeom.RemoveElements(8);  #Remove the oxygen
  numOfAtoms = myGeom.GetNumOfAtoms();
  print("Number of atoms after : %d (It should print 2)\n", numOfAtoms);
  CC = myGeom.GetCartesians();
  CC.PrintMatrix();
End
```

(sec:workflowsautomation.compound_detailed.commands.geometry.writeXYZFile)=
### G.WriteXYZFile

*WriteXYZFile* 函数作用于几何结构对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry`），将当前对象的坐标以 xyz 格式写入磁盘。默认写出的坐标单位为**埃**。

**语法：**

*res = geom.WriteXYZFile(filename=myFilename, [useBohr=True/False])*

参数与返回值说明：

*res*：整数返回值。执行成功时返回 '0'。

*myFilename* 为保存坐标的文件名。

*useBohr*：可选布尔参数，取值为 "True" 或 "False"，默认为 "False"。

*geom*：已载入的几何结构对象。

**注意：** 默认单位已更改。现在默认以埃为单位写出 xyz 文件。新增参数 UseBohr，默认为 "False"；设为 "True" 时以玻尔为单位保存几何结构。

**示例：**

```orcainput
# -------------------------------------------------------
# This is a script to check the WriteXYZ function
# NOTE: By default it write the coordinates in Angstroems!
# -------------------------------------------------------
*xyz 0 1
  O      -1.69296787   -0.05579265    0.00556629
  H      -2.01296504    0.84704339   -0.01586469
  H      -0.73325076    0.04238910    0.00084302
*

%Compound
  Geometry myGeom;
  Variable res=-1;
  New_Step
    !BP86
  Step_End
  myGeom.Read();
  res = myGeom.WriteXYZFile(filename="myGeom.xyz",useBohr=false);
End
```



(sec:workflowsautomation.compound_detailed.commands.goat)=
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

-   Get_Energy ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.getEnergy`)

-   Get_Num_Of_Geometries ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.getNumOfGeometries`)

-   ParseEensembleFile ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.parseEnsembleFile`)

-   Set_Basename ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.setBasename`)

-   Print ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.print`)

-   WriteXYZFile ({ref}`sec:workflowsautomation.compound_detailed.commands.goat.writeXYZFile`)  

**示例：**

```orcainput
# Example for the usage of GOAT objects in compound
#  
# NOTE:  The file 'test.finalensemble.xyz'
#        should be availablie in the directory
%Compound
  goat myGoat;
  variable myFilename;
  myGoat.Set_Basename("test");
  myGoat.ParseEnsemblefile();
  for myGeomID from 1 to myGoat.Get_Num_of_Geometries() Do
    write2String(myFilename, "goatGeom_%d.xyz", myGeomID);
    myGoat.WriteXYZFile(geomID=myGeomID, filename=myFilename);
    print("geomID: %d Energy: %lf\n", myGeomID, myGoat.Get_Energy(geomID=myGeomID));
  EndFor
  myGoat.Print();
EndRun
```

(sec:workflowsautomation.compound_detailed.commands.goat.getEnergy)=
### Goat.Get_Energy

*Get_Energy* 函数作用于 GOAT 对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`），以双精度浮点数返回指定结构的能量。

**语法：**

*res = myGoat.Get_Energy(geomID=myGeomID)*

参数与返回值说明：

*res*：双精度浮点数，表示指定结构的能量。

*myGoat* 为已载入数据的 GOAT 对象，即已解析过系综文件（见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat.parseEnsembleFile`）。

*myGeomID*：所需结构的编号，从 1 开始。


**示例：**

  示例见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`。


(sec:workflowsautomation.compound_detailed.commands.goat.getNumOfGeometries)=
### Goat.Get_Num_Of_Geometries

*Get_Num_Of_Geometries* 函数作用于 GOAT 对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`），以整数返回当前 *GOAT* 对象中可用结构的数目。

**语法：**

*res = myGoat.Get_Num_Of_Geometries()*

参数与返回值说明：

*res*：整数，表示当前 *GOAT* 对象中的结构数。

*myGoat* 为已载入数据的 GOAT 对象，即已解析过系综文件（见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat.parseEnsembleFile`）。

**示例：**

  示例见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`。

(sec:workflowsautomation.compound_detailed.commands.goat.parseEnsembleFile)=
### Goat.ParseEnsembleFile

*ParseEnsembleFile* 函数作用于 GOAT 对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`）。它读取 GOAT 计算生成的系综文件，将各几何结构及其能量载入当前 *GOAT* 对象。

**语法：**

*res = geom.ParseEnesembleFile(filename=myFilename)*

参数与返回值说明：

*res*：整数返回值。执行成功时返回 '0'。

*myFilename* 为包含坐标的文件名。

*myGoat*：已载入的 GOAT 对象。


**示例：**

  示例见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`。

**注意：** 旧语法 Parse_Ensemble_File 仍然兼容，但今后将弃用，请避免使用。

(sec:workflowsautomation.compound_detailed.commands.goat.setBasename)=
### Goat.Set_Basename

*Set_Basename* 函数作用于 GOAT 对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`），用于设置 GOAT 计算生成的系综文件的主文件名。程序会自动在末尾添加扩展名 `'.finalensemble.xyz'`。

**语法：**

*myGoat.Set_Basename(myFilename)*

参数与返回值说明：

*myFilename* 为 GOAT 系综文件的主文件名（**不含扩展名 'finalensemble.xyz'**）。

*myGOAT*：已载入的 GOAT 对象。


**示例：**

示例见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`。

(sec:workflowsautomation.compound_detailed.commands.goat.print)=
### Goat.Print

*Print* 函数作用于 GOAT 对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`），将当前 GOAT 对象中的几何结构打印到输出文件。

**语法：**

*myGoat.Print()*

参数与返回值说明：

*myGoat*：已载入的 GOAT 对象。


**示例：**

示例见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`。

(sec:workflowsautomation.compound_detailed.commands.goat.writeXYZFile)=
### Goat.WriteXYZFile

*WriteXYZFile* 函数作用于 GOAT 对象（见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`），将指定结构写入磁盘上的 XYZ 文件。它需要两个参数：
1. 所需几何结构的编号；
2. 用于保存该结构的文件名。

**语法：**

*myGoat.WriteXYZFile(geomID=myGeomID, filename=myFilename)*

参数与返回值说明：

*myFilename:* 保存结构时使用的文件名。

*myGeomID*：所需结构的编号，从 1 开始。


**示例：**

示例见 {ref}`sec:workflowsautomation.compound_detailed.commands.goat`。


(sec:workflowsautomation.compound_detailed.commands.propertyFile.getNumOfInstances)= 
###  GetNumOfInstances
*GetNumOfInstances* 返回性质文件中指定对象的实例数。

**语法：**

*[res=] GetNumOfInstances(propertyName=myName, [step=myStep], [filename=myFilename], [baseProperty=true/false])*

*参数与返回值说明：*

*res:* 整数，表示所需性质在性质文件中的实例数。

*propertyName:* 字符串别名，指定要读取的变量。

*step:* 指定从哪一步读取性质。省略时读取最后一步的性质文件。

*filename:* 性质文件名。同时指定文件名和步骤时，程序会忽略步骤，尝试读取所给名称对应的性质文件。

**注意**　程序会在文件名末尾添加扩展名 *.property.txt*。

*baseProperty:* 布尔值 true/false，默认为 false。设为 true 时，按所指定的性质类型读取通用性质。例如，请求偶极矩时会返回最后一个偶极矩，而不区分它来自 MP2 还是 SCF。


 **示例**
```orcainput
# ----------------------------------------------------
# This is an example script for readNumOfInstances
# -----------------------------------------------------
%Compound
  Variable res = 0;
  Variable myProperty="MP2_DIPOLE_TOTAL";
  Variable myBaseProperty="DIPOLE_MOMENT_TOTAL";
  New_Step
    !MP2
    #%mp2
    #  density relaxed
    #end
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    *
  Step_End
  # First read the MP2 dipole moment
  res = GetNumOfInstances(propertyName=myProperty);
  print("Num of MP2 dipole moments   : %d\n", res);
  res = GetNumOfInstances(propertyName=myBaseProperty, Property_Base=true);
  print("Num of total dipole moments : %d\n", res);
End
```

(sec:workflowsautomation.compound_detailed.commands.goto)=
### GoTo
*GoTo* 命令允许在 *Compound* 脚本的正常执行流程中跳转。下面通过示例说明其语法。

**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for GoTo
# (It should print only 0,1,2,3)
# -----------------------------------------------------
%Compound
  Variable TCut=3;
  Variable Done;
  for i from 0 to 6 Do
    print("Index: %d\n", i);
    if (i >= TCut) then
      GoTo Done;
    EndIf
  EndFor
  Done:
    print("Done\n");
End
```

请注意，用作 *GoTo* 标签的变量必须像普通变量一样预先声明。

(sec:workflowsautomation.compound_detailed.commands.help)=
### Help
*Help* 函数可在运行时查询 *Compound* 能识别的性质，即 {ref}`sec:workflowsautomation.compound_detailed.knownProperties` 一节所列的别名。可列出所有可用性质别名，按类别筛选，并检查某个别名是否存在。这些功能有助于编写能可靠读取性质文件的脚本。

**语法：**\
*num = Help.GetNumOfProperties([PropertyCategory="myCategory"]);*\
*names = Help.GetPropertyNames([PropertyCategory="myCategory"]);*\
*valid = Help.PropertyIsValid("myProperty");*\
*Help.PrintProperties([PropertyCategory="myCategory"]);*\
*Help.PrintPropertyCategories();*

参数与返回值说明：

*num:* 接收可用性质别名数目的整数。指定类别时只统计该类别。

*names:* 预先声明的字符串数组，用于接收全部可用性质别名。指定类别时只返回该类别的别名。

*valid:* 布尔值。若 *Compound* 能识别给定的性质别名，则为 *True*，否则为 *False*。

*myCategory:* 可选字符串，将结果限定在某一性质类别内（例如 "SCF"、"CASSCF"、"Electric Properties"）。可用类别由 *Help.PrintPropertyCategories* 列出。

*Help.PrintProperties* 在输出中按类别列出全部可用别名；指定类别时只列出该类别。*Help.PrintPropertyCategories* 只列出类别名称。

与 *readProperty* 命令相同，性质别名匹配不区分大小写（见 {ref}`sec:workflowsautomation.compound_detailed.commands.propertyFile.readProperty`）。

**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for the help functions
# -----------------------------------------------------
%Compound
  Variable numOfProps;
  Variable names[200];
  Variable isValid;
  New_Step
    ! B3LYP TightSCF
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    *
  StepEnd
  numOfProps = Help.GetNumOfProperties(PropertyCategory="Electric Properties");
  print("Number of electric property aliases: %d\n", numOfProps);
  names = Help.GetPropertyNames(PropertyCategory="Electric Properties");
  for i from 0 to numOfProps-1 Do
    print("  %s\n", names[i]);
  EndFor
  isValid = Help.PropertyIsValid("SCF_Dipole_Magnitude");
  if (isValid) then
    print("'SCF_Dipole_Magnitude' is a valid alias\n");
  else
    print("'SCF_Dipole_Magnitude' is NOT a valid alias\n");
  EndIf
  # Print all aliases of one category to the output
  Help.PrintProperties(PropertyCategory="SCF");
  # Print all available categories
  Help.PrintPropertyCategories();
End
```

(sec:workflowsautomation.compound_detailed.commands.if)=
### If
*if* 块用于根据条件选择执行分支。*Compound* 中的语法如下：\
**语法：**

**If** *(expression)* **Then**

*actions*

**Else if** *(expression)* **Then**

*actions*

**Else**

*actions*

**Endif**

以下示例演示 *Compound* 中 *if* 块的用法。

```orcainputcompound
# -------------------------------------------------------------
# This is to check all available ways of 'if blocks'
# -------------------------------------------------------------
Variable x1 = 10.0;
Variable y1 = 20.0; 
Variable b1 = False;
Variable b2 = True;
Variable s1 = "alpha";
Variable s2 = "beta";
Variable s3 = "alpha";
print( " --------------------------------------------------------- \n");
print( " ----------      SUMMARY OF IF CASES        -------------- \n");
print( " --------------------------------------------------------- \n");

print(" x1: %.1lf\n", x1);
print(" y1: %.1lf\n", y1);
print(" b1: %s\n", b1.GetString());
print(" b2: %s\n", b2.GetString());
print(" s1: %s\n", s1);
print(" s2: %s\n", s2);
print(" s3: %s\n", s3);
# ****************************************************************
#                           DOUBLES
# ****************************************************************
print(" -------------------     Doubles     ---------------------- \n");
print("      Variable/constant / One operator  / if (x1>5)         \n");
print("                    No else if/No else                      \n");
if (x1>5) then
  print(" %.2lf > 5 \n", x1);
endif    
# ----------------------------------------------------------------
print("      function / Variable / One operator  / if (3*x1>y1)    \n");
print("                   no else if /   else                      \n");
if (3*x1>y1) then
  print(" 3*%.1lf > %.1lf\n", x1, y1);
else
  print(" 3*%.1lf < %.1lf\n", x1, y1);  
endif
# ----------------------------------------------------------------
print("     function / function / One operator  / if (x1-y1>-10.0) \n");
print("                    else if/else                      \n");
if (x1-y1>-10.0) then
  print(" %.2lf - %.2lf > -10.0\n", x1, y1); 
else if (x1-y1 < -10.0) then
  print(" %.2lf - %.2lf < -10.0\n", x1, y1); 
else
  print(" %.2lf - %.2lf = -10.0\n", x1, y1);  
endif
# ****************************************************************
#                          BOOLEANS
# ****************************************************************
print(" ---------------      Booleans      ---------------------------\n");
print("       Variable  /  No operator  /  if (b1)                   \n");
if (b1) then
  print("b1 is True\n");
else
  print("b1 is False\n");
endIf
# --------------------------------------------------------------------
# ---------------------------------------------------------------------
print("       Constant  / No operator  / if (true)                   \n");
if (True) then
  print( "True\n");
else
  print( "False");
endIf
# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
print("       Variable/Variable / AND operator / if (b1 and b2)                 \n");
if (b1 and b2) then
  print("(%s and %s) is true\n", b1.GetString(), b2.GetString());
else
  print("(%s and %s) is not true\n", b1.GetString(), b2.GetString());
endIf
# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
print("       Variable/Variable / OR operator / if (b1 or b2)                 \n");
if (b1 OR b2) then
  print("(%s or %s) is true\n", b1.GetString(), b2.GetString());
else
  print("(%s or %s) is not true\n", b1.GetString(), b2.GetString());
endIf
# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
print("       Bool /Doubles Function / AND operator / if (b1 and x1>y1 )\n");
if (b1 and y1>x1) then
  print("(%s and %.1lf>%.1lf) is True\n", b1.GetString(), x1, y1);
else
  print("(%s and %.1lf>%.1lf) is False\n", b1.GetString(), x1, y1);
endIf
# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
print("       Nested if / if (b2) then if (y1>x1)\n");
if (b2) then
  if (y1 > x1) then
    print ( "(%s is True) and (%.1lf>%.1lf)\n", b2.GetString(), y1, x1);
  else
    print ( "(%s is True) and (%.1lf<%.1lf)\n", b2.GetString(), y1, x1);
  endIf
else
    print ( "%s is False\n", b2.GetString());
endIf
# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
print(" ----------------      Strings     ---------------------------\n");
print(" -------------------------------------------------------------\n");
print(" -------------------------------------------------------------\n");
print("       Variable/Variable / if s1=s2\n");
if (s1=s2) then
  print("%s is same as %s \n", s1, s2);
else
  print("%s is not same as %s \n", s1, s2);
EndIf

# ---------------------------------------------------------------------
# ---------------------------------------------------------------------
print(" ----------------      Strings     ---------------------------\n");
print(" -------------------------------------------------------------\n");
print(" -------------------------------------------------------------\n");
print("       Variable/constant / if s1=\"alpha\"\n");
if (s1="alpha") then
  print("%s is same as %s \n", s1, "alpha");
else
  print("%s is not same as %s \n", s1, "alpha");
EndIf
End
```

关于语法，有以下几点需要注意：

*Else if* 和 *Else* 块都可省略。

可用的数值比较运算符为 *'\>'、'\<'、'\>='、'\<='、'='*。

可用的逻辑运算符为 *'and'* 和 *'or'*。

当前版本不支持多重括号。

目前也可以比较字符串。


(sec:workflowsautomation.compound_detailed.commands.linAlgegra.invertMatrix)=
### InvertMatrix
*Compound* 支持的矩阵代数运算还包括矩阵求逆。待求逆矩阵**必须是实方阵**。

**语法：**\
*AInvert = A.InvertMatrix();*

参数与返回值说明：

- *A:* 待求逆的矩阵。
- *AInvert:* A 的逆矩阵。也可将结果赋给 A 本身，此时 A 被更新为其逆矩阵。

**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for matrix inversion
# -----------------------------------------------------
%Compound
  Variable Dim=3;
  Variable A[Dim][Dim];
  Variable invertA, C;
  Variable res=-1;
  for i from 0 to Dim-1 Do
    for j from 0 to Dim-1 Do
      if (i=j) then
        A[i][j] = i+1;
      else
        A[i][j] =  0.0;
      EndIf
    EndFor
  EndFor
  invertA = A.invertMatrix();
  A.PrintMatrix(); 
  invertA.PrintMatrix();
  C = Mat_x_Mat(A,invertA,false, false, 1.0, 1.0);
  C.PrintMatrix();
End
```

(sec:workflowsautomation.compound_detailed.commands.linAlgegra.Mat_p_Mat)=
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
```orcainput
# ----------------------------------------------------
# This is an example script for matrix addition
# -----------------------------------------------------
%Compound
  Variable Dim=3;
  Variable A[Dim][Dim];
  Variable B[Dim][Dim];
  Variable C;
  Variable res=-1;
  for i from 0 to Dim-1 Do
    for j from 0 to Dim-1 Do
      A[i][j] = 1.0;
      B[i][j] = 2.0;
    EndFor
  EndFor
  A.PrintMatrix();
  B.PrintMatrix();
  C = Mat_p_Mat(2.0, A, 3.0, B);
  C.PrintMatrix();
End
```

(sec:workflowsautomation.compound_detailed.commands.linAlgegra.Mat_x_Mat)=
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
```orcainput
# ----------------------------------------------------
# This is an example script for matrix multiplication
# -----------------------------------------------------
%Compound
  Variable Dim=3;
  Variable A[Dim][Dim];
  Variable invertA;
  Variable C;
  Variable D;
  Variable res=-1;
  for i from 0 to Dim-1 Do
    for j from 0 to Dim-1 Do
      if (i=j) then
        A[i][j] = i+1;
      else
        A[i][j] =  0.0;
      EndIf
    EndFor
  EndFor
  A.invertMatrix(invertA);
  A.PrintMatrix(); 
  invertA.PrintMatrix();
  C = Mat_x_Mat(A,invertA,false, false, 1.0, 1.0);
  C.PrintMatrix();
  C = Mat_x_Mat(A, invertA, true, true, 1.0, 1.0);
  C.PrintMatrix();
  C = Mat_x_Mat(A, invertA, false, false, 2.0);
  C.PrintMatrix();
  C = Mat_x_Mat(A, invertA, false, false, 2.0, 3.0);
  C.PrintMatrix();
End
```

(sec:workflowsautomation.compound_detailed.commands.linAlgegra.Mat_x_Scal)=
### Mat_x_Scal
*Compound* 支持将矩阵的所有元素乘以同一个标量。函数返回缩放后的矩阵，可赋给另一矩阵，也可赋给括号中的输入矩阵，使其就地更新。

**语法：**\
*C=Mat_x_Scal(alpha, A);*

参数与返回值说明：

- *C:* 结果矩阵。
- *alpha:* 矩阵 A 各元素所乘的标量。
- *A:* 要缩放的矩阵。

**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for matrix times scalar 
# -----------------------------------------------------
%Compound
  Variable Dim=3;
  Variable A[Dim][Dim];
  Variable alpha=2.0;
  Variable C;
  for i from 0 to Dim-1 Do
    for j from 0 to Dim-1 Do
        A[i][j] = i+j;
    EndFor
  EndFor
  A.PrintMatrix();
  C = Mat_x_Scal(alpha,A);
  A = Mat_x_Scal(alpha,A);
  A.PrintMatrix();
  C.PrintMatrix();
End
```


(sec:workflowsautomation.compound_detailed.commands.newgeom)=
### NewGeom

*NewGeom* 提供一组几何结构处理功能。其基本思路是读取一个几何结构，再生成一个或多个具有所需特征的新结构。目前 *NewGeom* 下有 4 种功能，列举如下：Displace、Remove_Atom、Remove_Element。

**注意：** 旧语法 New_Geom 仍然兼容，但今后将弃用，请避免使用。

(sec:workflowsautomation.compound_detailed.commands.new_geom.displace)=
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

(sec:workflowsautomation.compound_detailed.commands.openFile)=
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
```orcainput
%Compound 

# -------------------------------------------------------------
#      This is to check all available open and close 
#                file options 
# -------------------------------------------------------------
Variable myFilename    = "myFile.txt";
Variable file;

# ---------------------------
# First open for writing
# ---------------------------
file = openFile(myFilename, "w");
write2File(file, "This is the first time we write.\n");
closeFile(file);

# ---------------------------
# Re-open to append
# ---------------------------
file = openFile(myFilename, "a");
write2File(file, "This is the second time we write.\n");
closeFile(file);

End
```

(sec:workflowsautomation.compound_detailed.commands.new_geom.remove_atom)=
#### Remove_Atom

Remove_atom 按索引从结构中移除一个原子。请注意，ORCA 中的原子索引从 0 开始。执行后，程序会将新结构以 xyz 格式保存到磁盘，仅删去指定索引对应的原子。

**语法：**

NewGeom = ( Remove_atom, atomIndex, \"filename\", stepIndex, \[geometry
Index\]);

其中：\
*atom Index* 是待移除原子的编号，可以是整数或变量。\
*filename* 是新 xyz 文件的名称，可使用带引号的字符串或先前定义的变量。程序会自动添加 xyz 扩展名。*step Index* 是提供初始几何结构的步骤编号，必须是整数。*geometry Index* 用于在相应性质文件包含多个几何结构时选择其中一个。省略时默认使用最后一个。

**示例：**

如果使用以下常规 ORCA 输入文件：

```orcainput
*xyz 0 1 
O	 2.220871067	 0.026716792	 0.000620476
H	 2.597492682	-0.411663274	 0.766744858
H	 2.593135384	-0.449496183	-0.744782026
*

%Compound "removeAtom.cmp"
```

并配合以下 Compound 文件“removeAtom.cmp”：

```orcainputcompound
Variable filename  = "newGeom";
Variable atomIndex = 0;

New_Step
  !BP86
Step_End

New_Geom = ( Remove_atom, atomIndex, filename, 1);

end
```

就会生成如下所示的 xyz 文件 'newGeom.xyz'：

```orca
2

   H         2.5974927       -0.4116633        0.7667449
   H         2.5931354       -0.4494962       -0.7447820
```

其中已删除 *atomIndex = 0* 对应的第一个原子，即氧原子。

(sec:workflowsautomation.compound_detailed.commands.new_geom.remove_elements)=
#### Remove_Element

Remove_element 与 Remove_atom 类似，但按元素的原子序数而非原子索引指定待移除的原子。语法如下：

**语法：** NewGeom = ( Remove_Element, atomic number, \"filename\",
stepIndex, \[geometry Index\]);

其中：\
*atomic number* 是要移除的原子的原子序数，可以是整数或变量。\
*filename* 是新 xyz 文件的名称，可使用带引号的字符串或先前定义的变量。程序会自动添加 xyz 扩展名。*step Index* 是提供初始几何结构的步骤编号，必须是整数。*geometry Index* 用于在相应性质文件含有多个几何结构时选择其中一个。省略时默认使用最后一个。

**示例：**

再次使用
[1.1.7.2](#sec:workflowsautomation.compound_detailed.commands.new_geom.remove_atom){reference-type="ref"
reference="sec:workflowsautomation.compound_detailed.commands.new_geom.remove_atom"} 一节的输入，
将要调用的 Compound 文件由“removeAtom.cmp”换为如下所示的“removeElement.cmp”：

```orcainputcompound
Variable filename  = "newGeom";

New_Step
  !BP86
Step_End

New_Geom = ( Remove_element, 8, filename, 1);

end
```

这样将得到与 {ref}`sec:workflowsautomation.compound_detailed.commands.new_geom.remove_atom` 一节相同的 xyz 文件，因为原始结构中原子序数为 8 的原子（即氧原子）被移除了。


(sec:workflowsautomation.compound_detailed.commands.orcafunctions)=
### ORCAFunctions
*ORCAFunctions* 类允许在 *Compound* 脚本中调用一小组 ORCA 内部驱动例程。它是保留的对象名，无须声明，供高级自定义工作流程使用，通常与使用 *DoNotRunStep* 准备的计算步骤配合使用（见 {ref}`sec:workflowsautomation.compound_detailed.commands.donotrunstep`）。

**语法：**\
*res = ORCAFunctions.ORCA_SinglePoint(StepIndex);*\
*res = ORCAFunctions.ORCA_SCFGradient(StepIndex);*\
*res = ORCAFunctions.ORCA_WriteGStepInput(StepIndex, "gname", [HessFlag], [GStepRunTyp]);*\
*res = ORCAFunctions.ORCA_UpdateOptFile(StepIndex);*\
*res = ORCAFunctions.ORCA_CallGStep(StepIndex, "gname");*

参数与返回值说明：

*StepIndex:* 用整数选择步骤（0 表示执行任何 *New_Step* 前的主作业，1 表示第一步，依此类推）。各函数使用该步的输入和数据。

*ORCA_SinglePoint:* 对指定步骤运行完整的单点计算。

*ORCA_SCFGradient:* 对指定步骤运行 SCF 梯度计算。

*ORCA_WriteGStepInput:* 为指定步骤写出具有指定名称的几何步输入文件。可选整数参数 *HessFlag* 和 *GStepRunTyp* 分别控制是否使用 Hessian 矩阵以及几何步的运行类型。

*ORCA_UpdateOptFile:* 读取指定步骤的优化文件，添加当前坐标、能量和梯度后写回。

*ORCA_CallGStep:* 对指定步骤，以给定输入文件名调用内部几何步例程。

*res:* 例程返回的整数状态码。

:::{note}
解析器能识别线性代数函数 *Mat_p_Scal*，但该函数尚未实现。请使用 *Mat_x_Scal*（见 {ref}`sec:workflowsautomation.compound_detailed.commands.linAlgegra.Mat_x_Scal`）。
:::

**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for ORCAFunctions
# -----------------------------------------------------
%Compound
  Variable res;
  New_Step
    DoNotRunStep;
    ! B3LYP def2-SVP TightSCF
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    *
  StepEnd
  res = ORCAFunctions.ORCA_SinglePoint(1);
  print("SinglePoint returned: %d\n", res);
End
```

(sec:workflowsautomation.compound_detailed.commands.newstep)=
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

(sec:workflowsautomation.compound_detailed.commands.stringrelated.print)=
### Print

用 *print* 命令可以自定义 ORCA 的输出。其语法与 C/C++ 的 printf 命令十分接近，用法如下：

**语法：**\
*print(format string, \[variables\]);*

每个变量都可使用格式说明符，并为说明符设置标志。*print* 目前支持整数、双精度浮点数和字符串三种数据类型。

格式说明符的结构如下：
*%\[flags\]\[width\]\[.precision\]specifier*

说明符和标志详见
{numref}`compoundPrintSpecifiers`

(compoundPrintSpecifiers)=
:::{table} Compound 中 print 命令的格式说明符
| 说明符 | 含义 |     |
|:----------|:--------------------------------------|:----|
| s         | 字符串 |     |
| d         | 整数 |     |
| lf        | 双精度浮点数 |     |
|           |                                       |     |
| 标志 | | |
|           |                                       |     |
| number | 字段宽度 | |
| .number | 小数位数 | |
| \- | 左对齐（默认为右对齐） | |
|           |                                       |     |
:::

字符串还可使用以下转义字符：

'\\"' 表示 '"'

'\\%' 表示 '%'

**示例：**

```orcainputcompound
# -------------------------------------------------------------
# This is to check all available print defintions 
# -------------------------------------------------------------
Variable x1    = 2.0;                        
Variable x2    = {10.0, 20.0, 30.0, 40.0};
Variable x3    = {10,   20,   30,   40};
Variable x4    = {"ten", "twenty", "thirty", "fourty"};
Variable x5 = "test";
Variable index = 2;

print( " --------------------------------------------- \n");
print( " ------ SUMMARY OF PRINT DEFINITIONS --------- \n");
print( " --------------------------------------------- \n");
# ---------- No variables ------------
print( " No variables: \n" );
# ------------- Doubles --------------
print( " -------- Doubles --------------\n");
print( " constant double ( no format)             : %lf\n", 3.5);
print( " constant double (defined width)          : %16lf\n",3.5);
print( " constant double (defined width/accuracy) : %16.8lf\n", 3.5);
print( " variable double (x1)                     : %lf\n", x1);
print( " function double 2*x1*x1                  : %lf\n", 2*x1*x1);
print( " array element double                     : %lf\n", x2[2]);
print( " array element double with var index      : %lf\n", x2[index]);
#print( " array element double with function index : %lf\n", x2[index + 1];
# ------------ Integers --------------
print( " -------- Integers --------------\n");
print( " constant integer ( no format)            : %d\n", 3);
print( " constant integeer (defined width)        : %8d\n",3);
print( " variable integer (index)                 : %d\n", index);
print( " function integer 2*index*index           : %d\n", 2*index*index);
print( " array element                            : %d\n", x3[2]);
print( " array element intteger with var index    : %lf\n",x3[index]);
# ------------  Strings --------------
print( " -------- Strings --------------\n");
print( " constant string ( no format)             : %s\n", "test");
print( " constant string (defined width)          : %8s\n","test");
print( " variable string                          : %s\n", x5);
print( " array element                            : %s\n", x4[2]);
print( " array element intteger with var index    : %s\n",x4[index]);
print(" ----------------------------------------------\n");
print(" ----------------------------------------------\n"); 
End
```

(sec:workflowsautomation.compound_detailed.commands.propertyFile.readProperty)= 
### ReadProperty
*Compound* 的一项基本功能是方便地从性质文件读取 ORCA 的计算结果。

**语法：**

*[res=] readProperty(propertyName=myName, [stepID=myStep], [filename=myFilename], [baseProperty=true/false], iEntry=iEntry)*

*参数与返回值说明：*
*res:* 可选整数返回值。如果在性质文件中找到指定性质，返回其索引；若不存在，返回 -1。

*propertyName:* 字符串别名，指定要读取的变量。

*stepID:* 指定从哪一步读取性质。省略时读取最后一步的性质文件。

*filename:* 性质文件名。若同时给出文件名和步骤编号，程序忽略步骤编号，尝试读取指定名称对应的性质文件。

**注意**　程序会在文件名末尾添加扩展名 *.property.txt*。

*baseProperty:* 布尔值 true/false，默认为 false。设为 true 时，按指定的性质类型读取通用性质。例如，请求偶极矩时返回最后一个偶极矩，而不区分它来自 MP2 还是 SCF。

*iEntry:* 整数，用于选择所需性质的某个实例。默认读取第一个可用实例。

 **示例**
```orcainput
# ----------------------------------------------------
# This is an example script for readProperty
# -----------------------------------------------------
%Compound
  Variable enDirect=0.0;
  Variable enFilename=0.0;
  Variable myProperty="DFT_Total_en";
  Variable basename="compound_example_properertFile_readProperty";
  Variable newBasename ="newFilename";
  Variable res = -1;
  NewStep
    !BP86
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    *
  StepEnd
  NewStep
    !B3LYP
  StepEnd
  # First read the energy directly
  res = enDirect.ReadProperty(propertyName=myProperty, stepID=2);
  print("res : %d\n", res);
  # Now read the same energy through filename
  SysCmd("cp %s_Compound_2.property.txt %s.property.txt", basename, newBasename);
  enFilename.ReadProperty(propertyName=myProperty, filename=newBasename);
  print(" Energy direct    : %.9lf\n", enDirect);
  print(" Energy from file : %.9lf\n", enFilename);
  print("Difference between 2 energies : %.12lf\n", enDirect-enFilename);
End
```


(sec:workflowsautomation.compound_detailed.commands.read_geom)=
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

(sec:workflowsautomation.compound_detailed.commands.orca.readMOs)=
### ReadMOs

ReadMOs 从先前的某一步读取分子轨道。

**语法：**\
*ReadMOs(stepNumber);*

参数与返回值说明：

- *stepNumber:* 指定从哪一步读取轨道。

**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for ReadMOs
# -----------------------------------------------------
%Compound
  Variable step = 1;
  New_Step
    !BP86
    *xyzfile 0 1 h2o.xyz
  Step_End

  ReadMOs(step);
  New_Step
    !BP86
  Step_End
End
```

(sec:workflowsautomation.compound_detailed.commands.readBasis)=
### ReadBasis
*ReadBasis*（也写作 *Read_Basis*）让下一计算步骤从先前某一步的 GBW 文件读取基组，而不使用内置基组库。其用法与 *ReadMOs*（见 {ref}`sec:workflowsautomation.compound_detailed.commands.orca.readMOs`）完全相同，但读取的是基组。参数可以是先前步骤的编号或别名（见 {ref}`sec:workflowsautomation.compound_detailed.commands.alias`）。

**语法：**\
ReadBasis *step*;\
Read_Basis *step*;

*step* 是整数步骤编号或步骤别名。

**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for ReadBasis
# -----------------------------------------------------
%Compound
  New_Step
    ! BP86 def2-SVP TightSCF
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    *
  StepEnd
  Alias Step1;
  # The following step reads the basis from step 1
  ReadBasis Step1;
  New_Step
    ! DLPNO-CCSD(T) TightSCF
  StepEnd
End
```

(sec:workflowsautomation.compound_detailed.commands.stringrelated.getBasename)=
### S.GetBasename

在 *Compound* 中，字符串具有普通变量的全部功能，此外还提供若干字符串专用函数。*GetBasename* 会搜索字符串；若找到点号，则返回点号前的部分。

**语法：**

*result = source.GetBasename();*

*参数说明：*

*result* 为返回的字符串。

*source* 为原字符串。

**注意**　如果原字符串不含点号，返回值是原字符串的副本。

**示例：**

```orcainput
# ------------------------------------------------------
# This is an example script for string related functions:
#    - GetBasename
#    - GetSuffix
#    - GetChar
# ------------------------------------------------------
%Compound
  Variable original = "lala.xyz";
  Variable basename, suffix;
  Variable constructed = "";
  basename = original.GetBasename();
  suffix   = original.GetSuffix();
  for i from 0 to original.stringlength()-1 Do
    write2String(constructed,"%s%s", constructed, original.GetChar(i));
  endfor
  print("Original    : %s\n", original);
  print("Basename    : %s\n", basename);
  print("Sufix       : %s\n", suffix);
  print("Constructed : %s\n", constructed);
End
```
(sec:workflowsautomation.compound_detailed.commands.stringrelated.getChar)=
### S.GetChar

在 *Compound* 中，字符串除了具有普通变量的全部功能外，还有若干专用函数，*GetChar* 即为其中之一。该函数搜索字符串，如果其中含有点号，则返回点号之后的部分。

**语法：**

*result = source.GetChar(index);*

*参数说明：*

*result* 为返回的字符串。

*index* 是字符在字符串中的索引。索引从 **0** 开始计数，而非 1。

*source* 为原字符串。

**注意**　如果索引大于字符串长度或为负数，程序将退出。

**示例：**

```orcainput
# ------------------------------------------------------
# This is an example script for string related functions:
#    - GetBasename
#    - GetSuffix
#    - GetChar
# ------------------------------------------------------
%Compound
  Variable original = "lala.xyz";
  Variable basename, suffix;
  Variable constructed = "";
  basename = original.GetBasename();
  suffix   = original.GetSuffix();
  for i from 0 to original.stringlength()-1 Do
    write2String(constructed,"%s%s", constructed, original.GetChar(i));
  endfor
  print("Original    : %s\n", original);
  print("Basename    : %s\n", basename);
  print("Sufix       : %s\n", suffix);
  print("Constructed : %s\n", constructed);
End
```

(sec:workflowsautomation.compound_detailed.commands.stringrelated.getSuffix)=
### S.GetSuffix

在 *Compound* 中，字符串具有普通变量的全部功能，此外还提供若干字符串专用函数。*GetSuffix* 会搜索字符串；若找到点号，则返回点号后的部分。

**语法：**

*result = source.GetSuffix();*

*参数说明：*

*result* 为返回的字符串。

*source* 为原字符串。

**注意**　如果原字符串不含点号，结果为空字符串。

**示例：**

```orcainput
# ------------------------------------------------------
# This is an example script for string related functions:
#    - GetBasename
#    - GetSuffix
#    - GetChar
# ------------------------------------------------------
%Compound
  Variable original = "lala.xyz";
  Variable basename, suffix;
  Variable constructed = "";
  basename = original.GetBasename();
  suffix   = original.GetSuffix();
  for i from 0 to original.stringlength()-1 Do
    write2String(constructed,"%s%s", constructed, original.GetChar(i));
  endfor
  print("Original    : %s\n", original);
  print("Basename    : %s\n", basename);
  print("Sufix       : %s\n", suffix);
  print("Constructed : %s\n", constructed);
End
```

(sec:workflowsautomation.compound_detailed.commands.statistics)=
### 统计函数
*Compound* 提供一组统计函数，既可作用于预先声明的双精度数组（*IMIN* 和 *IMAX* 使用整数数组），也可直接作用于方括号中给出的数值列表。

**语法：**\
*result =* *func*(*myArray*);\
*result =* *func*(*[value1, value2, ...]*);

可用的函数如下：

- *MIN*、*DMIN*：双精度数组或列表的最小值
- *MAX*、*DMAX*：双精度数组或列表的最大值
- *IMIN*：整数数组或列表的最小值
- *IMAX*：整数数组或列表的最大值
- *MEAN*：双精度数组或列表的平均值
- *MAD*：双精度数组或列表的平均绝对偏差
- *VARIATION*：双精度数组或列表的方差
- *STDDEV*：双精度数组或列表的标准差

结果可以赋给任意数值变量。

**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for the statistics functions
# -----------------------------------------------------
%Compound
  Variable array[5];
  Variable minVal, maxVal, meanVal, stdVal, listMin;
  array[0] = 3.0;
  array[1] = 1.0;
  array[2] = 4.0;
  array[3] = 1.5;
  array[4] = 2.5;
  minVal  = MIN(array);
  maxVal  = MAX(array);
  meanVal = MEAN(array);
  stdVal  = STDDEV(array);
  print("MIN    : %lf\n", minVal);
  print("MAX    : %lf\n", maxVal);
  print("MEAN   : %lf\n", meanVal);
  print("STDDEV : %lf\n", stdVal);
  # The same functions accept an inline list of values
  listMin = MIN([3.0, 1.0, 4.0, 1.5, 2.5]);
  print("List MIN: %lf\n", listMin);
End
```

此外，以下数学函数、常数和逻辑运算符可用于任何 *Compound* 表达式：

- *ABS, ACOS, ASIN, ATAN, COS, SIN, TAN, COSH, SINH, TANH, EXP, LOG, LN, SQRT, ROUND*
- 常数 *PI* 和 *E*
- 逻辑运算符 *AND*、*OR*、*NOT*

(sec:workflowsautomation.compound_detailed.commands.endstep)=
### StepEnd

StepEnd 标志着一份 ORCA 输入的结束。在 Compound 块内，以 *New_Step* 开始的 ORCA 输入必须以此指令收尾（见 {ref}`sec:workflowsautomation.compound_detailed.commands.newstep`）。

**注意：** 旧语法 New_Step/Step_End 仍然兼容，但今后将弃用，请避免使用。

(sec:workflowsautomation.compound_detailed.commands.syscmd)=
### Sys_cmd

Sys_cmd 读取并执行一条系统命令。

**语法：**\
Sys_cmd *command*

**示例：**

```orca
SYS_CMD "orca_mapspc test.out SOCABS -x0700 -x1900 -w0.5 -eV -n10000 "
```

(sec:workflowsautomation.compound_detailed.commands.timerrelated.timer)=
### Timer

*timer* 是用于记录 Compound 任务耗时的对象。使用前须先声明。其声明方式与普通变量略有不同，因为必须显式指定类型。

**语法**

*timer myTimer;*

*其中*

使用 *timer* 代替常规的 *variable* 命令，将变量类型显式设为 *compTimer*。

*myTimer* 是该对象的一个普通实例。


**示例：**

```orcainputcompound
# -----------------------------------------------
# This is to test timer functions.  
# --------------------------------
timer tm;
Variable x = 0.0;
tm.start();
for index from 0 to 100000 Do
  x = x + 0.1;
EndFor
tm.stop();
x = tm.Total();
print( "------------------------------\n");
print( "   Compound - Timer Results   \n");
print( "------------------------------\n");
print( " First total time:   %.2lf\n", x); 

x = tm.total();
tm.Reset();
tm.Start();
for index from 0 to 200000 Do
  x = x + 0.1;
EndFor
tm.Stop();
x = tm.total();

print( " Second total time:   %.2lf\n", x); 
End
```

以下函数专用于 *Timer* 对象。

- Last ({ref}`sec:workflowsautomation.compound_detailedd.commands.timer.last`)

- Reset ({ref}`sec:workflowsautomation.compound_detailedd.commands.timer.reset`)

- Start ({ref}`sec:workflowsautomation.compound_detailedd.commands.timer.start`)

- Stop ({ref}`sec:workflowsautomation.compound_detailedd.commands.timer.stop`)

- Total ({ref}`sec:workflowsautomation.compound_detailedd.commands.timer.total`)

(sec:workflowsautomation.compound_detailedd.commands.timer.last)=
### T.Last 

Last 作用于 *timer* 对象，以实数返回最近一次计时的值。

**语法**

*myTimer.Last();*

*参数说明：*

*myTimer:* 先前已初始化的 *timer* 对象。

**示例：**

```orcainputcompound
# -----------------------------------------------
# This is to test timer functions.  
# --------------------------------
timer tm;
Variable x = 0.0;
tm.start();
for index from 0 to 100000 Do
  x = x + 0.1;
EndFor
tm.stop();
x = tm.Total();
print( "------------------------------\n");
print( "   Compound - Timer Results   \n");
print( "------------------------------\n");
print( " First total time:   %.2lf\n", x); 

x = tm.total();
tm.Reset();
tm.Start();
for index from 0 to 200000 Do
  x = x + 0.1;
EndFor
tm.Stop();
x = tm.total();

print( " Second total time:   %.2lf\n", x); 
End
```
**注意**　使用 Last 之前，除了声明 *timer* 对象外，还必须用 *Start* 初始化该对象（见 {ref}`sec:workflowsautomation.compound_detailedd.commands.timer.start`）。


(sec:workflowsautomation.compound_detailedd.commands.timer.reset)=
### T.Reset 

*Reset* 作用于 *timer* 对象，将计时器恢复到初始状态。

**语法**

*myTimer.Reset();*

*参数说明：*

*myTimer:* 先前已初始化的 *timer* 对象。

**示例：**

```orcainputcompound
# -----------------------------------------------
# This is to test timer functions.  
# --------------------------------
timer tm;
Variable x = 0.0;
tm.start();
for index from 0 to 100000 Do
  x = x + 0.1;
EndFor
tm.stop();
x = tm.Total();
print( "------------------------------\n");
print( "   Compound - Timer Results   \n");
print( "------------------------------\n");
print( " First total time:   %.2lf\n", x); 

x = tm.total();
tm.Reset();
tm.Start();
for index from 0 to 200000 Do
  x = x + 0.1;
EndFor
tm.Stop();
x = tm.total();

print( " Second total time:   %.2lf\n", x); 
End
```


(sec:workflowsautomation.compound_detailedd.commands.timer.start)=
### T.Start 

*Start* 作用于 *timer* 对象，将计时器置于初始状态。

**语法**

*myTimer.Start();*

*参数说明：*

*myTimer:* 先前已初始化的 *timer* 对象。

**示例：**

```orcainputcompound
# -----------------------------------------------
# This is to test timer functions.  
# --------------------------------
timer tm;
Variable x = 0.0;
tm.start();
for index from 0 to 100000 Do
  x = x + 0.1;
EndFor
tm.stop();
x = tm.Total();
print( "------------------------------\n");
print( "   Compound - Timer Results   \n");
print( "------------------------------\n");
print( " First total time:   %.2lf\n", x); 

x = tm.total();
tm.Reset();
tm.Start();
for index from 0 to 200000 Do
  x = x + 0.1;
EndFor
tm.Stop();
x = tm.total();

print( " Second total time:   %.2lf\n", x); 
End
```


(sec:workflowsautomation.compound_detailedd.commands.timer.stop)=
### T.Stop

*Stop* 作用于 *timer* 对象，使计时器停止计时。

**语法**

*myTimer.Stop();*

*参数说明：*

*myTimer:* 先前已初始化的 *timer* 对象。

**示例：**

```orcainputcompound
# -----------------------------------------------
# This is to test timer functions.  
# --------------------------------
timer tm;
Variable x = 0.0;
tm.start();
for index from 0 to 100000 Do
  x = x + 0.1;
EndFor
tm.stop();
x = tm.Total();
print( "------------------------------\n");
print( "   Compound - Timer Results   \n");
print( "------------------------------\n");
print( " First total time:   %.2lf\n", x); 

x = tm.total();
tm.Reset();
tm.Start();
for index from 0 to 200000 Do
  x = x + 0.1;
EndFor
tm.Stop();
x = tm.total();

print( " Second total time:   %.2lf\n", x); 
End
```

(sec:workflowsautomation.compound_detailedd.commands.timer.total)=
### T.Total 

*Total* 作用于 *timer* 对象，以实数返回累计时间。

**语法**

*myTimer.Total();*

*参数说明：*

*myTimer:* 先前已初始化的 *timer* 对象。

**示例：**

```orcainputcompound
# -----------------------------------------------
# This is to test timer functions.  
# --------------------------------
timer tm;
Variable x = 0.0;
tm.start();
for index from 0 to 100000 Do
  x = x + 0.1;
EndFor
tm.stop();
x = tm.Total();
print( "------------------------------\n");
print( "   Compound - Timer Results   \n");
print( "------------------------------\n");
print( " First total time:   %.2lf\n", x); 

x = tm.total();
tm.Reset();
tm.Start();
for index from 0 to 200000 Do
  x = x + 0.1;
EndFor
tm.Stop();
x = tm.total();

print( " Second total time:   %.2lf\n", x); 
End
```


(sec:workflowsautomation.compound_detailed.commands.variables.general)=
### 变量概述

*Compound* 语言以变量为基础。与其他编程语言类似，使用变量涉及声明和赋值。在 *Compound* 中，变量必须先声明再赋值，这与 C 等语言的语法一致。Python 等语言则允许直接给未声明的变量赋值。Compound 中唯一的例外是 for 循环的索引变量，它不需要预先声明。

*Compound* 支持以下变量数据类型：

-   整数（Integer）

-   双精度浮点数（Double）

-   字符串（String）

-   布尔值（Boolean）

-   文件指针

此外，*Compound* 也支持 *Geometry* 和 *Timer* 类型的变量，其用法分别见 {ref}`sec:workflowsautomation.compound_detailed.commands.geometry` 和 {ref}`sec:workflowsautomation.compound_detailed.commands.timerrelated.timer`。

*Compound* 中每个变量的用法主要分为三类：

- 声明（见 {ref}`sec:workflowsautomation.compound_detailed.commands.variables.general`）
  
- 赋值（见 {ref}`sec:workflowsautomation.compound_detailed.commands.variables.assignement`）
  
- 变量函数（见 {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions`）

(sec:workflowsautomation.compound_detailed.commands.variables.declaration)=
### 变量声明

目前 *Compound* 支持 6 种变量声明方式，语法如下：

**语法：**

**A.** *Variable name;*

**B.** *Variable name1, name2;*

**C.** *Variable name=value;*

**D.** *Variable name\[$n$\];*

**E.** *Variable name\[$n1$\]\[$n2$\];*

**F.** *Variable name={value1, value2, \...}*;



**注意**　在旧版 *Compound* 中，如果变量是大小未知的矩阵，必须使用以下语法声明：

*Variable name = \[\];*

现在无需再写空方括号，可以按方式 *A* 像普通变量一样声明。

**示例**

```orcainputcompound
# -------------------------------------------------------------
# This is to check all available ways of 
#   Variable declaration in Compound
# -------------------------------------------------------------
Variable size = 5;
Variable x1;                              #caseA
Variable x2,x3;                           #caseB
Variable x4 = 1.0;                        #caseC
Variable x5 = 0;                          #caseC
Variable x6 = "Test";                     #caseC
Variable x7 = True;                       #caseC
Variable x8 = 2*x4;                       #caseC
Variable x9 = x6;                         #caseC
Variable x10 = x7;                        #caseC
Variable x11;                             #caseA
Variable x12[3];                          #caseD
Variable x12b[size-2];                    #caseD
Variable x12c[size][size-1];              #caseE
x12b[1] = 4.0;
x12c[2][2] = 7.0;
Variable x13[3][3];                       #caseE
Variable x14 = {2.0, 4*x4, 2, "lala"};    #caseF
Variable x15 = {0, 1, 2, 3, 4};
Variable x15b = {0, 1, 2, 3, 4};
Variable x15c[x15[x15b[2]-1]+2]; 
Variable x16, x17=x10, x18;
Variable x19=2.0, x20, x21[2], x23[size][size];
print( " --------------------------------------------- \n");
print( " ---------- SUMMARY OF DEFINITIONS ----------- \n");
print( " --------------------------------------------- \n");
print( " x4 (1.0)          :  %.2lf\n", x4);
print( " x5 (0)            :  %.2d\n",  x5);
print( " x6 (\"Test\")       :  %s\n",    x6);
if (x7) then 
  print(" x7 (True)         :  TRUE\n");
else
  print(" x7 (True)         :  FALSE\n");
endIf
print(" x8 (2*x4)         :  %.2lf\n", x8);
print(" x9 (x6)           :  %s\n", x9);
print(" x12b[1] (4.0)     :  %lf\n", x12b[1]);
print(" x12c[2][2] (7.0)  :  %lf\n", x12c[2][2]);
print(" Variable x14 = {2.0, 4*x4, 2, \"lala\"};\n");
print(" x14[0]            :  %lf\n", x14[0]);
print(" x14[1]            :  %lf\n", x14[1]);
print(" x14[2]            :  %d\n",  x14[2]);
print(" x14[3]            :  %s\n",  x14[3]);
print(" Variable x15  = {0, 1, 2, 3, 4};\n");
print(" Variable x15b = {0, 1, 2, 3, 4};\n");
print(" Variable x15c[x15[x15b[2]-1]+2];\n"); 
print(" x15c.GetSize()    :  %d\n",  x15c.GetSize());
print(" ----------------------------------------------\n");
print(" ----------------------------------------------\n"); 
End
```

各种变量声明方式的说明如下：\
**方式 A** 最简单，只声明一个变量名。

**方式 B** 与 *A* 类似，但可以同时声明多个变量。

**方式 C** 在声明变量的同时赋予初值。此时 *Compound* 会根据给定值自动推断变量类型。

**方式 D** 声明指定大小的一维数组。

**方式 E** 声明指定大小的二维数组。指定维度时也可以用先前定义的整数变量代替数值。

**方式 F** 使用给定的值列表定义数组。数组大小由列表长度自动确定，列表中的值不必都属于同一类型。

**注意**　以往使用方式 *F* 时必须在变量名后加空方括号，现在已无此要求。

**注意**　每条声明末尾都必须有 **;**，省略分号会导致未定义的行为。

(sec:workflowsautomation.compound_detailed.commands.variables.assignement)=
### 变量赋值

变量赋值的语法很简单。

**语法：**\
*VariableName = CustomFunction;*

*参数说明：*

*VariableName* 是已声明的变量。

*CustomFunction* 是数学表达式。

**示例：**

```orcainputcompound
# -------------------------------------------------------------
# This is to check all available ways of variable assignement
#   (It does not take care of 'with' we will have a separate
#         file for this)
# -------------------------------------------------------------

# -----------------------------------
# Some necessary initial declarations
# -----------------------------------
Variable x1, x2, x3, x4;  
Variable y1, y2, y3, y4;
Variable x5[4]; 
Variable y5[4];                        
Variable x6[3][3];                      
Variable y6[3][3];

# -----------------------------------
# Now the assignements
# -----------------------------------
#Scalars doubles
x1 = 1.0;
y1 = 2*x1;
#Scalars integers
x2 = 1;
y2 = 2*x2;
#Scalars strings
x3 = "test";
y3 = x3;
#Scalars bools
x4 = True;
y4 = x4;
#1D Arrays
x5[0] = 2.0;
y5[0] = x5[0];
x5[1] = 1;
y5[1] = 2*x5[1];
x5[2] = "test";
y5[2] = x5[2];
x5[3] = True;
y5[3] = x5[3];
#2D Arrays
x6[0][0] = 1.0;
y6[0][0] = 2*x6[0][0];
print( " --------------------------------------------- \n");
print( " ---------- SUMMARY OF ASSIGNMENTS ---------- \n");
print( " --------------------------------------------- \n");
print( " ---------------- Scalars -------------------- \n");
print( " x1         :  %.2lf\n", x1);
print( " y1         :  %.2lf\n", y1);
print( " x2         :  %d\n", x2);
print( " y2         :  %d\n", y2);
print( " x3         :  %s\n", x3);
print( " y3         :  %s\n", y3);
print( " ---------------- 1D - Arrays----------------- \n");
print( " x5[0]      :  %.2lf\n", x5[0]);
print( " y5[0]      :  %.2lf\n", y5[0]);
print( " x5[1]      :  %d\n", x5[1]);
print( " y5[1]      :  %d\n", y5[1]);
print( " x5[2]      :  %s\n", x5[2]);
print( " y5[2]      :  %s\n", y5[2]);
print( " ---------------- 2D - Arrays----------------- \n");
print( " x6[0][0]   :  %lf\n", x6[0][0]);
print( " y6[0][0]   :  %lf\n", y6[0][0]);
print(" ----------------------------------------------\n");
print(" ----------------------------------------------\n"); 
End
```

**注意**　变量赋值语句必须以 **';'** 结束。

(sec:workflowsautomation.compound_detailed.commands.variables.functions)=
### 变量函数

*Compound* 变量提供若干用于提取变量信息的函数。当前版本中，这些函数的调用方式如下：


**语法：**\
VariableName.Function();

其中 *VariableName* 是已声明的变量。具体返回值取决于所调用的 *Function*。


*Compound* 目前支持以下函数：

-  GetBool() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getBool` 
-  GetDim1() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getDim1` 
-  GetDim2() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getDim2` 
-  GetDouble() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getDouble` 
-  GetInteger() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getInteger` 
-  GetSize() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getSize` 
-  GetString() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.getString` 
-  PrintMatrix() {ref}`sec:workflowsautomation.compound_detailed.commands.variables.functions.printMatrix` 
  
**示例：**

```orcainputcompound
# -------------------------------------------------------------
# This is to check all available ways of variable assignement
#   (It does not take care of 'with' we will have a separate
#         file for this)
# -------------------------------------------------------------

# -----------------------------------
# Some necessary initial declarations
# -----------------------------------
Variable x1, x2, x3, x4;  
Variable y1, y2, y3, y4;
Variable x5[4]; 
Variable y5[4];                        
Variable x6[3][3];                      
Variable y6[3][3];

# -----------------------------------
# Now the assignements
# -----------------------------------
#Scalars doubles
x1 = 1.0;
y1 = 2*x1;
#Scalars integers
x2 = 1;
y2 = 2*x2;
#Scalars strings
x3 = "test";
y3 = x3;
#Scalars bools
x4 = True;
y4 = x4;
#1D Arrays
x5[0] = 2.0;
y5[0] = x5[0];
x5[1] = 1;
y5[1] = 2*x5[1];
x5[2] = "test";
y5[2] = x5[2];
x5[3] = True;
y5[3] = x5[3];
#2D Arrays
x6[0][0] = 1.0;
y6[0][0] = 2*x6[0][0];
print( " --------------------------------------------- \n");
print( " ---------- SUMMARY OF ASSIGNMENTS ---------- \n");
print( " --------------------------------------------- \n");
print( " ---------------- Scalars -------------------- \n");
print( " x1         :  %.2lf\n", x1);
print( " y1         :  %.2lf\n", y1);
print( " x2         :  %d\n", x2);
print( " y2         :  %d\n", y2);
print( " x3         :  %s\n", x3);
print( " y3         :  %s\n", y3);
print( " ---------------- 1D - Arrays----------------- \n");
print( " x5[0]      :  %.2lf\n", x5[0]);
print( " y5[0]      :  %.2lf\n", y5[0]);
print( " x5[1]      :  %d\n", x5[1]);
print( " y5[1]      :  %d\n", y5[1]);
print( " x5[2]      :  %s\n", x5[2]);
print( " y5[2]      :  %s\n", y5[2]);
print( " ---------------- 2D - Arrays----------------- \n");
print( " x6[0][0]   :  %lf\n", x6[0][0]);
print( " y6[0][0]   :  %lf\n", y6[0][0]);
print(" ----------------------------------------------\n");
print(" ----------------------------------------------\n"); 
End
```

(sec:workflowsautomation.compound_detailed.commands.variables.functions.getBool)=
### V.GetBool()

如果变量是布尔值或整数，此函数返回一个布尔值。对于整数，0 对应 *false*，其余整数均对应 *true*。对于其他类型，程序会报错并终止。


**语法：**

*myVar.GetBool();*

*参数说明：*

*myVar* 是已初始化的变量。

**示例**

```orcainput
# ----------------------------------------------------
# This is an example script for 
#  Variable functions
# -----------------------------------------------------
%Compound
  Variable double=1.0;
  Variable integer=2;
  Variable iToBool = integer.GetBool();
  Variable boolean=false;

  print("----------------------------------------\n");
  print("     Results for translation functions \n");
  print("Double  to integer : %d    (it should print 1)\n", double.GetInteger());
  print("Integer to double  : %.2lf (it should print 2.00)\n", integer.GetDouble());
  print("Boolean to string  : %s    (it should print FALSE)\n", boolean.GetString());
  print("Integer to boolean : %s    (it should print TRUE)\n", iToBool.GetString());
  print("Double  to string  : %s    (it should print 1.00000000000000000000e+00)\n", double.GetString());
  print("Integer to string  : %s    (it should print 2)\n", integer.GetString());
End
```

(sec:workflowsautomation.compound_detailed.commands.variables.functions.getDim1)=
### V.GetDim1()

此函数返回数组第一维的长度。如果变量是标量，则返回 1。

**语法：**

*myVar.GetDim1();*

*参数说明：*

*myVar* 是已初始化的变量。

**示例**

```orcainput
# ----------------------------------------------------
# This is an example script for 
#  Variable functions
# -----------------------------------------------------
%Compound
  Variable dim1, dim2, size;
  Variable A;
  Variable B[3];
  Variable C[3][2];

  print("----------------------------------------\n");
  print("          Results for scalar  \n");
  print("Dim1 : %d (it should print 1)\n", A.GetDim1());
  print("Dim2 : %d (it should print 1)\n", A.GetDim2());
  print("Size : %d (it should print 1)\n", A.GetSize());
  print("----------------------------------------\n");
  print("          Results for 1D-Array  \n");
  print("Dim1 : %d (it should print 3)\n", B.GetDim1());
  print("Dim2 : %d (it should print 1)\n", B.GetDim2());
  print("Size : %d (it should print 3)\n", B.GetSize());
  print("----------------------------------------\n");
  print("          Results for 2D-Array  \n");
  print("Dim1 : %d (it should print 3)\n", C.GetDim1());
  print("Dim2 : %d (it should print 2)\n", C.GetDim2());
  print("Size : %d (it should print 6)\n", C.GetSize());
End
```


(sec:workflowsautomation.compound_detailed.commands.variables.functions.getDim2)=
### V.GetDim2()

此函数返回数组第二维的长度。如果变量是标量或一维数组，则返回 1。

**语法：**

*myVar.GetDim2();*

*参数说明：*

*myVar* 是已初始化的变量。

**示例**

```orcainput
# ----------------------------------------------------
# This is an example script for 
#  Variable functions
# -----------------------------------------------------
%Compound
  Variable dim1, dim2, size;
  Variable A;
  Variable B[3];
  Variable C[3][2];

  print("----------------------------------------\n");
  print("          Results for scalar  \n");
  print("Dim1 : %d (it should print 1)\n", A.GetDim1());
  print("Dim2 : %d (it should print 1)\n", A.GetDim2());
  print("Size : %d (it should print 1)\n", A.GetSize());
  print("----------------------------------------\n");
  print("          Results for 1D-Array  \n");
  print("Dim1 : %d (it should print 3)\n", B.GetDim1());
  print("Dim2 : %d (it should print 1)\n", B.GetDim2());
  print("Size : %d (it should print 3)\n", B.GetSize());
  print("----------------------------------------\n");
  print("          Results for 2D-Array  \n");
  print("Dim1 : %d (it should print 3)\n", C.GetDim1());
  print("Dim2 : %d (it should print 2)\n", C.GetDim2());
  print("Size : %d (it should print 6)\n", C.GetSize());
End
```

(sec:workflowsautomation.compound_detailed.commands.variables.functions.getDouble)=
### V.GetDouble()

如果变量为整数或双精度浮点数，此函数返回双精度浮点值。对于其他类型，程序会报错并终止。

**语法：**

*myVar.GetDouble();*

*参数说明：*

*myVar* 是已初始化的变量。

**示例**

```orcainput
# ----------------------------------------------------
# This is an example script for 
#  Variable functions
# -----------------------------------------------------
%Compound
  Variable double=1.0;
  Variable integer=2;
  Variable iToBool = integer.GetBool();
  Variable boolean=false;

  print("----------------------------------------\n");
  print("     Results for translation functions \n");
  print("Double  to integer : %d    (it should print 1)\n", double.GetInteger());
  print("Integer to double  : %.2lf (it should print 2.00)\n", integer.GetDouble());
  print("Boolean to string  : %s    (it should print FALSE)\n", boolean.GetString());
  print("Integer to boolean : %s    (it should print TRUE)\n", iToBool.GetString());
  print("Double  to string  : %s    (it should print 1.00000000000000000000e+00)\n", double.GetString());
  print("Integer to string  : %s    (it should print 2)\n", integer.GetString());
End
```

(sec:workflowsautomation.compound_detailed.commands.variables.functions.getInteger)=
### V.GetInteger()
如果变量为整数或双精度浮点数，此函数返回整数值。对于其他类型，程序会报错并终止。

**语法：**

*myVar.GetInteger();*

*参数说明：*

*myVar* 是已初始化的变量。

**示例**

```orcainput
# ----------------------------------------------------
# This is an example script for 
#  Variable functions
# -----------------------------------------------------
%Compound
  Variable double=1.0;
  Variable integer=2;
  Variable iToBool = integer.GetBool();
  Variable boolean=false;

  print("----------------------------------------\n");
  print("     Results for translation functions \n");
  print("Double  to integer : %d    (it should print 1)\n", double.GetInteger());
  print("Integer to double  : %.2lf (it should print 2.00)\n", integer.GetDouble());
  print("Boolean to string  : %s    (it should print FALSE)\n", boolean.GetString());
  print("Integer to boolean : %s    (it should print TRUE)\n", iToBool.GetString());
  print("Double  to string  : %s    (it should print 1.00000000000000000000e+00)\n", double.GetString());
  print("Integer to string  : %s    (it should print 2)\n", integer.GetString());
End
```

(sec:workflowsautomation.compound_detailed.commands.variables.functions.getSize)=
### V.GetSize()

如果变量是标量，此函数返回 1；如果是一维数组，则返回数组长度，与 *GetDim1()* 相同；如果是二维数组，则返回 Dim1\*Dim2。

**语法：**

*myVar.GetSize();*

*参数说明：*

*myVar* 是已初始化的变量。

**示例**

```orcainput
# ----------------------------------------------------
# This is an example script for 
#  Variable functions
# -----------------------------------------------------
%Compound
  Variable dim1, dim2, size;
  Variable A;
  Variable B[3];
  Variable C[3][2];

  print("----------------------------------------\n");
  print("          Results for scalar  \n");
  print("Dim1 : %d (it should print 1)\n", A.GetDim1());
  print("Dim2 : %d (it should print 1)\n", A.GetDim2());
  print("Size : %d (it should print 1)\n", A.GetSize());
  print("----------------------------------------\n");
  print("          Results for 1D-Array  \n");
  print("Dim1 : %d (it should print 3)\n", B.GetDim1());
  print("Dim2 : %d (it should print 1)\n", B.GetDim2());
  print("Size : %d (it should print 3)\n", B.GetSize());
  print("----------------------------------------\n");
  print("          Results for 2D-Array  \n");
  print("Dim1 : %d (it should print 3)\n", C.GetDim1());
  print("Dim2 : %d (it should print 2)\n", C.GetDim2());
  print("Size : %d (it should print 6)\n", C.GetSize());
End
```

(sec:workflowsautomation.compound_detailed.commands.variables.functions.getString)=
### V.GetString()
此函数返回表示变量值的字符串，适用于双精度浮点数、整数和布尔值。

**语法：**

*myVar.GetString();*

*参数说明：*

*myVar* 是已初始化的变量。

**示例**

```orcainput
# ----------------------------------------------------
# This is an example script for 
#  Variable functions
# -----------------------------------------------------
%Compound
  Variable double=1.0;
  Variable integer=2;
  Variable iToBool = integer.GetBool();
  Variable boolean=false;

  print("----------------------------------------\n");
  print("     Results for translation functions \n");
  print("Double  to integer : %d    (it should print 1)\n", double.GetInteger());
  print("Integer to double  : %.2lf (it should print 2.00)\n", integer.GetDouble());
  print("Boolean to string  : %s    (it should print FALSE)\n", boolean.GetString());
  print("Integer to boolean : %s    (it should print TRUE)\n", iToBool.GetString());
  print("Double  to string  : %s    (it should print 1.00000000000000000000e+00)\n", double.GetString());
  print("Integer to string  : %s    (it should print 2)\n", integer.GetString());
End
```

(sec:workflowsautomation.compound_detailed.commands.variables.functions.printMatrix)=
### V.PrintMatrix()
此函数作用于变量，可按 8 列格式打印数组。

**语法：**
*myVar.PrintMatrix([NCols=numOfColumns]);*

*参数说明：*

*myVar* 是已初始化的变量。

*numOfColumns* 指定输出的列数。此参数可省略，省略时 ORCA 默认按 **4** 列输出。

**示例**

**示例：**
```orcainput
# ----------------------------------------------
#  A script to check PrintMatrix
# ----------------------------------------------
%Compound
  Variable Dim1 = 5;
  Variable Dim2 = 16;
  Variable x[Dim1][Dim2];
  for i from 0 to Dim1-1 Do
    for j from 0 to Dim2-1 Do
      x[i][j] = i+j;
    EndFor;
  EndFor;

  x.PrintMatrix();        # This should print with 4 columns
  x.PrintMatrix(NCols=8); # This should print with 8 columns
EndRun
```
**注意**　对于标量，只打印表头，不打印数值。

**注意**　此函数仅适用于 *'double'* 或 *'integer'* 类型的数组。对其他类型的变量，程序会报错并退出。

(sec:workflowsautomation.compound_detailed.commands.while)=
### While
*While* 块用于在条件成立时反复执行一组命令，语法如下：

**语法：**\
**While** *(expression)* **Do**\
*commands*\
**End_While**

*expression* 的规则与 *If* 块相同（见 {ref}`sec:workflowsautomation.compound_detailed.commands.if`）。只要表达式的值为 *True*，就会重复执行 *While* 与 *End_While* 之间的命令。

:::{caution}
*While* 块是 *Compound* 新增的功能，目前仍在开发中。每个脚本只允许使用一个 *While* 块，不可嵌套，也不应与 *For* 循环或 *If* 块组合使用。
:::

**示例：**
```orcainput
# ----------------------------------------------------
# This is an example script for the while block
# (It should print 0, 1, 2, 3)
# -----------------------------------------------------
%Compound
  Variable i = 0;
  While (i < 4) Do
    print("i: %d\n", i);
    i = i + 1;
  End_While
End
```

(sec:workflowsautomation.compound_detailed.commands.variables.with)=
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

```orcainputcompound
# -------------------------------------------------------------
# This is to check all available ways of variable assignement
#   in combination with the 'with' calls.
# -------------------------------------------------------------

# ---------------------------------
# Some necessary initial definitions
# ----------------------------------
Variable x1, x2, x3, x4;  

# -----------------------------------
# Now the assignments
# -----------------------------------
#Scalars doubles
x1 = 1.0;
#Scalars integers
x2 = 1;
#Scalars strings
x3 = "test";
#Scalars bools
x4 = True;
print( " --------------------------------------------- \n");
print( " ------- SUMMARY OF WITH ASSIGNMENTS --------- \n");
print( " --------------------------------------------- \n");
print( " The calling input:\n");
print("%Compound \"0975.cmp\"\n");
print("  with\n"); 
print("    x1       = 3.0;\n");
print("    x2       = 2;\n");
print("    x3       = \"with\";\n");
print("    x4       = False;\n");
print("end\n");
print( " ---------------- Scalars -------------------- \n");
print( " x1 (1.0)      :  %.2lf\n", x1);
print( " x2 (1)        :  %d\n", x2);
print( " x3 (\"test\")   :  %s\n", x3);
print( " x4 (True)     :  %s\n", x4.GetString());
#print( " x6      :  %s\n",    x6);
#if (x4) then 
#  print(" x4      : TRUE\n");
#else
#  print(" x4   : FALSE\n");
#endIfo
End
```

(sec:workflowsautomation.compound_detailed.commands.stringrelated.write2file)=
### Write2File

*Print* 命令将内容写入 ORCA 输出（见 {ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.print`）。若要写入其他文件，可使用 *Compound* 的 *write2File* 命令。其语法与 C 语言的 fprintf 十分接近。除须指定一个接收输出的文件对象外，参数定义和语法均与 *Compound* 的 *Print* 命令相同。

**语法：**\
*Write2File(file variable, format string, \[variables\]);*

*参数说明：*

*file variable:* 预先声明的变量，对应通过 *OpenFile* 命令打开的文件。

*format string* 和 *variables* 的语法与 *Print* 命令完全相同，详见 {ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.print`。

**注意**　写入完毕后，务必使用 *CloseFile* 关闭文件（见 {ref}`sec:workflowsautomation.compound_detailed.commands.closeFile`）。

**示例：**

```orcainput
%Compound
  # -------------------------------------------------------------
  #      This is to check all available write2String and 
  #                 write2File options 
  # -------------------------------------------------------------
  Variable xS    = "test_";
  Variable xI    = 1;
  Variable final;
  Variable fp;            
  Variable myFilename = "0955.txt";
  
  
  #Create also a file object
  fp = OpenFile(myFilename, "w");
  write2String(final, "   ----- Test ----- \n");
  write2File(fp, "%s", final);
  CloseFile(fp);
  
  print( " --------------------------------------------- \n");
  print( " ------ SUMMARY OF WRITE2STRING AND  --------- \n");
  print( " ------          WRITE2FILE          --------- \n");
  print( " --------------------------------------------- \n");
  write2String(final, "%s", "constant" );
  print( " Final      : %s\n", final);
  write2String(final,"%s", "constant" );      #No space before the quotation marks
  print( " Final      : %s\n", final);
  write2String(final,  "%s", "constant" );    #More than one spaces before
  print( " Final      : %s\n", final);
  write2String(final,"    %s", "constant" );  #No spaces before but  more afterwards
  print( " Final      : %s\n", final);
  write2String(final,   "  %s", "constant" ); #More spaces before and more afterwards
  print( " Final      : %s\n", final);
  write2String(final, "%s", xS);
  print( " Final      : %s\n", final);
  write2String(final, "%s_%d", xS, xI);
  print( " Final      : %s_%d\n", final, xI);
  write2String(final, "%s_%d", xS,2*xI+1);
  print( " Final      : %s\n", final);
End
```

(sec:workflowsautomation.compound_detailed.commands.stringrelated.write2string)=
### Write2String

如需用变量构造字符串，可使用 *Compound* 的 *Write2String* 命令。语法与 *Write2File*（见 {ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.write2file`）相同，唯一区别是第一个参数应为脚本中已声明的变量名，而非文件。格式字符串及其余变量的语法与 *Print* 相同（见 {ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.print`）。

**语法：**

*Write2String(variable, format string, \[variables\]);*

*参数说明：*

*variable:* 预先声明的变量名。

*format string* 和 *variables* 的语法与 *Print* 命令完全相同，详见 {ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.print`。

**示例：**

```orcainput
%Compound
  # -------------------------------------------------------------
  #      This is to check all available write2String and 
  #                 write2File options 
  # -------------------------------------------------------------
  Variable xS    = "test_";
  Variable xI    = 1;
  Variable final;
  Variable fp;            
  Variable myFilename = "0955.txt";
  
  
  #Create also a file object
  fp = OpenFile(myFilename, "w");
  write2String(final, "   ----- Test ----- \n");
  write2File(fp, "%s", final);
  CloseFile(fp);
  
  print( " --------------------------------------------- \n");
  print( " ------ SUMMARY OF WRITE2STRING AND  --------- \n");
  print( " ------          WRITE2FILE          --------- \n");
  print( " --------------------------------------------- \n");
  write2String(final, "%s", "constant" );
  print( " Final      : %s\n", final);
  write2String(final,"%s", "constant" );      #No space before the quotation marks
  print( " Final      : %s\n", final);
  write2String(final,  "%s", "constant" );    #More than one spaces before
  print( " Final      : %s\n", final);
  write2String(final,"    %s", "constant" );  #No spaces before but  more afterwards
  print( " Final      : %s\n", final);
  write2String(final,   "  %s", "constant" ); #More spaces before and more afterwards
  print( " Final      : %s\n", final);
  write2String(final, "%s", xS);
  print( " Final      : %s\n", final);
  write2String(final, "%s_%d", xS, xI);
  print( " Final      : %s_%d\n", final, xI);
  write2String(final, "%s_%d", xS,2*xI+1);
  print( " Final      : %s\n", final);
End
```
(sec:workflowsautomation.compound_detailed.predefinedMethods)=
## 通过简单输入调用预定义 Compound 方法

对于若干标准复合计算流程，*Compound* 提供随程序分发的预定义方法文件（*.cmp*）。在简单输入行中用 *!COMPOUND[NAME]* 即可直接启用，其中 *NAME* 是下表列出的方法名。程序识别到该关键词后，会自动启用 *Compound* 并使用相应的 *.cmp* 文件运行流程。预定义方法涵盖基组外推，*Gn*、*Wn* 和 *ccCA* 复合方法，从头算配体场理论，X 射线光谱以及溶剂化计算。

**示例：**
```orcainput
# G2(MP2) composite method through the simple input
! COMPOUND[G2-MP2]
*xyz 0 1
  H 0.0 0.0 0.0
  H 0.0 0.0 0.8
*
```

可用方法如下：

:::{flat-table} 预定义 Compound 方法
:header-rows: 1

* - 简单输入关键词
  - 说明
* - === 信息查询 ===
  - 
* - `COMPOUND[PRINT-ALLMETHODS]`
  - 输出所有可用的预定义方法。
* - `COMPOUND[PRINT-ALLDESCRIPTIONS]`
  - 输出所有预定义方法的说明。
* - === 基组外推 ===
  - 
* - `COMPOUND[EXTRAPOLATE-EP1-MDCI]`
  - MDCI 相关能的一阶外推。
* - `COMPOUND[EXTRAPOLATE-EP1-MP2]`
  - MP2 相关能的一阶外推。
* - `COMPOUND[EXTRAPOLATE-EP2-DLPNO]`
  - DLPNO 相关能的二阶外推。
* - `COMPOUND[EXTRAPOLATE-EP2-MP2]`
  - MP2 相关能的二阶外推。
* - `COMPOUND[EXTRAPOLATE-EP3-DLPNO]`
  - DLPNO 相关能的三阶外推。
* - `COMPOUND[EXTRAPOLATE-EP3-MP2]`
  - MP2 相关能的三阶外推。
* - `COMPOUND[EXTRAPOLATE-PETERSON]`
  - Peterson 基组外推。
* - `COMPOUND[EXTRAPOLATE-XANTHEAS-FELLER]`
  - Xantheas-Feller 基组外推。
* - `COMPOUND[EXTRAPOLATE-PNO]`
  - 基于 PNO 的基组外推。
* - `COMPOUND[DLPNO-CC-ENERGY]`
  - 在 Compound 流程中计算 DLPNO-CC 能量。
* - `COMPOUND[ITERATIVE_OPTIMIZATION]`
  - 迭代优化流程。
* - === 复合方法（Gn / Wn / ccCA）===
  - 
* - `COMPOUND[G2-MP2]`
  - G2(MP2) 复合方法。
* - `COMPOUND[G2-MP2-ATOM]`
  - 用于原子的 G2(MP2) 复合方法。
* - `COMPOUND[G2-MP2-SV]`
  - G2(MP2/SV) 复合方法。
* - `COMPOUND[G2-MP2-SV-ATOM]`
  - 用于原子的 G2(MP2/SV) 复合方法。
* - `COMPOUND[G2-MP2-SVP]`
  - G2(MP2/SVP) 复合方法。
* - `COMPOUND[G2-MP2-SVP-ATOM]`
  - 用于原子的 G2(MP2/SVP) 复合方法。
* - `COMPOUND[W2-2]`
  - W2.2 复合方法。
* - `COMPOUND[CCCA-DZ-QCISD-T]`
  - 采用 DZ 基组、基于 QCISD(T) 的 ccCA 方法。
* - `COMPOUND[CCCA-DZ-QCISD-T-ATOM]`
  - 用于原子的 ccCA 方法，采用 DZ 基组，基于 QCISD(T)。
* - `COMPOUND[CCCA-TZ-QCISD-T]`
  - 采用 TZ 基组、基于 QCISD(T) 的 ccCA 方法。
* - `COMPOUND[CCCA-TZ-QCISD-T-ATOM]`
  - 用于原子的 ccCA 方法，采用 TZ 基组，基于 QCISD(T)。
* - `COMPOUND[CCCA-ATZ-QCISD-T]`
  - 采用 aTZ 基组、基于 QCISD(T) 的 ccCA 方法。
* - `COMPOUND[CCCA-ATZ-QCISD-T-ATOM]`
  - 用于原子的 ccCA 方法，采用 aTZ 基组，基于 QCISD(T)。
* - `COMPOUND[CCCA-CBS-1]`
  - 基于 QCISD(T) 的 ccCA CBS 变体 1。
* - `COMPOUND[CCCA-CBS-1-ATOM]`
  - 用于原子的 ccCA CBS 变体 1，基于 QCISD(T)。
* - `COMPOUND[CCCA-CBS-2]`
  - 基于 QCISD(T) 的 ccCA CBS 变体 2。
* - `COMPOUND[CCCA-CBS-2-ATOM]`
  - 用于原子的 ccCA CBS 变体 2，基于 QCISD(T)。
* - === 从头算配体场理论 ===
  - 
* - `COMPOUND[AILFT_1SHELL]`
  - 对单个 d 壳层应用从头算配体场理论。
* - `COMPOUND[AILFT_2SHELL]`
  - 对两个 d 壳层应用从头算配体场理论。
* - === X 射线光谱 ===
  - 
* - `COMPOUND[MRCI-XAS]`
  - MRCI 水平的 X 射线吸收光谱。
* - `COMPOUND[CASCI-NEVPT2-XAS-XMCD]`
  - CASCI/NEVPT2 水平的 X 射线吸收和 XMCD 光谱。
* - `COMPOUND[MREOM-XAS]`
  - 用 MR-EOM 计算 X 射线吸收光谱。
* - === 溶剂化 ===
  - 
* - `COMPOUND[DFT-SOLVATION-ENERGY]`
  - DFT 溶剂化自由能计算流程。
* - `COMPOUND[DFT-DIPOLE-MOMENT-SOLVENT-INDUCTION]`
  - 用 DFT 计算溶剂对偶极矩的诱导效应。
:::

(sec:workflowsautomation.compound_detailed.knownProperties)=
## 可识别的性质列表

下表列出了可从性质文件自动提取的全部已知变量的名称和简要说明。


:::{tabularcolumns} \Y{0.45}\Y{0.55}
:::
(tab:workflowsautomation.compound_detailed.knownProperties.knownvariables)=
:::{flat-table} Compound 块可识别的变量及其简要说明
:header-rows: 1
:class: longtable
:class: footnotesize

* - 关键词
  - 说明
* - === AUTOCI ===
  - 
* - `AUTOCI_REF_ENERGY`
  - AutoCI 参考能量
* - `AUTOCI_CORR_ENERGY`
  - AutoCI 相关能
* - `AUTOCI_TOTAL_ENERGY`
  - AutoCI 总能量
* - `AUTOCI_NUCLEAR_GRADIENT`
  - AutoCI 能量对核坐标的梯度
* - `AUTOCI_NUCLEAR_GRADIENT_NORM`
  - AutoCI 核梯度的范数
* - `AUTOCI_NUCLEAR_GRADIENT_ATOM_NUMBERS`
  - AutoCI 梯度中各原子的原子序数
* - `AUTOCI_DIPOLE_MAGNITUDE`
  - AutoCI 偶极矩的模
* - `AUTOCI_DIPOLE_ELEC_CONTRIB`
  - AutoCI 偶极矩的电子贡献
* - `AUTOCI_DIPOLE_NUC_CONTRIB`
  - AutoCI 偶极矩的原子核贡献
* - `AUTOCI_DIPOLE_TOTAL`
  - AutoCI 总偶极矩
* - `AUTOCI_POLAR_ISOTROPIC`
  - AutoCI 各向同性极化率
* - `AUTOCI_POLAR_RAW`
  - AutoCI 原始极化率张量
* - `AUTOCI_POLAR_DIAG_TENSOR`
  - AutoCI 对角化后的极化率张量
* - `AUTOCI_POLAR_ORIENTATION`
  - AutoCI 极化率张量的取向（本征矢量）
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
* - `AUTOCI_D_TENSOR_EIGENVALUES`
  - AutoCI D 张量的本征值
* - `AUTOCI_D_TENSOR_EIGENVECTORS`
  - AutoCI D 张量的本征矢量
* - `AUTOCI_D_TENSOR_RAW`
  - AutoCI 原始 D 张量
* - `AUTOCI_D_TENSOR_D`
  - AutoCI D 张量的 D 值
* - `AUTOCI_D_TENSOR_E`
  - AutoCI D 张量的 E 值
* - `AUTOCI_D_TENSOR_MULTIPLICITY`
  - AutoCI 自旋多重度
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
* - === CASSCF ===
  - 
* - `DCDCAS_NUM_OF_MULTS`
  - DCDCAS 自旋多重度的种数
* - `DCDCAS_NUM_OF_ELECTRONS`
  - DCD-CASSCF 电子数
* - `DCDCAS_NUM_OF_ACTIVE_ELECTRONS`
  - DCD-CASSCF 活性电子数
* - `DCDCAS_NUM_OF_ACTIVE_ORBITALS`
  - DCD-CASSCF 活性轨道数
* - `DCDCAS_FINAL_ENERGY`
  - DCDCAS 能量
* - `MSPT2_NUM_OF_MULTS`
  - MS-PT2 自旋多重度的种数（块数）
* - `MSPT2_NUM_OF_ELECTRONS`
  - MS-PT2 电子数
* - `MSPT2_NUM_OF_ACTIVE_ELECTRONS`
  - MS-PT2 活性电子数
* - `MSPT2_NUM_OF_ACTIVE_ORBITALS`
  - MS-PT2 活性轨道数
* - `MSPT2_FINAL_ENERGY`
  - MS-PT2 最终能量
* - `MSPT2_ENERGIES`
  - MS-PT2 总能量
* - `PT2_NUM_OF_MULTS`
  - CASPT2 各态自旋多重度
* - `PT2_NUM_OF_ELECTRONS`
  - PT2 电子数
* - `PT2_NUM_OF_ACTIVE_ELECTRONS`
  - PT2 活性电子数
* - `PT2_NUM_OF_ACTIVE_ORBITALS`
  - PT2 活性轨道数
* - `PT2_FINAL_ENERGY`
  - CASPT2 能量
* - `PT2_ENERGIES`
  - PT2 总能量
* - `CASSCF_NUM_OF_MULTS`
  - CASSCF 自旋多重度的种数（块数）
* - `CASSCF_NUM_OF_ELECTRONS`
  - CASSCF 电子数
* - `CASSCF_NUM_OF_ACTIVE_ELECTRONS`
  - CASSCF 活性电子数
* - `CASSCF_NUM_OF_ACTIVE_ORBITALS`
  - CASSCF 活性轨道数
* - `CASSCF_FINAL_ENERGY`
  - CASSCF 最终能量
* - `CASSCF_ENERGIES`
  - CASSCF 总能量
* - `CASSCF_DIPOLE_MAGNITUDE`
  - CASSCF 偶极矩的模
* - `CASSCF_DIPOLE_ELEC_CONTRIB`
  - CASSCF 偶极矩的电子贡献
* - `CASSCF_DIPOLE_NUC_CONTRIB`
  - CASSCF 偶极矩的原子核贡献
* - `CASSCF_DIPOLE_TOTAL`
  - CASSCF 总偶极矩
* - `CASSCF_POLAR_ISOTROPIC`
  - CASSCF 各向同性极化率
* - `CASSCF_POLAR_RAW`
  - CASSCF 原始极化率张量
* - `CASSCF_POLAR_DIAG_TENSOR`
  - CASSCF 对角化后的极化率张量
* - `CASSCF_POLAR_ORIENTATION`
  - CASSCF 取向（本征矢量）
* - `CASSCF_QUADRUPOLE_MOMENT_ISOTROPIC`
  - CASSCF 各向同性四极矩
* - `CASSCF_QUADRUPOLE_MOMENT_DIAG_TENSOR`
  - CASSCF 对角化后的四极矩张量
* - `CASSCF_QUADRUPOLE_MOMENT_ELEC_CONTRIB`
  - CASSCF 四极矩的电子贡献
* - `CASSCF_QUADRUPOLE_MOMENT_NUC_CONTRIB`
  - CASSCF 四极矩的原子核贡献
* - `CASSCF_QUADRUPOLE_MOMENT_TOTAL`
  - CASSCF 总四极矩
* - `D_TENSOR_CASSCF_2NDORDER_EIGENVALUES`
  - CASSCF 二阶 D 张量 D 张量的本征值
* - `D_TENSOR_CASSCF_2NDORDER_RAW_EIGENVECTORS`
  - CASSCF 二阶 D 张量 原始 D 张量的本征矢量
* - `D_TENSOR_CASSCF_2NDORDER_D`
  - CASSCF 二阶 D 张量 D 张量的 D 值
* - `D_TENSOR_CASSCF_2NDORDER_E`
  - CASSCF 二阶 D 张量 D 张量的 E 值
* - `D_TENSOR_CASSCF_2NDORDER_MULTIPLICITY`
  - CASSCF 二阶 D 张量 自旋多重度
* - `D_TENSOR_CASSCF_2NDORDER_ES_EIGENVALUES`
  - CASSCF 激发态二阶 D 张量 D 张量的本征值
* - `D_TENSOR_CASSCF_2NDORDER_ES_RAW_EIGENVECTORS`
  - CASSCF 激发态二阶 D 张量 原始 D 张量的本征矢量
* - `D_TENSOR_CASSCF_2NDORDER_ES_D`
  - CASSCF 激发态二阶 D 张量 D 张量的 D 值
* - `D_TENSOR_CASSCF_2NDORDER_ES_E`
  - CASSCF 激发态二阶 D 张量 D 张量的 E 值
* - `D_TENSOR_CASSCF_2NDORDER_ES_MULTIPLICITY`
  - CASSCF 激发态二阶 D 张量 自旋多重度
* - `D_TENSOR_NEVPT2_2NDORDER_EIGENVALUES`
  - NEVPT2 二阶 D 张量 D 张量的本征值
* - `D_TENSOR_NEVPT2_2NDORDER_RAW_EIGENVECTORS`
  - NEVPT2 二阶 D 张量 原始 D 张量的本征矢量
* - `D_TENSOR_NEVPT2_2NDORDER_D`
  - NEVPT2 二阶 D 张量 D 张量的 D 值
* - `D_TENSOR_NEVPT2_2NDORDER_E`
  - NEVPT2 二阶 D 张量 D 张量的 E 值
* - `D_TENSOR_NEVPT2_2NDORDER_MULTIPLICITY`
  - NEVPT2 二阶 D 张量 自旋多重度
* - `D_TENSOR_NEVPT2_2NDORDER_ES_EIGENVALUES`
  - NEVPT2 激发态二阶 D 张量 D 张量的本征值
* - `D_TENSOR_NEVPT2_2NDORDER_ES_RAW_EIGENVECTORS`
  - NEVPT2 激发态二阶 D 张量 原始 D 张量的本征矢量
* - `D_TENSOR_NEVPT2_2NDORDER_ES_D`
  - NEVPT2 激发态二阶 D 张量 D 张量的 D 值
* - `D_TENSOR_NEVPT2_2NDORDER_ES_E`
  - NEVPT2 激发态二阶 D 张量 D 张量的 E 值
* - `D_TENSOR_NEVPT2_2NDORDER_ES_MULTIPLICITY`
  - NEVPT2 激发态二阶 D 张量 自旋多重度
* - `D_TENSOR_CUSTOM_2NDORDER_EIGENVALUES`
  - 自定义 CAS 二阶 D 张量 D 张量的本征值
* - `D_TENSOR_CUSTOM_2NDORDER_RAW_EIGENVECTORS`
  - 自定义 CAS 二阶 D 张量 原始 D 张量的本征矢量
* - `D_TENSOR_CUSTOM_2NDORDER_D`
  - 自定义 CAS 二阶 D 张量 D 张量的 D 值
* - `D_TENSOR_CUSTOM_2NDORDER_E`
  - 自定义 CAS 二阶 D 张量 D 张量的 E 值
* - `D_TENSOR_CUSTOM_2NDORDER_MULTIPLICITY`
  - 自定义 CAS 二阶 D 张量 自旋多重度
* - `D_TENSOR_CUSTOM_2NDORDER_ES_EIGENVALUES`
  - 自定义 CAS 激发态二阶 D 张量 D 张量的本征值
* - `D_TENSOR_CUSTOM_2NDORDER_ES_RAW_EIGENVECTORS`
  - 自定义 CAS 激发态二阶 D 张量 原始 D 张量的本征矢量
* - `D_TENSOR_CUSTOM_2NDORDER_ES_D`
  - 自定义 CAS 激发态二阶 D 张量 D 张量的 D 值
* - `D_TENSOR_CUSTOM_2NDORDER_ES_E`
  - 自定义 CAS 激发态二阶 D 张量 D 张量的 E 值
* - `D_TENSOR_CUSTOM_2NDORDER_ES_MULTIPLICITY`
  - 自定义 CAS 激发态二阶 D 张量 自旋多重度
* - `CASSCF_D_TENSOR_EIGENVALUES`
  - CASSCF D 张量的本征值
* - `CASSCF_D_TENSOR_RAW_EIGENVECTORS`
  - CASSCF 原始 D 张量的本征矢量
* - `CASSCF_D_TENSOR_D`
  - CASSCF D 张量的 D 值
* - `CASSCF_D_TENSOR_E`
  - CASSCF D 张量的 E 值
* - `CASSCF_D_TENSOR_MULTIPLICITY`
  - CASSCF 自旋多重度
* - `CASSCF_G_MATRIX_RAW`
  - CASSCF 原始 G 张量
* - `CASSCF_G_MATRIX_ELEC`
  - CASSCF G 张量的电子部分
* - `CASSCF_G_MATRIX_TOT`
  - CASSCF 总 G 张量
* - `CASSCF_G_MATRIX_ISO`
  - CASSCF 各向同性 g 值
* - `CASSCF_G_MATRIX_ORIENTATION`
  - CASSCF 取向（本征矢量）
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
* - `CIS_REF_ENERGY`
  - CIS 参考态能量
* - `CIS_ENERGIES`
  - CIS 总能量
* - `CIS_DO_TRIPLETS`
  - CIS 是否计算三重态（多重度+1）
* - `CIS_MODE`
  - CIS 计算模式
* - `CIS_MULTS`
  - CIS 自旋多重度
* - `CIS_NUCLEAR_GRADIENT`
  - CIS 核梯度
* - `CIS_NUCLEAR_GRADIENT_NORM`
  - CIS 核梯度的范数
* - `CIS_NUCLEAR_GRADIENT_ATOM_NUMBERS`
  - CIS 梯度中各原子的原子序数
* - `CIS_DIPOLE_MAGNITUDE`
  - CIS 偶极矩的模
* - `CIS_DIPOLE_ELEC_CONTRIB`
  - CIS 偶极矩的电子贡献
* - `CIS_DIPOLE_NUC_CONTRIB`
  - CIS 偶极矩的原子核贡献
* - `CIS_DIPOLE_TOTAL`
  - CIS 总偶极矩
* - `CIS_POLAR_ISOTROPIC`
  - CIS 各向同性极化率
* - `CIS_POLAR_RAW`
  - CIS 原始极化率张量
* - `CIS_POLAR_DIAG_TENSOR`
  - CIS 对角化后的极化率张量
* - `CIS_POLAR_ORIENTATION`
  - CIS 取向（本征矢量）
* - `CIS_QUADRUPOLE_MOMENT_ISOTROPIC`
  - CIS 各向同性四极矩
* - `CIS_QUADRUPOLE_MOMENT_DIAG_TENSOR`
  - CIS 对角化后的四极矩张量
* - `CIS_QUADRUPOLE_MOMENT_ELEC_CONTRIB`
  - CIS 四极矩的电子贡献
* - `CIS_QUADRUPOLE_MOMENT_NUC_CONTRIB`
  - CIS 四极矩的原子核贡献
* - `CIS_QUADRUPOLE_MOMENT_TOTAL`
  - CIS 总四极矩
* - `CIS_D_TENSOR_EIGENVALUES`
  - CIS D 张量的本征值
* - `CIS_D_TENSOR_RAW_EIGENVECTORS`
  - CIS 原始 D 张量的本征矢量
* - `CIS_D_TENSOR_D`
  - CIS D 张量的 D 值
* - `CIS_D_TENSOR_E`
  - CIS D 张量的 E 值
* - `CIS_D_TENSOR_MULTIPLICITY`
  - CIS 自旋多重度
* - `CIS_G_MATRIX_RAW`
  - CIS 原始 G 张量
* - `CIS_G_MATRIX_ELEC`
  - CIS G 张量的电子部分
* - `CIS_G_MATRIX_TOT`
  - CIS 总 G 张量
* - `CIS_G_MATRIX_ISO`
  - CIS 各向同性 g 值
* - `CIS_G_MATRIX_ORIENTATION`
  - CIS 取向（本征矢量）
* - === DBOC ===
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
* - `BS_HIGHSPIN_EN`
  - 对称性破缺计算 高自旋态能量
* - `BS_BROKENSYM_EN`
  - 对称性破缺计算 对称性破缺态的能量
* - `BS_HIGHSPIN_S`
  - 对称性破缺计算 高自旋态的 S 值
* - `BS_HIGHSPIN_S2`
  - 对称性破缺计算 高自旋态的 S² 值
* - `BS_BROKENSYM_S2`
  - 对称性破缺计算 对称性破缺态的 S² 值
* - === 电性质 ===
  - 
* - `DIPOLE_MOMENT_METHOD`
  - 方法
* - `DIPOLE_MOMENT_DENSITY_TYPE`
  - 密度类型
* - `DIPOLE_MOMENT_DENSITY_LEVEL`
  - 密度计算水平
* - `DIPOLE_MOMENT_MAGNITUDE`
  - 偶极矩的模
* - `DIPOLE_MOMENT_ELEC_CONTRIB`
  - 偶极矩的电子贡献
* - `DIPOLE_MOMENT_NUC_CONTRIB`
  - 偶极矩的原子核贡献
* - `DIPOLE_MOMENT_TOTAL`
  - 总偶极矩
* - `POLAR_ISOTROPIC`
  - 各向同性极化率
* - `POLAR_RAW`
  - 原始极化率张量
* - `POLAR_DIAG_TENSOR`
  - 对角化后的极化率张量
* - `POLAR_ORIENTATION`
  - 取向（本征矢量）
* - `QUADRUPOLE_MOMENT_ISOTROPIC`
  - 各向同性四极矩
* - `QUADRUPOLE_MOMENT_DIAG_TENSOR`
  - 对角化后的四极矩张量
* - `QUADRUPOLE_MOMENT_ELEC_CONTRIB`
  - 四极矩的电子贡献
* - `QUADRUPOLE_MOMENT_NUC_CONTRIB`
  - 四极矩的原子核贡献
* - `QUADRUPOLE_MOMENT_TOTAL`
  - 总四极矩
* - === ESD ===
  - 
* - `ESD_FLUOR_RATE_CONSTANT`
  - ESD 荧光速率常数
* - === 外推 ===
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
* - === gCP 校正 ===
  - 
* - `GCP_CORRECTION`
  - 几何均衡校正（gCP）的能量校正值
* - === Hessian ===
  - 
* - `HESSIAN_HESS`
  - Hessian 矩阵
* - `HESSIAN_MODES`
  - Hessian 矩阵或振动模式
* - === ICE ===
  - 
* - `ICE_DIPOLE_MAGNITUDE`
  - ICE 偶极矩的模
* - `ICE_DIPOLE_ELEC_CONTRIB`
  - ICE 偶极矩的电子贡献
* - `ICE_DIPOLE_NUC_CONTRIB`
  - ICE 偶极矩的原子核贡献
* - `ICE_DIPOLE_TOTAL`
  - ICE 总偶极矩
* - `ICE_POLAR_ISOTROPIC`
  - ICE 各向同性极化率
* - `ICE_POLAR_RAW`
  - ICE 原始极化率张量
* - `ICE_POLAR_DIAG_TENSOR`
  - ICE 对角化后的极化率张量
* - `ICE_POLAR_ORIENTATION`
  - ICE 取向（本征矢量）
* - `ICE_QUADRUPOLE_MOMENT_ISOTROPIC`
  - ICE 各向同性四极矩
* - `ICE_QUADRUPOLE_MOMENT_DIAG_TENSOR`
  - ICE 对角化后的四极矩张量
* - `ICE_QUADRUPOLE_MOMENT_ELEC_CONTRIB`
  - ICE 四极矩的电子贡献
* - `ICE_QUADRUPOLE_MOMENT_NUC_CONTRIB`
  - ICE 四极矩的原子核贡献
* - `ICE_QUADRUPOLE_MOMENT_TOTAL`
  - ICE 总四极矩
* - `ICE_D_TENSOR_EIGENVALUES`
  - ICE D 张量的本征值
* - `ICE_D_TENSOR_RAW_EIGENVECTORS`
  - ICE 原始 D 张量的本征矢量
* - `ICE_D_TENSOR_D`
  - ICE D 张量的 D 值
* - `ICE_D_TENSOR_E`
  - ICE D 张量的 E 值
* - `ICE_D_TENSOR_MULTIPLICITY`
  - ICE 自旋多重度
* - `ICE_G_MATRIX_RAW`
  - ICE 原始 G 张量
* - `ICE_G_MATRIX_ELEC`
  - ICE G 张量的电子部分
* - `ICE_G_MATRIX_TOT`
  - ICE 总 G 张量
* - `ICE_G_MATRIX_ISO`
  - ICE 各向同性 g 值
* - `ICE_G_MATRIX_ORIENTATION`
  - ICE 取向（本征矢量）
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
* - `JOB_INFO_NUM_OF_CORR_EL`
  - 作业信息 参与相关计算的电子数
* - `JOB_INFO_NUM_OF_BASIS_FUNCS`
  - 基函数数目
* - `JOB_INFO_NUM_OF_AUXC_BASIS_FUNCS`
  - 辅助基组 C 的基函数数目
* - `JOB_INFO_NUM_OF_AUXJ_BASIS_FUNCS`
  - 作业信息 辅助基组（J）的基函数数目
* - `JOB_INFO_NUM_OF_AUXJK_BASIS_FUNCS`
  - 辅助基组 JK 的基函数数目
* - `JOB_INFO_NUM_OF_AUX_CABS_BASIS_FUNCS`
  - 辅助基组 JK CABS 的基函数数目
* - `JOB_INFO_TOTAL_EN`
  - 最终总能量
* - === 作业状态 ===
  - 
* - `VERSION`
  - ORCA 版本字符串
* - `LAST_MODULE`
  - 最后执行的模块名
* - `JOB_STATUS`
  - 计算状态（Running / NORMAL TERMINATION / NOT NORMAL TERMINATION）
* - === 磁性质 ===
  - 
* - `NMR_NUM_OF_NUCS`
  - NMR 原子核数
* - `NMR_S_ISO`
  - NMR 各向同性屏蔽常数
* - `D_TENSOR_EIGENVALUES`
  - D 张量的本征值
* - `D_TENSOR_RAW_EIGENVECTORS`
  - 原始 D 张量的本征矢量
* - `D_TENSOR_D`
  - D 张量的 D 值
* - `D_TENSOR_E`
  - D 张量的 E 值
* - `D_TENSOR_MULTIPLICITY`
  - D 张量对应的自旋多重度
* - `G_MATRIX_RAW`
  - 原始 G 张量
* - `G_MATRIX_ELEC`
  - G 张量的电子部分
* - `G_MATRIX_TOT`
  - 总 G 张量
* - `G_MATRIX_ISO`
  - G 张量的各向同性 g 值
* - `G_MATRIX_ORIENTATION`
  - G 张量的取向（本征矢量）
* - `MAGNETIZABILITY_RAW`
  - 磁化率 磁化率张量（原始值）
* - `MAGNETIZABILITY_TOT`
  - 磁化率 总磁化率
* - `MAGNETIZABILITY_ISO`
  - 磁化率 各向同性磁化率
* - `MAGNETIZABILITY_ORIENTATION`
  - 磁化率 取向（本征矢量）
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
* - `EPRNMR_SSC_PAIRS_INFO`
  - EPR/NMR 自旋–自旋耦合 核对信息
* - `EPRNMR_SSC_PAIRS_DISTANCES`
  - EPR/NMR 自旋–自旋耦合 核对间距
* - `EPRNMR_SSC_PAIRS_TOTAL_SSCISO`
  - EPR/NMR 自旋–自旋耦合 各核对的总各向同性自旋–自旋耦合
* - === MCRPA ===
  - 
* - `MCRPA_DIPOLE_MAGNITUDE`
  - MCRPA 偶极矩的模
* - `MCRPA_DIPOLE_ELEC_CONTRIB`
  - MCRPA 偶极矩的电子贡献
* - `MCRPA_DIPOLE_NUC_CONTRIB`
  - MCRPA 偶极矩的原子核贡献
* - `MCRPA_DIPOLE_TOTAL`
  - MCRPA 总偶极矩
* - `MCRPA_POLAR_ISOTROPIC`
  - MCRPA 各向同性极化率
* - `MCRPA_POLAR_RAW`
  - MCRPA 原始极化率张量
* - `MCRPA_POLAR_DIAG_TENSOR`
  - MCRPA 对角化后的极化率张量
* - `MCRPA_POLAR_ORIENTATION`
  - MCRPA 取向（本征矢量）
* - `MCRPA_QUADRUPOLE_MOMENT_ISOTROPIC`
  - MCRPA 各向同性四极矩
* - `MCRPA_QUADRUPOLE_MOMENT_DIAG_TENSOR`
  - MCRPA 对角化后的四极矩张量
* - `MCRPA_QUADRUPOLE_MOMENT_ELEC_CONTRIB`
  - MCRPA 四极矩的电子贡献
* - `MCRPA_QUADRUPOLE_MOMENT_NUC_CONTRIB`
  - MCRPA 四极矩的原子核贡献
* - `MCRPA_QUADRUPOLE_MOMENT_TOTAL`
  - MCRPA 总四极矩
* - `MCRPA_D_TENSOR_EIGENVALUES`
  - MCRPA D 张量的本征值
* - `MCRPA_D_TENSOR_RAW_EIGENVECTORS`
  - MCRPA 原始 D 张量的本征矢量
* - `MCRPA_D_TENSOR_D`
  - MCRPA D 张量的 D 值
* - `MCRPA_D_TENSOR_E`
  - MCRPA D 张量的 E 值
* - `MCRPA_D_TENSOR_MULTIPLICITY`
  - MCRPA 自旋多重度
* - `MCRPA_G_MATRIX_RAW`
  - MCRPA 原始 G 张量
* - `MCRPA_G_MATRIX_ELEC`
  - MCRPA G 张量的电子部分
* - `MCRPA_G_MATRIX_TOT`
  - MCRPA 总 G 张量
* - `MCRPA_G_MATRIX_ISO`
  - MCRPA 各向同性 g 值
* - `MCRPA_G_MATRIX_ORIENTATION`
  - MCRPA 取向（本征矢量）
* - === MDCI ===
  - 
* - `MDCI_REF_ENERGY`
  - MDCI 参考能量
* - `MDCI_CORR_ENERGY`
  - MDCI 相关能
* - `MDCI_TOTAL_ENERGY`
  - MDCI 总能量
* - `MDCI_ALPHA_ALPHA_CORR_ENERGY`
  - MDCI alpha–alpha 相关能贡献
* - `MDCI_BETA_BETA_CORR_ENERGY`
  - MDCI beta–beta 相关能贡献
* - `MDCI_ALPHA_BETA_CORR_ENERGY`
  - MDCI alpha–beta 相关能贡献
* - `MDCI_DSINGLET_CORR_ENERGY`
  - MDCI 双重态–单重态相关能贡献
* - `MDCI_DTRIPLET_CORR_ENERGY`
  - MDCI 双重态–三重态相关能贡献
* - `MDCI_SSINGLET_CORR_ENERGY`
  - MDCI 单重态–单重态相关能贡献
* - `MDCI_STRIPLET_CORR_ENERGY`
  - MDCI 单重态–三重态相关能贡献
* - `MDCI_TRIPLES_ENERGY`
  - MDCI 三激发对能量的贡献
* - `MDCI_ALL_ELECTRONS`
  - MDCI 电子总数
* - `MDCI_CORR_ELECTRONS`
  - MDCI 参与相关计算的电子数
* - `MDCI_CORR_ALPHA_ELECTRONS`
  - MDCI 参与相关计算的 alpha 电子数
* - `MDCI_CORR_BETA_ELECTRONS`
  - MDCI 参与相关计算的 beta 电子数
* - `MDCI_NUCLEAR_GRADIENT`
  - MDCI 核梯度
* - `MDCI_NUCLEAR_GRADIENT_NORM`
  - MDCI 核梯度的范数
* - `MDCI_NUCLEAR_GRADIENT_ATOM_NUMBERS`
  - MDCI 梯度中各原子的原子序数
* - `MDCI_DIPOLE_MAGNITUDE`
  - MDCI 偶极矩（Debye）
* - `MDCI_DIPOLE_ELEC_CONTRIB`
  - MDCI 偶极矩的电子贡献
* - `MDCI_DIPOLE_NUC_CONTRIB`
  - MDCI 偶极矩的原子核贡献
* - `MDCI_DIPOLE_TOTAL`
  - MDCI 总偶极矩
* - `MDCI_POLAR_ISOTROPIC`
  - MDCI 各向同性极化率
* - `MDCI_POLAR_RAW`
  - MDCI 原始极化率张量
* - `MDCI_POLAR_DIAG_TENSOR`
  - MDCI 对角化后的极化率张量
* - `MDCI_POLAR_ORIENTATION`
  - MDCI 取向（本征矢量）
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
* - `MDCI_D_TENSOR_EIGENVALUES`
  - MDCI D 张量的本征值
* - `MDCI_D_TENSOR_RAW_EIGENVECTORS`
  - MDCI 原始 D 张量的本征矢量
* - `MDCI_D_TENSOR_D`
  - MDCI D 张量的 D 值
* - `MDCI_D_TENSOR_E`
  - MDCI D 张量的 E 值
* - `MDCI_D_TENSOR_MULTIPLICITY`
  - MDCI 自旋多重度
* - `MDCI_G_MATRIX_RAW`
  - MDCI 原始 G 张量
* - `MDCI_G_MATRIX_ELEC`
  - MDCI G 张量的电子部分
* - `MDCI_G_MATRIX_TOT`
  - MDCI 总 G 张量
* - `MDCI_G_MATRIX_ISO`
  - MDCI 各向同性 g 值
* - `MDCI_G_MATRIX_ORIENTATION`
  - MDCI 取向（本征矢量）
* - === MP2 ===
  - 
* - `MP2_REF_ENERGY`
  - MP2 参考能量
* - `MP2_CORR_ENERGY`
  - MP2 相关能
* - `MP2_TOTAL_ENERGY`
  - MP2 总能量
* - `MP2_NUCLEAR_GRADIENT`
  - MP2 核梯度
* - `MP2_NUCLEAR_GRADIENT_NORM`
  - MP2 核梯度的范数
* - `MP2_NUCLEAR_GRADIENT_ATOM_NUMBERS`
  - MP2 梯度中各原子的原子序数
* - `MP2_DIPOLE_MAGNITUDE`
  - MP2 偶极矩（Debye）
* - `MP2_DIPOLE_ELEC_CONTRIB`
  - MP2 偶极矩的电子贡献
* - `MP2_DIPOLE_NUC_CONTRIB`
  - MP2 偶极矩的原子核贡献
* - `MP2_DIPOLE_TOTAL`
  - MP2 总偶极矩
* - `MP2_POLAR_ISOTROPIC`
  - MP2 各向同性极化率
* - `MP2_POLAR_RAW`
  - MP2 原始极化率张量
* - `MP2_POLAR_DIAG_TENSOR`
  - MP2 对角化后的极化率张量
* - `MP2_POLAR_ORIENTATION`
  - MP2 取向（本征矢量）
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
* - `MP2_D_TENSOR_EIGENVALUES`
  - MP2 D 张量的本征值
* - `MP2_D_TENSOR_RAW_EIGENVECTORS`
  - MP2 原始 D 张量的本征矢量
* - `MP2_D_TENSOR_D`
  - MP2 D 张量的 D 值
* - `MP2_D_TENSOR_E`
  - MP2 D 张量的 E 值
* - `MP2_D_TENSOR_MULTIPLICITY`
  - MP2 自旋多重度
* - `MP2_G_MATRIX_RAW`
  - MP2 原始 G 张量
* - `MP2_G_MATRIX_ELEC`
  - MP2 G 张量的电子部分
* - `MP2_G_MATRIX_TOT`
  - MP2 总 G 张量
* - `MP2_G_MATRIX_ISO`
  - MP2 各向同性 g 值
* - `MP2_G_MATRIX_ORIENTATION`
  - MP2 取向（本征矢量）
* - === MRCI ===
  - 
* - `MRCI_DIPOLE_MAGNITUDE`
  - MRCI 偶极矩的模
* - `MRCI_DIPOLE_ELEC_CONTRIB`
  - MRCI 偶极矩的电子贡献
* - `MRCI_DIPOLE_NUC_CONTRIB`
  - MRCI 偶极矩的原子核贡献
* - `MRCI_DIPOLE_TOTAL`
  - MRCI 总偶极矩
* - `MRCI_POLAR_ISOTROPIC`
  - MRCI 各向同性极化率
* - `MRCI_POLAR_RAW`
  - MRCI 原始极化率张量
* - `MRCI_POLAR_DIAG_TENSOR`
  - MRCI 对角化后的极化率张量
* - `MRCI_POLAR_ORIENTATION`
  - MRCI 取向（本征矢量）
* - `MRCI_QUADRUPOLE_ISOTROPIC`
  - MRCI 各向同性四极矩
* - `MRCI_QUADRUPOLE_DIAG_TENSOR`
  - MRCI 对角化后的四极矩张量
* - `MRCI_QUADRUPOLE_ELEC_CONTRIB`
  - MRCI 四极矩的电子贡献
* - `MRCI_QUADRUPOLE_NUC_CONTRIB`
  - MRCI 四极矩的原子核贡献
* - `MRCI_QUADRUPOLE_TOTAL`
  - MRCI 总四极矩
* - `MRCI_D_TENSOR_EIGENVALUES`
  - MRCI D 张量的本征值
* - `MRCI_D_TENSOR_RAW_EIGENVECTORS`
  - MRCI 原始 D 张量的本征矢量
* - `MRCI_D_TENSOR_D`
  - MRCI D 张量的 D 值
* - `MRCI_D_TENSOR_E`
  - MRCI D 张量的 E 值
* - `MRCI_D_TENSOR_MULTIPLICITY`
  - MRCI 自旋多重度
* - `MRCI_G_MATRIX_RAW`
  - MRCI 原始 G 张量
* - `MRCI_G_MATRIX_ELEC`
  - MRCI G 张量的电子部分
* - `MRCI_G_MATRIX_TOT`
  - MRCI 总 G 张量
* - `MRCI_G_MATRIX_ISO`
  - MRCI 各向同性 g 值
* - `MRCI_G_MATRIX_ORIENTATION`
  - MRCI 取向（本征矢量）
* - `D_TENSOR_MRCI_2NDORDER_EIGENVALUES`
  - MRCI 二阶 D 张量 D 张量的本征值
* - `D_TENSOR_MRCI_2NDORDER_RAW_EIGENVECTORS`
  - MRCI 二阶 D 张量 原始 D 张量的本征矢量
* - `D_TENSOR_MRCI_2NDORDER_D`
  - MRCI 二阶 D 张量 D 张量的 D 值
* - `D_TENSOR_MRCI_2NDORDER_E`
  - MRCI 二阶 D 张量 D 张量的 E 值
* - `D_TENSOR_MRCI_2NDORDER_MULTIPLICITY`
  - MRCI 二阶 D 张量 自旋多重度
* - `D_TENSOR_MRCI_2NDORDER_ES_EIGENVALUES`
  - MRCI 激发态二阶 D 张量 D 张量的本征值
* - `D_TENSOR_MRCI_2NDORDER_ES_RAW_EIGENVECTORS`
  - MRCI 激发态二阶 D 张量 原始 D 张量的本征矢量
* - `D_TENSOR_MRCI_2NDORDER_ES_D`
  - MRCI 激发态二阶 D 张量 D 张量的 D 值
* - `D_TENSOR_MRCI_2NDORDER_ES_E`
  - MRCI 激发态二阶 D 张量 D 张量的 E 值
* - `D_TENSOR_MRCI_2NDORDER_ES_MULTIPLICITY`
  - MRCI 激发态二阶 D 张量 自旋多重度
* - === 核梯度 ===
  - 
* - `NUCLEAR_GRADIENT`
  - 核梯度
* - `NUCLEAR_GRADIENT_NORM`
  - 核梯度的范数
* - `NUCLEAR_GRADIENT_ATOM_NUMBERS`
  - 核梯度中各原子的原子序数
* - === 布居分析 ===
  - 
* - `CHELPG_POP_NATOMS`
  - CHELPG 布居分析 原子数
* - `CHELPG_POP_ATNOS`
  - CHELPG 布居分析 原子序数
* - `CHELPG_POP_ATOMIC_CHARGES`
  - CHELPG 布居分析 原子电荷
* - `HIRSHFELD_POP_NATOMS`
  - Hirshfeld 布居分析 原子数
* - `HIRSHFELD_POP_ATNOS`
  - Hirshfeld 布居分析 原子序数
* - `HIRSHFELD_POP_DENSA`
  - Hirshfeld 布居分析 alpha 电子布居数
* - `HIRSHFELD_POP_DENSB`
  - Hirshfeld 布居分析 beta 电子布居数
* - `HIRSHFELD_POP_ATOMIC_CHARGES`
  - Hirshfeld 布居分析 原子电荷
* - `HIRSHFELD_POP_SPIN`
  - Hirshfeld 布居分析 原子自旋布居数
* - `LOEWDIN_POP_NATOMS`
  - Loewdin 布居分析 原子数
* - `LOEWDIN_POP_ATNOS`
  - Loewdin 布居分析 原子序数
* - `LOEWDIN_POP_ATOMIC_CHARGES`
  - Loewdin 布居分析 原子电荷
* - `MAYER_POP_NATOMS`
  - Mayer 布居分析 原子数
* - `MAYER_POP_NBONDORDERSPRINT`
  - Mayer 布居分析 输出的键级数
* - `MAYER_POP_BOND_THRESH`
  - Mayer 布居分析 键级输出阈值
* - `MAYER_POP_COMPONENTS`
  - Mayer 布居分析 Mayer 布居分析的各分量
* - `MAYER_POP_BOND_ORDERS`
  - Mayer 布居分析 键级
* - `MAYER_POP_ATNOS`
  - Mayer 布居分析 原子序数
* - `MAYER_POP_NA`
  - Mayer 布居分析 有效核电荷
* - `MAYER_POP_ZA`
  - Mayer 布居分析 原子序数
* - `MAYER_POP_QA`
  - Mayer 布居分析 Mayer 价
* - `MAYER_POP_VA`
  - Mayer 布居分析 Mayer 价指数
* - `MAYER_POP_FA`
  - Mayer 布居分析 Mayer 自由价
* - `MBIS_POP_NATOMS`
  - MBIS 布居分析 原子数
* - `MBIS_POP_ATNOS`
  - MBIS 布居分析 原子序数
* - `MBIS_POP_THRESH`
  - MBIS 布居分析 积分阈值
* - `MBIS_POP_NITER`
  - MBIS 布居分析 迭代次数
* - `MBIS_POP_LARGEPRINT`
  - MBIS 布居分析 详细输出标志
* - `MBIS_POP_DENSA`
  - MBIS 布居分析 alpha 电子布居数
* - `MBIS_POP_DENSB`
  - MBIS 布居分析 beta 电子布居数
* - `MBIS_POP_ATOMIC_CHARGES`
  - MBIS 布居分析 原子电荷
* - `MBIS_POP_SPIN`
  - MBIS 布居分析 原子自旋布居数
* - `MBIS_POP_NPOPVAL`
  - MBIS 布居分析 布居数值的个数
* - `MBIS_POP_SIGMAVAL`
  - MBIS 布居分析 sigma 值
* - `MBIS_POP_ATOMICDIPOLE`
  - MBIS 布居分析 原子偶极矩
* - `MBIS_POP_ATOMICQUADRUPOLE`
  - MBIS 布居分析 原子四极矩
* - `MBIS_POP_ATOMICOCTUPOLE`
  - MBIS 布居分析 原子八极矩
* - `MBIS_POP_THIRDRADIALMOMENT`
  - MBIS 布居分析 三阶径向矩
* - `MULLIKEN_POP_NATOMS`
  - Mulliken 布居分析 原子数
* - `MULLIKEN_POP_ATNOS`
  - Mulliken 布居分析 原子序数
* - `MULLIKEN_POP_ATOMIC_CHARGES`
  - Mulliken 布居分析 原子电荷
* - === RASCI ===
  - 
* - `RASCI_NUCLEAR_GRADIENT`
  - RASCI 核梯度
* - `RASCI_NUCLEAR_GRADIENT_NORM`
  - RASCI 核梯度的范数
* - `RASCI_NUCLEAR_GRADIENT_ATOM_NUMBERS`
  - RASCI 梯度中各原子的原子序数
* - `RASCI_DIPOLE_MAGNITUDE`
  - RASCI 偶极矩的模
* - `RASCI_DIPOLE_ELEC_CONTRIB`
  - RASCI 偶极矩的电子贡献
* - `RASCI_DIPOLE_NUC_CONTRIB`
  - RASCI 偶极矩的原子核贡献
* - `RASCI_DIPOLE_TOTAL`
  - RASCI 总偶极矩
* - `RASCI_POLAR_ISOTROPIC`
  - RASCI 各向同性极化率
* - `RASCI_POLAR_RAW`
  - RASCI 原始极化率张量
* - `RASCI_POLAR_DIAG_TENSOR`
  - RASCI 对角化后的极化率张量
* - `RASCI_POLAR_ORIENTATION`
  - RASCI 取向（本征矢量）
* - `RASCI_QUADRUPOLE_MOMENT_ISOTROPIC`
  - RASCI 各向同性四极矩
* - `RASCI_QUADRUPOLE_MOMENT_DIAG_TENSOR`
  - RASCI 对角化后的四极矩张量
* - `RASCI_QUADRUPOLE_MOMENT_ELEC_CONTRIB`
  - RASCI 四极矩的电子贡献
* - `RASCI_QUADRUPOLE_MOMENT_NUC_CONTRIB`
  - RASCI 四极矩的原子核贡献
* - `RASCI_QUADRUPOLE_MOMENT_TOTAL`
  - RASCI 总四极矩
* - `RASCI_D_TENSOR_EIGENVALUES`
  - RASCI D 张量的本征值
* - `RASCI_D_TENSOR_RAW_EIGENVECTORS`
  - RASCI 原始 D 张量的本征矢量
* - `RASCI_D_TENSOR_D`
  - RASCI D 张量的 D 值
* - `RASCI_D_TENSOR_E`
  - RASCI D 张量的 E 值
* - `RASCI_D_TENSOR_MULTIPLICITY`
  - RASCI 自旋多重度
* - `RASCI_G_MATRIX_RAW`
  - RASCI 原始 G 张量
* - `RASCI_G_MATRIX_ELEC`
  - RASCI G 张量的电子部分
* - `RASCI_G_MATRIX_TOT`
  - RASCI 总 G 张量
* - `RASCI_G_MATRIX_ISO`
  - RASCI 各向同性 g 值
* - `RASCI_G_MATRIX_ORIENTATION`
  - RASCI 取向（本征矢量）
* - === ROCIS ===
  - 
* - `ROCIS_MULTIPLICITIES`
  - ROCIS 各态自旋多重度
* - `ROCIS_ENERGIES`
  - ROCIS 各态能量
* - `ROCIS_REF_ENERGY`
  - ROCIS 参考能量
* - `ROCIS_CORR_ENERGY`
  - ROCIS 相关能
* - `ROCIS_TOTAL_ENERGY`
  - ROCIS 总能量
* - `ROCIS_DIPOLE_MAGNITUDE`
  - ROCIS 偶极矩的模
* - `ROCIS_DIPOLE_ELEC_CONTRIB`
  - ROCIS 偶极矩的电子贡献
* - `ROCIS_DIPOLE_NUC_CONTRIB`
  - ROCIS 偶极矩的原子核贡献
* - `ROCIS_DIPOLE_TOTAL`
  - ROCIS 总偶极矩
* - `ROCIS_POLAR_ISOTROPIC`
  - ROCIS 各向同性极化率
* - `ROCIS_POLAR_RAW`
  - ROCIS 原始极化率张量
* - `ROCIS_POLAR_DIAG_TENSOR`
  - ROCIS 对角化后的极化率张量
* - `ROCIS_POLAR_ORIENTATION`
  - ROCIS 取向（本征矢量）
* - `ROCIS_QUADRUPOLE_ISOTROPIC`
  - ROCIS 各向同性四极矩
* - `ROCIS_QUADRUPOLE_DIAG_TENSOR`
  - ROCIS 对角化后的四极矩张量
* - `ROCIS_QUADRUPOLE_ELEC_CONTRIB`
  - ROCIS 四极矩的电子贡献
* - `ROCIS_QUADRUPOLE_NUC_CONTRIB`
  - ROCIS 四极矩的原子核贡献
* - `ROCIS_QUADRUPOLE_TOTAL`
  - ROCIS 总四极矩
* - `ROCIS_D_TENSOR_EIGENVALUES`
  - ROCIS D 张量的本征值
* - `ROCIS_D_TENSOR_RAW_EIGENVECTORS`
  - ROCIS 原始 D 张量的本征矢量
* - `ROCIS_D_TENSOR_D`
  - ROCIS D 张量的 D 值
* - `ROCIS_D_TENSOR_E`
  - ROCIS D 张量的 E 值
* - `ROCIS_D_TENSOR_MULTIPLICITY`
  - ROCIS 自旋多重度
* - `ROCIS_G_MATRIX_RAW`
  - ROCIS 原始 G 张量
* - `ROCIS_G_MATRIX_ELEC`
  - ROCIS G 张量的电子部分
* - `ROCIS_G_MATRIX_TOT`
  - ROCIS 总 G 张量
* - `ROCIS_G_MATRIX_ISO`
  - ROCIS 各向同性 g 值
* - `ROCIS_G_MATRIX_ORIENTATION`
  - ROCIS 取向（本征矢量）
* - === RPA ===
  - 
* - `RPA_DIPOLE_MAGNITUDE`
  - RPA 偶极矩的模
* - `RPA_DIPOLE_ELEC_CONTRIB`
  - RPA 偶极矩的电子贡献
* - `RPA_DIPOLE_NUC_CONTRIB`
  - RPA 偶极矩的原子核贡献
* - `RPA_DIPOLE_TOTAL`
  - RPA 总偶极矩
* - `RPA_POLAR_ISOTROPIC`
  - RPA 各向同性极化率
* - `RPA_POLAR_RAW`
  - RPA 原始极化率张量
* - `RPA_POLAR_DIAG_TENSOR`
  - RPA 对角化后的极化率张量
* - `RPA_POLAR_ORIENTATION`
  - RPA 取向（本征矢量）
* - `RPA_QUADRUPOLE_ISOTROPIC`
  - RPA 各向同性四极矩
* - `RPA_QUADRUPOLE_DIAG_TENSOR`
  - RPA 对角化后的四极矩张量
* - `RPA_QUADRUPOLE_ELEC_CONTRIB`
  - RPA 四极矩的电子贡献
* - `RPA_QUADRUPOLE_NUC_CONTRIB`
  - RPA 四极矩的原子核贡献
* - `RPA_QUADRUPOLE_TOTAL`
  - RPA 总四极矩
* - `RPA_D_TENSOR_EIGENVALUES`
  - RPA D 张量的本征值
* - `RPA_D_TENSOR_RAW_EIGENVECTORS`
  - RPA 原始 D 张量的本征矢量
* - `RPA_D_TENSOR_D`
  - RPA D 张量的 D 值
* - `RPA_D_TENSOR_E`
  - RPA D 张量的 E 值
* - `RPA_D_TENSOR_MULTIPLICITY`
  - RPA 自旋多重度
* - `RPA_G_MATRIX_RAW`
  - RPA 原始 G 张量
* - `RPA_G_MATRIX_ELEC`
  - RPA G 张量的电子部分
* - `RPA_G_MATRIX_TOT`
  - RPA 总 G 张量
* - `RPA_G_MATRIX_ISO`
  - RPA 各向同性 g 值
* - `RPA_G_MATRIX_ORIENTATION`
  - RPA 取向（本征矢量）
* - === SCF ===
  - 
* - `SCF_ENERGY`
  - SCF 能量
* - `SCF_NUCLEAR_GRADIENT`
  - SCF 核梯度
* - `SCF_NUCLEAR_GRADIENT_NORM`
  - SCF 核梯度的范数
* - `SCF_NUCLEAR_GRADIENT_ATOM_NUMBERS`
  - SCF 梯度中各原子的原子序数
* - `SCF_DIPOLE_MAGNITUDE`
  - SCF 偶极矩（Debye）
* - `SCF_DIPOLE_ELEC_CONTRIB`
  - SCF 偶极矩的电子贡献
* - `SCF_DIPOLE_NUC_CONTRIB`
  - SCF 偶极矩的原子核贡献
* - `SCF_DIPOLE_TOTAL`
  - SCF 总偶极矩
* - `SCF_POLAR_ISOTROPIC`
  - SCF 各向同性极化率
* - `SCF_POLAR_RAW`
  - SCF 原始极化率张量
* - `SCF_POLAR_DIAG_TENSOR`
  - SCF 对角化后的极化率张量
* - `SCF_POLAR_ORIENTATION`
  - SCF 极化率张量的取向（本征矢量）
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
* - `SCF_D_TENSOR_EIGENVALUES`
  - SCF D 张量的本征值
* - `SCF_D_TENSOR_RAW_EIGENVECTORS`
  - SCF 原始 D 张量的本征矢量
* - `SCF_D_TENSOR_D`
  - SCF D 张量的 D 值
* - `SCF_D_TENSOR_E`
  - SCF D 张量的 E 值
* - `SCF_D_TENSOR_MULTIPLICITY`
  - SCF 自旋多重度
* - `SCF_G_TENSOR_RAW`
  - SCF 原始 G 张量
* - `SCF_G_TENSOR_ELEC`
  - SCF G 张量的电子部分
* - `SCF_G_TENSOR_TOT`
  - SCF 总 G 张量
* - `SCF_G_TENSOR_ISO`
  - SCF 各向同性 g 值
* - `SCF_G_TENSOR_ORIENTATION`
  - SCF G 张量的取向（本征矢量）
* - `SCF_MAGNETIZABILITY_RAW`
  - SCF 磁化率张量（原始值）
* - `SCF_MAGNETIZABILITY_TOT`
  - SCF 总磁化率
* - `SCF_MAGNETIZABILITY_ISO`
  - SCF 各向同性磁化率
* - `SCF_MAGNETIZABILITY_ORIENTATION`
  - SCF 取向（本征矢量）
* - === SOC 校正 ===
  - 
* - `SOC_NUCLEAR_ENERGY`
  - 核能量
* - `SOC_2C_ENERGY`
  - 二分量总能量
* - `SOC_NON_SOC_ENERGY`
  - 不含 SOC 的总能量
* - `SOC_ENERGY_CORRECTION`
  - SOC 能量校正
* - === 光谱学 ===
  - 
* - `ABSORPTION_SPECTRUM_TEMPERATURE`
  - 吸收光谱 温度
* - `ABSORPTION_SPECTRUM_EXCITATION_ENERGIES`
  - 吸收光谱 激发能
* - `ABSORPTION_SPECTRUM_MULTIPLICITIES`
  - 吸收光谱 各态自旋多重度
* - `ABSORPTION_SPECTRUM_METHOD`
  - 吸收光谱 方法
* - `ABSORPTION_SPECTRUM_REL_CORRECTION`
  - 吸收光谱 相对论校正标志
* - `ABSORPTION_SPECTRUM_DENS_TYPE`
  - 吸收光谱 密度类型
* - `ABSORPTION_SPECTRUM_DENS_LEVEL`
  - 吸收光谱 密度计算水平
* - `ABSORPTION_SPECTRUM_NTRANS`
  - 吸收光谱 跃迁数
* - `ABSORPTION_SPECTRUM_STATES`
  - 吸收光谱 电子态
* - `ABSORPTION_SPECTRUM_DO_HIGHER_MOMENTS`
  - 吸收光谱 是否已计算高阶矩
* - `ABSORPTION_SPECTRUM_REPRESENTATION`
  - 吸收光谱 表象（长度／速度）
* - `ECD_SPECTRUM_TEMPERATURE`
  - ECD 光谱 温度
* - `ECD_SPECTRUM_EXCITATION_ENERGIES`
  - ECD 光谱 激发能
* - `ECD_SPECTRUM_MULTIPLICITIES`
  - ECD 光谱 各态自旋多重度
* - `ECD_SPECTRUM_METHOD`
  - ECD 光谱 方法
* - `ECD_SPECTRUM_REL_CORRECTION`
  - ECD 光谱 相对论校正标志
* - `ECD_SPECTRUM_DENS_TYPE`
  - ECD 光谱 密度类型
* - `ECD_SPECTRUM_DENS_LEVEL`
  - ECD 光谱 密度计算水平
* - `ECD_SPECTRUM_NTRANS`
  - ECD 光谱 跃迁数
* - `ECD_SPECTRUM_STATES`
  - ECD 光谱 电子态
* - `ECD_SPECTRUM_DO_HIGHER_MOMENTS`
  - ECD 光谱 是否已计算高阶矩
* - `ECD_SPECTRUM_REPRESENTATION`
  - ECD 光谱 表象（长度／速度）
* - === 热化学 ===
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
* - `THERMO_ROT_ENTROPY`
  - 转动熵 × T（Eh）
* - `THERMO_VIB_ENTROPY`
  - 振动熵 × T（Eh）
* - `THERMO_TRANS_ENTROPY`
  - 平动熵 × T（Eh）
* - `THERMO_ENTROPY_S`
  - 总熵 × T（Eh）
* - `THERMO_FREE_ENERGY_G`
  - 自由能 G（Eh）
* - === 范德华校正 ===
  - 
* - `VDW_CORRECTION`
  - 范德华校正
* - === 轨道 ===
  - 
* - `NATURAL_ORBS_NEL`
  - 自然轨道的电子数
* - `NATURAL_ORBS_NUMBER`
  - 自然轨道数
* - `NATURAL_ORBS_OCCS`
  - 自然轨道（UNO）占据数向量
* - === VPT2 ===
  - 
* - `VPT2_ZPE_ANHARMONIC_CORR`
  - VPT2 对零点能的非谐校正
:::





