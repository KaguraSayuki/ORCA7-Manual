```{index} 性质文件
```

(sec:property_file.detailed)=
# 性质文件

ORCA 在计算过程中生成的文件之一是*性质文件*。文件名为 `basename.property.txt`，其中 `basename` 为输入文件的基本名。

性质文件在 ORCA 中主要有两种用途。首先，它为 *Compound* 脚本语言提供数据。*Compound* 直接从性质文件读取有关性质的全部信息，无需解析 ORCA 输出。其次，性质文件便于其他程序或今后开发的图形用户界面与 ORCA 对接。

与常规 ORCA 输出相比，性质文件具有明确定义的语法，因此更易解析。
它还可以转换为 JSON 格式，方法见下文。

对于大多数计算，默认会写入性质文件。
可通过 `!NoPropFile` 禁用此功能，也可在 `%output` 块中将其开启或关闭：

``` orca
%output
  PropFile false  # default: true
end
```

:::{caution}
每次单点计算都要多次读取并重写整个文件。因此，对含数千个原子的体系进行几何优化时，每个优化周期的 I/O 开销可能增加几毫秒，累积数百步后，每个周期的开销可达数秒。建议在此类计算中禁用性质文件。在简单输入行中指定 `GOAT`、`MD-L-Opt`、`MM` 或 `GFN-FF` 时，默认禁用性质文件。
:::

(sec:property_file.txtFormat.detailed)=
## TXT 格式

ORCA 计算结束后会生成扩展名为 `.property.txt` 的性质文件。这是一个文本文件，可用任意文本编辑器读取和编辑。下面介绍其语法。

文件总是以如下三行开头：

```orca
*************************************************
******************* ORCA 6.1.x ******************
*************************************************
```

其中的 ORCA 版本号随所用版本而变（版本号也保存在 `Calculation_Status -> version` 中）。

接下来是各项性质。每项性质都以符号 `$` 后接性质名开头，以符号 `$` 后接 `End` 结束。

例如：
```orca
$SCF_Nuc_Gradient
   &GeometryIndex 1
   &NAtoms [&Type "Integer"] 2
   &gradNorm [&Type "Double"]       7.6940943132805237e-02
   &grad [&Type "ArrayOfDoubles", &Dim (6,1)]
                                                         0

0                                      6.7009699964043727e-10
1                                     -1.3755030800675890e-10
2                                      5.4405462640094826e-02
3                                     -6.7009699282161039e-10
4                                      1.3755031156980307e-10
5                                     -5.4405462640095381e-02
   &Method [&Type "String"] "SCF"
   &Level [&Type "String"] "Relaxed density"
   &Mult [&Type "Integer"] 1
   &State [&Type "Integer"] 0
   &Irrep [&Type "Integer"] 0
$End
```

每项性质由若干*分量*组成。每个分量以符号 `&` 开头，无结束符。

例如：

```orca
   &gradNorm [&Type "Double"]       7.6940943132805237e-02
```

每项性质的第一个分量都是 `GeometryIndex`，用于标识当前性质所属的几何结构。例如：

```orca
&GeometryIndex 1
```

注意，几何结构的索引从 1 开始。

其余分量的语法如下：
- 首先是分量起始符 `&`。
- 随后是分量名。
- 分量名后是一对方括号，其中列出有关该分量的信息。方括号内信息的语法详见 {ref}`sec:property_file.txtFormat.bracketInfo.detailed`。

方括号之后的内容取决于分量类型。

若类型为 `String`，则应给出用引号括起的字符串。
例如：

```orca
&Method [&Type "String"] "SCF"
```

若类型为 `Double` 或 `Integer`，则应给出相应类型的数值。
例如：

```orca
&NAtoms [&Type "Integer"] 2 "Number of atoms"
```

如上例所示，可在分量名所在行的数值之后，用引号括起分量说明或注释。
对于 `Array` 分量，注释放在数据*之前*。

若类型属于 `Array`，则在可选的注释之后另起一行写入数组。
数组分块写入，每块最多 8 列，各列以空白字符分隔。
每块首行列出列索引（从 0 开始）。
第二行是保留行，目前读取时忽略。
后续各行以行索引开头，随后是该行在相应各列的数据。
例如：

```orca
   &dipoleTotal [&Type "ArrayOfDoubles", &Dim (3,1)] "Total"
                                                         0

0                                     -5.1716015643064861e-01
1                                      5.1774970936823518e-02
2                                      7.8324050140722279e-01
```

对于 `Complex` 标量，依次输出实部和虚部两个数值，其后可加注释。对于 `ArrayOfComplex`，先输出整个数组的实部，再输出整个数组的虚部。

(sec:property_file.txtFormat.bracketInfo.detailed)=
### 方括号内的信息

方括号内的各条目以逗号（,）分隔。
首个也是最重要的条目为 `Type`，其取值如下：
- `Double`
- `Integer`
- `Boolean`
- `Complex`
- `String`
- `ArrayOfDoubles`
- `ArrayOfIntegers`
- `ArrayOfBooleans`
- `ArrayOfComplex`
- `Coordinates`
%-  "MixedMatrix"  % NOT IMPLEMENTED

例如：

```orca
&NAtoms [&Type "Integer"] 2
```

如果 `Type` 为数组类型，方括号内还必须通过 `Dim` 条目指定数组的维度。注意，所有数组均为二维数组！
例如：

```orca
&ATNO [&Type "ArrayOfIntegers", &Dim (2,1)]
```

如果数值未采用原子单位（a.u.），还可通过 `Units` 指明单位。例如：

```orca
&dipoleMagnitude [&Type "Double", &Units "Debye"]       9.4000050960598935e-01
```

(sec:property_file.jsonFormat.detailed)=
## JSON 格式

性质文件也可输出为 JSON 格式。程序内部通过将 `txt` 格式转换为 JSON 格式来实现。生成 JSON 性质文件有两种方法。

第一种方法是在常规 ORCA 输入中使用 `JSONPropFile` 关键词。

```orca
%Output
  JSONPropFile True
End
```

这样会生成 `basename.property.txt`，并另外生成 `basename.property.json`。

第二种方法是使用 [`orca_2json` 命令](sec:orca_2json.availableinformation.propertyFile)。
首先运行常规 ORCA 计算，生成 `basename.property.txt`，然后用下列命令将其转换为 `basename.property.json`：

```orca
orca_2json basename -property
```

文件结构如下：
```orca
{
  "<GlobalPropertyName>": {
    "<ComponentName>": <value>,
    <More components>
  },
  <More global properties>
  "Geometries": [
    {
      "Geometry": {
        "Coordinates": {
            "Cartesians": [
                [
                    "<Symbol>",
                    <X>,
                    <Y>,
                    <Z>
                ],
                <More atoms>
            ],
            "Type": "Cartesians",
            "Units": "a.u."
        },
        "NAtoms": <value>,
        <More components>
      },
      "<PropertyName>": {
        "<ComponentName>": <value>,
        <More components>
      },
      <More properties for this geometry>
    },
    <More geometries>
  ]
}
```

全局性质即与几何结构无关的性质，包括 `Calculation_Status`、`Calculation_Info` 和 `Calculation_Timings`。

大多数分量的数据类型直接转换为对应的 JSON 类型。
所有 `Array` 分量均以嵌套列表存储为二维数组，即使其中一维的长度为 1 也如此。`Complex` 和 `ArrayOfComplex` 的实部和虚部分开存储：
```orca
"ComplexComponentName": {
  "re": <real part>,
  "im": <imaginary part>
},
"ComplexArrayComponentName": {
  "re": [
      [<r11>, <r12>, <...>],
      [<r21>, <r22>, <...>],
      <...>
    ],
  "im": [
      [<i11>, <i12>, <...>],
      [<i21>, <i22>, <...>],
      <...>
    ]
}
```


(sec:property_file.list)=
## 可用性质列表

```{include} property_file_list.md
```
