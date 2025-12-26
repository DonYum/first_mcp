"""
示例代码文件，用于测试文件分析功能
"""


def calculate_fibonacci(n: int) -> int:
    """计算斐波那契数列第n项"""
    if n <= 1:
        return n
    return calculate_fibonacci(n - 1) + calculate_fibonacci(n - 2)


class DataProcessor:
    """数据处理器"""

    def __init__(self, data: list):
        self.data = data

    def filter_positive(self):
        """过滤正数"""
        return [x for x in self.data if x > 0]

    def calculate_sum(self):
        """计算总和"""
        return sum(self.data)


if __name__ == "__main__":
    # 测试斐波那契
    print(calculate_fibonacci(10))

    # 测试数据处理
    processor = DataProcessor([1, -2, 3, -4, 5])
    print(processor.filter_positive())
    print(processor.calculate_sum())
