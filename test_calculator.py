#!/usr/bin/env python3
"""
基于 calculator.py 的测试文件
Test file created based on calculator.py code
"""

import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):
    """测试 Calculator 类的所有方法"""
    
    def setUp(self):
        """基于 Calculator 类创建测试实例"""
        self.calc = Calculator()
    
    def test_add(self):
        """测试加法方法 - 基于 calculator.py 中的 add 方法"""
        self.assertEqual(self.calc.add(10, 5), 15)
        self.assertEqual(self.calc.add(-1, 1), 0)
        self.assertEqual(self.calc.add(0, 0), 0)
    
    def test_subtract(self):
        """测试减法方法 - 基于 calculator.py 中的 subtract 方法"""
        self.assertEqual(self.calc.subtract(10, 5), 5)
        self.assertEqual(self.calc.subtract(1, 1), 0)
        self.assertEqual(self.calc.subtract(0, 5), -5)
    
    def test_multiply(self):
        """测试乘法方法 - 基于 calculator.py 中的 multiply 方法"""
        self.assertEqual(self.calc.multiply(10, 5), 50)
        self.assertEqual(self.calc.multiply(0, 5), 0)
        self.assertEqual(self.calc.multiply(-2, 3), -6)
    
    def test_divide(self):
        """测试除法方法 - 基于 calculator.py 中的 divide 方法"""
        self.assertEqual(self.calc.divide(10, 5), 2.0)
        self.assertEqual(self.calc.divide(1, 2), 0.5)
    
    def test_divide_by_zero(self):
        """测试除零异常 - 基于 calculator.py 中的异常处理"""
        with self.assertRaises(ValueError) as context:
            self.calc.divide(10, 0)
        self.assertEqual(str(context.exception), "除数不能为零")
    
    def test_get_info(self):
        """测试信息获取 - 基于 calculator.py 中的 get_info 方法"""
        info = self.calc.get_info()
        self.assertIn("1.0.0", info)  # 检查版本号
        self.assertIn("Student", info)  # 检查作者信息

if __name__ == "__main__":
    unittest.main()