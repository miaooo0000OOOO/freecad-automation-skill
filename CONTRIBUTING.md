# 贡献指南 / Contributing Guide

感谢你对 FreeCAD Automation Skill 项目的关注!

## 如何贡献

### 报告 Bug

如果你发现了 Bug,请创建一个 Issue 并包含以下信息:

- FreeCAD 版本
- 操作系统版本
- 详细的错误信息和堆栈跟踪
- 重现步骤

### 提交代码

1. **Fork 仓库**
2. **创建分支**: `git checkout -b feature/your-feature-name`
3. **编写代码**
   - 遵循现有代码风格
   - 添加必要的注释(中文)
   - 确保代码在 FreeCAD 1.1+ 上都能运行
4. **测试**: 在 FreeCAD 宏编辑器或 MCP 环境中测试
5. **提交**: `git commit -m "添加: 你的功能描述"`
6. **推送并创建 PR**

## 代码规范

### Python 代码风格

- 使用 4 个空格缩进
- 函数和变量使用 snake_case
- 类名使用 PascalCase
- 常量使用 UPPER_CASE
- 中文注释和文档字符串

### 文档规范

- 所有公共函数必须有文档字符串
- 文档字符串使用中文
- 包含参数说明和返回值说明

示例:
```python
def pad(sketch, length):
    """
    凸台拉伸

    参数:
        sketch: 轮廓草图 (Sketcher.SketchObject)
        length: 拉伸长度 (mm)

    返回:
        PartDesign.Pad 对象
    """
    # 实现代码...
```

### 提交信息规范

使用中文,格式如下:

- `添加: 新功能描述`
- `修复: Bug 描述`
- `更新: 更新内容描述`
- `文档: 文档更新描述`

## 项目结构

```
freecad-automation/
├── scripts/              # FreeCAD 宏脚本
│   ├── fc_connect.py     # 文档操作
│   ├── fc_part.py        # 零件建模
│   ├── fc_assembly.py    # 装配体
│   ├── fc_drawing.py     # 工程图
│   └── fc_export.py      # 文件导出
├── references/           # API 参考文档
├── examples/             # 示例代码
├── README.md             # 项目说明
└── CONTRIBUTING.md       # 本文件
```

## 添加新功能

1. 在对应的 `scripts/fc_*.py` 文件中添加函数
2. 在 `references/` 中更新相关文档
3. 在 `examples/` 中添加使用示例
4. 更新 README.md 和 SKILL.md

## 需要帮助?

- 查看 [references/](./references/) 目录下的文档
- 查看 [examples/](./examples/) 目录下的示例
- 参考 [FreeCAD API 文档](https://wiki.freecad.org/Python_scripting_tutorial)

感谢你的贡献!
