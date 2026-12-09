(sec:essentials.parallel)=
```{index} 并行运行, 多进程运行
```
# 并行运行与多进程运行

ORCA 的大多数主要模块都可以并行运行或以多进程模式运行。Linux、Mac 和 Windows 平台均有并行版本，使用 [OpenMPI（开源 MPI 实现）](https://www.open-mpi.org/) 或 Microsoft MPI（仅限 Windows）。并行执行时，各进程通过 MPI 交换结果并同步执行任务。多进程模式也使用多个进程，但各进程独立工作，无需知道其他进程正在执行什么任务。最新版 ORCA 还可以结合这两种模式。详见 {ref}`sec:essentials.parallel.hints.multiprocess` 中的说明。

可在输入文件中使用简单输入关键词 `!Pal<n>` 请求并行（或多进程）执行，其中 $n \geq 2$：

```orca
!PAL4
```

也可在 `%pal` 块中设置 `NProcs`：

```orca
%pal
  NProcs 4
end
```

只要计算机上已正确安装 MPI 库，运行并行版 ORCA 就很简单。只需在输入文件中指定并行进程数，然后用完整路径调用（串行的）ORCA。各并行模块由串行 ORCA 驱动程序启动。例如，若驱动程序在输入中发现 `PAL4` 或 `%pal NProcs 4 end`，就会启动相应的并行模块，而非串行模块。

:::{warning}
切勿使用 `mpirun` 启动 ORCA 驱动程序！
:::

成功并行运行 ORCA 还需注意的其他事项见 {ref}`sec:essentials.parallel.hints`。

(sec:essentials.parallel.calling)=
```{index} 并行模块, 多进程模块
```
## 并行模块与多进程模块

下列模块和实用程序目前支持并行执行或多进程模式。

(sec:essentials.parallel.calling.parallelmodules)=
### 支持并行运行的模块

:::{list-table}
* - AUTOCI（所有方法）
* - CASSCF / NEVPT2 / CASPT2 / CASSCFRESP
* - CIPSI
* - CIS/TDDFT / CISRESP
* - EDA
* - GRAD
* - GUESS
* - LEANSCF
* - MAGRELAX
* - MCRPA
* - MDCI（正则方法和 DLPNO 方法）
* - MM
* - MP2 和 RI-MP2（含梯度）
* - MRCI
* - PC
* - PLOT
* - PNMR
* - POP
* - PROP
* - PROPINT
* - REL
* - ROCIS
* - SCFGRAD
* - SCFRESP（含 SCFHessian）
* - STARTUP
* - VPOT
:::

全部模块及其功能说明见 {ref}`sec:orcaarchitecture.components.components`。

从并行效率来看，RI-DFT 使用最多约 16 个处理器较为合适，杂化 DFT 和 Hartree-Fock 则可适当增加处理器数。再增加处理器，额外开销就会变得显著，并行效率随之下降。耦合簇计算通常至少在 8 个处理器以内有良好的扩展性，使用 16 个处理器也值得尝试。

(sec:essentials.parallel.calling.multiprocessmodules)=
### 支持多进程运行的模块

:::{list-table}
* - 数值梯度、数值频率、泛频与组合频带
* - VPT2
* - NEB（弹性带法，Nudged Elastic Band）
* - GOAT（全局优化算法）
:::

对于数值频率或梯度计算，可将进程总数取为以下乘积：`NProcs = 4` 或 `8` 乘以 `6*Number of Atoms`。若每个位移使用多个进程，对于较大体系的 VPT2 计算，甚至可尝试 `16` 乘以 `6*Number of Atoms`。这类计算的注意事项见 {ref}`sec:essentials.parallel.hints`。

:::{note}
实现并行计算并不容易。可选的通信协议很多，同一协议在不同机器上的表现也会不同。我们无法为每一种平台都提供支持。我们尽力让用户无需关注并行实现细节，并为多种平台提供可执行文件，但无法保证它们始终适用于每一套系统。具体版本请参阅下载说明。
:::

(sec:essentials.parallel.hints)=
## 并行版 ORCA 使用提示

讨论论坛中的许多问题都与并行版 ORCA 有关。我们无法为世界上每一台并行计算机提供一对一支持，请尽量与本地系统管理员共同解决技术问题。下面说明并行版的特点、可能出现的问题及其处理方法。

(sec:essentials.parallel.hints.singlenode)=
```{index} 单节点运行
```
### 单节点运行

1. 并行版 ORCA 仅支持 OpenMPI（Linux 和 Mac）或 MS-MPI（Windows）。各平台所需的 OpenMPI 版本请参阅下载说明。

   OpenMPI 有多种配置方式，此处无法逐一介绍。所有选项的详细说明见 <http://www.open-mpi.org>。

2. 使用 OpenMPI 的版本采用动态链接，运行时需要 OpenMPI 库及其他若干标准库。若要在本机自行编译 MPI，还需要 Fortran 编译器，因为 `mpirun` 将包含 Fortran 语言绑定。

   请将 `mpirun` 所在目录加入 `PATH`，将 MPI 库所在目录加入 `LD_LIBRARY_PATH`。

3. 许多问题源于 ORCA 找不到并行模块的可执行文件。为避免此问题，务必使用完整路径调用 ORCA。最简单稳妥的办法是将 ORCA 可执行文件所在目录加入 `$PATH`，然后按如下方式启动计算：

   ```sh
   # interactively:
   /mypath_orca_executables/orca MyMol.inp

   # batch:
   export PATH=/mypath_orca_executables:$PATH
   /mypath_orca_executables/orca $jobname.inp
   ```

   这看似多余，但运行并行计算时，使用完整路径调用 ORCA 确实很重要，否则程序将无法找到并行模块的可执行文件。

4. 建议在本地临时工作目录（例如 `/tmp1` 或 `/usr/local`，应避免 NFS 挂载目录）运行 ORCA，并为每次运行新建工作目录，以免与上次运行的遗留文件混淆。

5. 使用封装脚本通常很方便。脚本应执行以下操作：

   ```text
   - 设置路径
   - 创建本地临时工作目录
   - 将输入文件复制到临时工作目录
   - 启动 ORCA
   - 保存结果
   - 移除临时工作目录
   ```

   本节稍后给出一个并行版 ORCA 提交脚本的基本示例，适用于 Apple Mac OS X 上的 Torque/PBS 队列系统。

6. 并行版 ORCA 区分以下磁盘访问情形：

   1. 各进程使用自己的私有临时工作目录，其他进程看不到其中的数据。对应的输出提示为 **"working on local scratch directories"**。
   2. 所有进程使用同一个临时工作目录，均可访问其中的全部文件数据。ORCA 进一步区分两种情况：
      * 所有进程位于同一节点，提示为 **"working on a common directory"**。
      * 各进程分布在多个节点，但访问共享文件系统，提示为 **"working on a shared directory"**。
   3. 至少有 2 组进程使用不同的临时工作目录，且至少一组含有多个进程，提示为 **"working on distributed directories"**。

   并行版 ORCA 会自动识别上述情况，并据此处理 I/O。若程序报告的磁盘访问方式与预期不符，请检查可用节点数或进程分布策略（`fill_up` / `round_robin`），或同时检查两者。

7. 要向 `mpirun` 传递额外的 MPI 参数，可将这些参数附加到 ORCA 调用命令中。所有附加参数须放在同一对引号内：

   ```sh
   /mypath_orca_executables/orca MyMol.inp "--bind-to none"
   ```

   传递多个参数时可写为：

   ```sh
   /mypath_orca_executables/orca MyMol.inp "--bind-to none --verbose"
   ```

(sec:essentials.parallel.hints.multiplenodes)=
```{index} 多节点运行
```
### 多节点运行与远程执行

1. 若输入文件为 `MyMol.inp`，且运行目录中存在名为 `MyMol.nodes` 的文件，并行版 ORCA 会在其中列出的节点上启动进程。可将此文件用作指定节点的 machinefile，沿用 OpenMPI 的标准 machinefile 格式。

   ```text
   node1 cpu=2
   node2 cpu=2
   ```

   或写为：

   ```text
   node1
   node1
   node2
   node2
   ```

   若只在一台计算机上运行并行版 ORCA，无需提供节点文件，也无需启用 `rsh`/`ssh` 访问，因为此时程序直接派生进程。在队列系统中启动 ORCA 时也无需提供节点文件，队列系统会负责处理。

2. 若各计算节点上的 ORCA 环境变量设置不一致，宜显式导出这些变量。可在调用 ORCA 时向 `mpirun` 传递以下附加参数：

   ```sh
   /mypath_orca_executables/orca MyMol.inp "-x LD_LIBRARY_PATH -x PATH"
   ```

3. OpenMPI 依靠 `PATH` 环境变量在远程节点上查找可执行文件。由于并非总能修改启动脚本来设置该变量，OpenMPI 还提供了 `--prefix` 选项。调用 ORCA 并请求使用多个进程运行并行模块时，可采用如下命令：

   ```sh
   /mypath_orca_executables/orca MyMol.inp "--prefix /my-openmpi-folder"
   /mypath_orca_executables/orca MyMol.inp "--prefix /my-openmpi-folder --machinefile MyMol.nodes"
   ```

   上述命令适用于未通过队列系统启动的情形。

   ORCA 采用动态链接，因此还需知道 ORCA 库的位置。可按如下方式传递这一信息：

   ```sh
   /mypath_orca_executables/orca MyMol.inp "--prefix /my-openmpi-folder --machinefile MyMol.nodes -x LD_LIBRARY_PATH"
   ```

(sec:essentials.parallel.hints.multiprocess)=
```{index} 多进程计算
```
### 多进程计算

1. 关于多进程数值计算（频率、梯度、Hessian 矩阵或混合 Hessian 矩阵），以及 VPT2、NEB 和 GOAT，还有以下说明：

   执行这些计算的各进程彼此独立，通常完全异步。数值计算启动的进程数与先前分配给并行部分的进程数相同，使用的节点也相同。如果计算跨多个节点，须将环境变量 `RSH_COMMAND` 设为 `rsh` 或 `ssh`。若未定义 `RSH_COMMAND`，ORCA 将中止，以免多节点作业的所有进程都在主节点上启动。

2. NumCalc 的并行实现提供了更灵活的进程分配方式。过去 ORCA 会同时启动 `NProcs` 个位移计算，每个位移只用一个进程；现在用户可以在 `%pal` 块中增设 `NProcs_Group`，指定多少个进程共同处理一个位移。

   与 `NProcs` 配合使用的新关键词如下：

   ```orca
   %pal
     NProcs       32 # or NProcs_World - total number of parallel processes
     NProcs_Group  4 #                 - number of parallel processes per sub-task
   end
   ```

   此设置共使用 32 个进程，每 4 个进程共同处理一个位移，因此可以同时计算 8 个位移。

   下列方法可受益于这一功能：
   - 所有 NumCalc 方法：NumGrad、NumFreq、VPT2、泛频、NEB 和 GOAT。
   - 解析（并行）Hessian 矩阵计算；对于规模很大的计算，并行性能可显著提高。

   强烈建议选取能整除 `NProcs` 的正整数作为 `NProcs_Group`。

   也可使用更简便灵活的简单输入关键词 `!PAL<n>(<i>x<j>)`，其中 $n \geq 2$、$i,j \geq 1$、$n = i \times j$。示例如下。

   ```orca
   !PAL4(2x2)   # 2 groups of 2 workers
   !PAL8(4x2)   # 4 groups of 2 workers
   !PAL8(2x4)   # ...
   !PAL16(4x4)
   !PAL32(8x4)
   !PAL32(4x8)
   !PAL64(8x8)
   ```

   :::{tip}
   从 v1.8 系列开始，`mpirun` 会自动绑定进程。对于 NumCalc，这可能导致所有位移计算都在同一组核心上运行，使性能严重下降。可采用以下办法：

   - 将 `--bind-to none` 作为附加 MPI 参数传给 ORCA，关闭自动绑定。
   - 也可通过环境设置关闭绑定：`OMPI_MCA_hwloc_base_binding_policy none`。
   - 效率最高的办法是使用资源管理器（如 SLURM、PBS 等），并确保构建 Open MPI 时已启用对该管理器的支持。资源管理器会把各作业分配到不同的核心上，这样既可获得绑定带来的性能收益，又可避免多个计算争用相同的核心。
   :::

   :::{note}
   若系统管理策略不允许通过 `rsh`/`ssh` 连接其他计算节点，就无法在 NumCalc 运行中使用并行子计算。这会影响 NEB、GOAT、VPT2、泛频与组合频带，以及数值频率和数值梯度计算。
   :::

3. 启动 ORCA 的封装脚本

   ```zsh
   #!/bin/zsh

   setopt EXTENDED_GLOB
   setopt NULL_GLOB
   #export MKL_NUM_THREADS=1

   b=${1:r}

   #get number of procs.... close your eyes... (it really works!)
   if [[ ${$(grep -e '^!' $1):u} == !*(#b)PAL(<0-9>##)* ]]; then
     nprocs=$match
     let "nodes=nprocs"
   elif [[ ${(j: :) $(grep -v '^#' $1):u} == *%(#b)PAL*NPROCS' '#(<0-9>##)* ]]; then
     nprocs=$match
     let "nodes=nprocs"
   fi

   cat > ${b}.job <<EOF
   #!/bin/zsh
   #PBS -l nodes=1:ppn=${nodes:=1}
   #PBS -S /bin/zsh
   #PBS -l walltime=8760:00:00

   setopt EXTENDED_GLOB
   setopt NULL_GLOB
   export PATH=$PBS_O_PATH

   logfile=$PBS_O_WORKDIR/${b}.log
   tdir=$(mktemp -d /Volumes/scratch/$USER/${b}__XXXXXX)

   trap '
   echo "Job terminated from outer space!" >> $logfile
   rm -rf $tdir
   exit
   ' TERM

   cp $PBS_O_WORKDIR/$1 $tdir
   foreach f ($PBS_O_WORKDIR/*.gbw $PBS_O_WORKDIR/*.pot) { cp $f $tdir }
   cd $tdir

   echo "Job started from ${PBS_O_HOST}, running on $(hostname) in $tdir using $(which orca)" > $logfile
   orca $1 1>>$logfile 2>&1

   cp ^(*.(inp|tmp*)) $PBS_O_WORKDIR/
   rm -rf $tdir

   EOF

   qsub -j oe -o ${b}.job.out ${b}.job
   ```

(sec:essentials.parallel.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.70}
:::
(tab:essentials.parallel.keywords.simple)=
:::{flat-table} 与并行及多进程运行有关的简单输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 说明

* - `PAL<n>`
  - 请求 n 个并行进程。$n \geq 2$。

* - `PAL<n>(<i>x<j>)`
  - 运行 $i$ 组进程，每组含 $j$ 个工作进程。$n \geq 2$，$i,j \geq 1$，$n = i \times j$
:::

:::{tabularcolumns} \Y{0.28}\Y{0.22}\Y{0.50}
:::
(tab:essentials.parallel.keywords.block)=
:::{flat-table} `%pal` 块中与并行及多进程运行有关的输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `NProcs`
  - `<int>`
  - 并行进程总数

* - `NProcs_World`
  - `<int>`
  - 指定并行进程总数的别名

* - `NProcs_Group`
  - `<int>`
  - NumCalc 分组运行时分配给每个子任务的并行进程数

:::
