# ORCA 6.1.1 中文手册

```{image} images/ORCA_Logo_2.*
:alt: ORCA
:width: 80%
:align: center
```

**用于从头算、密度泛函和半经验计算的自洽场分子轨道程序包**

本译本对应 FACCTs 的 ORCA 6.1 系列英文手册，收录 6.1.1 版序言与修订记录。适合查阅仍使用 6.1.1 的计算与输入文件。

常用主题：[密度泛函理论（DFT）](contents/modelchemistries/DensityFunctionalTheory.md) · [局域相关与 DLPNO-CC](sec:modelchemistries.mdci.localcorrelation) · [构象搜索（GOAT）](contents/structurereactivity/goat.md)

*设计与科学指导*
**Frank Neese**\
*技术指导* **Frank Wennmohs**

Max-Planck-Institut für Kohlenforschung\
Kaiser-Wilhelm-Platz 1, 45470 Mülheim a. d. Ruhr, Germany\
`department-mts@kofo.mpg.de`


*参与贡献的人员*

*MPI für Kohlenforschung:*\
Ahmet Altun, Daniel Aravena, Michael Atanasov, Alexander A. Auer, Ute Becker,
Giovanni Bistoni, Markus Bursch, Dmytro Bykov, Marcos Casanova-Páez, Vijay G. Chilkuri, Pauline Colinet, Dipayan Datta,
Achintya Kumar Dutta, Nicolas Foglia, Dmitry Ganyushin,
Miquel Garcia-Rates, Tiago L. C. Gouveia, Yang Guo, Andreas Hansen, Ingolf Harden, Benjamin Helmich-Paris,
Lee Huntington, Róbert Izsák, Riya Kayal, Emily Kempfer, Christian Kollmar, Axel Koslowski,
Simone Kossmann, Lucas Lang, Marvin Lechner, Spencer Leger,
Dagmar Lenk, Dimitrios G. Liakos, Dimitrios Manganas,
Dimitrios A. Pantazis, Anastasios Papadopoulos, Taras Petrenko, Petra Pikulová,
Peter Pinski, Shashank V. Rao, Christoph Reimann, Marius Retegan,
Christoph Riplinger, Michael Roemelt, Masaaki Saitow,
Barbara Sandhöfer, Yorick L. A. Schmerwitz, Kantharuban Sivalingam,
Bernardo de Souza, Georgi L. Stoychev, Van Anh Tran, Willem Van den Heuvel, Zikuan Wang, Hang Xu

*FACCTs GmbH:*\
Markus Bursch, Nicolas Foglia, Miquel Garcia-Rates, Ingolf Harden, Hagen Neugebauer, Mustafa C. Ozdemir, Anastasios Papadopoulos, Christoph Plett, Christoph Riplinger, Bernardo de Souza, Georgi L. Stoychev

*其他机构*\
Vilhjálmur Åsgeirsson, Christoph Bannwarth, Giovanni Bistoni, Martin Brehm, Ronald Cardenas, Garnet Chan, Martina Colucci, Sebastian Ehlert, Marvin Friede, Lars Goerigk, Stefan Grimme, Waldemar Hujo, Mihály Kállay, Holger Kruse, Marcel Müller, Jiri Pittner, Philipp Pracht, Gianluca Regni, Liviu Ungur, Edward Valeev, Lukas Wittmann

*手册的其他贡献者*\
Wolfgang Schneider, Gregor Giesen, Johannes Grün

```{only} html
[下载 FACCTs 英文原版 PDF](https://www.faccts.de/docs/orca/6.1/manual/_static/pdf/orca.pdf)
```

<!--- FRONTMATTER --->
```{raw} latex
\frontmatter
```

<!--- PREFACE --->
```{toctree}
:caption: 前言
:maxdepth: 1
contents/preface/foreword
contents/preface/changes
contents/preface/howtocite
contents/preface/howtousethismanual
```

<!--- MAINMATTER --->
```{raw} latex
\mainmatter
```

```{toctree}
:caption: 正文
:maxdepth: 1
:numbered:
contents/quickstartguide/index_quickstartguide
contents/essentialelements/index_essentialelements
contents/modelchemistries/index_modelchemistries
contents/structurereactivity/index_structurereactivity
contents/spectroscopyproperties/index_spectroscopyproperties
contents/multiscalesimulations/index_multiscalesimulations
contents/moleculardynamics/index_moleculardynamics
contents/workflowsautomatization/index_workflowsautomatization
contents/utilitiesvisualization/index_utilitiesvisualization
contents/orcaarchitecture/index_orcaarchitecture
```

<!--- APPENDIX --->
```{raw} latex
\begin{appendix}
```

```{toctree}
:caption: 附录
:maxdepth: 1
:numbered:
contents/appendix/detailedchangelog
contents/appendix/public
contents/appendix/glossary
```

```{bibliography}
:filter: cited
```

```{raw} latex
\end{appendix}
```

```{eval-rst}
.. only:: html

   .. toctree::
      :caption: 参考文献与索引

      bibliography
      genindex
```


