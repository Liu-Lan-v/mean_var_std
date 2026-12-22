"""均值-方差-标准差计算器

freeCodeCamp - Scientific Computing with Python 项目。

题目要求：
    输入一个包含 9 个数字的列表，将其转换为 3x3 NumPy 数组，
    返回沿两个轴（axis=0 按列、axis=1 按行）以及整体展平后的
    均值、方差、标准差、最大值、最小值和总和。

返回字典格式：
    {
        'mean': [axis1, axis2, flattened],
        'variance': [axis1, axis2, flattened],
        'standard deviation': [axis1, axis2, flattened],
        'max': [axis1, axis2, flattened],
        'min': [axis1, axis2, flattened],
        'sum': [axis1, axis2, flattened]
    }
"""
import numpy as np


def calculate(lst):
    """计算 3x3 数组沿两个轴及整体展平后的统计量。

    参数:
        lst (list): 长度为 9 的数字列表

    返回:
        dict: 每个统计量的值为 [axis=0结果, axis=1结果, 整体标量]，
              均为 Python 原生 list / 数字，不是 NumPy 数组。

    异常:
        ValueError: 当输入列表长度不等于 9 时抛出。
    """
    # 输入校验：必须恰好包含 9 个数字（少于或多于都不合法）
    if len(lst) != 9:
        raise ValueError("List must contain nine numbers.")

    # 将 9 个数字重排为 3x3 矩阵，例如
    # [0,1,2,3,4,5,6,7,8] -> [[0,1,2],[3,4,5],[6,7,8]]
    arr = np.array(lst).reshape((3, 3))

    # np 的 axis=0 对应题目里的 axis1（按列聚合）
    # np 的 axis=1 对应题目里的 axis2（按行聚合）
    # 不带 axis 参数即对展平后的整体计算
    # .tolist() / .item() 把 NumPy 类型转成 Python 原生类型，
    # 以满足"返回值为列表而非 NumPy 数组"的要求
    calculations = {
        "mean": [
            arr.mean(axis=0).tolist(),
            arr.mean(axis=1).tolist(),
            arr.mean().item(),
        ],
        "variance": [
            arr.var(axis=0).tolist(),
            arr.var(axis=1).tolist(),
            arr.var().item(),
        ],
        "standard deviation": [
            arr.std(axis=0).tolist(),
            arr.std(axis=1).tolist(),
            arr.std().item(),
        ],
        "max": [
            arr.max(axis=0).tolist(),
            arr.max(axis=1).tolist(),
            arr.max().item(),
        ],
        "min": [
            arr.min(axis=0).tolist(),
            arr.min(axis=1).tolist(),
            arr.min().item(),
        ],
        "sum": [
            arr.sum(axis=0).tolist(),
            arr.sum(axis=1).tolist(),
            arr.sum().item(),
        ],
    }

    return calculations
