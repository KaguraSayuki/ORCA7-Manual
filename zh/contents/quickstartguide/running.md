```{index} 运行 ORCA, 启动 ORCA
```

(sec:quickstartguide.running)=
# 运行 ORCA

在 Windows 下，请在命令提示符中调用程序。请确保 PATH 变量包含 ORCA 可执行文件所在目录。

```sh
orca orca.inp > orca.out
```

在基于 UNIX 的操作系统中，可使用以下命令。同样，请确保 PATH 变量包含 ORCA 可执行文件所在目录。

```sh
orca orca.inp >& orca.out &
```

程序将输出写入标准输出（*stdout*）和标准错误（*stderr*），因此本例将输出重定向到 *orca.out* 文件。*orca.inp* 是一个自由格式的 ASCII 文件，用于描述计算输入。程序会生成若干 *orca.x.tmp* 文件和一个 *orca.gbw* 文件。"\*.gbw" 文件以二进制形式保存本次计算的概要。GBW 是 Geometry-Basis-Wavefunction（几何结构、基组、波函数）的缩写。文件中主要保存这三类信息以及计算标志。重新启动 SCF 计算，或以本次计算的轨道为输入启动其他计算时，都需要这个文件。"\*.tmp" 是临时文件，保存计算中用作中间量的积分、Fock 矩阵等。程序正常退出时会删除所有这些临时文件。如果程序崩溃，则需要手动删除它们（Unix 下使用 `rm orca*.tmp`，Windows 下使用 `del orca*.tmp`）。若要在程序写入输出文件的同时查看其内容，可在 Unix 下使用以下命令：

```sh
tail -f orca.out
```

其中 -f 选项用于持续查看计算进展。在 Windows 下，可以另开一个命令窗口并使用以下命令：

```bat
type orca.out
type orca.out |more
```

也可以将输出复制到另一个文件，再用任意文本编辑器查看副本。

```bat
copy orca.out temp.out
edit temp.out
```

不能直接执行 `edit orca.out`，因为这会导致文件共享冲突。


(sec:quickstartguide.running.example)=
## 一个简单示例

ORCA 的一大优点是输入文件结构简单，使用任何简单的文本编辑器即可创建。只需创建一个扩展名为 `.inp` 的文件（例如 `orca.inp`），再填入计算所需的信息。最基本的输入文件如下：

```orca
! Method

*xyz Charge Multiplicity
Atom1   X1  Y1  Y1
Atom2   X2  Y2  Y2
*
```

首先，在以感叹号开头的*简单输入行*中指定要使用的量子力学方法。然后定义分子结构、净电荷及自旋多重度（M = 2S+1）。本例采用 XYZ 格式的笛卡尔坐标，单位为埃。坐标块必须以 `*` 结束。

下面以中性单重态氢分子为例，采用 Hartree-Fock 理论和 def2-SVP 基组：

```orca
! HF def2-SVP

*XYZ 0 1
H   0  0  0
H   0.74  0  0
*
```

ORCA 输入文件语法详见 {ref}`sec:essentials.input`。{ref}`sec:quickstartguide.hellowater` 将带您完成首次 ORCA 计算。
