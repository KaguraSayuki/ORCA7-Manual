(sec:preface.howtousethismanual)=
# 如何使用本手册

几十年来，ORCA 手册的内容不断扩充。每位开发者都尽力将 ORCA 的各项功能记录下来，力求解说清楚。从 ORCA 6.0 到 ORCA 6.1，本手册的结构经过了大幅调整。您眼前的这部手册凝聚了整个团队过去和现在的心血。我们希望它既能帮助理论基础尚浅的初学者入门，也能满足经验丰富的开发者的需求。

:::{admonition} 欢迎提出反馈意见
:class: note

我们在为 ORCA 6.1 首次重组手册时作了大量修改，希望借此改善手册的可读性和整体质量。这只是一个开始，欢迎通过 [ORCA 论坛](https://orcaforum.kofo.mpg.de/)提出建设性意见，帮助我们进一步完善手册。
:::

新版手册以[快速入门指南](../quickstartguide/index_quickstartguide.md)和[安装指南](sec:quickstartguide.installation)开篇，帮助各位读者上手。随后，我们概述进行常规计算所需掌握的 [ORCA 基础知识](../essentials/index_essentials.md)，
包括[如何组织输入文件](sec:essentials.coordinates)、有哪些[基组](sec:essentials.basisset)和算法可用等。接下来介绍可用于计算能量、结构和性质的[电子结构方法](../modelchemistries/index_modelchemistries.md)，从 [Hartree-Fock 方法](sec:modelchemistries.hftype)和[密度泛函理论（DFT）](sec:modelchemistries.dft)一直讲到高水平从头算方法。下一章讨论[结构与反应性](../structurereactivity/index_structurereactivity.md)，涵盖优化[几何结构](sec:structurereactivity.optimization)、寻找[过渡态](sec:structurereactivity.optimization.transitionstate)以及在各种条件下计算相对能量或相对自由能的方法。[分子光谱与性质](../spectroscopyproperties/index_spectroscopyproperties.md)一章介绍确定结构后可以计算的各类性质，从密度和波函数分析、基态与激发态性质，直至[磁圆二色性（MCD）](sec:spectroscopyproperties.mcd)等复杂的高阶性质。最后几章介绍处理复杂任务的重要功能，包括运行[分子动力学模拟](../moleculardynamics/index_moleculardynamics.md)、使用[多尺度方法](../multiscalesimulations/index_multiscalesimulations.md)，以及借助 [ORCA 编排自动化工作流](../workflowsautomation/index_workflowsautomation.md)，例如使用 [compound](sec:workflowsautomation.compound) 脚本语言。手册末尾还介绍了可用于后处理的重要[实用工具][utilities]，并提供了有关 [ORCA 架构](../orcaarchitecture/index_orcaarchitecture.md)的技术说明。

大多数小节先简述理论，列出参考文献，并通过简单示例帮助读者入门。关键词列表和进阶示例等详细内容通常安排在各节后半部分。

希望本手册对您有所帮助，也欢迎您到 [ORCA 论坛](https://orcaforum.kofo.mpg.de/)反馈意见。
