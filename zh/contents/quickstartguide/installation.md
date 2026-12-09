

(sec:quickstartguide.installation)=
# 安装
```{index} 安装
```
(sec:quickstartguide.installation.download)=
## 下载
```{index} 下载
```
ORCA 支持 Linux、MacOS 和 Windows。相应的安装程序可从 [ORCA 论坛](https://orcaforum.kofo.mpg.de/filebase/)下载（须注册）。

(sec:quickstartguide.installation.installation)=
## 安装步骤

在 Linux 和 MacOS 上，使用命令行安装程序最为方便。请下载 .run 文件，例如
`orca_6_1_0_linux_x86-64_shared_openmpi416.run`。打开终端，进入文件所在目录，执行以下命令以赋予文件执行权限：

`chmod a+x orca_6_1_0_linux_x86-64_shared_openmpi416.run`

随后即可执行该文件，例如：

`./orca_6_1_0_linux_x86-64_shared_openmpi416.run`

安装程序会将 ORCA 安装在用户目录下，并将 ORCA 所在目录加入搜索路径。*打开新窗口*后，即可按说明运行 ORCA。

安装程序还提供其他选项，可仅解包、交互式设置安装路径或通过选项指定路径：

```
  -i        : Set a different install path interactively
  -p <path> : Set a different install path
  -x        : Just extract
```

选项必须放在双连字符*之后*，例如：

`./orca_6_1_0_linux_x86-64_shared_openmpi416.run -- -p /my/home/orca/dir`

在 Windows 上，须先解压安装包 `Orca6.1.0.Win64.zip`，再双击 `Orca6.1.0.Win64.exe` 并按提示安装。选择 `typical` 安装时，仅复制 ORCA 的串行模块。如需同时安装并行模块，请选择 `Custom` 或 `Full`。默认安装目录为 `C:\Orca_6.1.0`，可按需另选文件夹。安装程序会相应设置所需的环境变量。

ORCA AUTOCI 可执行文件另以 2 个压缩包提供。`Orca6.1.0.Win64_autoci.zip` 包含串行模块，`Orca6.1.0.Win64_autoci_msmpi10.zip` 包含并行模块。请将压缩包解压到 ORCA 安装目录。

打开新的命令窗口后，即可按说明运行 ORCA。

:::{note}
可通过 Windows 的 `Apps & features`（应用和功能）卸载 ORCA 主模块，ORCA AUTOCI 模块则须手动删除。
:::

(sec:quickstartguide.installation.pathvariables)=
## 路径变量
```{index} 路径变量
```

安装 ORCA 时只会添加或修改必要的环境变量。

Linux 上的变更如下：
```
PATH	   : updated with the new orca installation directory
```

Windows 上的变更如下：

```
  PATH	   : modified with the new orca installation directory`
  ORCADIR  : created or modified with the new orca installation directory`
  XTBEXE   : created or replaced with the xtb module path`
```

:::{note}
环境变量的更改仅对新打开的命令窗口生效。
:::

(sec:quickstartguide.installation.xtb)=
## 如何安装 xtb 模块？

ORCA 的许多功能都与 xtb 模块有关。除 ORCA 的原生实现外，Grimme lab 的软件包也已集成到 ORCA 工作流程中，因此建议安装该软件包。自 ORCA 6 起，Linux 和 Windows 的 ORCA 安装包均附带 xtb 7.6.1。其可执行文件位于 ORCA 安装目录中（Linux）或该目录的子目录中（Windows）。

如需更新或使用其他版本，请从 [Grimme lab 的代码仓库](https://github.com/grimme-lab/xtb/releases/tag/)下载所需版本。在 Linux 上，将 xtb 二进制文件复制到 ORCA 目录并重命名为 `otool_xtb`。在 Windows 上，将 `XTBEXE` 变量设为 xtb 可执行文件本身的路径。

```
  set XTBEXE=<path>xtb.exe
```

