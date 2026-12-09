(sec:essentialelements.parallel)=
# 并行运行与多进程运行 

ORCA 的大多数主要模块都能以并行或多进程模式运行。Linux、Mac 和 Windows 平台均有并行版本，使用 [OpenMPI（MPI 的开源实现）](https://www.open-mpi.org/) 或 Microsoft MPI（仅限 Windows）。在并行模式下，各进程协同执行任务，通过 MPI 交换结果并同步执行。多进程模式也使用多个进程，但各进程独立工作，彼此不知道，也无须知道其他进程正在做什么。最新版 ORCA 甚至可以结合使用这两种模式。详见 {ref}`sec:essentialelements.parallel.hints.multiprocess` 中的说明。

要以并行（或多进程）模式运行，可在输入文件中使用
   ```orca
   ! PAL4  # everything from PAL2 to PAL8 and Pal16, Pal32, Pal64 is recognized
   ```
   或 
   ```orca
   %pal nprocs 4 end # any number (positive integer)
   ```
如果计算机上已正确安装 MPI 库，运行并行版 ORCA 很简单：只需在输入文件中指定并行进程数，然后调用串行版 ORCA（务必使用完整路径！）。ORCA 的并行模块由串行 ORCA 驱动程序启动。例如，驱动程序在输入文件中发现 `PAL4` 或 `%pal nprocs 4 end` 时，就会启动并行模块而非串行模块。
:::{warning}
切勿使用 mpirun 启动 ORCA 驱动程序！
:::
（成功并行运行 ORCA 的其他注意事项见 {ref}`sec:essentialelements.parallel.hints`。）

(sec:essentialelements.parallel.calling)=
## 并行模块与多进程模块
以下模块和实用程序目前支持并行或多进程模式：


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
（所有模块的完整列表及其功能说明见 {ref}`sec:programs.general`。）

从并行效率来看，RI-DFT 使用最多约 16 个处理器较为合适，杂化 DFT 和 Hartree-Fock 则可适当增加处理器数。再增加处理器，额外开销就会变得显著，并行效率随之下降。耦合簇计算通常至少在 8 个处理器以内有良好的扩展性，使用 16 个处理器也值得尝试。 

### 支持多进程运行的模块
:::{list-table}
* - 数值梯度、数值频率、泛频与组合频带
* - VPT2
* - NEB（弹性带法，Nudged Elastic Band）
* - GOAT（全局优化算法）
:::

对于数值频率或数值梯度计算，宜将 nprocs 设为（6\*原子数）的 4 倍或 8 倍。对于较大体系的 VPT2 计算，如果每个位移使用多个进程，甚至可以尝试将进程数设为（6\*原子数）的 16 倍。（此类计算的注意事项见 {ref}`sec:essentialelements.parallel.hints`。）


:::{note}
实现并行化并不容易，可用的协议很多，在不同机器上的表现也各不相同。我们无法为每个平台提供支持，敬请理解。我们尽力让用户无须关心并行化细节，并为多种平台提供可执行文件，但无法保证它们在所有系统上都能正常运行。版本详情见下载说明。
:::


(sec:essentialelements.parallel.hints)=
## 并行版 ORCA 使用提示

讨论论坛中的许多问题都涉及并行版 ORCA。我们无法为全球每台并行计算机提供一对一支持，敬请理解。请尽量与本地系统管理员一起解决技术问题。以下说明并行版的特点、由此可能产生的问题及其处理方法：


(sec:essentialelements.parallel.hints.singlenode)=
### 单节点运行

1. 并行版 ORCA 在 Linux 和 Mac 上仅支持 OpenMPI，在 Windows 上仅支持 MS-MPI。各平台适用的 OpenMPI 版本见下载说明。

   OpenMPI 有多种配置方式，此处无法逐一介绍。所有选项的详细说明见 <http://www.open-mpi.org>。

2. 请注意，OpenMPI 版采用动态链接，因此运行时需要 OpenMPI 库和其他几个标准库！如果要在自己的计算机上编译 MPI，还需要 Fortran 编译器，因为 `mpirun` 将包含 Fortran 绑定。

   （请记得设置 `PATH` 和 `LD_LIBRARY_PATH`，使其分别指向 mpirun 和 MPI 库所在的目录。）

3. 许多问题源于 ORCA 找不到其并行可执行文件。为避免这一问题，务必使用完整路径调用 ORCA。最简单稳妥的做法是将 ORCA 可执行文件所在的目录加入 `$PATH`，然后按以下方式启动计算： 
   ```sh
   - interactively: 
     start orca with full path: "/mypath_orca_executables/orca MyMol.inp"
   - batch : 
     set your path: `export PATH=/mypath_orca_executables:$PATH` (for bash) then 
     start orca with full path: "$PATH/orca $jobname.inp"
   ```
   这看似多余，但运行并行计算时务必使用完整路径调用 ORCA！否则，ORCA 将找不到并行可执行文件。

4. 建议在本地临时工作目录（例如 `/tmp1` 或 `/usr/local`，不要使用通过 NFS 挂载的目录）中运行 orca，每次运行时新建目录，以免与上次运行遗留的文件混淆。

5. 使用封装脚本通常很方便。脚本应执行以下操作：

   ```orca
   - set the path
   - create local scratch directories
   - copy input files to the scratch directory
   - start orca
   - save your results
   - remove the scratch directory
   ```
   
   后文第 13 项给出了并行版 ORCA 的一个基本作业提交脚本示例，适用于 Apple Mac OS X 上的 Torque/PBS 队列系统：

6. 并行版 ORCA 区分以下磁盘访问情形：

   1. 各进程使用自己的私有临时工作目录，其他进程看不到其中的数据。对应的输出提示为 **"working on local scratch directories"**。
   2. 所有进程使用同一个临时工作目录（各进程均可访问全部文件数据）。ORCA 会区分以下两种情况： 
      * 所有进程位于同一节点，提示为 **"working on a common directory"**。 
      * 各进程分布在多个节点上，但访问同一个共享文件系统。输出标记为 **"working on a shared directory"**。
   3. 至少有 2 组进程使用不同的临时工作目录，其中至少一组包含多于 1 个进程。输出标记为 **"working on distributed directories"**。

   并行版 ORCA 会自动识别实际情况，并据此处理 I/O。如果 ORCA 报告的磁盘可用情况与预期不符，请检查可用节点数和/或进程分配方式（fill_up/round_robin）。

7. 要向 mpirun 传递额外的 MPI 参数，可将这些参数附加到 ORCA 调用命令末尾，并将所有参数括在同一对引号中：

   ```sh
   /mypath_orca_executables/orca MyMol.inp "--bind-to none"
   ```
   -- 或 -- 对于多个参数
   ```sh
   /mypath_orca_executables/orca MyMol.inp "--bind-to none --verbose"
   ```

(sec:essentialelements.parallel.hints.multiplenodes)=
### 多节点运行与远程执行

1. 如果输入文件名为“`MyMol.inp`”，且并行版 ORCA 在运行目录中找到名为“`MyMol.nodes`”的文件，就会在该文件列出的节点上启动进程。可按标准 OpenMPI machinefile 语法在此文件中指定节点，将其用作主机文件。 

   ```orca
   node1 cpu=2
   node2 cpu=2
   ```
   或
   ```orca
   node1
   node1
   node2
   node2
   ```

   如果只在一台计算机上运行并行版 ORCA，无须提供节点文件，也无须启用 rsh/ssh 访问，因为此时只需通过 fork 创建进程！如果通过队列系统启动 ORCA，同样无须提供节点文件，队列系统会自行处理。

2. 如果参与计算的各节点上 ORCA 环境变量的设置不一致，建议导出这些变量。为此，可在调用 ORCA 时向 mpirun 传递以下附加参数：

   ```sh
   /mypath_orca_executables/orca MyMol.inp "-x LD_LIBRARY_PATH -x PATH"
    ```

3. OpenMPI 要求设置 PATH 环境变量，以便在远程节点上找到可执行文件。由于不一定能相应修改启动脚本，OpenMPI 提供了附加选项“`--prefix`”。使用该选项调用 ORCA 并为并行模块指定多个进程时，命令形式如下：
    ```
    /mypath_orca_executables/orca MyMol.inp "--prefix /my-openmpi-folder"
    /mypath_orca_executables/orca MyMol.inp "--prefix /my-openmpi-folder --machinefile MyMol.nodes" (if not started via queueing system)
    ```
    由于 ORCA 采用动态链接，还需指定 ORCA 库的位置，方法如下：
    ```
    /mypath_orca_executables/orca MyMol.inp "--prefix /my-openmpi-folder --machinefile MyMol.nodes -x LD_LIBRARY_PATH"
    ```

(sec:essentialelements.parallel.hints.multiprocess)=
### 多进程计算

1. 关于多进程数值计算（频率、梯度、（混合）Hessian）、VPT2、NEB 和 GOAT，还需说明一点：\
    执行这些计算的进程彼此独立，通常完全异步运行。数值计算启动的进程数与先前为并行部分指定的进程数相同，所用节点也相同。如果计算跨多个节点运行，必须将环境变量 `RSH_COMMAND` 设为“`rsh`”或“`ssh`”。若未定义 `RSH_COMMAND`，ORCA 将中止运行，以免多节点作业的全部进程都启动在主节点上。

2. 应多位用户的要求，NumCalc 的“并行化”方式现已更加灵活。此前，ORCA 同时启动 nprocs 个位移计算，每个位移只用一个进程。现在，用户可以指定由多少个进程共同计算一个位移。

    为此，新增了一个与 nprocs 配合使用的关键词：

    ```orca
    %pal nprocs       32 # or nprocs_world - total number of parallel processes
         nprocs_group  4 #                 - number of parallel processes per sub-task
         end
    ```

    采用此设置时，ORCA 共使用 32 个进程，每 4 个进程共同计算一个位移，因此可同时计算 8 个位移。以下方法可受益于这一新功能： 
    - 所有 NumCalc 方法，例如 NumGrad、NumFreq、VPT2、Overtones、NEB 和 GOAT。
    - 解析 Hessian 矩阵的并行计算。对于规模很大的计算，这一功能可显著提高并行性能。

    强烈建议将 nprocs_group 设为 nprocs_world 的整数因子！

    为便于使用，可通过简单输入关键词选用几种预设的进程分组方式：
    ```orca
    !PAL4(2x2)  # 2 groups a 2 workers
    !PAL8(4x2)  # 4 groups a 2 workers
    !PAL8(2x4)  # ...
    !PAL16(4x4)
    !PAL32(8x4)
    !PAL32(4x8)
    !PAL64(8x8)
    ```
    :::{tip}
    从 v1.8 系列开始，mpirun 会自动绑定进程。对于 NumCalc，这可能导致所有位移计算都在同一组处理器核心上运行，使性能严重下降。可用以下方法规避这一问题：

    - 可将 `bind-to none` 作为附加 MPI 参数传给 ORCA，以关闭自动绑定。 
    - 也可通过环境设置关闭绑定：`OMPI_MCA_hwloc_base_binding_policy none`。
    - 效率最高的办法是使用资源管理器（如 SLURM、PBS 等），并确保构建 Open MPI 时已启用对该管理器的支持。资源管理器会把各作业分配到不同的核心上，这样既可获得绑定带来的性能收益，又可避免多个计算争用相同的核心。
    :::

    :::{note}
    如果系统管理策略禁止通过 rsh/ssh 连接其他计算节点，就无法在 NumCalc 运行期间并行执行子计算。这会影响 NEB、GOAT、VPT2、倍频带与组合频带计算，以及数值频率和数值梯度计算。
    :::


4. 启动 ORCA 的封装脚本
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
   
   echo "Job started from ${PBS_O_HOST}, running on $(hostname) in $tdir using 
   $(which orca)" > $log
   file
   =orca $1 1>>$logfile 2>&1
   
   cp ^(*.(inp|tmp*))  $PBS_O_WORKDIR/
   rm -rf $tdir
   
   EOF

   qsub -j oe -o ${b}.job.out ${b}.job
   ```
