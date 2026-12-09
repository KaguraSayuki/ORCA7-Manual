# ORCA 7.0 与 6.1.1 中文手册

| 中文网页版 | 源稿 | 其他格式 |
| --- | --- | --- |
| [ORCA 7.0 阅读与搜索](https://kagurasayuki.github.io/ORCA7-Manual/) | [7.0 MyST](zh/) | [中文 PDF，1,752 页](https://github.com/KaguraSayuki/ORCA7-Manual/releases/download/v7.0-zh.1/orca7-zh.pdf) |
| [ORCA 6.1.1 阅读与搜索](https://kagurasayuki.github.io/ORCA7-Manual/6.1.1/) | [6.1.1 MyST](versions/6.1.1/zh/) | 网页版 |

两版均为非官方中文译本，各自提供全文搜索。正文顶部显示当前版本，另一版本有对应页面时可直接跳转；独有章节提供另一版首页入口。手机和桌面均可用右下角的「官方原文 ↗」在新标签页打开 FACCTs 当前小节。点击正文引文可跳至本版书目条目，再点「官方原文 ↗」可打开英文版的同一条文献。[FACCTs 6.1 手册](https://www.faccts.de/docs/orca/6.1/manual/)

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

## 构建 7.0 中文 PDF

在装有 Cairo 和 TeX Live 的环境中，从项目根目录运行以下命令。使用 Python 3.13 或更新版本，并确保 TeX 发行版提供 XeLaTeX、latexmk、upmendex、Fandol 和 GNU FreeFont。

```sh
python -m pip install -r tex/requirements.txt
python tex/build.py
```

生成的 PDF 和可编辑主文件分别位于 `build/latex/orca7-zh.pdf` 和 `build/latex/orca7-zh.tex`。若仅编辑已生成的 TeX，可在 `build/latex/` 中执行 `latexmk -xelatex orca7-zh.tex`。修订译文时请改动 `zh/` 下的源稿，以便网页版和 PDF 共用修改。

## GitHub Actions 构建

推送到 `main` 时，Actions 根据改动的文件选择工作流。两个工作流也可以在 Actions 页单独手动运行。

| 改动 | 自动运行 |
| --- | --- |
| 网页模板、CSS、JavaScript、原文锚点、网页配置或网页依赖 | Publish GitHub Pages，构建 HTML 并部署网站 |
| TeX 封面、印刷排版、PDF 构建脚本或 PDF 依赖 | Build Chinese PDF，用 XeLaTeX 编译并上传 `orca7-zh-pdf` 到此次运行的 Artifacts |
| 6.1.1 中文源稿、示例、图片或版本配置 | Publish GitHub Pages，构建并部署两版网页 |
| 7.0 中文正文、手册插图、共用 Sphinx 配置、共用依赖、参考文献或索引数据 | 两个工作流独立运行 |
| 仅修改 README | 跳过两项构建 |

## 引文与插图

6.1.1 的引文数据位于 `versions/6.1.1/conf/references.json`，书目共 824 条。两版分别使用自身的 `official-sections.json` 将本地章节和文献编号映射至 FACCTs 的原文锚点。

`tex/references.json` 保存 FACCTs 网页中原引用键组对应的文献编号、分节文献清单及总书目的 916 条记录。`tex/orca_references.py` 在 Sphinx 读取 MyST 时应用这些映射，保留文献题名、作者、编号和 DOI。插图按源文件中的相对路径访问；SVG 在生成 TeX 时转换为矢量 PDF。

已对照两份 PDF 核验 10 章、3 个附录、140 节、788 个小节以及 207 个图号和 310 个表号。另已抽查封面、章节首页、坐标表、光谱公式、插图、文献和索引的实际页面。
