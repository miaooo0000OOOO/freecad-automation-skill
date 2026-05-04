---
name: freecad-automation
description: "FreeCAD CAD 自动化技能，可通过 MCP Bridge 或 FreeCAD 宏编辑器中的 Python 脚本控制 FreeCAD，用于参数化零件建模、装配体、工程图(TechDraw)、CAM/CNC、网格导出；当用户提到 FreeCAD、3D 建模、CAD、零件、装配、工程图、导出 STEP/STL、BOM 或 CNC 等需求时使用。"
version: 1.0.0
metadata:
  hermes:
    tags: [cad, freecad, mcp, 3d-modeling, engineering, cam]
    related_skills: [freecad-mcp]
---

# FreeCAD 自动化技能

## 快速开始

### 环境要求

- FreeCAD 1.1+ (Linux/macOS/Windows)
- Python 3.10+（FreeCAD 内置 Python 即可）
- 如需 MCP 集成: FreeCAD + AICopilot addon + MCP Bridge（参考 `freecad-mcp` 技能）

### 两种使用方式

| 方式 | 适用场景 | 入口 |
|------|---------|------|
| **MCP 工具** (推荐) | 与 Hermes 对话式建模、单步操作 | 直接使用 `mcp_freecad_*` 工具 |
| **宏脚本** | 批量操作、复杂逻辑、独立运行 | FreeCAD 宏编辑器运行 `scripts/` 下的脚本 |

## MCP 工具速查表

本技能的 MCP 工具由 `blwfish/freecad-mcp` 的 AICopilot addon 提供（需先按 `freecad-mcp` 技能完成安装）。

| 需求 | MCP 工具 | 参考文档 |
|------|---------|---------|
| 文档管理 / 截图 | `mcp_freecad_view_control` | - |
| 草图绘制与约束 | `mcp_freecad_sketch_operations` | `references/part-modeling.md` |
| 基础体 (box/cylinder/sphere...) | `mcp_freecad_part_operations` | 同上 |
| 特征建模 (Pad/Pocket/Fillet...) | `mcp_freecad_partdesign_operations` | 同上 |
| 参数驱动 (Spreadsheet) | `mcp_freecad_spreadsheet_operations` | 同上 |
| 装配体 | `mcp_freecad_execute_python` | `references/assembly.md` |
| 工程图 (TechDraw) | `mcp_freecad_execute_python` | `references/drawing.md` |
| 文件导出 (STEP/STL...) | `mcp_freecad_mesh_operations` | `references/export.md` |
| CAM / CNC | `mcp_freecad_cam_operations` | - |
| 测量 / 干涉检查 | `mcp_freecad_measurement_operations` / `mcp_freecad_spatial_query` | - |
| 自由 Python 操作 | `mcp_freecad_execute_python` | - |

## 宏脚本方式

`scripts/` 目录下的脚本设计为在 FreeCAD 宏编辑器中直接运行。

```python
# 方式 1: 在 FreeCAD 宏编辑器中直接粘贴脚本内容并运行

# 方式 2: 复制到 FreeCAD 宏目录后通过菜单运行
# cp scripts/fc_part.py ~/.local/share/FreeCAD/Macro/

# 方式 3: 在 FreeCAD Python 控制台中
# exec(open("/path/to/scripts/fc_part.py").read())
```

脚本模块说明：

| 脚本 | 功能 |
|------|------|
| `scripts/fc_connect.py` | 文档操作：新建、打开、保存 |
| `scripts/fc_part.py` | 零件建模：草图 + PartDesign 特征 |
| `scripts/fc_assembly.py` | 装配体（待实际使用确定 Assembly WB） |
| `scripts/fc_drawing.py` | 工程图：TechDraw 视图与标注 |
| `scripts/fc_export.py` | 文件导出：STEP/STL/IGES/PDF |

## 使用流程

1. 启动 FreeCAD（GUI 或 headless）
2. 选择方式: MCP 工具（对话式）或宏脚本（批量）
3. 建模：Sketch → PartDesign 特征（参数化优先：Spreadsheet + 表达式绑定）
4. 装配：待实际需求确定 WB
5. 出图/导出

## 关键注意事项

- **单位**: FreeCAD 原生使用 **mm** 和 **度**，无需单位转换
- **参数化优先**: 用 Spreadsheet 定义尺寸别名，PartDesign 特征通过表达式绑定
- **Part vs PartDesign**: 简单布尔运算用 Part WB，参数化特征序列用 PartDesign WB
- **TNP 问题**: 避免直接引用生成的边/面名称，优先用 Datum Plane 和 Sketch 定位
- **安装**: 不要使用 snap 安装 FreeCAD，优先 AppImage > PPA
- **装配 WB 待定**: FreeCAD 有多个装配方案 (内置 Assembly / A2Plus / Assembly3 / Assembly4)，根据实际需求选择
