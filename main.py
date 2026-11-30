import sys
import numpy as np
import pandas as pd

print("解释器:", sys.executable)
print("numpy:", np.__version__)
print("pandas:", pd.__version__)

a = np.random.rand(500, 500)
print("矩阵乘结果尺寸:", (a @ a).shape)

df = pd.DataFrame({"转速": [1500, 3000, 4500], "转矩": [2.1, 3.4, 4.2]})
print(df)
