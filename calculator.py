#!/usr/bin/env python3
"""
简单计算器程序
A simple calculator program for homework
"""

class Calculator:
    """基础计算器类"""
    
    def __init__(self):
        self.version = "1.0.0"
        self.author = "Student"
    
    def add(self, a, b):
        """加法运算"""
        return a + b
    
    def subtract(self, a, b):
        """减法运算"""
        return a - b
    
    def multiply(self, a, b):
        """乘法运算"""
        return a * b
    
    def divide(self, a, b):
        """除法运算"""
        if b == 0:
            raise ValueError("除数不能为零")
        return a / b
    
    def get_info(self):
        """获取计算器信息"""
        return f"Calculator v{self.version} by {self.author}"

def main():
    """主函数 - 演示计算器功能"""
    calc = Calculator()
    print(calc.get_info())
    
    # 示例运算
    print(f"10 + 5 = {calc.add(10, 5)}")
    print(f"10 - 5 = {calc.subtract(10, 5)}")
    print(f"10 * 5 = {calc.multiply(10, 5)}")
    print(f"10 / 5 = {calc.divide(10, 5)}")

if __name__ == "__main__":
    main()