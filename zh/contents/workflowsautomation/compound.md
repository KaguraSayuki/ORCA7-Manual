```{index} Compound
```

(sec:workflowsautomation.compound)=
# Compound

Compound 是一种可直接嵌入 ORCA 输入文件的脚本语言。借助 *Compound*，用户可以组合常规 ORCA 计算的各个环节，求取自定义函数的值。下面通过一个例子介绍其用法。本模块的详细说明见 {ref}`sec:workflowsautomation.compound_detailed`。

(sec:workflowsautomation.compound.umbrella_example)=
## 示例

以描述 $NH_3$ “伞式翻转”的约束优化为例。脚本执行一系列计算，最后输出沿翻转坐标的势能，并找出极小点和极大点。相应的 Compound 脚本如下。

```orcainputcompound
# ----------------------------------------------
# Umbrella coordinate mapping for NH3
# Author: Frank Neese
# ----------------------------------------------
variable JobName = "NH3-umbrella";
variable amin    = 50.0;
variable amax    = 130.0;
variable nsteps  = 21;
Variable energies[21];

Variable angle;
Variable JobStep;
Variable JobStep_m;
variable step;

Variable method = "BP86";
Variable basis  = "def2-SVP def2/J";

step  = 1.0*(amax-amin)/(nsteps-1);

# Loop over the number of steps
# ----------------------------
for iang from 0 to nsteps-1 do
  angle    = amin + iang*step;
  JobStep  = iang+1;
  JobStep_m= JobStep-1;
  if (iang>0) then
    Read_Geom(JobStep_m);
    New_step
      ! &{method} &{basis} TightSCF Opt
      %base "&{JobName}.step&{JobStep}"
      %geom constraints
        {A 1 0 2 &{angle} C}
        {A 1 0 3 &{angle} C}
        {A 1 0 4 &{angle} C}
        end
      end

    Step_End
  else
    New_step
      ! &{method} &{basis} TightSCF Opt
      %base "&{JobName}.step&{JobStep}"
      %geom constraints
        {A 1 0 2 &{angle} C}
        {A 1 0 3 &{angle} C}
        {A 1 0 4 &{angle} C}
        end
      end

      * int 0 1
      N 0 0 0 0.0 0.0 0.0
      DA 1 0 0 2.0 0.0 0.0
      H 1 2 0 1.06 &{angle} 0.0
      H 1 2 3 1.06 &{angle} 120.0
      H 1 2 3 1.06 &{angle} 240.0
      *
    Step_End
  endif
   Read energies[iang] = SCF_ENERGY[jobStep];
   print(" index: %3d Angle %6.2lf Energy: %16.12lf Eh\n", iang, angle, energies[iang]);
EndFor

# Print a summary at the end of the calculation
# ---------------------------------------------
print("////////////////////////////////////////////////////////\n");
print("// POTENTIAL ENERGY RESULT\n");
print("////////////////////////////////////////////////////////\n");
variable minimum,maximum;
variable Em,E0,Ep;
variable i0,im,ip;
for iang from 0 to nsteps-1 do
  angle   = amin + 1.0*iang*step;
  JobStep = iang+1;
  minimum = 0;
  maximum = 0;
  i0      = iang;
  im      = iang-1;
  ip      = iang+1;
  E0      = energies[i0];
  Em      = E0;
  Ep      = E0;
  if (iang>0 and iang<nsteps-1) then
    Em = energies[im];
    Ep = energies[ip];
  endif
  if (E0<Em and E0<Ep) then minimum=1; endif
  if (E0>Em and E0>Ep) then maximum=1; endif
  if (minimum = 1 ) then
    print(" %3d  %6.2lf %16.12lf (-)\n",JobStep,angle, E0 );
  endif
  if (maximum = 1 ) then
    print(" %3d  %6.2lf %16.12lf (+)\n",JobStep,angle, E0 );
  endif
  if (minimum=0 and maximum=0) then
    print(" %3d  %6.2lf %16.12lf    \n",JobStep,angle, E0 );
  endif
endfor
print("////////////////////////////////////////////////////////\n");

End # end of compound block
```

先看如何运行上述输入。最简单的办法是将脚本保存为名为“umbrella.cmp”的普通文本文件，然后使用以下 ORCA 输入文件：

```orca
%Compound "umbrella.cmp"
```

只需这一行，ORCA 就会读取 Compound 文件并执行其中的指令。

关于这份 ORCA 输入，有几点需要说明。首先，其中没有以 *“!”* 开头的简单输入行。使用 *Compound* 功能时无需提供简单输入行。如果添加了这一行，其中的全部信息都会传给实际执行的各个 Compound 作业。

也可以像使用其他 ORCA 输入块一样直接使用 Compound 功能，无须单独创建脚本文件。具体做法是在 *%Compound* 指令之后直接写入 Compound 文件的内容，省去文件名。

如下文所示，Compound 脚本中的每个作业都可以包含常规 ORCA 输入文件中的全部信息，但有两个重要例外：处理器数和 *MaxCore*。这两项应在最初的 ORCA 输入文件中设置。

Compound 块的结构与其他 ORCA 输入块相同。直接写入指令时，以 *“%”* 开头，以 *“End”* 结束。如果像上例一样从文件读取 Compound 指令，只需在括号中给出文件名，外层输入末尾无需再写 *END*。

(sec:workflowsautomation.compound.umbrella_defining_variables)=
## 定义变量

如前所述，计算及数据处理所需的信息可以全部写在 Compound 块内，也可以写入普通文本文件，由 ORCA 读取。后一种方式的优点是同一文件可用于多个几何结构。上例中，ORCA 从外部文件 *“umbrella.cmp”* 读取全部必需信息。

下面逐段分析 *“umbrella.cmp”* 这个 Compound 文件。

```orca
# ----------------------------------------------
# Umbrella coordinate mapping for NH3
# Author: Frank Neese
# ----------------------------------------------
variable JobName = "NH3-umbrella";
variable amin    = 50.0;
variable amax    = 130.0;
variable nsteps  = 21;
Variable energies[21];

Variable angle;
Variable JobStep;
Variable JobStep_m;
variable step;

Variable method = "BP86";
Variable basis  = "def2-SVP def2/J";

step  = 1.0*(amax-amin)/(nsteps-1);
```

第一部分包含一般性注释和变量定义。注释与常规 ORCA 输入采用相同的语法，以 *“#”* 为标志。请注意，同一行出现多个 *“#”* 会导致错误。

开头的注释之后是若干声明和定义。变量有多种声明方式，详见 {ref}`sec:workflowsautomation.compound_detailed.commands.variables.general`。

所有变量声明均以 *Variable* 指令开头，表示接下来将声明一个或多个新变量。可以同时定义多个变量、在声明时赋初值，也可以给出一列值。无论采用哪种方式，声明都**必须**以 *;* 结束，表示当前命令到此为止。在 *Compound* 中，每条命令末尾加 *;* 是通则，只有极少数例外。

(sec:workflowsautomation.compound.umbrella_running)=
## 运行计算

```orca
# Loop over the number of steps
# ----------------------------
for iang from 0 to nsteps-1 do
  angle    = amin + iang*step;
  JobStep  = iang+1;
  JobStep_m= JobStep-1;
  if (iang>0) then
    Read_Geom(JobStep_m);
    New_step
      ! &{method} &{basis} TightSCF Opt
      %base "&{JobName}.step&{JobStep}"
      %geom
        constraints
          {A 1 0 2 &{angle} C}
          {A 1 0 3 &{angle} C}
          {A 1 0 4 &{angle} C}
        end
      end
    Step_End
  else
    New_step
      ! &{method} &{basis} TightSCF Opt
      %base "&{JobName}.step&{JobStep}"  
      %geom
        constraints
          {A 1 0 2 &{angle} C}
          {A 1 0 3 &{angle} C}
          {A 1 0 4 &{angle} C}
        end
      end
      * int 0 1
        N 0 0 0 0.0 0.0 0.0
        DA 1 0 0 2.0 0.0 0.0
        H 1 2 0 1.06 &{angle} 0.0
        H 1 2 3 1.06 &{angle} 120.0
        H 1 2 3 1.06 &{angle} 240.0
      *
    Step_End
  endif
  Read energies[iang] = SCF_ENERGY[jobStep];
  print(" index: %3d Angle %6.2lf Energy: %16.12lf Eh\textbackslash{}n", iang, angle, energies[iang]);
EndFor
```

接下来是脚本中内容最集中的部分。首先定义一个 *for* 循环。Compound 中 *for* 循环的语法如下：

**For** *variable* **From** *startValue* **To** *endValue* **Do**\
&nbsp; *directives*\
**EndFor**

如上例所示，*startValue* 和 *endValue* 可以是常数、已定义的变量，甚至是这些变量的函数，但取值必须是整数。*EndFor* 指令标志循环结束。有关 *for* 循环的详细说明见 {ref}`sec:workflowsautomation.compound_detailed.commands.for`。

接下来为几个变量赋值。


```orca
angle     = amin + iang*step;
JobStep   = iang+1;
JobStep_m = JobStep-1;
```

变量赋值采用常见的编程语言语法：变量名后接 *=*，再写数值或表达式。请注意，赋值语句**必须**以 *;* 结束。

下一步使用编程语言中的另一种重要结构，即 *if* 块。其语法如下：

**if** (*expression to evaluate* **) Then**\
&nbsp; *directives*\
**else if (** *expression to evaluate* **) Then**\
&nbsp; *directives*\
**else**\
&nbsp; *directives*\
**EndIf**

*else if* 和 *else* 分支均可省略，但 *if* 块末尾必须有 *EndIf*。详细用法见 {ref}`sec:workflowsautomation.compound_detailed.commands.if`。

接下来是 Compound 特有的命令 *Read_Geom*，其语法如下：

**Read_Geom**(*integer value*);

先看脚本中的下一条命令，稍后再回来解释 *Read_Geom*。

下一条命令 *New_Step* 是所有 Compound 脚本的基础。它告诉 Compound，接下来要执行一次常规 ORCA 计算。其语法如下：

**New_Step**
&nbsp; *常规 ORCA 输入*
**Step_End**

关于 *New_Step* 有几点需要说明。首先，*New_Step* 与 *Step_End* 之间可写入常规 ORCA 输入所接受的任何命令。请记住，在此处设置处理器数和 *MaxCore* 会被忽略。

其次，需理解“步骤”（*step*）的含义。每个 *New_Step - Step_End* 结构对应一个步骤，从 1（第一次 ORCA 计算）开始编号。由此可以确定该次计算生成的性质文件，以便从中提取信息。

*New_Step - Step_End* 块的一项重要功能是使用 **&{***variable***}** 结构。通过这一写法，可以在块内引用块外定义的变量，使 ORCA 输入更通用。例如，在上述脚本中，我们按如下方式构造计算的主文件名（*basename*）：

```orca
  %base "&{JobName}.step&{JobStep}"
```

这里使用了已定义的变量 *JobName* 和 *JobStep*。**&{}** 结构的详细用法见 {ref}`sec:workflowsautomation.compound_detailed.commands.ampersand`，*New_Step - Step_End* 结构的详细说明见 {ref}`sec:workflowsautomation.compound_detailed.commands.newstep`。

最后说明如何为计算提供几何结构。向 *New_Step - Step_End* 计算传入几何结构有三种方式。第一种沿用常规 ORCA 输入的写法，直接给出坐标或提供坐标文件名。第二种是隐式传入：如果没有提供几何结构信息，*Compound* 会自动尝试读取上一步计算的几何结构。第三种就是上例采用的 **Read_Geom** 命令，其语法如下：\
**Read_Geom** (*步骤编号*);\
如果所需几何结构既未在 *New_Step - Step_End* 块内显式给出，也不来自紧邻的上一步，就可以使用此命令。在开始新计算之前，传入所需几何结构对应的计算步骤编号即可。详见 {ref}`sec:workflowsautomation.compound_detailed.commands.read_geom`。

(sec:workflowsautomation.compound.umbrella_data_manipulation)=
## 数据处理

*Compound* 最强大的功能之一是可直接访问计算所得的性质。为使用这些性质，Compound 提供了 *Read* 命令。上例用它读取计算得到的 SCF 能量：

```orca
Read energies[iang] = SCF\_ENERGY[jobStep];
```

命令语法如下：

**Read** *variable name* **=** *property* 

其中，*variable name* 是已定义变量的名称，*property* 是 {ref}`sec:workflowsautomation.compound_detailed.knownProperties` 表中列出的已知性质，*step* 是目标计算的步骤编号。*Read* 命令详见 {ref}`sec:workflowsautomation.compound_detailed.commands.propertyFile.readProperty`。


```orca
# Print a summary at the end of the calculation
  # ---------------------------------------------
  print("////////////////////////////////////////////////////////\\n");
  print("// POTENTIAL ENERGY RESULT\\n");
  print("////////////////////////////////////////////////////////\\n");
  variable minimum,maximum;
  variable Em,E0,Ep;
  variable i0,im,ip;
  for iang from 0 to nsteps-1 do
    angle   = amin + 1.0*iang*step;
    JobStep = iang+1;
    minimum = 0;
    maximum = 0;
    i0      = iang;
    im      = iang-1;
    ip      = iang+1;
    E0      = energies[i0];
    Em      = E0;
    Ep      = E0;
    if (iang>0 and iang<nsteps-1) then
      Em = energies[im];
      Ep = energies[ip];
    endif
    if (E0<Em and E0<Ep) then minimum=1; endif
    if (E0>Em and E0>Ep) then maximum=1; endif
    if (minimum = 1 ) then
      print(" %3d  %6.2lf %16.12lf (-)\textbackslash{}n",JobStep,angle, E0 );
    endif
    if (maximum = 1 ) then
      print(" %3d  %6.2lf %16.12lf (+)\textbackslash{}n",JobStep,angle, E0 );
    endif
    if (minimum=0 and maximum=0) then
      print(" %3d  %6.2lf %16.12lf    \textbackslash{}n",JobStep,angle, E0 );
    endif
  endfor
  print("////////////////////////////////////////////////////////\\n");
```

所有数据就绪后，即可像在其他编程语言中一样，将它们用于表达式求值。

print 语句的语法如下：

**print(** *format string, \[variables\]***);**

例如，上述脚本中的写法为：

```orca
print(" %3d  %6.2lf %16.12lf  \n",JobStep,angle, E0 );
```

其中，*%3d、%6.2lf* 和 *%16.2lf* 是格式说明符，*JobStep、angle* 和 *E0* 是已定义的变量。该语法与 C 语言中广泛使用的 *printf* 非常接近。*print* 语句的详细用法见 {ref}`sec:workflowsautomation.compound_detailed.commands.stringrelated.print`。

*write2file* 和 *write2string* 与 *print* 类似，但可将内容写入指定文件或生成一个新字符串，而非写入常规输出文件。

最后请务必记住，每个 Compound 文件都应以 **End** 结束。

运行上例后，得到以下输出：

```orca
////////////////////////////////////////////////////////
// POTENTIAL ENERGY RESULT
////////////////////////////////////////////////////////
1   50.00 -56.486626696200    
2   54.00 -56.498074637200    
3   58.00 -56.505200120800    
4   62.00 -56.508823168800    
5   66.00 -56.509732863600 (-)
6   70.00 -56.508724734300    
7   74.00 -56.506590613800    
8   78.00 -56.504070086000    
9   82.00 -56.501791816800    
10   86.00 -56.500229017900    
11   90.00 -56.499674856600 (+)
12   94.00 -56.500229018100    
13   98.00 -56.501791817200    
14  102.00 -56.504070082800    
15  106.00 -56.506590613300    
16  110.00 -56.508724733100    
17  114.00 -56.509732863700 (-)
18  118.00 -56.508823172900    
19  122.00 -56.505200132200    
20  126.00 -56.498074642900    
21  130.00 -56.486626729200    
////////////////////////////////////////////////////////
```

输出依次列出步骤编号、对应角度和约束优化后的能量，并用符号标出势能曲线上的两个极小点及一个极大点。

