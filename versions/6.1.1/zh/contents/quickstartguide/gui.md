```{index} 图形用户界面（GUI）
```

(sec:quickstartguide.gui)=
# 图形用户界面（GUI）

目前，ORCA 开发团队尚未开发原生图形用户界面（GUI）。不过，已有多款程序可用于创建 ORCA 输入文件、读取 ORCA 输出文件并将结果可视化。{numref}`tab:quickstartguide.gui.programlist` 简要介绍了其中一些实用程序，[ORCA 教程网站](https://www.faccts.de/docs/orca/6.0/tutorials/)上还提供了一些应用示例。

:::{warning}
上述程序均由 ORCA 团队以外的开发者编写，因此我们无法保证其各项功能均能正常使用。如遇问题或希望增加功能，请联系相应程序的开发者。
:::


:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.15}\Y{0.25}\Y{0.6}
:::
(tab:quickstartguide.gui.programlist)=
:::{flat-table} 可用作 ORCA 图形用户界面的部分程序。
:header-rows: 1
:class: longtable
:class: footnotesize

   * - 程序
     - 平台
     - 说明
   * - [Avogadro 2](https://two.avogadro.cc/index.html)
     - Windows、Linux、MacOS
     - 构建三维分子模型，创建 ORCA 输入文件，将 ORCA 输出结果可视化。
   * - [ChimeraX](https://www.cgl.ucsf.edu/chimerax/)
     - Windows、Linux、MacOS
     - 功能强大的可视化套件，可用于显示 ORCA 输出结果。[SEQCROW](https://github.com/QChASM/SEQCROW) 插件十分实用，可通过 `Tools/More`$\rightarrow$`Tools` 菜单下载。
   * - [Chemcraft](https://www.chemcraftprog.com/)
     - Windows、Linux
     - 构建三维分子模型，创建 ORCA 输入文件，将 ORCA 输出结果可视化。对于 Linux 用户，建议通过虚拟机运行 Windows 版。 
:::
:::{raw} latex
\endgroup
:::

:::{note}
针对 ORCA 增强的 Avogadro 1 版本未针对 ORCA 6 及后续版本继续开发或测试！建议试用 Avogadro 2。
:::