(sec:essentials.gpu)=
```{index} GPU 加速
```
# GPU 加速

:::{important}
目前，GPU 加速仅适用于配备 Nvidia GPU 的 Linux 系统。
:::

ORCA 自 7.0 版起支持 GPU 加速。
以下各节概述运行这类计算所需的配置以及目前支持的计算类型。

(sec:essentials.gpu.setup)=
## GPU 配置

ORCA 链接了 GPU 计算所需的库，但其发行包不包含这些库。

ORCA 为 CUDA 12 和 CUDA 13 分别提供二进制程序。
若系统已安装 Nvidia GPU 驱动程序，可使用 `nvidia-smi` 查看硬件信息及驱动支持的 CUDA 版本。
请查看输出表头中的 `CUDA VERSION`。
若可自行选择，通常建议优先使用 CUDA 13，以获得比 CUDA 12 更好的性能。

下载相应的 ORCA 二进制程序前，请确认已安装所选 CUDA 版本所需的 Nvidia 库。

所需的 Nvidia 库如下（CUDA 12 和 13 任选其一）：
- cuEST v 0.3.0 或更高版本（须针对所选 CUDA 版本编译）
- CUDA Toolkit，至少包含以下库
   - CUDA Runtime
   - cuBLAS
   - cuSolver
   - cuSparse
   - nvrtc
   - nvJitLink

这些软件包的下载与安装说明见以下链接：
- cuEST https://developer.nvidia.com/cuda/cuda-x-libraries/cuest
- CUDA Toolkit https://developer.nvidia.com/cuda/toolkit

请按各软件包文档中的说明进行安装。
若这些库位于系统标准共享库目录之外，请在运行 ORCA 前将其所在目录加入 `LD_LIBRARY_PATH`（例如在作业提交脚本中设置）：

`export LD_LIBRARY_PATH=/opt/cuest/lib:/usr/local/cuda/lib64:{LD_LIBRARY_PATH}`

以上路径仅为示例，请以本机实际安装位置为准。

(sec:essentials.gpu.methods)=
## 支持 GPU 加速的方法


通常可在 `%method` 块中启用 GPU：

```orca
%method 
    UseGPU 	true
end
```

ORCA 7.0.0 支持以下计算：

- 在 SCF 方法中，仅使用 RIJK 的方法支持 GPU 加速，RIJ 方法不支持。
- RI-JK 近似下 J 和 K 的一阶解析梯度。

下面给出采用 PBE0 密度泛函方法的计算示例：

```orca
! PBE0 def2-SVP RI-JK 

%basis
AUXJK "def2/JKsmall"
end
%method 
UseGPU 	true
end
%pal nprocs 8 end
```

除指定方法关键词 `!PBE0` 和基组 `def2-SVP` 外，还须启用 `RI-JK`。
使用 RI-JK 近似时，须在 `%basis` 块中指定辅助基组。

GPU 可与基于 CPU 的 MPI 并行配合使用，并行设置可参照上例，也可使用更简便的 `PAL8` 关键词。
建议使用多个 CPU，因为在 ORCA 7.0.0 中，只有 Fock 矩阵中采用 RI 近似的 J 和 K 贡献在 GPU 上计算。

RI-JK 方法需要占用大量 GPU 显存来存储中间量，因此可处理的体系规模受显存容量限制。后续版本计划提供显存需求较低的直接法。

:::{warning}
长程分离杂化泛函可以设置 `UseGPU   true`，但所得能量有误。
进行长程分离杂化 DFT 计算时，请仅使用 CPU！
:::
