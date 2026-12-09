# 推荐主题

::::{grid} 1 1 2 4
:gutter: 3

:::{grid-item-card} DFT
:link: sec:modelchemistries.dft
:link-type: ref
:class-card: feature-card

![DFT](images/dft.svg)
:::

:::{grid-item-card} DLPNO-CC
:link: sec:modelchemistries.mdci.localcorrelation
:link-type: ref
:class-card: feature-card

![DLPNO-CC](images/dlpnoccsdt.svg)
:::

:::{grid-item-card} 构象异构体（GOAT）
:link: sec:structurereactivity.goat
:link-type: ref
:class-card: feature-card

![GOAT](images/goat.svg)
:::

:::{grid-item-card} SURFF
:link: sec:modelchemistries.surff
:link-type: ref
:class-card: feature-card

![SURFF](images/Surff.svg)
:::

::::

```{toctree}
:maxdepth: 2
:hidden:

html_versions
```

# ORCA 7.0 手册

```{image} images/ORCA_Logo_2.*
:alt: ORCA
:width: 80%
:align: center
```

**用于从头算、密度泛函和半经验计算的自洽场分子轨道程序包**

**7.0 版**

*程序设计与科学指导*
**Frank Neese**\
*技术指导* **Frank Wennmohs**

Max-Planck-Institut für Kohlenforschung\
Kaiser-Wilhelm-Platz 1, 45470 Mülheim a. d. Ruhr, Germany\
`department-mts@kofo.mpg.de`


*参与开发的人员*

*MPI für Kohlenforschung:*\
Ahmet Altun, Daniel Aravena, Michael Atanasov, Alexander A. Auer, Ute Becker,
Giovanni Bistoni, Markus Bursch, Dmytro Bykov, Marcos Casanova-Páez, Vijay G. Chilkuri, Pauline Colinet, Dipayan Datta,
Achintya Kumar Dutta, Nicolas Foglia, Dmitry Ganyushin,
Miquel Garcia-Rates, Tiago L. C. Gouveia, Yang Guo, Andreas Hansen, Ingolf Harden, Benjamin Helmich-Paris,
Lee Huntington, Róbert Izsák, Riya Kayal, Emily Kempfer, Christian Kollmar, Axel Koslowski,
Simone Kossmann, Lucas Lang, Marvin Lechner, Spencer Leger,
Dagmar Lenk, Dimitrios G. Liakos, Dimitrios Manganas, Soubhik Mondal,
Dimitrios A. Pantazis, Anastasios Papadopoulos, Taras Petrenko, Petra Pikulová,
Peter Pinski, Shashank V. Rao, Christoph Reimann, Marius Retegan,
Christoph Riplinger, Michael Roemelt, Masaaki Saitow,
Barbara Sandhöfer, Yorick L. A. Schmerwitz, Kantharuban Sivalingam,
Bernardo de Souza, Georgi L. Stoychev, Van Anh Tran, Mihkel Ugandi, Willem Van den Heuvel, Zikuan Wang, Hang Xu

*FACCTs GmbH:*\
Markus Bursch, Nicolas Foglia, Miquel Garcia-Rates, Ingolf Harden, Benjamin Helmich-Paris, Hagen Neugebauer, Mustafa C. Ozdemir, Anastasios Papadopoulos, Christoph Plett, Gianluca Regni, Christoph Riplinger, Bernardo de Souza, Pit Steinbach, Georgi L. Stoychev

*其他机构*\
Vilhjálmur Åsgeirsson, Christoph Bannwarth, Giovanni Bistoni, Martin Brehm, Ronald Cardenas, Garnet Chan, Martina Colucci, Sebastian Ehlert, Robin Feldmann (Reiher group), Marvin Friede, Lars Goerigk, Stefan Grimme, Waldemar Hujo, Mihály Kállay, Holger Kruse, Marcel Müller, Jiri Pittner, Philipp Pracht, Gianluca Regni, Kalman Szenes (Reiher group), Liviu Ungur, Edward Valeev, Lukas Wittmann

*其他参与手册编写的人员*\
Wolfgang Schneider, Gregor Giesen, Johannes Grün

```{only} html
<a href="https://orca-manual.mpi-muelheim.mpg.de/_static/pdf/orca.pdf" download="orca_manual_7_0_0.pdf" target="_blank" class="orca-btn">下载英文原版 PDF</a>
```

<!--- FRONTMATTER --->
```{raw} latex
\frontmatter
```

<!--- PREFACE --->
```{toctree}
:caption: '前言'
contents/preface/foreword
contents/preface/highlights
contents/preface/howtocite
contents/preface/howtousethismanual
```

<!--- MAINMATTER --->
```{raw} latex
\mainmatter
```

```{toctree}
:caption: '正文'
:numbered:
contents/quickstartguide/index_quickstartguide
contents/essentials/index_essentials
contents/modelchemistries/index_modelchemistries
contents/structurereactivity/index_structurereactivity
contents/spectroscopyproperties/index_spectroscopyproperties
contents/multiscalesimulations/index_multiscalesimulations
contents/moleculardynamics/index_moleculardynamics
contents/workflowsautomation/index_workflowsautomation
contents/utilitiesvisualization/index_utilitiesvisualization
contents/orcaarchitecture/index_orcaarchitecture
```

<!--- APPENDIX --->
```{raw} latex
\begin{appendix}
```

```{toctree}
:caption: '附录'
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


