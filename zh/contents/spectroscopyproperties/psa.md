(sec:spectroscopyproperties.psa)=
```{index} 极性表面积
```
# 极性表面积

极性表面积（PSA）定义为分子中所有极性原子所占表面积之和。{cite}`clark2011psa` 在药物发现和药物化学等领域，PSA 是一种重要的化学描述符。计算 PSA 的方法有多种。ORCA 采用三维极性表面积（3D-PSA）方法，在分子周围构建空腔，再将空腔表面中归属于各极性原子的面积相加，即得极性表面积。

溶质周围的空腔以 $\approx 5.0$Å$^{-2}$ 的网格点密度离散化，各原子的半径与 ORCA 的 C-PCM 高斯电荷方案中所用的半径相同（详情见 {ref}`sec:essentials.solvationmodels.gaussian_charge`）。可在 `%method` 块的 `psa` 子块中要求计算 PSA：

```orca
%method
  psa
    DoPSA true
  end
end
```

默认情况下，PSA 算法将以下原子视为极性原子：

1. 氧原子
2. 氮原子
3. 与第 1 或第 2 项所列原子相连的氢原子

除默认的极性原子外，用户还可按元素或逐个原子指定其他极性原子。按元素指定时须给出原子序数。下例将所有硫原子视为极性原子：

```orca
%method
  psa
    DoPSA true
    Elements 16
  end
end
```

逐个指定时须给出原子索引（第一个原子的索引为 0）：

```orca
%method
  psa
    DoPSA true
    Atoms 20,21
  end
end
```

输出文件在布居分析之后列出 PSA 数据。例如，对于以下输入：

```orca
!RHF def2-SVP

%method
  psa
    DoPSA true
  end
end

*XYZ 0 1
H              2.8822066487827565             0.5421361617483789            -0.2169235519471963
H             -1.0939237428396535             2.0333590908773291             0.8178382710821237
H             -0.8671721485014933            -1.4404422652151212            -1.2883073049662963
O              1.4374912901264865            -1.0239218890932011            -1.1710647169631865
O             -0.6987163223433933            -0.4465414490016609             1.6848317100318135
O              1.9962142246693064             0.7374533176783589             0.1365676742466137
O             -1.0767951988352435             1.5167119511663789            -0.0004194112445863
O             -1.4099882606077534            -0.7557861092053111            -0.8650470722603465
C              1.1399690255231270            -0.1513379111009111            -0.3870191737434063
P             -0.6002353952178233             0.0073274685230089             0.2835692177170837
*
```

ORCA 输出文件将列出以下内容：

```orca
--------------------------------
POLAR SURFACE AREA CALCULATION
--------------------------------

  ATOM     PSA(Angstroem^2)
  0 H          6.735519
  1 H          6.866059
  2 H          5.870982
  3 O         17.302148
  4 O         18.547971
  5 O         14.484736
  6 O         14.809894
  7 O         14.656963

Total         99.274272
```

其中列出了分子中各极性原子对 PSA 的贡献以及总 PSA。

用户还可要求计算非极性表面积，即分子表面中归属于非极性原子的那部分面积。在 `psa` 子块中设置 `printnonpsa` 标志即可启用此功能（默认为 false）：

```orca
%method
  psa
    DoPSA true
    printnonpsa true
  end
end
```

输出同样分别列出各原子的贡献和总面积。对于上例的输入，ORCA 输出如下：

```orca
-----------------------------------
NON-POLAR SURFACE AREA CALCULATION
-----------------------------------

  ATOM     Non-PSA(Angstroem^2)
  8 C          9.124731
  9 P          7.349373

Total         16.474104
```

(sec:spectroscopyproperties.psa.keywords)=
## 关键词

:::{tabularcolumns} \Y{0.30}\Y{0.22}\Y{0.48}
:::
(tab:spectroscopyproperties.psa.keywords.block)=
:::{flat-table} `%method` `psa` 子块中用于计算极性表面积的输入关键词。
:header-rows: 1
:class: footnotesize

* - 关键词
  - 选项
  - 说明

* - `DoPSA`
  - `true`
  - 启用 PSA 计算

* - `Elements`
  - `<atomic numbers>`
  - 额外指定的元素，其所有原子均视为极性原子

* - `Atoms`
  - `<atom indices>`
  - 额外指定为极性原子的单个原子（索引从 0 开始）

* - `PrintnonPSA`
  - `true`
  - 计算非极性表面积

:::
