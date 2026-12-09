```{index} 对称性
```

(sec:essentials.symmetry)=
# ORCA 与对称性

在 ORCA 发展历程的大部分时间里，程序并未利用分子对称性。自 2.8 版（2010 年 9 月发布）起，程序开始在有限范围内使用对称性。若用户请求（例如使用下文所述的简单关键词 `UseSym`），ORCA 会识别点群、调整分子取向、将坐标规整到相应对称性，并生成对称性匹配的分子轨道。

仅在规整几何结构时，程序才考虑完整点群。对于构建对称性匹配的分子轨道、描述电子态等其他用途，目前仅支持 $D_{2h}$ 及其子群。在这些情况下，利用对称性有助于控制计算并解释结果。

(sec:essentials.symmetry.getting_started)=
## 入门

简单关键词 `UseSymmetry`（可简写为 `UseSym`）或输入文件中的 `%Symmetry`（或 `%Sym`）块均可启用对称性。ORCA 将自动识别点群，重新定向并平移分子，使对称元素与坐标系对齐，再用严格满足该点群的几何结构替代输入结构。在所有满足对称性要求的结构中，所选结构与输入结构对应原子间的距离平方和最小。

任何尝试识别任意原子团簇点群的程序，都必须容许原子坐标中存在一定的数值噪声。对于正在检验的点群，ORCA 默认允许各原子相对于理想位置最多偏离 $10^{-4}$ 原子单位。选择此值考虑了以下情况：几何结构本身严格满足对称性，但输入的笛卡尔坐标仅保留到小数点后五位，因而含有舍入误差。将阈值设为比坐标中的数值噪声高约一个数量级，通常很稳妥。

若笛卡尔坐标的最大误差超过 $10^{-4}$ 原子单位，ORCA 的对称性模块将无法识别预期点群。强烈建议始终确认程序识别的点群是否符合预期。若报告的点群对称性似乎偏低，可在 `%Symmetry` 输入块中用 `SymThresh` 将识别阈值提高到 $10^{-3}$ 或 $10^{-2}$ Bohr 半径：

```orca
%Sym SymThresh 0.01 End
```

要获得严格满足对称性的结构而又避免昂贵的计算，可使用简单关键词 `! NoIter XYZFile` 并设置合适的阈值。所得 `.xyz` 文件中的结构随后可用作正式计算的输入。

例如，对交错式乙烷进行几何优化时*未*使用对称性。此时若启用对称性，由于残余数值噪声，程序会将点群识别为 $C_i$，而非预期的 $D_{3d}$。以下输入将识别阈值提高至 $10^{-2}$ 原子单位，生成严格满足对称性的坐标文件：

```orcainput
! RHF def2-SVP NoIter XYZfile

%sym 
   SymThresh 1.0e-2 
end

*xyz 0 1
  C    -0.002822   -0.005082   -0.001782
  C    -0.723141   -1.252323   -0.511551
  H     0.017157    0.029421    1.100049
  H     1.042121    0.030085   -0.350586
  H    -0.495109    0.917401   -0.350838
  H    -0.743120   -1.286826   -1.613382
  H    -0.230855   -2.174806   -0.162495
  H    -1.768085   -1.287489   -0.162747
*
```

如果将 `SymThresh` 设为 $10^{-2}$ 原子单位后，ORCA 仍无法识别预期点群，强烈建议先用熟悉的可视化工具仔细检查结构，再考虑进一步提高阈值。检查有无明显畸变，甚至原子缺失。甲基的取向或柔性侧链的构象尤其容易被忽略。绕单键轻微转动，就可能使某些原子的位置偏差超出限值。如果无法用分子编辑器或建模程序修正构象偏差，可改用 `PB86` 等成本较低的方法配合 `def2-SVP` 等小基组，在不启用对称性的条件下预优化结构。必要时可交替进行多轮预优化与结构编辑，直至所有对称等价的侧链均固定在同一构象，使 ORCA 能正确识别点群。

不建议将 `SymThresh` 设得过大或过小，否则对称性模块可能出现反常行为。以下输入中的六氟化硫分子具有理想八面体几何结构。其坐标很容易手工构建：将硫原子放在原点，在每根坐标轴的正负两侧各放一个氟原子，与原点的距离均为 $r$（$r=1.56$ &#x212B;，约为 $2.95$ 原子单位）。本例即使将 `SymThresh` 设为 $0.1$ Bohr 半径，也能正确识别出点群 O$_h$。

```orcainput
# Sulfur hexafluoride (SF6), point group Oh.

! BP86 def2-SVP

%sym 
   SymThresh 0.1 
end

* xyz 0 1
S   0.00   0.00   0.00
F   1.56   0.00   0.00
F  -1.56   0.00   0.00
F   0.00   1.56   0.00
F   0.00  -1.56   0.00
F   0.00   0.00   1.56
F   0.00   0.00  -1.56
*
```

然而，若将 `SymThresh` 进一步提高到 $t=0.5$ 原子单位，点群识别算法就会失效（并输出异常警告），报告的点群降低为 C$_i$，其唯一的非平凡对称元素是反演中心。这是因为反演中心容易识别，也是程序较早检查的元素之一。识别失效的原因如下：对称性模块并不知道所给的几何结构是精确的，因此仍按一般输入处理。将 `SymThresh` 设为 $t=0.5$ Bohr 半径，意味着未知的精确原子位置可处于以输入位置为中心、半径为 $t=0.5$ 原子单位的球内。相邻氟原子的输入距离 $a=\sqrt{2}\,r$ 约为 $a\approx 2.21$ &#x212B; $\approx 4.17$ 原子单位，因而未知的精确距离 $d$ 可在下列区间内变化（见 {numref}`fig:essentials.symmetry.getting_started.symthresh`）：

$$d_{\rm min}=a-2t=3.17\:{\rm a. u.}\leq d\leq d_{\rm max}=a+2t=5.17\:{\rm a. u.}$$

类似地，对于两个相对的氟原子，其输入距离为 $a'=2r=5.90$ 原子单位，未知的精确距离 $d'$ 满足：

$$d'_{\rm min}=a'-2t=4.90\:{\rm a. u.}\leq d'\leq d'_{\rm max}=a'+2t=6.90\:{\rm a. u.}$$

由于 $d_{\rm max}>d'_{\rm min}$，$d$ 和 $d'$ 的可能取值区间重叠，*全部*十五个 F--F 距离因而都被视为相等。在三维空间中，不存在具有六个顶点且十五个顶点间距离均相等的立体，因此点群识别算法失效。

(fig:essentials.symmetry.getting_started.symthresh)=
```{figure} ../../images/symthresh.png

`SymThresh` 的取值 $t$、输入的一对原子间的距离 $a$，以及精确原子位置间距 $d$ 的允许区间 $[d_{\rm min},d_{\rm max}]$ 三者的关系。区间宽度为 $d_{\rm max}-d_{\rm min}=4t$。
```

(sec:essentials.symmetry.geomopt_using_sym)=
## 利用对称性进行几何优化

启用对称性进行几何优化时，ORCA 首先确定初始结构的点群，并将可能含有数值噪声的几何结构替换为具有严格对称性的结构。从 ORCA 6 起，在 `%Symmetry` 输入块中设置 `CleanUpGradient true`，即可要求优化器在优化的每一步规整梯度。程序通过投影去除梯度中所有非全对称分量，从而保证优化过程中分子的对称性不会降低。

默认情况下，每一步优化更新几何结构后，程序都会重新识别点群。可在 `%Symmetry` 输入块中设置 `SymRelaxOpt false` 关闭这一行为，此时分子的点群在整个优化过程中保持固定。

下表汇总了优化器在 `SymRelaxOpt` 和 `CleanUpGradient` 的不同组合下的行为：

| `SymRelaxOpt` | `CleanUpGradient` | 优化行为 |
| :-----------: | :---------------: | :-------- |
| `true` | `true` | 对称性可以升高，但不能降低。 |
| `true` | `false` | 对称性可以自由变化。 |
| `false` | `true` | 对称性保持固定。 |
| `false` | `false` | 不推荐此设置。 |

将两项都设为 `false` 会允许点群在优化过程中变化，却无法检测到这种变化，因此强烈不建议使用该组合。

(sec:essentials.symmetry.default_alignment)=
## 对称元素与坐标系的默认对齐方式

当 ORCA 识别分子点群且用户未选择特殊选项时，完整点群的对称元素按以下原则与坐标系对齐：

1. 默认将分子质心平移至原点。[^zmatnoatoms]若存在*唯一*一个在点群所有对称操作下均保持不动的点，质心即与该点重合。除 $C_s$、$C_n$ $(n\ge 1)$、$C_{nv}$ $(n\ge 2)$ 和 $C_{\infty v}$ 外，所有点群均属此情形。

2. 若分子具有唯一的最高阶对称轴，则将其取作 $z$ 轴。除 $C_1$、$C_i$、$C_s$、$D_2$、$D_{2h}$、立方点群及 $K_h$ 外，所有点群均适用。

3. 对于 $C_s$ 点群，将镜面取作 $xy$ 平面。

4. 对于 $C_{nv}$ $(n\ge 2)$ 点群，取一个垂直镜面作为 $xz$ 平面。

5. 对于 $D_n$ $(n\ge 3)$、$D_{nh}$ $(n\ge 3)$ 和 $D_{nd}$ $(n\ge 2)$ 点群，从垂直于最高阶轴的二重旋转轴中选取一根作为 $x$ 轴。

6. 对于 $D_2$、$D_{2h}$、$T$ 和 $T_h$ 点群，将三根相互正交的 $C_2$ 轴取作坐标轴。

7. 对于 $T_d$、$O$ 和 $O_h$ 点群，将三根相互正交的四重旋转轴或四重旋转反映轴取作坐标轴。

8. 对于 $I$ 和 $I_h$ 点群，从五组三根相互正交的 $C_2$ 轴中选取一组作为坐标轴。最接近 $z$ 轴的一对 $C_5$ 或 $S_{10}$ 轴位于 $yz$ 平面内。

9. 满足上述条件时，程序尽量少改变分子的取向。如果输入几何结构已经符合这些条件，则既不平移也不旋转分子。

若体系属于 $D_{nd}$（$n\ge 2$）或 $T_d$ 点群，且用户通过 `PreferC2v` 选择子群 $C_{2v}$，则改用以下规则：

- 对于 $D_{nd}$（$n\ge 2$），取一个对角镜面作为 $xz$ 平面。

- 对于 $T_d$，取包含 $z$ 轴的一个对角镜面作为 $xz$ 平面，即分子相对于默认取向绕 $z$ 轴旋转 45 度。

{numref}`tab:essentials.symmetry.default_alignment.point_groups_and_subgroups` 汇总了所有点群，并列出约化点群（完整点群与 $D_{2h}$ 的最大公共子群）的对称元素与坐标系的对齐方式。

(tab:essentials.symmetry.default_alignment.point_groups_and_subgroups)=

:::{list-table} 各点群及适用于电子结构计算的相应子群。
:header-rows: 3

* - 完整
  - 指标
  - 唯一
  - 是否适用于
  - 选用的
  - 子群的
* - 点群
  - $n$
  - 中心[^inversioncenter]
  - 平面
  - 子群
  - 对齐
* -
  -
  -
  - 分子[^column]
  -
  - 方式[^nextcolumn]
* - $C_1$
  -
  - 否
  - 否
  - $C_1$
  -
* - $C_i$
  -
  - $i$
  - 否
  - $C_i$
  -
* - $C_s$
  -
  - 否
  - 是
  - $C_s$
  -
* - $C_n$
  - 奇数
  - 否
  - 否
  - $C_1$
  -
* -
  - 偶数
  - 否
  - 否
  - $C_2$
  - $z$ 轴
* - $C_{nv}$
  - 奇数
  - 否
  - 否
  - $C_s$
  - $xz$ 平面
* -
  - 偶数
  - 否
  - 当 $n=2$ 时
  - $C_{2v}$
  - $z$, $xz$, $yz$
* - $C_{nh}$
  - 奇数
  - 是
  - 是
  - $C_s$
  - $xy$ 平面
* -
  - 偶数
  - $i$
  - 是
  - $C_{2h}$
  - $z$, $xy$
* - $D_n$
  - 奇数
  - 是
  - 否
  - $C_2$
  - $x$ 轴
* -
  - 偶数
  - 是
  - 否
  - $D_2$
  -
* - $D_{nh}$
  - 奇数
  - 是
  - 是
  - $C_{2v}$
  - $x$, $xy$, $xz$
* -
  - 偶数
  - $i$
  - 是
  - $D_{2h}$
  -
* - $D_{nd}$
  - 奇数
  - $i$
  - 否
  - $C_{2h}$
  - $x$, $yz$
* -
  - 偶数
  - 是
  - 否
  - $D_2$
  -
* -
  -
  -
  -
  - $C_{2v}$
  - $z$, $xz$, $yz$
* - $S_{2n}$
  - 奇数
  - $i$
  - 否
  - $C_i$
  -
* -
  - 偶数
  - 是
  - 否
  - $C_2$
  - $z$ 轴
* - $T$
  -
  - 是
  - 否
  - $D_2$
  -
* - $T_h$
  -
  - $i$
  - 否
  - $D_{2h}$
  -
* - $T_d$
  -
  - 是
  - 否
  - $D_2$
  -
* -
  -
  -
  -
  - $C_{2v}$
  - $z$, $xz$, $yz$
* - $O$
  -
  - 是
  - 否
  - $D_2$
  -
* - $O_h$
  -
  - $i$
  - 否
  - $D_{2h}$
  -
* - $I$
  -
  - 是
  - 否
  - $D_2$
  -
* - $I_h$
  -
  - $i$
  - 否
  - $D_{2h}$
  -
* - $C_{\infty v}$
  -
  - 否
  - 否
  - $C_{2v}$
  - $z$, $xz$, $yz$
* - $D_{\infty h}$
  -
  - $i$
  - 否
  - $D_{2h}$
  -
* - $K_h$
  -
  - $i$
  - 否
  - $D_{2h}$
  -
:::

(sec:essentials.symmetry.irreps_of_d2h)=
## $D_{2h}$ 及其子群的不可约表示

{numref}`tab:essentials.symmetry.irreps_of_d2h.species_table_c2v`、{numref}`tab:essentials.symmetry.irreps_of_d2h.species_table_d2` 和 {numref}`tab:essentials.symmetry.irreps_of_d2h.species_table_d2h` 列出了 ORCA 在电子结构计算中支持的点群的不可约表示（亦称对称种）、相应的特征标以及不可约表示的直积表。对于依赖于对称元素相对于坐标系取向的数据，采用 Mulliken 的约定 {cite}`mulliken1955sym`。这一做法符合 IUPAC 的建议 {cite}`schutte1997sym`。

(tab:essentials.symmetry.irreps_of_d2h.species_table_c2v)=
:::{list-table} $C_{2v}$ 点群的对称种及其直积表。$C_{2v}$ 的对称种表对应文献 {cite}`mulliken1955sym` 的表 III。对坐标轴作循环置换，可得到各列中二重轴与镜面的不同取向。

* - $\begin{array}{@{}c@{\hspace{10mm}}c@{}}
       \begin{array}[b]{|c|cccc|}\hline
                &      & C_2(z) & \sigma_v(xz) & \sigma_v(yz) \\
         C_{2v} &   E  & C_2(x) & \sigma_v(xy) & \sigma_v(xz) \\
                &      & C_2(y) & \sigma_v(yz) & \sigma_v(xy) \\\hline
          A_1   &  +1  &   +1   &      +1      &      +1      \\
          A_2   &  +1  &   +1   &      -1      &      -1      \\
          B_1   &  +1  &   -1   &      +1      &      -1      \\
          B_2   &  +1  &   -1   &      -1      &      +1      \\\hline
       \end{array} &
       \begin{array}[b]{|c|cccc|}\hline
         \times &  A_1  &  A_2  &  B_1  &  B_2  \\\hline
          A_1   &  A_1  &  A_2  &  B_1  &  B_2  \\
          A_2   &  A_2  &  A_1  &  B_2  &  B_1  \\
          B_1   &  B_1  &  B_2  &  A_1  &  A_2  \\
          B_2   &  B_2  &  B_1  &  A_2  &  A_1  \\\hline
       \end{array}
     \end{array}$
:::

(tab:essentials.symmetry.irreps_of_d2h.species_table_d2)=
:::{list-table} $D_2$ 点群的对称种及其直积表。从 $D_{2h}$ 的对称种表（见 {numref}`tab:essentials.symmetry.irreps_of_d2h.species_table_d2h`）去掉反演中心及各镜面，即得到 $D_2$ 的对称种表。

* - $\begin{array}{@{}c@{\hspace{10mm}}c@{}}
       \begin{array}{|l|cccc|}\hline
         D_2    &   E  & C_2(z) & C_2(y) & C_2(x) \\\hline
         A      &  +1  &   +1   &   +1   &   +1   \\
         B_1    &  +1  &   +1   &   -1   &   -1   \\
         B_2    &  +1  &   -1   &   +1   &   -1   \\
         B_3    &  +1  &   -1   &   -1   &   +1   \\\hline
       \end{array} &
       \begin{array}{|c|cccc|}\hline
         \times & A    &   B_1  &   B_2  &   B_3  \\\hline
         A      & A    &   B_1  &   B_2  &   B_3  \\
         B_1    & B_1  &   A    &   B_3  &   B_2  \\
         B_2    & B_2  &   B_3  &   A    &   B_1  \\
         B_3    & B_3  &   B_2  &   B_1  &   A    \\\hline
       \end{array}
     \end{array}$
:::

(tab:essentials.symmetry.irreps_of_d2h.species_table_d2h)=
:::{list-table} $D_{2h}$ 点群的对称种及其直积表。$D_{2h}$ 的对称种表对应文献 {cite}`mulliken1955sym` 的表 IV。

* - $\begin{array}{@{}c@{}}
      \begin{array}{|l|cccccccc|}\hline
        D_{2h} &   E  & C_2(z) & C_2(y) & C_2(x) &  i & \sigma(xy) & \sigma(xz) & \sigma(yz) \\\hline
        A_g    &  +1  &   +1   &   +1   &   +1   & +1 &     +1     &     +1     &     +1     \\
        B_{1g} &  +1  &   +1   &   -1   &   -1   & +1 &     +1     &     -1     &     -1     \\
        B_{2g} &  +1  &   -1   &   +1   &   -1   & +1 &     -1     &     +1     &     -1     \\
        B_{3g} &  +1  &   -1   &   -1   &   +1   & +1 &     -1     &     -1     &     +1     \\
        A_u    &  +1  &   +1   &   +1   &   +1   & -1 &     -1     &     -1     &     -1     \\
        B_{1u} &  +1  &   +1   &   -1   &   -1   & -1 &     -1     &     +1     &     +1     \\
        B_{2u} &  +1  &   -1   &   +1   &   -1   & -1 &     +1     &     -1     &     +1     \\
        B_{3u} &  +1  &   -1   &   -1   &   +1   & -1 &     +1     &     +1     &     -1     \\\hline
      \end{array} \\[3mm]
      \begin{array}{|c|cccccccc|}\hline
        \times & A_g    & B_{1g} & B_{2g} & B_{3g} & A_u    & B_{1u} & B_{2u} & B_{3u} \\\hline
        A_g    & A_g    & B_{1g} & B_{2g} & B_{3g} & A_u    & B_{1u} & B_{2u} & B_{3u} \\
        B_{1g} & B_{1g} & A_g    & B_{3g} & B_{2g} & B_{1u} & A_u    & B_{3u} & B_{2u} \\
        B_{2g} & B_{2g} & B_{3g} & A_g    & B_{1g} & B_{2u} & B_{3u} & A_u    & B_{1u} \\
        B_{3g} & B_{3g} & B_{2g} & B_{1g} & A_g    & B_{3u} & B_{2u} & B_{1u} & A_u    \\
        A_u    & A_u    & B_{1u} & B_{2u} & B_{3u} & A_g    & B_{1g} & B_{2g} & B_{3g} \\
        B_{1u} & B_{1u} & A_u    & B_{3u} & B_{2u} & B_{1g} & A_g    & B_{3g} & B_{2u} \\
        B_{2u} & B_{2u} & B_{3u} & A_u    & B_{1u} & B_{2g} & B_{3g} & A_g    & B_{1u} \\
        B_{3u} & B_{3u} & B_{2u} & B_{1u} & A_u    & B_{3g} & B_{2g} & B_{1g} & A_g    \\\hline
      \end{array}
    \end{array}$
:::

(sec:essentials.symmetry.orca_and_molpro)=
## ORCA 与 MOLPRO

有人工智能声称，在 $C_{2v}$、$D_2$ 和 $D_{2h}$ 点群的不可约表示方面，MOLPRO 与 ORCA 采用不同的约定。为此，我们详细比较了两者给出的轨道不可约表示，并展示这两个程序的约定在所有情形下完全一致。

(sec:essentials.symmetry.orca_and_molpro.d2h)=
### $D_{2h}$ 点群

以乙烯为 $D_{2h}$ 点群的例子。{numref}`tab:essentials.symmetry.orca_and_molpro.d2h.ethene_orientation_x_xy` 给出采用 cc-pVDZ 基组的限制性 Hartree-Fock 计算结果，其中 C=C 键沿 $x$ 轴，H 原子在 $xy$ 平面内。可以验证，绕 $x$ 轴旋转分子会使不可约表示中的轴 1 与轴 2 互换（因为轴 3 对应 $x$ 轴）；对分子的坐标轴作循环置换，则对应于对轴 1、2、3 作循环置换。

(tab:essentials.symmetry.orca_and_molpro.d2h.ethene_orientation_x_xy)=
:::{list-table} 乙烯：C 原子位于 $x$ 轴上，H 原子位于 $xy$ 平面内。

* - $\begin{array}{@{}cc@{}}
       \begin{array}{|c|ccc|}\hline
         \mbox{Atom} & x/\AA & y/\AA & z/\AA \\\hline
         \mbox{C} & +0.6695 & \phantom{+}0.0000 & 0.0000 \\
         \mbox{C} & -0.6695 & \phantom{+}0.0000 & 0.0000 \\
         \mbox{H} & +1.2321 &           +0.9289 & 0.0000 \\
         \mbox{H} & +1.2321 &           -0.9289 & 0.0000 \\
         \mbox{H} & -1.2321 &           +0.9289 & 0.0000 \\
         \mbox{H} & -1.2321 &           -0.9289 & 0.0000 \\\hline
       \end{array} &
       \begin{array}{|c|c|r|l|}\hline
         \mbox{Orbital} & \mbox{Occup.} & \mbox{Energy}~~~~~ & ~\mbox{Irrep.} \\\hline
         \phantom{0}0 & 2 & -11.237417 & 1\mbox{-}A_g    \\
         \phantom{0}1 & 2 & -11.235810 & 1\mbox{-}B_{3u} \\
         \phantom{0}2 & 2 &  -1.029644 & 2\mbox{-}A_g    \\
         \phantom{0}3 & 2 &  -0.788557 & 2\mbox{-}B_{3u} \\
         \phantom{0}4 & 2 &  -0.638736 & 1\mbox{-}B_{2u} \\
         \phantom{0}5 & 2 &  -0.580339 & 3\mbox{-}A_g    \\
         \phantom{0}6 & 2 &  -0.504036 & 1\mbox{-}B_{1g} \\
         \phantom{0}7 & 2 &  -0.372710 & 1\mbox{-}B_{1u} \\
         \phantom{0}8 & 0 &   0.166860 & 1\mbox{-}B_{2g} \\
                   24 & 0 &   1.130432 & 1\mbox{-}B_{3g} \\
                   28 & 0 &   1.291218 & 1\mbox{-}A_u    \\\hline
       \end{array}
     \end{array}$
:::

(sec:essentials.symmetry.orca_and_molpro.d2)=
### $D_2$ 点群

将乙烯分子的 H--C=C--H 二面角扭转 5 度，使点群降为 $D_2$。RHF/cc-pVDZ 计算结果见 {numref}`tab:essentials.symmetry.orca_and_molpro.d2.twisted_ethene_x_xy`。与前例一样，绕 $x$ 轴旋转分子会使不可约表示中的轴 1 与轴 2 互换，对分子的坐标轴作循环置换则对应于对轴 1、2、3 作循环置换。

(tab:essentials.symmetry.orca_and_molpro.d2.twisted_ethene_x_xy)=
:::{list-table} 扭转后的乙烯：C 原子位于 $x$ 轴上，H 原子靠近 $xy$ 平面。

* - $\begin{array}{@{}cc@{}}
       \begin{array}{|c|ccc|}\hline
         \mbox{Atom} & x/\AA & y/\AA & z/\AA \\\hline
         \mbox{C} & +0.6695 & \phantom{+}0.0000 & \phantom{+}0.0000 \\
         \mbox{C} & -0.6695 & \phantom{+}0.0000 & \phantom{+}0.0000 \\
         \mbox{H} & +1.2321 &           +0.9280 &           +0.0405 \\
         \mbox{H} & +1.2321 &           -0.9280 &           -0.0405 \\
         \mbox{H} & -1.2321 &           +0.9280 &           -0.0405 \\
         \mbox{H} & -1.2321 &           -0.9280 &           +0.0405 \\\hline
       \end{array} &
       \begin{array}{|c|c|r|l|}\hline
         \mbox{Orbital} & \mbox{Occup.} & \mbox{Energy}~~~~~ & \mbox{Irrep.} \\\hline
         0 & 2 & -11.237424 & 1\mbox{-}A   \\
         1 & 2 & -11.235818 & 1\mbox{-}B_3 \\
         2 & 2 &  -1.029652 & 2\mbox{-}A   \\
         3 & 2 &  -0.788570 & 2\mbox{-}B_3 \\
         4 & 2 &  -0.638600 & 1\mbox{-}B_2 \\
         5 & 2 &  -0.580350 & 3\mbox{-}A   \\
         6 & 2 &  -0.504549 & 1\mbox{-}B_1 \\
         7 & 2 &  -0.372071 & 2\mbox{-}B_1 \\
         8 & 0 &   0.166293 & 2\mbox{-}B_2 \\\hline
       \end{array}
     \end{array}$
:::

(sec:essentials.symmetry.orca_and_molpro.c2v)=
### $C_{2v}$ 点群

以甲醛为 $C_{2v}$ 点群的例子。C=O 键沿 $z$ 轴，分子平面包含 $z$ 轴。RHF/cc-pVDZ 计算结果见 {numref}`tab:essentials.symmetry.orca_and_molpro.c2v.formaldehyde_z_xz`。绕 $z$ 轴旋转会使不可约表示 $B_1$ 和 $B_2$ 互换，而循环置换分子的坐标轴则没有影响。

(tab:essentials.symmetry.orca_and_molpro.c2v.formaldehyde_z_xz)=
:::{list-table} 甲醛：C=O 键位于 $z$ 轴上，分子平面为 $xz$ 平面。

* - $\begin{array}{@{}cc@{}}
       \begin{array}{|c|ccc|}\hline
         \mbox{Atom} & x/\AA & y/\AA & z/\AA \\\hline
         \mbox{C} & \phantom{+}0.0000 & 0.0000 & -0.6027 \\
         \mbox{O} & \phantom{+}0.0000 & 0.0000 & +0.6023 \\
         \mbox{H} &           +0.9432 & 0.0000 & -1.1897 \\
         \mbox{H} &           -0.9432 & 0.0000 & -1.1897 \\\hline
       \end{array} &
       \begin{array}{|c|c|r|l|}\hline
         \mbox{Orbital} & \mbox{Occup.} & \mbox{Energy}~~~~~ & \mbox{Irrep.} \\\hline
         \phantom{0}0 & 2 & -20.576275 & 1\mbox{-}A_1 \\
         \phantom{0}1 & 2 & -11.346907 & 2\mbox{-}A_1 \\
         \phantom{0}2 & 2 &  -1.404234 & 3\mbox{-}A_1 \\
         \phantom{0}3 & 2 &  -0.863150 & 4\mbox{-}A_1 \\
         \phantom{0}4 & 2 &  -0.686742 & 1\mbox{-}B_1 \\
         \phantom{0}5 & 2 &  -0.646114 & 5\mbox{-}A_1 \\
         \phantom{0}6 & 2 &  -0.529657 & 1\mbox{-}B_2 \\
         \phantom{0}7 & 2 &  -0.434972 & 2\mbox{-}B_1 \\
         \phantom{0}8 & 0 &   0.135844 & 2\mbox{-}B_2 \\
                   19 & 0 &   1.155023 & 1\mbox{-}A_2 \\\hline
       \end{array}
     \end{array}$
:::

(sec:essentials.symmetry.input_block_options)=
## `%Symmetry` 输入块的可用选项

{numref}`tab:essentials.symmetry.input_block_options.symmetry_block` 列出 `%Symmetry`（或 `%Sym`）输入块的可用选项。为兼容旧版本，`SymThresh` 和 `SymRelax` 也可在 `%Method` 输入块中指定，但这种写法已弃用，新输入文件中不建议采用。

:::{tabularcolumns} \Y{0.2}\Y{0.1}\Y{0.15}\Y{0.55}
:::
(tab:essentials.symmetry.input_block_options.symmetry_block)=
:::{list-table} `%Symmetry`（`%Sym`）输入块的选项
:header-rows: 1
:class: longtable

* - 选项
  - 类型
  - 默认值
  - 说明
* - `UseSymmetry`
  - 布尔型
  - `True`
  - 即使输入文件包含 `%Symmetry` 块，也可将此选项设为 `False` 以关闭对称性。
* - `UseSym`
  - 布尔型
  - `True`
  - 同 `UseSymmetry`。
* - `SymThresh`
  - 实数
  - $10^{-4}$
  - 点群识别时，若两个顶点的距离小于此阈值（原子单位），则视为同一点。
* - `PreferC2v`
  - 布尔型
  - `False`
  - 当 $C_{2v}$ 和 $D_2$ 均适用于电子结构计算时，指定是否优先使用 $C_{2v}$（对应于 $n$ 为奇数的 $D_{nd}$ 点群和 $T_d$ 点群）。
* - `PointGroup`
  - 字符串
  - 空字符串
  - 若通过此选项指定点群，程序将跳过点群识别。用户须确保分子在坐标系中的取向符合 {ref}`sec:essentials.symmetry.default_alignment` 的约定。点群标签必须用双引号括起，否则 ORCA 会报告赋值无效。
* - `SymRelaxSCF`
  - 布尔型
  - `False`
  - 指定 SCF 迭代期间是否允许各不可约表示的轨道占据数发生变化。
* - `SymRelaxOpt`
  - 布尔型
  - `True`
  - 指定是否在几何优化的每一步重新识别点群。设为 `True` 时允许点群自由变化；否则，无论当前结构与理想结构的偏差超过 `SymThresh` 多少，每一步都强制施加初始点群的对称性。
* - `CleanUpCoords`
  - 布尔型
  - `True`
  - 指定是否按自动识别或用户指定的点群规整分子几何结构。即使 `CleanUpCoords` 为 `False`，程序也会临时计算对称化坐标；若相对于原始结构的最大偏差超过 `SymThresh`，则打印警告。
* - `CleanUpGeom`
  - 布尔型
  - `True`
  - 同 `CleanUpCoords`。
* - `CleanUpGrad`
  - 布尔型
  - `True`
  - 指定是否用分子的完整点群投影去除梯度中的全部非全对称分量。这可保证整个优化过程中点群的对称性不降低。
* - `CleanUpGradient`
  - 布尔型
  - `True`
  - 同 `CleanUpGrad`。
* - `Print`
  - 整数
  - 1
  - 控制对称性处理，特别是点群识别的输出量。0：识别点群时不输出；1：常规输出；2：详细信息；3：调试输出。
* - `PrtSALC`
  - 整数
  - 0
  - 控制构建原子轨道的对称性匹配线性组合（SALC）时的输出量。0：不输出对称性匹配轨道的信息；1：常规输出；2：详细信息（例如 SALC 本身）；3：调试输出。
:::

[^zmatnoatoms]: 在极特殊的情况下，若 Z 矩阵不含任何有质量的原子，则改用几何中心。

[^inversioncenter]: $i$ 表示反演中心。“是”表示存在*唯一*一个在该点群全部对称操作下保持不动的点。

[^column]: 此列表示给定点群是否可能是平面分子的*完整*点群。

[^nextcolumn]: 此列列出*默认*与约化点群的对称元素重合的坐标系元素（轴或平面）。约化点群是完整点群与 $D_{2h}$ 的最大公共子群。若完整点群具有唯一的主对称轴（即最高阶轴），假定该轴与 $z$ 轴重合。
