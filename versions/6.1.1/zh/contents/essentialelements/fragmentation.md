(sec:essentialelements.fragmentation)=
# 片段定义

计算中的原子可划分为不同的*片段*。定义片段后，可按片段[指定基组和有效芯势](#sec:essentialelements.basisset.fragments)、组织[布居分析部分](#sec:spectroscopyproperties.pop.lsa)的输出，并使用[片段约束优化](#sec:structurereactivity.geomopt.constrainedfragment)和[刚体优化](#sec:structurereactivity.optimization.rigidbody)等功能。[局域能量分解](#sec:spectroscopyproperties.led)和[多层次计算](#sec:modelchemistries.mdci.multilevel)也使用片段定义。

(sec:essentialelements.fragmentation.Inputdef)=
## 在输入文件中定义片段
在输入文件中有三种方式可将原子分配给片段。第一种是在坐标部分的元素符号后紧接 `(n)`，将该原子分配给指定片段。

```orca
*xyz -2 2
 Cu(1)  0.00  0.00  0.00
 Cl(2)  2.25  0.00  0.00
 Cl(2) -2.25  0.00  0.00
 Cl(2)  0.00  2.25  0.00
 Cl(2)  0.00 -2.25  0.00
*
```

本例将分子划分为“金属”和“配体”两个片段，因此程序会分别输出金属与配体的电荷和布居。

```orca
----------------------------------------------
CARTESIAN COORDINATES OF FRAGMENTS (ANGSTROEM)
----------------------------------------------

 FRAGMENT 1
  Cu    0.000000    0.000000    0.000000

 FRAGMENT 2
  Cl    2.250000    0.000000    0.000000
  Cl   -2.250000    0.000000    0.000000
  Cl    0.000000    2.250000    0.000000
  Cl    0.000000   -2.250000    0.000000

...

----------------------------------------------
MULLIKEN FRAGMENT CHARGES AND SPIN POPULATIONS
----------------------------------------------
 Fragment   0 :   0.752589     0.842580
 Fragment   1 :  -2.752589     0.157420
Sum of fragment charges         :   -2.0000000
Sum of fragment spin populations:    1.0000000

...

--------------------------------------------
LOEWDIN FRAGMENT CHARGES AND SPIN POPULATONS
--------------------------------------------
 Fragment   0 :   0.222028     0.851552
 Fragment   1 :  -2.222028     0.148448

```

第二种是在 `%coords` 块中按同样的方式定义片段，即在元素符号后紧接 `(n) `。

```orca
%coords
 CTyp   xyz  # the type of coordinates xyz or internal
 Charge -2   # the total charge of the molecule
 Mult   2    # the multiplicity = 2S+1
 coords
    Cu(1)  0.00  0.00  0.00
    Cl(2)  2.25  0.00  0.00
    Cl(2) -2.25  0.00  0.00
    Cl(2)  0.00  2.25  0.00
    Cl(2)  0.00 -2.25  0.00
 end
end
```

:::{important}
- 如果所有原子均已明确分配到各片段，则片段编号 
必须使用从 1 开始的连续整数。编号不连续或有误可能导致错误。

- 如果某个原子未分配到任何片段（或被明确分配到片段 0），该原子将被 
按[自动片段划分](#sec:essentialelements.fragmentation.inputfile)一节所述的方法自动归入相应片段。若只手动指定部分原子所属的片段，片段编号可以不连续，但输入中指定的最大片段编号必须小于手动与自动划分共同生成的片段总数。若不满足此条件，ORCA 会从 1 开始按升序对所有片段重新编号。

:::

定义片段的第三种方法是在 `%frag` 块中使用 `Definition`。先写片段编号，再写用花括号 `{}` 括起的原子列表（原子从 0 开始编号），最后以 `end` 结束。编号连续的原子也可写作 `initial_atom`:`final_atom`。

```orca
*xyz -2 2
 Cu  0.00  0.00  0.00
 Cl  2.25  0.00  0.00
 Cl -2.25  0.00  0.00
 Cl  0.00  2.25  0.00
 Cl  0.00 -2.25  0.00
*

%frag
 Definition
  1 {0} end    # atom 0 for fragment 1
  2 {1:4} end  # atoms 1 to 4 for fragment 2
 end
end
```

```orca
*xyz -2 2
 Cl  2.25  0.00  0.00
 Cl -2.25  0.00  0.00
 Cu  0.00  0.00  0.00
 Cl  0.00  2.25  0.00
 Cl  0.00 -2.25  0.00
*

%frag
 Definition
  1 {2} end        # atom 2 for fragment 1
  2 {0:1 3:4} end  # atoms 0, 1, 3, and 4 for fragment 2
 end
end
```

:::{Note}

-   使用最后一种方式（`Definition`）时，`%frag` 块必须写在坐标部分之后。

-   `%frag Definition` 也适用于从外部文件读取的坐标。

:::

(sec:essentialelements.fragmentation.inputfile)=
## 自动片段划分

从 ORCA 6.1 起，程序引入了一组自动划分算法，可自动识别原子并将其归入片段。

在输入文件中加入 `%frag` 块，或仅手动指定一部分原子所属的片段，均会触发自动划分流程。

自动片段划分采用一组可在 `%frag` 块中选择的划分程序。每个程序都尝试从尚未分配的原子中识别新片段。以下例为例，前 11 个原子属于一个丙烷分子，最后三个原子属于一个水分子。`FragProc` 中的 `Water` 程序将最后三个原子识别为水分子，并将其归入第一个片段。`FunctionalGroups` 程序则识别出丙烷中的 CH<sub>3</sub> 和 CH<sub>2</sub> 基团，将它们划为第 2 至第 4 个片段。

(sec:essentialelements.fragmentation.intlibex)=
```orca
%frag
   FragProc Water, FunctionalGroups
end

* xyz 0 1
 C     0.000000     1.270000    -0.260000
 C     0.000000    -0.000000     0.580000
 C     0.000000    -1.270000    -0.260000
 H    -0.890000     1.320000    -0.910000
 H     0.890000     1.320000    -0.910000
 H     0.000000     2.180000     0.370000
 H     0.880000    -0.000000     1.250000
 H    -0.880000    -0.000000     1.250000
 H     0.890000    -1.320000    -0.910000
 H     0.000000    -2.180000     0.370000
 H    -0.880000    -1.300000    -0.910000
 H    -0.920000     0.850000    -2.430000
 O    -1.690000     0.830000    -3.000000
 H    -1.640000     1.630000    -3.510000
*
```

```orca
  ----------------------------------------------
  CARTESIAN COORDINATES OF FRAGMENTS (ANGSTROEM)
  ----------------------------------------------
  
   FRAGMENT 1
    H    -0.920000    0.850000   -2.430000
    O    -1.690000    0.830000   -3.000000
    H    -1.640000    1.630000   -3.510000
  
   FRAGMENT 2
    C     0.000000    1.270000   -0.260000
    H    -0.890000    1.320000   -0.910000
    H     0.890000    1.320000   -0.910000
    H     0.000000    2.180000    0.370000
  
   FRAGMENT 3
    C     0.000000   -1.270000   -0.260000
    H     0.890000   -1.320000   -0.910000
    H     0.000000   -2.180000    0.370000
    H    -0.880000   -1.300000   -0.910000
  
   FRAGMENT 4
    C     0.000000   -0.000000    0.580000
    H     0.880000   -0.000000    1.250000
    H    -0.880000   -0.000000    1.250000

```
这种自动划分与下文手动定义片段的结果相同，无需检查几何结构并手动分配原子。

```orca
%frag
 Definition
 1 { 11:13} end  # water
 2 { 0 3:5} end  # CH3
 3 { 2 8:10} end # CH3
 4 { 1 6:7} end  # CH2
 end
end
```

:::{Note}
-   [输入文件](#sec:essentialelements.fragmentation.Inputdef)中定义的任何片段均优先于自动分配结果。
-   ORCA 支持在 `FragProc` 中指定最多 10 个程序，完整列表 
见 {numref}`tab:essentialelements.fragmentationprocedures` 和 {numref}`tab:essentialelements.delprocedures`。 
-   若仍有原子未归入任何片段，使用[受约束片段](#sec:structurereactivity.geomopt.constrainedfragment)时不会自动启用片段划分。可在输入文件中加入 `%frag` 块以启用自动片段划分。
:::

ORCA 提供了 30 多种 `FragProc` 方法，可将这些方法组合成列表，以生成适合不同用途的片段。下面分别介绍各个步骤并举例说明。

(sec:essentialelements.fragmentation.inputfile.connectivity)=
### 根据成键关系自动划分片段

`FragProc Connectivity` 根据原子半径判断成键关系，将通过化学键相连的原子归入同一片段。下例中，程序自动识别出前九个原子构成一个二甲醚分子，并将其归入一个片段；最后三个原子构成一个水分子，被归入第二个片段。
 
```orca
%frag
  PrintLevel 3
  FragProc Connectivity
end

*xyz 0 1
 O     0.000000     0.000000     0.000000
 C     0.000000     0.000000     1.380000
 C     1.300000     0.000000    -0.460000
 H    -0.500000     0.870000     1.740000
 H    -0.500000    -0.870000     1.740000
 H     1.000000     0.000000     1.740000
 H     1.300000     0.000000    -1.530000
 H     1.800000     0.870000    -0.100000
 H     1.800000    -0.870000    -0.100000
 H    -1.840000     0.000000    -0.650000
 O    -2.440000     0.000000     0.080000
 H    -3.300000     0.000000    -0.300000
*
```

本例中，自动片段划分工具的输出表明，`Connectivity` 步骤共划分出两个片段。

```orca
------------------------------------------
 Assigned Fragment: 1 
------------------------------------------
  Name: Connectivity:0 Method: Connectivity 
  Natoms: 9 Charge: 0 Mult: 1 

 0 O     0.000000    0.000000    0.000000 
 1 C     0.000000    0.000000    1.380000 
 2 C     1.300000    0.000000   -0.460000 
 3 H    -0.500000    0.870000    1.740000 
 4 H    -0.500000   -0.870000    1.740000 
 5 H     1.000000    0.000000    1.740000 
 6 H     1.300000    0.000000   -1.530000 
 7 H     1.800000    0.870000   -0.100000 
 8 H     1.800000   -0.870000   -0.100000 
------------------------------------------

------------------------------------------
 Assigned Fragment: 2 
------------------------------------------
  Name: Connectivity:1 Method: Connectivity 
  Natoms: 3 Charge: 0 Mult: 1 

 9 H    -1.840000    0.000000   -0.650000 
 10 O    -2.440000    0.000000    0.080000 
 11 H    -3.300000    0.000000   -0.300000 
------------------------------------------
```

每个片段划分步骤仅处理尚未归入任何片段的原子。因此，按成键关系划分片段时，如果某个原子已在输入文件中指定了归属，或已由先前的 `FragProc` 步骤分配，程序就会忽略与该原子相连的所有化学键。

例如，在上例的输入文件中手动将二甲醚的氧原子指定给片段 1，此项指定优先于 `FragProc Connectivity`。最终得到四个片段：手动指定的氧原子单独构成一个片段，两个 CH<sub>3</sub> 基团各构成一个片段，水分子构成另一个片段。

```orca
%frag
  PrintLevel 3
  FragProc Connectivity
end


*xyz 0 1
 O(1)  0.000000     0.000000     0.000000
 C     0.000000     0.000000     1.380000
 C     1.300000     0.000000    -0.460000
 H    -0.500000     0.870000     1.740000
 H    -0.500000    -0.870000     1.740000
 H     1.000000     0.000000     1.740000
 H     1.300000     0.000000    -1.530000
 H     1.800000     0.870000    -0.100000
 H     1.800000    -0.870000    -0.100000
 H    -1.840000     0.000000    -0.650000
 O    -2.440000     0.000000     0.080000
 H    -3.300000     0.000000    -0.300000
*
```

自动片段划分工具的输出表明，第一个片段由 `Orca_Input` 步骤指定，其余三个片段由 `Connectivity` 步骤分配。

```orca
===================================================
Tfragmentator: Fragmenting by Orca_input
===================================================

------------------------------------------
 Assigned Fragment: 1
------------------------------------------
  Name: User-defined:0 Method: Orca_input
  Natoms: 1 Charge: 0 Mult: 1 InputId: 1

 0 O     0.000000    0.000000    0.000000
------------------------------------------

===================================================
Tfragmentator: Fragmenting by Connectivity
===================================================

------------------------------------------
 Assigned Fragment: 2 
------------------------------------------ 
  Name: Connectivity:1 Method: Connectivity
  Natoms: 4 Charge: 0 Mult: 1 

 1 C     0.000000    0.000000    1.380000 
 3 H    -0.500000    0.870000    1.740000 
 4 H    -0.500000   -0.870000    1.740000 
 5 H     1.000000    0.000000    1.740000 
------------------------------------------

------------------------------------------
 Assigned Fragment: 3 
------------------------------------------
  Name: Connectivity:2 Method: Connectivity 
  Natoms: 4 Charge: 0 Mult: 1 

 2 C     1.300000    0.000000   -0.460000 
 6 H     1.300000    0.000000   -1.530000 
 7 H     1.800000    0.870000   -0.100000 
 8 H     1.800000   -0.870000   -0.100000
------------------------------------------

------------------------------------------
 Assigned Fragment: 4
------------------------------------------
  Name: Connectivity:3 Method: Connectivity
  Natoms: 3 Charge: 0 Mult: 1

 9 H    -1.840000    0.000000   -0.650000
 10 O    -2.440000    0.000000    0.080000
 11 H    -3.300000    0.000000   -0.300000
------------------------------------------

```

(sec:essentialelements.fragmentation.inputfile.atnoas)=
### 自动片段划分：Atomic 与 NotAssigned

`FragProc Atomic` 和 `FragProc NotAssigned` 用于结束片段划分。`FragProc Atomic` 将每个尚未分配的原子各自划为一个片段，`FragProc NotAssigned` 则将剩余的所有原子合并为一个片段。

与其他 `FragProc` 方法一样，自动片段划分工具会在输出中标明相应的片段由 `Atomic` 或 `Not_assigned` 步骤生成。

```orca
%frag
  PrintLevel 3
  FragProc Atomic
end

*xyz 0 1
 O(1)  0.000000     0.000000     0.000000
 C     0.000000     0.000000     1.380000
 C     1.300000     0.000000    -0.460000
 H    -0.500000     0.870000     1.740000
 H    -0.500000    -0.870000     1.740000
 H     1.000000     0.000000     1.740000
 H     1.300000     0.000000    -1.530000
 H     1.800000     0.870000    -0.100000
 H     1.800000    -0.870000    -0.100000
 H    -1.840000     0.000000    -0.650000
 O    -2.440000     0.000000     0.080000
 H    -3.300000     0.000000    -0.300000
*
```

```orca
===================================================
Tfragmentator: Fragmenting by Orca_input
===================================================

------------------------------------------
 Assigned Fragment: 1
------------------------------------------
  Name: User-defined:0 Method: Orca_input
  Natoms: 1 Charge: 0 Mult: 1 InputId: 1

 0 O     0.000000    0.000000    0.000000
------------------------------------------

===================================================
Tfragmentator: Fragmenting by Atomic
===================================================

------------------------------------------
 Match: 1, Assigned Fragment: 2
------------------------------------------
  Name: C  Method: Atomic
  Natoms: 1 Charge: 0 Mult: 1

 1 C     0.000000    0.000000    1.380000
------------------------------------------

------------------------------------------
 Match: 2, Assigned Fragment: 3
------------------------------------------
  Name: C  Method: Atomic
  Natoms: 1 Charge: 0 Mult: 1

 2 C     1.300000    0.000000   -0.460000
------------------------------------------

...

------------------------------------------
 Match: 11, Assigned Fragment: 12
------------------------------------------
  Name: H  Method: Atomic
  Natoms: 1 Charge: 0 Mult: 1

 11 H    -3.300000    0.000000   -0.300000
------------------------------------------

```

```orca
%frag
  PrintLevel 3
  FragProc NotAssigned
end


*xyz 0 1
 O(1)  0.000000     0.000000     0.000000
 C     0.000000     0.000000     1.380000
 C     1.300000     0.000000    -0.460000
 H    -0.500000     0.870000     1.740000
 H    -0.500000    -0.870000     1.740000
 H     1.000000     0.000000     1.740000
 H     1.300000     0.000000    -1.530000
 H     1.800000     0.870000    -0.100000
 H     1.800000    -0.870000    -0.100000
 H    -1.840000     0.000000    -0.650000
 O    -2.440000     0.000000     0.080000
 H    -3.300000     0.000000    -0.300000
*
```

```orca
===================================================
Tfragmentator: Fragmenting by Orca_input
===================================================

------------------------------------------
 Assigned Fragment: 1
------------------------------------------ 
  Name: User-defined:0 Method: Orca_input 
  Natoms: 1 Charge: 0 Mult: 1 InputId: 1

 0 O     0.000000    0.000000    0.000000
------------------------------------------

===================================================
Tfragmentator: Setting not assigned atoms to a fragment
===================================================

------------------------------------------
 Assigned Fragment: 1 
------------------------------------------
  Name: Not Assigned Method: Not_assigned
  Natoms: 11 Charge: 0 Mult: 1 

 1 C     0.000000    0.000000    1.380000 
 2 C     1.300000    0.000000   -0.460000
 3 H    -0.500000    0.870000    1.740000
 4 H    -0.500000   -0.870000    1.740000
 5 H     1.000000    0.000000    1.740000 
 6 H     1.300000    0.000000   -1.530000  
 7 H     1.800000    0.870000   -0.100000
 8 H     1.800000   -0.870000   -0.100000
 9 H    -1.840000    0.000000   -0.650000  
 10 O    -2.440000    0.000000    0.080000 
 11 H    -3.300000    0.000000   -0.300000
------------------------------------------
 
```

:::{Note}
-   `FragProc NotAssigned` 始终在所有 `FragProc` 
程序执行完毕后运行，以确保每个原子都已归入某个片段。
:::


(sec:essentialelements.fragmentation.inputfile.intlib)=
### 使用内部库自动划分片段

ORCA 内置了一系列库，收录了许多常见分子结构的定义。程序均根据笛卡尔坐标构建分子图，再应用 VF2 子图同构算法识别结构。

使用内部库的片段划分程序见 {numref}`tab:essentialelements.fragmentationprocedures`。


:::{raw} latex
\begingroup
\footnotesize
:::

:::{tabularcolumns} \Y{0.3}\Y{0.7}
:::
(tab:essentialelements.fragmentationprocedures)=
:::{flat-table} 用于识别片段的简单输入关键词。
:header-rows: 1
:class: longtable
:class: footnotesize

* - 片段识别关键词
  - 说明
* - `FunctionalGroups`
  - 收录最常见的有机官能团。
* - `Aminoacids`
  - 收录所有氨基酸，涵盖各种常见的质子化状态，但不含两性离子形式。
* - `AABackbone`
  - 包含用于识别氨基酸主链的片段定义。
* - `Backbone`
  - 先执行 `AABackbone`，再将识别出的所有片段合并为一个蛋白质主链片段。
* - `SeqBackbone`
  - 与 `AABackbone` 类似，但将各肽键单独划为片段。
* - `AASidechains`
  - 收录所有氨基酸侧链。
* - `AASCFinegrained`
  - 详细列出氨基酸侧链中的有机官能团。
* - `NABackbone`
  - 包含 DNA/RNA 主链的片段定义，将磷酸基团归入 3′ 位。
* - `SEQNABackbone`
  - 包含 DNA/RNA 主链的片段定义，将磷酸基团归入 5′ 位。
* - `NABBFinegrained`
  - 与 `NABackbone` 相同，但会进一步拆分磷酸基团。
* - `Nucleoticacid`
  - 收录所有核酸。
* - `NASidechains`
  - 收录所有核酸侧链。
* - `Solvents`
  - 包含下列常见溶剂的定义：1-辛醇、正己烷、环己烷、甲苯、氯苯、四氢呋喃、苯、N,N-二甲基甲酰胺、吡啶、二甲基亚砜、丙酮、乙醇、乙腈、甲醇、氯仿、四氯化碳、二氯甲烷、氨和水。
* - `Water`
  - 包含水分子的定义。若只需识别水分子片段，此方法比 `Solvents` 更快。
:::

:::{raw} latex
\endgroup
:::

与其他片段划分程序一样，在 `FragProc` 中列出多个库时，相应程序将依次执行。以[自动片段划分](#sec:essentialelements.fragmentation.inputfile)中的第一个示例（[输入](#sec:essentialelements.fragmentation.intlibex)）为例，在 `%frag` 块中加入 `PrintLevel 3` 以输出更多细节，即可在输出中看到 `Water` 和 `Functional_groups` 程序的片段分配结果。

```orca
===================================================
Tfragmentator: Fragmenting by Water
===================================================

------------------------------------------
 Match: 1, Assigned Fragment: 1
------------------------------------------
  Name:  WATER Method: Water
  Natoms: 3 Charge: 0 Mult: 1

 11 H    -0.920000    0.850000   -2.430000
 12 O    -1.690000    0.830000   -3.000000
 13 H    -1.640000    1.630000   -3.510000
------------------------------------------

===================================================
Tfragmentator: Fragmenting by Functional_groups
===================================================

------------------------------------------
 Match: 1, Assigned Fragment: 2
------------------------------------------
  Name:  CH3 Method: Functional_groups
  Natoms: 4 Charge: 0 Mult: 1

 0 C     0.000000    1.270000   -0.260000
 3 H    -0.890000    1.320000   -0.910000
 4 H     0.890000    1.320000   -0.910000
 5 H     0.000000    2.180000    0.370000
------------------------------------------

------------------------------------------
 Match: 2, Assigned Fragment: 3
------------------------------------------
  Name:  CH3 Method: Functional_groups
  Natoms: 4 Charge: 0 Mult: 1

 2 C     0.000000   -1.270000   -0.260000
 8 H     0.890000   -1.320000   -0.910000
 9 H     0.000000   -2.180000    0.370000
 10 H    -0.880000   -1.300000   -0.910000
------------------------------------------

------------------------------------------
 Match: 1, Assigned Fragment: 4
------------------------------------------
  Name:  CH2 Method: Functional_groups
  Natoms: 3 Charge: 0 Mult: 1

 1 C     0.000000   -0.000000    0.580000
 6 H     0.880000   -0.000000    1.250000
 7 H    -0.880000   -0.000000    1.250000
------------------------------------------

```

(sec:essentialelements.fragmentation.inputfile.externallib)=
### 使用外部库自动划分片段

自动片段划分程序还允许用户通过 `%frag` 块中的 `XZYFRAGLIB` 变量提供 `.xyz` 文件，其中包含需要识别为片段的几何结构。与使用内部库时一样，`FragProc Extlib` 程序会自动将每个几何结构转换为分子图，再应用 VF2 子图同构算法。

下例使用文件 `Mylib.xyz` 中 CH<sub>3</sub>O 和 CH<sub>3</sub> 片段的定义，在以下二甲醚几何结构中识别并生成片段：

(sec:essentialelements.fragmentation.intextlib)=
```orca
%frag
  PrintLevel 3
  FragProc Extlib
  XZYFRAGLIB "Mylib.xyz"
end

*xyz 0 1
 O     0.000000     0.000000     0.000000
 C     0.000000     0.000000     1.380000
 C     1.300000     0.000000    -0.460000
 H    -0.500000     0.870000     1.740000
 H    -0.500000    -0.870000     1.740000
 H     1.000000     0.000000     1.740000
 H     1.300000     0.000000    -1.530000
 H     1.800000     0.870000    -0.100000
 H     1.800000    -0.870000    -0.100000
*
```

其中，`Mylib.xyz` 包含甲基和甲氧基的定义。

```orca
    5
CHARGE 0 MULT 1 NAME CH3O
 O     0.000000     0.000000     0.000000
 C     0.000000     0.000000     1.380000
 H     1.008807     0.000000     1.736663
 H    -0.328435     0.953845     1.736667
 H    -0.794950    -0.621083     1.736667
    4
CHARGE 0 MULT 1 NAME CH3
 C     0.000000     0.000000     0.000000
 H     0.000000     0.000000     1.070000
 H     1.008807     0.000000    -0.356663
 H    -0.328435    -0.953845    -0.356667
```

`Ext_lib` 程序将原子 0、1、3、4 和 5 归入一个 CH<sub>3</sub>O 片段，其余原子归入一个 CH<sub>3</sub> 片段。

```orca
===================================================
Tfragmentator: Fragmenting by Ext_lib
===================================================
****
**** There are 2 Ref structures found in file Mylib.xyz
****

------------------------------------------
 Match: 1, Assigned Fragment: 1
------------------------------------------
  Name:  CH3O Method: Ext_lib
  Natoms: 5 Charge: 0 Mult: 1

 0 O     0.000000    0.000000    0.000000
 1 C     0.000000    0.000000    1.380000
 3 H    -0.500000    0.870000    1.740000
 4 H    -0.500000   -0.870000    1.740000
 5 H     1.000000    0.000000    1.740000
------------------------------------------

------------------------------------------
 Match: 1, Assigned Fragment: 2
------------------------------------------
  Name:  CH3 Method: Ext_lib
  Natoms: 4 Charge: 0 Mult: 1

 2 C     1.300000    0.000000   -0.460000
 6 H     1.300000    0.000000   -1.530000
 7 H     1.800000    0.870000   -0.100000
 8 H     1.800000   -0.870000   -0.100000
------------------------------------------
```

:::{Note}
-   `XZYFRAGLIB` 最多可指定 10 个文件。每个文件可 
包含多个片段定义，但每个定义必须仅含一个连通的分子，不允许在同一定义中包含彼此不相连的结构。

-   `Mylib.xyz` 采用标准 XYZ 文件格式， 
并支持三个可选标识符 `CHARGE`、`MULT` 和 `NAME`，其中 `NAME` 应放在最后。识别出片段时会输出这些标识符，但目前它们不参与任何计算。

-   随后用其他方法修改片段（见下文的 [Fusebyatoms](#sec:essentialelements.fragmentation.inputfile.fuse) 和 [Extend](#sec:essentialelements.fragmentation.inputfile.extend)）不会改变标识符中该片段的 CHARGE 或 MULT 值。
:::

:::{important}
-    ORCA 的 VF2 子图同构算法仅依据原子间的 
连接关系，不考虑立体化学或键级。
-    `FragProc Extlib` 分配片段时遵循 
`XZYFRAGLIB` 中文件的排列顺序以及各文件中片段定义的顺序。原子一旦归入片段，就不再参与后续匹配，因此库中片段的定义顺序至关重要。例如，在前面的[示例](#sec:essentialelements.fragmentation.intextlib)中，如果 CH<sub>3</sub> 在 `Mylib.xyz` 中的定义先于 CH<sub>3</sub>O，则[输入文件](#sec:essentialelements.fragmentation.intextlib)中的两个 CH<sub>3</sub> 基团都会先被匹配。这样，即使体系中存在 CH<sub>3</sub>O，后续也无法将其识别出来。

-    原子按其在几何结构中 
出现的顺序归入片段。在[上例](#sec:essentialelements.fragmentation.intextlib)中，C(1)-O 键和 C(2)-O 键均可用于确定 CH<sub>3</sub>O 片段。由于 C(1) 在几何结构中先出现，因此被选入 CH<sub>3</sub>O 片段。
:::

(sec:essentialelements.fragmentation.inputfile.extend)=
### 自动片段划分：Extend
内部库中的许多片段只代表分子结构的一部分。因此，有时需要补入氢原子，某些情况下还需补入羟基，才能得到完整的体系。为此，`FragProc Extend` 会查找与已分配片段中的碳原子成键的氧原子，以及与其中的碳、氮或氧原子成键的氢原子，再将这些原子纳入相应的片段。

下例使用定义了 C–C–N 片段的外部库，对两性离子形式的甘氨酸分子进行片段划分。此时可用 `FragProc Extend` 补入缺少的氧原子和氢原子，使分子结构完整。

```orca
%frag
  PrintLevel 3
  FragProc Extlib, Extend
  XZYFRAGLIB "Mylib.xyz"
end

*xyz 0 1
 N     0.000000     0.000000     0.000000
 C     0.000000     0.000000     1.460000
 C     1.403962     0.000000     2.015868
 O     1.837767     0.962613     2.627089
 O     2.161436    -0.947142     1.883370
 H     0.423874    -0.764689    -0.525339
 H    -0.538292    -0.884247     1.831954
 H    -0.538292     0.884247     1.831954
 H    -0.970478     0.016940    -0.313504
 H     0.499909     0.831989    -0.313504
*
```

本例的 `Mylib.xyz` 内容如下：

```orca
    3
Name CCN
 C     0.000000     0.000000     0.000000
 C     0.000000     0.000000     1.500000
 N     1.376503     0.000000    -0.486661
```

程序首先识别 C–C–N 片段，随后扩展该片段，将两个氧原子和五个氢原子纳入其中。

```orca
------------------------------------------
 Match: 1, Assigned Fragment: 1 
------------------------------------------
  Name:  CCN Method: Ext_lib 
  Natoms: 3 Charge: 0 Mult: 1 

 0 N     0.000000    0.000000    0.000000 
 1 C     0.000000    0.000000    1.460000 
 2 C     1.403962    0.000000    2.015868 
------------------------------------------

===================================================
Tfragmentator: Extending Fragments
===================================================
 Extending Fragment 0 with O  (3)
 Extending Fragment 0 with O  (4)
 Extending Fragment 0 with H  (6)
 Extending Fragment 0 with H  (7)
 Extending Fragment 0 with H  (5)
 Extending Fragment 0 with H  (8)
 Extending Fragment 0 with H  (9) 
```

:::{important}
-    `FragProc Extend` 会尝试扩展此前已分配的每一个片段。
-    `FragProc Extend` 不会修改片段的 `Charge` 和 `Mult` 标识符。
:::

(sec:essentialelements.fragmentation.inputfile.fuse)=
### 自动片段划分：Fusebyatoms

组合使用多个片段划分步骤时，有时需要将先前划出的两个片段合并为一个。为此，可使用 `FragProc Fusebyatoms` 步骤。该步骤根据 `FuseAtomPairs` 的指定，识别应归入同一片段的原子对。

下例要将丙烷分子划分为一个 CH<sub>3</sub> 基团和一个 CH<sub>3</sub>–CH<sub>2</sub> 片段。一种做法是先用 `FragProc FunctionalGroups` 将分子划分为两个 CH<sub>3</sub> 基团和一个 CH<sub>2</sub> 基团，再将 CH<sub>2</sub> 基团与其中一个 CH<sub>3</sub> 基团合并。为此，在 `FuseAtomPairs` 指令中分别指定 CH<sub>2</sub> 基团和一个 CH<sub>3</sub> 基团的碳原子：`FuseAtomPairs {0 1} end`。

```orca
%frag
        printlevel 3
        FragProc FunctionalGroups, Fusebyatoms
        FuseAtomPairs {0 1} end
end

*xyz 0 1
 C     0.000000     1.270000    -0.260000
 C     0.000000    -0.000000     0.580000
 C     0.000000    -1.270000    -0.260000
 H    -0.890000     1.320000    -0.910000
 H     0.890000     1.320000    -0.910000
 H     0.000000     2.180000     0.370000
 H     0.880000    -0.000000     1.250000
 H    -0.880000    -0.000000     1.250000
 H     0.890000    -1.320000    -0.910000
 H     0.000000    -2.180000     0.370000
 H    -0.880000    -1.300000    -0.910000
*
```

片段划分工具首先输出使用 `Functional_groups` 库得到的初始划分结果，随后输出按 `FuseAtomPairs` 指令合并片段的消息。

```orca
===================================================
Tfragmentator: Fragmenting by Functional_groups
===================================================

------------------------------------------
 Match: 1, Assigned Fragment: 1
------------------------------------------
  Name:  CH3 Method: Functional_groups
  Natoms: 4 Charge: 0 Mult: 1

 0 C     0.000000    1.270000   -0.260000
 3 H    -0.890000    1.320000   -0.910000
 4 H     0.890000    1.320000   -0.910000
 5 H     0.000000    2.180000    0.370000
------------------------------------------

------------------------------------------
 Match: 2, Assigned Fragment: 2
------------------------------------------
  Name:  CH3 Method: Functional_groups
  Natoms: 4 Charge: 0 Mult: 1

 2 C     0.000000   -1.270000   -0.260000
 8 H     0.890000   -1.320000   -0.910000
 9 H     0.000000   -2.180000    0.370000
 10 H    -0.880000   -1.300000   -0.910000
------------------------------------------

------------------------------------------
 Match: 1, Assigned Fragment: 3
------------------------------------------
  Name:  CH2 Method: Functional_groups
  Natoms: 3 Charge: 0 Mult: 1

 1 C     0.000000   -0.000000    0.580000
 6 H     0.880000   -0.000000    1.250000
 7 H    -0.880000   -0.000000    1.250000
------------------------------------------

===================================================
Tfragmentator: Fusing Fragments
===================================================
Fusing Fragment 0 (atom 0) with Fragment 2 (atom 1)

```


(sec:essentialelements.fragmentation.inputfile.delete)=
### 自动片段划分：片段删除与高级划分流程

几乎每种片段划分方法都有对应的删除步骤，用于撤销该方法划出的片段。由此可组合出更复杂的流程：先用某一步骤临时“保护”部分原子，使后续方法在划分时跳过这些原子；随后删除受保护的片段，即可用另一种方法重新划分其中的原子。

[以下体系](#sec:essentialelements.fragmentation.intdelaa)由一个苯丙氨酸分子和一个苯分子组成。目标是将苯丙氨酸划分为主链、一个 CH<sub>2</sub> 基团和一个苯环，同时将苯划分为六个独立的 CH 片段。

组合三个片段划分步骤 `FragProc AABackbone, Extend, AASCFinegrained` 即可按要求划分苯丙氨酸。`AABackbone` 和 `Extend` 识别氨基酸主链，`AASCFinegrained` 将 CH<sub>2</sub> 基团和苯环划成各自独立的片段。对于苯分子，可用 `FragProc Extlib` 从外部库读取 CH 片段的定义，将其分成六个独立的 CH 片段。然而，这两套划分方法不能直接合用。对整个体系执行 `FragProc AASCFinegrained` 时，该步骤除了划分苯丙氨酸侧链，还会将苯分子拆成一个苯基和一个氢原子。反之，若先用 `FragProc Extlib` 处理苯，则可能意外拆分苯丙氨酸残基，产生不符合要求的片段。

一种可行的做法是先用 `FragProc Aminoacids` 识别氨基酸。此步骤将属于氨基酸片段的所有原子归入相应片段，从而保护这些原子，避免后续划分时被重新分配。然后用 `FragProc Extlib` 调用外部库来划分苯分子。最后用 `FragProc DelAminoacids` 删除苯丙氨酸片段，即可按需要对其重新划分。只需依次列出以下步骤即可执行上述操作：`FragProc Aminoacids, Extlib, DelAminoacids, AABackbone, Extend, AASCFinegrained`

(sec:essentialelements.fragmentation.intdelaa)=
```orca
%frag
  PrintLevel 3
  FragProc Aminoacids, Extlib, DelAminoacids, AABackbone, Extend, AASCFinegrained
  XZYFRAGLIB "Mylib.xyz"
  STOREFRAGS true
end

*xyz 0 1
 O     1.300780     3.093320     1.571260
 C     0.407700     2.826000     0.770390
 O    -0.101890     3.606620    -0.030470
 C    -0.115350     1.396690     0.770390
 N    -1.564350     1.396690     0.770390
 H    -1.900780     1.872730     1.595200
 H     0.242580     0.884560     1.663540
 H    -1.901490     0.444630     0.770390
 H    -1.901016     1.873069    -0.054118
 C     0.436090     0.696200    -0.461750
 H     1.512450     0.863150    -0.502770
 H    -0.018950     1.150700    -1.341790
 C     0.178410    -0.790680    -0.515340
 C    -0.895760    -1.288470    -1.262580
 C    -1.134680    -2.667040    -1.312270
 C    -0.299410    -3.547820    -0.614730
 C     0.774760    -3.050040     0.132500
 C     1.013680    -1.671470     0.182200
 H     1.842330    -1.287460     0.758630
 H     1.419110    -3.729500     0.670600
 H    -0.483720    -4.611290    -0.653070
 H    -1.963330    -3.051050    -1.888700
 H    -1.540110    -0.609010    -1.800680
 C     1.181325    -3.732146    -2.620584
 C     2.016592    -4.612923    -1.923046
 C     3.090772    -4.115131    -1.175824
 C     3.329684    -2.736563    -1.126139
 C     2.494417    -1.855785    -1.823677
 C     1.420237    -2.353577    -2.570900
 H     0.770518    -1.668458    -3.113485
 H     0.422252    -4.288369    -3.129823
 H     1.830753    -5.685253    -1.961693
 H     3.740491    -4.800250    -0.633239
 H     4.165243    -2.349352    -0.544907
 H     2.680256    -0.783455    -1.785030
*
```

本例中 Mylib.xyz 的内容如下：
```orca
2
NAME CH
C 0.00 0.00 0.00
H 1.08 0.00 0.00
```

完整的片段划分流程与前面的示例相同。本例中，`Ext_lib` 完成片段分配后会输出消息 `Deleted 1 fragments`，表示先前由 `FragProc Aminoacids` 定义的一个片段已成功删除。

```orca
===================================================
Tfragmentator: Fragmenting by Amino_Acids
===================================================

------------------------------------------
 Match: 1, Assigned Fragment: 1
------------------------------------------
  Name:  CPHE Method: Amino_Acids
  Natoms: 21 Charge: -1 Mult: 1

 0 O     1.300780    3.093320    1.571260
 1 C     0.407700    2.826000    0.770390
 2 O    -0.101890    3.606620   -0.030470
 3 C    -0.115350    1.396690    0.770390
 4 N    -1.564350    1.396690    0.770390
 5 H    -1.900780    1.872730    1.595200
 6 H     0.242580    0.884560    1.663540
 9 C     0.436090    0.696200   -0.461750
 10 H     1.512450    0.863150   -0.502770
 11 H    -0.018950    1.150700   -1.341790
 12 C     0.178410   -0.790680   -0.515340
 13 C    -0.895760   -1.288470   -1.262580
 14 C    -1.134680   -2.667040   -1.312270
 15 C    -0.299410   -3.547820   -0.614730
 16 C     0.774760   -3.050040    0.132500
 17 C     1.013680   -1.671470    0.182200
 18 H     1.842330   -1.287460    0.758630
 19 H     1.419110   -3.729500    0.670600
 20 H    -0.483720   -4.611290   -0.653070
 21 H    -1.963330   -3.051050   -1.888700
 22 H    -1.540110   -0.609010   -1.800680
------------------------------------------

===================================================
Tfragmentator: Fragmenting by Ext_lib
===================================================
****
**** There are 1 Ref structures found in file Mylib.xyz
****

------------------------------------------
 Match: 1, Assigned Fragment: 2
------------------------------------------
  Name:  CH Method: Ext_lib
  Natoms: 2 Charge: 0 Mult: 1

 23 C     1.181325   -3.732146   -2.620584
 30 H     0.422252   -4.288369   -3.129823
------------------------------------------

------------------------------------------
 Match: 2, Assigned Fragment: 3
------------------------------------------
  Name:  CH Method: Ext_lib
  Natoms: 2 Charge: 0 Mult: 1

 24 C     2.016592   -4.612923   -1.923046
 31 H     1.830753   -5.685253   -1.961693
------------------------------------------

...

------------------------------------------
 Match: 6, Assigned Fragment: 7
------------------------------------------
  Name:  CH Method: Ext_lib
  Natoms: 2 Charge: 0 Mult: 1

 28 C     1.420237   -2.353577   -2.570900
 29 H     0.770518   -1.668458   -3.113485
------------------------------------------

===================================================
Tfragmentator: Deleting Fragments (Amino_Acids)
===================================================
 Deleted 1 fragments
===================================================
Tfragmentator: Fragmenting by Backbone
===================================================

------------------------------------------
 Match: 1, Assigned Fragment: 7
------------------------------------------
  Name: CO-NH3-CH Method: AA_Backbone
  Natoms: 8 Charge: 0 Mult: 0

 0 O     1.300780    3.093320    1.571260
 1 C     0.407700    2.826000    0.770390
 3 C    -0.115350    1.396690    0.770390
 4 N    -1.564350    1.396690    0.770390
 5 H    -1.900780    1.872730    1.595200
 6 H     0.242580    0.884560    1.663540
 7 H    -1.901490    0.444630    0.770390
 8 H    -1.901016    1.873069   -0.054118
------------------------------------------
===================================================
Tfragmentator: Extending Fragments
===================================================
 Extending Fragment 6 with O  (2)

===================================================
Tfragmentator: Fragmenting by AA_SideChains_FG
===================================================

------------------------------------------
 Match: 1, Assigned Fragment: 8
------------------------------------------
  Name: Ph Method: AA_SideChains_FG
  Natoms: 11 Charge: 0 Mult: 1

 12 C     0.178410   -0.790680   -0.515340
 13 C    -0.895760   -1.288470   -1.262580
 14 C    -1.134680   -2.667040   -1.312270
 15 C    -0.299410   -3.547820   -0.614730
 16 C     0.774760   -3.050040    0.132500
 17 C     1.013680   -1.671470    0.182200
 18 H     1.842330   -1.287460    0.758630
 19 H     1.419110   -3.729500    0.670600
 20 H    -0.483720   -4.611290   -0.653070
 21 H    -1.963330   -3.051050   -1.888700
 22 H    -1.540110   -0.609010   -1.800680
------------------------------------------

------------------------------------------
 Match: 1, Assigned Fragment: 9
------------------------------------------
  Name: CH2 Method: AA_SideChains_FG
  Natoms: 3 Charge: 0 Mult: 1

 9 C     0.436090    0.696200   -0.461750
 10 H     1.512450    0.863150   -0.502770
 11 H    -0.018950    1.150700   -1.341790
------------------------------------------

```

表 {numref}`tab:essentialelements.delprocedures` 列出了每种片段划分方法对应的删除程序。

(tab:essentialelements.delprocedures)=
:::{table} 片段识别的简单输入关键词及对应的删除程序
| 片段识别关键词 | 片段删除关键词  |
|:---------------------------|:---------------------------|
| `Extlib`                   | `DELExtlib`                |
| `Connectivity`             | `DELConnectivity`          |
| `Atomic`                   | `DELAtomic`                |
| `FunctionalGroups`         | `DELFunctionalGroups`      |
| `NotAssigned`              |                            |
| `Backbone`                 | `DELBackbone`              |
| `SeqBackbone`              | `DELSeqBackbone`           |
| `AABackbone`               | `DELAABackbone`            |
| `Aminoacids`               | `DELAminoacids`            |
| `AASideChains`             | `DELAASideChains`          |
| `AASCFineGrained`          | `DELAASCFineGrained`       |
| `NABackbone`               | `DELNABackbone`            |
| `NABBFineGrained`          | `DELNABBFineGrained`       |
| `SEQNABackbone`            | `DELSEQNABackbone`         |
| `NucleoticAcid`            | `DELNucleoticAcid`         |
| `NASideChains`             | `DELNASideChains`          |
| `Solvents`                 | `DELSolvents`              |
| `Water`                    | `DELWater`                 |
| `Extend`                   |                            |
| `FuseByAtoms`              |                            |
:::


(sec:essentialelements.fragmentation.inputfile.keywordlist)=
## `%frag` 输入块中的可用选项

表 {numref}`tab:essentialelements.keywordlist` 列出了 `%frag` 输入块中的可用选项。 

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.15}\Y{0.55}
:::
(tab:essentialelements.keywordlist)=
:::{list-table} `%frag` 输入块的选项列表
:header-rows: 1
:class: longtable

* - 选项
  - 类型
  - 默认值
  - 说明
* - `Printlevel`
  - 整数
  - `1`
  - 控制自动片段划分的输出详细程度。
* - `STOREFRAGS`
  - 布尔值
  - `False`
  - 将已分配的片段保存到 `.fragments.xyz` 文件中。
* - `DoInterFragBonds`
  - 布尔值
  - `False`
  - 自动检测片段间的化学键，供 CoVaLED 分析使用。
* - `XZYFRAGLIB`
  - 字符串
  - `None`
  - `FragProc Extlib` 使用的文件名。 
* - `FragProc`
  - 见 {numref}`tab:essentialelements.fragmentationprocedures` 和 {numref}`tab:essentialelements.delprocedures`
  - `ExtLib, Connectivity`
  - 自动执行的片段划分步骤。
* - `Usetopology`
  - 布尔值
  - `False`
  - 根据 .prms 文件生成主几何结构的分子图。
* - `TopolFile`
  - 字符串
  - `""`
  - 设置 `Usetopology True` 时使用的拓扑文件名
* - `PrintInputFrags`
  - 布尔值
  - `True`
  - 写出与当前计算的片段划分等价的 `%frag` 块。
:::
