(sec:quickstartguide.troubleshooting)=
# ORCA 故障排查
```{index} 故障排查
```

初次使用 ORCA、首次尝试某项功能，或深入开展计算研究时，都可能遇到需要排查的问题。本节归纳典型的错误原因及相应报错信息，以帮助您诊断常见问题。

:::{note}
本节将持续收录常见问题的实例。如果在这里找不到解决办法，请在 [ORCA 论坛](https://orcaforum.kofo.mpg.de/)发帖，概述所遇到的问题，并尽可能附上能展示问题的输入文件和／或输出文件。如果某类问题反复出现，我们会在今后发布的版本中将其收入本节。
:::

(sec:quickstartguide.troubleshooting.orcadoesnotrun)=
## ORCA 无法运行

如果 ORCA 似乎根本没有启动，请确认路径变量设置正确（见 {ref}`sec:quickstartguide.installation`），并检查系统中是否有其他程序干扰 ORCA 的使用，例如另一个同名程序。可以运行 `which orca` 或 `where orca`（或等效命令），核实返回的是否为正确的 ORCA 可执行文件。如果不是，请尝试使用 ORCA 可执行文件的完整路径运行作业。如有疑问，请参阅 {ref}`sec:quickstartguide.running`。

若 ORCA 可以串行运行，但无法并行运行，请先确认您没有用 `mpirun` 启动 ORCA 主程序。ORCA 主驱动程序必须串行启动；如果输入文件要求并行计算，它会并行调用相应模块。若尝试使用 `mpirun` 启动，通常会看到以下输出：

```orca
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
!!!                        FATAL ERROR ENCOUNTERED               !!!
!!!                        -----------------------               !!!
!!!                          I/O OPERATION FAILED                !!!
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
```

此外还可能收到 `prterun`／`mpirun` 的报错。如果产生了输出，其内容可能会重复多次。

并行运行 ORCA 时，还必须给出 ORCA 可执行文件的完整路径。仅使用 `orca` 会导致以下错误：

```orca
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
!!!     ERROR (ORCA_MAIN): For parallel runs                     !!!
!!!     ORCA has to be called with full pathname                 !!!
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
```

更多提示见 {ref}`sec:essentials.parallel.hints`。

(sec:quickstartguide.troubleshooting.whereismyoutput)=
## ORCA 的输出在哪里？

如果运行 ORCA 后看到已经生成了一些文件，却找不到输出文件本身，很可能是运行时没有将输出重定向到文件。操作方法见 {ref}`sec:quickstartguide.running`。

如果缺少的是 ORCA 应生成的其他文件，而且使用了作业提交脚本，请检查脚本是否从作业实际运行的目录复制了所有相关文件。

(sec:quickstartguide.troubleshooting.suddentermination)=
## ORCA 突然终止

ORCA 意外终止时，首先查看输出的最后几行。通常 ORCA 会说明发生了什么。例如，下列消息

```orca
            !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
                                 INPUT ERROR
            UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE
                       PAL12 
            !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
[file orca_main/main_input_keywordline.cpp, line 13941]: 
```

表明程序无法识别关键词 `PAL12`。这是因为只有常用的处理器数才有对应的简单关键词。此时查阅手册（例如搜索“parallel”或“processors”），可知程序只识别 PAL2 至 PAL8 以及 PAL16、PAL32、PAL64 这些简单输入。同一处还说明了如何在 `%pal` 输入块中使用 `nprocs` 关键词指定任意数量的处理器。

不过，有时程序并不输出明确的错误信息。输出可能如下：

```orca
ORCA finished by error termination in <ORCA MODULE>
Calling Command: mpirun -np 8 /path/to/orca/module myjob.moduleinp.tmp myjob
[file orca_tools/qcmsg.cpp, line 394]:
.... aborting the run".
```

此时，查看 ORCA 启动时给出的警告往往很有帮助。在输出文件中，这些信息位于标题为 `WARNINGS` 的部分，紧接在 ORCA 贡献者名单之后、输入文件副本之前：

```orca
===========================================================================
                                   WARNINGS
                  Please study these warnings very carefully!
===========================================================================
WARNING: Geometry Optimization
  ===> : Switching off AutoStart
         For restart on a previous wavefunction, please use MOREAD
```

如果 ORCA 发现了异常之处，但认为这是用户有意为之而决定继续运行，这些提示尤其有用。

启动阶段之后也可能出现警告。可在输出中继续搜索 `WARNING`，查看 ORCA 在计算过程中标记了哪些潜在问题，例如 (CAS)SCF、CPSCF 或 CC 迭代不收敛、基组线性相关或内存问题。几何优化或 SCF 计算收敛不佳时，典型迹象包括：

```orca
                                   *** Resetting DIIS ***
 WARNING: the maximum gradient error descreased on average only by a factor   0.9
          during the last 20 iterations
                      *** Initiating the TRAH-SCF procedure ***
```

或者

```orca
  0    -4604.304089906417    2.255713e+02                    0.400 (TRAH MAcro)   No
WARNING : negative HOMO - LUMO gap : -60.865582
  0   dE    -8.949363e+01    1.445336e+01    -5.5474e+02     0.400 (TRAH MIcro)
```

接下来，检查问题是否源自 ORCA 以外。例如，如果超过提交 ORCA 作业所用排队系统的时间、磁盘空间或内存限额，系统（有时甚至是管理员）会终止作业。此时可能没有错误消息，也可能由排队系统或系统 shell 报错。消息的形式取决于操作系统及排队系统的配置。排队系统还可能将错误集中写入单独的文件。

(sec:quickstartguide.troubleshooting.input)=
## 输入文件语法有误

以下各节介绍常见的输入文件语法错误。一般可参阅 {ref}`sec:essentials.input` 和 {ref}`sec:essentials.coordinates`。

(sec:quickstartguide.troubleshooting.input.simpleinput)=
### 无法识别简单输入关键词

如上所示，无法识别简单输入关键词时的典型错误消息如下：

```orca
            !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
                                 INPUT ERROR
            UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE
                       <KEYWORD>
            !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
```

(sec:quickstartguide.troubleshooting.input.block)=
### 无法识别输入块中的关键词

输入文件中的另一种语法问题是输入块中出现了无法识别的关键词。典型报错如下：

```orca
         Unknown identifier in <BLOCK_NAME> block line <LINE_NUMBER>  :
         Last token : <KEYWORD>
```

如果确定该关键词存在，请确认所有输入块都以 `end` 语句结束。另外，输入块中的某些子块也需要各自的 `end` 语句。

(sec:quickstartguide.troubleshooting.input.missing)=
### 缺少必要输入

建议每个 ORCA 输入文件至少指定三项内容：（1）几何结构、（2）计算方法和（3）基组。可在 `%coords` 块中或使用简单输入语法指定（1），也可从外部文件读取。（2）和（3）可通过简单输入关键词或相应的输入块设置。参见 {ref}`sec:essentials.input`、{ref}`sec:essentials.coordinates`、{ref}`sec:essentials.basisset` 以及手册中所需计算方法的相关章节。

若未指定方法或基组，程序通常会采用默认值，并不报错，此时务必仔细检查输出。不过，几何结构和某些辅助基组没有默认值，缺失时会导致错误。以下是相应的报错示例。

缺少几何结构：

```orca
You must have a [COORDS] ... [END] block in your input
```

缺少辅助基组（主程序检查时发现）：

```orca
ERROR: RI-MP2 needs an AuxC basis but none was defined!
```

缺少辅助基组（由 SHARK 检出）：

```orca
Error (TMOIntegrals): Aux/C requested but not available in SHARK
ORCA finished by error termination in <MODULE>
```

如果不确定应使用哪种辅助基组，可以使用方便的 `!AutoAux` 功能。请注意，自动生成的辅助基组可能引发线性相关问题。

此外，如果给定基组中没有为原子 `Xx` 定义基函数，程序会报错：

```orca
               *****************************************************************
               ** There are no main   basis functions on atom number   0 (Xx) **
               *****************************************************************
    The basis set was either not assigned or not available for this element - Aborting the run
```

有两种解决办法：（1）改用对该元素有定义的基组；（2）其他元素仍用原基组，仅对该元素另行指定基组。后者可使用 `NewGTO` 实现（见[为元素指定基函数](sec:essentials.basisset.element)）。

若所选方法需要交换积分，只指定 `RI` 也会导致 ORCA 中止，因为此时程序无法确定如何处理交换积分。错误消息列出了可以指定的选项：

```orca
Error: RI is on but the HF exchange must be handled somehow
Use one of the keywords
     RIJDX  : treat the HF exchange exactly (equals RIJONX)
     RIJCOSX: treat the HF exchange by chain-of-spheres
     RIJK   : treat Coulomb and exchange both by RI
```

根据计算方法及同时指定的其他关键词，程序还可能需要额外输入。大多数情况下，ORCA 输出的错误消息会清楚说明原因，例如：

```orca
         Error: Missing keyword in <BLOCK_NAME> block                   
         Missing keyword : <KEYWORD>
```

(sec:quickstartguide.troubleshooting.input.end)=
### 缺少 `end` 语句

如果输入块末尾缺少 `end`，可能出现几种错误。常见的是 `Unrecognized symbol`，因为程序将下一个符号当成前一个输入块的内容。报错形式如下：

```orca
         Unrecognized symbol in <BLOCK_NAME> block line <LINE_NUMBER>  :
         Last token : %
```

也可能收到更直观的错误消息：

```orca
         'END' was expected at the end of the <BLOCK_NAME> block line <LINE_NUMBER>  :
         Last token : <PREVIOUS_KEYWORD>
```

(sec:quickstartguide.troubleshooting.input.missingsymbols)=
### 缺少符号

正如少写 `end` 会报错，多写 `end` 也会报错。例如，`%base`、`%moinp` 和 `%MaxCore` 是全局变量，不是输入块，因此后面不应跟 `end` 语句。这种情况下，报错可能如下：

```orca
ERROR: expect a '$', '!', '%', '*' or '[' in the input
       Line <LINE_NUMBER> of <INPUT_FILE> (END)
```

这里 ORCA 预期读到的是标志新输入块、几何结构块等开始的符号，却又读到了一个关键词。

如果把关键词写在输入块外、漏写简单输入行开头的 `!` 或几何结构块的 `*`，或注释前漏写 `#`，也会出现上述错误消息，只是其中的 `END` 会换成缺失符号之后遇到的第一个关键词。

读取外部文件时，通常需要用引号括起文件名。例如，若使用 `%moinp` 时漏写引号，错误消息如下：

```orca
Error: Quotes expected after scanning %%moinp
```

外部坐标文件是例外。在简单几何输入段中指定此类文件时（例如通过 `*xyzfile`），文件名不应加引号。

(sec:quickstartguide.troubleshooting.input.unrecognizedsymbols)=
### 无法识别的符号

另一类问题是输入中出现了 ORCA 不期望的多余符号。简单坐标输入就是常见例子：如果在输入文件内直接提供坐标，此段以星号开头，并以单独一行的星号结束。但如果从外部文件读取坐标（例如使用 `*xyzfile` 语法），却又另起一行写了第二个星号，就会收到以下错误：

```orca
ERROR: found a coordinate definition line (* ctyp charge mult)
   but could not read ctyp, charge and multiplicity
```

如果用 `%%` 代替 `%` 开始输入块，或输入文件中有多余的 `%`，会出现以下错误：

```orca
Error: expected an identifier after '%%' in the input
```

但若在简单输入关键词前将 `!` 写成 `!!`，则会报关键词无法识别，因为程序把第二个感叹号视为独立的关键词。其他非预期符号会导致以下错误：

```orca
ERROR: expect a '$', '!', '%', '*' or '[' in the input
```

(sec:quickstartguide.troubleshooting.input.cannotopenfiles)=
### 无法打开文件

如果要求 ORCA 从另一文件读取数据，而指定的文件不存在，就会报错。例如，使用 `*xyzfile 0 1 geom.xyz` 时，会出现下列错误：

```orca
ORCA_ReadXYZFile::Error
There was a problem reading file: geom.xyz
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
!!!                        FATAL ERROR ENCOUNTERED               !!!
!!!                        -----------------------               !!!
!!!                           CANNOT OPEN FILE                   !!!
!!!               Filename: geom.xyz                                   !!!
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
```

这是 `geom.xyz` 不存在时的情况。如果文件存在，但文件名用引号括起，也可能出现同样的错误。此时错误消息中显示的文件名会包含引号。

如果已在输入文件的简单几何输入块中直接给出坐标，却使用了指示 ORCA 从外部文件读取坐标的关键词，也可能出现此错误。例如，按 `*xyz` 的语法给出坐标，却写了关键词 `*xyzfile`，就会报错：

```orca
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
!!!                        FATAL ERROR ENCOUNTERED               !!!
!!!                        -----------------------               !!!
!!!                           CANNOT OPEN FILE                   !!!
!!!               Filename:                                    !!!
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
```

这里的特征是错误消息中没有文件名，因为使用了 `*xyzfile`，却未提供外部文件。

其他文件类型的错误消息可能不同。例如，使用 `%moinp MOs.gbw` 读取 GBW 文件时，若 `MOs.gbw` 不存在，会报错：

```orca
Cannot open GBW file: MOs.gbw
```

(sec:quickstartguide.troubleshooting.input.eof)=
### Windows 上的文件结束符（EOF）问题

在 Windows 上运行 ORCA 时，如果输入文件未以空行结束，可能会遇到问题。常见情形是最后一行要求从外部文件读取坐标，程序却报错称文件不存在。如果在输入文件末尾添加空行仍无效，也可尝试在 ORCA 将要读取的外部文件（由用户创建）末尾添加空行。

(sec:quickstartguide.troubleshooting.input.nonascii)=
### 非 ASCII 字符

输入文件中使用非 ASCII 字符也可能导致错误。旧版 ORCA 不检查非 ASCII 字符，因而看似有效的关键词也可能被标记为无法识别。从 ORCA 6.0.1 起，程序会输出错误消息，帮助定位这些字符：

```orca
ERROR: non-ASCII character(s) found in words on line <LINE_NUMBER>: 
<KEYWORD W/ NON-ASCII> Please remove all non-ASCII characters from your input file
```

特别难以察觉的非 ASCII 字符包括不换行空格、短破折号和长破折号，以及各种形式的引号，因为它们与相应的 ASCII 字符极为相似。

(sec:quickstartguide.troubleshooting.oom)=
## 内存不足（OOM）

若未指定 `%MaxCore` 或可用内存不足以继续计算，典型的错误消息是 `Please increase MaxCore`。这通常表明 ORCA 已估算所需内存，并发现 `MaxCore` 不够大。

:::{note}
`MaxCore` 的单位是 MB，表示**每个处理核心**可分配的最大内存！计算过程中 ORCA 实际使用的内存可能超过 `MaxCore`，而且这一设置未必适用于所有方法。因此通常建议设置 `MaxCore` 时满足 `MaxCore * nprocs <= 0.75(Available Memory)`。
:::

对于某些方法，ORCA 会在计算初期估算所需内存。如果估算值超过 `MaxCore`，程序就会中止。此时须增大输入文件中的 `MaxCore`，然后重新运行作业。

有时粗略估计不足以反映实际内存需求，直到计算过程中 ORCA 才发现剩余内存不足以继续。报错可能如下：

```orca
[file orca_tools/qcmem.cpp, line 949, Process 7]:  OUT OF MEMORY ERROR! 

--------------------------------------------------------------------------
Primary job  terminated normally, but 1 process returned
a non-zero exit code. Per user-direction, the job has been aborted.
--------------------------------------------------------------------------
--------------------------------------------------------------------------
mpirun noticed that process rank 0 with PID <PID> on node <NODE> exited on signal 11 (Segmentation fault).
--------------------------------------------------------------------------
4 total processes killed (some possibly by mpirun during cleanup)

ORCA finished by error termination in SCF
Calling Command: mpirun -np 8  /path/to/orca_scf_mpi myjob.gbw b myjob 
[file orca_tools/qcmsg.cpp, line 458]: 
  .... aborting the run
```

请注意，输出中是否出现 `OUT OF MEMORY ERROR` 消息取决于所用方法。

(sec:quickstartguide.troubleshooting.stacksize)=
## AUTOCI 随机崩溃：栈大小限制

即使提供了充足的内存（`%maxcore`）和磁盘空间，某些 AUTOCI 模块（如 FIC-MRCCSD）仍可能随机崩溃。一个可能的原因是栈空间分配：这些模块需要稍多的栈内存，虽然仍为兆字节量级，但可能超过某些操作系统的默认限制（约 8 MB）。用户可以解除限制，例如在 Linux 下执行 `ulimit -s unlimited`。macOS 和 Windows 上也有类似做法。详见[栈大小限制](sec:essentials.stacksize)。

(sec:quickstartguide.troubleshooting.diskfull)=
## 磁盘已满

有些 ORCA 计算需要向磁盘写入大量数据，既可能是计算中使用、结束后删除的临时文件，也可能是计算结束后仍要保存的文件。如果磁盘在计算过程中写满，ORCA 就会中止。程序可能直接退出而没有明确报错，也可能提示无法写入矩阵或设置指针。例如：

```orca
Error TMatrixContainers::AddMatrix - Failed to add <INDICES> to <TMP_FILE>
```

或者

```orca
Error TMatrixContainers::AddMatrix - Failed to set FilePointer
```

(sec:quickstartguide.troubleshooting.basissetlineardependence)=
## 基组线性相关

所用基组中若有函数（近似）线性相关，计算中可能出现数值问题。含弥散函数的基组以及用 `!AutoAux` 生成的辅助基组更容易出现这种情况。ORCA 和 SHARK 会尝试及早发现问题。例如，可能看到：

```orca
WARNING! Potentially linear dependencies in the auxiliary basis
===>>    At the moment, SHARK is not equipped to deal with this
  ... sorry, have to bail out
```

这些信息会出现在输出中。不过，有时问题未被及早检出，随后可能引发数值不稳定，甚至导致 ORCA 中止。例如，可能遇到如下问题：

```orca
Diagonalization failed with error code: -5 !
```

此时应检查输出中关于重叠矩阵对角化的部分。很小的本征值可能提示线性相关问题。输出形式可能如下：

```orca
Diagonalization of the overlap matrix:
Smallest eigenvalue                        ... 3.064e-08
Time for diagonalization                   ... 3.223 sec
Threshold for overlap eigenvalues          ... 1.000e-07
Number of eigenvalues below threshold      ... 3
Smallest eigenvalue above threshold        ... 1.002e-07
```

一些选项有助于缓解线性相关问题，详见 {ref}`sec:essentials.lindep`。

(sec:quickstartguide.troubleshooting.symmetry)=
## 分子对称性与预期不符

如果通过 `!UseSym` 启用对称性，请务必检查 `Auto-detected point group` 是否符合预期。由于数值噪声，输入几何结构可能不完全对称。此时可放宽点群识别阈值（例如设置 `%sym SymThresh 0.01 end`），通常即可得到预期点群，ORCA 会使用严格对称化后的几何结构进行计算。详见 {ref}`sec:essentials.symmetry`。

(sec:quickstartguide.troubleshooting.oldinput)=
## 使用旧版 ORCA 输入文件

在较新版本的 ORCA 中使用旧版输入文件时，可能无法运行。此时通常在计算启动阶段就会报错，错误消息有助于定位问题。

这类问题通常源于版本之间关键词和默认设置的变更，有些关键词甚至可能已经弃用。升级 ORCA 时，建议查阅 {ref}`sec:appendix.changelog`，其中记录了许多此类变化。

尝试读取由其他版本 ORCA 生成的 GBW 文件时，可能遇到如下错误：

```orca
WARNING!!!!!!!
Your GBWFile is either corrupt or from a different ORCA version!
Please be VERY careful with your calculation results!!!

Data_size, sizeof( TOrcaInfo ): 974880, 980832

!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
!!!                        FATAL ERROR ENCOUNTERED               !!!
!!!                        -----------------------               !!!
!!!                          I/O OPERATION FAILED                !!!
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
```

使用 `!MORead` 或 `orca_plot` 等 ORCA 实用程序时，这类错误尤为常见。若目的是为后续计算读入初始轨道，添加关键词 `!Rescue` 可能有帮助。请注意，这会减少程序执行的检查，因此务必确认 GBW 文件所描述的体系与当前输入文件兼容。

若要用 `orca_plot` 绘制轨道或某些密度，可以使用生成 GBW 文件时所用的 ORCA 版本，也可以在新版 ORCA 的输入文件中加入 `!Rescue MORead NoIter`，通过 `%moinp` 关键词读入 GBW 文件后运行一次计算。该计算通常很快，新生成的 GBW 文件应可由 `orca_plot` 读取。其余设置应与生成旧 GBW 文件的计算完全一致。

若对输入有疑问，请先查阅本手册的相关部分。本手册由 ORCA 开发者提供，应包含本版本已实现功能的全部信息。查阅与所用 ORCA 版本对应的手册也很重要。如果您在线阅读本手册，而使用的是较早的 ORCA 发行版，请升级 ORCA 或查找所用版本配套的手册。如果仍无法运行输入文件，可以到 [ORCA 论坛](https://orcaforum.kofo.mpg.de/)提问。

(sec:quickstartguide.troubleshooting.reproducingoldresults)=
## 复现其他软件包或旧版 ORCA 的结果

可重复性是科学研究的基础，因此更换程序或切换 ORCA 版本时，比较两者的结果是良好的做法。如果发现偏差超出预期，可以从以下方面着手排查。

新版 ORCA 可能更改默认设置，进而影响数值结果。例如，ORCA 6 改进了数值积分网格。多数情况下，这些变更应能改善结果，也是最新发行版与旧版结果存在差异的最可能原因。为便于比较，通常可以手动将这些参数设为旧版默认值。请对照输出文件中的信息，确认哪些取值发生了变化，再查阅本手册相应章节，了解如何修改这些参数。

用 ORCA 复现其他程序的结果（或反过来）时，务必核实所用方法确实等价，而且两个程序以相同方式计算目标量。为保证两者可比，有时需要采用平时不会使用的设置。例如，ORCA 对所有基组均使用纯 d 函数和纯 f 函数（即 5 个 d 函数和 7 个 f 函数，而笛卡尔形式分别有 6 个和 10 个）。与采用不同约定的程序比较时，应考虑这一点。

如果仍遇到复现问题，请在 [ORCA 论坛](https://orcaforum.kofo.mpg.de/)发帖，充分说明比较的对象，以便其他用户和开发者协助。附上相关输入和／或输出文件通常很有帮助。

(sec:quickstartguide.troubleshooting.orbitalsnotfound)=
## 找不到轨道

如果遇到以下错误：

```orca
No orbitals were found in the gbw file
```

最可能的原因是尝试用 `!MORead` 读取与当前输入文件同名（不计扩展名）的 GBW 文件。ORCA 的 AutoStart 功能默认开启，已自动执行这一步，因此通常只需从输入文件中移除 `!MORead` 和 `%moinp`。若要保留先前的轨道供日后使用，同时又要读入它们，请将 GBW 文件复制为主文件名不同的文件，再按常规方式读取副本。

(sec:quickstartguide.troubleshooting.restarting)=
## 重新运行输入文件时遇到问题

AutoStart 的另一种问题是：大幅修改输入文件后，在保留旧 ORCA 输出文件的情况下重新运行。新旧几何结构差异较大时尤其容易出现这种情况，例如原子顺序改变或删除了原子。此时的错误如下：

```orca
Error: Input geometry does not match current geometry
```

不过，通常可以直接更换基组，因为必要时 ORCA 会将旧轨道投影到新基组上。

如果重启遇到问题，可尝试从头运行作业：在输入文件中加入 `!NoAutoStart`，或在重新运行前删除与输入文件主文件名相同的所有其他文件。

(sec:quickstartguide.troubleshooting.scf)=
## SCF 收敛问题

对于过渡金属配合物等电子结构复杂的体系，或金属团簇等在狭窄能量范围内聚集了许多轨道的体系，典型问题是 SCF 难以收敛。虽然 ORCA 提供 `!SlowConv` 等关键词，但这未必是最佳选择。具体来说，`!SlowConv` 可能收敛到较接近初始猜测的局部极小解。我们在[使 SCF 计算收敛](sec:essentials.scf.tips)一节中汇总了相关技巧。

(sec:quickstartguide.troubleshooting.scf.example)=
### 示例：使开壳层过渡金属体系的 DFT 计算收敛

DFT 常用于开壳层过渡金属体系，下面以一个相对简单的 Cu(II) 配合物 DFT 计算为例：

```orcainput
*xyz -2 2
  Cu  0     0     0
  Cl  2.25  0     0
  Cl -2.25  0     0
  Cl  0     2.25  0
  Cl  0    -2.25  0
*

%compound
NewStep
  !BP86 SV SlowConv  
StepEnd

ReadMOs(1);
NewStep
  ! B3LYP NoRI TZVP TightSCF 
  %scf GuessMode CMatrix end
StepEnd
EndRun
```

对这个具体例子原本无需这样处理，但它展示了使此类计算收敛的一种途径。首先采用 RI 近似、GGA 泛函和不含极化函数的小基组进行精度较低但较快的计算。注意，这里使用了较大的阻尼因子来引导计算（`!SlowConv`）。

第二个作业将第一个作业的轨道作为输入，进行精度更高的杂化 DFT 计算。对这个气相二价阴离子，一个容易忽略的细节是输入中的 `GuessMode CMatrix`，它要求采用对应轨道投影，将小基组计算的轨道与大基组的轨道相匹配。只要小基组计算的轨道能量为正值，就必须这样处理；阴离子便会出现这种情况。

(sec:quickstartguide.troubleshooting.geoopt)=
## 几何优化中的疑难问题

优化作业遇到的某些问题会产生前文介绍过的错误，但另一些问题既不触发错误消息，也不会使 ORCA 中止。有时程序正常结束，所得结果却无效。判断优化所得结构和频率是否合理，往往需要运用化学直觉。

(sec:quickstartguide.troubleshooting.geoopt.imagfreq)=
### 优化后出现虚频

几何优化正常结束，意味着算法判定体系已经足够接近势能面上的某个驻点。若要判断该驻点是极小点、极大点还是过渡态，或检验结构距驻点有多近，必须进行频率计算。结果可能出现虚频（频率与力常数的平方根成正比，负力常数因而对应虚频），这表明当前结构不处于极小点。

```orca
-----------------------
VIBRATIONAL FREQUENCIES
-----------------------

Scaling factor for frequencies =  1.000000000  (already applied!)

   0:         0.00 cm**-1
   1:         0.00 cm**-1
   2:         0.00 cm**-1
   3:         0.00 cm**-1
   4:         0.00 cm**-1
   5:         0.00 cm**-1
   6:        -5.66 cm**-1 ***imaginary mode***
   7:        14.88 cm**-1
   8:        21.54 cm**-1
```

有几种处理办法。通常可收紧优化收敛标准、加密 DFT 网格和／或收紧 SCF 收敛标准，这对数值较小的虚频尤其有效。另一种办法是找出虚频对应的简正模式，沿相应矢量使分子发生形变，再重新优化结构。compound 脚本 {ref}`sec:workflowsautomation.compound_examples.iterativeopt` 可以自动执行这一流程。

(sec:quickstartguide.troubleshooting.geoopt.localminima)=
### 得到非预期的局部极小点

如果优化所得几何结构与预期不同，计算可能落入了势能面上邻近的局部极小点。优化具有许多旋转异构体的分子时常会遇到这种情况。

首先核实输入几何结构是否足够接近目标构象。用成本较低的方法预优化结构可能有所帮助。如果目标是全局极小点，可利用 [GOAT](sec:structurereactivity.GOAT) 预优化结构，得到对全局极小点的合理初始猜测。

如果优化过程中发生对称性破缺，而您希望保持原始点群，请查看 {ref}`sec:essentials.symmetry.geomopt_using_sym` 中的选项。

(sec:quickstartguide.troubleshooting.optconvergence)=
### 优化收敛困难

如果达到设定的最大迭代次数时仍未满足优化收敛标准，有几种处理办法。检查优化轨迹中最后一次单点计算的几何结构。如果从直观上看已经接近驻点，可以从该结构重新开始优化。这相当于重新运行原输入文件，并增加优化允许的迭代次数。

另一种办法是先用计算成本较低的方法和／或较小的基组优化，再以所得结构为起点，在目标理论水平下优化。也可先用较宽松的收敛阈值进行优化，再按需要收紧阈值。

如果上述办法都无效，可分析优化轨迹，找出结构中造成困难的部位。优化最后可能停滞在势能面近乎平坦或存在许多浅极小点的区域，具有许多旋转异构体的结构或含多个分子的体系就可能如此。这时可能需要对几何结构施加合理约束，也可考虑调整信赖半径或内坐标最大步长。有些情况下，甚至需要通过 `!COPT` 改用笛卡尔坐标优化。

详见 {ref}`sec:structurereactivity.optimization`，尤其是 {ref}`sec:structurereactivity.optimization.keywords`。

(sec:quickstartguide.troubleshooting.strangeresults)=
## 能量和性质的结果“异常”

如果能量或性质的结果看起来不对，首先确认几何结构、自旋多重度和电荷对所研究体系是否合理，并确认输入模型能充分近似真实体系。为此应考虑是否适合采用溶剂模型，这对带电体系尤其重要。对于平均场方法，如果尚未包含色散校正，也应考虑加入。体系含重元素时，可考虑标量相对论方法，还可能需要表象变换校正和有限核校正。

接下来确认 SCF 已充分收敛。对于性质计算以及后 HF 能量和性质计算，SCF 收敛标准应足够严格，避免底层 SCF 结果的数值噪声影响后续计算。过松的收敛阈值最终会影响从 SCF 结果导出的性质。

使用非限制性方法时，建议查看输出中计算得到的自旋污染程度。如果污染显著，该方法对当前体系给出的结果可能不可靠，分析输出文件时应格外谨慎。有时根源在于对体系的描述有误或不完整；另一些时候，可以考虑改用能给出纯自旋态解的方法，例如 ROHF、ROKS 或多参考方法。

一般而言，使用单参考方法时应考虑体系是否具有多参考特征。如果有，单参考结果可能不可靠。可计算若干诊断指标帮助判断。耦合簇计算常用 $T_1$ 诊断值评估静态相关对描述体系的重要性。程序会在耦合簇计算中输出该值；若超过 0.02，体系**可能**具有多参考特征。较新的 S 诊断指标更可靠，可用 `%mdci DoSDiagnostic true end` 请求计算。更多信息见[耦合簇 S 诊断](sec:modelchemistries.CCsDiagnostic)。

进行多参考计算时，务必确认最终的活性空间合理，并包含对静态相关有重要贡献的全部轨道。这可能需要调整 `nel` 和 `norb`。选择合适的初始轨道很重要（见[初始猜测的选择](sec:essentials.initialguess)）。初始轨道也可以取自其他计算，例如 MP2 自然轨道或 UKS 的 QRO，这些轨道往往能提供物理上更合理的初始猜测。如果能凭化学直觉确定哪些原子轨道对拟纳入活性空间的分子轨道有贡献，[AVAS](sec:modelchemistries.casscf.avas) 有助于从初始猜测构建活性空间。请注意，即便活性空间看似合理，某些活性轨道的占据数若极接近满占据或空占据，CASSCF 或后 CASSCF 计算仍可能出现收敛困难。最后，还应考虑态特定解或态平均解何者更适合当前体系。可能需要调整的关键词有 `nroots`、`mult`、`weights` 和 `irrep`。

最后，检查所用方法是否适合当前体系。例如，轨道简并会给 MP2 带来问题，对 CCSD(T) 也有影响，只是程度较轻。对于性质计算，线性响应和态求和结果仅在没有低能激发态的体系中可靠。如果体系超出所选方法的可靠适用范围，应考虑其他方法。

如果各项设置看起来都合理，却仍有问题，请在 [ORCA 论坛](https://orcaforum.kofo.mpg.de/)发布该案例。所得数值可能有其技术原因，也可能是程序中存在需要修复的错误。
