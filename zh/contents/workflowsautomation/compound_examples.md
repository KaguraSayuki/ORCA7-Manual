(sec:workflowsautomation.compound_examples)=
# Compound 示例

(sec:workflowsautomation.compound_examples.introduction)=
## 引言

Compound 脚本库见 https://github.com/ORCAQuantumChemistry/CompoundScripts 。

(sec:workflowsautomation.compound_examples.HelloWorld)=
## Hello World

**说明**

这是最简单的脚本，却展示了 *Compound* 的一个重要特点：它可以在不启动常规 ORCA 计算的情况下驱动其他任务。本例的任务只是输出一条消息。

**文件名**

helloWorld.inp

**脚本**
```orcainput
%Compound
  print("Hellow World!\n");
EndRun
```


## 依次运行多个作业

**说明**

ORCA 的 *'New_Job'* 功能将在未来弃用，应停止使用。本例展示了如何用 *Compound* 依次运行一系列计算。

**文件名**

replaceNewJob.inp

**脚本**
```orcainput
# This is a small script thas shows how
# 'Compound' can replace the previous
# ORCA '$New_Job' feature
%Compound
  # ------------------------------------
  # First job
  # ------------------------------------
  New_Step
    !BP86 
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    *
  Step_End
  # ------------------------------------
  # Second job with same goemetry
  # but different functional
  # ------------------------------------
  New_Step
    !B3LYP
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    *
  Step_End
EndRun
```

**注释**

从 *Compound* 的用法来看，这个脚本还可以写得更紧凑、清晰且通用。此处只为说明，如何用 *Compound* 替换旧版 ORCA 计算中即将弃用的 *'New_Job'* 功能。

## 高精度总能量计算

**说明**

本脚本采用 N. J. DeYonker、T. R. Cundari 和 A. K. Wilson 在 J. Chem. Phys. 124, 114104 (2006) 中发表的方案，计算高精度的分子总能量。

**文件名**

ccCA_CBS_2.cmp

**脚本**
```orcainput
# This is a small script thas shows how
# 'Compound' can replace the previous
# ORCA '$New_Job' feature
%Compound
  # ------------------------------------
  # First job
  # ------------------------------------
  New_Step
    !BP86 
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    *
  Step_End
  # ------------------------------------
  # Second job with same goemetry
  # but different functional
  # ------------------------------------
  New_Step
    !B3LYP
    *xyz 0 1
      H 0.0 0.0 0.0
      H 0.0 0.0 0.8
    *
  Step_End
EndRun
```

**注释**

值得注意的是，该方案直接对总能量进行外推，没有分别外推 HF 能量和相关能。

## 扫描
**说明**

本例进行一维几何扫描。脚本以 Ne–Ne 核间距为扫描坐标，也可按研究需要修改。

**文件名**

scan_1D_1M_1P.cmp

**脚本**
```orcainputcompound
# Author : Dimitrios G. Liakos
# Date   : May of 2024
#
# This is a script that will calculate and potentially
#   plot ONE property(1P) along a scan in ONE dimesion (1D)
#   using only ONE method (1M)
#
#   It is part of a series of scripts for different 
#     combinations of scans for dimensions, methods, 
#     and properties
#
# Here as an example we use for:
#    - dimension: the Ne-Ne bond (dist)
#    - method   : "HF" (method)
#    - property : the SCF energy (propName) 
#      
# The script creates a csv file with the absolute energies
#   and an additional one with the potential energies  in
#   kcal/mol. Both will be saved on disk.
# 
# If 'DoPython' is set to true it will also create a python
#   script that plots the generated values and then run 
#   it. The python script will be saved on disk and thus one
#   can afterwards manipulate it.
#
# NOTE The boolean option plotPotential will choose between 
#      plotting absolute values or potential.
#
# NOTE The boolean obtion doKcal if set to true multiplies 
#      the potential values with the HartreeToKcal factor.
#
# NOTE In case the doPython is set to true the script expects
#   that python3 is avaiable and also the following libraries:
#   - pandas
#   - seaborn
#   - matplotlib.pyplot 
# 
# -------------------------------------------------------------
#
# ----------------    Variables to change (e.g. through 'with')   --------------------------
Variable method       = "HF";             # The methods of the calculation
Variable basis        = "cc-pVDZ";        # The basis set of the calculation
Variable restOfInput  = "TightSCF";       # Maybe something common for the simple input
Variable charge       = 0;                # Charge
Variable mult         = 1;                # Spin multiplicity
Variable myPropName   = "SCF_Energy";     # The properties we want to read
#
Variable lowerLimit   = 2.5;              # Lower limit value
Variable UpperLimit   = 5.0;              # Upper limit value
Variable NSteps       = 13;               # Number of steps for the grid
Variable baseFilename = "myPotential";    # The basename for the created files
Variable plotPotential= true;             # Plot the potential instead of absolute values
Variable DoKcal       = true;             # Multiply the potential values with the HartreeToKcal factor
Variable removeFiles  = true;             # Remove *_Compound_*, *bas* files
# ------------------  python plot relevant variables ---------------------------------------
Variable DoPython     = true;             # if we want python or not
Variable lw           = 4;                # The line width in case we plot with python
Variable marker       = "o";              # The type of markers
Variable markerSize   = 10;               # The size of the markers in case we plot
Variable fontSize     = 18;
#
# -----------------------      Rest of the variables       ---------------------------------
#
Variable HartreeToKcal = 627.5096080305927;                   # Hartree to kcal/mol conversion factor
Variable stepSize      = (UpperLimit-LowerLimit)/(NSteps-1);  # The stepsize of the grid
Variable calcValues[NSteps];                                  # An array to store the calculated values
Variable  res, dist, calcValue;
Variable myFilename, csvFilename;
Variable fPtr;                                                # A file to write

# ---------------------------------------------------
#  Open and Write file header for the absolute values
# ---------------------------------------------------
write2String(csvFilename, "%s_absValues.csv", baseFilename);
fPtr = OpenFile(csvFilename, "w");
write2File(fptr, "distance,method,property,calcValue\n");

# ---------------------------------------------------
#  Perform the calculations and update the file
# ---------------------------------------------------
for iStep from 0 to NSteps-1 Do
  dist = lowerLimit + (iStep)*stepSize;
  New_Step 
    !&{method} &{basis} &{restOfInput}
    *xyz &{charge} &{mult} 
      Ne 0.0 0.0 0.0
      Ne 0.0 0.0 &{dist}
    *
    Step_end
    res = calcValue.readProperty(propertyName=myPropName);
    write2File(fPtr, "%.4lf,%20s,%20s,%20.10lf\n", dist, method,myPropName, calcValue);
    calcValues[iStep]=calcValue;
EndFor    
CloseFile(fPtr);   # Close the file

# ---------------------------------------------------
# Evaluate and write the relative values
# ---------------------------------------------------
write2String(csvFilename, "%s_relValues.csv", baseFilename);
fPtr = OpenFile(csvFilename, "w");
write2File(fPtr, "distance,method,property,calcValue\n");
for iStep from 0 to NSteps-1 Do
  dist = lowerLimit + (iStep)*stepSize;
  if (DoKcal) then
    calcValue = (calcValues[iStep]-calcValues[NSteps-1])*HartreeToKcal;
  else
    calcValue = calcValues[iStep]-calcValues[NSteps-1];
  EndIf        
  write2File(fPtr, "%.4lf,%20s,%20s,%20.10lf\n", dist, method,myPropName, calcValue);
EndFor
CloseFile(fPtr);   # Close the file

if (removeFiles) then
  sys_cmd("rm *_Compound_* *.bas*");
EndIf

# ---------------------------------------------------
#  Create a python file and run it
# ---------------------------------------------------
if (DoPython) then
  if (plotPotential) then
    write2String(csvFilename, "%s_relValues.csv", baseFilename);
  else
    write2String(csvFilename, "%s_absValues.csv", baseFilename);
  endIf 

  write2String(myFilename, "%s.py", baseFilename);
  fPtr = openFile(myFilename, "w");
  # Import necessary libraries
  write2File(fPtr, "import pandas as pd\n");
  write2File(fPtr, "import seaborn as sns\n");
  write2File(fPtr, "import matplotlib.pyplot as plt\n");
  # Read the csv file
  write2File(fPtr, "df = pd.read_csv('%s')\n", csvFilename);
  #Make a lineplot
  write2File(fPtr, "sns.lineplot(data=df, x=\"distance\", y=\"calcValue\", hue=\"property\", \n
                       lw=%d, markers=True, marker='%s', markersize=%d, dashes=False)\n", lw, marker, markersize);
  write2File(fPtr, "plt.axhline(y=0, color='black', linestyle='-', linewidth=1)\n");
  write2File(fPtr, "plt.title(\"Energy Potential\", fontsize=%d)\n", fontsize+4);
  write2File(fPtr, "plt.xlabel(\"Ne-Ne Distance\", fontsize=%d)\n", fontsize);
  write2File(fPtr, "plt.ylabel(\"Energy (kcal/mol)\", fontsize=%d)\n", fontsize);
  write2File(fPtr, "plt.xticks(fontsize=%d)\n", fontSize);
  write2File(fPtr, "plt.yticks(fontsize=%d)\n", fontSize);
  write2File(fPtr, "plt.show()\n");
  closeFile(fPtr);
  sys_cmd("python3 %s", myFilename);
EndIf

End
```

**注释**

脚本中的两个变量 *removeFiles* 和 *DoPython* 值得注意。若将前者设为 *true*，计算结束后脚本会调用系统命令删除不再需要的文件。若将 *DoPython* 设为 *true*，脚本会读取生成的 *.csv* 文件，写出用于绘制结果的 *Python* 脚本，然后运行该脚本生成图形。


## 极化率的数值计算


**说明**

本脚本通过施加电场的单点能计算，以数值方法求取分子的极化率。

**文件名**

numericalPolarizability.cmp

**脚本**
```orcainputcompound
# Authors: Dimitrios G. Liakos / Frank Neese / Zikuan Wang
# Date   : May of 2024
#
# This is a compound script that calculates the
#  dipole-dipole polarizability tensor numerically
#  using the double derivative of energy.
#
# The idea is the following:
#
# 1 Perform a field free calculation
#
# 2 Loop over directions I=X,Y,Z
#
# 3 Loop over directions J=X,Y,Z
#
#    - put a small Q-field in directions I and J
#    - Solve equations to get the energy for each combination
#    - Polarizability alpha(I,J) =- ( E(+I,+J) - E(+I,-J)-E(-I,+J)+ E(-i,-j)/(4*Field^2)
# 4 Print polarisability
#
# ----------------------------------------------------------------------
# ----------------------    Variables    -------------------------------
# --- Variables to be adjusted (e.g. using 'with' ----------------------
Variable molecule    = "h2o.xyz";
Variable charge      = 0;
Variable mult        = 1;
Variable method      = "HF";
Variable basis       = " ";
Variable restOfInput = "VeryTightSCF";
Variable blocksInput = " ";
Variable E_Field     = 0.0001;
Variable enPropName  = "JOB_Info_Total_En";
Variable removeFiles = true;
# -------------- Rest of the variables --------------------------------
Variable FField[3];
Variable EFree, EPlusPlus, EPlusMinus, EMinusPlus, EMinusMinus, a[3][3];
Variable FFieldStringPlusPlus, FFieldStringPlusMinus;
Variable FFieldStringMinusPlus, FFieldStringMinusMinus;
Variable aEigenValues, aEigenVectors;

# -----------------------------------------
# Calculation without field
# -----------------------------------------
New_Step
  !&{method} &{basis} &{restOfInput}
  &{blocksInput}
  *xyzfile &{charge} &{mult} &{molecule}
Step_End
EFree.ReadProperty(propertyName=enPropName);

# ------------------------------------------------------------
# Loop over the x, y, z directions
# ------------------------------------------------------------
for i from 0 to 2 Do
  for j from 0 to 2 Do
    # ----------------------------------------------------------
    # Create the appropriate direction oriented field string 
    # ----------------------------------------------------------
    # ---------------------- (++) ------------------------------
    for k from 0 to 2 Do
      FField[k] = 0.0;
    EndFor
    FField[i] = FField[i] + E_Field;
    FField[j] = FField[j] + E_Field;
    write2String(FFieldStringPlusPlus,   " %lf,  %lf,  %lf",
    FField[0], FField[1], FField[2]);
    #
    # --------------------- (+-) ------------------------------
    for k from 0 to 2 Do
      FField[k] = 0.0;
    EndFor
    FField[i] = FField[i] + E_Field;
    FField[j] = FField[j] - E_Field;
    write2String(FFieldStringPlusMinus,   " %lf,  %lf,  %lf",
    FField[0], FField[1], FField[2]);
    #
    # --------------------- (-+) ------------------------------
    for k from 0 to 2 Do
      FField[k] = 0.0;
    EndFor
    FField[i] = FField[i] - E_Field;
    FField[j] = FField[j] + E_Field;
    write2String(FFieldStringMinusPlus,   " %lf,  %lf,  %lf",
    FField[0], FField[1], FField[2]);
    #
    # --------------------- (--) ------------------------------
    for k from 0 to 2 Do
      FField[k] = 0.0;
    EndFor
    FField[i] = FField[i] - E_Field;
    FField[j] = FField[j] - E_Field;
    write2String(FFieldStringMinusMinus,   " %lf,  %lf,  %lf",
    FField[0], FField[1], FField[2]);

    # ----------------------------------------
    # Perform the calculations. 
    # The plus_plus (++) one  
    # ----------------------------------------
    ReadMOs(1);
    New_Step
      !&{method} &{basis} &{restOfInput}
      %SCF
        EField = &{FFieldStringPlusPlus}
      End
      &{blocksInput}
    Step_End
    EPlusPlus.readProperty(propertyName=enPropName);
    # ----------------------------------------
    # The plus_minus (+-) one
    # ----------------------------------------
    ReadMOs(1);
    New_Step
      !&{method} &{basis} &{restOfInput}
       %SCF
        EField = &{FFieldStringPlusMinus}
      End
      &{blocksInput}
    Step_End
    EPlusMinus.readProperty(propertyName=enPropName);
    # ----------------------------------------
    # The minus_plus (-+) one  
    # ----------------------------------------
    ReadMOs(1);
    New_Step
      !&{method} &{basis} &{restOfInput}
      %SCF
        EField = &{FFieldStringMinusPlus}
      End
      &{blocksInput}
    Step_End
    EMinusPlus.readProperty(propertyName=enPropName);
    # ----------------------------------------
    # And the minus_minus (--) one
    # ----------------------------------------
    ReadMOs(1);
    New_Step
      !&{method} &{basis} &{restOfInput}
       %SCF
        EField = &{FFieldStringMinusMinus}
      End      
      &{blocksInput}
    Step_End
    EMinusMinus.readProperty(propertyName=enPropName); 
 
    a[i][j] = -(EPlusPlus-EPlusMinus-EMinusPlus+EMinusMinus)/(4*E_Field*E_Field);
  EndFor
EndFor

# -----------------------------------------
# Diagonalize
# -----------------------------------------
a.Diagonalize(aEigenValues, aEigenVectors);

# -----------------------------------------
# Do some printing
# -----------------------------------------
print( "\n\n");
print( " -------------------------------------------------------\n");
print( "                   COMPOUND                             \n");
print( " Numerical calculation of dipole polarizability\n");
print( " -------------------------------------------------------\n");
print( " Molecule    : %s\n", molecule);
print( " charge      : %d\n", charge);
print( " Mult        : %d\n", mult);
print( " Method      : %s\n", method);
print( " Basis       : %s\n", basis);
print( " RestOfInput : %s\n", restOfInput);
print( " BlocksInput : %s\n", blocksInput); 
print( " The electric field perturbation used was:    %.5lf a.u.\n", E_Field);
print( " \n\n");

print( " -------------------------------------------------------\n");
print( " Raw electric dipole  polarizability tensor is:\n");
print( " -------------------------------------------------------\n");
For i from 0 to 2 Do
  print("%13.8lf  %13.8lf  %13.8lf\n", a[i][0], a[i][1], a[i][2]);
EndFor
print( " -------------------------------------------------------\n");
print("\n");

print( " -------------------------------------------------------\n");
print( " Raw electric dipole polarizability Eigenvalues\n");
print( " -------------------------------------------------------\n");
print("%13.8lf  %13.8lf  %13.8lf\n", aEigenValues[0], aEigenValues[1], aEigenValues[2]);
print( " -------------------------------------------------------\n");
print("\n");

print( " -------------------------------------------------------\n");
print( " Raw electric dipole polarizability Eigenvectors\n");
print( " -------------------------------------------------------\n");
For i from 0 to 2 Do
  print("%13.8lf  %13.8lf  %13.8lf\n", aEigenVectors[i][0], aEigenVectors[i][1], aEigenVectors[i][2]);
EndFor

print( "\n a isotropic value : %.5lf\n", (aEigenValues[0]+aEigenValues[1]+aEigenValues[2])/3.0);
print( " -------------------------------------------------------\n");
print("\n\n");
# 
#
# ---------------------------------------------------
#  Maybe remove unneccesary files
# ---------------------------------------------------
if (removeFiles) then
  sys_cmd("rm *_Compound_* *.bas* ");
EndIf
#
End
```

**注释**

本例还使用了 *Compound* 提供的线性代数函数 *diagonalize*。

(sec:workflowsautomation.compound_examples.iterativeopt)=
## 迭代优化
**说明**

本脚本先优化几何结构，再计算频率。如果出现虚频，就根据 Hessian 矩阵调整几何结构并重新优化。

**文件名**

iterativeOptimization.cmp

**脚本**
```orcainputcompound
# Author: Dimitrios G. Liakos and Franke Neese
# Date  : May/June of 2024
#
# *************************************** DESCRIPTION ***********************************************
# iterative Optimization protocol to find structure with no negative
# frequencies (e.g. real minima)
#
# Step 1. Run a single point calculation (we need it for the first property file)
#
# Step 1. Loop and perform calculations with (optimization and frequencies)
#
# Step 2. Check the frequencies. If there are negative ones use the hessian 
#         of the appropriate normal mode to adjust the geometry
#
# ------ Variables to adjust (e.g. using 'with') -------------------
Variable method          = "HF"; #"HF-3c";
Variable MaxNTries       =  25;   # Number of maximum tries
Variable CutOff          = -10.0; # CutOff for a negative frequency
Variable scaling         = 0.6;   # Scaling factor for normal mode
Variable NNegativeTarget = 0;     # Number of negative frequencies we allow
Variable myFilename      = "xyzInput.xyz";
Variable charge          = 0;
Variable multiplicity    = 2;
# ------------------------------------------------------------------
# ------            Rest of variables            -------------------  
Geometry myGeom;
Variable freqs, modes;
Variable res = -1;
Variable NNegative =   0;
Variable OptDone;

# -----------------------------------------------------------
# Perform a single point calculation. We need it for 
# the initial geometry from the property file
# -----------------------------------------------------------
New_Step
  !&{method}
Step_End
myGeom.Read();
myGeom.WriteXYZFile(filename=myFilename);

# -----------------------------------------------------------
# Start a for loop over number of tries
# ----------------------------------------------------------
For itry From 1 To maxNTries Do
  # --------------------------------------------
  # Perform a geometry optimization/Frequency calculation
  # --------------------------------------------
  New_Step
    ! &{method} freq Opt
    *xyzfile &{charge} &{multiplicity} &{myFilename}
  Step_End
  res = freqs.readProperty(propertyName = "THERMO_FREQS");
  res = modes.readProperty(propertyName = "HESSIAN_MODES");
  myGeom.Read();

  # ---------------------------------------------
  #  check for sufficiently negative frequencies
  # ---------------------------------------------
  NNegative = 0;
  For ifreq From 0 to freqs.GetSize()-1 Do
    if ( freqs[ifreq] < CutOff )  then
       myGeom.FollowNormalMode(vibrationSN=ifreq, scalingFactor=scaling);
       NNegative = NNegative + 1;
    endif
  endfor
  myGeom.WriteXYZFile(filename=myFilename);
  If ( NNegative <= NNegativeTarget ) then
    goto OptDone;
  endif
endfor

# -----------------------------------------------------------------
# Either found correct geometry or reached maximum number of tries.
# -----------------------------------------------------------------
OptDone :
if (NNegative > NNegativeTarget) then
  print("ERROR The program did not find a structure with the desired\n number of imaginary frequencies.\n There are %9.3lf negative frequencies after %3d steps", NNegative,itry);
else
  print("\nSUCCESS optimized structure with (%d) negative\n frequencies found after %3d steps", NNegative, itry);
endif

End
```

## 梯度外推

**说明**

本脚本以两点外推法分别外推分子梯度中的 Hartree-Fock 部分和电子相关部分，从而可以利用外推所得的梯度进行几何优化。

**文件名**

gradientExtrapolation.cmp

**脚本**
```orcainputcompound
#   Author: Dimitrios G. Liakos and Frank Neese
#   Date  : May of 2024
#
#   This is a compound file that extrapolates the
#   energy gradients to Complete Basis Set Limit (CBS).
#
#   STEPS:
#   Step1 : Run HF calculation with small basis set
#          Read scfGradX and scfEnX
#   Step2 : Run Correlation calculation with small basis set
#          Read totalGradX and totalEnX
#   Step3 : Calculate the gradient differene to get
#          the corrGradX (only the correlation part)
#   Step4 : Run HF calculation with big basis set
#          Read scfGradY and scfEnY
#   Step5 : Run correlation calculation with big basis set
#          Read totalGradY and totalEnY
#   Step6 : Calculate the gradient difference with the
#          big basis set to get corrGradY
#   Step7 : Evaluate scfGradCBS and scfEnCBS
#          using scfGradX and scfGradY
#   Step8 : Evaluate corrGradCBS using 
#          corrGradX and corrGradY
#   Step9 : Add scfGradCBS and corrGradCBS to get
#          totalGradCBS
#   Step10: If needed, create an ORCA engrad file
#
#
#   NOTE: It works with an xyz file the name of which we should provide.
#         using the variable initialXYZFilename.
#
#   We extrapolate the SCF part using the scheme 
#     proposed in: J. Phys. Chem. 129, 184116, 2008
#       E_SCF(X) = E_SCF(CBS)+Aexp(-a*SQRT(X))
#
#   We extrapolate the correlation part using the schem 
#     proposed in: J. Chem. Phys. 1997, 106, 9639
#   E_CBS(CORR)=(X^b*E_X(CORR)-Y^b*E_Y(CORR))/(X^b-Y^b)

#   We use alpha and beta exponents proposed in:
#     J. Chem. Theory Comput., 7, 33-43 (2011)
# ----------------------    Variables    -------------------------------
# --- Variables to be adjusted (e.g. using 'with' ----------------------
Variable Molecule           = "initial.xyz";   # xyz file of the initial structure
Variable charge             = 0;               # Charge
Variable multiplicity       = 1;               # Spin multiplicity
Variable method             = "MP2";           # The method we use for the calculation
Variable LowerBasis         = "cc-pVDZ";       # Small basis set
Variable UpperBasis         = "cc-pVTZ";       # Big basis set
Variable restOfInput        = "EnGrad ";       # The rest of the simple input
Variable addCorrelation     = true;            # If we have a correlation part
Variable scfEnPropName      = "MP2_Ref_Energy";  # The name of the property for the SCFenergy
Variable corrEnPropName     = "MP2_Corr_Energy"; # The name of the property for the correlation energy
Variable LowerCardinal      = 2;               # Cardinal number of small basis set
Variable UpperCardinal      = 3;               # Cardinal number of big basis set
Variable alpha              = 4.420;           # Exponent for SCF extrapolation
Variable beta               = 2.460;           # Exponent for corrleation extrapolation
Variable enGradFilename     = "result.engrad"; # Filename of the ORCA engrad file
Variable produceEnGradFile  = true;            # Produce an ORCA engrad file   
# ---------------------------------------------------------------------
# -------------- Rest of the variables --------------------------------
Geometry myGeom;
Variable scfGradX, scfGradY;                   # SCF Gradients
Variable scfEnX, scfEnY, scfEnCBS;             # SCF energies
Variable corrEnX, corrEnY, corrEnCBS;          # Correlation enegies
Variable totalGradX, totalGradY;               # Total Gradients
Variable eX = 0.0;
Variable eY = 0.0;
Variable res = -1;

Variable denominator = 0.0;
Variable gradX = 0.0, gradY = 0.0, gradCBS=0.0;
Variable nAtoms = 0;
Variable EnGradFile;
Variable Cartesians, AtomicNumbers;

# -------------------------------------------------------------------
# Step 1. SCF Calculation with small basis set (X)
# -------------------------------------------------------------------
New_Step
  ! HF &{LowerBasis} &{restOfInput}
  *xyzfile &{charge} &{multiplicity} &{Molecule}
Step_end
res = scfEnX.readProperty(propertyName="SCF_Energy");
res = scfGradX.readProperty(propertyName="Nuclear_Gradient", Property_Base=true);
myGeom.Read();
nAtoms = myGeom.GetNumOfAtoms();

# ------------------------------------------------------------------
# Step 2. Initialize rest of the variables
# ------------------------------------------------------------------
Variable corrGradX[3*nAtoms];   # Correlation part of gradient with basis X
Variable corrGradY[3*nAtoms];   # Correlation part of gradient with basis Y
Variable corrGradCBS[3*nAtoms]; # CBS estimation of correlation part of the gradient                            
Variable scfGradCBS[3*nAtoms];  # CBS estimation of SCF part of the gradient 
Variable totalGradCBS[3*nAtoms];# CBS estimation of total gradient

# -------------------------------------------------
# Step3. Correlation Calculation with small basis set (X)
# -------------------------------------------------
if (addCorrelation) then
  New_Step
    ! &{method} &{LowerBasis} &{restOfInput}
  Step_end
  res = scfEnX.readProperty(propertyName=scfEnPropName);
  res = corrEnX.readProperty(propertyName=corrEnPropName);
  res = totalGradX.readProperty(propertyName="Nuclear_Gradient", Property_Base=true);

  # -------------------------------------------------
  # Evaluate correlation gradient with small basis set (X)
  # -------------------------------------------------
  corrGradX =mat_p_mat(1, totalGradX, -1, scfGradX);
EndIf

# -------------------------------------------------
# Step4. SCF Calculation with large basis set (Y)
# -------------------------------------------------
New_Step
  !HF &{UpperBasis} &{restOfInput}
Step_End
res = scfEnY.readProperty(propertyName="SCF_Energy");
res = scfGradY.readProperty(propertyName="Nuclear_Gradient", Property_Base=true);

# -------------------------------------------------
# Step5. Correlation calculation with large basis set (Y)
# -------------------------------------------------
if (addCorrelation) then
  New_Step
    ! &{method} &{UpperBasis} &{restOfInput}
  Step_end
  res = scfEnY.readProperty(propertyName=scfEnPropName);
  res = corrEnY.readProperty(propertyName=corrEnPropName);
  res = totalGradY.readProperty(propertyName="Nuclear_Gradient", Property_Base=true);

  # -------------------------------------------------
  # Evaluate correlation gradient with big basis set Y
  # -------------------------------------------------
  corrGradY = mat_p_mat(1, totalGradY, -1, scfGradY);
EndIf

# -------------------------------------------------
# Step6. Extrapolate the SCF part of the gradient and energy
# -------------------------------------------------
eX               = exp(-alpha * sqrt(LowerCardinal));
eY               = exp(-alpha * sqrt(UpperCardinal));
denominator      = eY-eX;

scfEnCBS    = (scfEnX*eY - scfEnY*eX)/(eY-eX);
for i from 0 to scfGradX.GetSize()-1 Do
  gradX = scfGradX[i];
  gradY = scfGradY[i];

  scfGradCBS[i]  = (gradX * eY - gradY * eX)/denominator;
endFor

if (addCorrelation) then
  # -------------------------------------------------
  # Step7. Extrapolate the correlation part of the gradient and energy
  # -------------------------------------------------
  denominator = LowerCardinal^(beta)-(UpperCardinal)^(beta);

  corrEnCBS =  (LowerCardinal^(beta)*corrEnX-(UpperCardinal)^(beta)*corrEnY)/denominator;
  for i from 0 to scfGradX.GetSize()-1 Do
    gradX = corrGradX[i];
    gradY = corrGradY[i];

    corrGradCBS[i] = (LowerCardinal^(beta)*gradX-(UpperCardinal)^(beta)*gradY)/denominator;
  endFor

  # -------------------------------------------------
  # Add SCF and correlation part to get total CBS extrapolated values
  # -------------------------------------------------
  totalGradCBS = mat_p_mat( 1, scfGradCBS, 1, corrGradCBS);
EndIf


# -------------------------------------------------
# Step8. Present the results
# -------------------------------------------------
print( "\n\n\n");
print( "--------------------------------------------------------\n");
print( "             Compound Extrapolation of Gradient         \n");
print( "--------------------------------------------------------\n");
print( "Number of atoms       : %d\n", nAtoms);
print( "Lower basis set       : %s\n", LowerBasis);
print( "Upper basis set       : %s\n", UpperBasis);
print( "Alpha                 : %.2lf\n", alpha);
print( "Beta                  : %.2lf\n", beta);
print( "Lower Cardinal number : %d\n", LowerCardinal);
print( "Upper Cardinal number : %d\n", UpperCardinal);
print( "Method                : %s\n", method); 
print( "AddCorrelation        : %s\n", AddCorrelation.GetString());
print( "Produce EnGrad File   : %s\n", produceEnGradFile.GetString());
print( "\n\n");
print( "SCF Energy with small basis set         : %.12e\n", scfEnX);
print( "SCF Energy with big basis set           : %.12e\n", scfEnY);
print( "Extrapolated SCF energy                 : %.12e\n", scfEnCBS);
print("\n\n");
if (addCorrelation) then
  print( "Correlation Energy with small basis set : %.12e\n", corrEnX);
  print( "Correlation Energy with big basis set   : %.12e\n", corrEnY);
  print( "Extrapolated correlation  energy        : %.12e\n", corrEnCBS);
  print("\n\n");
  print( "Total Energy with small basis set : %.12e\n", scfEnX   + corrEnX);
  print( "Total Energy with big basis set   : %.12e\n", scfEnY   + corrEnY);
  print( "Extrapolated Total energy         : %.12e\n", scfEnCBS + corrEnCBS);
  print("\n\n");
else
  print( "Total Energy with small basis set : %.12e\n", scfEnX);
  print( "Total Energy with big basis set   : %.12e\n", scfEnY);
  print( "Extrapolated Total energy         : %.12e\n", scfEnCBS);
  print("\n\n");
EndIf

print( "----------------------------------------------------------------\n");
print( "SCF Gradient with basis set: %s\n", LowerBasis );
print( "----------------------------------------------------------------\n");
print( "Atom     %20s     %20s     %20s\n", "X", "Y", "Z"); 
for i from 0 to nAtoms-1 Do
  print("%4d     %20lf     %20lf     %20lf\n", i, scfGradX[3*i], scfGradX[3*i+1], scfGradX[3*i+2]);
EndFor
if (addCorrelation) then
  print( "----------------------------------------------------------------\n");
  print( "Correlation Gradient with basis set: %s\n", LowerBasis );
  print( "----------------------------------------------------------------\n");
  print( "Atom     %20s     %20s     %20s\n", "X", "Y", "Z");
  for i from 0 to nAtoms-1 Do
    print("%4d     %20lf     %20lf     %20lf\n", i, corrGradX[3*i], corrGradX[3*i+1], corrGradX[3*i+2]);
  EndFor

  print( "----------------------------------------------------------------\n");
  print( "Total Gradient with basis set: %s\n", LowerBasis );
  print( "----------------------------------------------------------------\n");
  print( "Atom     %20s     %20s     %20s\n", "X", "Y", "Z");
  for i from 0 to nAtoms-1 Do
    print("%4d     %20lf     %20lf     %20lf\n", i, totalGradX[3*i], totalGradX[3*i+1], totalGradX[3*i+2]);
  EndFor
EndIf

print( "----------------------------------------------------------------\n");
print( "SCF Gradient with basis set: %s\n", UpperBasis );
print( "----------------------------------------------------------------\n");
print( "Atom     %20s     %20s     %20s\n", "X", "Y", "Z");
for i from 0 to nAtoms-1 Do
  print("%4d     %20lf     %20lf     %20lf\n", i, scfGradY[3*i], scfGradY[3*i+1], scfGradY[3*i+2]);
EndFor

if (addCorrelation) then
  print( "----------------------------------------------------------------\n");
  print( "Correlation gradient with basis set: %s\n", UpperBasis );
  print( "----------------------------------------------------------------\n");
  print( "Atom     %20s     %20s     %20s\n", "X", "Y", "Z");
  for i from 0 to nAtoms-1 Do
    print("%4d     %20lf     %20lf     %20lf\n", i, corrGradY[3*i], corrGradY[3*i+1], corrGradY[3*i+2]);
  EndFor
  print( "----------------------------------------------------------------\n");
  print( "Total Gradient with basis set: %s\n", UpperBasis );
  print( "----------------------------------------------------------------\n");
  print( "Atom     %20s     %20s     %20s\n", "X", "Y", "Z");
  for i from 0 to nAtoms-1 Do
    print("%4d     %20lf     %20lf     %20lf\n", i, totalGradY[3*i], totalGradY[3*i+1], totalGradY[3*i+2]);
  EndFor 
EndIf

print( "----------------------------------------------------------------\n");
print( "Extrapolated SCF part of the Gradient:\n" );
print( "----------------------------------------------------------------\n");
print( "Atom     %20s     %20s     %20s\n", "X", "Y", "Z");
for i from 0 to nAtoms-1 Do
  print("%4d     %20lf     %20lf     %20lf\n", i, scfGradCBS[3*i], scfGradCBS[3*i+1], scfGradCBS[3*i+2]);
EndFor

if (addCorrelation) then
  print( "----------------------------------------------------------------\n");
  print( "Correlation Gradient with basis set:\n" );
  print( "----------------------------------------------------------------\n");
  print( "Atom     %20s     %20s     %20s\n", "X", "Y", "Z");
  for i from 0 to nAtoms-1 Do
    print("%4d     %20lf     %20lf     %20lf\n", i, corrGradCBS[3*i], corrGradCBS[3*i+1], corrGradCBS[3*i+2]);
  EndFor
  print( "----------------------------------------------------------------\n");
  print( "Total Gradient with basis set:\n" );
  print( "----------------------------------------------------------------\n");
  print( "Atom     %20s     %20s     %20s\n", "X", "Y", "Z");
  for i from 0 to nAtoms-1 Do
    print("%4d     %20lf     %20lf     %20lf\n", i, totalGradCBS[3*i], totalGradCBS[3*i+1], totalGradCBS[3*i+2]);
  EndFor
EndIf
print( "----------------------------------------------------------------\n");


if (produceEnGradFile) then
  # ------------------------------------------
  # Read the geometry of the last calculation
  # ------------------------------------------
  myGeom.Read();
  Cartesians = myGeom.GetCartesians();
  atomicNumbers = myGeom.GetAtomicNumbers();
  EnGradFile = openFile(enGradFilename, "w");
  Write2File(EnGradFile, "\n\n\n");
  Write2File(EnGradFile, " %d\n", nAtoms);
  Write2File(EnGradFile, "\n\n\n");
  if (addCorrelation) then
    Write2File(EnGradFile, " %.12lf\n", scfEnCBS + corrEnCBS);
  else
    Write2File(EnGradFile, " %.12lf\n", scfEnCBS);
  EndIf
  Write2File(EnGradFile, "\n\n\n");
  for i from 0 to 3*nAtoms-1 Do
    if (addCorrelation) then
      Write2File(EnGradFile, "     %20.12lf\n", totalGradCBS[i]);
    else
      Write2File(EnGradFile, "     %20.12lf\n", scfGradCBS[i]);
    EndIf
  EndFor
  Write2File(EnGradFile, "\n\n\n");
  for i from 0 to nAtoms-1 Do
    Write2File(EnGradFile, "%5d  %12.8lf  %12.8lf   %12.8lf\n", atomicNumbers[i], cartesians[i][0], cartesians[i][1], cartesians[i][2]);
  EndFor
  closeFile(EnGradFile);

EndIf

End
```

**注释**

## 采用 BSSE 校正梯度的几何优化

**说明**

本脚本用经过基组重叠误差（BSSE）校正的梯度优化分子几何结构。其中的关键步骤是调用第二个脚本来计算经过 BSSE 校正的梯度。

**文件名**

BSSEOptimization.cmp

**脚本**
```orcainputcompound
# Author:  Frank Neese and Dimitrios G. Liakos
# Date  :  May of 2024 
# ---------------------------------------------------
#
# This is a script that will use a compound script to 
#   calculate BSSE corrected gradients and use them
#   in combination with ORCA External Optimizer to
#   perform a geometry optimization. 
#
# We perform the following steps.
# 1. Choose a compound script that calculates the BSSE
#    corrected gradient.
#    We achieve this with the compoundFilename
#
# 2. Create a script to run an ORCA calculalation with
#    the external optimizer and the BSSE cprrected 
#    gradient. We do that by running a script that runs
#    an ORCA calculation that calculates the gradient
#    and then copy this gradient file back to the expected
#    name
#
# 3. Make a normal ORCA New_Step that calls the external
#    optimizer
#
# NOTE: Depending on the chosen method the property names of 
#       myPropName has to be adjusted. For the gradient we do 
#       not have this problem because we read the last 
#       available in the corresponding property file.
#
# NOTE: Variable baseFilename should have the name of the calling
#       orca input file!
#
# ----------------------    Variables    -------------------------------
# --- Variables to be adjusted (e.g. using 'with' ----------------------
Variable molecule           = "01.xyz";         # xyz file of the initial structure
Variable method             = "BP86";            # The method we use for the calculation
Variable basis              = " ";               # The basis set
Variable restOfInput        = "";                # The rest of the simple input
Variable charge             = 0;                 # Charge
Variable mult               = 1;                 # Spin multiplicity
Variable myPropName         = "SCF_Energy";      # The name of the property for the energy
variable myFilename         = "compoundBSSE";    # Name for the created xyz files
Variable baseFilename       = "run";
Variable gradCreateFile     = "BSSEGradient.cmp";# The compound script that extrapolates the gradient  
Variable DoOptimization     = false;             # Optimize the monomers or not
Variable produceEnGradFile  = true;              # Produce an ORCA engrad file   
Variable enGradFilename     = "result.engrad";   # Filename of the ORCA engrad file
# -------------------------------------------------------
#
#           Variables for the driver script
Variable createDriverScript = true;            # The shell script driver
Variable driverScript;                         # A script to create the extrapolated energy gradient
Variable driverScriptName   = "runningScript";
Variable submitCommand      = "orca";
# --------------------------------------------------------

# --------------------------------------------------------
#
#           Variables for the ORCA input
Variable createORCAInput = true;
Variable orcaInput;                           # The ORCA input for the gradient extrapolation
Variable orcaInputName  = "runGradient.inp";
# --------------------------------------------------------

# ------------------------------------------------
# 1. Maybe Create the necessary driver script  
#    for the external optimizer and make it executable
#    NOTE: This will depenend on the operating system
# -------------------------------------------------
if (createDriverScript) then
  driverScript = openFile(driverScriptName, "w");
  write2File(driverScript, "source ~/.bashrc\n");
  write2File(driverScript, "%s %s\n", submitCommand, orcaInputName );
  write2File(driverScript, "cp %s  %s_Compound_1_EXT.engrad\n", engradFilename, baseFilename);
  closeFile(driverScript);
  sys_cmd("chmod +x %s",driverScriptName);
EndIf

# ------------------------------------------------
# 2. Maybe Create the ORCA input that will run the 
#    compound script for the gradient extrapolation  
# -------------------------------------------------
if (createORCAInput) then
  orcaInput = openFile(orcaInputName, "w");
  Write2File(orcaInput, "%%Compound \"%s\"\n", gradCreateFile);
  Write2File(orcaInput, "  with\n");
  Write2File(orcaInput, "    molecule          =\"%s_Compound_1_EXT.xyz\"\;\n", baseFilename);
  Write2File(orcaInput, "    charge            = %d\;\n",     charge);
  Write2File(orcaInput, "    mutliplicity      = %d\;\n",     mult);
  Write2File(orcaInput, "    method            = \"%s\"\;\n", method);
  Write2File(orcaInput, "    basis             = \"%s\"\;\n", basis);
  Write2File(orcaInput, "    restOfInput       = \"%s\"\;\n", restOfInput);
  Write2File(orcaInput, "    myPropName        = \"%s\"\;\n", myPropName);
  Write2File(orcaInput, "    myFilename        = \"%s\"\;\n", myFilename);
  Write2File(orcaInput, "    removeFiles       = false\;\n");
  Write2File(orcaInput, "    DoOptimization    = %s\;\n",     DoOptimization.GetString());
  Write2File(orcaInput, "    produceEnGradFile = %s\;\n",     produceEnGradFile.GetString());
  Write2File(orcaInput, "    enGradFilename    = \"%s\"\;\n", enGradFilename); 
  Write2File(orcaInput, "End\n");
  closeFile(orcaInput);
EndIf

# ------------------------------------------------
# 3. Copy the initial XYZ file to the one needed
#    for the external optimizer 
# -------------------------------------------------
sys_cmd("cp %s %s_Compound_1_EXT.xyz", molecule, baseFilename);


# --------------------------------------------------
# 1. Run the driver ORCA input file that calls the
#    External optimizer
# --------------------------------------------------
New_Step
  !ExtOpt Opt 
  *xyzfile &{charge} &{mult} &{baseFilename}_Compound_1_EXT.xyz
  %method
    ProgExt "./&{driverScriptName}"
  End
Step_End

End
```

**注释**

初始结构中应包含幽灵原子。

## 伞式翻转脚本
**说明**

本脚本计算 NH_3 伞式翻转的势能，并确定势能面上极小点和极大点的位置。

**文件名**

Umbrella.cmp

**脚本**
```orcainputcompound
# ----------------------------------------------
# Umbrella coordinate mapping for NH3
# Author: Frank Neese
# ----------------------------------------------
variable JobName = "NH3-umbrella";
variable amin    = 50.0;
variable amax    = 130.0;
variable nsteps  = 21;
Variable energies[21];

Variable angle;
Variable JobStep;
Variable JobStep_m;
variable step;

Variable method = "BP86";
Variable basis  = "def2-SVP def2/J";

step  = 1.0*(amax-amin)/(nsteps-1);

# Loop over the number of steps
# ----------------------------
for iang from 0 to nsteps-1 do
  angle    = amin + iang*step;
  JobStep  = iang+1;
  JobStep_m= JobStep-1;
  if (iang>0) then
    Read_Geom(JobStep_m);
    New_step
      ! &{method} &{basis} TightSCF Opt
      %base "&{JobName}.step&{JobStep}"
      %geom constraints
        {A 1 0 2 &{angle} C}
        {A 1 0 3 &{angle} C}
        {A 1 0 4 &{angle} C}
        end
      end

    Step_End
  else
    New_step
      ! &{method} &{basis} TightSCF Opt
      %base "&{JobName}.step&{JobStep}"
      %geom constraints
        {A 1 0 2 &{angle} C}
        {A 1 0 3 &{angle} C}
        {A 1 0 4 &{angle} C}
        end
      end

      * int 0 1
      N 0 0 0 0.0 0.0 0.0
      DA 1 0 0 2.0 0.0 0.0
      H 1 2 0 1.06 &{angle} 0.0
      H 1 2 3 1.06 &{angle} 120.0
      H 1 2 3 1.06 &{angle} 240.0
      *
    Step_End
  endif
   energies[iang].readProperty(propertyName="SCF_ENERGY");
   print(" index: %3d Angle %6.2lf Energy: %16.12lf Eh\n", iang, angle, energies[iang]);
EndFor

# Print a summary at the end of the calculation
# ---------------------------------------------
print("////////////////////////////////////////////////////////\n");
print("// POTENTIAL ENERGY RESULT\n");
print("////////////////////////////////////////////////////////\n");
variable minimum,maximum;
variable Em,E0,Ep;
variable i0,im,ip;
for iang from 0 to nsteps-1 do
  angle   = amin + 1.0*iang*step;
  JobStep = iang+1;
  minimum = 0;
  maximum = 0;
  i0      = iang;
  im      = iang-1;
  ip      = iang+1;
  E0      = energies[i0];
  Em      = E0;
  Ep      = E0;
  if (iang>0 and iang<nsteps-1) then
    Em = energies[im];
    Ep = energies[ip];
  endif
  if (E0<Em and E0<Ep) then minimum=1; endif
  if (E0>Em and E0>Ep) then maximum=1; endif
  if (minimum = 1 ) then
    print(" %3d  %6.2lf %16.12lf (-)\n",JobStep,angle, E0 );
  endif
  if (maximum = 1 ) then
    print(" %3d  %6.2lf %16.12lf (+)\n",JobStep,angle, E0 );
  endif
  if (minimum=0 and maximum=0) then
    print(" %3d  %6.2lf %16.12lf    \n",JobStep,angle, E0 );
  endif
endfor
print("////////////////////////////////////////////////////////\n");

End # end of compound block
```

## 多参考计算
**说明**

本脚本计算自由原子的电子密度，并据此建立原子电子密度库。

**文件名**

atomDensities.inp

**脚本**
```orcainput
# FN 07/2024
#
# A compound script to run calculation on free atoms
# in order to generate a library of electron densities 
#
%compound
   Variable Element = {" ",
                         "H",                               "He",
			 "Li","Be","B" ,"C" ,"N" ,"O" ,"F" ,"Ne"
			 };
   Variable Nact    = {" ",
                         "1" ,                              "0",
			 "1" ,"0" ,"3" ,"4" ,"5" ,"6" ,"7" ,"0"
			 };

   Variable Norb    = {" ",
                         "1" ,                              "0",
			 "1" ,"0" ,"4" ,"4" ,"4" ,"4" ,"4" ,"0"
			 };

   Variable Nroots  = {" ",
                         "1" ,                              "0",
			 "1" ,"0" ,"3" ,"3" ,"1" ,"3" ,"3" ,"0"
			 };
			 
   Variable Charge  = {" ",
                       "0" ,                              "0",
		       "0" ,"0" ,"0" ,"0" ,"0" ,"0" ,"0" ,"0"
		       };

   Variable Mult    =  {" ",
                         "2" ,                              "1",
			 "2" ,"1" ,"2" ,"3" ,"4" ,"3" ,"2" ,"1"
			 };

   Variable HFTyp   = {" ",
                         "UHF",                                                           "RHF",
			 "CASSCF","RHF","CASSCF" ,"CASSCF" ,"CASSCF" ,"CASSCF" ,"CASSCF" ,"RHF"
			 };

   Variable el;
   for el from 1 to Element.GetSize()-1 do
      if (HFTyp[el]="CASSCF") then
        New_Step
	  ! cc-pVDZ VeryTightSCF Conv
	  %base "atom_&{Element[el]}_&{Charge[el]}_&{Mult[el]}"
	  %casscf  nel    = &{Nact[el]};
	           norb   = &{Norb[el]};
		   nroots = &{Nroots[el]};
		   mult   = &{Mult[el]};
		   end
         * xyz &{Charge[el]} &{Mult[el]}
	  &{Element[el]} 0.0  0.0   0.0 
	 *
	Step_end
      else
        New_Step
         ! &{HFTyp[el]} cc-pVDZ VeryTightSCF Conv
	  %base "atom_&{Element[el]}_&{Charge[el]}_&{Mult[el]}" 
         * xyz &{Charge[el]} &{Mult[el]}
	  &{Element[el]} 0.0  0.0   0.0 
	 *
	Step_end
      endif
   endfor

endrun;
```

**注释**

值得注意的是，脚本会根据所选原子采用不同的计算方法：一种是进行 CASSCF 计算，给出电子数、根数等参数；另一种是进行简单的 Hartree-Fock 计算。


## GoTo
**说明**

本简例演示如何在 *Compound* 中使用 *GoTo* 命令。

**文件名**

goTo_Example.inp

**脚本**
```orcainput
# Compound Example on GoTo usage
# Efficient ON/OFF switch

%Compound
  Variable switch="OFF";
  Variable turnOff, turnOn, loopEnd;
  Variable maxIter = 10;
  for i from 0 to maxIter do
    if (switch="ON") then
      GoTo turnOff;
    else
      GoTo turnOn;
    endIf
    turnOff:
      print("Switch: %s\n", switch);
      switch="OFF";
      GoTo loopEnd;
    turnON:
      print("Switch: %s\n", switch);
      switch="ON";
      GoTo loopEnd;
    loopEnd:
  EndFor
End
```

(sec:workflowsautomation.compound_examples.autodeltascf)=
## AutoDeltaSCF
(sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectrum)=
### 自旋纯化光谱
**说明**

这是一个较复杂的 *AutoDeltaSCF* *Compound* 脚本。它计算 DeltaSCF 光谱，利用自旋纯化公式对 DeltaSCF 单激发态中的自旋对称性破缺作近似校正，同时利用空间对称性。此外，脚本还按广义 Mulliken-Hush 方案计算透热耦合。

如果在 *DeltaSCF* 步骤的 *%scf* 块中加入 *ConvForced false* 和 *IgnoreConv true*，即使某次 *DeltaSCF* 计算未收敛，光谱计算也会继续。请谨慎使用这些设置，因为您可能无法仅凭谱线结果区分相应计算是否收敛。请务必自行检查各项 *DeltaSCF* 计算的收敛情况。

**文件名**

AutoDeltaSCF_Spectrum_Spin_Purification.cmp

**脚本**
```orcainput
# Author: Yorick Leonard Adrian Schmerwitz
# Date:   September 2026

# One-photon absorption DeltaSCF spectrum
# This version is only for excitations of closed-shell systems.
# Uses spin purification

 variable vInputXYZ = "inp.xyz";
 variable vCharge = "0";
 variable vMethod = "PBE";
 variable vBasis = "def2-SVP";
 variable vNRoots = 3;

 Print("\nStarting singlet ground state calculation.\n");

 New_Step
  !UHF &{vMethod} &{vBasis} UseSym KeepInts
  *xyzfile &{vCharge} 1 &{vInputXYZ}
 Step_End

 Alias aGroundStateStep;

 variable vOccupationStringAlpha;
 variable vOccupationStringBeta;
 variable vConstraintStringAlpha;
 variable vConstraintStringBeta;
 AutoDeltaSCF vDSCF(SpinPurification = true); # AutoDeltaSCF variable
 vDSCF.SetInitialConfigurations(StepID = aGroundStateStep, AutoDeltaSCFNRoots = vNRoots);
 variable vNumberOfExcitations = vDSCF.GetNumberOfExcitations();
 vDSCF.SetStartOfExcitedStateCalculations(StepID = aGroundStateStep);
 variable vExMixedEn;   # Spin-mixed excited state energy
 variable vExTripletEn; # Triplet excited state energy
 variable gNoExcitations;
 variable vIsTripletGroundState = False;
 variable vNoExcitations = False;

 If (vNumberOfExcitations = 0) Then
  vNoExcitations = True;
  GoTo gNoExcitations;
 EndIf

 Print("\nPerforming %d DeltaSCF excited state calculations.\n", vNumberOfExcitations);
 For vExID from 1 to vNumberOfExcitations Do
  Print("\nPerforming mixed-spin state calculation %d.\n", vExID);
  ReadMOs(aGroundStateStep);
  vOccupationStringAlpha = vDSCF.GetOccupationString(ExcitationID = vExID);
  New_Step
   !UHF &{vMethod} &{vBasis} UseSym DeltaSCF FRSOSCF
   %scf
    AlphaConf &{vOccupationStringAlpha}
    DoMOM 0
   end
   *xyzfile &{vCharge} 1 &{vInputXYZ}
  Step_End
  Alias aExcitedStateStep;
  Read vExMixedEn = JOB_INFO_TOTAL_EN[aExcitedStateStep];
  Print("Initial occupation: %s\n", vOccupationStringAlpha);
  Print("Final energy: %21.16lf\n", vExMixedEn);

  Print("\nPerforming corresponding triplet state calculation %d.\n", vExID);
  ReadMOs(aGroundStateStep);
  vIsTripletGroundState = vDSCF.IsTripletGroundState(ExcitationID = vExID);
  vOccupationStringAlpha = vDSCF.TripletGetAlphaOccupationString(ExcitationID = vExID);
  vOccupationStringBeta  = vDSCF.TripletGetBetaOccupationString (ExcitationID = vExID);
  If (vIsTripletGroundState) Then
   Print("\nThis is the triplet ground state. Using ground-state-specific SCF settings\n");
   New_Step
    !UHF &{vMethod} &{vBasis} UseSym
    *xyzfile &{vCharge} 3 &{vInputXYZ}
   Step_End
  Else
   vConstraintStringAlpha = vDSCF.TripletGetAlphaConstraintString(ExcitationID = vExID);
   vConstraintStringBeta  = vDSCF.TripletGetBetaConstraintString (ExcitationID = vExID);
   New_Step
    !UHF &{vMethod} &{vBasis} UseSym DeltaSCF FRSOSCF
    %scf
     AlphaConf   &{vOccupationStringAlpha}
     BetaConf    &{vOccupationStringBeta}
     AlphaConstr &{vConstraintStringAlpha}
     BetaConstr  &{vConstraintStringBeta}
     DoMOM 0
    end
    *xyzfile &{vCharge} 3 &{vInputXYZ}
   Step_End
  EndIf
  Alias aExcitedTripletStateStep;
  Read vExTripletEn = JOB_INFO_TOTAL_EN[aExcitedTripletStateStep];
  Print("Initial alpha occupation: %s\n", vOccupationStringAlpha);
  Print("Initial beta occupation:  %s\n", vOccupationStringBeta);
  Print("Final energy: %21.16lf\n", vExTripletEn);
  Print("Final spin-purified energy: %21.16lf\n", 2.0 * vExMixedEn - vExTripletEn);
 EndFor
 vDSCF.PrintSpectrum(PrintGMH = true);

 gNoExcitations:
  If (vNoExcitations) Then
   Print("\nNo DeltaSCF excited states to be calculated.\n");
  EndIf
End
```

(sec:workflowsautomation.compound_examples.autodeltascf.spinpurifiedspectralline)=
### 自旋纯化谱线
**说明**

这个较复杂的 *AutoDeltaSCF* *Compound* 脚本计算指定的 DeltaSCF 谱线，利用自旋纯化公式对 DeltaSCF 单激发态中的自旋对称性破缺作近似校正，同时利用空间对称性。脚本还按广义 Mulliken-Hush 方案计算透热耦合。

**文件名**

AutoDeltaSCF_Spectral_Line_Spin_Purification.cmp

**脚本**
```orcainput
# Author: Yorick Leonard Adrian Schmerwitz
# Date:   September 2026

# One-photon absorption DeltaSCF spectrum
# This version is only for excitations of closed-shell systems.
# Uses spin purification

 # Variables to override in "With" block in orca.inp
 variable vInputXYZ = "inp.xyz";
 variable vCharge = "0";
 variable vMethod = "PBE";
 variable vBasis = "def2-SVP";
 variable vNRoots = 1;
 variable vOccStr = "0,1,0,1";      # AlphaConf
 variable vIsTripletGroundState = False; # Set to True if the previous is "0,1"

 Print("\nStarting singlet ground state calculation.\n");

 New_Step
  !UHF &{vMethod} &{vBasis} UseSym KeepInts # KeepInts is important

  %elprop
   Dipole 1
   Origin CenterOfNucCharge
  end

  *xyzfile &{vCharge} 1 &{vInputXYZ}
 Step_End

 Alias asGroundStateStep;

 variable vOccupationStringAlpha;
 variable vOccupationStringBeta;
 variable vConstraintStringAlpha;
 variable vConstraintStringBeta;
 variable vExMixedEn;   # Spin-mixed excited state energy
 variable vExTripletEn; # Triplet excited state energy
 variable gsNoExcitations;
 variable vNoExcitations = False;

 AutoDeltaSCF vDSCF(SpinPurification = true); # AutoDeltaSCF variable
 vDSCF.SetInitialConfigurations(StepID = asGroundStateStep, AutoDeltaSCFNRoots = vNRoots);
 variable vNumberOfExcitations = vDSCF.GetNumberOfExcitations();
 vDSCF.SetStartOfExcitedStateCalculations(StepID = asGroundStateStep);

 If (vNumberOfExcitations = 0) Then
  vNoExcitations = True;
  GoTo gsNoExcitations;
 EndIf

 Print("\nPerforming mixed-spin state calculation.\n");
 ReadMOs(asGroundStateStep);
 New_Step
  !UHF &{vMethod} &{vBasis} UseSym DeltaSCF FRSOSCF
  %scf
   AlphaConf &{vOccStr}
   DoMOM 0
  end
  *xyzfile &{vCharge} 1 &{vInputXYZ}
 Step_End

 Alias asExcitedStateStep;
 Read vExMixedEn = JOB_INFO_TOTAL_EN[asExcitedStateStep];
 Print("Initial occupation: %s\n", vOccStr);
 Print("Final energy: %21.16lf\n", vExMixedEn);

 Print("\nPerforming corresponding triplet state calculation.\n");
 ReadMOs(asGroundStateStep); # Read ground state MOs

 vOccupationStringAlpha = vDSCF.MakeTripletOccupationStringAlpha(vOccStr);
 vOccupationStringBeta  = vDSCF.MakeTripletOccupationStringBeta (vOccStr);

 If (vIsTripletGroundState) Then
  Print("\nThis is the triplet ground state. Using ground-state-specific SCF settings\n");
  New_Step
   !UHF &{vMethod} &{vBasis} UseSym
   *xyzfile &{vCharge} 3 &{vInputXYZ}
  Step_End
 Else # Otherwise, do normal DeltaSCF

  vConstraintStringAlpha = vDSCF.MakeTripletConstraintStringAlpha(vOccStr);
  vConstraintStringBeta  = vDSCF.MakeTripletConstraintStringBeta (vOccStr);
  New_Step
   !UHF &{vMethod} &{vBasis} UseSym DeltaSCF FRSOSCF
   %scf
    AlphaConf   &{vOccupationStringAlpha}
    BetaConf    &{vOccupationStringBeta}
    AlphaConstr &{vConstraintStringAlpha}
    BetaConstr  &{vConstraintStringBeta}
    DoMOM 0
   end
   *xyzfile &{vCharge} 3 &{vInputXYZ}
  Step_End
 EndIf

 Alias asExcitedTripletStateStep;
 Read vExTripletEn = JOB_INFO_TOTAL_EN[asExcitedTripletStateStep];
 Print("Initial alpha occupation: %s\n", vOccupationStringAlpha);
 Print("Initial beta occupation:  %s\n", vOccupationStringBeta);
 Print("Final energy: %21.16lf\n", vExTripletEn);
 Print("Final spin-purified energy: %21.16lf\n", 2.0 * vExMixedEn - vExTripletEn);

 vDSCF.PrintSpectralLine(OccupationString = vOccStr, PrintGMH = true);

 gsNoExcitations:
  If (vNoExcitations) Then
   Print("\nNo DeltaSCF excited states to be calculated.\n");
  EndIf
End
```

(sec:workflowsautomation.compound_examples.autodeltascf.rohfspectrum)=
### ROHF 光谱
**说明**

这个较复杂的 *AutoDeltaSCF* *Compound* 脚本采用自旋限制性开壳层 Hartree-Fock 形式计算 DeltaSCF 光谱。该形式本身即保证单激发跃迁的自旋对称性。脚本还按广义 Mulliken-Hush 方案计算透热耦合。

**文件名**

AutoDeltaSCF_Spectrum_ROHF.cmp

**脚本**
```orcainput
# Author: Yorick Leonard Adrian Schmerwitz
# Date:   September 2026

# One-photon absorption DeltaSCF spectrum
# This version is only for excitations of closed-shell systems.
# Uses ROHF

 variable vInputXYZ = "inp.xyz";
 variable vCharge = "0";
 variable vBasis = "def2-SVP";
 variable vNRoots = 3;

 Print("\nStarting singlet ground state calculation.\n");

 New_Step
  !RHF &{vBasis} UseSym KeepInts
  *xyzfile &{vCharge} 1 &{vInputXYZ}
 Step_End

 Alias aGroundStateStep;

 variable vOccupationString;
 AutoDeltaSCF vDSCF(AutoDeltaSCFROHF = true); # AutoDeltaSCF variable
 vDSCF.SetInitialConfigurations(StepID = aGroundStateStep, AutoDeltaSCFNRoots = vNRoots);
 variable vNumberOfExcitations = vDSCF.GetNumberOfExcitations();
 vDSCF.SetStartOfExcitedStateCalculations(StepID = aGroundStateStep);
 variable vExcitedStateEnergy;
 variable gNoExcitations;
 variable vIsROHFGroundState = False;
 variable vNoExcitations = False;

 If (vNumberOfExcitations = 0) Then
  vNoExcitations = True;
  GoTo gNoExcitations;
 EndIf

 Print("\nPerforming %d DeltaSCF excited state calculations.\n", vNumberOfExcitations);
 For vExcitationID from 1 to vNumberOfExcitations Do
  Print("\nPerforming singlet state calculation %d.\n", vExcitationID);
  ReadMOs(aGroundStateStep);
  vIsROHFGroundState = vDSCF.IsROHFGroundState(ExcitationID = vExcitationID);
  vOccupationString = vDSCF.GetOccupationString(ExcitationID = vExcitationID);
  If (vIsROHFGroundState) Then
   Print("\nSinglet ROHF ground state. Using ground-state-specific SCF settings\n");
   New_Step
    !ROHF &{vBasis} UseSym
    %scf
     HFTyp ROHF
     ROHF_Case User_CSF
     ROHF_NEl[1] 1,1
     ROHF_NOrb[1] 1,1
     ROHF_Ref {1 -1} end

     AlphaConf &{vOccupationString}
     DoMOM 0
    end
    *xyzfile &{vCharge} 1 &{vInputXYZ}
   Step_End
  Else
   New_Step
    !ROHF &{vBasis} UseSym DeltaSCF FRSOSCF
    %scf
     HFTyp ROHF
     ROHF_Case User_CSF
     ROHF_NEl[1] 1,1
     ROHF_NOrb[1] 1,1
     ROHF_Ref {1 -1} end

     AlphaConf &{vOccupationString}
     DoMOM 0
    end
    *xyzfile &{vCharge} 1 &{vInputXYZ}
   Step_End
  EndIf
  Alias aExcitedStateStep;
  Read vExcitedStateEnergy = JOB_INFO_TOTAL_EN[aExcitedStateStep];
  Print("Initial occupation: %s\n", vOccupationString);
  Print("Final energy: %21.16lf\n", vExcitedStateEnergy);

  Print("\nPerforming triplet state calculation %d.\n", vExcitationID);
  ReadMOs(aGroundStateStep);
  vOccupationString = vDSCF.GetOccupationString(ExcitationID = vExcitationID);
  If (vIsROHFGroundState) Then
   Print("\nTriplet ROHF ground state. Using ground-state-specific SCF settings\n");
   New_Step
    !ROHF &{vBasis} UseSym
    %scf
     HFTyp ROHF
     ROHF_Case User_CSF
     ROHF_NEl[1] 1,1
     ROHF_NOrb[1] 1,1
     ROHF_Ref {1 1} end

     AlphaConf &{vOccupationString}
     DoMOM 0
    end
    *xyzfile &{vCharge} 3 &{vInputXYZ}
   Step_End
  Else
   New_Step
    !ROHF &{vBasis} UseSym DeltaSCF FRSOSCF
    %scf
     HFTyp ROHF
     ROHF_Case User_CSF
     ROHF_NEl[1] 1,1
     ROHF_NOrb[1] 1,1
     ROHF_Ref {1 1} end

     AlphaConf &{vOccupationString}
     DoMOM 0
    end
    *xyzfile &{vCharge} 3 &{vInputXYZ}
   Step_End
  EndIf
  Alias aExcitedTripletStateStep;
  Read vExcitedStateEnergy = JOB_INFO_TOTAL_EN[aExcitedTripletStateStep];
  Print("Initial occupation: %s\n", vOccupationString);
  Print("Final energy: %21.16lf\n", vExcitedStateEnergy);
 EndFor
 vDSCF.PrintSpectrum(PrintROHFTriplets = true, PrintGMH = true);

 gNoExcitations:
  If (vNoExcitations) Then
   Print("\nNo DeltaSCF excited states to be calculated.\n");
  EndIf
End
```

(sec:workflowsautomation.compound_examples.autodeltascf.rohfspectralline)=
### ROHF 谱线
**说明**

这个较复杂的 *AutoDeltaSCF* *Compound* 脚本采用自旋限制性开壳层 Hartree-Fock 形式计算一条 DeltaSCF 谱线。该形式本身即保证单激发跃迁的自旋对称性。脚本还按广义 Mulliken-Hush 方案计算透热耦合。

如果在 *DeltaSCF* 步骤的 *%scf* 块中加入 *ConvForced false* 和 *IgnoreConv true*，即使某次 *DeltaSCF* 计算未收敛，光谱计算也会继续。请谨慎使用这些设置，因为您可能无法仅凭谱线结果区分相应计算是否收敛。请务必自行检查各项 *DeltaSCF* 计算的收敛情况。

**文件名**

AutoDeltaSCF_Spectral_Line_ROHF.cmp

**脚本**
```orcainput
# Author: Yorick Leonard Adrian Schmerwitz
# Date:   September 2026

# One-photon absorption DeltaSCF spectrum
# This version is only for excitations of closed-shell systems.
# Uses spin purification

 variable vInputXYZ = "inp.xyz";
 variable vCharge = "0";
 variable vBasis = "def2-SVP";
 variable vNRoots = 1;
 variable vOccStr = "1,2,1";          # AlphaConf
 variable vIsROHFGroundState = False; # Set to true if the previous is "1,1"

 Print("\nStarting singlet ground state calculation.\n");

 New_Step
  !RHF &{vBasis} UseSym KeepInts

  %elprop
   Dipole 1
   Origin CenterOfNucCharge
  end

  *xyzfile &{vCharge} 1 &{vInputXYZ}
 Step_End

 Alias aGroundStateStep;

 AutoDeltaSCF vDSCF(AutoDeltaSCFROHF = true); # AutoDeltaSCF variable
 vDSCF.SetInitialConfigurations(StepID = aGroundStateStep, AutoDeltaSCFNRoots = vNRoots);
 variable vNumberOfExcitations = vDSCF.GetNumberOfExcitations();
 vDSCF.SetStartOfExcitedStateCalculations(StepID = aGroundStateStep);
 variable vExcitedStateEnergy;
 variable gNoExcitations;
 variable vNoExcitations = False;

 If (vNumberOfExcitations = 0) Then
  vNoExcitations = True;
  GoTo gNoExcitations;
 EndIf

 Print("\nPerforming DeltaSCF excited state calculations.\n");
 Print("\nPerforming singlet state calculation.\n");
 ReadMOs(aGroundStateStep);
 If (vIsROHFGroundState) Then
  Print("\nSinglet ROHF ground state. Using ground-state-specific SCF settings\n");
  New_Step
   !ROHF &{vBasis} UseSym
   %scf
    HFTyp ROHF
    ROHF_Case User_CSF
    ROHF_NEl[1] 1,1
    ROHF_NOrb[1] 1,1
    ROHF_Ref {1 -1} end

    AlphaConf &{vOccStr}
    DoMOM 0
   end
   *xyzfile &{vCharge} 1 &{vInputXYZ}
  Step_End
 Else
  New_Step
   !ROHF &{vBasis} UseSym DeltaSCF FRSOSCF
   %scf
    HFTyp ROHF
    ROHF_Case User_CSF
    ROHF_NEl[1] 1,1
    ROHF_NOrb[1] 1,1
    ROHF_Ref {1 -1} end

    AlphaConf &{vOccStr}
    DoMOM 0
   end
   *xyzfile &{vCharge} 1 &{vInputXYZ}
  Step_End
 EndIf
 Alias aExcitedStateStep;
 Read vExcitedStateEnergy = JOB_INFO_TOTAL_EN[aExcitedStateStep];
 Print("Initial occupation: %s\n", vOccStr);
 Print("Final energy: %21.16lf\n", vExcitedStateEnergy);

 Print("\nPerforming triplet state calculation.\n");
 ReadMOs(aGroundStateStep);
 If (vIsROHFGroundState) Then
  Print("\nTriplet ROHF ground state. Using ground-state-specific SCF settings\n");
  New_Step
   !ROHF &{vBasis} UseSym
   %scf
    HFTyp ROHF
    ROHF_Case User_CSF
    ROHF_NEl[1] 1,1
    ROHF_NOrb[1] 1,1
    ROHF_Ref {1 1} end

    AlphaConf &{vOccStr}
    DoMOM 0
   end
   *xyzfile &{vCharge} 3 &{vInputXYZ}
  Step_End
 Else
  New_Step
   !ROHF &{vBasis} UseSym DeltaSCF FRSOSCF
   %scf
    HFTyp ROHF
    ROHF_Case User_CSF
    ROHF_NEl[1] 1,1
    ROHF_NOrb[1] 1,1
    ROHF_Ref {1 1} end

    AlphaConf &{vOccStr}
    DoMOM 0
   end
   *xyzfile &{vCharge} 3 &{vInputXYZ}
  Step_End
 EndIf
 Alias aExcitedTripletStateStep;
 Read vExcitedStateEnergy = JOB_INFO_TOTAL_EN[aExcitedTripletStateStep];
 Print("Initial occupation: %s\n", vOccStr);
 Print("Final energy: %21.16lf\n", vExcitedStateEnergy);
 vDSCF.PrintSpectralLine(
  OccupationString = vOccStr, PrintROHFTriplets = true,
  PrintGMH = true);

 gNoExcitations:
  If (vNoExcitations) Then
   Print("\nNo DeltaSCF excited states to be calculated.\n");
  EndIf
End
```