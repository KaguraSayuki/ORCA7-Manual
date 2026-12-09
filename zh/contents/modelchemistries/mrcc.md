```{index} 耦合簇
```

(sec:modelchemistries.mrcc)=
# 任意阶耦合簇方法（MRCC 接口）
ORCA 通过[自动代码生成](sec:modelchemistries.autoci)实现了多种高阶理论（CC3、CISDT、CCSDTQ、MP4），还提供了调用 Kallay 开发的功能强大的 MRCC 程序的接口。用户须另行获取该程序。该接口仅计算单点能量，也可据此进行刚性扫描或数值振动频率计算。

接口用法如下：

```orcainput
#
# Test the MRCC code of Mihael Kallay
#
! cc-pVDZ Conv SCFConv10 UseSym 

%mrcc method   "CCSDT"
      ETol     9
      end 

* xyz 0 1
F 0 0 0
H 0 0 0.95
*
```

Method 字符串可取下列任一值：

```orca
# The excitation level specification can be anything
# like SD, SDT, SDTQ, SDTQP etc.
 %mrcc method   "CCSDT"
                "CCSD(T)"
                "CCSD[T]"
                "CCSD(T)_L"  (the lambda version)
                "CC3"
                "CCSDT-1a"
                "CCSDT-1b"
                "CISDT"
```

不建议用这套程序进行 CCSD、CCSD(T) 或 CISD 计算。它的优势在于高阶计算。目前该接口尚不支持开壳层计算。


