# 贡献指南 / Contributing Guide

感谢你对 FreeCAD Automation 项目的关注!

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
4. **测试**: 在 MCP 环境中测试
5. **提交**: `git commit -m "添加: 你的功能描述"`
6. **推送并创建 PR**

## 代码规范

### Python 代码风格

- 使用 4 个空格缩进
- 函数和变量使用 snake_case
- 类名使用 PascalCase
- 常量使用 UPPER_CASE
- 中文注释和文档字符串

### 提交信息规范

使用中文,格式如下:

- `添加: 新功能描述`
- `修复: Bug 描述`
- `更新: 更新内容描述`
- `文档: 文档更新描述`

## 需要帮助?

- 查看 [references/](./references/) 目录下的文档
- 参考 [FreeCAD API 文档](https://wiki.freecad.org/Python_scripting_tutorial)

感谢你的贡献!
