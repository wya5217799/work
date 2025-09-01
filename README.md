# work
it is homework

## 项目说明 (Project Description)

这是一个基于 `calculator.py` 代码修改其他文件的作业项目。根据主代码文件创建了相关的配置、测试、文档等文件。

### 主要文件 (Main Files)

#### 核心代码 (Core Code)
- `calculator.py` - 主要的计算器类实现

#### 基于代码修改的其他文件 (Other Files Modified Based on Code)
- `config.ini` - 基于 Calculator 类的项目配置文件
- `test_calculator.py` - 基于 Calculator 类方法的单元测试
- `API_DOCS.md` - 基于 Calculator 类的 API 文档
- `run.sh` - 基于主程序的运行脚本
- `project.json` - 基于代码结构的项目元数据

### 运行方法 (How to Run)

```bash
# 直接运行主程序
python3 calculator.py

# 运行测试
python3 -m unittest test_calculator.py -v

# 使用运行脚本 (推荐)
./run.sh
```

### 文件关系说明 (File Relationships)

所有其他文件都是基于 `calculator.py` 中的代码内容创建和修改的：

1. **config.ini** - 从 Calculator 类的属性和方法中提取配置信息
2. **test_calculator.py** - 为每个 Calculator 方法创建对应的测试用例
3. **API_DOCS.md** - 基于 Calculator 类的结构生成 API 文档
4. **run.sh** - 基于 main() 函数创建运行脚本
5. **project.json** - 基于整个代码结构生成项目元数据
