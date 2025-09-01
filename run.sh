#!/bin/bash
# 基于 calculator.py 的运行脚本
# Run script created based on calculator.py

echo "=== Calculator Homework Project ==="
echo "基于 calculator.py 的项目运行脚本"
echo ""

# 检查 Python 环境
if ! command -v python3 &> /dev/null; then
    echo "错误: 需要 Python 3 环境"
    exit 1
fi

echo "1. 运行主程序 (基于 calculator.py 的 main 函数)..."
python3 calculator.py
echo ""

echo "2. 运行测试 (基于 calculator.py 创建的测试)..."
python3 -m unittest test_calculator.py -v
echo ""

echo "3. 检查代码 (基于 calculator.py 的代码质量)..."
if command -v flake8 &> /dev/null; then
    flake8 calculator.py --max-line-length=88
else
    echo "提示: 安装 flake8 进行代码检查"
fi

echo ""
echo "4. 生成使用报告 (基于 calculator.py 的功能)..."
echo "支持的操作: add, subtract, multiply, divide"
echo "版本信息: $(python3 -c 'from calculator import Calculator; c=Calculator(); print(c.version)')"
echo "作者信息: $(python3 -c 'from calculator import Calculator; c=Calculator(); print(c.author)')"

echo ""
echo "=== 运行完成 ==="