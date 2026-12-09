```{only} html
<span data-index="remove-from-meili" hidden></span>
```

(sec:preface.foreword)=
```{index} F. Neese 序
```
# 序言

(sec:preface.foreword.700)=
## 7.0.0 版

2025 年 6 月 17 日，我们发布了 ORCA 6.1，距今还不到 18 个月。此前，我们完成了规模空前的程序重写，并于 2024 年 7 月 1 日发布了 ORCA 6。当时我们承诺，新架构经过大幅精简，将使我们能够以前所未有的速度开发程序。ORCA 6.1 已经初步展现了这一变化。如今，随着 ORCA 7 问世，我想我们可以有把握地说，在 ORCA 6 上付出的巨大努力已经得到了回报。ORCA 7 的规模更大，功能也更全面。我们无比自豪地向大家推出这个版本。在我们看来，它的效率和功能都远超我们以往开发的任何版本。

自 ORCA 6 发布以来，ORCA 的用户群显著扩大。近几年来，注册学术用户数大致随时间呈二次增长，写作此文时已超过 150000 人。[FACCTs](https://www.faccts.de) 在商业市场同样取得了出色的成绩。已有 80 多家公司获得 ORCA 许可，其中包括制药、化工、材料和软件行业的一些龙头企业。约 30 年前，当我开始编写 ORCA 时，这些数字是我连想都不敢想的。
用户群体的热情给了我们巨大的动力，促使我们不断拓展量子化学乃至整个理论化学所能解决的问题范围。我们的目标是为用户提供易用、预测准确且性能处于前沿的工具。我们希望 ORCA 成为一座桥梁，一端是化学家、生物化学家、材料科学家和光谱学家等用户的实际工作，另一端是由物理学第一性原理支配的量子世界。尤其令人欣慰的是，有时一项计算不仅帮助我们理解实验结果，还催生了新的想法，最终启发了新的实验。
在 ORCA 7 中，我们继续大力改进底层计算架构，显著加快了许多日常计算化学任务，例如用密度泛函理论或相关波函数方法计算结构、能量、振动频率、光谱和反应路径。许多计算比以前快了 20–30%，有些甚至快了 50–60%。对于一个已经以高效率著称的程序，我们认为这是相当可观的进步。ORCA 7 的众多改进包括更快的积分计算、大幅增强的 RI-JK 架构、解析 RI-JK Hessian 矩阵、[RPAC](sec:modelchemistries.rpa)（以及 sigma 泛函）的高效实现，以及一种用于库仑项的线性标度近似（[COS-BUPO/J](sec:essentials.integralhandling.bubblepole)）。完整的新功能列表见更新日志。

ORCA 7 的一大亮点是 FACCTs 的 Bernardo de Souza 开发的 [SURFF](sec:modelchemistries.surff) 力场。SURFF 与 ORCA 紧密集成，兼具高精度和出色的计算效率，使我们能够处理含数百万个原子的体系。或许更令人兴奋的是，将 SURFF 与 ORCA 的其他功能结合使用还能开辟新的应用，例如与 [QM/MM](sec:multiscalesimulations.qmmm.orca)、[分子动力学](sec:moldyn)、[GOAT](sec:structurereactivity.goat)、[DOCKER](sec:structurereactivity.docker) 和 [SOLVATOR](sec:structurereactivity.solvator) 配合使用。

我们还投入了大量精力来提高 ORCA 的互操作性，进一步增强了 [JSON](sec:orca_2json) 接口、compound 功能和性质文件。此外，我们还为 ORCA 接入了若干令人振奋的外部成果，包括 Microsoft 的 [Skala](sec:modelchemistries.dft.skala) 泛函和 [NVIDIA 的 cuEST 库](sec:essentials.gpu)。借助后者，ORCA 已经能够在 NVIDIA GPU 上以极高的效率计算 Hartree-Fock 和 DFT 能量及梯度。当然，这只是序幕，今后的 ORCA 版本将更广泛地支持 GPU。

开发 ORCA 7 是一项艰巨的工程。为发布一个 ORCA 版本所付出的许多努力，用户很难直接看到。最让我高兴的是，尽管工作量如此之大，各团队依然乐在其中。能与这么多才华横溢、对这个项目满怀热情的人共事，我深感荣幸。我由衷感谢 Max-Planck-Institut für Kohlenforschung 和 FACCTs 开发团队的每位成员，以及世界各地众多的合作者。正是各位的才干、创造力、奉献精神，还有不可或缺的耐心，让 ORCA 7 成为了现实。

感谢 ORCA 社群的每一位成员，感谢大家对这个项目的忠实支持和始终如一的热情！希望各位在使用 ORCA 7 时，也能体会到我们开发它时的几分乐趣。我们最大的心愿，是它能帮助大家做出出色的科研成果。现在轮到你们了，尽情享用 ORCA 7 吧！


Frank Neese

谨代表 ORCA 开发团队

2026 年 12 月 4 日
