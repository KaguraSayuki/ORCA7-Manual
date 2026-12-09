```{index} orca_2json
```

(sec:orca_2json)=
# orca_2json

此工具可与其他程序交换 ORCA 数据，既支持几何结构、轨道和基组等外部数据，也支持单电子积分和双电子积分等内部数据。

(sec:orca_2json.exportData)=
## 导出 ORCA 数据

程序从 `.gbw` 文件或 `.uno`、`.mp2nat`、`.qro` 等等效文件中读取几何结构、基组和分子轨道等信息，并计算积分，以标准 JSON 格式导出这些数据。若要导出密度信息，还须有相应的 `.densities` 文件。此程序可从命令行独立调用。

**语法：**
```orca
orca_2json BaseName.gbw -options
or
orca_2json BaseName.mp2nat -options
or
orca_2json BaseName.uno -options
```


可用下列命令行选项指定 ASCII 或二进制 JSON 格式。一次可以指定多种格式。

```orca
  -json             Write ASCII JSON file (default)
  -bson             Write binary JSON file
  -ubjson           Write universal binary JSON specification file
  -msgpack          Write MessagePack file
```

此外还有两个选项。第一个选项可将 basename.property.txt 文件转换为相应的 JSON 格式文件（见 {ref}`sec:orca_2json.availableinformation.propertyFile`）。

```orca
   -property        Translate a *.txt property file to a *.json one
```

orca_2json 还可从 json 文件生成 .gbw 文件，需使用 `-gbw` 选项（见 {ref}`sec:orca_2json.importData`）。

```orca
   -gbw        Create a GBW file from a json one
```

(sec:orca_2json.exportData.input)=
### 从 ORCA 作业自动导出
还可通过如下输入，在 ORCA 作业结束时自动对 GBW 文件运行 `orca_2json`：

```orca
%output
  JSONGBWFile true
end
```
程序将直接执行 `orca_2json BaseName.gbw`，不附加命令行选项。若存在适用的配置文件，则按其中的设置执行（见下文）。

(sec:orca_2json.configurationFiles)=
## 配置文件

可以通过配置文件细化 JSON 文件的内容。原子信息、几何结构和电荷等数据始终写入输出文件（见 {ref}`sec:orca_2json.availableinformation.basic`）。其他数据可通过 JSON 格式配置文件中的关键词指定。既可为每个 ORCA 输出文件分别设置配置，也可对目录下所有文件使用同一配置。没有配置文件时，除密度和积分外，**所有**可用数据都会写入文件。密度和积分的数据量很大，仅在配置文件中明确指定时才会导出。


可以按基本文件名指定配置文件：

```orca
BaseName.json.conf
```

也可指定整个目录内所有导出操作共用的全局配置文件：

```orca
orca.json.conf
```

配置文件中的大多数关键词可用 true 或 false 启用或禁用。密度和输出格式等关键词有多种选项，须以列表给出所需的值。未明确选取的选项将被略去。

**配置文件结构**：

```orca
{
	"keyword": true/false,
	...
	"keyword": true/false,
	"keyword": ["option",...."option"]
	...
}
```

**示例**
```json
{
  "MOCoefficients":false,
  "BasisSet":false
}
```
若在工作目录中使用上述配置文件，*orca_2json* 将跳过分子轨道系数和基组信息的导出。

**示例**

下面的配置文件示例包含大多数可用关键词。除了基组信息和指定的积分，此处还要求导出密度文件中存储的全部密度，其余项目均禁用。输出格式选用 ASCII JSON 和二进制 JSON。也可以指定特定的密度文件，例如使用 `"Densities": ["scfr"]`。

```json
{
	"MOCoefficients": false,
	"Basisset": true,
	"1elPropertyIntegrals": ["dipole", "quadrupole", "velocity", "printLinMom", "angular_momentum", "higherMoment", "soc"],
	"1elPropertyRelIntegrals": ["dipole", "quadrupole", "angular_momentum", "soc"],
	"1elIntegrals": ["H", "S", "T", "V", "HMO"],
	"1elIntegralsRel": ["H", "S", "T", "V", "HMO"],
  "FockMatrix": ["F", "J", "K", "VXC", "Vsol"],
	"Vaux": false,
	"AuxBasisType": "AuxC",
	"FullTrafo": false,
	"OrbWin": [0,0,0,0,0,0,0,0],
	"2elIntegrals": [ "MO_IJKL", "RI_IAV", "RI_IJKL"],
	"2elNonRedIntegrals": false,
	"2elNonRedRIIntegrals": false,
	"MullikenCharge": false,
	"LoewdinCharge": false,
	"Densities": ["all"],
	"JSONFormats": ["json", "bson"]
}
```

(sec:orca_2json.availableproperties)=
## 可导出的信息

(sec:orca_2json.availableinformation.propertyFile)=
### 性质文件

除下文介绍的各类数据外，orca_2json 还可将 ORCA 的性质文件（basename.property.txt）转换为 JSON 文件。通过此选项可读取性质文件中存储的全部性质。性质文件详见 {ref}`sec:property_file.detailed`。

**语法**如下：

```orca
orca_2json basename -property
```

*其中*

*basename* 为性质文件的名称，**不含**扩展名 *property.txt*。

**示例**

若使用以下 ORCA 输入文件（名为 test.inp）：

```orcainput
!HF
*xyz 0 1
  H 0.0 0.0 0.0
  H 0.0 0.0 0.8
*
```

ORCA 会在磁盘上生成名为 *"test.property.txt"* 的文件，其开头如下：

```text
*************************************************
******************* ORCA 6.0.1 ******************
*************************************************
$Calculation_Status
   &GeometryIndex 1
   &version [&Type "String"] "6.0.1"
   &progName [&Type "String"] "LeanSCF"
   &Status [&Type "String"] "NORMAL TERMINATION"
$End
$Geometry
   &GeometryIndex 1
   &NAtoms [&Type "Integer"] 2
   &NCorelessECP [&Type "Integer"] 0
   &NGhostAtoms [&Type "Integer"] 0
   &CartesianCoordinates [&Type "Coordinates", &Dim(2,4), &Units "Bohr"]
              H      0.000000000000    0.000000000000    0.000000000000
              H      0.000000000000    0.000000000000    1.511780907137
$End
$SCF_Energy
   &GeometryIndex 1
   &totalEnergy [&Type "Double"]      -1.1271129220233282e+00
$End
```

随后按如下方式运行 *orca_2json*：

```orca
orca_2json test -property
```

ORCA 会在磁盘上生成名为 *"test.property.json"* 的新文件，其中对应的部分如下：

```json
{
  "Calculation_Status": {
      "Status": "NORMAL TERMINATION",
      "progName": "LeanSCF",
      "version": "6.0.x"
  },
  "Geometries": [
    {
      "Geometry": {
        "Coordinates": {
            "Cartesians": [
                [
                    "H",
                    0.0,
                    0.0,
                    0.0
                ],
                [
                    "H",
                    0.0,
                    0.0,
                    1.511780907137
                ]
            ],
            "Type": "Cartesians",
            "Units": "a.u."
        },
        "NAtoms": 2,
        "NCorelessECP": 0,
        "NGhostAtoms": 0
      },
      "SCF_Energy": {
        "totalEnergy": -1.1271129220233282
      }
    }
  ]
}
```

:::{note}
自 ORCA 6.0 以来，`property.json` 的结构和部分性质分量已有变化。
6.0 版 `property.txt` 文件可以部分转换为当前的 JSON 格式，但可能丢失一些数据，程序会为此发出警告。
:::

(sec:orca_2json.availableinformation.basic)=
### 基本信息
下列基本信息始终写入 JSON 文件：

|              |     |                 |
|:-------------|:---:|:----------------|
| 每个原子     | \-  | Coords          |
|              | \-  | ElementLabel    |
|              | \-  | ElementNumber   |
|              | \-  | Idx             |
|              | \-  | NuclearCharge   |
| 每个分子 | \-  | BaseName        |
|              | \-  | Charge          |
|              | \-  | CoordinateUnits |
|              | \-  | HFTyp           |
|              | \-  | Multiplicity    |
|              | \-  | PointGroup      |

例如，即使在配置文件中将所有选项均设为 false：

```json
{
  "MOCoefficients": false,
  "Basisset": false,
  "MullikenCharge": false,
  "LoewdinCharge": false,
  "JSONFormats": ["json"]
}
```

仍会生成 JSON 文件。对于 H2 分子，文件内容应如下所示：

 ```json
{
  "Molecule": {
    "Atoms": [
      {
        "Coords": [
          0.0,
          0.0,
          0.0
        ],
        "ElementLabel": "H",
        "ElementNumber": 1,
        "Idx": 0,
        "NuclearCharge": 1.0
      },
      {
        "Coords": [
          0.0,
          0.0,
          0.8
        ],
        "ElementLabel": "H",
        "ElementNumber": 1,
        "Idx": 1,
        "NuclearCharge": 1.0
      }
    ],
    "BaseName": "test",
    "Charge": 0,
    "CoordinateUnits": "Angs",
    "HFTyp": "RHF",
    "Multiplicity": 1,
    "PointGroup": "C1"
  },
  "ORCA Header": {
    "Date": "2024-06-03 00:06:37 +0200",
    "Git": "548015a5a0",
    "Version": "                         Program Version 6.0  -  CURRENT   -\n"
  }
}
```

(sec:orca_2json.availableinformation.densities)=
### 密度

*orca_2json* 也可将计算所得的密度导出为 JSON 格式。

|                 |     |                                               |
|:----------------|:---:|:----------------------------------------------|
| Densities       | \-  | .densities 文件中可用的密度 |

#### 2RDM

自 ORCA 6.1.0 起，可以将 AutoCI 模块在分子轨道（MO）基下计算的二阶约化密度矩阵（2RDM）导出为 JSON 格式。
可用选项见 [AutoCI 关键词表](tab:modelchemistries.autoci.keywords.block)。
2RDM 单独保存在 `.RDM2` 文件中。`.densities` 文件不包含这些矩阵。计算结束后程序默认删除 `.RDM2` 文件。要保留这些文件，请设置：
```orca
%autoci
  KeepDens2 true
end
```
可导出的 2RDM 如下：
- `RDM2` (RHF, $\Gamma_{qs}^{pr}$)
- `RDM2_aa` (UHF, $\Gamma_{q_\alpha s_\alpha}^{p_\alpha r_\alpha}$)
- `RDM2_ab` (UHF, $\Gamma_{q_\alpha s_\beta}^{p_\alpha r_\beta}$)
- `RDM2_bb` (UHF, $\Gamma_{q_\beta s_\beta}^{p_\beta r_\beta}$)

考虑一般的 CI 二阶约化密度矩阵：

$
\Gamma_{qs}^{pr} = \frac{1}{2} \langle \Psi | e_{pqrs} | \Psi \rangle = \frac{1}{2} \langle \Psi | E_{pq} E_{rs} - \delta_{rq} E_{ps} | \Psi \rangle .
$

对于每个可用的 `p`、`q` 组合，JSON 文件中均有一个以 `r` 和 `s` 为行列索引的矩阵。`p`、`q`、`r`、`s` 的取值从 `0` 起，范围由基函数数目决定。例如，假设仅有 2 个基函数，且 2RDM 的所有矩阵元均设为 0，则会生成如下 JSON 数据。

```json
{
    "Densities": {
        "RDM2": {
            "0,0": [[0.0, 0.0], [0.0, 0.0]] // p=0, q=0
            "0,1": [[0.0, 0.0], [0.0, 0.0]] // p=0, q=1
            "1,0": [[0.0, 0.0], [0.0, 0.0]] // p=1, q=0
            "1,1": [[0.0, 0.0], [0.0, 0.0]] // p=1, q=1
        }
    }
}
```

注意，弛豫 2RDM 已作对称化处理，具备如下置换对称性：

$
\Gamma_{qs}^{pr} = \Gamma_{ps}^{qr} = \Gamma_{qr}^{ps} = \Gamma_{pr}^{qs} = \Gamma_{sq}^{rp} = \Gamma_{rq}^{sp} = \Gamma_{sp}^{rq} = \Gamma_{rp}^{sq}.
$

#### 语法
*"Densities" : [list of densities]*

其中，*list of densities* 为字符串列表，各字符串分别指定所需的密度。

**注意**　密度数据可能很大，因此默认不导出到 JSON 文件。

**注意**　使用空列表（*"Densities" : []*）会导致程序崩溃。

**注意**　使用字符串 "All" 可导出全部可用密度。


(sec:orca_2json.availableinformation.electronintegrals)=
### 电子积分

可导出的电子积分见下表。

|                         |     |                                               |
|:------------------------|:---:|:----------------------------------------------|
| 1elIntegrals            | \-  | 单电子积分 |
| 1elPropertyIntegrals    | \-  | 单电子性质积分 |
| 1elIntegralsRel         | \-  | 相对论单电子积分 |
| 1elPropertyRelIntegrals | \-  | 相对论单电子性质积分 |
| 2elIntegrals            | \-  | 双电子积分 |
| 2elNonRedIntegrals      | \-  | 非冗余双电子积分 |
| 2elNonRedRIIntegrals    | \-  | 非冗余 RI 双电子积分 |
| FockMatrix              | \-  | Fock 矩阵的双电子贡献 |

(sec:orca_2json.availableinformation.electronintegrals.1el)=
#### 单电子积分

单电子积分采用下列记号：
|     |     |                                 |
|:----|:---:|:--------------------------------|
| H   | \-  | 单电子矩阵 |
| HMO | \-  | MO 基下的单电子矩阵 |
| S   | \-  | 重叠矩阵 |
| T   | \-  | 动能矩阵 |
| V   | \-  | 核吸引势矩阵 |

**示例**
```orca
{
  "1elIntegrals": ["H", "S"],
  "JSONFormats": ["json"]
}
```

除基本信息外，上述配置生成的 JSON 文件仅包含 H 矩阵和重叠矩阵。相对论单电子积分使用单独的变量，见 {ref}`sec:orca_2json.availableinformation.electronintegrals.1elrel`。

(sec:orca_2json.availableinformation.electronintegrals.1elproperty)=
#### 单电子性质积分
程序还可导出单电子性质积分。

|                      |     |                                               |
|:---------------------|:---:|:----------------------------------------------|
| 1elPropertyIntegrals | \-  | 单电子性质积分 |

目前支持下列选项：
|                   |     |                               |
|:------------------|:---:|:------------------------------|
| angular_momentum  | \-  | 角动量积分 |
| dipole            | \-  | 偶极矩积分 |
| higherMoment      | \-  | 八极矩积分 |
| quadrupole        | \-  | 四极矩积分 |
| velocity          | \-  | 速度积分 |
| soc               | \-  | 自旋–轨道耦合积分 |

**示例**
```json
{
  "1elPropertyIntegrals": ["dipole", "quadrupole"],
  "JSONFormats": ["json"]
}
```

:::{note}
计算自旋–轨道耦合（SOC）积分时，除相对论哈密顿量外，其余设置均沿用 GBW 文件中的设置（相对论情形见 {ref}`sec:orca_2json.availableinformation.electronintegrals.1elrelprop`）。采用 SOMF 时，使用密度容器中的 SCF 密度。
:::

(sec:orca_2json.availableinformation.electronintegrals.1elrel)=
#### 相对论单电子积分

相对论单电子积分与相应的非相对论积分使用相同的记号（见 {ref}`sec:orca_2json.availableinformation.electronintegrals.1el`）。

**示例**
```json
{
  "1elIntegralsRel":["H", "T", "V"],
  "JSONFormats": ["json"]
}
```
此示例将生成经 X2C 变换的 H 矩阵，并将其与单独的势能项和动能项一并存入相应的 JSON 文件。为完整起见，程序也提供“相对论”重叠矩阵。在 X2C 中，由于该方法的构造方式，这一矩阵与非相对论重叠矩阵相同。

(sec:orca_2json.availableinformation.electronintegrals.1elrelprop)=
#### 相对论单电子性质积分
程序也提供相对论单电子性质积分（X2C），与非相对论情形类似，但可选项较少。

|                         |     |                                               |
|:------------------------|:---:|:----------------------------------------------|
| 1elPropertyRelIntegrals | \-  | 相对论单电子性质积分 |

目前支持下列选项：
|                   |     |                               |
|:------------------|:---:|:------------------------------|
| angular_momentum  | \-  | 角动量积分 |
| dipole            | \-  | 偶极矩积分 |
| quadrupole        | \-  | 四极矩积分 |
| soc               | \-  | 自旋–轨道耦合积分 |


**示例**
```json
{
    "1elPropertyRelIntegrals": ["dipole","quadrupole","angular_momentum"]
}
```
(sec:orca_2json.availableinformation.electronintegrals.1elorigin)=
#### 原点设置
计算电学性质时默认使用笛卡尔坐标原点，也可选用质心或核电荷中心。当 ori_el = 3 时，还可用 x,y,z 坐标指定任意位置。
目前支持下列选项：
|                   |     |                               |
|:------------------|:---:|:------------------------------|
| ori_el            | \-  | 0 - 笛卡尔坐标原点 |
|                   | \-  | 1 - 质心 |
|                   | \-  | 2 - 核电荷中心 |
|                   | \-  | 3 - 任意位置 |
| ori_el_xyz        | \-  | 原点坐标 (x,y,z) |


**示例**
```json
{
    "1elPropertyIntegrals": ["dipole","quadrupole"],
    "ori_el": 3,
    "ori_el_xyz": [0.0, 1.0, 1.0]
}
```


(sec:orca_2json.availableinformation.electronintegrals.2el)=
#### Fock 矩阵的各项贡献

可导出原子轨道（AO）基下 Fock 矩阵的下列双电子贡献：
|     |     |                                 |
|:----|:---:|:--------------------------------|
| J   | \-  | 库仑项 |
| K   | \-  | 交换项 |
| VXC | \-  | DFT 交换相关势 |
| Vsol| \-  | 隐式溶剂势 |
| F   | \-  | 总 Fock 矩阵 |

```{note}
- 所有项均使用 .densities 文件中的 SCF 密度和自旋密度（名称为 "scfp" 和 "scfr"）计算。
- 设置与近似（RI、COSX、积分网格）均与原计算一致。
- 各项已包含相应的前因子，因此 $\mathrm{F} = \mathrm{J} + \mathrm{K} + \mathrm{VXC} + \mathrm{Vsol}$。
- 为保持一致，输出维度始终为 $N_\text{spin-ops} \times N_\text{AO} \times N_\text{AO}$，尽管所有矩阵均为对称矩阵，且在 UHF 情形下，部分项（J 和 Vsol）对 α 和 β 自旋相同。
- 其中未计入单电子贡献（"H"），须另行指定（见 {ref}`sec:orca_2json.availableinformation.electronintegrals.1el`，相对论情形另见 {ref}`sec:orca_2json.availableinformation.electronintegrals.1elrel`）。
```

**示例**
```json
{
  "1elIntegrals": ["H"],
  "FockMatrix": ["F", "J", "K", "VXC", "Vsol"],
  "JSONFormats": ["json"]
}
```

#### 双电子积分

ORCA_2json 可以生成三类双电子积分并写入磁盘。
1. 原子轨道基下的双电子积分（{ref}`sec:orca_2json.availableinformation.electronintegrals.2el.AO`）
2. 分子轨道基下的双电子积分（{ref}`sec:orca_2json.availableinformation.electronintegrals.2el.MO`）
3. 采用恒等分辨近似（RI）的双电子积分（{ref}`sec:orca_2json.availableinformation.electronintegrals.2el.RI`）

(sec:orca_2json.availableinformation.electronintegrals.2el.AO)=
##### AO 基下的双电子积分

原子轨道基下的双电子积分可以按库仑顺序或交换顺序保存。两种选项的关键词见下表。

|             |     |                                               |
|:------------|:---:|:----------------------------------------------|
|  AO_PQRS    | \-  |  按库仑顺序排列的 AO 基积分          |
|  AO_PRQS    | \-  |  按交换顺序排列的 AO 基积分         |


(sec:orca_2json.availableinformation.electronintegrals.2el.MO)=
##### MO 基下的双电子积分

在分子轨道基下，ORCA 沿用通行的记号：I、J、K、L 表示“内部”轨道，即参考波函数中的占据轨道；A、B、C、D 表示“外部”轨道，即参考波函数中的空轨道。P、Q、R、S 可表示任意轨道，包括内部和外部轨道。下表列出 *"orca_2json"* 中用于指定分子轨道基下双电子积分的关键词：
|             |     |                                               |
|:------------|:---:|:----------------------------------------------|
|  MO_IJKL    | \-  |  库仑顺序 0 个外部轨道索引                           |
|  MO_IJKA    | \-  |  库仑顺序 1 个外部轨道索引                           |
|  MO_IJAB    | \-  |  库仑顺序 2 个外部轨道索引                           |
|  MO_IABC    | \-  |  库仑顺序 3 个外部轨道索引                           |
|  MO_ABCD    | \-  |  库仑顺序 4 个外部轨道索引                           |
|  MO_PQRS    | \-  |  库仑顺序 全部积分                        |
|  MO_IKJL    | \-  |  交换顺序 0 个外部轨道索引                          |
|  MO_IKJA    | \-  |  交换顺序 1 个外部轨道索引                          |
|  MO_IAJB    | \-  |  交换顺序 2 个外部轨道索引                          |
|  MO_IBAC    | \-  |  交换顺序 3 个外部轨道索引                          |
|  MO_ACBD    | \-  |  交换顺序 4 个外部轨道索引                          |
|  MO_PRQS    | \-  |  交换顺序 全部积分                       |


**示例**
```json
{
  "2elIntegrals":["MO_IJKL", "MO_ABCD"],
  "Thresh": 1e-8
}
```

(sec:orca_2json.availableinformation.electronintegrals.2el.RI)=
##### RI 双电子积分

恒等分辨近似（RI）可提高积分生成效率。RI 积分主要分两类：三指标积分仅完成了一半的变换，四指标积分则已完全变换到分子轨道基。积分记号与前述分子轨道基下的双电子积分相同。

|             |     |                                               |
|:------------|:---:|:----------------------------------------------|
|  RI_IJV     | \-  |  RI 三指标 0 个外部轨道索引                        |
|  RI_IAV     | \-  |  RI 三指标 1 个外部轨道索引                        |
|  RI_ABV     | \-  |  RI 三指标 2 个外部轨道索引                        |
|  RI_IJKL    | \-  |  RI 四指标 库仑顺序 0 个外部轨道索引                |
|  RI_IJKA    | \-  |  RI 四指标 库仑顺序 1 个外部轨道索引                |
|  RI_IJAB    | \-  |  RI 四指标 库仑顺序 2 个外部轨道索引                |
|  RI_IABC    | \-  |  RI 四指标 库仑顺序 3 个外部轨道索引                |
|  RI_ABCD    | \-  |  RI 四指标 库仑顺序 4 个外部轨道索引                |
|  RI_IKJL    | \-  |  RI 四指标 交换顺序 0 个外部轨道索引               |
|  RI_IKJA    | \-  |  RI 四指标 交换顺序 1 个外部轨道索引               |
|  RI_IAJB    | \-  |  RI 四指标 交换顺序 2 个外部轨道索引               |
|  RI_IBAC    | \-  |  RI 四指标 交换顺序 3 个外部轨道索引               |
|  RI_ACBD    | \-  |  RI 四指标 交换顺序 4 个外部轨道索引               |

除积分本身外，计算 RI 积分时还可以通过 Vaux 选项导出所用的 RI 度量矩阵：
|             |     |                                               |
|:------------|:---:|:----------------------------------------------|
|  Vaux       | \-  |  true/false                                   |


**示例**
```json
{
  "2elIntegrals":["RI_IJKL", "RI_IJV"],
  "Vaux":true
}
```

(sec:orca_2json.availableinformation.electronintegrals.2el.fulltrafo)=
##### 完整积分变换

可通过 FullTrafo 关键词指定完整变换后的积分。

|              |     |                     |
|:-------------|:---:|:--------------------|
|  FullTrafo   | \-  | true/false          |


(sec:orca_2json.availableinformation.electronintegrals.2el.nonred)=
##### 其他双电子积分

无论是否采用 RI，均可输出非冗余双电子积分。为此，须相应指定 2elNonRedRIIntegrals 或 2elNonRedIntegrals。

|                       |     |                     |
|:----------------------|:---:|:--------------------|
|  2elNonRedIntegrals   | \-  | true/false          |
|  2elNonRedRIIntegrals | \-  | true/false          |


(sec:orca_2json.availableinformation.electronintegrals.2el.orbwin)=
##### 轨道窗口、AuxBasisType 和阈值

轨道窗口可由变换程序自动选择，也可由用户通过 OrbWin 关键词给出。用整数列表定义内部和外部轨道空间的边界 (i0,i1,a0,a1)。

例如：
|              |     |                          |
|:-------------|:---:|:-------------------------|
|  OrbWin      | \-  |  [0,8,9,15]              |
|              | \-  |  [0,12,13,30,0,12,13,30] |


默认辅助基组类型为 AuxC，可通过 AuxBasisType 更改。请注意，只能选择 ORCA 计算中实际使用过的基组类型。

|               |     |         |
|:--------------|:---:|:--------|
|  AuxBasisType | \-  |  AuxJ   |
|               | \-  |  AuxJK  |
|               | \-  |  AuxC   |

为节省磁盘空间，可通过 Thresh 减少输出的积分数目。此阈值**仅**影响输出，不影响所生成积分的精度。默认输出阈值为 1.e-15。

|              |     |                                      |
|:-------------|:---:|:-------------------------------------|
|  Thresh      | \-  |  输出阈值（默认 1.e-15） |


**示例**
```json
{
	"OrbWin": [0,7,8,85,0,0,0,0],
	"Thresh": 1e-8,
	"AuxBasisType": "AuxC",
	"Vaux": true,
	"2elIntegrals": ["RI_IJKL"]
}
```


(sec:orca_2json.availableinformation.CIS)=
### TDDFT 振幅数据（CIS/RPA）

可导出 TDDFT 振幅及各个根的信息。可用选项如下：

|              |     |                              |
|:-------------|:---:|:-----------------------------|
| CIS          | \-  | TDDFT 振幅             |
| CISNRoots    | \-  | 所有根的信息    |
| CISROOT      | \-  | 根的列表                |


**示例**
输出选定的根。根编号对应 ORCA 输出文件中的 `STATE` 编号。
```json
{
	"CIS": true,
	"CISNRoots": false,
	"CISRoot": [1,4,7,12]
}
```
**示例**
输出所有根。
```json
{
	"CIS": true,
	"CISNRoots": true
}
```

(sec:orca_2json.availableinformation.STEOM)=
### STEOM 振幅数据

可导出 STEOM 单激发振幅及各个根的信息。可用选项如下：

|                   |     |                              |
|:------------------|:---:|:-----------------------------|
| STEOM             | \-  | STEOM 单激发振幅     |
| STEOMRootsSinglet | \-  | 单重态根列表        |
| STEOMRootsTriplet | \-  | 三重态根列表        |


**示例**
输出所有根。
```json
{
	"STEOM": true,
}
```
**示例**
输出选定的根。根编号对应 ORCA 输出文件中的 `IROOT` 编号。
```json
{
	"STEOM": true,
	"STEOMRootsSinglet": [1, 4, 7, 12],
	"STEOMRootsTriplet": [2, 3, 6, 13]
}
```

(sec:orca_2json.availableinformation.jsonformat)=
### JSON 格式

还可通过配置文件中的 *JSONFormats* 变量指定生成的 JSON 格式。

|                 |     |                                               |
|:----------------|:---:|:----------------------------------------------|
| JSONFormats     | \-  | JSON 输出格式                            |

可用的 JSON 格式如下：

|         |     |                              |
|:--------|:---:|:-----------------------------|
| json    | \-  | ASCII JSON 格式            |
| bson    | \-  | 二进制 JSON 格式           |
| ubjson  | \-  | 通用二进制 JSON 格式 |
| msgpck  | \-  | MessagePack 格式           |

**示例**
```json
{
  "JSONFormats":["json","bson","ubjson","msgpck"]
}
```

(sec:orca_2json.availableinformation.mocoefficients)=
### 分子轨道系数

|                 |     |                                               |
|:----------------|:---:|:----------------------------------------------|
| MOCoefficients  | \-  | 分子轨道信息 (true\false)     |

**示例**
```json
{
  "MOCoefficients": true
}
```

(sec:orca_2json.importData)=
## 将 JSON 数据导入 ORCA

orca_2json 写入 JSON 文件的几何结构、基组和分子轨道等信息可用于生成新的 gbw 文件。在 ORCA 输入中可将其指定为轨道文件。此工具作为独立程序从命令行调用。

```orca
orca_2json BaseName.json -gbw
```

(sec:orca_2json.importInformationi.basic)=
### 基本信息

要生成可用的 gbw 文件，必须提供以下信息：

|              |     |                   |
|:-------------|:---:|:------------------|
| 每个原子     | \-  | Basis             |
|              | \-  | Coords            |
|              | \-  | ElementNumber     |
|              | \-  | NuclearCharge     |
| 每个分子 | \-  | Charge            |
|              | \-  | CoordinateUnits   |
|              | \-  | HFTyp             |
|              | \-  | Multiplicity      |
|              | \-  | MolecularOrbitals |

**注意**

*MolecularOrbitals* 由 *"EnergyUnit"* 和 *"MOs"* 两部分组成。其中 *"MOs"* 包含 *"MOCoefficients"*、*"Occupancy"*、*"OrbitalEnergy"*、*"OrbitalSymLabel"* 和 *"OrbitalSymmetry"*。


**示例**

下面的文件（命名为 *filename.json*）是采用 STO-3G 基组的 H_2 分子的 JSON 文件。

```json
{
  "Molecule": {
    "Atoms": [
      {"Basis": [
          {"Coefficients": [ 0.1543289707029839,
              0.5353281424384732,0.44463454202535485],
            "Exponents": [3.42525091,0.62391373,0.1688554],
            "Shell": "s"}],
        "Coords": [0.0,0.0,0.0],
        "ElementNumber": 1,
        "NuclearCharge": 1.0},
      {"Basis": [
          {"Coefficients": [0.1543289707029839,
              0.5353281424384732,0.44463454202535485],
            "Exponents": [3.42525091,0.62391373,0.1688554],
            "Shell": "s"}],
        "Coords": [0.0,0.0,0.8],
        "ElementNumber": 1,
        "NuclearCharge": 1.0}],
    "Charge": 0,
    "CoordinateUnits": "Angs",
    "HFTyp": "RHF",
    "MolecularOrbitals": {
      "EnergyUnit": "Eh",
      "MOs": [{"MOCoefficients": [
            -0.5554171364661243,-0.5554171364661241],
          "Occupancy": 2.0,
          "OrbitalEnergy": -0.5544958795933514,
          "OrbitalSymLabel": "A",
          "OrbitalSymmetry": 0},
        {"MOCoefficients": [
            -1.1482994800696493,1.1482994800696493],
          "Occupancy": 0.0,
          "OrbitalEnergy": 0.6126180830925017,
          "OrbitalSymLabel": "A",
          "OrbitalSymmetry": 0}]},
    "Multiplicity": 1}
}
```

接着运行命令

```orca
orca_2json filename.json -gbw
```

即可生成 ORCA 能读取的 gbw 文件。


### 实立体谐高斯轨道的定义

将实立体谐高斯轨道的积分写入 JSON 文件时，必须明确这些轨道的精确定义。对于轨道壳层中各分量的排列顺序和相位，ORCA 有自己的约定。

下面给出直至角动量 $n$（$\ell=10$）的所有壳层分量的角向部分定义。它们对应于实立体谐函数 $S_{\ell,m}(x,y,z)$，归一化条件为：

$$\begin{aligned}
    \int_0^\pi\sin\vartheta\,d\vartheta
    \int_{-\pi}^\pi d\varphi\,r^{-2\ell}S^2_{\ell,m}(x,y,z)=1
  \end{aligned}$$

$R_\ell(r)$ 是角动量为 $\ell$ 的壳层各分量共有的径向部分，由高斯原函数线性组合而成，具体组合取决于基组。径向部分单独归一化：

$$\begin{aligned}
    \int_0^\infty r^{2\ell+2}R^2_\ell(r)\,dr=1
  \end{aligned}$$

这些积分中的因子 $r^2$ 和 $\sin\vartheta$ 来自球坐标系的体积元：

$$\begin{aligned}
    x &= r\sin\vartheta\cos\varphi \\
    y &= r\sin\vartheta\sin\varphi \\
    z &= r\cos\vartheta \\
    dx\,dy\,dz &= r^2\sin\vartheta\,dr\,d\vartheta\,d\varphi
  \end{aligned}$$

注意，对称性模块目前支持的最大角动量量子数仍为 8。

#### 角动量 $s$ ($l = 0$)

$$\begin{aligned}
    s &= \frac{1}{2\sqrt{\pi} }\,R_s(r)
  \end{aligned}$$

#### 角动量 $p$ ($l = 1$)

$$\begin{aligned}
    N_p &= \frac{1}{2}\sqrt{\frac{3}{\pi} } \\
    p^{(0) } = p_{0\phantom{+} } &= N_p\,z\,R_p(r) \\
    p^{(1) } = p_{+1} &= N_p\,x\,R_p(r) \\
    p^{(2) } = p_{-1} &= N_p\,y\,R_p(r)
  \end{aligned}$$

#### 角动量 $d$ ($l = 2$)

$$\begin{aligned}
    N_d &= \frac{1}{2}\sqrt{\frac{15}{\pi} } \\
    d^{(0) } = d_{0\phantom{+} } &= \frac{\sqrt{3} }{6}\,N_d\left(3z^2-r^2\right)R_d(r) \\
    d^{(1) } = d_{+1} &= N_d\,xz\,R_d(r) \\
    d^{(2) } = d_{-1} &= N_d\,yz\,R_d(r) \\
    d^{(3) } = d_{+2} &= N_d\,\frac{x^2-y^2}{2}\,R_d(r) \\
    d^{(4) } = d_{-2} &= N_d\,xy\,R_d(r)
  \end{aligned}$$

#### 角动量 $f$ ($l = 3$)

$$\begin{aligned}
    N_f &= \frac{1}{2}\sqrt{\frac{105}{\pi} } \\
    f^{(0) } = f_{0\phantom{+} } &= \frac{\sqrt{15} }{30}\,N_f\,z\left(5z^2-3r^2\right)R_f(r) \\
    f^{(1) } = f_{+1} &= \frac{\sqrt{10} }{20}\,N_f\,x\left(5z^2-r^2\right)R_f(r) \\
    f^{(2) } = f_{-1} &= \frac{\sqrt{10} }{20}\,N_f\,y\left(5z^2-r^2\right)R_f(r) \\
    f^{(3) } = f_{+2} &= \frac{1}{2}\,N_f\left(x^2-y^2\right)z\,R_f(r) \\
    f^{(4) } = f_{-2} &= N_f\,xyz\,R_f(r) \\
    f^{(5) } = f_{+3} &= -\frac{\sqrt{6} }{12}\,N_f\,x\left(x^2-3y^2\right)R_f(r) \\
    f^{(6) } = f_{-3} &= -\frac{\sqrt{6} }{12}\,N_f\,y\left(3x^2-y^2\right)R_f(r)
  \end{aligned}$$

#### 角动量 $g$ ($l = 4$)

$$\begin{aligned}
    N_g &= \frac{3}{2}\sqrt{\frac{35}{\pi} } \\
    g^{(0) } = g_{0\phantom{+} } &= \frac{\sqrt{35} }{280}\,N_g\left(35z^4-30z^2r^2+3r^4\right)R_g(r) \\
    g^{(1) } = g_{+1} &= \frac{\sqrt{14} }{28}\,N_g\,xz\left(7z^2-3r^2\right)R_g(r) \\
    g^{(2) } = g_{-1} &= \frac{\sqrt{14} }{28}\,N_g\,yz\left(7z^2-3r^2\right)R_g(r) \\
    g^{(3) } = g_{+2} &= \frac{\sqrt{7} }{28}\,N_g\left(x^2-y^2\right)\left(7z^2-r^2\right)R_g(r) \\
    g^{(4) } = g_{-2} &= \frac{\sqrt{7} }{14}\,N_g\,xy\left(7z^2-r^2\right)R_g(r) \\
    g^{(5) } = g_{+3} &= -\frac{\sqrt{2} }{4}\,N_g\,x\left(x^2-3y^2\right)z\,R_g(r) \\
    g^{(6) } = g_{-3} &= -\frac{\sqrt{2} }{4}\,N_g\,y\left(3x^2-y^2\right)z\,R_g(r) \\
    g^{(7) } = g_{+4} &= -\frac{1}{8}\,N_g\left(x^4-6x^2y^2+y^4\right)R_g(r) \\
    g^{(8) } = g_{-4} &= -\frac{1}{2}\,N_g\,xy\left(x^2-y^2\right)R_g(r)
  \end{aligned}$$

#### 角动量 $h$ ($l = 5$)

$$\begin{aligned}
    N_h &= \frac{1}{2}\sqrt{\frac{11}{\pi} } \\
    h^{(0) }  = h_{0\phantom{+} } &= \frac{1}{8}\,N_h\,z\left(63z^4-70z^2r^2+15r^4\right)R_h(r) \\
    h^{(1) }  = h_{+1} &= \frac{\sqrt{15} }{8}\,N_h\,x\left(21z^4-14z^2r^2+r^4\right)R_h(r) \\
    h^{(2) }  = h_{-1} &= \frac{\sqrt{15} }{8}\,N_h\,y\left(21z^4-14z^2r^2+r^4\right)R_h(r) \\
    h^{(3) }  = h_{+2} &= \frac{\sqrt{105} }{4}\,N_h\left(x^2-y^2\right)z\left(3z^2-r^2\right)R_h(r) \\
    h^{(4) }  = h_{-2} &= \frac{\sqrt{105} }{2}\,N_h\,xyz\left(3z^2-r^2\right)R_h(r) \\
    h^{(5) }  = h_{+3} &= -\frac{\sqrt{70} }{16}\,N_h\,x\left(x^2-3y^2\right)\left(9z^2-r^2\right)R_h(r) \\
    h^{(6) }  = h_{-3} &= -\frac{\sqrt{70} }{16}\,N_h\,y\left(3x^2-y^2\right)\left(9z^2-r^2\right)R_h(r) \\
    h^{(7) }  = h_{+4} &= -\frac{3\sqrt{35} }{8}\,N_h\left(x^4-6x^2y^2+y^4\right)z\,R_h(r) \\
    h^{(8) }  = h_{-4} &= -\frac{3\sqrt{35} }{2}\,N_h\,xy\left(x^2-y^2\right)z\,R_h(r) \\
    h^{(9) }  = h_{+5} &= \frac{3\sqrt{14} }{16}\,N_h\,x\left(x^4-10x^2y^2+5y^4\right)R_h(r) \\
    h^{(10) } = h_{-5} &= \frac{3\sqrt{14} }{16}\,N_h\,y\left(5x^4-10x^2y^2+y^4\right)R_h(r)
  \end{aligned}$$

#### 角动量 $i$ ($l = 6$)

$$\begin{aligned}
    N_i &= \frac{1}{2}\sqrt{\frac{13}{\pi} } \\
    i^{(0) }  = i_{0\phantom{+} } &= \frac{1}{16}\,N_i\left(231z^6-315z^4r^2+105z^2r^4-5r^6\right)R_i(r) \\
    i^{(1) }  = i_{+1} &= \frac{\sqrt{21} }{8}\,N_i\,xz\left(33z^4-30z^2r^2+5r^4\right)R_i(r) \\
    i^{(2) }  = i_{-1} &= \frac{\sqrt{21} }{8}\,N_i\,yz\left(33z^4-30z^2r^2+5r^4\right)R_i(r) \\
    i^{(3) }  = i_{+2} &= \frac{\sqrt{210} }{32}\,N_i\left(x^2-y^2\right)\left(33z^4-18z^2r^2+r^4\right)R_i(r) \\
    i^{(4) }  = i_{-2} &= \frac{\sqrt{210} }{16}\,N_i\,xy\left(33z^4-18z^2r^2+r^4\right)R_i(r) \\
    i^{(5) }  = i_{+3} &= -\frac{\sqrt{210} }{16}\,N_i\,x\left(x^2-3y^2\right)z\left(11z^2-3r^2\right)R_i(r) \\
    i^{(6) }  = i_{-3} &= -\frac{\sqrt{210} }{16}\,N_i\,y\left(3x^2-y^2\right)z\left(11z^2-3r^2\right)R_i(r) \\
    i^{(7) }  = i_{+4} &= -\frac{3\sqrt{7} }{16}\,N_i\left(x^4-6x^2y^2+y^4\right)\left(11z^2-r^2\right)R_i(r) \\
    i^{(8) }  = i_{-4} &= -\frac{3\sqrt{7} }{4}\,N_i\,xy\left(x^2-y^2\right)\left(11z^2-r^2\right)R_i(r) \\
    i^{(9) }  = i_{+5} &= \frac{3\sqrt{154} }{16}\,N_i\,x\left(x^4-10x^2y^2+5y^4\right)z\,R_i(r) \\
    i^{(10) } = i_{-5} &= \frac{3\sqrt{154} }{16}\,N_i\,y\left(5x^4-10x^2y^2+y^4\right)z\,R_i(r) \\
    i^{(11) } = i_{+6} &= \frac{\sqrt{462} }{32}\,N_i\left(x^2-y^2\right)\left(x^4-14x^2y^2+y^4\right)R_i(r) \\
    i^{(12) } = i_{-6} &= \frac{\sqrt{462} }{16}\,N_i\,xy\left(x^2-3y^2\right)\left(3x^2-y^2\right)R_i(r)
  \end{aligned}$$

#### 角动量 $k$ ($l = 7$)

在 ORCA 6.0 及更早版本中，角动量量子数为 7 的基函数标记为 $j$，而光谱学惯例会跳过字母 $j$。ORCA 6.1 已修正此处的不一致。

$$\begin{aligned}
N_k &= \frac{1}{2}\sqrt{\frac{15}{\pi} } \\
k^{(0) }  = k_{0\phantom{+} } &= \frac{1}{16}\,N_k\,z\left(429z^6-693z^4r^2+315z^2r^4-35r^6\right)R_k(r) \\
k^{(1) }  = k_{+1} &= \frac{\sqrt{7} }{32}\,N_k\,x\left(429z^6-495z^4r^2+135z^2r^4-5r^6\right)R_k(r) \\
k^{(2) }  = k_{-1} &= \frac{\sqrt{7} }{32}\,N_k\,y\left(429z^6-495z^4r^2+135z^2r^4-5r^6\right)R_k(r) \\
k^{(3) }  = k_{+2} &= \frac{\sqrt{42} }{32}\,N_k\left(x^2-y^2\right)z\left(143z^4-110z^2r^2+15r^4\right)R_k(r) \\
k^{(4) }  = k_{-2} &= \frac{\sqrt{42} }{16}\,N_k\,xyz\left(143z^4-110z^2r^2+15r^4\right)R_k(r) \\
k^{(5) }  = k_{+3} &= -\frac{\sqrt{21} }{32}\,N_k\,x\left(x^2-3y^2\right)\left(143z^4-66z^2r^2+3r^4\right)R_k(r) \\
k^{(6) }  = k_{-3} &= -\frac{\sqrt{21} }{32}\,N_k\,y\left(3x^2-y^2\right)\left(143z^4-66z^2r^2+3r^4\right)R_k(r) \\
k^{(7) }  = k_{+4} &= -\frac{\sqrt{231} }{16}\,N_k\left(x^4-6x^2y^2+y^4\right)z\left(13z^2-3r^2\right)R_k(r) \\
k^{(8) }  = k_{-4} &= -\frac{\sqrt{231} }{4}\,N_k\,xy\left(x^2-y^2\right)z\left(13z^2-3r^2\right)R_k(r) \\
k^{(9) }  = k_{+5} &= \frac{\sqrt{231} }{32}\,N_k\,x\left(x^4-10x^2y^2+5y^4\right)\left(13z^2-r^2\right)R_k(r) \\
k^{(10) } = k_{-5} &= \frac{\sqrt{231} }{32}\,N_k\,y\left(5x^4-10x^2y^2+y^4\right)\left(13z^2-r^2\right)R_k(r) \\
k^{(11) } = k_{+6} &= \frac{\sqrt{6006} }{32}\,N_k\left(x^2-y^2\right)\left(x^4-14x^2y^2+y^4\right)z\,R_k(r) \\
k^{(12) } = k_{-6} &= \frac{\sqrt{6006} }{16}\,N_k\,xy\left(x^2-3y^2\right)\left(3x^2-y^2\right)z\,R_k(r) \\
k^{(13) } = k_{+7} &= -\frac{\sqrt{429} }{32}\,N_k\,x\left(x^6-21x^4y^2+35x^2y^4-7y^6\right)R_k(r) \\
k^{(14) } = k_{-7} &= -\frac{\sqrt{429} }{32}\,N_k\,y\left(7x^6-35x^4y^2+21x^2y^4-y^6\right)R_k(r)
  \end{aligned}$$

#### 角动量 $l$ ($l = 8$)

ORCA 6.0 及更早版本实际上从未支持角动量量子数为 8 的基函数，尝试使用这些函数很可能导致程序崩溃。

还需注意，在基组文件中，符号 $l$ 专用于共用一组高斯指数的 $sp$ 壳层。因此，对于 8 及以上的角动量，必须用数值表示。

$$\begin{aligned}
N_l &= \frac{1}{2}\sqrt{\frac{17}{\pi} } \\
l^{(0) }  = l_{0\phantom{+} } &= \frac{1}{128}\,N_l\left(6435z^8-12012z^6r^2+6930z^4r^4-1260z^2r^6+35r^8\right)R_l(r) \\
l^{(1) }  = l_{+1} &= \frac{3}{32}\,N_l\,xz\left(715z^6-1001z^4r^2+385z^2r^4-35r^6\right)R_l(r) \\
l^{(2) }  = l_{-1} &= \frac{3}{32}\,N_l\,yz\left(715z^6-1001z^4r^2+385z^2r^4-35r^6\right)R_l(r) \\
l^{(3) }  = l_{+2} &= \frac{3\sqrt{70} }{64}\,N_l\left(x^2-y^2\right)\left(143z^6-143z^4r^2+33z^2r^4-r^6\right)R_l(r) \\
l^{(4) }  = l_{-2} &= \frac{3\sqrt{70} }{32}\,N_l\,xy\left(143z^6-143z^4r^2+33z^2r^4-r^6\right)R_l(r) \\
l^{(5) }  = l_{+3} &= -\frac{\sqrt{1155} }{32}\,N_l\,x\left(x^2-3y^2\right)z\left(39z^4-26z^2r^2+3r^4\right)R_l(r) \\
l^{(6) }  = l_{-3} &= -\frac{\sqrt{1155} }{32}\,N_l\,y\left(3x^2-y^2\right)z\left(39z^4-26z^2r^2+3r^4\right)R_l(r) \\
l^{(7) }  = l_{+4} &= -\frac{3\sqrt{77} }{64}\,N_l\,\left(x^4-6x^2y^2+y^4\right)\left(65z^4-26z^2r^2+r^4\right)R_l(r) \\
l^{(8) }  = l_{-4} &= -\frac{3\sqrt{77} }{16}\,N_l\,xy\left(x^2-y^2\right)\left(65z^4-26z^2r^2+r^4\right)R_l(r) \\
l^{(9) }  = l_{+5} &= \frac{3\sqrt{1001} }{32}\,N_l\,x\left(x^4-10x^2y^2+5y^4\right)z\left(5z^2-r^2\right)R_l(r) \\
l^{(10) } = l_{-5} &= \frac{3\sqrt{1001} }{32}\,N_l\,y\left(5x^4-10x^2y^2+y^4\right)z\left(5z^2-r^2\right)R_l(r) \\
l^{(11) } = l_{+6} &= \frac{\sqrt{858} }{64}\,N_l\left(x^2-y^2\right)\left(x^4-14x^2y^2+y^4\right)\left(15z^2-r^2\right)R_l(r) \\
l^{(12) } = l_{-6} &= \frac{\sqrt{858} }{32}\,N_l\,xy\left(x^2-3y^2\right)\left(3x^2-y^2\right)\left(15z^2-r^2\right)R_l(r) \\
l^{(13) } = l_{+7} &= -\frac{3\sqrt{715} }{32}\,N_l\,x\left(x^6-21x^4y^2+35x^2y^4-7y^6\right)z\,R_l(r) \\
l^{(14) } = l_{-7} &= -\frac{3\sqrt{715} }{32}\,N_l\,y\left(7x^6-35x^4y^2+21x^2y^4-y^6\right)z\,R_l(r) \\
l^{(15) } = l_{+8} &= -\frac{3\sqrt{715} }{128}\,N_l\left(x^8-28x^6y^2+70x^4y^4-28x^2y^6+y^8\right)R_l(r) \\
l^{(16) } = l_{-8} &= -\frac{3\sqrt{715} }{16}\,N_l\,xy\left(x^2-y^2\right)\left(x^4-6x^2y^2+y^4\right)R_l(r)
  \end{aligned}$$

#### 角动量 $m$ ($l = 9$)

注意，对称性模块目前支持的最大角动量量子数仍为 8。

$$\begin{aligned}
N_m &= \frac{1}{2}\sqrt{\frac{19}{\pi} } \\
m^{(0) }  = m_{0\phantom{+} } &= \frac{1}{128}\,N_m\,z\left(12155z^8-25740z^6r^2+18018z^4r^4-4620z^2r^6+315r^8\right)R_m \\
m^{(1) }  = m_{+1} &= \frac{3\sqrt{5}}{128}\,N_m\,x\left(2431z^8-4004z^6r^2+2002z^4r^4-308z^2r^6+7r^8\right)R_m \\
m^{(2) }  = m_{-1} &= \frac{3\sqrt{5}}{128}\,N_m\,y\left(2431z^8-4004z^6r^2+2002z^4r^4-308z^2r^6+7r^8\right)R_m \\
m^{(3) }  = m_{+2} &= \frac{3\sqrt{110}}{64}\,N_m\bigl(x^2-y^2\bigr)z\left(221z^6-273z^4r^2+91z^2r^4-7r^6\right)R_m \\
m^{(4) }  = m_{-2} &= \frac{3\sqrt{110}}{32}\,N_m\,xyz\left(221z^6-273z^4r^2+91z^2r^4-7r^6\right)R_m \\
m^{(5) }  = m_{+3} &= \frac{\sqrt{2310}}{128}\,N_m\,x\left(x^2-3y^2\right)\left(221z^6-195z^4r^2+39z^2r^4-r^6\right)R_m \\
m^{(6) }  = m_{-3} &= \frac{\sqrt{2310}}{128}\,N_m\,y\left(3x^2-y^2\right)\left(221z^6-195z^4r^2+39z^2r^4-r^6\right)R_m \\
m^{(7) }  = m_{+4} &= \frac{3\sqrt{5005}}{64}\,N_m\left(x^4-6x^2y^2+y^4\right)z\left(17z^4-10z^2r^2+r^4\right)R_m \\
m^{(8) }  = m_{-4} &= \frac{3\sqrt{5005}}{16}\,N_m\,xy\left(x^2-y^2\right)z\left(17z^4-10z^2r^2+r^4\right)R_m \\
m^{(9) }  = m_{+5} &= \frac{3\sqrt{286}}{128}\,N_m\,x\left(x^4-10x^2y^2+5y^4\right)\left(85z^4-30z^2r^2+r^4\right)R_m \\
m^{(10)}  = m_{-5} &= \frac{3\sqrt{286}}{128}\,N_m\,y\left(5x^4-10x^2y^2+y^4\right)\left(85z^4-30z^2r^2+r^4\right)R_m \\
m^{(11)}  = m_{+6} &= \frac{\sqrt{4290}}{64}\,N_m\left(x^2-y^2\right)\left(x^4-14x^2y^2+y^4\right)z\left(17z^2-3r^2\right)R_m \\
m^{(12)}  = m_{-6} &= \frac{\sqrt{4290}}{32}\,N_m\,xy\left(x^2-3y^2\right)\left(3x^2-y^2\right)z\left(17z^2-3r^2\right)R_m \\
m^{(13)}  = m_{+7} &= \frac{3\sqrt{1430}}{256}\,N_m\,x\left(x^6-21x^4y^2+35x^2y^4-7y^6\right)\left(17z^2-r^2\right)R_m \\
m^{(14)}  = m_{-7} &= \frac{3\sqrt{1430}}{256}\,N_m\,y\left(7x^6-35x^4y^2+21x^2y^4-y^6\right)\left(17z^2-r^2\right)R_m \\
m^{(15)}  = m_{+8} &= \frac{3\sqrt{12155}}{128}\,N_m\left(x^8-28x^6y^2+70x^4y^4-28x^2y^6+y^8\right)zR_m \\
m^{(16)}  = m_{-8} &= \frac{3\sqrt{12155}}{16}\,N_m\,xy\left(x^2-y^2\right)\left(x^4-6x^2y^2+y^4\right)zR_m \\
m^{(17)}  = m_{+9} &= \frac{\sqrt{24310}}{256}\,N_m\,x\left(x^2-3y^2\right)\left(x^6-33x^4y^2+27x^2y^4-3y^6\right)R_m \\
m^{(18)}  = m_{-9} &= \frac{\sqrt{24310}}{256}\,N_m\,y\left(3x^2-y^2\right)\left(3x^6-27x^4y^2+33x^2y^4-y^6\right)R_m
  \end{aligned}$$

#### 角动量 $n$ ($l = 10$)

注意，对称性模块目前支持的最大角动量量子数仍为 8。

$$\begin{aligned}
N_n &= \frac{1}{2}\sqrt{\frac{21}{\pi} } \\
n^{(0) }  = n_{0\phantom{+0}} &= \frac{1}{256}\,N_n\left(46189z^{10}-109395z^8r^2+90090z^6r^4-30030z^4r^6+3465z^2r^8-63r^{10}\right)R_n \\
n^{(1) }  = n_{+1\phantom{0}} &= \frac{\sqrt{55}}{128}\,N_n\,xz\left(4199z^8-7956z^6r^2+4914r^4z^4-1092z^2r^6+63r^8\right)R_n \\
n^{(2) }  = n_{-1\phantom{0}} &= \frac{\sqrt{55}}{128}\,N_n\,yz\left(4199z^8-7956z^6r^2+4914r^4z^4-1092z^2r^6+63r^8\right)R_n \\
n^{(3) }  = n_{+2\phantom{0}} &= \frac{\sqrt{165}}{256}\,N_n\left(x^2-y^2\right)\left(4199z^8-6188z^6r^2+2730z^4r^4-364z^2r^6+7r^8\right)R_n \\
n^{(4) }  = n_{-2\phantom{0}} &= \frac{\sqrt{165}}{128}\,N_n\,xy\left(4199z^8-6188z^6r^2+2730z^4r^4-364z^2r^6+7r^8\right)R_n \\
n^{(5) }  = n_{+3\phantom{0}} &= \frac{\sqrt{4290}}{128}\,N_n\,x\left(x^2-3y^2\right)z\left(323z^6-357z^4r^2+105z^2r^4-7r^6\right)R_n \\
n^{(6) }  = n_{-3\phantom{0}} &= \frac{\sqrt{4290}}{128}\,N_n\,y\left(3x^2-y^2\right)z\left(323z^6-357z^4r^2+105z^2r^4-7r^6\right)R_n \\
n^{(7) }  = n_{+4\phantom{0}} &= \frac{\sqrt{2145}}{128}\,N_n\left(x^4-6x^2y^2+y^4\right)\left(323z^6-255z^4r^2+45z^2r^4-r^6\right)R_n \\
n^{(8) }  = n_{-4\phantom{0}} &= \frac{\sqrt{2145}}{32}\,N_n\,xy\left(x^2-y^2\right)\left(323z^6-255z^4r^2+45z^2r^4-r^6\right)R_n \\
n^{(9) }  = n_{+5\phantom{0}} &= \frac{\sqrt{858}}{128}\,N_n\,x\left(x^4-10x^2y^2+5y^4\right)z\left(323z^4-170z^2r^2+15r^4\right)R_n \\
n^{(10)}  = n_{-5\phantom{0}} &= \frac{\sqrt{858}}{128}\,N_n\,y\left(5x^4-10x^2y^2+y^4\right)z\left(323z^4-170z^2r^2+15r^4\right)R_n \\
n^{(11)}  = n_{+6\phantom{0}} &= \frac{\sqrt{4290}}{512}\,N_n\left(x^2-y^2\right)\left(x^4-14x^2y^2+y^4\right)\bigl(323z^4-102z^2r^2+3r^4\bigr)R_n \\
n^{(12)}  = n_{-6\phantom{0}} &= \frac{\sqrt{4290}}{256}\,N_n\,xy\left(x^2-3y^2\right)\left(3x^2-y^2\right)\bigl(323z^4-102z^2r^2+3r^4\bigr)R_n \\
n^{(13)}  = n_{+7\phantom{0}} &= \frac{\sqrt{72930}}{256}\,N_n\,x\left(x^6-21x^4y^2+35x^2y^4-7y^6\right)z\left(19z^2-3r^2\right)R_n \\
n^{(14)}  = n_{-7\phantom{0}} &= \frac{\sqrt{72930}}{256}\,N_n\,y\left(7x^6-35x^4y^2+21x^2y^4-y^6\right)z\left(19z^2-3r^2\right)R_n \\
n^{(15)}  = n_{+8\phantom{0}} &= \frac{\sqrt{12155}}{256}\,N_n\left(x^8-28x^6y^2+70x^4y^4-28x^2y^6+y^8\right)\left(19z^2-r^2\right)R_n \\
n^{(16)}  = n_{-8\phantom{0}} &= \frac{\sqrt{12155}}{32}\,N_n\,xy\left(x^2-y^2\right)\left(x^4-6x^2y^2+y^4\right)\left(19z^2-r^2\right)R_n \\
n^{(17)}  = n_{+9\phantom{0}} &= \frac{\sqrt{461890}}{256}\,N_n\,x\left(x^2-3y^2\right)\left(x^6-33x^4y^2+27x^2y^4-3y^6\right)zR_n \\
n^{(18)}  = n_{-9\phantom{0}} &= \frac{\sqrt{461890}}{256}\,N_n\,y\left(3x^2-y^2\right)\left(3x^6-27x^4y^2+33x^2y^4-y^6\right)zR_n \\
n^{(19)}  = n_{+10}           &= \frac{\sqrt{92378}}{512}\,N_n\left(x^2-y^2\right)\left(x^8-44x^6y^2+166x^4y^4-44x^2y^6+y^8\right)R_n \\
n^{(20)}  = n_{-10}           &= \frac{\sqrt{92378}}{256}\,N_n\,xy\left(x^4-10x^2y^2+5y^4\right)\left(5x^4-10x^2y^2+y^4\right)R_n
  \end{aligned}$$
