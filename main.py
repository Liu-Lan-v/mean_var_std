"""本地演示脚本：python main.py

用于快速验证 calculate() 的输出是否符合题目要求。
freeCodeCamp 提交时只需要 mean_var_std.py，本文件仅作本地调试用。
"""
from pprint import pprint

from mean_var_std import calculate


if __name__ == "__main__":
    # 正常用例：题目给出的示例
    print("calculate([0,1,2,3,4,5,6,7,8]) =>")
    pprint(calculate([0, 1, 2, 3, 4, 5, 6, 7, 8]))

    # 异常用例：元素不足 9 个
    print("\n calculate([0,1,2]) =>")
    try:
        calculate([0, 1, 2])
    except ValueError as exc:
        print(f"ValueError: {exc}")
