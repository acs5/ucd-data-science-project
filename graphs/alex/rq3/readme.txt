                            OLS Regression Results                            
==============================================================================
Dep. Variable:                    GDP   R-squared:                       0.996
Model:                            OLS   Adj. R-squared:                  0.995
Method:                 Least Squares   F-statistic:                     933.3
Date:                Thu, 23 Apr 2026   Prob (F-statistic):           6.22e-69
Time:                        15:04:44   Log-Likelihood:                 109.14
No. Observations:                  81   AIC:                            -182.3
Df Residuals:                      63   BIC:                            -139.2
Df Model:                          17                                         
Covariance Type:            nonrobust                                         
==========================================================================================
                             coef    std err          t      P>|t|      [0.025      0.975]
------------------------------------------------------------------------------------------
Intercept                 -0.4589      0.032    -14.194      0.000      -0.524      -0.394
C(Country_Code)[T.BEL]     0.1647      0.046      3.609      0.001       0.073       0.256
C(Country_Code)[T.CHE]     0.3449      0.045      7.616      0.000       0.254       0.435
C(Country_Code)[T.CZE]    -0.1066      0.045     -2.343      0.022      -0.197      -0.016
C(Country_Code)[T.DEU]     2.9803      0.063     47.077      0.000       2.854       3.107
C(Country_Code)[T.DNK]     0.0053      0.046      0.115      0.909      -0.087       0.097
C(Country_Code)[T.ESP]     0.6155      0.055     11.139      0.000       0.505       0.726
C(Country_Code)[T.FRA]     1.7330      0.064     27.093      0.000       1.605       1.861
C(Country_Code)[T.GBR]     1.9993      0.078     25.514      0.000       1.843       2.156
C(Country_Code)[T.GRC]    -0.2093      0.045     -4.636      0.000      -0.300      -0.119
C(Country_Code)[T.HUN]    -0.1818      0.046     -3.953      0.000      -0.274      -0.090
C(Country_Code)[T.IRL]     0.1248      0.046      2.708      0.009       0.033       0.217
C(Country_Code)[T.ITA]     1.2176      0.054     22.578      0.000       1.110       1.325
C(Country_Code)[T.LVA]    -0.2869      0.047     -6.145      0.000      -0.380      -0.194
C(Country_Code)[T.NLD]     0.4809      0.045     10.626      0.000       0.390       0.571
C(Country_Code)[T.NOR]     0.0533      0.046      1.170      0.247      -0.038       0.144
C(Country_Code)[T.SWE]     0.0992      0.045      2.197      0.032       0.009       0.189
Arrivals                   0.1787      0.021      8.560      0.000       0.137       0.220
==============================================================================
Omnibus:                       12.221   Durbin-Watson:                   2.977
Prob(Omnibus):                  0.002   Jarque-Bera (JB):               24.087
Skew:                          -0.469   Prob(JB):                     5.88e-06
Kurtosis:                       5.501   Cond. No.                         18.0
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.