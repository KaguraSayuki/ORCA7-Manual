# ORCA 7.0 与 6.1.1 中文手册

| 中文网页版 | 源稿 | 其他格式 |
| --- | --- | --- |
| [ORCA 7.0 阅读与搜索](https://kagurasayuki.github.io/ORCA7-Manual/) | [7.0 MyST](zh/) | [中文 PDF，1,752 页](https://github.com/KaguraSayuki/ORCA7-Manual/releases/download/v7.0-zh.1/orca7-zh.pdf) |
| [ORCA 6.1.1 阅读与搜索](https://kagurasayuki.github.io/ORCA7-Manual/6.1.1/) | [6.1.1 MyST](versions/6.1.1/zh/) | [中文 PDF，1,497 页](https://github.com/KaguraSayuki/ORCA7-Manual/releases/download/v6.1.1-zh.1/orca6.1.1-zh.pdf) |

两版均为非官方中文译本，各自提供全文搜索。点击侧栏鲸鱼标识可返回本版首页，从推荐主题进入相应章节。侧栏底部可切换到另一版本的对应页面，独有章节则链接到另一版首页。「官方原文 ↗」位于桌面侧栏底部和手机顶栏，点击可在新标签页打开 FACCTs 当前小节。点击正文引文可跳至本版书目条目，再点「官方原文 ↗」可打开英文版的同一条文献。[FACCTs 6.1 手册](https://www.faccts.de/docs/orca/6.1/manual/)

Astra 根据 FACCTs 发布的 150 份英文 MyST 源文件翻译 7.0 版，排版参照 2026 年 12 月 8 日的 7.0 版英文 PDF（1,834 页）。中文版保留机构原名 Max-Planck-Institut für Kohlenforschung，沿用原版的章节、附录和文献编号。7.0 中英文 PDF 可按章节号、图表号和公式号对照。[FACCTs 官方手册](https://www.faccts.de/docs/orca/7.0/manual/)

6.1.1 作为备用版本，依据 FACCTs 6.1 系列手册的 140 份 MyST 文件整理，收录 6.1.1 专版序言和修订记录。与 7.0 英文原稿一致的段落沿用已有 Astra 译文，版本差异和其余段落由 Astra 根据 6.1.1 原文翻译。输入示例、公式和文献编号取自 6.1.1。[6.1.1 英文序言](https://www.faccts.de/docs/orca/6.1/manual/contents/preface/foreword.html)

## 本地预览网页版

使用 Python 3.13 或更新版本，在项目根目录运行以下命令，然后打开 <http://localhost:8000/>。两条 Sphinx 命令分别生成网站根目录和 `/6.1.1/`，两版使用各自的配置、搜索索引和 doctree 缓存。请保留仓库目录结构，使 6.1.1 的相对图片软链能在构建时解析。

```sh
python -m pip install -r tex/requirements-html.txt
python -m sphinx -b html -t html_only -c tex -d build/doctrees zh build/html
python -m sphinx -b html -t html_only -c versions/6.1.1/conf -d build/doctrees-6.1.1 versions/6.1.1/zh build/html/6.1.1
python -m http.server 8000 --directory build/html
```

## 构建中文 PDF

在装有 Cairo 和 TeX Live 的环境中，从项目根目录运行以下命令。使用 Python 3.13 或更新版本，并确保 TeX 发行版提供 XeLaTeX、latexmk、upmendex、Fandol 和 GNU FreeFont。

```sh
python -m pip install -r tex/requirements.txt
python tex/build.py --version 6.1.1
```

6.1.1 的 PDF 和可编辑主文件分别为 `build/latex-6.1.1/orca6.1.1-zh.pdf` 和 `build/latex-6.1.1/orca6.1.1-zh.tex`。构建 7.0 时运行 `python tex/build.py`，产物位于 `build/latex/`，主文件名为 `orca7-zh.tex`。修订译文时，分别编辑 `versions/6.1.1/zh/` 或 `zh/` 下的 MyST 源稿。

## GitHub Actions 构建

Pages、7.0 PDF 和 6.1.1 PDF 可分别在 Actions 页手动运行。推送到 `main` 时，工作流按改动范围触发。

| 改动 | 自动运行 |
| --- | --- |
| 网页模板、CSS、JavaScript、原文锚点或网页依赖 | Pages |
| 单一版本的正文、参考文献或共用网页与印刷的版本配置 | Pages 和该版 PDF |
| 6.1.1 专用印刷配置 | 6.1.1 PDF |
| 共用 TeX 封面、印刷排版、PDF 构建脚本或 PDF 依赖 | 两版 PDF |
| 共用的手册插图或 Sphinx 依赖 | Pages 和两版 PDF |
| 仅修改 README | 跳过构建 |

PDF 工作流用 XeLaTeX 编译，并将相应的 PDF 上传到该次运行的 Artifacts。

## 引文与插图

6.1.1 的引文数据位于 `versions/6.1.1/conf/references.json`，书目共 824 条。两版分别使用自身的 `official-sections.json` 将本地章节和文献编号映射至 FACCTs 的原文锚点。

`tex/references.json` 保存 FACCTs 网页中原引用键组对应的文献编号、分节文献清单及总书目的 916 条记录。`tex/orca_references.py` 在 Sphinx 读取 MyST 时应用这些映射，保留文献题名、作者、编号和 DOI。插图按源文件中的相对路径访问；SVG 在生成 TeX 时转换为矢量 PDF。

已对照两份 PDF 核验 10 章、3 个附录、140 节、788 个小节以及 207 个图号和 310 个表号。另已抽查封面、章节首页、坐标表、光谱公式、插图、文献和索引的实际页面。
