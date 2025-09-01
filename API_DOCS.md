# Calculator API Documentation

## 基于 calculator.py 的 API 文档
*This documentation is generated based on the Calculator class in calculator.py*

### Calculator Class

#### 基本信息
- **版本**: 1.0.0 (from `Calculator.version`)
- **作者**: Student (from `Calculator.author`)
- **文件**: calculator.py

#### 类方法

##### `__init__(self)`
初始化计算器实例
- 设置版本号为 "1.0.0"
- 设置作者为 "Student"

##### `add(self, a, b)`
执行加法运算
- **参数**: a, b (数字)
- **返回值**: a + b 的结果
- **示例**: `calc.add(10, 5)` 返回 `15`

##### `subtract(self, a, b)`
执行减法运算
- **参数**: a, b (数字)
- **返回值**: a - b 的结果
- **示例**: `calc.subtract(10, 5)` 返回 `5`

##### `multiply(self, a, b)`
执行乘法运算
- **参数**: a, b (数字)
- **返回值**: a * b 的结果
- **示例**: `calc.multiply(10, 5)` 返回 `50`

##### `divide(self, a, b)`
执行除法运算
- **参数**: a, b (数字)
- **返回值**: a / b 的结果
- **异常**: 当 b = 0 时抛出 `ValueError("除数不能为零")`
- **示例**: `calc.divide(10, 5)` 返回 `2.0`

##### `get_info(self)`
获取计算器信息
- **返回值**: 包含版本和作者信息的字符串
- **格式**: "Calculator v{version} by {author}"

### 主函数 main()

基于 calculator.py 中的 main() 函数:
- 创建 Calculator 实例
- 显示计算器信息
- 演示四种基本运算 (使用数值 10 和 5)

### 使用示例

```python
# 基于 calculator.py 的使用方法
from calculator import Calculator

calc = Calculator()
print(calc.get_info())  # Calculator v1.0.0 by Student

result = calc.add(10, 5)  # 15
```