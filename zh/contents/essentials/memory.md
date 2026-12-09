(sec:essentials.memory)=
```{index} 内存, MaxCore
```
# 内存管理

ORCA 各种方法对内存的需求差异很大，其中基于波函数的方法通常需要大型临时数组。因此，各模块都有独立的变量控制其主要临时数组。由于这些模块不会同时运行，ORCA 提供了全局变量 `MaxCore`，为各模块指定相应的临时内存容量。`MaxCore` 的单位为**每个处理核心的兆字节数（MB）**。

```orca
%MaxCore 2000
```

此设置始终针对主要工作区，因此 **ORCA 实际占用的内存可能超过** `%MaxCore` 指定的值。建议仅分配可用物理内存的约 75-80%。ORCA 的默认值为 4096 MB，即 `%MaxCore 4096`，足以满足大多数 [DFT](sec:modelchemistries.dft) 计算。对于耦合簇计算，建议至少分配 8000 MB。一些内存密集型操作在分配的内存不足时耗时更长，另一些则会因 `MaxCore` 不足而直接中止。

对于某些方法，ORCA 会在计算初期估算所需内存。若估算值超过 `MaxCore`，ORCA 将中止运行。此时须增大输入文件中的 `MaxCore`，然后重新运行作业。此估算值对应单个处理核心。并行运行所需的总内存等于该估算值乘以并行进程数。

若 `MaxCore` 不足以继续计算，典型报错为 `Please increase MaxCore`。具体报错因方法而异，有时输出中可能没有相应提示。

```orca
Error  (ORCA_SCF): Not enough memory available!
                    Memory available for SCF calculation:          1.0 MB
                    Memory needed (estimated)           :          5.2 MB
       ====>        Please increase MaxCore to more than:          5.2 MB


Error (ORCA_SCF): ... aborting the run
```

要检查给定的 `MaxCore` 是否足以运行某个作业，可在 `%scf` 块内设置 `DryRun true`，让 ORCA 通过试运行估算内存需求。

```orca
%scf 
   DryRun true
end
```

采用此设置时，ORCA 会在打印所需内存的估算值后结束运行。若希望在条件允许时继续计算，同时查看预计内存用量，可按以下方式启用打印：

```orca
%scf
   Print[P_SCFMemInfo] 1 
end
```

(sec:essentials.stacksize)=
# 栈大小限制（取决于操作系统）
ORCA 的某些部分，尤其是开销较大的 AUTOCI 方法（如 FIC-MRCCSD），会在栈上分配较大的内存块。虽然仍为兆字节量级，但可能超出某些操作系统默认的栈大小限制（约 8 MB）。此时程序可能随机崩溃，且难以从打印输出中找到根本原因。栈大小限制因操作系统而异，用户可以解除该限制。例如，在 Linux 下可使用 `ulimit -s unlimited`。macOS 和 Windows 也有类似的处理办法。

