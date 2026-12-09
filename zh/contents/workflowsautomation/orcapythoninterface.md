(sec:workflowsautomation.opi)=
```{index} ORCA Python 接口, OPI
```
# ORCA Python 接口（OPI）

:::{important}
**有关 OPI 的完整介绍，请参阅 [OPI 文档](https://www.faccts.de/docs/opi/docs)、[OPI 的 GitHub 仓库](https://github.com/faccts/opi)及[介绍 OPI 的论文](https://doi.org/10.1021/acs.jctc.5c02141)。**

引用 OPI 时，请引用以下文献：

```{bibliography} ../../bibliography.bib
:list: enumerated
:filter: False

riplinger2026opi
```
:::

ORCA Python 接口（OPI）是一种多用途工具，可通过 Python 直接调用 ORCA 进行计算。OPI 库提供了众多函数和类，便于设置计算参数、执行各类 ORCA 计算并处理输出数据。OPI 已开源，可从 [GitHub](https://github.com/faccts/opi) 免费获取。详细安装说明和使用示例见官方 [OPI 文档](https://www.faccts.de/docs/opi/docs)。

:::{versionadded} 6.1.0
OPI 的首个版本随 ORCA 6.1 发布。OPI 的开源开发工作独立于 ORCA 软件本身进行管理。最新更新和变更请参阅 [OPI 的 GitHub 仓库](https://github.com/faccts/opi)和 [OPI 文档](https://www.faccts.de/docs/opi/docs)。
:::

(sec:workflowsautomation.opi.installation)=
## 安装

可直接从 PyPI 安装 OPI：

```orca
pip install orca-pi
```

也可从 GitHub 安装：

```orca
git clone https://github.com/faccts/opi.git
cd opi
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install .
```

为确保 OPI 正常运行，建议将其安装在 venv 虚拟环境中。更多说明见 [OPI 文档](https://www.faccts.de/docs/opi/docs)。


