# FreeCAD Automation Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FreeCAD 1.1+](https://img.shields.io/badge/FreeCAD-1.1+-orange.svg)](https://www.freecad.org/)

FreeCAD 自动化技能工具集，提供可在 FreeCAD 宏编辑器中直接运行的 Python 脚本，以及 Hermes Agent 的 MCP 工具集成。支持零件建模、装配体、工程图 (TechDraw)、CAM/CNC、网格导出。

## 特性

- **零件建模** — 草图绘制、凸台/切除拉伸、旋转、圆角、倒角、阵列
- **装配体** — 零件导入、干涉检查、配合约束（根据实际 WB 确定）
- **工程图** — TechDraw 视图、剖视图、尺寸标注、BOM 表、PDF/SVG 导出
- **文件导出** — STEP、STL、IGES、OBJ、BREP
- **参数化建模** — Spreadsheet 参数驱动（推荐方式）
- **CAM/CNC** — Path Workbench 刀路生成（需 FreeCAD 1.2-dev）
- **FEM 仿真** — CalculiX 求解器集成

## 环境要求

- FreeCAD 1.1+ (Linux / macOS / Windows)
- FreeCAD 内置 Python 3.10+ 即可，无需额外安装 Python
- MCP 集成需额外安装 [freecad-mcp](https://github.com/blwfish/freecad-mcp) addon

## 两种使用方式

### 方式 1: MCP 工具（Hermes Agent 对话式）

安装 AICopilot addon + MCP Bridge 后，通过 Hermes Agent 直接对话建模。详见 `freecad-mcp` 技能。

### 方式 2: FreeCAD 宏脚本

在 FreeCAD 宏编辑器中运行 `scripts/` 下的 Python 脚本：

```python
# 在 FreeCAD Python 控制台或宏编辑器中
exec(open("/path/to/scripts/fc_connect.py").read())
exec(open("/path/to/scripts/fc_part.py").read())
```

## 快速示例

```python
# 在 FreeCAD 宏编辑器中运行
import FreeCAD
import Part
import Sketcher
import PartDesign

doc = FreeCAD.newDocument("QuickStart")

# 创建基体
body = doc.addObject("PartDesign::Body", "Body")
sketch = body.newObject("Sketcher::SketchObject", "Sketch")
sketch.AttachmentSupport = (doc.getObject("XY_Plane"), "")
sketch.MapMode = "FlatFace"

# 画圆
sketch.addGeometry(Part.Circle(
    FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(0, 0, 1), 25
), False)
doc.recompute()

# 拉伸
pad = body.newObject("PartDesign::Pad", "Pad")
pad.Profile = sketch
pad.Length = 50
doc.recompute()

print("零件创建完成!")
```

## 文档结构

```
freecad-automation/
├── scripts/              # FreeCAD 宏脚本
│   ├── fc_connect.py     # 文档操作
│   ├── fc_part.py        # 零件建模
│   ├── fc_assembly.py    # 装配体
│   ├── fc_drawing.py     # 工程图
│   └── fc_export.py      # 文件导出
├── references/           # API 参考
│   ├── part-modeling.md
│   ├── assembly.md
│   ├── drawing.md
│   ├── export.md
│   ├── advanced.md
│   └── troubleshooting.md
├── examples/             # 示例代码
│   ├── 01_basic_part.py
│   ├── 02_complex_part.py
│   ├── 03_assembly.py
│   ├── 04_batch_export.py
│   └── 05_drawing.py
├── SKILL.md              # 技能入口
└── README.md
```

## 关键概念

- **单位**: FreeCAD 原生使用 mm 和度，无需转换函数
- **Part vs PartDesign**: PartDesign 适合参数化特征序列，Part 适合简单布尔运算
- **参数化优先**: 用 Spreadsheet 定义尺寸别名，表达式绑定特征属性
- **TNP 规避**: 避免直接引用生成的边/面名称，优先用 Datum Plane 定位

## 复现方法与测试环境

### 系统环境

| 项目 | 值 |
|------|-----|
| OS | Ubuntu 24.04 (noble) |
| Kernel | Linux 6.17.0-22-generic x86_64 |
| FreeCAD | 1.1.0 (Git shallow, 2026/04/14) |
| FreeCAD 安装方式 | AppImage |
| MCP Addon | blwfish/freecad-mcp (AICopilot) |
| MCP Bridge | freecad_mcp_server.py (stdio) |
| AI 模型 | deepseek v4 pro |

### 复现方法

1. 启动 FreeCAD (AppImage)
2. 确保 AICopilot addon 已安装并运行 (`/tmp/freecad_mcp.sock`)
3. 通过 Hermes Agent MCP 工具执行示例：

```python
# 示例 1: 基本零件 (Part WB 圆柱体)
mcp_freecad_execute_python
# 代码见 examples/01_basic_part.py
# 预期: 体积 = 98174.8 mm³ (π×25²×50)

# 示例 2: 复杂零件 (PartDesign 带孔底板)
# 代码见 examples/02_complex_part.py
# 预期: 体积 = 93738.1 mm³ (80×60×20 - 4×π×3²×20)

# 示例 3: 装配体 (两零件 Placement 定位)
# 代码见 examples/03_assembly.py
# 预期: 无干涉

# 示例 4: 批量导出 (FCStd → STEP)
# 代码见 examples/04_batch_export.py
# 预期: 生成有效 ISO-10303-21 STEP 文件

# 示例 5: TechDraw 工程图 (三视图 + PDF 导出)
# 代码见 examples/05_drawing.py
# 预期: 3 个视图, PDF ~4200 bytes
```

3. 或直接在 FreeCAD 宏编辑器中运行 `scripts/fc_*.py`

### 签名

```
——————————————————————————————————————
内容由 AI (deepseek v4 pro) 修改
使用 FreeCAD MCP 测试成功
操作系统: Ubuntu 24.04 / FreeCAD 1.1.0 AppImage
MCP Addon: blwfish/freecad-mcp AICopilot
测试日期: 2026-05-04
——————————————————————————————————————
```

## 常见问题

详见 [references/troubleshooting.md](./references/troubleshooting.md)

## 贡献

欢迎提交 Issue 和 Pull Request。

## 许可证

MIT License — 详见 [LICENSE](LICENSE)
