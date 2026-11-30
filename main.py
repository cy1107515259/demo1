
import sys

import numpy as np
import pandas as pd


def average_torque(speeds: list, torques: list) -> pd.DataFrame:
    """按转速分组，计算每组的平均转矩。"""
    return pd.DataFrame({"转速": speeds, "转矩": torques}).groupby("转速")["转矩"].mean().reset_index()


def max_torque(torques: list) -> float:
    """返回样本中的最大转矩。"""
    return float(np.max(torques))


if __name__ == "__main__":
    print("解释器:", sys.executable)
    print("numpy:", np.__version__)
    print("pandas:", pd.__version__)

    speeds = [1500, 1500, 3000, 3000, 4500]
    torques = [2.0, 2.2, 3.3, 3.5, 4.2]

    result = average_torque(speeds, torques)
    print("\n按转速平均后的转矩：")
    print(result)

    print("\n样本最大转矩:", max_torque(torques))
